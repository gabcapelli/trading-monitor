"""
Estudo 178 (28/12/2026) -- KuCoin, Bybit ou OKX passam a pagar rendimento extra numa moeda: vender o perpetuo por 7 dias.
PRE-REGISTRADO antes de olhar qualquer preco destes avisos (so titulos, datas e volumes). Tentativa unica.

ORIGEM: o 177 (comprar na promocao da Binance) falhou, e a observacao POSTERIOR foi que em 7 dias a moeda
fica 2.66% abaixo das parecidas (IC95 [-4.68, -0.56]). Escolhido depois de ver o dado, so vale se
repetir em avisos independentes. Sentido e prazo ficam fixos aqui: VENDER, 7 dias.
MECANISMO: o projeto (ou a corretora) paga para segurar a moeda na mao do publico quando ha oferta a
escoar; a emissao do premio e mais oferta. Mesma direcao do 91 e do 108.
CONTRA: poder baixo (n < 100) e o efeito visto no 177 foi garimpado; o normal e encolher.

EVENTOS: avisos_earn_outras.py (so pelo titulo): rendimento de UMA moeda, travada ela mesma. Fora: moeda
promovida pela Binance a ate 14 dias (avisos do 177), a mesma moeda em qualquer das tres ha menos de 7 dias.
ELEGIVEL: perp da Binance com >= 35 dias e volume medio de 30 dias entre US$ 5 milhoes e US$ 1 bilhao/dia
(o teto equivale aos US$ 200 milhoes a vista do 177).
OPERACAO: vende na primeira abertura de hora >= 60 min depois do aviso, recompra 168 h depois. Sem stop.
Custo 0.5% e funding real.
EXCESSO: contra vender, nas mesmas horas, 20 outros perpetuos sorteados (semente 42) da mesma faixa.
PLACEBO: o mesmo trade 720 h antes. Retorno acima de 1000% em controle = troca de moeda, descartado.

CRITERIO (bootstrap por semana, 5000, IC95, semente 42): PASSA se
  1) liquido com IC95 inteiro > 0;  2) excesso com IC95 inteiro > 0;
  3) excesso - excesso do placebo com IC95 inteiro > 0;
  4) liquido medio > 0 em 2020-23 e em 2024-26.
n < 30 = SEM AMOSTRA.
DESCRITIVOS (nao decidem): por corretora; saida em 72 h; por ano; mediana, pior, sem os 3 maiores.

Uso (de dentro de monitor/): python replay_earn_venda.py contar | relatorio
"""
import random, sys, time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import avisos_earn as A
import avisos_earn_outras as O
import dados_diarios as DD
import replay_deslistagem as D
import replay_livro as L
from replay_pump_coreano import base
from replay_spot_perp_2020 import boot, ms

H, DIA = D.H, D.DIA
T1, T_MEIO, VMIN, VMAX, CUSTO, N_CTRL, HS = ms(2026, 12), ms(2024, 1), 5e6, 1e9, .5, 20, 168
VOL, PX = {}, {}
dt = lambda t, f="%Y-%m-%d": datetime.fromtimestamp(t / 1000, timezone.utc).strftime(f)


def faixa(s, d):
    v = VOL[s]
    if v.get(d - 35 * DIA, 0) <= 0 or v.get(d - DIA, 0) <= 0:
        return False
    return VMIN <= sum(v.get(d - i * DIA, 0) for i in range(1, 31)) / 30 <= VMAX


def eventos():
    com = set(L.simbolos())
    with ThreadPoolExecutor(16) as ex:
        VOL.update(ex.map(lambda s: (s, {t: c[2] for t, c in DD.ler("futures/um", s, "2023-02").items()} | (L.volume(s) if s in com else {})), DD.perpetuos()))
    bn, ult, out, rnd = {}, {}, [], random.Random(42)
    for t, c, _ in A.eventos():
        bn.setdefault(c, []).append(t)
    for t, s, tit, corr in sorted((t, s, tit, c) for c in ("kucoin", "bybit", "okx") for t, s, tit in O.eventos(c)):
        ent, d = -(-(t + H) // H) * H, t // DIA * DIA
        if ent + HS * H >= T1 or not faixa(s, d) or any(abs(t - b) < 14 * DIA for b in bn.get(base(s), ())) or t - ult.get(s, 0) < 7 * DIA:
            continue
        ult[s] = t
        outros = [x for x in sorted(VOL) if x != s and faixa(x, d)]
        out.append({"s": s, "t": t, "ent": ent, "tit": tit, "corr": corr, "ctrl": rnd.sample(outros, min(N_CTRL, len(outros)))})
    return out


def contar():
    ev = eventos()
    print(f"elegiveis {len(ev)} | {len({e['s'] for e in ev})} moedas, {len({e['t'] // (7 * DIA) for e in ev})} semanas | {dict(Counter(e['corr'] for e in ev))} | {dict(Counter(dt(e['t'], '%Y') for e in ev))}")
    for e in ev:
        print("  ", dt(e["t"]), e["corr"], e["s"], "|", e["tit"][:100])


def ret(s, a, b):
    x, y = PX.get((s, dt(a, "%Y-%m")), {}).get(a), PX.get((s, dt(b, "%Y-%m")), {}).get(b)
    r = 100 * (y / x - 1) if x and y else None
    return None if r is not None and r > 1000 else r


def par(e, a, b):
    r, cs = ret(e["s"], a, b), [x for s in e["ctrl"] for x in [ret(s, a, b)] if x is not None]
    return (r, sum(cs) / len(cs) - r) if r is not None and len(cs) >= 10 else (None, None)


def trades(ev, hs=HS):
    out = []
    for e in ev:
        a, b = e["ent"], e["ent"] + hs * H
        r, x = par(e, a, b)
        if r is None:
            continue
        p, f = par(e, a - 720 * H, b - 720 * H)[1], 100 * D.funding(e["s"], a, b)
        out.append({**e, "r": r, "f": f, "exc": x, "dpl": None if p is None else x - p, "liq": -r - CUSTO + f})
    return out


def relatorio():
    ev = eventos()
    nec = {(s, dt(e["ent"] + h * H, "%Y-%m")) for e in ev for s in [e["s"]] + e["ctrl"] for h in (-720, -648, -552, 0, 72, 168)}
    with ThreadPoolExecutor(16) as ex:
        for k, v in zip(nec, ex.map(lambda k: D.klines_mes("futures/um", *k), nec)):
            PX[k] = {t: x[0] for t, x in v.items() if x[4] > 0}
        list(ex.map(lambda e: D.funding(e["s"], e["ent"], e["ent"] + HS * H), ev))
    ts = trades(ev)
    print(f"avisos {len(ev)} -> {len(ts)} trades, {len({t['s'] for t in ts})} moedas, {len({t['ent'] // (7 * DIA) for t in ts})} semanas")
    if len(ts) < 30:
        print("DECISAO: SEM AMOSTRA"); return
    a = boot(ts, "liq", "DECIDE liquido"); b = boot(ts, "exc", "DECIDE excesso sobre vender parecidas"); c = boot(ts, "dpl", "DECIDE excesso - placebo -720h")
    med = lambda x, k="liq": sum(t[k] for t in x) / len(x) if x else float("nan")
    p1, p2 = [t for t in ts if t["ent"] < T_MEIO], [t for t in ts if t["ent"] >= T_MEIO]
    print(f"  liquido 2020-23 {med(p1):+.3f}% (n={len(p1)}) | 2024-26 {med(p2):+.3f}% (n={len(p2)})")
    crit = [a[1] > 0, b[1] > 0, c[1] > 0, med(p1) > 0 and med(p2) > 0]
    print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA")
    print("descritivos (nao decidem):")
    boot(ts, "f", "funding (+ = vendido recebe)")
    for corr in ("kucoin", "bybit", "okx"):
        x = [t for t in ts if t["corr"] == corr]; boot(x, "liq", corr + " liq"); boot(x, "exc", corr + " excesso")
    x = trades(ev, 72); boot(x, "liq", "saida em 72h liq"); boot(x, "exc", "saida em 72h excesso")
    for ano in range(2020, 2027):
        x = [t for t in ts if ms(ano, 1) <= t["ent"] < ms(ano + 1, 1)]; print(f"    {ano}: n={len(x)} liq {med(x):+.2f}% exc {med(x, 'exc'):+.2f}%")
    xs = sorted(ts, key=lambda t: t["liq"]); boot(xs[:-3], "liq", "sem os 3 maiores liq")
    print(f"  mediana liq {xs[len(xs) // 2]['liq']:+.3f}% | mediana excesso {sorted(t['exc'] for t in ts)[len(ts) // 2]:+.3f}% | positivos {sum(t['liq'] > 0 for t in xs)}/{len(xs)}")
    for t in xs[:3] + xs[-3:]:
        print(f"    {t['corr']:<7}{t['s']:<13}{dt(t['ent'], '%Y-%m-%d %H:%M')} ret {t['r']:+.2f}% exc {t['exc']:+.2f}% | {t['tit'][:60]}")


if __name__ == "__main__":
    t = time.time(); {"contar": contar, "relatorio": relatorio}[sys.argv[1]](); print(f"[{time.time() - t:.0f}s]", file=sys.stderr)
