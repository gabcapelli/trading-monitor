# Calibracao — registro mecanico de sinais (atualizado 2026-12-12 07:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 161 | 161 | 50 (31%) | +27.68R (+0.172R/sinal) |
| Descartados por R:R baixo | 855 | 847 | 537 (63%) | -40.69R (-0.048R/sinal) |
| TODOS | 1016 | 1008 | 587 (58%) | -13.01R (-0.013R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=587, mediana 0.33R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=421, mediana 0.37R, 18% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DOGE/USDT | B | compra | nao | proximo | 1.00 | 1.00 | aberto | 0.998 | 0.856 | — | 2026-12-12 06:06 |
| ETH/USDT | A | compra | nao | proximo | 2.04 | 0.08 | +0.08 | 0.099 | 1.593 | 1 | 2026-12-12 01:06 |
| DOGE/USDT | A | compra | nao | proximo | 0.19 | 0.19 | +0.19 | 0.077 | 0.85 | 1 | 2026-12-12 00:06 |
| WLD/USDT | B | compra | nao | proximo | 1.37 | 0.60 | +0.60 | 0.343 | 1.114 | 1 | 2026-12-12 00:06 |
| UNI/USDT | B | compra | nao | proximo | 0.60 | 0.60 | +0.60 | 0.217 | 1.63 | 1 | 2026-12-12 00:06 |
| BTC/USDT | A | compra | nao | proximo | 0.02 | 0.02 | +0.02 | 0.347 | 0.344 | 1 | 2026-12-11 23:06 |
| ARB/USDT | B | compra | nao | proximo | 0.81 | 0.41 | +0.41 | 0.303 | 0.53 | 1 | 2026-12-11 19:06 |
| WLD/USDT | B | compra | nao | proximo | 1.17 | 1.17 | +1.17 | 0.365 | 1.314 | 2 | 2026-12-11 18:06 |
| SUI/USDT | B | compra | nao | proximo | 1.30 | 1.30 | +1.30 | 0.337 | 1.685 | 4 | 2026-12-11 18:06 |
| SUI/USDT | B | compra | nao | proximo | 3.19 | 1.86 | -1.00 | 1.104 | 0.352 | 3 | 2026-12-11 15:06 |
| ARB/USDT | B | compra | nao | proximo | 1.13 | 1.13 | -1.00 | 2.66 | 0.344 | 2 | 2026-12-11 10:06 |
| XRP/USDT | B | compra | nao | proximo | 4.08 | 0.52 | -1.00 | 1.673 | 0.393 | 4 | 2026-12-11 07:06 |
| WLD/USDT | B | compra | nao | proximo | 1.29 | 1.29 | -1.00 | 2.589 | 0.767 | 5 | 2026-12-11 07:06 |
| UNI/USDT | A | venda | sim | proximo | 5.43 | 5.43 | -1.00 | 1.531 | 0.318 | 1 | 2026-12-11 05:06 |
| XRP/USDT | B | compra | nao | proximo | 3.10 | 0.13 | +0.13 | 0.551 | 0.169 | 1 | 2026-12-10 22:06 |
| WLD/USDT | B | compra | sim | proximo | 2.69 | 2.18 | -1.00 | 1.58 | 1.143 | 15 | 2026-12-10 21:06 |
| SUI/USDT | B | compra | sim | proximo | 6.43 | 3.60 | -1.00 | 2.701 | 0.18 | 1 | 2026-12-10 19:06 |
| SUI/USDT | B | compra | nao | proximo | 3.64 | 0.94 | +0.94 | 0.229 | 1.289 | 1 | 2026-12-10 08:06 |
| WLD/USDT | B | venda | nao | proximo | 1.02 | 1.02 | +1.02 | 0.359 | 1.215 | 7 | 2026-12-10 06:06 |
| UNI/USDT | B | compra | nao | proximo | 0.15 | 0.11 | +0.11 | 0.275 | 0.198 | 1 | 2026-12-10 04:06 |
| XRP/USDT | B | venda | nao | proximo | 1.71 | 1.53 | -1.00 | 1.02 | 0.976 | 4 | 2026-12-09 22:06 |
| WLD/USDT | B | venda | nao | proximo | 1.64 | 1.03 | +1.03 | 0.029 | 1.034 | 1 | 2026-12-09 22:06 |
| SOL/USDT | B | compra | nao | proximo | 1.58 | 0.16 | -1.00 | 1.724 | 0.089 | 1 | 2026-12-09 21:06 |
| ETH/USDT | B | compra | nao | proximo | 1.14 | 0.44 | -1.00 | 1.089 | 0.383 | 5 | 2026-12-09 18:06 |
| SUI/USDT | B | compra | nao | proximo | 1.40 | 0.03 | +0.03 | 0.672 | 0.194 | 1 | 2026-12-09 18:06 |
