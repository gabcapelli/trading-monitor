"""Auditoria dos estudos 187 a 189 (descritiva, nao decide): a queda depois da estreia vem da estreia ou de a
moeda ter subido antes? Controle novo: outras moedas, mesma data de entrada, retorno dos 30 dias anteriores a
+-10 pontos (ate 20 mais proximas, volume >= US$ 5 mi/dia, sem estreia propria)."""
import replay_portas as R
P, DIA = R.P, R.DIA
P.carregar(); ev = R.candidatos()[0]; tudo = []
subiu = lambda s, a: 100 * (P.K[s][a - DIA][3] / P.K[s][a - 31 * DIA][3] - 1) if a - DIA in P.K[s] and a - 31 * DIA in P.K[s] else None
for n in (187, 188, 189):
    ts = []
    for e in ev[n]:
        t, m = R.trade(e["s"], e["a"], -1), subiu(e["s"], e["a"])
        if not t or m is None: continue
        c = sorted((abs(x - m), s) for s, v in P.VM.items() if s != e["s"] and v.get(e["a"], 0) >= 5e6 for x in [subiu(s, e["a"])] if x is not None and abs(x - m) <= 10)
        c = [x["exc"] for _, s in c[:20] for x in [R.trade(s, e["a"], -1)] if x]
        ts.append({**t, "antes": m, "dif": t["exc"] - sum(c) / len(c) if len(c) >= 5 else None, "ctl": sum(c) / len(c) if len(c) >= 5 else None})
    tudo += ts
    v = sorted(t["antes"] for t in ts); print(f"\n{n} {R.FONTE[n]}: alta mediana nos 30 dias antes {v[len(v) // 2]:+.1f}%")
    for k, r in (("ctl", "excesso das parecidas sem estreia"), ("dif", "excesso - parecidas")): P.boot(ts, k, r)
print("\njuntos"); [P.boot(tudo, k, k) for k in ("exc", "ctl", "dif")]
