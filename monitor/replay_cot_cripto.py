"""
Estudo 165 (21/12/2026) -- posicao dos fundos nos futuros de bitcoin e ether da CME (COT da
CFTC, relatorio TFF). PRE-REGISTRADO antes de cruzar com preco. Tentativa unica.

MECANISMO: gestores (asset managers) sao dinheiro institucional direcional; fundos alavancados
(leveraged funds) misturam especulacao e arbitragem de base. Posicao extrema de um deles pode
anteceder continuacao (informacao) ou reversao (lotacao). O sentido NAO e suposto.

DADO: publicreporting.cftc.gov, dataset gpe5-46if (TFF, so futuros), BTC 133741 (04/2018-) e
ETH 146021 (04/2021-). Cache cache_anuncios/cot_cripto.json.
SINAL (por relatorio): posicao liquida / open interest de cada categoria; percentil dentro
das 104 semanas anteriores. Bracos: GESTOR_ALTO (>= 90), GESTOR_BAIXO (<= 10), ALAV_ALTO,
ALAV_BAIXO. Cada braco aceso e um trade. Braco com < 10 trades no
desenvolvimento fica fora (sentido nao estimavel; decidido ao contar, antes do preco).
OPERACAO: perp USDT-M da Binance; entrada na segunda 00:00 UTC seguinte a data do relatorio
(o relatorio sai na sexta); saida 7 dias depois. Custo 0.18% + funding real.
DESENVOLVIMENTO (entradas ate 31/12/2022): sentido de cada braco = sinal do retorno medio
(BTC e ETH juntos). TESTE (01/2023 a 11/2026): decide, com os quatro bracos juntos.
- `dif` = lado x (retorno - retorno medio semanal do mesmo ativo no mesmo periodo): tira a
  tendencia de fundo.
CRITERIO (bootstrap por SEMANA, IC95, 5000): PASSA se no teste liq > 0 e dif > 0, os dois com
IC95 inteiro acima de zero. < 60 trades: SEM AMOSTRA.

Uso: python replay_cot_cripto.py
"""
import calendar, json, os, random, time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import replay_deslistagem as D

DIA, CORTE, FIM = D.DIA, calendar.timegm((2023, 1, 1, 0, 0, 0)) * 1000, calendar.timegm((2026, 11, 30, 0, 0, 0)) * 1000
COD = {"133741": "BTCUSDT", "146021": "ETHUSDT"}
R = json.load(open(os.path.join(D.DIR_ANUNCIOS, "cot_cripto.json")))
tr = []
for c, s in COD.items():
    z = sorted((x for x in R if x["cftc_contract_market_code"] == c), key=lambda x: x["report_date_as_yyyy_mm_dd"])
    net = {k: [(int(x[f"{p}_positions_long"]) - int(x[f"{p}_positions_short"])) / int(x["open_interest_all"]) for x in z]
           for k, p in (("GESTOR", "asset_mgr"), ("ALAV", "lev_money"))}
    for i, x in enumerate(z):
        t = calendar.timegm(time.strptime(x["report_date_as_yyyy_mm_dd"][:10], "%Y-%m-%d")) * 1000
        ent = t + (7 - time.gmtime(t / 1000).tm_wday) % 7 * DIA or t + 7 * DIA     # segunda seguinte
        if i < 104 or ent + 7 * DIA > FIM:
            continue
        for k, v in net.items():
            h = sorted(v[i - 104:i]); pc = sum(y < v[i] for y in h) / len(h) * 100
            b = f"{k}_ALTO" if pc >= 90 else f"{k}_BAIXO" if pc <= 10 else None
            if b:
                tr.append({"sym": s, "ent": ent, "braco": b, "fase": "dev" if ent < CORTE else "teste", "pc": pc})
meses = sorted({m for t in tr for m in D._meses(t["ent"] - 8 * DIA, t["ent"] + 8 * DIA)} | set(D._meses(calendar.timegm((2020, 1, 1, 0, 0, 0)) * 1000, FIM)))
with ThreadPoolExecutor(10) as ex:
    vs = list(ex.map(lambda a: (a[0], D.klines_mes("futures/um", *a)), [(s, m) for s in COD.values() for m in meses]))
    fu = list(ex.map(lambda t: D.funding(t["sym"], t["ent"], t["ent"] + 7 * DIA), tr))
k = defaultdict(dict)
for s, v in vs:
    k[s].update(v)
seg = defaultdict(list)                                    # retorno de todas as semanas (segunda a segunda)
for s in COD.values():
    for t in sorted(k[s]):
        if time.gmtime(t / 1000).tm_wday == 0 and t % DIA == 0 and t + 7 * DIA in k[s] and t <= FIM - 7 * DIA:
            seg[s, t < CORTE].append(100 * (k[s][t + 7 * DIA][0] / k[s][t][0] - 1))
ok = []
for t, f in zip(tr, fu):
    a, b = k[t["sym"]].get(t["ent"]), k[t["sym"]].get(t["ent"] + 7 * DIA)
    if a and b:
        t["ret"], t["fund"] = 100 * (b[0] / a[0] - 1), 100 * f; ok.append(t)


def ic(rot, q, c):
    g = defaultdict(list)
    for t in q:
        g[t["ent"]].append(t[c])
    g, rng = list(g.values()), random.Random(42)
    if len(g) < 5:
        print(f"  {rot:<34} (insuficiente, n={len(q)})"); return float("nan"), float("nan")
    o = sorted(sum(map(sum, a)) / sum(map(len, a)) for a in (rng.choices(g, k=len(g)) for _ in range(5000)))
    m = sum(map(sum, g)) / sum(map(len, g))
    print(f"  {rot:<34} n={len(q):>4} semanas={len(g):>3} media {m:+6.2f}% IC95 [{o[125]:+6.2f}, {o[4874]:+6.2f}]")
    return m, o[125]


print(f"trades {len(ok)} (sem preco {len(tr)-len(ok)})", sorted(Counter((t["fase"], t["braco"]) for t in ok).items()))
print("DESENVOLVIMENTO (retorno, sem custo)"); lado = {}
for b in ("GESTOR_ALTO", "GESTOR_BAIXO", "ALAV_ALTO", "ALAV_BAIXO"):
    q = [t for t in ok if t["fase"] == "dev" and t["braco"] == b]
    m, _ = ic(b, q, "ret")
    if len(q) >= 10:
        lado[b] = 1 if m > 0 else -1
print("sentido:", {b: "comprar" if v > 0 else "vender" for b, v in lado.items()}, "| fora (< 10 no desenvolvimento):", [b for b in ("GESTOR_ALTO", "GESTOR_BAIXO", "ALAV_ALTO", "ALAV_BAIXO") if b not in lado])
ok = [t for t in ok if t["braco"] in lado]
for t in ok:
    s = lado[t["braco"]]; mm = seg[t["sym"], t["ent"] < CORTE]
    t["bruto"], t["liq"], t["dif"] = s * t["ret"], s * t["ret"] - .18 - s * t["fund"], s * (t["ret"] - sum(mm) / len(mm))
te = [t for t in ok if t["fase"] == "teste"]
print("TESTE"); a, b = ic("DECIDE liquido", te, "liq"), ic("DECIDE dif (sem tendencia)", te, "dif")
for x in lado:
    ic(f"{x}: liq (desc.)", [t for t in te if t["braco"] == x], "liq")
for x in COD.values():
    ic(f"{x}: liq (desc.)", [t for t in te if t["sym"] == x], "liq")
v = sorted(t["liq"] for t in te)
print(f"  mediana {v[len(v)//2]:+.2f}% | positivos {sum(y>0 for y in v)}/{len(v)} | pior {v[0]:+.1f} | melhor {v[-1]:+.1f}")
print("criterios:", [a[1] > 0, b[1] > 0], "\nDECISAO:", "SEM AMOSTRA" if len(te) < 60 else "PASSA" if a[1] > 0 and b[1] > 0 else "NAO PASSA")
json.dump(ok, open(os.path.join(D.DIR_ANUNCIOS, "estudo165_trades.json"), "w"))
