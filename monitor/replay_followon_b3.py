"""
Estudo 126 (Follow-on — oferta subsequente de acoes na B3).
PRE-REGISTRADO em 12/12/2026, antes de calcular qualquer retorno. Tentativa unica.

HIPOTESE
--------
Quando uma companhia ja listada na B3 anuncia/protocola uma oferta subsequente
de acoes (follow-on, primaria, secundaria ou mista), investidores institucionais
frequentemente vendem a acao no mercado a vista para subscrever a oferta com
desconto (arbitragem de bookbuilding), somado ao choque conhecido de oferta nova.
E o analogo em acoes brasileiras do desbloqueio de tokens (estudo 25).

DADOS (OFICIAIS, GRATUITOS, ZERO VIES DE SOBREVIVENCIA)
-------------------------------------------------------
- Ofertas: Portal Dados Abertos CVM (oferta_distribuicao.zip:
  oferta_distribuicao.csv [ICVM 400/476, 2010-2022] e oferta_resolucao_160.csv
  [RCVM 160, 2023-2026]).
- Mapeamento CNPJ -> Ticker: Formulario Cadastral da CVM (fca_cia_aberta_AAAA.zip,
  valor_mobiliario, 2010-2026) — inclui todas as empresas deslistadas/falidas.
- Precos diarios: B3 COTAHIST anual (COTAHIST_AAAAA.ZIP, 2010-2026), lote padrao
  mercado a vista (CODBDI=02, TPMERC=010), com checagem de FATCOT e DISMES para
  proteger contra splits/grupamentos na janela do trade.
- Benchmark: Ibovespa diario (^BVSP, monitor/cache_b3/ibov_diario.json).

EVENTOS (ZERO LOOKAHEAD)
------------------------
- Acoes ON/PN/Units com Oferta_Inicial != 'S' (2010-01-01 a 2026-11-15).
- Data publica t0:
  * ICVM 400: Data_Protocolo (ou Data_Inicio_Oferta se vazio).
  * ICVM 476: Data_Inicio_Oferta.
  * RCVM 160: Data_requerimento.
- Deduplicacao: mesmo CNPJ dentro de 60 dias corridos fica so o 1o registro.
- Selecao do ticker (100% passado): entre os tickers do CNPJ no FCA que
  negociaram nos 20 pregoes anteriores a t0, escolhe o de maior volume medio.
- Filtro de listagem previa e operabilidade (100% passado): >= 15 pregoes com
  negocio nos 20 pregoes anteriores a t0 e volume financeiro medio >= R$ 5M/dia
  (elimina IPOs mal marcados e papeis iliquidos/nao alugaveis).
- Exclusao tecnica de evento corporativo extremo na janela: mudanca de FATCOT
  ou salto diario > +80% / < -45% acompanhado de mudanca de DISMES (grupamento/
  desdobramento nominal no COTAHIST); tambem reporta recorte sem nenhuma mudanca
  de DISMES na janela.

OPERACAO (VENDIDO na acao, sem stop)
------------------------------------
Seja idx0 o primeiro pregao >= t0.
- Entrada: fechamento de idx0 + 1 (1 pregao completo apos t0: zero lookahead
  intradiario, 100% alcancavel).
- Saida: fechamento de idx0 + 11 (10 pregoes de permanencia).
- Custo: 0.35% ida+volta (emolumentos/corretagem + slippage + ~10 du de aluguel
  BTC). Descritivo com 0.60%.
- `liq` (decide) = -retorno_acao - 0.35%.
- `excesso` (decide) = -retorno_acao - (-retorno_ibov no mesmo intervalo).
- Bootstrap por evento (5.000 reamostragens, semente 42).
- PASSA se `liq` E `excesso` tiverem IC95 inteiro > 0.
  Menos de 30 eventos validos: SEM AMOSTRA.

DESCRITIVOS (sem poder de decisao)
----------------------------------
- Saidas em 5 e 20 pregoes; entrada no fechamento de idx0 (reacao imediata
  idx0 -> idx0+1); placebo 30 pregoes antes (idx0-30 -> idx0-20); 1a metade
  (2010-2018) vs. 2a metade (2019-2026) vs. RCVM 160 (2023-2026); Primaria vs.
  Secundaria vs. Mista; custo 0.60%; so eventos sem mudanca de DISMES.
"""

import csv
import io
import json
import os
import random
import re
import sys
import urllib.request
import zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_vencimento_win as W

AQUI = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(AQUI, "cache_b3")
DIR_COT = os.path.join(CACHE, "cotahist")
DIR_FCA = os.path.join(CACHE, "fca")
ANO_INI, ANO_FIM = 2010, 2026
MIN_PREGOES_20 = 15
MIN_VOL_DIA = 5_000_000.0
DEDUP_DIAS = 60
CUSTO = 0.35
CUSTO_ALTO = 0.60
SEED, N_BOOT = 42, 5000


def _baixar(url, destino):
    if os.path.exists(destino):
        return True
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r, open(destino, "wb") as f:
            while bloco := r.read(1 << 20):
                f.write(bloco)
        return True
    except Exception as e:
        print(f"  [aviso] falhou {url}: {e}")
        if os.path.exists(destino):
            os.remove(destino)
        return False


def _norm_cnpj(s):
    return re.sub(r"\D", "", s or "")


def carregar_mapa_cnpj_tickers():
    """Baixa CVM FCA (valor mobiliario) 2010-2026 e monta {cnpj_14dig: set(tickers)}."""
    fp = os.path.join(CACHE, "mapa_cnpj_tickers.json")
    if os.path.exists(fp):
        return {k: set(v) for k, v in json.load(open(fp, encoding="utf-8")).items()}
    urls = [(ano, f"https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/FCA/DADOS/fca_cia_aberta_{ano}.zip",
             os.path.join(DIR_FCA, f"fca_{ano}.zip")) for ano in range(ANO_INI, ANO_FIM + 1)]
    with ThreadPoolExecutor(max_workers=6) as ex:
        list(ex.map(lambda x: _baixar(x[1], x[2]), urls))
    mapa = defaultdict(set)
    for _, _, zp in urls:
        if not os.path.exists(zp):
            continue
        try:
            with zipfile.ZipFile(zp) as z:
                vm = [n for n in z.namelist() if "valor_mobiliario" in n]
                if not vm:
                    continue
                with z.open(vm[0]) as f:
                    rd = csv.DictReader(io.TextIOWrapper(f, encoding="latin-1"), delimiter=";")
                    for r in rd:
                        cnpj = _norm_cnpj(r.get("CNPJ_Companhia"))
                        cod = (r.get("Codigo_Negociacao") or "").strip().upper()
                        # corrige zeros a esquerda antigos no FCA (ex: BSLI03 -> BSLI3)
                        cod = re.sub(r"^([A-Z]{4})0(\d)$", r"\1\2", cod)
                        if cnpj and re.fullmatch(r"[A-Z]{4}\d{1,2}", cod):
                            mapa[cnpj].add(cod)
        except Exception as e:
            print(f"  [aviso] erro lendo {zp}: {e}")
    out = {k: sorted(v) for k, v in mapa.items()}
    json.dump(out, open(fp, "w", encoding="utf-8"))
    return {k: set(v) for k, v in out.items()}


def carregar_ofertas():
    """Le oferta_distribuicao.csv (2010-2022) e oferta_resolucao_160.csv (2023-2026)."""
    zp = os.path.join(CACHE, "oferta_distribuicao.zip")
    _baixar("https://dados.cvm.gov.br/dados/OFERTA/DISTRIB/DADOS/oferta_distribuicao.zip", zp)
    bruto = []
    with zipfile.ZipFile(zp) as z:
        with z.open("oferta_distribuicao.csv") as f:
            rd = csv.DictReader(io.TextIOWrapper(f, encoding="latin-1"), delimiter=";")
            for r in rd:
                ta = (r.get("Tipo_Ativo") or "").upper()
                if ta not in ("AÇÕES ORDINÁRIAS", "AÇÔES PREFERENCIAIS", "AÇÕES PREFERENCIAIS",
                              "CERTIFICADO DE DEPÓSITO DE AÇÕES"):
                    continue
                if r.get("Oferta_Inicial") == "S":
                    continue
                rito = r.get("Rito_Oferta") or ""
                if "400" in rito:
                    t0 = r.get("Data_Protocolo") or r.get("Data_Inicio_Oferta") or r.get("Data_Registro_Oferta") or ""
                else:
                    t0 = r.get("Data_Inicio_Oferta") or r.get("Data_Protocolo") or ""
                if not ("2010-01-01" <= t0 <= "2026-11-15"):
                    continue
                bruto.append({
                    "t0": t0, "cnpj": _norm_cnpj(r.get("CNPJ_Emissor")),
                    "emissor": (r.get("Nome_Emissor") or "").strip(),
                    "rito": rito, "tipo_oferta": (r.get("Tipo_Oferta") or "").strip().upper(),
                    "valor": float(r.get("Valor_Total") or 0),
                })
        with z.open("oferta_resolucao_160.csv") as f:
            rd = csv.DictReader(io.TextIOWrapper(f, encoding="latin-1"), delimiter=";")
            for r in rd:
                vm = (r.get("Valor_Mobiliario") or "").upper()
                if vm not in ("AÇÕES", "ACOES", "CERTIFICADO DE DEPÓSITO DE AÇÕES (UNIT)"):
                    continue
                if r.get("Oferta_inicial") == "S":
                    continue
                t0 = r.get("Data_requerimento") or r.get("Data_Registro") or ""
                if not ("2010-01-01" <= t0 <= "2026-11-15"):
                    continue
                bruto.append({
                    "t0": t0, "cnpj": _norm_cnpj(r.get("CNPJ_Emissor")),
                    "emissor": (r.get("Nome_Emissor") or "").strip(),
                    "rito": "RCVM 160", "tipo_oferta": (r.get("Tipo_Oferta") or "").strip().upper(),
                    "valor": float(r.get("Valor_Total_Registrado") or 0),
                })

    # deduplica mesmo CNPJ dentro de 60 dias corridos
    from datetime import date
    bruto.sort(key=lambda x: (x["t0"], -x["valor"]))
    dedup, ultimo = [], {}
    for e in bruto:
        if not e["cnpj"]:
            continue
        d = date.fromisoformat(e["t0"])
        if e["cnpj"] in ultimo and (d - ultimo[e["cnpj"]]).days < DEDUP_DIAS:
            continue
        ultimo[e["cnpj"]] = d
        dedup.append(e)
    return dedup


def extrair_cotahist_para_tickers(tickers_alvo):
    """Baixa COTAHIST_A2010..A2026 e extrai OHLCV/FATCOT/DISMES apenas para tickers_alvo."""
    fp = os.path.join(CACHE, "cotahist_followon.json")
    if os.path.exists(fp):
        return json.load(open(fp, encoding="utf-8"))

    urls = [(ano, f"https://bvmf.bmfbovespa.com.br/InstDados/SerHist/COTAHIST_A{ano}.ZIP",
             os.path.join(DIR_COT, f"COTAHIST_A{ano}.ZIP")) for ano in range(ANO_INI, ANO_FIM + 1)]
    with ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(lambda x: _baixar(x[1], x[2]), urls))

    # {ticker: {data_iso: [open, close, vol_brl, fatcot, dismes]}}
    series = defaultdict(dict)
    for ano, _, zp in urls:
        if not os.path.exists(zp):
            continue
        try:
            with zipfile.ZipFile(zp) as z:
                with z.open(z.namelist()[0]) as f:
                    for raw_line in f:
                        if not raw_line.startswith(b"01"):
                            continue
                        if raw_line[10:12] != b"02" or raw_line[24:27] != b"010":
                            continue
                        cod = raw_line[12:24].decode("latin-1").strip()
                        if cod not in tickers_alvo:
                            continue
                        dt_s = raw_line[2:10].decode("latin-1")
                        dt_iso = f"{dt_s[:4]}-{dt_s[4:6]}-{dt_s[6:8]}"
                        open_p = int(raw_line[56:69]) / 100.0
                        close_p = int(raw_line[108:121]) / 100.0
                        vol = int(raw_line[170:188]) / 100.0
                        fatcot = int(raw_line[210:217])
                        dismes = int(raw_line[242:245])
                        if close_p > 0:
                            series[cod][dt_iso] = [open_p, close_p, vol, fatcot, dismes]
        except Exception as e:
            print(f"  [aviso] erro lendo COTAHIST {ano}: {e}")

    out = {k: dict(sorted(v.items())) for k, v in series.items()}
    json.dump(out, open(fp, "w", encoding="utf-8"))
    return out


def janela_limpa(serie_papel, datas_pregao, i0, i1):
    """Checa se nao houve split/grupamento nominal entre i0 e i1.
    Retorna (ok, mudou_dismes)."""
    prev_c, prev_f, prev_d = None, None, None
    mudou_dismes = False
    for i in range(i0, i1 + 1):
        rec = serie_papel.get(datas_pregao[i])
        if not rec:
            continue
        _, c, _, fat, dis = rec
        if prev_f is not None and fat != prev_f:
            return False, True
        if prev_d is not None and dis != prev_d:
            mudou_dismes = True
            if prev_c and (c / prev_c > 1.80 or c / prev_c < 0.55):
                return False, True
        prev_c, prev_f, prev_d = c, fat, dis
    return True, mudou_dismes


def boot(xs):
    xs = [x for x in xs if x is not None]
    if len(xs) < 3:
        return None
    rng = random.Random(SEED)
    ms = sorted(sum(rng.choice(xs) for _ in xs) / len(xs) for _ in range(N_BOOT))
    s = sorted(xs)
    return sum(xs) / len(xs), ms[int(0.025 * N_BOOT)], ms[int(0.975 * N_BOOT) - 1], len(xs), s[len(s) // 2], s[0], s[-1]


def fmt(rot, xs):
    r = boot(xs)
    if not r:
        return f"  {rot:<36} (insuficiente)", None
    m, lo, hi, n, med, mn, mx = r
    return (f"  {rot:<36} n={n:>3} media {m:+7.2f}% IC95 [{lo:+7.2f}, {hi:+7.2f}] "
            f"mediana {med:+6.2f}% pior {mn:+6.1f}% melhor {mx:+6.1f}%"), lo


def main():
    ibov = W.carregar_ibov()
    datas = list(ibov.keys())
    idx_de = {d: i for i, d in enumerate(datas)}

    mapa = carregar_mapa_cnpj_tickers()
    ofertas = carregar_ofertas()
    tickers_alvo = set()
    for e in ofertas:
        tickers_alvo |= mapa.get(e["cnpj"], set())
    print(f"Estudo 126 — Follow-on (oferta subsequente de acoes na B3, {ANO_INI}-{ANO_FIM})")
    print(f"Ofertas deduplicadas (60d): {len(ofertas)} | tickers candidatos via FCA: {len(tickers_alvo)}")

    series = extrair_cotahist_para_tickers(tickers_alvo)
    trades = []
    sem_ticker = sem_liq = split_excluido = sem_janela = 0

    for e in ofertas:
        cands = mapa.get(e["cnpj"], set())
        if not cands:
            sem_ticker += 1
            continue
        # primeiro pregao >= t0
        idx0 = next((i for i, d in enumerate(datas) if d >= e["t0"]), None)
        if idx0 is None or idx0 < 35 or idx0 + 25 >= len(datas):
            sem_janela += 1
            continue
        # escolhe ticker mais liquido nos 20 pregoes ANTERIORES a idx0 (zero lookahead)
        melhor_tk, melhor_vol = None, 0.0
        for tk in cands:
            s = series.get(tk)
            if not s:
                continue
            vols = [s[datas[i]][2] for i in range(idx0 - 20, idx0) if datas[i] in s]
            if len(vols) >= MIN_PREGOES_20:
                vm = sum(vols) / len(vols)
                if vm >= MIN_VOL_DIA and vm > melhor_vol:
                    melhor_tk, melhor_vol = tk, vm
        if not melhor_tk:
            sem_liq += 1
            continue

        s = series[melhor_tk]
        # entrada: fechamento idx0 + 1; saida primaria: fechamento idx0 + 11 (10 pregoes)
        i_in, i_out = idx0 + 1, idx0 + 11
        if datas[i_in] not in s or datas[i_out] not in s:
            sem_janela += 1
            continue
        ok, mudou_d = janela_limpa(s, datas, idx0, i_out)
        if not ok:
            split_excluido += 1
            continue

        def calc_janela(ia, ib, custo=CUSTO):
            if datas[ia] not in s or datas[ib] not in s:
                return None, None
            ok_j, _ = janela_limpa(s, datas, ia, ib)
            if not ok_j:
                return None, None
            ra = s[datas[ib]][1] / s[datas[ia]][1] - 1.0
            ri = ibov[datas[ib]] / ibov[datas[ia]] - 1.0
            # vendido na acao: ganha -ra; excesso sobre vender o Ibov = -ra - (-ri) = ri - ra
            return -100.0 * ra - custo, 100.0 * (ri - ra)

        p_liq, p_exc = calc_janela(i_in, i_out, CUSTO)
        p_liq_caro, _ = calc_janela(i_in, i_out, CUSTO_ALTO)
        d5_liq, d5_exc = calc_janela(i_in, idx0 + 6)
        d20_liq, d20_exc = calc_janela(i_in, idx0 + 21)
        im_liq, im_exc = calc_janela(idx0, idx0 + 1)
        pl_liq, pl_exc = calc_janela(idx0 - 30, idx0 - 20)

        trades.append({
            **e, "ticker": melhor_tk, "vol_dia": round(melhor_vol), "ano": int(e["t0"][:4]),
            "mudou_dismes": mudou_d,
            "p": p_liq, "p_exc": p_exc, "p_caro": p_liq_caro,
            "d5": d5_liq, "d5_exc": d5_exc, "d20": d20_liq, "d20_exc": d20_exc,
            "im": im_liq, "im_exc": im_exc, "pl": pl_liq, "pl_exc": pl_exc,
        })

    print(f"Validas: {len(trades)} (sem_ticker={sem_ticker}, sem_liq/IPO={sem_liq}, split_excluido={split_excluido}, sem_janela={sem_janela})\n")

    l1, lo1 = fmt("DECIDE liq (vendido 10du, -0.35%)", [t["p"] for t in trades])
    l2, lo2 = fmt("DECIDE excesso vs Ibov (10du)", [t["p_exc"] for t in trades])
    print(l1)
    print(l2)

    print("\n  descritivos (sem poder de decisao):")
    for k, rot in (
        ("p_caro", "liq custo 0.60% (10du)"),
        ("d5", "liq saida 5du"), ("d5_exc", "exc saida 5du"),
        ("d20", "liq saida 20du"), ("d20_exc", "exc saida 20du"),
        ("im", "liq reacao 1o dia (idx0->idx0+1)"), ("im_exc", "exc reacao 1o dia"),
        ("pl", "liq placebo -30du (10du)"), ("pl_exc", "exc placebo -30du"),
    ):
        print(fmt(rot, [t[k] for t in trades])[0])

    print("\n  recortes (descritivos):")
    for rot, fn in (
        ("sem mudanca DISMES", lambda t: not t["mudou_dismes"]),
        ("2010-2018", lambda t: t["ano"] <= 2018),
        ("2019-2026", lambda t: t["ano"] >= 2019),
        ("RCVM 160 (2023-2026)", lambda t: t["rito"] == "RCVM 160"),
        ("Primaria", lambda t: "PRIM" in t["tipo_oferta"]),
        ("Secundaria", lambda t: "SECUND" in t["tipo_oferta"]),
        ("Mista", lambda t: "MISTA" in t["tipo_oferta"]),
    ):
        sub = [t for t in trades if fn(t)]
        print(fmt(f"liq {rot}", [t["p"] for t in sub])[0])
        print(fmt(f"exc {rot}", [t["p_exc"] for t in sub])[0])

    dec = "SEM AMOSTRA" if len(trades) < 30 else ("PASSA" if lo1 and lo2 and lo1 > 0 and lo2 > 0 else "NAO PASSA")
    print(f"\nDECISAO: {dec}")
    json.dump(trades, open(os.path.join(CACHE, "estudo121_trades.json"), "w", encoding="utf-8"), ensure_ascii=False)


if __name__ == "__main__":
    main()
