"""
Estudo 109 (devolucao depois da listagem na Upbit). PRE-REGISTRADO em
06/12/2026, antes de olhar qualquer preco alem do que o estudo 41 mediu
(a alta de +16% acontece no 1o minuto). Tentativa unica.

Hipotese: a listagem em KRW na Upbit dispara o token no mundo todo por
compra de noticia do varejo coreano, nao por mudanca de valor. Passado o
calor, o preco devolve a alta. Familia do estudo 30 (vender listagem nova),
mas com token que ja negociava e evento independente.

EVENTOS
- Os mesmos do estudo 41 (eventos() de replay_upbit_listagem.py), so o braco
  KRW, com o feed da Upbit atualizado em 06/12/2026.
- Mesmos filtros: perpetuo da Binance com volume na hora do anuncio e 30 dias
  antes; fora se houver anuncio de listagem da Binance colado.

OPERACAO (perpetuo, VENDIDO, sem stop)
- Entrada: abertura da hora floor(anuncio) + 24h. Saida: entrada + 7 dias.
- `liq` (decide) = -retorno - 0.18% + funding recebido (real).
- `excesso` (decide) = -retorno - (vender a cesta de 20 majors no mesmo intervalo).
- Bootstrap por evento, IC95. PASSA se `liq` E `excesso` com IC95 > 0.
  Menos de 30 eventos: SEM AMOSTRA.
- DESCRITIVOS: entrada +2h; saida 3d e 14d; placebo 30 dias antes; so 2025-26;
  alta do anuncio ate a entrada.
"""

import json
import os

import replay_deslistagem as D
import replay_upbit_alerta as UA
import replay_upbit_listagem as UL
from replay_airdrop_listagem import linha

H, DIA = 3_600_000, 86_400_000
CUSTO = 0.18


def trade(e, cache):
    sym, _ = D.simbolo_perp(e["token"], e["ts"])
    if not sym:
        return None
    serie = D.klines("futures/um", sym, e["ts"] - 32 * DIA, e["ts"] + 17 * DIA)
    hh = e["ts"] // H * H
    if serie.get(hh, [0] * 5)[4] == 0 or serie.get(hh - 30 * DIA, [0] * 5)[4] == 0:
        return None
    r = {**e, "sym": sym}
    a0 = D.abertura(serie, hh)
    a24 = D.abertura(serie, hh + 24 * H)
    r["alta"] = None if not a0 or not a24 else 100 * (a24 / a0 - 1)
    for nome, ti, dias in (("p", hh + 24 * H, 7), ("e2", hh + 2 * H, 7), ("d3", hh + 24 * H, 3),
                           ("d14", hh + 24 * H, 14), ("pl", hh + 24 * H - 30 * DIA, 7)):
        tf = ti + dias * DIA
        a, b = D.abertura(serie, ti), D.abertura(serie, tf)
        if not a or not b:
            r[nome] = r[nome + "_exc"] = None
            continue
        bruto = -100 * (b / a - 1)
        c = D.cesta(ti, tf, cache)
        r[nome] = bruto - CUSTO + 100 * D.funding(sym, ti, tf)
        r[nome + "_exc"] = None if c is None else bruto - c
    return r


def main():
    UA.baixar()
    evs, _ = UL.eventos()
    evs = [e for e in evs if e["krw"]]
    print(f"Listagens KRW: {len(evs)}")
    cache, ts = {}, []
    for e in evs:
        t = trade(e, cache)
        if t and t["p"] is not None:
            ts.append(t)
    print(f"Com perpetuo e janela completa: {len(ts)}\n")
    l1, lo1 = linha("DECIDE liq (vendido 7d)", [t["p"] for t in ts])
    l2, lo2 = linha("DECIDE excesso vs cesta", [t["p_exc"] for t in ts])
    print(l1); print(l2)
    print("\n  descritivos:")
    print(linha("alta anuncio -> +24h (comprado)", [t["alta"] for t in ts])[0])
    sub = [t for t in ts if t["ts"] >= 1735689600000]
    print(linha("liq so 2025-26", [t["p"] for t in sub])[0])
    print(linha("exc so 2025-26", [t["p_exc"] for t in sub])[0])
    for k, rot in (("e2", "entrada +2h"), ("d3", "saida 3d"), ("d14", "saida 14d"), ("pl", "placebo -30d")):
        print(linha(f"liq {rot}", [t[k] for t in ts])[0])
        print(linha(f"exc {rot}", [t[k + '_exc'] for t in ts])[0])
    if len(ts) < 30:
        print("\nDECISAO: SEM AMOSTRA")
    else:
        print(f"\nDECISAO: {'PASSA' if lo1 > 0 and lo2 > 0 else 'NAO PASSA'}")
    json.dump(ts, open(os.path.join(D.DIR_ANUNCIOS, "estudo109_trades.json"), "w"))


if __name__ == "__main__":
    main()
