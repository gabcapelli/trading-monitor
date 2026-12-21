"""
Estudo 159 (21/12/2026) -- vender o perpetuo que completou 30 dias de Binance, segurar 30
dias, com stop. PRE-REGISTRADO antes de olhar preco. Tentativa unica.

HIPOTESE: em varios estudos (113, 145, 156, 158) o PLACEBO vendido deu excesso positivo sem
aviso nenhum: alts caem contra os majors. O estudo 26 vendeu nos primeiros 30 dias e perdeu
para os squeezes. Aqui se vende DEPOIS dessa fase, quando a atencao do lancamento acabou e
a oferta (airdrop, vesting) continua saindo. A janela D+32 a D+62 nunca foi olhada nesta
populacao; os placebos que deram a ideia usaram parte dos mesmos tokens em outras datas.

EVENTOS: populacao do repo binance-listings (perps_vision.json, 23/09/2026): todo perp
USDT-M estreado desde 03/2020, inclusive os deslistados; fora nao-cripto, stablecoin e
relistagem. d0 = primeiro candle diario.

OPERACAO (VENDIDO): entrada na abertura de d0+32 (00:00 UTC; onde o estudo 26 terminou),
saida na abertura de d0+62. STOP: maxima diaria >= +50% recompra no stop (ou na abertura,
se ja abrir acima) + 0.05%, o mesmo stop do papel do 26. Deslistado no meio: ultimo fechamento.
- `liq` = -retorno - 0.18% + funding real.
- `excesso` = -retorno - (vender BTC no mesmo periodo). BTC, e nao os 20 majors, porque a
  lista dos majors foi escolhida hoje e em 2020-22 ja conteria os vencedores.
- No dia do stop, BTC e funding vao ate a abertura do dia seguinte.
CRITERIO (bootstrap por TRIMESTRE de entrada, IC95, 5000): PASSA se liq > 0 e excesso > 0
com IC95 inteiro acima de zero E as medias de liq e excesso de 2025-26 forem positivas.
Se passar, vai para papel, nao para dinheiro real.
DESCRITIVOS (nao decidem): sem stop; por ano; mediana; % de stops; mesma venda sem stop com
o token em d0+365 (idade ou deriva geral?).

Uso: python replay_perp_30_60.py eventos | baixar | relatorio
"""
import importlib.util, json, os, sys, time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import replay_deslistagem as D

BL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "binance-listings")
sp = importlib.util.spec_from_file_location("bl_estudo", os.path.join(BL, "estudo.py"))
B = importlib.util.module_from_spec(sp); sp.loader.exec_module(B)
DIA, ENT, HOLD, STOP, SLIP, CUSTO = D.DIA, 32, 30, .50, .0005, .18
PRECOS = os.path.join(D.DIR_ANUNCIOS, "perp3060_precos.json")
SAIDA = os.path.join(D.DIR_ANUNCIOS, "estudo159_trades.json")


def eventos():
    hoje = int(time.time()) // 86400
    ev, motivo, est = B.eventos(hoje)
    return sorted((e for e in ev if e["d0"] + ENT + HOLD < hoje), key=lambda e: e["d0"]), motivo


def diario(sym, mes):
    raw = D._get(f"{D.VISION}/futures/um/monthly/klines/{sym}/1d/{sym}-1d-{mes}.zip")
    return {D._ms(r[0]) // DIA: [float(x) for x in r[1:6]] for r in D._csv_zip(raw)} if raw else {}


def baixar(ev):
    t0 = time.time()
    px = json.load(open(PRECOS)) if os.path.exists(PRECOS) else {}
    falta = [e for e in ev if e["sym"] not in px]

    def um(e):
        a = e["d0"] + ENT
        k = {}
        for m in B.meses(a, a + HOLD):
            k.update(diario(e["sym"], m))
        D.funding(e["sym"], a * DIA, (a + HOLD) * DIA)      # grava o cache de funding
        return e["sym"], {d: v for d, v in k.items() if a <= d <= a + HOLD}
    with ThreadPoolExecutor(16) as ex:
        for i, (s, k) in enumerate(ex.map(um, falta), 1):
            px[s] = k
            if i % 100 == 0 or i == len(falta):
                json.dump(px, open(PRECOS, "w")); print(i, "de", len(falta), f"{time.time()-t0:.0f}s", flush=True)


def relatorio(ev):
    px = json.load(open(PRECOS))
    btc = B.candles("BTCUSDT", 0, 0)                          # cache diario (abertura, fechamento)
    hoje, tr, fora = int(time.time()) // 86400, [], Counter()
    for m in B.meses(max(btc) - 1, hoje - 25):                # completa o BTC depois de 23/09
        btc.update({d: (v[0], v[3]) for d, v in diario("BTCUSDT", m).items()})
    for e in ev:
        s, a = e["sym"], e["d0"] + ENT
        k = {int(d): v for d, v in px.get(s, {}).items()}
        if a not in k or k[a][4] <= 0:
            fora["sem candle na entrada"] += 1; continue
        b, p = a + HOLD, k[a][0]
        ult = max(d for d in k if k[d][4] > 0)
        dfim, pfim, mot = (b, k[b][0], "prazo") if b in k and ult >= b - 1 else (ult + 1, k[ult][3], "deslistado")
        dstop = next((d for d in sorted(k) if d < dfim and k[d][1] >= p * (1 + STOP)), None)
        t = {**e, "ent": a, "ano": time.strftime("%Y", time.gmtime(a * 86400))}
        g = time.gmtime(a * 86400); t["ts"] = f"{g.tm_year}T{(g.tm_mon-1)//3+1}"
        for suf, dd, pp in (("", dstop + 1 if dstop else dfim, max(k[dstop][0], p * (1 + STOP)) * (1 + SLIP) if dstop else pfim), ("_ss", dfim, pfim)):
            r, f = 100 * (pp / p - 1), 100 * D.funding(s, a * DIA, dd * DIA)
            t["liq" + suf], t["fund" + suf], t["excesso" + suf] = -r - CUSTO + f, f, -r + 100 * (btc[dd][0] / btc[a][0] - 1)
        t["mot"], t["sai"] = "stop" if dstop else mot, dstop + 1 if dstop else dfim
        t["alta_max"] = 100 * (max(k[d][1] for d in k if d < dfim) / p - 1)
        cs = os.path.join(BL, "cache", "klines", f"{s}.json")
        c = B.candles(s, 0, 0) if os.path.exists(cs) else {}
        x, y = e["d0"] + 365, e["d0"] + 365 + HOLD
        t["exc_1ano"] = -100 * (c[y][0] / c[x][0] - 1) + 100 * (btc[y][0] / btc[x][0] - 1) if x in c and y in c else None
        tr.append(t)
    lo = {}
    print(f"trades {len(tr)} | fora {dict(fora)} | saidas {dict(Counter(t['mot'] for t in tr))} | grupos ('anuncios') = trimestres")
    for c, r in (("liq", "DECIDE liquido"), ("excesso", "DECIDE excesso sobre BTC"), ("fund", "funding recebido (desc.)"),
                 ("liq_ss", "liquido sem stop (desc.)"), ("excesso_ss", "excesso sem stop (desc.)"), ("exc_1ano", "excesso D+365, sem stop (desc.)")):
        s, lo[c] = D.linha(r, tr, c); print(s)
    med = lambda q, c: sum(t[c] for t in q) / len(q)
    for a in sorted({t["ano"] for t in tr}):
        q = [t for t in tr if t["ano"] == a]
        print(f"  {a}: n={len(q):>3} liq {med(q,'liq'):+7.2f} exc {med(q,'excesso'):+7.2f} sem stop liq {med(q,'liq_ss'):+7.2f} | stops {sum(t['mot']=='stop' for t in q)}")
    rec = [t for t in tr if t["ano"] >= "2025"]
    x = sorted(t["liq"] for t in tr)
    print(f"2025-26: n={len(rec)} liq {med(rec,'liq'):+.2f} exc {med(rec,'excesso'):+.2f}")
    print(f"mediana liq {x[len(x)//2]:+.2f}% | positivos {sum(v > 0 for v in x)}/{len(x)} | pior {x[0]:+.1f} | melhor {x[-1]:+.1f} | sem funding no arquivo: {sum(t['fund'] == 0 for t in tr)}")
    for t in sorted(tr, key=lambda t: t["liq"])[:6] + sorted(tr, key=lambda t: -t["liq_ss"])[:4] + sorted(tr, key=lambda t: t["liq_ss"])[:4]:
        print(f"  {time.strftime('%Y-%m-%d', time.gmtime(t['ent']*86400))} {t['sym']:<16} {t['mot']:<10} liq {t['liq']:+7.1f} sem stop {t['liq_ss']:+8.1f} fund {t['fund']:+6.1f} alta max {t['alta_max']:+.0f}")
    ok = [lo["liq"] > 0, lo["excesso"] > 0, med(rec, "liq") > 0 and med(rec, "excesso") > 0]
    print("criterios:", ok, "\nDECISAO:", "PASSA" if all(ok) else "NAO PASSA")
    json.dump(tr, open(SAIDA, "w"))


if __name__ == "__main__":
    ev, motivo = eventos()
    if "relatorio" in sys.argv:
        relatorio(ev)
    elif "baixar" in sys.argv:
        baixar(ev)
    else:
        print("eventos", len(ev), "descartes", motivo, sorted(Counter(time.strftime("%Y", time.gmtime(e["d0"] * 86400)) for e in ev).items()))
        print("ultimos", [(e["sym"], time.strftime("%Y-%m-%d", time.gmtime(e["d0"] * 86400))) for e in ev[-5:]])
