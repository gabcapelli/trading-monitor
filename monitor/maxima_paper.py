"""
Registro em papel -- comprar a maxima historica depois de uma base de 30 dias e
segurar 14 dias (estudo 179). REGRA CONGELADA em 29/12/2026. Nenhuma ordem e enviada.

ORIGEM
------
Estudo 179 (pre-registrado, 2020-2026, 368 trades): liquido +9.80% IC95 [+3.34, +16.70],
excesso +6.72%, excesso - rompimento comum +8.96%. PASSA nos 4 criterios. Ressalvas:
mediana -3.08%, sem os 20 maiores trades a media cai para +0.55%, pior ponto mediano no
caminho de -19%. A repeticao no spot (182) confirmou pelo criterio, mas so por 2020-21.

REGRA (identica ao estudo)
--------------------------
- Universo: perpetuos USDT-M cripto da Binance em negociacao (underlyingType COIN), sem
  moedas de dolar/euro, sem indices, sem ouro (PAXG, XAUT) e so com nome em letras e
  numeros latinos (a lista do estudo ja era assim).
- Sinal no candle diario (UTC) do dia d: fechamento > maior fechamento de toda a historia
  (perpetuo + spot da Binance anterior a ele, se a escala bater), e essa maxima foi feita
  ha >= 30 dias. Perpetuo com >= 60 dias, volume medio dos 30 dias anteriores >= US$ 5
  milhoes/dia, e nenhum sinal da mesma moeda nos 14 dias anteriores.
- Entrada: COMPRA na abertura de d+1 (00:00 UTC, 21h de Brasilia). Saida: abertura de
  d+15 (14 dias depois). Sem stop, sem alvo, sem alavancagem.
- Todos os sinais entram, sem limite de posicoes: o ganho do estudo vem de poucos trades.
- Deslistada no meio: sai no ultimo fechamento.
- Sinal so vale se detectado ate a hora 24 depois do fechamento; dia perdido inteiro nao
  gera trade (mas atualiza as maximas).

MEDIDAS (% do nocional)
-----------------------
- `liq` (decide) = bruto pelos precos da regra - 0.5% - funding pago.
- `excesso` (decide) = bruto - media das 50 de maior volume no dia do sinal (sem o BTC e
  sem a propria), nas mesmas datas.
- `liq_real` = idem ao liquido, com os precos do minuto em que o script rodou (descritivo).

LEITURA (fixada antes do 1o trade)
----------------------------------
- 60 trades fechados (~1 ano no ritmo de 2024-26): media de `liq` ou de `excesso` <= 0
  ENCERRA. Se as duas forem positivas, segue. Nunca aprova aqui.
- 120 trades: APROVA se `liq` e `excesso` tiverem IC95 inteiro > 0 (bootstrap por semana
  de entrada). Senao, NAO CONFIRMADO.
Poder baixo: o desvio por trade e enorme. Mesmo com o efeito inteiro do estudo, 120 trades
confirmam em menos da metade das vezes.

Uso: sem argumento (o workflow horario chama assim).
  --semear      cria o estado a partir do cache local dos estudos (uma vez, no PC)
  --conferir    passa o historico inteiro por esta regra e compara com os sinais do 179
"""

import json
import os
import random
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import monitoring_paper as MP
import unlock_paper as U

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_TESTE = os.environ.get("MAXIMA_PAPER_DIR")
LEDGER = os.path.join(_TESTE or os.path.join(RAIZ, "claude"), "maxima-paper.md")
ESTADO = os.path.join(_TESTE or os.path.join(RAIZ, "monitor"), "maxima_paper_state.json")
SPOT = "https://data-api.binance.vision/api/v3/klines"

MIN, DIA = 60_000, 86_400_000
BASE, VIDA, HOLD, VOL_MIN, TOP, CUSTO = 30, 60, 14, 5e6, 50, 0.5
META, META_FIM = 60, 120
FORA = {"DEFIUSDT", "BTCDOMUSDT", "FOOTBALLUSDT", "BLUEBIRDUSDT", "ALLUSDT", "PAXGUSDT", "XAUTUSDT"}


# ---------------------------------------------------------------------------
# Regra (pura: a mesma funcao roda no papel e no --conferir)
# ---------------------------------------------------------------------------

def avanca(m, k):
    """Processa os candles fechados novos de uma moeda. k = {dia_ms: (fechamento, volume US$)}.
    m = {d0, mx, qd, livre, ult, v}. Devolve os dias com sinal."""
    sinais = []
    for d in sorted(x for x in k if x > m["ult"]):
        c = k[d][0]
        m["v"] = sum(k[x][1] for x in range(d - 30 * DIA, d, DIA) if x in k) / 30
        if (c > m["mx"] and d - m["qd"] >= BASE * DIA and d - m["d0"] >= VIDA * DIA and d - DIA in k
                and m["v"] >= VOL_MIN and d >= m["livre"]):
            sinais.append(d)
            m["livre"] = d + HOLD * DIA
        if c > m["mx"]:
            m["mx"], m["qd"] = c, d
        m["ult"] = d
    return sinais


def junta_spot(perp, spot, esc):
    """Fechamentos do spot anteriores ao perpetuo, na escala dele; {} se a escala nao bater."""
    comum = [d for d in sorted(perp)[:30] if d in spot]
    if not comum or not all(.9 < spot[d] * esc / perp[d][0] < 1.1 for d in comum):
        return {}
    ini = min(perp)
    return {d: c * esc for d, c in spot.items() if d < ini}


def nova(perp, antes):
    """Estado inicial de uma moeda, antes do primeiro candle do perpetuo."""
    m = {"d0": min(perp), "mx": 0, "qd": 0, "livre": 0, "ult": 0, "v": 0}
    for d in sorted(antes):
        if antes[d] > m["mx"]:
            m["mx"], m["qd"] = antes[d], d
    return m


# ---------------------------------------------------------------------------
# Binance
# ---------------------------------------------------------------------------

def _candles(url, hoje):
    r = U._json(url)
    return None if r is None else {int(x[0]): (float(x[4]), float(x[7])) for x in r if int(x[0]) < hoje and float(x[7]) > 0}


def perp_desde(sym, ini, hoje):
    """Candles diarios fechados desde `ini`. None se a fapi falhar."""
    out = {}
    while ini < hoje:
        n = min((hoje - ini) // DIA + 1, 1000)            # ate 99 candles pesa 1 na cota da Binance; 1000 pesa 5
        r = _candles(f"{U.FAPI}/klines?symbol={sym}&interval=1d&startTime={ini}&limit={n}", hoje)
        if r is None:
            return None
        out.update(r)
        if len(r) < 900:
            break
        ini = max(r) + DIA
    return out


def spot_todo(nome, hoje):
    out, fim = {}, hoje - 1
    while True:
        r = _candles(f"{SPOT}?symbol={nome}&interval=1d&endTime={fim}&limit=1000", hoje)
        if not r:
            return {d: v[0] for d, v in out.items()}
        out.update(r)
        if len(r) < 900:
            return {d: v[0] for d, v in out.items()}
        fim = min(r) - 1


def atualiza(args):
    """(sym, estado da moeda, sinais) ou (sym, None, []) se faltou dado."""
    sym, m, onboard, hoje = args
    if m is None:
        k = perp_desde(sym, onboard // DIA * DIA, hoje)
        if not k:
            return sym, None, []
        nome, esc = (sym[4:], 1000) if sym.startswith("1000") else (sym, 1)
        m = nova(k, junta_spot(k, spot_todo(nome, hoje), esc))
    else:
        m = dict(m)
        k = perp_desde(sym, m["ult"] - 31 * DIA, hoje)
        if k is None:
            return sym, None, []
    return sym, m, avanca(m, k)


def vivos():
    info = U._json(f"{U.FAPI}/exchangeInfo")
    if not info:
        return None
    return {s["symbol"]: int(s.get("onboardDate") or 0) for s in info["symbols"]
            if s.get("contractType") == "PERPETUAL" and s.get("quoteAsset") == "USDT" and s.get("status") == "TRADING"
            and s.get("underlyingType") == "COIN" and s["symbol"] not in FORA and re.fullmatch(r"[A-Z0-9]+USDT", s["symbol"]) and not re.search(r"USD|DAI|EUR", s["symbol"][:-4])}


def preco_dia(sym, ts, ultimo=False):
    """Abertura do dia; com `ultimo`, o ultimo fechamento antes dele (deslistada)."""
    if ultimo:
        r = U._json(f"{U.FAPI}/klines?symbol={sym}&interval=1d&endTime={ts - 1}&limit=1")
        return float(r[0][4]) if r else None
    r = U._json(f"{U.FAPI}/klines?symbol={sym}&interval=1d&startTime={ts}&limit=1")
    return float(r[0][1]) if r and int(r[0][0]) == ts and float(r[0][7]) > 0 else None


def funding(sym, t0, t1):
    r = U._json(f"{U.FAPI}/fundingRate?symbol={sym}&startTime={t0}&endTime={t1 - 1}&limit=1000")
    return 100 * sum(float(x["fundingRate"]) for x in r) if isinstance(r, list) else None


# ---------------------------------------------------------------------------
# Execucao
# ---------------------------------------------------------------------------

def processa(estado, agora):
    hoje, minuto, abertos, fechados = agora // DIA * DIA, agora // MIN * MIN, [], []
    ontem, moedas, trades = hoje - DIA, estado["moedas"], estado["trades"]
    viv = vivos() if estado.get("completo") != ontem else {}
    if viv is None:
        print("[maxima_paper] exchangeInfo inacessivel; tenta de novo na proxima hora")
        viv = {}
    falta = [(s, moedas.get(s), ob, hoje) for s, ob in viv.items()
             if ob < hoje and moedas.get(s, {}).get("ult", 0) < ontem]
    if falta:
        falhas = 0
        with ThreadPoolExecutor(8) as ex:
            for sym, m, sinais in ex.map(atualiza, falta):
                if m is None:
                    falhas += 1
                    continue
                moedas[sym] = m
                if ontem in sinais and ontem >= estado["inicio_dia"]:
                    trades.append({"sym": sym, "lado": 1, "status": "pendente", "entrada_ts": hoje, "saida_ts": hoje + HOLD * DIA})
        print(f"[maxima_paper] {len(falta) - falhas} moedas atualizadas, {falhas} falhas")
        # poucas falhas (moeda recem-suspensa) nao justificam refazer a cada hora depois das 06:00 UTC
        if falhas == 0 or (falhas <= 10 and agora - hoje > 6 * 60 * MIN):
            estado["completo"] = ontem
    for t in trades:
        if t["status"] != "pendente":
            continue
        if agora - t["entrada_ts"] >= DIA:
            t.update({"status": "descartado", "motivo": "sem preço de entrada em 24 h"})
            continue
        t["p_in"] = preco_dia(t["sym"], t["entrada_ts"])
        if t["p_in"] is None:
            continue
        d = t["entrada_ts"] - DIA
        rank = sorted(((m["v"], s) for s, m in moedas.items() if m["ult"] == d and d - m["d0"] >= VIDA * DIA and s != "BTCUSDT"), reverse=True)
        t.update({"status": "aberto", "p_in_real": MP.abertura_1m(t["sym"], minuto), "detectado": minuto,
                  "top": [s for v, s in rank[:TOP] if v > 0 and s != t["sym"]]})
        abertos.append(t)
    for t in trades:
        if t["status"] != "aberto" or agora < t["saida_ts"] + 2 * MIN:
            continue
        p = preco_dia(t["sym"], t["saida_ts"])
        if p is None and agora - t["saida_ts"] > DIA:
            p = preco_dia(t["sym"], t["saida_ts"], ultimo=True)
        f = funding(t["sym"], t["entrada_ts"], t["saida_ts"])
        if p is None or f is None:
            continue
        with ThreadPoolExecutor(8) as ex:
            pares = list(ex.map(lambda s: (preco_dia(s, t["entrada_ts"]), preco_dia(s, t["saida_ts"]) or preco_dia(s, t["saida_ts"], ultimo=True)), t["top"]))
        rs = [100 * (b / a - 1) for a, b in pares if a and b]
        if len(rs) < 15:
            continue                                      # fapi instavel: tenta de novo na proxima hora
        bruto = 100 * (p / t["p_in"] - 1)
        pr = MP.abertura_1m(t["sym"], minuto)
        t.update({"status": "fechado", "p_out": p, "bruto": bruto, "funding": -f, "liq": bruto - CUSTO - f,
                  "excesso": bruto - sum(rs) / len(rs), "n_top": len(rs)})
        if t.get("p_in_real") and pr:
            t["liq_real"] = 100 * (pr / t["p_in_real"] - 1) - CUSTO - f
        del t["top"]
        fechados.append(t)
    return abertos, fechados


def _ic(fe, chave):
    g = {}
    for t in fe:
        g.setdefault(t["entrada_ts"] // (7 * DIA), []).append(t[chave])
    gs, rnd, o = list(g.values()), random.Random(42), []
    for _ in range(5000):
        a = [gs[rnd.randrange(len(gs))] for _ in gs]
        o.append(sum(map(sum, a)) / sum(map(len, a)))
    o.sort()
    return o[125], o[4874]


def leitura(fe):
    if len(fe) < META:
        return f"Ainda sem leitura: a primeira é com {META} trades fechados."
    p = sorted(fe, key=lambda t: (t["saida_ts"], t["sym"]))
    if min(MP._media([t[c] for t in p[:META]]) for c in ("liq", "excesso")) <= 0:
        return f"**ENCERRAR:** líquido ou excesso médio ≤ 0 nos primeiros {META} trades."
    if len(p) < META_FIM:
        return f"Passou da primeira leitura ({META} trades). A decisão é com {META_FIM}."
    ics = [_ic(p[:META_FIM], c) for c in ("liq", "excesso")]
    return ("**APROVA**" if all(a > 0 for a, _ in ics) else "**NÃO CONFIRMADO**") + \
        f" com {META_FIM} trades: IC95 do líquido [{ics[0][0]:+.2f}, {ics[0][1]:+.2f}], do excesso [{ics[1][0]:+.2f}, {ics[1][1]:+.2f}]."


def escreve_ledger(estado, agora):
    tr = estado["trades"]
    fe = [t for t in tr if t["status"] == "fechado"]
    ab = [t for t in tr if t["status"] in ("aberto", "pendente")]
    L = ["# Registro em papel — comprar a máxima histórica depois de uma base", "",
         "> Gerado por `monitor/maxima_paper.py`. **Nenhuma ordem é enviada.**",
         "> Regra congelada em 29/12/2026 (estudo 179): quando o fechamento diário supera o maior fechamento da história",
         "> na Binance, feito há 30 dias ou mais, compra o perpétuo na abertura do dia seguinte e vende 14 dias depois.",
         "> Sem stop e **sem alavancagem**. Custo de 0,5% e funding real.",
         f"> **Leitura:** com {META} trades, líquido ou excesso médio ≤ 0 encerra; com {META_FIM}, aprova só com os dois IC95 acima de zero.", "",
         f"_Atualizado em {MP._h(agora)} (Brasília). {len(estado['moedas'])} moedas acompanhadas._", "",
         f"**Trades fechados:** {len(fe)} de {META} ({100 * len(fe) // META}%). {leitura(fe)}"]
    if fe:
        xs, real = sorted(t["liq"] for t in fe), [t["liq_real"] for t in fe if "liq_real" in t]
        L.append(f"\n**Média por trade:** líquido {MP._media(xs):+.2f}% · excesso {MP._media([t['excesso'] for t in fe]):+.2f}% · "
                 f"mediana {xs[len(xs) // 2]:+.2f}% · positivos {sum(x > 0 for x in xs)}/{len(xs)}"
                 + (f" · com o preço alcançável {MP._media(real):+.2f}%" if real else ""))
    L += ["\n_Referência (estudo 179, n=368): +9.80% líquido, +6.72% de excesso, mediana −3.08%, 47% positivos. "
          "O ganho vem de poucos trades: muitas perdas seguidas são esperadas._", ""]
    if ab:
        L += ["## Abertos", "", "| Moeda | Compra em | Preço | Venda em |", "|---|---|---|---|"]
        L += [f"| {t['sym'][:-4]} | {MP._h(t['entrada_ts'])} | {t.get('p_in') or '—'} | {MP._h(t['saida_ts'])} |" for t in sorted(ab, key=lambda t: t["saida_ts"])]
        L.append("")
    if fe:
        L += ["## Fechados (mais recentes primeiro)", "", "| Moeda | Compra | Bruto | Funding | Líquido | Excesso | Preço alcançável |", "|---|---|---|---|---|---|---|"]
        L += [f"| {t['sym'][:-4]} | {MP._h(t['entrada_ts'])} | {t['bruto']:+.2f}% | {t['funding']:+.3f}% | {t['liq']:+.2f}% | {t['excesso']:+.2f}% | "
              f"{format(t['liq_real'], '+.2f') + '%' if 'liq_real' in t else '—'} |" for t in sorted(fe, key=lambda t: t["entrada_ts"], reverse=True)]
        L.append("")
    desc = [t for t in tr if t["status"] == "descartado"]
    if desc:
        L += ["**Descartados:** " + "; ".join(f"{t['sym'][:-4]} ({MP._h(t['entrada_ts'])}): {t['motivo']}" for t in desc), ""]
    if not tr:
        L += ["_Nenhum sinal desde o início do registro._", ""]
    with open(LEDGER, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))


def notifica(abertos, fechados):
    linhas = [f"Compra {t['sym'][:-4]} a {t['p_in']:g}; vende {MP._h(t['saida_ts'])}" for t in abertos]
    linhas += [f"Fecha {t['sym'][:-4]}: liq {t['liq']:+.2f}%, exc {t['excesso']:+.2f}%" for t in fechados]
    if linhas:
        import fetch_and_check as M
        M.send_ntfy("Máxima histórica (papel)", "\n".join(linhas))


def salva(estado):
    """Uma moeda por linha, para o diff do commit ser legivel."""
    j = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
    corpo = {k: v for k, v in estado.items() if k not in ("moedas", "trades")}
    txt = j(corpo)[:-1] + ',\n"trades":[' + ",".join("\n" + j(t) for t in estado["trades"]) + '],\n"moedas":{' + \
        ",".join(f"\n{j(s)}:{j(m)}" for s, m in sorted(estado["moedas"].items())) + "}}\n"
    json.loads(txt)
    with open(ESTADO, "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)


# ---------------------------------------------------------------------------
# So no PC: dados dos estudos
# ---------------------------------------------------------------------------

def _do_cache():
    """{sym: (estado final em 30/11/2026, sinais)} pela regra acima, sobre o cache dos estudos."""
    import dados_diarios as DD
    import replay_maxima_forca as R
    spot = set(DD.spot_usdt())
    R.carregar()
    out = {}
    for s, k in R.K.items():
        perp = {d: (v[1], v[2]) for d, v in k.items()}
        nome, esc = (s[4:], 1000) if s.startswith("1000") else (s, 1)
        sp = {d: v[1] for d, v in DD.ler("spot", nome, R.ATE).items()} if nome in spot else {}
        m = nova(perp, junta_spot(perp, sp, esc))
        out[s] = (m, avanca(m, perp))
    return out, R


def conferir():
    out, R = _do_cache()
    est = {(e["s"], e["d"]) for e in R.ev179()[0]}
    pap = {(s, d) for s, (_, ds) in out.items() for d in ds if d + 15 * DIA <= R.T1}
    print(f"estudo {len(est)} | papel {len(pap)} | iguais {len(est & pap)} | so estudo {sorted(est - pap)[:5]} | so papel {sorted(pap - est)[:5]}")


def semear(agora):
    if os.path.exists(ESTADO):
        sys.exit("estado ja existe; nao sobrescrevo")
    viv = vivos()
    out, _ = _do_cache()
    salva({"iniciado": agora, "inicio_dia": agora // DIA * DIA, "completo": 0, "trades": [],
           "moedas": {s: m for s, (m, _) in out.items() if s in viv}})


def main(argv):
    agora = int(time.time() * 1000)
    if "--conferir" in argv:
        return conferir()
    if "--semear" in argv:
        return semear(agora)
    with open(ESTADO, encoding="utf-8") as f:
        estado = json.load(f)
    abertos, fechados = processa(estado, agora)
    salva(estado)                                         # antes do aviso: falha no ntfy nao duplica trade
    escreve_ledger(estado, agora)
    if not _TESTE:
        notifica(abertos, fechados)
    print(f"[maxima_paper] abertos agora: {len(abertos)} · fechados agora: {len(fechados)} · total: {len(estado['trades'])}")


if __name__ == "__main__":
    main(sys.argv[1:])
