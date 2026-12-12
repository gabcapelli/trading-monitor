"""
Estudo 125 (B3, comprar na data ex de dividendo/JCP). PRE-REGISTRADO em 12/12/2026,
antes de olhar qualquer preco (so os marcadores foram contados). Tentativa unica.

HIPOTESE
Na data ex o preco cai pelo provento; a venda de quem so queria o provento e o
ajuste exagerado abrem espaco para a acao recuperar nos dias seguintes. A data ex
e anunciada antes, entao comprar na abertura dela nao usa informacao futura.

DADO
COTAHIST 2000-2026 como nos estudos 123/124 (replay_b3_frequente.py).

EVENTO
- Primeiro pregao em que o papel negocia com marcador ex so de provento: um
  campo do ESPECI que comeca com E e cujas demais letras sao apenas D
  (dividendo), J (juros sobre capital) ou R (rendimento), com D ou J ou R
  (ED, EJ, EDJ, ER...). Marcadores com bonificacao, subscricao ou grupamento
  ficam de fora.
- O papel precisa estar no universo da vespera: 100 maiores volumes medianos de
  60 pregoes (um por empresa). Sem posicao aberta no mesmo papel.

OPERACAO
- Compra na abertura da data ex, vende na abertura 10 pregoes depois. Sem stop.
  Quem compra na data ex NAO recebe o provento: o retorno e so de preco.
- liq = retorno - CDI do periodo - 0.20%.
- excesso = retorno - media do universo de abertura a abertura, mesmas datas.

CRITERIO
PASSA se liq E excesso tiverem IC95 > 0 (bootstrap por mes de entrada) E o
excesso medio de 2015-2026 for > 0.

DESCRITIVOS (nao decidem e nao viram regra): abertura->fechamento do dia ex;
so dividendo (D) x so juros (J).

Uso (de dentro de monitor/):
    python replay_b3_data_ex.py
"""

import gzip
from collections import defaultdict

import replay_b3_diario as B
import replay_b3_frequente as F

N_UNI, DIAS, CUSTO = 100, 10, 0.20


def marcador(esp):
    for p in esp.split()[1:]:
        if p.startswith("E") and len(p) > 1 and set(p[1:]) <= set("DJR"):
            return p
    return ""


def datas_ex():
    """[(data, ticker, marcador)] no primeiro pregao de cada marcacao."""
    linhas = []
    with gzip.open(F.ACOES, "rt", encoding="utf-8") as f:
        for l in f:
            tk, d, _, _, _, esp = l.rstrip("\n").split(",")
            linhas.append((tk, d, marcador(esp)))
    linhas.sort()
    out, ant = [], (None, "")
    for tk, d, m in linhas:
        if m and (tk, m) != ant:
            out.append((d, tk, m))
        ant = (tk, m)
    return sorted(out)


def main():
    _, cdi = B.carregar()
    ac, _ = F.carregar_acoes()
    cal = sorted({d for a in ac.values() for d in a["d"]})
    ic = {d: k for k, d in enumerate(cal)}
    F.N_UNI = N_UNI
    uni = F.universos(ac, cal)
    ev, livre = [], defaultdict(int)
    for d, tk, m in datas_ex():
        k = ic.get(d)
        if k is None or k == 0 or k + DIAS >= len(cal) or tk not in uni.get(cal[k - 1], ()):
            continue
        if k < livre[tk] or d not in ac[tk]["i"]:
            continue
        a, i = ac[tk], ac[tk]["i"][d]
        fim = cal[k + DIAS]
        bruto = 100 * (F.preco(a, fim) / a["o"][i] - 1)
        ev.append({"d": d, "m": m, "bruto": bruto, "dia": 100 * (a["c"][i] / a["o"][i] - 1),
                   "liq": bruto - F.compoe_cdi(cdi, cal[k:k + DIAS]) - CUSTO,
                   "exc": bruto - F.ret_universo(ac, uni[cal[k - 1]], d, fim)})
        livre[tk] = k + DIAS
    print("=== ESTUDO 125: COMPRAR NA DATA EX (10 pregoes) ===")
    F.linha("LIQUIDO (decide)", ev, "liq")
    F.linha("EXCESSO (decide)", ev, "exc")
    F.linha("bruto", ev, "bruto")
    F.linha("dia ex, abertura->fechamento", ev, "dia")
    for rot, f in (("ate 2014", lambda e: e["d"] < "2015"), ("2015-2026", lambda e: e["d"] >= "2015")):
        F.linha(f"liquido {rot}", [e for e in ev if f(e)], "liq")
        F.linha(f"excesso {rot}", [e for e in ev if f(e)], "exc")
    F.linha("excesso so dividendo (ED)", [e for e in ev if e["m"] == "ED"], "exc")
    F.linha("excesso so juros (EJ)", [e for e in ev if e["m"] == "EJ"], "exc")
    F.decide("125", ev, "2015")


if __name__ == "__main__":
    main()
