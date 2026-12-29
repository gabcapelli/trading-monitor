"""Candles diarios completos do data.binance.vision, um arquivo por perpetuo (inclusive deslistados).
{dia_ms: [abertura, maxima, minima, fechamento, volume US$, negocios, compra a mercado US$]}. Estudos 183-186.
Uso: python dados_ohlc.py   (retomavel: pula o que ja baixou)"""
import json, os, re, time
from concurrent.futures import ThreadPoolExecutor
import dados_diarios as DD
import replay_deslistagem as D

ATE, DIR = "2026-11", os.path.join(D.DIR_ANUNCIOS, "..", "cache_ohlc")
fp = lambda s: os.path.join(DIR, f"{s}_{ATE}.json")


def ler(s):
    return {int(k): v for k, v in json.load(open(fp(s))).items()} if os.path.exists(fp(s)) else {}


def _mes(a):
    raw = D._get(f"{D.VISION}/futures/um/monthly/klines/{a[0]}/1d/{a[0]}-1d-{a[1]}.zip")
    return {D._ms(r[0]) // D.DIA * D.DIA: [float(r[i]) for i in (1, 2, 3, 4, 7, 8, 10)] for r in D._csv_zip(raw)} if raw else {}


def baixar():
    os.makedirs(DIR, exist_ok=True)
    falta, t0 = [s for s in DD.perpetuos() if not os.path.exists(fp(s))], time.time()
    # os meses que existem ja estao no cache de fechamentos: dispensa listar o S3
    tarefas = [(s, m) for s in falta for m in sorted({time.strftime("%Y-%m", time.gmtime(d / 1000)) for d in DD.ler("futures/um", s, ATE)})]
    print(len(falta), "pares,", len(tarefas), "arquivos", flush=True)
    resta, out = {}, {}
    for s, _ in tarefas:
        resta[s] = resta.get(s, 0) + 1
    with ThreadPoolExecutor(24) as ex:
        for i, ((s, _), d) in enumerate(zip(tarefas, ex.map(_mes, tarefas)), 1):
            out.setdefault(s, {}).update(d); resta[s] -= 1
            if not resta[s]:
                json.dump(out.pop(s), open(fp(s), "w"))
            if i % 2000 == 0:
                print(i, f"{time.time() - t0:.0f}s", flush=True)
    print("ok", f"{time.time() - t0:.0f}s")


if __name__ == "__main__":
    baixar()
