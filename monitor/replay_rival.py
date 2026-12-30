"""
Estudo 200 (30/12/2026) -- estreia um concorrente grande, vender os rivais. PRE-REGISTRADO antes de olhar qualquer
retorno dos rivais; antes do registro so contei eventos. Tentativa unica. 4o de ate 10 da rodada 197-206.

HIPOTESE: quando uma empresa abre capital, as concorrentes ja listadas rendem menos (Hsu, Reed e Rocholl, 2010, Journal of
Finance): o investidor vende a antiga para comprar a nova. Em cripto o dinheiro de cada tema e limitado. Sentido fixo: VENDER os rivais.
DADO NOVO: etiquetas de setor e data de entrada no CoinMarketCap (cache_cmc/setores.json). Nao e o 163 (comprar atrasados
de setor em alta): o gatilho aqui e um token novo, nao o preco.
EVENTO: estreia de perpetuo na Binance (1o candle em d0) de token NOVO (entrou no CoinMarketCap ha <= 120 dias) e GRANDE
(volume do perpetuo em d0 + d0+1 >= US$ 200 mi).
SETOR: entre as etiquetas de SETORES que o token tem, a de menos rivais elegiveis, com pelo menos 4. Rival elegivel: mesma
etiqueta, >= 60 dias de perpetuo, volume medio de 30 dias >= US$ 5 mi/dia.
TRADE: vende a cesta de peso igual dos rivais na abertura de d0+2, recompra 14 dias depois. Sem stop. Custo 0.5% + funding
real. Cada estreia e UM trade; estreia do mesmo setor com trade aberto nao conta.
EXCESSO: contra vender a media das 50 de maior volume (sem BTC), nas mesmas datas.
CONTROLE: vender, nas mesmas datas, as cestas dos outros setores sem estreia grande nos 14 dias anteriores.
RESSALVA: a etiqueta e a de hoje.
CRITERIO (bootstrap por semana): PASSA se liquido, excesso e excesso - controle tiverem IC de 99.5% inteiro > 0 e o liquido
medio for > 0 em 2021-23 e em 2024-26. n < 30 ou < 20 semanas: SEM AMOSTRA. SE PASSAR: repetir sem ajuste em dado nao visto.

Uso: python replay_rival.py baixar | contar | relatorio
"""
import calendar, gzip, json, os, sys, time, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

import dados_cmc as C
import replay_deslistagem as D
import replay_emissao as E
import replay_presos as P
from replay_spot_perp_2020 import boot, ms

DIA, K, VM, dt, Q, HOLD, CUSTO = P.DIA, P.K, P.VM, P.dt, .005, 14, .5
ARQ = os.path.join(C.DIR, "setores.json")
SETORES = ["layer-1", "layer-2", "rollups", "memes", "ai-big-data", "ai-agents", "gaming", "play-to-earn", "metaverse", "depin", "decentralized-exchange-dex-token",
           "derivatives", "lending-borowing", "liquid-staking-derivatives", "restaking", "oracles", "privacy", "real-world-assets-protocols", "storage",
           "filesharing", "collectibles-nfts", "interoperability", "cross-chain", "launchpad", "identity", "modular-blockchain", "zero-knowledge-proofs",
           "bitcoin-ecosystem", "payments", "prediction-markets", "social-token", "yield-aggregator", "yield-farming", "wallet", "content-creation", "sports", "fan-token"]
SET, ADD = {}, {}
med = lambda x: sum(x) / len(x) if x else float("nan")


def baixar():
    tar = [(d, p) for d in C.datas()[20::26] + [C.datas()[-1]] for p in range(3)]
    def um(a):
        r = urllib.request.Request(f"{C.API}?date={a[0]}&start={1 + 1000 * a[1]}&limit=1000&convertId=2781", headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "gzip"})
        for i in range(4):
            try:
                b = urllib.request.urlopen(r, timeout=40).read(); return json.loads(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b).get("data") or []
            except Exception: time.sleep(3 * (i + 1))
        print("falhou", a); return []
    out = {}
    with ThreadPoolExecutor(5) as ex:
        for xs in ex.map(um, tar):
            for x in xs: out.setdefault(str(x["id"]), [x["dateAdded"][:10], []]); out[str(x["id"])][1] = sorted(set(out[str(x["id"])][1]) | set(x.get("tags") or []))
    json.dump(out, open(ARQ, "w")); print(len(out), "moedas")


def preparar():
    x = json.load(open(ARQ))
    for s, (i, *_) in E.LIG.items():
        if str(i) in x:
            ADD[s] = calendar.timegm(time.strptime(x[str(i)][0], "%Y-%m-%d")) * 1000; SET[s] = [t for t in x[str(i)][1] if t in SETORES]


def rivais(tag, d, menos=None):
    """elegiveis no dia d (volume dos 30 dias anteriores)"""
    return [s for s, t in SET.items() if tag in t and s != menos and d in K[s] and d - min(K[s]) >= 60 * DIA and VM[s].get(d, 0) >= 5e6]


def eventos():
    ev, livre, ult = [], {}, []
    for d0, s in sorted((min(K[s]), s) for s in SET):
        d = d0 + DIA                                       # decide no fechamento de d0+1; entra na abertura de d0+2
        if d0 < ms(2021, 1) or d not in K[s] or d0 - ADD[s] > 120 * DIA or K[s][d0][4] + K[s][d][4] < 2e8 or d + 15 * DIA > P.T1: continue
        ult.append((d, set(SET[s])))
        c = sorted((len(r), t) for t in SET[s] for r in [rivais(t, d, s)] if len(r) >= 4)
        if not c or d < livre.get(c[0][1], 0): continue
        livre[c[0][1]] = d + 15 * DIA; ev.append({"s": s, "d": d, "tag": c[0][1], "riv": rivais(c[0][1], d, s)})
    for e in ev:
        com = {t for d, ts in ult if e["d"] - 14 * DIA <= d <= e["d"] for t in ts}
        e["ctrl"] = [r for t in SETORES if t not in com for r in [rivais(t, e["d"], e["s"])] if len(r) >= 4]
    return ev


def cesta(ss, d):
    """retorno COMPRADO da cesta e das 50 maiores"""
    a, b = d + DIA, d + (HOLD + 1) * DIA
    return med([r for s in ss for r in [P.ret(s, a, b)] if r is not None])


def contar():
    novos = [s for s in SET if min(K[s]) >= ms(2021, 1) and min(K[s]) - ADD[s] <= 120 * DIA]; ev = eventos()
    print(f"200: {len(SET)} moedas com setor, {len(novos)} estreias de token novo; {len(ev)} eventos em {len({e['d'] // (7 * DIA) for e in ev})} semanas | {dict(sorted(Counter(dt(e['d'], '%Y') for e in ev).items()))}")
    print("   setores", Counter(e["tag"] for e in ev).most_common(), "| rivais mediana", sorted(len(e["riv"]) for e in ev)[len(ev) // 2], "| com >= 3 cestas de controle", sum(len(e["ctrl"]) >= 3 for e in ev))
    print("  ", "; ".join(f"{e['s']} {dt(e['d'])} {e['tag']} ({len(e['riv'])})" for e in ev[::max(1, len(ev) // 14)]))


def relatorio():
    ts = []
    for e in eventos():
        r, m = cesta(e["riv"], e["d"]), cesta(P.RANK[e["d"]], e["d"]); c = [m - cesta(x, e["d"]) for x in e["ctrl"]]
        ts.append({"s": e["s"], "tag": e["tag"], "riv": e["riv"], "ent": e["d"] + DIA, "r": -r, "exc": m - r, "dpl": (m - r) - med(c) if len(c) >= 3 else None})
    with ThreadPoolExecutor(24) as ex:
        fs = ex.map(lambda t: med([100 * D.funding(s, t["ent"], t["ent"] + HOLD * DIA) for s in t["riv"]]), ts)
        for t, f in zip(ts, fs): t["f"] = f; t["liq"] = t["r"] - CUSTO + f
    print(f"=== 200: {len(ts)} trades, {len({t['ent'] // (7 * DIA) for t in ts})} semanas")
    if len(ts) < 30: print("DECISAO: SEM AMOSTRA"); return
    ic = [boot(ts, k, "DECIDE " + r, Q) for k, r in (("liq", "liquido"), ("exc", "excesso"), ("dpl", "excesso - controle"))]
    p1, p2 = ([t["liq"] for t in ts if (t["ent"] < ms(2024, 1)) == x] for x in (True, False))
    print(f"  liquido 2021-23 {med(p1):+.2f}% (n={len(p1)}) | 2024-26 {med(p2):+.2f}% (n={len(p2)})")
    crit = [x[1] > 0 for x in ic] + [med(p1) > 0 and med(p2) > 0]
    print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA", "\ndescritivos (nao decidem):")
    for k, r in (("liq", "liquido, IC95"), ("exc", "excesso, IC95"), ("dpl", "excesso - controle, IC95"), ("f", "funding")): boot(ts, k, r)
    print("   ", " | ".join(f"{a}: n={len(x)} liq {med([t['liq'] for t in x]):+.1f} exc {med([t['exc'] for t in x]):+.1f}" for a in range(2021, 2027) for x in [[t for t in ts if dt(t['ent'], '%Y') == str(a)]] if x))
    xs = sorted(ts, key=lambda t: t["liq"]); print(f"  mediana {xs[len(xs) // 2]['liq']:+.2f}% | positivos {sum(t['liq'] > 0 for t in ts)}/{len(ts)}")
    print("   ", "; ".join(f"{t['s']} {t['tag']} {dt(t['ent'])} {t['liq']:+.0f}%" for t in xs[:4] + xs[-4:]))


if __name__ == "__main__":
    if sys.argv[1] == "baixar": baixar(); sys.exit()
    P.carregar(); E.ligar(); preparar(); {"contar": contar, "relatorio": relatorio}[sys.argv[1]]()
