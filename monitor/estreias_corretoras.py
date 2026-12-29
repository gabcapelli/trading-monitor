"""
Estreias a vista de moedas que tem perpetuo na Binance (estudos 187 a 189). Guarda SO datas, nenhum preco.
- bithumb: inicio (ms) do 1o dia coreano com volume no par KRW (so moedas ainda listadas).
- bybit:   1a hora (ms) com volume do par USDT a vista (inclui removidas).
- lira:    1o arquivo mensal e 1o dia do par TRY a vista na Binance (data.binance.vision, inclui removidos).
- kraken:  hora (ms) do 1o negocio do par em dolar (so pares ainda listados). Estudo 191.
- coinone: inicio (ms) do 1o dia com volume do par KRW (so moedas ainda listadas). Estudo 191.
- okx:     hora de listagem oficial do par USDT a vista (so pares ainda listados). Estudo 191.
Uso: python estreias_corretoras.py bithumb | bybit | lira | kraken | coinone | okx     Cache: cache_anuncios/estreias_<fonte>.json
"""
import json, os, re, sys, threading, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import replay_coinbase_listagem as C
D, B, DIA, H = C.D, C.B, C.DIA, C.H
arq = lambda f: os.path.join(D.DIR_ANUNCIOS, f"estreias_{f}.json")
S3 = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?"
trava, prox = threading.Lock(), [0.0]


def get(url, texto=False, passo=0.04):
    for t in range(6):
        with trava:
            e = max(0, prox[0] - time.time()); prox[0] = max(time.time(), prox[0]) + passo
        time.sleep(e)
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "pesquisa"}), timeout=20).read()
            return r.decode() if texto else json.loads(r)
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(1 + 2 * t)
        except Exception:
            time.sleep(1 + 2 * t)
    raise RuntimeError(url)


def perps():
    """{base: primeiro dia (ms) do perp mais antigo}"""
    est = json.load(open(os.path.join(C.BL, "cache", "perps_vision.json")))["estreia"]
    out = {}
    for s, d in est.items():
        if d is not None and s.endswith("USDT"):
            b = B.base_do_ativo(s); out[b] = min(out.get(b, 9e15), d * DIA)
    return out


def bithumb(b, ini):
    to, menor = "", None
    while True:
        v = get(f"https://api.bithumb.com/v1/candles/days?market=KRW-{b}&count=200{to}")
        if not isinstance(v, list) or not v: return menor
        c = [int(datetime.fromisoformat(x["candle_date_time_utc"]).replace(tzinfo=timezone.utc).timestamp() * 1000)
             for x in v if x["candle_acc_trade_volume"] > 0]
        if c: menor = min(c + ([menor] if menor else []))
        ult = min(x["candle_date_time_utc"] for x in v)
        if len(v) < 200 or (menor and menor < ini): return menor
        to = f"&to={ult}"


def bybit(b, ini):
    u = f"https://api.bybit.com/v5/market/kline?category=spot&symbol={b}USDT"
    v = get(f"{u}&interval=D&start=1600000000000&limit=5")["result"].get("list") or []
    d = [int(x[0]) for x in v if float(x[5]) > 0]
    if not d: return None
    h = get(f"{u}&interval=60&start={min(d)}&limit=48")["result"].get("list") or []
    h = [int(x[0]) for x in h if float(x[5]) > 0]
    return min(h) if h else min(d)


def lira(b, ini):
    x = get(f"{S3}delimiter=/&prefix=data/spot/monthly/klines/{b}TRY/1d/", True, .02)
    m = sorted(re.findall(r"1d-(\d{4}-\d\d)\.zip<", x))
    if not m: return None
    x = get(f"{S3}delimiter=/&prefix=data/spot/daily/klines/{b}TRY/1d/{b}TRY-1d-{m[0]}", True, .02)
    d = sorted(re.findall(r"1d-(\d{4}-\d\d-\d\d)\.zip<", x))
    return int(datetime.fromisoformat((d[0] if d else m[0] + "-01")).replace(tzinfo=timezone.utc).timestamp() * 1000)


def kraken(par, ini):
    v = get(f"https://api.kraken.com/0/public/Trades?pair={par}&since=0&count=1", passo=1.1)
    r = [x for k, x in (v.get("result") or {}).items() if k != "last"]
    return int(r[0][0][2] * 1000) if r and r[0] else None


def coinone(b, ini):
    ts, menor = "", None
    while True:
        v = (get(f"https://api.coinone.co.kr/public/v2/chart/KRW/{b}?interval=1d&size=500{ts}", passo=.15) or {}).get("chart") or []
        c = [x["timestamp"] for x in v if float(x["target_volume"]) > 0]
        if c: menor = min(c + ([menor] if menor else []))
        if len(v) < 500 or (menor and menor < ini): return menor
        ts = f"&timestamp={min(x['timestamp'] for x in v) - 1}"


if __name__ == "__main__":
    f, P, t0 = sys.argv[1], perps(), time.time()
    out = json.load(open(arq(f))) if os.path.exists(arq(f)) else {}
    alvo = sorted(set(P) - set(out))
    fn = {"bithumb": bithumb, "bybit": bybit, "lira": lira, "kraken": kraken, "coinone": coinone, "okx": None}[f]
    if f == "okx":
        r = get("https://www.okx.com/api/v5/public/instruments?instType=SPOT")["data"]
        out = {x["baseCcy"]: int(x["listTime"]) for x in r if x["quoteCcy"] == "USDT" and x["baseCcy"] in P and x["listTime"]}; alvo = []
    if f == "coinone":
        vivos = {x["target_currency"].upper() for x in get("https://api.coinone.co.kr/public/v2/markets/KRW")["markets"]}
        alvo = [b for b in alvo if b in vivos]
    if f == "kraken":
        r = get("https://api.kraken.com/0/public/AssetPairs")["result"]
        par = {{"XBT": "BTC", "XDG": "DOGE"}.get(b, b): k for k, v in r.items() for b, q in [v["wsname"].split("/")] if q == "USD"}
        alvo = [b for b in alvo if b in par]; fn = lambda b, i: kraken(par[b], i)
    if f == "bithumb":
        vivos = {x["market"][4:] for x in get("https://api.bithumb.com/v1/market/all") if x["market"].startswith("KRW-")}
        alvo = [b for b in alvo if b in vivos]
    with ThreadPoolExecutor(12) as ex:
        for i, (b, r) in enumerate(zip(alvo, ex.map(lambda b: fn(b, P[b]), alvo)), 1):
            out[b] = r
            if i % 50 == 0: json.dump(out, open(arq(f), "w"), indent=0, sort_keys=True); print(i, "de", len(alvo), flush=True)
    json.dump(out, open(arq(f), "w"), indent=0, sort_keys=True)
    print(f, len(out), "bases,", sum(v is not None for v in out.values()), f"com data, {time.time()-t0:.0f}s")
