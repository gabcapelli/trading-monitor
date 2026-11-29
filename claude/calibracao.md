# Calibracao — registro mecanico de sinais (atualizado 2026-11-29 14:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 144 | 144 | 45 (31%) | +25.97R (+0.180R/sinal) |
| Descartados por R:R baixo | 746 | 740 | 470 (64%) | -31.37R (-0.042R/sinal) |
| TODOS | 890 | 884 | 515 (58%) | -5.40R (-0.006R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=515, mediana 0.32R, maximo 0.99R, 8% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=369, mediana 0.38R, 19% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SOL/USDT | B | compra | nao | proximo | 0.54 | 0.17 | +0.17 | 0.116 | 0.571 | 1 | 2026-11-29 11:06 |
| SUI/USDT | B | compra | nao | proximo | 1.66 | 0.92 | aberto | 0.222 | 0.605 | — | 2026-11-29 11:06 |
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
| ETH/USDT | B | compra | sim | proximo | 3.53 | 3.53 | -1.00 | 1.955 | 0.27 | 1 | 2026-11-28 07:06 |
| SOL/USDT | B | compra | nao | proximo | 2.70 | 0.03 | -1.00 | 2.132 | 0.219 | 1 | 2026-11-28 04:06 |
| UNI/USDT | B | compra | nao | proximo | 3.85 | 0.80 | +0.80 | 0.602 | 1.063 | 6 | 2026-11-28 04:06 |
| XRP/USDT | B | compra | nao | proximo | 0.89 | 0.89 | -1.00 | 1.996 | 0.521 | 2 | 2026-11-28 01:06 |
| DOGE/USDT | B | compra | nao | proximo | 0.92 | 0.92 | -1.00 | 1.09 | 0.223 | 1 | 2026-11-28 01:06 |
| XRP/USDT | B | compra | nao | proximo | 0.05 | 0.05 | +0.05 | 0.724 | 0.256 | 1 | 2026-11-27 23:06 |
| DOGE/USDT | B | compra | nao | proximo | 0.25 | 0.25 | +0.25 | 0.959 | 0.329 | 1 | 2026-11-27 23:06 |
| SOL/USDT | B | venda | nao | proximo | 6.65 | 0.57 | +0.57 | 0.498 | 1.992 | 2 | 2026-11-27 18:06 |
| SOL/USDT | B | compra | nao | proximo | 2.16 | 0.70 | -1.00 | 1.336 | 0.473 | 12 | 2026-11-27 15:06 |
| DOGE/USDT | B | compra | nao | proximo | 1.58 | 1.58 | -1.00 | 1.738 | 0.311 | 12 | 2026-11-27 15:06 |
| ARB/USDT | B | venda | nao | proximo | 1.99 | 1.73 | +1.73 | 0.848 | 1.949 | 12 | 2026-11-27 14:06 |
| ETH/USDT | B | compra | nao | proximo | 2.02 | 0.40 | -1.00 | 1.505 | 0.374 | 41 | 2026-11-27 13:06 |
