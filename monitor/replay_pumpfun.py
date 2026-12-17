"""
Estudo 155 -- memecoins da Solana depois da graduacao do pump.fun, so compra.
Pre-registro em claude/estudos-avulsos.md (16/12/2026), com os ajustes anotados antes de baixar preco.

Uso (de dentro de monitor/):
    python replay_pumpfun.py baixar      (assinaturas -> sorteio -> transacoes -> candles; retoma do cache)
    python replay_pumpfun.py relatorio   (so as contas, a partir do cache)
"""
import json
import math
import os
import queue
import random
import statistics as st
import sys
import threading
import time
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(AQUI, "cache_pumpfun")
RPC = "https://api.mainnet-beta.solana.com"
GT = "https://api.geckoterminal.com/api/v2/networks/solana/pools"
CONTA = "39azUYFWPz3VHgKCf3VChUwbpURdCHRxjWVowf5jUJjg"
WSOL = "So11111111111111111111111111111111111111112"
INI = int(datetime(2026, 6, 25, tzinfo=timezone.utc).timestamp())
FIM = int(datetime(2026, 12, 1, tzinfo=timezone.utc).timestamp())
META_N, SEMENTE, R0_MIN = 1500, 155, 40.0
TAM_USD, TAXA = 100.0, 0.004                     # 0.30% PumpSwap + 0.10% prioridade, por perna
MIN, H = 60, 3600
UA = {"Content-Type": "application/json", "User-Agent": "estudo-cliente/1.0", "Accept": "application/json"}


def _http(url, corpo=None, tent=8):
    for k in range(tent):
        try:
            dado = json.dumps(corpo).encode() if corpo is not None else None
            req = urllib.request.Request(url, data=dado, headers=UA, method="POST" if dado else "GET")
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {"_404": True}
            if e.code in (400, 401, 403):
                return {"_bloq": e.code}
            time.sleep(min(60, 3 * (k + 1)))
        except Exception:
            time.sleep(min(60, 3 * (k + 1)))
    return None


def rpc(metodo, params):
    for k in range(8):
        d = _http(RPC, {"jsonrpc": "2.0", "id": 1, "method": metodo, "params": params})
        if d and "result" in d:
            return d["result"]
        time.sleep(2 * (k + 1))
    return None


def jl(nome):
    p = os.path.join(CACHE, nome)
    return json.load(open(p)) if os.path.exists(p) else None


def js(nome, obj):
    p = os.path.join(CACHE, nome)
    with open(p + ".tmp", "w") as f:
        json.dump(obj, f)
    for k in range(10):
        try:
            os.replace(p + ".tmp", p)
            return
        except PermissionError:
            time.sleep(1 + k)
    raise


# ---------- etapa 1: assinaturas da conta de migracao ----------
def assinaturas():
    sigs = jl("sigs.json") or []
    antes = sigs[-1][0] if sigs else None
    if sigs and sigs[-1][1] < INI:
        return sigs
    while True:
        p = {"limit": 1000}
        if antes:
            p["before"] = antes
        r = rpc("getSignaturesForAddress", [CONTA, p])
        if not r:
            break
        for x in r:
            if x.get("blockTime"):
                sigs.append([x["signature"], x["blockTime"], x.get("err") is None])
        antes = r[-1]["signature"]
        if len(sigs) % 20000 < 1000:
            js("sigs.json", sigs)
            print(f"  assinaturas: {len(sigs)} ate {datetime.fromtimestamp(sigs[-1][1], timezone.utc):%Y-%m-%d}", flush=True)
        if sigs[-1][1] < INI or len(r) < 1000:
            break
    js("sigs.json", sigs)
    return sigs


# ---------- etapa 2: transacao -> graduacao ----------
def parse_tx(t):
    logs = t["meta"].get("logMessages") or []
    if not any("Instruction: Migrate" in l for l in logs):
        return {"tipo": "nao_migracao"}
    post = t["meta"]["postTokenBalances"]
    dono = defaultdict(dict)
    for b in post:
        a = b["uiTokenAmount"].get("uiAmountString")
        if b.get("owner") and a is not None:
            dono[b["owner"]][b["mint"]] = float(a)
    cand = [(ms[WSOL], o) for o, ms in dono.items() if WSOL in ms and len(ms) >= 2]
    if not cand:
        return {"tipo": "par_outro_token"}
    r0, pool = max(cand)
    tok = [(v, m) for m, v in dono[pool].items() if m != WSOL]
    if not tok:
        return {"tipo": "par_outro_token"}
    q0, mint = max(tok)
    if r0 < R0_MIN:
        return {"tipo": "pool_pequeno", "r0": r0}
    return {"tipo": "ok", "pool": pool, "mint": mint, "r0": r0, "q0": q0, "t0": t["blockTime"]}


# ---------- etapa 3: candles ----------
def candles(pool, t0):
    """Uma consulta por token: candles de 5 min das primeiras 72 h (limite real da API gratis)."""
    url = f"{GT}/{pool}/ohlcv/minute?aggregate=5&before_timestamp={t0 + 72 * H + 10 * MIN}&limit=1000&currency=token&token=base"
    d = _http(url)
    time.sleep(3.5)
    if d is None:
        return None
    if d.get("_bloq"):
        return {"bloqueado": d["_bloq"]}
    if d.get("_404"):
        return {"m5": []}
    lst = d.get("data", {}).get("attributes", {}).get("ohlcv_list", [])
    return {"m5": sorted([x for x in lst if x[0] >= t0 - 5 * MIN]),
            "base": d.get("meta", {}).get("base", {}).get("address")}


def baixar():
    os.makedirs(CACHE, exist_ok=True)
    sigs = assinaturas()
    ok = [s for s in sigs if s[2] and INI <= s[1] < FIM]
    print(f"{len(sigs)} assinaturas; {len(ok)} bem-sucedidas no periodo", flush=True)
    ordem = ok[:]
    random.Random(SEMENTE).shuffle(ordem)
    grad = jl("grad.json") or {}                          # sig -> parse
    cand = jl("candles.json") or {}                       # sig -> candles
    fila = queue.Queue(maxsize=200)
    fim_tx = threading.Event()

    def produtor():
        validas = [s for s, g in grad.items() if g["tipo"] == "ok" and INI <= g["t0"] < FIM]
        for s in validas:
            if s not in cand:
                fila.put(s)
        n_ok = len(validas)
        for sig, _, _ in ordem:
            if n_ok >= META_N:
                break
            if sig in grad:
                continue
            t = rpc("getTransaction", [sig, {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 1}])
            if t is None:
                grad[sig] = {"tipo": "sem_tx"}
                continue
            g = parse_tx(t)
            grad[sig] = g
            if g["tipo"] == "ok" and INI <= g["t0"] < FIM:
                n_ok += 1
                fila.put(sig)
            if len(grad) % 100 == 0:
                js("grad.json", grad)
            time.sleep(0.25)
        js("grad.json", grad)
        fim_tx.set()

    th = threading.Thread(target=produtor, daemon=True)
    th.start()
    t_ini, feitos = time.time(), 0
    while not (fim_tx.is_set() and fila.empty()):
        try:
            sig = fila.get(timeout=5)
        except queue.Empty:
            continue
        g = grad[sig]
        c = candles(g["pool"], g["t0"])
        if c is None:
            continue
        cand[sig] = c
        feitos += 1
        if feitos % 50 == 0:
            js("candles.json", cand)
            n_ok = sum(1 for x in grad.values() if x["tipo"] == "ok" and INI <= x["t0"] < FIM)
            print(f"  graduacoes validas {n_ok} | candles {len(cand)} | {time.time()-t_ini:.0f}s", flush=True)
    js("candles.json", cand)
    js("grad.json", grad)
    print(f"FIM do download: {len(cand)} tokens com candles", flush=True)


# ---------- contas ----------
def solusd():
    p = os.path.join(CACHE, "solusdt_1h.json")
    if os.path.exists(p):
        return {int(k): v for k, v in json.load(open(p)).items()}
    out, t = {}, (INI - 2 * 86400) * 1000
    while t < (FIM + 5 * 86400) * 1000:
        d = _http(f"https://api.binance.com/api/v3/klines?symbol=SOLUSDT&interval=1h&startTime={t}&limit=1000")
        if not d:
            break
        for k in d:
            out[int(k[0]) // 1000] = float(k[1])
        t = int(d[-1][0]) + 3_600_000
    json.dump(out, open(p, "w"))
    return out


def preco(cs, t, passo):
    """Ultimo preco negociado antes de t (fechamento do ultimo candle que terminou ate t)."""
    p = None
    for x in cs:
        if x[0] + passo <= t:
            p = x[4]
        else:
            break
    return p


def trade(g, c, t_ent, t_sai, sol, tam_usd=TAM_USD):
    m5 = c["m5"]
    pe = preco(m5, t_ent, 5 * MIN)
    ps = preco(m5, t_sai, 5 * MIN)
    if not pe or not ps:
        return None
    pmig = g["r0"] / g["q0"]
    se = sol.get(t_ent // H * H)
    ss = sol.get(t_sai // H * H)
    if not se or not ss:
        return None
    x = tam_usd / se * (1 - TAXA)                         # SOL que entra no pool
    re = g["r0"] * math.sqrt(pe / pmig)
    q = (re / pe) * x / (re + x)                          # tokens recebidos
    rs = g["r0"] * math.sqrt(ps / pmig)
    ts_ = rs / ps
    out = rs * q / (ts_ + q) * (1 - TAXA)                 # SOL recebido
    r_sol = out / (tam_usd / se) - 1
    r_q = ss / se - 1
    liq = 100 * ((1 + r_sol) * (1 + r_q) - 1)
    return {"ent": t_ent, "liq": liq, "exc": liq - 100 * r_q, "bruto": 100 * (ps / pe - 1)}


def boot(xs, chave, conf):
    dia = defaultdict(list)
    for x in xs:
        dia[x["ent"] // 86400].append(x[chave])
    bl = list(dia.values())
    if len(bl) < 5:
        return None
    rng, ms = random.Random(42), []
    for _ in range(4000):
        s = k = 0
        for _ in bl:
            b = bl[rng.randrange(len(bl))]
            s += sum(b)
            k += len(b)
        ms.append(s / k)
    ms.sort()
    a = (1 - conf) / 2
    return sum(x[chave] for x in xs) / len(xs), ms[int(a * len(ms))], ms[int((1 - a) * len(ms)) - 1], len(xs)


def relatorio():
    grad, cand, sol = jl("grad.json"), jl("candles.json"), solusd()
    tipos = defaultdict(int)
    for g in [x for x in grad.values() if x.get("t0", INI) >= INI]:
        tipos[g["tipo"]] += 1
    print("Transacoes abertas por tipo:", dict(tipos))
    validas = {s: g for s, g in grad.items() if g["tipo"] == "ok" and INI <= g["t0"] < FIM}
    bloq = sum(1 for s in validas if cand.get(s, {}).get("bloqueado"))
    print(f"Bloqueados pelo limite de 180 dias da API: {bloq}")
    falta = [s for s in validas if s not in cand or not cand[s].get("m5")]
    print(f"Graduacoes validas {len(validas)} | sem candle {len(falta)} ({len(falta)/max(1,len(validas)):.1%})")
    print(f"R0 medio {st.mean(g['r0'] for g in validas.values()):.1f} SOL")
    if len(falta) > 0.10 * len(validas):
        print("DECISAO: INCONCLUSIVO (faltas > 10%)")
    regras = {"A": lambda g, c: g["t0"] + 5 * MIN,
              "B": lambda g, c: (g["t0"] + 6 * H) if (preco(c["m5"], g["t0"] + 6 * H, 5 * MIN) or 0) >= c["m5"][0][1] else None,
              "C": lambda g, c: (g["t0"] + H) if (preco(c["m5"], g["t0"] + H, 5 * MIN) or 0) >= 2 * c["m5"][0][1] else None}
    corte = int(datetime(2026, 9, 1, tzinfo=timezone.utc).timestamp())
    conf = 1 - 0.05 / 3
    passou = []
    for nome, fn in regras.items():
        res = defaultdict(list)
        for s, g in validas.items():
            c = cand.get(s)
            if not c or not c.get("m5"):
                continue
            te = fn(g, c)
            if te is None:
                continue
            for rot, dur, tam in (("24h", 24 * H, 100), ("4h", 4 * H, 100), ("72h", 72 * H, 100),
                                  ("24h_50", 24 * H, 50), ("24h_200", 24 * H, 200)):
                y = trade(g, c, te, te + dur, sol, tam)
                if y:
                    res[rot].append(y)
        xs = res["24h"]
        if len(xs) < 2:
            print(f"\n{nome}: sem trades")
            continue
        bl, be = boot(xs, "liq", conf), boot(xs, "exc", conf)
        a1 = [x["liq"] for x in xs if x["ent"] < corte]
        a2 = [x["liq"] for x in xs if x["ent"] >= corte]
        srt = sorted(x["liq"] for x in xs)
        sem_top = srt[:len(srt) - max(1, len(srt) // 100)]
        m = lambda v: sum(v) / len(v) if v else float("nan")
        print(f"\n=== Regra {nome} (24h, US$ 100) n={len(xs)}")
        print(f"  liquido {bl[0]:+.2f}%  IC98.3 [{bl[1]:+.2f}, {bl[2]:+.2f}] | mediana {st.median(srt):+.2f}%")
        print(f"  excesso sobre SOL {be[0]:+.2f}%  IC98.3 [{be[1]:+.2f}, {be[2]:+.2f}]")
        print(f"  jun-ago {m(a1):+.2f}% (n={len(a1)}) | set-nov {m(a2):+.2f}% (n={len(a2)}) | sem 1% melhores {m(sem_top):+.2f}%")
        print(f"  bruto medio {m([x['bruto'] for x in xs]):+.2f}% | perdem >50%: {sum(v < -50 for v in srt)/len(srt):.0%}")
        for rot in ("4h", "72h", "24h_50", "24h_200"):
            v = [x["liq"] for x in res[rot]]
            if v:
                print(f"  {rot:>8}: media {m(v):+.2f}% mediana {st.median(v):+.2f}% (n={len(v)})")
        ok = len(xs) >= 300 and bl[1] > 0 and be[1] > 0 and m(a1) > 0 and m(a2) > 0 and m(sem_top) > 0
        print(f"  -> {'PASSA' if ok else 'NAO PASSA'}")
        if ok:
            passou.append(nome)
    abaixo = []
    for s, g in validas.items():
        c = cand.get(s)
        if c and c.get("m5") and c.get("m5"):
            p = preco(c["m5"], g["t0"] + 24 * H, 5 * MIN)
            if p:
                abaixo.append(p < c["m5"][0][1])
    if abaixo:
        print(f"\nTokens abaixo de P0 depois de 24h: {sum(abaixo)/len(abaixo):.0%} (n={len(abaixo)})")
    falhou = len(falta) > 0.10 * len(validas)
    print(f"\nDECISAO: {'INCONCLUSIVO' if falhou else ('PASSA: ' + ', '.join(passou) if passou else 'NAO PASSA')}")


if __name__ == "__main__":
    {"baixar": baixar, "relatorio": relatorio}[sys.argv[1]]()
