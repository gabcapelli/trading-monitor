"""
Estreias na Coinbase Exchange (estudo 166): primeira hora negociada de cada ativo, qualquer par.
Guarda SO o horario da primeira vela (nenhum preco). Cache: cache_anuncios/coinbase_estreias.json.
Um pedido por vez (limite publico ~10/s), com pausa e nova tentativa no 429.

Uso: python coinbase_estreias.py
"""
import importlib.util, json, os, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import replay_deslistagem as D

BL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "binance-listings")
sp = importlib.util.spec_from_file_location("bl_estudo", os.path.join(BL, "estudo.py"))
B = importlib.util.module_from_spec(sp); sp.loader.exec_module(B)
API = "https://api.exchange.coinbase.com"
SAIDA = os.path.join(D.DIR_ANUNCIOS, "coinbase_estreias.json")
CORTE = 1583020800                                         # 2020-03-01: antes disso so importa "antes"


def get(url):
    for t in range(8):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "pesquisa"})
            return json.load(urllib.request.urlopen(req, timeout=30))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(2 + 3 * t)
        except Exception:
            time.sleep(2 + 3 * t)
    raise RuntimeError(url)


def iso(t):
    return datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def primeira(prod):
    """horario (s) da primeira vela de 1h do produto, ou None"""
    # A API devolve velas de ENCHIMENTO (volume zero, preco parado) antes da abertura real:
    # so conta vela com volume > 0 (erro da 1a rodada do 166, corrigido em 21/12).
    agora, t = int(time.time()), CORTE
    v = get(f"{API}/products/{prod}/candles?granularity=86400&start={iso(CORTE - 299 * 86400)}&end={iso(CORTE)}")
    time.sleep(0.15)
    v = [r for r in (v or []) if r[5] > 0]
    if v:                                   # ja negociava antes de 03/2020: basta saber que e "antes"
        return min(r[0] for r in v)
    while t < agora:
        fim = min(t + 300 * 86400, agora)
        v = get(f"{API}/products/{prod}/candles?granularity=86400&start={iso(t)}&end={iso(fim)}")
        time.sleep(0.15)
        v = [r for r in (v or []) if r[5] > 0]
        if v:
            dia = min(r[0] for r in v)
            for a in (dia - 86400, dia + 2 * 86400):          # 2 janelas de 72h (300 velas no maximo)
                h = get(f"{API}/products/{prod}/candles?granularity=3600&start={iso(a)}&end={iso(a + 3 * 86400)}")
                time.sleep(0.15)
                # vela "fantasma" a meia-noite (agrega o dia, cercada de volume zero): exige que a
                # hora seguinte tambem tenha volume (2o erro da 1a rodada do 166)
                vol = {r[0]: r[5] for r in (h or [])}
                h = [t for t in sorted(vol) if vol[t] > 0 and vol.get(t + 3600, 0) > 0]
                if h:
                    return h[0]
            return dia
        t = fim
    return None


def main():
    est = json.load(open(os.path.join(BL, "cache", "perps_vision.json")))["estreia"]
    bases = {B.base_do_ativo(s) for s, d in est.items() if d is not None}
    prods = get(f"{API}/products")
    alvo = sorted(p["id"] for p in prods if p["base_currency"] in bases)
    out = json.load(open(SAIDA)) if os.path.exists(SAIDA) else {}
    print(len(prods), "produtos;", len(alvo), "com perp na Binance;", len(out), "ja no cache", flush=True)
    t0 = time.time()
    falta = [p for p in alvo if p not in out
             or (out[p] and out[p] >= CORTE and out[p] % 86400 == 0 and "--meia-noite" in sys.argv)]
    with ThreadPoolExecutor(2) as ex:                     # 2 de cada vez, ~6 pedidos/s (limite 10/s)
        for i, (p, t) in enumerate(zip(falta, ex.map(primeira, falta)), 1):
            out[p] = t
            if i % 25 == 0 or i == len(falta):
                json.dump(out, open(SAIDA, "w"), indent=0)
                print(i, "de", len(falta), f"{time.time()-t0:.0f}s", flush=True)
    json.dump(out, open(SAIDA, "w"), indent=0)


if __name__ == "__main__":
    main()
