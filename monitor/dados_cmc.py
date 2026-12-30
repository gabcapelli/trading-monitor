"""Fotos semanais (domingo) do CoinMarketCap: preco e oferta em circulacao na data, inclusive de moedas mortas.
So guarda simbolos que tem ou tiveram perpetuo USDT na Binance. Um arquivo por data em cache_cmc/:
{simbolo: [[id, preco, oferta em circulacao, oferta total, entrada no CMC], ...]} (simbolos se repetem). Estudos 195 e 196.
Uso: python dados_cmc.py   (retomavel: pula o que ja baixou)"""
import gzip, json, os, re, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
import dados_diarios as DD

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_cmc")
INI, FIM, PAGS, POR = date(2019, 9, 1), date(2026, 11, 29), 3, 1000
API = "https://api.coinmarketcap.com/data-api/v3/cryptocurrency/listings/historical"
base = lambda s: re.sub(r"^(1000000|10000|1000|1M)(?=[A-Z])", "", s[:-4])
fp = lambda d: os.path.join(DIR, f"{d}.json")


def datas():
    return [INI + timedelta(7 * i) for i in range((FIM - INI).days // 7 + 1)]


def pagina(d, ini):
    req = urllib.request.Request(f"{API}?date={d}&start={ini}&limit={POR}&convertId=2781", headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "gzip"})
    for i in range(5):
        try:
            b = urllib.request.urlopen(req, timeout=40).read()
            return json.loads(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b).get("data") or []
        except Exception as e:
            erro = e; time.sleep(3 * (i + 1))
    raise RuntimeError(f"{d} {ini}: {erro}")


def dia(d):
    quer, out = {base(s) for s in DD.perpetuos()}, {}
    for p in range(PAGS):
        xs = pagina(d, 1 + p * POR)
        for x in xs:
            if x["symbol"].upper() in quer and x.get("quotes"):
                out.setdefault(x["symbol"].upper(), []).append([x["id"], x["quotes"][0]["price"], x.get("circulatingSupply"), x.get("totalSupply"), x["dateAdded"][:10]])
        if len(xs) < POR: break
    json.dump(out, open(fp(d), "w")); return len(out)


if __name__ == "__main__":
    os.makedirs(DIR, exist_ok=True); t0 = time.time()
    falta = [d for d in datas() if not os.path.exists(fp(d))]; print(len(falta), "datas", flush=True)
    with ThreadPoolExecutor(4) as ex:
        for i, (d, n) in enumerate(zip(falta, ex.map(dia, falta)), 1):
            if i % 40 == 0 or i == len(falta): print(i, d, n, "simbolos", f"{time.time() - t0:.0f}s", flush=True)
