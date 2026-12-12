"""
Registro em papel -- venda de acao em follow-on (oferta subsequente) na B3.
REGRA CONGELADA em 12/12/2026 (estudo 126 de claude/estudos-avulsos.md).
Nenhuma ordem e enviada.

ORIGEM
------
Estudo 126 (pre-registrado, 168 follow-ons na B3 de 2010 a 2026, CVM + COTAHIST
sem vies de sobrevivencia): vender no fechamento de D+1 apos o protocolo da
oferta e recomprar 10 pregoes depois (D+11) rendeu +1.97% liquido (IC95 [+0.29,
+3.59], mediana +1.60%) e +2.34% de excesso sobre o Ibovespa ([+0.70, +3.95]);
placebo -30du em -3.41%/-2.16%. Na RCVM 160 (2023-26, n=41): +3.25% liq e
+4.43% excesso. Ressalvas a validar aqui: taxa e disponibilidade reais de
aluguel (BTC) e proventos ex-data na janela.

REGRA
-----
- Fonte: `oferta_resolucao_160.csv` dentro de `oferta_distribuicao.zip` da CVM
  (a cada execucao, baixado quando a CVM gera um arquivo novo) + mapa CNPJ ->
  ticker via CVM FCA (`fca_cia_aberta`).
- Evento: `Valor_Mobiliario` de acoes/units com `Oferta_inicial != 'S'`.
  Mesmo CNPJ com oferta a menos de 60 dias corridos: descartado.
- Seja D0 o primeiro pregao B3 >= `Data_requerimento`.
  * Venda (entrada): fechamento do pregao seguinte (D+1).
  * Recompra (saida): fechamento de 10 pregoes apos a entrada (D+11).
  * Oferta descoberta depois da data de venda, ou no proprio dia a partir das
    17h (conhecida tarde): descartada.
- Filtro previo (100% passado, nos 20 pregoes anteriores a D0):
  >= 15 pregoes com negocio e volume financeiro medio >= R$ 5M/dia. Entre mais
  de um ticker do mesmo CNPJ, escolhe o de maior volume medio.
- Sem stop, sem alvo, sem discricao.

MEDIDAS (% do nocional, positivo = vendido ganhou)
--------------------------------------------------
- `provento`: soma dos dividendos/JCP com data-ex em (venda, recompra] / p_in
  (quem esta vendido paga os proventos ao doador do aluguel).
- `bruto` = -100 * (p_out_ajustado_split / p_in - 1) - provento.
- `custo_btc`: taxa real do tomador no dia da venda via B3 `BTBLoanBalance`
  (`TkrAvrgRate`, anualizada -> 10 dias uteis). Se o papel nao tiver registro
  no `BTBLoanBalance` (ou API indisponivel), usa 0.20% padrao e sinaliza.
- `liq` = bruto - 0.15% (execucao/emolumentos) - custo_btc.
- `excesso` = bruto - (-100 * (ibov_out / ibov_in - 1)).

LEITURA
-------
So reavaliar com 30 TRADES NOVOS fechados (~2 a 3 anos no ritmo da RCVM 160).
Criterio: media de `liq` e de `excesso` com IC95 > 0 (bootstrap por trade).

AVISOS (ntfy): no dia da venda e no dia da recompra, a partir das 10h BRT, uma
vez cada; e no fechamento do trade, com resultado e taxa real de BTC.

Testes: `--simular TICKER AAAA-MM-DD` reprocessa uma oferta passada numa pasta
temporaria (`FOLLOWON_PAPER_DIR`), com precos e proventos reais do Yahoo.
"""

import csv
import io
import json
import os
import re
import sys
import urllib.request
import zipfile
from datetime import date, datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import virada_mes_paper as VM

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_TESTE = os.environ.get("FOLLOWON_PAPER_DIR")
LEDGER = os.path.join(_TESTE or os.path.join(RAIZ, "claude"), "followon-paper.md")
ESTADO = os.path.join(_TESTE or os.path.join(RAIZ, "monitor"), "followon_paper_state.json")

BRT = timezone(timedelta(hours=-3))
CUSTO_EXEC = 0.15        # emolumentos + spread/slippage ida e volta (%)
BTC_PADRAO = 0.20        # fallback (~5% a.a. em 10du) quando B3 nao devolve taxa
HOLD_PREGOES = 10
DEDUP_DIAS = 60
MIN_PREGOES_20 = 15
MIN_VOL_DIA = 5_000_000.0
META = 30
HORA_AVISO = 10          # Brasilia
HORA_FECHOU = 19         # fechamento do pregao lido depois disto
HORA_TARDE = 17          # descoberta no dia da venda a partir daqui ja perdeu o leilao
DESISTE_DIAS = 10

URL_OFERTAS = "https://dados.cvm.gov.br/dados/OFERTA/DISTRIB/DADOS/oferta_distribuicao.zip"
URL_FCA = "https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/FCA/DADOS/fca_cia_aberta_{}.zip"
URL_YAHOO = "https://{}.finance.yahoo.com/v8/finance/chart/{}?period1={}&period2={}&interval=1d&events=div%2Csplits"
URL_BTB = "https://arquivos.b3.com.br/bdi/table/BTBLoanBalance/{}/{}/{}/500"
VM_ACOES = {"AÇÕES", "ACOES", "CERTIFICADO DE DEPÓSITO DE AÇÕES (UNIT)"}


# ---------------------------------------------------------------------------
# Calendario B3 (reaproveita feriados de virada_mes_paper.py)
# ---------------------------------------------------------------------------

def _eh_pregao(d):
    return d.weekday() < 5 and d not in VM.feriados(d.year)


def proximo_pregao(d, incluir=True):
    cur = d if incluir else d + timedelta(1)
    while not _eh_pregao(cur):
        cur += timedelta(1)
    return cur


def avancar_pregoes(d, n):
    cur = d
    passo = 1 if n >= 0 else -1
    faltam = abs(n)
    while faltam > 0:
        cur += timedelta(passo)
        if _eh_pregao(cur):
            faltam -= 1
    return cur


# ---------------------------------------------------------------------------
# Fontes (CVM, Yahoo Finance, B3 BTBLoanBalance)
# ---------------------------------------------------------------------------

def _bytes(url, dados=None, headers=None, timeout=60):
    h = {"User-Agent": "Mozilla/5.0 trading-monitor"}
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, data=dados, headers=h)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _norm_cnpj(s):
    return re.sub(r"\D", "", s or "")


def baixar_mapa_cnpj(ano):
    """Mapa {cnpj_14dig: [tickers]} dos FCAs do ano atual e anterior."""
    mapa = {}
    ok = False
    for a in (ano - 1, ano):
        try:
            raw = _bytes(URL_FCA.format(a), timeout=60)
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                vm = [n for n in z.namelist() if "valor_mobiliario" in n]
                if not vm:
                    continue
                with z.open(vm[0]) as f:
                    rd = csv.DictReader(io.TextIOWrapper(f, encoding="latin-1"), delimiter=";")
                    for r in rd:
                        cnpj = _norm_cnpj(r.get("CNPJ_Companhia"))
                        cod = (r.get("Codigo_Negociacao") or "").strip().upper()
                        cod = re.sub(r"^([A-Z]{4})0(\d)$", r"\1\2", cod)
                        if cnpj and re.fullmatch(r"[A-Z]{4}\d{1,2}", cod):
                            mapa.setdefault(cnpj, set()).add(cod)
            ok = True
        except Exception as e:
            print(f"[followon_paper] FCA {a}: {e}")
    return {k: sorted(v) for k, v in mapa.items()} if ok else None


def versao_ofertas():
    """Last-Modified do arquivo da CVM, ou None se o servidor nao responder."""
    try:
        req = urllib.request.Request(URL_OFERTAS, method="HEAD", headers={"User-Agent": "Mozilla/5.0 trading-monitor"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.headers.get("Last-Modified")
    except Exception as e:
        print(f"[followon_paper] CVM HEAD: {e}")
        return None


def baixar_ofertas_r160():
    """Ofertas subsequentes de acoes em oferta_resolucao_160.csv, ou None se falhar."""
    try:
        raw = _bytes(URL_OFERTAS, timeout=90)
        out = []
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            with z.open("oferta_resolucao_160.csv") as f:
                rd = csv.DictReader(io.TextIOWrapper(f, encoding="latin-1"), delimiter=";")
                for r in rd:
                    vm = (r.get("Valor_Mobiliario") or "").strip().upper()
                    if vm not in VM_ACOES or (r.get("Oferta_inicial") or "").strip().upper() == "S":
                        continue
                    req_id = (r.get("Numero_Requerimento") or "").strip()
                    t0 = (r.get("Data_requerimento") or "").strip()[:10]
                    cnpj = _norm_cnpj(r.get("CNPJ_Emissor"))
                    if not req_id or not t0 or not cnpj:
                        continue
                    out.append({
                        "req_id": req_id,
                        "t0": t0,
                        "cnpj": cnpj,
                        "emissor": (r.get("Nome_Emissor") or "").strip(),
                        "tipo_oferta": (r.get("Tipo_Oferta") or "").strip().upper(),
                        "valor": float(r.get("Valor_Total_Registrado") or 0),
                    })
        return sorted(out, key=lambda x: (x["t0"], x["req_id"]))
    except Exception as e:
        print(f"[followon_paper] CVM ofertas: {e}")
        return None


def yahoo_serie(sym, d0, d1):
    """Retorna {closes: {iso: c}, vols: {iso: c*v}, divs: {iso: amt}, splits: {iso: num/den}}."""
    p1 = int(datetime(d0.year, d0.month, d0.day, tzinfo=timezone.utc).timestamp())
    p2 = int(datetime(d1.year, d1.month, d1.day, tzinfo=timezone.utc).timestamp()) + 86400
    for host in ("query1", "query2"):
        try:
            r = json.loads(_bytes(URL_YAHOO.format(host, sym, p1, p2), timeout=30))["chart"]["result"][0]
            q = r["indicators"]["quote"][0]
            closes, vols = {}, {}
            for t, c, v in zip(r.get("timestamp") or [], q.get("close") or [], q.get("volume") or []):
                if c and c > 0:
                    dt = datetime.fromtimestamp(t, BRT).date().isoformat()
                    closes[dt] = float(c)
                    vols[dt] = float(c) * float(v or 0)
            ev = r.get("events") or {}
            divs = {}
            for k, v in (ev.get("dividends") or {}).items():
                dt = datetime.fromtimestamp(int(k), BRT).date().isoformat()
                divs[dt] = divs.get(dt, 0.0) + float(v.get("amount") or 0)
            splits = {}
            for k, v in (ev.get("splits") or {}).items():
                dt = datetime.fromtimestamp(int(k), BRT).date().isoformat()
                den = float(v.get("denominator") or 1)
                num = float(v.get("numerator") or 1)
                if den > 0 and num > 0:
                    splits[dt] = splits.get(dt, 1.0) * (num / den)
            return {"closes": closes, "vols": vols, "divs": divs, "splits": splits}
        except Exception as e:
            print(f"[followon_paper] Yahoo {sym} ({host}): {e}")
    return None


def consultar_btc_b3(ticker, dia_iso):
    """Consulta taxa real do tomador e volume de aluguel na B3 (BTBLoanBalance, D-21).
    Retorna dict {taxa_aa, taxa_max_aa, contratos, volume_brl} ou None."""
    encontrados = []
    try:
        for pag in range(1, 20):
            raw = _bytes(URL_BTB.format(dia_iso, dia_iso, pag), dados=b"{}",
                         headers={"Content-Type": "application/json"}, timeout=25)
            tb = json.loads(raw.decode("utf-8")).get("table") or {}
            vals = tb.get("values") or []
            for row in vals:
                if len(row) >= 15 and row[2] == ticker and (row[6] or 0) > 0:
                    encontrados.append({
                        "contratos": int(row[6] or 0),
                        "vol": float(row[14] or 0),
                        "taxa_med": float(row[12]) if row[12] is not None else None,
                        "taxa_max": float(row[13]) if row[13] is not None else None,
                    })
            if pag >= int(tb.get("pageCount") or 0) or not vals:
                break
    except Exception as e:
        print(f"[followon_paper] B3 BTC {ticker} {dia_iso}: {e}")
        return None
    if not encontrados:
        return None
    tot_vol = sum(x["vol"] for x in encontrados)
    tot_ct = sum(x["contratos"] for x in encontrados)
    com_taxa = [x for x in encontrados if x["taxa_med"] is not None]
    if not com_taxa:
        return None
    pesos = sum(x["vol"] for x in com_taxa) or len(com_taxa)
    taxa_aa = (sum(x["taxa_med"] * (x["vol"] if tot_vol > 0 else 1) for x in com_taxa) / pesos)
    taxa_max = max((x["taxa_max"] for x in com_taxa if x["taxa_max"] is not None), default=taxa_aa)
    return {"taxa_aa": round(taxa_aa, 6), "taxa_max_aa": round(taxa_max, 6),
            "contratos": tot_ct, "volume_brl": round(tot_vol)}


# ---------------------------------------------------------------------------
# Regra
# ---------------------------------------------------------------------------

def _aberta_hora(d, agora):
    return agora >= datetime(d.year, d.month, d.day, HORA_FECHOU, tzinfo=BRT)


def escolher_ticker_liquido(cands, d0):
    """Escolhe o ticker do CNPJ com >=15/20 pregoes e volume medio >= R$5M/dia antes de d0."""
    ini = avancar_pregoes(d0, -25)
    fim = avancar_pregoes(d0, -1)
    melhor_tk, melhor_vol = None, 0.0
    for tk in cands:
        s = yahoo_serie(f"{tk}.SA", ini, fim)
        if not s:
            continue
        ult = [v for dt, v in sorted(s["vols"].items()) if dt < d0.isoformat()][-20:]
        com_neg = [v for v in ult if v > 0]
        if len(com_neg) >= MIN_PREGOES_20:
            vm = sum(com_neg) / len(com_neg)
            if vm >= MIN_VOL_DIA and vm > melhor_vol:
                melhor_tk, melhor_vol = tk, vm
    return melhor_tk, round(melhor_vol)


def registra_oferta(estado, ev, hoje, hora=0):
    chave = ev["req_id"]
    if chave in estado["trades"]:
        return
    d_req = date.fromisoformat(ev["t0"])
    d0 = proximo_pregao(d_req, incluir=True)
    venda = avancar_pregoes(d0, 1)
    recompra = avancar_pregoes(venda, HOLD_PREGOES)
    base = {**ev, "d0": d0.isoformat(), "venda": venda.isoformat(), "recompra": recompra.isoformat()}

    for t in estado["trades"].values():
        if t.get("cnpj") == ev["cnpj"] and t["status"] != "descartado":
            if abs((d_req - date.fromisoformat(t["t0"])).days) < DEDUP_DIAS:
                estado["trades"][chave] = {**base, "status": "descartado", "motivo": "cnpj com oferta a < 60 dias"}
                return
    if hoje > venda or (hoje == venda and hora >= HORA_TARDE):
        estado["trades"][chave] = {**base, "status": "descartado", "motivo": "conhecido tarde (apos D+1)"}
        return
    cands = (estado.get("mapa_cnpj") or {}).get(ev["cnpj"]) or []
    if not cands:
        estado["trades"][chave] = {**base, "status": "descartado", "motivo": "cnpj sem ticker no FCA"}
        return
    tk, vol_dia = escolher_ticker_liquido(cands, d0)
    if not tk:
        estado["trades"][chave] = {**base, "status": "descartado", "motivo": "sem liquidez >= R$5M/dia ou < 15/20 pregoes"}
        return
    estado["trades"][chave] = {**base, "ticker": tk, "vol_dia": vol_dia, "status": "aguardando"}


def processa(estado, agora, avisos, ofertas=None, mapa_cnpj=None):
    hoje = agora.date()
    tr = estado.setdefault("trades", {})
    if mapa_cnpj:
        estado["mapa_cnpj"] = mapa_cnpj
        estado["ultimo_fca"] = hoje.isoformat()
    if ofertas is not None:
        if not estado.get("iniciado"):
            estado["iniciado"] = hoje.isoformat()
            estado["vistos"] = sorted({e["req_id"] for e in ofertas})
            estado["ultimo_scan"] = hoje.isoformat()
        else:
            vistos = set(estado.get("vistos") or [])
            for ev in ofertas:
                if ev["req_id"] in vistos:
                    continue
                if ev["t0"] >= estado["iniciado"]:
                    registra_oferta(estado, ev, hoje, agora.hour)
                vistos.add(ev["req_id"])
            estado["vistos"] = sorted(vistos)
            estado["ultimo_scan"] = hoje.isoformat()

    for chave, t in sorted(tr.items()):
        if t["status"] not in ("aguardando", "aberto"):
            continue
        venda = date.fromisoformat(t["venda"])
        recompra = date.fromisoformat(t["recompra"])
        tk = t["ticker"]
        for dia, marca, texto in (
            (venda, "avisou_venda", f"VENDER {tk} no fechamento de hoje (recompra em {recompra:%d/%m})"),
            (recompra, "avisou_recompra", f"RECOMPRAR {tk} no fechamento de hoje"),
        ):
            if hoje == dia and agora.hour >= HORA_AVISO and not t.get(marca):
                avisos.append(texto)
                t[marca] = True

        if t["status"] == "aguardando" and _aberta_hora(venda, agora):
            sa = yahoo_serie(f"{tk}.SA", venda - timedelta(2), venda + timedelta(1))
            si = yahoo_serie("^BVSP", venda - timedelta(2), venda + timedelta(1))
            if sa and si and t["venda"] in sa["closes"] and t["venda"] in si["closes"]:
                btc = consultar_btc_b3(tk, t["venda"])
                t.update({
                    "status": "aberto",
                    "p_in": round(sa["closes"][t["venda"]], 4),
                    "ibov_in": round(si["closes"][t["venda"]], 2),
                    "btc": btc,
                })
            elif sa is not None and (hoje - venda).days > DESISTE_DIAS:
                t.update({"status": "descartado", "motivo": "sem fechamento na data da venda"})

        if t["status"] == "aberto" and t.get("btc") is None and (hoje - venda).days <= 20:
            # B3 pode publicar BTBLoanBalance no dia util seguinte
            btc = consultar_btc_b3(tk, t["venda"])
            if btc:
                t["btc"] = btc

        if t["status"] == "aberto" and _aberta_hora(recompra, agora):
            sa = yahoo_serie(f"{tk}.SA", venda, recompra + timedelta(1))
            si = yahoo_serie("^BVSP", venda, recompra + timedelta(1))
            if sa and si and t["recompra"] in sa["closes"] and t["recompra"] in si["closes"]:
                p_out = sa["closes"][t["recompra"]]
                # ajusta eventual split/grupamento ocorrido estritamente apos a venda
                fator_split = 1.0
                for dt_s, f_s in sa["splits"].items():
                    if t["venda"] < dt_s <= t["recompra"]:
                        fator_split *= f_s
                p_out_adj = p_out * fator_split
                # proventos ex-data na janela: o vendido PAGA ao doador
                divs_val = sum(v for dt_d, v in sa["divs"].items() if t["venda"] < dt_d <= t["recompra"])
                provento_pct = 100.0 * divs_val / t["p_in"] if t["p_in"] else 0.0
                bruto = -100.0 * (p_out_adj / t["p_in"] - 1.0) - provento_pct
                ibov_out = round(si["closes"][t["recompra"]], 2)
                ret_ibov = 100.0 * (ibov_out / t["ibov_in"] - 1.0)
                btc = t.get("btc")
                if btc and btc.get("taxa_aa") is not None:
                    custo_btc = ((1.0 + btc["taxa_aa"]) ** (HOLD_PREGOES / 252.0) - 1.0) * 100.0
                    btc_real = True
                else:
                    custo_btc = BTC_PADRAO
                    btc_real = False
                liq = bruto - CUSTO_EXEC - custo_btc
                excesso = bruto + ret_ibov    # -ret_acao - (-ret_ibov)
                t.update({
                    "status": "fechado",
                    "p_out": round(p_out, 4),
                    "ibov_out": ibov_out,
                    "provento_pct": round(provento_pct, 3),
                    "fator_split": fator_split,
                    "custo_btc": round(custo_btc, 3),
                    "btc_real": btc_real,
                    "bruto": round(bruto, 4),
                    "liq": round(liq, 4),
                    "excesso": round(excesso, 4),
                })
                taxa_txt = f"BTC {100 * btc['taxa_aa']:.2f}% a.a." if btc_real else "BTC padrao (sem dado B3)"
                avisos.append(f"Fechou {tk}: liq {liq:+.2f}%, exc {excesso:+.2f}% ({taxa_txt})")
            elif sa is not None and (hoje - recompra).days > DESISTE_DIAS:
                t.update({"status": "descartado", "motivo": "sem fechamento na data da recompra"})


# ---------------------------------------------------------------------------
# Registro
# ---------------------------------------------------------------------------

def _br(iso):
    return f"{iso[8:]}/{iso[5:7]}/{iso[:4]}"


def escreve_ledger(estado, agora):
    tr = list(estado.get("trades", {}).values())
    fe = [t for t in tr if t["status"] == "fechado"]
    ab = [t for t in tr if t["status"] in ("aberto", "aguardando")]
    desc = [t for t in tr if t["status"] == "descartado"]
    L = ["# Registro em papel — venda em follow-on de ações na B3", "",
         "> Gerado por `monitor/followon_paper.py`. **Nenhuma ordem é enviada.**",
         "> Regra congelada em 12/12/2026 (estudo 126): vender a ação a descoberto no fechamento",
         "> de D+1 após o requerimento de follow-on na CVM (RCVM 160) e recomprar 10 pregões depois",
         "> (D+11). Filtros prévios: ≥ 15/20 pregões e volume médio ≥ R$ 5M/dia. Desconta proventos",
         "> ex-data e taxa real de aluguel (BTC) publicada pela B3 (`BTBLoanBalance`).",
         f"> **Só reavaliar com {META} trades fechados.**", "",
         f"_Atualizado em {agora:%d/%m/%Y %H:%M} (Brasília)._", "",
         f"**Trades fechados:** {len(fe)} de {META} ({100 * len(fe) // META}%)"]
    if fe:
        m_liq = sum(t["liq"] for t in fe) / len(fe)
        m_exc = sum(t["excesso"] for t in fe) / len(fe)
        L.append(f"\n**Média por trade:** líquido {m_liq:+.2f}% · excesso s/ Ibov {m_exc:+.2f}% · "
                 f"líquido positivo em {sum(t['liq'] > 0 for t in fe)}/{len(fe)}")
    L += ["\n_Referência do estudo 126 (2010–26, n=168): +1.97% líquido, +2.34% de excesso; RCVM 160 (n=41): +3.25% / +4.43%._", ""]
    if ab:
        L += ["## Abertos / agendados", "",
              "| Ticker | Status | Requerimento | Venda (D+1) | Preço | Recompra (D+11) | BTC a.a. |",
              "|---|---|---|---|---|---|---|"]
        for t in sorted(ab, key=lambda x: x["venda"]):
            btc = t.get("btc")
            btc_s = f"{100 * btc['taxa_aa']:.2f}%" if btc and btc.get("taxa_aa") is not None else "—"
            px = f"{t['p_in']:g}" if "p_in" in t else "—"
            L.append(f"| {t['ticker']} | {t['status']} | {_br(t['t0'])} | {_br(t['venda'])} | "
                     f"{px} | {_br(t['recompra'])} | {btc_s} |")
        L.append("")
    if fe:
        L += ["## Fechados", "",
              "| Ticker | Venda | Recompra | Bruto | Prov. | BTC (10du) | Líquido | Excesso | Obs. |",
              "|---|---|---|---|---|---|---|---|---|"]
        for t in sorted(fe, key=lambda x: x["venda"], reverse=True):
            obs = []
            if not t.get("btc_real"):
                obs.append("BTC padrão")
            if t.get("provento_pct", 0) > 0:
                obs.append("ex-div")
            if t.get("fator_split", 1.0) != 1.0:
                obs.append("split")
            L.append(f"| {t['ticker']} | {_br(t['venda'])} | {_br(t['recompra'])} | {t['bruto']:+.2f}% | "
                     f"{t.get('provento_pct', 0):.2f}% | {t['custo_btc']:.2f}% | {t['liq']:+.2f}% | "
                     f"{t['excesso']:+.2f}% | {', '.join(obs)} |")
        L.append("")
    if desc:
        L += [f"<details><summary>Descartados ({len(desc)})</summary>", ""]
        for t in sorted(desc, key=lambda x: x["t0"], reverse=True):
            L.append(f"- {t.get('emissor', t.get('cnpj'))[:45]} ({_br(t['t0'])}): {t['motivo']}")
        L += ["", "</details>", ""]
    if not tr:
        L += [f"_Nenhum follow-on novo desde o início do registro ({_br(estado['iniciado']) if estado.get('iniciado') else '—'})._", ""]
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
    avisos = []
    if "--simular" in argv:
        assert _TESTE, "defina FOLLOWON_PAPER_DIR para simular"
        i = argv.index("--simular")
        tk, dt_req = argv[i + 1].upper(), argv[i + 2]
        d_req = date.fromisoformat(dt_req)
        d0 = proximo_pregao(d_req, incluir=True)
        venda = avancar_pregoes(d0, 1)
        recompra = avancar_pregoes(venda, HOLD_PREGOES)
        estado = {
            "iniciado": dt_req, "vistos": ["SIM"], "mapa_cnpj": {"00000000000000": [tk]},
            "trades": {},
        }
        ev = {"req_id": "SIM", "t0": dt_req, "cnpj": "00000000000000", "emissor": tk, "tipo_oferta": "PRIMARIA", "valor": 0}
        registra_oferta(estado, ev, d_req)
        if estado["trades"]["SIM"]["status"] == "aguardando":
            for dt in (venda, recompra):
                processa(estado, datetime(dt.year, dt.month, dt.day, 11, tzinfo=BRT), avisos)
                processa(estado, datetime(dt.year, dt.month, dt.day, 20, tzinfo=BRT), avisos)
    else:
        estado = carrega()
        mapa_cnpj = None
        ult_fca = estado.get("ultimo_fca")
        if not estado.get("mapa_cnpj") or not ult_fca or (agora.date() - date.fromisoformat(ult_fca)).days >= 7:
            mapa_cnpj = baixar_mapa_cnpj(agora.year)
        # A CVM regrava o arquivo de madrugada (visto as 05:25 UTC). Consultar uma vez por
        # dia, logo apos a meia-noite, lia sempre o da vespera e perdia a data da venda.
        ofertas, versao = None, versao_ofertas()
        if versao is None or versao != estado.get("arquivo_cvm"):
            ofertas = baixar_ofertas_r160()
            if ofertas is not None:
                estado["arquivo_cvm"] = versao
        processa(estado, agora, avisos, ofertas=ofertas, mapa_cnpj=mapa_cnpj)
        if avisos:
            import fetch_and_check as M
            M.send_ntfy("Follow-on B3 (papel)", "\n".join(avisos))
    salva(estado)
    escreve_ledger(estado, agora)
    for a in avisos:
        print("[followon_paper] aviso:", a)
    print(f"[followon_paper] trades: {len(estado.get('trades', {}))} (vistos: {len(estado.get('vistos', []))})")


if __name__ == "__main__":
    main(sys.argv[1:])
