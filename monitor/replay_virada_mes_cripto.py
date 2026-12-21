"""
Estudo 164 (21/12/2026) -- virada do mes em BTC e ETH. PRE-REGISTRADO antes de olhar
qualquer retorno. Tentativa unica. Mesma regra do estudo 120 (B3, passou), em dias corridos.

MECANISMO: compras recorrentes (DCA) programadas para o dia 1o e salario que entra na
virada do mes; fundos e tesourarias que aportam no inicio do mes.
OPERACAO: compra no fechamento (00:00 UTC) do penultimo dia do mes; vende no fechamento do
3o dia do mes seguinte (4 dias). Preco: spot BTCUSDT/ETHUSDT da Binance, 09/2017 a 11/2026.
- `liq` = retorno - 0.18% - funding pago pelo comprado (perp, quando existe; antes de 09/2019
  e 11/2019 sem funding).
- `excesso` = retorno - 4 x retorno medio diario dos dias fora da janela (mesmo ativo).
Cada mes = media de BTC e ETH (um evento por mes).
CRITERIO (bootstrap por mes, IC95, 5000): PASSA se liq > 0 e excesso > 0 com IC95 inteiro
acima de zero E liq medio > 0 em 2017-2021 e em 2022-2026.
DESCRITIVOS: so BTC, so ETH, por ano, mediana, pior mes.

Uso: python replay_virada_mes_cripto.py
"""
import calendar, random
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import replay_deslistagem as D

DIA, ATIVOS = D.DIA, ("BTCUSDT", "ETHUSDT")
meses = [f"{a}-{m:02d}" for a in range(2017, 2027) for m in range(1, 13) if (2017, 8) <= (a, m) <= (2026, 11)]
with ThreadPoolExecutor(10) as ex:
    vs = list(ex.map(lambda a: (a, D.klines_mes("spot", *a)), [(s, m) for s in ATIVOS for m in meses]))
k = {s: {} for s in ATIVOS}
for (s, _), v in vs:
    k[s].update(v)
ms = lambda a, m, d: calendar.timegm((a, m, d, 0, 0, 0)) * 1000
ev, dentro = [], {s: set() for s in ATIVOS}
for a in range(2017, 2027):
    for m in range(1, 13):
        if not (2017, 9) <= (a, m) <= (2026, 10):
            continue
        n = calendar.monthrange(a, m)[1]
        ent = ms(a, m, n)                                   # fechamento do penultimo dia
        a2, m2 = (a + (m == 12), m % 12 + 1)
        sai = ms(a2, m2, 4)                                 # fechamento do 3o dia
        r = {}
        for s in ATIVOS:
            x, y = k[s].get(ent), k[s].get(sai)
            if x and y:
                f = D.funding(s, ent, sai) if ent >= ms(2019, 12, 1) else 0.0
                r[s] = (100 * (y[0] / x[0] - 1), 100 * f)
                for t in range(ent, sai, DIA):
                    dentro[s].add(t)
        if len(r) == 2:
            ev.append({"mes": f"{a}-{m:02d}", "r": r})
md = {}
for s in ATIVOS:
    d = [100 * (k[s][t + DIA][0] / k[s][t][0] - 1) for t in sorted(k[s]) if t % DIA == 0 and t + DIA in k[s] and t not in dentro[s]]
    md[s] = sum(d) / len(d)
for e in ev:
    for s in ATIVOS:
        b, f = e["r"][s]; e[s] = {"liq": b - .18 - f, "exc": b - 4 * md[s], "bruto": b}
    e["liq"], e["exc"] = (sum(e[s][c] for s in ATIVOS) / 2 for c in ("liq", "exc"))


def ic(rot, xs):
    rng = random.Random(42); n = len(xs)
    o = sorted(sum(rng.choices(xs, k=n)) / n for _ in range(5000))
    print(f"  {rot:<34} n={n:>3} media {sum(xs)/n:+6.2f}% IC95 [{o[125]:+6.2f}, {o[4874]:+6.2f}]")
    return o[125]


print(f"meses {len(ev)} ({ev[0]['mes']} a {ev[-1]['mes']}) | media diaria fora da janela: " + ", ".join(f"{s} {v:+.3f}%" for s, v in md.items()))
lo = [ic("DECIDE liquido", [e["liq"] for e in ev]), ic("DECIDE excesso", [e["exc"] for e in ev])]
h1, h2 = [e["liq"] for e in ev if e["mes"] < "2022"], [e["liq"] for e in ev if e["mes"] >= "2022"]
ic("2017-2021 liquido", h1); ic("2022-2026 liquido", h2)
for s in ATIVOS:
    ic(f"{s} liquido (desc.)", [e[s]["liq"] for e in ev]); ic(f"{s} excesso (desc.)", [e[s]["exc"] for e in ev])
for a in range(2017, 2027):
    q = [e["liq"] for e in ev if e["mes"][:4] == str(a)]
    if q:
        print(f"    {a}: n={len(q):>2} liq {sum(q)/len(q):+6.2f}% positivos {sum(v>0 for v in q)}")
x = sorted(e["liq"] for e in ev)
print(f"  mediana {x[len(x)//2]:+.2f}% | positivos {sum(v>0 for v in x)}/{len(x)} | pior {x[0]:+.1f} | melhor {x[-1]:+.1f}")
c = [lo[0] > 0, lo[1] > 0, sum(h1) / len(h1) > 0 and sum(h2) / len(h2) > 0]
print("criterios:", c, "\nDECISAO:", "PASSA" if all(c) else "NAO PASSA")
