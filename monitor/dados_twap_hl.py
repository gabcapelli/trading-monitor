"""Ordens TWAP da Hyperliquid por carteira (info API, twapHistory, ate 2.000 registros por carteira). Estudo 202.
Carteiras: leaderboard salvo em 07/10/2026 (hl-copy/cache), com patrimonio >= US$ 1 milhao ou volume mensal >= US$ 10 milhoes NAQUELA data,
para nao escolher carteira pelo resultado posterior. Retomavel. cache_hl/twap/{carteira}.json = {"n": registros, "t": [[inicio_ms, moeda, lado,
qtd, minutos, reduceOnly, gatilho?, fim_ms, situacao, executado_usd]]}
Uso: python dados_twap_hl.py [segundos entre chamadas]"""
import json, os, sys, time, threading, urllib.request
from concurrent.futures import ThreadPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(AQUI, "cache_hl", "twap")
LB = os.path.join(AQUI, "..", "..", "hl-copy", "cache", "leaderboard.json")
PASSO, trava, prox = float(sys.argv[1]) if len(sys.argv) > 1 else 1.05, threading.Lock(), [0.0]


def carteiras():
    r = json.load(open(LB, encoding="utf-8"))["leaderboardRows"]
    r = [(float(x["accountValue"]), float(dict(x["windowPerformances"])["month"]["vlm"]), x["ethAddress"]) for x in r]
    return [a for _, _, a in sorted((x for x in r if x[0] >= 1e6 or x[1] >= 1e7), reverse=True)]


def post(d):
    for i in range(6):
        with trava:
            e = prox[0] - time.time(); prox[0] = max(time.time(), prox[0]) + PASSO
        if e > 0: time.sleep(e)
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request("https://api.hyperliquid.xyz/info", data=json.dumps(d).encode(),
                                                                           headers={"Content-Type": "application/json"}), timeout=40))
        except Exception as x:
            er = x; time.sleep(5 * (i + 1))
    print("falhou", d, er, flush=True); return None


def um(w):
    fp = os.path.join(DIR, w + ".json")
    if os.path.exists(fp): return
    h = post({"type": "twapHistory", "user": w})
    if h is None: return
    o = {}
    for x in h:
        s, st, t = x["state"], x["status"]["status"], int(x["time"]) * 1000; k = (s["coin"], s["timestamp"])
        r = o.setdefault(k, [None, s["coin"], s["side"], float(s["sz"]), s["minutes"], s["reduceOnly"], bool(s.get("trigger")), None, None, 0.0])
        if st == "activated": r[0] = t if r[0] is None else min(t, r[0])
        else: r[7], r[8] = t, st
        r[9] = max(r[9], float(s["executedNtl"]))
    json.dump({"n": len(h), "t": list(o.values())}, open(fp, "w"))


if __name__ == "__main__":
    os.makedirs(DIR, exist_ok=True); W = carteiras(); print(len(W), "carteiras", flush=True); t0 = time.time()
    with ThreadPoolExecutor(6) as ex:
        for i, _ in enumerate(ex.map(um, W), 1):
            if i % 250 == 0: print(i, f"{time.time() - t0:.0f}s", flush=True)
    print("FIM", len(os.listdir(DIR)), f"{time.time() - t0:.0f}s", flush=True)
