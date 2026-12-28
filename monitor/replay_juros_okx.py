"""
Estudo 176 (28/12/2026) -- juros de emprestimo da OKX disparam numa moeda: vender o perpetuo.
PRE-REGISTRADO antes de cruzar qualquer juro com preco (so uma amostra de juros foi vista: janelas
com pico >= 50% ao ano sao ~14% em 60 moedas). Tentativa unica.

MECANISMO: o motivo comum para tomar uma alt emprestada e vende-la a descoberto no spot. Juro alto =
muita gente pagando caro para ficar vendida. Em acoes, aluguel caro precede retorno pior (resultado
classico da literatura). O sentido e fixo: VENDER.
CONTRA: funding extremo ja falhou (27, 103, 104, 115) e o perp dessas moedas costuma ter funding
negativo, que o vendido paga. Tambem se toma emprestado por farm/launchpool, sem opiniao de preco.

DADO: OKX v5/finance/savings/lending-rate-history sem moeda (devolve todas daquela hora, inclusive as
que a OKX removeu depois), campo `rate` = juro anual de quem toma emprestado. Lido de 4 em 4 horas
(00, 04, ... 20 UTC) desde 01/03/2022. Precos e funding do perpetuo da Binance.
UNIVERSO: moeda com perp USDT-M na Binance e volume medio do perp nos 30 dias anteriores
>= US$ 10 milhoes/dia. LUNA fica fora (o simbolo mudou de moeda em 2022).
EVENTO: a taxa lida na hora h e >= 50% ao ano, sem nenhuma leitura >= 50% nas 168 h anteriores (com
pelo menos 30 das 42 leituras presentes).
OPERACAO: vende na abertura de h+1 e recompra 72 h depois. Sem stop. Um trade por par por vez.
Custo 0.5% (moedas menores, como no 79 e no 175) e funding real.
EXCESSO: contra vender, nas mesmas horas, a media das outras moedas do universo no dia (nao so os
grandes, para descontar a deriva das alts). PLACEBO: o mesmo trade 720 h antes.
AMOSTRA: entradas de 15/03/2022 com saida antes de 01/12/2026. n < 30 = SEM AMOSTRA.

CRITERIO (bootstrap por semana, 5000, IC95, semente 42): PASSA se
  1) liquido com IC95 inteiro > 0;  2) excesso com IC95 inteiro > 0;
  3) excesso - excesso do placebo com IC95 inteiro > 0;
  4) liquido medio > 0 em 2022-24 e em 2025-26.
DESCRITIVOS (nao decidem): saida em 24 h e 7 dias; pico >= 100%; por ano; funding do trade; bruto;
mediana, pior trade, sem os 3 maiores.

Uso (de dentro de monitor/): python replay_juros_okx.py baixar | relatorio
"""
import json, os, sys, threading, time, urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import dados_diarios as DD
import replay_deslistagem as D
import replay_livro as L
from replay_pump_coreano import base
from replay_spot_perp_2020 import boot, ms

H, DIA = D.H, D.DIA
API = "https://www.okx.com/api/v5/finance/savings/"
INI, T0, T1, T_MEIO = ms(2022, 3), ms(2022, 3, 15), ms(2026, 12), ms(2025, 1)
VOL_MIN, PICO, CUSTO = 10e6, .5, .5
PASSO = 4 * H
DIR_J = os.path.join(D.DIR_VISION, "okx_juros")
_tr, _px = threading.Lock(), [0.0]


def okx(cam):
    for i in range(10):
        with _tr:
            t = max(time.time(), _px[0]); _px[0] = t + .18
        time.sleep(max(0, t - time.time()))
        try:
            x = json.loads(urllib.request.urlopen(urllib.request.Request(API + cam, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read())
            if x["code"] == "0":
                return x["data"]
        except Exception:
            pass
        time.sleep(.5 + i)
    raise RuntimeError(cam)


def moedas():
    """{moeda: perpetuo da Binance}, com os perpetuos ja removidos"""
    return {base(s): s for s in DD.perpetuos() if base(s) != "LUNA"}


def elegiveis():
    """{moeda: {dias com volume medio de 30 dias >= VOL_MIN}}"""
    out, com_vol = {}, set(L.simbolos())
    for c, s in moedas().items():
        v = {t: x[2] for t, x in DD.ler("futures/um", s, "2023-02").items()}
        if s in com_vol:
            v.update(L.volume(s))
        out[c] = set()
        for d in range(INI, T1, DIA):
            xs = [v[d - i * DIA] for i in range(1, 31) if v.get(d - i * DIA, 0) > 0]
            if len(xs) >= 25 and sum(xs) / len(xs) >= VOL_MIN:
                out[c].add(d)
    return out


def baixar():
    """um arquivo por mes: {hora: {moeda: taxa}}"""
    os.makedirs(DIR_J, exist_ok=True); t0 = time.time()
    por_mes = defaultdict(list)
    for h in range(INI, T1, PASSO):
        por_mes[datetime.fromtimestamp(h / 1000, timezone.utc).strftime("%Y-%m")].append(h)

    def ler(h):
        # after = registros anteriores ao informado; so vale se for mesmo a hora h
        return h, {x["ccy"]: float(x["rate"]) for x in okx(f"lending-rate-history?after={h + H}&limit=1") if h <= int(x["ts"]) < h + H}
    with ThreadPoolExecutor(8) as ex:
        for mes, hs in sorted(por_mes.items()):
            fp = os.path.join(DIR_J, f"{mes}.json")
            if os.path.exists(fp):
                continue
            x = dict(ex.map(ler, hs)); json.dump(x, open(fp, "w"))
            print(f"  {mes}: {len(hs)} leituras, {sum(1 for v in x.values() if not v)} vazias, {len({c for v in x.values() for c in v})} moedas | {time.time()-t0:.0f}s", flush=True)
    print("juros prontos", flush=True)


def taxas():
    out = defaultdict(dict)
    for f in sorted(os.listdir(DIR_J)):
        for h, v in json.load(open(os.path.join(DIR_J, f))).items():
            for c, x in v.items():
                out[c][int(h)] = x
    return out


def eventos(el, tx, pico=PICO):
    out = []
    for c, s in moedas().items():
        r, ult = tx.get(c, {}), 0
        for h in sorted(r):
            if r[h] < pico:
                continue
            novo = h - ult > 168 * H; ult = h
            if novo and h // DIA * DIA in el[c] and sum((h - i * PASSO) in r for i in range(1, 43)) >= 30:
                out.append((h, s, r[h]))
    return sorted(out)


def bench(s, a, b, dias_par):
    rs = [x for o in dias_par.get(a // DIA * DIA, ()) if o != s for x in [L.ret(o, a, b)] if x is not None]
    return sum(rs) / len(rs) if len(rs) >= 10 else None


def trades(evs, dias_par, horas=72):
    out, fim = [], defaultdict(int)
    for h, s, taxa in evs:
        ent, sai = h + H, h + H + horas * H
        if ent < T0 or sai >= T1 or ent < fim[s]:
            continue
        r, bm = L.ret(s, ent, sai), bench(s, ent, sai, dias_par)
        if r is None or bm is None:
            continue
        pe, pb = L.ret(s, ent - 720 * H, sai - 720 * H), bench(s, ent - 720 * H, sai - 720 * H, dias_par)
        f = 100 * D.funding(s, ent, sai)
        out.append({"s": s, "ent": ent, "taxa": taxa, "r": r, "f": f, "bruto": -r, "liq": -r - CUSTO + f, "exc": bm - r,
                    "dpl": None if pe is None or pb is None else (bm - r) - (pb - pe)})
        fim[s] = sai
    return out


def relatorio():
    mo, tx, dias_par = moedas(), taxas(), defaultdict(set)
    el = {c: ds for c, ds in elegiveis().items() if c in tx}
    el = {c: el.get(c, set()) for c in mo}
    for c, ds in el.items():
        for d in ds:
            if d in tx[c]:          # negociada na OKX naquele dia
                dias_par[d].add(mo[c])
    ini = INI - 40 * DIA
    L.K.clear(); L.K.update(DD.precarregar_1h(sorted(mo[c] for c in el if el[c]), ini, T1 - 1))
    ev = eventos(el, tx)
    with ThreadPoolExecutor(16) as ex:
        list(ex.map(lambda e: D.funding(e[1], e[0], e[0] + 200 * H), ev))
    ts = trades(ev, dias_par)
    print(f"moedas com juros e perp {sum(1 for c in el if el[c])} | eventos {len(ev)} -> {len(ts)} trades em {len({t['ent']//(7*DIA) for t in ts})} semanas, {len({t['s'] for t in ts})} pares")
    if len(ts) < 30:
        print("DECISAO: SEM AMOSTRA"); return
    a = boot(ts, "liq", "DECIDE liquido"); b = boot(ts, "exc", "DECIDE excesso sobre vender o universo"); c = boot(ts, "dpl", "DECIDE excesso - placebo -720h")
    med = lambda x, k="liq": sum(t[k] for t in x) / len(x) if x else float("nan")
    p1, p2 = [t for t in ts if t["ent"] < T_MEIO], [t for t in ts if t["ent"] >= T_MEIO]
    print(f"  liquido 2022-24 {med(p1):+.3f}% (n={len(p1)}) | 2025-26 {med(p2):+.3f}% (n={len(p2)})")
    crit = [a[1] > 0, b[1] > 0, c[1] > 0, med(p1) > 0 and med(p2) > 0]
    print("criterios:", crit, "\nDECISAO:", "PASSA" if all(crit) else "NAO PASSA")
    print("descritivos (nao decidem):")
    boot(ts, "bruto", "bruto"); boot(ts, "f", "funding do trade (+ = vendido recebe)")
    for rot, hs in (("saida em 24h", 24), ("saida em 7 dias", 168)):
        x = trades(ev, dias_par, hs); boot(x, "liq", rot + " liq"); boot(x, "exc", rot + " excesso")
    x = trades(eventos(el, tx, 1.0), dias_par); boot(x, "liq", "pico >= 100% liq"); boot(x, "exc", "pico >= 100% excesso")
    for ano in range(2022, 2027):
        x = [t for t in ts if ms(ano, 1) <= t["ent"] < ms(ano + 1, 1)]; print(f"    {ano}: n={len(x)} liq {med(x):+.2f}% exc {med(x, 'exc'):+.2f}%")
    xs = sorted(ts, key=lambda t: t["liq"]); boot(xs[:-3], "liq", "sem os 3 maiores liq")
    print(f"  mediana {xs[len(xs)//2]['liq']:+.3f}% | positivos {sum(t['liq']>0 for t in xs)}/{len(xs)}")
    for t in xs[:3] + xs[-3:]:
        print(f"    {t['s']:<14} {datetime.fromtimestamp(t['ent']/1000, timezone.utc):%Y-%m-%d %H:%M} juros {100*t['taxa']:.0f}% ret {t['r']:+.2f}% funding {t['f']:+.2f}% liq {t['liq']:+.2f}%")


if __name__ == "__main__":
    t = time.time(); {"baixar": baixar, "relatorio": relatorio}[sys.argv[1]](); print(f"[{time.time()-t:.0f}s]", file=sys.stderr)
