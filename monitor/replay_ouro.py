"""
Estudos 138 e 139 (ouro). PRE-REGISTRADOS em 15/12/2026, antes de calcular
qualquer retorno. Tentativa unica para cada um. Instrumento alvo: perpetuo
XAUUSDT da Binance (o historico usa substitutos, abaixo).

ESTUDO 138 -- ASIA x NOVA YORK (PAXGUSDT spot, candles de 1h, 2020-01 a 2026-11)
-------------------------------------------------------------------------------
Hipotese: a demanda fisica asiatica compra ouro de madrugada (UTC) e o pregao
de Nova York vende (efeito descrito na literatura como "gold rises overnight,
falls in NY hours"). Horarios fixos em UTC, sem ajuste de horario de verao.
- Braco A (Asia, COMPRADO): compra na abertura do candle das 00:00 UTC e vende
  na abertura do candle das 07:00 UTC (7h), de segunda a sexta.
- Braco B (Nova York, VENDIDO): vende na abertura das 14:00 UTC e recompra na
  abertura das 20:00 UTC (6h), de segunda a sexta.
- Custo: 0.10% ida e volta (taxa taker do XAUUSDT nas duas pontas, ~0.05%
  cada). Funding ignorado (janelas de horas; funding do XAUUSDT e pequeno).
- Excesso sobre o dia: liq - lado * (h/24) * retorno das 24h daquele dia
  (00:00 -> 00:00 do dia seguinte), h = duracao do braco. Tira a tendencia.
- Dia so entra se todos os candles da janela existirem e tiverem volume > 0.
- Bootstrap agrupado por MES, 5.000 reamostragens, semente 42, Bonferroni
  IC 97.5% (2 bracos).
- PASSA se em algum braco `liq` E `excesso` tiverem IC 97.5% > 0 (minimo de
  500 dias).
- Descritivos (sem poder de decisao): bruto sem custo; metades 2020-2022 x
  2023-2026; por ano; correlacao diaria PAXG x GLD (sanidade do substituto).

ESTUDO 139 -- ROLAGEM DO OURO NA COMEX (GLD diario, Yahoo, 2005-01 a 2026-11)
----------------------------------------------------------------------------
Hipotese: o GSCI rola o ouro (GC) do 5o ao 9o pregao dos meses anteriores aos
vencimentos ativos (jan, mar, mai, jul, set, nov). A venda mecanica do
contrato frontal pressionaria o preco nessa janela e aliviaria depois.
Mesmo desenho do estudo 137, com placebo melhor: os mesmos pregoes nos meses
SEM rolagem (fev, abr, jun, ago, out, dez).
- Braco A (durante a rolagem, VENDIDO): vende no fechamento do 4o pregao e
  recompra no fechamento do 9o pregao, nos meses de rolagem.
- Braco B (pos-rolagem, COMPRADO): compra no fechamento do 9o pregao e vende
  no fechamento do 14o pregao, nos meses de rolagem.
- Custo 0.10% ida e volta. Carry do perpetuo aproximado pelo T-Bill (^IRX):
  liq = lado * (ret_GLD - tbill) - 0.10%.
- Placebo: a mesma janela, mesmo lado, nos meses sem rolagem.
- Bootstrap agrupado por MES, 5.000, semente 42, Bonferroni IC 97.5%.
- PASSA se em algum braco `liq` E `rolagem - placebo` tiverem IC 97.5% > 0
  (minimo de 60 meses).
- Descritivos: GC=F (futuro continuo); metades 2005-2015 x 2016-2026.
"""

import os
import random
import sys
from collections import defaultdict
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_deslistagem as D
import replay_virada_mes_eua as V

CUSTO = 0.10
N_BOOT, SEED, ALFA = 5000, 42, 0.025
H = 3600


def boot(regs, chave):
    por_m = defaultdict(list)
    for r in regs:
        por_m[r["mes"]].append(r[chave])
    blocos = list(por_m.values())
    rng = random.Random(SEED)
    ms = []
    for _ in range(N_BOOT):
        am = [x for b in (rng.choice(blocos) for _ in blocos) for x in b]
        ms.append(sum(am) / len(am))
    ms.sort()
    xs = [r[chave] for r in regs]
    return sum(xs) / len(xs), ms[int(ALFA / 2 * N_BOOT)], ms[int((1 - ALFA / 2) * N_BOOT) - 1], len(xs), len(blocos)


def boot_diff(ev, pl):
    be = defaultdict(list)
    bp = defaultdict(list)
    for r in ev:
        be[r["mes"]].append(r["liq"])
    for r in pl:
        bp[r["mes"]].append(r["liq"])
    be, bp = list(be.values()), list(bp.values())
    rng = random.Random(SEED)
    ds = []
    for _ in range(N_BOOT):
        a = [x for b in (rng.choice(be) for _ in be) for x in b]
        p = [x for b in (rng.choice(bp) for _ in bp) for x in b]
        ds.append(sum(a) / len(a) - sum(p) / len(p))
    ds.sort()
    obs = sum(r["liq"] for r in ev) / len(ev) - sum(r["liq"] for r in pl) / len(pl)
    return obs, ds[int(ALFA / 2 * N_BOOT)], ds[int((1 - ALFA / 2) * N_BOOT) - 1]


def lin(rot, m, lo, hi, n, nm):
    return f"  {rot:<34} n={n:>5} ({nm:>3} m) media {m:+7.3f}% IC97.5 [{lo:+7.3f}, {hi:+7.3f}]"


# ---------------- 138 ----------------
def estudo_138():
    print("=== ESTUDO 138: Asia comprado (00->07 UTC) / NY vendido (14->20 UTC), PAXGUSDT 1h ===")
    t0 = int(datetime(2020, 1, 1, tzinfo=timezone.utc).timestamp())
    t1 = int(datetime(2026, 12, 1, tzinfo=timezone.utc).timestamp())
    k = {ts // 1000: v for ts, v in D.klines("spot", "PAXGUSDT", t0 * 1000, t1 * 1000).items()}
    print(f"  candles: {len(k)}")
    bracos = {"A": (0, 7, 1), "B": (14, 20, -1)}
    regs = {"A": [], "B": []}
    dia = t0
    while dia + 24 * H <= t1:
        d = datetime.fromtimestamp(dia, timezone.utc)
        if d.weekday() < 5 and dia in k and dia + 24 * H in k:
            r_dia = 100 * (k[dia + 24 * H][0] / k[dia][0] - 1)
            for b, (h0, h1, lado) in bracos.items():
                hs = [dia + h * H for h in range(h0, h1 + 1)]
                if all(x in k and k[x][4] > 0 for x in hs):
                    bruto = lado * 100 * (k[hs[-1]][0] / k[hs[0]][0] - 1)
                    liq = bruto - CUSTO
                    exc = liq - lado * (h1 - h0) / 24 * r_dia
                    regs[b].append({"mes": d.strftime("%Y-%m"), "ano": d.year,
                                    "bruto": bruto, "liq": liq, "exc": exc})
        dia += 24 * H
    passa = False
    for b in "AB":
        rs = regs[b]
        if len(rs) < 500:
            print(f"  braco {b}: n={len(rs)} < 500 -> SEM AMOSTRA")
            continue
        m, lo, hi, n, nm = boot(rs, "liq")
        print(lin(f"{b} liquido (DECIDE)", m, lo, hi, n, nm))
        m2, lo2, hi2, _, _ = boot(rs, "exc")
        print(lin(f"{b} excesso sobre o dia (DECIDE)", m2, lo2, hi2, n, nm))
        mb, lob, hib, _, _ = boot(rs, "bruto")
        print(lin(f"{b} bruto (descr.)", mb, lob, hib, n, nm))
        for nome, f in (("2020-2022", lambda r: r["ano"] <= 2022), ("2023-2026", lambda r: r["ano"] >= 2023)):
            sub = [r for r in rs if f(r)]
            print(lin(f"{b} bruto {nome}", *boot(sub, "bruto")))
        for ano in sorted({r["ano"] for r in rs}):
            sub = [r for r in rs if r["ano"] == ano]
            print(f"    {ano}: bruto {sum(r['bruto'] for r in sub)/len(sub):+.3f}% n={len(sub)}")
        if lo > 0 and lo2 > 0:
            passa = True
    print(f"  RESULTADO 138: {'PASSA' if passa else 'NAO PASSA'}")
    # sanidade do substituto
    gld = V.carregar_yahoo("GLD", usar_adj=True)
    pax = {}
    for ts, v in k.items():
        d = datetime.fromtimestamp(ts, timezone.utc)
        if d.hour == 20:
            pax[d.strftime("%Y-%m-%d")] = v[0]
    ds = sorted(set(pax) & set(gld))
    a = [pax[ds[i]] / pax[ds[i - 1]] - 1 for i in range(1, len(ds))]
    g = [gld[ds[i]] / gld[ds[i - 1]] - 1 for i in range(1, len(ds))]
    ma, mg = sum(a) / len(a), sum(g) / len(g)
    cov = sum((x - ma) * (y - mg) for x, y in zip(a, g))
    cor = cov / (sum((x - ma) ** 2 for x in a) * sum((y - mg) ** 2 for y in g)) ** 0.5
    print(f"  sanidade: correlacao diaria PAXG(20h UTC) x GLD(fechamento) = {cor:.3f} (n={len(a)})")


# ---------------- 139 ----------------
def avaliar_139(serie, irx):
    datas = list(serie)
    cl = [serie[d] for d in datas]
    por_mes = defaultdict(list)
    for i, d in enumerate(datas):
        por_mes[d[:7]].append(i)
    out = {"A": [], "B": [], "plA": [], "plB": []}
    for mes, ix in sorted(por_mes.items()):
        if len(ix) < 18 or mes < "2005-01" or mes > "2026-11":
            continue
        rolagem = int(mes[5:]) % 2 == 1

        def calc(i0, i1, lado):
            ret = 100 * (cl[i1] / cl[i0] - 1)
            tb = sum(V.taxa_tbill_dia(datas[j], irx) for j in range(i0, i1))
            return {"mes": mes, "ano": int(mes[:4]), "liq": lado * (ret - tb) - CUSTO}
        a, b = calc(ix[3], ix[8], -1), calc(ix[8], ix[13], 1)
        out["A" if rolagem else "plA"].append(a)
        out["B" if rolagem else "plB"].append(b)
    return out


def estudo_139():
    print("\n=== ESTUDO 139: rolagem do ouro na COMEX (GLD diario) ===")
    irx_d = V.carregar_yahoo("^IRX", usar_adj=False)
    irx = sorted(irx_d.items())
    gld = V.carregar_yahoo("GLD", usar_adj=True)
    o = avaliar_139(gld, irx)
    passa = False
    for b, rot in (("A", "durante (vendido)"), ("B", "pos (comprado)")):
        ev, pl = o[b], o["pl" + b]
        if len({r['mes'] for r in ev}) < 60:
            print(f"  braco {b}: menos de 60 meses -> SEM AMOSTRA")
            continue
        m, lo, hi, n, nm = boot(ev, "liq")
        print(lin(f"{b} {rot} liquido (DECIDE)", m, lo, hi, n, nm))
        print(lin(f"{b} placebo meses sem rolagem", *boot(pl, "liq")))
        d, dlo, dhi = boot_diff(ev, pl)
        print(f"  {b + ' rolagem - placebo (DECIDE)':<34} diff  {d:+7.3f}% IC97.5 [{dlo:+7.3f}, {dhi:+7.3f}]")
        for nome, f in (("2005-2015", lambda r: r["ano"] <= 2015), ("2016-2026", lambda r: r["ano"] >= 2016)):
            print(lin(f"{b} {nome}", *boot([r for r in ev if f(r)], "liq")))
        if lo > 0 and dlo > 0:
            passa = True
    print(f"  RESULTADO 139: {'PASSA' if passa else 'NAO PASSA'}")
    gc = V.carregar_yahoo("GC=F", usar_adj=False)
    og = avaliar_139(gc, irx)
    for b in "AB":
        print(lin(f"descr. GC=F {b}", *boot(og[b], "liq")) + "  | placebo " +
              "%+.3f%%" % (sum(r["liq"] for r in og["pl" + b]) / len(og["pl" + b])))


if __name__ == "__main__":
    estudo_138()
    estudo_139()
