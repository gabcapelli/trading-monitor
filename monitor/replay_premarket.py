"""
Estudo 101 -- vender o perpetuo em pre-mercado da Binance.
PRE-REGISTRADO em 04/12/2026, antes de ver precos.

Eventos: anuncios "Binance Futures Will Launch USDS-Margined XUSDT Perpetual
Contract Pre-Market Trading" (catalogo 48, cache_anuncios/premarket.json).
Entrada: venda na abertura do 2o candle de 1h do contrato (1h depois do primeiro).
Saida: 7 dias depois. Custo 0.18% + funding real. Excesso = liquido - (venda do
BTC nas mesmas horas). Mecanismo do estudo 91 (token novo, oferta futura,
vendedores de airdrop).
Criterio: liquido com IC95 > 0 e excesso com IC95 > 0 (bootstrap por semana).
Amostra pequena (~31): resultado so decide se vale papel junto com o 91.
"""
import json, os, re, statistics
import replay_deslistagem as D
import replay_fluxo_spot_perp as F

DIA, H, CUSTO = 86_400_000, 3_600_000, 0.18


def main():
    al = json.load(open(os.path.join("cache_anuncios", "premarket.json")))
    res = []
    for a in sorted(al, key=lambda a: a["releaseDate"]):
        m = re.search(r"Launch USD.-Margined (\w+USDT) Perpetual Contract Pre-Market", a["title"])
        if not m:
            continue
        s, t = m.group(1), a["releaseDate"]
        k = D.klines("futures/um", s, t - DIA, t + 20 * DIA)
        hs = sorted(ts for ts, v in k.items() if ts >= t // H * H and v[0] > 0)
        if len(hs) < 2:
            print(s, "sem candles"); continue
        ent = hs[1]; sai = ent + 7 * DIA
        if sai not in k:
            print(s, "sem saida"); continue
        b = D.klines("futures/um", "BTCUSDT", ent, sai + H)
        br = -100 * (k[sai][0] / k[ent][0] - 1)
        D.funding(s, ent, sai)
        f = 0.0
        for mes in D._meses(ent, sai):
            fp = os.path.join(D.DIR_VISION, f"funding_{s}_{mes}.json")
            if os.path.exists(fp):
                f += sum(r for ts, r in json.load(open(fp)) if ent <= ts < sai)
        liq = br - CUSTO + 100 * f
        bb = -100 * (b[sai][0] / b[ent][0] - 1) - CUSTO
        res.append({"sym": s, "ent": ent, "liq": liq, "excesso": liq - bb, "atraso_h": (ent - t) / H})
        print(f"{s:<12} entrada {(ent - t) / H:+5.1f}h do anuncio  liq {liq:+7.1f}%  excesso {liq - bb:+7.1f}%")
    fm = lambda b: "n/a" if b is None else f"{b[0]:+.2f}%  IC95 [{b[1]:+.2f}, {b[2]:+.2f}]  n={b[3]}"
    b, ex = F.boot(res, "liq", 0.95), F.boot(res, "excesso", 0.95)
    print(f"\nliquido {fm(b)}\nexcesso {fm(ex)}\nmediana {statistics.median(t['liq'] for t in res):+.2f}% | "
          f"acerto {sum(t['liq'] > 0 for t in res)}/{len(res)} | pior {min(t['liq'] for t in res):+.1f}%")
    print("DECISAO:", "PASSA" if b and ex and b[1] > 0 and ex[1] > 0 else "NAO PASSA")


if __name__ == "__main__":
    main()
