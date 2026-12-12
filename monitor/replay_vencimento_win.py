"""
Estudo 124 (vencimento do indice futuro WIN/IND na B3).
PRE-REGISTRADO em 12/12/2026, antes de calcular qualquer retorno. Tentativa unica.

HIPOTESE
--------
Na B3, os contratos futuros de Ibovespa (IND/WIN) vencem na quarta-feira mais
proxima do dia 15 dos meses pares (fev, abr, jun, ago, out, dez), ou no pregao
seguinte se feriado. A rolagem institucional obrigatoria e o desmonte de
arbitragem a vista x futuro em torno do vencimento podem gerar pressao
direcional nos dias anteriores ou reversao logo apos o vencimento.

DADOS
-----
- Ibovespa diario (^BVSP, fechamento ajustado/oficial) via Yahoo Finance
  (2000-01-01 a 2026-11-30), cache local em monitor/cache_b3/ibov_diario.json.
- Meta Selic (proxy do carrego CDI do futuro WIN) via API oficial do Banco
  Central (historicotaxasjuros), cache em monitor/cache_b3/copom_selic.json.
  O Ibovespa ja e indice de retorno total; o futuro WIN carrega ~CDI por dia
  util (comprado perde CDI/252 por dia util, vendido ganha).

EVENTOS
-------
- Meses pares de 2000-01 a 2026-11 (~161 vencimentos bimestrais).
- Data teorica = quarta-feira mais proxima do dia 15 (entre dia 12 e dia 18).
  Se nao houver pregao nessa data, usa o primeiro pregao seguinte (regra B3).
- Placebo (controle obrigatorio): todas as DEMAIS quartas-feiras com pregao no
  mesmo periodo (~1.200 datas que NAO sao vencimento bimestral).

REGRAS (DECIDE -- 2 bracos pre-fixados, Bonferroni IC 97.5%)
------------------------------------------------------------
- Braco A (reversao pos-vencimento): mede r_pre = close(V) / close(V - 2) - 1;
  entra no fechamento de V no lado OPOSTO a r_pre e sai no fechamento de V + 2.
- Braco B (drift pre-vencimento): entra COMPRADO no fechamento de V - 3 e sai
  no fechamento de V.
- Custo: 0.04% ida e volta (conservador para WIN). Sem stop, sem alvo.
- `liq` = lado * (saida/entrada - 1) - lado * carrego_selic - 0.04%.
- Bootstrap por evento (5.000 reamostragens, semente 42).
- PASSA se, em algum dos 2 bracos, `liq` E `vencimentos - placebo` tiverem
  IC 97.5% (Bonferroni para 2 bracos) inteiro acima de zero.
  Menos de 60 eventos: SEM AMOSTRA.

DESCRITIVOS (sem poder de decisao)
----------------------------------
- 1a metade (2000-2012) vs. 2a metade (2013-2026); pos-2020; janelas 1d, 3d e
  5d; retorno bruto (sem desconto de CDI, equivalente a BOVA11/a vista).
"""

import json
import os
import random
import sys
import urllib.request
from datetime import date, datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(AQUI, "cache_b3")
INICIO, FIM = date(2000, 1, 1), date(2026, 11, 30)
CUSTO = 0.04
N_BOOT, SEED = 5000, 42
ALFA = 0.025  # IC 97.5% (Bonferroni para 2 bracos)


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode("utf-8")


def carregar_ibov():
    os.makedirs(CACHE, exist_ok=True)
    fp = os.path.join(CACHE, "ibov_diario.json")
    if os.path.exists(fp):
        return json.load(open(fp, encoding="utf-8"))
    url = "https://query1.finance.yahoo.com/v8/finance/chart/%5EBVSP?period1=915148800&period2=1800000000&interval=1d"
    d = json.loads(_get(url))["chart"]["result"][0]
    ts_list = d["timestamp"]
    closes = d["indicators"]["quote"][0]["close"]
    out = {}
    for ts, c in zip(ts_list, closes):
        if c is None or c <= 0:
            continue
        dt = datetime.fromtimestamp(ts, timezone(timedelta(hours=-3))).strftime("%Y-%m-%d")
        out[dt] = float(c)
    ordenado = dict(sorted(out.items()))
    json.dump(ordenado, open(fp, "w", encoding="utf-8"))
    return ordenado


def carregar_copom_selic():
    os.makedirs(CACHE, exist_ok=True)
    fp = os.path.join(CACHE, "copom_selic.json")
    if os.path.exists(fp):
        return json.load(open(fp, encoding="utf-8"))
    d = json.loads(_get("https://www.bcb.gov.br/api/servico/sitebcb/historicotaxasjuros"))["conteudo"]
    json.dump(d, open(fp, "w", encoding="utf-8"), ensure_ascii=False)
    return d


def mapa_selic(copom):
    """Lista ordenada [(date_inicio_vigencia, taxa_aa_frac)] para carrego diario."""
    pts = []
    for r in copom:
        dt_str = r.get("DataInicioVigencia") or r.get("DataReuniaoCopom")
        taxa = r.get("MetaSelic")
        if dt_str and taxa is not None:
            pts.append((dt_str[:10], float(taxa) / 100.0))
    return sorted(pts)


def taxa_no_dia(dt_str, pts):
    # busca linear simples / binaria sobre ~280 pontos
    lo, hi = 0, len(pts) - 1
    res = pts[0][1]
    while lo <= hi:
        mid = (lo + hi) // 2
        if pts[mid][0] <= dt_str:
            res = pts[mid][1]
            lo = mid + 1
        else:
            hi = mid - 1
    return res


def vencimentos_e_placebos(datas):
    """Retorna (indices_vencimentos, indices_placebo) dentro da lista ordenada `datas`."""
    idx_de = {d: i for i, d in enumerate(datas)}
    venc_set = set()
    venc = []
    for ano in range(INICIO.year, FIM.year + 1):
        for mes in (2, 4, 6, 8, 10, 12):
            d15 = date(ano, mes, 15)
            # quarta-feira = weekday 2; distancia minima em [-3, +3]
            melhor = min((d15 + timedelta(days=k) for k in range(-3, 4) if (d15 + timedelta(days=k)).weekday() == 2),
                         key=lambda x: abs((x - d15).days))
            if melhor < INICIO or melhor > FIM:
                continue
            # primeiro pregao >= melhor (regra B3 para feriados)
            alvo = None
            for k in range(0, 7):
                s = (melhor + timedelta(days=k)).isoformat()
                if s in idx_de:
                    alvo = idx_de[s]
                    break
            if alvo is not None and alvo not in venc_set:
                venc_set.add(alvo)
                venc.append(alvo)
    placebos = []
    for i, s in enumerate(datas):
        d = date.fromisoformat(s)
        if INICIO <= d <= FIM and d.weekday() == 2 and i not in venc_set:
            placebos.append(i)
    return venc, placebos


def carrego_pct(datas, i0, i1, selic_pts):
    """Carrego aproximado do futuro WIN em % entre i0 e i1 (dias uteis = i1 - i0)."""
    tot = 0.0
    for i in range(i0, i1):
        r_aa = taxa_no_dia(datas[i], selic_pts)
        tot += ((1.0 + r_aa) ** (1.0 / 252.0) - 1.0) * 100.0
    return tot


def avaliar(indices, datas, closes, selic_pts):
    regs = []
    n = len(datas)
    for idx in indices:
        if idx < 5 or idx + 5 >= n:
            continue
        c_v = closes[idx]
        c_m2 = closes[idx - 2]
        r_pre = c_v / c_m2 - 1.0
        if r_pre == 0:
            continue
        lado_rev = -1 if r_pre > 0 else 1

        def ret_fut(i0, i1, lado, com_carrego=True):
            bruto = lado * 100.0 * (closes[i1] / closes[i0] - 1.0)
            car = (-lado * carrego_pct(datas, i0, i1, selic_pts)) if com_carrego else 0.0
            return bruto + car - CUSTO

        regs.append({
            "data": datas[idx],
            "ano": int(datas[idx][:4]),
            "rev2": ret_fut(idx, idx + 2, lado_rev, True),
            "rev2_spot": ret_fut(idx, idx + 2, lado_rev, False),
            "rev1": ret_fut(idx, idx + 1, lado_rev, True),
            "rev3": ret_fut(idx, idx + 3, lado_rev, True),
            "pre3": ret_fut(idx - 3, idx, 1, True),
            "pre3_spot": ret_fut(idx - 3, idx, 1, False),
            "pre1": ret_fut(idx - 1, idx, 1, True),
            "pre5": ret_fut(idx - 5, idx, 1, True),
            "pos2_long": ret_fut(idx, idx + 2, 1, True),
        })
    return regs


def boot_media(xs, alfa=ALFA):
    xs = [x for x in xs if x is not None]
    if len(xs) < 3:
        return None
    rng = random.Random(SEED)
    ms = sorted(sum(rng.choice(xs) for _ in xs) / len(xs) for _ in range(N_BOOT))
    s = sorted(xs)
    return sum(xs) / len(xs), ms[int((alfa / 2) * N_BOOT)], ms[int((1 - alfa / 2) * N_BOOT) - 1], len(xs), s[len(s) // 2], s[0], s[-1]


def boot_diff(xs, ys, alfa=ALFA):
    xs = [x for x in xs if x is not None]
    ys = [y for y in ys if y is not None]
    if len(xs) < 3 or len(ys) < 3:
        return None
    rng = random.Random(SEED)
    ds = sorted(
        sum(rng.choice(xs) for _ in xs) / len(xs) - sum(rng.choice(ys) for _ in ys) / len(ys)
        for _ in range(N_BOOT)
    )
    return sum(xs) / len(xs) - sum(ys) / len(ys), ds[int((alfa / 2) * N_BOOT)], ds[int((1 - alfa / 2) * N_BOOT) - 1]


def fmt(rot, xs, alfa=ALFA):
    r = boot_media(xs, alfa)
    if not r:
        return f"  {rot:<36} (insuficiente)", None
    m, lo, hi, n, med, mn, mx = r
    ic = f"IC{100 * (1 - alfa):.1f}"
    return (f"  {rot:<36} n={n:>4} media {m:+6.2f}% {ic} [{lo:+6.2f}, {hi:+6.2f}] "
            f"mediana {med:+6.2f}% pior {mn:+6.1f}% melhor {mx:+6.1f}%"), lo


def fmt_diff(rot, xs, ys, alfa=ALFA):
    r = boot_diff(xs, ys, alfa)
    if not r:
        return f"  {rot:<36} (insuficiente)", None
    d, lo, hi = r
    ic = f"IC{100 * (1 - alfa):.1f}"
    return f"  {rot:<36} diff   {d:+6.2f}% {ic} [{lo:+6.2f}, {hi:+6.2f}]", lo


def main():
    ibov = carregar_ibov()
    copom = carregar_copom_selic()
    selic_pts = mapa_selic(copom)
    datas = list(ibov.keys())
    closes = [ibov[d] for d in datas]
    venc, plac = vencimentos_e_placebos(datas)
    rv = avaliar(venc, datas, closes, selic_pts)
    rp = avaliar(plac, datas, closes, selic_pts)

    print(f"Estudo 124 — Vencimento do Indice Futuro WIN/IND (Ibovespa {INICIO} a {FIM})")
    print(f"Vencimentos bimestrais: {len(rv)} | outras quartas-feiras (placebo): {len(rp)}\n")

    passou = False
    for chave, nome in (("rev2", "Braco A: reversao V -> V+2"), ("pre3", "Braco B: comprado V-3 -> V")):
        xs_v = [r[chave] for r in rv]
        xs_p = [r[chave] for r in rp]
        l1, lo1 = fmt(f"DECIDE {nome}", xs_v)
        l2, _ = fmt(f"PLACEBO {nome}", xs_p)
        l3, lo_d = fmt_diff(f"DECIDE venc - placebo ({chave})", xs_v, xs_p)
        print(l1)
        print(l2)
        print(l3)
        print()
        if lo1 is not None and lo1 > 0 and lo_d is not None and lo_d > 0:
            passou = True

    print("  descritivos (sem poder de decisao, IC95):")
    for chave, rot in (
        ("rev1", "reversao V -> V+1"), ("rev3", "reversao V -> V+3"),
        ("rev2_spot", "reversao V -> V+2 (sem CDI)"),
        ("pre1", "comprado V-1 -> V"), ("pre5", "comprado V-5 -> V"),
        ("pre3_spot", "comprado V-3 -> V (sem CDI)"),
        ("pos2_long", "comprado V -> V+2"),
    ):
        print(fmt(f"venc {rot}", [r[chave] for r in rv], alfa=0.05)[0])
        print(fmt_diff(f"diff {rot}", [r[chave] for r in rv], [r[chave] for r in rp], alfa=0.05)[0])

    print("\n  estabilidade temporal (IC95):")
    for chave in ("rev2", "pre3"):
        for rot, fn in (
            ("2000-2012", lambda r: r["ano"] <= 2012),
            ("2013-2026", lambda r: r["ano"] >= 2013),
            ("2020-2026", lambda r: r["ano"] >= 2020),
        ):
            sub_v = [r[chave] for r in rv if fn(r)]
            sub_p = [r[chave] for r in rp if fn(r)]
            print(fmt(f"{chave} {rot}", sub_v, alfa=0.05)[0])
            print(fmt_diff(f"{chave} diff {rot}", sub_v, sub_p, alfa=0.05)[0])

    dec = "SEM AMOSTRA" if len(rv) < 60 else ("PASSA" if passou else "NAO PASSA")
    print(f"\nDECISAO: {dec}")


if __name__ == "__main__":
    main()
