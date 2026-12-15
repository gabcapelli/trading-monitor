"""
Estudo 140 (ouro nas festas de compra da India). PRE-REGISTRADO em 15/12/2026,
antes de calcular qualquer retorno. Tentativa unica. Instrumento alvo: XAUUSDT.

HIPOTESE
--------
Akshaya Tritiya (abr/mai) e Dhanteras (out/nov) sao os dias de maior compra de
ouro fisico na India, por tradicao, em data marcada no calendario lunar.
Joalheiros e importadores estocam antes. A demanda pressionaria o preco nos
pregoes anteriores a festa.

DADOS
-----
GLD diario (adjclose, Yahoo) e ^IRX, 2005-2026. Datas da festa (calendario de
Nova Delhi; outras cidades podem diferir em 1 dia), na lista FESTAS abaixo:
44 eventos.

REGRA (DECIDE)
--------------
- Comprado: compra no fechamento do 10o pregao antes da festa e vende no
  fechamento do ultimo pregao anterior a festa (estritamente antes da data).
- Custo 0.10% ida e volta; carry do perpetuo pelo T-Bill:
  liq = (ret_GLD - tbill) - 0.10%.
- Excesso: liq do evento - media do liq de TODAS as janelas de 9 pregoes
  (mesma duracao) do mesmo ano civil (placebo do ano, sem os eventos).
- Bootstrap por evento, 5.000, semente 42, IC 95%.
- PASSA se `liq` E `excesso` tiverem IC 95% > 0 (minimo 30 eventos).

DESCRITIVOS
-----------
Cada festa separada; metades 2005-2015 x 2016-2026; pos-festa vendido (fecha
do ultimo pregao antes -> 5o pregao depois).
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_virada_mes_eua as V

CUSTO, N_BOOT, SEED = 0.10, 5000, 42
AT = ["2005-05-11", "2006-04-30", "2007-04-20", "2008-05-08", "2009-04-27", "2010-05-16",
      "2011-05-06", "2012-04-24", "2013-05-13", "2014-05-02", "2015-04-21", "2016-05-09",
      "2017-04-28", "2018-04-18", "2019-05-07", "2020-04-26", "2021-05-14", "2022-05-03",
      "2023-04-22", "2024-05-10", "2025-04-30", "2026-04-19"]
DH = ["2005-10-31", "2006-10-19", "2007-11-07", "2008-10-26", "2009-10-15", "2010-11-03",
      "2011-10-24", "2012-11-11", "2013-11-01", "2014-10-21", "2015-11-09", "2016-10-28",
      "2017-10-17", "2018-11-05", "2019-10-25", "2020-11-13", "2021-11-02", "2022-10-23",
      "2023-11-10", "2024-10-29", "2025-10-18", "2026-11-06"]
FESTAS = [(d, "Akshaya Tritiya") for d in AT] + [(d, "Dhanteras") for d in DH]


def boot(xs):
    rng = random.Random(SEED)
    ms = sorted(sum(rng.choice(xs) for _ in xs) / len(xs) for _ in range(N_BOOT))
    return sum(xs) / len(xs), ms[int(0.025 * N_BOOT)], ms[int(0.975 * N_BOOT) - 1], len(xs)


def lin(rot, xs):
    if len(xs) < 3:
        return f"  {rot:<32} (insuficiente)"
    m, lo, hi, n = boot(xs)
    s = sorted(xs)
    return f"  {rot:<32} n={n:>3} media {m:+6.2f}% IC95 [{lo:+6.2f}, {hi:+6.2f}] mediana {s[len(s)//2]:+6.2f}% pior {s[0]:+6.2f}%"


def main():
    irx = sorted(V.carregar_yahoo("^IRX", usar_adj=False).items())
    g = V.carregar_yahoo("GLD", usar_adj=True)
    ds = list(g)
    cl = [g[d] for d in ds]

    def liq(i0, i1, lado=1):
        ret = 100 * (cl[i1] / cl[i0] - 1)
        tb = sum(V.taxa_tbill_dia(ds[j], irx) for j in range(i0, i1))
        return lado * (ret - tb) - CUSTO

    evs = []
    usados = set()
    for f, nome in FESTAS:
        i1 = max(i for i, d in enumerate(ds) if d < f)
        i0 = i1 - 9
        if i1 + 5 >= len(ds):
            continue
        evs.append({"f": f, "nome": nome, "ano": int(f[:4]), "liq": liq(i0, i1),
                    "pos": liq(i1, i1 + 5, -1)})
        usados.update(range(i0, i1 + 1))
    plac = {}
    for ano in {e["ano"] for e in evs}:
        ix = [i for i, d in enumerate(ds) if d[:4] == str(ano) and i >= 9]
        xs = [liq(i - 9, i) for i in ix if not (set(range(i - 9, i + 1)) & usados)]
        plac[ano] = sum(xs) / len(xs)
    for e in evs:
        e["exc"] = e["liq"] - plac[e["ano"]]

    print("=== ESTUDO 140: ouro comprado nos 10 pregoes antes de Akshaya Tritiya / Dhanteras (GLD) ===")
    L = [e["liq"] for e in evs]
    X = [e["exc"] for e in evs]
    print(lin("liquido (DECIDE)", L))
    print(lin("excesso sobre o ano (DECIDE)", X))
    m, lo, _, n = boot(L)
    m2, lo2, _, _ = boot(X)
    print(f"  RESULTADO 140: {'SEM AMOSTRA' if n < 30 else ('PASSA' if lo > 0 and lo2 > 0 else 'NAO PASSA')}")
    for nome in ("Akshaya Tritiya", "Dhanteras"):
        print(lin(f"descr. {nome}", [e["liq"] for e in evs if e["nome"] == nome]))
    print(lin("descr. 2005-2015", [e["liq"] for e in evs if e["ano"] <= 2015]))
    print(lin("descr. 2016-2026", [e["liq"] for e in evs if e["ano"] >= 2016]))
    print(lin("descr. pos-festa vendido 5 preg.", [e["pos"] for e in evs]))
    for e in evs:
        print(f"    {e['f']} {e['nome']:<16} liq {e['liq']:+6.2f}%  exc {e['exc']:+6.2f}%")


if __name__ == "__main__":
    main()
