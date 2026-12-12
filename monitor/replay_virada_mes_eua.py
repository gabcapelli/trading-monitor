"""
Estudo 136 (Virada do mes / Turn-of-the-Month nos EUA: SPY e QQQ, 1995-2026).
PRE-REGISTRADO em 12/12/2026, antes de calcular qualquer retorno. Tentativa unica.

HIPOTESE
--------
Mesma regra estrutural que PASSOU na B3 (estudo 120; Lakonishok & Smidt):
aportes automaticos de 401(k), folhas de pagamento e fundos de pensao entram
no mercado nos ultimos e primeiros pregoes do mes. Nos EUA o fluxo passivo de
401(k) cresceu enormemente na ultima decada; o teste verifica se o efeito e
forte e se sobrevive em 2015-2026 e 2020-2026 (ao contrario do Ibovespa, que
caiu para +0.05% em 2020-26).

DADOS (GRATUITO, ZERO LOOKAHEAD)
--------------------------------
- `SPY` (S&P 500 ETF, `adjclose` = retorno total com dividendos, 1995-01 a
  2026-11, ~382 meses) e `QQQ` (Nasdaq 100 ETF, 1999-03 a 2026-11, descritivo).
- Taxa livre de risco em USD: T-Bill de 3 meses (`^IRX`, Yahoo Finance, % a.a.)
  para calcular o retorno liquido do custo de oportunidade / carrego do futuro
  `ES`/`MES` (exatamente como o CDI foi descontado no estudo 120).

REGRA (DECIDE -- identica ao estudo 120)
----------------------------------------
- Compra `SPY` no fechamento do PENULTIMO pregao do mes (`m[-2]`).
- Vende no fechamento do 3o pregao do mes seguinte (`prox[2]`, janela de 4
  pregoes). Sem stop, sem alvo.
- Custo: 0.04% ida+volta.
- `liq` (decide) = bruto - tbill_4du - 0.04%.
- `excesso` (decide) = liq - media de `liq` de todas as janelas de 4 pregoes
  FORA da virada do mes no mesmo periodo (remove beta do S&P 500).
- Bootstrap por evento (5.000 reamostragens, semente 42, IC95).
- PASSA se em `SPY` (1995-2026):
  1) `liq` tiver IC95 inteiro > 0; E
  2) `excesso` (eventos - janelas fora) tiver IC95 inteiro > 0; E
  3) excesso em 2015-2026 for positivo.

DESCRITIVOS (sem poder de decisao)
----------------------------------
- Recortes por periodo (1995-2004, 2005-2014, 2015-2019, 2020-2026, 2015-2026);
  `QQQ` (Nasdaq 100, 1999-2026); sem os 10 melhores meses; taxa de acerto.
"""

import json
import os
import random
import sys
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(AQUI, "cache_eua")
CUSTO = 0.04
N_BOOT, SEED = 5000, 42


def carregar_yahoo(sym, usar_adj=True):
    os.makedirs(CACHE, exist_ok=True)
    safe = sym.replace("^", "IDX_").replace("=", "_")
    fp = os.path.join(CACHE, f"{safe}.json")
    if os.path.exists(fp):
        return json.load(open(fp, encoding="utf-8"))
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym.replace('^', '%5E')}?period1=788918400&period2=1800000000&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    r = json.loads(urllib.request.urlopen(req, timeout=40).read().decode("utf-8"))["chart"]["result"][0]
    ts = r["timestamp"]
    closes = (r["indicators"].get("adjclose") or [{}])[0].get("adjclose") if usar_adj else None
    if not closes:
        closes = r["indicators"]["quote"][0]["close"]
    out = {}
    for t, c in zip(ts, closes):
        if c is not None and c > 0:
            dt = datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d")
            if "1995-01-01" <= dt <= "2026-11-30":
                out[dt] = float(c)
    ordenado = dict(sorted(out.items()))
    json.dump(ordenado, open(fp, "w", encoding="utf-8"))
    return ordenado


def taxa_tbill_dia(dt, irx_pts):
    """Taxa diaria (%) a partir do T-Bill 3m (^IRX, em % a.a.)."""
    lo, hi = 0, len(irx_pts) - 1
    res = irx_pts[0][1]
    while lo <= hi:
        mid = (lo + hi) // 2
        if irx_pts[mid][0] <= dt:
            res = irx_pts[mid][1]
            lo = mid + 1
        else:
            hi = mid - 1
    return ((1.0 + max(res, 0.0) / 100.0) ** (1.0 / 252.0) - 1.0) * 100.0


def avaliar_ativo(serie, irx_pts):
    datas = list(serie.keys())
    closes = [serie[d] for d in datas]
    por_mes = defaultdict(list)
    for i, d in enumerate(datas):
        por_mes[d[:7]].append(i)
    meses = sorted(por_mes.keys())

    evs, ev_dias = [], set()
    for m0, m1 in zip(meses, meses[1:]):
        if len(por_mes[m0]) < 2 or len(por_mes[m1]) < 3:
            continue
        i_in = por_mes[m0][-2]
        i_out = por_mes[m1][2]
        if i_out <= i_in or (i_out - i_in) > 6:
            continue
        bruto = 100.0 * (closes[i_out] / closes[i_in] - 1.0)
        tb = sum(taxa_tbill_dia(datas[i], irx_pts) for i in range(i_in, i_out))
        liq = bruto - tb - CUSTO
        evs.append({"mes": m0, "ano": int(m0[:4]), "compra": datas[i_in], "venda": datas[i_out],
                    "bruto": bruto, "tbill": tb, "liq": liq})
        for i in range(i_in, i_out + 1):
            ev_dias.add(i)

    # janelas de 4 pregoes estritamente fora da virada do mes (nao-sobrepostas de 4 em 4 ou todas)
    fora = []
    for i in range(0, len(datas) - 4):
        if any((i + k) in ev_dias for k in range(5)):
            continue
        bruto = 100.0 * (closes[i + 4] / closes[i] - 1.0)
        tb = sum(taxa_tbill_dia(datas[j], irx_pts) for j in range(i, i + 4))
        fora.append({"ano": int(datas[i][:4]), "bruto": bruto, "liq": bruto - tb - CUSTO})
    return evs, fora


def boot_media(xs):
    if len(xs) < 3:
        return None
    rng = random.Random(SEED)
    ms = sorted(sum(rng.choice(xs) for _ in xs) / len(xs) for _ in range(N_BOOT))
    s = sorted(xs)
    return sum(xs) / len(xs), ms[int(0.025 * N_BOOT)], ms[int(0.975 * N_BOOT) - 1], len(xs), s[len(s) // 2], s[0], s[-1]


def boot_diff(xs, ys):
    if len(xs) < 3 or len(ys) < 3:
        return None
    rng = random.Random(SEED)
    ds = sorted(sum(rng.choice(xs) for _ in xs) / len(xs) - sum(rng.choice(ys) for _ in ys) / len(ys) for _ in range(N_BOOT))
    return sum(xs) / len(xs) - sum(ys) / len(ys), ds[int(0.025 * N_BOOT)], ds[int(0.975 * N_BOOT) - 1]


def fmt(rot, xs):
    r = boot_media(xs)
    if not r:
        return f"  {rot:<36} (insuficiente)", None
    m, lo, hi, n, med, mn, mx = r
    pos = sum(1 for x in xs if x > 0)
    return (f"  {rot:<36} n={n:>4} media {m:+6.2f}% IC95 [{lo:+6.2f}, {hi:+6.2f}] "
            f"med {med:+6.2f}% pos {pos}/{n} ({100*pos/n:.0f}%) pior {mn:+6.1f}%"), lo


def fmt_diff(rot, xs, ys):
    r = boot_diff(xs, ys)
    if not r:
        return f"  {rot:<36} (insuficiente)", None
    d, lo, hi = r
    return f"  {rot:<36} diff   {d:+6.2f}% IC95 [{lo:+6.2f}, {hi:+6.2f}]", lo


def relatorio(nome, evs, fora, decide=False):
    xs = [e["liq"] for e in evs]
    ys = [f["liq"] for f in fora]
    print(f"=== {nome} ({evs[0]['compra']} a {evs[-1]['venda']}) ===")
    l1, lo1 = fmt(f"{'DECIDE ' if decide else ''}liq (virada 4du - TBill)", xs)
    l2, _ = fmt("CONTROLE 4du fora da virada", ys)
    l3, lo_d = fmt_diff(f"{'DECIDE ' if decide else ''}excesso vs fora", xs, ys)
    print(l1); print(l2); print(l3)
    top10 = sorted(xs)[:-10] if len(xs) > 20 else xs
    print(f"  sem os 10 melhores meses: media {sum(top10)/len(top10):+.2f}%")
    print("  por periodo:")
    exc_15 = None
    for rot, a0, a1 in (("1995-2004", 1995, 2004), ("2005-2014", 2005, 2014),
                        ("2015-2019", 2015, 2019), ("2020-2026", 2020, 2026), ("2015-2026", 2015, 2026)):
        sx = [e["liq"] for e in evs if a0 <= e["ano"] <= a1]
        sy = [f["liq"] for f in fora if a0 <= f["ano"] <= a1]
        if len(sx) < 5:
            continue
        print(fmt(f"  liq {rot}", sx)[0])
        ld, _ = fmt_diff(f"  exc {rot}", sx, sy)
        print(ld)
        if rot == "2015-2026":
            exc_15 = (sum(sx) / len(sx)) - (sum(sy) / len(sy))
    print()
    return lo1, lo_d, exc_15


def main():
    print("Estudo 136 — Virada do Mes (Turn-of-the-Month) nos EUA: SPY e QQQ\n")
    irx = carregar_yahoo("^IRX", usar_adj=False)
    irx_pts = sorted(irx.items())
    spy = carregar_yahoo("SPY", usar_adj=True)
    qqq = carregar_yahoo("QQQ", usar_adj=True)

    evs_s, fora_s = avaliar_ativo(spy, irx_pts)
    evs_q, fora_q = avaliar_ativo(qqq, irx_pts)

    lo1, lo_d, exc_15 = relatorio("SPY (S&P 500, DECIDE)", evs_s, fora_s, decide=True)
    relatorio("QQQ (Nasdaq 100, descritivo)", evs_q, fora_q, decide=False)

    passou = bool(lo1 and lo_d and lo1 > 0 and lo_d > 0 and exc_15 is not None and exc_15 > 0)
    print(f"DECISAO: {'PASSA' if passou else 'NAO PASSA'}")


if __name__ == "__main__":
    main()
