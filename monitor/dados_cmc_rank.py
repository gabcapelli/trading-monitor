"""Posicao semanal (domingo) no CoinMarketCap, 300 primeiras: cache_cmc/rank/{data}.json = {id: posicao}. Estudo 199.
Uso: python dados_cmc_rank.py   (retomavel)"""
import gzip, json, os, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import dados_cmc as C
DIR = os.path.join(C.DIR, "rank")
fp = lambda d: os.path.join(DIR, f"{d}.json")


def dia(d):
    req = urllib.request.Request(f"{C.API}?date={d}&start=1&limit=300&convertId=2781", headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "gzip"})
    for i in range(5):
        try:
            b = urllib.request.urlopen(req, timeout=40).read()
            x = json.loads(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b)["data"]; assert len(x) >= 250
            json.dump({y["id"]: y["cmcRank"] for y in x}, open(fp(d), "w")); return len(x)
        except Exception as e:
            erro = e; time.sleep(2 * (i + 1))
    print("falhou", d, erro, flush=True)


if __name__ == "__main__":
    os.makedirs(DIR, exist_ok=True); t0 = time.time(); falta = [d for d in C.datas() if not os.path.exists(fp(d))]
    with ThreadPoolExecutor(6) as ex: n = list(ex.map(dia, falta))
    print(len(falta), "datas", sum(bool(x) for x in n), "ok", f"{time.time() - t0:.0f}s")
