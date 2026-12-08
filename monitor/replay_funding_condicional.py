"""
Estudo 115 -- funding extremo condicionado ao dia (Shek 2026, SSRN 7520320),
PRE-REGISTRADO em 08/12/2026, antes de calcular qualquer retorno desta regra.

HIPOTESE (Shek, "Conditional Arbitrage Capacity"): funding extremo se REVERTE
depois de dia a favor do lado lotado e continua depois de dia contra. O ramo
"continua" (funding alto + perda da minima -> vender) ja foi o estudo 27 e nao
passou. Aqui so o ramo novo: REVERSAO.

REGRA (diario UTC; mesmo funding, janela e pisos do estudo 27)
- VENDA: funding(t) >= p95 dos 180 dias anteriores E >= +0.06%/dia E
  fechamento(t) > fechamento(t-1) (dia de alta: comprados lotados ainda ganhando).
- COMPRA: funding(t) <= p5 E <= -0.03%/dia E fechamento(t) < fechamento(t-1).
- Entrada na abertura de t+1, saida em H = 3 dias, sem stop, uma posicao por par.

CRITERIO (identico ao 27): universo DE decide; PASSA se `abs` E `excesso`
com IC95 > 0 (bootstrap por semana); < 200 trades = SEM AMOSTRA.
Descritivos: H=1, H=7, por lado, so moedas fora de BTC/ETH/SOL (fora do artigo),
placebo com funding de 365 dias antes.

Ressalva registrada: dados D/E ja usados no 27 e no 103; a condicao e nova.
"""

import random
import sys
import time

import fmz_motor as M
import replay_funding_squeeze as F

VARIANTES = [
    ("PRIMARIA (reversao, H=3)", 3, 0),
    ("reversao, H=1", 1, 0),
    ("reversao, H=7", 7, 0),
    ("PLACEBO funding -365d, H=3", 3, 365),
]
FORA_ARTIGO = lambda s: not s.startswith(("BTCUSDT", "ETHUSDT", "SOLUSDT"))


def sinais(c, fdia, desloc_dias=0):
    out, desloc = [], desloc_dias * M.MS_DIA
    for t in range(1, len(c)):
        ts = c[t][0]
        f = fdia.get(ts - desloc)
        if f is None:
            continue
        hist = sorted(fdia[ts - desloc - k * M.MS_DIA] for k in range(1, F.JANELA + 1)
                      if ts - desloc - k * M.MS_DIA in fdia)
        if len(hist) < F.MIN_HIST:
            continue
        p_alto = hist[int(F.P_ALTO * (len(hist) - 1))]
        p_baixo = hist[int(F.P_BAIXO * (len(hist) - 1))]
        if f >= p_alto and f >= F.PISO_VENDA and c[t][4] > c[t - 1][4]:
            out.append((t, -1))
        elif f <= p_baixo and f <= F.PISO_COMPRA and c[t][4] < c[t - 1][4]:
            out.append((t, 1))
    return out


def rodar(nome):
    rng = random.Random(M.SEED)
    res = {v[0]: [] for v in VARIANTES}
    precos, n = M.Precos(), 0
    for sym in M.universo(nome):
        try:
            c = M.candles(sym)
        except Exception:
            continue
        fdia = F.funding_diario(sym)
        if len(c) < 400 or len(fdia) < F.MIN_HIST + 30:
            continue
        n += 1
        precos.add(sym, c)
        fund = M.Funding(sym)
        for rot, h, desl in VARIANTES:
            tr = M.medir(c, F.trades_de(c, sinais(c, fdia, desl), h), fund, rng, 1, sym=sym)
            for x in tr:
                x["sym"] = sym
            res[rot] += tr
    for tr in res.values():
        precos.excesso(tr, rng)
    print(f"  universo {nome}: {n} pares", flush=True)
    return res


def main():
    t0, decisao = time.time(), None
    for nome, decide in (("A", False), ("DE", True)):
        print("\n" + "=" * 90 + f"\nUNIVERSO {nome} ({'DECIDE' if decide else 'descritivo'})\n" + "=" * 90)
        res = rodar(nome)
        for rot, tr in res.items():
            F.relatorio(rot, tr)
        prim = res[VARIANTES[0][0]]
        fora = [x for x in prim if FORA_ARTIGO(x.get("sym", ""))]
        print(M.linha("PRIMARIA fora de BTC/ETH/SOL: abs", fora, "abs")[0])
        if decide:
            if len(prim) < F.MIN_DECIDIR:
                decisao = f"SEM AMOSTRA (n={len(prim)})"
            else:
                _, _, lo_a = M.linha("", prim, "abs")
                _, _, lo_e = M.linha("", prim, "excesso")
                decisao = "PASSA" if lo_a > 0 and lo_e > 0 else "NAO PASSA"
    print(f"\n  DECISAO (DE, primaria): {decisao}\n  [{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    main()
