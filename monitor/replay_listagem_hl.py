"""
Estudo 116 (listagem na Hyperliquid de token que ja tem perp na Binance, vender).
PRE-REGISTRADO em 08/12/2026, antes de olhar qualquer preco. Tentativa unica.

Hipotese: a Hyperliquid lista tokens no auge da atencao, e a listagem abre um
lugar novo, anonimo e sem KYC para vender a descoberto com alavancagem. Se a
listagem marca o pico de atencao (como nos estudos 30/91), o perpetuo da
Binance cai na semana seguinte.

EVENTOS
- Todas as moedas da HL, inclusive deslistadas (meta.universe); data da
  listagem = dia UTC da 1a vela diaria (candleSnapshot 1d), em
  cache_anuncios/hl_listagens.json. Ticker "kX" da HL = "1000X" na Binance.
- Precisa de perp TICKERUSDT/1000TICKERUSDT na Binance com vela ha >= 30 dias
  antes da listagem na HL (fora: listagens simultaneas, efeito de listagem nova).
- Fora as moedas presentes na HL desde o lancamento (listagem antes de 2023-07-01).

OPERACAO (perp da Binance, VENDIDO, sem stop)
- Entrada: abertura de D+1 00:00 UTC (D = dia da 1a vela na HL). Saida: +7 dias.
- `liq` (decide) = -bruto - 0.18% + funding recebido pelo vendido (real).
- `excesso` (decide) = (-bruto) - (vender a cesta de 20 majors no intervalo).
- Bootstrap POR SEMANA de entrada (listagens em lote), IC95, 5000.
  PASSA se `liq` E `excesso` com IC95 > 0. Menos de 30 semanas: SEM AMOSTRA.
- DESCRITIVOS: saida em 1d e 3d; placebo 30 dias antes; por ano; mediana e pior.
"""

import json
import os
import random
from datetime import datetime, timezone

import replay_deslistagem as D
from replay_airdrop_listagem import linha

H, DIA = 3_600_000, 86_400_000
CUSTO = 0.18
INICIO = 1688169600000   # 2023-07-01


def lado(serie, sym, a0, b0, cache):
    a, b = D.abertura(serie, a0), D.abertura(serie, b0)
    if not a or not b:
        return None, None
    bruto = 100 * (b / a - 1)
    c = D.cesta(a0, b0, cache)
    return -bruto - CUSTO + 100 * D.funding(sym, a0, b0), (None if c is None else -bruto - c)


def main():
    pri = json.load(open(os.path.join(D.DIR_ANUNCIOS, "hl_listagens.json")))
    cache, ts, sem_perp, novo = {}, [], 0, 0
    for moeda, t0 in sorted(pri.items(), key=lambda x: x[1] or 0):
        if not t0 or t0 < INICIO:
            continue
        tk = moeda[1:] if moeda.startswith("k") and moeda[1:].isupper() else moeda  # kPEPE -> PEPE/1000PEPE
        dia = t0 - t0 % DIA
        ti = dia + DIA
        sym, _ = D.simbolo_perp(tk, ti)
        if not sym:
            sem_perp += 1
            continue
        serie = D.klines("futures/um", sym, ti - 62 * DIA, ti + 9 * DIA)
        if not serie or min(serie) > ti - 30 * DIA:
            novo += 1
            continue
        r = {"moeda": moeda, "sym": sym, "ent": ti}
        for nome, a0, b0 in (("p", ti, ti + 7 * DIA), ("d1", ti, ti + DIA), ("d3", ti, ti + 3 * DIA),
                             ("pl", ti - 30 * DIA, ti - 23 * DIA)):
            r[nome], r[nome + "_exc"] = lado(serie, sym, a0, b0, cache)
        if r["p"] is not None:
            ts.append(r)
    print(f"Listagens HL desde 07/2023: sem perp Binance {sem_perp}, perp novo {novo}, trades {len(ts)}")
    dec = []
    for k, rot in (("p", "DECIDE liq (vendido 7d)"), ("p_exc", "DECIDE excesso vs cesta")):
        g = {}
        for t in ts:
            if t[k] is not None:
                g.setdefault(t["ent"] // (7 * DIA), []).append(t[k])
        grupos = list(g.values())
        rng, ms = random.Random(42), []
        for _ in range(5000):
            am = [x for _ in grupos for x in rng.choice(grupos)]
            ms.append(sum(am) / len(am))
        ms.sort()
        xs = [x for gr in grupos for x in gr]
        print(f"  {rot:<26} semanas={len(grupos)} trades={len(xs)} media {sum(xs)/len(xs):+.2f}% "
              f"IC95 [{ms[125]:+.2f}, {ms[4874]:+.2f}]")
        dec.append((ms[125], len(grupos)))
    print("\n  descritivos (por trade):")
    print(linha("liq 7d", [t["p"] for t in ts])[0])
    for k, rot in (("d1", "1d"), ("d3", "3d"), ("pl", "placebo -30d")):
        print(linha(f"liq {rot}", [t[k] for t in ts])[0])
        print(linha(f"exc {rot}", [t[k + '_exc'] for t in ts])[0])
    anos = {}
    for t in ts:
        anos.setdefault(datetime.fromtimestamp(t["ent"] / 1000, timezone.utc).year, []).append(t["p"])
    print("  por ano: " + "  ".join(f"{a}: {sum(v)/len(v):+.1f}% (n={len(v)})" for a, v in sorted(anos.items())))
    print("\nDECISAO: " + ("SEM AMOSTRA" if dec[0][1] < 30 else
                           ("PASSA" if dec[0][0] > 0 and dec[1][0] > 0 else "NAO PASSA")))
    json.dump(ts, open(os.path.join(D.DIR_ANUNCIOS, "estudo116_trades.json"), "w"))


if __name__ == "__main__":
    main()
