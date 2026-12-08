"""
Gravador de dado novo (08/12/2026). Uma foto por hora, so dado que NAO existe
em historico gratuito, para virar amostra limpa de estudos futuros (a partir de
~03/2027). Nao calcula sinal nem decide nada.

Por execucao grava uma linha JSON em dados_cripto/AAAA-MM/AAAA-MM-DD.jsonl.gz
(membro gzip anexado; o gzip do Python le varios membros seguidos):
- hl: todas as moedas da Hyperliquid (funding, OI, premio, mark, oraculo,
  volume do dia, impacto de compra/venda) -- metaAndAssetCtxs.
- hl_livro: top 20 da HL por volume, profundidade em USD a 0.5% / 1% / 2% de cada lado
  (livro agregado em 3 algarismos: degraus de ~0.1-1%, alcance ~2-20%).
- bn: todas as perps USDT da Binance (mark, indice, funding atual) -- premiumIndex.
- bn_oi: open interest das 50 perps de maior volume da Binance.
- bn_livro: top 20 da Binance, profundidade em USD a 0.5% / 1% / 2% de cada lado.

Cada fonte falha sozinha (grava o erro no campo) sem derrubar as outras.
Rodar: python monitor/gravador_cripto.py
"""

import gzip
import json
import os
import time
import urllib.request
from datetime import datetime, timezone

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dados_cripto")
FAPI = os.environ.get("UNLOCK_PAPER_FAPI") or "https://fapi.binance.com/fapi/v1"
HL = "https://api.hyperliquid.xyz/info"
FAIXAS = (0.005, 0.01, 0.02)


def _get(url, corpo=None):
    dados = json.dumps(corpo).encode() if corpo is not None else None
    req = urllib.request.Request(url, data=dados, headers={
        "User-Agent": "Mozilla/5.0", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read())


def profundidade(bids, asks):
    """bids/asks: [(preco, qtd)], melhores primeiro. USD dentro de cada faixa do meio."""
    if not bids or not asks:
        return None
    meio = (bids[0][0] + asks[0][0]) / 2
    out = {"meio": meio, "spread_bps": round(1e4 * (asks[0][0] - bids[0][0]) / meio, 3),
           # ate onde o livro devolvido chega (%); faixa alem disso esta truncada
           "alc_b": round(100 * (1 - bids[-1][0] / meio), 3), "alc_a": round(100 * (asks[-1][0] / meio - 1), 3)}
    for f in FAIXAS:
        out[f"b{f}"] = round(sum(p * q for p, q in bids if p >= meio * (1 - f)))
        out[f"a{f}"] = round(sum(p * q for p, q in asks if p <= meio * (1 + f)))
    return out


def hyperliquid():
    meta, ctxs = _get(HL, {"type": "metaAndAssetCtxs"})
    linhas = {}
    for a, c in zip(meta["universe"], ctxs):
        linhas[a["name"]] = {k: c.get(k) for k in (
            "funding", "openInterest", "premium", "markPx", "oraclePx", "dayNtlVlm", "impactPxs")}
    top = sorted(linhas, key=lambda k: -float(linhas[k]["dayNtlVlm"] or 0))[:20]
    livro = {}
    for moeda in top:
        try:
            b = _get(HL, {"type": "l2Book", "coin": moeda, "nSigFigs": 3})["levels"]
            livro[moeda] = profundidade([(float(x["px"]), float(x["sz"])) for x in b[0]],
                                        [(float(x["px"]), float(x["sz"])) for x in b[1]])
        except Exception as e:
            livro[moeda] = {"erro": type(e).__name__}
        time.sleep(0.1)
    return linhas, livro


def binance():
    prem = _get(f"{FAPI}/premiumIndex")
    bn = {p["symbol"]: [p["markPrice"], p["indexPrice"], p["lastFundingRate"]]
          for p in prem if p["symbol"].endswith("USDT")}
    tick = _get(f"{FAPI}/ticker/24hr")
    vol = sorted((t for t in tick if t["symbol"] in bn), key=lambda t: -float(t["quoteVolume"]))
    oi, livro = {}, {}
    for i, t in enumerate(vol[:50]):
        s = t["symbol"]
        try:
            oi[s] = _get(f"{FAPI}/openInterest?symbol={s}")["openInterest"]
        except Exception as e:
            oi[s] = {"erro": type(e).__name__}
        if i < 20:
            try:
                d = _get(f"{FAPI}/depth?symbol={s}&limit=1000")
                livro[s] = profundidade([(float(p), float(q)) for p, q in d["bids"]],
                                        [(float(p), float(q)) for p, q in d["asks"]])
            except Exception as e:
                livro[s] = {"erro": type(e).__name__}
    return bn, oi, livro


def main():
    agora = datetime.now(timezone.utc)
    reg = {"ts": agora.strftime("%Y-%m-%dT%H:%M:%SZ")}
    try:
        reg["hl"], reg["hl_livro"] = hyperliquid()
    except Exception as e:
        reg["hl_erro"] = f"{type(e).__name__}: {e}"[:200]
    try:
        reg["bn"], reg["bn_oi"], reg["bn_livro"] = binance()
    except Exception as e:
        reg["bn_erro"] = f"{type(e).__name__}: {e}"[:200]
    pasta = os.path.join(RAIZ, agora.strftime("%Y-%m"))
    os.makedirs(pasta, exist_ok=True)
    arq = os.path.join(pasta, agora.strftime("%Y-%m-%d") + ".jsonl.gz")
    with gzip.open(arq, "ab") as f:
        f.write((json.dumps(reg, separators=(",", ":")) + "\n").encode())
    print(f"{reg['ts']}: hl={len(reg.get('hl', {}))} bn={len(reg.get('bn', {}))} "
          f"oi={len(reg.get('bn_oi', {}))} livros={len(reg.get('hl_livro', {}))}+{len(reg.get('bn_livro', {}))} "
          f"erros={[k for k in reg if k.endswith('erro')]} -> {os.path.getsize(arq)} bytes")


if __name__ == "__main__":
    main()
