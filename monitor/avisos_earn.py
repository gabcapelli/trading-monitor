"""Avisos da Binance que pagam rendimento extra a quem trava/deposita A PROPRIA moeda (so pelo titulo).
Usado pelo estudo 177. eventos() -> [(ms, moeda, titulo)]"""
import json, os, re
import dados_diarios as DD
import replay_deslistagem as D

NAO_ALT = {"BNB", "BTC", "ETH", "WBETH", "BNSOL", "USDC", "EUR", "PAXG", "APR", "APY", "NFT", "VIP", "UTC", "NEW", "DEFI", "POS", "UST", "DAI", "USD", "42", "US", "KGST", "SOLO", "GO", "F1"}
# rendimento
REND = re.compile(r"locked (product|staking|saving)|flexible (product|saving)|simple earn|super earn|defi staking|high[- ]yield|\bAP[RY]\b|staking", re.I)
# o que se trava e outra moeda, ou nao e oferta (aviso operacional, sorteio, resultado, varias moedas)
FORA = re.compile(r"\b(with|on|using|subscribe (to|on)|stake|hold)\s+(your\s+)?(BTC|ETH|WBETH|BNB|USD\w*|FDUSD|BUSD|TUSD|RWUSD|DAI|EUR|BFUSD|BNSOL|SOL)\b"
                  r"|vault|wallet|dual investment|liquid(ity)? (swap|farm|staking)|launchpool|megadrop|launchpad|notice|distribut|conclud|complet|winner|result|"
                  r"suspend|delist|remov|terminat|cease|end of|maintenance|upgrade|mainnet|convert|trading competition|trade |loan|borrow|margin|futures|auto-invest|quiz|learn|and more|multiple|"
                  r"initial staking reward airdrop|will support .* staking|discontinu|\bnft\b|square|soft staking|bnsol|rwusd|treasury|buy crypto|buy and hodl|exclusive:|new menasa|w apr boost", re.I)


def eventos():
    moedas = {s[:-4] for s in DD.spot_usdt()} - NAO_ALT
    vistos, out = set(), []
    for c in ("48", "49", "93", "157", "161"):
        for a in json.load(open(os.path.join(D.DIR_ANUNCIOS, f"cat{c}.json"), encoding="utf-8")):
            t, ms = a["title"], a.get("releaseDate")
            if not ms or t + str(ms) in vistos or not REND.search(t) or FORA.search(t):
                continue
            vistos.add(t + str(ms))
            tk = {w for w in re.findall(r"\b[A-Z0-9]{2,10}\b", t) if w in moedas}
            if len(tk) == 1 and not re.search(r"\b(BTC|ETH|BNB|USDT|USDC|BUSD|FDUSD)\b", t):
                out.append((ms, next(iter(tk)), t))
    return sorted(out)


if __name__ == "__main__":
    from datetime import datetime, timezone
    for ms, c, t in eventos():
        print(datetime.fromtimestamp(ms / 1000, timezone.utc).strftime("%Y-%m-%d %H:%M"), c, "|", t[:125])
