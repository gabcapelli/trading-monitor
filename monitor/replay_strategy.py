"""
Estudo 150 (compras anunciadas pela Strategy). PRE-REGISTRADO em 15/12/2026,
antes de calcular qualquer retorno. Tentativa unica. Instrumento: BTCUSDT perp.

HIPOTESE
--------
A Strategy (MSTR) anuncia na segunda de manha (8-K na SEC, ~12-13h UTC) o
bitcoin comprado na semana anterior. Um anuncio de compra mostra que a
captacao (ATM) esta aberta e que a compra deve continuar na semana seguinte:
fluxo comprador grande e previsivel.

DADOS
-----
monitor/cache_anuncios/strategy_8k.json: os 8-K da Strategy de 2020-08 a
2026-12 lidos mecanicamente (tabela "BTC Acquired/Purchased/Sold" ou frase
"acquired approximately N bitcoins for $X"); 86 compras, 2 vendas, 19 semanas
sem compra. Hora = acceptanceDateTime da SEC. Pode faltar algum 8-K de formato
diferente (a leitura nao olhou retorno nenhum). Candles de 1h e funding real do
BTCUSDT (data.binance.vision).

REGRA (DECIDE)
--------------
- Para cada 8-K de COMPRA: compra o BTCUSDT na abertura do 2o candle de 1h
  apos o aceite da SEC (1h de latencia) e vende 168h depois.
- Custo 0.10% ida e volta; funding real descontado.
- Placebo: todas as segundas-feiras as 14:00 UTC (mesma janela de 168h) de
  2022-04 a 2026-12 SEM 8-K de compra naquela semana.
- Excesso = media dos eventos - media do placebo.
- Bootstrap por evento, 5.000, semente 42, IC 95%.
- PASSA se `liq` E `excesso` tiverem IC 95% > 0 (minimo 60 eventos).

DESCRITIVOS
-----------
Compras >= US$ 500 milhoes x menores; por ano; janela de 24h; as 2 vendas
(so listadas, sem decisao).
"""
import json, os, random, sys
from datetime import datetime, timezone, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_deslistagem as D

CUSTO, N_BOOT, SEED, H = 0.10, 5000, 42, 3600 * 1000
SYM = "BTCUSDT"


def boot(xs):
    r = random.Random(SEED)
    ms = sorted(sum(r.choice(xs) for _ in xs) / len(xs) for _ in range(N_BOOT))
    return sum(xs) / len(xs), ms[int(0.025 * N_BOOT)], ms[int(0.975 * N_BOOT) - 1], len(xs)


def bdiff(a, b):
    r = random.Random(SEED)
    ds = sorted(sum(r.choice(a) for _ in a) / len(a) - sum(r.choice(b) for _ in b) / len(b) for _ in range(N_BOOT))
    return sum(a) / len(a) - sum(b) / len(b), ds[int(0.025 * N_BOOT)], ds[int(0.975 * N_BOOT) - 1]


def lin(rot, xs):
    if len(xs) < 3:
        return f"  {rot:<34} n={len(xs)} " + " ".join(f"{x:+.2f}%" for x in xs)
    m, lo, hi, n = boot(xs)
    return f"  {rot:<34} n={n:>4} media {m:+6.2f}% IC95 [{lo:+6.2f}, {hi:+6.2f}] positivos {sum(x > 0 for x in xs)}/{n}"


def main():
    ev = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_anuncios", "strategy_8k.json")))
    t0 = int(datetime(2022, 3, 1, tzinfo=timezone.utc).timestamp() * 1000)
    t1 = int(datetime(2026, 12, 15, tzinfo=timezone.utc).timestamp() * 1000)
    k = D.klines("futures/um", SYM, t0, t1)

    def trade(ent, horas):
        sai = ent + horas * H
        if ent not in k or sai not in k:
            return None
        return 100 * (k[sai][0] / k[ent][0] - 1) - 100 * D.funding(SYM, ent, sai) - CUSTO

    def ts(s):
        return int(datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp() * 1000)
    compras, vendas, semanas = [], [], set()
    for e in ev:
        ent = (ts(e["aceite_utc"]) // H + 2) * H
        if e["tipo"] == "compra":
            semanas.add(datetime.fromtimestamp(ent / 1000, timezone.utc).strftime("%G-%V"))
        r7, r1 = trade(ent, 168), trade(ent, 24)
        if r7 is None:
            continue
        reg = {**e, "liq": r7, "liq24": r1}
        (compras if e["tipo"] == "compra" else vendas if e["tipo"] == "venda" else []).append(reg)
    plac = []
    d = datetime(2022, 4, 4, 14, tzinfo=timezone.utc)
    while d.timestamp() * 1000 < t1:
        if d.strftime("%G-%V") not in semanas:
            r = trade(int(d.timestamp() * 1000), 168)
            if r is not None:
                plac.append(r)
        d += timedelta(days=7)
    L = [c["liq"] for c in compras]
    print(f"=== ESTUDO 150: comprar BTC 1h depois do 8-K de compra da Strategy, 7 dias ===")
    print(lin("liquido (DECIDE)", L))
    print(lin("placebo segundas sem compra", plac))
    dd, dlo, dhi = bdiff(L, plac)
    print(f"  {'excesso sobre o placebo (DECIDE)':<34} diff  {dd:+6.2f}% IC95 [{dlo:+6.2f}, {dhi:+6.2f}]")
    _, lo, _, n = boot(L)
    print(f"  RESULTADO 150: {'SEM AMOSTRA' if n < 60 else ('PASSA' if lo > 0 and dlo > 0 else 'NAO PASSA')}")
    print(lin("descr. compra >= US$500 mi", [c["liq"] for c in compras if c["usd_m"] >= 500]))
    print(lin("descr. compra < US$500 mi", [c["liq"] for c in compras if c["usd_m"] < 500]))
    for a in sorted({c["data"][:4] for c in compras}):
        print(lin(f"descr. {a}", [c["liq"] for c in compras if c["data"][:4] == a]))
    print(lin("descr. janela 24h", [c["liq24"] for c in compras]))
    print(lin("descr. vendas (vendido? nao: so o BTC comprado)", [v["liq"] for v in vendas]))


if __name__ == "__main__":
    main()
