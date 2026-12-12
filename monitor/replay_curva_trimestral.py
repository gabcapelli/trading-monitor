"""
Estudo 133 (Curva de futuros trimestrais na Binance: base extrema como sinal direcional).
PRE-REGISTRADO em 12/12/2026, antes de calcular qualquer retorno. Tentativa unica.

HIPOTESE
--------
Diferente do funding de 8h (varejo de curtissimo prazo, encerrado nos estudos
27/103/104/115), a base anualizada do contrato futuro trimestral (delivery vs.
perpetuo) reflete posicionamento institucional e demanda por hedge de medio
prazo. Compressao/inversao extrema da base indica panico/hedge excessivo
(contrarian comprado); expansao extrema indica euforia/alavancagem (contrarian
vendido).

DADOS (GRATUITO, ZERO LOOKAHEAD)
--------------------------------
- Contratos futuros trimestrais USD-M da Binance (`BTCUSDT_YYMMDD` e
  `ETHUSDT_YYMMDD`, 25 contratos de 2021-03 a 2027-03) e perpetuos `BTCUSDT` e
  `ETHUSDT`, klines diarios e funding real via `data.binance.vision`.
- Periodo: 2021-01-01 a 2026-11-30.

SINAL (100% PASSADO)
--------------------
No fechamento do dia UTC `d`, para cada ativo (BTC, ETH):
- Seleciona o contrato trimestral `Q` com menor vencimento tal que
  `15 <= (vencimento - d) <= 105` dias (frente liquida da curva, evita ruido
  dos ultimos 14 dias antes da liquidacao).
- `base_aa(d) = (close(Q, d) / close(Perp, d) - 1) * (365 / dias_ate_venc) * 100`.
- Percentis p10 e p90 calculados estritamente nos 180 dias anteriores
  `[d-180 .. d-1]` (minimo 90 dias validos).

REGRAS (DECIDE -- 2 bracos simetricos, Bonferroni IC 97.5%)
-----------------------------------------------------------
- Braco A (panico / base comprimida): `base_aa(d) <= p10(180d)` -> COMPRADO no
  perpetuo da abertura de `d + 1` ate `d + 8` (7 dias). Cooldown 7d por ativo.
- Braco B (euforia / base esticada): `base_aa(d) >= p90(180d)` -> VENDIDO no
  perpetuo da abertura de `d + 1` ate `d + 8` (7 dias). Cooldown 7d por ativo.
- Custo: 0.18% ida+volta + funding real da Binance em `[d+1, d+8)`.
- Controle de beta obrigatorio: compara contra TODOS os dias fora do sinal no
  mesmo periodo (mesmo lado, mesma duracao de 7d, com custo e funding).
- Bootstrap agrupado por SEMANA de entrada (BTC e ETH juntos na semana),
  5.000 reamostragens, semente 42.
- PASSA se, em algum dos 2 bracos, `liq` E `eventos - dias_fora` tiverem
  IC 97.5% (Bonferroni para 2 bracos) inteiro acima de zero (minimo 30 semanas).

DESCRITIVOS (sem poder de decisao)
----------------------------------
- Backwardation absoluto (`base_aa < 0% a.a.`); 1a metade (2021-2023) vs. 2a
  metade (2024-2026); BTC vs. ETH; horizontes 3d e 14d; combinacao A + B.
"""

import json
import os
import random
import re
import sys
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_deslistagem as D
import replay_llama_fees as F

AQUI = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(AQUI, "cache_derivativos")
DIA_MS = 86_400_000
ATIVOS = ("BTCUSDT", "ETHUSDT")
CUSTO = 0.18
COOLDOWN = 7
JANELA_PCT = 180
MIN_HIST = 90
N_BOOT, SEED = 5000, 42
ALFA = 0.025  # IC 97.5% (Bonferroni para 2 bracos)


def listar_trimestrais(base_sym):
    os.makedirs(CACHE, exist_ok=True)
    fp = os.path.join(CACHE, f"lista_q_{base_sym}.json")
    if os.path.exists(fp):
        return json.load(open(fp, encoding="utf-8"))
    url = f"https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?delimiter=/&prefix=data/futures/um/monthly/klines/{base_sym}_"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    txt = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
    syms = [x.split("</Prefix>")[0].rstrip("/").split("/")[-1] for x in txt.split("<CommonPrefixes><Prefix>")[1:]]
    qsyms = sorted(s for s in syms if re.search(r"_\d{6}$", s))
    json.dump(qsyms, open(fp, "w", encoding="utf-8"))
    return qsyms


def klines_1d_delivery(sym):
    os.makedirs(os.path.join(CACHE, "klines_q"), exist_ok=True)
    fp = os.path.join(CACHE, "klines_q", f"{sym}.json")
    if os.path.exists(fp):
        return {int(k): v for k, v in json.load(open(fp, encoding="utf-8")).items()}
    meses = D.meses_disponiveis("futures/um", sym)
    out = {}
    for m in meses:
        if m < "2020-12" or m > "2026-11":
            continue
        raw = D._get(f"{D.VISION}/futures/um/monthly/klines/{sym}/1d/{sym}-1d-{m}.zip")
        if not raw:
            continue
        for r in D._csv_zip(raw):
            ts = D._ms(r[0])
            if float(r[5]) > 0:
                out[ts // DIA_MS] = [float(r[1]), float(r[4])]
    json.dump(out, open(fp, "w", encoding="utf-8"))
    return out


def vencimento_dia(qsym):
    yymmdd = qsym.split("_")[1]
    d = date(2000 + int(yymmdd[:2]), int(yymmdd[2:4]), int(yymmdd[4:6]))
    return (d - date(1970, 1, 1)).days


def construir_base_diaria(sym, perp_1d, q_series):
    """Retorna {dia: (base_aa_pct, dias_ate_venc, qsym)}."""
    contratos = sorted((vencimento_dia(qs), qs, q_series[qs]) for qs in q_series)
    out = {}
    d_ini = (date(2021, 1, 1) - date(1970, 1, 1)).days
    d_fim = (date(2026, 11, 30) - date(1970, 1, 1)).days
    for d in range(d_ini, d_fim + 1):
        p = perp_1d.get(d)
        if not p or p[1] <= 0:
            continue
        for dv, qs, qs_s in contratos:
            dt_v = dv - d
            if 15 <= dt_v <= 105 and d in qs_s and qs_s[d][1] > 0:
                base_aa = (qs_s[d][1] / p[1] - 1.0) * (365.0 / dt_v) * 100.0
                out[d] = (base_aa, dt_v, qs)
                break
    return out


def percentil(vals, q):
    s = sorted(vals)
    idx = max(0, min(len(s) - 1, int(q * (len(s) - 1))))
    return s[idx]


def pre_aquecer_funding():
    meses = []
    a, m = 2021, 1
    while (a, m) <= (2026, 11):
        meses.append((a, m))
        a, m = (a + 1, 1) if m == 12 else (a, m + 1)
    tarefas = [(sym, a, m) for sym in ATIVOS for a, m in meses]
    def _w(x):
        sym, a, m = x
        t0 = int(datetime(a, m, 1, tzinfo=timezone.utc).timestamp() * 1000)
        D.funding(sym, t0, t0 + 3_600_000)
    with ThreadPoolExecutor(max_workers=8) as ex:
        list(ex.map(_w, tarefas))


def boot_semana(regs, campo, alfa=ALFA):
    val = [r for r in regs if r.get(campo) is not None]
    if len(val) < 3:
        return None
    por_sem = defaultdict(list)
    for r in val:
        por_sem[r["d_in"] // 7].append(r[campo])
    blocos = list(por_sem.values())
    rng = random.Random(SEED)
    ms = []
    for _ in range(N_BOOT):
        am = [x for b in (rng.choice(blocos) for _ in blocos) for x in b]
        ms.append(sum(am) / len(am))
    ms.sort()
    xs = sorted(r[campo] for r in val)
    return sum(xs) / len(xs), ms[int((alfa / 2) * N_BOOT)], ms[int((1 - alfa / 2) * N_BOOT) - 1], len(val), len(blocos), xs[len(xs) // 2], xs[0], xs[-1]


def boot_diff_semana(regs_ev, regs_ctl, campo, alfa=ALFA):
    ve = [r for r in regs_ev if r.get(campo) is not None]
    vc = [r for r in regs_ctl if r.get(campo) is not None]
    if len(ve) < 3 or len(vc) < 3:
        return None
    be = list(defaultdict(list, {k: [r[campo] for r in ve if r["d_in"] // 7 == k] for k in {r["d_in"] // 7 for r in ve}}).values())
    bc = list(defaultdict(list, {k: [r[campo] for r in vc if r["d_in"] // 7 == k] for k in {r["d_in"] // 7 for r in vc}}).values())
    rng = random.Random(SEED)
    ds = []
    for _ in range(N_BOOT):
        ae = [x for b in (rng.choice(be) for _ in be) for x in b]
        ac = [x for b in (rng.choice(bc) for _ in bc) for x in b]
        ds.append(sum(ae) / len(ae) - sum(ac) / len(ac))
    ds.sort()
    obs = sum(r[campo] for r in ve) / len(ve) - sum(r[campo] for r in vc) / len(vc)
    return obs, ds[int((alfa / 2) * N_BOOT)], ds[int((1 - alfa / 2) * N_BOOT) - 1]


def fmt(rot, regs, campo, alfa=ALFA):
    r = boot_semana(regs, campo, alfa)
    if not r:
        return f"  {rot:<36} (insuficiente)", None, 0
    m, lo, hi, n, n_sem, med, mn, mx = r
    ic = f"IC{100 * (1 - alfa):.1f}"
    return (f"  {rot:<36} n={n:>4} ({n_sem:>3} sem) media {m:+6.2f}% {ic} [{lo:+6.2f}, {hi:+6.2f}] "
            f"med {med:+6.2f}% pior {mn:+6.1f}% melh {mx:+6.1f}%"), lo, n_sem


def fmt_diff(rot, ev, ctl, campo, alfa=ALFA):
    r = boot_diff_semana(ev, ctl, campo, alfa)
    if not r:
        return f"  {rot:<36} (insuficiente)", None
    d, lo, hi = r
    ic = f"IC{100 * (1 - alfa):.1f}"
    return f"  {rot:<36} diff   {d:+6.2f}% {ic} [{lo:+6.2f}, {hi:+6.2f}]", lo


def main():
    print("Estudo 133 — Curva de Futuros Trimestrais na Binance (BTC/ETH, 2021-2026)")
    pre_aquecer_funding()
    perp = {sym: F.klines_1d_sym(sym) for sym in ATIVOS}
    q_all = {}
    for sym in ATIVOS:
        qsyms = listar_trimestrais(sym)
        with ThreadPoolExecutor(max_workers=8) as ex:
            res = list(ex.map(klines_1d_delivery, qsyms))
        q_all[sym] = dict(zip(qsyms, res))

    ev_a, ev_b, ctl_a, ctl_b, backw = [], [], [], [], []
    for sym in ATIVOS:
        base = construir_base_diaria(sym, perp[sym], q_all[sym])
        dias = sorted(base.keys())
        ult_a = ult_b = -10**9
        s = perp[sym]
        for d in dias:
            hist = [base[x][0] for x in range(d - JANELA_PCT, d) if x in base]
            if len(hist) < MIN_HIST:
                continue
            b_val = base[d][0]
            p10, p90 = percentil(hist, 0.10), percentil(hist, 0.90)
            d_in = d + 1
            if d_in not in s or (d_in + 7) not in s:
                continue

            def montar(lado):
                rec = {"sym": sym, "d": d, "d_in": d_in, "base_aa": round(b_val, 2),
                       "ano": int(datetime.fromtimestamp(d * 86400, timezone.utc).strftime("%Y"))}
                for k, dur in (("r3", 3), ("r7", 7), ("r14", 14)):
                    a, b = s.get(d_in), s.get(d_in + dur)
                    if not a or not b or a[0] <= 0:
                        rec[k] = None
                        continue
                    bruto = lado * 100.0 * (b[0] / a[0] - 1.0)
                    fund = 100.0 * D.funding(sym, d_in * DIA_MS, (d_in + dur) * DIA_MS)
                    rec[k] = bruto - CUSTO - lado * fund
                return rec

            eh_a = b_val <= p10
            eh_b = b_val >= p90
            if eh_a:
                if d - ult_a >= COOLDOWN:
                    ult_a = d
                    rec_a = montar(1)
                    ev_a.append(rec_a)
                    if b_val < 0:
                        backw.append(rec_a)
            else:
                ctl_a.append(montar(1))

            if eh_b:
                if d - ult_b >= COOLDOWN:
                    ult_b = d
                    ev_b.append(montar(-1))
            else:
                ctl_b.append(montar(-1))

    print(f"Eventos Braco A (base <= p10, comprado 7d): {len(ev_a)} | backwardation (<0%): {len(backw)}")
    print(f"Eventos Braco B (base >= p90, vendido 7d):  {len(ev_b)}\n")

    passou = False
    for nome, ev, ctl in (("Braco A: base<=p10 (comprado 7d)", ev_a, ctl_a),
                          ("Braco B: base>=p90 (vendido 7d)", ev_b, ctl_b)):
        l1, lo1, n_sem = fmt(f"DECIDE {nome}", ev, "r7")
        l2, _, _ = fmt(f"CONTROLE dias fora ({nome[:7]})", ctl, "r7")
        l3, lo_d = fmt_diff(f"DECIDE {nome[:7]} - fora", ev, ctl, "r7")
        print(l1); print(l2); print(l3); print()
        if n_sem >= 30 and lo1 is not None and lo1 > 0 and lo_d is not None and lo_d > 0:
            passou = True

    print("  descritivos (IC95, sem poder de decisao):")
    print(fmt("backwardation <0% a.a. (comprado 7d)", backw, "r7", alfa=0.05)[0])
    print(fmt_diff("backwardation - fora", backw, ctl_a, "r7", alfa=0.05)[0])
    comb = ev_a + ev_b
    print(fmt("combinado A + B (7d)", comb, "r7", alfa=0.05)[0])
    for nome, ev, ctl in (("A", ev_a, ctl_a), ("B", ev_b, ctl_b)):
        for k in ("r3", "r14"):
            print(fmt(f"{nome} horizonte {k}", ev, k, alfa=0.05)[0])
            print(fmt_diff(f"{nome} {k} - fora", ev, ctl, k, alfa=0.05)[0])
        for rot, fn in (("2021-2023", lambda r: r["ano"] <= 2023), ("2024-2026", lambda r: r["ano"] >= 2024),
                        ("so BTC", lambda r: r["sym"] == "BTCUSDT"), ("so ETH", lambda r: r["sym"] == "ETHUSDT")):
            sub = [r for r in ev if fn(r)]
            sub_c = [r for r in ctl if fn(r)]
            print(fmt(f"{nome} {rot}", sub, "r7", alfa=0.05)[0])
            print(fmt_diff(f"{nome} {rot} - fora", sub, sub_c, "r7", alfa=0.05)[0])

    print(f"\nDECISAO: {'PASSA' if passou else 'NAO PASSA'}")


if __name__ == "__main__":
    main()
