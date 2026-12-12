"""
Estudo 125 (drift pre-COPOM em Ibovespa/WIN e Dolar/WDO na B3).
PRE-REGISTRADO em 12/12/2026, antes de calcular qualquer retorno. Tentativa unica.

HIPOTESE
--------
Analogo ao pre-FOMC announcement drift (Lucca & Moench 2015; estudo 32 em BTC,
que falhou com apenas 53 eventos), investidores exigem premio de incerteza
antes das decisoes ordinarias do COPOM (anunciadas apos o fechamento do pregao
da quarta-feira da reuniao, ~18h30 BRT). O premio de risco pre-decisao pode
gerar drift positivo no Ibovespa (WIN) e/ou queda do dolar (WDO vendido) nos
2 dias uteis anteriores ao anuncio.

DADOS
-----
- Datas oficiais de todas as reunioes ORDINARIAS do COPOM (ReuniaoExtraordinaria
  == False) via API do Banco Central (historicotaxasjuros), 2000-01 a 2026-11.
- Ibovespa diario (^BVSP, 2000-2026) + carrego Meta Selic (mesmo carregador do
  estudo 119).
- Boletins PTAX do Banco Central (2011-07 a 2026-09, cache_ptax/boletins.json,
  cdi.json e ff.json ja versionados do estudo 47), com o mesmo ajuste de carrego
  CDI - Fed Funds do WDO.

REGRAS (DECIDE -- 2 bracos independentes, Bonferroni IC 97.5%)
--------------------------------------------------------------
Seja D o dia da decisao ordinaria do COPOM (anuncio apos o fechamento de D).
- Braco 1 (Ibovespa/WIN COMPRADO pre-COPOM): entra no fechamento de D - 2 e
  sai no fechamento de D (antes do anuncio). Custo 0.04% + carrego Selic.
- Braco 2 (Dolar/WDO VENDIDO pre-COPOM): vende na abertura da vespera J10(D-1)
  e recompra na ultima janela antes do anuncio J13(D). Custo 0.04% + carrego
  (CDI - Fed Funds).
- Placebo (controle obrigatorio): a mesma janela de 2 dias uteis em todos os
  DEMAIS dias uteis sem reuniao do COPOM na janela [d-2, d+1].
- Bootstrap por evento (5.000 reamostragens, semente 42).
- PASSA se, em algum dos 2 bracos, `liq` E `eventos - placebo` tiverem
  IC 97.5% (Bonferroni para 2 bracos) inteiro acima de zero.
  Menos de 60 eventos: SEM AMOSTRA.

DESCRITIVOS (sem poder de decisao)
----------------------------------
- 1a metade vs. 2a metade; pos-2020; janela de 1 dia (D-1 -> D); pos-COPOM
  (D -> D+1 e D -> D+2); Ibovespa sem desconto de CDI (BOVA11/a vista);
  reunioes de corte vs. alta vs. manutencao da Selic (so diagnostico, pois a
  decisao so e conhecida depois).
"""

import json
import os
import sys
from collections import defaultdict
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_vencimento_win as W

AQUI = os.path.dirname(os.path.abspath(__file__))
CACHE_PTAX = os.path.join(AQUI, "cache_ptax")
CUSTO = 0.04


def datas_copom(copom):
    """Datas ISO (YYYY-MM-DD) das reunioes ordinarias do COPOM entre 2000-01 e 2026-11."""
    out = []
    for r in copom:
        if r.get("ReuniaoExtraordinaria"):
            continue
        dt = (r.get("DataReuniaoCopom") or "")[:10]
        if "2000-01-01" <= dt <= "2026-11-30":
            out.append(dt)
    return sorted(set(out))


def avaliar_ibov(copom_datas, datas, closes, selic_pts):
    idx_de = {d: i for i, d in enumerate(datas)}
    ev_idxs = []
    ev_set = set()
    for d in copom_datas:
        if d in idx_de:
            i = idx_de[d]
            ev_idxs.append(i)
            for k in range(-2, 2):
                ev_set.add(i + k)
    plac_idxs = [i for i, d in enumerate(datas) if "2000-01-01" <= d <= "2026-11-30" and i not in ev_set]

    def calc(indices):
        regs = []
        n = len(datas)
        for idx in indices:
            if idx < 3 or idx + 2 >= n:
                continue
            def r_long(i0, i1, com_car=True):
                bruto = 100.0 * (closes[i1] / closes[i0] - 1.0)
                car = -W.carrego_pct(datas, i0, i1, selic_pts) if com_car else 0.0
                return bruto + car - CUSTO
            regs.append({
                "data": datas[idx], "ano": int(datas[idx][:4]),
                "pre2": r_long(idx - 2, idx, True),
                "pre2_spot": r_long(idx - 2, idx, False),
                "pre1": r_long(idx - 1, idx, True),
                "pos1": r_long(idx, idx + 1, True),
                "pos2": r_long(idx, idx + 2, True),
            })
        return regs

    return calc(ev_idxs), calc(plac_idxs)


def carregar_ptax():
    """Carrega J10/J13 diarios + CDI + Fed Funds do cache do estudo 47."""
    bols = json.load(open(os.path.join(CACHE_PTAX, "boletins.json"), encoding="utf-8"))
    cdi_raw = json.load(open(os.path.join(CACHE_PTAX, "cdi.json"), encoding="utf-8"))
    ff_raw = json.load(open(os.path.join(CACHE_PTAX, "ff.json"), encoding="utf-8"))

    por_dia = defaultdict(list)
    for b in bols:
        tipo = b.get("tipoBoletim", "")
        if tipo not in ("Abertura", "Intermediário"):
            continue
        dt_h = b.get("dataHoraCotacao", "")
        cot = b.get("cotacaoVenda")
        if dt_h and cot:
            por_dia[dt_h[:10]].append((dt_h[11:19], tipo, float(cot)))

    dias = {}
    for d, itens in sorted(por_dia.items()):
        itens.sort()
        j10 = next((c for h, t, c in itens if t == "Abertura"), None)
        j13 = next((c for h, t, c in reversed(itens) if t == "Intermediário" and h >= "12:30:00"), None)
        if j10 and j13:
            dias[d] = (j10, j13)

    cdi = {}
    for x in cdi_raw:
        dd, mm, aa = x["data"].split("/")
        cdi[f"{aa}-{mm}-{dd}"] = float(x["valor"])  # % ao dia util

    ff = {}
    if isinstance(ff_raw, dict):
        ff = {k: float(v) for k, v in ff_raw.items() if v is not None}
    elif isinstance(ff_raw, list):
        for x in ff_raw:
            if isinstance(x, (list, tuple)) and len(x) >= 2 and x[1] is not None:
                ff[x[0]] = float(x[1])
            elif isinstance(x, dict) and x.get("date") and x.get("value") is not None:
                ff[x["date"]] = float(x["value"])
    return dias, cdi, ff


def avaliar_ptax(copom_datas):
    dias, cdi, ff = carregar_ptax()
    datas = list(dias.keys())
    idx_de = {d: i for i, d in enumerate(datas)}
    ff_sorted = sorted(ff.items())

    def ff_dia(d):
        if not ff_sorted:
            return 0.0
        lo, hi = 0, len(ff_sorted) - 1
        res = ff_sorted[0][1]
        while lo <= hi:
            mid = (lo + hi) // 2
            if ff_sorted[mid][0] <= d:
                res = ff_sorted[mid][1]
                lo = mid + 1
            else:
                hi = mid - 1
        return res / 252.0  # % ao dia util

    ev_idxs, ev_set = [], set()
    for d in copom_datas:
        if d in idx_de:
            i = idx_de[d]
            ev_idxs.append(i)
            for k in range(-2, 2):
                ev_set.add(i + k)
    plac_idxs = [i for i in range(len(datas)) if i not in ev_set]

    def calc(indices):
        regs = []
        n = len(datas)
        for idx in indices:
            if idx < 2 or idx + 2 >= n:
                continue
            d_ant, d_ev = datas[idx - 1], datas[idx]
            p_in, p_out = dias[d_ant][0], dias[d_ev][1]  # J10(D-1) -> J13(D)
            # vendido em dolar ganha -ret + carrego (CDI - FF/252) por ~1.5 dia util (~1 dia util de overnight)
            car1 = cdi.get(d_ant, 0.0) - ff_dia(d_ant)
            ret_v = -100.0 * (p_out / p_in - 1.0) + car1 - CUSTO
            # descritivo: 1 dia (J13(D-1) -> J13(D)) e pos (J13(D) -> J13(D+1))
            ret_1d = -100.0 * (dias[d_ev][1] / dias[d_ant][1] - 1.0) + car1 - CUSTO
            d_pos = datas[idx + 1]
            car_pos = cdi.get(d_ev, 0.0) - ff_dia(d_ev)
            ret_pos1 = -100.0 * (dias[d_pos][1] / dias[d_ev][1] - 1.0) + car_pos - CUSTO
            regs.append({
                "data": d_ev, "ano": int(d_ev[:4]),
                "wdo_pre": ret_v, "wdo_1d": ret_1d, "wdo_pos1": ret_pos1,
            })
        return regs

    return calc(ev_idxs), calc(plac_idxs)


def main():
    ibov = W.carregar_ibov()
    copom = W.carregar_copom_selic()
    selic_pts = W.mapa_selic(copom)
    c_datas = datas_copom(copom)

    datas = list(ibov.keys())
    closes = [ibov[d] for d in datas]
    ib_ev, ib_pl = avaliar_ibov(c_datas, datas, closes, selic_pts)
    wd_ev, wd_pl = avaliar_ptax(c_datas)

    print(f"Estudo 125 — Drift pre-COPOM em Ibovespa/WIN e Dolar/WDO (reunioes ordinarias)")
    print(f"Reunioes ordinarias (2000-2026): {len(c_datas)} | Ibov validas: {len(ib_ev)} | PTAX/WDO (2011-2026): {len(wd_ev)}\n")

    passou = False
    # Braco 1: Ibov
    l1, lo1 = W.fmt("DECIDE Braco 1: WIN comprado D-2->D", [r["pre2"] for r in ib_ev])
    l2, _ = W.fmt("PLACEBO WIN comprado (sem COPOM)", [r["pre2"] for r in ib_pl])
    l3, lod1 = W.fmt_diff("DECIDE WIN eventos - placebo", [r["pre2"] for r in ib_ev], [r["pre2"] for r in ib_pl])
    print(l1); print(l2); print(l3); print()
    if lo1 is not None and lo1 > 0 and lod1 is not None and lod1 > 0:
        passou = True

    # Braco 2: WDO
    l4, lo2 = W.fmt("DECIDE Braco 2: WDO vendido J10(D-1)->J13(D)", [r["wdo_pre"] for r in wd_ev])
    l5, _ = W.fmt("PLACEBO WDO vendido (sem COPOM)", [r["wdo_pre"] for r in wd_pl])
    l6, lod2 = W.fmt_diff("DECIDE WDO eventos - placebo", [r["wdo_pre"] for r in wd_ev], [r["wdo_pre"] for r in wd_pl])
    print(l4); print(l5); print(l6); print()
    if lo2 is not None and lo2 > 0 and lod2 is not None and lod2 > 0:
        passou = True

    print("  descritivos Ibovespa (IC95):")
    for k, rot in (("pre2_spot", "WIN D-2->D sem CDI"), ("pre1", "WIN D-1->D"),
                   ("pos1", "WIN pos D->D+1"), ("pos2", "WIN pos D->D+2")):
        print(W.fmt(f"copom {rot}", [r[k] for r in ib_ev], alfa=0.05)[0])
        print(W.fmt_diff(f"diff  {rot}", [r[k] for r in ib_ev], [r[k] for r in ib_pl], alfa=0.05)[0])
    for rot, fn in (("2000-2013", lambda r: r["ano"] <= 2013), ("2014-2026", lambda r: r["ano"] >= 2014), ("2020-2026", lambda r: r["ano"] >= 2020)):
        print(W.fmt(f"WIN pre2 {rot}", [r["pre2"] for r in ib_ev if fn(r)], alfa=0.05)[0])
        print(W.fmt_diff(f"WIN diff {rot}", [r["pre2"] for r in ib_ev if fn(r)], [r["pre2"] for r in ib_pl if fn(r)], alfa=0.05)[0])

    print("\n  descritivos WDO/PTAX (IC95):")
    for k, rot in (("wdo_1d", "WDO J13(D-1)->J13(D)"), ("wdo_pos1", "WDO pos J13(D)->J13(D+1)")):
        print(W.fmt(f"copom {rot}", [r[k] for r in wd_ev], alfa=0.05)[0])
        print(W.fmt_diff(f"diff  {rot}", [r[k] for r in wd_ev], [r[k] for r in wd_pl], alfa=0.05)[0])
    for rot, fn in (("2011-2018", lambda r: r["ano"] <= 2018), ("2019-2026", lambda r: r["ano"] >= 2019)):
        print(W.fmt(f"WDO pre {rot}", [r["wdo_pre"] for r in wd_ev if fn(r)], alfa=0.05)[0])
        print(W.fmt_diff(f"WDO diff {rot}", [r["wdo_pre"] for r in wd_ev if fn(r)], [r["wdo_pre"] for r in wd_pl if fn(r)], alfa=0.05)[0])

    dec = "SEM AMOSTRA" if (len(ib_ev) < 60 or len(wd_ev) < 60) else ("PASSA" if passou else "NAO PASSA")
    print(f"\nDECISAO: {dec}")


if __name__ == "__main__":
    main()
