"""Historico de incidentes das paginas de status (Statuspage) de corretoras. Estudo 198.
cache_status/{corretora}.json = [{"nome", "impacto", "ini", "fim", "txt", "comp"}] (ms UTC). Uso: python dados_status.py [detalhes]"""
import json, os, re, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_status")
PAG = {"coinbase": "https://status.coinbase.com", "coinbase_exchange": "https://status.exchange.coinbase.com", "kraken": "https://status.kraken.com",
       "gemini": "https://status.gemini.com", "bitstamp": "https://status.bitstamp.net", "bitfinex": "https://bitfinex.statuspage.io"}


def get(url):
    for i in range(4):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())
        except Exception as e:
            erro = e; time.sleep(3 * (i + 1))
    print("falhou", url, erro); return None


def lista(nome):
    out = {}
    for p in range(1, 40):                                    # 3 meses por pagina
        j = get(f"{PAG[nome]}/history.json?page={p}")
        if not j or not j.get("months"): break
        for m in j["months"]:
            for x in m.get("incidents", []): out[x["code"]] = {"nome": x["name"], "impacto": x["impact"], "ano": m["year"]}
        if j["months"][-1]["year"] < 2019: break
    return out


def detalhe(a):
    nome, code, x = a; j = get(f"{PAG[nome]}/incidents/{code}.json")
    if not j: return None
    ms = lambda s: int(datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp() * 1000) if s else None
    j = j.get("incident", j); up = j.get("incident_updates", [])
    return {"nome": j["name"], "impacto": j["impact"], "criado": ms(j["created_at"]), "ini": ms(j.get("started_at")), "fim": ms(j.get("resolved_at")),
            "ups": [[u["status"], ms(u["created_at"]), ms(u.get("display_at")), re.sub(r"<[^>]+>", " ", u["body"])[:300]] for u in up],
            "comp": [c["name"] for c in j.get("components", [])]}


TIT = re.compile(r"connectivity|connection|performance|outage|down\b|downtime|degraded|unavailable|log.?in|sign.?in|trading|system issue|site|latenc|elevated error", re.I)
NAO = re.compile(r"card|paypal|deposit|withdraw|support|sign.?up|onboard|verif|bank|wire|sepa|funding|staking|precision|scheduled|maintenance|transfer|reward|earn|nft|wallet|network|buys? and sells?|purchase|disabled|identity|email|sms|tax|commerce|prime|custody|payment|ach\b|usdc|sends?\b|receives?|search|public website|phone|help", re.I)


def baixar_detalhes():
    """Panes de plataforma (site, aplicativo, motor) da Coinbase e da Kraken: titulo passa em TIT e nao em NAO; impacto minor, major ou critical."""
    ts = [(n, c, x) for n in ("coinbase", "coinbase_exchange", "kraken") for c, x in json.load(open(os.path.join(DIR, f"_lista_{n}.json"))).items()
          if x["impacto"] in ("minor", "major", "critical") and x["ano"] >= 2019 and TIT.search(x["nome"]) and not NAO.search(x["nome"])]
    with ThreadPoolExecutor(16) as ex:
        out = [{"corretora": a[0], "cod": a[1], **d} for a, d in zip(ts, ex.map(detalhe, ts)) if d]
    json.dump(out, open(os.path.join(DIR, "panes.json"), "w")); print(len(ts), "panes,", len(out), "com detalhe")


if __name__ == "__main__":
    os.makedirs(DIR, exist_ok=True)
    import sys
    if "detalhes" in sys.argv: baixar_detalhes(); sys.exit()
    with ThreadPoolExecutor(6) as ex:
        for nome, l in zip(PAG, ex.map(lista, PAG)):
            print(nome, len(l), {i: sum(x["impacto"] == i for x in l.values()) for i in {x["impacto"] for x in l.values()}}, "desde", min((x["ano"] for x in l.values()), default=None), flush=True)
            json.dump(l, open(os.path.join(DIR, f"_lista_{nome}.json"), "w"))
