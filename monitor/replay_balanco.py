"""
Estudo 201 -- continuacao depois do balanco nos perpetuos de acao da Binance.
PRE-REGISTRADO em 02/01/2027, antes de olhar qualquer retorno depois da entrada.

HIPOTESE: a empresa divulga o balanco com a bolsa fechada, quando pouca gente negocia, e o preco leva
horas para absorver a noticia. Quem entra a favor do movimento inicial, antes de a bolsa abrir, ganha.
POR QUE NAO REPETE: o 106 era o fim de semana, sem noticia; o 56 era dado macro em BTC e ETH.

UNIVERSO: perpetuos USDT-M da Binance com underlyingType EQUITY cujo ticker esta na lista da SEC.
EVENTO: 8-K com item 2.02 (resultado trimestral), hora de aceite da SEC (UTC), em dia de pregao de Nova York,
aceito entre 16:00 e 19:30 NY, pelo menos 3 dias depois da estreia do perpetuo. Mesma acao: 20 dias de intervalo.
LIQUIDEZ: mediana >= US$ 1 milhao/dia nos dias uteis dos 10 dias anteriores (minimo de 3 dias).
ENTRADA: abertura da primeira hora cheia pelo menos 30 min depois do aceite (aceite 16:05 -> 17:00 NY).
SINAL: W = preco de entrada / preco das 16:00 NY do mesmo dia - 1. So opera com |W| >= 2% (limiar redondo).
LADO: a favor de W (comprado se subiu, vendido se caiu).
SAIDA: 16:00 NY do pregao seguinte. Sem stop.
CUSTO: 0,30% ida e volta (livro fino fora do pregao) e funding real.
PLACEBO: mesma acao, mesmas horas de referencia, entrada e saida, nos ate 20 pregoes anteriores sem balanco
na janela, a favor do movimento de cada dia (sem limiar, porque quase nunca chega a 2%), mesmo custo, sem funding.
Excesso = liquido do trade sem funding - media do placebo (minimo de 5 dias; senao o trade fica fora do excesso).
ESTATISTICA: bootstrap por dia de entrada (os balancos do mesmo dia andam juntos), 10.000, semente 42, IC de 99,5%.

CRITERIO (todos juntos): liquido com IC99,5 > 0; excesso com IC99,5 > 0; liquido medio > 0 nas duas metades por data.
Menos de 60 trades = SEM AMOSTRA. Se os dois ICs de 95% forem > 0 mas algum de 99,5% nao for = INCONCLUSIVO: nao
passa, e so balancos novos (a partir de 03/01/2027) decidem, com esta mesma regra.
DESCRITIVO, nao decide: saida na abertura seguinte (10:00 NY), so comprados e so vendidos, liquidez >= US$ 5 mi/dia,
trade menos QQQ na mesma janela, balancos divulgados antes da abertura.
TENTATIVA UNICA: nao variar limiar, hora de entrada, prazo ou liquidez sobre estes eventos.
Desdobramento de acao nao e ajustado no candle: salto de 1h acima de 45% dentro da janela e listado e conferido a mao.

Uso: python replay_balanco.py contar | relatorio
"""
import calendar, collections, json, os, random, statistics as st, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

AQUI = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(AQUI, "cache_anuncios", "balancos_sec.json")
FAPI, NY, H = "https://fapi.binance.com/fapi/v1/", ZoneInfo("America/New_York"), 3_600_000
CUSTO, LIM, LIQ, N_MIN = 0.30, 2.0, 1e6, 60
FERIADOS = {"2026-01-01", "2026-01-19", "2026-02-16", "2026-04-03", "2026-05-25", "2026-06-19", "2026-07-03",
            "2026-09-07", "2026-11-26", "2026-12-25", "2027-01-01"}


def get(url):
    for i in range(5):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(
                url, headers={"User-Agent": "research-script contact@example.com"}), timeout=25))
        except Exception as e:
            er = e; time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"{url}: {er}")


def pregao(d):
    return d.weekday() < 5 and d.isoformat() not in FERIADOS


def vizinho(d, passo):
    d += timedelta(days=passo)
    while not pregao(d): d += timedelta(days=passo)
    return d


def ms(d, h):
    return int(datetime(d.year, d.month, d.day, h, tzinfo=NY).timestamp() * 1000)


def balancos():
    if os.path.exists(ARQ): return json.load(open(ARQ))
    cik = {v["ticker"].replace("-", ""): v["cik_str"] for v in get("https://www.sec.gov/files/company_tickers.json").values()}
    ss = [s for s in get(FAPI + "exchangeInfo")["symbols"] if s.get("underlyingType") == "EQUITY" and s["symbol"][:-4] in cik]

    def um(s):
        time.sleep(.3)
        r = get(f"https://data.sec.gov/submissions/CIK{cik[s['symbol'][:-4]]:010d}.json")["filings"]["recent"]
        return s["symbol"], sorted(calendar.timegm(time.strptime(r["acceptanceDateTime"][i][:19], "%Y-%m-%dT%H:%M:%S")) * 1000
                                   for i in range(len(r["form"])) if r["form"][i] == "8-K" and "2.02" in r["items"][i]
                                   and r["filingDate"][i] >= "2025-12-01"), s["onboardDate"]
    with ThreadPoolExecutor(4) as ex: out = {a: {"on": o, "t": t} for a, t, o in ex.map(um, ss)}
    json.dump(out, open(ARQ, "w")); return out


def velas(s, iv, ini, fim):
    """{abertura_ms: (abertura, volume US$, fechamento)}; cache em disco. Peso na API: 1 ate 99 velas, 5 ate 1000."""
    fp = os.path.join(AQUI, "cache_balanco", f"{s}_{iv}_{ini}_{fim}.json")
    if not os.path.exists(fp):
        k = get(f"{FAPI}klines?symbol={s}&interval={iv}&startTime={ini}&endTime={fim}&limit={99 if iv == '1d' else 1000}")
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        json.dump([[int(x[0]), float(x[1]), float(x[7]), float(x[4])] for x in k], open(fp, "w"))
    return {x[0]: tuple(x[1:]) for x in json.load(open(fp))}


def eventos(antes=False):
    """Eventos com o movimento ate a entrada; o que vem depois fica em 'v' e so o relatorio usa."""
    B, mot, lst = balancos(), collections.Counter(), []
    for s, b in B.items():
        ult = 0
        for t in b["t"]:
            if t < b["on"] + 72 * H: continue
            mot["depois da estreia"] += 1
            if t - ult < 20 * 24 * H: mot["repetido em 20 dias"] += 1; continue
            ult = t; d = datetime.fromtimestamp(t / 1000, NY); m = d.hour * 60 + d.minute
            if not pregao(d.date()) or not ((240 <= m <= 510) if antes else (960 <= m <= 1170)): mot["fora do horario"] += 1; continue
            lst.append((s, t, d))

    def um(x):
        s, t, d = x; dia = d.date(); ent = -(-(t + H // 2) // H) * H
        dv = [v[1] for k, v in velas(s, "1d", t - 11 * 24 * H, t - 24 * H).items() if time.gmtime(k / 1000).tm_wday < 5]
        if len(dv) < 3 or st.median(dv) < LIQ: return "sem liquidez"
        ref_d = vizinho(dia, -1) if antes else dia; sai_d = dia if antes else vizinho(dia, 1)
        ref, sai = ms(ref_d, 16), ms(sai_d, 16)
        if sai > time.time() * 1000 - H: return "janela aberta"
        v = velas(s, "1h", t - 37 * 24 * H, sai)
        if any(k not in v or v[k][1] <= 0 for k in (ref, ent, sai)): return "sem vela"
        return dict(s=s, t=t, dia=dia.isoformat(), ref=ref, ent=ent, sai=sai, abre=ms(sai_d, 10), w=100 * (v[ent][0] / v[ref][0] - 1),
                    liq=st.median(dv), he=datetime.fromtimestamp(ent / 1000, NY).hour, v=v, b=B[s]["t"])
    with ThreadPoolExecutor(6) as ex: R = list(ex.map(um, lst))
    mot.update(r for r in R if isinstance(r, str)); R = [r for r in R if isinstance(r, dict)]
    mot["|W| < 2%"] = sum(abs(r["w"]) < LIM for r in R)
    return [r for r in R if abs(r["w"]) >= LIM], mot


def conta(e, qqq, antes=False):
    v, L = e["v"], 1 if e["w"] > 0 else -1
    f = sum(float(x["fundingRate"]) for x in get(f"{FAPI}fundingRate?symbol={e['s']}&startTime={e['ent'] + 60000}&endTime={e['sai'] + 60000}&limit=100"))
    r = lambda a, b: 100 * (v[b][0] / v[a][0] - 1)
    e["bruto"] = L * r(e["ent"], e["sai"]); e["fund"] = -L * 100 * f; e["liq_"] = e["bruto"] - CUSTO + e["fund"]
    e["ab"] = L * r(e["ent"], e["abre"]) - CUSTO if e["abre"] in v else None
    if all(k in qqq for k in (e["ent"], e["sai"])): e["qqq"] = e["liq_"] - L * 100 * (qqq[e["sai"]][0] / qqq[e["ent"]][0] - 1)
    P, d = [], datetime.fromisoformat(e["dia"]).date()
    for _ in range(20):
        d = vizinho(d, -1); a, b, c = (ms(vizinho(d, -1), 16), ms(d, e["he"]), ms(d, 16)) if antes else (ms(d, 16), ms(d, e["he"]), ms(vizinho(d, 1), 16))
        if c > e["ref"] or any(k not in v or v[k][1] <= 0 for k in (a, b, c)) or any(a - 24 * H <= t <= c for t in e["b"]): continue
        w = r(a, b)
        if w: P.append((1 if w > 0 else -1) * r(b, c) - CUSTO)
    e["exc"] = e["bruto"] - CUSTO - st.mean(P) if len(P) >= 5 else None
    k = sorted(x for x in v if e["ref"] <= x <= e["sai"]); e["salto"] = max(abs(v[x][2] / v[x][0] - 1) for x in k)
    return e


def ic(nome, ev, campo):
    q = [e for e in ev if e.get(campo) is not None]
    if len(q) < 5: print(f"  {nome}: n={len(q)}"); return None
    c = collections.defaultdict(list); [c[e["dia"]].append(e[campo]) for e in q]; g = [(sum(x), len(x)) for x in c.values()]
    rnd = random.Random(42); b = []
    for _ in range(10000):
        z = rnd.choices(g, k=len(g)); b.append(sum(x[0] for x in z) / sum(x[1] for x in z))
    b.sort(); y = [e[campo] for e in q]; m = st.mean(y)
    print(f"  {nome}: {m:+.2f}%  IC99,5 [{b[25]:+.2f}, {b[9974]:+.2f}]  IC95 [{b[250]:+.2f}, {b[9749]:+.2f}]  mediana {st.median(y):+.2f}  positivos {sum(x > 0 for x in y)}/{len(y)}  dias {len(g)}")
    return m, b[25], b[250]


def main():
    ev, mot = eventos()
    print("ESTUDO 201 -- continuacao depois do balanco\n", dict(mot))
    print(f"trades {len(ev)}, acoes {len({e['s'] for e in ev})}, dias {len({e['dia'] for e in ev})}, comprados {sum(e['w'] > 0 for e in ev)}, "
          f"|W| mediano {st.median(abs(e['w']) for e in ev):.1f}%, por mes {dict(sorted(collections.Counter(e['dia'][:7] for e in ev).items()))}")
    if sys.argv[1:] != ["relatorio"]: return
    qqq = {}
    for i in range(7): qqq.update(velas("QQQUSDT", "1h", 1_775_400_000_000 + i * 1000 * H, 1_775_400_000_000 + (i + 1) * 1000 * H - 1))
    with ThreadPoolExecutor(6) as ex: ev = sorted(ex.map(lambda e: conta(e, qqq), ev), key=lambda e: e["ent"])
    print("saltos de 1h > 45% (conferir desdobramento):", [(e["s"], e["dia"], round(100 * e["salto"])) for e in ev if e["salto"] > .45])
    print("\nDECIDE"); ic("bruto", ev, "bruto"); L = ic("liquido", ev, "liq_"); X = ic("excesso sobre o placebo", ev, "exc"); m = len(ev) // 2
    A, B = (st.mean(e["liq_"] for e in q) for q in (ev[:m], ev[m:])); print(f"  metades {A:+.2f} / {B:+.2f} (corte em {ev[m]['dia']})")
    ok = L[1] > 0 and X[1] > 0 and A > 0 and B > 0
    print("  DECISAO:", "SEM AMOSTRA" if len(ev) < N_MIN else "PASSA" if ok else "INCONCLUSIVO" if L[2] > 0 and X[2] > 0 else "NAO PASSA")
    print("\nDESCRITIVO (nao decide)"); ic("funding", ev, "fund"); ic("saida na abertura seguinte", ev, "ab"); ic("menos QQQ", ev, "qqq")
    ic("so comprados", [e for e in ev if e["w"] > 0], "liq_"); ic("so vendidos", [e for e in ev if e["w"] < 0], "liq_")
    ic("liquidez >= 5 mi", [e for e in ev if e["liq"] >= 5e6], "liq_")
    o = sorted(ev, key=lambda e: e["liq_"]); ic("sem os 3 melhores", o[:-3], "liq_")
    for n, q in (("piores", o[:5]), ("melhores", o[-5:])): print(f"  {n}:", [(e["s"][:-4], e["dia"], round(e["w"], 1), round(e["liq_"], 1)) for e in q])
    pa, _ = eventos(True)
    with ThreadPoolExecutor(6) as ex: pa = list(ex.map(lambda e: conta(e, qqq, True), pa))
    ic("balancos antes da abertura", pa, "liq_")


if __name__ == "__main__":
    main()
