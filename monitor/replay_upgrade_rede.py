"""
Estudo 117 (upgrade de rede / hard fork anunciado pela Binance). PRE-REGISTRADO em
12/12/2026, antes de olhar qualquer preco. Tentativa unica.

HIPOTESE
Um upgrade de rede e um catalisador agendado e conhecido: o anuncio da Binance
sai de horas a dias antes, com data e hora. Quem espera "comprar o boato" entra
depois do aviso e sai na hora do upgrade. A familia de estudos de anuncio da
Binance (28/29/37/87) mostrou que o efeito de evento existe quando o fluxo e
forcado e agendado; aqui o fluxo e especulativo, entao a chance e baixa.

EVENTOS (sem preco nenhum; contagem feita antes dos retornos)
- Catalogo 157 ("Maintenance Updates") da Binance, 2022 a 2026
  (cache_anuncios/cat157.json, baixado por `--baixar`).
- Titulo comeca com "Binance Will Support" ou "Network Upgrade for" e contem
  "Network Upgrade" ou "Hard Fork". Fora: titulos com Completed, Postponed,
  Cancel, Resum, Reopen, Update on.
- Tickers = todos os "(TICKER)" do titulo; um evento por ticker. Fica so quem
  tem perpetuo USDT-M da Binance no mes do aviso (simbolo_perp; tambem 1000X).
- Hora do upgrade = data/hora depois de "approximately at" na frase
  "will take place at the block height of ..., or approximately at AAAA-MM-DD
  HH:MM (UTC)" do corpo do aviso. Sem essa frase: fora (contado).
- Dois tickers do mesmo aviso contam como um grupo no bootstrap.
- Dois avisos do mesmo ticker no mesmo dia: fica o primeiro.
- Fora: evento com menos de 60 min entre a entrada e o upgrade.

OPERACAO (perpetuo do ticker, comprado, sem stop)
- Entrada: abertura do minuto floor(aviso) + 60 min (pior caso do workflow horario).
- Saida: abertura do minuto da hora do upgrade.
- `liq` (decide) = bruto - 0.5% - funding real (custo dos estudos de evento
  38/39/85/86/87).
- `excesso` (decide) = bruto - a mesma operacao no BTCUSDT nos mesmos minutos.
- Bootstrap por aviso (grupo), IC95, 5000 reamostragens (replay_latencia.boot).
- CRITERIO: PASSA se `liq` E `excesso` tiverem IC95 inteiro acima de zero. Com
  menos de 30 eventos: SEM AMOSTRA.

DESCRITIVOS (nao decidem; e nenhum deles pode virar regra sobre estes eventos)
- liquido com custo de 0.18%; entrada com 2 min; movimento entre o aviso e a
  entrada; placebo 30 dias antes (mesma janela, mesmo ticker); so 2024-26;
  so "Hard Fork" vs so "Network Upgrade"; por ano.
- Braco B ("vender a noticia"): vendido de [upgrade, upgrade + 24h], custo 0.5%
  mais funding recebido. Descritivo: e o mesmo evento visto pelo outro lado.

Uso (de dentro de monitor/):
    python replay_upgrade_rede.py --baixar     # catalogo 157 (so titulos)
    python replay_upgrade_rede.py --contar     # eventos, sem preco
    python replay_upgrade_rede.py              # rodada unica
"""

import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone

import replay_deslistagem as D
import replay_latencia as RL
from replay_launchpool import _texto

MIN = 60_000
DIA = 24 * 60 * MIN
ARQ_CAT = os.path.join(D.DIR_ANUNCIOS, "cat157.json")
ARQ_CORPOS = os.path.join(D.DIR_ANUNCIOS, "upgrade_corpos.json")
URL_CAT = ("https://www.binance.com/bapi/composite/v1/public/cms/article/list/query"
           "?type=1&catalogId=157&pageNo={}&pageSize=50")
URL_CORPO = "https://www.binance.com/bapi/composite/v1/public/cms/article/detail/query?articleCode="
CUSTO, CUSTO_BAIXO = 0.5, 0.18
ENTRADA_MIN = 60
PLACEBO_DIAS = 30
MIN_EVENTOS = 30
DATA = r"(\d{4})[-/](\d{2})[-/](\d{2})\s+(\d{1,2}):(\d{2})"
EXCLUI = re.compile(r"Completed|Postponed|Cancel|Resum|Reopen|Update on", re.I)


def baixar():
    todos = []
    for p in range(1, 60):
        req = urllib.request.Request(URL_CAT.format(p), headers={"User-Agent": "Mozilla/5.0"})
        d = json.loads(urllib.request.urlopen(req, timeout=30).read())["data"]["catalogs"]
        if not d or not d[0]["articles"]:
            break
        todos += d[0]["articles"]
        time.sleep(0.4)
    with open(ARQ_CAT, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False)
    print(f"catalogo 157: {len(todos)} avisos")


def avisos():
    with open(ARQ_CAT, encoding="utf-8") as f:
        arts = json.load(f)
    ok = []
    for a in arts:
        t = a["title"]
        if not (t.startswith("Binance Will Support") or t.startswith("Network Upgrade for")):
            continue
        if not re.search(r"Network Upgrade|Hard Fork", t) or EXCLUI.search(t):
            continue
        tks = re.findall(r"\(([A-Z0-9]{2,12})\)", t)
        if tks:
            ok.append({**a, "tickers": tks})
    return sorted(ok, key=lambda a: a["releaseDate"])


def corpos(arts):
    cache = {}
    if os.path.exists(ARQ_CORPOS):
        with open(ARQ_CORPOS, encoding="utf-8") as f:
            cache = json.load(f)
    for a in arts:
        if a["code"] in cache:
            continue
        for tentativa in range(8):
            try:
                req = urllib.request.Request(URL_CORPO + a["code"], headers={"User-Agent": "Mozilla/5.0"})
                raw = urllib.request.urlopen(req, timeout=30).read()
                break
            except urllib.error.HTTPError as e:
                if e.code != 429 or tentativa == 7:
                    raise
                time.sleep(30 * (tentativa + 1))
        cache[a["code"]] = html.unescape(_texto((json.loads(raw)["data"] or {}).get("body") or ""))
        with open(ARQ_CORPOS, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False)
        time.sleep(1.5)
    return cache


def _ms(m):
    a, mes, d, h, mi = (int(x) for x in m.groups())
    return int(datetime(a, mes, d, h % 24, mi, tzinfo=timezone.utc).timestamp() * 1000)


def eventos():
    arts = avisos()
    c, out, motivos, vistos = corpos(arts), [], defaultdict(int), set()
    for a in arts:
        m = re.search(r"approximately at\s+" + DATA, c[a["code"]])
        if not m:
            motivos["sem hora do upgrade no corpo"] += 1
            continue
        b, up = a["releaseDate"] // MIN * MIN, _ms(m)
        for tk in dict.fromkeys(a["tickers"]):
            sym, _ = D.simbolo_perp(tk, b)
            if not sym:
                motivos["sem perpetuo"] += 1
                continue
            if (sym, b // DIA) in vistos:
                motivos["mesmo ticker no mesmo dia"] += 1
                continue
            if up - (b + ENTRADA_MIN * MIN) < 60 * MIN:
                motivos["menos de 60 min ate o upgrade"] += 1
                continue
            vistos.add((sym, b // DIA))
            out.append({"ts": b, "up": up, "sym": sym, "tk": tk, "titulo": a["title"],
                        "hf": "Hard Fork" in a["title"]})
    return out, motivos


def px(sym, ts):
    d = datetime.fromtimestamp(ts / 1000, timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    return RL.klines_1m_dia(sym, d).get(ts)


def _ret(sym, a, b):
    pa, pb = px(sym, a), px(sym, b)
    return None if not pa or not pb else 100 * (pb / pa - 1)


def montar(e):
    t = dict(e)
    for nome, desloc in (("", 0), ("placebo_", -PLACEBO_DIAS * DIA)):
        b, up = e["ts"] + desloc, e["up"] + desloc
        ent = b + ENTRADA_MIN * MIN
        bruto, btc = _ret(e["sym"], ent, up), _ret("BTCUSDT", ent, up)
        if bruto is None or btc is None:
            if nome == "":
                return None, "sem candle de 1m"
            continue
        t[nome + "bruto"], t[nome + "excesso"] = bruto, bruto - btc
        if nome == "placebo_":
            continue
        f = 100 * D.funding(e["sym"], ent, up)
        t["liq"], t["liq_018"] = bruto - CUSTO - f, bruto - CUSTO_BAIXO - f
        t["horas"] = (up - ent) / 3_600_000
        t["perdido"] = _ret(e["sym"], b, ent)
        b2, bt2 = _ret(e["sym"], b + 2 * MIN, up), _ret("BTCUSDT", b + 2 * MIN, up)
        if b2 is not None and bt2 is not None:
            t["liq_2min"] = b2 - CUSTO - 100 * D.funding(e["sym"], b + 2 * MIN, up)
            t["excesso_2min"] = b2 - bt2
        x, y = _ret(e["sym"], up, up + DIA), _ret("BTCUSDT", up, up + DIA)
        if x is not None and y is not None:     # braco B: vendido do upgrade a +24h
            t["B_liq"] = -x - CUSTO + 100 * D.funding(e["sym"], up, up + DIA)
            t["B_excesso"] = -(x - y)
    return t, "ok"


def main(argv):
    t0 = time.time()
    if "--baixar" in argv:
        return baixar()
    evs, mot = eventos()
    print("ESTUDO 117 UPGRADE DE REDE / HARD FORK ANUNCIADO PELA BINANCE")
    print(f"Eventos: {len(evs)} | fora: {dict(mot)}")
    por_ano = defaultdict(int)
    for e in evs:
        por_ano[datetime.fromtimestamp(e["ts"] / 1000, timezone.utc).year] += 1
    print("Por ano:", dict(sorted(por_ano.items())))
    print("Tickers:", dict(sorted(((k, v) for k, v in
                                    __import__("collections").Counter(e["tk"] for e in evs).items()),
                                   key=lambda kv: -kv[1])[:15]))
    horas = sorted((e["up"] - e["ts"]) / 3_600_000 - 1 for e in evs)
    if horas:
        print(f"Horas entre a entrada e o upgrade: mediana {horas[len(horas) // 2]:.1f}, "
              f"min {horas[0]:.1f}, max {horas[-1]:.1f}")
    if "--contar" in argv:
        return
    trades, motivos = [], defaultdict(int)
    for e in evs:
        t, m = montar(e)
        motivos[m] += 1
        if t:
            trades.append(t)
    print("Montagem:", dict(motivos))
    print("\nCOMPRADO no perpetuo, entrada +60 min, saida na hora do upgrade (positivo = ganhou)")
    lo = {}
    for chave, rot in (("liq", "LIQUIDO, custo 0.5% + funding (decide)"), ("excesso", "EXCESSO sobre o BTC (decide)"),
                       ("bruto", "bruto"), ("liq_018", "liquido, custo 0.18% + funding"),
                       ("liq_2min", "liquido, entrada +2 min"), ("excesso_2min", "excesso, entrada +2 min"),
                       ("perdido", "movimento entre o aviso e a entrada"),
                       ("placebo_excesso", "PLACEBO -30d: excesso"), ("placebo_bruto", "PLACEBO -30d: bruto"),
                       ("B_liq", "BRACO B vendido upgrade->+24h: liquido"),
                       ("B_excesso", "BRACO B vendido upgrade->+24h: excesso")):
        r = RL.boot([t for t in trades if t.get(chave) is not None], chave)
        print(f"  {rot:<46} {RL.fmt(r)}")
        if r:
            lo[chave] = r[1]
    for rot, filtro in (("so 2024-26", lambda t: t["ts"] >= 1704067200000),
                        ("so Hard Fork", lambda t: t["hf"]), ("so Network Upgrade (sem fork)", lambda t: not t["hf"])):
        sub = [t for t in trades if filtro(t)]
        print(f"  liquido, {rot:<30} {RL.fmt(RL.boot(sub, 'liq'))}")
        print(f"  excesso, {rot:<30} {RL.fmt(RL.boot(sub, 'excesso'))}")
    for ano in sorted({datetime.fromtimestamp(t['ts'] / 1000, timezone.utc).year for t in trades}):
        sub = [t for t in trades if datetime.fromtimestamp(t['ts'] / 1000, timezone.utc).year == ano]
        print(f"  liquido {ano:<38} {RL.fmt(RL.boot(sub, 'liq'))}")
    print(f"  liquido positivo em {sum(t['liq'] > 0 for t in trades)}/{len(trades)}")
    if len(trades) < MIN_EVENTOS:
        dec = f"SEM AMOSTRA PARA DECIDIR ({len(trades)} < {MIN_EVENTOS} eventos)"
    else:
        dec = "PASSA" if lo.get("liq", -1) > 0 and lo.get("excesso", -1) > 0 else "NAO PASSA"
    print(f"\n  DECISAO ESTUDO 117: {dec}")
    print(f"\n[{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    main(sys.argv[1:])
