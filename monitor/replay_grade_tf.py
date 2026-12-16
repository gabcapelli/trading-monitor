"""
Estudo 154 -- grade de 20 setups de grafico x 6 tempos graficos (1h, 2h, 4h, 6h, 12h, 1d),
selecao em 2020-24 (3 melhores celulas, n >= 200) e validacao em 2025-26 (IC 98.33%, Bonferroni K=3).
Pre-registro em claude/estudos-avulsos.md (16/12/2026). Regua comum do 59/80-84.

Uso: python replay_grade_tf.py            (roda tudo, grava cache_grade/trades.json e relatorio)
     python replay_grade_tf.py --relatorio (so o relatorio a partir do cache)
"""
import json
import os
import random
import sys
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from datetime import datetime, timezone

import replay_continuacao_top20 as T
import replay_deslistagem as D
import replay_fluxo_spot_perp as F
import replay_nr7_pfr as P
import replay_sfp as S

DIA, H, SEED = S.DIA, S.H, 42
TFS = {"1h": 1, "2h": 2, "4h": 4, "6h": 6, "12h": 12, "1d": 24}
CORTE = int(datetime(2025, 1, 1, tzinfo=timezone.utc).timestamp() * 1000)
AQUI = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(AQUI, "cache_grade", "trades.json")


def sinais_91(b):
    import replay_lw_bollinger as LW
    m, out = LW.mme(b), []
    for i in range(40, len(b) - 1):
        if m[i] > m[i - 1] and m[i - 1] < m[i - 2]:
            out.append((i, +1, b[i][2], b[i][3]))
        elif m[i] < m[i - 1] and m[i - 1] > m[i - 2]:
            out.append((i, -1, b[i][3], b[i][2]))
    return out


def sinais_123(b):
    out = []
    for i in range(2, len(b) - 1):
        if b[i - 1][3] < b[i - 2][3] and b[i - 1][3] < b[i][3]:
            out.append((i, +1, b[i][2], b[i - 1][3]))
        elif b[i - 1][2] > b[i - 2][2] and b[i - 1][2] > b[i][2]:
            out.append((i, -1, b[i][3], b[i - 1][2]))
    return out


def setups():
    import replay_classicos3 as C3
    import replay_div_engolfo as E
    import replay_elefante as EL
    import replay_lw_bollinger as LW
    import replay_numero_redondo as NR
    import replay_pc_ichimoku as PC
    import replay_sfp_volume as SV
    return {"SFP": S.sinais, "SFP_VOL": SV.sinais, "NR7": P.sinais_nr7, "PFR": P.sinais_pfr,
            "DIV_IFR": E.sinais_div, "ENGOLFO": E.sinais_eng, "ELEFANTE": EL.sinais,
            "NUM_CRUZA": NR.sinais_72, "NUM_REJEITA": NR.sinais_73, "PC": PC.sinais_pc,
            "ICHIMOKU": PC.sinais_ichi, "9.1": sinais_91, "9.2": LW.sinais_92, "9.3": LW.sinais_93,
            "9.4": LW.sinais_94, "BB_FFFD": LW.sinais_fffd, "HOLY": C3.sinais_holy_grail,
            "D7": C3.sinais_double7, "SQZ": C3.sinais_squeeze, "123": sinais_123}


_RK = None


def _init(rk):
    global _RK
    _RK = rk


def um_simbolo(s):
    rk = _RK
    rng = random.Random(f"{SEED}-{s}")
    ms = S.meses(s, rk)
    h1 = {}
    for mm in ms:
        h1.update({ts: v[:5] for ts, v in F.klines_mes("futures/um", s, mm).items() if v[0] > 0})
    if not h1:
        return []
    fund = []
    for mm in ms:
        fp = os.path.join(D.DIR_VISION, f"funding_{s}_{mm}.json")
        if os.path.exists(fp):
            fund += [tuple(x) for x in json.load(open(fp))]
    fund.sort()
    out = []
    SET = setups()
    for tf, horas in TFS.items():
        b = S.barras(h1, horas)
        for nome, fn in SET.items():
            try:
                sig = fn(b)
            except Exception as ex:  # setup que nao aguenta serie curta
                print(f"  erro {nome} {tf} {s}: {ex}", flush=True)
                continue
            com_sinal = {x[0] for x in sig}
            livre = 0
            for x in sig:
                i = x[0]
                if i + 1 >= len(b):
                    continue
                t = b[i][0]
                if s not in rk.get(t // DIA * DIA, ()) or not (F.INICIO <= t < F.FIM):
                    continue
                t0, t1 = b[i + 1][0], b[i + 1][0] + horas * H
                if t0 < livre:
                    continue
                fim = t + 11 * horas * H
                if len(x) == 3:                          # SFP: mercado na abertura, stop no pavio
                    lado, stop_px = x[1], x[2]
                    if t0 not in h1:
                        continue
                    ts, e = t0, h1[t0][0]
                    if lado * (e - stop_px) <= 0:
                        continue
                elif x[1] == 0:                          # NR7: OCO
                    o = P.oco(h1, t0, t1, x[2], x[3])
                    if o is None:
                        continue
                    lado, ts, e = o
                    stop_px = x[3] if lado > 0 else x[2]
                else:
                    lado, stop_px = x[1], x[3]
                    p = P.preencher(h1, t0, t1, lado, x[2])
                    if p is None:
                        continue
                    ts, e = p
                y = P.resultado(h1, fund, ts, e, lado, stop_px, fim)
                if y is None:
                    continue
                exc = P.placebo(h1, fund, b, i, lado, y["risco"], fim - ts, com_sinal, rng, horas)
                out.append((nome, tf, ts, lado, round(y["r"], 4), round(y["r_bruto"], 4),
                            None if exc is None else round(y["r"] - exc, 4)))
                livre = y["sai"]
    return out


def rodar():
    t0 = time.time()
    syms = T.simbolos()
    with ThreadPoolExecutor(16) as ex:
        vols = dict(zip(syms, ex.map(T.diario, syms)))
    vols = {s: v for s, v in vols.items() if v}
    T.TOP = S.TOP
    rk = T.ranking(vols)
    alguma = sorted({s for d, v in rk.items() if F.INICIO <= d < F.FIM for s in v})
    print(f"{len(alguma)} simbolos", flush=True)
    todos = []
    with ProcessPoolExecutor(max(2, os.cpu_count() - 2), initializer=_init, initargs=(rk,)) as ex:
        for k, r in enumerate(ex.map(um_simbolo, alguma, chunksize=2), 1):
            todos += r
            if k % 20 == 0:
                print(f"  {k}/{len(alguma)} simbolos, {len(todos)} trades, {time.time()-t0:.0f}s", flush=True)
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    json.dump(todos, open(CACHE, "w"))
    print(f"[{time.time()-t0:.0f}s] {len(todos)} trades gravados", flush=True)


def relatorio():
    tr = json.load(open(CACHE))
    cel = defaultdict(lambda: {"A": [], "B": []})
    for nome, tf, ts, lado, r, rb, exc in tr:
        cel[(nome, tf)]["A" if ts < CORTE else "B"].append({"ent": ts, "r": r, "r_bruto": rb, "excesso": exc})
    m = lambda xs, k="r": sum(x[k] for x in xs) / len(xs) if xs else float("nan")
    print("MAPA (R liquido medio: 2020-24 | 2025-26; n entre parenteses)")
    print(f"{'setup':<12}" + "".join(f"{tf:>22}" for tf in TFS))
    for nome in setups():
        print(f"{nome:<12}" + "".join(
            f"{m(cel[(nome, tf)]['A']):+.3f}|{m(cel[(nome, tf)]['B']):+.3f} ({len(cel[(nome, tf)]['A'])//1000}k)".rjust(22)
            for tf in TFS))
    print("\nR BRUTO medio 2020-24 por tempo grafico (media das celulas):")
    for tf in TFS:
        v = [m(cel[(n, tf)]["A"], "r_bruto") for n in setups() if cel[(n, tf)]["A"]]
        print(f"  {tf:>4}: {sum(v)/len(v):+.3f}R")
    elig = [(m(c["A"]), k) for k, c in cel.items() if len(c["A"]) >= 200]
    so_a = sum(1 for _, k in elig if (lambda b: b and b[1] > 0)(F.boot(cel[k]["A"], "r", 0.95)))
    print(f"\nCelulas elegiveis: {len(elig)} | com IC95 > 0 so em 2020-24: {so_a}")
    pares = [(m(c["A"]), m(c["B"])) for c in cel.values() if len(c["A"]) >= 200 and len(c["B"]) >= 50]
    if len(pares) > 2:
        import statistics as stt
        print(f"Correlacao R 2020-24 x R 2025-26 nas celulas: {stt.correlation(*zip(*pares)):+.2f} (n={len(pares)})")
    top = sorted(elig, reverse=True)[:3]
    print("\nSELECAO (3 melhores em 2020-24) -> VALIDACAO 2025-26 (IC 98.33%)")
    passou = []
    for ma, k in top:
        B = cel[k]["B"]
        bl, be = F.boot(B, "r", 1 - 0.05 / 3), F.boot(B, "excesso", 1 - 0.05 / 3)
        ok = bl and be and bl[3] >= 100 and bl[1] > 0 and be[1] > 0
        print(f"  {k[0]} {k[1]}: selecao {ma:+.3f}R (n={len(cel[k]['A'])})")
        print(f"     validacao R liq {F.fmt(bl)}\n     validacao excesso {F.fmt(be)}\n     -> {'PASSA' if ok else 'NAO PASSA'}")
        if ok:
            passou.append(k)
    print(f"\nDECISAO: {'PASSA: ' + ', '.join(f'{a} {b}' for a, b in passou) if passou else 'NAO PASSA'}")


if __name__ == "__main__":
    if "--relatorio" not in sys.argv:
        rodar()
    relatorio()
