"""
Estudo 152 (tesourarias de altcoins). PRE-REGISTRADO em 15/12/2026, antes de
calcular qualquer retorno. Tentativa unica.

HIPOTESE
--------
Quando uma empresa listada anuncia captacao para montar tesouraria de um token
(ETH, SOL, HYPE...), a compra ainda VAI acontecer nas semanas seguintes. Essa
demanda forcada empurra o token para cima depois do anuncio.

EVENTOS
-------
monitor/cache_anuncios/dat_altcoins.json (65 pares empresa/token): busca de
texto completo da SEC em 8-K de 2025-01 a 2026-12 ("treasury strategy",
"digital asset treasury", "treasury reserve asset", "crypto treasury";
monitor/dat_sec_lista.py), token pela contagem de mencoes no documento
(monitor/dat_sec_classifica.py; dominante com >= 5 mencoes e >= 2x o segundo).
Data = primeiro 8-K da empresa que cita o token. Limitacao conhecida: em parte
dos casos esse 8-K e posterior ao comunicado de imprensa (ruido contra a
hipotese). BTC fica de fora (estudo 150).
Mesmo token com outro evento ate 5 dias antes: fica so o primeiro.
Precisa de perpetuo USDT na Binance aberto na entrada (sem isso, sai).

REGRA
-----
Entrada: abertura do candle de 04:00 UTC do dia seguinte ao 8-K (o EDGAR aceita
envio ate 22h ET). Comprado no perpetuo. Saida em +7 dias (braco A) e +14 dias
(braco B). Custo 0,10% ida e volta + funding real.
Excesso: retorno do token menos o do BTCUSDT na mesma janela.
Placebo: o mesmo token, entrada 30 dias antes.
Bootstrap 5000 por semana ISO da entrada, semente 42, IC 97,5% (2 bracos).
PASSA: n >= 30 e, no mesmo braco, liquido E excesso com IC inteiro > 0.
"""
import json, os, random, sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.dirname(__file__))
import replay_deslistagem as D

CUSTO = 0.10; N_BOOT = 5000; SEED = 42; ALFA = 0.025; H = 3600_000
SIMB = {"BONK": "1000BONKUSDT"}

def ms(dt): return int(dt.timestamp() * 1000)

def preco(sym, t):
    k = D.klines("futures/um", sym, t - 2 * H, t + 2 * H)
    return k[t][0] if t in k else None   # abertura

def ret(sym, t0, t1, lado=1):
    a, b = preco(sym, t0), preco(sym, t1)
    if not a or not b: return None
    return 100 * (b / a - 1)

def boot(rs, ch):
    g = defaultdict(list)
    for r in rs: g[r["sem"]].append(r[ch])
    bl = list(g.values()); rng = random.Random(SEED); m = []
    for _ in range(N_BOOT):
        a = [x for b in (rng.choice(bl) for _ in bl) for x in b]; m.append(sum(a) / len(a))
    m.sort(); xs = [r[ch] for r in rs]
    return sum(xs) / len(xs), m[int(ALFA * N_BOOT)], m[int((1 - ALFA) * N_BOOT) - 1], len(xs), len(bl)

def main():
    E = json.load(open(os.path.join(D.DIR_ANUNCIOS, "dat_altcoins.json")))
    E.sort(key=lambda e: e["date"]); ult = {}; ev = []
    for e in E:
        d = datetime.strptime(e["date"], "%Y-%m-%d").replace(tzinfo=timezone.utc)
        if e["token"] in ult and (d - ult[e["token"]]).days <= 5: continue
        ult[e["token"]] = d; ev.append((d, e))
    agora = datetime.now(timezone.utc); res = {7: [], 14: []}
    for d, e in ev:
        sym = SIMB.get(e["token"], e["token"] + "USDT")
        t0 = ms(d + timedelta(days=1, hours=4))
        for dias in (7, 14):
            t1 = t0 + dias * 24 * H
            if t1 > ms(agora): continue
            try:
                r = ret(sym, t0, t1); rb = ret("BTCUSDT", t0, t1)
                rp = ret(sym, t0 - 30 * 24 * H, t1 - 30 * 24 * H)
            except Exception as x:
                r = None
            if r is None or rb is None: continue
            f = 100 * D.funding(sym, t0, t1)
            liq = r - CUSTO - f
            sem = datetime.fromtimestamp(t0 / 1000, timezone.utc).isocalendar()[:2]
            res[dias].append(dict(sem=sem, liq=liq, exc=r - rb, pla=(rp - CUSTO) if rp is not None else None,
                                  tok=e["token"], data=e["date"], nome=e["name"][:30]))
    for dias in (7, 14):
        rs = res[dias]
        print(f"\n=== Braco {'A' if dias == 7 else 'B'}: {dias} dias ===")
        for ch, rot in (("liq", "liquido"), ("exc", "excesso sobre BTC")):
            m, lo, hi, n, ng = boot(rs, ch)
            print(f"  {rot:<20} n={n} ({ng} semanas) media {m:+6.2f}% IC97.5 [{lo:+6.2f}, {hi:+6.2f}] positivos {sum(r[ch] > 0 for r in rs)}/{n}")
        pl = [r for r in rs if r["pla"] is not None]
        m, lo, hi, n, ng = boot([dict(r, liq=r["pla"]) for r in pl], "liq")
        print(f"  {'placebo -30d':<20} n={n} media {m:+6.2f}% IC97.5 [{lo:+6.2f}, {hi:+6.2f}]")
        xs = sorted(r["liq"] for r in rs); print(f"  mediana {xs[len(xs)//2]:+.2f}%  pior {xs[0]:+.1f}%  melhor {xs[-1]:+.1f}%")
        for ano in ("2025", "2026"):
            a = [r["liq"] for r in rs if r["data"].startswith(ano)]
            if a: print(f"  {ano}: n={len(a)} media {sum(a)/len(a):+.2f}%")
        ok = len(rs) >= 30 and boot(rs, "liq")[1] > 0 and boot(rs, "exc")[1] > 0
        print("  ->", "PASSA" if ok else "NAO PASSA")
    print("\nEventos (braco A):")
    for r in res[7]: print(f"  {r['data']} {r['tok']:<5} {r['liq']:+7.2f}% exc {r['exc']:+7.2f}%  {r['nome']}")

if __name__ == "__main__":
    main()
