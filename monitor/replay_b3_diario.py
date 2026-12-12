"""
Estudos 119, 120 e 121 (B3, dado diario). PRE-REGISTRADOS em 12/12/2026, antes de
calcular qualquer retorno. Tentativa unica, sem grade de parametros.

DADO
- Yahoo Finance, diario, fechamento ajustado (acoes e ^BVSP), ate 11/12/2026;
  CDI diario do Banco Central (serie 12). Tudo congelado em cache_b3/ por --baixar.
- Dias do Ibovespa sem fechamento no Yahoo sao descartados.

ESTUDO 119: REVERSAO DO SPREAD ON/PN
Hipotese: ON e PN da mesma empresa tem o mesmo fluxo de caixa; desvios do spread
vem de fluxo (indice, estrangeiro, governanca) e voltam.
- Pares (os que o Yahoo tem hoje): PETR3/4, ITUB3/4, BBDC3/4, GGBR3/4, CMIG3/4,
  USIM3/5, BRAP3/4, GOAU3/4, ITSA3/4. Ressalva: sao pares que sobreviveram.
- r = ln(ON/PN); z = (r - media 60d) / desvio 60d (janela ate o dia do sinal).
- Entrada: |z| >= 2 e par sem posicao; executa no fechamento do dia SEGUINTE.
  z > 0 -> vende ON e compra PN; z < 0 -> o contrario. Mesmo valor nas duas pontas.
- Saida: z cruza zero (executa no dia seguinte) ou 20 pregoes depois da entrada.
- Liquidez: mediana 60d do volume financeiro das DUAS pontas >= R$ 5 milhoes.
- Erro de dado: sinal descartado se qualquer ponta tiver retorno diario acima de
  40% em modulo na janela de formacao ou de posicao.
- liq = ret comprado - ret vendido - 0.40% (4 execucoes) - aluguel 3% a.a. na
  ponta vendida.
- CRITERIO: PASSA se a media de liq tiver IC95 > 0 (bootstrap por mes de entrada)
  E a media de 2015-2026 for > 0. Menos de 100 trades: SEM AMOSTRA.

ESTUDO 120: VIRADA DO MES NO IBOVESPA
Hipotese: fluxo de salario, aporte de fundo e rebalanceamento concentra compra na
virada do mes (Lakonishok e Smidt).
- Compra no fechamento do penultimo pregao do mes e vende no fechamento do 3o
  pregao do mes seguinte (4 retornos: ultimo dia e os 3 primeiros). 2000 a 2026.
- liq = retorno do indice - CDI do periodo - 0.05% (operado em WIN).
- excesso = retorno da janela - 4 x media diaria dos pregoes fora da janela.
- CRITERIO: PASSA se liq E excesso tiverem IC95 > 0 (bootstrap por evento) E o
  excesso medio de 2015-2026 for > 0.

ESTUDO 121: VENCIMENTO MENSAL DAS OPCOES SOBRE IBOVESPA
Hipotese: o vencimento (quarta-feira mais proxima do dia 15; sem pregao, o
seguinte) concentra ajuste de protecao; o indice se mexe de forma anormal antes
ou depois. Direcao desconhecida: teste bilateral.
- PRE = fechamento D-1 -> D; POS = D -> D+1. Controle: as mesmas janelas nas
  outras quartas-feiras. 2000 a 2026. (Desde 2025 ha opcoes semanais nas outras
  quartas, o que dilui o controle.)
- excesso = retorno - media do controle. Direcao d = sinal do excesso medio.
- liq = d * (retorno - CDI) - 0.05%.
- CRITERIO (2 janelas x 2 direcoes, Bonferroni: IC bilateral de 98.75%): uma
  janela PASSA se o IC98.75 do excesso exclui zero, o IC98.75 de liq fica acima
  de zero E o excesso de 2015-2026 tem o mesmo sinal.

Uso (de dentro de monitor/):
    python replay_b3_diario.py --baixar
    python replay_b3_diario.py
"""

import gzip
import json
import math
import os
import random
import statistics as st
import sys
import time
import urllib.request
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(AQUI, "cache_b3")
ARQ_PRECOS = os.path.join(DIR, "diario.json.gz")
ARQ_CDI = os.path.join(DIR, "cdi.json")
FIM = date(2026, 12, 11)
PARES = [("PETR3", "PETR4"), ("ITUB3", "ITUB4"), ("BBDC3", "BBDC4"), ("GGBR3", "GGBR4"),
         ("CMIG3", "CMIG4"), ("USIM3", "USIM5"), ("BRAP3", "BRAP4"), ("GOAU3", "GOAU4"),
         ("ITSA3", "ITSA4")]
JAN, Z_IN, MAX_DIAS, LIQ_MIN = 60, 2.0, 20, 5e6
CUSTO_PAR, ALUGUEL, SALTO = 0.40, 3.0, 0.40
CUSTO_IDX = 0.05
N_RES, SEED = 5000, 42


def baixar():
    os.makedirs(DIR, exist_ok=True)
    out = {}
    for tk in ["^BVSP"] + [t + ".SA" for p in PARES for t in p]:
        u = (f"https://query1.finance.yahoo.com/v8/finance/chart/{tk.replace('^', '%5E')}"
             "?period1=0&period2=1797100000&interval=1d")
        r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}),
                                              timeout=40).read())["chart"]["result"][0]
        q, adj = r["indicators"]["quote"][0], r["indicators"]["adjclose"][0]["adjclose"]
        linhas = []
        for ts, c, v, a in zip(r["timestamp"], q["close"], q["volume"], adj):
            d = datetime.fromtimestamp(ts, timezone.utc).date()
            if c and a and a > 0 and d <= FIM:
                linhas.append([d.isoformat(), round(a, 6), round(c * (v or 0))])
        out[tk.replace(".SA", "")] = linhas
        time.sleep(0.5)
    with gzip.open(ARQ_PRECOS, "wt", encoding="utf-8") as f:
        json.dump(out, f)
    print({k: len(v) for k, v in out.items()})


def carregar():
    with gzip.open(ARQ_PRECOS, "rt", encoding="utf-8") as f:
        px = json.load(f)
    with open(ARQ_CDI) as f:
        cdi = {datetime.strptime(x["data"], "%d/%m/%Y").date().isoformat(): float(x["valor"]) for x in json.load(f)}
    return px, cdi


def boot(grupos, lo_p=0.025, hi_p=0.975):
    """grupos: lista de listas; reamostra grupos. (media, lo, hi, n)."""
    n = sum(len(g) for g in grupos)
    if len(grupos) < 5:
        return None
    rng = random.Random(SEED)
    ms = []
    for _ in range(N_RES):
        s = k = 0
        for _ in range(len(grupos)):
            g = grupos[rng.randrange(len(grupos))]
            s += sum(g)
            k += len(g)
        ms.append(s / k)
    ms.sort()
    return sum(sum(g) for g in grupos) / n, ms[int(lo_p * N_RES)], ms[int(hi_p * N_RES) - 1], n


def fmt(r):
    return "(insuficiente)" if r is None else f"n={r[3]:>5} media {r[0]:+6.2f}% IC [{r[1]:+6.2f}, {r[2]:+6.2f}]"


def media(xs):
    return sum(xs) / len(xs) if xs else float("nan")


# --------------------------------------------------------------------------- 119

def trades_par(on, pn):
    a = {d: (p, v) for d, p, v in on}
    b = {d: (p, v) for d, p, v in pn}
    dias = sorted(set(a) & set(b))
    r = [math.log(a[d][0] / b[d][0]) for d in dias]
    z = [None] * len(dias)
    for i in range(JAN - 1, len(dias)):
        w = r[i - JAN + 1:i + 1]
        s = st.pstdev(w)
        z[i] = (r[i] - sum(w) / JAN) / s if s > 0 else None
    salto = [False] + [any(abs(s[dias[i]][0] / s[dias[i - 1]][0] - 1) > SALTO for s in (a, b))
                       for i in range(1, len(dias))]
    out, i, erros = [], JAN - 1, 0
    while i < len(dias) - 1:
        zi = z[i]
        if zi is None or abs(zi) < Z_IN or min(
                st.median(s[dias[j]][1] for j in range(i - JAN + 1, i + 1)) for s in (a, b)) < LIQ_MIN:
            i += 1
            continue
        ent, sinal = i + 1, 1 if zi > 0 else -1     # sinal +1: vende ON, compra PN
        sai = None
        for j in range(ent, len(dias)):
            if j - ent >= MAX_DIAS:
                sai = j
                break
            if z[j] is not None and z[j] * sinal <= 0:
                sai = min(j + 1, ent + MAX_DIAS)
                break
        if sai is None or sai >= len(dias) or sai <= ent:
            break                                   # posicao ainda aberta no fim do dado
        if any(salto[i - JAN + 1:sai + 1]):
            erros += 1
        else:
            ron = a[dias[sai]][0] / a[dias[ent]][0] - 1
            rpn = b[dias[sai]][0] / b[dias[ent]][0] - 1
            liq = 100 * sinal * (rpn - ron) - CUSTO_PAR - ALUGUEL * (sai - ent) / 252
            out.append({"d": dias[ent], "liq": liq, "bruto": 100 * sinal * (rpn - ron), "dur": sai - ent})
        i = sai
    return out, erros


def estudo119(px):
    print("\n=== ESTUDO 119: REVERSAO DO SPREAD ON/PN ===")
    todos, erros = [], 0
    for on, pn in PARES:
        t, e = trades_par(px[on], px[pn])
        erros += e
        for x in t:
            x["par"] = on[:4]
        todos += t
        if t:
            print(f"  {on[:4]}: n={len(t):>4} liq {media([x['liq'] for x in t]):+.2f}% bruto "
                  f"{media([x['bruto'] for x in t]):+.2f}% desde {min(x['d'] for x in t)[:4]}")
        else:
            print(f"  {on[:4]}: sem trade (liquidez)")
    print(f"Descartados por erro de dado: {erros}")

    def por_mes(sub, ch):
        g = defaultdict(list)
        for x in sub:
            g[x["d"][:7]].append(x[ch])
        return [g[k] for k in sorted(g)]

    rl = boot(por_mes(todos, "liq"))
    rec = [x for x in todos if x["d"] >= "2015"]
    print(f"LIQUIDO (decide)      {fmt(rl)}")
    print(f"bruto                 {fmt(boot(por_mes(todos, 'bruto')))}")
    print(f"liquido 2015-2026     {fmt(boot(por_mes(rec, 'liq')))}")
    print(f"liquido ate 2014      {fmt(boot(por_mes([x for x in todos if x['d'] < '2015'], 'liq')))}")
    if todos:
        print(f"duracao mediana {st.median(x['dur'] for x in todos)} pregoes | positivos "
              f"{sum(x['liq'] > 0 for x in todos)}/{len(todos)}")
    if len(todos) < 100:
        print(f"DECISAO 119: SEM AMOSTRA ({len(todos)})")
    else:
        print("DECISAO 119:", "PASSA" if rl[1] > 0 and media([x["liq"] for x in rec]) > 0 else "NAO PASSA")


# --------------------------------------------------------------------------- 120/121

def serie_idx(px, cdi):
    s = [(d, p) for d, p, _ in px["^BVSP"] if d >= "1999-12-01"]
    dias = [d for d, _ in s]
    ret = [None] + [100 * (s[i][1] / s[i - 1][1] - 1) for i in range(1, len(s))]
    cd = [cdi.get(d, 0.0) for d in dias]        # CDI do dia, em %
    return dias, ret, cd


def estudo120(px, cdi):
    print("\n=== ESTUDO 120: VIRADA DO MES NO IBOVESPA ===")
    dias, ret, cd = serie_idx(px, cdi)
    ev, na_janela = [], set()
    for i in range(1, len(dias) - 3):
        if dias[i][:7] != dias[i + 1][:7] and dias[i] >= "2000":   # i = ultimo pregao do mes
            jan = range(i, i + 4)
            na_janela.update(jan)
            bruto = 100 * (math.prod(1 + ret[j] / 100 for j in jan) - 1)
            custo_cdi = 100 * (math.prod(1 + cd[j] / 100 for j in jan) - 1)
            ev.append({"d": dias[i], "bruto": bruto, "liq": bruto - custo_cdi - CUSTO_IDX})
    fora = [ret[j] for j in range(1, len(dias)) if j not in na_janela and dias[j] >= "2000"]
    base = 4 * media(fora)
    for e in ev:
        e["exc"] = e["bruto"] - base
    print(f"Eventos: {len(ev)} | media diaria fora da janela {media(fora):+.3f}%")
    res = {}
    for ch, rot in (("liq", "LIQUIDO (decide)"), ("exc", "EXCESSO (decide)"), ("bruto", "bruto")):
        res[ch] = boot([[e[ch]] for e in ev])
        print(f"{rot:<22}{fmt(res[ch])}")
    for rot, filtro in (("2000-2014", lambda d: d < "2015"), ("2015-2026", lambda d: d >= "2015")):
        sub = [e for e in ev if filtro(e["d"])]
        print(f"excesso {rot:<14}{fmt(boot([[e['exc']] for e in sub]))}")
        print(f"liquido {rot:<14}{fmt(boot([[e['liq']] for e in sub]))}")
    rec = media([e["exc"] for e in ev if e["d"] >= "2015"])
    print("DECISAO 120:", "PASSA" if res["liq"][1] > 0 and res["exc"][1] > 0 and rec > 0 else "NAO PASSA")


def quarta_venc(ano, mes):
    d15 = date(ano, mes, 15)
    return min((d15 + timedelta(days=k) for k in range(-3, 4)
                if (d15 + timedelta(days=k)).weekday() == 2), key=lambda d: abs((d - d15).days))


def estudo121(px, cdi):
    print("\n=== ESTUDO 121: VENCIMENTO MENSAL DAS OPCOES SOBRE IBOVESPA ===")
    dias, ret, cd = serie_idx(px, cdi)
    venc = []
    for a in range(2000, 2027):
        for m in range(1, 13):
            alvo = quarta_venc(a, m).isoformat()
            i = next((k for k, d in enumerate(dias) if d >= alvo), None)
            if i is not None and 1 <= i < len(dias) - 1:
                venc.append(i)
    vset = set(venc)
    ctrl = [i for i in range(1, len(dias) - 1)
            if dias[i] >= "2000" and date.fromisoformat(dias[i]).weekday() == 2 and i not in vset]
    print(f"Vencimentos: {len(venc)} | quartas de controle: {len(ctrl)}")
    passou = []
    for nome, k in (("PRE", 0), ("POS", 1)):
        mc = media([ret[i + k] for i in ctrl])
        exc = [ret[i + k] - mc for i in venc]
        d = 1 if sum(exc) > 0 else -1
        liq = [d * (ret[i + k] - cd[i + k]) - CUSTO_IDX for i in venc]
        re_ = boot([[x] for x in exc], 0.00625, 0.99375)
        rl = boot([[x] for x in liq], 0.00625, 0.99375)
        rec = media([x for x, i in zip(exc, venc) if dias[i] >= "2015"])
        print(f"{nome}: evento {media([ret[i + k] for i in venc]):+.3f}% | controle {mc:+.3f}% | "
              f"direcao {'COMPRADO' if d > 0 else 'VENDIDO'}")
        print(f"  excesso (IC98.75) {fmt(re_)} | 2015-2026 {rec:+.3f}%")
        print(f"  liquido (IC98.75) {fmt(rl)}")
        if (re_[1] > 0 or re_[2] < 0) and rl[1] > 0 and (rec > 0) == (d > 0):
            passou.append(nome)
    print("DECISAO 121:", "PASSA em " + ", ".join(passou) if passou else "NAO PASSA")


def main(argv):
    if "--baixar" in argv:
        return baixar()
    px, cdi = carregar()
    estudo119(px)
    estudo120(px, cdi)
    estudo121(px, cdi)


if __name__ == "__main__":
    main(sys.argv[1:])
