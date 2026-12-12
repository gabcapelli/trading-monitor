"""
Estudo 137 (Rolagem mecanica de commodities -- "Goldman Roll" em USO e UNG, 2006-2026).
PRE-REGISTRADO em 12/12/2026, antes de calcular qualquer retorno. Tentativa unica.

HIPOTESE
--------
Indices de commodities (GSCI, BCOM) e grandes ETFs (USO, UNG) rolam contratos
futuros do 1o para o 2o vencimento numa janela publica e fixa: do 5o ao 9o
pregao de cada mes ("Goldman Roll"). A venda mecanica do contrato frontal pode
pressionar o preco durante os pregoes 5-9 (Braco A: vendido) e gerar alivio
apos o fim da rolagem nos pregoes 10-14 (Braco B: comprado).

DADOS (GRATUITO, ZERO LOOKAHEAD)
--------------------------------
- `USO` (petroleo WTI, 2006-04 a 2026-11) e `UNG` (gas natural, 2007-04 a
  2026-11), `adjclose` via Yahoo Finance + `^IRX` (T-Bill 3m para excesso
  sobre taxa livre de risco). Descritivo tambem em `CL=F` (petroleo desde 2000).

REGRAS (DECIDE -- 2 bracos, Bonferroni IC 97.5%)
------------------------------------------------
Para cada mes com >= 15 pregoes:
- Braco A (durante o roll, VENDIDO): vende no fechamento do 4o pregao (`m[3]`)
  e recompra no fechamento do 9o pregao (`m[8]`, 5 pregoes).
- Braco B (pos-roll, COMPRADO): compra no fechamento do 9o pregao (`m[8]`) e
  vende no fechamento do 14o pregao (`m[13]`, 5 pregoes).
- Custo: 0.06% ida+volta. Ajuste de T-Bill (`^IRX`): ETF comprado ja embute o
  colateral em T-Bill -> `liq = lado * (ret_etf - tbill) - 0.06%`.
- Placebo obrigatorio: janelas de 5 pregoes fora dos dias 4..14 no mesmo periodo.
- Bootstrap agrupado por MES (USO e UNG juntos no mes), 5.000 reamostragens,
  semente 42, Bonferroni IC 97.5%.
- PASSA se em algum braco `liq` E `eventos - placebo` tiverem IC 97.5% > 0
  (minimo 60 meses).

DESCRITIVOS (sem poder de decisao)
----------------------------------
- USO vs. UNG separados; `CL=F` (2000-2026); 1a metade (2006-2015) vs. 2a
  metade (2016-2026); pre-roll (pregoes 1 a 4, vendido).
"""

import os
import random
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_virada_mes_eua as V

CUSTO = 0.06
N_BOOT, SEED = 5000, 42
ALFA = 0.025  # IC 97.5% (Bonferroni 2 bracos)


def avaliar_commodity(sym, serie, irx_pts, tem_tbill_embutido=True):
    datas = list(serie.keys())
    closes = [serie[d] for d in datas]
    por_mes = defaultdict(list)
    for i, d in enumerate(datas):
        por_mes[d[:7]].append(i)

    ev_a, ev_b, ev_pre, plac_a, plac_b = [], [], [], [], []
    for mes, idxs in sorted(por_mes.items()):
        if len(idxs) < 18:
            continue
        ano = int(mes[:4])

        def calc(i0, i1, lado):
            ret = 100.0 * (closes[i1] / closes[i0] - 1.0)
            tb = sum(V.taxa_tbill_dia(datas[j], irx_pts) for j in range(i0, i1)) if tem_tbill_embutido else 0.0
            return lado * (ret - tb) - CUSTO

        # Braco A: 4o pregao (idx 3) -> 9o pregao (idx 8), vendido
        ev_a.append({"mes": mes, "ano": ano, "sym": sym, "liq": calc(idxs[3], idxs[8], -1)})
        # Braco B: 9o pregao (idx 8) -> 14o pregao (idx 13), comprado
        ev_b.append({"mes": mes, "ano": ano, "sym": sym, "liq": calc(idxs[8], idxs[13], 1)})
        # Pre-roll descritivo: 1o pregao (idx 0) -> 4o pregao (idx 3), vendido
        ev_pre.append({"mes": mes, "ano": ano, "sym": sym, "liq": calc(idxs[0], idxs[3], -1)})
        # Placebo: resto do mes (ex.: pregao 14 -> ultimo ou 5 pregoes finais)
        if len(idxs) >= 19:
            i_p0, i_p1 = idxs[-6], idxs[-1]
            plac_a.append({"mes": mes, "ano": ano, "sym": sym, "liq": calc(i_p0, i_p1, -1)})
            plac_b.append({"mes": mes, "ano": ano, "sym": sym, "liq": calc(i_p0, i_p1, 1)})
    return ev_a, ev_b, ev_pre, plac_a, plac_b


def boot_mes(regs, alfa=ALFA):
    if len(regs) < 3:
        return None
    por_m = defaultdict(list)
    for r in regs:
        por_m[r["mes"]].append(r["liq"])
    blocos = list(por_m.values())
    rng = random.Random(SEED)
    ms = []
    for _ in range(N_BOOT):
        am = [x for b in (rng.choice(blocos) for _ in blocos) for x in b]
        ms.append(sum(am) / len(am))
    ms.sort()
    xs = sorted(r["liq"] for r in regs)
    return sum(xs) / len(xs), ms[int((alfa / 2) * N_BOOT)], ms[int((1 - alfa / 2) * N_BOOT) - 1], len(regs), len(blocos), xs[len(xs) // 2], xs[0], xs[-1]


def boot_diff_mes(ev, pl, alfa=ALFA):
    if len(ev) < 3 or len(pl) < 3:
        return None
    be = list(defaultdict(list, {m: [r["liq"] for r in ev if r["mes"] == m] for m in {r["mes"] for r in ev}}).values())
    bp = list(defaultdict(list, {m: [r["liq"] for r in pl if r["mes"] == m] for m in {r["mes"] for r in pl}}).values())
    rng = random.Random(SEED)
    ds = []
    for _ in range(N_BOOT):
        ae = [x for b in (rng.choice(be) for _ in be) for x in b]
        ap = [x for b in (rng.choice(bp) for _ in bp) for x in b]
        ds.append(sum(ae) / len(ae) - sum(ap) / len(ap))
    ds.sort()
    obs = sum(r["liq"] for r in ev) / len(ev) - sum(r["liq"] for r in pl) / len(pl)
    return obs, ds[int((alfa / 2) * N_BOOT)], ds[int((1 - alfa / 2) * N_BOOT) - 1]


def fmt(rot, regs, alfa=ALFA):
    r = boot_mes(regs, alfa)
    if not r:
        return f"  {rot:<36} (insuficiente)", None, 0
    m, lo, hi, n, nm, med, mn, mx = r
    ic = f"IC{100 * (1 - alfa):.1f}"
    return (f"  {rot:<36} n={n:>4} ({nm:>3} m) media {m:+6.2f}% {ic} [{lo:+6.2f}, {hi:+6.2f}] "
            f"med {med:+6.2f}% pior {mn:+6.1f}%"), lo, nm


def fmt_diff(rot, ev, pl, alfa=ALFA):
    r = boot_diff_mes(ev, pl, alfa)
    if not r:
        return f"  {rot:<36} (insuficiente)", None
    d, lo, hi = r
    ic = f"IC{100 * (1 - alfa):.1f}"
    return f"  {rot:<36} diff   {d:+6.2f}% {ic} [{lo:+6.2f}, {hi:+6.2f}]", lo


def main():
    print("Estudo 137 — Rolagem Mecanica de Commodities (Goldman Roll: USO e UNG, 2006-2026)\n")
    irx_pts = sorted(V.carregar_yahoo("^IRX", usar_adj=False).items())
    uso = V.carregar_yahoo("USO", usar_adj=True)
    ung = V.carregar_yahoo("UNG", usar_adj=True)
    clf = V.carregar_yahoo("CL=F", usar_adj=False)

    a_u, b_u, pre_u, pa_u, pb_u = avaliar_commodity("USO", uso, irx_pts, True)
    a_g, b_g, pre_g, pa_g, pb_g = avaliar_commodity("UNG", ung, irx_pts, True)
    a_c, b_c, _, pa_c, pb_c = avaliar_commodity("CL=F", clf, irx_pts, False)

    ev_a, ev_b = a_u + a_g, b_u + b_g
    pl_a, pl_b = pa_u + pa_g, pb_u + pb_g

    passou = False
    for nome, ev, pl in (("Braco A: roll du 5-9 (vendido)", ev_a, pl_a),
                         ("Braco B: pos-roll du 10-14 (comprado)", ev_b, pl_b)):
        l1, lo1, nm = fmt(f"DECIDE {nome}", ev)
        l2, _, _ = fmt(f"PLACEBO fim de mes ({nome[:7]})", pl)
        l3, lo_d = fmt_diff(f"DECIDE {nome[:7]} - placebo", ev, pl)
        print(l1); print(l2); print(l3); print()
        if nm >= 60 and lo1 is not None and lo1 > 0 and lo_d is not None and lo_d > 0:
            passou = True

    print("  descritivos (IC95):")
    for rot, ev, pl in (
        ("so USO — A (roll vendido)", a_u, pa_u), ("so USO — B (pos comprado)", b_u, pb_u),
        ("so UNG — A (roll vendido)", a_g, pa_g), ("so UNG — B (pos comprado)", b_g, pb_g),
        ("CL=F (2000-26) — A vendido", a_c, pa_c), ("CL=F (2000-26) — B comprado", b_c, pb_c),
        ("pre-roll du 1-4 (vendido)", pre_u + pre_g, pl_a),
    ):
        print(fmt(rot, ev, alfa=0.05)[0])
        print(fmt_diff(f"  diff {rot[:22]}", ev, pl, alfa=0.05)[0])

    print("\n  estabilidade temporal (IC95):")
    for nome, ev, pl in (("A", ev_a, pl_a), ("B", ev_b, pl_b)):
        for rot, fn in (("2006-2015", lambda r: r["ano"] <= 2015), ("2016-2026", lambda r: r["ano"] >= 2016)):
            sx = [r for r in ev if fn(r)]
            sp = [r for r in pl if fn(r)]
            print(fmt(f"{nome} {rot}", sx, alfa=0.05)[0])
            print(fmt_diff(f"{nome} diff {rot}", sx, sp, alfa=0.05)[0])

    print(f"\nDECISAO: {'PASSA' if passou else 'NAO PASSA'}")


if __name__ == "__main__":
    main()
