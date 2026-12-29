"""
Estudos 187 a 190 (29/12/2026) -- PRE-REGISTRADOS antes de olhar qualquer preco depois da estreia;
antes do registro so coletei datas e contei eventos. Uma tentativa cada, sem variante.

187 a 189 -- HIPOTESE UNICA, EM TRES AMOSTRAS SEPARADAS: quando um token que ja negocia ha tempos abre num mercado
novo de varejo, a alta vem antes da abertura e o preco devolve nos 7 dias seguintes. Veio de um
descritivo do 166 (Coinbase: excesso de 7 dias de -7.1%), que nao pode ser decidido nos mesmos eventos.
Sentido fixo: VENDER o perpetuo da Binance.
187 -- estreia do par em won na BITHUMB (so moedas ainda listadas la: a API nao guarda as removidas).
188 -- estreia do par USDT a vista na BYBIT (inclui removidas).
189 -- estreia do par em LIRA TURCA na Binance a vista (inclui removidos).

EVENTO: 1o dia com volume no par novo (estreias_corretoras.py). O perpetuo tem >= 60 dias na entrada e
volume medio dos 30 dias anteriores >= US$ 5 mi/dia. Fora BTC, ETH, estaveis, ouro e nao-cripto. Fora se a mesma moeda teve
listagem em won na Upbit ou estreia na Coinbase a menos de 14 dias (eventos ja vistos no 41, 109 e 166);
entre os tres estudos, moeda com duas estreias a menos de 14 dias fica so com a primeira.
TRADE: vende na primeira meia-noite UTC depois de terminado o dia da estreia (dia coreano no 187),
recompra 7 dias depois, na abertura. Sem stop, como no 166.

190 -- PEDIDO DE ETF, comprar 7 dias.
 HIPOTESE: o primeiro pedido S-1 de um emissor para o ETF de uma altcoin e noticia lenta: outros emissores
 seguem e o comprador institucional chega aos poucos. Sentido fixo: COMPRAR.
 EVENTO: protocolo do 1o S-1 de cada emissor para fundo de UMA altcoin na SEC (pedidos_etf.py, EDGAR, hora do
 aceite em UTC). Mesmos filtros de idade e volume; a mesma moeda so volta a dar sinal depois de 7 dias.
 TRADE: compra na primeira meia-noite UTC >= 1h depois do protocolo, vende 7 dias depois, na abertura. Sem stop.

TODOS: Custo 0.5% + funding real. Deslistada: ultimo fechamento.
EXCESSO: contra operar no mesmo sentido, nas mesmas datas, a media das 50 de maior volume (sem BTC).
CONTROLE: o mesmo excesso da mesma moeda 30 dias antes (placebo).
CRITERIO (bootstrap por semana de entrada): 4 testes, IC de 98.75%. PASSA se liquido, excesso e
excesso - controle tiverem o IC inteiro > 0 e o liquido medio for > 0 nas duas metades da amostra (por
data). n < 30 trades ou < 20 semanas: SEM AMOSTRA.

Uso: python replay_portas.py contar | relatorio
"""
import json, os, re, sys, time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

import estreias_corretoras as E
import pedidos_etf as PE
import replay_presos as P
import replay_upbit_alerta as UA

DIA, HOLD, CUSTO, Q = P.DIA, 7, .5, .0125
FONTE, dt = {187: "bithumb", 188: "bybit", 189: "lira", 190: "pedido de ETF"}, P.dt
SINAL = {187: -1, 188: -1, 189: -1, 190: 1}


def outras():
    """{base: [datas]} de Upbit (won) e Coinbase"""
    out = {}
    for n in json.load(open(UA.ARQ, encoding="utf-8")):
        if "신규 거래지원" in n["title"] and "KRW" in n["title"]:
            for tk in re.findall(r"\(([A-Z0-9]{1,12})\)", n["title"]):
                out.setdefault(tk, []).append(datetime.fromisoformat(n["listed_at"]).timestamp() * 1000)
    for prod, t in json.load(open(E.C.ESTREIAS)).items():
        if t: out.setdefault(prod.split("-")[0], []).append(t * 1000)
    return out


def candidatos():
    B, ot, todos, fora = E.B, outras(), [], {n: Counter() for n in FONTE}
    por = {}
    for s in P.K: por.setdefault(B.base_do_ativo(s), []).append(s)
    for n, f in list(FONTE.items())[:3]:
        for b, t in json.load(open(E.arq(f))).items():
            if t is None or b in ("BTC", "ETH") or b in B.STABLE or b in B.NAO_CRIPTO: continue
            a = -(-(t + DIA) // DIA) * DIA if n == 187 else (t // DIA + 1) * DIA
            c = [s for s in por.get(b, []) if min(P.K[s]) <= a - 60 * DIA and a in P.K[s]]
            if not c: fora[n]["sem perpetuo com 60 dias"] += 1; continue
            s = max(c, key=lambda s: P.VM[s][a])
            if P.VM[s][a] < 5e6: fora[n]["volume baixo"] += 1
            elif a + HOLD * DIA > P.T1: fora[n]["recente demais"] += 1
            elif any(abs(x - t) < 14 * DIA for x in ot.get(b, [])): fora[n]["Upbit ou Coinbase colada"] += 1
            else: todos.append({"n": n, "b": b, "s": s, "t": t, "a": a})
    todos.sort(key=lambda e: e["t"]); ult, ev = {}, {n: [] for n in FONTE}
    for e in todos:
        if e["t"] - ult.get(e["b"], -9e15) < 14 * DIA: fora[e["n"]]["outra estreia antes"] += 1; continue
        ult[e["b"]] = e["t"]; ev[e["n"]].append(e)
    fim = {}
    for x in json.load(open(PE.ARQ)):
        b, t = x[1], datetime.fromisoformat(x[0].replace("Z", "+00:00")).timestamp() * 1000
        a = int(-(-(t + DIA / 24) // DIA) * DIA)
        c = [s for s in por.get(b, []) if min(P.K[s]) <= a - 60 * DIA and a in P.K[s]]
        s = max(c, key=lambda s: P.VM[s][a]) if c else None
        if not c: fora[190]["sem perpetuo com 60 dias"] += 1
        elif P.VM[s][a] < 5e6: fora[190]["volume baixo"] += 1
        elif a + HOLD * DIA > P.T1: fora[190]["recente demais"] += 1
        elif a < fim.get(b, 0): fora[190]["trade aberto na mesma moeda"] += 1
        else: ev[190].append({"n": 190, "b": b, "s": s, "t": t, "a": a}); fim[b] = a + HOLD * DIA
    return ev, fora


def trade(s, a, sg):
    """{r, exc} no sentido sg, de a ate a + 7 dias"""
    b, r = a + HOLD * DIA, P.ret(s, a, a + HOLD * DIA)
    m = [y for u in P.RANK.get(a - DIA, []) if u != s for y in [P.ret(u, a, b)] if y is not None]
    return None if r is None or len(m) < 15 else {"s": s, "ent": a, "sai": b, "r": sg * r, "exc": sg * (r - sum(m) / len(m))}


def contar():
    ev, fora = candidatos()
    for n, x in ev.items():
        print(f"{n} {FONTE[n]}: {len(x)} eventos, {len({e['a'] // (7 * DIA) for e in x})} semanas | {dict(sorted(Counter(dt(e['a'], '%Y') for e in x).items()))} | fora {dict(fora[n])}")
        print("   ", ", ".join(f"{e['b']} {dt(e['t'], '%Y-%m-%d %H:%M')}" for e in x[::max(1, len(x) // 6)]))


def relatorio():
    med, ic, tudo = lambda x, k="liq": sum(t[k] for t in x) / len(x) if x else float("nan"), None, []
    for n, ev in candidatos()[0].items():
        ts = []
        for e in ev:
            t, p = trade(e["s"], e["a"], SINAL[n]), trade(e["s"], e["a"] - 30 * DIA, SINAL[n])
            if t: ts.append({**t, "dpl": t["exc"] - p["exc"] if p else None, "pl": p and p["exc"]})
        with ThreadPoolExecutor(24) as ex:
            for t, f in zip(ts, ex.map(lambda t: 100 * P.D.funding(t["s"], t["ent"], t["sai"]), ts)):
                t["f"] = -SINAL[n] * f; t["liq"] = t["r"] - CUSTO + t["f"]
        sem = len({t["ent"] // (7 * DIA) for t in ts})
        if n < 190: tudo += ts
        print(f"\n=== {n} {FONTE[n]}, {"comprado" if SINAL[n] > 0 else "vendido"} 7d: {len(ts)} trades, {sem} semanas", flush=True)
        if len(ts) < 30 or sem < 20: print("DECISAO: SEM AMOSTRA"); continue
        ic = [P.boot(ts, k, "DECIDE " + r, Q) for k, r in (("liq", "liquido"), ("exc", "excesso"), ("dpl", "excesso - controle"))]
        ts.sort(key=lambda t: t["ent"]); h = len(ts) // 2; p1, p2 = ts[:h], ts[h:]
        print(f"  liquido 1a metade (ate {dt(p1[-1]['ent'])}) {med(p1):+.2f}% | 2a {med(p2):+.2f}%")
        crit = [x[1] > 0 for x in ic] + [med(p1) > 0 and med(p2) > 0]
        print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA", "\ndescritivos (nao decidem):")
        descr(ts, med)
    print(f"\n=== 187 a 189 juntos (descritivo): {len(tudo)} trades"); descr(tudo, med)


def descr(ts, med):
    for k, r in (("liq", "liquido, IC95"), ("exc", "excesso, IC95"), ("dpl", "excesso - controle, IC95"), ("pl", "placebo -30d"), ("f", "funding")): P.boot(ts, k, r)
    print("   ", " | ".join(f"{a}: n={len(x)} liq {med(x):+.1f} exc {med(x, 'exc'):+.1f}" for a in range(2020, 2027) for x in [[t for t in ts if dt(t['ent'], '%Y') == str(a)]] if x))
    xs = sorted(ts, key=lambda t: t["liq"])
    print(f"  mediana liq {xs[len(xs) // 2]['liq']:+.2f}% | positivos {sum(t['liq'] > 0 for t in ts)}/{len(ts)}")
    print("   ", "; ".join(f"{t['s']} {dt(t['ent'])} {t['liq']:+.0f}%" for t in xs[:3] + xs[-3:]))


if __name__ == "__main__":
    P.carregar(); {"contar": contar, "relatorio": relatorio}[sys.argv[1]]()
