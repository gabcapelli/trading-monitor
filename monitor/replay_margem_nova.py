"""
Estudo 114 (margem nova na Binance, vender). PRE-REGISTRADO em 08/12/2026,
antes de olhar qualquer preco. Tentativa unica.

Hipotese: quando a Binance coloca um token na Margem (Cross/Isolated), ele passa
a ser emprestavel no spot: abre-se uma via nova de venda a descoberto para quem
nao usa perpetuo, e os detentores ganham onde emprestar. Pressao vendedora nos
dias seguintes.

EVENTOS (cat48.json, ja em cache)
- Titulo com "Margin" e ("Adds"/"Will Add"/"Margin Trading for").
- FORA: titulos que juntam Earn/Futures/Buy Crypto/Convert (pacote de listagem,
  confundido com a listagem do proprio token); "New Pairs"/"New ... Pairs" sem
  ticker no titulo (so pares de tokens ja na margem); titulo so com pares X/Y.
- Tokens: tickers em maiusculas do titulo (2-12 chars), sem stablecoins/majors
  de cotacao e sem palavras do titulo.
- FORA: token com perpetuo listado ha menos de 30 dias do aviso (efeito de
  listagem nova, estudos 29/30/91) -- testado pela 1a vela do perpetuo.

OPERACAO (perpetuo, VENDIDO, sem stop)
- Entrada: abertura da hora floor(aviso) + 1h. Saida: entrada + 7 dias.
- `liq` (decide) = -bruto - 0.18% + funding recebido pelo vendido (real).
- `excesso` (decide) = (-bruto) - (vender a cesta de 20 majors no intervalo).
- Bootstrap POR AVISO, IC95, 5000. PASSA se `liq` E `excesso` com IC95 > 0.
  Menos de 30 avisos: SEM AMOSTRA.
- DESCRITIVOS: saida em 24h e 3d; placebo 30 dias antes; so 2024-26; por trade.
"""

import json
import os
import random
import re
from datetime import datetime, timezone

import replay_deslistagem as D
from replay_airdrop_listagem import linha

H, DIA = 3_600_000, 86_400_000
CUSTO = 0.18
NAO = {"USDT", "USDC", "BTC", "ETH", "BNB", "FDUSD", "TUSD", "BUSD", "UTC", "VIP",
       "XRP_X"}


def avisos():
    a = json.load(open(os.path.join(D.DIR_ANUNCIOS, "cat48.json"), encoding="utf-8"))
    out = []
    for x in a:
        t = re.sub(r"\s+", " ", x["title"])
        if not re.search(r"Margin", t) or not re.search(r"Adds|Will Add|Margin Trading for", t):
            continue
        if re.search(r"Earn|Futures|Buy Crypto|Convert|Loan", t):
            continue
        if re.search(r"\b[A-Z0-9]{2,12}/[A-Z]{3,5}\b", t):
            continue
        tks = [k for k in re.findall(r"\b([A-Z][A-Z0-9]{1,11})\b", t)
               if k not in NAO and not k.endswith("BUSD")]
        if not tks:
            continue
        out.append((x["releaseDate"], t, list(dict.fromkeys(tks))))
    return sorted(out)


def lado(serie, sym, a0, b0, cache):
    a, b = D.abertura(serie, a0), D.abertura(serie, b0)
    if not a or not b:
        return None, None
    bruto = 100 * (b / a - 1)
    c = D.cesta(a0, b0, cache)              # retorno de VENDER a cesta
    liq = -bruto - CUSTO + 100 * D.funding(sym, a0, b0)   # funding() = pago pelo comprado
    return liq, (None if c is None else -bruto - c)


def trade(tk, av, cache):
    sym, _ = D.simbolo_perp(tk, av)
    if not sym:
        return None
    serie = D.klines("futures/um", sym, av - 62 * DIA, av + 9 * DIA)
    if not serie or serie[0][0] > av - 30 * DIA:
        return "novo"
    ti = (av // H + 1) * H
    r = {"token": tk, "sym": sym, "aviso": av}
    for nome, a0, b0 in (("p", ti, ti + 7 * DIA), ("d1", ti, ti + DIA), ("d3", ti, ti + 3 * DIA),
                         ("pl", ti - 30 * DIA, ti - 23 * DIA)):
        r[nome], r[nome + "_exc"] = lado(serie, sym, a0, b0, cache)
    return r


def boot_aviso(ts, k):
    g = {}
    for t in ts:
        if t[k] is not None:
            g.setdefault(t["aviso"], []).append(t[k])
    grupos = list(g.values())
    if len(grupos) < 3:
        return None
    rng = random.Random(42)
    ms = []
    for _ in range(5000):
        am = [x for _ in grupos for x in rng.choice(grupos)]
        ms.append(sum(am) / len(am))
    ms.sort()
    xs = [x for gr in grupos for x in gr]
    return sum(xs) / len(xs), ms[125], ms[4874], len(grupos), len(xs)


def main():
    avs = avisos()
    cache, ts, novos, sem = {}, [], 0, 0
    for av, t, tks in avs:
        for tk in tks:
            r = trade(tk, av, cache)
            if r == "novo":
                novos += 1
            elif r is None or r["p"] is None:
                sem += 1
            else:
                ts.append(r)
    print(f"Avisos: {len(avs)}; tokens fora por perp novo: {novos}; sem perp/preco: {sem}")
    print(f"Trades: {len(ts)} em {len({t['aviso'] for t in ts})} avisos\n")
    dec = []
    for k, rot in (("p", "DECIDE liq (vendido 7d)"), ("p_exc", "DECIDE excesso vs cesta")):
        r = boot_aviso(ts, k)
        print(f"  {rot:<28} avisos={r[3]} trades={r[4]} media {r[0]:+.2f}% IC95 [{r[1]:+.2f}, {r[2]:+.2f}]")
        dec.append((r[1], r[3]))
    print("\n  descritivos (por trade):")
    print(linha("liq por trade", [t["p"] for t in ts])[0])
    sub = [t for t in ts if t["aviso"] >= 1704067200000]
    print(linha("liq so 2024-26", [t["p"] for t in sub])[0])
    print(linha("exc so 2024-26", [t["p_exc"] for t in sub])[0])
    for k, rot in (("d1", "24h"), ("d3", "3d"), ("pl", "placebo -30d")):
        print(linha(f"liq {rot}", [t[k] for t in ts])[0])
        print(linha(f"exc {rot}", [t[k + '_exc'] for t in ts])[0])
    anos = {}
    for t in ts:
        anos.setdefault(datetime.fromtimestamp(t["aviso"] / 1000, timezone.utc).year, []).append(t["p"])
    print("  por ano: " + "  ".join(f"{a}: {sum(v)/len(v):+.1f}% (n={len(v)})" for a, v in sorted(anos.items())))
    n_av = dec[0][1]
    print("\nDECISAO: " + ("SEM AMOSTRA" if n_av < 30 else
                           ("PASSA" if dec[0][0] > 0 and dec[1][0] > 0 else "NAO PASSA")))
    json.dump(ts, open(os.path.join(D.DIR_ANUNCIOS, "estudo114_trades.json"), "w"))


if __name__ == "__main__":
    main()
