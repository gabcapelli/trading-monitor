"""
Estudo 104 -- a hora antes da cobranca do funding, SO com taxa >= 0.3%, em dado novo.
PRE-REGISTRADO em 04/12/2026, antes de baixar qualquer preco ou funding de out/2026.

ORIGEM: o estudo 103 (|taxa| >= 0.05%, 2020-01 a 2026-09) deu bruto +0.015%, mas o
recorte |taxa| >= 0.3% deu bruto +0.41% (n=5.513), recorte escolhido DEPOIS de ver o
dado. O registro do 103 diz que ele so pode ser testado em dado futuro. Este estudo
e esse teste: so cobrancas de 2026-10-01 00:00 UTC a 2026-11-30 23:59 UTC, que o 103
nunca viu. Tentativa unica; se falhar, nao ha variante (outro limiar, outra hora ou
outro horizonte so como estudo novo, pre-registrado a parte).

REGRA (identica ao 103, so muda o limiar e a janela)
- Universo: perpetuos USDT-M no top 50 de volume (quote) dos 30 dias anteriores ao
  dia, mesma definicao do 103. Fora: simbolos com USD/DAI/EUR no nome. Nao ha
  consulta ao exchangeInfo (a API da Binance e bloqueada neste ambiente), entao
  perpetuos de acao/commodity nao sao filtrados: suposicao registrada aqui; eles
  raramente chegam a funding de 0.3%, e a contagem por simbolo vai no log.
- Sinal: cobranca em T com |taxa| >= 0.3%. Taxa > 0 -> venda; < 0 -> compra.
- Entrada: abertura do candle T-1h. Saida: abertura de T. Custo 0.18%.
- Placebo (excesso): mesmo simbolo e lado, ate 5 cobrancas a ate 30 dias com
  |taxa| < 0.01% (dados de out e nov/2026; a janela de 30 dias nao sai do periodo
  carregado: set/2026 tambem e carregado para o placebo e para o ranking).
- Bootstrap por semana de entrada, IC95.

CRITERIO (todos juntos)
- n >= 100 eventos; se n < 100 -> SEM AMOSTRA (so descritivo).
- Liquido (bruto - 0.18) com IC95 inteiro > 0.
- Excesso sobre o placebo com IC95 inteiro > 0.
- Liquido > 0 em outubro e em novembro (separados).
Descritivo, nao decide: hora seguinte (T -> T+1h) para o mesmo lado, n por simbolo,
bruto por lado (compra/venda), taxas >= 0.5%.
"""
import json, os, random, re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import replay_continuacao_top20 as T
import replay_deslistagem as D
import replay_fluxo_spot_perp as F

# data.binance.vision e bloqueado no ambiente de nuvem; o bucket S3 serve os mesmos arquivos
D.VISION = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/data"
os.makedirs(D.DIR_VISION, exist_ok=True)
os.makedirs(F.DIR, exist_ok=True)

DIA, H, CUSTO, LIM, LIM_PL = 86_400_000, 3_600_000, 0.18, 0.003, 0.0001
UTC = timezone.utc
INI = int(datetime(2026, 10, 1, tzinfo=UTC).timestamp() * 1000)
FIM = int(datetime(2026, 12, 1, tzinfo=UTC).timestamp() * 1000)
MESES = ("2026-09", "2026-10", "2026-11")


def universo():
    import replay_monitoring_tag as MT
    return [s for s in MT.universo() if not re.search(r"USD|DAI|EUR", s[:-4])]


def volume_diario(sym):
    out = {}
    for mes in MESES:
        raw = D._get(f"{D.VISION}/futures/um/monthly/klines/{sym}/1d/{sym}-1d-{mes}.zip")
        if raw:
            for r in D._csv_zip(raw):
                out[D._ms(r[0]) // DIA * DIA] = float(r[7])
    return out


def funding_meses(sym):
    out = []
    for mes in MESES:
        raw = D._get(f"{D.VISION}/futures/um/monthly/fundingRate/{sym}/{sym}-fundingRate-{mes}.zip")
        if raw:
            out += [(D._ms(r[0]) // H * H, float(r[2])) for r in D._csv_zip(raw)]
    return sorted(out)


def main():
    syms = universo()
    with ThreadPoolExecutor(16) as ex:
        vols = dict(zip(syms, ex.map(volume_diario, syms)))
        funds = dict(zip(syms, ex.map(funding_meses, syms)))
    vols = {s: v for s, v in vols.items() if v}
    T.TOP = 50
    T.INICIO = int(datetime(2026, 9, 1, tzinfo=UTC).timestamp() * 1000)
    rk = T.ranking(vols)
    print(f"simbolos {len(syms)}, com volume {len(vols)}, dias no ranking {len(rk)}", flush=True)
    cand = [s for s in vols if any(abs(r) >= LIM and INI <= ts < FIM and s in rk.get(ts // DIA * DIA, ())
                                   for ts, r in funds[s])]
    print(f"simbolos com cobranca >= 0.3% no top 50 em out-nov: {len(cand)}", flush=True)
    rng = random.Random(42)
    res = []

    def h1(s):
        d = {}
        for mes in MESES:
            raw = D._get(f"{D.VISION}/futures/um/monthly/klines/{s}/1h/{s}-1h-{mes}.zip")
            if raw:
                d.update({D._ms(r[0]): [float(r[1])] for r in D._csv_zip(raw)})
        return d

    with ThreadPoolExecutor(16) as ex:
        h1s = dict(zip(cand, ex.map(h1, cand)))
    for s in cand:
        fund, hh = funds[s], h1s[s]
        calmos = [ts for ts, r in fund if abs(r) < LIM_PL]
        for ts, r in fund:
            if abs(r) < LIM or not (INI <= ts < FIM) or s not in rk.get(ts // DIA * DIA, ()):
                continue
            a, b, c = hh.get(ts - H), hh.get(ts), hh.get(ts + H)
            if not a or not b:
                continue
            lado = -1 if r > 0 else 1
            br = lado * 100 * (b[0] / a[0] - 1)
            pl = []
            ct = [t for t in calmos if 0 < abs(t - ts) <= 30 * DIA]
            for t in rng.sample(ct, min(5, len(ct))):
                x, y = hh.get(t - H), hh.get(t)
                if x and y:
                    pl.append(lado * 100 * (y[0] / x[0] - 1))
            res.append({"sym": s, "ent": ts - H, "taxa": abs(r) * 100, "lado": lado, "bruto": br,
                        "liq": br - CUSTO, "excesso": br - sum(pl) / len(pl) if pl else None,
                        "depois": lado * 100 * (c[0] / b[0] - 1) if c else None})
    fm = lambda b: "n/a" if b is None else f"{b[0]:+.3f}%  IC95 [{b[1]:+.3f}, {b[2]:+.3f}]  n={b[3]}"
    m = lambda v: sum(v) / len(v) if v else float("nan")
    cut = int(datetime(2026, 11, 1, tzinfo=UTC).timestamp() * 1000)
    out_, nov = [t for t in res if t["ent"] < cut], [t for t in res if t["ent"] >= cut]
    b, ex_, br = F.boot(res, "liq", .95), F.boot(res, "excesso", .95), F.boot(res, "bruto", .95)
    print("ESTUDO 104 -- hora antes da cobranca, |taxa| >= 0.3%, out-nov/2026")
    print(f"  bruto   {fm(br)}\n  liquido {fm(b)}\n  excesso {fm(ex_)}")
    print(f"  liquido out {m([t['liq'] for t in out_]):+.3f}% (n={len(out_)}) | nov {m([t['liq'] for t in nov]):+.3f}% (n={len(nov)})")
    print(f"  hora seguinte {fm(F.boot(res, 'depois', .95))}")
    for nome, l in (("compra", 1), ("venda", -1)):
        print(f"  bruto {nome}: {fm(F.boot([t for t in res if t['lado'] == l], 'bruto', .95))}")
    print(f"  bruto taxa>=0.5%: {fm(F.boot([t for t in res if t['taxa'] >= 0.5], 'bruto', .95))}")
    print("  por simbolo:", Counter(t["sym"] for t in res).most_common(10))
    ok = b and ex_ and b[3] >= 100 and b[1] > 0 and ex_[1] > 0 and m([t['liq'] for t in out_]) > 0 and m([t['liq'] for t in nov]) > 0
    print("  DECISAO:", "SEM AMOSTRA" if not b or b[3] < 100 else ("PASSA" if ok else "NAO PASSA"))


if __name__ == "__main__":
    main()
