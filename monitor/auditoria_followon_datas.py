"""
Auditoria do estudo 126: confere cada data t0 contra os fatos relevantes/comunicados da CVM (IPE).
Rode de dentro de monitor/, depois de replay_followon_b3.py.
"""
import os, csv, io, re, json, zipfile, urllib.request, unicodedata
from collections import Counter, defaultdict
from datetime import date, timedelta
os.makedirs("cache_b3/ipe", exist_ok=True)
docs = defaultdict(list)
def limpa(s): return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
for a in range(2009, 2027):
    p = f"cache_b3/ipe/ipe_{a}.zip"
    if not os.path.exists(p):
        try:
            d = urllib.request.urlopen(urllib.request.Request(f"https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/IPE/DADOS/ipe_cia_aberta_{a}.zip", headers={"User-Agent": "Mozilla/5.0"}), timeout=120).read()
            open(p, "wb").write(d)
        except Exception as e:
            print("falhou", a, e); continue
    z = zipfile.ZipFile(p)
    for r in csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]), encoding="latin-1"), delimiter=";"):
        t = limpa(" ".join((r.get("Assunto") or "", r.get("Tipo") or "", r.get("Especie") or "")))
        cat = limpa(r.get("Categoria"))
        if ("fato relevante" in cat or "comunicado ao mercado" in cat) and re.search(r"oferta|follow|distribuicao (publica|primaria)|aumento de capital|esforcos restritos", t) \
           and not re.search(r"aquisicao|recompra|\bopa\b|debenture|notas|bonds|cra\b|cri\b|encerramento", t):
            docs[re.sub(r"\D", "", r["CNPJ_Companhia"])].append((r["Data_Entrega"][:10], cat, (r.get("Assunto") or "")[:90]))
T = json.load(open("cache_b3/estudo121_trades.json", encoding="utf-8"))
res, ex = Counter(), defaultdict(list)
dif = []
for t in T:
    t0 = date.fromisoformat(t["t0"])
    perto = sorted(x for x in docs.get(t["cnpj"], []) if t0 - timedelta(45) <= date.fromisoformat(x[0]) <= t0 + timedelta(20))
    if not perto:
        k = "sem documento achado"
    else:
        d = (date.fromisoformat(perto[0][0]) - t0).days
        dif.append(d)
        k = "aviso ANTES de t0" if d < 0 else "no proprio t0" if d == 0 else "1 dia depois" if d == 1 else "2 a 4 dias depois" if d <= 4 else "5+ dias depois"
    res[k] += 1
    ex[k].append((t["ticker"], t["t0"], perto[0][0] if perto else None, perto[0][2] if perto else None, round(t["p_exc"], 1), t["rito"]))
print("Primeiro fato relevante/comunicado sobre a oferta, em relacao a t0:", dict(res))
for k, v in ex.items():
    print(f"  {k}: n={len(v)} media excesso vs Ibov {sum(x[4] for x in v)/len(v):+.2f}%")
for k in ("2 a 4 dias depois", "5+ dias depois"):
    for x in ex.get(k, [])[:8]: print("    ", k, x)
for x in ex.get("aviso ANTES de t0", [])[:5]: print("     antes", x)
json.dump({k: v for k, v in ex.items()}, open("cache_b3/ipe_datas.json", "w"))
