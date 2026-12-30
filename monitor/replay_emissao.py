"""
Estudos 195 e 196 (30/12/2026) -- EMISSAO LIQUIDA de tokens. PRE-REGISTRADOS antes de olhar qualquer
retorno depois do sinal; antes do registro so contei eventos e validei o dado. Uma tentativa cada.

HIPOTESE: anomalia da emissao liquida das acoes (Pontiff e Woodgate 2008; recompras: Ikenberry 1995).
Quem emite muito rende menos nos meses seguintes, quem encolhe rende mais. Em cripto a emissao vai para
time, fundos e mineradores, que vendem aos poucos. Nao e o dia do desbloqueio (25, 90), e o ritmo de 13 semanas.
DADO NOVO: fotos semanais do CoinMarketCap (dados_cmc.py), do fechamento de domingo, com a oferta que se
via na data. Cada perpetuo e ligado a uma moeda por simbolo + preco a ate 5% em >= 80% das semanas.
CRESCIMENTO: oferta em circulacao hoje / 13 semanas antes, cada ponta = mediana das 3 ultimas fotos
(tira erro de uma semana so; tudo ja publicado no dia do sinal).

195 -- EMITE MUITO, VENDER 28 dias: crescimento entre +20% e +300%. Stop de +30%.
196 -- QUEIMA DE VERDADE, COMPRAR 28 dias: oferta em circulacao entre -50% e -2% E oferta total <= -1%
 (sem isso, a maior parte das quedas e reclassificacao do CMC). Sem stop.

TRADE: foto de domingo, um dia de folga, entrada na abertura de TERCA (00:00 UTC), saida 28 dias depois.
Custo 0.5% + funding real. Volume medio de 30 dias >= US$ 5 mi/dia, >= 90 dias de perpetuo; a mesma moeda
so volta depois que o trade anterior termina. Deslistada: ultimo fechamento. Dados ate 30/11/2026.
EXCESSO: contra operar no mesmo sentido, nas mesmas datas, a media das 50 de maior volume (sem BTC).
CONTROLE: moedas com oferta parada (0 a +3%) na mesma data e com retorno de 28 dias a +-15 pontos; media
de ate 20 sorteadas, >= 5 para contar.
CRITERIO (bootstrap por blocos de 4 semanas, o prazo do trade; IC de 97.5% = 95% dividido por 2 testes):
PASSA se liquido, excesso e excesso - controle tiverem IC inteiro > 0 e o liquido medio for > 0 em
2020-23 e em 2024-26. n < 30 trades ou < 20 blocos: SEM AMOSTRA.
Nao variar limiar, janela, prazo ou stop, nem testar o lado contrario sobre estes eventos.

Uso: python replay_emissao.py contar | relatorio
"""
import calendar, json, random, sys, time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from statistics import median

import dados_cmc as C
import replay_deslistagem as D
import replay_presos as P
from replay_spot_perp_2020 import ms

DIA, K, VM, dt = P.DIA, P.K, P.VM, P.dt
JAN, HOLD, Q = 13 * 7 * DIA, 28, .025
P.SINAL.update({195: -1, 196: 1}); P.HOLD.update({195: HOLD, 196: HOLD})
OF, TOT, LIG = {}, {}, {}              # OF[s] = {domingo_ms: oferta em circulacao}; TOT = oferta total


def ligar():
    """Liga cada perpetuo a UMA moeda do CMC: simbolo igual e preco a ate 5% do perpetuo em >= 80% das semanas comuns."""
    fotos = {}
    for d in C.datas():
        t = calendar.timegm(d.timetuple()) * 1000
        fotos[t] = json.load(open(C.fp(d)))
    for s, k in K.items():
        b = C.base(s); pref = s[:-4][:len(s) - 4 - len(b)]
        esc = {"": 1, "1000": 1e3, "10000": 1e4, "1000000": 1e6, "1M": 1e6}[pref]
        bate, tem, of, to = Counter(), Counter(), defaultdict(dict), defaultdict(dict)
        for t, f in fotos.items():
            for i, p, circ, tot, ent in f.get(b, []):
                if circ: of[i][t] = circ
                if tot: to[i][t] = tot
                if t in k and p:
                    tem[i] += 1
                    # a foto pode ser do comeco ou do fim do domingo: aceita abertura ou fechamento
                    bate[i] += any(abs(p * esc / x - 1) <= .05 for x in (k[t][0], k[t][3]))
        if bate:
            i = max(bate, key=lambda x: (bate[x], bate[x] / tem[x]))
            if bate[i] >= 4 and bate[i] / tem[i] >= .8:
                OF[s], TOT[s] = dict(of[i]), dict(to[i]); LIG[s] = (i, bate[i], tem[i])


def cresc(o, d):
    pontas = [[o[t] for t in (x, x - 7 * DIA, x - 14 * DIA) if t in o] for x in (d - JAN, d)]
    return 100 * (median(pontas[1]) / median(pontas[0]) - 1) if all(len(p) == 3 for p in pontas) else None


def candidatos():
    ev, ct = {195: [], 196: []}, defaultdict(list)
    ini, livre = {s: min(k) for s, k in K.items()}, defaultdict(int)
    for d in sorted({t for o in OF.values() for t in o}):
        for s in sorted(OF):
            k = K[s]; e = d + DIA                            # decide na segunda; entra na abertura de terca
            if e not in k or d - 28 * DIA not in k or d not in k or e - ini[s] < 90 * DIA or VM[s].get(e, 0) < 5e6 or e + (HOLD + 1) * DIA > P.T1:
                continue
            g, gt = cresc(OF[s], d), cresc(TOT[s], d)
            if g is None: continue
            x = {"s": s, "d": e, "g": g, "r": 100 * (k[d][3] / k[d - 28 * DIA][3] - 1)}
            for n, sinal in ((195, 20 <= g <= 300), (196, -50 <= g <= -2 and gt is not None and gt <= -1)):
                if sinal and e >= livre[n, s]:
                    ev[n].append(dict(x)); livre[n, s] = e + HOLD * DIA
            if 0 <= g <= 3: ct[e].append(x)
    rnd = random.Random(42)
    for n in ev:
        for x in ev[n]:
            viz = [y for y in ct[x["d"]] if abs(y["r"] - x["r"]) <= 15]
            x["ctrl"] = [(y["s"], y["d"]) for y in rnd.sample(viz, min(20, len(viz)))]
    return ev


def boot(ts, chave, rot, q=.05, n_boot=5000):
    """IC por bloco de 4 semanas (o prazo do trade)."""
    g = defaultdict(list)
    for t in ts:
        if t[chave] is not None: g[t["ent"] // (HOLD * DIA)].append(t[chave])
    gs = [(sum(v), len(v)) for v in g.values()]; n = sum(x[1] for x in gs); m = sum(x[0] for x in gs) / n
    rnd, o = random.Random(42), []
    for _ in range(n_boot):
        am = rnd.choices(gs, k=len(gs)); o.append(sum(x[0] for x in am) / sum(x[1] for x in am))
    o.sort(); lo, hi = o[int(n_boot * q / 2)], o[int(n_boot * (1 - q / 2)) - 1]
    print(f"  {rot:<34} n={n:<5} {m:+.2f}%  IC{100 * (1 - q):g} [{lo:+.2f}, {hi:+.2f}]"); return m, lo, hi


def contar():
    print(f"{len(K)} perpetuos, {len(OF)} ligados ao CMC; sem ligacao: {sorted(set(K) - set(OF))[:60]}")
    for n, ev in candidatos().items():
        print(f"{n}: {len(ev)} eventos, {len({e['s'] for e in ev})} moedas, {len({e['d'] // (HOLD * DIA) for e in ev})} blocos de 4 sem, >= 5 controles {sum(len(e['ctrl']) >= 5 for e in ev)} | {dict(sorted(Counter(dt(e['d'], '%Y') for e in ev).items()))}")
        gs = sorted(e["g"] for e in ev); print("   crescimento p10/p50/p90", [round(gs[int(len(gs) * q)], 1) for q in (.1, .5, .9)])
        print("  ", "; ".join(f"{e['s']} {dt(e['d'])} {e['g']:+.0f}%" for e in random.Random(1).sample(ev, min(14, len(ev)))))


def relatorio():
    med = lambda x, k="liq": sum(t[k] for t in x) / len(x) if x else float("nan")
    for n, ev in candidatos().items():
        ts = []
        for e in ev:
            t = P.trade(n, e["s"], e["d"])
            if t:
                c = [x["exc"] for y in e["ctrl"] for x in [P.trade(n, *y)] if x]
                ts.append({**t, "g": e["g"], "dpl": t["exc"] - sum(c) / len(c) if len(c) >= 5 else None})
        with ThreadPoolExecutor(24) as ex:
            for t, f in zip(ts, ex.map(lambda t: 100 * D.funding(t["s"], t["ent"], t["sai"]), ts)):
                t["f"] = -P.SINAL[n] * f; t["liq"] = t["r"] - P.CUSTO + t["f"]
        bl = len({t["ent"] // (HOLD * DIA) for t in ts})
        print(f"\n=== {n}: {len(ts)} trades de {len(ev)} eventos, {len({t['s'] for t in ts})} moedas, {bl} blocos", flush=True)
        if len(ts) < 30 or bl < 20: print("DECISAO: SEM AMOSTRA"); continue
        ic = [boot(ts, "liq", "DECIDE liquido", Q), boot(ts, "exc", "DECIDE excesso", Q), boot(ts, "dpl", "DECIDE excesso - controle", Q)]
        p1, p2 = [t for t in ts if t["ent"] < ms(2024, 1)], [t for t in ts if t["ent"] >= ms(2024, 1)]
        print(f"  liquido 2020-23 {med(p1):+.2f}% (n={len(p1)}) | 2024-26 {med(p2):+.2f}% (n={len(p2)})")
        crit = [x[1] > 0 for x in ic] + [med(p1) > 0 and med(p2) > 0]
        print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA", "\ndescritivos (nao decidem):")
        boot(ts, "liq", "liquido, IC95"); boot(ts, "exc", "excesso, IC95"); boot(ts, "f", "funding")
        xs = sorted(ts, key=lambda t: t["liq"]); boot(xs[:-3], "liq", "sem os 3 maiores")
        print("   ", " | ".join(f"{a}: n={len(x)} liq {med(x):+.1f} exc {med(x, 'exc'):+.1f}" for a in range(2020, 2027) for x in [[t for t in ts if dt(t['ent'], '%Y') == str(a)]] if x))
        gs = sorted(ts, key=lambda t: t["g"]); q = len(gs) // 3
        print("    por tamanho da variacao:", " | ".join(f"{x[0]['g']:+.0f} a {x[-1]['g']:+.0f}%: liq {med(x):+.1f} exc {med(x, 'exc'):+.1f}" for x in (gs[:q], gs[q:2 * q], gs[2 * q:])))
        print(f"  mediana liq {xs[len(xs) // 2]['liq']:+.2f}% | positivos {sum(t['liq'] > 0 for t in ts)}/{len(ts)} | stops {sum(t['stop'] for t in ts)}")
        print("   ", "; ".join(f"{t['s']} {dt(t['ent'])} {t['liq']:+.0f}%" for t in xs[:4] + xs[-4:]))


if __name__ == "__main__":
    t = time.time(); P.carregar(); ligar(); print(f"[{time.time() - t:.0f}s]", file=sys.stderr)
    {"contar": contar, "relatorio": relatorio}[sys.argv[1]]()
