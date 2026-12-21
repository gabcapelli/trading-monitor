"""
Estudo 160 (21/12/2026) -- rebalanceamento diario dos ETFs alavancados de cripto: operar a
favor do movimento do dia na ultima hora da bolsa de Nova York. PRE-REGISTRADO antes de
olhar qualquer resultado depois da entrada. Tentativa unica.

MECANISMO: um fundo 2x (BITX, ETHU, SOLT, XXRP) precisa voltar a 2x todo dia no fechamento.
Se o ativo sobe r desde o fechamento anterior, ele compra 2*PL*r; se cai, vende o mesmo. Os
inversos -2x operam no MESMO sentido (6*PL*r). O fluxo e forcado, proporcional ao
movimento e concentrado antes das 16:00 de NY.

OPERACAO (perp da Binance, BTC, ETH, SOL, XRP; so pregao cheio da NYSE):
- r = preco as 15:00 NY / preco as 16:00 NY do pregao anterior - 1 (inclui o fim de semana).
- |r| >= 3%: entra as 15:00 NY na direcao de r; sai as 16:00 NY. Sem stop (1 hora).
- Custo 0.18% ida e volta (igual ao 77) + funding real.
AMOSTRA (com fundo): BTC desde 01/01/2024 (em 2023 o BITX era pequeno), ETH desde
01/07/2024, SOL desde 01/04/2025, XRP desde 01/05/2025; ate 30/11/2026.
PLACEBO (sem fundo 2x nos EUA): 01/2021 ate BTC 31/05/2023, ETH 30/04/2024, SOL 28/02/2025,
XRP 31/03/2025. Mesma regra.
CRITERIO (bootstrap por SEMANA, IC95, 5000): PASSA se (a) liq > 0 com IC95 inteiro acima de
zero, (b) bruto com fundo - bruto sem fundo com IC95 acima de zero, (c) liq medio > 0 em
BTC e em ETH. < 200 trades: SEM AMOSTRA.
DESCRITIVOS: por moeda, por lado, por ano, |r| >= 5%, e a devolucao das 16h as 20h de NY.

Uso: python replay_etf_alavancado.py eventos | relatorio
"""
import random, sys, time
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo
import replay_deslistagem as D

NY, H, LIM, CUSTO = ZoneInfo("America/New_York"), D.H, .03, .18
COM = {"BTCUSDT": date(2024, 1, 1), "ETHUSDT": date(2024, 7, 1), "SOLUSDT": date(2025, 4, 1), "XRPUSDT": date(2025, 5, 1)}
SEM_ATE = {"BTCUSDT": date(2023, 5, 31), "ETHUSDT": date(2024, 4, 30), "SOLUSDT": date(2025, 2, 28), "XRPUSDT": date(2025, 3, 31)}
FIM = date(2026, 11, 30)
FERIADOS = set("""2021-01-01 2021-01-18 2021-02-15 2021-04-02 2021-05-31 2021-07-05 2021-09-06 2021-11-25 2021-12-24
2022-01-17 2022-02-21 2022-04-15 2022-05-30 2022-06-20 2022-07-04 2022-09-05 2022-11-24 2022-12-26
2023-01-02 2023-01-16 2023-02-20 2023-04-07 2023-05-29 2023-06-19 2023-07-04 2023-09-04 2023-11-23 2023-12-25
2024-01-01 2024-01-15 2024-02-19 2024-03-29 2024-05-27 2024-06-19 2024-07-04 2024-09-02 2024-11-28 2024-12-25
2025-01-01 2025-01-09 2025-01-20 2025-02-17 2025-04-18 2025-05-26 2025-06-19 2025-07-04 2025-09-01 2025-11-27 2025-12-25
2026-01-01 2026-01-19 2026-02-16 2026-04-03 2026-05-25 2026-06-19 2026-07-03 2026-09-07 2026-11-26""".split())
MEIO = set("""2021-11-26 2022-11-25 2023-07-03 2023-11-24 2024-07-03 2024-11-29 2024-12-24 2025-07-03 2025-11-28 2025-12-24 2026-11-27""".split())


def ms(d, h):
    return int(datetime(d.year, d.month, d.day, h, tzinfo=NY).timestamp() * 1000)


def eventos(precos):
    ev = []
    dias = [date(2021, 1, 4) + timedelta(i) for i in range((FIM - date(2021, 1, 4)).days + 1)]
    dias = [d for d in dias if d.weekday() < 5 and str(d) not in FERIADOS]
    for s, k in precos.items():
        for a, d in zip(dias, dias[1:]):
            g = "com" if d >= COM[s] else "sem" if d <= SEM_ATE[s] else None
            if not g or str(d) in MEIO:
                continue
            x, y = k.get(ms(a, 13 if str(a) in MEIO else 16)), k.get(ms(d, 15))
            if x and y and abs(y[0] / x[0] - 1) >= LIM:
                r = y[0] / x[0] - 1
                ev.append({"sym": s, "d": d, "ent": ms(d, 15), "r": 100 * r, "lado": 1 if r > 0 else -1, "g": g})
    return ev


def boot(q, c):
    g = defaultdict(list)
    for t in q:
        g[t["d"].isocalendar()[:2]].append(t[c])
    g, rng = list(g.values()), random.Random(42)
    if len(g) < 5:
        return float("nan"), [float("nan")] * 5000, len(g)
    out = []
    for _ in range(5000):
        a = rng.choices(g, k=len(g)); out.append(sum(map(sum, a)) / sum(map(len, a)))
    return sum(map(sum, g)) / sum(map(len, g)), out, len(g)


def ic(rot, q, c):
    m, o, n = boot(q, c); o = sorted(o)
    print(f"  {rot:<40} n={len(q):>4} semanas={n:>3} media {m:+.3f}% IC95 [{o[125]:+.3f}, {o[4874]:+.3f}]")
    return o[125]


def relatorio(ev, precos):
    tr = []
    for e in ev:
        k = precos[e["sym"]]; p, q, z = k[e["ent"]], k.get(e["ent"] + H), k.get(e["ent"] + 5 * H)
        if not q or not z:
            continue
        b = e["lado"] * 100 * (q[0] / p[0] - 1)
        f = e["lado"] * 100 * D.funding(e["sym"], e["ent"], e["ent"] + H)
        tr.append({**e, "bruto": b, "liq": b - CUSTO - f, "volta": -e["lado"] * 100 * (z[0] / q[0] - 1)})
    com, sem = [t for t in tr if t["g"] == "com"], [t for t in tr if t["g"] == "sem"]
    a = ic("DECIDE liquido, com fundo", com, "liq")
    ic("bruto, com fundo", com, "bruto"); ic("bruto, sem fundo (placebo)", sem, "bruto")
    (m1, o1, _), (m2, o2, _) = boot(com, "bruto"), boot(sem, "bruto")
    random.Random(1).shuffle(o2)
    dif = sorted(x - y for x, y in zip(o1, o2)); print(f"  DECIDE bruto com - sem fundo: {m1-m2:+.3f}% IC95 [{dif[125]:+.3f}, {dif[4874]:+.3f}]")
    for s in COM:
        ic(f"{s} liq", [t for t in com if t["sym"] == s], "liq")
    for r, f in (("compras", lambda t: t["lado"] > 0), ("vendas", lambda t: t["lado"] < 0), ("|r| >= 5%", lambda t: abs(t["r"]) >= 5),
                 ("2024", lambda t: t["d"].year == 2024), ("2025", lambda t: t["d"].year == 2025), ("2026", lambda t: t["d"].year == 2026)):
        ic(f"{r}: bruto (desc.)", [t for t in com if f(t)], "bruto")
    ic("devolucao 16h-20h, bruto (desc.)", com, "volta")
    x = sorted(t["liq"] for t in com)
    print(f"  mediana liq {x[len(x)//2]:+.3f}% | positivos {sum(v>0 for v in x)}/{len(x)} | pior {x[0]:+.2f} | melhor {x[-1]:+.2f}")
    for t in sorted(com, key=lambda t: t["liq"])[:3] + sorted(com, key=lambda t: -t["liq"])[:3]:
        print("   ", t["d"], t["sym"], f"r {t['r']:+.1f} bruto {t['bruto']:+.2f}")
    md = lambda s: (lambda q: sum(q) / len(q))([t["liq"] for t in com if t["sym"] == s])
    c = [a > 0, dif[125] > 0, md("BTCUSDT") > 0 and md("ETHUSDT") > 0]
    print("criterios:", c, "\nDECISAO:", "SEM AMOSTRA" if len(com) < 200 else "PASSA" if all(c) else "NAO PASSA")


if __name__ == "__main__":
    meses = [f"{a}-{m:02d}" for a in range(2021, 2027) for m in range(1, 13) if (a, m) <= (2026, 11)]
    precos = {}
    for s in COM:
        precos[s] = {}
        for m in meses:
            precos[s].update(D.klines_mes("futures/um", s, m))
        precos[s].update({t: v for t, v in D.klines_mes("futures/um", s, "2020-12").items()})
    ev = eventos(precos)
    if "relatorio" in sys.argv:
        relatorio(ev, precos)
    else:
        print(len(ev), sorted(Counter((e["g"], e["sym"]) for e in ev).items()))
        print("semanas com fundo", len({e["d"].isocalendar()[:2] for e in ev if e["g"] == "com"}), "compras", sum(e["lado"] > 0 for e in ev if e["g"] == "com"))
        print("faltas de 1h por moeda", {s: sum((t + H) not in k for t in k) for s, k in precos.items()})
