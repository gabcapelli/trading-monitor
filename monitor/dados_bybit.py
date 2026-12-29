"""Candles diarios dos perpetuos USDT da Bybit, inclusive encerrados, com o spot da Bybit anterior a estreia (so
fechamento). {sym: {"tipo":, "k": {dia_ms: [abertura, fechamento, volume US$]}, "spot": {dia: fechamento}}}
Cache: cache_bybit/perps.json. Estudo 192. Uso: python dados_bybit.py"""
import json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
from estreias_corretoras import get
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_bybit")
ARQ, API, DIA = os.path.join(DIR, "perps.json"), "https://api.bybit.com/v5/market/", 86_400_000


def lista():
    out = {}
    for st in ("Trading", "Closed"):
        cur = ""
        while True:
            r = get(f"{API}instruments-info?category=linear&limit=1000&status={st}&cursor={cur}")["result"]
            for x in r["list"]:
                if x["quoteCoin"] == "USDT" and x["contractType"] == "LinearPerpetual": out.setdefault(x["symbol"], x)
            cur = r.get("nextPageCursor") or ""
            if not cur or not r["list"]: break
    return out


def velas(cat, s, fim=None):
    out, t = {}, 1_500_000_000_000
    while True:
        v = get(f"{API}kline?category={cat}&symbol={s}&interval=D&start={t}&limit=1000", passo=.012)
        v = v.get("result", {}).get("list") or []
        for x in v:
            if float(x[6]) > 0: out[int(x[0])] = [float(x[1]), float(x[4]), float(x[6])]
        if len(v) < 1000: return out
        t = max(int(x[0]) for x in v) + DIA


def main():
    os.makedirs(DIR, exist_ok=True); L, t0 = lista(), time.time()
    def um(s):
        k = velas("linear", s); sp = {}
        if k and s[0] != "1": sp = {d: v[1] for d, v in velas("spot", s).items() if d < min(k) + 10 * DIA}
        return s, {"tipo": L[s].get("symbolType", ""), "status": L[s]["status"], "k": k, "spot": sp}
    with ThreadPoolExecutor(20) as ex: out = dict(ex.map(um, L))
    json.dump(out, open(ARQ, "w")); print(len(out), "perpetuos,", sum(bool(v["k"]) for v in out.values()), f"com vela, {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
