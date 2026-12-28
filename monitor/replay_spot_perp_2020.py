"""
Estudo 174 (28/12/2026) -- repeticao do 173 em dado que ele nunca viu (2020-22).
PRE-REGISTRADO antes de baixar os candles de 2020-22 e de olhar qualquer retorno. Tentativa unica.

POR QUE: o 173 (2023-26) falhou por um fio: liquido +0.970% IC95 [-0.017, +1.968], excesso
+0.668% [+0.025, +1.329], excesso - placebo +0.649% [-0.308, +1.585], n=508. Mudar a regra sobre
2023-26 seria garimpo. A mesma regra congelada em outro periodo nao e.
CONTRA: o estudo 55 (mesma tese em saltos de 1h, 2020-26) saiu ao contrario.

REGRA: identica a do 173 (funcao trades() importada, sem copia): |r(d)| >= 2 desvios de 30 dias;
fluxo spot - fluxo perp >= p80 dos 60 dias = a favor; <= p20 = contra; entra d+1 01:00 UTC, sai
em 72 h; custo 0.18% e funding real; excesso sobre os outros do top 20; placebo -720 h.
DIFERENCA UNICA: a lista de perpetuos vem de monthly/klines (inclui os mortos antes de 2023, como
LUNA e SRM), porque a do 173 vem do bookDepth, que so existe desde 2023.
AMOSTRA: entradas de 01/03/2020 com saida antes de 01/03/2023 (o 173 comeca nesse dia).

CRITERIO (bootstrap por semana, 5000, semente 42). PASSA se todos:
  1) so na repeticao, media > 0 no liquido, no excesso e no excesso - placebo;
  2) juntando 173 + 174 (2020-26), os tres com IC97.5 inteiro > 0 (97.5 e nao 95 porque e a
     segunda olhada na mesma regra);
  3) liquido medio > 0 em 2020-21 e em 2022-02/2023.
n < 30 na repeticao = SEM AMOSTRA.
DESCRITIVOS (nao decidem): IC95 so da repeticao; so "spot puxou" e so "perpetuo puxou"; por ano;
BTC+ETH x resto; sem os 3 maiores.

Uso (de dentro de monitor/): python replay_spot_perp_2020.py baixar | relatorio
"""
import json, os, random, sys, time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import dados_diarios as DD
import replay_deslistagem as D
import replay_livro as L
import replay_spot_perp as S

H, DIA = D.H, D.DIA
ms = lambda a, m, d=1: int(datetime(a, m, d, tzinfo=timezone.utc).timestamp() * 1000)
ATE = "2023-02"
T0, T1, T_MEIO = ms(2020, 3), ms(2023, 3), ms(2022, 1)
DIR_174 = os.path.join(D.DIR_VISION, "k1d_spot_perp_2020")
ARQ_RANK = os.path.join(D.DIR_VISION, "ranking_2020_22.json")


def rank_174():
    if not os.path.exists(ARQ_RANK):
        r = DD.ranking(DD.perpetuos(), ATE, ms(2020, 1), T1)
        json.dump({k: sorted(v) for k, v in r.items()}, open(ARQ_RANK, "w"))
    return {int(k): set(v) for k, v in json.load(open(ARQ_RANK)).items()}


def baixar():
    DD.baixar("futures/um", DD.perpetuos(), ATE)
    pares = sorted({x for v in rank_174().values() for x in v})
    DD.baixar("spot", sorted({c for s in pares for c in S.candidatos_spot(s)}), ATE)
    os.makedirs(DIR_174, exist_ok=True)
    for s in pares:
        nome, spot = next(((c, x) for c in S.candidatos_spot(s) for x in [DD.ler("spot", c, ATE)] if x), (None, {}))
        json.dump({"spot_nome": nome, "perp": DD.ler("futures/um", s, ATE), "spot": spot}, open(os.path.join(DIR_174, f"{s}.json"), "w"))
    print("pares que passaram pelo top 20:", len(pares), flush=True)
    DD.precarregar_1h(pares, T0 - 40 * DIA, T1 - 1)
    with ThreadPoolExecutor(16) as ex:
        list(ex.map(lambda s: D.funding(s, T0, T1 - 1), pares))
    print("precos 1h e funding prontos", flush=True)


def boot(ts, chave, rot, q=.05, n_boot=5000):
    g = defaultdict(list)
    for t in ts:
        if t[chave] is not None:
            g[t["ent"] // (7 * DIA)].append(t[chave])
    gs = list(g.values()); n = sum(map(len, gs))
    if not n:
        print(f"  {rot:<46} n=0"); return None
    m = sum(map(sum, gs)) / n
    rnd, o = random.Random(42), []
    for _ in range(n_boot):
        am = [gs[rnd.randrange(len(gs))] for _ in gs]
        o.append(sum(map(sum, am)) / sum(map(len, am)))
    o.sort(); a, b = o[int(n_boot * q / 2)], o[int(n_boot * (1 - q / 2)) - 1]
    print(f"  {rot:<46} n={n:>5} media {m:+7.3f}% IC{100*(1-q):g} [{a:+7.3f}, {b:+7.3f}]")
    return m, a, b


def rodar(rank, dir_k, t0, t1, ini_1h):
    S.DIR_K, S.T_ENT0, S.T_FIM = dir_k, t0, t1
    L.K.clear()
    L.K.update(DD.precarregar_1h(sorted({x for v in rank.values() for x in v}), ini_1h, t1 - 1))
    return S.trades(rank)


def relatorio():
    dir173, fim173 = S.DIR_K, S.T_FIM
    novos = rodar(rank_174(), DIR_174, T0, T1, T0 - 40 * DIA)
    velhos = rodar(L.ranking(), dir173, T1, fim173, L.T_INI - 40 * DIA)
    print(f"repeticao (2020-03 a 2023-02): {len(novos)} trades | 173 (2023-03 a 2026-11): {len(velhos)} (esperado 508)")
    ch = [("liq", "liquido"), ("exc", "excesso sobre o top 20"), ("dpl", "excesso - placebo")]
    print("REPETICAO SOZINHA (decide pela media; IC95 descritivo)")
    a = [boot(novos, c, r) for c, r in ch]
    print("JUNTANDO 173 + 174 (decide, IC97.5)")
    b = [boot(novos + velhos, c, r, .025) for c, r in ch]
    med = lambda x: sum(t["liq"] for t in x) / len(x) if x else float("nan")
    p1, p2 = [t for t in novos if t["ent"] < T_MEIO], [t for t in novos if t["ent"] >= T_MEIO]
    print(f"  liquido 2020-21 {med(p1):+.3f}% (n={len(p1)}) | 2022-02/2023 {med(p2):+.3f}% (n={len(p2)})")
    crit = [all(x and x[0] > 0 for x in a), all(x and x[1] > 0 for x in b), med(p1) > 0 and med(p2) > 0]
    print("criterios:", crit, "\nDECISAO:", "SEM AMOSTRA" if len(novos) < 30 else "PASSA" if all(crit) else "NAO PASSA")
    print("descritivos da repeticao (nao decidem):")
    for rot, f in [("so spot puxou", lambda t: t["quem"] == "spot"), ("so perpetuo puxou", lambda t: t["quem"] == "perp"),
                   ("BTC+ETH", lambda t: t["s"] in ("BTCUSDT", "ETHUSDT")), ("resto", lambda t: t["s"] not in ("BTCUSDT", "ETHUSDT")),
                   ("2020", lambda t: t["ent"] < ms(2021, 1)), ("2021", lambda t: ms(2021, 1) <= t["ent"] < ms(2022, 1)), ("2022+", lambda t: t["ent"] >= ms(2022, 1))]:
        x = [t for t in novos if f(t)]
        boot(x, "liq", rot + " liq"); boot(x, "exc", rot + " excesso")
    xs = sorted(novos, key=lambda t: t["liq"])
    boot(xs[:-3], "liq", "sem os 3 maiores liq")
    print(f"  mediana {xs[len(xs)//2]['liq']:+.3f}% | positivos {sum(t['liq']>0 for t in xs)}/{len(xs)}")
    for t in xs[:3] + xs[-3:]:
        print(f"    {t['s']:<14} {datetime.fromtimestamp(t['ent']/1000, timezone.utc):%Y-%m-%d} {t['quem']} lado {t['lado']:+d} ret {t['r']:+.2f}% liq {t['liq']:+.2f}%")


if __name__ == "__main__":
    t = time.time(); {"baixar": baixar, "relatorio": relatorio}[sys.argv[1]](); print(f"[{time.time()-t:.0f}s]", file=sys.stderr)
