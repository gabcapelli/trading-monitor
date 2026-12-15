"""
Estudo 141 (ouro tokenizado no fim de semana). PRE-REGISTRADO em 15/12/2026,
antes de calcular qualquer retorno. Tentativa unica. Instrumento alvo: XAUUSDT.

HIPOTESE
--------
A COMEX fecha de sexta (21-22h UTC) a domingo (22-23h UTC). O PAXG/XAUUSDT
continua negociando, sem o mercado de referencia, movido pelo fluxo cripto.
Na reabertura o preco tem de se alinhar ao futuro: o movimento do fim de
semana seria ruido que reverte.

DADOS
-----
PAXGUSDT spot, candles de 1h (data.binance.vision), 2020-01 a 2026-11.

REGRA (DECIDE)
--------------
- W = retorno da abertura do candle de sexta 22:00 UTC ate a abertura do
  candle de domingo 21:00 UTC (antes da reabertura nos dois horarios de verao).
- Se |W| >= 0.30%: entra na abertura de domingo 21:00 UTC CONTRA W
  (vendido se W > 0, comprado se W < 0) e sai na abertura de segunda 08:00 UTC.
- Custo 0.10% ida e volta; funding ignorado (11h de posicao).
- Excesso: liq - lado * media do retorno dom 21h -> seg 08h de TODOS os fins
  de semana (tira a deriva incondicional da janela).
- Bootstrap agrupado por MES, 5.000, semente 42, IC 95%.
- PASSA se `liq` E `excesso` tiverem IC 95% > 0 (minimo 100 trades).

DESCRITIVOS
-----------
Todos os fins de semana sem limiar (bruto); inclinacao da segunda contra W;
metades 2020-2022 x 2023-2026; por faixa de |W|.
"""
import os, random, sys
from collections import defaultdict
from datetime import datetime, timezone, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_deslistagem as D

CUSTO, LIM, N_BOOT, SEED, H = 0.10, 0.30, 5000, 42, 3600


def boot(regs, ch):
    pm = defaultdict(list)
    for r in regs:
        pm[r["mes"]].append(r[ch])
    bl = list(pm.values())
    rng = random.Random(SEED)
    ms = []
    for _ in range(N_BOOT):
        am = [x for b in (rng.choice(bl) for _ in bl) for x in b]
        ms.append(sum(am) / len(am))
    ms.sort()
    xs = [r[ch] for r in regs]
    return sum(xs) / len(xs), ms[int(0.025 * N_BOOT)], ms[int(0.975 * N_BOOT) - 1], len(xs)


def lin(rot, regs, ch):
    if len(regs) < 3:
        return f"  {rot:<36} (insuficiente)"
    m, lo, hi, n = boot(regs, ch)
    pos = sum(r[ch] > 0 for r in regs)
    return f"  {rot:<36} n={n:>4} media {m:+6.3f}% IC95 [{lo:+6.3f}, {hi:+6.3f}] positivos {pos}/{n}"


def main():
    t0 = int(datetime(2020, 1, 1, tzinfo=timezone.utc).timestamp())
    t1 = int(datetime(2026, 12, 1, tzinfo=timezone.utc).timestamp())
    k = {ts // 1000: v for ts, v in D.klines("spot", "PAXGUSDT", t0 * 1000, t1 * 1000).items()}
    todos = []
    d = datetime(2020, 1, 3, 22, tzinfo=timezone.utc)  # sexta
    while d.timestamp() < t1:
        a, b, c = int(d.timestamp()), int((d + timedelta(hours=47)).timestamp()), int((d + timedelta(hours=58)).timestamp())
        if a in k and b in k and c in k:
            w = 100 * (k[b][0] / k[a][0] - 1)
            seg = 100 * (k[c][0] / k[b][0] - 1)
            todos.append({"mes": d.strftime("%Y-%m"), "ano": d.year, "w": w, "seg": seg})
        d += timedelta(days=7)
    deriva = sum(r["seg"] for r in todos) / len(todos)
    tr = []
    for r in todos:
        if abs(r["w"]) >= LIM:
            lado = -1 if r["w"] > 0 else 1
            liq = lado * r["seg"] - CUSTO
            tr.append(dict(r, liq=liq, bruto=lado * r["seg"], exc=liq - lado * deriva))
    print("=== ESTUDO 141: contra o movimento do fim de semana no PAXG (dom 21h -> seg 08h UTC) ===")
    print(f"  fins de semana: {len(todos)}; com |W| >= {LIM}%: {len(tr)}; deriva incondicional {deriva:+.3f}%")
    print(lin("liquido (DECIDE)", tr, "liq"))
    print(lin("excesso (DECIDE)", tr, "exc"))
    _, lo, _, n = boot(tr, "liq")
    _, lo2, _, _ = boot(tr, "exc")
    print(f"  RESULTADO 141: {'SEM AMOSTRA' if n < 100 else ('PASSA' if lo > 0 and lo2 > 0 else 'NAO PASSA')}")
    print(lin("descr. bruto", tr, "bruto"))
    for nome, f in (("2020-2022", lambda r: r["ano"] <= 2022), ("2023-2026", lambda r: r["ano"] >= 2023)):
        print(lin(f"descr. liq {nome}", [r for r in tr if f(r)], "liq"))
    for lo_, hi_ in ((0.3, 0.6), (0.6, 1.0), (1.0, 99)):
        print(lin(f"descr. liq |W| {lo_}-{hi_}%", [r for r in tr if lo_ <= abs(r["w"]) < hi_], "liq"))
    xs, ys = [r["w"] for r in todos], [r["seg"] for r in todos]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    beta = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    print(f"  descr. inclinacao segunda ~ W (todos): {beta:+.3f} (negativo = reverte)")
    print(f"  descr. |W| medio {sum(abs(x) for x in xs)/len(xs):.3f}%")


if __name__ == "__main__":
    main()
