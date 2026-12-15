"""
Estudo 142 (ouro contra a posicao extrema dos fundos na CFTC). PRE-REGISTRADO
em 15/12/2026, antes de calcular qualquer retorno. Tentativa unica.
Instrumento alvo: XAUUSDT.

HIPOTESE
--------
Quando os fundos (Managed Money) estao com posicao liquida comprada extrema,
falta comprador novo e o ouro tende a cair; no extremo vendido, a subir.

DADOS
-----
CFTC Disaggregated Futures Only (cftc.gov/files/dea/history), ouro COMEX
(codigo 088691), 2006-2026. GLD diario (Yahoo) e ^IRX.

REGRA (DECIDE)
--------------
- S = (MM long - MM short) / open interest, na data do relatorio (terca).
- Percentil de S nas 156 semanas anteriores (3 anos; sem a semana atual).
- Percentil >= 90%: VENDIDO. Percentil <= 10%: COMPRADO.
- Entrada no fechamento do GLD do primeiro pregao depois da sexta de
  divulgacao (terca + 3 dias). Saida 20 pregoes depois. Sem sobreposicao:
  sinais durante um trade aberto sao ignorados.
- Custo 0.10% ida e volta; liq = lado * (ret_GLD - tbill) - 0.10%.
- Excesso: liq - lado * media do (ret - tbill) de TODAS as janelas de 20
  pregoes 2009-2026 (tira a deriva do ouro).
- Bootstrap agrupado por MES de entrada, 5.000, semente 42, IC 95%.
- PASSA se `liq` E `excesso` tiverem IC 95% > 0 (minimo 30 trades).

DESCRITIVOS
-----------
Lado vendido x comprado; metades 2009-2017 x 2018-2026; correlacao de posto
entre S (percentil) e o retorno das 4 semanas seguintes, em todas as semanas.
"""
import csv, io, json, os, random, sys, urllib.request, zipfile
from collections import defaultdict
from datetime import date, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_virada_mes_eua as V

CUSTO, N_BOOT, SEED, JAN, HOLD = 0.10, 5000, 42, 156, 20
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_vision", "cftc")
ARQS = ["fut_disagg_txt_hist_2006_2016.zip"] + [f"fut_disagg_txt_{a}.zip" for a in range(2017, 2027)]


def cot():
    os.makedirs(DIR, exist_ok=True)
    fp = os.path.join(DIR, "ouro.json")
    if os.path.exists(fp):
        return json.load(open(fp))
    out = {}
    for a in ARQS:
        req = urllib.request.Request("https://www.cftc.gov/files/dea/history/" + a, headers={"User-Agent": "Mozilla/5.0"})
        z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(req, timeout=120).read()))
        txt = z.read(z.namelist()[0]).decode("latin-1")
        for r in csv.DictReader(io.StringIO(txt)):
            if r["CFTC_Contract_Market_Code"].strip() == "088691":
                d = r["Report_Date_as_YYYY-MM-DD"][:10]
                oi = float(r["Open_Interest_All"])
                out[d] = (float(r["M_Money_Positions_Long_All"]) - float(r["M_Money_Positions_Short_All"])) / oi
    out = dict(sorted(out.items()))
    json.dump(out, open(fp, "w"))
    return out


def boot(regs, ch):
    pm = defaultdict(list)
    for r in regs:
        pm[r["mes"]].append(r[ch])
    bl = list(pm.values())
    rng = random.Random(SEED)
    ms = []
    for _ in range(N_BOOT):
        am = [x for b in (rng.choice(bl) for _ in bl) for x in b]
        ms.append(sum(am) / len(am))
    ms.sort()
    xs = [r[ch] for r in regs]
    return sum(xs) / len(xs), ms[int(0.025 * N_BOOT)], ms[int(0.975 * N_BOOT) - 1], len(xs)


def lin(rot, regs, ch="liq"):
    if len(regs) < 3:
        return f"  {rot:<32} (insuficiente: n={len(regs)})"
    m, lo, hi, n = boot(regs, ch)
    return f"  {rot:<32} n={n:>3} media {m:+6.2f}% IC95 [{lo:+6.2f}, {hi:+6.2f}] positivos {sum(r[ch] > 0 for r in regs)}/{n}"


def main():
    c = cot()
    irx = sorted(V.carregar_yahoo("^IRX", usar_adj=False).items())
    g = V.carregar_yahoo("GLD", usar_adj=True)
    ds = list(g)
    cl = [g[d] for d in ds]
    print(f"=== ESTUDO 142: contra a posicao extrema dos fundos (COT ouro) ===\n  relatorios: {len(c)} ({min(c)} a {max(c)})")

    def r_ex(i0, i1):
        return 100 * (cl[i1] / cl[i0] - 1) - sum(V.taxa_tbill_dia(ds[j], irx) for j in range(i0, i1))

    i_ini = next(i for i, d in enumerate(ds) if d >= "2009-01-01")
    deriva = [r_ex(i, i + HOLD) for i in range(i_ini, len(ds) - HOLD)]
    deriva = sum(deriva) / len(deriva)
    datas = list(c)
    vals = list(c.values())
    sinais, todas = [], []
    for k in range(JAN, len(datas)):
        hist = vals[k - JAN:k]
        pct = sum(v < vals[k] for v in hist) / len(hist)
        lib = (date.fromisoformat(datas[k]) + timedelta(days=3)).isoformat()
        ie = next((i for i, d in enumerate(ds) if d > lib), None)
        if ie is None or ie + HOLD >= len(ds):
            continue
        todas.append((pct, r_ex(ie, ie + HOLD)))
        lado = -1 if pct >= 0.9 else (1 if pct <= 0.1 else 0)
        if lado:
            sinais.append((ie, lado, ds[ie]))
    trades, livre = [], -1
    for ie, lado, d in sinais:
        if ie < livre:
            continue
        r = r_ex(ie, ie + HOLD)
        liq = lado * r - CUSTO
        trades.append({"mes": d[:7], "ano": int(d[:4]), "lado": lado, "liq": liq, "exc": liq - lado * deriva, "d": d})
        livre = ie + HOLD
    print(f"  deriva de 20 pregoes (ouro - tbill): {deriva:+.2f}%")
    print(lin("liquido (DECIDE)", trades))
    print(lin("excesso (DECIDE)", trades, "exc"))
    if len(trades) < 30:
        print("  RESULTADO 142: SEM AMOSTRA")
    else:
        _, lo, _, _ = boot(trades, "liq")
        _, lo2, _, _ = boot(trades, "exc")
        print(f"  RESULTADO 142: {'PASSA' if lo > 0 and lo2 > 0 else 'NAO PASSA'}")
    print(lin("descr. vendido (extremo comprado)", [t for t in trades if t["lado"] < 0]))
    print(lin("descr. comprado (extremo vendido)", [t for t in trades if t["lado"] > 0]))
    print(lin("descr. 2009-2017", [t for t in trades if t["ano"] <= 2017]))
    print(lin("descr. 2018-2026", [t for t in trades if t["ano"] >= 2018]))
    # posto
    n = len(todas)
    rk = lambda xs: {i: r for r, i in enumerate(sorted(range(len(xs)), key=lambda j: xs[j]))}
    a, b = rk([t[0] for t in todas]), rk([t[1] for t in todas])
    rho = 1 - 6 * sum((a[i] - b[i]) ** 2 for i in range(n)) / (n * (n * n - 1))
    print(f"  descr. correlacao de posto percentil x retorno 4 sem (todas, n={n}, sobrepostas): {rho:+.3f}")
    for t in trades:
        print(f"    {t['d']} {'V' if t['lado'] < 0 else 'C'} liq {t['liq']:+6.2f}%")


if __name__ == "__main__":
    main()
