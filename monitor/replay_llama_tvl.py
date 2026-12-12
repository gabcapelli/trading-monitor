"""
Estudo 132 (Fuga subita de TVL on-chain -- "Bank Run silencioso" via DefiLlama TVL).
PRE-REGISTRADO em 12/12/2026, antes de calcular qualquer retorno. Tentativa unica.

HIPOTESE
--------
O estudo 102 testou hacks noticiados (precificados em minutos). Aqui testamos
fuga estrutural de liquidez/TVL on-chain (LPs e baleias sacando capital de um
protocolo DeFi), descontando o movimento do BTC para isolar saque real de queda
de preco do mercado. O mercado de perpetuos na Binance pode continuar caindo
nos dias seguintes a medida que a perda de uso/confianca se dissemina.

UNIVERSO (ZERO VIES DE SOBREVIVENCIA)
-------------------------------------
- Protocolos-pai DeFi do DefiLlama (`api.llama.fi/protocols` + `/protocol/{slug}`),
  excluindo CEX e stablecoins, cruzados com TODOS os perpetuos USDT-M da Binance
  no S3 (vivos e deslistados), reaproveitando o mapeamento do estudo 131.

SINAL (100% PASSADO, ZERO LOOKAHEAD)
------------------------------------
No fechamento do dia UTC `d`:
- `TVL(d - 7) >= US$ 10.000.000` (elimina micro-protocolos mortos);
- `tvl_ret_7d = TVL(d) / TVL(d - 7) - 1 <= -0.30` (queda >= 30% em 7 dias);
- `tvl_ret_7d - btc_ret_7d <= -0.20` (fuga real de capital de pelo menos 20 p.p.
  pior que o BTC nos mesmos 7 dias);
- Cooldown / deduplicacao: 30 dias por protocolo;
- Perpetuo listado ha >= 30 dias na data `d` e ativo na entrada.

OPERACAO (perpetuo USDT-M, VENDIDO, sem stop)
---------------------------------------------
- Entrada: abertura de `d + 2` (00:00 UTC) -- folga de 24h apos o fechamento do
  dia `d` para publicacao do DefiLlama (zero lookahead).
- Saida: abertura de `d + 9` (7 dias).
- Custo: 0.18% ida+volta + funding real da Binance em `[d+2, d+9)`
  (vendido RECEBE funding positivo, PAGA negativo).
- `liq` (decide) = -retorno - 0.18% + funding.
- `excesso` (decide) = -retorno - (vender a cesta dos 20 majors nas mesmas datas).
- Bootstrap agrupado por SEMANA de entrada (5.000 reamostragens, semente 42).
- PASSA se `liq` E `excesso` tiverem IC95 inteiro > 0 (minimo 30 eventos).

DESCRITIVOS (sem poder de decisao)
----------------------------------
- Saidas em 3d e 14d; placebo -30d; 1a metade (<= 2023) vs. 2a metade (2024-26);
  recorte "silencioso" (token caiu < 15% nos 7d anteriores) vs. "token ja caiu";
  limiar mais forte (<= -40%); e espelho (entrada subita de TVL >= +50% e
  >= BTC + 30 p.p., comprado 7d).
"""

import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_deslistagem as D
import replay_llama_fees as F

MIN_TVL = 10_000_000.0
QUEDA_TVL = -0.30
QUEDA_REL_BTC = -0.20
ALTA_TVL = 0.50
ALTA_REL_BTC = 0.30
COOLDOWN = 30
MIN_EVENTOS = 30


def serie_tvl(proto):
    """Retorna {dia_epoch: tvl_usd} usando o slug pai (ou soma dos filhos)."""
    pasta = os.path.join(F.CACHE_LLAMA, "tvl")
    os.makedirs(pasta, exist_ok=True)
    fp = os.path.join(pasta, f"{proto['slug']}.json")
    if os.path.exists(fp):
        return {int(k): v for k, v in json.load(open(fp, encoding="utf-8")).items()}
    d = F._get_json(f"https://api.llama.fi/protocol/{proto['slug']}")
    out = {}
    if d and d.get("tvl"):
        for pt in d["tvl"]:
            val = pt.get("totalLiquidityUSD")
            if val is not None and val >= 0:
                out[int(pt["date"]) // 86400] = float(val)
    elif proto.get("child_slugs"):
        for ch in proto["child_slugs"]:
            dc = F._get_json(f"https://api.llama.fi/protocol/{ch}")
            if dc and dc.get("tvl"):
                for pt in dc["tvl"]:
                    val = pt.get("totalLiquidityUSD")
                    if val is not None and val >= 0:
                        dia = int(pt["date"]) // 86400
                        out[dia] = out.get(dia, 0.0) + float(val)
    json.dump(out, open(fp, "w", encoding="utf-8"))
    return out


def detectar_eventos(protos, series_tvl, btc_1d, modo="fuga"):
    evs = []
    for p in protos:
        st = series_tvl.get(p["slug"]) or {}
        if len(st) < 15:
            continue
        dias = sorted(st.keys())
        ultimo = -10**9
        for d in dias:
            if d - ultimo < COOLDOWN:
                continue
            t0, t1 = st.get(d - 7), st.get(d)
            b0, b1 = btc_1d.get(d - 7), btc_1d.get(d)
            if not t0 or not t1 or not b0 or not b1 or t0 < MIN_TVL or b0[1] <= 0:
                continue
            r_tvl = t1 / t0 - 1.0
            r_btc = b1[1] / b0[1] - 1.0
            if modo == "fuga":
                if r_tvl > QUEDA_TVL or (r_tvl - r_btc) > QUEDA_REL_BTC:
                    continue
            else:
                if r_tvl < ALTA_TVL or (r_tvl - r_btc) < ALTA_REL_BTC:
                    continue
            ultimo = d
            evs.append({
                "slug": p["slug"], "sym": p["sym"], "par": p["par"], "cat": p["cat"],
                "d": d, "d_in": d + 2, "tvl0": round(t0), "tvl1": round(t1),
                "r_tvl": round(100.0 * r_tvl, 1), "r_btc": round(100.0 * r_btc, 1),
                "ano": int(datetime.fromtimestamp(d * 86400, timezone.utc).strftime("%Y")),
            })
    return sorted(evs, key=lambda x: (x["d"], x["sym"]))


def main():
    protos = F.mapear_protocolos_binance()
    print("Estudo 132 — Fuga Subita de TVL On-Chain (DefiLlama TVL, 2020-2026)")
    print(f"Protocolos-pai DeFi com perp Binance: {len(protos)}")

    # pre-baixa BTC para filtrar queda relativa do TVL
    btc_1d = F.klines_1d_sym("BTCUSDT")
    with ThreadPoolExecutor(max_workers=8) as ex:
        res_t = list(ex.map(serie_tvl, protos))
    series_tvl = {p["slug"]: s for p, s in zip(protos, res_t)}

    evs_fuga = detectar_eventos(protos, series_tvl, btc_1d, modo="fuga")
    evs_alta = detectar_eventos(protos, series_tvl, btc_1d, modo="alta")
    print(f"Sinais brutos fuga (<= -30% e <= BTC-20pp, TVL >= $10M): {len(evs_fuga)} | entrada subita (descritivo): {len(evs_alta)}")

    syms_need = sorted(set(D.MAJORS) | {e["par"] for e in evs_fuga} | {e["par"] for e in evs_alta})
    with ThreadPoolExecutor(max_workers=8) as ex:
        res_k = list(ex.map(F.klines_1d_sym, syms_need))
    cache_syms = dict(zip(syms_need, res_k))
    cache_majors = {m: cache_syms[m] for m in D.MAJORS}

    tr = F.avaliar(evs_fuga, lado=-1, cache_majors=cache_majors, cache_syms=cache_syms)
    # anota retorno previo do token (7d antes da entrada) para diagnostico "silencioso vs ja caiu"
    for t in tr:
        s = cache_syms[t["par"]]
        a, b = s.get(t["d"] - 7), s.get(t["d"])
        t["ret_prev_tk"] = 100.0 * (b[1] / a[1] - 1.0) if (a and b and a[1] > 0) else None
    tr_a = F.avaliar(evs_alta, lado=1, cache_majors=cache_majors, cache_syms=cache_syms)
    print(f"Operaveis (perp >= 30d e janela completa): {len(tr)} (entrada subita descritivo: {len(tr_a)})\n")

    l1, lo1 = F.fmt("DECIDE liq (vendido 7d)", tr, "p")
    l2, lo2 = F.fmt("DECIDE excesso vs 20 majors", tr, "p_exc")
    print(l1)
    print(l2)

    print("\n  descritivos (sem poder de decisao):")
    for k, rot in (("d3", "saida 3d"), ("d14", "saida 14d"), ("pl", "placebo -30d")):
        print(F.fmt(f"liq {rot}", tr, k)[0])
        print(F.fmt(f"exc {rot}", tr, k + "_exc")[0])
    for rot, fn in (
        ("ate 2023", lambda t: t["ano"] <= 2023),
        ("2024-2026", lambda t: t["ano"] >= 2024),
        ("silencioso (tk 7d > -15%)", lambda t: t["ret_prev_tk"] is not None and t["ret_prev_tk"] > -15.0),
        ("tk ja caiu (<= -15%)", lambda t: t["ret_prev_tk"] is not None and t["ret_prev_tk"] <= -15.0),
        ("fuga forte (<= -40%)", lambda t: t["r_tvl"] <= -40.0),
    ):
        sub = [t for t in tr if fn(t)]
        print(F.fmt(f"liq {rot}", sub, "p")[0])
        print(F.fmt(f"exc {rot}", sub, "p_exc")[0])
    print(F.fmt("espelho: alta TVL >=+50% (comprado 7d) liq", tr_a, "p")[0])
    print(F.fmt("espelho: alta TVL >=+50% (comprado 7d) exc", tr_a, "p_exc")[0])

    if len(tr) < MIN_EVENTOS:
        dec = "SEM AMOSTRA"
    else:
        dec = "PASSA" if lo1 and lo2 and lo1 > 0 and lo2 > 0 else "NAO PASSA"
    print(f"\nDECISAO: {dec}")
    json.dump(tr, open(os.path.join(F.CACHE_LLAMA, "estudo132_trades.json"), "w", encoding="utf-8"))


if __name__ == "__main__":
    main()
