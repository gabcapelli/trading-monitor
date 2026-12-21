"""
Estudo 156 (21/12/2026) -- a Binance corta o percentual de garantia (collateral ratio) de
uma moeda no Portfolio Margin: vender o perpetuo do aviso ate a vigencia.
PRE-REGISTRADO antes de olhar qualquer preco. Tentativa unica.

MECANISMO: quem usa a moeda como margem perde poder de garantia numa data marcada. Para
nao ser liquidado, vende a moeda, reduz posicao ou deposita outra garantia ate la.

EVENTOS (cache_anuncios/garantia_corpos.json.gz, 97 avisos com "Collateral Ratio" no titulo)
- Linhas moeda | % antes | % depois das tabelas de Portfolio Margin / Cross Margin.
  Fora: faixas do PM Pro e avisos so com "Asset No."/rank (sem % por moeda).
- CORTE = depois < antes (decide). AUMENTO = depois > antes (controle).
- Vigencia: a ultima data-hora UTC escrita ANTES da linha da moeda (varios avisos de 2025
  tem duas vigencias, uma por tabela).

OPERACAO (perp USDT-M, VENDIDO, sem stop nem alvo)
- Entrada: primeira abertura de 1h pelo menos 55 min depois do aviso.
- Saida: abertura da hora da vigencia. Se o perp acabar antes, ultimo candle.
- Precisa de candle com volume > 0 na entrada. Inclui perps ja removidos.
- `liq` = -bruto - 0.18% + funding real. `excesso` = -bruto - (vender os 20 majors).
- Placebo: mesma moeda e duracao, 30 dias antes, so quando a moeda nao teve outro corte
  avisado nos 40 dias anteriores (cortes em semanas seguidas contaminariam o placebo).

CRITERIO (bootstrap POR AVISO, IC95, 5000): PASSA se
  1. liq com IC95 > 0;  2. excesso com IC95 > 0;
  3. excesso do evento menos excesso do placebo, pareado, com IC95 > 0;
  4. os AUMENTOS vendidos NAO tem excesso com IC95 > 0 (senao e deriva das alts).
Menos de 30 avisos: SEM AMOSTRA.
DESCRITIVOS (nao decidem): saida em 24h; custo 0.5%; reacao ate a entrada; por ano;
corte que reduz a garantia a metade ou menos; mediana, pior trade e alta contra.

Uso: python replay_garantia.py eventos | baixar | relatorio
"""
import gzip, html, json, os, re, sys, time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import replay_deslistagem as D

ARQ = os.path.join(D.DIR_ANUNCIOS, "garantia_corpos.json.gz")
SAIDA = os.path.join(D.DIR_ANUNCIOS, "estudo156_trades.json")
H, DIA = D.H, D.DIA


def dt(t, f="%Y-%m-%d %H:%M"):
    return time.strftime(f, time.gmtime(t / 1000))


def texto(b):
    def w(n):
        if isinstance(n, list):
            return "".join(map(w, n))
        s = n.get("text", "") if n.get("node") == "text" else ""
        s += w(n.get("child") or [])
        return s + ("\n" if n.get("tag") in ("tr", "p", "li", "div", "h3") else
                    "|" if n.get("tag") in ("td", "th") else "")
    return html.unescape(re.sub("<[^>]+>", "", w(json.loads(b))))


def eventos():
    import calendar
    ev = {}
    for cod, (ts, titulo, corpo) in json.load(gzip.open(ARQ)).items():
        s = re.sub(r"[ \t\xa0]+", " ", texto(corpo))
        s = re.split(r"Please Note", s)[0]
        vig = None
        toks = [x.strip() for x in re.split(r"[|\n]+", s) if x.strip()]
        for i, tk in enumerate(toks):
            for m in re.finditer(r"(20\d\d)-(\d\d)-(\d\d) (?:at )?(\d\d):(\d\d)", tk):
                d = tuple(map(int, m.groups()))
                # paragrafo de abertura cita as duas datas: vale a 1a ate a tabela dizer outra
                if vig is None or "from" not in tk:
                    vig = calendar.timegm(d + (0,)) * 1000
            p = [re.fullmatch(r"(\d+(?:\.\d+)?) ?%", toks[i + k]) if i + k < len(toks) else None for k in (1, 2)]
            if not all(p) or re.search("%|:", tk) or vig is None:
                continue
            a, b = float(p[0][1]), float(p[1][1])
            for t in re.split(r"[,/ ]+", tk):
                if a != b and re.fullmatch(r"(?=.*[A-Z])[A-Z0-9]{1,12}", t) and not re.search("USD[TC]$", t):
                    ev[(cod, t)] = {"token": t, "ts": ts, "vig": vig, "antes": a, "depois": b, "cod": cod}
    ev = sorted(ev.values(), key=lambda e: (e["ts"], e["token"]))
    for e in ev:
        e["tipo"] = "corte" if e["depois"] < e["antes"] else "aumento"
        e["ent"] = -((-(e["ts"] + 55 * 60_000)) // H) * H
    for e in ev:
        e["placebo_ok"] = not any(o["token"] == e["token"] and o["tipo"] == "corte" and
                                  0 < e["ts"] - o["ts"] < 40 * DIA for o in ev)
    return ev


def achar(e):
    t = re.sub(r"^1M(?=BABY)", "", e["token"])
    mes = dt(e["ent"], "%Y-%m")
    for pre in ("", "1000", "1000000", "1M"):
        s = D.klines_mes("futures/um", f"{pre}{t}USDT", mes)
        if s.get(e["ent"], [0] * 5)[4] > 0:
            return f"{pre}{t}USDT"
    return None


def trade(e, cache):
    if e["vig"] <= e["ent"]:
        return None, "vigencia antes da entrada"
    sym = achar(e)
    if not sym:
        return None, "sem perp/volume na entrada"
    s = D.klines("futures/um", sym, e["ent"] - 30 * DIA, e["vig"])
    sai = e["vig"] // H * H
    if sai not in s or s[sai][4] == 0:
        vivos = [x for x in s if e["ent"] < x < sai and s[x][4] > 0]
        if not vivos:
            return None, "sem saida"
        sai = max(vivos)
    p0 = s[e["ent"]][0]
    t = {**e, "sym": sym, "sai": sai, "bruto": -100 * (s[sai][0] / p0 - 1),
         "contra": 100 * max(s[x][1] / p0 - 1 for x in s if e["ent"] <= x < sai)}
    t["fund"] = 100 * D.funding(sym, e["ent"], sai)
    h0 = e["ts"] // H * H
    t["reacao"] = 100 * (p0 / s[h0][0] - 1) if h0 in s and h0 < e["ent"] else None
    d1 = e["ent"] + DIA
    t["d1"] = -100 * (s[d1][0] / p0 - 1) if d1 in s and d1 <= sai else None
    a, b = s.get(e["ent"] - 30 * DIA), s.get(sai - 30 * DIA)
    t["pl"] = -100 * (b[0] / a[0] - 1) if e["placebo_ok"] and a and b and a[4] > 0 else None
    if cache is not None:
        c = D.cesta(e["ent"], sai, cache)
        t["liq"] = t["bruto"] - 0.18 + t["fund"]
        t["liq05"] = t["bruto"] - 0.5 + t["fund"]
        t["excesso"] = None if c is None else t["bruto"] - c
        cp = D.cesta(e["ent"] - 30 * DIA, sai - 30 * DIA, cache) if t["pl"] is not None else None
        t["pl_exc"] = None if cp is None else t["pl"] - cp
        t["dif"] = None if cp is None or c is None else t["excesso"] - t["pl_exc"]
        cd = D.cesta(e["ent"], d1, cache) if t["d1"] is not None else None
        t["d1_exc"] = None if cd is None else t["d1"] - cd
    return t, "ok"


def baixar(ev):
    t0 = time.time()
    with ThreadPoolExecutor(12) as ex:
        r = list(ex.map(lambda e: trade(e, None)[1], ev))
        meses = sorted({m for e in ev for m in D._meses(e["ent"] - 30 * DIA, e["vig"])})
        list(ex.map(lambda x: D.klines_mes("futures/um", *x), [(s, m) for s in D.MAJORS for m in meses]))
    print("baixado", Counter(r), f"{time.time() - t0:.0f}s")


def relatorio(ev):
    cache, T, mot = {}, defaultdict(list), defaultdict(Counter)
    for e in ev:
        t, m = trade(e, cache)
        mot[e["tipo"]][m] += 1
        if t:
            T[e["tipo"]].append(t)
    lo = {}
    for tipo in ("corte", "aumento"):
        tr = T[tipo]
        dur = sorted((t["sai"] - t["ent"]) / DIA for t in tr)
        print(f"\n== {tipo.upper()} vendido | {len(tr)} trades em {len({t['ts'] for t in tr})} avisos | "
              f"{dict(mot[tipo])} | duracao mediana {dur[len(dur)//2]:.1f} d")
        for k, rot in (("liq", "liquido"), ("excesso", "excesso sobre majors"), ("dif", "excesso - placebo (pareado)"),
                       ("bruto", "bruto (desc.)"), ("fund", "funding (desc.)"), ("liq05", "liq custo 0.5% (desc.)"),
                       ("d1_exc", "excesso 24h (desc.)"), ("pl_exc", "excesso do placebo (desc.)"),
                       ("reacao", "reacao ate a entrada (desc.)")):
            s, l = D.linha(rot, tr, k)
            print(s); lo[(tipo, k)] = l
        x = sorted(t["liq"] for t in tr)
        print(f"  mediana liq {x[len(x)//2]:+.2f}% | positivos {sum(v > 0 for v in x)}/{len(x)} | pior {x[0]:+.1f}% | "
              f"melhor {x[-1]:+.1f}% | maior alta contra {max(t['contra'] for t in tr):+.1f}%")
        for ano in ("2024", "2025", "2026"):
            sub = [t for t in tr if dt(t["ts"], "%Y") == ano]
            for k in ("liq", "excesso"):
                if sub: print(D.linha(f"{ano} {k}", sub, k)[0])
        if tipo == "corte":
            sub = [t for t in tr if t["depois"] <= t["antes"] / 2]
            for k in ("liq", "excesso"):
                print(D.linha(f"corte >= metade {k}", sub, k)[0])
    semf = [t["sym"] for v in T.values() for t in v if t["fund"] == 0 and t["sai"] - t["ent"] > DIA]
    print("\ntrades > 24h com funding zero (dado faltando?):", len(semf), semf[:10])
    n = len({t["ts"] for t in T["corte"]})
    c = [lo[("corte", k)] > 0 for k in ("liq", "excesso", "dif")] + [lo[("aumento", "excesso")] <= 0]
    print("criterios 1-4:", c, "\nDECISAO:", "SEM AMOSTRA" if n < 30 else "PASSA" if all(c) else "NAO PASSA")
    json.dump(T, open(SAIDA, "w"))


if __name__ == "__main__":
    ev = eventos()
    modo = sys.argv[1] if len(sys.argv) > 1 else "eventos"
    if modo == "eventos":
        for tp in ("corte", "aumento"):
            q = [e for e in ev if e["tipo"] == tp]
            print(tp, len(q), "moedas,", len({e["ts"] for e in q}), "avisos, placebo limpo", sum(e["placebo_ok"] for e in q))
        print("duracao (d):", sorted(Counter(round((e["vig"] - e["ent"]) / DIA) for e in ev).items()))
        for cod in {e["cod"]: 1 for e in ev if dt(e["ts"], "%Y-%m") in ("2025-04", "2025-07", "2025-09")}:
            q = [e for e in ev if e["cod"] == cod]
            print(dt(q[0]["ts"]), "ent", dt(q[0]["ent"]), {(e["tipo"], dt(e["vig"])): 0 for e in q}.keys())
    elif modo == "baixar":
        baixar(ev)
    else:
        relatorio(ev)
