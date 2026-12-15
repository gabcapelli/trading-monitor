"""
Estudos 146, 147 e 148 (forex). PRE-REGISTRADOS em 12/12/2026, antes de calcular
qualquer retorno. Rodada unica: se nenhum passar, o forex e encerrado.

DADO
- Spot diario: FRED H.10 (9 moedas contra o dolar), 1998 a 2026.
- Juro: taxa de politica monetaria dos bancos centrais (BIS, mensal; buraco =
  ultimo valor).
- Intradiario: HistData, candles de 1 minuto (horario de Nova York).
  CORRECAO de 12/12/2026, depois da 1a rodada: eu assumi UTC-5 fixo, mas o salto do
  payroll aparece as 08:30 no verao e no inverno, entao o arquivo segue o horario de
  verao dos EUA. Na 1a rodada (claude/forex_fuso_errado.log) a janela do 148 ficou
  13h-17h de Londres no verao. Corrigida so a conversao de horario; a regra nao mudou.
- S&P 500 diario: Yahoo ^GSPC.

MOEDAS (146 e 147): EUR, GBP, AUD, NZD, JPY, CAD, CHF, NOK, SEK, todas como valor
em dolar de 1 unidade. Janeiro/1999 a novembro/2026.
- Sinal no ultimo dia util do mes t; execucao no fechamento do 1o dia util do mes
  t+1; posicao ate o 1o dia util de t+2.
- Retorno de uma posicao comprada = retorno do spot + (juro da moeda - juro EUA)/12.
- Custo de varejo: 1% ao ano de spread de swap sobre o nocional bruto, mais 0.03%
  por unidade de nocional girada. Descritivo sem o spread de swap.

ESTUDO 146: CARRY. Compra as 3 de maior diferencial de juro (mes t-1) e vende as
3 de menor, peso 1/3 cada (bruto 2x).

ESTUDO 147: TENDENCIA (momentum de serie temporal). Em cada moeda, posicao +-1/9
pelo sinal do retorno total (spot + juro) dos 12 meses ate t.

CRITERIO 146/147: PASSA se a media mensal liquida tiver IC95 > 0 (bootstrap por
mes) E a media de 2015-2026 for > 0.

ESTUDO 148: FLUXO DO FIX DE FIM DE MES (Melvin e Prins)
Hipotese: se as acoes americanas subiram no mes, o estrangeiro que as detem fica
com menos hedge e vende dolar no fix de 16h de Londres do ultimo dia util.
- Sinal: S&P 500 do ultimo pregao do mes anterior ao penultimo do mes corrente.
- No ultimo dia util: entra as 12h de Londres, sai as 16h. S&P subiu -> compra a
  moeda contra o dolar; caiu -> vende.
- EURUSD, GBPUSD, AUDUSD, USDJPY, USDCHF, USDCAD, peso igual; um evento por mes,
  2002 a novembro/2026.
- liq = retorno na direcao do sinal - 0.02% (spread).
- excesso = direcao x (retorno do dia - media da mesma janela nos outros dias).
- CRITERIO: PASSA se liq E excesso tiverem IC95 > 0 E o excesso de 2015-2026 > 0.
- Descritivos: janela 15h-16h; reversao 16h-20h no sentido oposto.

Uso (de dentro de monitor/):
    python replay_forex.py --baixar
    python replay_forex.py
"""

import bisect
import csv
import gzip
import io
import json
import os
import random
import re
import sys
import time
import urllib.parse
import urllib.request
import zipfile
from datetime import date, datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(AQUI, "cache_forex")
MOEDAS = {"EUR": ("DEXUSEU", False, "XM"), "GBP": ("DEXUSUK", False, "GB"), "AUD": ("DEXUSAL", False, "AU"),
          "NZD": ("DEXUSNZ", False, "NZ"), "JPY": ("DEXJPUS", True, "JP"), "CAD": ("DEXCAUS", True, "CA"),
          "CHF": ("DEXSZUS", True, "CH"), "NOK": ("DEXNOUS", True, "NO"), "SEK": ("DEXSDUS", True, "SE")}
PARES = {"EURUSD": False, "GBPUSD": False, "AUDUSD": False, "USDJPY": True, "USDCHF": True, "USDCAD": True}
SWAP_AA, GIRO, SPREAD_FIX = 1.0, 0.03, 0.02
N_RES, SEED = 5000, 42
UA = {"User-Agent": "Mozilla/5.0"}
JANELAS = {"fix": (12, 16), "h1": (15, 16), "rev": (16, 20)}


def _get(url, dados=None, extra=None, timeout=180):
    base = {} if "stlouisfed" in url else UA      # o FRED trava com User-Agent de navegador
    req = urllib.request.Request(url, data=dados, headers={**base, **(extra or {})})
    for t in range(4):
        try:
            return urllib.request.urlopen(req, timeout=timeout).read()
        except Exception as e:
            if t == 3:
                raise
            print(f"  tentativa {t + 1} {url[-40:]}: {e}")
            time.sleep(15 * (t + 1))


def _grava(nome, obj):
    with gzip.open(os.path.join(DIR, nome), "wt", encoding="utf-8") as f:
        json.dump(obj, f)


def _le(nome):
    with gzip.open(os.path.join(DIR, nome), "rt", encoding="utf-8") as f:
        return json.load(f)


# --------------------------------------------------------------------------- dado

def londres_para_arquivo(d, hora):
    """Carimbo do HistData (hora de Nova York, COM horario de verao) para `hora` de Londres."""
    def domingo(mes, n):
        """n-esimo domingo do mes; n = -1 e o ultimo."""
        if n > 0:
            x = date(d.year, mes, 1)
            return x + timedelta((6 - x.weekday()) % 7 + 7 * (n - 1))
        x = date(d.year, mes, 31)
        return x - timedelta((x.weekday() + 1) % 7)
    bst = domingo(3, -1) <= d < domingo(10, -1)
    eua = (domingo(3, 2) <= d < domingo(11, 1)) if d.year >= 2007 else (domingo(4, 1) <= d < domingo(10, -1))
    return datetime(d.year, d.month, d.day, hora) - timedelta(hours=bst + (4 if eua else 5))


def horarios(par, ano, mes=None):
    """{data: {hora de Londres: preco}} de um zip do HistData."""
    pg = f"https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/{par.lower()}/{ano}"
    if mes:
        pg += f"/{mes}"
    h = _get(pg).decode("utf-8", "replace")
    tk = re.search(r'id="tk" value="([0-9a-f]+)"', h).group(1)
    corpo = urllib.parse.urlencode({"tk": tk, "date": str(ano), "datemonth": f"{ano}{mes:02d}" if mes else str(ano),
                                    "platform": "ASCII", "timeframe": "M1", "fxpair": par}).encode()
    z = zipfile.ZipFile(io.BytesIO(_get("https://www.histdata.com/get.php", corpo,
                                        {"Referer": pg, "Content-Type": "application/x-www-form-urlencoded"})))
    nome = next(n for n in z.namelist() if n.endswith(".csv"))
    mapa = {}
    for l in z.read(nome).decode().splitlines():
        t, o = l.split(";")[:2]
        mapa[t] = float(o)
    chaves = sorted(mapa)
    out = {}
    for dia in sorted({t[:8] for t in chaves}):
        d = date(int(dia[:4]), int(dia[4:6]), int(dia[6:]))
        if d.weekday() >= 5:
            continue
        px = {}
        for hora in (12, 15, 16, 20):
            alvo = londres_para_arquivo(d, hora)
            k = alvo.strftime("%Y%m%d %H%M%S")
            i = bisect.bisect_right(chaves, k) - 1
            # preco no horario, ou o ultimo ate 15 minutos antes
            if i >= 0 and chaves[i] >= (alvo - timedelta(minutes=15)).strftime("%Y%m%d %H%M%S"):
                px[hora] = mapa[chaves[i]]
        if px:
            out[d.isoformat()] = px
    return out


def baixar():
    os.makedirs(DIR, exist_ok=True)
    spot = {}
    for m, (sid, inv, _) in MOEDAS.items():
        r = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}").decode().splitlines()[1:]
        spot[m] = {l.split(",")[0]: (1 / float(l.split(",")[1]) if inv else float(l.split(",")[1]))
                   for l in r if l.split(",")[1] not in (".", "") and l >= "1997"}
    _grava("spot.json.gz", spot)
    areas = "+".join(["US"] + [v[2] for v in MOEDAS.values()])
    bis = _get(f"https://stats.bis.org/api/v1/data/WS_CBPOL/M.{areas}/all?format=csv&startPeriod=1997-01").decode()
    juros = {}
    for x in csv.DictReader(io.StringIO(bis)):
        if x.get("OBS_VALUE") and x["OBS_VALUE"] != "NaN":
            juros.setdefault(x["REF_AREA"], {})[x["TIME_PERIOD"]] = float(x["OBS_VALUE"])
    _grava("juros.json.gz", juros)
    r = json.loads(_get("https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?period1=946000000"
                        "&period2=1797100000&interval=1d"))["chart"]["result"][0]
    _grava("spx.json.gz", {datetime.fromtimestamp(t, timezone.utc).date().isoformat(): c
                           for t, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]) if c})
    print("diarios ok")
    for par in PARES:
        destino = os.path.join(DIR, f"{par}_ny.json.gz")
        if os.path.exists(destino):
            continue
        tudo, falhas = {}, []
        for ano, mes in [(a, None) for a in range(2002, 2026)] + [(2026, m) for m in range(1, 12)]:
            try:
                tudo.update(horarios(par, ano, mes))
            except Exception as e:
                falhas.append((ano, mes, str(e)[:60]))
            time.sleep(1)
        _grava(f"{par}_ny.json.gz", tudo)
        print(par, len(tudo), "dias | falhas:", falhas)


# --------------------------------------------------------------------------- estatistica

def boot(xs):
    if len(xs) < 5:
        return None
    rng = random.Random(SEED)
    n = len(xs)
    ms = sorted(sum(xs[rng.randrange(n)] for _ in range(n)) / n for _ in range(N_RES))
    return sum(xs) / n, ms[int(0.025 * N_RES)], ms[int(0.975 * N_RES) - 1], n


def linha(rot, xs):
    r = boot(xs)
    print(f"  {rot:<34}" + ("(insuficiente)" if not r else
                            f"n={r[3]:>4} media {r[0]:+6.3f}% IC95 [{r[1]:+6.3f}, {r[2]:+6.3f}]"))
    return r


def media(xs):
    return sum(xs) / len(xs) if xs else float("nan")


# --------------------------------------------------------------------------- 146/147

def meses(a="1997-01", b="2026-12"):
    y, m = int(a[:4]), int(a[5:])
    while f"{y}-{m:02d}" <= b:
        yield f"{y}-{m:02d}"
        y, m = y + (m == 12), 1 if m == 12 else m + 1


def mensais():
    spot, juros, = _le("spot.json.gz"), _le("juros.json.gz")
    lista = list(meses())

    def juro(area):
        out, ult = {}, None
        for m in lista:
            ult = juros[area].get(m, ult)
            out[m] = ult
        return out

    j = {m: juro(v[2]) for m, v in MOEDAS.items()}
    us = juro("US")
    primeiro, ultimo = {}, {}
    for moeda, s in spot.items():
        for d in sorted(s):
            primeiro.setdefault((moeda, d[:7]), s[d])
            ultimo[(moeda, d[:7])] = s[d]
    return lista, j, us, primeiro, ultimo


def carteira(nome, pesos_de, lista, j, us, primeiro):
    """pesos_de(i) -> {moeda: peso} decidido no fim do mes lista[i]; rende de i+1 (1o dia) a i+2 (1o dia)."""
    linhas, ant = [], {}
    for i in range(len(lista) - 2):
        t, e, s = lista[i], lista[i + 1], lista[i + 2]
        if not ("1999-01" <= e <= "2026-10"):
            continue
        w = pesos_de(i)
        if not w or any((m, e) not in primeiro or (m, s) not in primeiro for m in w):
            continue
        bruto = sum(p * (100 * (primeiro[(m, s)] / primeiro[(m, e)] - 1) + (j[m][e] - us[e]) / 12)
                    for m, p in w.items())
        giro = sum(abs(w.get(m, 0) - ant.get(m, 0)) for m in set(w) | set(ant))
        nocional = sum(abs(p) for p in w.values())
        sem_swap = bruto - GIRO * giro
        linhas.append((e, bruto, sem_swap - SWAP_AA / 12 * nocional, sem_swap))
        ant = w
    print(f"\n=== {nome} ===")
    r = linha("LIQUIDO (decide)", [x[2] for x in linhas])
    linha("bruto", [x[1] for x in linhas])
    linha("liquido sem spread de swap", [x[3] for x in linhas])
    linha("liquido 1999-2014", [x[2] for x in linhas if x[0] < "2015"])
    rec = [x[2] for x in linhas if x[0] >= "2015"]
    linha("liquido 2015-2026", rec)
    eq, pico, dd = 1.0, 1.0, 0.0
    for x in linhas:
        eq *= 1 + x[2] / 100
        pico = max(pico, eq)
        dd = min(dd, eq / pico - 1)
    print(f"  liquido ao ano {100 * (eq ** (12 / len(linhas)) - 1):+.2f}% | queda maxima {100 * dd:.1f}% | "
          f"{linhas[0][0]} a {linhas[-1][0]}")
    print(f"DECISAO {nome.split(':')[0]}:", "PASSA" if r[1] > 0 and media(rec) > 0 else "NAO PASSA")


def estudos_mensais():
    lista, j, us, primeiro, ultimo = mensais()

    def carry(i):
        ref = lista[i - 1]
        if any(j[m].get(ref) is None for m in MOEDAS) or us.get(ref) is None:
            return None
        ordem = sorted(MOEDAS, key=lambda m: j[m][ref] - us[ref])
        return {**{m: 1 / 3 for m in ordem[-3:]}, **{m: -1 / 3 for m in ordem[:3]}}

    def tendencia(i):
        if i < 13:
            return None
        w = {}
        for m in MOEDAS:
            ini = lista[i - 12]
            if (m, ini) not in ultimo or (m, lista[i]) not in ultimo:
                return None
            ret = ultimo[(m, lista[i])] / ultimo[(m, ini)] - 1
            ret += sum((j[m][x] - us[x]) / 1200 for x in lista[i - 11:i + 1])
            w[m] = 1 / 9 if ret > 0 else -1 / 9
        return w

    carteira("146: CARRY", carry, lista, j, us, primeiro)
    carteira("147: TENDENCIA 12 MESES", tendencia, lista, j, us, primeiro)


# --------------------------------------------------------------------------- 148

def estudo133():
    print("\n=== 148: FLUXO DO FIX DE FIM DE MES ===")
    spx = _le("spx.json.gz")
    dias_spx = sorted(spx)
    px = {p: _le(f"{p}_ny.json.gz") for p in PARES}
    por_mes = {}
    for d in dias_spx:
        por_mes.setdefault(d[:7], []).append(d)
    chaves = sorted(por_mes)

    def ret(par, d, a, b):
        h = px[par].get(d, {})
        if str(a) not in h or str(b) not in h:
            return None
        r = 100 * (h[str(b)] / h[str(a)] - 1)
        return -r if PARES[par] else r          # retorno da moeda contra o dolar

    fins = {por_mes[m][-1] for m in chaves}
    base = {(p, j): media([x for x in (ret(p, d, *JANELAS[j]) for d in px[p] if d not in fins) if x is not None])
            for p in PARES for j in JANELAS}
    ev = []
    for ant, m in zip(chaves, chaves[1:]):
        if not ("2002-01" <= m <= "2026-11") or len(por_mes[m]) < 10:
            continue
        ultimo, penult = por_mes[m][-1], por_mes[m][-2]
        d = 1 if spx[penult] > spx[por_mes[ant][-1]] else -1
        e = {"m": m}
        for j, (a, b) in JANELAS.items():
            sinal = -d if j == "rev" else d
            xs = [(ret(p, ultimo, a, b), base[(p, j)]) for p in PARES]
            xs = [(r, bs) for r, bs in xs if r is not None]
            if len(xs) < 4:
                continue
            e[j] = sinal * media([r for r, _ in xs]) - SPREAD_FIX
            e[j + "_exc"] = sinal * media([r - bs for r, bs in xs])
        if "fix" in e:
            ev.append(e)
    r_liq = linha("LIQUIDO 12h-16h (decide)", [e["fix"] for e in ev])
    r_exc = linha("EXCESSO 12h-16h (decide)", [e["fix_exc"] for e in ev])
    linha("excesso 2002-2014", [e["fix_exc"] for e in ev if e["m"] < "2015"])
    rec = [e["fix_exc"] for e in ev if e["m"] >= "2015"]
    linha("excesso 2015-2026", rec)
    for j, rot in (("h1", "15h-16h"), ("rev", "reversao 16h-20h")):
        linha(f"liquido {rot}", [e[j] for e in ev if j in e])
        linha(f"excesso {rot}", [e[j + "_exc"] for e in ev if j in e])
    print("DECISAO 148:", "PASSA" if r_liq[1] > 0 and r_exc[1] > 0 and media(rec) > 0 else "NAO PASSA")


def main(argv):
    if "--baixar" in argv:
        return baixar()
    estudos_mensais()
    estudo133()


if __name__ == "__main__":
    main(sys.argv[1:])
