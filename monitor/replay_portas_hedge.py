"""
Estudo 191 (29/12/2026) -- PRE-REGISTRADO antes de olhar qualquer preco depois destas estreias; antes do
registro so coletei datas e contei eventos. Tentativa unica, sem variante.

HIPOTESE (dos descritivos do 187 ao 189): o token que estreia num mercado novo de varejo fica atras do
mercado nos 7 dias seguintes. A venda sozinha nao passou porque carrega o risco do mercado; aqui a mesma regra
roda PROTEGIDA e em mercados que nenhum estudo olhou: KRAKEN (par em dolar), COINONE (par em won) e OKX (par
USDT a vista), juntas numa amostra so.

EVENTO: 1o negocio do par (estreias_corretoras.py; so pares ainda listados nas tres). Filtros do 187: perpetuo com
>= 60 dias na entrada, volume medio de 30 dias >= US$ 5 mi/dia, fora BTC, ETH, estaveis, ouro e nao-cripto. Fora se a
mesma moeda estreou na Upbit, Coinbase, Bithumb, Bybit ou em lira a menos de 14 dias (ja vistos); entre as
tres novas, estreias a menos de 14 dias uma da outra contam uma vez, pela primeira.
Datas falsas (vistas na contagem, antes de qualquer preco): na OKX e na Coinone, dia com 5 ou mais moedas e fora
(a OKX da 29/01/2021 08:08 para 58 moedas, uma migracao). Na Kraken a data vem do 1o negocio, entao lote vale.
TRADE: na primeira meia-noite UTC depois de terminado o dia da estreia (UTC; na Coinone, dia UTC da vela),
vende o perpetuo do token e compra o mesmo valor em perpetuo de BTC. Desfaz os dois 7 dias depois, na abertura.
Sem stop. Custo 0.5% no token + 0.2% no BTC + funding real das duas pernas. Resultado em % do valor de UMA perna.
CONTROLE: ate 20 outras moedas, na mesma data, com retorno dos 30 dias anteriores a +-10 pontos (as mais
proximas), volume >= US$ 5 mi/dia; >= 5 para entrar na conta. Diferenca bruta contra elas, no mesmo sentido.
CRITERIO (um teste, bootstrap por semana de entrada, IC95): PASSA se o liquido protegido e a diferenca contra o
controle tiverem IC95 inteiro > 0 e o liquido medio for > 0 nas duas metades da amostra (por data).
n < 30 trades ou < 20 semanas: SEM AMOSTRA.

Uso: python replay_portas_hedge.py contar | relatorio
"""
import json, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import replay_portas as R
P, E, DIA, dt = R.P, R.E, R.DIA, R.dt
NOVAS, CUSTO = ("kraken", "coinone", "okx"), .7


def subiu(s, a):
    k = P.K[s]
    return 100 * (k[a - DIA][3] / k[a - 31 * DIA][3] - 1) if a - DIA in k and a - 31 * DIA in k else None


def candidatos():
    B, ot, por, fora, todos = E.B, R.outras(), {}, {f: Counter() for f in NOVAS}, []
    for f in ("bithumb", "bybit", "lira"):
        for b, t in json.load(open(E.arq(f))).items():
            if t: ot.setdefault(b, []).append(t)
    for s in P.K: por.setdefault(B.base_do_ativo(s), []).append(s)
    for f in NOVAS:
        datas = json.load(open(E.arq(f))); lote = Counter(t // DIA for t in datas.values() if t)
        for b, t in datas.items():
            if t and f != "kraken" and lote[t // DIA] >= 5: fora[f]["data falsa (lote)"] += 1; continue
            if not t or b in ("BTC", "ETH") or b in B.STABLE or b in B.NAO_CRIPTO: continue
            a = (t // DIA + 1) * DIA
            c = [s for s in por.get(b, []) if min(P.K[s]) <= a - 60 * DIA and a in P.K[s]]
            if not c: fora[f]["sem perpetuo com 60 dias"] += 1; continue
            s = max(c, key=lambda s: P.VM[s][a])
            if P.VM[s][a] < 5e6: fora[f]["volume baixo"] += 1
            elif a + 7 * DIA > P.T1: fora[f]["recente demais"] += 1
            elif any(abs(x - t) < 14 * DIA for x in ot.get(b, [])): fora[f]["estreia ja vista colada"] += 1
            else: todos.append({"f": f, "b": b, "s": s, "t": t, "a": a})
    todos.sort(key=lambda e: e["t"]); ult, ev = {}, []
    for e in todos:
        if e["t"] - ult.get(e["b"], -9e15) < 14 * DIA: fora[e["f"]]["outra nova antes"] += 1; continue
        ult[e["b"]] = e["t"]; ev.append(e)
    return ev, fora


def contar():
    ev, fora = candidatos()
    print(f"{len(ev)} eventos, {len({e['a'] // (7 * DIA) for e in ev})} semanas | {dict(Counter(e['f'] for e in ev))} | {dict(sorted(Counter(dt(e['a'], '%Y') for e in ev).items()))}")
    for f in NOVAS: print("  fora", f, dict(fora[f]), "| amostra:", ", ".join(f"{e['b']} {dt(e['t'], '%Y-%m-%d %H:%M')}" for e in [x for x in ev if x["f"] == f][::12]))
    print("  maior lote no mesmo dia:", Counter(dt(e["a"]) for e in ev).most_common(3))


def relatorio():
    med, ts = lambda x, k="liq": sum(t[k] for t in x) / len(x) if x else float("nan"), []
    for e in candidatos()[0]:
        a, b = e["a"], e["a"] + 7 * DIA
        r, rb, m = P.ret(e["s"], a, b), P.ret("BTCUSDT", a, b), subiu(e["s"], a)
        if r is None: continue
        c = sorted((abs(x - m), s) for s, v in P.VM.items() if s not in (e["s"], "BTCUSDT") and v.get(a, 0) >= 5e6
                   for x in [subiu(s, a)] if x is not None and abs(x - m) <= 10) if m is not None else []
        c = [x for _, s in c[:20] for x in [P.ret(s, a, b)] if x is not None]
        ts.append({"s": e["s"], "f": e["f"], "ent": a, "sai": b, "sozinho": -r, "bruto": rb - r, "dif": sum(c) / len(c) - r if len(c) >= 5 else None})
    with ThreadPoolExecutor(24) as ex:
        fu = ex.map(lambda t: 100 * (P.D.funding(t["s"], t["ent"], t["sai"]) - P.D.funding("BTCUSDT", t["ent"], t["sai"])), ts)
        for t, f in zip(ts, fu): t["fund"] = f; t["liq"] = t["bruto"] - CUSTO + f
    sem = len({t["ent"] // (7 * DIA) for t in ts}); print(f"=== 191 vendido no token, comprado em BTC, 7d: {len(ts)} trades, {sem} semanas")
    if len(ts) < 30 or sem < 20: print("DECISAO: SEM AMOSTRA"); return
    ic = [P.boot(ts, "liq", "DECIDE liquido protegido"), P.boot(ts, "dif", "DECIDE diferenca contra parecidas")]
    ts.sort(key=lambda t: t["ent"]); h = len(ts) // 2; p1, p2 = ts[:h], ts[h:]
    print(f"  liquido 1a metade (ate {dt(p1[-1]['ent'])}) {med(p1):+.2f}% | 2a {med(p2):+.2f}%")
    crit = [x[1] > 0 for x in ic] + [med(p1) > 0 and med(p2) > 0]
    print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA", "\ndescritivos (nao decidem):")
    P.boot(ts, "sozinho", "bruto sem protecao"); P.boot(ts, "fund", "funding das duas pernas")
    for f in NOVAS: P.boot([t for t in ts if t["f"] == f], "liq", "liquido " + f)
    print("   ", " | ".join(f"{a}: n={len(x)} liq {med(x):+.1f}" for a in range(2020, 2027) for x in [[t for t in ts if dt(t['ent'], '%Y') == str(a)]] if x))
    xs = sorted(ts, key=lambda t: t["liq"]); P.boot(xs[:-3], "liq", "sem os 3 maiores")
    print(f"  mediana liq {xs[len(xs) // 2]['liq']:+.2f}% | positivos {sum(t['liq'] > 0 for t in ts)}/{len(ts)}")
    print("   ", "; ".join(f"{t['s']} {dt(t['ent'])} {t['liq']:+.0f}%" for t in xs[:4] + xs[-4:]))


if __name__ == "__main__":
    P.carregar(); {"contar": contar, "relatorio": relatorio}[sys.argv[1]]()
