"""
Estudo 143 (virada do mes no ouro). PRE-REGISTRADO em 15/12/2026, antes de
calcular qualquer retorno. Tentativa unica. Instrumento alvo: XAUUSDT.

Regra identica aos estudos 120 (Ibovespa) e 136 (SPY), so mudando ativo e custo:
- Compra GLD (adjclose, Yahoo, 2004-11 a 2026-11) no fechamento do penultimo
  pregao do mes e vende no fechamento do 3o pregao do mes seguinte.
- Custo 0.10% ida e volta; liq = bruto - tbill - 0.10% (carry do perpetuo
  pelo ^IRX).
- excesso = liq - media do liq de todas as janelas de 4 pregoes fora da virada.
- Bootstrap por evento, 5.000, semente 42, IC95.
- PASSA se liq E excesso tiverem IC95 > 0 E o excesso de 2015-2026 for positivo.
- Descritivos: recortes por periodo, sem os 10 melhores meses (funcoes do 136).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_virada_mes_eua as V

V.CUSTO = 0.10


def main():
    irx = sorted(V.carregar_yahoo("^IRX", usar_adj=False).items())
    g = V.carregar_yahoo("GLD", usar_adj=True)
    evs, fora = V.avaliar_ativo(g, irx)
    lo1, lo_d, exc15 = V.relatorio("ESTUDO 143: virada do mes no ouro (GLD)", evs, fora, decide=True)
    ok = lo1 is not None and lo1 > 0 and lo_d is not None and lo_d > 0 and (exc15 or 0) > 0
    print(f"RESULTADO 143: {'PASSA' if ok else 'NAO PASSA'}")


if __name__ == "__main__":
    main()
