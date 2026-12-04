"""
Estudo 103 -- a hora antes da cobranca do funding.
PRE-REGISTRADO em 04/12/2026, antes de rodar.

HIPOTESE: com funding extremo, parte do lado lotado fecha a posicao logo antes da
cobranca para nao pagar; isso empurra o preco contra ele na hora anterior.

UNIVERSO: perpetuos USDT-M no top 50 de volume do dia (cache do estudo 55/57),
2020-01 a 2026-09, candles de 1h e funding real (horarios reais de cada contrato).
SINAL: cobranca em T com |taxa| >= 0.05% (a taxa prevista e publica antes de T; usa-se
a realizada como aproximacao). Taxa > 0 (comprados pagam) -> venda; < 0 -> compra.
ENTRADA: abertura do candle T-1h. SAIDA: abertura de T (antes da cobranca).
Custo 0.18%. Placebo: mesmo simbolo e lado, nas cobrancas a ate 30 dias com
|taxa| < 0.01%. Descritivo: hora seguinte (T -> T+1h) e faixas de taxa.
CRITERIO: n >= 200; liquido com IC95 > 0; excesso com IC95 > 0; metades > 0.
"""
import json, os, random, statistics
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import replay_continuacao_top20 as T
import replay_deslistagem as D
import replay_fluxo_spot_perp as F
import replay_sfp as S

DIA, H, CUSTO, LIM, LIM_PL = 86_400_000, 3_600_000, 0.18, 0.0005, 0.0001


def main():
    syms = T.simbolos()
    with ThreadPoolExecutor(16) as ex:
        vols = dict(zip(syms, ex.map(T.diario, syms)))
    vols = {s: v for s, v in vols.items() if v}
    T.TOP = 50
    rk = T.ranking(vols)
    alguma = sorted({s for d, v in rk.items() if F.INICIO <= d < F.FIM for s in v})
    rng = random.Random(42)
    res, dep = [], []
    for s in alguma:
        ms = S.meses(s, rk)
        h1 = {}
        for m in ms:
            h1.update({ts: v[:5] for ts, v in F.klines_mes("futures/um", s, m).items() if v[0] > 0})
        if not h1:
            continue
        D.funding(s, F.INICIO - 40 * DIA, F.FIM)
        fund = []
        for m in ms:
            fp = os.path.join(D.DIR_VISION, f"funding_{s}_{m}.json")
            if os.path.exists(fp):
                fund += [(ts // H * H, r) for ts, r in json.load(open(fp))]
        fund.sort()
        calmos = [ts for ts, r in fund if abs(r) < LIM_PL]
        for ts, r in fund:
            if abs(r) < LIM or s not in rk.get(ts // DIA * DIA, ()) or not (F.INICIO <= ts < F.FIM):
                continue
            a, b, c = h1.get(ts - H), h1.get(ts), h1.get(ts + H)
            if not a or not b:
                continue
            lado = -1 if r > 0 else 1
            br = lado * 100 * (b[0] / a[0] - 1)
            pl = []
            cand = [t for t in calmos if 0 < abs(t - ts) <= 30 * DIA]
            for t in rng.sample(cand, min(5, len(cand))):
                x, y = h1.get(t - H), h1.get(t)
                if x and y:
                    pl.append(lado * 100 * (y[0] / x[0] - 1))
            res.append({"sym": s, "ent": ts - H, "taxa": abs(r) * 100, "bruto": br, "liq": br - CUSTO,
                        "excesso": br - sum(pl) / len(pl) if pl else None,
                        "depois": lado * 100 * (c[0] / b[0] - 1) if c else None})
    m = lambda v: sum(v) / len(v) if v else float("nan")
    fm = lambda b: "n/a" if b is None else f"{b[0]:+.3f}%  IC95 [{b[1]:+.3f}, {b[2]:+.3f}]  n={b[3]}"
    meio = sorted(t["ent"] for t in res)[len(res) // 2]
    b, ex, br = F.boot(res, "liq", .95), F.boot(res, "excesso", .95), F.boot(res, "bruto", .95)
    h1m, h2m = m([t["liq"] for t in res if t["ent"] < meio]), m([t["liq"] for t in res if t["ent"] >= meio])
    print("ESTUDO 103 -- hora antes da cobranca do funding extremo")
    print(f"  bruto   {fm(br)}\n  liquido {fm(b)}\n  excesso {fm(ex)}")
    print(f"  metades {h1m:+.3f} / {h2m:+.3f} | hora seguinte (mesmo lado) {fm(F.boot(res, 'depois', .95))}")
    for lo, hi in ((0.05, 0.1), (0.1, 0.3), (0.3, 99)):
        print(f"  taxa {lo}-{hi}%: bruto {fm(F.boot([t for t in res if lo <= t['taxa'] < hi], 'bruto', .95))}")
    ok = b and ex and b[3] >= 200 and b[1] > 0 and ex[1] > 0 and h1m > 0 and h2m > 0
    print("  DECISAO:", "PASSA" if ok else "NAO PASSA")


if __name__ == "__main__":
    main()
