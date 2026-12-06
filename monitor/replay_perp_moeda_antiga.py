"""
Estudo 112 (perpetuo novo de moeda que ja negociava no spot, vender).
PRE-REGISTRADO em 06/12/2026, antes de olhar qualquer preco. Tentativa unica.

Hipotese (levantamento chines de 19 casos, Odaily/Tencent 2024): quando a
Binance Futures anuncia o perpetuo de uma moeda que ja negociava no spot, o
pico vem no primeiro minuto e o preco devolve nas horas seguintes. Nunca medido
aqui: o estudo 26 vendia no 2o dia do perp; o 29/30 olhavam listagem no spot.

EVENTOS
- Catalogo 48 (cache cat48.json, ate 01/10/2026): titulo com "Futures Will
  Launch" e "Perpetual". Tickers = palavras em maiusculas do titulo (sem o
  sufixo USDT e o prefixo 1000).
- So conta o ticker se: (a) o spot TICKERUSDT da Binance tem volume na hora do
  anuncio e 30 dias antes (moeda antiga); (b) o perpetuo TICKERUSDT ou
  1000TICKERUSDT nao tem candle com volume antes da hora do anuncio e tem o
  primeiro candle com volume ate anuncio + 6h.

OPERACAO (perpetuo novo, VENDIDO, sem stop)
- Entrada: abertura do perp na primeira hora cheia >= floor(anuncio)+1h com
  volume (no maximo floor(anuncio)+6h). Saida: abertura de floor(anuncio)+24h.
- `liq` (decide) = -retorno - 0.18% + funding recebido (real).
- `excesso` (decide) = -retorno - (vender a cesta de 20 majors no intervalo).
- Bootstrap POR ANUNCIO, IC95, 5000. PASSA se `liq` E `excesso` IC95 > 0.
  Menos de 30 anuncios com trade: SEM AMOSTRA.
- DESCRITIVOS: reacao no spot da hora do anuncio ate a entrada; saida 72h e
  7d; placebo no spot 30 dias antes (mesma janela); so 2025-26; por trade.
"""

import json
import os
import re

import replay_deslistagem as D
from replay_fim_margem import boot_aviso
from replay_airdrop_listagem import linha

H, DIA = 3_600_000, 86_400_000
CUSTO = 0.18
NAO = {"USDT", "USD", "BUSD", "USDC", "M", "X", "TRADFI", "COIN", "UP", "TO"}


def tickers(t):
    t = t.split("Perpetual")[0].replace("USDⓈ", "")
    out = []
    for w in re.findall(r"\b([A-Z0-9]{2,15})\b", t):
        if w.endswith("USDT") and len(w) > 4:
            w = w[:-4]
        if w.startswith("1000") and len(w) > 4:
            w = w[4:]
        if w not in NAO and not w.isdigit():
            out.append(w)
    return list(dict.fromkeys(out))


def tem_vol(s, ts):
    return s.get(ts, [0] * 5)[4] > 0


def trade(tk, av, cache):
    hh = av // H * H
    sp = f"{tk}USDT"
    try:
        if not D.meses_disponiveis("spot", sp):
            return None
    except Exception:
        return None
    spot = D.klines("spot", sp, hh - 32 * DIA, hh + 8 * DIA)
    if not tem_vol(spot, hh) or not tem_vol(spot, hh - 30 * DIA):
        return None
    for sym in (f"{tk}USDT", f"1000{tk}USDT"):
        if not D.meses_disponiveis("futures/um", sym):
            continue
        s = D.klines("futures/um", sym, hh - 2 * DIA, hh + 8 * DIA)
        if any(v[4] > 0 for k, v in s.items() if k < hh):
            return None                       # perp ja existia
        ent = next((hh + i * H for i in range(1, 7) if tem_vol(s, hh + i * H)), None)
        if ent is None:
            continue
        r = {"token": tk, "sym": sym, "aviso": av, "ent": ent}
        a0, ae = D.abertura(spot, hh), D.abertura(spot, ent)
        r["reacao"] = None if not a0 or not ae else 100 * (ae / a0 - 1)
        a = D.abertura(s, ent)
        for nome, fim in (("p", hh + 24 * H), ("h72", hh + 72 * H), ("d7", hh + 7 * DIA)):
            b = D.abertura(s, fim)
            if not a or not b or fim <= ent:
                r[nome] = r[nome + "_exc"] = None
                continue
            bruto = -100 * (b / a - 1)
            c = D.cesta(ent, fim, cache)
            r[nome] = bruto - CUSTO + 100 * D.funding(sym, ent, fim)
            r[nome + "_exc"] = None if c is None else bruto - c
        pa, pb = D.abertura(spot, ent - 30 * DIA), D.abertura(spot, hh + 24 * H - 30 * DIA)
        r["pl"] = None if not pa or not pb else -100 * (pb / pa - 1) - CUSTO
        return r
    return None


def main():
    a = json.load(open(os.path.join(D.DIR_ANUNCIOS, "cat48.json"), encoding="utf-8"))
    avs = sorted((x for x in a if "Futures Will Launch" in x["title"] and "Perpetual" in x["title"]),
                 key=lambda x: x["releaseDate"])
    cache, ts = {}, []
    for x in avs:
        for tk in tickers(x["title"]):
            t = trade(tk, x["releaseDate"], cache)
            if t and t["p"] is not None:
                ts.append(t)
    print(f"Anuncios de perpetuo: {len(avs)}; trades (moeda antiga): {len(ts)} "
          f"em {len({t['aviso'] for t in ts})} anuncios\n")
    dec = []
    for k, rot in (("p", "DECIDE liq (vendido ate +24h)"), ("p_exc", "DECIDE excesso vs cesta")):
        r = boot_aviso(ts, k)
        print(f"  {rot:<36} anuncios={r[3]} trades={r[4]} media {r[0]:+.2f}% IC95 [{r[1]:+.2f}, {r[2]:+.2f}]")
        dec.append((r[1], r[3]))
    print("\n  descritivos (por trade):")
    print(linha("reacao spot anuncio->entrada", [t["reacao"] for t in ts])[0])
    print(linha("liq por trade", [t["p"] for t in ts])[0])
    sub = [t for t in ts if t["aviso"] >= 1735689600000]
    print(linha("liq so 2025-26", [t["p"] for t in sub])[0])
    print(linha("exc so 2025-26", [t["p_exc"] for t in sub])[0])
    for k, rot in (("h72", "saida 72h"), ("d7", "saida 7d")):
        print(linha(f"liq {rot}", [t[k] for t in ts])[0])
        print(linha(f"exc {rot}", [t[k + '_exc'] for t in ts])[0])
    print(linha("placebo spot -30d", [t["pl"] for t in ts])[0])
    if dec[0][1] < 30:
        print("\nDECISAO: SEM AMOSTRA")
    else:
        print(f"\nDECISAO: {'PASSA' if dec[0][0] > 0 and dec[1][0] > 0 else 'NAO PASSA'}")
    json.dump(ts, open(os.path.join(D.DIR_ANUNCIOS, "estudo112_trades.json"), "w"))


if __name__ == "__main__":
    main()
