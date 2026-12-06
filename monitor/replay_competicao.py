"""
Estudo 108 (fim da competicao de trading da Binance). PRE-REGISTRADO em
06/12/2026, antes de olhar qualquer preco. Tentativa unica.

Hipotese: a Binance premia quem mais negocia (na Alpha, quem mais COMPRA) um
token durante um periodo fixo. O volume e a demanda sao artificiais e acabam
numa data conhecida; depois do fim, quem comprou para pontuar vende.

EVENTOS
- Avisos de "Trading Competition"/"Trading Tournament" com UM ticker no titulo,
  nos catalogos 93 (atividades) e 49 (anuncios), sem "Concludes/Winners/
  Extend/Update/Result". Corpo pela API do CMS (cache competicao_corpos.json).
- Fim = maior data B das linhas "... Period: A to/- B" do corpo, exceto
  Registration/Review/Claim/Distribution. Sem data: fora.
- Mesmo ticker com fim a menos de 7 dias de outro evento ja aceito: fora.
- Precisa de perpetuo TICKERUSDT (ou 1000TICKER) com candle no fim e no fim+8d.

OPERACAO (perpetuo, VENDIDO, sem stop)
- Entrada: abertura da hora floor(fim) + 1h. Saida: entrada + 7 dias.
- `liq` (decide) = -retorno - 0.18% + funding recebido (real).
- `excesso` (decide) = -retorno - (vender a cesta de 20 majors no mesmo intervalo).
- Bootstrap por evento, IC95. PASSA se `liq` E `excesso` com IC95 > 0.
  Menos de 30 eventos: SEM AMOSTRA.
- DESCRITIVOS: so Alpha; so 2026; saida 3d e 14d; placebo 30 dias antes;
  "durante" = comprado do anuncio+1h ate o fim.
"""

import json
import os
import re
import sys
from datetime import datetime, timezone

import replay_deslistagem as D
import replay_launchpool as L
from replay_airdrop_listagem import linha

H, DIA = 3_600_000, 86_400_000
CUSTO = 0.18
ARQ = os.path.join(D.DIR_ANUNCIOS, "competicao_corpos.json")
PER = re.compile(r"Period[^:\n]*:\s*(\d{4}-\d{2}-\d{2})\s+(\d{1,2}):(\d{2})[^\n]*?(?:to|-|~)\s*"
                 r"(\d{4}-\d{2}-\d{2})?\s*(\d{1,2}):(\d{2})")


def avisos():
    out = []
    for cat in ("cat93.json", "cat49.json"):
        for a in json.load(open(os.path.join(D.DIR_ANUNCIOS, cat), encoding="utf-8")):
            t = a["title"]
            if not re.search(r"trading (competition|tournament)", t, re.I):
                continue
            if re.search(r"conclud|winner|extend|update|result", t, re.I):
                continue
            tks = set(re.findall(r"\(([A-Z0-9]{2,12})\)", t))
            if len(tks) == 1:
                out.append({"ts": a["releaseDate"], "token": tks.pop(), "code": a["code"],
                            "alpha": "Alpha" in t, "titulo": t})
    return sorted({e["code"]: e for e in out}.values(), key=lambda e: e["ts"])


def corpos(evs):
    c = json.load(open(ARQ)) if os.path.exists(ARQ) else {}
    import time
    for i, e in enumerate(evs):
        if e["code"] in c:
            continue
        for espera in (0, 30, 90, 240):
            time.sleep(espera or 1.5)
            try:
                d = json.loads(D._get(L.URL + e["code"]))["data"]
                break
            except Exception:
                d = None
        if d:
            c[e["code"]] = L._texto(d["body"])
        if i % 10 == 0:
            json.dump(c, open(ARQ, "w"))
    json.dump(c, open(ARQ, "w"))
    evs[:] = [e for e in evs if e["code"] in c]
    return c


def fim(texto):
    melhor = None
    for linha_ in texto.split("\n"):
        if re.search(r"registration|review|claim|distribut|deposit|holding", linha_, re.I):
            continue
        for m in PER.finditer(linha_):
            d0, h0, m0, d1, h1, m1 = m.groups()
            d = datetime.strptime(f"{d1 or d0} {h1}:{m1}", "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
            ts = int(d.timestamp() * 1000)
            melhor = max(melhor or 0, ts)
    return melhor


def trade(e, cache):
    sym, _ = D.simbolo_perp(e["token"], e["fim"])
    if not sym:
        return None
    serie = D.klines("futures/um", sym, e["ts"] - 32 * DIA, e["fim"] + 16 * DIA)
    r = {**e, "sym": sym}
    base = (e["fim"] // H + 1) * H
    for nome, ti, dias, lado in (("p", base, 7, -1), ("d3", base, 3, -1), ("d14", base, 14, -1),
                                 ("pl", base - 30 * DIA, 7, -1),
                                 ("dur", (e["ts"] // H + 1) * H, None, 1)):
        tf = base - H if dias is None else ti + dias * DIA
        a, b = D.abertura(serie, ti), D.abertura(serie, tf)
        if not a or not b or tf <= ti:
            r[nome] = r[nome + "_exc"] = None
            continue
        bruto = lado * 100 * (b / a - 1)
        c = D.cesta(ti, tf, cache)
        # funding > 0: vendido recebe, comprado paga. c = retorno de VENDER a cesta.
        r[nome] = bruto - CUSTO - lado * 100 * D.funding(sym, ti, tf)
        r[nome + "_exc"] = None if c is None else bruto + lado * c
    return r


def main():
    evs = avisos()
    cs = corpos(evs)
    aceitos, ultimo = [], {}
    for e in evs:
        e["fim"] = fim(cs[e["code"]])
        if not e["fim"] or e["fim"] <= e["ts"]:
            continue
        if e["token"] in ultimo and abs(e["fim"] - ultimo[e["token"]]) < 7 * DIA:
            continue
        ultimo[e["token"]] = e["fim"]
        aceitos.append(e)
    print(f"Avisos 1 ticker: {len(evs)}; com data de fim: {len(aceitos)}")
    cache, ts = {}, []
    for e in aceitos:
        t = trade(e, cache)
        if t and t["p"] is not None:
            ts.append(t)
    print(f"Com perpetuo e janela completa: {len(ts)}\n")
    l1, lo1 = linha("DECIDE liq (vendido 7d)", [t["p"] for t in ts])
    l2, lo2 = linha("DECIDE excesso vs cesta", [t["p_exc"] for t in ts])
    print(l1); print(l2)
    print("\n  descritivos:")
    for rot, f in (("so Alpha", lambda t: t["alpha"]), ("nao Alpha", lambda t: not t["alpha"]),
                   ("so 2026", lambda t: t["fim"] >= 1767225600000)):
        sub = [t for t in ts if f(t)]
        print(linha(f"liq {rot}", [t["p"] for t in sub])[0])
        print(linha(f"exc {rot}", [t["p_exc"] for t in sub])[0])
    for k, rot in (("d3", "saida 3d"), ("d14", "saida 14d"), ("pl", "placebo -30d"),
                   ("dur", "comprado durante")):
        print(linha(f"liq {rot}", [t[k] for t in ts])[0])
        print(linha(f"exc {rot}", [t[k + '_exc'] for t in ts])[0])
    if len(ts) < 30:
        print("\nDECISAO: SEM AMOSTRA")
    else:
        print(f"\nDECISAO: {'PASSA' if lo1 > 0 and lo2 > 0 else 'NAO PASSA'}")
    json.dump(ts, open(os.path.join(D.DIR_ANUNCIOS, "estudo108_trades.json"), "w"))


if __name__ == "__main__":
    main()
