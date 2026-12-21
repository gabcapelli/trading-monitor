"""
Conferencia de 21/12/2026 (pedida pelo Gabriel; NAO muda a regra do papel da competicao).
Origem do papel: descritivo do estudo 108, vender do anuncio+1h ate o fim da competicao
(n=78). O estudo 158 mostrou, na Bybit, que a mesma venda 30 dias antes rende quase o mesmo.
Aqui se faz a mesma pergunta nos 78 eventos da Binance: excesso da venda durante a competicao
menos o excesso da venda do mesmo token, mesma duracao, 30 dias antes. Placebo so quando o
token ja tinha perp e a janela antiga nao encosta em outra competicao dele.
Dado ja visto (e a origem da regra): leitura descritiva, sem poder de decisao.
"""
import json, os
import replay_deslistagem as D
from replay_airdrop_listagem import linha

H, DIA = 3_600_000, 86_400_000
T = [t for t in json.load(open(os.path.join(D.DIR_ANUNCIOS, "estudo108_trades.json"))) if t.get("dur_exc") is not None]
cache, out = {}, []
for t in T:
    serie = D.klines("futures/um", t["sym"], t["ts"] - 32 * DIA, t["fim"] + 16 * DIA)
    a, b = (t["ts"] // H + 1) * H, (t["fim"] // H + 1) * H - H
    r = {"ts": t["ts"], "token": t["token"], "ano": D.datetime.fromtimestamp(t["ts"] / 1000, D.timezone.utc).year,
         "liq": -t["dur"] - 2 * 0.18, "exc": -t["dur_exc"]}           # 108 guardou o lado COMPRADO
    a0, b0 = a - 30 * DIA, b - 30 * DIA
    outra = any(o is not t and o["token"] == t["token"] and o["ts"] < b0 + DIA and o["fim"] > a0 - DIA for o in T)
    x, y, c = D.abertura(serie, a0), D.abertura(serie, b0), D.cesta(a0, b0, cache)
    r["pl"] = None if outra or not x or not y or c is None else -100 * (y / x - 1) - c
    r["dif"] = None if r["pl"] is None else r["exc"] - r["pl"]
    out.append(r)
print(f"eventos {len(out)} | com placebo {sum(r['pl'] is not None for r in out)}")
for c, rot in (("liq", "liquido vendido durante (desc.)"), ("exc", "excesso vendido durante"), ("pl", "excesso do placebo -30d"), ("dif", "excesso - placebo")):
    print(linha(rot, [r[c] for r in out])[0])
q = [r for r in out if r["pl"] is not None]
print(linha("excesso, so os com placebo", [r["exc"] for r in q])[0])
print(linha("excesso, sem placebo (token novo)", [r["exc"] for r in out if r["pl"] is None])[0])
for a in sorted({r["ano"] for r in out}):
    print(linha(f"{a}: excesso - placebo", [r["dif"] for r in out if r["ano"] == a])[0])
