"""
Estudo 110 (fim da margem na Binance, comprar). PRE-REGISTRADO em 06/12/2026,
antes de olhar qualquer preco. Tentativa unica.

Hipotese: no aviso "Binance Margin (And Loan) Will Delist ..." a Binance marca
a hora em que fecha a forca as posicoes de margem e os emprestimos do token
(emprestimo novo suspenso 3 dias antes). Quem esta vendido com token emprestado
tem de recomprar ate la: compra forcada com data conhecida.

EVENTOS
- Avisos do catalogo 161 com "Margin" e "Delist" no titulo (cache cat161.json;
  corpo pela API do CMS, cache fim_margem_corpos.json).
- Tokens: tickers do titulo; se o titulo nao tem, linhas "TICKER (Nome)" do corpo.
- Corte = primeira data "YYYY-MM-DD HH:MM (UTC)" depois de "at" no corpo; sem
  ela, a data do titulo as 00:00 UTC (descritivo marca quantos). Corte antes
  de aviso + 1 dia: fora.
- Fora: token com aviso de deslistagem do spot ou do perpetuo (cat161
  inteiro, titulo com o ticker e "Delist", sem "Margin") de 30 dias antes do
  aviso ate 7 dias depois do corte. Isso separa o fluxo da margem do da
  deslistagem (estudos 28/89).
- Precisa de perpetuo TICKERUSDT/1000TICKERUSDT com candle na entrada e no corte.

OPERACAO (perpetuo, COMPRADO, sem stop)
- Entrada: abertura da hora floor(aviso) + 1h. Saida: abertura da hora floor(corte).
- `liq` (decide) = bruto - 0.18% - funding pago pelo comprado (real).
- `excesso` (decide) = bruto - (comprar a cesta de 20 majors no mesmo intervalo).
- Bootstrap POR AVISO (tokens do mesmo aviso juntos), IC95, 5000.
  PASSA se `liq` E `excesso` com IC95 > 0. Menos de 30 avisos: SEM AMOSTRA.
- DESCRITIVOS: so as ultimas 72h (da suspensao do emprestimo ao corte);
  corte -> +3 dias (devolucao, comprado); placebo 30 dias antes;
  so 2025-26; por trade (sem agrupar).
"""

import json
import os
import random
import re
from datetime import datetime, timezone

import replay_deslistagem as D
import replay_launchpool as L
from replay_airdrop_listagem import linha

H, DIA = 3_600_000, 86_400_000
CUSTO = 0.18
ARQ = os.path.join(D.DIR_ANUNCIOS, "fim_margem_corpos.json")
NAO = {"USDT", "USDC", "BTC", "ETH", "BNB", "FDUSD", "UTC", "TUSD", "BUSD"}


def avisos():
    a = json.load(open(os.path.join(D.DIR_ANUNCIOS, "cat161.json"), encoding="utf-8"))
    # correcao de extracao (06/12, antes de rever precos): so avisos da Margem,
    # nao os de futuros "USDT-Margined", que o filtro original pegava por engano
    marg = [x for x in a if re.search(r"Binance Margin", x["title"]) and re.search(r"delist", x["title"], re.I)]
    outros = [x for x in a if re.search(r"delist", x["title"], re.I) and not re.search(r"margin", x["title"], re.I)]
    return sorted(marg, key=lambda x: x["releaseDate"]), outros


def corpos(avs):
    import time
    c = json.load(open(ARQ, encoding="utf-8")) if os.path.exists(ARQ) else {}
    for x in avs:
        if x["code"] in c:
            continue
        for espera in (1.5, 30, 90):
            time.sleep(espera)
            try:
                c[x["code"]] = L._texto(json.loads(D._get(L.URL + x["code"]))["data"]["body"])
                break
            except Exception:
                pass
    json.dump(c, open(ARQ, "w", encoding="utf-8"))
    return c


def tokens(titulo, texto):
    """Tokens que deixam de ser emprestaveis (correcao de extracao, 06/12/2026).
    So conta aviso em que o TOKEN sai da margem ou deixa de ser emprestavel:
    remocao so de par (ex.: X/BUSD, X/BTC) nao forca recompra e fica fora."""
    t = re.sub(r"\s+", " ", titulo)
    if re.search(r"\b[A-Z0-9]{2,12}/[A-Z]{3,5}\b", t):
        return []                                    # so pares
    m = (re.search(r"Delist (?:the )?(.+?) as (?:a )?Borrowable", t)
         or re.search(r"Delist (?:the )?(.+?) (?:on|from|From) (?:Cross|Isolated)", t)
         or re.search(r"Delist (.+?) on \d{4}", t))
    tks = re.findall(r"\b([A-Z0-9]{2,12})\b", m.group(1)) if m else []
    if "More" in t or not tks:                      # titulo incompleto: lista do corpo
        tks += re.findall(r"^\s*([A-Z0-9]{2,12})\s*\(", texto or "", re.M)
    return [x for x in dict.fromkeys(tks) if x not in NAO and not x.endswith("BUSD")]


def corte(titulo, texto):
    m = re.search(r"at\s+(\d{4}-\d{2}-\d{2})\s+(\d{1,2}):(\d{2})\s*\(UTC\)", texto or "")
    if m:
        d = datetime.strptime(f"{m.group(1)} {m.group(2)}:{m.group(3)}", "%Y-%m-%d %H:%M")
        return int(d.replace(tzinfo=timezone.utc).timestamp() * 1000), True
    m = re.search(r"(\d{4}-\d{2}-\d{2})", titulo)
    if m:
        d = datetime.strptime(m.group(1), "%Y-%m-%d").replace(tzinfo=timezone.utc)
        return int(d.timestamp() * 1000), False
    return None, False


def trade(tk, av, ct, cache):
    sym, _ = D.simbolo_perp(tk, ct)
    if not sym:
        return None
    serie = D.klines("futures/um", sym, av - 32 * DIA, ct + 4 * DIA)
    ti = (av // H + 1) * H
    tf = ct // H * H
    r = {"token": tk, "sym": sym, "aviso": av, "corte": ct}
    for nome, a0, b0 in (("p", ti, tf), ("u72", tf - 72 * H, tf), ("pos3", tf, tf + 3 * DIA),
                         ("pl", ti - 30 * DIA, tf - 30 * DIA)):
        a, b = D.abertura(serie, a0), D.abertura(serie, b0)
        if not a or not b or b0 <= a0:
            r[nome] = r[nome + "_exc"] = None
            continue
        bruto = 100 * (b / a - 1)
        c = D.cesta(a0, b0, cache)          # retorno de VENDER a cesta
        r[nome] = bruto - CUSTO - 100 * D.funding(sym, a0, b0)
        r[nome + "_exc"] = None if c is None else bruto + c
    return r


def boot_aviso(ts, k):
    g = {}
    for t in ts:
        if t[k] is not None:
            g.setdefault(t["aviso"], []).append(t[k])
    grupos = list(g.values())
    if len(grupos) < 3:
        return None
    rng = random.Random(42)
    ms = []
    for _ in range(5000):
        amostra = [x for _ in grupos for x in rng.choice(grupos)]
        ms.append(sum(amostra) / len(amostra))
    ms.sort()
    xs = [x for gr in grupos for x in gr]
    return sum(xs) / len(xs), ms[125], ms[4874], len(grupos), len(xs)


def main():
    avs, outros = avisos()
    cs = corpos(avs)
    deslist = [(x["releaseDate"], x["title"]) for x in outros]
    cache, ts, fora, sem_hora = {}, [], 0, 0
    for x in avs:
        txt = cs.get(x["code"])
        ct, exato = corte(x["title"], txt)
        if not ct or ct < x["releaseDate"] + DIA:
            continue
        sem_hora += not exato
        for tk in tokens(x["title"], txt):
            if any(x["releaseDate"] - 30 * DIA <= d <= ct + 7 * DIA and re.search(rf"\b{tk}\b", t)
                   for d, t in deslist):
                fora += 1
                continue
            t = trade(tk, x["releaseDate"], ct, cache)
            if t and t["p"] is not None:
                ts.append(t)
    print(f"Avisos: {len(avs)} (sem hora no corpo: {sem_hora}); tokens fora por deslistagem colada: {fora}")
    print(f"Trades: {len(ts)} em {len({t['aviso'] for t in ts})} avisos\n")
    dec = []
    for k, rot in (("p", "DECIDE liq (comprado aviso->corte)"), ("p_exc", "DECIDE excesso vs cesta")):
        r = boot_aviso(ts, k)
        print(f"  {rot:<36} avisos={r[3]} trades={r[4]} media {r[0]:+.2f}% IC95 [{r[1]:+.2f}, {r[2]:+.2f}]")
        dec.append((r[1], r[3]))
    print("\n  descritivos (por trade):")
    print(linha("liq por trade", [t["p"] for t in ts])[0])
    sub = [t for t in ts if t["aviso"] >= 1735689600000]
    print(linha("liq so 2025-26", [t["p"] for t in sub])[0])
    print(linha("exc so 2025-26", [t["p_exc"] for t in sub])[0])
    for k, rot in (("u72", "ultimas 72h"), ("pos3", "corte -> +3d (comprado)"), ("pl", "placebo -30d")):
        print(linha(f"liq {rot}", [t[k] for t in ts])[0])
        print(linha(f"exc {rot}", [t[k + '_exc'] for t in ts])[0])
    n_av = dec[0][1]
    if n_av < 30:
        print("\nDECISAO: SEM AMOSTRA")
    else:
        print(f"\nDECISAO: {'PASSA' if dec[0][0] > 0 and dec[1][0] > 0 else 'NAO PASSA'}")
    json.dump(ts, open(os.path.join(D.DIR_ANUNCIOS, "estudo110_trades.json"), "w"))


if __name__ == "__main__":
    main()
