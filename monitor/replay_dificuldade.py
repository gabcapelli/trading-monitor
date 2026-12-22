"""
Estudo 167 (22/12/2026) -- ajuste de dificuldade do bitcoin. PRE-REGISTRADO antes de cruzar
qualquer ajuste com preco. Tentativa unica.

MECANISMO: quando a dificuldade sobe muito, cada minerador passa a produzir menos BTC pelo
mesmo custo de energia (o "hashprice" cai de uma vez). Os de margem apertada vendem mais
das moedas que guardam para pagar a conta nas duas semanas seguintes, ate o proximo ajuste.
EVENTO: ajuste com variacao >= +5% (mempool.space, /api/v1/mining/difficulty-adjustments/all;
limiar fixado pela distribuicao das variacoes, sem preco: 72 ajustes desde 09/2017).
OPERACAO: vende BTC na abertura da primeira hora cheia >= 60 min depois do bloco do ajuste;
recompra 14 dias (336 h) depois. Preco: spot BTCUSDT 1h da Binance (09/2017 em diante).
- `liq` = -retorno - 0.18% + funding recebido pelo vendido (perp BTCUSDT; 0 antes de 10/2019).
- `excesso` = -(retorno - 14 x retorno medio diario do BTC fora das janelas dos eventos).
CONTROLE: ajustes negativos (variacao < 0%), medidos com a mesma venda.
CRITERIO (bootstrap 5000, IC95, semente 42): PASSA se
  1) liq com IC95 inteiro > 0;
  2) excesso com IC95 inteiro > 0;
  3) excesso medio do evento - excesso medio do controle com IC95 > 0 (bootstrap dos dois grupos);
  4) liq medio > 0 em 2017-2021 e em 2022-2026.
DESCRITIVOS (nao decidem): limiar >= +8%, horizonte de 7 dias, mediana, pior trade, por ano.
Ajustes sem 14 dias completos depois (o de 12/12/2026) ficam de fora.

Uso: python replay_dificuldade.py
"""
import json, os, random
from datetime import datetime, timezone
import replay_deslistagem as D

H, DIA = D.H, D.DIA
AQUI = os.path.dirname(os.path.abspath(__file__))
aj = json.load(open(os.path.join(AQUI, "cache_anuncios", "dificuldade.json")))
T0 = int(datetime(2017, 9, 1, tzinfo=timezone.utc).timestamp())
aj = sorted((t * 1000, 100 * (r - 1)) for t, h, d, r in aj if t >= T0)

meses = sorted({f"{a}-{m:02d}" for a in range(2017, 2027) for m in range(1, 13) if (2017, 8) <= (a, m) <= (2026, 12)})
k = {}
for m in meses:
    k.update(D.klines_mes("spot", "BTCUSDT", m))
PERP0 = int(datetime(2019, 10, 1, tzinfo=timezone.utc).timestamp()) * 1000


def trade(t, horas):
    ent = (t + H + H - 1) // H * H          # 1a hora cheia >= 60 min depois
    sai = ent + horas * H
    if ent not in k or sai not in k:
        return None
    b = 100 * (k[sai][0] / k[ent][0] - 1)
    f = 100 * D.funding("BTCUSDT", ent, sai) if ent >= PERP0 else 0.0
    return {"ent": ent, "sai": sai, "b": b, "f": f}


def montar(filtro, horas):
    out = []
    for t, v in aj:
        if filtro(v):
            x = trade(t, horas)
            if x:
                x["var"] = v; x["ano"] = datetime.fromtimestamp(t / 1000, timezone.utc).year
                out.append(x)
    return out


ev = montar(lambda v: v >= 5, 336)
ct = montar(lambda v: v < 0, 336)
dentro = set()
for x in ev:
    dentro.update(range(x["ent"], x["sai"], DIA))
dias = sorted(t for t in k if (t % DIA == 0) and t + DIA in k)
d = [100 * (k[t + DIA][0] / k[t][0] - 1) for t in dias if not any(x["ent"] <= t < x["sai"] for x in ev)]
md = sum(d) / len(d)


def calc(xs, horas):
    for x in xs:
        x["liq"] = -x["b"] - .18 + x["f"]
        x["exc"] = -(x["b"] - horas / 24 * md)
    return xs


calc(ev, 336); calc(ct, 336)


def boot(xs, rng=None):
    rng = rng or random.Random(42); n = len(xs)
    return sorted(sum(rng.choices(xs, k=n)) / n for _ in range(5000))


def ic(rot, xs):
    o = boot(xs); n = len(xs)
    print(f"  {rot:<38} n={n:>3} media {sum(xs)/n:+6.2f}% IC95 [{o[125]:+6.2f}, {o[4874]:+6.2f}]")
    return o[125]


print(f"eventos {len(ev)} | controle {len(ct)} | media diaria do BTC fora das janelas {md:+.3f}%")
lo1 = ic("DECIDE liquido (vendido 14d)", [x["liq"] for x in ev])
lo2 = ic("DECIDE excesso", [x["exc"] for x in ev])
ic("controle liquido (desc.)", [x["liq"] for x in ct])
ic("controle excesso", [x["exc"] for x in ct])
rng = random.Random(42)
a, b = [x["exc"] for x in ev], [x["exc"] for x in ct]
dif = sorted(sum(rng.choices(a, k=len(a))) / len(a) - sum(rng.choices(b, k=len(b))) / len(b) for _ in range(5000))
print(f"  {'DECIDE excesso evento - controle':<38}       media {sum(a)/len(a)-sum(b)/len(b):+6.2f}% IC95 [{dif[125]:+6.2f}, {dif[4874]:+6.2f}]")
h1 = [x["liq"] for x in ev if x["ano"] <= 2021]; h2 = [x["liq"] for x in ev if x["ano"] >= 2022]
ic("2017-2021 liquido", h1); ic("2022-2026 liquido", h2)
print("descritivos:")
for a_ in range(2017, 2027):
    q = [x["liq"] for x in ev if x["ano"] == a_]
    if q:
        print(f"    {a_}: n={len(q):>2} liq {sum(q)/len(q):+6.2f}% positivos {sum(v>0 for v in q)}")
xs = sorted(x["liq"] for x in ev)
print(f"  mediana {xs[len(xs)//2]:+.2f}% | positivos {sum(v>0 for v in xs)}/{len(xs)} | pior {xs[0]:+.1f} | melhor {xs[-1]:+.1f}")
ic(">= +8% liquido (desc.)", [x["liq"] for x in ev if x["var"] >= 8])
e7 = calc(montar(lambda v: v >= 5, 168), 168)
ic("7 dias liquido (desc.)", [x["liq"] for x in e7]); ic("7 dias excesso (desc.)", [x["exc"] for x in e7])
c = [lo1 > 0, lo2 > 0, dif[125] > 0, sum(h1) / len(h1) > 0 and sum(h2) / len(h2) > 0]
print("criterios:", c, "\nDECISAO:", "PASSA" if all(c) else "NAO PASSA")
