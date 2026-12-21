"""
Estudo 158 (21/12/2026) -- vender o token no aviso de competicao/Token Splash da Bybit e
recomprar no fim. Replica, em outra corretora, da regra que esta em papel desde 06/12
(competicao_paper.py; veio de um descritivo do 108). PRE-REGISTRADO antes de olhar preco.
Tentativa unica.

RESSALVA: a amostra nao e toda nova. Parte dos Token Splash entrou nos estudos 92/93 com
saida em 7 dias, e o 93 deu -3.6% liquido (n=23) quando o token ja negociava.

EVENTOS (cache_anuncios/bybit_competicoes.json, 55 campanhas 03/2024 a 10/2026)
- Titulo da Bybit com trade/splash e premio, um ticker, perp USDT-M na Binance ha >= 14
  dias, sem competicao/airdrop da Binance do mesmo token a +-10 dias.
- Fim = maior data final dos "Event period" do corpo; sem isso, o fim da API se der 1 a 31
  dias depois do aviso; senao descartado. Fim menos de 1 dia depois da entrada: descartado.
- Fora: "Futures Combo" (curso, nao competicao). Mesmo token com trade aberto: descartado.

OPERACAO (perp da Binance, VENDIDO, sem stop): entrada na primeira abertura de 1h pelo
menos 55 min depois do aviso; saida na abertura da hora do fim (ou ultimo candle).
- `liq` = -bruto - 0.18% + funding real. `excesso` = -bruto - (vender os 20 majors).
- Placebo: mesma moeda e duracao 30 dias antes, fora se encostar em outra campanha dela.
CRITERIO (bootstrap por TOKEN, IC95, 5000): PASSA se liq > 0, excesso > 0 e (excesso -
excesso do placebo) > 0, os tres com IC95 inteiro acima de zero. < 30 trades: SEM AMOSTRA.
DESCRITIVOS: 7 dias; por ano; so Token Splash; mediana; pior trade; alta contra.

Uso: python replay_competicao_bybit.py eventos | relatorio
"""
import calendar, json, os, re, sys, time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import replay_deslistagem as D

H, DIA = D.H, D.DIA
ARQ = os.path.join(D.DIR_ANUNCIOS, "bybit_competicoes.json")


def dt(t, f="%Y-%m-%d %H:%M"):
    return time.strftime(f, time.gmtime(t / 1000))


def fim_corpo(s):
    fins = []
    for m in re.finditer(r"[Pp]eriod ?:? ?\w{3,9} \d+, \d{4}, [\d:]+ ?[AP]M UTC ?[–—-] ?(\w{3})\w* (\d+), (\d{4}), (\d+)(?::(\d+))? ?([AP]M) UTC", s):
        mes, dia, ano, h, mi, ap = m.groups()
        h = int(h)
        h = h if h > 12 else h % 12 + (12 if ap == "PM" else 0)     # ha avisos com "23:59 PM"
        fins.append(calendar.timegm(time.strptime(f"{mes} {dia} {ano} {h}:{mi or '00'}", "%b %d %Y %H:%M")) * 1000)
    return max(fins) if fins else None


def eventos():
    ev, fora = [], []
    aberto = {}
    for x in sorted(json.load(open(ARQ)), key=lambda x: x["ts"]):
        e = {k: x[k] for k in ("token", "ts", "titulo")}
        e["ent"] = -((-(x["ts"] + 55 * 60_000)) // H) * H
        f, o = fim_corpo(x["corpo"]), "corpo"
        if not f:
            f, o = x["fim_api"], "api"
            if not DIA <= f - x["ts"] <= 31 * DIA:
                fora.append((dt(x["ts"]), e["token"], "sem fim")); continue
        e["sai"], e["origem"] = f // H * H, o
        if "Futures Combo" in x["titulo"]:
            fora.append((dt(x["ts"]), e["token"], "curso")); continue
        if e["sai"] - e["ent"] < DIA:
            fora.append((dt(x["ts"]), e["token"], "aviso perto ou depois do fim")); continue
        if aberto.get(e["token"], 0) > e["ent"]:
            fora.append((dt(x["ts"]), e["token"], "trade ja aberto")); continue
        aberto[e["token"]] = e["sai"]
        ev.append(e)
    for e in ev:
        a, b = e["ent"] - 30 * DIA, e["sai"] - 30 * DIA
        e["placebo_ok"] = not any(o is not e and o["token"] == e["token"] and o["ent"] < b and o["sai"] > a for o in ev)
    return ev, fora


def preparar(e):
    m = dt(e["ent"], "%Y-%m")
    for pre in ("", "1000"):
        s = f"{pre}{e['token']}USDT"
        if D.klines_mes("futures/um", s, m).get(e["ent"], [0] * 5)[4] > 0:
            k = D.klines("futures/um", s, e["ent"] - 30 * DIA, e["sai"])
            return s, k, D.funding(s, e["ent"], min(e["sai"], max(k)))
    return None


def relatorio(ev):
    t0 = time.time()
    with ThreadPoolExecutor(10) as ex:
        dados = list(ex.map(preparar, ev))
        meses = sorted({m for e in ev for m in D._meses(e["ent"] - 30 * DIA, e["sai"])})
        list(ex.map(lambda x: D.klines_mes("futures/um", *x), [(s, m) for s in D.MAJORS for m in meses]))
    cache, tr, sem = {}, [], []

    def exc(k, a, b):
        x, y = k.get(a), k.get(b)
        c = D.cesta(a, b, cache)
        return None if not x or not y or x[4] <= 0 or c is None else -100 * (y[0] / x[0] - 1) - c

    for e, dd in zip(ev, dados):
        if not dd:
            sem.append(e["token"]); continue
        s, k, f = dd
        sai = e["sai"] if e["sai"] in k and k[e["sai"]][4] > 0 else max(x for x in k if x < e["sai"] and k[x][4] > 0)
        p = k[e["ent"]][0]
        t = {**e, "ts": e["token"], "aviso": e["ts"], "sym": s, "sai": sai, "bruto": -100 * (k[sai][0] / p - 1), "fund": 100 * f,
             "contra": 100 * max(k[x][1] / p - 1 for x in k if e["ent"] <= x < sai)}
        t["liq"] = t["bruto"] - .18 + t["fund"]
        t["excesso"] = exc(k, e["ent"], sai)
        t["exc7"] = exc(k, e["ent"], min(sai, e["ent"] + 7 * DIA))
        t["pl"] = exc(k, e["ent"] - 30 * DIA, sai - 30 * DIA) if e["placebo_ok"] else None
        t["dif"] = None if t["pl"] is None or t["excesso"] is None else t["excesso"] - t["pl"]
        tr.append(t)
    dur = sorted((t["sai"] - t["ent"]) / DIA for t in tr)
    print(f"trades {len(tr)} de {len({t['token'] for t in tr})} tokens | sem perp na entrada: {sem} | duracao mediana {dur[len(dur)//2]:.1f} d ('anuncios' = tokens) | {time.time()-t0:.0f}s")
    lo = {}
    for c, r in (("liq", "DECIDE liquido"), ("excesso", "DECIDE excesso sobre majors"), ("dif", "DECIDE excesso - placebo"), ("bruto", "bruto (desc.)"),
                 ("fund", "funding recebido (desc.)"), ("pl", "excesso do placebo (desc.)"), ("exc7", "excesso ate 7 dias (desc.)")):
        s, lo[c] = D.linha(r, tr, c); print(s)
    for r, q in [(a, [t for t in tr if dt(t["aviso"], "%Y") == a]) for a in ("2024", "2025", "2026")] + [("Token Splash", [t for t in tr if re.search("splash", t["titulo"], re.I)])]:
        for c in ("liq", "excesso"):
            print(D.linha(f"{r}: {c}", q, c)[0])
    x = sorted(t["liq"] for t in tr)
    print(f"mediana liq {x[len(x)//2]:+.2f}% | positivos {sum(v > 0 for v in x)}/{len(x)} | pior {x[0]:+.1f}% | melhor {x[-1]:+.1f}% | maior alta contra {max(t['contra'] for t in tr):+.0f}%")
    for t in sorted(tr, key=lambda t: t["aviso"]):
        print(f"  {dt(t['aviso'], '%Y-%m-%d')} {t['sym']:<13} {(t['sai']-t['ent'])/DIA:5.1f}d liq {t['liq']:+7.1f} exc {t['excesso']:+7.1f} contra {t['contra']:+6.0f} fund {t['fund']:+5.1f}")
    c = [lo[k] is not None and lo[k] > 0 for k in ("liq", "excesso", "dif")]
    print("criterios:", c, "\nDECISAO:", "SEM AMOSTRA" if len(tr) < 30 else "PASSA" if all(c) else "NAO PASSA")
    json.dump(tr, open(os.path.join(D.DIR_ANUNCIOS, "estudo158_trades.json"), "w"))


if __name__ == "__main__":
    ev, fora = eventos()
    if "relatorio" in sys.argv:
        relatorio(ev)
    else:
        print("eventos", len(ev), "tokens", len({e["token"] for e in ev}), Counter(e["origem"] for e in ev), "placebo ok", sum(e["placebo_ok"] for e in ev), Counter(dt(e["ts"], "%Y") for e in ev))
        print("fora", fora); print("duracao", sorted(round((e["sai"] - e["ent"]) / DIA) for e in ev))
        for x in json.load(open(ARQ)):
            f = fim_corpo(x["corpo"])
            if f and abs(f - x["fim_api"]) > DIA and DIA <= x["fim_api"] - x["ts"] <= 31 * DIA:
                print("corpo x api", dt(x["ts"]), x["token"], dt(f), dt(x["fim_api"]))
