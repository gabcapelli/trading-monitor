"""Candles diarios do data.binance.vision, consolidados por par (todos os perpetuos, inclusive os
que morreram antes de 2023). Usado pelos estudos 174 e 175. {dia_ms: [abertura, fechamento, volume US$, compra a mercado US$]}"""
import json, os, re, threading
from concurrent.futures import ThreadPoolExecutor

import replay_deslistagem as D

DIA = D.DIA
DIR = os.path.join(D.DIR_VISION, "k1d_full")
S3 = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?delimiter=/"
INDICES = {"DEFIUSDT", "BTCDOMUSDT", "FOOTBALLUSDT", "BLUEBIRDUSDT", "ALLUSDT"}


def _lista(prefixo, padrao):
    out, marker = [], ""
    while True:
        x = D._get(f"{S3}&prefix={prefixo}" + (f"&marker={marker}" if marker else "")).decode()
        out += re.findall(padrao, x)
        m = re.search(r"<NextMarker>([^<]+)</NextMarker>", x)
        if "<IsTruncated>true" not in x or not m:
            return out
        marker = m.group(1)


def perpetuos():
    fp = os.path.join(DIR, "_perpetuos.json")
    if os.path.exists(fp):
        return json.load(open(fp))
    os.makedirs(DIR, exist_ok=True)
    syms = _lista("data/futures/um/monthly/klines/", r"<Prefix>data/futures/um/monthly/klines/([A-Z0-9]+USDT)/</Prefix>")
    tipos = {s["symbol"]: s.get("underlyingType", "?") for s in json.loads(D._get("https://fapi.binance.com/fapi/v1/exchangeInfo"))["symbols"]}
    out = sorted(s for s in set(syms) if tipos.get(s, "COIN") == "COIN" and s not in INDICES and not re.search(r"USD|DAI|EUR", s[:-4]))
    json.dump(out, open(fp, "w"))
    return out


def _mes(args):
    mercado, sym, mes = args
    raw = D._get(f"{D.VISION}/{mercado}/monthly/klines/{sym}/1d/{sym}-1d-{mes}.zip")
    return {D._ms(r[0]) // DIA * DIA: [float(r[1]), float(r[4]), float(r[7]), float(r[10])] for r in D._csv_zip(raw)} if raw else {}


def _fp(mercado, sym, ate):
    return os.path.join(DIR, f"{mercado.replace('/', '_')}_{sym}_ate{ate}.json")


def ler(mercado, sym, ate):
    fp = _fp(mercado, sym, ate)
    return {int(k): v for k, v in json.load(open(fp)).items()} if os.path.exists(fp) else {}


def baixar(mercado, syms, ate, trab=24):
    """Baixa em paralelo os meses que existem (pela lista do S3), de 2019-09 ate `ate` (AAAA-MM)."""
    os.makedirs(DIR, exist_ok=True)
    falta = [s for s in syms if not os.path.exists(_fp(mercado, s, ate))]

    def meses(s):
        return s, [m for m in sorted(set(_lista(f"data/{mercado}/monthly/klines/{s}/1d/", r"1d-(\d{4}-\d{2})\.zip<"))) if m <= ate]
    with ThreadPoolExecutor(trab) as ex:
        ms = dict(ex.map(meses, falta))
        tarefas = [(mercado, s, m) for s in falta for m in ms[s]]
        print(f"{mercado} ate {ate}: {len(falta)} pares, {len(tarefas)} arquivos", flush=True)
        out = {s: {} for s in falta}
        for (_, s, _m), d in zip(tarefas, ex.map(_mes, tarefas)):
            out[s].update(d)
    for s, d in out.items():
        json.dump(d, open(_fp(mercado, s, ate), "w"))


def ranking(syms, ate, d0, d1, top=20):
    """{dia: top N por volume dos 30 dias anteriores}, mesma conta do 169."""
    vols = {s: {t: c[2] for t, c in ler("futures/um", s, ate).items()} for s in syms}
    out = {}
    for d in range(d0, d1, DIA):
        cand = [(tot, s) for s, v in vols.items() for tot in [sum(v.get(d - i * DIA, 0.0) for i in range(1, 31))] if tot > 0]
        out[d] = {s for _, s in sorted(cand, reverse=True)[:top]}
    return out


def precarregar_1h(pares, t0, t1, trab=16):
    """{par: {hora_ms: abertura}} do perpetuo; baixa o que faltar no cache mensal."""
    def c(s):
        return s, {t: v[0] for t, v in D.klines("futures/um", s, t0, t1).items() if v[4] > 0}
    with ThreadPoolExecutor(trab) as ex:
        return dict(ex.map(c, pares))


def spot_usdt():
    """todos os pares USDT a vista da Binance no arquivo, inclusive deslistados; sem moedas de dolar e sem tokens alavancados"""
    fp = os.path.join(DIR, "_spot_usdt.json")
    if not os.path.exists(fp):
        syms = set(_lista("data/spot/monthly/klines/", r"<Prefix>data/spot/monthly/klines/([A-Z0-9]+USDT)/</Prefix>"))
        alav = {s for s in syms for f in ("UP", "DOWN", "BULL", "BEAR") if s[:-4].endswith(f) and (s[:-4][:-len(f)] + "USDT" in syms or s[:-4] == f)}
        json.dump(sorted(s for s in syms - alav if not re.search(r"USD|DAI|EUR|GBP|AUD|^UST", s[:-4])), open(fp, "w"))
    return json.load(open(fp))
