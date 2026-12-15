"""
Estudo 151 (cascatas de liquidacao). PRE-REGISTRADO em 15/12/2026, antes de
calcular qualquer retorno. Tentativa unica.

HIPOTESE
--------
Liquidacao e ordem forcada a mercado. Numa hora de liquidacao extrema de
comprados (o preco caiu e derrubou alavancados), a venda forcada empurra o
preco abaixo do justo e ele volta nas horas seguintes; o simetrico vale para
liquidacao extrema de vendidos.

DADOS
-----
- Liquidacoes individuais da Binance Futures (CryptoHFTData, gratis, chave em
  arquivo local fora do repo), de 2025-06-28 a 2026-12-14. A Binance publica no
  maximo 1 liquidacao por simbolo por segundo: os totais sao um piso (a
  comparacao e sempre com o proprio historico do simbolo).
- Universo: os 50 perpetuos USDT com maior volume em dolar em JULHO DE 2025
  (candles diarios do data.binance.vision, antes de qualquer sinal; inclui os
  que deixaram de existir depois).
- Candles de 1h e funding real (data.binance.vision).

SINAL
-----
Por simbolo e hora h: LONG_LIQ(h) = soma de quantidade x preco medio das
liquidacoes SELL (comprados liquidados); SHORT_LIQ(h) = o mesmo das BUY.
Hora sem arquivo = 0. Sinal na hora h se LONG_LIQ(h) (ou SHORT_LIQ(h)):
  - for maior que o percentil 99 das 720 horas anteriores (30 dias) do mesmo
    lado e simbolo, E
  - for >= US$ 250 mil.
Comprados liquidados -> COMPRA; vendidos liquidados -> VENDE. Se os dois lados
disparam na mesma hora, nao entra. Depois de um trade no simbolo, ignora sinais
dele ate a saida. Sinais a partir de 2025-07-28 (depois de 30 dias de historico).

BRACOS (Bonferroni, IC 97.5%)
-----------------------------
- A (sem latencia): entra na abertura da hora h+1 (exige ouvir liquidacoes em
  tempo real), sai 24h depois.
- B (1h de latencia, como o resto do projeto): entra na abertura da hora h+2,
  sai 24h depois.
- Custo 0.15% ida e volta; funding real descontado.
- Placebo: o mesmo simbolo, mesmo lado, mesma hora de entrada 7 dias antes.
  Excesso = liq do evento - liq do placebo.
- Bootstrap agrupado por DIA do sinal (cascatas acontecem em varias moedas no
  mesmo dia), 5.000, semente 42.
- PASSA se em algum braco `liq` E `excesso` tiverem IC 97.5% > 0 (minimo de
  100 trades).

DESCRITIVOS
-----------
Comprados liquidados x vendidos liquidados; BTC/ETH x demais; saidas de 4h e
12h; metades (ate 2026-03 x depois); tamanho do evento (percentil 99-99.9 x
acima).
"""
import json, os, random, sys, time, concurrent.futures as cf, re, io, urllib.request, urllib.error
from collections import defaultdict
from datetime import datetime, timezone, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_deslistagem as D

AQUI = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(AQUI, "cache_liq")
H = 3600 * 1000
INI = datetime(2025, 6, 28, tzinfo=timezone.utc)
FIM = datetime(2026, 12, 15, tzinfo=timezone.utc)
SINAL_INI = datetime(2025, 7, 28, tzinfo=timezone.utc)
N_UNIV, PCT, MIN_USD, JAN, HOLD = 50, 0.99, 250_000, 720, 24
CUSTO, N_BOOT, SEED, ALFA = 0.15, 5000, 42, 0.025
ARQ_CHAVE = os.environ.get("CHD_ARQ", "C:/Users/Gabriel/Desktop/cryptohftdata.txt")


def chave():
    t = open(ARQ_CHAVE, encoding="utf-8-sig").read()
    return re.findall(r"[A-Za-z0-9_\-\.]{20,}", t)[-1]


def universo():
    fp = os.path.join(CACHE, "universo.json")
    if os.path.exists(fp):
        return json.load(open(fp))
    import xml.etree.ElementTree as ET
    syms, marker = [], ""
    while True:
        u = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?delimiter=/&prefix=data/futures/um/monthly/klines/" + (f"&marker={marker}" if marker else "")
        x = urllib.request.urlopen(u, timeout=60).read().decode()
        ps = re.findall(r"<Prefix>data/futures/um/monthly/klines/([^/<]+)/</Prefix>", x)
        syms += ps
        if "<IsTruncated>true" not in x:
            break
        marker = "data/futures/um/monthly/klines/" + ps[-1] + "/"
    syms = [s for s in syms if s.endswith("USDT") and s.isascii()]
    vol = {}

    def v(s):
        raw = D._get(f"{D.VISION}/futures/um/monthly/klines/{s}/1d/{s}-1d-2025-07.zip")
        return s, (sum(float(r[7]) for r in D._csv_zip(raw)) if raw else 0.0)
    with cf.ThreadPoolExecutor(16) as ex:
        for s, q in ex.map(v, syms):
            vol[s] = q
    top = sorted(vol, key=vol.get, reverse=True)[:N_UNIV]
    os.makedirs(CACHE, exist_ok=True)
    json.dump(top, open(fp, "w"))
    return top


def baixar(sym, k):
    """{hora_ms: [long_usd, short_usd]} so das horas com liquidacao."""
    import pandas as pd
    fp = os.path.join(CACHE, f"{sym}.json")
    if os.path.exists(fp):
        return {int(a): b for a, b in json.load(open(fp)).items()}
    out = {}

    def uma(h):
        d = INI + timedelta(hours=h)
        url = f"https://api.cryptohftdata.com/v1/download?file=binance_futures/{d:%Y-%m-%d}/{d:%H}/{sym}_liquidations.parquet"
        for t in range(6):
            try:
                req = urllib.request.Request(url, headers={"X-API-Key": k, "User-Agent": "research-script"})
                raw = urllib.request.urlopen(req, timeout=60).read()
                if raw[:4] == b"\x28\xb5\x2f\xfd":  # zstd por fora do parquet
                    import zstandard
                    raw = zstandard.ZstdDecompressor().decompressobj().decompress(raw)
                df = pd.read_parquet(io.BytesIO(raw))
                usd = df["filled_quantity"].astype(float) * df["average_price"].astype(float)
                return int(d.timestamp() * 1000), [float(usd[df["side"] == "SELL"].sum()), float(usd[df["side"] == "BUY"].sum())]
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    return None
                time.sleep(2 + 3 * t)
            except Exception:
                time.sleep(2 + 3 * t)
        raise RuntimeError("falhou " + url)
    n = int((FIM - INI).total_seconds() // 3600)
    with cf.ThreadPoolExecutor(24) as ex:
        for r in ex.map(uma, range(n)):
            if r:
                out[r[0]] = r[1]
    json.dump(out, open(fp, "w"))
    return out


def boot(regs, ch):
    pd_ = defaultdict(list)
    for r in regs:
        pd_[r["dia"]].append(r[ch])
    bl = list(pd_.values())
    rng = random.Random(SEED)
    ms = []
    for _ in range(N_BOOT):
        am = [x for b in (rng.choice(bl) for _ in bl) for x in b]
        ms.append(sum(am) / len(am))
    ms.sort()
    xs = [r[ch] for r in regs]
    return sum(xs) / len(xs), ms[int(ALFA / 2 * N_BOOT)], ms[int((1 - ALFA / 2) * N_BOOT) - 1], len(xs), len(bl)


def lin(rot, regs, ch):
    if len(regs) < 3:
        return f"  {rot:<38} (insuficiente: n={len(regs)})"
    m, lo, hi, n, nd = boot(regs, ch)
    return f"  {rot:<38} n={n:>4} ({nd:>3} dias) media {m:+6.2f}% IC97.5 [{lo:+6.2f}, {hi:+6.2f}] positivos {sum(r[ch] > 0 for r in regs)}/{n}"


def main(argv):
    os.makedirs(CACHE, exist_ok=True)
    univ = universo()
    print(f"universo ({len(univ)}): {' '.join(univ)}")
    k = chave()
    liq = {}
    for i, s in enumerate(univ):
        t = time.time()
        liq[s] = baixar(s, k)
        print(f"  {i+1}/{len(univ)} {s}: {len(liq[s])} horas com liquidacao ({time.time()-t:.0f}s)", flush=True)
    if "--baixar" in argv:
        return
    ms0, ms1 = int(INI.timestamp() * 1000), int(FIM.timestamp() * 1000) + 3 * 86400 * 1000
    hs = list(range(ms0, int(FIM.timestamp() * 1000), H))
    trades = {"A": [], "B": []}
    for s in univ:
        k1 = D.klines("futures/um", s, ms0, ms1)
        if not k1:
            continue
        L = liq[s]
        serie = [L.get(h, [0.0, 0.0]) for h in hs]

        def ret(ent, horas, lado):
            sai = ent + horas * H
            if ent not in k1 or sai not in k1:
                return None
            return lado * 100 * (k1[sai][0] / k1[ent][0] - 1) - lado * 100 * D.funding(s, ent, sai) - CUSTO
        for braco, lat in (("A", 1), ("B", 2)):
            livre = 0
            for i in range(JAN, len(hs)):
                h = hs[i]
                if h < SINAL_INI.timestamp() * 1000 or h < livre:
                    continue
                disp = []
                for lado_idx, lado in ((0, 1), (1, -1)):
                    x = serie[i][lado_idx]
                    if x < MIN_USD:
                        continue
                    hist = sorted(v[lado_idx] for v in serie[i - JAN:i])
                    p99 = hist[int(PCT * JAN) - 1]
                    if x > p99:
                        disp.append((lado, x, x > hist[int(0.999 * JAN) - 1]))
                if len(disp) != 1:
                    continue
                lado, x, extremo = disp[0]
                ent = h + lat * H
                r24, r4, r12 = ret(ent, 24, lado), ret(ent, 4, lado), ret(ent, 12, lado)
                pl = ret(ent - 7 * 86400 * 1000, 24, lado)
                if r24 is None or pl is None:
                    continue
                trades[braco].append({"dia": datetime.fromtimestamp(h / 1000, timezone.utc).strftime("%Y-%m-%d"),
                                      "s": s, "lado": lado, "liq": r24, "exc": r24 - pl, "r4": r4, "r12": r12,
                                      "ext": extremo, "h": h})
                livre = ent + HOLD * H
    print("\n=== ESTUDO 151: cascata de liquidacao, contra o movimento, 24h ===")
    passa = False
    for b, nome in (("A", "A sem latencia (h+1)"), ("B", "B 1h de latencia (h+2)")):
        T = trades[b]
        print(f"-- braco {nome}")
        print(lin("liquido (DECIDE)", T, "liq"))
        print(lin("excesso sobre placebo -7d (DECIDE)", T, "exc"))
        if len(T) >= 100:
            _, lo, _, _, _ = boot(T, "liq")
            _, lo2, _, _, _ = boot(T, "exc")
            passa = passa or (lo > 0 and lo2 > 0)
        print(lin("descr. comprados liquidados -> compra", [t for t in T if t["lado"] > 0], "liq"))
        print(lin("descr. vendidos liquidados -> venda", [t for t in T if t["lado"] < 0], "liq"))
        print(lin("descr. BTC/ETH", [t for t in T if t["s"] in ("BTCUSDT", "ETHUSDT")], "liq"))
        print(lin("descr. demais", [t for t in T if t["s"] not in ("BTCUSDT", "ETHUSDT")], "liq"))
        print(lin("descr. saida 4h", [t for t in T if t["r4"] is not None], "r4"))
        print(lin("descr. saida 12h", [t for t in T if t["r12"] is not None], "r12"))
        print(lin("descr. ate 2026-03", [t for t in T if t["dia"] < "2026-04"], "liq"))
        print(lin("descr. 2026-04 em diante", [t for t in T if t["dia"] >= "2026-04"], "liq"))
        print(lin("descr. acima do p99.9", [t for t in T if t["ext"]], "liq"))
    print(f"\nRESULTADO 151: {'PASSA' if passa else 'NAO PASSA'}")


if __name__ == "__main__":
    main(sys.argv[1:])
