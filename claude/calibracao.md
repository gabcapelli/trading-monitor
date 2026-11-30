# Calibracao — registro mecanico de sinais (atualizado 2026-11-30 06:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 144 | 144 | 45 (31%) | +25.97R (+0.180R/sinal) |
| Descartados por R:R baixo | 758 | 752 | 478 (64%) | -33.89R (-0.045R/sinal) |
| TODOS | 902 | 896 | 523 (58%) | -7.93R (-0.009R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=523, mediana 0.32R, maximo 0.99R, 8% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=373, mediana 0.38R, 19% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UNI/USDT | B | compra | nao | proximo | 0.56 | 0.35 | aberto | 0.867 | 0.112 | — | 2026-11-30 04:06 |
| BTC/USDT | B | compra | nao | proximo | 0.91 | 0.42 | -1.00 | 1.411 | 0.369 | 5 | 2026-11-30 00:05 |
| XRP/USDT | B | venda | nao | proximo | 1.81 | 0.17 | +0.17 | 0.812 | 0.226 | 1 | 2026-11-29 23:06 |
| SUI/USDT | B | venda | nao | proximo | 2.29 | 0.13 | +0.13 | 0.728 | 0.328 | 1 | 2026-11-29 23:06 |
| BTC/USDT | B | compra | nao | proximo | 1.95 | 0.19 | -1.00 | 1.324 | 0.633 | 1 | 2026-11-29 22:06 |
| UNI/USDT | B | compra | nao | proximo | 2.93 | 1.22 | -1.00 | 1.671 | 0.998 | 1 | 2026-11-29 22:06 |
| ETH/USDT | B | compra | nao | proximo | 0.62 | 0.00 | +0.00 | 0.114 | 0.22 | 1 | 2026-11-29 21:06 |
| XRP/USDT | B | compra | nao | proximo | 0.85 | 0.10 | +0.10 | 0.187 | 0.125 | 1 | 2026-11-29 21:06 |
| SUI/USDT | B | compra | nao | proximo | 0.97 | 0.02 | +0.02 | 0.142 | 0.136 | 1 | 2026-11-29 21:06 |
| LINK/USDT | B | compra | nao | proximo | 1.07 | 0.03 | +0.03 | 0.26 | 0.079 | 1 | 2026-11-29 21:06 |
| LINK/USDT | B | venda | nao | proximo | 0.62 | 0.11 | +0.11 | 0.095 | 0.935 | 1 | 2026-11-29 19:06 |
| SOL/USDT | B | compra | nao | proximo | 1.65 | 0.13 | -1.00 | 2.647 | 0.122 | 3 | 2026-11-29 16:06 |
| SOL/USDT | B | compra | nao | proximo | 0.54 | 0.17 | +0.17 | 0.116 | 0.571 | 1 | 2026-11-29 11:06 |
| SUI/USDT | B | compra | nao | proximo | 1.66 | 0.92 | +0.92 | 0.222 | 1.157 | 5 | 2026-11-29 11:06 |
| UNI/USDT | B | compra | nao | proximo | 0.07 | 0.07 | +0.07 | 0.232 | 0.338 | 1 | 2026-11-29 11:06 |
| SOL/USDT | B | compra | nao | proximo | 0.66 | 0.23 | +0.23 | 0.29 | 1.422 | 2 | 2026-11-29 09:06 |
| UNI/USDT | B | compra | nao | proximo | 1.02 | 1.02 | +1.02 | 0.2 | 1.244 | 2 | 2026-11-29 09:06 |
| WLD/USDT | B | venda | nao | proximo | 1.12 | 0.28 | +0.28 | 0.04 | 0.76 | 1 | 2026-11-29 04:06 |
| XRP/USDT | B | compra | nao | proximo | 1.13 | 1.13 | -1.00 | 1.151 | 0.164 | 2 | 2026-11-29 03:06 |
| SUI/USDT | B | compra | nao | proximo | 11.00 | 1.03 | +1.03 | 0.165 | 2.274 | 1 | 2026-11-29 02:06 |
| XRP/USDT | B | venda | nao | proximo | 1.11 | 0.99 | +0.99 | 0.363 | 1.356 | 2 | 2026-11-29 00:06 |
| LINK/USDT | B | compra | sim | proximo | 3.55 | 2.32 | +2.32 | 0.296 | 2.937 | 3 | 2026-11-28 23:06 |
| LINK/USDT | B | compra | nao | proximo | 2.90 | 1.85 | +1.85 | 0.995 | 2.371 | 7 | 2026-11-28 19:06 |
| ETH/USDT | B | compra | sim | proximo | 3.54 | 3.54 | -1.00 | 1.631 | 0.181 | 3 | 2026-11-28 16:06 |
| UNI/USDT | B | compra | sim | proximo | 3.31 | 2.73 | -1.00 | 1.129 | 0.467 | 3 | 2026-11-28 16:06 |
