"""Auditoria do estudo 179 (descritiva, depois do resultado): nada aqui muda a regra nem a decisao."""
import random, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import dados_diarios as DD, replay_deslistagem as D, replay_maxima_forca as M
from replay_maxima_forca import DIA, K, HIST, dt, ms
from replay_spot_perp_2020 import boot
H = D.H
M.carregar()
ev, _ = M.ev179(); ts = []
for e in ev:
    t = M.trade(e["s"], e["d"], 14, 1, .5)
    c = [x["exc"] for y in e["ctrl"] for x in [M.trade(y["s"], y["d"], 14, 1, .5)] if x]
    ts.append({**t, "d": e["d"], "ctrl": len(c), "dpl": t["exc"] - sum(c) / len(c) if len(c) >= 5 else None, "sinal_r": e["r"], "mx": HIST[e["s"]]["max"][e["d"]]})
M.com_funding(ts)
def bmes(x, k, rot):
    g = defaultdict(list)
    for t in x:
        if t[k] is not None: g[dt(t["ent"], "%Y-%m")].append(t[k])
    gs, r = list(g.values()), random.Random(42); o = []
    for _ in range(5000):
        a = [gs[r.randrange(len(gs))] for _ in gs]; o.append(sum(map(sum, a)) / sum(map(len, a)))
    o.sort(); print(f"  {rot:<46} meses={len(gs)} media {sum(map(sum,gs))/sum(map(len,gs)):+.2f}% IC95 [{o[125]:+.2f}, {o[4874]:+.2f}] IC99 [{o[25]:+.2f}, {o[4974]:+.2f}]")
print("agrupado por MES"); [bmes(ts, k, k) for k in ("liq", "exc", "dpl")]
g = defaultdict(list); [g[dt(t["ent"], "%Y-%m")].append(t["liq"]) for t in ts]
top = sorted(g, key=lambda m: -sum(g[m]))[:3]; print("3 melhores meses", [(m, len(g[m]), round(sum(g[m]) / len(g[m]), 1)) for m in top])
r = [t for t in ts if dt(t["ent"], "%Y-%m") not in top]; [bmes(r, k, k + " sem os 3 melhores meses") for k in ("liq", "exc", "dpl")]
xs = sorted(ts, key=lambda t: -t["liq"])
for n in (5, 10, 20): print(f"  sem os {n} maiores: liq {sum(t['liq'] for t in xs[n:])/(len(xs)-n):+.2f}% exc {sum(t['exc'] for t in xs[n:])/(len(xs)-n):+.2f}%")
print("extremos conferidos com 1h"); 
def h1(t):
    s = D.klines("futures/um", t["s"], t["ent"], min(t["ent"] + 15 * DIA, ms(2026, 12) - 1)); return t, s
with ThreadPoolExecutor(8) as ex: hs = list(ex.map(h1, ts))
for n in (1, 6, 24):
    for t, s in hs:
        a, b = s.get(t["ent"] + n * H), s.get(t["ent"] + 14 * DIA)
        t[f"l{n}"] = 100 * (b[0] / a[0] - 1) - .5 + t["f"] if a and b else None
    boot(ts, f"l{n}", f"entrada {n}h depois, liq")
for t in xs[:10]:
    s = dict((id(a), b) for a, b in hs)[id(t)]; a, b = s.get(t["ent"]), s.get(t["ent"] + 14 * DIA)
    print(f"    {t['s']:<14}{dt(t['ent'])} diario {t['r']:+.1f}% | 1h {100*(b[0]/a[0]-1) if a and b else float('nan'):+.1f}% | sinal +{t['sinal_r']:.0f}% | max de {dt(t['mx'][1])}")
for t in ts: t["l_c1"] = t["liq"] - .5; t["l_c15"] = t["liq"] - 1
boot(ts, "l_c1", "custo 1.0%"); boot(ts, "l_c15", "custo 1.5%")
for a, b, rot in ((0, 5, "sinal <5%"), (5, 15, "sinal 5-15%"), (15, 1e9, "sinal >15%")): boot([t for t in ts if a <= t["sinal_r"] < b], "liq", rot)
for t, s in hs:
    a = s.get(t["ent"]); lo = min((v[2] for q, v in s.items() if t["ent"] <= q < t["ent"] + 14 * DIA), default=None); t["mae"] = 100 * (lo / a[0] - 1) if a and lo else None
m = sorted(t["mae"] for t in ts if t["mae"] is not None); print("pior ponto no caminho: mediana", round(m[len(m)//2], 1), "| p10", round(m[len(m)//10], 1))
def cart(maxp, fr):
    cap, pico, dd, ab, n = 1.0, 1.0, 0, [], 0; ano = {}
    rnd = random.Random(1); o = ts[:]; rnd.shuffle(o); o.sort(key=lambda t: t["ent"])
    for t in o + [{"ent": ms(2027, 1), "liq": None}]:
        for q in sorted([q for q in ab if q["ent"] + 14 * DIA <= t["ent"]], key=lambda q: q["ent"]):
            cap *= 1 + fr * max(q["liq"], -100) / 100; pico = max(pico, cap); dd = min(dd, cap / pico - 1); ab.remove(q); ano[dt(q["ent"], "%Y")] = cap
        if t["liq"] is not None and len(ab) < maxp: ab.append(t); n += 1
    print(f"  carteira ate {maxp} posicoes de {fr:.0%} do capital: {n} trades, capital final {cap:.2f}x, pior queda (so fechados) {dd:.0%} | {({k: round(v, 2) for k, v in ano.items()})}")
for p, f in ((2, .1), (5, .1), (10, .1)): cart(p, f)
