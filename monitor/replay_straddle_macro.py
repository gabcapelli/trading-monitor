"""
Estudo 105 -- vender o straddle de BTC antes do CPI / payroll / FOMC (prêmio de volatilidade do evento).
PRE-REGISTRADO em 04/12/2026, antes de baixar o DVOL horario e de calcular qualquer P&L.
Roda no computador do Gabriel (a Deribit e bloqueada no ambiente de nuvem).

HIPOTESE: a volatilidade implicita embute o susto do dado macro; a realizada nas 24h seguintes
fica abaixo. Nao e direcional (o estudo 42 testou so a put mensal; o 56 olhou o preco, nao a vol).
Margem esperada: o premio e de varios % do spot, bem acima do custo.

EVENTOS: os do estudo 56 (datas do BLS via Wayback, `datas_bls`, `limpar`, e as FOMC do estudo 32):
CPI e payroll as 8:30 de NY, FOMC as 14:00 de NY. Periodo: 2021-04-01 a 2026-09-30 (DVOL horario
da Deribit so existe desde 2021-03; os minutos do cache_1m vao ate 2026-09).

TRADE (sintetico, so BTC): entrada 60 min antes do evento, na abertura desse minuto (preco S0 =
perpetuo BTCUSDT). Vende straddle no dinheiro (strike = S0) de 24h por Black-Scholes, juro zero,
vol = DVOL - 2 pontos (spread, como no 42), onde DVOL e o fechamento do candle horario de 3600 s
que termina ate a entrada. Liquidacao em dinheiro 24h depois: payoff = |S24 - S0|, S24 = abertura do
minuto da entrada + 24h. Resultado % do spot = (premio - payoff) / S0 * 100 - 0.045 (taxa da
Deribit: 0.03% na venda + 0.015% na liquidacao, sem o teto de 12.5% do premio).
Limitacao assumida: DVOL e a vol de 30 dias no dinheiro, nao a de 24h; o premio sintetico nao
captura a curva a termo nem o prêmio proprio do evento. Por isso o excesso sobre o placebo e que
mede o efeito do evento, e o nivel absoluto tem a incerteza de uma aproximacao.

PLACEBO: o mesmo horario do relogio em ate 10 dias uteis anteriores sem CPI, payroll nem FOMC,
mesmo procedimento (DVOL do horario correspondente). Excesso = resultado do evento - media do placebo.

CRITERIO (todos juntos; tentativa unica, sem variantes): n >= 150 eventos; resultado liquido medio > 0
com IC95 (bootstrap por evento, 5000, semente 42) inteiro > 0; excesso com IC95 inteiro > 0; liquido
medio > 0 nas duas metades por data. Menos de 150 -> SEM AMOSTRA.
DESCRITIVO (nao decide): por tipo de evento; so o premio; cauda (pior 5 eventos); saida em 4h
(recompra pelo valor residual BS com a mesma vol, 20h restantes).
"""
import json, math, os, random, sys, time, urllib.request
from datetime import datetime, timezone
import replay_embalo_macro as E
from replay_pre_fomc import FOMC
from replay_venda_vol import call_bs, put_bs

H, DIA, M = 3_600_000, 86_400_000, 60_000
HAIRCUT, TAXA, N_BOOT, SEED = 2.0, 0.045, 5000, 42
INI, FIM = "2021-04-01", "2026-10-01"
DIR = E.DIR


def dvol_horario():
    fp = os.path.join(DIR, "dvol_BTC_1h.json")
    if os.path.exists(fp):
        return {int(k): v for k, v in json.load(open(fp)).items()}
    serie, fim = {}, int(time.time() * 1000)
    while True:
        u = ("https://www.deribit.com/api/v2/public/get_volatility_index_data"
             f"?currency=BTC&start_timestamp=1614556800000&end_timestamp={fim}&resolution=3600")
        r = json.loads(urllib.request.urlopen(u, timeout=60).read())["result"]
        for ts, o, h, l, c in r["data"]:
            serie[ts] = c
        if not r.get("continuation") or not r["data"]:
            break
        fim = r["continuation"]
        time.sleep(0.3)
    json.dump(serie, open(fp, "w"))
    return serie


def trade(btc, dv, ent):
    """ent = ms da entrada (minuto). Devolve (liquido%, premio%, liquido saindo em 4h%) ou None."""
    s0, s24, s4 = (btc.get(ent), btc.get(ent + 24 * H), btc.get(ent + 4 * H))
    v = dv.get(ent // H * H - H)           # candle horario que fecha ate a entrada
    if not s0 or not s24 or not v:
        return None
    S0, vol = s0[0], (v - HAIRCUT) / 100
    t = 1 / 365
    prem = call_bs(S0, S0, t, vol) + put_bs(S0, S0, t, vol)
    liq = (prem - abs(s24[0] - S0)) / S0 * 100 - TAXA
    l4 = None
    if s4:
        S4 = s4[0]
        resid = call_bs(S4, S0, t - 4 / 24 / 365, vol) + put_bs(S4, S0, t - 4 / 24 / 365, vol)
        l4 = (prem - resid) / S0 * 100 - TAXA
    return liq, prem / S0 * 100, l4


def boot(xs, conf=0.95):
    xs = [x for x in xs if x is not None]
    if len(xs) < 2:
        return None
    rng, n, ms = random.Random(SEED), len(xs), []
    for _ in range(N_BOOT):
        ms.append(sum(xs[rng.randrange(n)] for _ in range(n)) / n)
    ms.sort()
    a = (1 - conf) / 2
    return sum(xs) / n, ms[int(a * N_BOOT)], ms[int((1 - a) * N_BOOT) - 1], n


def main():
    dv = dvol_horario()
    btc = E.Serie("BTCUSDT")
    cpi, nfp = E.limpar(E.datas_bls("cpi"), btc), E.limpar(E.datas_bls("empsit"), btc)
    evs = [("CPI", d, 8, 30) for d in cpi] + [("payroll", d, 8, 30) for d in nfp] + \
          [("FOMC", d, 14, 0) for d in FOMC]
    evs = [e for e in evs if INI <= e[1] < FIM]
    dias_evento = {e[1] for e in evs}
    rng, res = random.Random(SEED), []
    for tipo, d, hh, mm in sorted(evs, key=lambda e: e[1]):
        ent = E.t_ny(d, hh, mm) - 60 * M
        r = trade(btc, dv, ent)
        if not r:
            continue
        pl = []
        y, mo, dd = map(int, d.split("-"))
        base = datetime(y, mo, dd, tzinfo=timezone.utc)
        cand = []
        for k in range(1, 25):
            x = datetime.fromtimestamp(base.timestamp() - k * 86400, timezone.utc)
            ds = x.strftime("%Y-%m-%d")
            if x.weekday() < 5 and ds not in dias_evento:
                cand.append(ds)
        for ds in rng.sample(cand, min(10, len(cand))):
            p = trade(btc, dv, E.t_ny(ds, hh, mm) - 60 * M)
            if p:
                pl.append(p[0])
        res.append({"tipo": tipo, "dia": d, "liq": r[0], "prem": r[1], "l4": r[2],
                    "exc": r[0] - sum(pl) / len(pl) if pl else None})
    fm = lambda b: "n/a" if b is None else f"{b[0]:+.3f}%  IC95 [{b[1]:+.3f}, {b[2]:+.3f}]  n={b[3]}"
    m = lambda v: sum(v) / len(v) if v else float("nan")
    b, ex = boot([x["liq"] for x in res]), boot([x["exc"] for x in res])
    meio = sorted(x["dia"] for x in res)[len(res) // 2]
    h1 = m([x["liq"] for x in res if x["dia"] < meio]); h2 = m([x["liq"] for x in res if x["dia"] >= meio])
    print("ESTUDO 105 -- venda de straddle BTC 24h, 60 min antes de CPI/payroll/FOMC")
    print(f"  liquido {fm(b)}\n  excesso {fm(ex)}\n  premio medio {m([x['prem'] for x in res]):.3f}%")
    print(f"  metades {h1:+.3f} / {h2:+.3f}")
    for tp in ("CPI", "payroll", "FOMC"):
        print(f"  {tp}: liquido {fm(boot([x['liq'] for x in res if x['tipo'] == tp]))} | excesso {fm(boot([x['exc'] for x in res if x['tipo'] == tp]))}")
    print(f"  saida 4h (descritivo): {fm(boot([x['l4'] for x in res]))}")
    print("  5 piores:", sorted(round(x['liq'], 2) for x in res)[:5])
    ok = b and ex and b[3] >= 150 and b[1] > 0 and ex[1] > 0 and h1 > 0 and h2 > 0
    print("  DECISAO:", "SEM AMOSTRA" if not b or b[3] < 150 else ("PASSA" if ok else "NAO PASSA"))


if __name__ == "__main__":
    main()
