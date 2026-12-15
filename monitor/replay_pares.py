"""
Estudo 144 (pares cointegrados nos perpetuos). PRE-REGISTRADO em 15/12/2026,
antes de calcular qualquer retorno. Tentativa unica.

HIPOTESE
--------
Pares de perpetuos que andaram juntos (cointegrados) no passado recente voltam
ao equilibrio depois de um desvio grande do spread. Regra mecanica, neutra em
mercado (Gatev/Engle-Granger), sem evento.

DADOS
-----
20 majors do projeto (MAJORS de replay_deslistagem; 190 pares), perpetuos
USDT-M da Binance, preco de abertura do candle de 00:00 UTC de cada dia
(data.binance.vision), funding real. 2021-01 a 2026-11.

REGRA (DECIDE)
--------------
Ciclos de 30 dias, sem sobreposicao; o 1o periodo de negociacao comeca em
2021-07-01.
- Formacao (180 dias antes do ciclo): para cada par com os 180 precos,
  OLS log(A) = a + b*log(B); ADF nos residuos com 1 defasagem e constante.
  Elegivel se b > 0 e estatistica ADF < -3.5. Escolhe os 5 de menor ADF
  (um ativo pode estar em mais de um par).
- z = (residuo - media da formacao) / desvio da formacao, com a e b fixos.
- Negociacao (30 dias): no fim de cada dia, se nao ha posicao no par e
  |z| >= 2, abre na abertura do candle de 01:00 UTC do dia seguinte
  (1h de latencia): z > 0 -> vende A e compra B; z < 0 -> o contrario.
  Pesos wA = 1/(1+b), wB = b/(1+b) (bruto = 1).
- Saida no primeiro fechamento diario com z cruzando 0, ou |z| >= 4 (stop),
  ou no fim do ciclo, sempre na abertura das 01:00 UTC seguinte.
  Pode reabrir no mesmo ciclo.
- Custo 0.15% sobre o bruto por ida e volta (taxa taker nas duas pernas +
  derrapagem). Funding real de cada perna, ponderado pelo peso.
- Placebo: 5 pares sorteados (semente 42) por ciclo entre os NAO elegiveis
  (com os 180 precos), b do OLS deles, mesmas regras.
- Bootstrap agrupado por CICLO, 5.000, semente 42, IC 95%.
- PASSA se `liq` por trade E `liq - placebo` tiverem IC 95% > 0
  (minimo de 60 trades).

DESCRITIVOS
-----------
Saida por motivo; metades 2021-2023 x 2024-2026; retorno medio por ciclo da
carteira (soma dos trades / 5).
"""
import os, random, sys, math
from collections import defaultdict
from datetime import datetime, timezone, timedelta
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_deslistagem as D

CUSTO, N_BOOT, SEED = 0.15, 5000, 42
FORM, CICLO, NPAR, ZIN, ZSTOP, ADF = 180, 30, 5, 2.0, 4.0, -3.5
DIA = 86400


def adf_t(e):
    de = np.diff(e)
    y = de[1:]
    X = np.column_stack([np.ones(len(y)), e[1:-1], de[:-1]])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ beta
    s2 = res @ res / (len(y) - 3)
    cov = s2 * np.linalg.inv(X.T @ X)
    return beta[1] / math.sqrt(cov[1, 1])


def main():
    t0 = datetime(2021, 1, 1, tzinfo=timezone.utc)
    t1 = datetime(2026, 12, 1, tzinfo=timezone.utc)
    ms0, ms1 = int(t0.timestamp() * 1000), int(t1.timestamp() * 1000)
    px, p01 = {}, {}
    for s in D.MAJORS:
        k = D.klines("futures/um", s, ms0, ms1)
        px[s] = {ts: v[0] for ts, v in k.items() if (ts // 1000) % DIA == 0}
        p01[s] = {ts: v[0] for ts, v in k.items() if (ts // 1000) % DIA == 3600}
    syms = [s for s in D.MAJORS if px[s]]
    print(f"=== ESTUDO 144: pares cointegrados, {len(syms)} perpetuos ===")
    rng = random.Random(SEED)
    trades = {"sel": [], "pla": []}
    c0 = datetime(2021, 7, 1, tzinfo=timezone.utc)
    ciclo = 0
    while c0 + timedelta(days=CICLO) <= t1:
        dias_f = [int((c0 - timedelta(days=FORM - i)).timestamp() * 1000) for i in range(FORM)]
        dias_t = [int((c0 + timedelta(days=i)).timestamp() * 1000) for i in range(CICLO + 1)]
        cand, nao = [], []
        for i, a in enumerate(syms):
            for b in syms[i + 1:]:
                if not all(d in px[a] and d in px[b] for d in dias_f):
                    continue
                la = np.log([px[a][d] for d in dias_f])
                lb = np.log([px[b][d] for d in dias_f])
                X = np.column_stack([np.ones(FORM), lb])
                (al, be), *_ = np.linalg.lstsq(X, la, rcond=None)
                e = la - al - be * lb
                st = adf_t(e)
                par = (a, b, al, be, e.mean(), e.std())
                (cand if (be > 0 and st < ADF) else nao).append((st, par))
        cand.sort(key=lambda x: x[0])
        sel = [p for _, p in cand[:NPAR]]
        pla = [p for _, p in rng.sample(nao, min(NPAR, len(nao)))] if nao else []
        for grupo, pares in (("sel", sel), ("pla", pla)):
            for a, b, al, be, mu, sd in pares:
                if be <= 0:
                    continue
                wa, wb = 1 / (1 + be), be / (1 + be)
                pos = None
                for j, d in enumerate(dias_t[1:], 1):
                    if not (d in px[a] and d in px[b]):
                        continue
                    z = (math.log(px[a][d]) - al - be * math.log(px[b][d]) - mu) / sd
                    fim = j == CICLO
                    ex = d + 3600 * 1000
                    if pos:
                        lado, ent, za = pos
                        motivo = "zero" if z * za <= 0 else ("stop" if abs(z) >= ZSTOP else ("fim" if fim else None))
                        if motivo and ex in p01[a] and ex in p01[b]:
                            ra = p01[a][ex] / p01[a][ent] - 1
                            rb = p01[b][ex] / p01[b][ent] - 1
                            fa, fb = D.funding(a, ent, ex), D.funding(b, ent, ex)
                            # lado=+1: comprado em A, vendido em B
                            bruto = 100 * lado * (wa * ra - wb * rb)
                            fund = -100 * lado * (wa * fa - wb * fb)
                            trades[grupo].append({"ciclo": ciclo, "ano": datetime.fromtimestamp(ent / 1000, timezone.utc).year,
                                                  "liq": bruto + fund - CUSTO, "bruto": bruto, "motivo": motivo})
                            pos = None
                            continue
                    if not pos and not fim and abs(z) >= ZIN and ex in p01[a] and ex in p01[b]:
                        pos = (-1 if z > 0 else 1, ex, z)
        c0 += timedelta(days=CICLO)
        ciclo += 1

    def boot(xs_reg, key="liq"):
        pc = defaultdict(list)
        for r in xs_reg:
            pc[r["ciclo"]].append(r[key])
        bl = list(pc.values())
        r2 = random.Random(SEED)
        ms = []
        for _ in range(N_BOOT):
            am = [x for bb in (r2.choice(bl) for _ in bl) for x in bb]
            ms.append(sum(am) / len(am))
        ms.sort()
        xs = [r[key] for r in xs_reg]
        return sum(xs) / len(xs), ms[int(0.025 * N_BOOT)], ms[int(0.975 * N_BOOT) - 1], len(xs)

    def lin(rot, regs, key="liq"):
        if len(regs) < 3:
            return f"  {rot:<30} (insuficiente)"
        m, lo, hi, n = boot(regs, key)
        return f"  {rot:<30} n={n:>4} media {m:+6.2f}% IC95 [{lo:+6.2f}, {hi:+6.2f}] positivos {sum(r[key] > 0 for r in regs)}/{n}"

    S, P = trades["sel"], trades["pla"]
    print(f"  ciclos: {ciclo}")
    print(lin("liquido por trade (DECIDE)", S))
    print(lin("placebo (pares nao coint.)", P))
    # diferenca por ciclo
    cs = sorted({r["ciclo"] for r in S} | {r["ciclo"] for r in P})
    r2 = random.Random(SEED)
    bs = defaultdict(list); bp = defaultdict(list)
    for r in S: bs[r["ciclo"]].append(r["liq"])
    for r in P: bp[r["ciclo"]].append(r["liq"])
    ds = []
    for _ in range(N_BOOT):
        am = [r2.choice(cs) for _ in cs]
        a_ = [x for c in am for x in bs[c]]; p_ = [x for c in am for x in bp[c]]
        if a_ and p_:
            ds.append(sum(a_) / len(a_) - sum(p_) / len(p_))
    ds.sort()
    obs = sum(r["liq"] for r in S) / len(S) - sum(r["liq"] for r in P) / len(P)
    dlo, dhi = ds[int(0.025 * len(ds))], ds[int(0.975 * len(ds)) - 1]
    print(f"  {'liq - placebo (DECIDE)':<30} diff  {obs:+6.2f}% IC95 [{dlo:+6.2f}, {dhi:+6.2f}]")
    _, lo, _, n = boot(S)
    print(f"  RESULTADO 144: {'SEM AMOSTRA' if n < 60 else ('PASSA' if lo > 0 and dlo > 0 else 'NAO PASSA')}")
    print(lin("descr. bruto", S, "bruto"))
    for mot in ("zero", "stop", "fim"):
        print(lin(f"descr. saida {mot}", [r for r in S if r["motivo"] == mot]))
    print(lin("descr. 2021-2023", [r for r in S if r["ano"] <= 2023]))
    print(lin("descr. 2024-2026", [r for r in S if r["ano"] >= 2024]))
    pc = defaultdict(float)
    for r in S: pc[r["ciclo"]] += r["liq"] / NPAR
    v = [pc.get(c, 0.0) for c in range(ciclo)]
    print(f"  descr. carteira por ciclo de 30d: media {sum(v)/len(v):+.2f}% (n={len(v)} ciclos)")


if __name__ == "__main__":
    main()
