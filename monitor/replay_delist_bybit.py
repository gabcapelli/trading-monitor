"""
Estudo 145 (15/12/2026; antes 135) -- a Bybit anuncia a retirada de um perpetuo USDT e o token
segue com perpetuo na Binance: vender o perp da Binance. PRE-REGISTRADO antes de
calcular retorno (veio da varredura de anuncios de dezembro, claude/busca-mensal/2026-12.md).

MECANISMO: a retirada na Bybit fecha a forca os comprados de la, desmonta o hedge
entre corretoras na ponta da Binance e costuma anteceder a retirada na propria Binance
(estudos 28/89) -- sinal de liquidez caindo.

EVENTOS: API v5 de anuncios da Bybit, tipo "delistings" (cache em
cache_anuncios/bybit_delist.json, 2022-08 a 2026-12). Titulo com "Perpetual" e sem
spot/collateral/margin; contratos XXXUSDT citados NO TITULO (os 14 anuncios de lote
"Delisting of N / Selected Perpetual Contracts" vem sem ticker na API e ficam fora).
Contratos inversos (XXXUSD) e USDC (XXXPERP) ficam fora. Fora tambem: token com
retirada do spot da Binance (eventos do estudo 28) a +-7 dias do aviso.
O token precisa ter perp USDT-M na Binance com candle na hora da entrada.

REGRA: vende o perp da Binance na abertura da 2a hora cheia apos o aviso (igual ao
28/89) e recompra 7 dias depois (168h) ou no ultimo candle se o perp da Binance acabar
antes. Sem stop nem alvo. Custo 0.18% (descritivo 0.5%), funding real.
Excesso = bruto - venda da cesta dos majors nas mesmas horas.
CRITERIO: abs E excesso com IC95 > 0 (bootstrap por anuncio); < 20 anuncios = SEM
AMOSTRA. Lembrete do 37: com cauda gorda o IC e otimista -> olhar mediana e pior trade.
Descritivos (nao decidem): saida 24h e 72h; placebo -30 dias; reacao da hora do aviso;
pior alta contra; por ano.
"""
import json, os, re, sys, time
from collections import defaultdict
import replay_deslistagem as D

ARQ = os.path.join(D.DIR_ANUNCIOS, "bybit_delist.json")


def eventos():
    bruto = json.load(open(ARQ))
    spot = defaultdict(list)
    for e in D.eventos():
        spot[e["token"]].append(e["ts"])
    out, fora = [], defaultdict(int)
    for ts, titulo, url in bruto:
        if not re.search(r"perpetual", titulo, re.I) or re.search(r"spot|collateral|margin", titulo, re.I):
            continue
        syms = dict.fromkeys(re.findall(r"\b((?:1000)?[A-Z0-9]{2,15}USDT)\b", titulo))
        if not syms:
            fora["sem ticker USDT no titulo"] += 1
            continue
        for s in syms:
            tk = re.sub(r"^(1000000|10000|1000)", "", s[:-4])
            if any(abs(ts - x) <= 7 * D.DIA for x in spot.get(tk, [])):
                fora["retirada Binance junto"] += 1
                continue
            out.append({"token": tk, "sym_bybit": s, "ts": ts, "titulo": titulo})
    return out, fora


def trade(e, horas):
    sym, _ = D.simbolo_perp(e["token"], e["ts"])
    if not sym:
        return None, "sem perp na Binance"
    serie = D.klines("futures/um", sym, e["ts"] - 40 * D.DIA, e["ts"] + 12 * D.DIA)
    ent = (e["ts"] // D.H + 2) * D.H
    if not serie or ent not in serie:
        return None, "sem candle na entrada"
    sai = min(ent + horas * D.H, max(serie))
    if sai <= ent or sai not in serie:
        return None, "sem candle na saida"
    p0 = serie[ent][0]
    t = {**e, "sym": sym, "ent": ent, "sai": sai, "bruto": -100 * (serie[sai][0] / p0 - 1),
         "contra": 100 * max(serie[x][1] / p0 - 1 for x in serie if ent <= x < sai)}
    h0 = e["ts"] // D.H * D.H
    t["reacao"] = -100 * (p0 / serie[h0][0] - 1) if h0 in serie else None
    a, b = serie.get(ent - 30 * D.DIA), serie.get(sai - 30 * D.DIA)
    t["placebo"] = -100 * (b[0] / a[0] - 1) if a and b else None
    return t, "ok"


def main(argv):
    evs, fora = eventos()
    print(f"eventos {len(evs)} em {len({e['ts'] for e in evs})} anuncios | fora: {dict(fora)}")
    cache = {}
    for h in (168, 24, 72):
        tr, mot = [], defaultdict(int)
        for e in evs:
            t, m = trade(e, h); mot[m] += 1
            if t: tr.append(t)
        for t in tr:
            c = D.cesta(t["ent"], t["sai"], cache)
            t["excesso"] = None if c is None else t["bruto"] - c
            f = 100 * D.funding(t["sym"], t["ent"], t["sai"])
            t["fund"], t["abs"], t["abs05"] = f, t["bruto"] - 0.18 + f, t["bruto"] - 0.5 + f
        tag = "REGRA (7d)" if h == 168 else f"descritivo {h}h"
        print(f"\n== {tag} | trades {len(tr)} em {len({t['ts'] for t in tr})} anuncios | {dict(mot)}")
        for k in ("abs", "excesso", "abs05", "placebo", "reacao"):
            print(D.linha(k, tr, k)[0])
        if h == 168 and tr:
            med = sorted(t["abs"] for t in tr)
            print(f"   mediana abs {med[len(med)//2]:+.2f}% | positivos {sum(x > 0 for x in med)}/{len(med)} | pior {med[0]:+.1f}% | melhor {med[-1]:+.1f}%")
            ano = defaultdict(list)
            for t in tr:
                ano[time.gmtime(t["ts"] / 1000).tm_year].append(t["abs"])
            print("   por ano:", {k: (len(v), round(sum(v) / len(v), 2)) for k, v in sorted(ano.items())})
            for t in sorted(tr, key=lambda t: t["ts"]):
                print(f"   {time.strftime('%Y-%m-%d', time.gmtime(t['ts']/1000))} {t['sym']:<16} abs {t['abs']:+7.1f}% exc {t['excesso'] if t['excesso'] is None else round(t['excesso'],1)!s:>7} contra {t['contra']:+6.1f}% fund {t['fund']:+5.1f}")


if __name__ == "__main__":
    main(sys.argv)
