"""
Registro em papel -- virada do mes no Ibovespa (operacao em WIN).
REGRA CONGELADA em 12/12/2026 (estudo 120 de claude/estudos-avulsos.md). Nenhuma
ordem e enviada.

ORIGEM
------
Estudo 120 (pre-registrado, 323 meses de 2000 a 2026): +0.51% por evento liquido
do CDI, IC95 [+0.13, +0.89], e +0.68% [+0.30, +1.06] de excesso sobre os outros
dias. PASSA, com fragilidade: em 2015-26 o liquido cai para +0.27% com IC
cruzando zero, em 2020-26 deu +0.05%.

REGRA
-----
- Compra no fechamento do PENULTIMO pregao do mes.
- Venda no fechamento do 3o pregao do mes seguinte. Sem stop.
- Pregao: calendario da B3 calculado aqui (feriados nacionais, Carnaval,
  Sexta-feira Santa, Corpus Christi, 24/12 e o ultimo dia util do ano).

MEDIDAS (% do nocional)
-----------------------
- `bruto` = fechamento da venda / fechamento da compra - 1 (indice ^BVSP, como
  no estudo; o ajuste do WIN ja embute o CDI, que por isso e descontado).
- `liq` = bruto - CDI do periodo - 0.05%.
- `excesso` = bruto - 0.064% (4 x media diaria dos dias fora da janela no
  estudo, +0.016%).

LEITURA
-------
So reavaliar com 24 EVENTOS NOVOS fechados (2 anos). Criterio: media de `liq` e
de `excesso` com IC95 > 0. Ressalva: o desvio por evento e grande (~3.5%), entao
24 eventos so distinguem efeito muito maior que o do estudo; o registro serve
mais para ver se o efeito sumiu do que para provar que existe.

AVISOS (ntfy): no dia da compra e no dia da venda, a partir das 10h de Brasilia,
uma vez cada; e no fechamento do evento, com o resultado.

Rode sem argumento (o workflow chama assim). Testes: `--calendario` mostra as
proximas datas; `--simular AAAA-MM` reprocessa um mes antigo numa pasta
temporaria (VIRADA_PAPER_DIR), com precos reais.
"""

import json
import os
import sys
import urllib.request
from datetime import date, datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_TESTE = os.environ.get("VIRADA_PAPER_DIR")
LEDGER = os.path.join(_TESTE or os.path.join(RAIZ, "claude"), "virada-mes-paper.md")
ESTADO = os.path.join(_TESTE or os.path.join(RAIZ, "monitor"), "virada_mes_paper_state.json")

BRT = timezone(timedelta(hours=-3))
CUSTO = 0.05
BASE_4D = 0.064
META = 24
HORA_AVISO = 10          # Brasilia
HORA_FECHOU = 19         # fechamento do dia so e lido depois disto
DESISTE_DIAS = 10
YAHOO = ("https://{}.finance.yahoo.com/v8/finance/chart/%5EBVSP?period1={}&period2={}&interval=1d")
CDI = ("https://api.bcb.gov.br/dados/serie/bcdata.sgs.12/dados?formato=json"
       "&dataInicial={}&dataFinal={}")


# ---------------------------------------------------------------------------
# Calendario
# ---------------------------------------------------------------------------

def pascoa(ano):
    a, b, c = ano % 19, ano // 100, ano % 100
    d, e = b // 4, b % 4
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 19 * l) // 433
    n = (h + l - 7 * m + 90) // 25
    p = (h + l - 7 * m + 33 * n + 19) % 32
    return date(ano, n, p)


def feriados(ano):
    f = {date(ano, m, d) for m, d in ((1, 1), (4, 21), (5, 1), (9, 7), (10, 12), (11, 2), (11, 15),
                                      (12, 24), (12, 25), (12, 31))}
    if ano >= 2024:
        f.add(date(ano, 11, 20))
    u = date(ano, 12, 31)             # a B3 fecha no ultimo dia util do ano
    while u.weekday() >= 5:
        u -= timedelta(1)
    f.add(u)
    p = pascoa(ano)
    f |= {p - timedelta(48), p - timedelta(47), p - timedelta(2), p + timedelta(60)}
    return f


def pregoes(ano, mes):
    d, out, f = date(ano, mes, 1), [], feriados(ano)
    while d.month == mes:
        if d.weekday() < 5 and d not in f:
            out.append(d)
        d += timedelta(1)
    return out


def evento(ano, mes):
    """Datas do evento da virada de (ano, mes) para o mes seguinte."""
    atual = pregoes(ano, mes)
    prox = pregoes(ano + (mes == 12), 1 if mes == 12 else mes + 1)
    return {"compra": atual[-2].isoformat(), "ultimo": atual[-1].isoformat(), "venda": prox[2].isoformat()}


def seguinte(chave):
    a, m = int(chave[:4]), int(chave[5:])
    return f"{a + (m == 12)}-{1 if m == 12 else m + 1:02d}"


# ---------------------------------------------------------------------------
# Fontes
# ---------------------------------------------------------------------------

def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=30).read())


def fechamentos(d0, d1):
    """{data ISO: fechamento do ^BVSP} entre d0 e d1, ou None se o Yahoo falhar."""
    p1 = int(datetime(d0.year, d0.month, d0.day, tzinfo=timezone.utc).timestamp())
    p2 = int(datetime(d1.year, d1.month, d1.day, tzinfo=timezone.utc).timestamp()) + 86400
    for host in ("query1", "query2"):
        try:
            r = _get(YAHOO.format(host, p1, p2))["chart"]["result"][0]
            return {datetime.fromtimestamp(t, BRT).date().isoformat(): c
                    for t, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]) if c}
        except Exception as e:
            print(f"[virada_mes_paper] Yahoo {host}: {e}")
    return None


def cdi_periodo(d0, d1):
    """CDI composto (%) dos dias depois de d0 ate d1, ou None se ainda nao saiu."""
    try:
        linhas = _get(CDI.format((d0 + timedelta(1)).strftime("%d/%m/%Y"), d1.strftime("%d/%m/%Y")))
        if not linhas or linhas[-1]["data"] != d1.strftime("%d/%m/%Y"):
            return None
        fator = 1.0
        for x in linhas:
            fator *= 1 + float(x["valor"]) / 100
        return 100 * (fator - 1)
    except Exception as e:
        print(f"[virada_mes_paper] CDI: {e}")
        return None


# ---------------------------------------------------------------------------
# Regra
# ---------------------------------------------------------------------------

def _aberta_hora(d, agora):
    """True depois que o fechamento do dia d pode ser lido."""
    return agora >= datetime(d.year, d.month, d.day, HORA_FECHOU, tzinfo=BRT)


def processa(estado, agora, avisos):
    hoje = agora.date()
    tr = estado.setdefault("trades", {})
    if not estado.get("iniciado"):
        estado["iniciado"] = hoje.isoformat()
        chave = f"{hoje.year}-{hoje.month:02d}"
        if evento(hoje.year, hoje.month)["compra"] < hoje.isoformat():
            chave = seguinte(chave)
        estado["proximo"] = chave
    # agenda: sempre existe o proximo evento "aguardando"
    while not any(t["status"] == "aguardando" for t in tr.values()):
        chave = estado["proximo"]
        tr[chave] = {**evento(int(chave[:4]), int(chave[5:])), "status": "aguardando"}
        estado["proximo"] = seguinte(chave)

    for chave, t in sorted(tr.items()):
        if t["status"] not in ("aguardando", "aberto"):
            continue
        compra, venda = date.fromisoformat(t["compra"]), date.fromisoformat(t["venda"])
        for dia, marca, texto in (
                (compra, "avisou_compra", f"COMPRAR WIN no fechamento de hoje (venda em {venda:%d/%m})"),
                (venda, "avisou_venda", "VENDER WIN no fechamento de hoje")):
            if hoje == dia and agora.hour >= HORA_AVISO and not t.get(marca):
                avisos.append(texto)
                t[marca] = True
        if t["status"] == "aguardando" and _aberta_hora(compra, agora):
            px = fechamentos(compra, compra)
            if px and t["compra"] in px:
                t.update({"status": "aberto", "p_in": round(px[t["compra"]], 2)})
            elif px is not None and (hoje - compra).days > DESISTE_DIAS:
                t.update({"status": "descartado", "motivo": "sem fechamento na data da compra (conferir calendario)"})
        if t["status"] == "aberto" and _aberta_hora(venda, agora):
            px = fechamentos(venda, venda)
            cdi = cdi_periodo(compra, venda)
            if px and t["venda"] in px and cdi is not None:
                p_out = round(px[t["venda"]], 2)
                bruto = 100 * (p_out / t["p_in"] - 1)
                t.update({"status": "fechado", "p_out": p_out, "cdi": cdi, "bruto": bruto,
                          "liq": bruto - cdi - CUSTO, "excesso": bruto - BASE_4D})
                avisos.append(f"Fechou {chave}: bruto {bruto:+.2f}%, liquido do CDI {t['liq']:+.2f}%")
            elif px is not None and t["venda"] not in px and (hoje - venda).days > DESISTE_DIAS:
                t.update({"status": "descartado", "motivo": "sem fechamento na data da venda (conferir calendario)"})


# ---------------------------------------------------------------------------
# Registro
# ---------------------------------------------------------------------------

def _br(iso):
    return f"{iso[8:]}/{iso[5:7]}/{iso[:4]}"


def escreve_ledger(estado, agora):
    tr = sorted(estado.get("trades", {}).items())
    fe = [t for _, t in tr if t["status"] == "fechado"]
    L = ["# Registro em papel — virada do mês no Ibovespa", "",
         "> Gerado por `monitor/virada_mes_paper.py`. **Nenhuma ordem é enviada.**",
         "> Regra congelada em 12/12/2026 (estudo 120): comprar WIN no fechamento do penúltimo pregão do mês",
         "> e vender no fechamento do 3º pregão do mês seguinte. Líquido = retorno do Ibovespa − CDI − 0.05%.",
         f"> **Só reavaliar com {META} eventos fechados.**", "",
         f"_Atualizado em {agora:%d/%m/%Y %H:%M} (Brasília)._", "",
         f"**Eventos fechados:** {len(fe)} de {META}"]
    if fe:
        L.append(f"\n**Média por evento:** líquido {sum(t['liq'] for t in fe) / len(fe):+.2f}% · "
                 f"excesso {sum(t['excesso'] for t in fe) / len(fe):+.2f}% · "
                 f"líquido positivo em {sum(t['liq'] > 0 for t in fe)}/{len(fe)}")
    L += ["\n_Referência do estudo 120: +0.51% líquido e +0.68% de excesso (2000–26); +0.27% líquido em 2015–26._",
          "", "| Virada | Compra | Venda | Situação | Ibov compra | Ibov venda | CDI | Líquido | Excesso |",
          "|---|---|---|---|---|---|---|---|---|"]
    for chave, t in reversed(tr):
        num = lambda k, f: f.format(t[k]) if k in t else "—"
        sit = t["status"] + (f": {t['motivo']}" if "motivo" in t else "")
        L.append(f"| {chave} | {_br(t['compra'])} | {_br(t['venda'])} | {sit} | {num('p_in', '{:,.0f}')} | "
                 f"{num('p_out', '{:,.0f}')} | {num('cdi', '{:.2f}%')} | {num('liq', '{:+.2f}%')} | "
                 f"{num('excesso', '{:+.2f}%')} |")
    L.append("")
    with open(LEDGER, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))


def carrega():
    if os.path.exists(ESTADO):
        with open(ESTADO, encoding="utf-8") as f:
            return json.load(f)
    return {}


def salva(estado):
    with open(ESTADO, "w", encoding="utf-8", newline="\n") as f:
        json.dump(estado, f, indent=1, ensure_ascii=False)


def main(argv):
    agora = datetime.now(BRT)
    if "--calendario" in argv:
        chave = f"{agora.year}-{agora.month:02d}"
        for _ in range(13):
            e = evento(int(chave[:4]), int(chave[5:]))
            print(chave, "compra", _br(e["compra"]), "venda", _br(e["venda"]))
            chave = seguinte(chave)
        return
    avisos = []
    if "--simular" in argv:
        chave = argv[argv.index("--simular") + 1]
        assert _TESTE, "defina VIRADA_PAPER_DIR para simular"
        e = evento(int(chave[:4]), int(chave[5:]))
        estado = {"iniciado": e["compra"], "proximo": seguinte(chave), "trades": {chave: {**e, "status": "aguardando"}}}
        for k in ("compra", "venda"):
            processa(estado, datetime.fromisoformat(e[k] + "T11:00").replace(tzinfo=BRT), avisos)
            processa(estado, datetime.fromisoformat(e[k] + "T20:00").replace(tzinfo=BRT), avisos)
    else:
        estado = carrega()
        processa(estado, agora, avisos)
        if avisos:
            import fetch_and_check as M
            M.send_ntfy("Virada do mes (papel)", "\n".join(avisos))
    salva(estado)
    escreve_ledger(estado, agora)
    for a in avisos:
        print("[virada_mes_paper] aviso:", a)
    print(f"[virada_mes_paper] eventos: {len(estado['trades'])}")


if __name__ == "__main__":
    main(sys.argv[1:])
