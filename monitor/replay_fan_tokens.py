"""
Estudo 162 (21/12/2026) -- comprar o fan token do clube 72h antes do jogo da Champions League
e vender 1h antes do apito. PRE-REGISTRADO antes de olhar preco. Tentativa unica.

MECANISMO: atencao com data marcada. Torcida e especulador compram o token do clube antes do
jogo grande, e o calendario e publico semanas antes. Fan token tem oferta e livro pequenos,
entao pouca compra move o preco. Vende-se ANTES do jogo, sem apostar no placar.

EVENTOS: todo jogo da Champions (fase de grupos/liga em diante, 2020/21 a 2026/27, apito ate
30/11/2026) de clube com fan token no spot da Binance: PSG, JUV, BAR, ATM, CITY, ACM, ASR,
LAZIO, PORTO. Fonte fixturedownload.com, datas conferidas com openfootball. Token listado ha
pelo menos 14 dias na entrada. Dois clubes com token no mesmo jogo contam como dois trades.

OPERACAO (spot da Binance, COMPRADO, sem stop): entrada na primeira abertura de 1h a partir
de 72h antes do apito; saida na abertura da hora que termina ate 1h antes do apito.
- `liq` = retorno - 0.30% (taxa de 0.20% + livro fino). `excesso` = retorno - BTC (spot).
- Placebo: a mesma janela 7 dias antes, so se ela ficar a mais de 24h de qualquer outro jogo
  da Champions do clube.
CRITERIO (bootstrap por SEMANA de jogo, IC95, 5000): PASSA se liq > 0, excesso > 0 e
(excesso - excesso do placebo) > 0, os tres com IC95 inteiro acima de zero. < 100: SEM AMOSTRA.
DESCRITIVOS: temporada, token, mata-mata, mediana, e a volta de 1h antes ate 48h depois do
apito (quem fica comprado perde?).

Uso: python replay_fan_tokens.py eventos | relatorio
"""
import calendar, json, os, random, sys, time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import replay_deslistagem as D

H, DIA = D.H, D.DIA
ARQ = os.path.join(D.DIR_ANUNCIOS, "champions_jogos.json")
CLUBES = {"Paris": "PSG", "Juventus": "JUV", "Barcelona": "BAR", "Atleti": "ATM", "Atl\u00e9tico": "ATM", "Man. City": "CITY", "Man City": "CITY",
          "Atl\u00e9tico de Madrid": "ATM", "FC Porto": "PORTO", "Milan": "ACM", "Roma": "ASR", "Lazio": "LAZIO", "Porto": "PORTO"}
FIM = calendar.timegm((2026, 11, 30, 23, 0, 0)) * 1000


def dt(t, f="%Y-%m-%d %H:%M"):
    return time.strftime(f, time.gmtime(t / 1000))


def eventos():
    ev = []
    for m in json.load(open(ARQ)):
        ko = calendar.timegm(time.strptime(m["DateUtc"], "%Y-%m-%d %H:%M:%SZ")) * 1000
        for lado, adv in (("HomeTeam", "AwayTeam"), ("AwayTeam", "HomeTeam")):
            if m[lado] in CLUBES and ko <= FIM:
                ev.append({"tk": CLUBES[m[lado]], "ko": ko, "temp": m["temp"], "rod": m["RoundNumber"], "adv": m[adv],
                           "ent": -(-(ko - 72 * H) // H) * H, "sai": (ko - H) // H * H})
    jogos = defaultdict(list)
    for e in ev:
        jogos[e["tk"]].append(e["ko"])
    for e in ev:
        a, b = e["ent"] - 7 * DIA, e["sai"] - 7 * DIA
        e["pl_ok"] = not any(a - DIA <= k <= b + DIA for k in jogos[e["tk"]])
    return sorted(ev, key=lambda e: e["ko"])


def ic(rot, q, c):
    g = defaultdict(list)
    for t in q:
        if t.get(c) is not None:
            g[time.strftime("%G%V", time.gmtime(t["ko"] / 1000))].append(t[c])
    g, rng = list(g.values()), random.Random(42)
    if len(g) < 5:
        print(f"  {rot:<38} (insuficiente, n={sum(map(len, g))})"); return float("nan")
    o = sorted(sum(map(sum, a)) / sum(map(len, a)) for a in (rng.choices(g, k=len(g)) for _ in range(5000)))
    print(f"  {rot:<38} n={sum(map(len, g)):>4} semanas={len(g):>3} media {sum(map(sum, g))/sum(map(len, g)):+7.2f}% IC95 [{o[125]:+7.2f}, {o[4874]:+7.2f}]")
    return o[125]


def relatorio(ev):
    pares = sorted({(s, m) for e in ev for s in (e["tk"] + "USDT", "BTCUSDT") for m in D._meses(e["ent"] - 14 * DIA, e["ko"] + 49 * H)})
    with ThreadPoolExecutor(10) as ex:
        vs = list(ex.map(lambda a: D.klines_mes("spot", *a), pares))
    k = defaultdict(dict)
    for (s, _), v in zip(pares, vs):
        k[s].update(v)

    def r(s, a, b):
        x, y = k[s].get(a), k[s].get(b)
        return 100 * (y[0] / x[0] - 1) if x and y and x[4] > 0 and x[0] > 0 else None

    def exc(s, a, b):
        x, y = r(s, a, b), r("BTCUSDT", a, b)
        return None if x is None or y is None else x - y
    tr, fora = [], Counter()
    for e in ev:
        s = e["tk"] + "USDT"
        if e["ent"] - 14 * DIA not in k[s]:
            fora["token novo ou sem candle"] += 1; continue
        t = {**e, "ret": r(s, e["ent"], e["sai"]), "excesso": exc(s, e["ent"], e["sai"])}
        if t["ret"] is None or t["excesso"] is None:
            fora["sem preco"] += 1; continue
        t["liq"] = t["ret"] - .30
        t["pl"] = exc(s, e["ent"] - 7 * DIA, e["sai"] - 7 * DIA) if e["pl_ok"] else None
        t["dif"] = None if t["pl"] is None else t["excesso"] - t["pl"]
        t["depois"] = exc(s, e["sai"], e["sai"] + 49 * H)
        tr.append(t)
    print(f"trades {len(tr)} | fora {dict(fora)}")
    lo = [ic("DECIDE liquido", tr, "liq"), ic("DECIDE excesso sobre BTC", tr, "excesso"), ic("DECIDE excesso - placebo", tr, "dif")]
    ic("excesso do placebo (desc.)", tr, "pl"); ic("excesso de -1h a +48h do jogo (desc.)", tr, "depois")
    for a in sorted({t["temp"] for t in tr}):
        ic(f"temporada {a}/{a-1999}: excesso", [t for t in tr if t["temp"] == a], "excesso")
    for a in sorted({t["tk"] for t in tr}):
        ic(f"{a}: excesso", [t for t in tr if t["tk"] == a], "excesso")
    ic("mata-mata: excesso", [t for t in tr if t["rod"] > (6 if t["temp"] < 2024 else 8)], "excesso")
    x = sorted(t["liq"] for t in tr)
    print(f"  mediana liq {x[len(x)//2]:+.2f}% | positivos {sum(v>0 for v in x)}/{len(x)} | pior {x[0]:+.1f} | melhor {x[-1]:+.1f}")
    for t in sorted(tr, key=lambda t: t["liq"])[:3] + sorted(tr, key=lambda t: -t["liq"])[:3]:
        print("   ", dt(t["ko"]), t["tk"], "x", t["adv"].encode("ascii", "replace").decode(), f"ret {t['ret']:+.2f} exc {t['excesso']:+.2f}")
    c = [v > 0 for v in lo]
    print("criterios:", c, "\nDECISAO:", "SEM AMOSTRA" if len(tr) < 100 else "PASSA" if all(c) else "NAO PASSA")
    json.dump(tr, open(os.path.join(D.DIR_ANUNCIOS, "estudo162_trades.json"), "w"))


if __name__ == "__main__":
    ev = eventos()
    if "relatorio" in sys.argv:
        relatorio(ev)
    else:
        print("trades possiveis", len(ev), Counter(e["tk"] for e in ev), sorted(Counter(e["temp"] for e in ev).items()), "placebo ok", sum(e["pl_ok"] for e in ev))
        print("semanas", len({time.strftime("%G%V", time.gmtime(e["ko"] / 1000)) for e in ev}), "rodadas max", {a: max(e["rod"] for e in ev if e["temp"] == a) for a in range(2020, 2027)})
        for e in ev[-4:]: print(dt(e["ko"]), e["tk"], e["adv"].encode("ascii", "replace").decode(), dt(e["ent"]), dt(e["sai"]))
