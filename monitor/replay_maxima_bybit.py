"""
Estudo 192 (29/12/2026) -- REPETICAO do 179 em moedas que ele e o 182 nunca viram. PRE-REGISTRADO antes de olhar
qualquer retorno destes eventos; antes do registro so contei. Tentativa unica.

POR QUE: o 179 e o unico PASSA entre os ultimos ~40 estudos e pode ser sorte. A mesma regra, sem ajuste, em
outra corretora e em outras moedas.
DADO: todos os perpetuos USDT da Bybit, inclusive encerrados (dados_bybit.py), ate 28/12/2026.
EVENTOS: so quando a Binance NAO negociava a moeda naquele dia (nem a vista, nem perpetuo com >= 60 dias).
Fora ouro, acoes e outros nao-cripto, estaveis e moedas embrulhadas.
REGRA (a do 179): fechamento diario > maior fechamento da historia na Bybit (perpetuo + spot anterior), feito ha
>= 30 dias; >= 60 dias de perpetuo. Compra na abertura do dia seguinte, vende 14 dias depois, sem stop, custo
0.5% + funding real da Bybit. Encerrado no meio: ultimo fechamento.
MUDA SO O NECESSARIO: volume medio de 30 dias >= US$ 1 mi/dia, como no 182 (fora da Binance quase nada chega a 5 mi).
EXCESSO: contra a media de todos os perpetuos da Bybit elegiveis no dia (60 dias, 1 mi), sem a propria moeda.
CONTROLE: o do 179 (maxima de 30 dias, ainda <= 70% da maxima historica, alta do dia a +-5 pontos, +-15 dias),
tirado das mesmas moedas fora da Binance; ate 20 sorteados, >= 5 para contar.
CRITERIO (o do 182; bootstrap por semana, IC95): CONFIRMA se liquido e excesso - controle tiverem IC95 inteiro > 0.
NAO CONFIRMA se a media de um dos dois for <= 0. No meio: INCONCLUSIVO. n < 30 ou < 20 semanas: SEM AMOSTRA.
CONSEQUENCIA FIXADA ANTES: o papel do 179 segue com a mesma regra em qualquer caso; NAO CONFIRMA vira ressalva
escrita no registro. Retorno acima de 1000% e tratado como troca de contrato e sai.

Uso: python replay_maxima_bybit.py contar | relatorio
"""
import json, random, sys, time
from bisect import bisect_right
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import dados_bybit as Y, dados_diarios as DD, replay_portas as R
from replay_spot_perp_2020 import boot
B, DIA, dt, HOLD, VMIN = R.E.B, R.DIA, R.dt, 14, 1e6
K, VOL, T1 = {}, {}, 1798416000000                      # 28/12/2026


def binance():
    """{base: [(primeiro dia que bloqueia, ultimo dia)]}"""
    out = {}
    for s in DD.perpetuos():
        k = DD.ler("futures/um", s, "2026-11")
        if k: out.setdefault(B.base_do_ativo(s), []).append((min(k) + 60 * DIA, max(k)))
    for s in DD.spot_usdt():
        k = DD.ler("spot", s, "2026-11")
        if k: out.setdefault(B.base_do_ativo(s), []).append((min(k), max(k)))
    fim = max(z for v in out.values() for _, z in v)                 # vivo no fim do dado = vivo ate hoje
    return {b: [(a, z if z < fim - 3 * DIA else 9e15) for a, z in v] for b, v in out.items()}


def eventos():
    bn, ath, com = binance(), [], []
    for s, x in json.load(open(Y.ARQ)).items():
        b = B.base_do_ativo(s)
        if not x["k"] or x["tipo"] in NAO or s in R.P.OURO or b in B.STABLE or b in B.NAO_CRIPTO or b in FORA: continue
        k = K[s] = {int(d): v for d, v in x["k"].items() if int(d) <= T1}
        if not k: K.pop(s); continue
        dias = sorted(k); acc, v = 0.0, {}
        for d in range(dias[0], dias[-1] + DIA, DIA):
            v[d] = acc / 30; acc += k[d][2] if d in k else 0; acc -= k[d - 30 * DIA][2] if d - 30 * DIA in k else 0
        VOL[s] = {d for d in dias if d - dias[0] >= 60 * DIA and v[d] >= VMIN}
        sp = {int(d): c for d, c in x["spot"].items()}; comum = [d for d in dias[:10] if d in sp]
        ant = {d: c for d, c in sp.items() if d < dias[0]} if comum and all(.9 < sp[d] / k[d][1] < 1.1 for d in comum) else {}
        mx, qd = max(((c, d) for d, c in ant.items()), default=(0, 0)); livre = 0
        for d in dias:
            c = k[d][1]
            if d in VOL[s] and d - DIA in k and d + (HOLD + 1) * DIA <= T1:
                r = 100 * (c / k[d - DIA][1] - 1); fora = not any(a <= d <= z for a, z in bn.get(b, []))
                if c > mx:
                    if d - qd >= 30 * DIA and d >= livre and fora: ath.append({"s": s, "d": d, "r": r}); livre = d + HOLD * DIA
                elif fora and c <= .7 * mx and c > max((k[y][1] for y in range(d - 30 * DIA, d, DIA) if y in k), default=1e99): com.append({"s": s, "d": d, "r": r})
            if c > mx: mx, qd = c, d
    com.sort(key=lambda e: e["d"]); ds, rnd = [e["d"] for e in com], random.Random(42)
    ath.sort(key=lambda e: (e["d"], e["s"]))
    for e in ath:
        viz = [y for y in com[bisect_right(ds, e["d"] - 15 * DIA - 1):bisect_right(ds, e["d"] + 15 * DIA)] if abs(y["r"] - e["r"]) <= 5 and y["s"] != e["s"]]
        e["ctrl"] = rnd.sample(viz, min(20, len(viz)))
    return ath


NAO, FORA, MED = {"stock", "ETF", "commodity", "forex", "index", "xstocks", "tradfi"}, {"WBTC", "WBETH", "STETH", "BTC"}, {}


def ret(s, a):
    k, b = K[s], a + HOLD * DIA
    if a not in k: return None
    r = 100 * ((k[b][0] if b in k else k[max(d for d in k if d < b)][1]) / k[a][0] - 1)
    return r if r < 1000 else None


def exc(s, d):
    if d not in MED: MED[d] = {u: x for u in K if d in VOL[u] for x in [ret(u, d + DIA)] if x is not None}
    r, m = ret(s, d + DIA), [x for u, x in MED[d].items() if u != s]
    return (r, r - sum(m) / len(m)) if r is not None and len(m) >= 10 else (None, None)


def funding(s, a):
    soma, fim = 0.0, a + HOLD * DIA - 1
    while True:
        v = R.E.get(f"{Y.API}funding/history?category=linear&symbol={s}&startTime={a}&endTime={fim}&limit=200", passo=.02)["result"]["list"]
        soma += sum(float(x["fundingRate"]) for x in v)
        if len(v) < 200: return 100 * soma
        fim = min(int(x["fundingRateTimestamp"]) for x in v) - 1


def contar(ev):
    print(f"192: {len(ev)} eventos, {len({e['s'] for e in ev})} moedas, {len({e['d'] // (7 * DIA) for e in ev})} semanas, com >= 5 controles {sum(len(e['ctrl']) >= 5 for e in ev)} | {dict(sorted(Counter(dt(e['d'], '%Y') for e in ev).items()))}")


def relatorio(ev):
    contar(ev); ts = []
    for e in ev:
        r, x = exc(e["s"], e["d"])
        if r is None: continue
        c = [y for q in e["ctrl"] for y in [exc(q["s"], q["d"])[1]] if y is not None]
        ts.append({"s": e["s"], "ent": e["d"] + DIA, "r": r, "exc": x, "dpl": x - sum(c) / len(c) if len(c) >= 5 else None})
    if len(ts) < 30 or len({t["ent"] // (7 * DIA) for t in ts}) < 20: print("DECISAO: SEM AMOSTRA"); return
    with ThreadPoolExecutor(12) as ex:
        for t, f in zip(ts, ex.map(lambda t: funding(t["s"], t["ent"]), ts)): t["f"] = -f; t["liq"] = t["r"] - .5 - f
    a = boot(ts, "liq", "DECIDE liquido"); c = boot(ts, "dpl", "DECIDE excesso - controle")
    print("DECISAO:", "CONFIRMA" if a[1] > 0 and c[1] > 0 else "NAO CONFIRMA" if a[0] <= 0 or c[0] <= 0 else "INCONCLUSIVO", "\ndescritivos (nao decidem):")
    boot(ts, "exc", "excesso"); boot(ts, "f", "funding"); med = lambda x, k="liq": sum(t[k] for t in x) / len(x)
    print("   ", " | ".join(f"{y}: n={len(x)} liq {med(x):+.1f} exc {med(x, 'exc'):+.1f}" for y in range(2020, 2027) for x in [[t for t in ts if dt(t["ent"], "%Y") == str(y)]] if x))
    xs = sorted(ts, key=lambda t: t["liq"]); boot(xs[:-3], "liq", "sem os 3 maiores")
    print(f"  mediana {xs[len(xs) // 2]['liq']:+.2f}% | positivos {sum(t['liq'] > 0 for t in xs)}/{len(xs)}")
    print("   ", "; ".join(f"{t['s']} {dt(t['ent'])} {t['liq']:+.0f}%" for t in xs[:4] + xs[-6:]))


if __name__ == "__main__":
    ev = eventos(); {"contar": contar, "relatorio": relatorio}[sys.argv[1]](ev)
