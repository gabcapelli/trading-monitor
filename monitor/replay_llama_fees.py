"""
Estudo 131 (Choque de receita/taxas reais on-chain -- DefiLlama Fees, "PEAD cripto").
PRE-REGISTRADO em 12/12/2026, antes de calcular qualquer retorno. Tentativa unica.

HIPOTESE
--------
Nenhum estudo anterior usou receita/taxas reais pagas por usuarios on-chain.
Analogo ao Post-Earnings Announcement Drift (PEAD) em acoes, quando as taxas
diarias reais de um protocolo DeFi (`dailyFees` no DefiLlama) saltam de forma
estrutural, o mercado de perpetuos na Binance pode reprecificar lentamente ao
longo dos dias seguintes (compativel com latencia diaria).

UNIVERSO (ZERO VIES DE SOBREVIVENCIA)
-------------------------------------
- Protocolos DeFi do DefiLlama (`api.llama.fi/protocols` + `/overview/fees`),
  excluindo CEX e stablecoins, agregados pelo protocolo-pai (`parentProtocol`
  sem `parent#` quando existir, senao `slug` -- evita falsos saltos de migracao
  entre versoes como v2 -> v3).
- Cruzados com TODOS os perpetuos USDT-M da Binance no S3 (vivos e deslistados),
  reaproveitando o filtro de tickers ambiguos (`VERIFICADOS`) de `unlock_paper.py`.

SINAL (100% PASSADO, ZERO LOOKAHEAD)
------------------------------------
No fechamento do dia UTC `d`:
- 7 dias fechados `[d-6 .. d]` presentes com media >= US$ 100.000/dia;
- 90 dias anteriores `[d-96 .. d-7]` com >= 60 dias presentes e media >= US$ 10.000/dia;
- Razao `mean_7d / mean_90d >= 3.0`;
- Cooldown / deduplicacao: 30 dias por protocolo;
- Perpetuo listado ha >= 30 dias na data `d` e ativo na entrada.

OPERACAO (perpetuo USDT-M, COMPRADO, sem stop)
----------------------------------------------
- Entrada: abertura de `d + 2` (00:00 UTC) -- folga de 24h apos o fechamento do
  dia `d` para publicacao do DefiLlama (zero lookahead).
- Saida: abertura de `d + 9` (7 dias).
- Custo: 0.18% ida+volta + funding real da Binance em `[d+2, d+9)`
  (comprado PAGA funding positivo).
- `liq` (decide) = +retorno - 0.18% - funding.
- `excesso` (decide) = +retorno - retorno de comprar a cesta dos 20 majors nas
  mesmas datas.
- Bootstrap agrupado por SEMANA de entrada (5.000 reamostragens, semente 42).
- PASSA se `liq` E `excesso` tiverem IC95 inteiro > 0 (minimo 30 eventos).

DESCRITIVOS (sem poder de decisao)
----------------------------------
- Saidas em 3d e 14d; placebo -30d; 1a metade (<= 2023) vs. 2a metade (2024-26);
  limiar >= 5x; e espelho (queda abrupta de fees <= 0.33x, vendido 7d).
"""

import csv
import io
import json
import os
import random
import sys
import time
import urllib.request
import zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_deslistagem as D
import unlock_paper as U

AQUI = os.path.dirname(os.path.abspath(__file__))
CACHE_LLAMA = os.path.join(AQUI, "cache_llama")
CACHE_1D = os.path.join(CACHE_LLAMA, "klines_1d")
DIA_MS = 86_400_000
CUSTO = 0.18
MIN_EVENTOS = 30
MIN_7D = 100_000.0
MIN_90D = 10_000.0
RATIO_ALVO = 3.0
COOLDOWN = 30
SEED, N_BOOT = 42, 5000
CATS_FORA = {"CEX"}
STABLES = {"USDT", "USDC", "DAI", "FDUSD", "TUSD", "BUSD", "USDE", "USDS", "FRAX", "LUSD", "CRVUSD", "GHO", "PYUSD"}


def _get_json(url, tentativas=3):
    for t in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 trading-monitor"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception:
            if t == tentativas - 1:
                return None
            time.sleep(1.0 + t)


def mapear_protocolos_binance():
    """Mapeia protocolos-pai DeFi do DefiLlama -> perpetuo USDT-M da Binance (vivos + deslistados)."""
    os.makedirs(CACHE_LLAMA, exist_ok=True)
    fp = os.path.join(CACHE_LLAMA, "mapa_protocolos.json")
    if os.path.exists(fp):
        return json.load(open(fp, encoding="utf-8"))

    perps = U.todos_os_perpetuos()
    protos = _get_json("https://api.llama.fi/protocols") or []
    sym_de, n_ids = U.mapa_ticker()
    fees_ov = _get_json("https://api.llama.fi/overview/fees?excludeTotalDataChart=true&excludeTotalDataChartBreakdown=true") or {}
    slugs_fees = {p.get("slug") for p in (fees_ov.get("protocols") or []) if p.get("slug")}
    parents_fees = {(p.get("parentProtocol") or "").replace("parent#", "") for p in (fees_ov.get("protocols") or []) if p.get("parentProtocol")}

    # agrupa por (token, parent_slug)
    por_token = {}
    for p in protos:
        if (p.get("category") or "") in CATS_FORA:
            continue
        sym = (p.get("symbol") or "").upper().strip()
        gid = p.get("gecko_id") or ""
        if not sym or sym == "-" or sym in STABLES:
            continue
        par = next((q for q in (f"{sym}USDT", f"1000{sym}USDT") if q in perps and q not in U.EXCLUIR), None)
        if not par:
            continue
        # filtro de ambiguidade igual ao unlock_paper.py
        if n_ids.get(sym, 0) > 1 and par not in U.VERIFICADOS:
            # aceita tambem se gecko_id confirmar exatamente o simbolo e for protocolo de destaque (>=$50M TVL)
            if not (gid and sym_de.get(gid) == sym and (p.get("tvl") or 0) >= 50_000_000):
                continue
        parent = (p.get("parentProtocol") or "").replace("parent#", "") or p.get("slug")
        if not parent:
            continue
        tvl = float(p.get("tvl") or 0)
        tem_fees = (parent in slugs_fees) or (parent in parents_fees) or (p.get("slug") in slugs_fees)
        ant = por_token.get(sym)
        if not ant:
            por_token[sym] = {"sym": sym, "par": par, "slug": parent, "child_slugs": [p.get("slug")],
                              "tvl": tvl, "tem_fees": tem_fees, "cat": p.get("category") or ""}
        elif ant["slug"] == parent:
            ant["tvl"] += tvl
            ant["tem_fees"] = ant["tem_fees"] or tem_fees
            if p.get("slug") and p.get("slug") not in ant["child_slugs"]:
                ant["child_slugs"].append(p.get("slug"))
        elif tvl > ant["tvl"]:
            por_token[sym] = {"sym": sym, "par": par, "slug": parent, "child_slugs": [p.get("slug")],
                              "tvl": tvl, "tem_fees": tem_fees, "cat": p.get("category") or ""}

    out = sorted(por_token.values(), key=lambda x: -x["tvl"])
    json.dump(out, open(fp, "w", encoding="utf-8"), indent=1)
    return out


def serie_fees(proto):
    """Retorna {dia_epoch: daily_fees_usd} usando o slug pai (ou soma dos filhos)."""
    os.makedirs(os.path.join(CACHE_LLAMA, "fees"), exist_ok=True)
    fp = os.path.join(CACHE_LLAMA, "fees", f"{proto['slug']}.json")
    if os.path.exists(fp):
        return {int(k): v for k, v in json.load(open(fp, encoding="utf-8")).items()}
    d = _get_json(f"https://api.llama.fi/summary/fees/{proto['slug']}?dataType=dailyFees")
    out = {}
    if d and d.get("totalDataChart"):
        for ts, val in d["totalDataChart"]:
            if val is not None and val >= 0:
                out[int(ts) // 86400] = float(val)
    elif proto.get("child_slugs"):
        for ch in proto["child_slugs"]:
            dc = _get_json(f"https://api.llama.fi/summary/fees/{ch}?dataType=dailyFees")
            if dc and dc.get("totalDataChart"):
                for ts, val in dc["totalDataChart"]:
                    if val is not None and val >= 0:
                        dia = int(ts) // 86400
                        out[dia] = out.get(dia, 0.0) + float(val)
    json.dump(out, open(fp, "w", encoding="utf-8"))
    return out


def klines_1d_sym(sym):
    """Baixa/cacheia todos os klines diarios (abertura) de um perpetuo USDT-M no S3 (2020-2026)."""
    os.makedirs(CACHE_1D, exist_ok=True)
    fp = os.path.join(CACHE_1D, f"{sym}.json")
    if os.path.exists(fp):
        return {int(k): v for k, v in json.load(open(fp, encoding="utf-8")).items()}
    meses = D.meses_disponiveis("futures/um", sym)
    out = {}
    for m in meses:
        if m < "2020-01" or m > "2026-11":
            continue
        raw = D._get(f"{D.VISION}/futures/um/monthly/klines/{sym}/1d/{sym}-1d-{m}.zip")
        if not raw:
            continue
        for r in D._csv_zip(raw):
            ts = D._ms(r[0])
            vol = float(r[5])
            if vol > 0:
                out[ts // DIA_MS] = [float(r[1]), float(r[4])]  # [open, close]
    json.dump(out, open(fp, "w", encoding="utf-8"))
    return out


def cesta_1d(d_in, d_out, cache_majors):
    """Retorno (%) de COMPRAR a cesta dos 20 majors entre abertura de d_in e abertura de d_out."""
    rets = []
    for sym in D.MAJORS:
        s = cache_majors[sym]
        a, b = s.get(d_in), s.get(d_out)
        if a and b and a[0] > 0:
            rets.append(100.0 * (b[0] / a[0] - 1.0))
    return sum(rets) / len(rets) if len(rets) >= 10 else None


def boot_semana(trades, campo):
    """Bootstrap agrupado por semana de entrada (dia_in // 7), 5.000 reamostragens, IC95."""
    validos = [t for t in trades if t.get(campo) is not None]
    if len(validos) < 3:
        return None
    por_sem = defaultdict(list)
    for t in validos:
        por_sem[t["d_in"] // 7].append(t[campo])
    blocos = list(por_sem.values())
    rng = random.Random(SEED)
    ms = []
    for _ in range(N_BOOT):
        am = [x for b in (rng.choice(blocos) for _ in blocos) for x in b]
        ms.append(sum(am) / len(am))
    ms.sort()
    vals = sorted(t[campo] for t in validos)
    return sum(vals) / len(vals), ms[int(0.025 * N_BOOT)], ms[int(0.975 * N_BOOT) - 1], len(validos), len(blocos), vals[len(vals) // 2], vals[0], vals[-1]


def fmt(rot, trades, campo):
    r = boot_semana(trades, campo)
    if not r:
        return f"  {rot:<36} (insuficiente)", None
    m, lo, hi, n, n_sem, med, mn, mx = r
    return (f"  {rot:<36} n={n:>3} ({n_sem:>3} sem) media {m:+7.2f}% IC95 [{lo:+7.2f}, {hi:+7.2f}] "
            f"med {med:+6.2f}% pior {mn:+6.1f}% melh {mx:+6.1f}%"), lo


def detectar_eventos(protos, series_fees, modo="salto"):
    evs = []
    for p in protos:
        sf = series_fees.get(p["slug"]) or {}
        if len(sf) < 97:
            continue
        dias = sorted(sf.keys())
        ultimo = -10**9
        for d in dias:
            if d - ultimo < COOLDOWN:
                continue
            w7 = [sf[x] for x in range(d - 6, d + 1) if x in sf]
            if len(w7) < 7:
                continue
            m7 = sum(w7) / 7.0
            w90 = [sf[x] for x in range(d - 96, d - 6) if x in sf]
            if len(w90) < 60:
                continue
            m90 = sum(w90) / len(w90)
            if modo == "salto":
                if m7 < MIN_7D or m90 < MIN_90D or (m7 / m90) < RATIO_ALVO:
                    continue
            else:
                if m90 < MIN_7D or (m7 / m90) > (1.0 / RATIO_ALVO):
                    continue
            ultimo = d
            evs.append({
                "slug": p["slug"], "sym": p["sym"], "par": p["par"], "cat": p["cat"],
                "d": d, "d_in": d + 2, "m7": round(m7), "m90": round(m90), "ratio": round(m7 / m90, 2),
                "ano": int(datetime.fromtimestamp(d * 86400, timezone.utc).strftime("%Y")),
            })
    return sorted(evs, key=lambda x: (x["d"], x["sym"]))


def avaliar(evs, lado, cache_majors, cache_syms):
    trades = []
    for e in evs:
        par = e["par"]
        s = cache_syms[par]
        if not s:
            continue
        estreia = min(s.keys())
        if e["d"] - estreia < 30:
            continue
        d_in = e["d_in"]
        if d_in not in s or (d_in + 7) not in s:
            continue
        r = {**e}
        for nome, di, dias in (("p", d_in, 7), ("d3", d_in, 3), ("d14", d_in, 14), ("pl", d_in - 30, 7)):
            df = di + dias
            a, b = s.get(di), s.get(df)
            if not a or not b or a[0] <= 0:
                r[nome] = r[nome + "_exc"] = None
                continue
            bruto = lado * 100.0 * (b[0] / a[0] - 1.0)
            c = cesta_1d(di, df, cache_majors)
            fund = 100.0 * D.funding(par, di * DIA_MS, df * DIA_MS)
            # funding > 0: comprado paga (-fund), vendido recebe (+fund)
            r[nome] = bruto - CUSTO - lado * fund
            r[nome + "_exc"] = None if c is None else bruto - lado * c
        if r["p"] is not None:
            trades.append(r)
    return trades


def main():
    protos = [p for p in mapear_protocolos_binance() if p["tem_fees"]]
    print(f"Estudo 131 — Choque de Receita/Taxas Reais On-Chain (DefiLlama Fees, 2020-2026)")
    print(f"Protocolos-pai DeFi com fees + perp Binance: {len(protos)}")

    with ThreadPoolExecutor(max_workers=8) as ex:
        res_f = list(ex.map(serie_fees, protos))
    series_fees = {p["slug"]: s for p, s in zip(protos, res_f)}

    evs_salto = detectar_eventos(protos, series_fees, modo="salto")
    evs_queda = detectar_eventos(protos, series_fees, modo="queda")
    print(f"Sinais brutos (ratio >= {RATIO_ALVO}x, m7 >= $100k): {len(evs_salto)} | queda <= 1/3 (descritivo): {len(evs_queda)}")

    # pre-baixa 20 majors + simbolos que tiveram evento
    syms_need = sorted(set(D.MAJORS) | {e["par"] for e in evs_salto} | {e["par"] for e in evs_queda})
    with ThreadPoolExecutor(max_workers=8) as ex:
        res_k = list(ex.map(klines_1d_sym, syms_need))
    cache_syms = dict(zip(syms_need, res_k))
    cache_majors = {m: cache_syms[m] for m in D.MAJORS}

    tr = avaliar(evs_salto, lado=1, cache_majors=cache_majors, cache_syms=cache_syms)
    tr_q = avaliar(evs_queda, lado=-1, cache_majors=cache_majors, cache_syms=cache_syms)
    print(f"Operaveis (perp >= 30d e janela completa): {len(tr)} (queda descritivo: {len(tr_q)})\n")

    l1, lo1 = fmt("DECIDE liq (comprado 7d)", tr, "p")
    l2, lo2 = fmt("DECIDE excesso vs 20 majors", tr, "p_exc")
    print(l1)
    print(l2)

    print("\n  descritivos (sem poder de decisao):")
    for k, rot in (("d3", "saida 3d"), ("d14", "saida 14d"), ("pl", "placebo -30d")):
        print(fmt(f"liq {rot}", tr, k)[0])
        print(fmt(f"exc {rot}", tr, k + "_exc")[0])
    for rot, fn in (
        ("ate 2023", lambda t: t["ano"] <= 2023),
        ("2024-2026", lambda t: t["ano"] >= 2024),
        ("ratio >= 5x", lambda t: t["ratio"] >= 5.0),
    ):
        sub = [t for t in tr if fn(t)]
        print(fmt(f"liq {rot}", sub, "p")[0])
        print(fmt(f"exc {rot}", sub, "p_exc")[0])
    print(fmt("espelho: queda <= 1/3 (vendido 7d) liq", tr_q, "p")[0])
    print(fmt("espelho: queda <= 1/3 (vendido 7d) exc", tr_q, "p_exc")[0])

    if len(tr) < MIN_EVENTOS:
        dec = "SEM AMOSTRA"
    else:
        dec = "PASSA" if lo1 and lo2 and lo1 > 0 and lo2 > 0 else "NAO PASSA"
    print(f"\nDECISAO: {dec}")
    json.dump(tr, open(os.path.join(CACHE_LLAMA, "estudo131_trades.json"), "w", encoding="utf-8"))


if __name__ == "__main__":
    main()
