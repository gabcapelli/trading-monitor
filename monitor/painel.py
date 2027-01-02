"""
Painel do repositorio: reescreve o README.md da raiz com o resumo de cada
estrategia, para ler direto no app do GitHub. Le os arquivos que os outros
scripts ja gravam (banco do diario e estados JSON); a unica chamada de API e um
ticker/24hr da fapi (via proxy) para marcar os abertos a mercado -- se falhar,
o painel sai igual, so sem o preco atual. So biblioteca padrao do Python.

Rode sem argumento (o workflow horario chama assim, depois dos registros).
"""

import json
import os
import sqlite3
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import fetch_and_check as M
import unlock_paper as U

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(RAIZ, "README.md")
DB = os.path.join(RAIZ, "claude", "trade_journal.db")
BRT = timezone(timedelta(hours=-3))
RECENTE_H = 24          # candidato mais velho que isso ja passou do ponto de entrada


def _json(nome):
    p = os.path.join(RAIZ, "monitor", nome)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def _data(dia):
    return (datetime(1970, 1, 1) + timedelta(days=dia)).strftime("%d/%m")


def _pct(x):
    return f"{100 * x:+.2f}%"


def diario(agora):
    """Setup A/B: gate dos 30 (resultado_r) e candidatos esperando o Gabriel."""
    c = sqlite3.connect(DB)
    fech = [r[0] for r in c.execute("SELECT resultado_r FROM trades WHERE status = 'entrado' "
                                    "AND conta_para_validacao = 1 AND resultado_r IS NOT NULL")]
    abertos = c.execute("SELECT COUNT(*) FROM trades WHERE status = 'entrado' AND resultado_r IS NULL").fetchone()[0]
    cand = c.execute("SELECT id, criado_em, par, setup, direcao, rr_sugerido FROM trades "
                     "WHERE status = 'candidato' ORDER BY id").fetchall()
    c.close()
    limite = (agora - timedelta(hours=RECENTE_H)).strftime("%Y-%m-%d %H:%M")
    recentes = [x for x in cand if x[1] >= limite]
    return fech, abertos, cand, recentes


def precos():
    """Preco atual de todos os perpetuos numa chamada so; {} se a fapi/proxy falhar.
    ticker/24hr (e nao ticker/price) porque e o que o proxy-vercel ja libera."""
    r = U._json(f"{U.FAPI}/ticker/24hr") or []
    return {x["symbol"]: float(x["lastPrice"]) for x in r if isinstance(x, dict) and "lastPrice" in x}


def _hm(ms):
    return datetime.fromtimestamp(ms / 1000, BRT).strftime("%d/%m %H:%M")


def hoje_e_abertos(hoje, un, nv, mt, ct, sb_est, px, lp=(), vm=(), ad=(), cp=(), fo=(), mh=()):
    """Linhas de 'Hoje' (o que abriu/fechou desde as 21h de Brasilia = dia UTC) e
    'Abertos agora' (cada posicao aberta a preco de mercado, bruto)."""
    dia_ms = lambda ms: ms // 86_400_000
    curto = lambda s: s.replace("USDT", "")
    ev = []
    for t in un:
        if t["status"] == "aberto" and t["entrada"] == hoje:
            ev.append(f"Desbloqueio: vendeu {curto(t['par'])} a {t['px_in']:g} (desbloqueio {_data(t['t0'])})")
        if t["status"] == "fechado" and t["t0"] == hoje:
            ev.append(f"Desbloqueio: recomprou {curto(t['par'])}: puro {_pct(t['puro'])}, com hedge {_pct(t['hedge'])}"
                      if "hedge" in t else f"Desbloqueio: recomprou {curto(t['par'])} (funding pendente)")
    for t in nv:
        if t["status"] == "aberto" and t["entrada"] == hoje:
            ev.append(f"Perpétuo novo: vendeu {curto(t['par'])} a {t['px_in']:g} (stop {t['stop_px']:g})")
        if t["status"] == "fechado" and t.get("dia_saida_stop") == hoje:
            ev.append(f"Perpétuo novo: recomprou {curto(t['par'])}: com stop {_pct(t['com_stop'])}")
    for nome, ts in (("Monitoring Tag", mt), ("Launchpool", lp), ("Airdrop", ad), ("Competição", cp), ("Máxima histórica", mh)):   # Rompimento 48h encerrado em 30/10/2026
        for t in ts:
            if t["status"] in ("aberto", "fechado") and dia_ms(t["entrada_ts"]) == hoje:
                lado = "comprou" if t.get("lado", -1) > 0 else "vendeu"
                ev.append(f"{nome}: {lado} {curto(t['sym'])} a {t['p_in']:g} ({_hm(t['entrada_ts'])})")
            if t["status"] == "fechado" and dia_ms(t["saida_ts"]) == hoje:
                ev.append(f"{nome}: fechou {curto(t['sym'])}: líquido {t['liq']:+.2f}%")

    br = lambda iso: f"{iso[8:]}/{iso[5:7]}"
    dia_br = _data(hoje)
    for t in vm:
        if br(t["compra"]) == dia_br and t["status"] in ("aguardando", "aberto"):
            ev.append("Virada do mês: comprar WIN no fechamento de hoje")
        if br(t["venda"]) == dia_br and t["status"] in ("aberto", "fechado"):
            ev.append("Virada do mês: vender WIN no fechamento de hoje")
    for t in fo:
        if br(t["venda"]) == dia_br and t["status"] in ("aguardando", "aberto"):
            ev.append(f"Follow-on B3: vender {t['ticker']} no fechamento de hoje")
        if br(t["recompra"]) == dia_br and t["status"] in ("aberto", "fechado"):
            ev.append(f"Follow-on B3: recomprar {t['ticker']} no fechamento de hoje")

    linhas = []          # (estrategia, ativo, desde, entrada, retorno bruto ou None, obs)
    for t in vm:
        if t["status"] == "aberto":
            linhas.append(("Virada do mês", "Ibovespa", br(t["compra"]), t["p_in"], None, f"saída {br(t['venda'])}"))
    for t in fo:
        if t["status"] == "aberto":
            linhas.append(("Follow-on B3", t["ticker"], br(t["venda"]), t["p_in"], None, f"vendido; recompra {br(t['recompra'])}"))
    ret = lambda sym, p0, lado: (lado * (px[sym] / p0 - 1)) if sym in px and p0 else None
    for t in un:
        if t["status"] != "aberto":
            continue
        r = ret(t["par"], t["px_in"], -1)
        rc = [px[s] / p0 - 1 for s, p0 in t["cesta_in"].items() if s in px and p0]
        obs = f"com hedge {_pct(r + sum(rc) / len(rc))}; " if r is not None and rc else ""
        linhas.append(("Desbloqueio", t["par"], _data(t["entrada"]), t["px_in"], r,
                       obs + f"recompra {_data(t['t0'])}"))
    for t in nv:
        if t["status"] == "aberto":
            linhas.append(("Perpétuo novo", t["par"], _data(t["entrada"]), t["px_in"], ret(t["par"], t["px_in"], -1),
                           f"stop {t['stop_px']:g}; saída {_data(t['entrada'] + 30)}"))
    for nome, ts in (("Monitoring Tag", mt), ("Launchpool", lp), ("Airdrop", ad), ("Competição", cp), ("Máxima histórica", mh)):   # Rompimento 48h encerrado em 30/10/2026
        for t in ts:
            if t["status"] == "aberto":
                lado = t.get("lado", -1)
                linhas.append((nome, t["sym"], _hm(t["entrada_ts"]), t["p_in"], ret(t["sym"], t["p_in"], lado),
                               f"{'comprado' if lado > 0 else 'vendido'}; saída {_hm(t['saida_ts'])}"))

    L = ["", "## Hoje", "", "<sub>Desde o fechamento das 21h (Brasília).</sub>", ""]
    L += [f"- {e}" for e in ev] if ev else ["_Nada abriu nem fechou._"]
    if linhas:
        L += ["", "## Abertos agora", "", "| Estratégia | Ativo | Desde | Entrada | Agora | Resultado | Obs. |",
              "|---|---|---|---|---|---|---|"]
        for est, sym, desde, p0, r, obs in sorted(linhas, key=lambda x: (x[0], -(x[4] or 0))):
            agora_px = f"{px[sym]:g}" if sym in px else "—"
            res = "—" if r is None else (f"**{_pct(r)}**" if abs(r) >= 0.10 else _pct(r))
            L.append(f"| {est} | {curto(sym)} | {desde} | {'—' if p0 is None else f'{p0:g}'} | "
                     f"{agora_px} | {res} | {obs} |")
        L += ["", "<sub>Resultado a preço de mercado, bruto (sem custo nem funding), já no lado da posição: "
                  "positivo = a favor. Em negrito, movimentos de 10% ou mais. Com hedge = venda + cesta dos majors.</sub>"
              if px else "<sub>Sem preço atual: a fapi/proxy não respondeu nesta execução.</sub>"]
    return L


def main():
    agora = datetime.now(BRT)
    fech, ab_d, cand, recentes = diario(agora)
    un = _json("unlock_paper_state.json").get("trades", {}).values()
    un_ab = [t for t in un if t["status"] == "aberto"]
    un_fe = [t for t in un if t["status"] == "fechado"]
    nv = _json("novos_paper_state.json").get("trades", {}).values()
    nv_ab = [t for t in nv if t["status"] == "aberto"]
    nv_fe = [t for t in nv if t["status"] == "fechado"]
    mt = [t for t in _json("monitoring_paper_state.json").get("trades", {}).values() if t["braco"] == "principal"]
    mt_ab = [t for t in mt if t["status"] == "aberto"]
    mt_fe = [t for t in mt if t["status"] == "fechado"]
    lp = list(_json("launchpool_paper_state.json").get("trades", {}).values())
    lp_ab = [t for t in lp if t["status"] == "aberto"]
    lp_fe = [t for t in lp if t["status"] == "fechado"]
    m_lp = (sum(t["liq"] for t in lp_fe) / len(lp_fe)) if lp_fe else None
    ad = list(_json("airdrop_paper_state.json").get("trades", {}).values())
    ad_ab = [t for t in ad if t["status"] == "aberto"]
    ad_fe = [t for t in ad if t["status"] == "fechado"]
    m_ad = (sum(t["liq"] for t in ad_fe) / len(ad_fe)) if ad_fe else None
    cp = list(_json("competicao_paper_state.json").get("trades", {}).values())
    cp_ab = [t for t in cp if t["status"] == "aberto"]
    cp_fe = [t for t in cp if t["status"] == "fechado"]
    m_cp = (sum(t["liq"] for t in cp_fe) / len(cp_fe)) if cp_fe else None
    mh = list(_json("maxima_paper_state.json").get("trades", []))
    mh_ab = [t for t in mh if t["status"] == "aberto"]
    mh_fe = [t for t in mh if t["status"] == "fechado"]
    m_mh = (sum(t["liq"] for t in mh_fe) / len(mh_fe)) if mh_fe else None
    vm = list(_json("virada_mes_paper_state.json").get("trades", {}).values())
    vm_ab = [t for t in vm if t["status"] == "aberto"]
    vm_fe = [t for t in vm if t["status"] == "fechado"]
    m_vm = (sum(t["liq"] for t in vm_fe) / len(vm_fe)) if vm_fe else None
    fo = list(_json("followon_paper_state.json").get("trades", {}).values())
    fo_ab = [t for t in fo if t["status"] == "aberto"]
    fo_fe = [t for t in fo if t["status"] == "fechado"]
    m_fo = (sum(t["liq"] for t in fo_fe) / len(fo_fe)) if fo_fe else None
    ct = _json("continuacao_paper_state.json").get("trades", [])
    ct_ab = [t for t in ct if t["status"] == "aberto"]
    ct_fe = [t for t in ct if t["status"] == "fechado"]
    sb_est = _json("sabado_paper_state.json")
    sab = sb_est.get("sabados", [])

    media = lambda xs: sum(xs) / len(xs) if xs else None
    m_d, m_un, m_nv, m_sb = (media(fech), media([t["hedge"] for t in un_fe if "hedge" in t]),
                             media([t["com_stop"] for t in nv_fe]), media([s["principal"] for s in sab]))
    m_mt = media([t["liq"] for t in mt_fe])
    m_ct = media([t["liq"] for t in ct_fe])

    L = ["# Painel de estratégias", "",
         f"_Atualizado em {agora:%d/%m %H:%M} (Brasília), a cada hora. Tudo em papel: nenhuma ordem é enviada._", ""]

    L += ["## Precisa de você", ""]
    saude = _json("saude_fontes.json")
    fapi = saude.get("fapi", {})
    cms = saude.get("cms", {})
    fapi_fora = bool(fapi) and not fapi.get("ok", True) and fapi.get("falhas", 0) >= 2
    cms_fora = bool(cms) and not cms.get("ok", True) and cms.get("falhas", 0) >= 2
    if fapi_fora:
        L += [f"- **Proxy da fapi fora** desde {fapi.get('desde')} ({fapi.get('erro')}): registros em papel "
              "com tipo e funding pendentes até voltar. Ver `proxy-vercel/`.", ""]
    if cms_fora:
        L += [f"- **Feed de anúncios (/cms) fora** desde {cms.get('desde')} ({cms.get('erro')}): "
              "Monitoring Tag, Launchpool, Airdrop e Competição sem novos anúncios até voltar.", ""]
    if recentes:
        L += [f"- **#{i}** {par.replace('/USDT', '')} Setup {st}, {dr}, R:R {rr:.2f} ({dt[8:10]}/{dt[5:7]} {dt[11:]})"
              for i, dt, par, st, dr, rr in recentes]
        L.append(f"- → marcar status e checks em [sinais.md](claude/sinais.md)")
    elif not fapi_fora and not cms_fora:
        L.append("_Nada pendente._")
    antigos = len(cand) - len(recentes)
    if antigos:
        L += ["", f"<sub>{antigos} candidato(s) mais antigo(s) seguem sem decisão em sinais.md.</sub>"]

    L += ["", "## Estratégias", "",
          "| Estratégia | Abertos | Fechados | Média |", "|---|---|---|---|",
          f"| [Desbloqueio](claude/unlock-paper.md) | {len(un_ab)} | {len(un_fe)}/150 | "
          f"{'—' if m_un is None else _pct(m_un)} |",
          f"| [Perpétuo novo](claude/novos-paper.md) · encerrado em 02/01/2027 | — | {len(nv_fe)} | "
          f"{'—' if m_nv is None else _pct(m_nv)} |",
          f"| [Rompimento 48h](claude/continuacao-paper.md) · encerrado em 30/10/2026 | — | {len(ct_fe)} | "
          f"{'—' if m_ct is None else _pct(m_ct / 100)} |",
          f"| [Monitoring Tag](claude/monitoring-paper.md) | {len(mt_ab)} | {len({t['anuncio_id'] for t in mt_fe})}/24 | "
          f"{'—' if m_mt is None else _pct(m_mt / 100)} |",
          f"| [Launchpool](claude/launchpool-paper.md) | {len(lp_ab)} | {len(lp_fe)}/20 | "
          f"{'—' if m_lp is None else _pct(m_lp / 100)} |",
          f"| [Airdrop / token novo](claude/airdrop-paper.md) | {len(ad_ab)} | {len(ad_fe)}/30 | "
          f"{'—' if m_ad is None else _pct(m_ad / 100)} |",
          f"| [Competição de trading](claude/competicao-paper.md) | {len(cp_ab)} | {len(cp_fe)}/30 | "
          f"{'—' if m_cp is None else _pct(m_cp / 100)} |",
          f"| [Máxima histórica](claude/maxima-paper.md) | {len(mh_ab)} | {len(mh_fe)}/60 | "
          f"{'—' if m_mh is None else _pct(m_mh / 100)} |",
          f"| [Virada do mês](claude/virada-mes-paper.md) | {len(vm_ab)} | {len(vm_fe)}/24 | "
          f"{'—' if m_vm is None else _pct(m_vm / 100)} |",
          f"| [Follow-on B3](claude/followon-paper.md) | {len(fo_ab)} | {len(fo_fe)}/30 | "
          f"{'—' if m_fo is None else _pct(m_fo / 100)} |",
          f"| [Sábado](claude/sabado-paper.md) · encerrado em 12/12/2026 | — | {len(sab)} | {'—' if m_sb is None else _pct(m_sb)} |",
          (f"| [Setup A/B](claude/estudos-avulsos.md#setups-ab--encerrado-em-25092026) · encerrado | — | {len(fech)} | "
           f"{'—' if m_d is None else f'{m_d:+.2f}R'} |" if M.SETUP_AB_ENCERRADO else
           f"| [Setup A/B](claude/sinais.md) | {ab_d}/2 | {len(fech)} (meta 30) | "
           f"{'—' if m_d is None else f'{m_d:+.2f}R'} |"),
          "",
          "<sub>Média: Setup A/B em R por trade; desbloqueio com hedge; perpétuo novo com stop; "
          "Monitoring Tag, Launchpool, Airdrop, Competição e Máxima histórica líquidos (Monitoring Tag fechado em anúncios); virada do mês líquida do CDI; follow-on B3 líquido (com BTC real); sábado por fim de semana. Fechados = amostra atual / amostra mínima para reavaliar.</sub>"]

    hoje = int(agora.timestamp()) // 86400
    L += hoje_e_abertos(hoje, list(un), list(nv), mt, ct, sb_est, precos(), lp, vm, ad, cp, fo, mh)

    prox = []            # (dia, texto), os mais proximos primeiro
    for d in sorted({t["t0"] for t in un_ab}):
        prox.append((d, f"Desbloqueio: recompra de {', '.join(sorted(t['par'][:-4] for t in un_ab if t['t0'] == d))}"))
    cal = _json("unlock_paper_state.json").get("calendario", {})
    hoje = int(agora.timestamp()) // 86400
    ja = {f"{t['par']}|{t['t0']}" for t in un}
    fut = sorted((c["t0"] - U.ANTES, c["par"][:-4]) for k, c in cal.items()
                 if k not in ja and c["t0"] - U.ANTES > hoje and c["frac"] >= U.FRAC_INS)
    if fut:
        prox.append((fut[0][0], f"Desbloqueio: venda prevista de {', '.join(p for d, p in fut if d == fut[0][0])}"))
    prox += [(t["entrada"] + 30, f"Perpétuo novo: saída de {t['par'][:-4]} (stop {t['stop_px']:g})") for t in nv_ab]
    epoca = lambda iso: (datetime.fromisoformat(iso) - datetime(1970, 1, 1)).days
    prox += [(epoca(t["compra"]), "Virada do mês: comprar WIN no fechamento") for t in vm
             if t["status"] == "aguardando" and epoca(t["compra"]) > hoje]
    prox += [(epoca(t["venda"]), "Virada do mês: vender WIN no fechamento") for t in vm_ab]
    prox += [(epoca(t["venda"]), f"Follow-on B3: vender {t['ticker']} no fechamento") for t in fo
             if t["status"] == "aguardando" and epoca(t["venda"]) > hoje]
    prox += [(epoca(t["recompra"]), f"Follow-on B3: recomprar {t['ticker']} no fechamento") for t in fo_ab]
    for nome, ts in (("Monitoring Tag", mt_ab), ("Launchpool", lp_ab), ("Airdrop", ad_ab), ("Competição", cp_ab), ("Máxima histórica", mh_ab)):
        for t in ts:
            prox.append((t["saida_ts"] // 86_400_000, f"{nome}: saída de {t['sym'][:-4]} ({_hm(t['saida_ts'])})"))
    prox = [f"- {_data(d)} · {txt}" for d, txt in sorted(prox)[:4]]
    if prox:
        L += ["", "## Próximos eventos", ""] + prox

    L += ["", "## Outros", "",
          "- [Situação dos 10 pares agora](claude/status-simulacao.md) · [calibração mecânica](claude/calibracao.md)",
          "- [Estudos encerrados](claude/estudos-avulsos.md) · [auditoria v6](claude/auditoria-v6.md)",
          "- [Como o monitor funciona](monitor/README.md) · [contexto do projeto](CLAUDE.md)", ""]
    open(README, "w", encoding="utf-8", newline="\n").write("\n".join(L))


if __name__ == "__main__":
    main()
