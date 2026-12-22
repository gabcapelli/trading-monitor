"""
Estudo 170 (22/12/2026) -- entrada forte de stablecoins numa rede, comprar o token nativo.
PRE-REGISTRADO antes de cruzar qualquer evento com preco. Tentativa unica.

DADO NOVO: estoque de stablecoins por rede, diario, da DefiLlama
(stablecoins.llama.fi/stablecoincharts/{rede}), cache em cache_anuncios/stables_rede/.
O estudo 51 so olhou a emissao total de USDT contra o BTC; por rede nunca foi usado.
MECANISMO: dinheiro novo em stablecoin chega numa rede para comprar os ativos dela; o token
nativo e o primeiro comprado (gas, staking, especulacao) e o fluxo continua nos dias seguintes.
EVENTO: rede com >= US$ 50 milhoes em stablecoins 7 dias antes e alta >= 20% em 7 dias, de
2020 em diante; um evento por rede a cada 14 dias (o primeiro). Redes e perps em REDES abaixo
(Klaytn fora, e a mesma rede da Kaia). Contagem sem preco: 233 eventos em 37 redes.
OPERACAO: compra o perp USDT-M do token nativo na abertura de t + 25 h (t = 00:00 UTC do dia
do dado; um dia de folga para a DefiLlama publicar), vende 7 dias depois. Perp listado ha
>= 7 dias na entrada. Custo de 0.18% e funding real.
MEDIDAS: liq = retorno - 0.18% - funding. excesso = retorno - retorno do BTCUSDT nas mesmas
horas. placebo = o mesmo trade 30 dias antes, excesso medido igual.
CRITERIO (bootstrap 5000 por semana de entrada, IC95, semente 42): PASSA se
  1) liq com IC95 inteiro > 0;
  2) excesso com IC95 inteiro > 0;
  3) excesso - excesso do placebo com IC95 inteiro > 0;
  4) liq medio > 0 em 2020-2023 e em 2024-2026.
DESCRITIVOS (nao decidem): 3 e 14 dias, alta >= 50%, sem XRPL, por rede, mediana, pior trade.

Uso: python replay_stables_rede.py
"""
import json, os, random
from collections import defaultdict
from datetime import datetime, timezone
import replay_deslistagem as D

H, DIA = D.H, D.DIA
AQUI = os.path.dirname(os.path.abspath(__file__))
REDES = {"Solana": "SOLUSDT", "BSC": "BNBUSDT", "Tron": "TRXUSDT", "Avalanche": "AVAXUSDT", "Arbitrum": "ARBUSDT",
         "OP Mainnet": "OPUSDT", "Polygon": "MATICUSDT", "Sui": "SUIUSDT", "Aptos": "APTUSDT", "TON": "TONUSDT",
         "Hyperliquid L1": "HYPEUSDT", "Mantle": "MNTUSDT", "Near": "NEARUSDT", "Sei": "SEIUSDT", "Celo": "CELOUSDT",
         "Cardano": "ADAUSDT", "Stellar": "XLMUSDT", "XRPL": "XRPUSDT", "Algorand": "ALGOUSDT", "Fantom": "FTMUSDT",
         "Sonic": "SUSDT", "Cronos": "CROUSDT", "Kava": "KAVAUSDT", "Ethereum": "ETHUSDT", "Starknet": "STRKUSDT",
         "zkSync Era": "ZKUSDT", "Berachain": "BERAUSDT", "Injective": "INJUSDT", "Hedera": "HBARUSDT", "Tezos": "XTZUSDT",
         "Linea": "LINEAUSDT", "Plasma": "XPLUSDT", "Monad": "MONUSDT", "Kaia": "KAIAUSDT", "Flow": "FLOWUSDT",
         "Movement": "MOVEUSDT", "Blast": "BLASTUSDT", "Manta": "MANTAUSDT", "Scroll": "SCRUSDT", "Ronin": "RONINUSDT",
         "Osmosis": "OSMOUSDT", "Mode": "MODEUSDT", "Harmony": "ONEUSDT", "Moonbeam": "GLMRUSDT", "Aurora": "AURORAUSDT",
         "Metis": "METISUSDT", "Zora": "ZORAUSDT", "Unichain": "UNIUSDT", "Abstract": "PENGUUSDT"}
T2020 = int(datetime(2020, 1, 1, tzinfo=timezone.utc).timestamp())


def eventos(limiar=0.20):
    out = []
    for rede, perp in REDES.items():
        fp = os.path.join(AQUI, "cache_anuncios", "stables_rede", rede.replace(" ", "_") + ".json")
        if not os.path.exists(fp):
            continue
        s = [(int(x["date"]), sum((x.get("totalCirculatingUSD") or {}).values())) for x in json.load(open(fp))]
        v, ult = dict(s), -10**12
        for t, x in s:
            a = v.get(t - 7 * 86400)
            if a and a >= 50e6 and x / a - 1 >= limiar and t - ult >= 14 * 86400 and t >= T2020:
                out.append({"rede": rede, "perp": perp, "t": t * 1000, "alta": x / a - 1}); ult = t
    return out


K = {}


def k(s):
    if s not in K:
        K[s] = {t: v[0] for t, v in D.klines("futures/um", s, int(datetime(2019, 12, 1, tzinfo=timezone.utc).timestamp() * 1000),
                                               int(datetime(2026, 12, 20, tzinfo=timezone.utc).timestamp() * 1000)).items() if v[4] > 0}
    return K[s]


def medir(e, dias, desloc=0):
    ent = e["t"] + 25 * H - desloc * DIA
    sai = ent + dias * DIA
    kk, kb = k(e["perp"]), k("BTCUSDT")
    if not kk or min(kk) > ent - 7 * DIA or ent not in kk or sai not in kk or ent not in kb or sai not in kb:
        return None
    r = 100 * (kk[sai] / kk[ent] - 1); rb = 100 * (kb[sai] / kb[ent] - 1)
    return {"ent": ent, "r": r, "exc": r - rb, "f": 100 * D.funding(e["perp"], ent, sai)}


def trades(dias=7, limiar=0.20):
    out = []
    for e in eventos(limiar):
        m = medir(e, dias)
        if not m:
            continue
        p = medir(e, dias, 30)
        m.update(rede=e["rede"], perp=e["perp"], alta=e["alta"], liq=m["r"] - .18 - m["f"],
                 dpl=None if p is None else m["exc"] - p["exc"])
        out.append(m)
    return out


def boot(ts, ch, rot):
    g = defaultdict(list)
    for t in ts:
        if t[ch] is not None:
            g[t["ent"] // (7 * DIA)].append(t[ch])
    gr = list(g.values()); rng = random.Random(42); o = []
    for _ in range(5000):
        a = [v for x in rng.choices(gr, k=len(gr)) for v in x]
        o.append(sum(a) / len(a))
    o.sort(); xs = [v for x in gr for v in x]
    print(f"  {rot:<38} n={len(xs):>3} media {sum(xs)/len(xs):+6.2f}% IC95 [{o[125]:+6.2f}, {o[4874]:+6.2f}]")
    return o[125]


if __name__ == "__main__":
    ev = eventos(); ts = trades()
    print(f"eventos {len(ev)} | com perp e preco: {len(ts)} | redes {len({t['rede'] for t in ts})}")
    c1 = boot(ts, "liq", "DECIDE liquido 7d"); c2 = boot(ts, "exc", "DECIDE excesso sobre o BTC")
    c3 = boot(ts, "dpl", "DECIDE excesso - placebo -30d")
    y = lambda t: datetime.fromtimestamp(t["ent"] / 1000, timezone.utc).year
    h1 = [t["liq"] for t in ts if y(t) <= 2023]; h2 = [t["liq"] for t in ts if y(t) >= 2024]
    print(f"  2020-2023 liq medio {sum(h1)/len(h1):+.2f}% (n={len(h1)}) | 2024-2026 {sum(h2)/len(h2):+.2f}% (n={len(h2)})")
    print("descritivos:")
    for d in (3, 14):
        t2 = trades(d); boot(t2, "liq", f"{d} dias liq"); boot(t2, "exc", f"{d} dias excesso")
    t5 = trades(7, 0.5); boot(t5, "liq", "alta >= 50% liq"); boot(t5, "exc", "alta >= 50% excesso")
    boot([t for t in ts if t["rede"] != "XRPL"], "liq", "sem XRPL liq")
    por = defaultdict(list)
    for t in ts:
        por[t["rede"]].append(t["exc"])
    print("  excesso por rede: " + ", ".join(f"{r} {sum(v)/len(v):+.1f}({len(v)})" for r, v in sorted(por.items(), key=lambda x: -len(x[1]))))
    xs = sorted(t["liq"] for t in ts)
    print(f"  mediana {xs[len(xs)//2]:+.2f}% | positivos {sum(v>0 for v in xs)}/{len(xs)} | pior {xs[0]:+.1f} | melhor {xs[-1]:+.1f}")
    c = [c1 > 0, c2 > 0, c3 > 0, sum(h1) / len(h1) > 0 and sum(h2) / len(h2) > 0]
    print("criterios:", c, "\nDECISAO:", "PASSA" if all(c) else "NAO PASSA")
