"""
Estudo 199 (30/12/2026) -- a moeda entra na primeira pagina do CoinMarketCap (100 primeiras). PRE-REGISTRADO antes de
olhar qualquer retorno depois do cruzamento; antes do registro so contei eventos. Tentativa unica. 3o de ate 10 da rodada 197-206.

HIPOTESE: a pagina inicial do CoinMarketCap lista exatamente 100 moedas. Passar da 101 para a 100 poe a moeda na vitrine
do varejo sem que nada mude no projeto (Barber e Odean 2008: o varejo compra o que ve). Sentido fixo: COMPRAR.
DADO NOVO: posicao semanal no CoinMarketCap, como aparecia na data (dados_cmc_rank.py).
SINAL: posicao <= 100 na foto de domingo e > 100 em TODAS as 13 fotos anteriores.
TRADE: compra na abertura de terca (um dia de folga), vende 14 dias depois. Sem stop. Custo 0.5% + funding real.
Volume medio de 30 dias >= US$ 5 mi/dia, >= 60 dias de perpetuo; a mesma moeda so volta depois que o trade termina.
EXCESSO: contra a media das 50 de maior volume (sem BTC), nas mesmas datas.
CONTROLE (decide se e a vitrine): moedas que cruzaram outra linha pela primeira vez em 13 semanas (60, 70, 80, 120, 130, 140,
150, 175 ou 200) sem cruzar a 100, a ate 56 dias e com retorno de 28 dias a
+-20 pontos ou +-40% do valor, o que for maior; ate 20 sorteadas, >= 5 para contar.
CRITERIO (bootstrap por semana): PASSA se liquido, excesso e excesso - controle tiverem IC de 99.5% inteiro > 0 e o
liquido medio for > 0 em 2020-23 e em 2024-26. n < 30 ou < 20 semanas: SEM AMOSTRA.
SE PASSAR: repetir sem ajuste em dado nao visto (moedas so da Bybit, dados_bybit.py).

Uso: python replay_top100.py contar | relatorio
"""
import calendar, json, random, sys, time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

import dados_cmc as C
import dados_cmc_rank as R
import replay_deslistagem as D
import replay_emissao as E
import replay_presos as P
from replay_spot_perp_2020 import boot, ms

DIA, SEM, K, VM, dt, Q = P.DIA, 7 * P.DIA, P.K, P.VM, P.dt, .005
P.SINAL[199], P.HOLD[199] = 1, 14
LINHAS, FORA = (60, 70, 80, 120, 130, 140, 150, 175, 200), 999
med = lambda x: sum(x) / len(x) if x else float("nan")


def candidatos():
    fotos = {calendar.timegm(d.timetuple()) * 1000: {int(i): r for i, r in json.load(open(R.fp(d))).items()} for d in C.datas()}
    ev, ct = [], []
    for s in sorted(E.LIG):
        i, k, livre, ini = E.LIG[s][0], K[s], 0, min(K[s])
        for d in sorted(fotos):
            e = d + DIA; ant = [fotos[d - j * SEM].get(i, FORA) for j in range(1, 14) if d - j * SEM in fotos]
            if len(ant) < 13 or e not in k or d not in k or d - 28 * DIA not in k or e - ini < 60 * DIA or VM[s].get(e, 0) < 5e6 or e + 15 * DIA > P.T1: continue
            r, m = fotos[d].get(i, FORA), min(ant); x = {"s": s, "d": e, "pos": r, "de": ant[0], "r": 100 * (k[d][3] / k[d - 28 * DIA][3] - 1)}
            if r <= 100 < m:
                if e >= livre: ev.append(x); livre = e + 14 * DIA
            elif any(r <= n < m for n in LINHAS): ct.append(x)
    rnd = random.Random(42); ev.sort(key=lambda x: (x["d"], x["s"]))
    for x in ev:
        viz = [y for y in ct if abs(y["d"] - x["d"]) <= 56 * DIA and abs(y["r"] - x["r"]) <= max(20, .4 * abs(x["r"])) and y["s"] != x["s"]]
        x["ctrl"] = [(y["s"], y["d"]) for y in rnd.sample(viz, min(20, len(viz)))]
    return ev, ct


def contar():
    ev, ct = candidatos()
    print(f"199: {len(ev)} eventos, {len({e['s'] for e in ev})} moedas, {len({e['d'] // SEM for e in ev})} semanas, >= 5 controles {sum(len(e['ctrl']) >= 5 for e in ev)} (de {len(ct)}) | {dict(sorted(Counter(dt(e['d'], '%Y') for e in ev).items()))}")
    q = lambda v: [round(sorted(v)[int(len(v) * p)], 1) for p in (.1, .5, .9)]
    print("   posicao nova", q([e["pos"] for e in ev]), "| de", q([e["de"] for e in ev]), "| retorno 28d antes", q([e["r"] for e in ev]))
    print("  ", "; ".join(f"{e['s']} {dt(e['d'])} {e['de']}->{e['pos']}" for e in random.Random(1).sample(ev, min(14, len(ev)))))


def relatorio():
    ev, _ = candidatos(); ts = []
    for e in ev:
        t = P.trade(199, e["s"], e["d"])
        if t:
            c = [x["exc"] for y in e["ctrl"] for x in [P.trade(199, *y)] if x]
            ts.append({**t, "pos": e["pos"], "dpl": t["exc"] - med(c) if len(c) >= 5 else None})
    with ThreadPoolExecutor(24) as ex:
        for t, f in zip(ts, ex.map(lambda t: 100 * D.funding(t["s"], t["ent"], t["sai"]), ts)): t["f"] = -f; t["liq"] = t["r"] - P.CUSTO - f
    print(f"=== 199: {len(ts)} trades, {len({t['s'] for t in ts})} moedas, {len({t['ent'] // SEM for t in ts})} semanas")
    if len(ts) < 30: print("DECISAO: SEM AMOSTRA"); return
    ic = [boot(ts, k, "DECIDE " + r, Q) for k, r in (("liq", "liquido"), ("exc", "excesso"), ("dpl", "excesso - controle"))]
    p1, p2 = ([t["liq"] for t in ts if (t["ent"] < ms(2024, 1)) == x] for x in (True, False))
    print(f"  liquido 2020-23 {med(p1):+.2f}% (n={len(p1)}) | 2024-26 {med(p2):+.2f}% (n={len(p2)})")
    crit = [x[1] > 0 for x in ic] + [med(p1) > 0 and med(p2) > 0]
    print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA", "\ndescritivos (nao decidem):")
    for k, r in (("liq", "liquido, IC95"), ("exc", "excesso, IC95"), ("dpl", "excesso - controle, IC95"), ("f", "funding")): boot(ts, k, r)
    boot([t for t in ts if t["pos"] >= 90], "dpl", "entrou raspando (90 a 100), exc - ctrl")
    xs = sorted(ts, key=lambda t: t["liq"]); boot(xs[:-3], "liq", "liquido sem os 3 maiores")
    print("   ", " | ".join(f"{a}: n={len(x)} liq {med([t['liq'] for t in x]):+.1f} exc {med([t['exc'] for t in x]):+.1f}" for a in range(2020, 2027) for x in [[t for t in ts if dt(t['ent'], '%Y') == str(a)]] if x))
    print(f"  mediana {xs[len(xs) // 2]['liq']:+.2f}% | positivos {sum(t['liq'] > 0 for t in ts)}/{len(ts)}")
    print("   ", "; ".join(f"{t['s']} {dt(t['ent'])} {t['liq']:+.0f}%" for t in xs[:4] + xs[-4:]))


if __name__ == "__main__":
    P.carregar(); E.ligar(); {"contar": contar, "relatorio": relatorio}[sys.argv[1]]()
