"""
Estudo 111 (abertura na Binance x pre-mercado da Hyperliquid). PRE-REGISTRADO
em 06/12/2026, antes de olhar qualquer preco. Tentativa unica.

Hipotese: a Hyperliquid lista "hyperps" (perpetuos de pre-mercado) dias ou
semanas antes do lancamento do token. Esse preco e uma estimativa negociada do
valor. Quando o perpetuo da Binance abre MUITO acima dele, a diferenca e
euforia de abertura (varejo da Binance) e tende a devolver.

EVENTOS
- Universo da Hyperliquid (meta, inclusive deslistados). Nome kX -> 1000X.
- Inicio HL = primeira vela diaria da Hyperliquid.
- Abertura Binance (t0) = primeira hora com volume do perpetuo USDT-M
  XUSDT/1000XUSDT da Binance (data.binance.vision).
- Evento se a HL comecou >= 3 dias antes de t0 e t0 <= inicio HL + 120 dias.
- P_pre = abertura da vela de 4h da HL que contem t0 - 24h.
- gap = abertura do perp da Binance em t0 + 1h / P_pre - 1.

OPERACAO (perp da Binance, VENDIDO, sem stop) -- so eventos com gap >= +20%
- Entrada: abertura de t0 + 1h. Saida: entrada + 7 dias.
- `liq` (decide) = -retorno - 0.18% + funding recebido (real).
- `excesso` (decide) = -retorno - (vender a cesta de 20 majors no mesmo intervalo).
- Bootstrap por evento, IC95. PASSA se `liq` E `excesso` com IC95 > 0.
  Menos de 30 eventos com gap >= 20%: SEM AMOSTRA.
- DESCRITIVOS: todos os eventos (sem limiar); gap < 0 (abriu abaixo);
  saida 3d; distribuicao do gap.
"""

import json
import os
import time
import urllib.request

import replay_deslistagem as D
from replay_airdrop_listagem import linha

H, DIA = 3_600_000, 86_400_000
CUSTO, LIMIAR = 0.18, 20.0
HL = "https://api.hyperliquid.xyz/info"
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_hl", "velas4h")


def post(b):
    for i in range(4):
        try:
            r = urllib.request.Request(HL, data=json.dumps(b).encode(), headers={"Content-Type": "application/json"})
            return json.loads(urllib.request.urlopen(r, timeout=30).read())
        except Exception:
            time.sleep(3 + 5 * i)
    return None


def velas(coin):
    os.makedirs(CACHE, exist_ok=True)
    fp = os.path.join(CACHE, coin + ".json")
    if os.path.exists(fp):
        return json.load(open(fp))
    c = post({"type": "candleSnapshot", "req": {"coin": coin, "interval": "4h", "startTime": 0,
                                                "endTime": int(time.time() * 1000)}}) or []
    v = [[x["t"], float(x["o"])] for x in c]
    json.dump(v, open(fp, "w"))
    time.sleep(0.3)
    return v


def abertura_binance(tk, desde):
    for sym in (f"{tk}USDT", f"1000{tk}USDT"):
        meses = D.meses_disponiveis("futures/um", sym)
        if not meses:
            continue
        s = D.klines("futures/um", sym, desde - 2 * DIA, desde + 125 * DIA)
        hs = sorted(k for k, v in s.items() if v[4] > 0)
        if hs:
            return sym, hs[0], s
    return None, None, None


def main():
    uni = post({"type": "meta"})["universe"]
    cache, ev = {}, []
    for u in uni:
        coin = u["name"]
        tk = "1000" + coin[1:] if coin.startswith("k") and coin[1:].isupper() else coin
        v = velas(coin)
        if not v:
            continue
        ini = v[0][0]
        if ini < 1704067200000:          # historico da HL anterior a 2024 nao e pre-mercado
            continue
        sym, t0, s = abertura_binance(tk.replace("1000", "") if tk.startswith("1000") else tk, ini)
        if not sym or not (ini + 3 * DIA <= t0 <= ini + 120 * DIA):
            continue
        alvo = t0 - 24 * H
        pre = [o for t, o in v if t <= alvo]
        if not pre:
            continue
        ti = t0 + H
        a = D.abertura(s, ti)
        if not a:
            continue
        r = {"coin": coin, "sym": sym, "t0": t0, "gap": 100 * (a / pre[-1] - 1)}
        for nome, dias in (("p", 7), ("d3", 3)):
            b = D.abertura(s, ti + dias * DIA)
            if not b:
                r[nome] = r[nome + "_exc"] = None
                continue
            bruto = -100 * (b / a - 1)
            c = D.cesta(ti, ti + dias * DIA, cache)
            r[nome] = bruto - CUSTO + 100 * D.funding(sym, ti, ti + dias * DIA)
            r[nome + "_exc"] = None if c is None else bruto - c
        ev.append(r)
    ev = [e for e in ev if e["p"] is not None]
    sel = [e for e in ev if e["gap"] >= LIMIAR]
    gs = sorted(e["gap"] for e in ev)
    print(f"Eventos com pre-mercado na HL: {len(ev)}; gap >= {LIMIAR:.0f}%: {len(sel)}")
    if gs:
        print(f"gap: mediana {gs[len(gs)//2]:+.1f}% p25 {gs[len(gs)//4]:+.1f}% p75 {gs[3*len(gs)//4]:+.1f}%\n")
    l1, lo1 = linha("DECIDE liq (gap>=20%, vendido 7d)", [e["p"] for e in sel])
    l2, lo2 = linha("DECIDE excesso vs cesta", [e["p_exc"] for e in sel])
    print(l1); print(l2)
    print("\n  descritivos:")
    print(linha("liq todos", [e["p"] for e in ev])[0])
    print(linha("exc todos", [e["p_exc"] for e in ev])[0])
    neg = [e for e in ev if e["gap"] < 0]
    print(linha("liq gap<0", [e["p"] for e in neg])[0])
    print(linha("liq gap>=20 saida 3d", [e["d3"] for e in sel])[0])
    if len(sel) < 30:
        print("\nDECISAO: SEM AMOSTRA")
    else:
        print(f"\nDECISAO: {'PASSA' if lo1 and lo2 and lo1 > 0 and lo2 > 0 else 'NAO PASSA'}")
    json.dump(ev, open(os.path.join(D.DIR_ANUNCIOS, "estudo111_trades.json"), "w"))


if __name__ == "__main__":
    main()
