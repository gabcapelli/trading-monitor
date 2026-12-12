"""
Estudos 122, 123 e 124 (B3, regras com muitas operacoes). PRE-REGISTRADOS em
12/12/2026, antes de calcular qualquer retorno. Tentativa unica, sem grade.

DADO
- BOVA11 diario (abertura e fechamento) do Yahoo, 2009 a 11/12/2026.
- Acoes: COTAHIST da B3, 2000 a 2026 (mercado a vista, lote padrao, ON/PN/UNT),
  o que inclui as empresas que sairam da bolsa. CDI do Banco Central.
- Precos sem ajuste. Um retorno diario e neutralizado (vira zero) quando e
  maior que 15% em modulo E o papel passou a negociar "ex" (ESPECI mudou para
  um marcador E...), ou quando a razao dos fechamentos fica a 2% de um fator de
  desdobramento ou grupamento (2, 3, 4, 5, 8, 10, 20, 50, 100 ou o inverso).
  Dividendo nao e ajustado (vies contra quem esta comprado).
- UNIVERSO em cada data: as 60 acoes de maior mediana de volume financeiro nos
  60 pregoes anteriores (ao menos 50 negociados), preco >= R$ 1, um papel por
  empresa (4 primeiras letras, o mais liquido).

ESTUDO 122: OVERNIGHT NO IBOVESPA (cerca de 250 operacoes por ano)
Hipotese: o premio de risco das acoes aparece entre o fechamento e a abertura.
- Compra BOVA11 no fechamento de D, vende na abertura de D+1. Todo dia.
- liq = retorno - CDI de D - 0.05%.
- CRITERIO: PASSA se liq tiver IC95 > 0 (bootstrap por mes) E a media de
  2019-2026 for > 0.

ESTUDO 123: RECUO CURTO EM TENDENCIA DE ALTA (IFR2 de Connors)
Hipotese: queda brusca de poucos dias em acao em alta reverte.
- Sinal no fechamento de D: acao no universo, fechamento > media de 200 e
  IFR de 2 periodos (Wilder) < 10. Sem posicao aberta no mesmo papel.
- Compra na abertura de D+1. Vende na abertura do dia seguinte ao primeiro
  fechamento acima da media de 5, ou apos 10 pregoes.
- liq = retorno - CDI do periodo - 0.20%.
- excesso = retorno - media do universo de D, de abertura a abertura, nas mesmas
  datas.
- CRITERIO: PASSA se liq E excesso tiverem IC95 > 0 (bootstrap por mes de
  entrada) E o excesso medio de 2015-2026 for > 0.

ESTUDO 124: REVERSAO SEMANAL DAS PIORES (52 cestas por ano)
Hipotese: o fornecimento de liquidez e pago; quem caiu mais na semana repoe.
- No ultimo pregao de cada semana, compra (abertura do pregao seguinte) as 6
  acoes do universo com pior retorno em 5 pregoes, peso igual, e vende na mesma
  abertura da semana seguinte.
- liq = cesta - CDI - 0.20% (giro total toda semana).
- excesso = cesta - media do universo no mesmo periodo.
- CRITERIO: PASSA se liq E excesso tiverem IC95 > 0 (bootstrap por mes) E o
  excesso medio de 2015-2026 for > 0.

Uso (de dentro de monitor/), depois de baixar os zips em cache_b3/cotahist/:
    python replay_b3_frequente.py --extrair     # zips -> acoes.csv.gz + BOVA11
    python replay_b3_frequente.py
"""

import gzip
import io
import json
import os
import statistics as st
import sys
import urllib.request
import zipfile
from collections import defaultdict
from datetime import date, datetime, timezone

import replay_b3_diario as B

DIR = B.DIR
ZIPS = os.path.join(DIR, "cotahist")
ACOES = os.path.join(ZIPS, "acoes.csv.gz")
BOVA = os.path.join(DIR, "bova11.json.gz")
FATORES = (2, 3, 4, 5, 8, 10, 20, 50, 100)
N_UNI, JAN_LIQ, MIN_OBS = 60, 60, 50


def extrair():
    u = ("https://query1.finance.yahoo.com/v8/finance/chart/BOVA11.SA?period1=0&period2=1797100000&interval=1d")
    r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}),
                                          timeout=60).read())["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    linhas = []
    for ts, o, c in zip(r["timestamp"], q["open"], q["close"]):
        d = datetime.fromtimestamp(ts, timezone.utc).date()
        if o and c and d <= B.FIM:
            linhas.append([d.isoformat(), round(o, 4), round(c, 4)])
    with gzip.open(BOVA, "wt", encoding="utf-8") as f:
        json.dump(linhas, f)
    n = 0
    with gzip.open(ACOES, "wt", encoding="utf-8") as out:
        for ano in range(2000, 2027):
            with zipfile.ZipFile(os.path.join(ZIPS, f"COTAHIST_A{ano}.ZIP")) as z:
                with z.open(z.namelist()[0]) as f:
                    for l in io.TextIOWrapper(f, encoding="latin-1"):
                        if l[:2] != "01" or l[10:12] != "02" or l[24:27] != "010":
                            continue
                        esp = l[39:49].strip()
                        if not esp.startswith(("ON", "PN", "UNT")):
                            continue
                        d = f"{l[2:6]}-{l[6:8]}-{l[8:10]}"
                        if d > B.FIM.isoformat():
                            continue
                        fat = int(l[210:217]) or 1
                        out.write(f"{l[12:24].strip()},{d},{int(l[56:69]) / 100 / fat},"
                                  f"{int(l[108:121]) / 100 / fat},{int(l[170:188]) / 100},{' '.join(esp.split())}\n")
                        n += 1
            print(ano, n)


def _marcador(esp):
    return any(p.startswith("E") for p in esp.split()[1:])


def carregar_acoes():
    """{ticker: dict(d=[datas], o=[abert. ajust.], c=[fech. ajust.], bruto=[fech.], vol=[...])}"""
    bruto = defaultdict(list)
    with gzip.open(ACOES, "rt", encoding="utf-8") as f:
        for l in f:
            tk, d, o, c, v, esp = l.rstrip("\n").split(",")
            bruto[tk].append((d, float(o), float(c), float(v), esp))
    out, neutros = {}, 0
    for tk, ls in bruto.items():
        ls.sort()
        ds, os_, cs, br, vs = [], [], [], [], []
        adj, prev = None, None
        for d, o, c, v, esp in ls:
            if c <= 0:
                continue
            if adj is None:
                adj = c
            else:
                raz = c / prev[0]
                evento = abs(raz - 1) > 0.15 and (
                    (_marcador(esp) and esp != prev[1])
                    or any(abs(raz / k - 1) <= 0.02 or abs(raz * k - 1) <= 0.02 for k in FATORES))
                if evento:
                    neutros += 1
                else:
                    adj *= raz
            prev = (c, esp)
            ds.append(d)
            cs.append(adj)
            os_.append(adj * (o / c) if o > 0 else adj)
            br.append(c)
            vs.append(v)
        out[tk] = {"d": ds, "o": os_, "c": cs, "bruto": br, "vol": vs, "i": {d: k for k, d in enumerate(ds)}}
    return out, neutros


def universos(ac, cal):
    """{data: [tickers]} -- recalculado em todo pregao."""
    vol = {tk: {d: a["vol"][k] for k, d in enumerate(a["d"])} for tk, a in ac.items()}
    por_dia = defaultdict(list)
    for tk, a in ac.items():
        for d in a["d"]:
            por_dia[d].append(tk)
    out = {}
    janela_tks = defaultdict(int)
    for k, d in enumerate(cal):
        for tk in por_dia[d]:
            janela_tks[tk] += 1
        if k >= JAN_LIQ:
            for tk in por_dia[cal[k - JAN_LIQ]]:
                janela_tks[tk] -= 1
        if k < JAN_LIQ - 1:
            continue
        cand = []
        for tk in por_dia[d]:
            if janela_tks[tk] < MIN_OBS or ac[tk]["bruto"][ac[tk]["i"][d]] < 1:
                continue
            v = vol[tk]
            cand.append((st.median(v[x] for x in cal[k - JAN_LIQ + 1:k + 1] if x in v), tk))
        cand.sort(reverse=True)
        vistos, uni = set(), []
        for _, tk in cand:
            if tk[:4] not in vistos:
                vistos.add(tk[:4])
                uni.append(tk)
            if len(uni) == N_UNI:
                break
        out[d] = uni
    return out


def preco(a, d, campo="o"):
    """Preco na data d; se o papel parou de negociar, o ultimo anterior."""
    k = a["i"].get(d)
    if k is None:
        import bisect
        k = bisect.bisect_right(a["d"], d) - 1
        campo = "c"
    return a[campo][k]


def ret_universo(ac, uni, d0, d1):
    xs = [preco(ac[t], d1) / preco(ac[t], d0) - 1 for t in uni if d0 in ac[t]["i"]]
    return 100 * sum(xs) / len(xs)


def grupos_mes(ev, chave):
    g = defaultdict(list)
    for e in ev:
        g[e["d"][:7]].append(e[chave])
    return [g[k] for k in sorted(g)]


def linha(rot, ev, chave):
    print(f"  {rot:<34}{B.fmt(B.boot(grupos_mes(ev, chave)))}")


def compoe_cdi(cdi, dias):
    f = 1.0
    for d in dias:
        f *= 1 + cdi.get(d, 0.0) / 100
    return 100 * (f - 1)


def decide(nome, ev, ano_rec, chaves=("liq", "exc"), rec="exc"):
    ic = {c: B.boot(grupos_mes(ev, c)) for c in chaves}
    r = B.media([e[rec] for e in ev if e["d"] >= ano_rec])
    anos = len({e["d"][:4] for e in ev})
    print(f"  operacoes: {len(ev)} ({len(ev) / anos:.0f} por ano) | positivas (liq) "
          f"{100 * sum(e['liq'] > 0 for e in ev) / len(ev):.0f}%")
    print(f"DECISAO {nome}:", "PASSA" if all(ic[c][1] > 0 for c in chaves) and r > 0 else "NAO PASSA")


def estudo122(cdi):
    print("\n=== ESTUDO 122: OVERNIGHT NO IBOVESPA (BOVA11) ===")
    with gzip.open(BOVA, "rt", encoding="utf-8") as f:
        s = [x for x in json.load(f) if x[0] >= "2009"]
    ev = []
    for (d, o, c), (d1, o1, c1) in zip(s, s[1:]):
        ov = 100 * (o1 / c - 1)
        ev.append({"d": d, "bruto": ov, "liq": ov - cdi.get(d, 0.0) - 0.05,
                   "liq002": ov - cdi.get(d, 0.0) - 0.02, "intra": 100 * (c1 / o1 - 1)})
    linha("LIQUIDO (decide)", ev, "liq")
    linha("bruto", ev, "bruto")
    linha("liquido com custo de 0.02%", ev, "liq002")
    linha("intradiario (abertura->fech.)", ev, "intra")
    linha("liquido 2019-2026", [e for e in ev if e["d"] >= "2019"], "liq")
    linha("bruto 2019-2026", [e for e in ev if e["d"] >= "2019"], "bruto")
    decide("122", ev, "2019", chaves=("liq",), rec="liq")


def estudo123(ac, uni, cal, cdi):
    print("\n=== ESTUDO 123: IFR2 < 10 EM TENDENCIA DE ALTA ===")
    sinais = defaultdict(list)
    for tk, a in ac.items():
        c, soma, up, dn = a["c"], 0.0, None, None
        for k in range(len(c)):
            soma += c[k] - (c[k - 200] if k >= 200 else 0)
            if k:
                g, p = max(c[k] - c[k - 1], 0), max(c[k - 1] - c[k], 0)
                up = g if up is None else (up + g) / 2
                dn = p if dn is None else (dn + p) / 2
            if k >= 199 and up is not None and up + dn > 0 and c[k] > soma / 200 and 100 * up / (up + dn) < 10:
                sinais[tk].append(k)
    ic = {d: k for k, d in enumerate(cal)}
    ev = []
    for tk, ks in sinais.items():
        a, livre = ac[tk], 0
        for k in ks:
            d = a["d"][k]
            if k < livre or tk not in uni.get(d, ()) or ic[d] + 1 >= len(cal):
                continue
            ent = cal[ic[d] + 1]
            if ent not in a["i"]:
                continue
            i0 = a["i"][ent]
            sai = None
            for j in range(i0, len(a["c"])):
                if a["c"][j] > sum(a["c"][j - 4:j + 1]) / 5 or j - i0 >= 9:
                    sai = j
                    break
            if sai is None or ic[a["d"][sai]] + 1 >= len(cal):
                continue
            fim = cal[ic[a["d"][sai]] + 1]
            bruto = 100 * (preco(a, fim) / a["o"][i0] - 1)
            custo = compoe_cdi(cdi, cal[ic[ent]:ic[fim]]) + 0.20
            ev.append({"d": ent, "bruto": bruto, "liq": bruto - custo,
                       "exc": bruto - ret_universo(ac, uni[d], ent, fim)})
            livre = sai + 1
    ev.sort(key=lambda e: e["d"])
    linha("LIQUIDO (decide)", ev, "liq")
    linha("EXCESSO (decide)", ev, "exc")
    linha("bruto", ev, "bruto")
    for rot, f in (("ate 2014", lambda d: d < "2015"), ("2015-2026", lambda d: d >= "2015")):
        linha(f"liquido {rot}", [e for e in ev if f(e["d"])], "liq")
        linha(f"excesso {rot}", [e for e in ev if f(e["d"])], "exc")
    decide("123", ev, "2015")


def estudo124(ac, uni, cal, cdi):
    print("\n=== ESTUDO 124: REVERSAO SEMANAL DAS 6 PIORES ===")
    sem = [date.fromisoformat(d).isocalendar()[:2] for d in cal]
    fins = [k for k in range(len(cal) - 1) if sem[k] != sem[k + 1] and cal[k] in uni]
    ev = []
    for k, k2 in zip(fins, fins[1:]):
        d, ent, fim = cal[k], cal[k + 1], cal[k2 + 1]
        d5 = cal[k - 5]
        rank = sorted((ac[t]["c"][ac[t]["i"][d]] / preco(ac[t], d5, "c"), t)
                      for t in uni[d] if ent in ac[t]["i"] and ac[t]["d"][0] <= d5)
        piores = [t for _, t in rank[:6]]
        if len(piores) < 6:
            continue
        bruto = 100 * B.media([preco(ac[t], fim) / ac[t]["o"][ac[t]["i"][ent]] - 1 for t in piores])
        ev.append({"d": ent, "bruto": bruto, "liq": bruto - compoe_cdi(cdi, cal[k + 1:k2 + 1]) - 0.20,
                   "exc": bruto - ret_universo(ac, uni[d], ent, fim)})
    linha("LIQUIDO (decide)", ev, "liq")
    linha("EXCESSO (decide)", ev, "exc")
    linha("bruto", ev, "bruto")
    for rot, f in (("ate 2014", lambda d: d < "2015"), ("2015-2026", lambda d: d >= "2015")):
        linha(f"liquido {rot}", [e for e in ev if f(e["d"])], "liq")
        linha(f"excesso {rot}", [e for e in ev if f(e["d"])], "exc")
    decide("124", ev, "2015")


def main(argv):
    if "--extrair" in argv:
        return extrair()
    _, cdi = B.carregar()
    estudo122(cdi)
    ac, neutros = carregar_acoes()
    cal = sorted({d for a in ac.values() for d in a["d"]})
    uni = universos(ac, cal)
    print(f"\nAcoes: {len(ac)} papeis, {len(cal)} pregoes ({cal[0]} a {cal[-1]}); "
          f"retornos neutralizados por evento: {neutros}")
    estudo123(ac, uni, cal, cdi)
    estudo124(ac, uni, cal, cdi)


if __name__ == "__main__":
    main(sys.argv[1:])
