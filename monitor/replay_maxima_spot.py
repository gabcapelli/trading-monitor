"""
Estudo 182 (29/12/2026) -- REPETICAO do 179 em dado que ele nao usou. PRE-REGISTRADO antes de
olhar qualquer retorno destes eventos; antes do registro so contei. Tentativa unica.

POR QUE: o 179 passou, mas e um entre ~180 estudos; um PASSA por sorte era esperado. A mesma regra,
sem ajuste, em eventos que o 179 nao viu.

EVENTOS: spot USDT da Binance, inclusive deslistados, 2018 a 30/11/2026, so quando a moeda NAO era
elegivel no 179: sem perpetuo naquele dia, ou perpetuo com menos de 60 dias. Fora: ouro, bitcoin e
staking embrulhados, e evento a menos de 14 dias de um evento do 179 na mesma moeda.
REGRA (a do 179): fechamento diario > maior fechamento da historia no par, feito ha >= 30 dias; >= 60
dias de par. Compra na abertura do dia seguinte, vende 14 dias depois, sem stop.
MUDA SO O NECESSARIO: volume medio de 30 dias >= US$ 1 mi/dia (no spot sem perpetuo, 5 mi deixaria
poucas moedas); sem funding. Custo 0.5%.
EXCESSO: contra a media de todos os pares spot elegiveis no dia (60 dias, 1 mi), sem a propria moeda.
CONTROLE: o do 179 (maxima de 30 dias ainda <= 70% da maxima historica, alta parecida, +-15 dias).
CRITERIO (bootstrap por semana, IC95): CONFIRMA se liquido > 0 e excesso - controle > 0 com IC95
inteiro acima de zero. NAO CONFIRMA se a media do liquido ou de excesso - controle for <= 0. No meio:
INCONCLUSIVO. n < 30 ou < 20 semanas: SEM AMOSTRA.
Retorno acima de 1000% e tratado como troca de contrato e sai (caso COCOS, 01/2021).

Uso: python replay_maxima_spot.py contar | relatorio
"""
import random, sys, time
from bisect import bisect_right
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import dados_diarios as DD, replay_maxima_forca as M
from replay_maxima_forca import DIA, dt, ms
from replay_spot_perp_2020 import boot

FORA = {"PAXGUSDT", "XAUTUSDT", "WBTCUSDT", "WBETHUSDT", "BETHUSDT", "BNSOLUSDT", "BFUSDUSDT", "BTCUSDT"}
S, VOL, T1 = {}, {}, ms(2026, 12)


def eventos():
    M.carregar(); perp = dict(M.K); e179 = {}
    for e in M.ev179()[0]:
        e179.setdefault(e["s"], []).append(e["d"])
    with ThreadPoolExecutor(16) as ex:
        S.update({s: k for s, k in ex.map(lambda s: (s, {t: v for t, v in DD.ler("spot", s, M.ATE).items() if v[2] > 0}), [s for s in DD.spot_usdt() if s not in FORA]) if k})
    ath, com = [], []
    for s, k in S.items():
        dias = sorted(k); acc, v = 0.0, {}
        for d in range(dias[0], dias[-1] + DIA, DIA):
            v[d] = acc / 30; acc += k[d][2] if d in k else 0; acc -= k[d - 30 * DIA][2] if d - 30 * DIA in k else 0
        VOL[s] = {d for d in dias if d - dias[0] >= 60 * DIA and v[d] >= 1e6}
        nomes = [n for n in (s, "1000" + s) if n in perp]
        ini = min((min(perp[n]) for n in nomes), default=None); fim = max((max(perp[n]) for n in nomes), default=None)
        mx, qd, livre = 0, 0, 0
        for d in dias:
            c = k[d][1]; ok = d in VOL[s] and d - DIA in k and d + 15 * DIA <= T1 and d >= ms(2018, 1)
            r = 100 * (c / k[d - DIA][1] - 1) if ok else None
            if ok and c > mx:
                eleg = ini is not None and ini + 60 * DIA <= d <= fim
                perto = any(abs(d - x) < 14 * DIA for n in nomes for x in e179.get(n, ()))
                if d - qd >= 30 * DIA and d >= livre and not eleg and not perto:
                    ath.append({"s": s, "d": d, "r": r}); livre = d + 14 * DIA
            elif ok and c <= .7 * mx and c > max((k[x][1] for x in range(d - 30 * DIA, d, DIA) if x in k), default=1e99):
                com.append({"s": s, "d": d, "r": r})
            if c > mx: mx, qd = c, d
    com.sort(key=lambda e: e["d"]); ds, rnd = [e["d"] for e in com], random.Random(42)
    ath.sort(key=lambda e: (e["d"], e["s"]))
    for e in ath:
        viz = [x for x in com[bisect_right(ds, e["d"] - 15 * DIA - 1):bisect_right(ds, e["d"] + 15 * DIA)] if abs(x["r"] - e["r"]) <= 5 and x["s"] != e["s"]]
        e["ctrl"] = rnd.sample(viz, min(20, len(viz)))
    return ath


def ret(s, a):
    k = S[s]; b = a + 14 * DIA
    if a not in k: return None
    if b in k: r = 100 * (k[b][0] / k[a][0] - 1)
    else: r = 100 * (k[max(d for d in k if d < b)][1] / k[a][0] - 1)
    return r if r < 1000 else None


MED = {}
def exc(s, d):
    r = ret(s, d + DIA)
    if d not in MED: MED[d] = {u: x for u in S if d in VOL[u] for x in [ret(u, d + DIA)] if x is not None}
    m = [x for u, x in MED[d].items() if u != s]
    return (r, r - sum(m) / len(m)) if r is not None and len(m) >= 10 else (None, None)


def contar(ev):
    print(f"182: {len(ev)} eventos, {len({e['s'] for e in ev})} moedas, {len({e['d'] // (7 * DIA) for e in ev})} semanas, com >= 5 controles {sum(len(e['ctrl']) >= 5 for e in ev)} | {dict(sorted(Counter(dt(e['d'], '%Y') for e in ev).items()))}")


def relatorio(ev):
    contar(ev); ts = []
    for e in ev:
        r, x = exc(e["s"], e["d"])
        if r is None: continue
        c = [y for q in e["ctrl"] for y in [exc(q["s"], q["d"])[1]] if y is not None]
        ts.append({"s": e["s"], "ent": e["d"] + DIA, "liq": r - .5, "exc": x, "dpl": x - sum(c) / len(c) if len(c) >= 5 else None})
    if len(ts) < 30 or len({t["ent"] // (7 * DIA) for t in ts}) < 20: print("DECISAO: SEM AMOSTRA"); return
    a = boot(ts, "liq", "DECIDE liquido"); boot(ts, "exc", "excesso (desc.)"); c = boot(ts, "dpl", "DECIDE excesso - controle")
    print("DECISAO:", "CONFIRMA" if a[1] > 0 and c[1] > 0 else "NAO CONFIRMA" if a[0] <= 0 or c[0] <= 0 else "INCONCLUSIVO")
    med = lambda x, k="liq": sum(t[k] for t in x) / len(x)
    for ano in range(2018, 2027):
        x = [t for t in ts if dt(t["ent"], "%Y") == str(ano)]
        if x: print(f"    {ano}: n={len(x)} liq {med(x):+.2f}% exc {med(x, 'exc'):+.2f}%")
    xs = sorted(ts, key=lambda t: t["liq"]); boot(xs[:-3], "liq", "sem os 3 maiores")
    print(f"  mediana {xs[len(xs)//2]['liq']:+.2f}% | positivos {sum(t['liq'] > 0 for t in xs)}/{len(xs)}")
    for t in xs[:3] + xs[-5:]: print(f"    {t['s']:<14}{dt(t['ent'])} liq {t['liq']:+.1f}% exc {t['exc']:+.1f}%")


if __name__ == "__main__":
    ev = eventos(); {"contar": contar, "relatorio": relatorio}[sys.argv[1]](ev)
