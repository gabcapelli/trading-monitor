"""
Estudos 183 a 186 (29/12/2026) -- PRE-REGISTRADOS antes de olhar qualquer retorno depois do sinal;
antes do registro so contei eventos. Uma tentativa cada, sem variante.
Dado: candles diarios de todos os perpetuos cripto USDT da Binance, inclusive deslistados
(dados_ohlc.py), ate 30/11/2026, sem ouro. Sinal no fechamento do dia (UTC), entrada na abertura do
dia seguinte. Volume medio dos 30 dias anteriores >= US$ 5 mi/dia, >= 90 dias de perpetuo, e a mesma
moeda so volta a dar sinal no mesmo estudo depois que o trade anterior termina.

183 -- MINIMA HISTORICA, vender 14 dias.
 HIPOTESE: abaixo da menor cotacao da historia todo comprador esta no prejuizo e nao ha preco antigo
 que sirva de referencia para comprar. Sentido fixo: VENDER.
 SINAL: fechamento < menor fechamento da historia (perpetuo + spot anterior), feito ha >= 30 dias.
 CONTROLE: fechamento abaixo da minima de 30 dias, mas ainda >= 1,43x a minima historica.

184 -- VOLUME RECORDE COM PRECO PARADO, comprar 14 dias.
 HIPOTESE: premio de volume alto das acoes (Gervais, Kaniel e Mingelgrin, 2001): volume anormal traz
 compradores novos nos dias seguintes. Preco parado separa isso do pump. Sentido fixo: COMPRAR.
 SINAL: volume do dia > maior volume dos 60 dias anteriores e >= 3x a media de 30 dias, |retorno| < 5%.
 CONTROLE: dias com |retorno| < 5% e volume entre 0,5x e 1,5x a media.

185 -- VOLTA AO PRECO MEDIO DE COMPRA, vender 14 dias.
 HIPOTESE: quem ficou meses no prejuizo vende quando empata. E a face vendedora do 179.
 Sentido fixo: VENDER.
 PRECO MEDIO: volume em dolar somado / volume em moedas somado, desde a estreia do perpetuo.
 SINAL: fechamento acima do preco medio depois de >= 60 dias seguidos abaixo.
 CONTROLE: fechamento acima da maxima de 30 dias, mas ainda <= 70% do preco medio.

186 -- DINHEIRO GRANDE COMPRANDO, comprar 7 dias.
 HIPOTESE: negocio medio muito maior que o normal num dia de alta e comprador grande, que costuma
 dividir a ordem em varios dias. Dado novo (numero de negocios). Sentido fixo: COMPRAR.
 SINAL: volume/negocios >= 2x a mediana dos 30 dias anteriores, retorno do dia entre 0 e +10%.
 CONTROLE: negocio medio entre 0,8x e 1,2x a mediana, retorno entre 0 e +10%.

CONTROLES: sempre com retorno do dia a +-5 pontos do evento (184: +-2), outra moeda, a ate 15 dias;
media de ate 20 sorteados; >= 5 para entrar na conta.
TRADE: custo 0.5% + funding real. VENDAS (183, 185) com STOP de +30%: maxima do dia >= entrada x 1,30
recompra no stop, ou na abertura se ja abrir acima. Compras sem stop. Deslistada: ultimo fechamento.
EXCESSO: contra operar no mesmo sentido, nas mesmas datas, a media das 50 de maior volume (sem BTC).
CRITERIO (bootstrap por semana de entrada): sao 4 testes na rodada, entao o IC e de 98.75% (= 95%
dividido por 4). PASSA se liquido, excesso e excesso - controle tiverem IC98.75 inteiro > 0 e o
liquido medio for > 0 em 2020-23 e em 2024-26. n < 30 trades ou < 20 semanas: SEM AMOSTRA.

Uso: python replay_presos.py contar | relatorio
"""
import random, sys, time
from bisect import bisect_right
from collections import Counter, deque
from concurrent.futures import ThreadPoolExecutor
from statistics import median

import dados_diarios as DD
import dados_ohlc as O
import replay_deslistagem as D
from maxima_paper import junta_spot
from replay_maxima_forca import OURO
from replay_spot_perp_2020 import boot, ms

DIA, T1, CUSTO, STOP, Q = D.DIA, ms(2026, 12), .5, .30, .0125
K, VM, RANK, EXC = {}, {}, {}, {}
SINAL = {183: -1, 184: 1, 185: -1, 186: 1}
HOLD = {183: 14, 184: 14, 185: 14, 186: 7}
NOME = {183: "minima historica, vendido 14d", 184: "volume recorde com preco parado, comprado 14d",
        185: "volta ao preco medio de compra, vendido 14d", 186: "negocio medio grande em dia de alta, comprado 7d"}
dt = lambda t, f="%Y-%m-%d": time.strftime(f, time.gmtime(t / 1000))


def carregar():
    with ThreadPoolExecutor(8) as ex:
        K.update({s: k for s, k in ex.map(lambda s: (s, {d: v for d, v in O.ler(s).items() if v[4] > 0}), DD.perpetuos()) if k and s not in OURO})
    for s, k in K.items():
        dias, v, acc = sorted(k), {}, 0.0
        for d in range(dias[0], dias[-1] + DIA, DIA):
            v[d] = acc / 30
            acc += k[d][4] if d in k else 0
            acc -= k[d - 30 * DIA][4] if d - 30 * DIA in k else 0
        VM[s] = v
    ini = {s: min(k) for s, k in K.items()}
    for d in range(ms(2020, 1), T1, DIA):
        c = sorted(((VM[s].get(d, 0), s) for s, k in K.items() if s != "BTCUSDT" and d in k and d - ini[s] >= 60 * DIA), reverse=True)
        RANK[d] = [s for v, s in c[:50] if v > 0]


def candidatos():
    """{estudo: (eventos, controles)}"""
    ev, ct, spot = {n: [] for n in SINAL}, {n: [] for n in SINAL}, set(DD.spot_usdt())
    for s, k in K.items():
        dias = sorted(k); d0, livre = dias[0], dict.fromkeys(SINAL, 0)
        nome, esc = (s[4:], 1000) if s.startswith("1000") else (s, 1)
        sp = junta_spot({d: (v[3],) for d, v in k.items()}, {d: v[1] for d, v in DD.ler("spot", nome, O.ATE).items() if v[2] > 0}, esc) if nome in spot else {}
        mn, qd = min(((c, d) for d, c in sp.items()), default=(1e99, 0))
        usd = moedas = 0.0; abaixo, tick = 0, deque(maxlen=30)
        for d in dias:
            a, h, l, c, vol, neg, _ = k[d]
            ok = d - d0 >= 90 * DIA and VM[s][d] >= 5e6 and d - DIA in k and d + 15 * DIA <= T1
            r = 100 * (c / k[d - DIA][3] - 1) if d - DIA in k else 0
            usd += vol; moedas += vol / ((h + l + c) / 3); pm = usd / moedas
            tk, md = vol / neg if neg else 0, median(tick) if len(tick) == 30 else 0
            if ok:
                ant = [k[x] for x in range(d - 60 * DIA, d, DIA) if x in k]; a30 = [v[3] for v in ant[-30:]]
                rv = vol / VM[s][d]
                e = {"s": s, "d": d, "r": r}

                def por(n, sinal, controle):
                    if sinal:
                        if d >= livre[n]:
                            ev[n].append(dict(e)); livre[n] = d + (HOLD[n] + 1) * DIA
                    elif controle:
                        ct[n].append(dict(e))
                por(183, c < mn and d - qd >= 30 * DIA, c >= mn / .7 and c < min(a30))
                por(184, abs(r) < 5 and rv >= 3 and vol > max(v[4] for v in ant), abs(r) < 5 and .5 <= rv <= 1.5)
                por(185, c > pm and abaixo >= 60, c <= .7 * pm and c > max(a30))
                por(186, 0 < r < 10 and md and tk >= 2 * md, 0 < r < 10 and md and .8 <= tk / md <= 1.2)
            if c < mn: mn, qd = c, d
            abaixo = abaixo + 1 if c < pm else 0
            tick.append(tk)
    rnd = random.Random(42)
    for n in SINAL:
        ev[n].sort(key=lambda e: (e["d"], e["s"])); ct[n].sort(key=lambda e: (e["d"], e["s"]))
        ds, tol = [e["d"] for e in ct[n]], 2 if n == 184 else 5
        for e in ev[n]:
            viz = ct[n][bisect_right(ds, e["d"] - 15 * DIA - 1):bisect_right(ds, e["d"] + 15 * DIA)]
            viz = [x for x in viz if x["s"] != e["s"] and abs(x["r"] - e["r"]) <= tol]
            e["ctrl"] = [(x["s"], x["d"]) for x in rnd.sample(viz, min(20, len(viz)))]
    return {n: (ev[n], len(ct[n])) for n in SINAL}


def ret(s, a, b):
    k = K[s]
    if a not in k:
        return None
    if b in k:
        return 100 * (k[b][0] / k[a][0] - 1)
    ult = max(d for d in k if d < b)
    return 100 * (k[ult][3] / k[a][0] - 1) if ult >= a else None


def trade(n, s, d):
    """{ent, sai, r (no sentido da operacao), exc}"""
    if (n, s, d) in EXC:
        return EXC[n, s, d]
    a, sg, k = d + DIA, SINAL[n], K[s]
    b, r = a + HOLD[n] * DIA, ret(s, a, d + DIA + HOLD[n] * DIA)
    stop = False
    if r is not None and sg < 0:
        alvo = k[a][0] * (1 + STOP)
        x = next((x for x in range(a, b, DIA) if x in k and k[x][1] >= alvo), None)
        if x is not None:
            r, b, stop = 100 * (max(alvo, k[x][0]) / k[a][0] - 1), x + DIA, True
    m = [y for u in RANK.get(d, []) if u != s for y in [ret(u, a, b)] if y is not None]
    EXC[n, s, d] = None if r is None or len(m) < 15 else {"s": s, "ent": a, "sai": b, "r": sg * r, "exc": sg * (r - sum(m) / len(m)), "stop": stop}
    return EXC[n, s, d]


def contar():
    for n, (ev, nc) in candidatos().items():
        print(f"{n} {NOME[n]}: {len(ev)} eventos, {len({e['s'] for e in ev})} moedas, {len({e['d'] // (7 * DIA) for e in ev})} semanas, com >= 5 controles {sum(len(e['ctrl']) >= 5 for e in ev)} (de {nc}) | {dict(sorted(Counter(dt(e['d'], '%Y') for e in ev).items()))}")


def relatorio():
    med = lambda x, k="liq": sum(t[k] for t in x) / len(x) if x else float("nan")
    for n, (ev, _) in candidatos().items():
        ts = []
        for e in ev:
            t = trade(n, e["s"], e["d"])
            if t:
                c = [x["exc"] for y in e["ctrl"] for x in [trade(n, *y)] if x]
                ts.append({**t, "dpl": t["exc"] - med([{"liq": v} for v in c]) if len(c) >= 5 else None})
        with ThreadPoolExecutor(24) as ex:
            for t, f in zip(ts, ex.map(lambda t: 100 * D.funding(t["s"], t["ent"], t["sai"]), ts)):
                t["f"] = -SINAL[n] * f; t["liq"] = t["r"] - CUSTO + t["f"]
        sem = len({t["ent"] // (7 * DIA) for t in ts})
        print(f"\n=== {n} {NOME[n]}: {len(ts)} trades, {len({t['s'] for t in ts})} moedas, {sem} semanas", flush=True)
        if len(ts) < 30 or sem < 20:
            print("DECISAO: SEM AMOSTRA"); continue
        ic = [boot(ts, "liq", "DECIDE liquido", Q), boot(ts, "exc", "DECIDE excesso", Q), boot(ts, "dpl", "DECIDE excesso - controle", Q)]
        p1, p2 = [t for t in ts if t["ent"] < ms(2024, 1)], [t for t in ts if t["ent"] >= ms(2024, 1)]
        print(f"  liquido 2020-23 {med(p1):+.2f}% (n={len(p1)}) | 2024-26 {med(p2):+.2f}% (n={len(p2)})")
        crit = [x[1] > 0 for x in ic] + [med(p1) > 0 and med(p2) > 0]
        print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA", "\ndescritivos (nao decidem):")
        boot(ts, "liq", "liquido, IC95"); boot(ts, "exc", "excesso, IC95"); boot(ts, "f", "funding")
        xs = sorted(ts, key=lambda t: t["liq"]); boot(xs[:-3], "liq", "sem os 3 maiores")
        print("   ", " | ".join(f"{a}: n={len(x)} liq {med(x):+.1f} exc {med(x, 'exc'):+.1f}" for a in range(2020, 2027) for x in [[t for t in ts if dt(t['ent'], '%Y') == str(a)]] if x))
        print(f"  mediana liq {xs[len(xs) // 2]['liq']:+.2f}% | positivos {sum(t['liq'] > 0 for t in ts)}/{len(ts)} | stops {sum(t['stop'] for t in ts)}")
        print("   ", "; ".join(f"{t['s']} {dt(t['ent'])} {t['liq']:+.0f}%" for t in xs[:3] + xs[-3:]))


if __name__ == "__main__":
    t = time.time(); carregar(); print(f"{len(K)} pares [{time.time() - t:.0f}s]", file=sys.stderr); {"contar": contar, "relatorio": relatorio}[sys.argv[1]](); print(f"[{time.time() - t:.0f}s]", file=sys.stderr)
