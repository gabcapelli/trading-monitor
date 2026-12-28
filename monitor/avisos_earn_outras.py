"""Avisos de rendimento (Earn) de UMA moeda na KuCoin, Bybit e OKX, so pelo titulo. Contagem para o estudo 178.
Uso: python avisos_earn_outras.py baixar | contar"""
import json, os, re, sys, time, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import avisos_earn as A
import dados_diarios as DD
import replay_deslistagem as D
from replay_pump_coreano import base

ARQ = os.path.join(D.DIR_ANUNCIOS, "outras", "earn_{}.json")
DIA = D.DIA
FIM = int(datetime(2026, 12, 28, tzinfo=timezone.utc).timestamp() * 1000)


def g(u):
    for i in range(6):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())
        except Exception:
            time.sleep(1 + 2 * i)
    raise RuntimeError(u)


def kucoin():
    def janela(t):
        out, p = [], 1
        while True:
            x = g(f"https://api.kucoin.com/api/v3/announcements?pageSize=100&currentPage={p}&lang=en_US&startTime={t}&endTime={t + 30 * DIA - 1}")["data"]
            out += [[a["cTime"], a["annTitle"]] for a in x["items"]]
            if p >= x["totalPage"]:
                return out
            p += 1
    with ThreadPoolExecutor(4) as ex:
        return [a for xs in ex.map(janela, range(int(datetime(2020, 1, 1, tzinfo=timezone.utc).timestamp() * 1000), FIM, 30 * DIA)) for a in xs]


def bybit():
    out, p = [], 1
    while True:
        x = g(f"https://api.bybit.com/v5/announcements/index?locale=en-US&limit=100&page={p}")["result"]
        out += [[a["dateTimestamp"], a["title"]] for a in x["list"]]
        if len(x["list"]) == 0 or len(out) >= x["total"]:
            return out
        p += 1; time.sleep(.12)


def okx():
    out = []
    for tipo in ("announcements-earn-and-loan", "latest-events", "announcements-others"):
        p = 1
        while True:
            x = g(f"https://www.okx.com/api/v5/support/announcements?annType={tipo}&page={p}")["data"][0]
            out += [[int(a["pTime"]), a["title"]] for a in x["details"]]
            if p >= int(x["totalPage"]):
                break
            p += 1; time.sleep(.6)
    return out


def baixar():
    with ThreadPoolExecutor(3) as ex:
        for nome, xs in zip(("kucoin", "bybit", "okx"), ex.map(lambda f: f(), (kucoin, bybit, okx))):
            json.dump(xs, open(ARQ.format(nome), "w")); print(nome, len(xs), flush=True)


# nao e "trave a propria moeda": sorteio, tarefa, migracao, trave outra moeda e ganhe esta, renovacao
SUJO = re.compile(r"splash|migrat|friend|invite|rlusd|pyusd|xaut|points|airdrop|flash earn|cmeth|suspen|adjust|extend|continues|wave|party: earn|usdta", re.I)
REND = re.compile(A.REND.pattern + r"|\bearn\b|savings|fixed (term|promotion)|flash earn|\bbyfi\b|soft staking", re.I)


def eventos(nome):
    moedas = {base(s): s for s in DD.perpetuos() if base(s) not in A.NAO_ALT | {"KCS", "OKB", "MNT", "AMA", "EU", "ME", "NOT", "ALL"}}
    vistos, out = set(), []
    for t, tit in sorted(json.load(open(ARQ.format(nome)))):
        tk = {w for w in re.findall(r"\b[A-Z0-9]{2,10}\b", tit) if w in moedas}
        if (t, tit) in vistos or not REND.search(tit) or A.FORA.search(tit) or SUJO.search(tit) or len(tk) != 1 or re.search(r"\b(BTC|ETH|BNB|KCS|OKB|MNT|USDT|USDC|USDE|USD1)\b", tit):
            continue
        vistos.add((t, tit)); out.append((t, moedas[next(iter(tk))], tit))
    return out


def contar():
    import replay_juros_okx as J, replay_livro as L
    f = lambda t: datetime.fromtimestamp(t / 1000, timezone.utc).strftime("%Y-%m-%d")
    com, vol = set(L.simbolos()), {}

    def vol30(s, d):
        if s not in vol:
            vol[s] = {t: c[2] for t, c in DD.ler("futures/um", s, "2023-02").items()} | (L.volume(s) if s in com else {})
        v = vol[s]
        return sum(v.get(d - i * DIA, 0) for i in range(1, 31)) / 30 if v.get(d - 35 * DIA, 0) > 0 and v.get(d - DIA, 0) > 0 else None
    binance = {}
    for t, c, _ in A.eventos():
        binance.setdefault(c, []).append(t)
    for nome in ("kucoin", "bybit", "okx"):
        tot = json.load(open(ARQ.format(nome))); ev = eventos(nome); ok, ult, m = [], {}, Counter()
        for t, s, tit in ev:
            v = vol30(s, t // DIA * DIA)
            if v is None: m["sem perp ou perp novo"] += 1
            elif v < 5e6: m["volume < 5 mi"] += 1
            elif any(abs(t - b) < 14 * DIA for b in binance.get(base(s), ())): m["Binance promoveu a ate 14 dias"] += 1
            elif t - ult.get(s, 0) < 7 * DIA: m["repetido < 7 dias"] += 1
            else: ult[s] = t; ok.append((t, s, tit))
        print(f"== {nome}: {len(tot)} avisos de {f(min(tot)[0])} a {f(max(tot)[0])} | rendimento de 1 moeda {len(ev)} | ELEGIVEIS {len(ok)} ({len({t // (7 * DIA) for t, _, _ in ok})} semanas, {len({s for _, s, _ in ok})} moedas) {dict(Counter(f(t)[:4] for t, _, _ in ok))} | fora: {dict(m)}")
        for t, s, tit in ok[::max(1, len(ok) // 28)]:
            print("  ", f(t), s, "|", tit[:120])


if __name__ == "__main__":
    {"baixar": baixar, "contar": contar}[sys.argv[1]]()
