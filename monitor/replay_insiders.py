"""
Estudo 100 -- carteira de insider deposita em corretora -> vender o perpetuo.
PRE-REGISTRADO em 04/12/2026, antes de ver os eventos.

HIPOTESE
--------
Quando uma carteira de insider (tesouraria, vesting, equipe) manda tokens para uma
corretora, e oferta chegando para venda: o mesmo mecanismo do Desbloqueio, mas sem
data marcada. O deposito e publico na cadeia antes da venda.

DADO
----
`../exchange-inflows/insiders.py` (BigQuery, ERC-20 dos perpetuos de mapa.json):
insider = quem recebeu da emissao (nivel 0) ou recebeu >= 0.5% da emissao de um
nivel 0 nos primeiros 180 dias (nivel 1); corretora = cex.json (~5 mil carteiras).
Saida por token e dia: fracao da emissao depositada em corretora por insiders.

SINAL (fixo)
------------
Dia d (UTC) com deposito de insiders >= 0.1% da emissao. Entrada: venda do perpetuo
USDT-M na abertura de d+1 00:00 UTC (soma do dia ja conhecida). Saida: 7 dias depois.
Sem stop. Custo 0.18% + funding real. Um trade por vez por simbolo. 2020-01 a 2026-11.

CONTROLE
--------
Placebo: mesmo simbolo, mesmo horario, 5 dias aleatorios a ate 60 dias do sinal,
sem deposito de insider >= 0.01% no dia. Excesso = liquido - media do placebo.

CRITERIO (todos juntos)
-----------------------
1. n >= 100. 2. Liquido medio com IC95 > 0 (bootstrap por semana).
3. Excesso com IC95 > 0. 4. Liquido > 0 nas duas metades.
Descritivo: por faixa de tamanho (0.1-0.5%, 0.5-2%, >= 2%), por ano, mediana,
sem os 3 maiores.
"""

import json
import os
import random
import statistics
from collections import defaultdict
from datetime import datetime, timezone

import replay_deslistagem as D
import replay_fluxo_spot_perp as F

DIA = 86_400_000
H = 3_600_000
LIMIAR, LIMIAR_PL = 0.001, 0.0001
DUR = 7 * DIA
CUSTO = 0.18
N_PL, JAN_PL, SEED = 5, 60, 42
EI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "exchange-inflows")


def main():
    mapa = json.load(open(os.path.join(EI, "mapa.json")))
    por_contrato = defaultdict(list)
    for sym, v in mapa.items():
        por_contrato[v["contrato"]].append(sym)
    linhas = json.load(open(os.path.join(EI, "cache", "insiders.json")))
    ev = defaultdict(dict)
    for x in linhas:
        d = int(datetime.fromisoformat(x["dia"]).replace(tzinfo=timezone.utc).timestamp() * 1000)
        for s in por_contrato[x["token_address"]]:
            ev[s][d] = x["frac"]
    rng = random.Random(SEED)
    res = []
    for s, dias in sorted(ev.items()):
        sinais = sorted(d for d, f in dias.items() if f >= LIMIAR)
        if not sinais:
            continue
        t0, t1 = sinais[0] - 70 * DIA, sinais[-1] + 70 * DIA
        try:
            h1 = D.klines("futures/um", s, t0, t1)
        except Exception:
            continue
        if not h1:
            continue
        D.funding(s, t0, t1)
        fund = []
        for m in D._meses(t0, t1):
            fp = os.path.join(D.DIR_VISION, f"funding_{s}_{m}.json")
            if os.path.exists(fp):
                fund += [tuple(x) for x in json.load(open(fp))]
        fund.sort()

        def ret(ent):
            sai = ent + DUR
            if ent not in h1 or sai not in h1 or not h1[ent][0]:
                return None
            br = -100 * (h1[sai][0] / h1[ent][0] - 1)
            return br - CUSTO + 100 * sum(r for ts, r in fund if ent <= ts < sai), br

        livre = 0
        for d in sinais:
            ent = d + DIA
            if ent < livre or not (F.INICIO <= d):
                continue
            x = ret(ent)
            if x is None:
                continue
            pl = []
            for _ in range(60):
                if len(pl) >= N_PL:
                    break
                e = d + rng.randint(-JAN_PL, JAN_PL) * DIA
                if e == d or dias.get(e, 0) >= LIMIAR_PL:
                    continue
                y = ret(e + DIA)
                if y:
                    pl.append(y[0])
            res.append({"sym": s, "ent": ent, "frac": dias[d] * 100, "liq": x[0], "bruto": x[1],
                        "excesso": x[0] - sum(pl) / len(pl) if pl else None})
            livre = ent + DUR

    m = lambda v: sum(v) / len(v) if v else float("nan")
    fm = lambda b: "n/a" if b is None else f"{b[0]:+.2f}%  IC95 [{b[1]:+.2f}, {b[2]:+.2f}]  n={b[3]}"
    meio = sorted(t["ent"] for t in res)[len(res) // 2]
    b, ex = F.boot(res, "liq", 0.95), F.boot(res, "excesso", 0.95)
    h1m, h2m = m([t["liq"] for t in res if t["ent"] < meio]), m([t["liq"] for t in res if t["ent"] >= meio])
    print("=" * 90 + "\nESTUDO 100 -- deposito de insider em corretora, vendido 7 dias\n" + "=" * 90)
    print(f"  simbolos com evento {len({t['sym'] for t in res})}")
    print(f"  liquido   {fm(b)}")
    print(f"  excesso   {fm(ex)}")
    print(f"  bruto {m([t['bruto'] for t in res]):+.2f}% | mediana {statistics.median([t['liq'] for t in res]):+.2f}%"
          f" | acerto {m([t['liq'] > 0 for t in res])*100:.0f}% | pior {min(t['liq'] for t in res):+.1f}%")
    print(f"  metades: 1a {h1m:+.2f}% | 2a {h2m:+.2f}%")
    print(f"  sem os 3 maiores: {m([t['liq'] for t in sorted(res, key=lambda t: -t['liq'])[3:]]):+.2f}%")
    for lo, hi in ((0.1, 0.5), (0.5, 2), (2, 1e9)):
        print(f"  deposito {lo}-{hi:g}%: {fm(F.boot([t for t in res if lo <= t['frac'] < hi], 'liq', 0.95))}")
    pa = defaultdict(list)
    for t in res:
        pa[datetime.fromtimestamp(t["ent"] / 1000, timezone.utc).year].append(t["liq"])
    print("  por ano: " + " | ".join(f"{a} {m(v):+.2f} ({len(v)})" for a, v in sorted(pa.items())))
    ok = b and ex and b[3] >= 100 and b[1] > 0 and ex[1] > 0 and h1m > 0 and h2m > 0
    print(f"  DECISAO: {'PASSA' if ok else 'NAO PASSA'}")


if __name__ == "__main__":
    main()
