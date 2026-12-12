"""
Checagem de saude da fapi da Binance (via proxy), da qual dependem os registros
em papel (unlock_paper.py, novos_paper.py, sabado_paper.py).

Por que existe: em 10/2026 o proxy da Vercel ficou fora por dias (deploy
automatico publicando a raiz do repo) e ninguem soube -- os scripts tratam
falha de rede como "dado pendente", o workflow termina com sucesso, e o tipo
do contrato e o funding ficam "?"/pendentes em silencio.

O que faz, a cada execucao do workflow:
- testa os tres endpoints que o proxy repassa (klines, fundingRate, exchangeInfo);
- grava o estado em monitor/saude_fontes.json (o painel le de la);
- manda UM push no ntfy na transicao: falha confirmada (2 execucoes seguidas,
  para nao avisar soluco de deploy) e recuperacao.
Nunca falha o workflow (sai sempre com 0). So biblioteca padrao.
"""

import json
import os
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import fetch_and_check as M
import unlock_paper as U

ARQ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "saude_fontes.json")
FALHAS_PARA_AVISAR = 2
CMS_LISTA = "https://www.binance.com/bapi/composite/v1/public/cms/article/list/query?type=1&catalogId=48&pageNo=1&pageSize=1"


def checar_fapi():
    """None se ok; senao, texto curto do que falhou."""
    if not os.environ.get("UNLOCK_PAPER_FAPI"):
        return "secret UNLOCK_PAPER_FAPI vazio (fapi direta da 451 nos EUA)"
    k = U._json(f"{U.FAPI}/klines?symbol=BTCUSDT&interval=1h&limit=1")
    if not (isinstance(k, list) and k):
        return "klines sem resposta"
    f = U._json(f"{U.FAPI}/fundingRate?symbol=BTCUSDT&limit=1")
    if not (isinstance(f, list) and f):
        return "fundingRate sem resposta"
    e = U._json(f"{U.FAPI}/exchangeInfo")
    if not (isinstance(e, dict) and e.get("symbols")):
        return "exchangeInfo sem resposta"
    p = U._json(f"{U.FAPI}/premiumIndex?symbol=BTCUSDT")
    if not (isinstance(p, dict) and p.get("markPrice")):
        return "premiumIndex sem resposta"
    return None


def checar_cms():
    """None se o feed de anuncios responder (direto ou via proxy /cms)."""
    proxy = U.FAPI.replace("/fapi/v1", "/cms") if "/fapi/v1" in U.FAPI and "fapi.binance.com" not in U.FAPI else None
    d = U._json(CMS_LISTA)
    if not (isinstance(d, dict) and (d.get("data") or {}).get("catalogs")) and proxy:
        d = U._json(f"{proxy}?catalogId=48&pageNo=1&pageSize=1")
    if not (isinstance(d, dict) and (d.get("data") or {}).get("catalogs")):
        return "feed de anuncios (/cms) sem resposta"
    return None


def _atualiza_fonte(est, chave, titulo_fora, titulo_voltou, msg_fora, msg_voltou, checar, agora):
    item = est.get(chave, {"ok": True, "falhas": 0, "avisado": False})
    try:
        erro = checar()
    except Exception as ex:   # qualquer surpresa conta como falha, nunca derruba o job
        erro = f"excecao: {ex}"

    if erro is None:
        if item.get("avisado"):
            M.send_ntfy(titulo_voltou, f"Fora desde {item.get('desde')}. {msg_voltou}")
        item = {"ok": True, "falhas": 0, "avisado": False, "ultimo_ok": agora}
        print(f"[saude] {chave} ok")
    else:
        item["falhas"] = item.get("falhas", 0) + 1
        if item.get("ok", True):
            item["desde"] = agora
        item.update({"ok": False, "erro": erro})
        print(f"::warning::{chave} falhou ({item['falhas']}x seguidas): {erro}")
        if item["falhas"] >= FALHAS_PARA_AVISAR and not item.get("avisado"):
            M.send_ntfy(titulo_fora, f"{erro}. Desde {item['desde']}. {msg_fora}", priority="high")
            item["avisado"] = True
    est[chave] = item


def main():
    est = json.load(open(ARQ, encoding="utf-8")) if os.path.exists(ARQ) else {}
    agora = datetime.now(timezone(timedelta(hours=-3))).strftime("%d/%m %H:%M (Brasília)")
    _atualiza_fonte(
        est, "fapi",
        "Proxy da fapi fora", "Proxy da fapi voltou",
        "Registros em papel ficam com tipo '?' e funding pendente ate voltar. Ver proxy-vercel/ e CLAUDE.md.",
        "Os registros em papel reconsultam tipo e funding sozinhos nas proximas execucoes.",
        checar_fapi, agora,
    )
    _atualiza_fonte(
        est, "cms",
        "Feed de anuncios (/cms) fora", "Feed de anuncios (/cms) voltou",
        "Monitoring Tag, Launchpool, Airdrop e Competicao ficam sem novos anuncios ate voltar.",
        "Monitoramento de anuncios normalizado.",
        checar_cms, agora,
    )
    with open(ARQ, "w", encoding="utf-8", newline="\n") as f:
        json.dump(est, f, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
