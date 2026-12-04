"""
Estudo 102 -- hack de protocolo DeFi -> vender o token do protocolo.
PRE-REGISTRADO em 04/12/2026, antes de ver precos.

Dado: api.llama.fi/hacks (data diaria UTC, valor, protocolo). Token do protocolo pelo
defillamaId -> api.llama.fi/protocols (campo symbol) -> perpetuo XUSDT da Binance com
candles no dia. Fora: alvos CEX e hacks sem defillamaId.
Regra principal: hacks >= US$ 10 mi. Venda na abertura de d+1 00:00 UTC (a base so tem
o dia), saida 7 dias depois. Custo 0.18% + funding. Um trade por token a cada 7 dias.
Excesso = liquido - (venda do BTC nas mesmas horas).
Descritivo: hacks >= US$ 1 mi; retorno do dia d (antes da entrada).
Criterio: n >= 20 e liquido e excesso com IC95 > 0 (bootstrap por semana).
"""
import json, os, statistics
import replay_deslistagem as D
import replay_fluxo_spot_perp as F

DIA, H, CUSTO = 86_400_000, 3_600_000, 0.18


def trades(min_usd):
    hacks = json.load(open("cache_hacks/hacks.json", encoding="utf-8"))
    prot = {str(p["id"]): p for p in json.load(open("cache_hacks/protocols.json", encoding="utf-8"))}
    res, ultimo = [], {}
    for h in sorted(hacks, key=lambda h: h["date"]):
        if (h.get("amount") or 0) < min_usd or h.get("targetType") == "CEX" or not h.get("defillamaId"):
            continue
        p = prot.get(str(h["defillamaId"]))
        sym = (p or {}).get("symbol")
        if not sym or sym == "-":
            continue
        s = sym.upper() + "USDT"
        d = h["date"] * 1000 // DIA * DIA
        ent, sai = d + DIA, d + 8 * DIA
        if ent < ultimo.get(s, 0) or ent < F.INICIO:
            continue
        try:
            k = D.klines("futures/um", s, d - DIA, sai + H)
        except Exception:
            continue
        if ent not in k or sai not in k or d not in k or not k[ent][0]:
            continue
        b = D.klines("futures/um", "BTCUSDT", ent, sai + H)
        br = -100 * (k[sai][0] / k[ent][0] - 1)
        D.funding(s, ent, sai)
        f = 0.0
        for mes in D._meses(ent, sai):
            fp = os.path.join(D.DIR_VISION, f"funding_{s}_{mes}.json")
            if os.path.exists(fp):
                f += sum(r for ts, r in json.load(open(fp)) if ent <= ts < sai)
        liq = br - CUSTO + 100 * f
        res.append({"sym": s, "ent": ent, "usd": h["amount"], "nome": h["name"], "liq": liq,
                    "excesso": liq + 100 * (b[sai][0] / b[ent][0] - 1) + CUSTO,
                    "dia0": 100 * (k[ent][0] / k[d][0] - 1)})
        ultimo[s] = sai
    return res


def main():
    fm = lambda b: "n/a" if b is None else f"{b[0]:+.2f}%  IC95 [{b[1]:+.2f}, {b[2]:+.2f}]  n={b[3]}"
    for rot, mn in (("PRINCIPAL >= US$ 10 mi", 10e6), ("descritivo >= US$ 1 mi", 1e6)):
        r = trades(mn)
        b, ex = F.boot(r, "liq", 0.95), F.boot(r, "excesso", 0.95)
        print(f"\n== {rot}\n  liquido {fm(b)}\n  excesso {fm(ex)}")
        if r:
            print(f"  mediana {statistics.median(t['liq'] for t in r):+.2f}% | acerto {sum(t['liq'] > 0 for t in r)}/{len(r)}"
                  f" | pior {min(t['liq'] for t in r):+.1f}% | dia do hack (antes da entrada) {statistics.mean(t['dia0'] for t in r):+.2f}%")
        if mn == 10e6:
            for t in r:
                print(f"    {t['sym']:<12}{t['nome'][:22]:<23}{t['usd']/1e6:7.0f} mi  dia0 {t['dia0']:+6.1f}%  liq {t['liq']:+7.1f}%")
            print("  DECISAO:", "PASSA" if b and ex and b[3] >= 20 and b[1] > 0 and ex[1] > 0 else "NAO PASSA")


if __name__ == "__main__":
    main()
