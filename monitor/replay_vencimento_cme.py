"""
Estudo 168 (22/12/2026) -- vencimento mensal dos futuros de bitcoin da CME, reversao da
janela do indice de liquidacao. PRE-REGISTRADO antes de olhar qualquer preco. Tentativa unica.

MECANISMO: o futuro mensal da CME liquida em dinheiro pelo CME CF Bitcoin Reference Rate
(BRR), calculado com as negociacoes das 15:00 as 16:00 de Londres no dia do vencimento.
Quem desmonta posicao de base (vendido na CME, comprado no spot) vende spot nessa hora para
casar com a liquidacao, e quem tem interesse no preco de liquidacao pode empurrar o indice.
Depois das 16:00 a pressao acaba e o preco volta.
VENCIMENTO: ultima sexta-feira do mes; se for Sexta-feira Santa ou 25/12, o dia util anterior.
Primeiro vencimento 26/01/2018, ultimo 27/11/2026 (o de 12/2026 ainda nao aconteceu).
OPERACAO: r_janela = retorno das 15:00 as 16:00 de Londres (velas de 1h; Londres esta em hora
cheia de UTC, com horario de verao do ultimo domingo de marco ao ultimo de outubro).
Na abertura das 16:00 de Londres, opera CONTRA o sinal de r_janela (vende se subiu, compra se
caiu) e sai 4h depois. Preco: spot BTCUSDT 1h da Binance. Custo de 0.18% e funding do perp
BTCUSDT no periodo (desde 10/2019; antes, 0).
PLACEBO: a mesma regra, nas mesmas horas de Londres, em todas as outras sextas-feiras.
CRITERIO (bootstrap 5000 por evento, IC95, semente 42): PASSA se
  1) liquido do vencimento com IC95 inteiro > 0;
  2) liquido do vencimento - liquido do placebo com IC95 > 0;
  3) liquido medio > 0 em 2018-2021 e em 2022-2026.
DESCRITIVOS (nao decidem): saida em 1h e 24h, so vencimentos trimestrais (mar/jun/set/dez),
|r_janela| >= 0.5%, ETH (futuro de ether da CME desde 02/2021, BRR do ether na mesma janela),
mediana, pior trade, por ano.

Uso: python replay_vencimento_cme.py
"""
import calendar, random
from datetime import date, datetime, timedelta, timezone
import replay_deslistagem as D

H = D.H


def ultimo_domingo(a, m):
    d = date(a, m, calendar.monthrange(a, m)[1])
    return d - timedelta(days=(d.weekday() + 1) % 7)


def pascoa(a):
    """Domingo de Pascoa (algoritmo anonimo gregoriano, Meeus)."""
    a_ = a; aa = a_ % 19; bb, cc = divmod(a_, 100); d_, e_ = divmod(bb, 4)
    f = (bb + 8) // 25; g = (bb - f + 1) // 3; h = (19 * aa + bb - d_ - g + 15) % 30
    i, k = divmod(cc, 4); l = (32 + 2 * e_ + 2 * i - h - k) % 7; mm = (aa + 11 * h + 22 * l) // 451
    mes = (h + l - 7 * mm + 114) // 31; dia = (h + l - 7 * mm + 114) % 31 + 1
    return date(a_, mes, dia)


def londres_utc(d, hora):
    """ms UTC da hora cheia `hora` de Londres no dia d."""
    bst = ultimo_domingo(d.year, 3) <= d < ultimo_domingo(d.year, 10)
    return calendar.timegm((d.year, d.month, d.day, hora - (1 if bst else 0), 0, 0)) * 1000


def vencimento(a, m):
    d = date(a, m, calendar.monthrange(a, m)[1])
    while d.weekday() != 4:
        d -= timedelta(days=1)
    while d == pascoa(a) - timedelta(days=2) or (d.month == 12 and d.day == 25) or d.weekday() >= 5:
        d -= timedelta(days=1)
    return d


VENC = [vencimento(a, m) for a in range(2018, 2027) for m in range(1, 13) if (2018, 1) <= (a, m) <= (2026, 11)]
SET_VENC = set(VENC)
sextas = []
d = date(2018, 1, 5)
while d <= date(2026, 11, 27):
    if d not in SET_VENC and (d + timedelta(days=-1)) not in SET_VENC:
        sextas.append(d)
    d += timedelta(days=7)

meses = sorted({f"{a}-{m:02d}" for a in range(2018, 2027) for m in range(1, 13) if (2017, 12) <= (a, m) <= (2026, 12)})
K = {}
for s in ("BTCUSDT", "ETHUSDT"):
    K[s] = {}
    for mm in meses:
        K[s].update(D.klines_mes("spot", s, mm))
PERP0 = calendar.timegm((2019, 10, 1, 0, 0, 0)) * 1000


def trade(s, d, horas):
    k = K[s]
    t15, t16 = londres_utc(d, 15), londres_utc(d, 16)
    sai = t16 + horas * H
    if not all(t in k for t in (t15, t16, sai)):
        return None
    rj = 100 * (k[t16][0] / k[t15][0] - 1)
    if rj == 0:
        return None
    lado = -1 if rj > 0 else 1
    b = 100 * (k[sai][0] / k[t16][0] - 1)
    f = 100 * D.funding(s, t16, sai) if t16 >= PERP0 else 0.0
    return {"d": d, "rj": rj, "liq": lado * b - .18 - lado * f, "bruto": lado * b}


def ic(rot, xs, rng_seed=42):
    rng = random.Random(rng_seed); n = len(xs)
    o = sorted(sum(rng.choices(xs, k=n)) / n for _ in range(5000))
    print(f"  {rot:<40} n={n:>3} media {sum(xs)/n:+6.3f}% IC95 [{o[125]:+6.3f}, {o[4874]:+6.3f}]")
    return o[125]


def dif(rot, a, b):
    rng = random.Random(42)
    o = sorted(sum(rng.choices(a, k=len(a))) / len(a) - sum(rng.choices(b, k=len(b))) / len(b) for _ in range(5000))
    print(f"  {rot:<40}       media {sum(a)/len(a)-sum(b)/len(b):+6.3f}% IC95 [{o[125]:+6.3f}, {o[4874]:+6.3f}]")
    return o[125]


ev = [x for x in (trade("BTCUSDT", d, 4) for d in VENC) if x]
pl = [x for x in (trade("BTCUSDT", d, 4) for d in sextas) if x]
print(f"vencimentos {len(ev)} de {len(VENC)} ({ev[0]['d']} a {ev[-1]['d']}) | sextas placebo {len(pl)}")
print(f"  |r_janela| medio: vencimento {sum(abs(x['rj']) for x in ev)/len(ev):.3f}% | placebo {sum(abs(x['rj']) for x in pl)/len(pl):.3f}%")
c1 = ic("DECIDE liquido BTC 4h", [x["liq"] for x in ev])
ic("bruto BTC 4h (desc.)", [x["bruto"] for x in ev])
ic("placebo liquido 4h", [x["liq"] for x in pl])
c2 = dif("DECIDE vencimento - placebo", [x["liq"] for x in ev], [x["liq"] for x in pl])
h1 = [x["liq"] for x in ev if x["d"].year <= 2021]; h2 = [x["liq"] for x in ev if x["d"].year >= 2022]
ic("2018-2021 liquido", h1); ic("2022-2026 liquido", h2)
print("descritivos:")
for hh in (1, 24):
    e2 = [x for x in (trade("BTCUSDT", d, hh) for d in VENC) if x]
    p2 = [x for x in (trade("BTCUSDT", d, hh) for d in sextas) if x]
    ic(f"BTC {hh}h liquido", [x["liq"] for x in e2]); dif(f"BTC {hh}h vencimento - placebo", [x["liq"] for x in e2], [x["liq"] for x in p2])
ic("BTC 4h trimestrais", [x["liq"] for x in ev if x["d"].month in (3, 6, 9, 12)])
ic("BTC 4h |r_janela| >= 0.5%", [x["liq"] for x in ev if abs(x["rj"]) >= .5])
ee = [x for x in (trade("ETHUSDT", d, 4) for d in VENC if d >= date(2021, 2, 26)) if x]
pe = [x for x in (trade("ETHUSDT", d, 4) for d in sextas if d >= date(2021, 2, 26)) if x]
ic("ETH 4h liquido", [x["liq"] for x in ee]); dif("ETH 4h vencimento - placebo", [x["liq"] for x in ee], [x["liq"] for x in pe])
for a in range(2018, 2027):
    q = [x["liq"] for x in ev if x["d"].year == a]
    if q:
        print(f"    {a}: n={len(q):>2} liq {sum(q)/len(q):+6.3f}% positivos {sum(v>0 for v in q)}")
xs = sorted(x["liq"] for x in ev)
print(f"  mediana {xs[len(xs)//2]:+.3f}% | positivos {sum(v>0 for v in xs)}/{len(xs)} | pior {xs[0]:+.2f} | melhor {xs[-1]:+.2f}")
c = [c1 > 0, c2 > 0, sum(h1) / len(h1) > 0 and sum(h2) / len(h2) > 0]
print("criterios:", c, "\nDECISAO:", "PASSA" if all(c) else "NAO PASSA")
