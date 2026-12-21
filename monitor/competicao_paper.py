"""
Registro em papel -- vender o token no anuncio de competicao de trading da
Binance e recomprar no fim da competicao. REGRA CONGELADA em 06/12/2026.
Nenhuma ordem e enviada.

ORIGEM (ESCOLHIDA DEPOIS DE VER O DADO)
---------------------------------------
O estudo 108 (pre-registrado) vendia DEPOIS do fim e nao passou. Um descritivo
do mesmo estudo mostrou o token caindo DURANTE a competicao: vendido de
anuncio+1h ate o fim, 78 eventos (68 em 2026), liquido +6.7% IC95 [-0.4, +13.3],
excesso sobre vender 20 majors +9.9% [+2.5, +16.8], mediana +5.5%, 48/78
positivos, squeezes ate -84%. Por ter sido achado olhando o dado, so vale o que
este papel medir em anuncios NOVOS.

REGRA
-----
- Feed: catalogos 93 (atividades) e 49 (anuncios) da Binance, direto ou pelo
  proxy (rota /cms).
- Evento: titulo com "Trading Competition" ou "Trading Tournament", com UM
  ticker entre parenteses, sem "Concludes/Winners/Extend/Update/Result".
- Fim = maior data B das linhas "... Period: A to/- B" do corpo, exceto
  Registration/Review/Claim/Distribution/Deposit/Holding (mesma funcao do
  estudo, replay_competicao.fim). Sem data, ou fim < entrada + 1 dia: descartado.
- Mesmo ticker com trade agendado/aberto: descartado.
- Entrada: VENDE o perpetuo TICKERUSDT (ou 1000TICKERUSDT) na abertura do
  minuto da deteccao, se ate 90 min depois do anuncio (senao descartado).
  Sem perpetuo nesse minuto: descartado.
- Saida: recompra na abertura do minuto floor(fim). Sem stop.

MEDIDAS (% do nocional, positivo = vendido ganhou)
--------------------------------------------------
- `liq` = bruto - 0.18% + funding recebido pelo vendido.
- `excesso` = bruto - (vender a cesta de 20 majors nos mesmos minutos).

LEITURA
-------
So reavaliar com 30 TRADES fechados. Criterio: media de `liq` e de `excesso`
com IC95 > 0 (bootstrap por trade). No ritmo de 2026 (~6 por mes com
perpetuo), cerca de 5 a 6 meses.

Teste: `--simular <code do anuncio>` processa um anuncio antigo numa pasta
temporaria (COMPETICAO_PAPER_DIR), com precos reais.
"""

import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import airdrop_paper as AP
import launchpool_paper as LP
import monitoring_paper as MP
import unlock_paper as U
from replay_competicao import fim as fim_competicao

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_TESTE = os.environ.get("COMPETICAO_PAPER_DIR")
LEDGER = os.path.join(_TESTE or os.path.join(RAIZ, "claude"), "competicao-paper.md")
ESTADO = os.path.join(_TESTE or os.path.join(RAIZ, "monitor"), "competicao_paper_state.json")

MIN, DIA = 60_000, 86_400_000
CUSTO = 0.18
META = 30
CATS = (93, 49)
RE_TITULO = re.compile(r"trading (competition|tournament)", re.I)
RE_FORA = re.compile(r"conclud|winner|extend|update|result", re.I)


def anuncios():
    out, vistos_id = [], set()
    for cat in CATS:
        d = U._json(LP.LISTA.format(cat))
        if not d and LP._proxy_cms():
            d = U._json(f"{LP._proxy_cms()}?catalogId={cat}&pageNo=1&pageSize=20")
        try:
            for c in d["data"]["catalogs"]:
                for a in c["articles"]:
                    if a["id"] not in vistos_id:
                        vistos_id.add(a["id"])
                        out.append({"id": a["id"], "code": a["code"], "title": a["title"].strip(), "releaseDate": a["releaseDate"]})
        except (TypeError, KeyError):
            return None
    return out


def ticker(titulo):
    if not RE_TITULO.search(titulo) or RE_FORA.search(titulo):
        return None
    tks = set(re.findall(r"\(([A-Z0-9]{2,12})\)", titulo))
    return tks.pop() if len(tks) == 1 else None


def registra(estado, a, agora):
    """False = corpo inacessivel, tentar de novo na proxima hora."""
    tk = ticker(a["title"])
    chave = str(a["id"])
    base = {"anuncio_id": a["id"], "code": a["code"], "titulo": a["title"], "release": a["releaseDate"], "token": tk}
    ent = agora // MIN * MIN
    if any(t.get("token") == tk and t["status"] in ("agendado", "aberto") for t in estado["trades"].values()):
        estado["trades"][chave] = {**base, "status": "descartado", "motivo": "ticker com trade em andamento"}
        return True
    if ent - a["releaseDate"] > 90 * MIN:
        estado["trades"][chave] = {**base, "status": "descartado", "motivo": "detectado mais de 90 min depois"}
        return True
    texto, _ = LP.corpo(a["code"])
    if texto is None:
        return False
    fim = fim_competicao(texto)
    if not fim or fim < ent + DIA:
        estado["trades"][chave] = {**base, "status": "descartado", "motivo": "sem data de fim (ou fim em menos de 1 dia)"}
        return True
    estado["trades"][chave] = {**base, "status": "agendado", "entrada_ts": ent, "saida_ts": fim // MIN * MIN}
    return True


def abre(estado, agora):
    abertos = []
    for t in estado.get("trades", {}).values():
        if t["status"] != "agendado":
            continue
        sym = None
        for s in (f"{t['token']}USDT", f"1000{t['token']}USDT"):
            p = MP.abertura_1m(s, t["entrada_ts"])
            if p:
                sym = s
                t.update({"status": "aberto", "sym": s, "p_in": p})
                abertos.append(t)
                break
        if not sym and agora - t["entrada_ts"] > 10 * MIN:
            t.update({"status": "descartado", "motivo": "sem perpetuo na hora da entrada"})
    return abertos


def processa(estado, agora, arts):
    if not estado.get("iniciado"):
        estado.update({"iniciado": agora, "vistos": sorted({a["id"] for a in arts}), "trades": {}})
        return [], []
    vistos = set(estado["vistos"])
    for a in sorted((a for a in arts if a["id"] not in vistos), key=lambda a: a["releaseDate"]):
        if a["id"] in vistos:
            continue
        if not ticker(a["title"]) or registra(estado, a, agora):
            vistos.add(a["id"])
    estado["vistos"] = sorted(vistos)
    abertos, fechados = abre(estado, agora), AP.fecha(estado, agora)
    placebo(estado, fechados)
    return abertos, fechados


def placebo(estado, fechados):
    """Adendo de 21/12/2026, so informativo (NAO muda regra nem criterio): excesso da mesma
    venda 30 dias antes. O estudo 158 mostrou que, na Bybit, o token ja caia assim antes do
    aviso. None se o perp nao existia ou se a janela antiga encosta em outro trade do token."""
    for t in fechados:
        a, b = t["entrada_ts"] - 30 * DIA, t["saida_ts"] - 30 * DIA
        outro = any(o is not t and o.get("token") == t["token"] and o.get("entrada_ts") and o["entrada_ts"] < b + DIA
                    and o["saida_ts"] > a - DIA for o in estado["trades"].values())
        x, y = (None, None) if outro else (MP.abertura_1m(t["sym"], a), MP.abertura_1m(t["sym"], b))
        c = AP.cesta(a, b) if x and y else None
        t["placebo_exc"] = None if c is None else -100 * (y / x - 1) - c


def escreve_ledger(estado, agora):
    tr = list(estado.get("trades", {}).values())
    fe = [t for t in tr if t["status"] == "fechado"]
    ab = [t for t in tr if t["status"] in ("aberto", "agendado")]
    L = ["# Registro em papel — vender o token no anúncio de competição de trading", "",
         "> Gerado por `monitor/competicao_paper.py`. **Nenhuma ordem é enviada.**",
         "> Regra congelada em 06/12/2026: vender o perpétuo do token na detecção do anúncio de competição",
         "> de trading da Binance e recomprar no fim da competição. Custo 0.18% e funding real; excesso sobre vender 20 majors.",
         "> **Regra escolhida depois de ver o dado** (descritivo do estudo 108); só vale o que for medido aqui.",
         f"> **Só reavaliar com {META} trades fechados.**", "",
         f"_Atualizado em {MP._h(agora)} (Brasília)._", "",
         f"**Trades fechados:** {len(fe)} de {META} ({100 * len(fe) // META}%)"]
    if fe:
        L.append(f"\n**Média por trade:** líquido {MP._media([t['liq'] for t in fe]):+.2f}% · "
                 f"excesso {MP._media([t['excesso'] for t in fe]):+.2f}% · "
                 f"líquido positivo em {sum(t['liq'] > 0 for t in fe)}/{len(fe)}")
        pl = [t for t in fe if t.get("placebo_exc") is not None]
        if pl:
            L.append(f"\n**Comparação com 30 dias antes (informativa, não decide):** excesso menos placebo "
                     f"{MP._media([t['excesso'] - t['placebo_exc'] for t in pl]):+.2f}% ({len(pl)} de {len(fe)} fechados têm placebo)")
    L += ["\n_Referência (estudo 108, descritivo, n=78): +6.7% líquido, +9.9% de excesso, mediana +5.5%._",
          "_Conferência de 21/12/2026 (`replay_competicao_placebo.py`, 50 dos 78 com placebo): excesso menos a mesma venda "
          "30 dias antes +16.2% [+0.4, +33.0], mas sem o pior placebo (BSB, −188%) +12.3% [−2.5, +27.6]. "
          "Na Bybit (estudo 158) a diferença não foi provada. Por isso a coluna Placebo abaixo; a regra e o critério não mudam._", ""]
    if ab:
        L += ["| Token | Status | Venda em | Preço | Recompra em |", "|---|---|---|---|---|"]
        L += [f"| {t['token']} | {t['status']} | {MP._h(t['entrada_ts'])} | {t.get('p_in', '—')} | {MP._h(t['saida_ts'])} |"
              for t in sorted(ab, key=lambda t: t["entrada_ts"])]
        L.append("")
    if fe:
        L += ["| Token | Venda | Bruto | Funding | Líquido | Excesso | Placebo −30d |", "|---|---|---|---|---|---|---|"]
        L += [f"| {t['token']} | {MP._h(t['entrada_ts'])} | {t['bruto']:+.2f}% | {t['funding']:+.3f}% | "
              f"{t['liq']:+.2f}% | {t['excesso']:+.2f}% | "
              f"{'—' if t.get('placebo_exc') is None else format(t['placebo_exc'], '+.2f') + '%'} |"
              for t in sorted(fe, key=lambda t: t["entrada_ts"], reverse=True)]
        L.append("")
    desc = [t for t in tr if t["status"] == "descartado"]
    if desc:
        L += [f"<details><summary>Descartados ({len(desc)})</summary>", ""]
        L += [f"- {t['titulo'][:70]} ({MP._h(t['release'])}): {t['motivo']}"
              for t in sorted(desc, key=lambda t: t["release"], reverse=True)]
        L += ["", "</details>", ""]
    if not tr:
        L += ["_Nenhum anúncio desde o início do registro "
              f"({MP._h(estado['iniciado']) if estado.get('iniciado') else '—'})._", ""]
    with open(LEDGER, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))


def notifica(abertos, fechados):
    linhas = [f"Vende {t['sym']} a {t['p_in']:g}; recompra {MP._h(t['saida_ts'])}" for t in abertos]
    linhas += [f"Fecha {t['sym']}: liq {t['liq']:+.2f}%, exc {t['excesso']:+.2f}%" for t in fechados]
    if linhas:
        import fetch_and_check as M
        M.send_ntfy("Competição (papel)", "\n".join(linhas))


def carrega():
    if os.path.exists(ESTADO):
        with open(ESTADO, encoding="utf-8") as f:
            return json.load(f)
    return {}


def salva(estado):
    with open(ESTADO, "w", encoding="utf-8", newline="\n") as f:
        json.dump(estado, f, indent=1, ensure_ascii=False)


def main(argv):
    agora = int(time.time() * 1000)
    estado = carrega()
    if "--simular" in argv:
        code = argv[argv.index("--simular") + 1]
        fp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_anuncios", "cat93.json")
        a = next(x for x in json.load(open(fp, encoding="utf-8")) if x["code"] == code)
        a = {"id": a["id"], "code": a["code"], "title": a["title"].strip(), "releaseDate": a["releaseDate"]}
        estado = {"iniciado": 1, "vistos": [], "trades": {}}
        abertos, fechados = processa(estado, a["releaseDate"] + 30 * MIN, [a])
        fechados += AP.fecha(estado, agora)
        placebo(estado, fechados)
    else:
        arts = anuncios()
        if arts is None:
            print("[competicao_paper] feed de anuncios inacessivel; so aberturas/fechamentos processados")
            abertos, fechados = abre(estado, agora), AP.fecha(estado, agora)
            placebo(estado, fechados)
        else:
            abertos, fechados = processa(estado, agora, arts)
        notifica(abertos, fechados)
    salva(estado)
    escreve_ledger(estado, agora)
    print(f"[competicao_paper] abertos agora: {len(abertos)} · fechados agora: {len(fechados)} · "
          f"total: {len(estado.get('trades', {}))}")


if __name__ == "__main__":
    main(sys.argv[1:])
