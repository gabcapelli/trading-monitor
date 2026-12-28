"""
Estudo 177 (28/12/2026) -- a Binance passa a pagar rendimento extra a quem trava uma moeda: comprar a moeda (spot).
PRE-REGISTRADO antes de olhar qualquer preco (so titulos e datas dos avisos foram vistos). Tentativa unica.

MECANISMO: o do 87 (BNB antes do Launchpool), a unica regra COMPRADA de anuncio que passou: para
receber o rendimento e preciso TER a moeda. Quem nao tem compra, e o que e travado sai da oferta.
CONTRA: ha limite por pessoa, boa parte ja tinha a moeda, e o aviso as vezes vem em moeda fraca.
NAO REPETE: 87/157 (moeda da corretora), 88/90 (desbloqueio e airdrop), 108/158 (competicao, vendido).
A varredura de 15/12 descartou a familia olhando so um mes; no historico sao ~200 avisos.

EVENTOS: avisos_earn.py (regra so pelo titulo): oferta de produto travado/flexivel/staking com
rendimento, uma unica moeda, e a moeda travada e ela mesma (fora: trave ETH/USD e ganhe X). Vale qualquer
moeda com par USDT a vista, inclusive as deslistadas depois (exigir perpetuo escolheria as que deram certo).
ELEGIVEL: par a vista com >= 35 dias de vida e volume medio de 30 dias entre US$ 1 e 200 milhoes/dia
(acima disso o fluxo da promocao some no volume). Mesma moeda com aviso ha menos de 7 dias: fora.
OPERACAO (mercado a vista, sem funding): compra na primeira abertura de hora >= 60 min depois do aviso, vende 72 h depois. Sem stop.
Custo 0.5%.
EXCESSO: contra comprar, nas mesmas horas, 20 outras moedas sorteadas (semente 42) da mesma faixa de
volume no dia. PLACEBO: o mesmo trade 720 h antes (com o mesmo sorteio).
AMOSTRA: avisos de 2020 a 2026, saida antes de 01/12/2026. n < 30 = SEM AMOSTRA.

CRITERIO (bootstrap por semana, 5000, IC95, semente 42): PASSA se
  1) liquido com IC95 inteiro > 0;  2) excesso com IC95 inteiro > 0;
  3) excesso - excesso do placebo com IC95 inteiro > 0;
  4) liquido medio > 0 em 2020-22 e em 2023-26.
DESCRITIVOS (nao decidem): saida em 24 h e em 7 dias; volume < US$ 30 mi; rendimento anunciado >= 20%;
por ano; excesso nas 24 h ANTES do aviso; mediana, pior, sem os 3 maiores.

Uso (de dentro de monitor/): python replay_earn.py baixar_volume | contar | baixar_precos | relatorio
"""
import random, re, sys, time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import avisos_earn as A
import dados_diarios as DD
import replay_deslistagem as D
from replay_spot_perp_2020 import boot, ms

H, DIA = D.H, D.DIA
T0, T1, T_MEIO = ms(2020, 2), ms(2026, 12), ms(2023, 1)
VMIN, VMAX, CUSTO, N_CTRL = 1e6, 200e6, .5, 20
ATE = "2026-11"
VOL, PX = {}, {}


def volumes():
    with ThreadPoolExecutor(16) as ex:
        VOL.update(ex.map(lambda s: (s, {t: c[2] for t, c in DD.ler("spot", s, ATE).items()}), DD.spot_usdt()))


def vol30(s, d):
    """volume medio dos 30 dias anteriores; None com menos de 35 dias de vida"""
    v = VOL[s]
    if v.get(d - 35 * DIA, 0) <= 0 or v.get(d - DIA, 0) <= 0:
        return None
    return sum(v.get(d - i * DIA, 0) for i in range(1, 31)) / 30


def na_faixa(s, d):
    x = vol30(s, d)
    return x is not None and VMIN <= x <= VMAX


def eventos():
    ult, out = {}, []
    for t, c, tit in A.eventos():
        s, ent = c + "USDT", -(-(t + H) // H) * H
        d = t // DIA * DIA
        if ent < T0 or ent + 72 * H >= T1 or not na_faixa(s, d) or t - ult.get(s, 0) < 7 * DIA:
            continue
        ult[s] = t
        out.append({"s": s, "t": t, "ent": ent, "tit": tit, "vol": vol30(s, d)})
    rnd = random.Random(42)
    for e in out:
        d = e["t"] // DIA * DIA
        outros = [s for s in sorted(VOL) if s != e["s"] and na_faixa(s, d)]
        e["ctrl"] = rnd.sample(outros, min(N_CTRL, len(outros)))
    return out


def contar():
    volumes(); ev = eventos()
    por = defaultdict(int)
    for e in ev:
        por[datetime.fromtimestamp(e["t"] / 1000, timezone.utc).year] += 1
    print(f"avisos {len(A.eventos())} -> elegiveis {len(ev)} | {len({e['s'] for e in ev})} moedas, {len({e['t']//(7*DIA) for e in ev})} semanas | {dict(por)} | controles por evento: min {min(len(e['ctrl']) for e in ev)}")


def mes(t):
    return datetime.fromtimestamp(t / 1000, timezone.utc).strftime("%Y-%m")


def carregar(ev):
    nec = {(s, mes(e["ent"] + h * H)) for e in ev for s in [e["s"]] + e["ctrl"] for h in (-744, -720, -648, -552, -26, 0, 72, 168)}
    with ThreadPoolExecutor(16) as ex:
        for k, v in zip(nec, ex.map(lambda k: D.klines_mes("spot", *k), nec)):
            PX[k] = {t: x[0] for t, x in v.items() if x[4] > 0}


def baixar_precos():
    volumes(); ev = eventos(); carregar(ev); print("meses-par", len(PX), "| sem dado", sum(1 for v in PX.values() if not v), flush=True)


def ret(s, a, b):
    x, y = PX.get((s, mes(a)), {}).get(a), PX.get((s, mes(b)), {}).get(b)
    return 100 * (y / x - 1) if x and y else None


def exc(e, a, b):
    r, cs = ret(e["s"], a, b), [x for s in e["ctrl"] for x in [ret(s, a, b)] if x is not None]
    return (r, r - sum(cs) / len(cs)) if r is not None and len(cs) >= 10 else (None, None)


def trades(ev, horas=72):
    out = []
    for e in ev:
        a, b = e["ent"], e["ent"] + horas * H
        if b >= T1:
            continue
        r, x = exc(e, a, b)
        if r is None:
            continue
        p = exc(e, a - 720 * H, b - 720 * H)[1]
        ant = exc(e, a - 26 * H, a - 2 * H)[1]
        out.append({**e, "r": r, "exc": x, "dpl": None if p is None else x - p, "ant": ant, "liq": r - CUSTO})
    return out


def relatorio():
    volumes(); ev = eventos(); carregar(ev); ts = trades(ev)
    print(f"avisos {len(ev)} -> {len(ts)} trades, {len({t['s'] for t in ts})} moedas, {len({t['ent']//(7*DIA) for t in ts})} semanas")
    if len(ts) < 30:
        print("DECISAO: SEM AMOSTRA"); return
    a = boot(ts, "liq", "DECIDE liquido"); b = boot(ts, "exc", "DECIDE excesso sobre moedas parecidas"); c = boot(ts, "dpl", "DECIDE excesso - placebo -720h")
    med = lambda x, k="liq": sum(t[k] for t in x) / len(x) if x else float("nan")
    p1, p2 = [t for t in ts if t["ent"] < T_MEIO], [t for t in ts if t["ent"] >= T_MEIO]
    print(f"  liquido 2020-22 {med(p1):+.3f}% (n={len(p1)}) | 2023-26 {med(p2):+.3f}% (n={len(p2)})")
    crit = [a[1] > 0, b[1] > 0, c[1] > 0, med(p1) > 0 and med(p2) > 0]
    print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA")
    print("descritivos (nao decidem):")
    boot(ts, "ant", "excesso nas 24h ANTES do aviso")
    for rot, hs in (("saida em 24h", 24), ("saida em 7 dias", 168)):
        x = trades(ev, hs); boot(x, "liq", rot + " liq"); boot(x, "exc", rot + " excesso")
    x = [t for t in ts if t["vol"] < 30e6]; boot(x, "liq", "volume < 30 mi liq"); boot(x, "exc", "volume < 30 mi excesso")
    tx = lambda t: max([float(v) for v in re.findall(r"(\d+(?:\.\d+)?)%", t["tit"])] or [0])
    x = [t for t in ts if tx(t) >= 20]; boot(x, "liq", "rendimento >= 20% liq"); boot(x, "exc", "rendimento >= 20% excesso")
    for ano in range(2020, 2027):
        x = [t for t in ts if ms(ano, 1) <= t["ent"] < ms(ano + 1, 1)]; print(f"    {ano}: n={len(x)} liq {med(x):+.2f}% exc {med(x, 'exc'):+.2f}%")
    xs = sorted(ts, key=lambda t: t["liq"]); boot(xs[:-3], "liq", "sem os 3 maiores liq")
    print(f"  mediana liq {xs[len(xs)//2]['liq']:+.3f}% | mediana excesso {sorted(t['exc'] for t in ts)[len(ts)//2]:+.3f}% | positivos {sum(t['liq']>0 for t in xs)}/{len(xs)}")
    for t in xs[:3] + xs[-3:]:
        print(f"    {t['s']:<12} {datetime.fromtimestamp(t['ent']/1000, timezone.utc):%Y-%m-%d %H:%M} ret {t['r']:+.2f}% exc {t['exc']:+.2f}% | {t['tit'][:70]}")


if __name__ == "__main__":
    t = time.time(); {"baixar_volume": lambda: DD.baixar("spot", DD.spot_usdt(), ATE), "contar": contar, "baixar_precos": baixar_precos, "relatorio": relatorio}[sys.argv[1]](); print(f"[{time.time()-t:.0f}s]", file=sys.stderr)
