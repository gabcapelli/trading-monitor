"""
Estudo 123 (propostas de governanca DAO com fluxo de caixa: buyback / fee-switch / burn).
PRE-REGISTRADO em 12/12/2026, antes de olhar qualquer preco. Tentativa unica.

HIPOTESE
--------
Protocolos DeFi com governanca no Snapshot submetem propostas formais para
direcionar receita do protocolo para recompra de tokens (buyback), queima
(burn) ou distribuicao de taxas (fee switch / revenue share). Diferente de
anuncios de listagem (corrida de segundos), propostas de governanca envolvem
votacao de dias e reprecificacao mais lenta, alem de demanda mecanica futura
quando aprovadas.

EVENTOS (ZERO LOOKAHEAD)
------------------------
- Universo de espacos: busca objetiva no Snapshot (hub.snapshot.org/graphql),
  pegando os 1.000 espacos com mais seguidores cujo `symbol` bate com um
  perpetuo USDT-M da Binance (vivos ou deslistados no S3, excluindo tickers
  ambiguos sem verificacao). So espacos verificados (`verified == True`) para
  eliminar espacos falsos/spam sem usar qualquer informacao futura da proposta.
- Filtro de proposta (conhecido no momento `created`, sem usar votos futuros):
  titulo casa com buyback / buy-and-burn / fee switch / fee sharing / revenue
  sharing / token burn / repurchase (exclui termos de ruido como test/draft).
- Deduplicacao: mesmo token com outra proposta a menos de 30 dias fica so a 1a.
- Operavel: perpetuo TICKERUSDT (ou 1000TICKERUSDT) listado ha >= 30 dias na
  data `created` (checado via data.binance.vision, inclui deslistados).

OPERACAO (perpetuo, COMPRADO, sem stop)
---------------------------------------
- Entrada: abertura da hora floor(created) + 1h (alcancavel pelo monitor horario).
- Saida: entrada + 7 dias.
- `liq` (decide) = +retorno - 0.18% - funding pago (real).
- `excesso` (decide) = +retorno - (comprar a cesta de 20 majors no mesmo intervalo).
- Bootstrap por evento, IC95 (5.000 reamostragens, semente 42).
- PASSA se `liq` E `excesso` com IC95 > 0. Menos de 30 eventos: SEM AMOSTRA.

DESCRITIVOS (sem poder de decisao)
----------------------------------
- Saida em 3d e 14d; placebo -30d; entrada em `end + 1h` (pos-votacao, 7d e 14d);
  recorte por tipo (buyback vs. fee-switch vs. burn) e por ano.

Uso:
    python monitor/replay_dao_buyback.py --contar   # viabilidade sem baixar precos
    python monitor/replay_dao_buyback.py            # estudo completo
"""

import json
import os
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import replay_deslistagem as D
import unlock_paper as U
from replay_airdrop_listagem import linha

H, DIA = 3_600_000, 86_400_000
CUSTO = 0.18
MIN_EVENTOS = 30
DEDUP_DIAS = 30
SNAP_URL = "https://hub.snapshot.org/graphql"
CACHE_EVS = os.path.join(D.DIR_ANUNCIOS, "dao_buyback_propostas.json")
CACHE_TRADES = os.path.join(D.DIR_ANUNCIOS, "estudo118_trades.json")

RE_ALVO = re.compile(
    r"\b(buyback|buy[- ]?backs|buy[- ]?and[- ]?burn|fee[- ]?switch|fee[- ]?shar\w*|"
    r"revenue[- ]?shar\w*|repurchase|token[- ]?burn|burn\s+\d|protocol\s+revenue)\b",
    re.I,
)
RE_RUIDO = re.compile(r"\b(test|dummy|burnout|sunburn|scam|airdrop\s+claim|stop|pause|remove|disable)\b", re.I)
EXCLUIR_SYM = {"ETH", "BTC", "USDT", "USDC", "DAI", "USD", "WETH", "SOL", "BNB", "MATIC"}
EXCLUIR_SPACE = {"cvx.eth"}  # meta-governanca (vota propostas de outros protocolos: Frax, FXN, Curve)


def gql(query, variables=None):
    corpo = json.dumps({"query": query, "variables": variables or {}}).encode()
    req = urllib.request.Request(
        SNAP_URL, data=corpo,
        headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0 trading-monitor"},
    )
    for t in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                d = json.loads(r.read().decode("utf-8"))
                if "data" in d:
                    return d["data"]
        except Exception:
            if t == 3:
                raise
        time.sleep(1.5 * (t + 1))
    return {}


def _normalizar_token(sym, perps):
    """Mapeia symbol do espaco (ex: AAVE, veSTG, vCOW, veFXS) para perp USDT-M."""
    s = re.sub(r"[^A-Z0-9]", "", (sym or "").upper())
    if not s or s in EXCLUIR_SYM:
        return None, None
    cands = [s]
    for pre in ("VE", "VL", "ST", "V", "X", "G"):
        if s.startswith(pre) and len(s) - len(pre) >= 2:
            cands.append(s[len(pre):])
    for suf in ("VOTE", "POWAH", "GOV", "DAO"):
        if s.endswith(suf) and len(s) - len(suf) >= 2:
            cands.append(s[:-len(suf)])
    for tk in cands:
        if tk in EXCLUIR_SYM:
            continue
        par = next((p for p in (f"{tk}USDT", f"1000{tk}USDT") if p in perps), None)
        if par:
            return tk, par
    return None, None


def buscar_espacos(perps):
    """Todos os espacos verificados do Snapshot cujo token bate com perp USDT-M da Binance."""
    q = """
    query($skip: Int!) {
      spaces(first: 1000, skip: $skip, where: { verified: true }) {
        id name symbol verified followersCount proposalsCount
      }
    }
    """
    espacos = []
    for skip in range(0, 6000, 1000):
        lote = gql(q, {"skip": skip}).get("spaces") or []
        espacos.extend(lote)
        if len(lote) < 1000:
            break
    por_token = {}
    for sp in espacos:
        if not sp.get("verified") or (sp.get("proposalsCount") or 0) == 0:
            continue
        tk, par = _normalizar_token(sp.get("symbol"), perps)
        if not tk:
            continue
        ant = por_token.get(tk)
        if not ant or (sp.get("followersCount") or 0) > (ant.get("followersCount") or 0):
            por_token[tk] = {**sp, "token": tk, "par": par}
    return sorted(por_token.values(), key=lambda x: -(x.get("followersCount") or 0))


def buscar_propostas(espacos):
    """Baixa propostas de cada espaco (paginando por timestamp created) e filtra por titulo."""
    q = """
    query($space: String!, $after: Int!) {
      proposals(
        first: 1000,
        where: { space: $space, created_gt: $after },
        orderBy: "created", orderDirection: asc
      ) {
        id title created start end state votes scores_total space { id name }
      }
    }
    """
    achadas = []
    for sp in espacos:
        after = 0
        while True:
            props = gql(q, {"space": sp["id"], "after": after}).get("proposals") or []
            if not props:
                break
            for p in props:
                tit = (p.get("title") or "").strip()
                if RE_ALVO.search(tit) and not RE_RUIDO.search(tit):
                    achadas.append({
                        "id": p["id"],
                        "space": sp["id"],
                        "token": sp["token"],
                        "par": sp["par"],
                        "titulo": tit,
                        "created": int(p["created"]) * 1000,
                        "start": int(p["start"]) * 1000,
                        "end": int(p["end"]) * 1000,
                        "state": p.get("state"),
                        "votes": p.get("votes") or 0,
                    })
            if len(props) < 1000:
                break
            after = int(props[-1]["created"])
        time.sleep(0.05)
    return sorted({x["id"]: x for x in achadas}.values(), key=lambda x: x["created"])


def carregar_eventos(atualizar=False):
    if os.path.exists(CACHE_EVS) and not atualizar:
        return json.load(open(CACHE_EVS, encoding="utf-8"))
    perps = U.todos_os_perpetuos()
    espacos = buscar_espacos(perps)
    props = buscar_propostas(espacos)
    dados = {"espacos": espacos, "propostas": props}
    os.makedirs(D.DIR_ANUNCIOS, exist_ok=True)
    json.dump(dados, open(CACHE_EVS, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    return dados


def filtrar_operaveis(propostas):
    """Deduplica (30d por token) e exige perpetuo listado ha >= 30d na data created."""
    ultimo = {}
    operaveis = []
    estreias = {}
    for e in sorted(propostas, key=lambda x: x["created"]):
        tk, par, ts = e["token"], e["par"], e["created"]
        if e["space"] in EXCLUIR_SPACE or RE_RUIDO.search(e["titulo"]):
            continue
        if tk in ultimo and abs(ts - ultimo[tk]) < DEDUP_DIAS * DIA:
            continue
        if par not in estreias:
            meses = D.meses_disponiveis("futures/um", par)
            estreias[par] = meses
        meses = estreias[par]
        mes_ev = datetime.fromtimestamp(ts / 1000, timezone.utc).strftime("%Y-%m")
        mes_ant = datetime.fromtimestamp((ts - 30 * DIA) / 1000, timezone.utc).strftime("%Y-%m")
        if mes_ev not in meses or mes_ant not in meses:
            continue
        ultimo[tk] = ts
        operaveis.append(e)
    return operaveis


def trade(e, cache):
    sym = e["par"]
    t_ini = (e["created"] // H + 1) * H
    t_end = (e["end"] // H + 1) * H
    t_min = min(t_ini - 32 * DIA, t_end)
    t_max = max(t_ini + 16 * DIA, t_end + 16 * DIA)
    serie = D.klines("futures/um", sym, t_min, t_max)
    r = {**e, "sym": sym}
    for nome, ti, dias in (
        ("p", t_ini, 7),
        ("d3", t_ini, 3),
        ("d14", t_ini, 14),
        ("pl", t_ini - 30 * DIA, 7),
        ("end7", t_end, 7),
        ("end14", t_end, 14),
    ):
        tf = ti + dias * DIA
        a, b = D.abertura(serie, ti), D.abertura(serie, tf)
        if not a or not b:
            r[nome] = r[nome + "_exc"] = None
            continue
        bruto = 100.0 * (b / a - 1.0)
        c = D.cesta(ti, tf, cache)  # c = retorno de VENDER a cesta; comprar cesta = -c
        # comprado paga funding positivo
        r[nome] = bruto - CUSTO - 100.0 * D.funding(sym, ti, tf)
        r[nome + "_exc"] = None if c is None else bruto + c
    return r


def main(argv):
    dados = carregar_eventos(atualizar="--atualizar" in argv)
    espacos, props = dados["espacos"], dados["propostas"]
    op = filtrar_operaveis(props)
    print(f"Estudo 123 — Governanca DAO (buyback / fee-switch / burn via Snapshot)")
    print(f"Espacos verificados com perp Binance: {len(espacos)}")
    print(f"Propostas casando regex: {len(props)} | operaveis (dedup 30d + perp >= 30d): {len(op)}")
    if "--contar" in argv:
        print("\nAmostra de propostas operaveis:")
        for e in op[:40]:
            dt = datetime.fromtimestamp(e["created"] / 1000, timezone.utc).strftime("%Y-%m-%d")
            print(f"  {dt} {e['token']:<8} ({e['space']:<25}) votos={e['votes']:>5} | {e['titulo'][:75]}")
        print(f"\nVIABILIDADE: {'VIAVEL' if len(op) >= MIN_EVENTOS else 'SEM AMOSTRA (< 30 eventos)'}")
        return

    if len(op) < MIN_EVENTOS:
        print(f"\nDECISAO: SEM AMOSTRA ({len(op)} < {MIN_EVENTOS})")
        return

    cache, ts = {}, []
    for e in op:
        t = trade(e, cache)
        if t and t["p"] is not None:
            ts.append(t)
    print(f"Com janela completa de preco: {len(ts)}\n")
    l1, lo1 = linha("DECIDE liq (comprado 7d)", [t["p"] for t in ts])
    l2, lo2 = linha("DECIDE excesso vs cesta", [t["p_exc"] for t in ts])
    print(l1)
    print(l2)
    print("\n  descritivos:")
    for k, rot in (("d3", "saida 3d"), ("d14", "saida 14d"), ("pl", "placebo -30d"),
                   ("end7", "pos-votacao 7d"), ("end14", "pos-votacao 14d")):
        print(linha(f"liq {rot}", [t[k] for t in ts])[0])
        print(linha(f"exc {rot}", [t[k + "_exc"] for t in ts])[0])
    for rot, fn in (
        ("ate 2024", lambda t: t["created"] < 1735689600000),
        ("2025-2026", lambda t: t["created"] >= 1735689600000),
        ("buyback/burn", lambda t: bool(re.search(r"buyback|buy[- ]?and[- ]?burn|burn|repurchase", t["titulo"], re.I))),
        ("fee/revenue", lambda t: not re.search(r"buyback|buy[- ]?and[- ]?burn|burn|repurchase", t["titulo"], re.I)),
    ):
        sub = [t for t in ts if fn(t)]
        print(linha(f"liq {rot}", [t["p"] for t in sub])[0])
        print(linha(f"exc {rot}", [t["p_exc"] for t in sub])[0])
    if len(ts) < MIN_EVENTOS:
        print("\nDECISAO: SEM AMOSTRA")
    else:
        print(f"\nDECISAO: {'PASSA' if lo1 and lo2 and lo1 > 0 and lo2 > 0 else 'NAO PASSA'}")
    json.dump(ts, open(CACHE_TRADES, "w", encoding="utf-8"))


if __name__ == "__main__":
    main(sys.argv[1:])
