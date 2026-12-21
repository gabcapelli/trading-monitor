"""
Estudo 157 (21/12/2026) -- comprar KCS do aviso do KuCoin GemPool ate o inicio do stake.
Replica do estudo 87 (BNB antes do Launchpool, que passou) em outra corretora.
PRE-REGISTRADO antes de olhar qualquer preco. Tentativa unica.

MECANISMO: no GemPool quem trava KCS ganha a moeda nova. O aviso sai antes do inicio do
stake; nesse intervalo quem quer participar compra KCS.

EVENTOS (cache_anuncios/gempool_kucoin.json; hora = first_publish_at da KuCoin)
- Avisos "... on KuCoin GemPool" com pool de KCS. Inicio = inicio da linha do pool de KCS
  na tabela "Farming Period (UTC)".

OPERACAO (COMPRADO em KCS, sem stop nem alvo)
- Entrada: primeira abertura de 1h pelo menos 55 min depois do aviso.
- Saida: abertura da hora em que o stake de KCS comeca. Fora se sobrar menos de 1h.
- Preco: perpetuo KCSUSDTM da KuCoin em entradas desde 04/02/2025 (o contrato abriu
  em 27/01 e o placebo precisa de 7 dias no mesmo instrumento); antes, spot KCS-USDT.
- `liq` = bruto - 0.5% (custo do 87) - funding pago (so no perpetuo).
- `excesso` = bruto - (comprar BTC-USDT no spot da KuCoin nas mesmas horas).
- Placebo: mesma janela 7 dias antes; fora se encostar na janela [aviso, inicio] de
  qualquer outro evento.

CRITERIO (IC95 bootstrap, 5000; avisos com janelas sobrepostas formam um grupo so, porque
o ativo e o mesmo). PASSA se liq > 0 E excesso > 0 E (excesso - excesso do placebo,
pareado) > 0, os tres com IC95 inteiro acima de zero. Menos de 30 grupos: SEM AMOSTRA.
DESCRITIVOS (nao decidem): custo 0.2%; 1a hora depois do aviso; 24h depois do inicio;
espera >= 12h; por ano; mediana; sem os 3 maiores.

Uso: python replay_gempool.py eventos | baixar | relatorio
"""
import calendar, json, os, re, sys, time, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import replay_deslistagem as D

H, DIA = D.H, D.DIA
ARQ = os.path.join(D.DIR_ANUNCIOS, "gempool_kucoin.json")
PRECOS = os.path.join(D.AQUI, "cache_anuncios", "gempool_precos.json")
INI_PERP = calendar.timegm((2025, 1, 28, 0, 0, 0)) * 1000


def dt(t, f="%Y-%m-%d %H:%M"):
    return time.strftime(f, time.gmtime(t / 1000))


def eventos():
    ev = []
    for cod, (ts, titulo, url, s) in json.load(open(ARQ)).items():
        i = s.find("Farming Period")
        t = s[i:] if i > 0 else ""
        m = re.search(r"\bKCS(?: Pool)? [\d,]+ (\d{4})-(\d+)-(\d+) (\d+):(\d+)", t)
        if m:
            ini = calendar.timegm(tuple(map(int, m.groups())) + (0,)) * 1000
        else:
            m = re.search(r"\bKCS(?: Pool)? [\d,]+ (\d+:\d+) on (\w+ \d+, \d{4})", t)
            if not m:
                continue
            ini = calendar.timegm(time.strptime(m[1] + " " + m[2], "%H:%M %B %d, %Y")) * 1000
        ev.append({"cod": cod, "ts": ts, "titulo": titulo, "ini": ini,
                   "ent": -((-(ts + 55 * 60_000)) // H) * H, "sai": ini // H * H})
    ev.sort(key=lambda e: e["ts"])
    g, fim = -1, 0
    for e in ev:
        if e["ts"] >= fim:
            g += 1
        fim = max(fim, e["ini"]); e["grupo"] = g
        a, b = e["ent"] - 7 * DIA, e["sai"] - 7 * DIA
        e["placebo_ok"] = not any(o["ts"] < b and o["ini"] > a for o in ev)
    return ev


def g(u):
    for k in range(6):
        try:
            j = json.load(urllib.request.urlopen(urllib.request.Request(
                u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20))
            if j.get("code") == "200000":
                return j["data"] or []
            err = j
        except Exception as e:
            err = e
        time.sleep(1.5 + 2 * k)
    raise RuntimeError(f"{u} {err}")


def baixar():
    t0, ini, fim = time.time(), calendar.timegm((2024, 8, 1, 0, 0, 0)), int(time.time())
    P = {"KCS": {}, "BTC": {}, "PERP": {}, "FUND": {}}

    def spot(a):
        s, x = a
        return s, g(f"https://api.kucoin.com/api/v1/market/candles?type=1hour&symbol={s}-USDT&startAt={x}&endAt={x + 1400 * 3600}")

    def perp(x):
        return g(f"https://api-futures.kucoin.com/api/v1/kline/query?symbol=KCSUSDTM&granularity=60&from={x}&to={x + 199 * H}")

    def fund(x):
        return g(f"https://api-futures.kucoin.com/api/v1/contract/funding-rates?symbol=KCSUSDTM&from={x}&to={x + 30 * DIA}")

    with ThreadPoolExecutor(4) as ex:
        for s, L in ex.map(spot, [(s, x) for s in ("KCS", "BTC") for x in range(ini, fim, 1400 * 3600)]):
            P[s].update({int(r[0]) * 1000: [float(r[1]), float(r[5])] for r in L})
        for L in ex.map(perp, range(INI_PERP, fim * 1000, 199 * H)):
            P["PERP"].update({int(r[0]): [float(r[1]), float(r[5])] for r in L})
        for L in ex.map(fund, range(INI_PERP, fim * 1000, 30 * DIA)):
            P["FUND"].update({int(r["timepoint"]): float(r["fundingRate"]) for r in L})
    json.dump(P, open(PRECOS, "w"))
    print({k: (len(v), dt(min(v)), dt(max(v))) for k, v in P.items()}, f"{time.time() - t0:.0f}s")


def relatorio(ev):
    P = {k: {int(t): x for t, x in v.items()} for k, v in json.load(open(PRECOS)).items()}

    def ret(s, a, b):
        x, y = P[s].get(a), P[s].get(b)
        return None if not x or not y or x[1] <= 0 else 100 * (y[0] / x[0] - 1)

    tr, mot = [], Counter()
    for e in ev:
        if e["sai"] - e["ent"] < H:
            mot["menos de 1h de espera"] += 1; continue
        s = "PERP" if e["ent"] - 7 * DIA >= INI_PERP else "KCS"   # placebo no mesmo instrumento
        b, btc = ret(s, e["ent"], e["sai"]), ret("BTC", e["ent"], e["sai"])
        if b is None or btc is None:
            mot["sem candle"] += 1; continue
        mot["ok"] += 1
        f = 100 * sum(x for t, x in P["FUND"].items() if e["ent"] < t <= e["sai"]) if s == "PERP" else 0
        t = {**e, "ts": e["grupo"], "aviso": e["ts"], "inst": s, "bruto": b, "fund": f, "liq": b - .5 - f, "liq02": b - .2 - f, "excesso": b - btc}
        o = e["ts"] // H * H
        t["reacao"] = ret(s, o, e["ent"])
        x, y = ret(s, e["sai"], e["sai"] + DIA), ret("BTC", e["sai"], e["sai"] + DIA)
        t["depois"] = None if x is None or y is None else x - y
        if e["placebo_ok"]:
            x, y = ret(s, e["ent"] - 7 * DIA, e["sai"] - 7 * DIA), ret("BTC", e["ent"] - 7 * DIA, e["sai"] - 7 * DIA)
            t["pl_exc"] = None if x is None or y is None else x - y
            t["dif"] = None if t["pl_exc"] is None else t["excesso"] - t["pl_exc"]
        tr.append(t)
    print(f"trades {len(tr)} em {len({t['ts'] for t in tr})} grupos | {dict(mot)} | {dict(Counter(t['inst'] for t in tr))}")
    dur = sorted((t["sai"] - t["ent"]) / H for t in tr); print(f"duracao h: mediana {dur[len(dur)//2]:.0f}, max {dur[-1]:.0f}  ('anuncios' abaixo = grupos)")
    lo = {}
    for k, r in (("liq", "DECIDE liquido (0.5%)"), ("excesso", "DECIDE excesso sobre BTC"), ("dif", "DECIDE excesso - placebo"),
                 ("bruto", "bruto (desc.)"), ("liq02", "liq custo 0.2% (desc.)"), ("fund", "funding pago (desc.)"),
                 ("pl_exc", "excesso do placebo (desc.)"), ("reacao", "hora do aviso ate entrada (desc.)"),
                 ("depois", "excesso 24h apos inicio (desc.)")):
        s, lo[k] = D.linha(r, tr, k); print(s)
    for r, q in ([("espera >= 12h", [t for t in tr if t["sai"] - t["ent"] >= 12 * H])] +
                 [(a, [t for t in tr if dt(t["aviso"], "%Y") == a]) for a in ("2024", "2025", "2026")] +
                 [("sem os 3 maiores", sorted(tr, key=lambda t: t["liq"])[:-3])]):
        for k in ("bruto", "excesso"):
            print(D.linha(f"{r}: {k}", q, k)[0])
    x = sorted(t["liq"] for t in tr)
    print(f"mediana liq {x[len(x)//2]:+.2f}% | positivos {sum(v > 0 for v in x)}/{len(x)} | pior {x[0]:+.1f}% | melhor {x[-1]:+.1f}%")
    c = [lo[k] is not None and lo[k] > 0 for k in ("liq", "excesso", "dif")]
    print("criterios:", c, "\nDECISAO:", "SEM AMOSTRA" if len({t["ts"] for t in tr}) < 30 else "PASSA" if all(c) else "NAO PASSA")
    json.dump(tr, open(os.path.join(D.DIR_ANUNCIOS, "estudo157_trades.json"), "w"))


if __name__ == "__main__":
    modo, ev = (sys.argv + ["eventos"])[1], eventos()
    if modo == "eventos":
        q = [e for e in ev if e["sai"] - e["ent"] >= H]
        print("com pool KCS", len(ev), "| com espera >= 1h", len(q), "grupos", len({e["grupo"] for e in q}), "placebo ok", sum(e["placebo_ok"] for e in q),
              Counter(dt(e["ts"], "%Y") for e in q))
        for e in ev:
            if not 0 < e["ini"] - e["ts"] < 5 * DIA:
                print("CONFERIR", dt(e["ts"]), dt(e["ini"]), e["titulo"])
    elif modo == "baixar":
        baixar()
    else:
        relatorio(ev)
