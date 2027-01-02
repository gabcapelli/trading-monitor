"""
Estudo 202 -- seguir as ordens TWAP grandes da Hyperliquid. PRE-REGISTRADO em 02/01/2027, antes de olhar qualquer retorno
depois das ordens; antes do registro so contei ordens, tamanhos e duracoes. Tentativa unica. 1o de ate 10 da rodada 202-211.

HIPOTESE: quem abre uma TWAP se compromete a comprar ou vender um valor ao longo de um prazo, e moeda, lado, tamanho e prazo
ficam publicos na hora. O mercado absorve aos poucos uma ordem grande (impacto de metaordem), entao sobra movimento a favor
dela para quem entra minutos depois. Sentido fixo: A FAVOR da ordem.
POR QUE NAO REPETE: 54 copiava as posicoes dos melhores traders; 68/69 liam o fluxo ja executado; 151 eram liquidacoes. Aqui o
fluxo e futuro, declarado e com prazo. DADO NOVO: twapHistory da Hyperliquid (dados_twap_hl.py).

CARTEIRAS: leaderboard salvo em 07/10/2026 (patrimonio >= US$ 1 milhao ou volume mensal >= US$ 10 milhoes naquela data).
ORDENS: ativadas de 08/10/2026 a 31/12/2026 (UTC), perp de cripto da Hyperliquid que tem perp USDT na Binance, prazo >= 60 min,
valor (quantidade x preco na ativacao) >= 1% do volume medio diario do perp da Binance nos 7 dias UTC completos anteriores.
Abertura e reducao de posicao contam igual; ordem com gatilho conta da ativacao.
TRADE no perp da Binance: entra na abertura do 1o minuto cheio >= 5 min depois da ativacao, a favor da ordem; sai na abertura do 1o
minuto cheio >= 1 min depois do fim real da ordem (fim ou cancelamento sao publicos), no maximo 24 h depois da ativacao. Ordem que
acabou ate o minuto da entrada: sem trade (se acabar logo depois, o trade existe e conta). Uma posicao por moeda: ordem nova na mesma moeda com trade aberto e ignorada.
Sem stop. Custo 0,18% e funding real.
CONTROLE: mesma moeda, mesmo lado, mesma hora do dia e mesma duracao, nos 14 dias anteriores, sem nenhuma ordem que passe no filtro na
mesma moeda dentro da janela; mesmo custo, sem funding; media de pelo menos 5 dias. Excesso = trade sem funding - controle.
ESTATISTICA: bootstrap por dia UTC de entrada, 10.000, semente 42, IC de 99,5%.
CRITERIO: PASSA se liquido e excesso tiverem IC de 99,5% inteiro > 0 e o liquido medio for > 0 nas duas metades por data.
< 100 trades ou < 40 dias: SEM AMOSTRA.
SE PASSAR: repetir sem ajuste em carteiras nao coletadas (patrimonio de US$ 250 mil a 1 milhao em 07/10), antes de qualquer outra conta.
DESCRITIVO (nao decide): bruto antes do custo, trade menos BTC, compras e vendas, ordens >= 5% do volume, do minuto da ativacao ate a
entrada (o que ja foi perdido), 1a hora, majors e resto, so abertura de posicao.
NAO variar depois: tamanho, prazo, entrada, saida nem lado.

Uso: python replay_twap.py contar | relatorio
"""
import bisect, collections, glob, json, os, random, statistics as st, sys, time
from concurrent.futures import ThreadPoolExecutor
import replay_deslistagem as D

AQUI = os.path.dirname(os.path.abspath(__file__))
M, DIA = 60_000, 86_400_000
T0, T1 = 1_791_417_600_000, 1_798_761_600_000                    # 08/10/2026 e 01/01/2027, 00:00 UTC
CUSTO, PARTE, PRAZO = .18, .01, 60
MAJORS = {"BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "HYPEUSDT", "DOGEUSDT", "BNBUSDT"}
DIR = os.path.join(AQUI, "cache_vision", "k1m_202")
f = lambda t: time.strftime("%Y-%m-%d %H:%M", time.gmtime(t / 1000))


def ordens():
    """ordens de cripto ativadas no periodo, prazo >= 60 min, com o nome do perp na Binance"""
    perps = {s["symbol"] for s in json.loads(D._get("https://fapi.binance.com/fapi/v1/exchangeInfo"))["symbols"] if s.get("underlyingType") == "COIN"}
    out = []
    for fp in glob.glob(os.path.join(AQUI, "cache_hl", "twap", "*.json")):
        for ini, moeda, lado, q, mi, red, gat, fim, sit, usd in json.load(open(fp))["t"]:
            if not ini or not T0 <= ini < T1 or mi < PRAZO or ":" in moeda or moeda[0] == "@" or "/" in moeda: continue
            k = moeda[0] == "k" and moeda[1:].isupper(); s = ("1000" + moeda[1:] if k else moeda) + "USDT"
            if s in perps: out.append(dict(s=s, t=ini, L=1 if lado == "B" else -1, q=q, mi=mi, red=red, fim=fim or ini + mi * M, sit=sit, usd=usd, w=os.path.basename(fp)[:10]))
    return sorted(out, key=lambda x: x["t"])


def _arq(a):
    s, per, d = a; raw = D._get(f"{D.VISION}/futures/um/{per}/klines/{s}/1m/{s}-1m-{d}.zip")
    return [(D._ms(r[0]), float(r[1]), float(r[7])) for r in D._csv_zip(raw)] if raw else None


def baixar(syms):
    """1 minuto de 24/09 a 01/01; mensal e, se o mensal ainda nao saiu, diario"""
    os.makedirs(DIR, exist_ok=True); falta = [s for s in syms if not os.path.exists(os.path.join(DIR, s + ".json"))]
    dias = lambda a, b: [time.strftime("%Y-%m-%d", time.gmtime(x / 1000)) for x in range(a, b, DIA)]
    def um(s):
        k = []
        for m, a, b in (("2026-09", T0 - 14 * DIA, T0 - 7 * DIA), ("2026-10", T0 - 7 * DIA, T0 + 24 * DIA), ("2026-11", T0 + 24 * DIA, T0 + 54 * DIA), ("2026-12", T0 + 54 * DIA, T1)):
            r = _arq((s, "monthly", m))
            if r is None: r = [x for d in dias(a, b) for x in (_arq((s, "daily", d)) or [])]
            k += r
        k += _arq((s, "daily", "2027-01-01")) or []
        k = sorted({x[0]: x for x in k if x[0] >= T0 - 14 * DIA}.values())
        v = collections.defaultdict(float)
        for t, _, q in k: v[t // DIA] += q
        json.dump({"t0": k[0][0] if k else 0, "t": [x[0] for x in k], "p": [x[1] for x in k], "v": v}, open(os.path.join(DIR, s + ".json"), "w"))
    with ThreadPoolExecutor(12) as ex: list(ex.map(um, falta))


C = {}
def dado(s):
    if s not in C:
        j = json.load(open(os.path.join(DIR, s + ".json"))); C[s] = (j["t"], j["p"], {int(k): x for k, x in j["v"].items()})
    return C[s]


def preco(s, t):
    """(minuto, abertura) do 1o candle com abertura >= t; None se faltar mais de 3 min"""
    T, P, _ = dado(s); i = bisect.bisect_left(T, t)
    return (T[i], P[i]) if i < len(T) and T[i] - t <= 3 * M else None


def eventos():
    O, mot = ordens(), collections.Counter(); mot["ordens >= 60 min"] = len(O); baixar(sorted({o["s"] for o in O} | {"BTCUSDT"}))
    G = []
    for o in O:
        p = preco(o["s"], o["t"]); v = [dado(o["s"])[2].get(o["t"] // DIA - i) for i in range(1, 8)]
        if not p or None in v: mot["sem vela"] += 1; continue
        o["ntl"] = o["q"] * p[1]; o["part"] = o["ntl"] / st.mean(v); o["p0"] = p[1]
        if o["part"] >= PARTE: G.append(o)
    mot["grandes (>= 1%)"] = len(G); por = collections.defaultdict(list)
    for o in G: por[o["s"]].append((o["t"], min(o["fim"], o["t"] + DIA)))
    ev, livre = [], {}
    for o in G:
        if o["t"] + 5 * M < livre.get(o["s"], 0): mot["moeda ja com trade"] += 1; continue
        e, x = preco(o["s"], o["t"] + 5 * M), preco(o["s"], min(o["fim"] + M, o["t"] + DIA))
        if e and o["fim"] <= e[0]: mot["acabou antes da entrada"] += 1; continue
        if not e or not x or x[0] <= e[0]: mot["sem vela"] += 1; continue
        o["e"], o["x"] = e, x; livre[o["s"]] = x[0]; dur, o["c"] = x[0] - e[0], []
        for d in range(1, 15):
            a = e[0] - d * DIA
            if any(i < a + dur and j > a for i, j in por[o["s"]]): continue
            p, q = preco(o["s"], a), preco(o["s"], a + dur)
            if p and q and a + dur <= o["t"]: o["c"].append((p[1], q[1]))
        ev.append(o)
    return ev, mot


def boot(nome, ev, k, mostra=True):
    q = [(o["e"][0] // DIA, k(o)) for o in ev]; q = [x for x in q if x[1] is not None]
    if len(q) < 10: print(f"  {nome}: n={len(q)}"); return None
    g = collections.defaultdict(list); [g[a].append(b) for a, b in q]; g = [(sum(x), len(x)) for x in g.values()]; r = random.Random(42); b = []
    for _ in range(10000):
        z = r.choices(g, k=len(g)); b.append(sum(x[0] for x in z) / sum(x[1] for x in z))
    b.sort(); y = [x[1] for x in q]; m = st.mean(y)
    print(f"  {nome}: {m:+.3f}%  IC99,5 [{b[25]:+.3f}, {b[9974]:+.3f}]  IC95 [{b[250]:+.3f}, {b[9749]:+.3f}]  mediana {st.median(y):+.3f}  positivos {sum(v > 0 for v in y)}/{len(y)}  dias {len(g)}")
    return m, b[25]


def main():
    ev, mot = eventos(); n = len(ev); dias = len({o["e"][0] // DIA for o in ev})
    print("ESTUDO 202 -- seguir TWAP grande da Hyperliquid\n ", dict(mot))
    print(f"  trades {n}, moedas {len({o['s'] for o in ev})}, carteiras {len({o['w'] for o in ev})}, dias {dias}, compras {sum(o['L'] > 0 for o in ev)}, reducao {sum(o['red'] for o in ev)}, "
          f"com controle {sum(len(o['c']) >= 5 for o in ev)}\n  parte do volume mediana {100 * st.median(o['part'] for o in ev):.1f}%, valor mediano US$ {st.median(o['ntl'] for o in ev):,.0f}, duracao mediana {st.median((o['x'][0] - o['e'][0]) / 3.6e6 for o in ev):.1f} h")
    print("  por mes", dict(sorted(collections.Counter(f(o["t"])[:7] for o in ev).items())), "| moedas", collections.Counter(o["s"][:-4] for o in ev).most_common(12), "| carteiras", collections.Counter(o["w"] for o in ev).most_common(5))
    if sys.argv[1:] != ["relatorio"]: return
    def fund(o):
        r = json.loads(D._get(f"https://fapi.binance.com/fapi/v1/fundingRate?symbol={o['s']}&startTime={o['e'][0] + M}&endTime={o['x'][0]}&limit=100")); return sum(float(x["fundingRate"]) for x in r)
    with ThreadPoolExecutor(3) as ex: F = list(ex.map(fund, ev))
    R = lambda a, b: 100 * (b / a - 1)
    for o, y in zip(ev, F):
        o["b"] = o["L"] * R(o["e"][1], o["x"][1]); o["f"] = -o["L"] * 100 * y; o["liq"] = o["b"] - CUSTO + o["f"]
        o["exc"] = o["b"] - o["L"] * st.mean(R(*c) for c in o["c"]) if len(o["c"]) >= 5 else None
        a, z = preco("BTCUSDT", o["e"][0]), preco("BTCUSDT", o["x"][0]); o["btc"] = o["liq"] - o["L"] * R(a[1], z[1]) if a and z and o["s"] != "BTCUSDT" else None
        h = preco(o["s"], min(o["e"][0] + 60 * M, o["x"][0])); o["h1"] = o["L"] * R(o["e"][1], h[1]) if h else None
    print("\nDECIDE"); L = boot("liquido", ev, lambda o: o["liq"]); X = boot("excesso sobre o controle", ev, lambda o: o["exc"]); ev.sort(key=lambda o: o["e"][0]); m = n // 2
    A, B = (st.mean(o["liq"] for o in q) for q in (ev[:m], ev[m:])); print(f"  metades {A:+.3f} / {B:+.3f} (corte em {f(ev[m]['t'])})")
    print("  DECISAO:", "SEM AMOSTRA" if n < 100 or dias < 40 else "PASSA" if L[1] > 0 and X[1] > 0 and A > 0 and B > 0 else "NAO PASSA")
    print("\nDESCRITIVO (nao decide)"); boot("bruto", ev, lambda o: o["b"]); boot("funding", ev, lambda o: o["f"]); boot("menos BTC", ev, lambda o: o["btc"])
    boot("da ativacao a entrada (perdido)", ev, lambda o: o["L"] * R(o["p0"], o["e"][1])); boot("bruto na 1a hora", ev, lambda o: o["h1"])
    for nome, c in (("compras", lambda o: o["L"] > 0), ("vendas", lambda o: o["L"] < 0), ("ordem >= 5% do volume", lambda o: o["part"] >= .05), ("majors", lambda o: o["s"] in MAJORS),
                    ("resto", lambda o: o["s"] not in MAJORS), ("so abertura de posicao", lambda o: not o["red"])): boot(nome + ", liquido", [o for o in ev if c(o)], lambda o: o["liq"])
    z = sorted(ev, key=lambda o: o["liq"])
    for nome, q in (("piores", z[:5]), ("melhores", z[-5:])): print(f"  {nome}:", [(o["s"][:-4], f(o["t"]), o["L"], round(100 * o["part"], 1), round(o["liq"], 1)) for o in q])


if __name__ == "__main__":
    main()
