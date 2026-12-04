"""
Estudo 106 -- o fim de semana nos perpetuos de acao/ETF da Binance (US$, tickers americanos).
PRE-REGISTRADO em 04/12/2026, antes de baixar qualquer candle desses simbolos.

HIPOTESE: com a bolsa americana fechada, o perpetuo e o unico preco negociavel e o arbitrador
nao atua; o movimento do fim de semana tem liquidez fina. Quando a bolsa abre, o preco volta ao
valor justo. Dois setups simetricos, direcao decidida pelos dados, por isso Bonferroni para 2:
  F (fade): opera CONTRA o movimento do fim de semana.
  C (continuacao): opera A FAVOR do movimento do fim de semana.
Dado novo: perpetuos de acao/ETF so existem na Binance desde 2026 (nunca usados no projeto).

UNIVERSO (lista fixada pelo nome, sem ver preco; so tickers americanos de acao/ETF com perpetuo
USDT-M no data.binance.vision com candle de 1h): TSLA AMZN COIN CRCL HOOD INTC MSTR PLTR GOOGL META
NVDA AAPL AVGO BABA MSFT MU QQQ SPY TSM AMD ARM DIS HD JPM MRVL ORCL QCOM UBER V WMT.
Descritivo, NAO decide: metais e energia (XAU XAG XPD XPT COPPER CL BZ NATGAS), que tem horario
proprio (fecham sexta 17:00 NY, reabrem domingo 18:00 NY).

MOVIMENTO DO FIM DE SEMANA: W = abertura do candle de 1h que comeca na segunda 09:00 NY (30 min
antes da abertura da bolsa) / abertura do candle que comeca na sexta 16:00 NY (fechamento) - 1.
Horario de Nova York com horario de verao (zoneinfo). Fim de semana com feriado na sexta ou segunda
fica de fora (candles faltando ou volume zero no horario: descartado).
SINAL: |W| >= 1% (limiar redondo, nao otimizado).
TRADE: entra na abertura do candle de segunda 09:00 NY; sai na abertura do candle de segunda 11:00 NY
(2 h). Custo 0.18% ida e volta. Funding ignorado (a janela nao cruza cobranca).
PLACEBO: mesmo simbolo e mesmo lado do trade, mesmo horario do relogio, ate 10 dias aleatorios de
terca a quinta (dias uteis, candles presentes). Excesso = resultado do trade - media do placebo.
ESTATISTICA: bootstrap por FIM DE SEMANA (os simbolos do mesmo fim de semana sao reamostrados
juntos, 5000, semente 42), IC 97.5%.

CRITERIO (por setup, todos juntos): n >= 200 observacoes simbolo-fim de semana e >= 20 fins de
semana; liquido medio com IC97.5 inteiro > 0; excesso sobre o placebo com IC97.5 inteiro > 0;
liquido medio > 0 nas duas metades por data. Falhar = NAO PASSA, sem variante (outro limiar, outra
janela ou outro horario so como estudo novo). Menos de 200 -> SEM AMOSTRA (so descritivo).
"""
import random, re
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import replay_deslistagem as D
import replay_fluxo_spot_perp as F

# data.binance.vision e bloqueado na nuvem; o bucket S3 serve os mesmos arquivos
D.VISION = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/data"
NY = ZoneInfo("America/New_York")
H, DIA = 3_600_000, 86_400_000
CUSTO, LIM, N_BOOT, SEED = 0.18, 1.0, 5000, 42
ACOES = "TSLA AMZN COIN CRCL HOOD INTC MSTR PLTR GOOGL META NVDA AAPL AVGO BABA MSFT MU QQQ SPY TSM AMD ARM DIS HD JPM MRVL ORCL QCOM UBER V WMT".split()
COMMOD = "XAU XAG XPD XPT COPPER CL BZ NATGAS".split()
MESES = [f"2025-12", *[f"2026-{m:02d}" for m in range(1, 12)]]


def ny(dia, h):
    return int(datetime(dia.year, dia.month, dia.day, h, tzinfo=NY).timestamp() * 1000)


def carregar(sym):
    d = {}
    for mes in MESES:
        d.update({ts: v for ts, v in F.klines_mes("futures/um", sym + "USDT", mes).items() if v[0] > 0 and v[4] > 0})
    return d


def boot(obs, chave, conf=0.975):
    por = {}
    for o in obs:
        if o[chave] is not None:
            por.setdefault(o["sem"], []).append(o[chave])
    bl = list(por.values())
    if len(bl) < 2:
        return None
    rng, ms = random.Random(SEED), []
    for _ in range(N_BOOT):
        s = k = 0
        for _ in range(len(bl)):
            b = bl[rng.randrange(len(bl))]
            s += sum(b); k += len(b)
        ms.append(s / k)
    ms.sort()
    a = (1 - conf) / 2
    n = sum(len(b) for b in bl)
    return sum(sum(b) for b in bl) / n, ms[int(a * N_BOOT)], ms[int((1 - a) * N_BOOT) - 1], n, len(bl)


def estudar(lista, rotulo, decide):
    rng, obs = random.Random(SEED), []
    for s in lista:
        d = carregar(s)
        if not d:
            print(f"  sem dados: {s}")
            continue
        dias = sorted({datetime.fromtimestamp(ts / 1000, NY).date() for ts in d})
        for dia in dias:
            if dia.weekday() != 0:
                continue
            seg9, seg11 = ny(dia, 9), ny(dia, 11)
            sex = dia.fromordinal(dia.toordinal() - 3)
            sex16 = ny(sex, 16)
            a, b, c = d.get(sex16), d.get(seg9), d.get(seg11)
            if not a or not b or not c:
                continue
            w = 100 * (b[0] / a[0] - 1)
            if abs(w) < LIM:
                continue
            ret = 100 * (c[0] / b[0] - 1)
            pl_dias = [x for x in dias if 1 <= x.weekday() <= 3]
            amostra = rng.sample(pl_dias, min(10, len(pl_dias)))
            def placebo(lado):
                v = []
                for x in amostra:
                    p, q = d.get(ny(x, 9)), d.get(ny(x, 11))
                    if p and q:
                        v.append(lado * 100 * (q[0] / p[0] - 1))
                return sum(v) / len(v) if v else None
            for nome, lado in (("F", -1 if w > 0 else 1), ("C", 1 if w > 0 else -1)):
                pl = placebo(lado)
                liq = lado * ret - CUSTO
                obs.append({"set": nome, "sym": s, "sem": dia.toordinal(), "dia": dia, "liq": liq,
                            "bruto": lado * ret, "exc": liq - pl if pl is not None else None})
    print(f"\n{rotulo}: {len(obs) // 2} fins de semana-simbolo com |W| >= {LIM}%")
    fm = lambda b: "n/a" if b is None else f"{b[0]:+.3f}%  IC97.5 [{b[1]:+.3f}, {b[2]:+.3f}]  n={b[3]} ({b[4]} fins de semana)"
    for nome in ("F", "C"):
        o = [x for x in obs if x["set"] == nome]
        if not o:
            continue
        meio = sorted(x["dia"] for x in o)[len(o) // 2]
        m = lambda v: sum(v) / len(v) if v else float("nan")
        b, ex = boot(o, "liq"), boot(o, "exc")
        h1, h2 = m([x["liq"] for x in o if x["dia"] < meio]), m([x["liq"] for x in o if x["dia"] >= meio])
        print(f"  {nome}: bruto {fm(boot(o, 'bruto'))}\n     liquido {fm(b)}\n     excesso {fm(ex)}\n     metades {h1:+.3f} / {h2:+.3f}")
        if decide:
            ok = b and ex and b[3] >= 200 and b[4] >= 20 and b[1] > 0 and ex[1] > 0 and h1 > 0 and h2 > 0
            print(f"     DECISAO {nome}:", "SEM AMOSTRA" if not b or b[3] < 200 or b[4] < 20 else ("PASSA" if ok else "NAO PASSA"))


def main():
    print("ESTUDO 106 -- fim de semana em perpetuos de acao/ETF")
    estudar(ACOES, "ACOES/ETF (decide)", True)
    estudar(COMMOD, "METAIS/ENERGIA (descritivo)", False)


if __name__ == "__main__":
    main()
