"""
Estudo 161 (21/12/2026) -- posicao comprada com margem na Bitfinex ("baleias da Bitfinex")
muda demais em 7 dias: operar o perp por 7 dias. PRE-REGISTRADO antes de cruzar com preco.
Tentativa unica.

MECANISMO: a margem comprada da Bitfinex e concentrada em poucas carteiras grandes, que
montam e desmontam posicao ao longo de dias. Se elas sabem algo, o preco segue; se sao
fluxo cego, devolve. O sentido NAO e suposto: o desenvolvimento escolhe, o teste decide.

DADO: API publica da Bitfinex, stats1 pos.size:1h:t<X>USD:long (em moedas), desde 02/2021.
Moedas: BTC, ETH, XRP, SOL, LTC. Preco: perp USDT-M da Binance, 1h.

SINAL (todo dia, dado das 00:00 UTC): x = ln(posicao / posicao de 7 dias antes).
- ALTA: x acima do percentil 95 dos x diarios dos 180 dias anteriores; QUEDA: abaixo do 5.
OPERACAO: entrada na abertura das 02:00 UTC (folga para o dado publicar), saida 7 dias
depois, sem stop. Um trade por vez por moeda. Custo 0.18% + funding real.
DESENVOLVIMENTO (entradas ate 31/12/2023): sentido de cada braco = sinal do retorno medio.
TESTE (entradas de 01/01/2024, saidas ate 30/11/2026): decide, com os dois bracos juntos.
CONTROLE: como a posicao cresce quando o preco cai, cada trade e comparado com os 10 dias
sem sinal da mesma moeda e periodo cujo retorno de 7 dias anterior foi o mais parecido.
CRITERIO (bootstrap por MES de entrada, IC95, 5000): PASSA se, no teste, (a) liq > 0 e
(b) bruto - controle > 0, os dois com IC95 inteiro acima de zero. < 60 trades: SEM AMOSTRA.
DESCRITIVOS: cada braco, cada moeda, cada ano, mediana, pior trade.

Uso: python replay_bitfinex_longs.py baixar | eventos | relatorio
"""
import json, math, os, random, sys, time, urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import replay_deslistagem as D

H, DIA = D.H, D.DIA
MOEDAS = ("BTC", "ETH", "XRP", "SOL", "LTC")
ARQ = os.path.join(D.DIR_ANUNCIOS, "bitfinex_longs.json")      # {moeda: {hora_ms: posicao}}, so 00:00 UTC
CORTE, FIM = 1704067200000, 1796083200000 - DIA                # 01/01/2024; 30/11/2026


def dt(t, f="%Y-%m-%d"):
    return time.strftime(f, time.gmtime(t / 1000))


def baixar_moeda(m):
    t, s = 1609459200000, {}
    while True:
        u = f"https://api-pub.bitfinex.com/v2/stats1/pos.size:1h:t{m}USD:long/hist?limit=10000&sort=1&start={t}"
        for i in range(6):
            try:
                r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=25)); break
            except Exception as e:
                print("  tentativa", m, i, repr(e), flush=True); time.sleep(45)
        else:
            raise RuntimeError(f"{m}: pagina {dt(t)} nao veio")
        s.update({x[0]: x[1] for x in r})
        if len(r) < 10000:
            break
        t = r[-1][0] + 1; time.sleep(4)
    v = sorted(s); d0 = {k: x for k, x in s.items() if k % DIA == 0}
    print(m, len(s), "horas", dt(v[0]), dt(v[-1]), "| dias 00:00", len(d0), "| maior buraco h", max((b - a) // H for a, b in zip(v, v[1:])), flush=True)
    json.dump(d0, open(ARQ.replace(".json", f"_{m}.json"), "w"))
    return d0


def baixar():
    falta = [m for m in MOEDAS if not os.path.exists(ARQ.replace(".json", f"_{m}.json"))]
    with ThreadPoolExecutor(1) as ex:   # a API da 429 em paralelo
        list(ex.map(baixar_moeda, falta))
    json.dump({m: json.load(open(ARQ.replace(".json", f"_{m}.json"))) for m in MOEDAS}, open(ARQ, "w"))
    for m in MOEDAS:
        os.remove(ARQ.replace(".json", f"_{m}.json"))


def sinais():
    ev = []
    for m, s in json.load(open(ARQ)).items():
        s = {int(k): v for k, v in s.items() if v and v > 0}
        x = {t: math.log(s[t] / s[t - 7 * DIA]) for t in s if t - 7 * DIA in s}
        for t in sorted(x):
            h = sorted(x[u] for u in range(t - 180 * DIA, t, DIA) if u in x)
            if len(h) < 150:
                continue
            b = "ALTA" if x[t] > h[int(.95 * len(h))] else "QUEDA" if x[t] < h[int(.05 * len(h))] else None
            ev.append({"m": m, "t": t, "x": x[t], "b": b})
    return ev


def trades(ev):
    livre, out = {}, []
    for e in ev:
        ent = e["t"] + 2 * H
        if e["b"] and ent >= livre.get(e["m"], 0) and ent + 7 * DIA <= FIM + DIA:
            livre[e["m"]] = ent + 7 * DIA
            out.append({**e, "ent": ent, "fase": "dev" if ent < CORTE else "teste"})
    return out


def ic(rot, q, c):
    g = defaultdict(list)
    for t in q:
        if t[c] is not None:
            g[dt(t["ent"], "%Y-%m")].append(t[c])
    g, rng = list(g.values()), random.Random(42)
    if len(g) < 5:
        print(f"  {rot:<36} (insuficiente)"); return float("nan"), float("nan")
    o = sorted(sum(map(sum, a)) / sum(map(len, a)) for a in (rng.choices(g, k=len(g)) for _ in range(5000)))
    m = sum(map(sum, g)) / sum(map(len, g))
    print(f"  {rot:<36} n={sum(map(len, g)):>4} meses={len(g):>2} media {m:+7.2f}% IC95 [{o[125]:+7.2f}, {o[4874]:+7.2f}]")
    return m, o[125]


def relatorio(ev, tr):
    meses = list(D._meses(1612137600000, FIM))
    with ThreadPoolExecutor(10) as ex:
        ks = dict(zip([(m, x) for m in MOEDAS for x in meses], ex.map(lambda a: D.klines_mes("futures/um", a[0] + "USDT", a[1]), [(m, x) for m in MOEDAS for x in meses])))
        fu = list(ex.map(lambda t: D.funding(t["m"] + "USDT", t["ent"], t["ent"] + 7 * DIA), tr))
    k = {m: {} for m in MOEDAS}
    for (m, _), v in ks.items():
        k[m].update(v)
    ret = lambda m, a, b: 100 * (k[m][b][0] / k[m][a][0] - 1) if a in k[m] and b in k[m] else None
    ctl = defaultdict(list)
    for e in ev:
        a = e["t"] + 2 * H
        if e["b"] is None:
            p, f = ret(e["m"], a - 7 * DIA, a), ret(e["m"], a, a + 7 * DIA)
            if p is not None and f is not None:
                ctl[e["m"], a < CORTE].append((p, f))
    ok = []
    for t, f in zip(tr, fu):
        a = t["ent"]; t["ret"], t["antes"], t["fund"] = ret(t["m"], a, a + 7 * DIA), ret(t["m"], a - 7 * DIA, a), 100 * f
        if t["ret"] is None or t["antes"] is None:
            continue
        v = sorted(ctl[t["m"], a < CORTE], key=lambda z: abs(z[0] - t["antes"]))[:10]
        t["ctl"] = sum(z[1] for z in v) / len(v); ok.append(t)
    lado = {}
    print("DESENVOLVIMENTO (retorno do token, sem custo)")
    for b in ("ALTA", "QUEDA"):
        m, _ = ic(b, [t for t in ok if t["fase"] == "dev" and t["b"] == b], "ret"); lado[b] = 1 if m > 0 else -1
    print("sentido escolhido:", {b: "comprar" if v > 0 else "vender" for b, v in lado.items()}, "| sem preco:", len(tr) - len(ok))
    for t in ok:
        s = lado[t["b"]]; t["bruto"] = s * t["ret"]; t["liq"] = t["bruto"] - .18 - s * t["fund"]; t["dif"] = t["bruto"] - s * t["ctl"]
    te = [t for t in ok if t["fase"] == "teste"]
    print("TESTE")
    a, b = ic("DECIDE liquido", te, "liq"), ic("DECIDE bruto - controle", te, "dif")
    for n, f in [(x, lambda t, x=x: t["b"] == x) for x in lado] + [(x, lambda t, x=x: t["m"] == x) for x in MOEDAS] + [(x, lambda t, x=x: dt(t["ent"], "%Y") == x) for x in ("2024", "2025", "2026")]:
        ic(n + ": liq (desc.)", [t for t in te if f(t)], "liq")
        if n in lado:
            ic(n + ": bruto - controle (desc.)", [t for t in te if f(t)], "dif")
    x = sorted(t["liq"] for t in te)
    print(f"  mediana {x[len(x)//2]:+.2f}% | positivos {sum(v>0 for v in x)}/{len(x)} | pior {x[0]:+.1f} | melhor {x[-1]:+.1f}")
    for t in sorted(te, key=lambda t: t["liq"])[:3] + sorted(te, key=lambda t: -t["liq"])[:3]:
        print("   ", dt(t["ent"]), t["m"], t["b"], f"x {t['x']:+.2f} ret {t['ret']:+.2f} liq {t['liq']:+.2f}")
    print("criterios:", [a[1] > 0, b[1] > 0], "\nDECISAO:", "SEM AMOSTRA" if len(te) < 60 else "PASSA" if a[1] > 0 and b[1] > 0 else "NAO PASSA")
    json.dump(ok, open(os.path.join(D.DIR_ANUNCIOS, "estudo161_trades.json"), "w"))


if __name__ == "__main__":
    if "baixar" in sys.argv:
        baixar(); sys.exit()
    ev = sinais(); tr = trades(ev)
    if "relatorio" in sys.argv:
        relatorio(ev, tr)
    else:
        print("dias avaliados", len(ev), "| trades", len(tr), sorted(Counter((t["fase"], t["b"]) for t in tr).items()), sorted(Counter((t["fase"], t["m"]) for t in tr).items()))
        for m in MOEDAS:
            q = [(e["x"], dt(e["t"])) for e in ev if e["m"] == m]; print(m, "1o dia", q[0][1], "x min", min(q), "x max", max(q))
