"""
Estudo 134 (Panico de volatilidade implicita -- picos de DVOL na Deribit em BTC/ETH).
PRE-REGISTRADO em 12/12/2026, antes de calcular qualquer retorno. Tentativa unica.

HIPOTESE
--------
Os estudos 42 e 105 venderam opcoes/volatilidade. Aqui testamos o indice DVOL
da Deribit (volatilidade implicita de 30 dias, equivalente cripto do VIX) como
sinal direcional contrarian no perpetuo: picos agudos de DVOL (>= 1.25x a media
dos 20 dias anteriores) sinalizam panico institucional e compra forcada de
protecao, tendendo a marcar fundos locais de curto prazo.

DADOS (GRATUITO, ZERO LOOKAHEAD)
--------------------------------
- DVOL diario oficial da Deribit (`public/get_volatility_index_data`, BTC e ETH,
  2021-03-24 a 2026-11-30).
- Perpetuos `BTCUSDT` e `ETHUSDT` (klines diarios e funding real) via
  `data.binance.vision`.

REGRA (DECIDE -- COMPRADO 7d, sem stop)
---------------------------------------
No fechamento do dia UTC `d`, para cada ativo (BTC, ETH):
- `ratio_dvol = dvol_close(d) / media(dvol_close[d-20 .. d-1]) >= 1.25`.
- Entrada: abertura de `d + 1` (00:00 UTC), COMPRADO no perpetuo.
- Saida: abertura de `d + 8` (7 dias). Cooldown de 7 dias por ativo.
- Custo: 0.18% ida+volta + funding real da Binance em `[d+1, d+8)`.
- Controle de beta obrigatorio: compara contra TODOS os dias fora do sinal no
  mesmo periodo (comprado 7d, com custo e funding).
- Bootstrap agrupado por SEMANA de entrada (BTC e ETH juntos na semana),
  5.000 reamostragens, semente 42, IC95.
- PASSA se `liq` E `eventos - dias_fora` tiverem IC95 inteiro > 0
  (minimo 30 eventos; < 30 -> SEM AMOSTRA).

DESCRITIVOS (sem poder de decisao)
----------------------------------
- Recorte "panico baixista" (preco caiu nos 3d anteriores) vs. "pico em rali";
  1a metade (2021-2023) vs. 2a metade (2024-2026); BTC vs. ETH; horizontes 3d
  e 14d; limiares 1.20 e 1.35; espelho complacencia (DVOL <= p10 de 180d,
  vendido 7d).
"""

import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_curva_trimestral as C
import replay_deslistagem as D
import replay_llama_fees as F

DIA_MS = 86_400_000
ATIVOS = (("BTC", "BTCUSDT"), ("ETH", "ETHUSDT"))
CUSTO = 0.18
RATIO_ALVO = 1.25
COOLDOWN = 7
MIN_EVENTOS = 30


def baixar_dvol(cur):
    """Baixa serie diaria completa do DVOL da Deribit (2021-03 a 2026-11) paginando."""
    os.makedirs(C.CACHE, exist_ok=True)
    fp = os.path.join(C.CACHE, f"dvol_{cur}.json")
    if os.path.exists(fp):
        return {int(k): v for k, v in json.load(open(fp, encoding="utf-8")).items()}
    t_ini = int(datetime(2021, 3, 1, tzinfo=timezone.utc).timestamp() * 1000)
    t_fim = int(datetime(2026, 12, 2, tzinfo=timezone.utc).timestamp() * 1000)
    out = {}
    cur_end = t_fim
    while cur_end > t_ini:
        url = (f"https://www.deribit.com/api/v2/public/get_volatility_index_data"
               f"?currency={cur}&start_timestamp={t_ini}&end_timestamp={cur_end}&resolution=1D")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        d = json.loads(urllib.request.urlopen(req, timeout=30).read().decode("utf-8"))
        rows = (d.get("result") or {}).get("data") or []
        if not rows:
            break
        for r in rows:
            # [ts_ms, open, high, low, close]
            out[int(r[0]) // DIA_MS] = float(r[4])
        novo_end = int(rows[0][0]) - DIA_MS
        if novo_end >= cur_end:
            break
        cur_end = novo_end
        time.sleep(0.2)
    json.dump(out, open(fp, "w", encoding="utf-8"))
    return out


def main():
    print("Estudo 134 — Panico de Volatilidade Implicita (Deribit DVOL em BTC/ETH, 2021-2026)")
    C.pre_aquecer_funding()
    perp = {sym: F.klines_1d_sym(sym) for _, sym in ATIVOS}
    dvols = {cur: baixar_dvol(cur) for cur, _ in ATIVOS}
    for cur, _ in ATIVOS:
        ds = sorted(dvols[cur].keys())
        print(f"  DVOL {cur}: {len(ds)} dias ({datetime.fromtimestamp(ds[0]*86400, timezone.utc):%Y-%m-%d} .. {datetime.fromtimestamp(ds[-1]*86400, timezone.utc):%Y-%m-%d})")

    evs, ctl, evs_120, evs_135, evs_comp = [], [], [], [], []
    for cur, sym in ATIVOS:
        dv = dvols[cur]
        s = perp[sym]
        dias = sorted(dv.keys())
        ult = ult_120 = ult_135 = ult_c = -10**9
        for d in dias:
            w20 = [dv[x] for x in range(d - 20, d) if x in dv]
            if len(w20) < 15:
                continue
            ratio = dv[d] / (sum(w20) / len(w20))
            d_in = d + 1
            if d_in not in s or (d_in + 7) not in s:
                continue

            def montar(lado):
                p_prev = s.get(d - 3)
                p_cur = s.get(d)
                ret3 = 100.0 * (p_cur[1] / p_prev[1] - 1.0) if (p_prev and p_cur and p_prev[1] > 0) else None
                rec = {
                    "sym": sym, "d": d, "d_in": d_in, "dvol": round(dv[d], 2),
                    "ratio": round(ratio, 3), "ret3_prev": ret3,
                    "ano": int(datetime.fromtimestamp(d * 86400, timezone.utc).strftime("%Y")),
                }
                for k, dur in (("r3", 3), ("r7", 7), ("r14", 14)):
                    a, b = s.get(d_in), s.get(d_in + dur)
                    if not a or not b or a[0] <= 0:
                        rec[k] = None
                        continue
                    bruto = lado * 100.0 * (b[0] / a[0] - 1.0)
                    fund = 100.0 * D.funding(sym, d_in * DIA_MS, (d_in + dur) * DIA_MS)
                    rec[k] = bruto - CUSTO - lado * fund
                return rec

            if ratio >= RATIO_ALVO:
                if d - ult >= COOLDOWN:
                    ult = d
                    evs.append(montar(1))
            else:
                ctl.append(montar(1))

            if ratio >= 1.20 and d - ult_120 >= COOLDOWN:
                ult_120 = d
                evs_120.append(montar(1))
            if ratio >= 1.35 and d - ult_135 >= COOLDOWN:
                ult_135 = d
                evs_135.append(montar(1))

            w180 = [dv[x] for x in range(d - 180, d) if x in dv]
            if len(w180) >= 90 and dv[d] <= C.percentil(w180, 0.10) and d - ult_c >= COOLDOWN:
                ult_c = d
                evs_comp.append(montar(-1))

    print(f"\nEventos DVOL >= {RATIO_ALVO}x SMA20 (comprado 7d): {len(evs)} | dias fora: {len(ctl)}\n")

    l1, lo1, _ = C.fmt("DECIDE liq (comprado 7d)", evs, "r7", alfa=0.05)
    l2, _, _ = C.fmt("CONTROLE dias fora (comprado 7d)", ctl, "r7", alfa=0.05)
    l3, lo_d = C.fmt_diff("DECIDE eventos - dias fora", evs, ctl, "r7", alfa=0.05)
    print(l1); print(l2); print(l3)

    print("\n  descritivos (IC95, sem poder de decisao):")
    for k in ("r3", "r14"):
        print(C.fmt(f"horizonte {k}", evs, k, alfa=0.05)[0])
        print(C.fmt_diff(f"{k} eventos - fora", evs, ctl, k, alfa=0.05)[0])
    for rot, fn in (
        ("panico baixista (ret3 < 0)", lambda r: r["ret3_prev"] is not None and r["ret3_prev"] < 0),
        ("pico em rali (ret3 >= 0)", lambda r: r["ret3_prev"] is not None and r["ret3_prev"] >= 0),
        ("2021-2023", lambda r: r["ano"] <= 2023),
        ("2024-2026", lambda r: r["ano"] >= 2024),
        ("so BTC", lambda r: r["sym"] == "BTCUSDT"),
        ("so ETH", lambda r: r["sym"] == "ETHUSDT"),
    ):
        sub = [r for r in evs if fn(r)]
        print(C.fmt(rot, sub, "r7", alfa=0.05)[0])
        print(C.fmt_diff(f"{rot} - fora", sub, ctl, "r7", alfa=0.05)[0])
    print(C.fmt("limiar >= 1.20x (7d)", evs_120, "r7", alfa=0.05)[0])
    print(C.fmt("limiar >= 1.35x (7d)", evs_135, "r7", alfa=0.05)[0])
    print(C.fmt("espelho complacencia <=p10 (vend 7d)", evs_comp, "r7", alfa=0.05)[0])

    if len(evs) < MIN_EVENTOS:
        dec = "SEM AMOSTRA"
    else:
        dec = "PASSA" if lo1 is not None and lo1 > 0 and lo_d is not None and lo_d > 0 else "NAO PASSA"
    print(f"\nDECISAO: {dec}")


if __name__ == "__main__":
    main()
