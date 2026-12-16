"""Estudo 153 -- execucao passiva (maker) no sinal do 77. Pre-registro em claude/estudos-avulsos.md (16/12/2026)."""
import statistics as st
from datetime import date, timedelta
import replay_momentum_ny as M

MAKER, TAKER = 0.02, 0.06  # % por perna (taker 0.05 + 0.01 slippage)
MIN = 60_000


def perna(k, t, lado, w):
    """lado = +1 compra, -1 venda. Retorna (preco, taxa, encheu)."""
    p = k[t][0]
    for i in range(w):
        c = k.get(t + i * MIN)
        if c and ((lado == 1 and c[2] < p) or (lado == -1 and c[1] > p)):
            return p, MAKER, True
    c = k.get(t + w * MIN)
    return (c[0] if c else p), TAKER, False


def rodar(sym, w):
    k, fund = M.carregar(sym)
    d, d1, hist, out = date(2019, 12, 2), date(2026, 9, 29), [], []
    while d <= d1:
        if d.weekday() < 5:
            t0, t1, te, ts = M.ms(d, 9, 30), M.ms(d, 9, 59), M.ms(d, 10, 0), M.ms(d, 16, 0)
            a, b, e, s = k.get(t0), k.get(t1), k.get(te), k.get(ts)
            if a and b and e and s and a[0] > 0:
                r = b[3] / a[0] - 1
                if len(hist) >= 90 and abs(r) >= st.median(hist[-90:]) and r != 0:
                    lado = 1 if r > 0 else -1
                    pe, fe, ce = perna(k, te, lado, w)
                    ps, fs, cs = perna(k, ts, -lado, w)
                    tin = te if ce else te + w * MIN
                    tout = ts if cs else ts + w * MIN
                    f = -lado * 100 * sum(x for t, x in fund if tin <= t < tout)
                    bruto = lado * 100 * (ps / pe - 1)
                    bt = lado * 100 * (s[0] / e[0] - 1)
                    out.append({"ent": te, "lado": lado, "bruto": bruto, "liq": bruto - fe - fs + f,
                                "taker": bt - 2 * TAKER + f, "ce": ce, "cs": cs, "b77": bt})
                hist.append(abs(r))
        d += timedelta(days=1)
    return out


def media(xs, c="liq"):
    return sum(x[c] for x in xs) / len(xs) if xs else float("nan")


def main():
    for w in (5, 1, 15):
        res = {s: rodar(s, w) for s in ("BTCUSDT", "ETHUSDT")}
        todos = res["BTCUSDT"] + res["ETHUSDT"]
        A = [x for x in todos if x["ent"] < M.CORTE_B]
        B = [x for x in todos if x["ent"] >= M.CORTE_B]
        L = M.boot(todos)
        print(f"\n=== janela {w} min {'(DECIDE)' if w == 5 else '(descritivo)'}")
        print(f"liquido maker: {M.fmt(L)}")
        print(f"77 so taker realista: {M.fmt(M.boot(todos, 'taker'))}")
        print(f"A {media(A):+.3f}% | B {media(B):+.3f}% | BTC {media(res['BTCUSDT']):+.3f}% | ETH {media(res['ETHUSDT']):+.3f}%")
        print(f"enche entrada {sum(x['ce'] for x in todos)/len(todos):.0%} | saida {sum(x['cs'] for x in todos)/len(todos):.0%}")
        cheia = [x for x in todos if x["ce"]]; fb = [x for x in todos if not x["ce"]]
        print(f"bruto 77 (preco de 10:00): entrada cheia {media(cheia,'b77'):+.3f}% (n={len(cheia)}) | fallback {media(fb,'b77'):+.3f}% (n={len(fb)})")
        print(f"bruto efetivo maker {media(todos,'bruto'):+.3f}% vs 77 {media(todos,'b77'):+.3f}%")
        if w == 5:
            ok = L and L[1] > 0 and media(A) > 0 and media(B) > 0 and all(media(res[s]) > 0 for s in res)
            print(f"DECISAO: {'PASSA' if ok else 'NAO PASSA'}")


if __name__ == "__main__":
    main()
