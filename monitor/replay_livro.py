"""
Estudo 169 (22/12/2026) -- desequilibrio do livro de ordens nos perpetuos (bookDepth da
Binance). PRE-REGISTRADO antes de baixar qualquer livro ou preco. Tentativa unica.

DADO NOVO: data.binance.vision/data/futures/um/daily/bookDepth/{SYM}/ -- a cada ~30 s, a
profundidade acumulada do livro a -5..-1% (compra) e +1..+5% (venda) do preco, em quantidade e
em dolares (notional). Desde 01/01/2023, 1.044 perpetuos, deslistados inclusive.

MECANISMO: o livro mostra quem esta disposto a comprar e a vender perto do preco. Um lado
muito mais pesado que o normal pode ser demanda real que ainda nao executou (o preco vai na
direcao do lado pesado) ou ordem falsa e absorcao por um grande vendedor/comprador (o preco
vai contra). O sentido nao e obvio: o desenvolvimento escolhe, o teste decide.

UNIVERSO (point-in-time, regra do estudo 46): a cada dia, os 20 perpetuos USDT-M cripto de
maior volume em dolar nos 30 dias anteriores, entre todos os do S3 (deslistados inclusive),
sem stablecoin (base com USD, DAI, EUR) e sem perpetuo de acao/commodity (underlyingType da
exchangeInfo atual; ausente = deslistado = cripto).
SINAL: imb1(h) = media, nas fotos da hora h, de (N(-1%) - N(+1%)) / (N(-1%) + N(+1%)), com N o
notional acumulado. Gatilho ao fim da hora h se o par esta no top 20 do dia e imb1(h) passa do
percentil 95 ("livro pesado de compra") ou fica abaixo do 5 ("pesado de venda") das 720
horas anteriores do proprio par (minimo de 500 horas com dado).
OPERACAO: entra na abertura da hora h+1 (perp 1h), sai 24 h depois. Um trade aberto por par
(sinais durante um trade aberto sao ignorados). Custo de 0.18% e funding real.
SENTIDO: "a favor" = comprar quando o livro esta pesado de compra e vender quando esta pesado
de venda. No desenvolvimento (01/01/2023 a 31/12/2024), se o excesso bruto medio "a favor" for
> 0, o teste opera a favor; senao, contra.
MEDIDAS: liq = lado x retorno - 0.18% - lado x funding. excesso = lado x (retorno - media dos
outros pares do top 20 do dia nas mesmas horas). placebo = o mesmo trade (par, lado, hora)
720 h antes, medido igual.
CRITERIO (teste, 01/01/2025 a 30/11/2026; bootstrap por semana de entrada, 5000, IC95,
semente 42): PASSA se
  1) liq com IC95 inteiro > 0;
  2) excesso com IC95 inteiro > 0;
  3) excesso - excesso do placebo com IC95 inteiro > 0;
  4) liq medio > 0 em 2025 e em 2026.
DESCRITIVOS (nao decidem): imb a 2% e a 5%, saida em 4 h, so compras/so vendas, BTC+ETH x
resto, por trimestre, mediana e pior trade.

Uso (de dentro de monitor/):
    python replay_livro.py volumes     # ranking diario (completa o cache do 46 ate 11/2026)
    python replay_livro.py baixar      # livro: resume por hora, retoma do cache
    python replay_livro.py relatorio
"""
import bisect, csv, io, json, os, random, re, sys, zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

import replay_deslistagem as D

H, DIA = D.H, D.DIA
TOP = 20
T_INI = int(datetime(2023, 1, 1, tzinfo=timezone.utc).timestamp() * 1000)
T_TESTE = int(datetime(2025, 1, 1, tzinfo=timezone.utc).timestamp() * 1000)
T_FIM = int(datetime(2026, 12, 1, tzinfo=timezone.utc).timestamp() * 1000)   # exclusivo
DIR_BD = os.path.join(D.DIR_VISION, "bookdepth_h")
ARQ_RANK = os.path.join(D.DIR_VISION, "livro_ranking.json")
NIVEIS = (1, 2, 5)


# ---------------------------------------------------------------- universo e volume
def simbolos():
    fp = os.path.join(D.DIR_VISION, "bookdepth_simbolos.json")
    if os.path.exists(fp):
        return json.load(open(fp))
    base = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?delimiter=/&prefix=data/futures/um/daily/bookDepth/"
    syms, marker = [], ""
    while True:
        x = D._get(base + (f"&marker={marker}" if marker else "")).decode()
        p = re.findall(r"<Prefix>data/futures/um/daily/bookDepth/([^/]+)/</Prefix>", x)
        syms += p
        if "<IsTruncated>true" not in x or not p:
            break
        marker = f"data/futures/um/daily/bookDepth/{p[-1]}/"
    tipos = {s["symbol"]: s.get("underlyingType", "?") for s in json.loads(D._get("https://fapi.binance.com/fapi/v1/exchangeInfo"))["symbols"]}
    out = sorted(s for s in set(syms) if re.fullmatch(r"[A-Z0-9]+USDT", s)
                 and tipos.get(s, "COIN") == "COIN" and not re.search(r"USD|DAI|EUR", s[:-4]))
    json.dump(out, open(fp, "w"))
    return out


def vol_mes(sym, mes):
    raw = D._get(f"{D.VISION}/futures/um/monthly/klines/{sym}/1d/{sym}-1d-{mes}.zip")
    return {D._ms(r[0]) // DIA * DIA: float(r[7]) for r in D._csv_zip(raw)} if raw else {}


def volume(sym):
    fp = os.path.join(D.DIR_VISION, f"vol1d_livro_{sym}.json")
    if os.path.exists(fp):
        return {int(k): v for k, v in json.load(open(fp)).items()}
    antigo = os.path.join(D.DIR_VISION, f"vol1d_{sym}.json")          # cache do estudo 46 (ate 09/2026)
    if os.path.exists(antigo):
        out = {int(k): v for k, v in json.load(open(antigo)).items()}
        meses = ["2026-09", "2026-10", "2026-11"]
    else:
        out = {}
        meses = [f"{a}-{m:02d}" for a in range(2022, 2027) for m in range(1, 13) if "2022-11" <= f"{a}-{m:02d}" <= "2026-11"]
    for mes in meses:
        out.update(vol_mes(sym, mes))
    json.dump(out, open(fp, "w"))
    return out


def ranking():
    if os.path.exists(ARQ_RANK):
        return {int(k): set(v) for k, v in json.load(open(ARQ_RANK)).items()}
    syms = simbolos()
    with ThreadPoolExecutor(8) as ex:
        vols = dict(zip(syms, ex.map(volume, syms)))
    out = {}
    for d in range(T_INI - 31 * DIA, T_FIM, DIA):
        cand = []
        for s, v in vols.items():
            tot = sum(v.get(d - i * DIA, 0.0) for i in range(1, 31))
            if tot > 0:
                cand.append((tot, s))
        out[d] = {s for _, s in sorted(cand, reverse=True)[:TOP]}
    json.dump({k: sorted(v) for k, v in out.items()}, open(ARQ_RANK, "w"))
    return out


# ---------------------------------------------------------------- livro por hora
def dias_necessarios(rank):
    """{sym: [dias]}: dias no top 20 e os 30 anteriores (base do percentil)."""
    pr = defaultdict(set)
    for d, ss in rank.items():
        if d < T_INI:
            continue
        for s in ss:
            for i in range(0, 31):
                if d - i * DIA >= T_INI:
                    pr[s].add(d - i * DIA)
    return {s: sorted(v) for s, v in pr.items()}


def resumo_dia(sym, d):
    dia = datetime.fromtimestamp(d / 1000, timezone.utc).strftime("%Y-%m-%d")
    raw = D._get(f"{D.VISION}/futures/um/daily/bookDepth/{sym}/{sym}-bookDepth-{dia}.zip")
    if not raw:
        return {}
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        texto = z.read(z.namelist()[0]).decode()
    fotos = defaultdict(dict)
    for r in csv.reader(io.StringIO(texto)):
        if not r or not r[0][:1].isdigit():
            continue
        fotos[r[0]][int(float(r[1]))] = float(r[3])
    soma = defaultdict(lambda: [0.0] * (len(NIVEIS) + 1))
    for ts, f in fotos.items():
        t = int(datetime.strptime(ts[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc).timestamp() * 1000) // H * H
        if not all(-k in f and k in f for k in NIVEIS):
            continue
        acc = soma[t]
        for j, k in enumerate(NIVEIS):
            c, v = f[-k], f[k]
            acc[j] += (c - v) / (c + v) if c + v > 0 else 0.0
        acc[-1] += 1
    return {t: [round(a / acc[-1], 5) for a in acc[:-1]] + [int(acc[-1])] for t, acc in soma.items() if acc[-1] >= 10}


def baixar():
    rank = ranking()
    nec = dias_necessarios(rank)
    os.makedirs(DIR_BD, exist_ok=True)
    tot = sum(len(v) for v in nec.values())
    print(f"pares {len(nec)} | dias-par {tot}", flush=True)
    feitos = 0
    for i, (s, dias) in enumerate(sorted(nec.items())):
        fp = os.path.join(DIR_BD, f"{s}.json")
        cache = json.load(open(fp)) if os.path.exists(fp) else {"dias": [], "h": {}}
        falta = [d for d in dias if d not in set(cache["dias"])]
        if falta:
            with ThreadPoolExecutor(12) as ex:
                for d, res in zip(falta, ex.map(lambda d: resumo_dia(s, d), falta)):
                    cache["h"].update({str(k): v for k, v in res.items()})
                    cache["dias"].append(d)
            json.dump(cache, open(fp, "w"))
        feitos += len(dias)
        print(f"  [{i+1}/{len(nec)}] {s}: {len(dias)} dias ({len(falta)} novos) | {100*feitos/tot:.0f}%", flush=True)


# ---------------------------------------------------------------- trades
def carregar_livro(s):
    fp = os.path.join(DIR_BD, f"{s}.json")
    return {int(k): v for k, v in json.load(open(fp))["h"].items()} if os.path.exists(fp) else {}


def sinais(s, livro, rank, nivel=0):
    """[(h, +1 pesado de compra | -1 pesado de venda)]"""
    horas = sorted(livro)
    janela, base, out = [], [], []
    for h in horas:
        while janela and janela[0][0] < h - 720 * H:
            t0, v0 = janela.pop(0)
            del base[bisect.bisect_left(base, v0)]
        x = livro[h][nivel]
        if len(base) >= 500 and s in rank.get(h // DIA * DIA, ()):
            p95 = base[int(0.95 * (len(base) - 1))]; p05 = base[int(0.05 * (len(base) - 1))]
            if x > p95:
                out.append((h, 1))
            elif x < p05:
                out.append((h, -1))
        janela.append((h, x)); bisect.insort(base, x)
    return out


K, FUND = {}, {}


def preco(s):
    if s not in K:
        K[s] = {t: v[0] for t, v in D.klines("futures/um", s, T_INI - 40 * DIA, T_FIM + 2 * DIA).items() if v[4] > 0}
    return K[s]


def ret(s, a, b):
    k = preco(s)
    return 100 * (k[b] / k[a] - 1) if a in k and b in k else None


def bench(s, a, b, rank):
    rs = [r for o in rank.get(a // DIA * DIA, ()) if o != s for r in [ret(o, a, b)] if r is not None]
    return sum(rs) / len(rs) if rs else None


def trades(rank, nivel=0, horas=24):
    out = []
    for s in sorted(os.listdir(DIR_BD)):
        s = s[:-5]
        livro = carregar_livro(s)
        fim = 0
        for h, pes in sinais(s, livro, rank, nivel):
            ent = h + H
            if ent < fim or ent >= T_FIM:
                continue
            sai = ent + horas * H
            r, bm = ret(s, ent, sai), bench(s, ent, sai, rank)
            if r is None or bm is None:
                continue
            f = 100 * D.funding(s, ent, sai)
            pe, pbm = ret(s, ent - 720 * H, sai - 720 * H), bench(s, ent - 720 * H, sai - 720 * H, rank)
            out.append({"s": s, "ent": ent, "pes": pes, "r": r, "bm": bm, "f": f,
                        "pr": None if pe is None or pbm is None else pe - pbm})
            fim = sai
    return out


def medir(ts, lado_favor):
    for t in ts:
        lado = t["pes"] * lado_favor
        t["lado"] = lado
        t["liq"] = lado * t["r"] - .18 - lado * t["f"]
        t["exc"] = lado * (t["r"] - t["bm"])
        t["dpl"] = None if t["pr"] is None else t["exc"] - lado * t["pr"]
    return ts


def boot(ts, chave, rot):
    xs = [(t["ent"] // (7 * DIA), t[chave]) for t in ts if t[chave] is not None]
    g = defaultdict(list)
    for w, v in xs:
        g[w].append(v)
    grupos = list(g.values()); rng = random.Random(42)
    o = []
    for _ in range(5000):
        amo = [v for gg in rng.choices(grupos, k=len(grupos)) for v in gg]
        o.append(sum(amo) / len(amo))
    o.sort(); n = len(xs); m = sum(v for _, v in xs) / n
    print(f"  {rot:<42} n={n:>5} media {m:+6.3f}% IC95 [{o[125]:+6.3f}, {o[4874]:+6.3f}]")
    return o[125]


def relatorio():
    rank = ranking()
    ts = trades(rank)
    dev = [t for t in ts if t["ent"] < T_TESTE]; te = [t for t in ts if t["ent"] >= T_TESTE]
    exc_favor = sum(t["pes"] * (t["r"] - t["bm"]) for t in dev) / len(dev)
    favor = 1 if exc_favor > 0 else -1
    print(f"trades {len(ts)} (dev {len(dev)}, teste {len(te)}) | pares com livro {len(os.listdir(DIR_BD))}")
    print(f"DESENVOLVIMENTO 2023-24: excesso bruto 'a favor do lado pesado' {exc_favor:+.3f}% -> teste opera {'A FAVOR' if favor > 0 else 'CONTRA'}")
    medir(dev, favor); boot(dev, "liq", "dev liquido (no sentido escolhido)"); boot(dev, "exc", "dev excesso")
    medir(te, favor)
    print("TESTE 2025-01 a 2026-11:")
    c1 = boot(te, "liq", "DECIDE liquido"); c2 = boot(te, "exc", "DECIDE excesso"); c3 = boot(te, "dpl", "DECIDE excesso - placebo -720h")
    a25 = [t["liq"] for t in te if t["ent"] < int(datetime(2026, 1, 1, tzinfo=timezone.utc).timestamp() * 1000)]
    a26 = [t["liq"] for t in te if t["ent"] >= int(datetime(2026, 1, 1, tzinfo=timezone.utc).timestamp() * 1000)]
    print(f"  2025 liq medio {sum(a25)/len(a25):+.3f}% (n={len(a25)}) | 2026 liq medio {sum(a26)/len(a26):+.3f}% (n={len(a26)})")
    print("descritivos (teste, mesmo sentido):")
    boot([t for t in te if t["lado"] > 0], "liq", "so compras liq"); boot([t for t in te if t["lado"] < 0], "liq", "so vendas liq")
    boot([t for t in te if t["s"] in ("BTCUSDT", "ETHUSDT")], "liq", "BTC+ETH liq"); boot([t for t in te if t["s"] not in ("BTCUSDT", "ETHUSDT")], "liq", "resto liq")
    xs = sorted(t["liq"] for t in te)
    print(f"  mediana {xs[len(xs)//2]:+.3f}% | positivos {sum(v>0 for v in xs)}/{len(xs)} | pior {xs[0]:+.2f} | melhor {xs[-1]:+.2f}")
    for q in range(8):
        a = datetime(2025 + q // 4, 3 * (q % 4) + 1, 1, tzinfo=timezone.utc).timestamp() * 1000
        b = datetime(2025 + (q + 1) // 4, 3 * ((q + 1) % 4) + 1, 1, tzinfo=timezone.utc).timestamp() * 1000
        v = [t["liq"] for t in te if a <= t["ent"] < b]
        if v:
            print(f"    {2025 + q // 4} T{q % 4 + 1}: n={len(v):>4} liq {sum(v)/len(v):+.3f}%")
    for nv, rot in ((1, "2%"), (2, "5%")):
        t2 = [t for t in trades(rank, nv) if t["ent"] >= T_TESTE]
        medir(t2, favor); boot(t2, "liq", f"imb a {rot} liq"); boot(t2, "exc", f"imb a {rot} excesso")
    t4 = [t for t in trades(rank, 0, 4) if t["ent"] >= T_TESTE]
    medir(t4, favor); boot(t4, "liq", "saida em 4h liq"); boot(t4, "exc", "saida em 4h excesso")
    c = [c1 > 0, c2 > 0, c3 > 0, sum(a25) / len(a25) > 0 and sum(a26) / len(a26) > 0]
    print("criterios:", c, "\nDECISAO:", "PASSA" if all(c) else "NAO PASSA")


if __name__ == "__main__":
    {"volumes": lambda: print("pares no ranking:", len({s for v in ranking().values() for s in v})),
     "baixar": baixar, "relatorio": relatorio}[sys.argv[1]]()
