"""
Estudo 175 (28/12/2026) -- pump coreano: a moeda dispara com a fatia da Upbit muito acima do normal, vender.
PRE-REGISTRADO antes de olhar qualquer retorno depois do evento (so contei eventos, em 102 pares:
165 com estes limiares desde 03/2023). Tentativa unica.

MECANISMO: no spot em won nao ha venda a descoberto nem arbitragem facil (controle de capital), e o
publico e varejo. Quando a alta vem desse publico, o preco passa do ponto e devolve quando ele sai.
NAO REPETE: 53 (premio, carteira long-short), 79 (qualquer pump de 50% em 24h, bruto +0.95%), 41/109
(anuncio e listagem na Upbit). Aqui a medida e a fatia do volume coreano, e o controle sao altas do
mesmo tamanho SEM fatia coreana acima do normal.

DADO: candles diarios da Upbit em won (API publica; o dia fecha 00:00 UTC, igual ao da Binance) e do
perpetuo USDT-M (data.binance.vision, inclusive deslistados). So moedas com mercado KRW hoje: as que a
Upbit removeu nao tem historico (vies contra a hipotese, porque sao as que mais cairam).
FATIA: razao(d) = (volume em won / fechamento em won) / (volume US$ do perp / fechamento do perp),
em moedas. rel(d) = razao(d) / mediana de razao em d-30..d-1 (minimo 25 dias).
EVENTO: retorno do perp no dia d (fechamento/abertura - 1) >= +10%, rel >= 3 e volume na Upbit
>= US$ 5 milhoes (dolar = KRW-BTC / BTCUSDT do dia).
OPERACAO: vende o perp em d+1 01:00 UTC e recompra 72 h depois. Sem stop. Um trade por par por vez.
Custo 0.5% (moedas menores, como no 79) e funding real.
AMOSTRA: entradas de 01/01/2021 com saida antes de 01/12/2026. n < 30 = SEM AMOSTRA.
CONTROLE: mesmas moedas e regras, retorno >= +10%, volume do perp >= US$ 5 milhoes e rel <= 1.
Comparado por faixa de alta (10-15%, 15-25%, 25%+), com o peso das faixas dos eventos.

CRITERIO (bootstrap por semana, 5000, IC95, semente 42): PASSA se
  1) liquido com IC95 inteiro > 0;
  2) excesso sobre vender os 20 maiores nas mesmas horas com IC95 inteiro > 0;
  3) excesso do evento - excesso do controle com IC95 inteiro > 0;
  4) liquido medio > 0 em 2021-23 e em 2024-26.
DESCRITIVOS (nao decidem): saida em 24 h e em 7 dias; rel >= 5; alta >= 15%; por ano; placebo
-720 h; mediana, pior trade, sem os 3 maiores.

Uso (de dentro de monitor/): python replay_pump_coreano.py baixar | relatorio
"""
import json, os, random, sys, threading, time, urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from statistics import median

import dados_diarios as DD
import replay_deslistagem as D
import replay_livro as L
import replay_spot_perp_2020 as R

H, DIA, ms, boot = D.H, D.DIA, R.ms, R.boot
ATE = "2026-11"
T0, T1, T_MEIO = ms(2021, 1), ms(2026, 12), ms(2024, 1)
DIR_UP = os.path.join(D.DIR_VISION, "upbit_1d_2020")
CUSTO = .5
_trava, _prox = threading.Lock(), [0.0]


def upbit(cam):
    for i in range(6):
        with _trava:
            t = max(time.time(), _prox[0]); _prox[0] = t + .12
        time.sleep(max(0, t - time.time()))
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request("https://api.upbit.com/v1/" + cam, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read())
        except Exception:
            time.sleep(1 + i)
    raise RuntimeError(cam)


def base(s):
    b = s[:-4]
    for p in ("1000000", "1000", "1M"):
        if b.startswith(p):
            return b[len(p):]
    return b


def baixar_upbit(b):
    fp = os.path.join(DIR_UP, f"{b}.json")
    if os.path.exists(fp):
        return
    out, to = {}, "2026-12-01T00:00:00Z"
    while True:
        r = upbit(f"candles/days?market=KRW-{b}&to={to}&count=200")
        for c in r:
            t = int(datetime.fromisoformat(c["candle_date_time_utc"] + "+00:00").timestamp() * 1000)
            out[t] = [c["trade_price"], c["candle_acc_trade_price"]]
        if len(r) < 200 or min(out) < ms(2020, 11):
            break
        to = r[-1]["candle_date_time_utc"] + "Z"
    json.dump(out, open(fp, "w"))


def pares():
    fp = os.path.join(DIR_UP, "_pares.json")
    if not os.path.exists(fp):
        os.makedirs(DIR_UP, exist_ok=True)
        krw = {x["market"][4:] for x in upbit("market/all") if x["market"].startswith("KRW-")}
        json.dump(sorted(s for s in DD.perpetuos() if base(s) in krw), open(fp, "w"))
    return json.load(open(fp))


def rank_total():
    r = {k: v for k, v in R.rank_174().items() if k < ms(2023, 1)}
    r.update({k: v for k, v in L.ranking().items() if k >= ms(2023, 1)})
    return r


def eventos(alta=.10, rel_min=3.0):
    """(eventos, controles): [(dia, par, retorno do dia)]"""
    btc_k = json.load(open(os.path.join(DIR_UP, "BTC.json"))); btc_u = DD.ler("futures/um", "BTCUSDT", ATE)
    fx = {t: btc_k[str(t)][0] / c[1] for t, c in btc_u.items() if str(t) in btc_k}
    ev, ct = [], []
    for s in pares():
        up = {int(k): v for k, v in json.load(open(os.path.join(DIR_UP, f"{base(s)}.json"))).items()}
        pp = DD.ler("futures/um", s, ATE)
        raz = {t: (up[t][1] / up[t][0]) / (c[2] / c[1]) for t, c in pp.items() if t in up and c[2] > 0 and up[t][0] > 0}
        for t, x in raz.items():
            h = [raz[t - i * DIA] for i in range(1, 31) if t - i * DIA in raz]
            if len(h) < 25 or t not in fx or median(h) == 0:
                continue
            c = pp[t]; r = c[1] / c[0] - 1; rel = x / median(h)
            if r < alta:
                continue
            if rel >= rel_min and up[t][1] / fx[t] >= 5e6:
                ev.append((t, s, r))
            elif rel <= 1 and c[2] >= 5e6:
                ct.append((t, s, r))
    return sorted(ev), sorted(ct)


def baixar():
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(baixar_upbit, sorted({base(s) for s in pares()} | {"BTC"})))
    print("upbit pronto", len(pares()), "pares", flush=True)


def baixar_perp():
    DD.baixar("futures/um", sorted(set(pares()) | {"BTCUSDT"}), ATE)
    print("perp 1d pronto", flush=True)


def precos():
    ev, ct = eventos()
    ps = sorted({s for _, s, _ in ev + ct} | {x for k, v in rank_total().items() if k >= T0 - 40 * DIA for x in v})
    return DD.precarregar_1h(ps, T0 - 40 * DIA, T1 - 1)


def trades(evs, rank, horas=72):
    out, fim = [], defaultdict(int)
    for d, s, alta in evs:
        ent, sai = d + DIA + H, d + DIA + H + horas * H
        if ent < T0 or sai >= T1 or ent < fim[s]:
            continue
        r, bm = L.ret(s, ent, sai), L.bench(s, ent, sai, rank)
        if r is None or bm is None:
            continue
        pe, pb = L.ret(s, ent - 720 * H, sai - 720 * H), L.bench(s, ent - 720 * H, sai - 720 * H, rank)
        exc = bm - r
        out.append({"s": s, "ent": ent, "alta": alta, "r": r, "liq": -r - CUSTO + 100 * D.funding(s, ent, sai), "exc": exc,
                    "dpl": None if pe is None or pb is None else exc - (pb - pe), "fx": 0 if alta < .15 else 1 if alta < .25 else 2})
        fim[s] = sai
    return out


def boot_controle(ev, ct, n_boot=5000):
    sem = sorted({t["ent"] // (7 * DIA) for t in ev + ct})
    soma = {w: [[0.0, 0] for _ in range(6)] for w in sem}
    for k, xs in ((0, ev), (3, ct)):
        for t in xs:
            c = soma[t["ent"] // (7 * DIA)][k + t["fx"]]; c[0] += t["exc"]; c[1] += 1

    def dif(ws):
        a = [[sum(soma[w][j][i] for w in ws) for i in (0, 1)] for j in range(6)]
        n = sum(a[j][1] for j in range(3))
        if not n or any(a[j][1] and not a[j + 3][1] for j in range(3)):
            return None
        return sum(a[j][0] - a[j][1] * a[j + 3][0] / a[j + 3][1] for j in range(3) if a[j][1]) / n
    rnd, m = random.Random(42), dif(sem)
    o = sorted(x for x in (dif([sem[rnd.randrange(len(sem))] for _ in sem]) for _ in range(n_boot)) if x is not None)
    a, b = o[int(.025 * len(o))], o[int(.975 * len(o)) - 1]
    print(f"  {'DECIDE excesso - excesso do controle':<46} n={len(ev):>5} x {len(ct)} media {m:+7.3f}% IC95 [{a:+7.3f}, {b:+7.3f}]")
    return m, a, b


def relatorio():
    rank = rank_total()
    L.K.clear(); L.K.update(precos())
    ev, ct = eventos()
    te, tc = trades(ev, rank), trades(ct, rank)
    print(f"pares {len(pares())} | eventos {len(ev)} -> {len(te)} trades em {len({t['ent']//(7*DIA) for t in te})} semanas | controles {len(ct)} -> {len(tc)} trades")
    if len(te) < 30:
        print("DECISAO: SEM AMOSTRA"); return
    a = boot(te, "liq", "DECIDE liquido"); b = boot(te, "exc", "DECIDE excesso sobre vender o top 20"); c = boot_controle(te, tc)
    med = lambda x: sum(t["liq"] for t in x) / len(x) if x else float("nan")
    p1, p2 = [t for t in te if t["ent"] < T_MEIO], [t for t in te if t["ent"] >= T_MEIO]
    print(f"  liquido 2021-23 {med(p1):+.3f}% (n={len(p1)}) | 2024-26 {med(p2):+.3f}% (n={len(p2)})")
    crit = [a[1] > 0, b[1] > 0, c[1] > 0, med(p1) > 0 and med(p2) > 0]
    print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA")
    print("descritivos (nao decidem):")
    boot(tc, "liq", "controle liquido"); boot(tc, "exc", "controle excesso"); boot(te, "dpl", "excesso - placebo -720h")
    for rot, hs in (("saida em 24h", 24), ("saida em 7 dias", 168)):
        x = trades(ev, rank, hs); boot(x, "liq", rot + " liq"); boot(x, "exc", rot + " excesso")
    for rot, kw in (("rel >= 5", dict(rel_min=5.0)), ("alta >= 15%", dict(alta=.15))):
        x = trades(eventos(**kw)[0], rank); boot(x, "liq", rot + " liq"); boot(x, "exc", rot + " excesso")
    for ano in range(2021, 2027):
        x = [t for t in te if ms(ano, 1) <= t["ent"] < ms(ano + 1, 1)]; print(f"    {ano}: n={len(x)} liq {med(x):+.2f}%")
    xs = sorted(te, key=lambda t: t["liq"]); boot(xs[:-3], "liq", "sem os 3 maiores liq")
    print(f"  mediana {xs[len(xs)//2]['liq']:+.3f}% | positivos {sum(t['liq']>0 for t in xs)}/{len(xs)}")
    for t in xs[:3] + xs[-3:]:
        print(f"    {t['s']:<14} {datetime.fromtimestamp(t['ent']/1000, timezone.utc):%Y-%m-%d} alta {100*t['alta']:.0f}% ret {t['r']:+.2f}% liq {t['liq']:+.2f}%")


if __name__ == "__main__":
    t = time.time(); {"baixar": baixar, "baixar_perp": baixar_perp, "relatorio": relatorio}[sys.argv[1]](); print(f"[{time.time()-t:.0f}s]", file=sys.stderr)
