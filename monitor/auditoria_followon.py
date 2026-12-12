"""
Auditoria do estudo 126 (follow-on): referencia alternativa, deriva, outliers, precos sem ajuste e status.
Descritiva; nao muda a regra. Rode de dentro de monitor/, depois de replay_followon_b3.py e de
replay_b3_frequente.py --extrair.
"""
import sys, json, csv, io, re, zipfile, bisect
from collections import Counter, defaultdict
from datetime import date
sys.path.insert(0, ".")
import replay_b3_diario as B, replay_b3_frequente as F

T = json.load(open("cache_b3/estudo121_trades.json", encoding="utf-8"))
ac, _ = F.carregar_acoes()
cal = sorted({d for a in ac.values() for d in a["d"]})
F.N_UNI = 100
uni = F.universos(ac, cal)
S = json.load(open("cache_b3/cotahist_followon.json", encoding="utf-8"))

def janela(t, ini, fim):
    """(vendido acao, excesso vs universo) entre os fechamentos idx0+ini e idx0+fim, precos ajustados por split."""
    a = ac[t["ticker"]]
    i0 = bisect.bisect_left(cal, t["t0"])
    if i0 + fim >= len(cal) or i0 + ini < 60: return None
    d0, d1 = cal[i0 + ini], cal[i0 + fim]
    if d0 not in a["i"] or d1 not in a["i"]: return None
    r = a["c"][a["i"][d1]] / a["c"][a["i"][d0]] - 1
    us = [F.preco(ac[u], d1, "c") / ac[u]["c"][ac[u]["i"][d0]] - 1 for u in uni[cal[i0 - 1]] if d0 in ac[u]["i"] and u[:4] != t["ticker"][:4]]
    return -100 * r, 100 * (sum(us) / len(us) - r), d0, d1

def rel(rot, pares):
    g = defaultdict(list)
    for d, v in pares: g[d[:7]].append(v)
    r = B.boot([g[k] for k in sorted(g)])
    print(f"  {rot:<52}{B.fmt(r)}")

print("== 1. Referencia: universo das 100 liquidas (igual peso) no lugar do Ibovespa; bootstrap por mes ==")
for rot, ini, fim in (("evento idx0+1 -> idx0+11", 1, 11), ("antes: idx0-30 -> idx0-20", -30, -20),
                      ("depois: idx0+31 -> idx0+41", 31, 41), ("depois: idx0+51 -> idx0+61", 51, 61),
                      ("depois: idx0+71 -> idx0+81", 71, 81)):
    xs = [(t, janela(t, ini, fim)) for t in T]
    xs = [(t, x) for t, x in xs if x]
    rel(rot + " | excesso", [(t["t0"], x[1]) for t, x in xs])
    rel(rot + " | vendido, sem custo", [(t["t0"], x[0]) for t, x in xs])

ev = [(t, janela(t, 1, 11)) for t in T]
ev = [(t, x) for t, x in ev if x]
print("== 2. Por periodo, excesso contra o universo ==")
for rot, f in (("2010-2018", lambda a: a <= 2018), ("2019-2022", lambda a: 2019 <= a <= 2022), ("2023-2026", lambda a: a >= 2023)):
    rel(rot, [(t["t0"], x[1]) for t, x in ev if f(t["ano"])])
print("  eventos por ano:", dict(sorted(Counter(t["ano"] for t, _ in ev).items())))
s = sorted(ev, key=lambda z: -z[1][1])
for k in (3, 5, 10):
    rel(f"sem os {k} maiores", [(t["t0"], x[1]) for t, x in s[k:]])
rel("sem os 10 maiores e 10 menores", [(t["t0"], x[1]) for t, x in s[10:-10]])

print("== 3. Precos sem ajuste nas 168 janelas (COTAHIST bruto) ==")
dismes, saltos = 0, []
for t in T:
    a = S[t["ticker"]]; i0 = bisect.bisect_left(cal, t["t0"])
    ds = [d for d in cal[i0 + 1:i0 + 12] if d in a]
    if len({a[d][4] for d in ds}) > 1: dismes += 1
    for p, q in zip(ds, ds[1:]):
        r = a[q][1] / a[p][1] - 1
        if abs(r) > 0.25: saltos.append((t["ticker"], q, round(100 * r), a[p][4] != a[q][4]))
print("  janelas com mudanca de DISMES:", dismes, "| saltos diarios > 25% (ticker, data, %, dismes mudou):", saltos)

print("== 4. Status dos pedidos RCVM 160 ==")
z = zipfile.ZipFile("cache_b3/oferta_distribuicao.zip")
rows = [r for r in csv.DictReader(io.TextIOWrapper(z.open("oferta_resolucao_160.csv"), encoding="latin-1"), delimiter=";")
        if (r.get("Valor_Mobiliario") or "").upper().startswith(("A", "CERT")) and r.get("Oferta_inicial") != "S"
        and (r.get("Valor_Mobiliario") or "").upper() in ("AÇÕES", "ACOES", "CERTIFICADO DE DEPÓSITO DE AÇÕES (UNIT)")]
print("  todos:", Counter(r["Status_Requerimento"] for r in rows))
por = defaultdict(list)
for t, x in ev:
    if t["rito"] == "RCVM 160":
        st_ = [r["Status_Requerimento"] for r in rows if re.sub(r"\D", "", r["CNPJ_Emissor"]) == t["cnpj"] and r["Data_requerimento"] == t["t0"]]
        por[st_[0] if st_ else "?"].append(round(x[1], 1))
for k, v in por.items(): print(f"  nos trades: {k}: n={len(v)} media excesso {sum(v)/len(v):+.2f}")
