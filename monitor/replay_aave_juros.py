"""
Estudo 135 (Alavancagem on-chain: APY de stablecoins na Aave v3 Ethereum -> BTC/ETH).
PRE-REGISTRADO em 12/12/2026, antes de calcular qualquer retorno. Tentativa unica.

HIPOTESE
--------
As taxas basicas (`apyBase`) de USDC e USDT na Aave v3 (Ethereum, maiores pools
de credito DeFi) medem demanda real por alavancagem on-chain (colateral cripto
para tomar stablecoins), independente do funding da Binance.
- Braco A (superaquecimento): APY >= p90 dos 180d anteriores -> VENDIDO 7d em BTC/ETH.
- Braco B (desalavancagem): APY <= p10 dos 180d anteriores -> COMPRADO 7d em BTC/ETH.

DADOS (GRATUITO, ZERO LOOKAHEAD)
--------------------------------
- DefiLlama Yields API (`yields.llama.fi/chart/{pool}`):
  * Aave v3 Ethereum USDT (`f981a304-bb6c-45b8-b0c5-fd2f515ad23a`)
  * Aave v3 Ethereum USDC (`aa70268e-4b52-42bf-a116-608b370f9501`)
  Periodo: 2023-02 a 2026-11 (~1.380 dias).
- Perpetuos `BTCUSDT` e `ETHUSDT` (klines diarios e funding real) via
  `data.binance.vision`.

OPERACAO (DECIDE -- 2 bracos, Bonferroni IC 97.5%)
--------------------------------------------------
No fechamento do dia UTC `d`: `apy(d) = media(apyBase_USDC(d), apyBase_USDT(d))`.
Percentis p10/p90 nos 180 dias anteriores `[d-180 .. d-1]` (minimo 90 dias).
- Entrada: abertura de `d + 2` (folga de 24h de publicacao, zero lookahead).
- Saida: abertura de `d + 9` (7 dias). Cooldown 7d por ativo.
- Custo: 0.18% + funding real da Binance.
- Controle de beta: compara contra TODOS os dias fora do sinal (mesmo lado, 7d).
- Bootstrap por SEMANA (BTC+ETH juntos), 5.000 reamostragens, semente 42.
- PASSA se em algum braco `liq` E `eventos - dias_fora` tiverem IC 97.5% > 0
  (minimo 30 semanas).

DESCRITIVOS (sem poder de decisao)
----------------------------------
- Horizontes 3d e 14d; BTC vs. ETH; 2023-24 vs. 2025-26; inverso (momentum de APY).
"""

import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_curva_trimestral as C
import replay_deslistagem as D
import replay_llama_fees as F

DIA_MS = 86_400_000
POOLS = (
    ("USDT", "f981a304-bb6c-45b8-b0c5-fd2f515ad23a"),
    ("USDC", "aa70268e-4b52-42bf-a116-608b370f9501"),
)
ATIVOS = ("BTCUSDT", "ETHUSDT")
CUSTO = 0.18
COOLDOWN = 7
JANELA = 180
MIN_HIST = 90


def baixar_pool(nome, pid):
    os.makedirs(C.CACHE, exist_ok=True)
    fp = os.path.join(C.CACHE, f"aave_v3_{nome}.json")
    if os.path.exists(fp):
        return {int(k): v for k, v in json.load(open(fp, encoding="utf-8")).items()}
    req = urllib.request.Request(f"https://yields.llama.fi/chart/{pid}", headers={"User-Agent": "Mozilla/5.0"})
    rows = json.loads(urllib.request.urlopen(req, timeout=30).read().decode("utf-8"))["data"]
    out = {}
    for r in rows:
        v = r.get("apyBase")
        if v is not None:
            dt = datetime.fromisoformat(r["timestamp"].replace("Z", "+00:00"))
            out[int(dt.timestamp()) // 86400] = float(v)
    json.dump(out, open(fp, "w", encoding="utf-8"))
    return out


def main():
    print("Estudo 135 — Alavancagem On-Chain: APY de Stablecoins na Aave v3 -> BTC/ETH (2023-2026)")
    C.pre_aquecer_funding()
    perp = {sym: F.klines_1d_sym(sym) for sym in ATIVOS}
    p_usdt = baixar_pool(*POOLS[0])
    p_usdc = baixar_pool(*POOLS[1])
    dias_comuns = sorted(set(p_usdt) & set(p_usdc))
    apy = {d: (p_usdt[d] + p_usdc[d]) / 2.0 for d in dias_comuns}
    print(f"Dias com APY Aave v3 (USDC+USDT): {len(apy)} "
          f"({datetime.fromtimestamp(dias_comuns[0]*86400, timezone.utc):%Y-%m-%d} .. "
          f"{datetime.fromtimestamp(dias_comuns[-1]*86400, timezone.utc):%Y-%m-%d})")

    ev_a, ev_b, ctl_a, ctl_b = [], [], [], []
    for sym in ATIVOS:
        s = perp[sym]
        ult_a = ult_b = -10**9
        for d in dias_comuns:
            hist = [apy[x] for x in range(d - JANELA, d) if x in apy]
            if len(hist) < MIN_HIST:
                continue
            val = apy[d]
            p10, p90 = C.percentil(hist, 0.10), C.percentil(hist, 0.90)
            d_in = d + 2
            if d_in not in s or (d_in + 7) not in s:
                continue

            def montar(lado):
                rec = {"sym": sym, "d": d, "d_in": d_in, "apy": round(val, 2),
                       "ano": int(datetime.fromtimestamp(d * 86400, timezone.utc).strftime("%Y"))}
                for k, dur in (("r3", 3), ("r7", 7), ("r14", 14)):
                    a, b = s.get(d_in), s.get(d_in + dur)
                    if not a or not b or a[0] <= 0:
                        rec[k] = None
                        continue
                    bruto = lado * 100.0 * (b[0] / a[0] - 1.0)
                    fund = 100.0 * D.funding(sym, d_in * DIA_MS, (d_in + dur) * DIA_MS)
                    rec[k] = bruto - CUSTO - lado * fund
                return rec

            if val >= p90:
                if d - ult_a >= COOLDOWN:
                    ult_a = d
                    ev_a.append(montar(-1))
            else:
                ctl_a.append(montar(-1))

            if val <= p10:
                if d - ult_b >= COOLDOWN:
                    ult_b = d
                    ev_b.append(montar(1))
            else:
                ctl_b.append(montar(1))

    print(f"Eventos Braco A (APY >= p90, vendido 7d): {len(ev_a)} | Braco B (APY <= p10, comprado 7d): {len(ev_b)}\n")
    passou = False
    for nome, ev, ctl in (("Braco A: APY>=p90 (vendido 7d)", ev_a, ctl_a),
                          ("Braco B: APY<=p10 (comprado 7d)", ev_b, ctl_b)):
        l1, lo1, n_sem = C.fmt(f"DECIDE {nome}", ev, "r7")
        l2, _, _ = C.fmt(f"CONTROLE dias fora ({nome[:7]})", ctl, "r7")
        l3, lo_d = C.fmt_diff(f"DECIDE {nome[:7]} - fora", ev, ctl, "r7")
        print(l1); print(l2); print(l3); print()
        if n_sem >= 30 and lo1 is not None and lo1 > 0 and lo_d is not None and lo_d > 0:
            passou = True

    print("  descritivos (IC95):")
    for nome, ev, ctl in (("A", ev_a, ctl_a), ("B", ev_b, ctl_b)):
        for k in ("r3", "r14"):
            print(C.fmt(f"{nome} {k}", ev, k, alfa=0.05)[0])
            print(C.fmt_diff(f"{nome} {k} - fora", ev, ctl, k, alfa=0.05)[0])
        for rot, fn in (("2023-2024", lambda r: r["ano"] <= 2024), ("2025-2026", lambda r: r["ano"] >= 2025),
                        ("so BTC", lambda r: r["sym"] == "BTCUSDT"), ("so ETH", lambda r: r["sym"] == "ETHUSDT")):
            sub = [r for r in ev if fn(r)]
            sub_c = [r for r in ctl if fn(r)]
            print(C.fmt(f"{nome} {rot}", sub, "r7", alfa=0.05)[0])
            print(C.fmt_diff(f"{nome} {rot} - fora", sub, sub_c, "r7", alfa=0.05)[0])

    print(f"\nDECISAO: {'PASSA' if passou else 'NAO PASSA'}")


if __name__ == "__main__":
    main()
