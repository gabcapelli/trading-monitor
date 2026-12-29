"""
Primeiros pedidos S-1 de ETF/trust de UMA altcoin na SEC (estudo 190): moeda, emissor e hora do protocolo.
Fonte: busca de texto do EDGAR (efts) + submissions. Nenhum preco. Cache: cache_anuncios/pedidos_etf.json
"""
import json, os, re, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
import replay_deslistagem as D
ARQ = os.path.join(D.DIR_ANUNCIOS, "pedidos_etf.json")
BUSCAS = ['"digital asset" "Cayman" "Trust" "spot"', '"CF Benchmarks" "Trust" "token"', '"CoinDesk" "Trust" "digital asset"', '"staking" "Sponsor" "Trust" "Shares" "validators"',
          '"Grayscale" "Trust" "token"', '"Canary" "ETF" "Trust"', '"21Shares" "ETF" "Trust"', '"Bitwise" "ETF" "Trust"', '"VanEck" "ETF" "Trust" "token"', '"Franklin" "Trust" "digital asset"',
          '"CoinShares" "ETF" "Trust"', '"memecoin" "Trust" "Shares"', '"Coinbase Custody" "Trust" "Shares" "token"']

MOEDAS = {"solana": "SOL", "jitosol": "SOL", "xrp": "XRP", "litecoin": "LTC", "dogecoin": "DOGE", "avalanche": "AVAX", "hbar": "HBAR", "hedera": "HBAR", "cardano": "ADA",
          "polkadot": "DOT", "chainlink": "LINK", "sui": "SUI", "aptos": "APT", "hyperliquid": "HYPE", "hype": "HYPE", "bnb": "BNB", "trx": "TRX", "tron": "TRX", "sei": "SEI", "injective": "INJ",
          "bonk": "BONK", "pengu": "PENGU", "trump": "TRUMP", "near": "NEAR", "bittensor": "TAO", "aave": "AAVE", "uniswap": "UNI", "zcash": "ZEC", "mantle": "MNT", "axelar": "AXL", "axl": "AXL",
          "ondo": "ONDO", "cro": "CRO", "stellar": "XLM", "pepe": "PEPE", "melania": "MELANIA", "mog": "MOG", "filecoin": "FIL", "ethena": "ENA", "arbitrum": "ARB", "optimism": "OP", "celestia": "TIA",
          "starknet": "STRK", "worldcoin": "WLD", "cosmos": "ATOM", "algorand": "ALGO", "monad": "MON", "tezos": "XTZ", "morpho": "MORPHO", "jupiter": "JUP", "render": "RENDER", "story": "IP", "bitcoin cash": "BCH",
          "ethereum classic": "ETC", "horizen": "ZEN", "berachain": "BERA", "lido": "LDO", "pudgy": "PENGU", "shiba": "SHIB", "plasma": "XPL", "aster": "ASTER", "pump": "PUMP", "tether gold": None}
BUSCAS += [f'"{m} {x}"' for m in MOEDAS for x in ("ETF", "Trust")]


def moeda(nome):
    n = nome.lower().split("(cik")[0]
    a = {v for k, v in MOEDAS.items() if re.search(rf"\b{k}\b", n)}
    return a.pop() if len(a) == 1 and re.search(r"\b(etf|trust|fund)\b", n) else None


def get(u):
    for i in range(5):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research client"}), timeout=20))
        except Exception:
            time.sleep(1 + 2 * i)
    return None


def main():
    achados = {}
    def busca(a):
        q, f = a
        u = "https://efts.sec.gov/LATEST/search-index?" + urllib.parse.urlencode({"q": q, "forms": "S-1", "dateRange": "custom", "startdt": "2021-01-01", "enddt": "2026-12-29", "from": f}, quote_via=urllib.parse.quote)
        r = get(u); return r["hits"]["hits"] if r else []
    with ThreadPoolExecutor(6) as ex:
        for h in ex.map(busca, [(q, f) for i, q in enumerate(BUSCAS) for f in ((0, 100, 200) if i < 13 else (0,))]):
            for x in h:
                s = x["_source"]
                if s.get("form", s.get("file_type", "")).startswith("S-1") and moeda(s["display_names"][0]):
                    achados[s["ciks"][0]] = s["display_names"][0]
    def hora(c):
        r = get(f"https://data.sec.gov/submissions/CIK{c}.json")
        if not r: return c, None
        f = r["filings"]["recent"]
        v = [(a, n) for a, t, n in zip(f["acceptanceDateTime"], f["form"], f["accessionNumber"]) if t == "S-1"]
        return c, min(v) if v else None
    with ThreadPoolExecutor(6) as ex: H = dict(ex.map(hora, achados))
    out = sorted(([H[c][0], moeda(achados[c]), achados[c].split("  (")[0], c, H[c][1]] for c in achados if H[c] and moeda(achados[c])), key=lambda x: x[0])
    json.dump(out, open(ARQ, "w"), indent=0)
    for x in out: print(x[0][:16], x[1], "|", x[2][:45])
    print(len(achados), "emissores;", len(out), "com S-1")


if __name__ == "__main__":
    main()
