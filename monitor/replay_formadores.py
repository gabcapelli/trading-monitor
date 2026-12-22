"""
Estudo 172 (22/12/2026) -- saida dos formadores de mercado: vender o perpetuo cujo livro de
ordens encolhe muito mais que o dos outros. PRE-REGISTRADO antes de baixar a profundidade
(o estudo 169 so guardou o desequilibrio, nunca o tamanho do livro). Tentativa unica.

DADO: data.binance.vision/data/futures/um/daily/bookDepth/{SYM}/ (a cada ~30 s, notional
acumulado a -5..-1% e +1..+5% do preco), desde 01/01/2023.

MECANISMO: quem poe ordem perto do preco sao sobretudo os formadores de mercado contratados.
Quando a profundidade de um token cai pela metade em relacao ao proprio historico, mais do
que a dos outros grandes no mesmo periodo e sem o preco ter desabado, o mais provavel e que
o formador esteja saindo (contrato encerrado, projeto sem dinheiro, noticia ruim que ele sabe
antes). O token tende a render pior que os outros depois. Sentido fixo pela hipotese: VENDER.

UNIVERSO: o mesmo do 169 (a cada dia, os 20 perpetuos USDT-M cripto de maior volume nos 30
dias anteriores, deslistados inclusive; ranking em cache_vision/livro_ranking.json).
PROFUNDIDADE DO DIA: P(d) = media, nas fotos do dia d (UTC), de N(-1%) + N(+1%), em dolares.
SINAL ao fim do dia d, se o par esta no top 20 do dia d:
  R = media de P nos dias d-6..d (minimo 5 dias com dado) / mediana de P nos dias d-66..d-7
      (minimo 40 dias com dado);
  R_rel = R / mediana de R dos outros pares do top 20 do dia d que tem R (minimo 10 pares);
  preco parado: |fechamento de d / fechamento de d-7 - 1| <= 10% (perp 1h, abertura de d+1 e
  de d-6 00:00 UTC);
  gatilho: R_rel <= 0.5.
OPERACAO: vende na abertura de d+1 01:00 UTC (perp 1h), recompra 7 dias (168 h) depois. Um
trade aberto por par (sinais durante o trade sao ignorados). Custo de 0.18% e funding real.
MEDIDAS: liq = -retorno - 0.18% + funding. excesso = -(retorno - media dos outros pares do top
20 do dia de entrada nas mesmas horas). placebo = o mesmo trade 720 h antes, medido igual.
AMOSTRA: entradas de 15/03/2023 a 23/11/2026 (saida antes de 01/12/2026). Se n < 30: SEM
AMOSTRA.
CRITERIO (bootstrap por semana de entrada, 5000, IC95, semente 42): PASSA se
  1) liq com IC95 inteiro > 0;
  2) excesso com IC95 inteiro > 0;
  3) excesso - excesso do placebo com IC95 inteiro > 0;
  4) liq medio > 0 em 2023-24 e em 2025-26.
DESCRITIVOS (nao decidem): R_rel <= 0.67; saida em 3 dias; sem o filtro de preco; profundidade
a 2%; o inverso (comprar quando R_rel >= 2); mediana, pior trade, BTC+ETH x resto.

Uso (de dentro de monitor/):
    python replay_formadores.py baixar      # profundidade diaria, retoma do cache
    python replay_formadores.py relatorio
"""
import csv, io, json, os, random, sys, zipfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from statistics import median

import replay_deslistagem as D
import replay_livro as L

H, DIA = D.H, D.DIA
T_INI = L.T_INI
T_ENT0 = int(datetime(2023, 3, 15, tzinfo=timezone.utc).timestamp() * 1000)
T_FIM = L.T_FIM
T_METADE = int(datetime(2025, 1, 1, tzinfo=timezone.utc).timestamp() * 1000)
DIR_P = os.path.join(D.DIR_VISION, "bookdepth_d")


# ---------------------------------------------------------------- profundidade diaria
def dias_necessarios(rank):
    """{sym: [dias]}: dias no top 20 e os 70 anteriores (base da mediana)."""
    pr = defaultdict(set)
    for d, ss in rank.items():
        if d < T_INI:
            continue
        for s in ss:
            for i in range(0, 71):
                if d - i * DIA >= T_INI:
                    pr[s].add(d - i * DIA)
    return {s: sorted(v) for s, v in pr.items()}


def resumo_dia(sym, d):
    """[P1, P2, fotos] do dia, ou None."""
    dia = datetime.fromtimestamp(d / 1000, timezone.utc).strftime("%Y-%m-%d")
    raw = D._get(f"{D.VISION}/futures/um/daily/bookDepth/{sym}/{sym}-bookDepth-{dia}.zip")
    if not raw:
        return None
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        texto = z.read(z.namelist()[0]).decode()
    fotos = defaultdict(dict)
    for r in csv.reader(io.StringIO(texto)):
        if not r or not r[0][:1].isdigit():
            continue
        fotos[r[0]][int(float(r[1]))] = float(r[3])
    p1 = p2 = n = 0
    for f in fotos.values():
        if all(k in f for k in (-2, -1, 1, 2)):
            p1 += f[-1] + f[1]; p2 += f[-2] + f[2]; n += 1
    return [round(p1 / n), round(p2 / n), n] if n >= 100 else None


def baixar():
    nec = dias_necessarios(L.ranking())
    os.makedirs(DIR_P, exist_ok=True)
    tot = sum(len(v) for v in nec.values())
    print(f"pares {len(nec)} | dias-par {tot}", flush=True)
    feitos = 0
    for i, (s, dias) in enumerate(sorted(nec.items())):
        fp = os.path.join(DIR_P, f"{s}.json")
        cache = json.load(open(fp)) if os.path.exists(fp) else {"dias": [], "p": {}}
        ja = set(cache["dias"])
        falta = [d for d in dias if d not in ja]
        if falta:
            with ThreadPoolExecutor(12) as ex:
                for d, res in zip(falta, ex.map(lambda d: resumo_dia(s, d), falta)):
                    if res:
                        cache["p"][str(d)] = res
                    cache["dias"].append(d)
            json.dump(cache, open(fp, "w"))
        feitos += len(dias)
        print(f"  [{i+1}/{len(nec)}] {s}: {len(dias)} dias ({len(falta)} novos) | {100*feitos/tot:.0f}%", flush=True)


def carregar(s):
    fp = os.path.join(DIR_P, f"{s}.json")
    return {int(k): v for k, v in json.load(open(fp))["p"].items()} if os.path.exists(fp) else {}


# ---------------------------------------------------------------- sinais e trades
def razoes(rank, nivel):
    """{dia: {sym: R}} para os pares do top 20 do dia."""
    prof = {s: carregar(s) for s in {x for v in rank.values() for x in v}}
    out = defaultdict(dict)
    for d, ss in rank.items():
        if d < T_INI:
            continue
        for s in ss:
            p = prof.get(s, {})
            rec = [p[d - i * DIA][nivel] for i in range(7) if d - i * DIA in p]
            base = [p[d - i * DIA][nivel] for i in range(7, 67) if d - i * DIA in p]
            if len(rec) >= 5 and len(base) >= 40 and median(base) > 0:
                out[d][s] = (sum(rec) / len(rec)) / median(base)
    return out


def trades(rank, nivel=0, limiar=0.5, dias=7, filtro_preco=True, lado=-1):
    rz = razoes(rank, nivel)
    cand = []
    for d, rs in rz.items():
        if len(rs) < 11:
            continue
        for s, r in rs.items():
            outros = [v for o, v in rs.items() if o != s]
            rel = r / median(outros)
            if (lado == -1 and rel <= limiar) or (lado == 1 and rel >= limiar):
                cand.append((d, s, rel))
    out, fim = [], defaultdict(int)
    for d, s, rel in sorted(cand):
        ent = d + DIA + H
        sai = ent + dias * 24 * H
        if ent < T_ENT0 or sai >= T_FIM or ent < fim[s]:
            continue
        k = L.preco(s)
        a, b = d + DIA, d - 6 * DIA
        if a not in k or b not in k:
            continue
        if filtro_preco and abs(k[a] / k[b] - 1) > 0.10:
            continue
        r, bm = L.ret(s, ent, sai), L.bench(s, ent, sai, rank)
        if r is None or bm is None:
            continue
        f = 100 * D.funding(s, ent, sai)
        pe, pbm = L.ret(s, ent - 720 * H, sai - 720 * H), L.bench(s, ent - 720 * H, sai - 720 * H, rank)
        exc = lado * (r - bm)
        out.append({"s": s, "ent": ent, "rel": rel, "r": r,
                    "liq": lado * r - .18 - lado * f, "exc": exc,
                    "dpl": None if pe is None or pbm is None else exc - lado * (pe - pbm)})
        fim[s] = sai
    return out


def boot(ts, chave, rot):
    g = defaultdict(list)
    for t in ts:
        if t[chave] is not None:
            g[t["ent"] // (7 * DIA)].append(t[chave])
    gs = list(g.values())
    n = sum(len(v) for v in gs)
    if n == 0:
        print(f"  {rot:<42} n=0"); return None
    m = sum(map(sum, gs)) / n
    rnd = random.Random(42)
    o = []
    for _ in range(5000):
        am = [gs[rnd.randrange(len(gs))] for _ in gs]
        o.append(sum(map(sum, am)) / sum(map(len, am)))
    o.sort()
    print(f"  {rot:<42} n={n:>5} media {m:+7.3f}% IC95 [{o[125]:+7.3f}, {o[4874]:+7.3f}]")
    return o[125], o[4874]


def relatorio():
    rank = L.ranking()
    ts = trades(rank)
    print(f"trades {len(ts)} | pares com profundidade {len(os.listdir(DIR_P))}")
    if len(ts) < 30:
        print("DECISAO: SEM AMOSTRA (n < 30)")
    a = boot(ts, "liq", "DECIDE liquido")
    b = boot(ts, "exc", "DECIDE excesso sobre o top 20")
    c = boot(ts, "dpl", "DECIDE excesso - placebo -720h")
    h1 = [t["liq"] for t in ts if t["ent"] < T_METADE]
    h2 = [t["liq"] for t in ts if t["ent"] >= T_METADE]
    m1 = sum(h1) / len(h1) if h1 else float("nan")
    m2 = sum(h2) / len(h2) if h2 else float("nan")
    print(f"  2023-24 liq medio {m1:+.3f}% (n={len(h1)}) | 2025-26 liq medio {m2:+.3f}% (n={len(h2)})")
    if ts:
        xs = sorted(t["liq"] for t in ts)
        print(f"  mediana {xs[len(xs)//2]:+.3f}% | positivos {sum(v>0 for v in xs)}/{len(xs)} | pior {xs[0]:+.2f} | melhor {xs[-1]:+.2f}")
        for t in sorted(ts, key=lambda t: t["liq"])[:3] + sorted(ts, key=lambda t: t["liq"])[-2:]:
            print(f"    {t['s']:<14} {datetime.fromtimestamp(t['ent']/1000, timezone.utc):%Y-%m-%d} R_rel {t['rel']:.2f} ret {t['r']:+.2f}% liq {t['liq']:+.2f}%")
        print("  por par:", sorted(defaultdict(int, {s: sum(1 for t in ts if t['s'] == s) for s in {t['s'] for t in ts}}).items(), key=lambda x: -x[1])[:10])
    crit = [bool(a and a[0] > 0), bool(b and b[0] > 0), bool(c and c[0] > 0), m1 > 0 and m2 > 0]
    print("criterios:", crit, "\nDECISAO:", "SEM AMOSTRA" if len(ts) < 30 else ("PASSA" if all(crit) else "NAO PASSA"))
    print("descritivos (nao decidem):")
    for rot, kw in [("R_rel <= 0.67", dict(limiar=0.67)), ("saida em 3 dias", dict(dias=3)),
                    ("sem filtro de preco", dict(filtro_preco=False)), ("profundidade a 2%", dict(nivel=1)),
                    ("inverso: comprar R_rel >= 2", dict(limiar=2.0, lado=1))]:
        x = trades(rank, **kw)
        boot(x, "liq", rot + " liq"); boot(x, "exc", rot + " excesso")
    maj = [t for t in ts if t["s"] in ("BTCUSDT", "ETHUSDT")]
    boot(maj, "liq", "BTC+ETH liq"); boot([t for t in ts if t not in maj], "liq", "resto liq")


if __name__ == "__main__":
    {"baixar": baixar, "relatorio": relatorio}[sys.argv[1]]()
