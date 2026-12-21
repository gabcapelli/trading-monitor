"""
Estudo 163 (21/12/2026) -- rotacao de narrativa: num dia em que um setor dispara, comprar os
tokens do setor que ficaram para tras e segurar 3 dias. PRE-REGISTRADO antes de olhar
qualquer retorno depois do sinal. Tentativa unica.

MECANISMO: quando uma narrativa (IA, meme, gaming) pega, a compra comeca nos lideres e
depois procura "o proximo" do mesmo setor. Se isso existe, os atrasados sobem nos dias
seguintes mais do que tokens de outros setores que andaram igual no mesmo dia.

DADO: candles diarios (abertura, fechamento) de todos os perps USDT-M cripto da Binance com
setor na exchangeInfo (inclui os em encerramento), cache do repo binance-listings, 01/2021 a
22/09/2026. Setores: DeFi(+DEX), Infra, AI, Layer-1, Meme, Gaming(+NFT+Metaverse), Layer-2,
PoW, Payment, Storage, RWA. "Alpha" e "Chinese" nao sao setor: fora.
VIES CONHECIDO: o setor e o rotulo de hoje, e perps retirados ha muito tempo nao tem setor.
O controle sofre do mesmo vies de sobrevivencia; o liquido absoluto fica otimista.

SINAL (dia D, UTC, tokens com >= 30 dias de perp): setor com >= 8 tokens cujo retorno medio do dia supera em
>= 3 pontos o retorno medio dos tokens de fora, com >= 2 tokens do setor em +20% ou mais.
ATRASADOS: tokens do setor com retorno do dia abaixo da mediana do setor.
OPERACAO: compra a cesta de peso igual dos atrasados na abertura de D+1 e vende na abertura
de D+4. Um trade por vez por setor. Deslistado no meio: ultimo fechamento.
- `liq` = retorno medio da cesta - 0.18%. Funding real so sera baixado se tudo passar sem
  ele (se passar, a decisao e refeita com funding).
- `dif` = retorno de cada atrasado menos a media dos 10 tokens de outros setores com retorno
  mais parecido em D (tira a reversao comum); media na cesta.
CRITERIO (bootstrap por SEMANA, IC95, 5000): PASSA se liq > 0 e dif > 0.18, os dois com IC95
inteiro acima, E as medias de liq e dif de 2024-26 forem positivas. < 60 trades: SEM AMOSTRA.
DESCRITIVOS: por setor, por ano, lideres (>= +20%) comprados no mesmo horario, 1 dia.

Uso: python replay_rotacao_setor.py eventos | relatorio
"""
import json, os, random, statistics as st, sys, time
from collections import Counter, defaultdict

BL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "binance-listings", "cache")
SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_anuncios", "estudo163_trades.json")
MAPA = {"DeFi": "DeFi", "DEX": "DeFi", "Infrastructure": "Infra", "AI": "AI", "Layer-1": "Layer-1", "Meme": "Meme", "Gaming": "Gaming", "NFT": "Gaming",
        "Metaverse": "Gaming", "Layer-2": "Layer-2", "PoW": "PoW", "Payment": "Payment", "Storage": "Storage", "RWA": "RWA"}
INI, FIM, HOLD = 18628, 20718, 3        # 01/01/2021; 22/09/2026
med = lambda q: sum(q) / len(q)


def d2(d, f="%Y-%m-%d"):
    return time.strftime(f, time.gmtime(d * 86400))


def carregar():
    setor, k = {}, {}
    for s in json.load(open(os.path.join(BL, "exchangeinfo.json"), encoding="utf-8"))["symbols"]:
        if s["symbol"].endswith("USDT") and s.get("contractType") == "PERPETUAL" and s.get("underlyingType") == "COIN":
            x = [MAPA[t] for t in s.get("underlyingSubType") or [] if t in MAPA]
            f = os.path.join(BL, "klines", s["symbol"] + ".json")
            if x and os.path.exists(f):
                setor[s["symbol"]] = x[0]
                k[s["symbol"]] = {int(a): b for a, b in json.load(open(f)).items()}
    return setor, k


def sinais(setor, k):
    ini, ev, livre = {s: min(c) for s, c in k.items() if c}, [], {}
    for d in range(INI, FIM - HOLD - 1):
        r = {s: 100 * (c[d][1] / c[d][0] - 1) for s, c in k.items() if d in c and d - ini[s] >= 30 and c[d][0] > 0}
        g = defaultdict(list)
        for s in r:
            g[setor[s]].append(s)
        for x, q in g.items():
            fora = [r[s] for s in r if setor[s] != x]
            if len(q) < 8 or len(fora) < 20 or livre.get(x, 0) > d:
                continue
            m, lid = med([r[s] for s in q]), [s for s in q if r[s] >= 20]
            if m - med(fora) >= 3 and len(lid) >= 2:
                corte = st.median(r[s] for s in q)
                ev.append({"d": d, "setor": x, "forca": m - med(fora), "atras": [s for s in q if r[s] < corte], "lid": lid, "r": r})
                livre[x] = d + HOLD
    return ev


def ic(rot, q, c):
    g = defaultdict(list)
    for t in q:
        g[d2(t["d"], "%G%V")].append(t[c])
    g, rng = list(g.values()), random.Random(42)
    if len(g) < 5:
        print(f"  {rot:<40} (insuficiente, n={len(q)})"); return float("nan")
    o = sorted(sum(map(sum, a)) / sum(map(len, a)) for a in (rng.choices(g, k=len(g)) for _ in range(5000)))
    print(f"  {rot:<40} n={len(q):>4} semanas={len(g):>3} media {med([t[c] for t in q]):+7.2f}% IC95 [{o[125]:+7.2f}, {o[4874]:+7.2f}]")
    return o[125]


def relatorio(setor, k, ev):
    ult = {s: max(c) for s, c in k.items() if c}

    def ret(s, d, h=HOLD):
        c, a, b = k[s], d + 1, d + 1 + h
        if a not in c or c[a][0] <= 0:
            return None
        p = c[b][0] if b in c else c[ult[s]][1] if ult[s] < b else None
        return None if p is None else 100 * (p / c[a][0] - 1)
    tr = []
    for e in ev:
        fora = [(e["r"][s], ret(s, e["d"])) for s in e["r"] if setor[s] != e["setor"]]
        fora, x, dif = [z for z in fora if z[1] is not None], [], []
        for s in e["atras"]:
            y = ret(s, e["d"])
            if y is not None:
                x.append(y); dif.append(y - med([z[1] for z in sorted(fora, key=lambda z: abs(z[0] - e["r"][s]))[:10]]))
        if not x:
            continue
        l = [y for y in (ret(s, e["d"]) for s in e["lid"]) if y is not None]; u = [y for y in (ret(s, e["d"], 1) for s in e["atras"]) if y is not None]
        tr.append({"d": e["d"], "data": d2(e["d"]), "setor": e["setor"], "forca": e["forca"], "n": len(x), "ret": med(x), "liq": med(x) - .18, "dif": med(dif),
                   "lid": med(l) if l else 0.0, "um": med(u)})
    lo = [ic("DECIDE liquido (sem funding)", tr, "liq"), ic("DECIDE atrasados - parecidos de fora", tr, "dif")]
    ic("lideres comprados, bruto (desc.)", tr, "lid"); ic("atrasados 1 dia, bruto (desc.)", tr, "um")
    for r, c in (("setor", "setor"), ("ano", None)):
        for v in sorted({t["setor"] if c else t["data"][:4] for t in tr}):
            q = [t for t in tr if (t["setor"] if c else t["data"][:4]) == v]
            print(f"    {v:<9} n={len(q):>3} liq {med([t['liq'] for t in q]):+6.2f} dif {med([t['dif'] for t in q]):+6.2f}")
    rec = [t for t in tr if t["data"] >= "2024"]
    x = sorted(t["liq"] for t in tr); a, b = med([t["liq"] for t in rec]), med([t["dif"] for t in rec])
    print(f"  2024-26: n={len(rec)} liq {a:+.2f} dif {b:+.2f} | mediana liq {x[len(x)//2]:+.2f} | positivos {sum(v>0 for v in x)}/{len(x)} | pior {x[0]:+.1f} | melhor {x[-1]:+.1f} | cesta media {med([t['n'] for t in tr]):.0f} tokens")
    c = [lo[0] > 0, lo[1] > .18, a > 0 and b > 0]
    print("criterios:", c, "\nDECISAO:", "SEM AMOSTRA" if len(tr) < 60 else "PASSA SEM FUNDING, refazer com funding" if all(c) else "NAO PASSA")
    json.dump(tr, open(SAIDA, "w"))


if __name__ == "__main__":
    setor, k = carregar(); ev = sinais(setor, k)
    if "relatorio" in sys.argv:
        relatorio(setor, k, ev)
    else:
        print("perps com setor", len(setor), Counter(setor.values()))
        print("eventos", len(ev), "semanas", len({d2(e["d"], "%G%V") for e in ev}), Counter(e["setor"] for e in ev), sorted(Counter(d2(e["d"], "%Y") for e in ev).items()))
        for e in sorted(ev, key=lambda e: -e["forca"])[:8]: print("  ", d2(e["d"]), e["setor"], f"{e['forca']:+.1f}", "lideres", e["lid"][:4], "atrasados", len(e["atras"]))
