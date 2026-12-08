"""
Estudo 113 (saida da Upbit, vender ate o fim real). PRE-REGISTRADO em
06/12/2026, antes de olhar qualquer preco alem do que o estudo 40 mediu
(vendido +60 min a +4h, -1.8%). Tentativa unica.

Hipotese (fonte coreana, tokennara 2026): do aviso de fim de suporte (거래지원
종료) ate o fim real passam semanas; a liquidez coreana seca e os detentores
vendem ou sacam ate a data. O 40 segurava so 4h.

EVENTOS
- Os do estudo 40 (replay_upbit_deslistagem.eventos(): mesmos filtros, 1o
  aviso por token, fora se houver anuncio da Binance colado).
- Fim = data "(M/D HH:MM)" do titulo, horario da Coreia (UTC+9); ano do aviso,
  ou o seguinte se o mes for anterior. Sem data no titulo: fora.
  Fim antes de aviso + 2 dias: fora.
- Precisa de perpetuo TICKERUSDT/1000TICKERUSDT da Binance com candle na
  entrada e na saida.

OPERACAO (perpetuo da Binance, VENDIDO, sem stop)
- Entrada: abertura de floor(aviso) + 1h. Saida: abertura de floor(fim).
- `liq` (decide) = -retorno - 0.18% + funding recebido (real).
- `excesso` (decide) = -retorno - (vender a cesta de 20 majors no intervalo).
- Bootstrap POR AVISO, IC95, 5000. PASSA se `liq` E `excesso` IC95 > 0.
  Menos de 30 avisos com trade: SEM AMOSTRA.
- DESCRITIVOS: saida 24h antes do fim; fim -> +3 dias (vendido); placebo 30
  dias antes; so 2025-26; por trade.
"""

import json
import os
import re
from datetime import datetime, timedelta, timezone

import replay_deslistagem as D
import replay_upbit_deslistagem as UD
from replay_fim_margem import boot_aviso
from replay_airdrop_listagem import linha

H, DIA = 3_600_000, 86_400_000
CUSTO = 0.18
KST = timezone(timedelta(hours=9))


def fim(titulo, av):
    m = re.search(r"\((\d{1,2})/(\d{1,2})\s+(\d{1,2}):(\d{2})\)", titulo)
    if not m:
        return None
    a = datetime.fromtimestamp(av / 1000, KST)
    mes, dia, h, mi = map(int, m.groups())
    ano = a.year + (mes < a.month)
    return int(datetime(ano, mes, dia, h, mi, tzinfo=KST).timestamp() * 1000)


def trade(e, ct, cache):
    sym, _ = D.simbolo_perp(e["token"], e["ts"])
    if not sym:
        return None
    serie = D.klines("futures/um", sym, e["ts"] - 32 * DIA, ct + 4 * DIA)
    ti, tf = (e["ts"] // H + 1) * H, ct // H * H
    r = {"token": e["token"], "sym": sym, "aviso": e["ts"], "fim": ct}
    for nome, a0, b0 in (("p", ti, tf), ("m24", ti, tf - DIA), ("pos3", tf, tf + 3 * DIA),
                         ("pl", ti - 30 * DIA, tf - 30 * DIA)):
        a, b = D.abertura(serie, a0), D.abertura(serie, b0)
        if not a or not b or b0 <= a0:
            r[nome] = r[nome + "_exc"] = None
            continue
        bruto = -100 * (b / a - 1)
        c = D.cesta(a0, b0, cache)
        r[nome] = bruto - CUSTO + 100 * D.funding(sym, a0, b0)
        r[nome + "_exc"] = None if c is None else bruto - c
    return r


def main():
    evs, _ = UD.eventos()
    cache, ts, sem_data = {}, [], 0
    for e in evs:
        ct = fim(e["titulo"], e["ts"])
        if not ct or ct < e["ts"] + 2 * DIA:
            sem_data += 1
            continue
        t = trade(e, ct, cache)
        if t and t["p"] is not None:
            ts.append(t)
    print(f"Eventos: {len(evs)}; sem data/fim curto: {sem_data}; trades: {len(ts)} "
          f"em {len({t['aviso'] for t in ts})} avisos")
    if ts:
        print(f"dias ate o fim: mediana {sorted((t['fim']-t['aviso'])/DIA for t in ts)[len(ts)//2]:.1f}\n")
    dec = []
    for k, rot in (("p", "DECIDE liq (vendido aviso->fim)"), ("p_exc", "DECIDE excesso vs cesta")):
        r = boot_aviso(ts, k)
        if not r:
            print("  amostra insuficiente"); dec.append((None, 0)); continue
        print(f"  {rot:<36} avisos={r[3]} trades={r[4]} media {r[0]:+.2f}% IC95 [{r[1]:+.2f}, {r[2]:+.2f}]")
        dec.append((r[1], r[3]))
    print("\n  descritivos (por trade):")
    print(linha("liq por trade", [t["p"] for t in ts])[0])
    sub = [t for t in ts if t["aviso"] >= 1735689600000]
    print(linha("liq so 2025-26", [t["p"] for t in sub])[0])
    print(linha("exc so 2025-26", [t["p_exc"] for t in sub])[0])
    for k, rot in (("m24", "saida fim-24h"), ("pos3", "fim -> +3d"), ("pl", "placebo -30d")):
        print(linha(f"liq {rot}", [t[k] for t in ts])[0])
        print(linha(f"exc {rot}", [t[k + '_exc'] for t in ts])[0])
    if dec[0][1] < 30:
        print("\nDECISAO: SEM AMOSTRA")
    else:
        print(f"\nDECISAO: {'PASSA' if dec[0][0] > 0 and dec[1][0] > 0 else 'NAO PASSA'}")
    json.dump(ts, open(os.path.join(D.DIR_ANUNCIOS, "estudo113_trades.json"), "w"))


if __name__ == "__main__":
    main()
