"""
Estudo 171 (22/12/2026) -- indice de Medo e Ganancia (alternative.me) em medo extremo, comprar
BTC por 14 dias. PRE-REGISTRADO antes de cruzar o indice com qualquer preco. Tentativa unica.

DADO NOVO: api.alternative.me/fng/?limit=0, valor diario 0-100 desde 01/02/2018 (cache
cache_anuncios/medo_ganancia.json), publicado a 00:00 UTC.
MECANISMO: no medo extremo, vende quem precisa (liquidacao, capitulacao do varejo); depois que
os vendedores forcados saem, o preco volta. Contrario ao sentimento.
EVENTO: valor <= 20, o primeiro dia; um evento a cada 14 dias no maximo. Limiar escolhido pela
contagem (68 eventos), sem preco; fica dentro da faixa "medo extremo" do proprio indice (< 25).
OPERACAO: compra BTC na abertura de t + 1 h (t = 00:00 UTC do dia do valor) e vende 14 dias
depois. Spot BTCUSDT 1h da Binance; custo de 0.18% e funding do perp pago pelo comprado (desde
10/2019; antes, 0).
MEDIDAS: liq = retorno - 0.18% - funding. excesso = retorno - 14 x retorno medio diario do BTC
fora das janelas dos eventos.
CRITERIO (bootstrap 5000 por evento, IC95, semente 42): PASSA se
  1) liq com IC95 inteiro > 0;
  2) excesso com IC95 inteiro > 0;
  3) liq medio > 0 em 2018-2021 e em 2022-2026.
DESCRITIVOS (nao decidem): limiar 10 e 25, horizontes 7 e 30 dias, venda na ganancia >= 80 por
14 dias (23 eventos), por ano, mediana, pior trade.

Uso: python replay_medo_ganancia.py
"""
import json, os, random
from datetime import datetime, timezone
import replay_deslistagem as D

H, DIA = D.H, D.DIA
AQUI = os.path.dirname(os.path.abspath(__file__))
FG = sorted((int(x["timestamp"]) * 1000, int(x["value"])) for x in json.load(open(os.path.join(AQUI, "cache_anuncios", "medo_ganancia.json")))["data"])
FIM_DADO = int(datetime(2026, 12, 21, tzinfo=timezone.utc).timestamp() * 1000)
k = {}
for a in range(2018, 2027):
    for m in range(1, 13):
        if (2018, 1) <= (a, m) <= (2026, 12):
            k.update(D.klines_mes("spot", "BTCUSDT", f"{a}-{m:02d}"))
PERP0 = int(datetime(2019, 10, 1, tzinfo=timezone.utc).timestamp() * 1000)


def eventos(cond):
    out, ult = [], -10**15
    for t, v in FG:
        if cond(v) and t - ult >= 14 * DIA:
            out.append(t); ult = t
    return out


def trades(cond, dias, lado=1):
    out = []
    for t in eventos(cond):
        ent, sai = t + H, t + H + dias * DIA
        if ent not in k or sai not in k:
            continue
        b = 100 * (k[sai][0] / k[ent][0] - 1)
        f = 100 * D.funding("BTCUSDT", ent, sai) if ent >= PERP0 else 0.0
        out.append({"ent": ent, "sai": sai, "b": b, "liq": lado * b - .18 - lado * f, "ano": datetime.fromtimestamp(t / 1000, timezone.utc).year})
    dentro = set()
    for x in out:
        dentro.update(range(x["ent"] - H, x["sai"] - H, DIA))
    d = [100 * (k[t + DIA][0] / k[t][0] - 1) for t in sorted(k) if t % DIA == 0 and t + DIA in k and t not in dentro]
    md = sum(d) / len(d)
    for x in out:
        x["exc"] = lado * (x["b"] - dias * md)
    return out


def ic(rot, xs):
    rng = random.Random(42); n = len(xs)
    o = sorted(sum(rng.choices(xs, k=n)) / n for _ in range(5000))
    print(f"  {rot:<36} n={n:>3} media {sum(xs)/n:+6.2f}% IC95 [{o[125]:+6.2f}, {o[4874]:+6.2f}]")
    return o[125]


if __name__ == "__main__":
    ts = trades(lambda v: v <= 20, 14)
    print(f"eventos {len(eventos(lambda v: v <= 20))} | trades {len(ts)}")
    c1 = ic("DECIDE liquido 14d", [x["liq"] for x in ts]); c2 = ic("DECIDE excesso", [x["exc"] for x in ts])
    h1 = [x["liq"] for x in ts if x["ano"] <= 2021]; h2 = [x["liq"] for x in ts if x["ano"] >= 2022]
    ic("2018-2021 liquido", h1); ic("2022-2026 liquido", h2)
    print("descritivos:")
    for lim in (10, 25):
        t2 = trades(lambda v, l=lim: v <= l, 14); ic(f"medo <= {lim} liq", [x["liq"] for x in t2]); ic(f"medo <= {lim} excesso", [x["exc"] for x in t2])
    for dd in (7, 30):
        t2 = trades(lambda v: v <= 20, dd); ic(f"{dd} dias liq", [x["liq"] for x in t2]); ic(f"{dd} dias excesso", [x["exc"] for x in t2])
    g = trades(lambda v: v >= 80, 14, -1); ic("venda ganancia >= 80 liq", [x["liq"] for x in g]); ic("venda ganancia >= 80 excesso", [x["exc"] for x in g])
    for a in range(2018, 2027):
        q = [x["liq"] for x in ts if x["ano"] == a]
        if q:
            print(f"    {a}: n={len(q):>2} liq {sum(q)/len(q):+6.2f}% positivos {sum(v>0 for v in q)}")
    xs = sorted(x["liq"] for x in ts)
    print(f"  mediana {xs[len(xs)//2]:+.2f}% | positivos {sum(v>0 for v in xs)}/{len(xs)} | pior {xs[0]:+.1f} | melhor {xs[-1]:+.1f}")
    c = [c1 > 0, c2 > 0, sum(h1) / len(h1) > 0 and sum(h2) / len(h2) > 0]
    print("criterios:", c, "\nDECISAO:", "PASSA" if all(c) else "NAO PASSA")
