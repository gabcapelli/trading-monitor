"""
Estudo 96 -- pico de atencao na Wikipedia, vendido.
PRE-REGISTRADO em 04/12/2026, antes de baixar as visitas.

HIPOTESE
--------
Quando as visitas ao artigo de um token na Wikipedia (en) disparam, e o varejo
chegando atrasado: o preco passa do ponto e devolve nos dias seguintes (atencao ->
sobrepreco -> reversao; Da, Engelberg & Gao 2011 em acoes). Dado nunca usado no
projeto.

UNIVERSO
--------
Perpetuos USDT-M da Binance (inclusive deslistados) entre os 50 de maior volume no
dia do sinal, 2020-01 a 2026-09, que tenham artigo proprio na Wikipedia em ingles
(mapa ARTIGOS abaixo, feito a mao antes de ver as visitas; titulo normalizado pela
API com redirects). Visitas diarias, agent=user, all-access.

SINAL (fixo)
------------
Dia d (UTC): V_d >= 3 x mediana(V_{d-30..d-1}) e mediana >= 100 visitas/dia.
Entrada: venda do perpetuo na abertura de d+1 12:00 UTC (as visitas de d saem na API
nas primeiras horas de d+1). Saida: 5 dias depois (d+6 12:00). Sem stop.
Custo 0.18% ida e volta + funding real. Um trade por vez por simbolo.

CONTROLE ("nao e so vender o que subiu")
---------------------------------------
Placebo pareado: mesmo simbolo, mesmo horario, dias a ate 60 dias do sinal, sem pico
de visitas (V < 1.5x mediana), escolhendo os 5 com retorno do dia d mais parecido com
o do sinal. Excesso = liquido do sinal - media do placebo.

CRITERIO (todos juntos)
-----------------------
1. n >= 100.
2. Liquido medio (%) com IC95 inteiro > 0 (bootstrap por semana).
3. Excesso sobre o placebo pareado com IC95 > 0.
4. Liquido medio > 0 nas duas metades do periodo.
Descritivo: por ano, majors vs. resto, mediana, sem os 3 maiores.

Uso (de dentro de monitor/):
    python replay_wikipedia.py --baixar
    python replay_wikipedia.py
"""

import json
import os
import random
import statistics
import sys
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import replay_continuacao as C
import replay_continuacao_top20 as T
import replay_deslistagem as D
import replay_fluxo_spot_perp as F

DIA = 86_400_000
H = 3_600_000
TOP = 50
MULT, MIN_BASE, JAN = 3.0, 100, 30
ENT_H, DUR_D = 12, 5
CUSTO = 0.18
N_PLACEBO, JAN_PLACEBO, SEED = 5, 60, 42
UA = {"User-Agent": "research-script/1.0 (pageviews study)"}
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_wiki")

ARTIGOS = {
    "BTCUSDT": "Bitcoin", "ETHUSDT": "Ethereum", "BNBUSDT": "BNB (cryptocurrency)",
    "SOLUSDT": "Solana (blockchain platform)", "XRPUSDT": "Ripple Labs", "ADAUSDT": "Cardano (blockchain platform)",
    "DOGEUSDT": "Dogecoin", "1000SHIBUSDT": "Shiba Inu (cryptocurrency)", "DOTUSDT": "Polkadot (cryptocurrency)",
    "AVAXUSDT": "Avalanche (blockchain platform)", "LTCUSDT": "Litecoin", "BCHUSDT": "Bitcoin Cash",
    "BSVUSDT": "Bitcoin SV", "ETCUSDT": "Ethereum Classic", "XMRUSDT": "Monero", "ZECUSDT": "Zcash",
    "DASHUSDT": "Dash (cryptocurrency)", "XLMUSDT": "Stellar (payment network)", "TRXUSDT": "Tron (cryptocurrency)",
    "EOSUSDT": "EOS.IO", "NEOUSDT": "Neo (blockchain)", "IOTAUSDT": "IOTA (technology)", "XTZUSDT": "Tezos",
    "ALGOUSDT": "Algorand", "ATOMUSDT": "Cosmos (blockchain)", "LINKUSDT": "Chainlink (blockchain)",
    "UNIUSDT": "Uniswap", "AAVEUSDT": "Aave", "MKRUSDT": "MakerDAO", "COMPUSDT": "Compound (finance)",
    "FILUSDT": "Filecoin", "ICPUSDT": "Internet Computer", "HBARUSDT": "Hedera (distributed ledger)",
    "VETUSDT": "VeChain", "NEARUSDT": "Near Protocol", "APTUSDT": "Aptos Labs", "SUIUSDT": "Sui (blockchain)",
    "ARBUSDT": "Arbitrum", "OPUSDT": "Optimism (blockchain)", "MATICUSDT": "Polygon (blockchain)",
    "FTMUSDT": "Fantom (blockchain)", "TONUSDT": "TON (blockchain)", "LUNAUSDT": "Terra (blockchain)",
    "FTTUSDT": "FTX", "SANDUSDT": "The Sandbox", "MANAUSDT": "Decentraland", "AXSUSDT": "Axie Infinity",
    "APEUSDT": "Bored Ape Yacht Club", "GALAUSDT": "Gala Games", "FLOWUSDT": "Flow (blockchain)",
    "THETAUSDT": "Theta Network", "CHZUSDT": "Chiliz", "ENSUSDT": "Ethereum Name Service",
    "GRTUSDT": "The Graph", "1000PEPEUSDT": "Pepe (cryptocurrency)", "WLDUSDT": "World (blockchain)",
    "TRUMPUSDT": "$Trump", "MELANIAUSDT": "$Melania", "HYPEUSDT": "Hyperliquid", "STXUSDT": "Stacks (blockchain)",
    "KSMUSDT": "Kusama", "EGLDUSDT": "MultiversX", "ZILUSDT": "Zilliqa", "WAVESUSDT": "Waves (blockchain)",
    "QTUMUSDT": "Qtum", "ONTUSDT": "Ontology (blockchain)", "XEMUSDT": "NEM (cryptocurrency)",
    "RVNUSDT": "Ravencoin", "XVGUSDT": "Verge (cryptocurrency)", "STEEMUSDT": "Steemit", "BATUSDT": "Basic Attention Token",
    "OMGUSDT": "OMG Network", "LSKUSDT": "Lisk", "HNTUSDT": "Helium Network", "CELOUSDT": "Celo (blockchain)",
    "KAVAUSDT": "Kava (blockchain)", "MINAUSDT": "Mina Protocol", "ROSEUSDT": "Oasis Network",
    "CRVUSDT": "Curve Finance", "SUSHIUSDT": "SushiSwap", "YFIUSDT": "Yearn Finance", "1INCHUSDT": "1inch",
    "SNXUSDT": "Synthetix", "LDOUSDT": "Lido Finance", "DYDXUSDT": "DYdX", "INJUSDT": "Injective (blockchain)",
    "RUNEUSDT": "THORChain", "FETUSDT": "Fetch.ai", "AGIXUSDT": "SingularityNET", "OCEANUSDT": "Ocean Protocol",
    "TAOUSDT": "Bittensor", "RNDRUSDT": "Render Network", "IMXUSDT": "Immutable (company)",
    "BLURUSDT": "Blur (NFT marketplace)", "TIAUSDT": "Celestia (blockchain)", "SEIUSDT": "Sei (blockchain)",
    "ORDIUSDT": "Ordinals (Bitcoin)", "WIFUSDT": "Dogwifhat", "1000BONKUSDT": "Bonk (cryptocurrency)",
    "PNUTUSDT": "Peanut the Squirrel", "FARTCOINUSDT": "Fartcoin", "PENGUUSDT": "Pudgy Penguins",
    "NOTUSDT": "Notcoin", "HMSTRUSDT": "Hamster Kombat", "DOGSUSDT": "Dogs (cryptocurrency)",
    "WLFIUSDT": "World Liberty Financial", "PUMPUSDT": "Pump.fun", "ENAUSDT": "Ethena",
    "ONDOUSDT": "Ondo Finance", "ZKUSDT": "ZKsync", "STRKUSDT": "StarkWare", "EIGENUSDT": "EigenLayer",
    "JUPUSDT": "Jupiter (decentralized exchange)", "PYTHUSDT": "Pyth Network", "WUSDT": "Wormhole (protocol)",
    "ZROUSDT": "LayerZero", "PAXGUSDT": "Pax Gold", "XAUTUSDT": "Tether Gold", "FRAXUSDT": "Frax (stablecoin)",
    "1000LUNCUSDT": "Terra (blockchain)", "USTCUSDT": "TerraUSD", "LUNA2USDT": "Terra (blockchain)",
    "CAKEUSDT": "PancakeSwap", "TRBUSDT": "Tellor", "GMTUSDT": "STEPN", "PEOPLEUSDT": "ConstitutionDAO",
    "JASMYUSDT": "Jasmy", "IOTXUSDT": "IoTeX", "AUDIOUSDT": "Audius", "STORJUSDT": "Storj",
    "ARUSDT": "Arweave", "CFXUSDT": "Conflux Network", "KLAYUSDT": "Klaytn", "WOOUSDT": "WOO X",
    "BTTUSDT": "BitTorrent", "HOTUSDT": "Holochain", "ANKRUSDT": "Ankr", "ZENUSDT": "Horizen",
    "VIRTUALUSDT": "Virtuals Protocol", "BERAUSDT": "Berachain", "MOVEUSDT": "Movement Labs",
    "OMUSDT": "Mantra (blockchain)", "TSTUSDT": "Test (cryptocurrency)", "MUBARAKUSDT": "Mubarak (memecoin)",
    "POLYXUSDT": "Polymesh", "SPXUSDT": "SPX6900", "POPCATUSDT": "Popcat", "MEMEUSDT": "Memecoin (token)",
    "AI16ZUSDT": "ai16z", "TURBOUSDT": "Turbo (cryptocurrency)", "MEWUSDT": "Cat in a Dogs World",
    "1000FLOKIUSDT": "Floki", "BOMEUSDT": "Book of Meme", "NEIROUSDT": "Neiro (cryptocurrency)",
    "MOODENGUSDT": "Moo Deng", "GOATUSDT": "Truth Terminal", "ASTERUSDT": "Aster (exchange)",
    "XPLUSDT": "Plasma (blockchain)", "MONUSDT": "Monad (blockchain)", "LINEAUSDT": "Linea (blockchain)",
    "KAITOUSDT": "Kaito AI", "IPUSDT": "Story Protocol", "ICXUSDT": "ICON (blockchain)",
    "DENTUSDT": "Dent (cryptocurrency)", "NMRUSDT": "Numerai", "LRCUSDT": "Loopring", "ZRXUSDT": "0x (protocol)",
    "BALUSDT": "Balancer (protocol)", "UMAUSDT": "UMA (protocol)", "RSRUSDT": "Reserve Rights",
    "QNTUSDT": "Quant Network", "MASKUSDT": "Mask Network", "CKBUSDT": "Nervos Network",
    "SKLUSDT": "SKALE Network", "ENJUSDT": "Enjin", "SXPUSDT": "Swipe (cryptocurrency)",
    "GLMUSDT": "Golem (cryptocurrency)", "PENDLEUSDT": "Pendle Finance", "ETHFIUSDT": "Ether.fi",
    "SAGAUSDT": "Saga (blockchain)", "DYMUSDT": "Dymension", "ALTUSDT": "AltLayer", "MANTAUSDT": "Manta Network",
    "VANRYUSDT": "Vanar Chain", "XAIUSDT": "Xai (blockchain)", "BBUSDT": "BounceBit",
}


def titulos():
    fp = os.path.join(CACHE, "_titulos.json")
    if os.path.exists(fp):
        return json.load(open(fp))
    out = {}
    nomes = sorted(set(ARTIGOS.values()))
    for k in range(0, len(nomes), 40):
        q = "|".join(nomes[k:k + 40])
        u = ("https://en.wikipedia.org/w/api.php?action=query&format=json&redirects=1&titles="
             + urllib.parse.quote(q))
        d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))["query"]
        norm = {x["from"]: x["to"] for x in d.get("normalized", [])}
        red = {x["from"]: x["to"] for x in d.get("redirects", [])}
        existe = {p["title"] for p in d["pages"].values() if "missing" not in p}
        for n in nomes[k:k + 40]:
            t = red.get(norm.get(n, n), norm.get(n, n))
            out[n] = t if t in existe else None
    json.dump(out, open(fp, "w"), indent=0)
    return out


def visitas(titulo):
    fp = os.path.join(CACHE, urllib.parse.quote(titulo, safe="") + ".json")
    if os.path.exists(fp):
        return {int(k): v for k, v in json.load(open(fp)).items()}
    u = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/"
         + urllib.parse.quote(titulo.replace(" ", "_"), safe="") + "/daily/20191101/20261001")
    for tent in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))
            break
        except Exception:
            time.sleep(2 + tent * 3)
    else:
        return {}
    out = {}
    for it in d["items"]:
        ts = int(datetime.strptime(it["timestamp"][:8], "%Y%m%d").replace(tzinfo=timezone.utc).timestamp() * 1000)
        out[ts] = it["views"]
    json.dump(out, open(fp, "w"))
    return out


def meses(sym, rk):
    ms = set()
    for d, s in rk.items():
        if sym in s and F.INICIO <= d < F.FIM:
            for k in range(-62, 70, 3):
                ms.add(datetime.fromtimestamp((d + k * DIA) / 1000, timezone.utc).strftime("%Y-%m"))
    return sorted(m for m in ms if "2019-11" <= m <= "2026-09")


def ret(h1, fund, ent):
    sai = ent + DUR_D * DIA
    if ent not in h1 or sai not in h1:
        return None
    bruto = -100 * (h1[sai][0] / h1[ent][0] - 1)
    f = 100 * sum(r for ts, r in fund if ent <= ts < sai)
    return {"bruto": bruto, "liq": bruto - CUSTO + f}


def main(argv):
    t0 = time.time()
    os.makedirs(CACHE, exist_ok=True)
    tit = titulos()
    faltam = sorted(n for n, t in tit.items() if not t)
    print(f"artigos: {sum(1 for t in tit.values() if t)} ok, sem artigo: {faltam}", flush=True)
    syms = T.simbolos()
    with ThreadPoolExecutor(16) as ex:
        vols = dict(zip(syms, ex.map(T.diario, syms)))
    vols = {s: v for s, v in vols.items() if v}
    T.TOP = TOP
    rk = T.ranking(vols)
    alguma = sorted({s for d, v in rk.items() if F.INICIO <= d < F.FIM for s in v})
    univ = [s for s in alguma if tit.get(ARTIGOS.get(s, ""), None)]
    print(f"universo com artigo: {len(univ)} de {len(alguma)}", flush=True)
    with ThreadPoolExecutor(4) as ex:
        vis = dict(zip(univ, ex.map(lambda s: visitas(tit[ARTIGOS[s]]), univ)))
    tarefas = [(s, m) for s in univ for m in meses(s, rk)]
    with ThreadPoolExecutor(48) as ex:
        list(ex.map(lambda a: F.klines_mes("futures/um", *a), tarefas))
    print(f"dados ok [{time.time()-t0:.0f}s]", flush=True)
    if "--baixar" in argv:
        return

    rng = random.Random(SEED)
    res = []
    for s in univ:
        v = vis[s]
        if not v:
            continue
        h1 = {}
        for m in meses(s, rk):
            h1.update({ts: x[:5] for ts, x in F.klines_mes("futures/um", s, m).items() if x[0] > 0})
        if not h1:
            continue
        D.funding(s, F.INICIO - 70 * DIA, F.FIM)
        fund = []
        for m in meses(s, rk):
            fp = os.path.join(D.DIR_VISION, f"funding_{s}_{m}.json")
            if os.path.exists(fp):
                fund += [tuple(x) for x in json.load(open(fp))]
        fund.sort()
        dias = sorted(v)
        razao, ret_d = {}, {}
        for d in dias:
            base = [v.get(d - k * DIA) for k in range(1, JAN + 1)]
            if None in base:
                continue
            med = statistics.median(base)
            razao[d] = (v[d] / med if med else 0, med)
            a, b = h1.get(d), h1.get(d + DIA)
            if a and b:
                ret_d[d] = b[0] / a[0] - 1
        livre = 0
        for d in dias:
            r = razao.get(d)
            if not r or r[0] < MULT or r[1] < MIN_BASE or d not in ret_d:
                continue
            if s not in rk.get(d, ()) or not (F.INICIO <= d < F.FIM):
                continue
            ent = d + DIA + ENT_H * H
            if ent < livre:
                continue
            x = ret(h1, fund, ent)
            if x is None:
                continue
            cand = [(abs(ret_d[e] - ret_d[d]), e) for e in ret_d
                    if 0 < abs(e - d) <= JAN_PLACEBO * DIA and razao.get(e, (9,))[0] < 1.5]
            cand.sort()
            pl = []
            for _, e in cand:
                if len(pl) >= N_PLACEBO:
                    break
                y = ret(h1, fund, e + DIA + ENT_H * H)
                if y:
                    pl.append(y["liq"])
            res.append({"sym": s, "ent": ent, "razao": r[0], "ret_d": ret_d[d] * 100, "liq": x["liq"],
                        "bruto": x["bruto"], "excesso": x["liq"] - sum(pl) / len(pl) if pl else None})
            livre = ent + DUR_D * DIA

    m = lambda xs: sum(xs) / len(xs) if xs else float("nan")
    meio = sorted(t["ent"] for t in res)[len(res) // 2]
    b, ex = F.boot(res, "liq"), F.boot(res, "excesso")
    h1m, h2m = m([t["liq"] for t in res if t["ent"] < meio]), m([t["liq"] for t in res if t["ent"] >= meio])
    print("\n" + "=" * 90 + "\nESTUDO 96 -- pico de visitas na Wikipedia, vendido 5 dias\n" + "=" * 90)
    print(f"  liquido %  {F.fmt(b)}")
    print(f"  excesso %  {F.fmt(ex)}")
    print(f"  bruto {m([t['bruto'] for t in res]):+.2f}% | mediana liq {statistics.median([t['liq'] for t in res]):+.2f}%"
          f" | acerto {m([t['liq'] > 0 for t in res])*100:.1f}% | retorno no dia do pico {m([t['ret_d'] for t in res]):+.2f}%")
    print(f"  metades: 1a {h1m:+.2f}% | 2a {h2m:+.2f}%")
    top3 = sorted(res, key=lambda t: -t["liq"])[3:]
    print(f"  sem os 3 maiores: {m([t['liq'] for t in top3]):+.2f}% | pior {min(t['liq'] for t in res):+.1f}%")
    print(f"  majors {F.fmt(F.boot([t for t in res if t['sym'] in C.MAJORS], 'liq', 0.95))}")
    print(f"  resto  {F.fmt(F.boot([t for t in res if t['sym'] not in C.MAJORS], 'liq', 0.95))}")
    for lo, hi in ((3, 5), (5, 10), (10, 1e9)):
        print(f"  razao {lo}-{hi:g}: {F.fmt(F.boot([t for t in res if lo <= t['razao'] < hi], 'liq', 0.95))}")
    pa = defaultdict(list)
    for t in res:
        pa[datetime.fromtimestamp(t["ent"] / 1000, timezone.utc).year].append(t["liq"])
    print("  por ano: " + " | ".join(f"{a} {m(v):+.2f} ({len(v)})" for a, v in sorted(pa.items())))
    ok = b and ex and b[3] >= 100 and b[1] > 0 and ex[1] > 0 and h1m > 0 and h2m > 0
    print(f"  DECISAO: {'PASSA' if ok else 'NAO PASSA'}")
    json.dump(res, open(os.path.join(CACHE, "_resultado.json"), "w"))
    print(f"\n[{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    main(sys.argv[1:])
