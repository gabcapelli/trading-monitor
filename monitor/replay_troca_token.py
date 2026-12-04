"""
Estudo 107 -- troca de contrato / rebranding / redenominacao anunciada pela Binance -> vender o perpetuo.
PRE-REGISTRADO em 04/12/2026, antes de medir qualquer retorno desses eventos
(so os titulos dos anuncios foram listados para checar que a amostra existe).

HIPOTESE
--------
Quando a Binance anuncia que vai apoiar a troca de contrato, de mainnet, o rebranding ou a
redenominacao de um token, o varejo vende ou sai por confusao (deposito/saque suspensos,
ticker novo), e o perpetuo cai nos dias seguintes.

EVENTOS (fixo)
--------------
Catalogos 48, 49 e 161 do cache (`cache_anuncios/cat*.json`). Titulo que case com
  "Binance Will Support ..." ou "... Will Be Supported on Binance"
e contenha "Swap", "Rebrand", "Redenomination" ou "Migration".
Fora: "Liquid Swap", "Has Completed", "Updates", "Notice", "Convert".
Token = primeiro ticker entre parenteses no titulo (o antigo); sem parenteses, a primeira
palavra em maiusculas apos "the". Um evento por token por 30 dias (o primeiro anuncio).

TRADE (fixo)
------------
Precisa existir perpetuo USDT-M (TOKENUSDT ou 1000TOKENUSDT) no mes do anuncio.
Entrada: venda na abertura da primeira hora cheia >= anuncio + 60 min.
Saida: 7 dias depois, ou no ultimo candle do contrato se ele acabar antes.
Sem stop. Custo 0.18% + funding real. 2020-01 a 2026-11.
Higiene (redenominacao muda a escala): descarta o trade se algum candle de 1h na janela
tiver abertura/fechamento da hora anterior fora de [0.2, 5]x.

CONTROLE
--------
Placebo: mesmo simbolo, mesma hora do dia, 5 dias aleatorios a ate 60 dias do anuncio
(fora de +-7 dias dele). Excesso = liquido - media do placebo.

CRITERIO (todos juntos)
-----------------------
1. n >= 30. 2. Liquido medio com IC95 > 0 (bootstrap por semana).
3. Excesso com IC95 > 0. 4. Liquido > 0 nas duas metades.
Descritivo: por tipo (swap, rebranding, redenominacao), por ano, mediana, sem os 3 maiores,
pior trade. Nenhum descritivo vira regra.
"""

import json
import os
import random
import re
import statistics
from collections import defaultdict
from datetime import datetime, timezone

import replay_deslistagem as D
import replay_fluxo_spot_perp as F

DIA, H = 86_400_000, 3_600_000
DUR, CUSTO = 7 * DIA, 0.18
N_PL, JAN_PL, SEED = 5, 60, 42
AQUI = os.path.dirname(os.path.abspath(__file__))
INI = int(datetime(2020, 1, 1, tzinfo=timezone.utc).timestamp() * 1000)
FIM = int(datetime(2026, 12, 1, tzinfo=timezone.utc).timestamp() * 1000)

SUP = re.compile(r"^Binance Will Support|Will Be Supported on Binance", re.I)
TIPO = re.compile(r"swap|rebrand|redenomination|migration", re.I)
FORA = re.compile(r"liquid swap|has completed|updates|notice|convert", re.I)


def tipo(t):
    t = t.lower()
    return "redenominacao" if "redenomination" in t else "rebranding" if "rebrand" in t else "swap"


def eventos():
    arts = []
    for c in ("cat48", "cat49", "cat161"):
        arts += json.load(open(os.path.join(AQUI, "cache_anuncios", c + ".json"), encoding="utf-8"))
    out, ult = [], {}
    for a in sorted(arts, key=lambda a: a["releaseDate"]):
        t = a["title"].strip()
        if not (SUP.search(t) and TIPO.search(t)) or FORA.search(t):
            continue
        m = re.search(r"\(([A-Z0-9]{2,12})\)", t) or re.search(r"\bthe ([A-Z0-9]{2,12})\b", t)
        if not m:
            continue
        tk, ts = m.group(1), a["releaseDate"]
        if not (INI <= ts < FIM) or ts - ult.get(tk, -10**15) < 30 * DIA:
            continue
        ult[tk] = ts
        out.append({"tk": tk, "ts": ts, "tipo": tipo(t), "titulo": t})
    return out


def main():
    rng = random.Random(SEED)
    res, sem = [], defaultdict(int)
    evs = eventos()
    for e in evs:
        sym, meses = D.simbolo_perp(e["tk"], e["ts"])
        if not sym:
            sem["sem perpetuo"] += 1
            continue
        h1 = D.klines("futures/um", sym, e["ts"] - 70 * DIA, e["ts"] + 70 * DIA)
        fim_c = max(h1) if h1 else 0

        def ret(ent):
            if ent not in h1:
                return None
            sai = min(ent + DUR, fim_c)
            if sai <= ent:
                return None
            ks = [h1[x] for x in sorted(h1) if ent <= x <= sai]
            if any(not (0.2 <= b[0] / a[3] <= 5) for a, b in zip(ks, ks[1:]) if a[3]):
                return "escala"
            br = -100 * (h1[sai][3] / h1[ent][0] - 1)
            return br - CUSTO + 100 * D.funding(sym, ent, sai), br

        ent = ((e["ts"] + 60 * 60_000 + H - 1) // H) * H
        x = ret(ent)
        if x is None:
            sem["sem candle"] += 1
            continue
        if x == "escala":
            sem["escala"] += 1
            continue
        pl = []
        for _ in range(80):
            if len(pl) >= N_PL:
                break
            k = rng.randint(-JAN_PL, JAN_PL)
            if abs(k) <= 7:
                continue
            y = ret(ent + k * DIA)
            if isinstance(y, tuple):
                pl.append(y[0])
        res.append({**e, "sym": sym, "ent": ent, "liq": x[0], "bruto": x[1],
                    "excesso": x[0] - sum(pl) / len(pl) if pl else None})

    m = lambda v: sum(v) / len(v) if v else float("nan")
    fm = lambda b: "n/a" if not b else f"{b[0]:+.2f}%  IC95 [{b[1]:+.2f}, {b[2]:+.2f}]  n={b[3]}"
    print("=" * 90 + "\nESTUDO 107 -- troca de contrato/rebranding na Binance, vendido 7 dias\n" + "=" * 90)
    print(f"  anuncios {len(evs)} | descartados {dict(sem)}")
    b = F.boot(res, "liq", 0.95)
    ex = F.boot([t for t in res if t["excesso"] is not None], "excesso", 0.95)
    meio = sorted(t["ent"] for t in res)[len(res) // 2]
    h1m = m([t["liq"] for t in res if t["ent"] < meio])
    h2m = m([t["liq"] for t in res if t["ent"] >= meio])
    print(f"  liquido   {fm(b)}")
    print(f"  excesso   {fm(ex)}")
    print(f"  bruto {m([t['bruto'] for t in res]):+.2f}% | mediana {statistics.median([t['liq'] for t in res]):+.2f}%"
          f" | acerto {m([t['liq'] > 0 for t in res])*100:.0f}% | pior {min(t['liq'] for t in res):+.1f}%")
    print(f"  metades: 1a {h1m:+.2f}% | 2a {h2m:+.2f}%")
    print(f"  sem os 3 maiores: {m([t['liq'] for t in sorted(res, key=lambda t: -t['liq'])[3:]]):+.2f}%")
    for tp in ("swap", "rebranding", "redenominacao"):
        print(f"  {tp}: {fm(F.boot([t for t in res if t['tipo'] == tp], 'liq', 0.95))}")
    pa = defaultdict(list)
    for t in res:
        pa[datetime.fromtimestamp(t["ent"] / 1000, timezone.utc).year].append(t["liq"])
    print("  por ano: " + " | ".join(f"{a} {m(v):+.2f} ({len(v)})" for a, v in sorted(pa.items())))
    for t in sorted(res, key=lambda t: t["liq"])[:3]:
        print(f"  pior: {t['sym']} {datetime.fromtimestamp(t['ent']/1000, timezone.utc):%Y-%m-%d} {t['liq']:+.1f}%")
    ok = b and ex and b[3] >= 30 and b[1] > 0 and ex[1] > 0 and h1m > 0 and h2m > 0
    print(f"  DECISAO: {'PASSA' if ok else 'NAO PASSA'}")


if __name__ == "__main__":
    main()
