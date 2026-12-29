"""
Estudos 179, 180 e 181 (29/12/2026) -- PRE-REGISTRADOS antes de olhar qualquer retorno depois do
sinal; antes do registro so contei eventos. Uma tentativa cada, sem variante.
Dado: candles diarios de TODOS os perpetuos cripto USDT da Binance, inclusive deslistados
(dados_diarios.py), ate 30/11/2026, sem ouro tokenizado (PAXG, XAUT). Entrada na abertura (00:00 UTC) do dia seguinte ao sinal.

179 -- MAXIMA HISTORICA DEPOIS DE UMA BASE, comprar 14 dias.
 HIPOTESE: acima do maior preco da historia ninguem esta preso no prejuizo esperando empatar para
 vender; no rompimento comum essa oferta existe. Sentido fixo: COMPRAR.
 POR QUE NAO REPETE: 34, 45, 46 e 62 rompem maximas de 20-55 dias, sem olhar se ha oferta presa acima.
 SINAL: fechamento diario > maior fechamento de toda a historia (perpetuo + spot da Binance), que foi
 feito ha >= 30 dias. Moeda com >= 60 dias de perpetuo e volume medio de 30 dias >= US$ 5 mi/dia.
 CONTROLE (o que decide se e a ausencia de oferta presa): fechamento acima da maxima dos 30 dias
 anteriores, mas ainda <= 70% da maxima historica, com alta do dia parecida (+-5 pontos), no mesmo
 filtro de volume e a ate 15 dias do evento; media de ate 20 sorteados.
 TRADE: 14 dias, sem stop, custo 0.5% + funding real. Um trade por moeda por vez.

180 -- FORCA RELATIVA NO DIA DE QUEDA, comprar 7 dias.
 HIPOTESE: quem nao cai quando o mercado despenca tem comprador absorvendo; quando a pressao geral
 acaba, sobra o comprador. Sentido fixo: COMPRAR.
 SINAL: BTC cai >= 5% no dia (UTC). Entre as 50 de maior volume de 30 dias (sem o BTC, >= 60 dias de
 vida), as 5 de maior retorno no dia. Sinal novo so depois que os trades do anterior fecharam.
 TRADE: 7 dias, sem stop, custo 0.3% + funding real.
 PLACEBO: as 5 mais fortes do dia, na mesma regra, 14 dias antes.

181 -- FRAQUEZA RELATIVA NO DIA DE ALTA, vender 7 dias. Espelho do 180: BTC sobe >= 5%, vende as 5 de
 menor retorno do dia. Mesmo custo, prazo e placebo.

EXCESSO: contra operar no mesmo sentido a media das 50 de maior volume do dia (sem as escolhidas).
CRITERIO (IC95 por bootstrap de semana de entrada; tudo junto): liquido > 0, excesso > 0 e
(excesso - controle/placebo) > 0 com IC95 inteiro acima de zero, e liquido medio > 0 em 2020-23 e em
2024-26. n < 30 trades ou < 20 semanas: SEM AMOSTRA. Se passar, vai para papel, nao para dinheiro.
Deslistada no meio: sai no ultimo fechamento. Os tres estudos sao lidos separados; com 3 testes na
rodada, um PASSA no limite e fraco.

Uso: python replay_maxima_forca.py contar | relatorio
"""
import json, random, sys, time
from bisect import bisect_right
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

import dados_diarios as DD
import replay_deslistagem as D
from replay_spot_perp_2020 import boot, ms

DIA, ATE, BTC, T1 = D.DIA, "2026-11", "BTCUSDT", ms(2026, 12)
OURO = {"PAXGUSDT", "XAUTUSDT"}
K, HIST, RANK, UNIV = {}, {}, {}, {}
dt = lambda t, f="%Y-%m-%d": time.strftime(f, time.gmtime(t / 1000))


def carregar():
    spot = set(DD.spot_usdt())
    with ThreadPoolExecutor(16) as ex:
        K.update({s: k for s, k in ex.map(lambda s: (s, {t: v for t, v in DD.ler("futures/um", s, ATE).items() if v[2] > 0}), DD.perpetuos()) if k and s not in OURO})
    for s, k in K.items():
        dias = sorted(k)
        vol, acc = {}, 0.0                                   # volume medio dos 30 dias ANTES de d
        for d in range(dias[0], dias[-1] + 2 * DIA, DIA):
            vol[d] = acc / 30
            acc += k[d][2] if d in k else 0
            acc -= k[d - 30 * DIA][2] if d - 30 * DIA in k else 0
        HIST[s] = {"d0": dias[0], "vol": vol, "max": maximas(s, dias, spot)}
    for d in range(ms(2020, 1), T1, DIA):
        c = sorted(((HIST[s]["vol"].get(d, 0), s) for s, k in K.items() if s != BTC and d in k and d - HIST[s]["d0"] >= 60 * DIA), reverse=True)
        RANK[d] = [s for v, s in c[:50] if v > 0]


def maximas(s, dias, spot):
    """{dia: (maior fechamento antes do dia, quando)}; junta o spot anterior ao perpetuo se a escala bater."""
    k, serie = K[s], []
    for nome, esc in ((s, 1), (s[4:] if s.startswith("1000") else None, 1000)):
        if nome in spot:
            sp = DD.ler("spot", nome, ATE)
            comum = [d for d in dias[:30] if d in sp]
            if comum and all(.9 < sp[d][1] * esc / k[d][1] < 1.1 for d in comum):
                serie = [(d, sp[d][1] * esc) for d in sorted(sp) if d < dias[0]]
            break
    out, mx, qd = {}, 0, 0
    for d, c in serie + [(d, k[d][1]) for d in dias]:
        out[d] = (mx, qd)
        if c > mx:
            mx, qd = c, d
    return out


def ret(s, a, dias):
    k = K[s]
    if a not in k:
        return None
    b = a + dias * DIA
    if b in k:
        return 100 * (k[b][0] / k[a][0] - 1)
    ult = max((d for d in k if d < b), default=None)
    return 100 * (k[ult][1] / k[a][0] - 1) if ult is not None and ult >= a else None


def dia_ret(s, d):
    k = K[s]
    return 100 * (k[d][1] / k[d - DIA][1] - 1) if d in k and d - DIA in k else None


def ev179():
    ath, comum = [], []
    for s, k in K.items():
        h, livre = HIST[s], 0
        for d in sorted(k):
            r = dia_ret(s, d)
            if r is None or d - h["d0"] < 60 * DIA or h["vol"].get(d, 0) < 5e6 or d + 15 * DIA > T1:
                continue
            mx, qd = h["max"][d]
            if k[d][1] > mx:
                if d - qd >= 30 * DIA and d >= livre:
                    ath.append({"s": s, "d": d, "r": r}); livre = d + 14 * DIA
            elif k[d][1] <= .7 * mx and k[d][1] > max((k[x][1] for x in range(d - 30 * DIA, d, DIA) if x in k), default=1e99):
                comum.append({"s": s, "d": d, "r": r})
    comum.sort(key=lambda e: e["d"])
    ds, rnd = [e["d"] for e in comum], random.Random(42)
    for e in sorted(ath, key=lambda e: (e["d"], e["s"])):
        viz = comum[bisect_right(ds, e["d"] - 15 * DIA - 1):bisect_right(ds, e["d"] + 15 * DIA)]
        viz = [x for x in viz if abs(x["r"] - e["r"]) <= 5 and x["s"] != e["s"]]
        e["ctrl"] = rnd.sample(viz, min(20, len(viz)))
    return sorted(ath, key=lambda e: (e["d"], e["s"])), len(comum)


def ev18(sinal):
    out, livre = [], 0
    for d in range(ms(2020, 2), T1 - 8 * DIA, DIA):
        r = dia_ret(BTC, d)
        if r is None or r * sinal > -5 or d < livre:
            continue
        esc = escolha(d, sinal)
        if esc:
            livre = d + 8 * DIA
            out.append({"d": d, "btc": r, "esc": esc, "pl": escolha(d - 14 * DIA, sinal)})
    return out


def escolha(d, sinal):
    """sinal +1: as 5 mais fortes do dia (180); -1: as 5 mais fracas (181)."""
    c = sorted(((dia_ret(s, d) * sinal, s) for s in RANK.get(d, []) if dia_ret(s, d) is not None), reverse=True)
    return [s for _, s in c[:5]] if len(c) >= 20 else []


def trade(s, d, dias, sinal, custo, fora=()):
    a = d + DIA
    r = ret(s, a, dias)
    m = [x for u in RANK.get(d, []) if u != s and u not in fora for x in [ret(u, a, dias)] if x is not None]
    if r is None or len(m) < 15:
        return None
    exc = sinal * (r - sum(m) / len(m))
    return {"s": s, "ent": a, "r": sinal * r, "exc": exc, "custo": custo, "dias": dias, "sinal": sinal}


def com_funding(ts):
    with ThreadPoolExecutor(16) as ex:
        fs = list(ex.map(lambda t: 100 * D.funding(t["s"], t["ent"], t["ent"] + t["dias"] * DIA), ts))
    for t, f in zip(ts, fs):
        t["f"] = -t["sinal"] * f
        t["liq"] = t["r"] - t["custo"] + t["f"]
    return ts


def decidir(nome, ts):
    sem = len({t["ent"] // (7 * DIA) for t in ts})
    print(f"\n=== {nome}: {len(ts)} trades, {len({t['s'] for t in ts})} moedas, {sem} semanas")
    if len(ts) < 30 or sem < 20:
        print("DECISAO: SEM AMOSTRA"); return
    a = boot(ts, "liq", "DECIDE liquido"); b = boot(ts, "exc", "DECIDE excesso"); c = boot([t for t in ts if t["dpl"] is not None], "dpl", "DECIDE excesso - controle")
    med = lambda x, k="liq": sum(t[k] for t in x) / len(x) if x else float("nan")
    p1, p2 = [t for t in ts if t["ent"] < ms(2024, 1)], [t for t in ts if t["ent"] >= ms(2024, 1)]
    print(f"  liquido 2020-23 {med(p1):+.3f}% (n={len(p1)}) | 2024-26 {med(p2):+.3f}% (n={len(p2)})")
    crit = [a[1] > 0, b[1] > 0, c[1] > 0, med(p1) > 0 and med(p2) > 0]
    print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA")
    print("descritivos (nao decidem):")
    boot(ts, "f", "funding"); xs = sorted(ts, key=lambda t: t["liq"]); boot(xs[:-3], "liq", "sem os 3 maiores")
    for ano in range(2020, 2027):
        x = [t for t in ts if dt(t["ent"], "%Y") == str(ano)]
        print(f"    {ano}: n={len(x)} liq {med(x):+.2f}% exc {med(x, 'exc'):+.2f}%")
    print(f"  mediana liq {xs[len(xs) // 2]['liq']:+.2f}% | mediana exc {sorted(t['exc'] for t in ts)[len(ts) // 2]:+.2f}% | positivos {sum(t['liq'] > 0 for t in ts)}/{len(ts)}")
    for t in xs[:3] + xs[-3:]:
        print(f"    {t['s']:<14}{dt(t['ent'])} liq {t['liq']:+.1f}% exc {t['exc']:+.1f}%")


def contar():
    ath, nc = ev179()
    print(f"179: {len(ath)} eventos, {len({e['s'] for e in ath})} moedas, {len({e['d'] // (7 * DIA) for e in ath})} semanas | controles {nc}, eventos com >= 5: {sum(len(e['ctrl']) >= 5 for e in ath)} | {dict(sorted(Counter(dt(e['d'], '%Y') for e in ath).items()))}")
    for n, sg in ((180, 1), (181, -1)):
        ev = ev18(sg)
        print(f"{n}: {len(ev)} dias, {sum(len(e['esc']) for e in ev)} trades, com placebo {sum(bool(e['pl']) for e in ev)} | {dict(sorted(Counter(dt(e['d'], '%Y') for e in ev).items()))} | ultimos {[(dt(e['d']), round(e['btc'], 1), e['esc']) for e in ev[-2:]]}")


def relatorio():
    ts = []
    for e in ev179()[0]:
        t = trade(e["s"], e["d"], 14, 1, .5)
        if not t:
            continue
        c = [x["exc"] for y in e["ctrl"] for x in [trade(y["s"], y["d"], 14, 1, .5)] if x]
        t["dpl"] = t["exc"] - sum(c) / len(c) if len(c) >= 5 else None
        ts.append(t)
    decidir("179 maxima historica depois de base, comprado 14d", com_funding(ts))
    for n, sg, nome in ((180, 1, "forca relativa na queda, comprado 7d"), (181, -1, "fraqueza relativa na alta, vendido 7d")):
        ts = []
        for e in ev18(sg):
            p = [x["exc"] for s in e["pl"] for x in [trade(s, e["d"] - 14 * DIA, 7, sg, .3, e["pl"])] if x]
            for s in e["esc"]:
                t = trade(s, e["d"], 7, sg, .3, e["esc"])
                if t:
                    ts.append({**t, "dpl": t["exc"] - sum(p) / len(p) if len(p) >= 3 else None})
        decidir(f"{n} {nome}", com_funding(ts))


if __name__ == "__main__":
    t = time.time(); carregar(); print(f"{len(K)} pares carregados", file=sys.stderr); {"contar": contar, "relatorio": relatorio}[sys.argv[1]](); print(f"[{time.time() - t:.0f}s]", file=sys.stderr)
