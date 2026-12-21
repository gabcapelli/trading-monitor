"""
Estudo 166 (21/12/2026) -- o token que ja tem perp na Binance estreia na Coinbase: operar o
perp da Binance nas 72h depois da primeira hora de negociacao na Coinbase. PRE-REGISTRADO
antes de cruzar qualquer preco com as datas. Tentativa unica.

HIPOTESE: a Coinbase abre o token ao varejo dos EUA (fluxo novo de compra, o "efeito Coinbase"
de 2017-21). Duas leituras opostas: (a) o fluxo novo continua depois da abertura (comprar);
(b) a alta veio no aviso e na abertura, e devolve (vender, "sell the news"). Por isso o
sentido sai do desenvolvimento, e o teste decide.

EVENTOS: primeira vela de 1h de cada ativo na Coinbase Exchange, em qualquer par
(`coinbase_estreias.py`, API publica, so o horario; 852 produtos, deslistados inclusive).
Entra se: estreia na Coinbase >= 01/03/2020; o ativo tem perp USDT-M na Binance estreado
>= 35 dias antes (perps_vision.json do repo binance-listings; com 35 dias o placebo -30d
sempre cabe no perp); fora BTC, ETH, stablecoin e nao-cripto. Perp escolhido = o ticker
do ativo mais recente estreado ate 35 dias antes. Perp sem vela na entrada ou na saida
(ja deslistado) = fora, contado.

OPERACAO: entrada na abertura da hora (inicio da primeira vela + 2h), ou seja, >= 1h
depois de a Coinbase abrir (o papel roda de hora em hora); saida 72h depois, na abertura.
Sem stop (janela curta).
- `ret` = abertura(saida) / abertura(entrada) - 1 no perp da Binance; `s` = +1 comprado, -1 vendido.
- `liq` = s * ret - 0.18% - s * funding real (funding positivo: comprado paga).
- `exc` = s * (ret - ret do perp BTCUSDT nas mesmas horas).
- `plac` = o mesmo `exc` 30 dias antes (mesmo token, mesmo sentido, mesmas horas do dia).
DESENHO: desenvolvimento = estreias antes de 01/01/2023; s = sinal da media do excesso BRUTO
(ret - ret BTC) no desenvolvimento. Teste = estreias de 01/01/2023 em diante, com esse s.
CRITERIO (teste, bootstrap por MES de entrada, IC95, 5000): PASSA se liq > 0, exc > 0 e
exc - plac > 0, os tres com IC95 inteiro acima de zero (o criterio do 158).
Se passar, vai para papel, nao para dinheiro real.
DESCRITIVOS (nao decidem): o desenvolvimento com s; mediana e % positivos; por ano;
horizontes de 24h e 7d; o excesso nas 72h ANTES da entrada (a alta ja veio?); maiores e
menores trades.

Uso: python replay_coinbase_listagem.py eventos | baixar | relatorio
"""
import importlib.util, json, os, random, statistics, sys, time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import replay_deslistagem as D

BL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "binance-listings")
sp = importlib.util.spec_from_file_location("bl_estudo", os.path.join(BL, "estudo.py"))
B = importlib.util.module_from_spec(sp); sp.loader.exec_module(B)
H, DIA, CUSTO = D.H, D.DIA, 0.18
ESTREIAS = os.path.join(D.DIR_ANUNCIOS, "coinbase_estreias.json")
SAIDA = os.path.join(D.DIR_ANUNCIOS, "estudo166_trades.json")
INICIO = int(datetime(2020, 3, 1, tzinfo=timezone.utc).timestamp() * 1000)
CORTE = int(datetime(2023, 1, 1, tzinfo=timezone.utc).timestamp() * 1000)
IDADE, HOLD, ATRASO, PLAC = 35 * DIA, 72 * H, 2 * H, 30 * DIA


def eventos():
    est = json.load(open(os.path.join(BL, "cache", "perps_vision.json")))["estreia"]
    info = json.load(open(os.path.join(BL, "cache", "exchangeinfo.json"), encoding="utf-8"))["symbols"]
    tipo = {s["symbol"]: s.get("underlyingType") for s in info}
    cb = json.load(open(ESTREIAS))
    primeira = {}
    for prod, t in cb.items():
        if t is not None:
            b = prod.split("-")[0]
            primeira[b] = min(primeira.get(b, t), t)
    perps = defaultdict(list)
    for s, d in est.items():
        if d is not None and s.endswith("USDT"):
            perps[B.base_do_ativo(s)].append((d * DIA, s))
    hoje = int(time.time() * 1000)
    out, motivo = [], Counter()
    for b, t in sorted(primeira.items(), key=lambda kv: kv[1]):
        t_cb = t * 1000 // H * H
        cand = sorted(x for x in perps.get(b, []) if tipo.get(x[1], "COIN") == "COIN")
        if b in ("BTC", "ETH") or b in B.STABLE or b in B.NAO_CRIPTO:
            motivo["BTC/ETH/stable/nao-cripto"] += 1
        elif t_cb < INICIO:
            motivo["estreia na Coinbase antes de 03/2020"] += 1
        elif not cand:
            motivo["sem perp na Binance"] += 1
        elif t_cb + ATRASO + 7 * DIA > hoje - 2 * DIA:
            motivo["recente demais"] += 1
        else:
            velhos = [x for x in cand if x[0] <= t_cb - IDADE]
            if not velhos:
                motivo["perp com menos de 35 dias (ou depois da Coinbase)"] += 1
            else:
                out.append({"base": b, "sym": velhos[-1][1], "t_cb": t_cb, "ent": t_cb + ATRASO})
    return out, motivo


def ret(serie, a, b):
    pa, pb = D.abertura(serie, a), D.abertura(serie, b)
    return pb / pa - 1 if pa and pb else None


def series(e):
    a = e["ent"] - PLAC - 3 * DIA
    z = e["ent"] + 7 * DIA
    return D.klines("futures/um", e["sym"], a, z)


def baixar(ev):
    t0 = time.time()
    D.klines("futures/um", "BTCUSDT", INICIO - 40 * DIA, int(time.time() * 1000))

    def um(e):
        series(e)
        for x in (e["ent"], e["ent"] - PLAC):
            D.funding(e["sym"], x, x + 7 * DIA)
        return e["base"]
    with ThreadPoolExecutor(8) as ex:
        for i, _ in enumerate(ex.map(um, ev), 1):
            if i % 25 == 0 or i == len(ev):
                print(i, "de", len(ev), f"{time.time()-t0:.0f}s", flush=True)


def medir(ev):
    btc = D.klines("futures/um", "BTCUSDT", INICIO - 40 * DIA, int(time.time() * 1000))
    tr, fora = [], Counter()
    for e in ev:
        k = series(e)
        E = e["ent"]
        r = {h: ret(k, E, E + h) for h in (24 * H, HOLD, 7 * DIA)}
        rb = {h: ret(btc, E, E + h) for h in r}
        if r[HOLD] is None or rb[HOLD] is None:
            fora["perp sem vela na entrada/saida"] += 1
            continue
        P = E - PLAC
        rp, rpb = ret(k, P, P + HOLD), ret(btc, P, P + HOLD)
        pre, preb = ret(k, E - HOLD, E), ret(btc, E - HOLD, E)
        tr.append({**e, "ret": r[HOLD] * 100, "rbtc": rb[HOLD] * 100,
                   "fund": D.funding(e["sym"], E, E + HOLD) * 100,
                   "x24": None if r[24 * H] is None or rb[24 * H] is None else (r[24 * H] - rb[24 * H]) * 100,
                   "x7d": None if r[7 * DIA] is None or rb[7 * DIA] is None else (r[7 * DIA] - rb[7 * DIA]) * 100,
                   "xplac": None if rp is None or rpb is None else (rp - rpb) * 100,
                   "xpre": None if pre is None or preb is None else (pre - preb) * 100})
    return tr, fora


def boot(itens, f, n=5000, seed=166):
    g = defaultdict(list)
    for t in itens:
        v = f(t)
        if v is not None:
            g[datetime.fromtimestamp(t["ent"] / 1000, timezone.utc).strftime("%Y-%m")].append(v)
    xs = [v for vs in g.values() for v in vs]
    if not xs:
        return 0, None, None, 0
    ks, rng, ms = list(g), random.Random(seed), []
    for _ in range(n):
        a = [v for k in (rng.choice(ks) for _ in ks) for v in g[k]]
        ms.append(sum(a) / len(a))
    ms.sort()
    return sum(xs) / len(xs), ms[int(.025 * n)], ms[int(.975 * n)], len(xs)


def linha(rot, itens, f):
    m, lo, hi, n = boot(itens, f)
    if lo is None:
        return f"  {rot:<34} n=0"
    return f"  {rot:<34} {m:+7.2f}%  IC95 [{lo:+6.2f}, {hi:+6.2f}]  n={n}"


def relatorio(ev, motivo):
    tr, fora = medir(ev)
    json.dump(tr, open(SAIDA, "w"), indent=0)
    print("Fora na contagem:", dict(motivo))
    print("Fora na medida:", dict(fora))
    dev = [t for t in tr if t["t_cb"] < CORTE]
    tes = [t for t in tr if t["t_cb"] >= CORTE]
    mdev = statistics.mean(t["ret"] - t["rbtc"] for t in dev)
    s = 1 if mdev > 0 else -1
    print(f"\nDesenvolvimento ({len(dev)} trades, estreias antes de 2023): excesso bruto comprado "
          f"{mdev:+.2f}% -> sentido = {'COMPRADO' if s > 0 else 'VENDIDO'}")
    liq = lambda t: s * t["ret"] - CUSTO - s * t["fund"]
    exc = lambda t: s * (t["ret"] - t["rbtc"])
    dif = lambda t: None if t["xplac"] is None else s * (t["ret"] - t["rbtc"] - t["xplac"])
    for nome, grupo in (("DESENVOLVIMENTO (descritivo)", dev), ("TESTE (decide)", tes)):
        print(f"\n{nome}:")
        print(linha("liquido", grupo, liq))
        print(linha("excesso sobre BTC", grupo, exc))
        print(linha("excesso - placebo -30d", grupo, dif))
        print(linha("placebo -30d (excesso no sentido)", grupo, lambda t: None if t["xplac"] is None else s * t["xplac"]))
    m1, lo1, _, _ = boot(tes, liq)
    m2, lo2, _, _ = boot(tes, exc)
    m3, lo3, _, _ = boot(tes, dif)
    passa = m1 > 0 and lo1 > 0 and m2 > 0 and lo2 > 0 and m3 > 0 and lo3 > 0
    print(f"\nVEREDITO: {'PASSA' if passa else 'NAO PASSA'}")
    print("\nDescritivos do teste (nao decidem):")
    v = sorted(liq(t) for t in tes)
    print(f"  mediana liq {statistics.median(v):+.2f}%  positivos {sum(x > 0 for x in v)}/{len(v)}")
    print(linha("excesso 24h (no sentido)", tes, lambda t: None if t["x24"] is None else s * t["x24"]))
    print(linha("excesso 7d (no sentido)", tes, lambda t: None if t["x7d"] is None else s * t["x7d"]))
    print(linha("excesso 72h ANTES (comprado)", tes, lambda t: t["xpre"]))
    print(linha("excesso 72h ANTES, desenv.", dev, lambda t: t["xpre"]))
    print("  por ano (liq, todos com o sentido escolhido):")
    por = defaultdict(list)
    for t in tr:
        por[datetime.fromtimestamp(t["ent"] / 1000, timezone.utc).year].append(liq(t))
    for a in sorted(por):
        print(f"    {a}: {statistics.mean(por[a]):+6.2f}%  n={len(por[a])}")
    org = sorted(tes, key=liq)
    fmt = lambda t: (f"    {t['base']:<8} {t['sym']:<14} "
                     f"{datetime.fromtimestamp(t['ent']/1000, timezone.utc):%Y-%m-%d %H:%M}  "
                     f"ret {t['ret']:+7.2f}%  btc {t['rbtc']:+6.2f}%  liq {liq(t):+7.2f}%")
    print("  piores do teste:"); [print(fmt(t)) for t in org[:5]]
    print("  melhores do teste:"); [print(fmt(t)) for t in org[-5:]]


def main(argv):
    ev, motivo = eventos()
    cmd = argv[1] if len(argv) > 1 else "eventos"
    if cmd == "eventos":
        print(len(ev), "eventos;", dict(motivo))
        por = Counter(datetime.fromtimestamp(e["t_cb"] / 1000, timezone.utc).year for e in ev)
        print("por ano:", dict(sorted(por.items())))
        print("desenvolvimento:", sum(e["t_cb"] < CORTE for e in ev), " teste:", sum(e["t_cb"] >= CORTE for e in ev))
    elif cmd == "baixar":
        baixar(ev)
    elif cmd == "relatorio":
        relatorio(ev, motivo)


if __name__ == "__main__":
    main(sys.argv)
