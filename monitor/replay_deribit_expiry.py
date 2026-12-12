"""
Estudo 122 (vencimento mensal de opcoes na Deribit — reversao pos-08:00 UTC).
PRE-REGISTRADO em 12/12/2026, antes de olhar qualquer retorno. Tentativa unica.

HIPOTESE
--------
A Deribit concentra a maior parte do open interest global de opcoes de BTC e
ETH, com liquidacao mensal/trimestral na ultima sexta-feira de cada mes as
08:00 UTC. Market makers carregam exposicao de gamma/charm e executam
delta-hedging mecanico nas 48h anteriores ao vencimento (pinagem/distorcao
temporaria). Logo apos as 08:00 UTC, o hedge expira e parte do movimento
pre-vencimento tende a reverter.

EVENTOS
-------
- Ativos: BTCUSDT e ETHUSDT (perpetuos USDT-M na Binance; >95% do OI da Deribit).
- Periodo: 2020-01 a 2026-11 (83 meses fechados no data.binance.vision).
- Evento: ultima sexta-feira de cada mes as 08:00 UTC (t0).
- Placebo (controle obrigatorio): todas as DEMAIS sextas-feiras do mesmo
  periodo as 08:00 UTC (sextas que NAO sao vencimento mensal).

OPERACAO (perpetuo, sem stop, sem alvo)
---------------------------------------
- Movimento pre-vencimento: r_pre = abertura(t0) / abertura(t0 - 48h) - 1.
  (Usa apenas a abertura de t0 e t0 - 48h: zero lookahead.)
- Regra primaria (DECIDE): entrar na abertura de t0 (08:00 UTC) no lado OPOSTO
  a r_pre (vendido se r_pre > 0, comprado se r_pre < 0) e sair na abertura de
  t0 + 48h.
- Custo: 0.18% ida+volta + funding real da Binance em [t0, t0 + 48h).
  (`funding > 0`: comprado paga, vendido recebe.)
- Unidade de bootstrap: por DATA (media dos 2 ativos na mesma sexta-feira,
  respeitando a correlacao BTC/ETH), 5.000 reamostragens, semente 42.

CRITERIO (fixado antes de qualquer conta)
-----------------------------------------
PASSA se, e somente se:
  1) `liq` nos vencimentos mensais tiver IC95 inteiro > 0; E
  2) diferenca `vencimentos - placebo` (bootstrap independente de 5.000 pares)
     tiver IC95 inteiro > 0.
Menos de 30 datas validas: SEM AMOSTRA.

DESCRITIVOS (sem poder de decisao)
----------------------------------
- 1a metade (2020-01 a 2023-05) vs. 2a metade (2023-06 a 2026-11).
- BTCUSDT vs. ETHUSDT separados.
- Trimestrais (mar/jun/set/dez) vs. mensais nao-trimestrais.
- Horizontes de 24h e 72h.
- Direcao fixa: sempre COMPRADO apos o vencimento (t0 -> t0 + 48h), comparado
  ao placebo das demais sextas (hipotese alternativa de pre-expiry drawdown +
  post-expiry bounce).
- Retorno pre-vencimento medio (r_pre) nos vencimentos vs. demais sextas.
"""

import calendar
import os
import random
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_deslistagem as D

H = 3_600_000
DIA = 24 * H
ATIVOS = ("BTCUSDT", "ETHUSDT")
CUSTO = 0.18
SEED, N_BOOT = 42, 5000
INI_ANO, INI_MES = 2020, 1
FIM_ANO, FIM_MES = 2026, 11


def sextas_periodo():
    """Retorna (mensais, outras), cada item = (ts_ms_08utc, ano, mes, trimestral)."""
    mensais, outras = [], []
    ano, mes = INI_ANO, INI_MES
    while (ano, mes) <= (FIM_ANO, FIM_MES):
        cal = calendar.monthcalendar(ano, mes)
        sextas = [sem[calendar.FRIDAY] for sem in cal if sem[calendar.FRIDAY] != 0]
        ultima = sextas[-1]
        for dia in sextas:
            ts = int(datetime(ano, mes, dia, 8, 0, tzinfo=timezone.utc).timestamp() * 1000)
            item = (ts, ano, mes, mes in (3, 6, 9, 12))
            if dia == ultima:
                mensais.append(item)
            else:
                outras.append(item)
        ano, mes = (ano + 1, 1) if mes == 12 else (ano, mes + 1)
    return mensais, outras


def meses_lista():
    out = []
    # inclui 2019-12 e 2026-12 para cobrir janelas de -48h/+72h nas bordas
    ano, mes = 2019, 12
    while (ano, mes) <= (2026, 12):
        out.append(f"{ano:04d}-{mes:02d}")
        ano, mes = (ano + 1, 1) if mes == 12 else (ano, mes + 1)
    return out


def carregar_dados():
    meses = meses_lista()
    tarefas_k = [(sym, m) for sym in ATIVOS for m in meses]
    with ThreadPoolExecutor(max_workers=8) as ex:
        list(ex.map(lambda x: D.klines_mes("futures/um", x[0], x[1]), tarefas_k))
    series = {sym: {} for sym in ATIVOS}
    for sym in ATIVOS:
        for m in meses:
            series[sym].update(D.klines_mes("futures/um", sym, m))
    # pre-aquece funding mensal
    def _warm_fund(x):
        sym, m = x
        a, me = map(int, m.split("-"))
        t0 = int(datetime(a, me, 1, tzinfo=timezone.utc).timestamp() * 1000)
        D.funding(sym, t0, t0 + H)
    with ThreadPoolExecutor(max_workers=8) as ex:
        list(ex.map(_warm_fund, tarefas_k))
    return series


def avaliar_datas(datas, series):
    """Lista de registros por data, agregando BTC e ETH (media transversal)."""
    regs = []
    for ts, ano, mes, trim in datas:
        por_ativo = {}
        for sym in ATIVOS:
            s = series[sym]
            p_pre = D.abertura(s, ts - 48 * H)
            p0 = D.abertura(s, ts)
            if not p_pre or not p0:
                continue
            r_pre = p0 / p_pre - 1.0
            if r_pre == 0:
                continue
            lado = -1 if r_pre > 0 else 1
            res = {"r_pre": 100.0 * r_pre, "lado": lado}
            for h in (24, 48, 72):
                p1 = D.abertura(s, ts + h * H)
                if not p1:
                    res[f"rev_{h}"] = res[f"long_{h}"] = None
                    continue
                ret = 100.0 * (p1 / p0 - 1.0)
                fund = 100.0 * D.funding(sym, ts, ts + h * H)
                # funding > 0: comprado paga (-fund), vendido recebe (+fund)
                res[f"rev_{h}"] = lado * ret - CUSTO - lado * fund
                res[f"long_{h}"] = ret - CUSTO - fund
            por_ativo[sym] = res
        if not por_ativo:
            continue
        reg = {"ts": ts, "ano": ano, "mes": mes, "trim": trim, "ativos": por_ativo}
        for k in ("r_pre", "rev_24", "rev_48", "rev_72", "long_24", "long_48", "long_72"):
            vals = [v[k] for v in por_ativo.values() if v.get(k) is not None]
            reg[k] = sum(vals) / len(vals) if vals else None
        regs.append(reg)
    return regs


def boot_media(xs):
    xs = [x for x in xs if x is not None]
    if len(xs) < 3:
        return None
    rng = random.Random(SEED)
    ms = sorted(sum(rng.choice(xs) for _ in xs) / len(xs) for _ in range(N_BOOT))
    s = sorted(xs)
    return sum(xs) / len(xs), ms[int(0.025 * N_BOOT)], ms[int(0.975 * N_BOOT) - 1], len(xs), s[len(s) // 2], s[0], s[-1]


def boot_diff(xs, ys):
    xs = [x for x in xs if x is not None]
    ys = [y for y in ys if y is not None]
    if len(xs) < 3 or len(ys) < 3:
        return None
    rng = random.Random(SEED)
    ds = sorted(
        sum(rng.choice(xs) for _ in xs) / len(xs) - sum(rng.choice(ys) for _ in ys) / len(ys)
        for _ in range(N_BOOT)
    )
    return sum(xs) / len(xs) - sum(ys) / len(ys), ds[int(0.025 * N_BOOT)], ds[int(0.975 * N_BOOT) - 1]


def fmt(rot, xs):
    r = boot_media(xs)
    if not r:
        return f"  {rot:<36} (insuficiente)", None
    m, lo, hi, n, med, mn, mx = r
    return (f"  {rot:<36} n={n:>3} media {m:+7.2f}% IC95 [{lo:+7.2f}, {hi:+7.2f}] "
            f"mediana {med:+6.2f}% pior {mn:+6.1f}% melhor {mx:+6.1f}%"), lo


def fmt_diff(rot, xs, ys):
    r = boot_diff(xs, ys)
    if not r:
        return f"  {rot:<36} (insuficiente)", None
    d, lo, hi = r
    return f"  {rot:<36} diff  {d:+7.2f}% IC95 [{lo:+7.2f}, {hi:+7.2f}]", lo


def main():
    mensais, outras = sextas_periodo()
    print(f"Estudo 122 — Vencimento mensal de opcoes na Deribit (BTC/ETH, {INI_ANO}-{INI_MES:02d} a {FIM_ANO}-{FIM_MES:02d})")
    print(f"Datas geradas: {len(mensais)} vencimentos mensais ({sum(x[3] for x in mensais)} trimestrais), {len(outras)} outras sextas (placebo)\n")
    series = carregar_dados()
    r_m = avaliar_datas(mensais, series)
    r_p = avaliar_datas(outras, series)

    xs_m = [r["rev_48"] for r in r_m if r["rev_48"] is not None]
    xs_p = [r["rev_48"] for r in r_p if r["rev_48"] is not None]

    l1, lo1 = fmt("DECIDE rev 48h (vencimentos)", xs_m)
    l2, _ = fmt("PLACEBO rev 48h (outras sextas)", xs_p)
    l3, lo_diff = fmt_diff("DECIDE vencimentos - placebo", xs_m, xs_p)
    print(l1)
    print(l2)
    print(l3)

    print("\n  descritivos (sem poder de decisao):")
    for rot, sub in (
        ("1a metade (2020-01..2023-05)", [r for r in r_m if (r["ano"], r["mes"]) <= (2023, 5)]),
        ("2a metade (2023-06..2026-11)", [r for r in r_m if (r["ano"], r["mes"]) > (2023, 5)]),
        ("so trimestrais (mar/jun/set/dez)", [r for r in r_m if r["trim"]]),
        ("mensais nao-trimestrais", [r for r in r_m if not r["trim"]]),
    ):
        print(fmt(f"rev 48h {rot}", [r["rev_48"] for r in sub])[0])

    for sym in ATIVOS:
        print(fmt(f"rev 48h so {sym}", [r["ativos"][sym]["rev_48"] for r in r_m if sym in r["ativos"]])[0])

    for h in (24, 72):
        print(fmt(f"rev {h}h (vencimentos)", [r[f"rev_{h}"] for r in r_m])[0])
        print(fmt_diff(f"rev {h}h venc - placebo", [r[f"rev_{h}"] for r in r_m], [r[f"rev_{h}"] for r in r_p])[0])

    print("\n  hipotese alternativa (descritivo): sempre COMPRADO pos-vencimento + retorno pre-vencimento:")
    for h in (24, 48, 72):
        print(fmt(f"long {h}h (vencimentos)", [r[f"long_{h}"] for r in r_m])[0])
        print(fmt(f"long {h}h (outras sextas)", [r[f"long_{h}"] for r in r_p])[0])
        print(fmt_diff(f"long {h}h venc - placebo", [r[f"long_{h}"] for r in r_m], [r[f"long_{h}"] for r in r_p])[0])

    print(fmt("r_pre 48h (vencimentos)", [r["r_pre"] for r in r_m])[0])
    print(fmt("r_pre 48h (outras sextas)", [r["r_pre"] for r in r_p])[0])

    if len(xs_m) < 30:
        dec = "SEM AMOSTRA"
    else:
        dec = "PASSA" if (lo1 is not None and lo1 > 0 and lo_diff is not None and lo_diff > 0) else "NAO PASSA"
    print(f"\nDECISAO: {dec}")


if __name__ == "__main__":
    main()
