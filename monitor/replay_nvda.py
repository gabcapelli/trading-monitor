"""
Estudo 197 (30/12/2026) -- NVIDIA anda, os tokens de IA seguem? PRE-REGISTRADO antes de olhar qualquer retorno
de token depois do sinal; antes do registro so contei eventos. Tentativa unica. 1o de ate 10 da rodada 197-206.

HIPOTESE: noticia de uma empresa chega com atraso aos ativos ligados a ela (Cohen e Frazzini 2008; Hou 2007).
A NVIDIA e a referencia de IA, e quem negocia token de IA e em boa parte varejo fora do pregao dos EUA.
DADO NOVO: fechamento ajustado de NVDA e QQQ (Yahoo). Nenhum estudo usou acao ligada a token.
SINAL: retorno anormal da NVDA no pregao = retorno - beta x retorno do QQQ (beta dos 120 pregoes anteriores),
com |anormal| >= 3%. Pregoes de 01/2023 (inicio do tema IA em cripto) a 11/2026. Sinal novo so depois que o trade termina.
TRADE: no SENTIDO do anormal, cesta de peso igual dos tokens de IA com volume medio de 30 dias >= US$ 5 mi/dia e
>= 30 dias de perpetuo (minimo 3 tokens). Entrada na abertura do dia UTC seguinte ao pregao (3 a 4 h depois do
fechamento de NY), saida 3 dias depois. Sem stop. Custo 0.5% + funding real. Cada evento e UM trade.
TOKENS (lista fechada antes de ver retorno): ver IA abaixo. Ressalva: a lista e de hoje, entao inclui quem o tema
consagrou depois; isso favorece a compra, e por isso o controle e a venda contam.
EXCESSO: contra o mesmo sentido, nas mesmas datas, na media das 50 de maior volume (sem BTC).
CONTROLE: a mesma cesta em pregoes com |anormal| < 1% a ate 30 dias, no sentido do evento (tira a tendencia do tema).
CRITERIO (bootstrap por semana): PASSA se liquido, excesso e excesso - controle tiverem IC de 99.5% (95% dividido
pelos 10 da rodada) inteiro > 0 e o liquido medio for > 0 em 2023-24 e em 2025-26. n < 30 trades ou < 20 semanas: SEM AMOSTRA.
SE PASSAR: repetir sem ajuste em dado nao visto antes de qualquer conversa sobre papel.

Uso: python replay_nvda.py contar | relatorio
"""
import calendar, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor

import replay_deslistagem as D
import replay_presos as P
from replay_spot_perp_2020 import boot, ms

DIA, K, VM, dt, HOLD, Q, CUSTO = P.DIA, P.K, P.VM, P.dt, 3, .005, .5
IA = ["FET", "AGIX", "OCEAN", "RNDR", "RENDER", "TAO", "WLD", "AKT", "ARKM", "NEAR", "GRT", "PHB", "NMR", "CTXC", "AI", "NFP",
      "IO", "ATH", "GLM", "LPT", "AIOZ", "VIRTUAL", "AIXBT", "AI16Z", "ZEREBRO", "GRIFFAIN", "SWARMS", "COOKIE", "KAITO", "VANA",
      "GRASS", "SAHARA", "0G", "MYSHELL", "SHELL"]
med = lambda x: sum(x) / len(x) if x else float("nan")


def acao(s):
    x = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_eua", f"yahoo_{s}.json")))["chart"]["result"][0]
    return {calendar.timegm(time.strptime(time.strftime("%Y-%m-%d", time.gmtime(t)), "%Y-%m-%d")) * 1000: c
            for t, c in zip(x["timestamp"], x["indicators"]["adjclose"][0]["adjclose"]) if c}


def anormal():
    n, q = acao("NVDA"), acao("QQQ"); ds = sorted(set(n) & set(q)); out = {}
    r = [(100 * (n[b] / n[a] - 1), 100 * (q[b] / q[a] - 1)) for a, b in zip(ds, ds[1:])]
    for i in range(120, len(r)):
        j = r[i - 120:i]; mx, my = med([y for _, y in j]), med([x for x, _ in j])
        beta = sum((y - mx) * (x - my) for x, y in j) / sum((y - mx) ** 2 for _, y in j)
        out[ds[i + 1]] = r[i][0] - beta * r[i][1]
    return out


def cesta(d):
    return [s for b in IA for s in [b + "USDT"] if s in K and d in K[s] and d - min(K[s]) >= 30 * DIA and VM[s].get(d, 0) >= 5e6]


def eventos():
    an, ev, livre = anormal(), [], 0
    calmos = [d for d, a in an.items() if abs(a) < 1 and d >= ms(2022, 12)]
    for d in sorted(an):
        if d >= ms(2023, 1) and abs(an[d]) >= 3 and d >= livre and d + (HOLD + 1) * DIA <= P.T1 and len(cesta(d)) >= 3:
            ev.append({"d": d, "a": an[d], "ctrl": [c for c in calmos if abs(c - d) <= 30 * DIA and c + (HOLD + 1) * DIA <= P.T1]})
            livre = d + HOLD * DIA
    return ev


def medir(d):
    """retorno comprado da cesta e excesso sobre as 50 maiores, entrando em d+1"""
    a, b = d + DIA, d + (HOLD + 1) * DIA
    c = [(s, r) for s in cesta(d) for r in [P.ret(s, a, b)] if r is not None]
    m = [r for u in P.RANK[d] for r in [P.ret(u, a, b)] if r is not None]
    return (c, med([r for _, r in c]), med([r for _, r in c]) - med(m)) if len(c) >= 3 and len(m) >= 15 else None


def contar():
    ev = eventos(); print(f"197: {len(ev)} eventos ({sum(e['a'] > 0 for e in ev)} altas, {sum(e['a'] < 0 for e in ev)} quedas), {len({e['d'] // (7 * DIA) for e in ev})} semanas")
    for y in range(2023, 2027):
        x = [e for e in ev if dt(e["d"], "%Y") == str(y)]; print("  ", y, len(x), "tokens por cesta", round(med([len(cesta(e["d"])) for e in x]), 1), "controles", round(med([len(e["ctrl"]) for e in x]), 1))
    print("  maiores:", "; ".join(f"{dt(e['d'])} {e['a']:+.1f}%" for e in sorted(ev, key=lambda e: -abs(e["a"]))[:8]))


def relatorio():
    ts = []
    for e in eventos():
        x, sg = medir(e["d"]), 1 if e["a"] > 0 else -1
        if not x: continue
        c = [y[2] for q in e["ctrl"] for y in [medir(q)] if y]
        ts.append({"ent": e["d"] + DIA, "a": e["a"], "sg": sg, "toks": [s for s, _ in x[0]], "r": sg * x[1], "exc": sg * x[2], "dpl": sg * (x[2] - med(c)) if len(c) >= 3 else None})
    with ThreadPoolExecutor(24) as ex:
        fs = ex.map(lambda t: med([100 * D.funding(s, t["ent"], t["ent"] + HOLD * DIA) for s in t["toks"]]), ts)
        for t, f in zip(ts, fs): t["f"] = -t["sg"] * f; t["liq"] = t["r"] - CUSTO + t["f"]
    print(f"=== 197: {len(ts)} trades, {len({t['ent'] // (7 * DIA) for t in ts})} semanas")
    if len(ts) < 30: print("DECISAO: SEM AMOSTRA"); return
    ic = [boot(ts, k, "DECIDE " + r, Q) for k, r in (("liq", "liquido"), ("exc", "excesso"), ("dpl", "excesso - controle"))]
    p1, p2 = ([t["liq"] for t in ts if (t["ent"] < ms(2025, 1)) == x] for x in (True, False))
    print(f"  liquido 2023-24 {med(p1):+.2f}% (n={len(p1)}) | 2025-26 {med(p2):+.2f}% (n={len(p2)})")
    crit = [x[1] > 0 for x in ic] + [med(p1) > 0 and med(p2) > 0]
    print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA", "\ndescritivos (nao decidem):")
    for k, r in (("liq", "liquido, IC95"), ("exc", "excesso, IC95"), ("dpl", "excesso - controle, IC95"), ("f", "funding")): boot(ts, k, r)
    boot([t for t in ts if t["sg"] > 0], "exc", "excesso, altas da NVDA"); boot([t for t in ts if t["sg"] < 0], "exc", "excesso, quedas da NVDA")
    boot([t for t in ts if abs(t["a"]) >= 5], "exc", "excesso, |anormal| >= 5%")
    xs = sorted(ts, key=lambda t: t["liq"]); print(f"  mediana {xs[len(xs) // 2]['liq']:+.2f}% | positivos {sum(t['liq'] > 0 for t in ts)}/{len(ts)}")
    print("   ", "; ".join(f"{dt(t['ent'])} {'C' if t['sg'] > 0 else 'V'} {t['liq']:+.0f}%" for t in xs[:4] + xs[-4:]))


if __name__ == "__main__":
    P.carregar(); {"contar": contar, "relatorio": relatorio}[sys.argv[1]]()
