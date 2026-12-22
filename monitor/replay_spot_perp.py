"""
Estudo 173 (22/12/2026) -- quem puxou o movimento: o mercado a vista ou o perpetuo.
PRE-REGISTRADO antes de baixar qualquer candle de spot ou de olhar retorno. Tentativa unica.

MECANISMO (tese comum de trader, nunca testada aqui): quem compra a mercado no spot paga o
token inteiro, sem alavancagem -- e demanda real, e o movimento tende a continuar. Um movimento
puxado por compra (ou venda) agressora alavancada no perpetuo tende a devolver quando essas
posicoes fecham. Os estudos 68/69 olharam o delta acumulado so do perpetuo, como padrao grafico;
aqui a medida e a diferenca entre o fluxo agressor do spot e o do perpetuo da mesma moeda.

DADO: candles diarios mensais do data.binance.vision, spot e perpetuo USDT-M (quote_volume e
taker_buy_quote_volume). Par spot: o mesmo nome, ou sem o prefixo 1000000/1000/1M
(1000PEPEUSDT -> PEPEUSDT); o primeiro que tiver arquivo.
UNIVERSO: o do 169 (a cada dia, os 20 perpetuos USDT-M cripto de maior volume nos 30 dias
anteriores, deslistados inclusive; cache_vision/livro_ranking.json), so os que tem par spot.

FLUXO DO DIA d em cada mercado: f = (2 x taker_buy_quote - quote_volume) / quote_volume.
DIFERENCA: dif(d) = f_spot(d) - f_perp(d).
DIA DE EVENTO: o par esta no top 20 do dia d e |r(d)| >= 2 x desvio-padrao dos retornos
diarios d-30..d-1 (minimo 25), com r(d) = fechamento/abertura - 1 do perpetuo no dia d (UTC).
QUEM PUXOU: dif(d) >= percentil 80 de dif em d-60..d-1 do proprio par (minimo 40 dias) =
"spot puxou"; <= percentil 20 = "perpetuo puxou"; no meio, sem trade.
OPERACAO: spot puxou -> segue o movimento (lado = sinal de r(d)); perpetuo puxou -> contra
(lado = -sinal de r(d)). Entra em d+1 01:00 UTC (perp 1h), sai 72 h depois. Um trade aberto
por par. Custo de 0.18% e funding real.
MEDIDAS: liq = lado x retorno - 0.18% - lado x funding. excesso = lado x (retorno - media dos
outros pares do top 20 do dia d nas mesmas horas). placebo = o mesmo trade 720 h antes.
AMOSTRA: entradas de 01/03/2023 com saida antes de 01/12/2026. n < 30 = SEM AMOSTRA.
CRITERIO (bootstrap por semana de entrada, 5000, IC95, semente 42): PASSA se
  1) liq com IC95 inteiro > 0;
  2) excesso com IC95 inteiro > 0;
  3) excesso - excesso do placebo com IC95 inteiro > 0;
  4) liq medio > 0 em 2023-24 e em 2025-26.
DESCRITIVOS (nao decidem): so "spot puxou" e so "perpetuo puxou"; dias de alta x de queda;
saida em 24 h e em 7 dias; evento com 1.5 desvio; BTC+ETH x resto; mediana e pior trade.

Uso (de dentro de monitor/):
    python replay_spot_perp.py baixar
    python replay_spot_perp.py relatorio
"""
import json, os, random, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from statistics import pstdev

import replay_deslistagem as D
import replay_livro as L

H, DIA = D.H, D.DIA
T_ENT0 = int(datetime(2023, 3, 1, tzinfo=timezone.utc).timestamp() * 1000)
T_FIM = L.T_FIM
T_METADE = int(datetime(2025, 1, 1, tzinfo=timezone.utc).timestamp() * 1000)
DIR_K = os.path.join(D.DIR_VISION, "k1d_spot_perp")
MESES = [f"{a}-{m:02d}" for a in range(2022, 2027) for m in range(1, 13) if "2022-11" <= f"{a}-{m:02d}" <= "2026-11"]


def mes_1d(mercado, sym, mes):
    raw = D._get(f"{D.VISION}/{mercado}/monthly/klines/{sym}/1d/{sym}-1d-{mes}.zip")
    if not raw:
        return {}
    return {D._ms(r[0]) // DIA * DIA: [float(r[1]), float(r[4]), float(r[7]), float(r[10])] for r in D._csv_zip(raw)}


def candidatos_spot(s):
    out = [s]
    for p in ("1000000", "1000", "1M"):
        if s.startswith(p):
            out.append(s[len(p):])
    return out


def baixar_par(s):
    fp = os.path.join(DIR_K, f"{s}.json")
    if os.path.exists(fp):
        return s, "cache"
    perp, spot, nome = {}, {}, None
    for mes in MESES:
        perp.update(mes_1d("futures/um", s, mes))
    for c in candidatos_spot(s):
        for mes in MESES:
            spot.update(mes_1d("spot", c, mes))
        if spot:
            nome = c
            break
    json.dump({"spot_nome": nome, "perp": perp, "spot": spot}, open(fp, "w"))
    return s, f"perp {len(perp)} dias | spot {nome} {len(spot)} dias"


def baixar():
    os.makedirs(DIR_K, exist_ok=True)
    pares = sorted({x for v in L.ranking().values() for x in v})
    print("pares", len(pares), flush=True)
    with ThreadPoolExecutor(6) as ex:
        for i, (s, msg) in enumerate(ex.map(baixar_par, pares)):
            print(f"  [{i+1}/{len(pares)}] {s}: {msg}", flush=True)


def carregar(s):
    x = json.load(open(os.path.join(DIR_K, f"{s}.json")))
    return {int(k): v for k, v in x["perp"].items()}, {int(k): v for k, v in x["spot"].items()}


def fluxo(c):
    return (2 * c[3] - c[2]) / c[2] if c[2] > 0 else None


def pct(xs, q):
    xs = sorted(xs)
    return xs[int(q * (len(xs) - 1))]


def trades(rank, k_sigma=2.0, horas=72, filtro=None):
    eventos = []
    pares = sorted({x for v in rank.values() for x in v})
    for s in pares:
        perp, spot = carregar(s)
        if not spot:
            continue
        dif, ret = {}, {}
        for d, c in perp.items():
            if c[0] > 0:
                ret[d] = c[1] / c[0] - 1
            if d in spot:
                fp_, fs = fluxo(c), fluxo(spot[d])
                if fp_ is not None and fs is not None:
                    dif[d] = fs - fp_
        for d in sorted(ret):
            if s not in rank.get(d, ()) or d not in dif:
                continue
            hist = [ret[d - i * DIA] for i in range(1, 31) if d - i * DIA in ret]
            base = [dif[d - i * DIA] for i in range(1, 61) if d - i * DIA in dif]
            if len(hist) < 25 or len(base) < 40:
                continue
            sd = pstdev(hist)
            if sd == 0 or abs(ret[d]) < k_sigma * sd:
                continue
            sinal = 1 if ret[d] > 0 else -1
            if dif[d] >= pct(base, 0.80):
                quem, lado = "spot", sinal
            elif dif[d] <= pct(base, 0.20):
                quem, lado = "perp", -sinal
            else:
                continue
            eventos.append((d, s, quem, lado, sinal))
    out, fim = [], defaultdict(int)
    for d, s, quem, lado, sinal in sorted(eventos):
        ent = d + DIA + H
        sai = ent + horas * H
        if ent < T_ENT0 or sai >= T_FIM or ent < fim[s]:
            continue
        if filtro and not filtro(quem, sinal, s):
            continue
        r, bm = L.ret(s, ent, sai), L.bench(s, ent, sai, rank)
        if r is None or bm is None:
            continue
        f = 100 * D.funding(s, ent, sai)
        pe, pbm = L.ret(s, ent - 720 * H, sai - 720 * H), L.bench(s, ent - 720 * H, sai - 720 * H, rank)
        exc = lado * (r - bm)
        out.append({"s": s, "ent": ent, "quem": quem, "sinal": sinal, "lado": lado, "r": r,
                    "liq": lado * r - .18 - lado * f, "exc": exc,
                    "dpl": None if pe is None or pbm is None else exc - lado * (pe - pbm)})
        fim[s] = sai
    return out


def boot(ts, chave, rot):
    g = defaultdict(list)
    for t in ts:
        if t[chave] is not None:
            g[t["ent"] // (7 * DIA)].append(t[chave])
    gs = list(g.values())
    n = sum(len(v) for v in gs)
    if n == 0:
        print(f"  {rot:<42} n=0"); return None
    m = sum(map(sum, gs)) / n
    rnd = random.Random(42)
    o = []
    for _ in range(5000):
        am = [gs[rnd.randrange(len(gs))] for _ in gs]
        o.append(sum(map(sum, am)) / sum(map(len, am)))
    o.sort()
    print(f"  {rot:<42} n={n:>5} media {m:+7.3f}% IC95 [{o[125]:+7.3f}, {o[4874]:+7.3f}]")
    return o[125], o[4874]


def relatorio():
    rank = L.ranking()
    ts = trades(rank)
    sem = sum(1 for f in os.listdir(DIR_K) if not json.load(open(os.path.join(DIR_K, f)))["spot"])
    print(f"trades {len(ts)} | pares baixados {len(os.listdir(DIR_K))} (sem spot: {sem})")
    a = boot(ts, "liq", "DECIDE liquido")
    b = boot(ts, "exc", "DECIDE excesso sobre o top 20")
    c = boot(ts, "dpl", "DECIDE excesso - placebo -720h")
    h1 = [t["liq"] for t in ts if t["ent"] < T_METADE]
    h2 = [t["liq"] for t in ts if t["ent"] >= T_METADE]
    m1 = sum(h1) / len(h1) if h1 else float("nan")
    m2 = sum(h2) / len(h2) if h2 else float("nan")
    print(f"  2023-24 liq medio {m1:+.3f}% (n={len(h1)}) | 2025-26 liq medio {m2:+.3f}% (n={len(h2)})")
    if ts:
        xs = sorted(t["liq"] for t in ts)
        print(f"  mediana {xs[len(xs)//2]:+.3f}% | positivos {sum(v>0 for v in xs)}/{len(xs)} | pior {xs[0]:+.2f} | melhor {xs[-1]:+.2f}")
        for t in sorted(ts, key=lambda t: t["liq"])[:3] + sorted(ts, key=lambda t: t["liq"])[-2:]:
            print(f"    {t['s']:<14} {datetime.fromtimestamp(t['ent']/1000, timezone.utc):%Y-%m-%d %H:%M} {t['quem']} lado {t['lado']:+d} ret {t['r']:+.2f}% liq {t['liq']:+.2f}%")
    crit = [bool(a and a[0] > 0), bool(b and b[0] > 0), bool(c and c[0] > 0), m1 > 0 and m2 > 0]
    print("criterios:", crit, "\nDECISAO:", "SEM AMOSTRA" if len(ts) < 30 else ("PASSA" if all(crit) else "NAO PASSA"))
    print("descritivos (nao decidem):")
    for rot, x in [("so spot puxou", [t for t in ts if t["quem"] == "spot"]),
                   ("so perpetuo puxou", [t for t in ts if t["quem"] == "perp"]),
                   ("dias de alta", [t for t in ts if t["sinal"] == 1]),
                   ("dias de queda", [t for t in ts if t["sinal"] == -1]),
                   ("BTC+ETH", [t for t in ts if t["s"] in ("BTCUSDT", "ETHUSDT")]),
                   ("resto", [t for t in ts if t["s"] not in ("BTCUSDT", "ETHUSDT")])]:
        boot(x, "liq", rot + " liq"); boot(x, "exc", rot + " excesso")
    for rot, kw in [("saida em 24h", dict(horas=24)), ("saida em 7 dias", dict(horas=168)), ("evento 1.5 desvio", dict(k_sigma=1.5))]:
        x = trades(rank, **kw)
        boot(x, "liq", rot + " liq"); boot(x, "exc", rot + " excesso")


if __name__ == "__main__":
    {"baixar": baixar, "relatorio": relatorio}[sys.argv[1]]()
