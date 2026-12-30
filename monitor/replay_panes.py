"""
Estudo 198 (30/12/2026) -- a corretora cai no meio do movimento; operar contra quando ela volta. PRE-REGISTRADO
antes de olhar qualquer retorno depois da volta; antes do registro so contei panes e medi o movimento DURANTE elas.
Tentativa unica. 2o de ate 10 da rodada 197-206.

HIPOTESE: com Coinbase ou Kraken fora do ar, parte de quem tomaria o outro lado fica trancada para fora. O preco
exagera com menos gente no mercado e devolve quando a corretora volta. Sentido fixo: CONTRA o movimento da pane.
DADO NOVO: paginas de status (Statuspage) da Coinbase, Coinbase Exchange e Kraken, com hora de abertura e de solucao
(dados_status.py). So pane de plataforma (site, aplicativo, API, motor), minor/major/critical, de 5 min a 24 h.
SINAL: BTC andou >= 1.5% entre a hora cheia anterior ao inicio (menos 1 h) e a primeira hora cheia depois da solucao.
TRADE: na primeira hora cheia depois da solucao, metade BTC e metade ETH (perpetuos), contra o movimento, por 24 h.
Sem stop. Custo 0.18% + funding real. Uma pane nova so conta depois que o trade anterior termina.
CONTROLE (o que decide se a pane importa): movimentos do BTC no mesmo sentido, na mesma duracao e com tamanho entre 0,8x e
1,25x, a ate 90 dias, sem pane em +-24 h; media de ate 20 sorteados com >= 24 h entre si, >= 5 para contar.
CRITERIO (bootstrap por semana): PASSA se liquido e trade - controle tiverem IC de 99.5% inteiro > 0 e o liquido medio
for > 0 em 2020-22 e em 2023-26. Nao ha excesso sobre o mercado: BTC e ETH sao o mercado, e o controle faz esse papel.
n < 30 ou < 20 semanas: SEM AMOSTRA. SE PASSAR: repetir sem ajuste em dado nao visto.

Uso: python replay_panes.py contar | relatorio
"""
import json, os, random, re, sys, time
from collections import Counter

import replay_deslistagem as D
from replay_spot_perp_2020 import boot, ms

H, DIA, Q, CUSTO, MIN = 3600000, 86400000, .005, .18, 1.5
T0, T1 = ms(2019, 12), ms(2026, 12)
PROD = re.compile(r"onramp|prediction|\bdex\b|loan|stellar|transactions?$|service provider|xstocks|equit|kraken pro desktop|live chat|documentation|ideal|interac|plaid|web3|polygon|staked|account creation|badger|form\b", re.I)
B, E = ({t: v[0] for t, v in D.klines("futures/um", s, T0, T1 - 1).items()} for s in ("BTCUSDT", "ETHUSDT"))
f = lambda t: time.strftime("%Y-%m-%d %H:%M", time.gmtime(t / 1000))
med = lambda x: sum(x) / len(x) if x else float("nan")


def panes():
    g = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_status", "panes.json")))
    return sorted((x for x in g if x["fim"] and 5 * 60000 <= x["fim"] - x["criado"] <= DIA and not PROD.search(x["nome"])), key=lambda x: x["fim"])


def bruto(t, sg):
    """retorno de 24 h da cesta BTC+ETH no sentido sg"""
    if any(k not in X for k in (t, t + DIA) for X in (B, E)): return None
    return sg * 50 * (B[t + DIA] / B[t] + E[t + DIA] / E[t] - 2)


def eventos():
    ps, ev, livre = panes(), [], 0
    ocup = {h for x in ps for h in range((x["criado"] - DIA) // H, (x["fim"] + DIA) // H + 1)}
    rnd = random.Random(42)
    for x in ps:
        a, b = (x["criado"] // H - 1) * H, (x["fim"] // H + 1) * H
        if a not in B or b not in B or b < livre or b + DIA >= T1: continue
        m = 100 * (B[b] / B[a] - 1)
        if abs(m) < MIN: continue
        livre, dur, c = b + DIA, b - a, []
        for t in range(b - 90 * DIA, b + 90 * DIA, H):
            if t // H not in ocup and t in B and t - dur in B and t + DIA in B and .8 <= (100 * (B[t] / B[t - dur] - 1)) / m <= 1.25: c.append(t)
        rnd.shuffle(c); esc = []
        for t in c:
            if len(esc) < 20 and all(abs(t - u) >= DIA for u in esc): esc.append(t)
        ev.append({"x": x, "ent": b, "m": m, "ctrl": esc})
    return ev


def contar():
    ev = eventos(); print(f"198: {len(panes())} panes, {len(ev)} eventos, {len({e['ent'] // (7 * DIA) for e in ev})} semanas, >= 5 controles {sum(len(e['ctrl']) >= 5 for e in ev)}")
    print("  ", dict(sorted(Counter(f(e["ent"])[:4] for e in ev).items())), Counter(e["x"]["corretora"] for e in ev), "altas", sum(e["m"] > 0 for e in ev), "| duracao mediana h", sorted((e["x"]["fim"] - e["x"]["criado"]) / H for e in ev)[len(ev) // 2])
    print("  ", Counter(e["x"]["nome"] for e in ev).most_common(60))


def relatorio():
    ts = []
    for e in eventos():
        sg = -1 if e["m"] > 0 else 1; r = bruto(e["ent"], sg)
        if r is None: continue
        fd = -sg * 50 * sum(D.funding(s, e["ent"], e["ent"] + DIA) for s in ("BTCUSDT", "ETHUSDT"))
        c = [y for t in e["ctrl"] for y in [bruto(t, sg)] if y is not None]
        ts.append({"ent": e["ent"], "sg": sg, "m": e["m"], "imp": e["x"]["impacto"], "cor": e["x"]["corretora"], "r": r, "liq": r - CUSTO + fd, "dpl": r - med(c) if len(c) >= 5 else None})
    print(f"=== 198: {len(ts)} trades, {len({t['ent'] // (7 * DIA) for t in ts})} semanas")
    if len(ts) < 30: print("DECISAO: SEM AMOSTRA"); return
    ic = [boot(ts, "liq", "DECIDE liquido", Q), boot(ts, "dpl", "DECIDE trade - controle", Q)]
    p1, p2 = ([t["liq"] for t in ts if (t["ent"] < ms(2023, 1)) == x] for x in (True, False))
    print(f"  liquido 2020-22 {med(p1):+.2f}% (n={len(p1)}) | 2023-26 {med(p2):+.2f}% (n={len(p2)})")
    crit = [x[1] > 0 for x in ic] + [med(p1) > 0 and med(p2) > 0]
    print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA", "\ndescritivos (nao decidem):")
    boot(ts, "liq", "liquido, IC95"); boot(ts, "dpl", "trade - controle, IC95")
    for r, c in (("comprado (pane na queda)", lambda t: t["sg"] > 0), ("vendido (pane na alta)", lambda t: t["sg"] < 0), ("major e critical", lambda t: t["imp"] != "minor"),
                 ("so Coinbase", lambda t: t["cor"] != "kraken"), ("movimento >= 3%", lambda t: abs(t["m"]) >= 3)): boot([t for t in ts if c(t)], "liq", r)
    xs = sorted(ts, key=lambda t: t["liq"]); print(f"  mediana {xs[len(xs) // 2]['liq']:+.2f}% | positivos {sum(t['liq'] > 0 for t in ts)}/{len(ts)}")
    print("   ", "; ".join(f"{f(t['ent'])[:10]} {'C' if t['sg'] > 0 else 'V'} {t['liq']:+.1f}%" for t in xs[:4] + xs[-4:]))


if __name__ == "__main__":
    {"contar": contar, "relatorio": relatorio}[sys.argv[1]]()
