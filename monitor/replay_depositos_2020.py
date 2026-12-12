"""
Estudo 134 -- deposito anormal em corretoras, versao de giro menor, em 2020-2022.
PRE-REGISTRADO em 12/12/2026, antes de baixar qualquer deposito ou preco desse
periodo. Tentativa unica.

ORIGEM
Estudo 49 (repo ../exchange-inflows): sinal bruto na direcao prevista em 2023-24 e
2025-26, mas o giro semanal (~0.5%/semana) comeu o ganho. O registro do projeto
so permite uma variante de giro menor em dado nao visto: 2020-2022.

REGRA (igual a do estudo 49, com UMA mudanca)
- Sinal, toda segunda t: depositos em corretora de t-8 a t-2 divididos pela media
  semanal das 12 semanas anteriores.
- Elegivel: ERC-20 com perpetuo USDT-M na Binance (mapa.json), candle em t e em
  t-30, media >= 5 depositos por dia nos 30 dias ate t-2, base > 0; minimo de 6.
- Comprado no terco de MENOR sinal, vendido no de MAIOR, peso igual.
- MUDANCA: 4 carteiras escalonadas, cada uma mantida por 4 semanas (1/4 do
  capital cada), como no estudo 50.
- Custo 0.18% x giro / 2 mais funding real.

AMOSTRA E CRITERIO
- Entradas semanais de 06/01/2020 a 19/12/2022 (carteiras montadas desde
  16/12/2019). Nada desse periodo foi visto antes.
- PASSA se a media semanal liquida tiver IC 95% bootstrap em blocos > 0 (mesmo
  bloco do estudo 50). Menos de 100 semanas com carteira: SEM AMOSTRA.

DESCRITIVOS (nao decidem): bruto, por ano, pernas, correlacao de posto, e o
desenho semanal original do 49 no mesmo periodo.

VIESES DECLARADOS: a lista de carteiras de corretora e os contratos dos tokens
sao os de hoje (rotulos antigos podem faltar); poucos perpetuos existiam em 2020.

Uso (de dentro de monitor/):
    python replay_depositos_2020.py --baixar    # BigQuery (~174 GB da cota)
    python replay_depositos_2020.py
    python replay_depositos_2020.py --passeio 40
"""

import json
import os
import random
import sys
from datetime import date, datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
E = os.path.join(AQUI, "..", "..", "exchange-inflows")
sys.path.insert(0, E)
sys.path.insert(0, AQUI)
import estudo as E49  # noqa: E402
import estudo_rede as ER  # noqa: E402
from replay_deslistagem import _csv_zip, _get, _ms, funding, meses_disponiveis, VISION  # noqa: E402

DEPOSITOS = os.path.join(E, "cache", "diario_2020.json")
DIR_K = os.path.join(E, "cache", "klines1d_2020")
INI, FIM = "2019-09-01", "2023-01-01"
ER.PRIMEIRA_SELECAO = date(2019, 12, 16)
ER.TESTE = (date(2020, 1, 6), date(2022, 12, 19))
ER.DEV = ER.TESTE
ER.HOLD = 4
LIMITE_GB = 250


def baixar():
    from google.cloud import bigquery
    import cobertura as C
    sql = C.SQL.replace("block_timestamp >= '2023-01-01' AND block_timestamp < '2026-10-01'",
                        f"block_timestamp >= '{INI}' AND block_timestamp < '{FIM}'")
    assert INI in sql
    mapa = json.load(open(os.path.join(E, "mapa.json")))
    cex = list(json.load(open(os.path.join(E, "cex.json"))))
    tokens = sorted({v["contrato"] for v in mapa.values()})
    c = bigquery.Client(project=C.PROJETO)
    params = [bigquery.ArrayQueryParameter("tokens", "STRING", tokens),
              bigquery.ArrayQueryParameter("cex", "STRING", cex)]
    dry = c.query(sql, job_config=bigquery.QueryJobConfig(dry_run=True, use_query_cache=False,
                                                          query_parameters=params))
    gb = dry.total_bytes_processed / 1e9
    print(f"estimativa: {gb:.1f} GB")
    if gb > LIMITE_GB:
        return
    job = c.query(sql, job_config=bigquery.QueryJobConfig(query_parameters=params,
                                                          maximum_bytes_billed=int(LIMITE_GB * 1e9)))
    linhas = [{k: (v.isoformat() if hasattr(v, "isoformat") else v) for k, v in dict(r).items()}
              for r in job.result()]
    json.dump(linhas, open(DEPOSITOS, "w"))
    print(len(linhas), "linhas;", f"{job.total_bytes_billed / 1e9:.1f} GB cobrados da cota")


def klines_1d(sym):
    os.makedirs(DIR_K, exist_ok=True)
    f = os.path.join(DIR_K, sym + ".json")
    if os.path.exists(f):
        return json.load(open(f))
    out = {}
    for mes in meses_disponiveis("futures/um", sym):
        if mes < INI[:7] or mes >= FIM[:7]:
            continue
        raw = _get(f"{VISION}/futures/um/monthly/klines/{sym}/1d/{sym}-1d-{mes}.zip")
        for r in (_csv_zip(raw) if raw else []):
            d = datetime.fromtimestamp(_ms(r[0]) / 1000, timezone.utc).date().isoformat()
            out[d] = (float(r[1]), float(r[4]))
    json.dump(out, open(f, "w"))
    return out


def main(argv):
    if "--baixar" in argv:
        return baixar()
    from collections import defaultdict
    mapa = json.load(open(os.path.join(E, "mapa.json")))
    por_ct = defaultdict(list)
    for s, v in mapa.items():
        por_ct[v["contrato"]].append(s)
    dep = defaultdict(dict)
    for r in json.load(open(DEPOSITOS)):
        dep[r["token_address"]][r["dia"]] = (float(r["entrada"] or 0), r["n_entrada"])
    precos = {}
    for i, s in enumerate(sorted(mapa)):
        precos[s] = klines_1d(s)
        if i % 50 == 0:
            print(f"  precos {i}/{len(mapa)}", flush=True)
    print(f"perpetuos com preco no periodo: {sum(1 for v in precos.values() if v)}")

    # mesma selecao e carteira escalonada do estudo 50, com o sinal de deposito do 49
    def selecoes(rng=None):
        out, t = {}, ER.PRIMEIRA_SELECAO
        while t <= ER.TESTE[1]:
            itens = []
            for ct, syms in por_ct.items():
                dd = dep.get(ct, {})
                if E49.soma(dd, t - timedelta(days=31), t - timedelta(days=2), 1) / 30 < E49.MIN_DEP:
                    continue
                base = E49.soma(dd, t - timedelta(days=92), t - timedelta(days=9), 0) / 12
                if base <= 0:
                    continue
                sinal = E49.soma(dd, t - timedelta(days=8), t - timedelta(days=2), 0) / base
                for s in sorted(syms):
                    k = precos[s]
                    if t.isoformat() in k and (t - timedelta(days=30)).isoformat() in k:
                        itens.append((s, sinal))
                        break
            if len(itens) >= 6:
                if rng is not None:
                    sg = [x[1] for x in itens]
                    rng.shuffle(sg)
                    itens = [(x[0], y) for x, y in zip(itens, sg)]
                itens.sort(key=lambda x: x[1])
                n3 = len(itens) // 3
                # carteira() compra o primeiro grupo: aqui, o de MENOR sinal
                out[t] = ([x[0] for x in itens[:n3]], [x[0] for x in itens[-n3:]], dict(itens))
            t += timedelta(days=7)
        return out

    memo = {}

    def fund(s, w):
        if (s, w) not in memo:
            k = precos[s]
            memo[(s, w)] = funding(s, E49.ms(w), E49.ms(w + timedelta(days=7))) if w.isoformat() in k else 0.0
        return memo[(s, w)]

    if "--passeio" in argv:
        n = int(argv[argv.index("--passeio") + 1])
        falsos = 0
        for sem in range(n):
            res = ER.carteira(selecoes(random.Random(sem)), precos, fund)
            _, ic = ER.resumo(res, *ER.TESTE, random.Random(1000 + sem), None)
            falsos += ic[0] > 0
        print(f"passeio: {falsos}/{n} PASSA falso ({falsos / n * 100:.1f}%)")
        return

    sel = selecoes()
    ts = [t for t in sel if ER.TESTE[0] <= t <= ER.TESTE[1]]
    print(f"\n=== ESTUDO 134: DEPOSITO EM CORRETORA, GIRO MENOR, 2020-2022 ===")
    print(f"selecoes: {len(ts)} semanas; tokens por semana (media): {sum(len(sel[t][2]) for t in ts) / max(len(ts), 1):.0f}")
    res = ER.carteira(sel, precos, fund)
    rng = random.Random(42)
    m, ic = ER.resumo(res, *ER.TESTE, rng, "TESTE (decide)")
    for a in (2020, 2021, 2022):
        ER.resumo(res, max(date(a, 1, 1), ER.TESTE[0]), min(date(a, 12, 31), ER.TESTE[1]), rng, f"  {a}")
    pm, n, tt = ER.postos(sel, precos)["teste"]
    print(f"posto medio sinal x retorno 4 sem: {pm:+.3f} (n={n}, t={tt:.2f}; esperado negativo)")
    # descritivo: desenho semanal original do 49
    sems = []
    for w in E49.segundas(ER.TESTE[0], ER.TESTE[1]):
        it = []
        if w in sel:
            for s, sg in sel[w][2].items():
                k = precos[s]
                p1 = E49.preco_saida(k, w + timedelta(days=7))
                if p1:
                    it.append((s, sg, p1 / k[w.isoformat()][0] - 1, fund(s, w)))
        sems.append({"t": w, "itens": it})
    E49.BLOCO = 4
    E49.resumo(E49.carteira(sems), *ER.TESTE, random.Random(42), "descritivo: desenho SEMANAL do 49, 2020-22")
    if len(ts) < 100:
        print(f"\nVEREDITO 134: SEM AMOSTRA ({len(ts)} semanas)")
    else:
        print(f"\nVEREDITO 134: {'PASSA' if ic[0] > 0 else 'NAO PASSA'}")


if __name__ == "__main__":
    main(sys.argv[1:])
