"""
Estudos 193 e 194 (29/12/2026) -- PRE-REGISTRADOS antes de cruzar os sinais com qualquer preco; antes do
registro so contei sinais. Uma tentativa cada, sem variante. Dados do FRED (dados em cache_macro/).

193 -- DISPARO DO VIX, comprar 7 dias.
 HIPOTESE: quando o medo na bolsa americana dispara num dia, fundos cortam risco em tudo, inclusive cripto, por
 regra e nao por opiniao; passada a venda forcada, o preco volta. Sentido fixo: COMPRAR.
 SINAL: fechamento do VIX >= 15% acima do dia util anterior; sinal novo so com mais de 7 dias do ultimo.
 TRADE: compra BTC e ETH (metade cada, a vista na Binance) na abertura de 00:00 UTC seguinte ao fechamento
 americano, vende 7 dias depois. Custo 0.2%.
 CONTROLE: media dos trades iguais abertos em todos os dias de -90 a +90 em volta, fora de -7 a +7.
 Bootstrap por mes de entrada.

194 -- LIQUIDEZ LIQUIDA DO FED, ficar comprado em BTC.
 HIPOTESE (a mais repetida do mercado): balanco do Fed - conta do Tesouro - recompra reversa subindo = dinheiro
 entrando em ativos de risco. Sentido fixo: COMPRADO quando sobe.
 SINAL: WALCL - WTREGEN - RRPONTSYD na quarta-feira, maior que 4 semanas antes. Publicado na quinta (16h30 de NY).
 TRADE: BTC da sexta 00:00 UTC a sexta seguinte quando o sinal e de alta; fora quando e de baixa. Custo
 de 0.1% por semana comprada que muda de lado (entrada ou saida).
 CONTROLE: as semanas de baixa. Bootstrap por blocos de 8 semanas (o sinal dura).

CRITERIO (2 testes, IC de 97.5%): PASSA se o liquido medio e a diferenca contra o controle tiverem o IC inteiro > 0
e os dois forem > 0 nas duas metades da amostra. n < 30 ou < 20 meses: SEM AMOSTRA.
LIMITE: valores do FRED sao os revisados; o balanco quase nao e revisado.

Uso: python replay_macro.py
"""
import csv, os, random, time
from datetime import date, datetime, timedelta, timezone
import dados_diarios as DD
DIA, DIR = DD.DIA, os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_macro")
ler = lambda s: [(date.fromisoformat(a), float(b)) for a, b in list(csv.reader(open(os.path.join(DIR, s + ".csv"))))[1:] if b not in ("", ".")]
ms = lambda d: int(datetime(d.year, d.month, d.day, tzinfo=timezone.utc).timestamp() * 1000)
P = {s: {t: v[0] for t, v in DD.ler("spot", s, "2026-11").items()} for s in ("BTCUSDT", "ETHUSDT")}
med = lambda x: sum(x) / len(x)


def boot(grupos, f, rot, q=.025, n=5000):
    ks, rnd, o = list(grupos), random.Random(42), []
    for _ in range(n):
        v = f([x for k in (rnd.choice(ks) for _ in ks) for x in grupos[k]])
        if v is not None: o.append(v)
    o.sort(); m = f([x for g in grupos.values() for x in g])
    print(f"  {rot:<34} {m:+7.3f}%  IC{100 * (1 - q):g} [{o[int(len(o) * q / 2)]:+.3f}, {o[int(len(o) * (1 - q / 2)) - 1]:+.3f}]")
    return o[int(len(o) * q / 2)]


def r7(a, moedas=("BTCUSDT", "ETHUSDT")):
    v = [100 * (P[s][a + 7 * DIA] / P[s][a] - 1) for s in moedas if a in P[s] and a + 7 * DIA in P[s]]
    return med(v) if len(v) == len(moedas) else None


def e193():
    v, ult, ts = [x for x in ler("VIXCLS") if x[0] >= date(2017, 8, 17)], None, []
    for (_, x), (d, y) in zip(v, v[1:]):
        if 100 * (y / x - 1) < 15 or (ult and (d - ult).days <= 7): continue
        ult, a = d, ms(d + timedelta(1)); r = r7(a)
        if r is None: continue
        c = [z for j in range(-90, 91) if abs(j) > 7 for z in [r7(a + j * DIA)] if z is not None]
        ts.append({"d": d, "liq": r - .2, "dif": r - med(c), "btc": r7(a, ("BTCUSDT",)) - .2})
    g = {}
    for t in ts: g.setdefault((t["d"].year, t["d"].month), []).append(t)
    print(f"=== 193 VIX +15% no dia, comprar BTC e ETH 7d: {len(ts)} trades, {len(g)} meses")
    if len(ts) < 30 or len(g) < 20: print("DECISAO: SEM AMOSTRA"); return
    ic = [boot(g, lambda x, k=k: med([t[k] for t in x]), "DECIDE " + n) for k, n in (("liq", "liquido"), ("dif", "diferenca do controle"))]
    fechar(ts, ic, lambda x: (med([t["liq"] for t in x]), med([t["dif"] for t in x])))
    boot(g, lambda x: med([t["btc"] for t in x]), "so BTC, IC95", .05)
    xs = sorted(ts, key=lambda t: t["liq"]); print(f"  mediana {xs[len(xs) // 2]['liq']:+.2f}% | positivos {sum(t['liq'] > 0 for t in ts)}/{len(ts)} |", "; ".join(f"{t['d']} {t['liq']:+.0f}%" for t in xs[:3] + xs[-3:]))


def e194():
    W, T, R = dict(ler("WALCL")), dict(ler("WTREGEN")), dict(ler("RRPONTSYD"))
    q = [(d, (W[d] - T[d]) / 1000 - next(R[d - timedelta(j)] for j in range(7) if d - timedelta(j) in R)) for d in sorted(W) if d in T and d >= date(2017, 7, 1)]
    ts, ant = [], False
    for i in range(4, len(q)):
        d, up = q[i][0], q[i][1] > q[i - 4][1]; r = r7(ms(d + timedelta(2)), ("BTCUSDT",))
        if r is None: continue
        ts.append({"d": d, "up": up, "r": r, "liq": r - (.1 if up != ant else 0)}); ant = up
    g = {}
    for i, t in enumerate(ts): g.setdefault(i // 8, []).append(t)
    on = lambda x: med([t["liq"] for t in x if t["up"]]) if any(t["up"] for t in x) else None
    df = lambda x: med([t["liq"] for t in x if t["up"]]) - med([t["r"] for t in x if not t["up"]]) if len({t["up"] for t in x}) == 2 else None
    print(f"\n=== 194 liquidez do Fed subindo, BTC comprado na semana: {len(ts)} semanas, {sum(t['up'] for t in ts)} compradas")
    ic = [boot(g, on, "DECIDE liquido por semana"), boot(g, df, "DECIDE diferenca do controle")]
    fechar(ts, ic, lambda x: (on(x), df(x)))
    for a in range(2017, 2027):
        x = [t for t in ts if t["d"].year == a]
        if len({t["up"] for t in x}) == 2: print(f"    {a}: alta {on(x):+.2f}% (n={sum(t['up'] for t in x)}) | baixa {med([t['r'] for t in x if not t['up']]):+.2f}%")


def fechar(ts, ic, f):
    h = len(ts) // 2; a, b = f(ts[:h]), f(ts[h:])
    print(f"  metades (liquido, diferenca): ate {ts[h - 1]['d']} {a[0]:+.2f} / {a[1]:+.2f} | depois {b[0]:+.2f} / {b[1]:+.2f}")
    crit = [x > 0 for x in ic] + [min(a + b) > 0]; print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA", "\ndescritivos (nao decidem):")


if __name__ == "__main__":
    e193(); e194()
