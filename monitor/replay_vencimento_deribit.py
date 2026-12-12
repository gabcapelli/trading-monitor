"""
Estudo 118 (vencimento mensal das opcoes da Deribit, so calendario). PRE-REGISTRADO
em 12/12/2026, antes de olhar qualquer preco. Tentativa unica.

HIPOTESE
Os vencimentos mensais da Deribit (ultima sexta-feira do mes, 08:00 UTC) concentram
opcoes de BTC e ETH. A tese popular: o preco "grudaria" perto do strike de maior
interesse aberto (max pain) ate o vencimento e, depois, a protecao dos formadores
de mercado se desfaz e o preco anda. O estudo 32 deixou o vencimento de opcoes de
fora por falta de dado; sem interesse aberto por strike so da para testar o
CALENDARIO. Direcao nao e conhecida de antemao, entao o teste e bilateral e paga
o preco disso (ver multiplicidade).

EVENTOS (calculados, sem dado nenhum)
- Ultima sexta-feira de cada mes as 08:00 UTC, de 2020-01 a 2026-11 (83 eventos).
  Dezembro/2026 ainda nao ocorreu.

JANELAS (perpetuo da Binance, candles de 1h, retorno de abertura a abertura)
- PRE : [T - 24h, T]
- POS : [T, T + 24h]
- Controle (placebo): as MESMAS janelas nas outras sextas-feiras as 08:00 UTC
  (nao vencimento), no mesmo ativo; isso tira o efeito do dia da semana (estudo 21).

OPERACAO E CUSTO
- Cada janela e uma operacao de 24h, comprada ou vendida. Custo 0.18% ida e volta
  (BTC/ETH sao os mais liquidos) mais funding real: comprado paga o funding, vendido
  recebe.
- `excesso` = retorno comprado do evento - media do controle (mesma janela, mesmo ativo).
- Direcao d = sinal da media de `excesso` na amostra toda (decidida pelo dado: por
  isso a regra de multiplicidade abaixo). `liq` = d*bruto - 0.18% - d*funding.

CRITERIO (fixado antes de rodar; 2 janelas x 2 ativos; IC bilateral de 98.75%,
que e o IC95 com correcao de Bonferroni para as 2 janelas e as 2 direcoes)
- Bootstrap por evento, 5000 reamostragens, percentis 0.625% e 99.375%.
- Uma janela PASSA se, no BTC: o IC98.75 de `excesso` exclui zero E o IC98.75 de
  `liq` fica inteiro acima de zero; E, no ETH: o sinal de `excesso` e o mesmo e o
  IC95 de `excesso` exclui zero.
- O estudo PASSA se alguma janela passar. Menos de 40 eventos com preco: SEM AMOSTRA.

DESCRITIVOS (nao decidem)
- So vencimentos trimestrais (mar/jun/set/dez); por ano; media bruta de cada
  janela e do controle; retorno absoluto (volatilidade) PRE vs POS vs controle.

Uso (de dentro de monitor/):
    python replay_vencimento_deribit.py --contar
    python replay_vencimento_deribit.py
"""

import random
import sys
import time
from datetime import datetime, timedelta, timezone

import replay_deslistagem as D

H = 3_600_000
DIA = 24 * H
CUSTO = 0.18
N_RES, SEED = 5000, 42
LO_P, HI_P = 0.00625, 0.99375
MIN_EVENTOS = 40
ATIVOS = ("BTCUSDT", "ETHUSDT")


def ultima_sexta(ano, mes):
    d = datetime(ano + (mes == 12), 1 if mes == 12 else mes + 1, 1, 8, tzinfo=timezone.utc) - timedelta(days=1)
    while d.weekday() != 4:
        d -= timedelta(days=1)
    return int(d.replace(hour=8, minute=0).timestamp() * 1000)


def vencimentos():
    return [ultima_sexta(a, m) for a in range(2020, 2027) for m in range(1, 13) if (a, m) <= (2026, 11)]


def sextas(t0, t1):
    d = datetime.fromtimestamp(t0 / 1000, timezone.utc).replace(hour=8, minute=0, second=0, microsecond=0)
    while d.weekday() != 4:
        d += timedelta(days=1)
    out = []
    while d.timestamp() * 1000 <= t1:
        out.append(int(d.timestamp() * 1000))
        d += timedelta(days=7)
    return out


def ret_janela(serie, a, b):
    ka, kb = serie.get(a), serie.get(b)
    return None if not ka or not kb else 100 * (kb[0] / ka[0] - 1)


def boot(vals, lo_p=LO_P, hi_p=HI_P):
    n = len(vals)
    if n < 5:
        return None
    rng = random.Random(SEED)
    ms = sorted(sum(vals[rng.randrange(n)] for _ in range(n)) / n for _ in range(N_RES))
    return sum(vals) / n, ms[int(lo_p * N_RES)], ms[int(hi_p * N_RES) - 1]


def fmt(r):
    return "(insuficiente)" if r is None else f"media {r[0]:+6.2f}% IC [{r[1]:+6.2f}, {r[2]:+6.2f}]"


def main(argv):
    t0 = time.time()
    venc = vencimentos()
    print("ESTUDO 118 VENCIMENTO MENSAL DAS OPCOES DA DERIBIT (CALENDARIO)")
    print(f"Vencimentos: {len(venc)} ({datetime.fromtimestamp(venc[0]/1000, timezone.utc):%Y-%m-%d} a "
          f"{datetime.fromtimestamp(venc[-1]/1000, timezone.utc):%Y-%m-%d})")
    if "--contar" in argv:
        return
    vset = set(venc)
    todas = sextas(venc[0] - DIA, venc[-1] + DIA)
    ctrl_ts = [t for t in todas if t not in vset]
    print(f"Sextas de controle: {len(ctrl_ts)}")
    res = {}
    for sym in ATIVOS:
        serie = D.klines("futures/um", sym, venc[0] - 2 * DIA, venc[-1] + 2 * DIA)
        for jan, (da, db) in (("PRE", (-DIA, 0)), ("POS", (0, DIA))):
            def linhas(lista):
                out = []
                for t in lista:
                    r = ret_janela(serie, t + da, t + db)
                    if r is not None:
                        out.append((t, r, 100 * D.funding(sym, t + da, t + db)))
                return out
            res[(sym, jan)] = (linhas(venc), linhas(ctrl_ts))
    print("\nMEDIAS BRUTAS (comprado, 24h) e VOLATILIDADE |retorno|")
    for (sym, jan), (ev, ct) in res.items():
        mev, mct = sum(r for _, r, _ in ev) / len(ev), sum(r for _, r, _ in ct) / len(ct)
        aev, act = sum(abs(r) for _, r, _ in ev) / len(ev), sum(abs(r) for _, r, _ in ct) / len(ct)
        print(f"  {sym} {jan}: evento {mev:+.2f}% (n={len(ev)}) | controle {mct:+.2f}% (n={len(ct)}) | "
              f"|ret| evento {aev:.2f}% vs controle {act:.2f}%")
    passou = []
    print("\nDECIDE (IC98.75 bilateral)")
    for jan in ("PRE", "POS"):
        ev_b, ct_b = res[("BTCUSDT", jan)]
        ev_e, ct_e = res[("ETHUSDT", jan)]
        if len(ev_b) < MIN_EVENTOS:
            print(f"  {jan}: SEM AMOSTRA ({len(ev_b)} < {MIN_EVENTOS})")
            continue
        mcb = sum(r for _, r, _ in ct_b) / len(ct_b)
        mce = sum(r for _, r, _ in ct_e) / len(ct_e)
        exc_b = [r - mcb for _, r, _ in ev_b]
        exc_e = [r - mce for _, r, _ in ev_e]
        rb, re_ = boot(exc_b), boot(exc_e, 0.025, 0.975)
        d = 1 if sum(exc_b) > 0 else -1
        liq_b = [d * r - CUSTO - d * f for _, r, f in ev_b]
        rl = boot(liq_b)
        ok_b = rb[1] > 0 or rb[2] < 0
        ok_l = rl[1] > 0
        ok_e = (re_[1] > 0 or re_[2] < 0) and (re_[0] > 0) == (d > 0)
        print(f"  {jan} BTC excesso: {fmt(rb)} | direcao {'COMPRADO' if d > 0 else 'VENDIDO'}")
        print(f"  {jan} BTC liquido: {fmt(rl)}")
        print(f"  {jan} ETH excesso (IC95): {fmt(re_)}")
        print(f"  {jan}: excesso BTC exclui zero={ok_b} | liquido BTC>0={ok_l} | ETH confirma={ok_e}")
        if ok_b and ok_l and ok_e:
            passou.append(jan)
    print("\nDESCRITIVOS")
    for sym in ATIVOS:
        for jan in ("PRE", "POS"):
            ev, _ = res[(sym, jan)]
            tri = [r for t, r, _ in ev if datetime.fromtimestamp(t / 1000, timezone.utc).month in (3, 6, 9, 12)]
            print(f"  {sym} {jan} so trimestrais (n={len(tri)}): {fmt(boot(tri, 0.025, 0.975))} (bruto comprado, IC95)")
            for ano in range(2020, 2027):
                sub = [r for t, r, _ in ev if datetime.fromtimestamp(t / 1000, timezone.utc).year == ano]
                if sub:
                    print(f"    {ano}: n={len(sub)} media {sum(sub)/len(sub):+.2f}%")
    dec = "PASSA em " + ", ".join(passou) if passou else "NAO PASSA"
    print(f"\n  DECISAO ESTUDO 118: {dec}")
    print(f"\n[{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    main(sys.argv[1:])
