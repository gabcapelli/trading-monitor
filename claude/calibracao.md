# Calibracao — registro mecanico de sinais (atualizado 2026-12-31 09:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 188 | 186 | 55 (30%) | +22.11R (+0.119R/sinal) |
| Descartados por R:R baixo | 1060 | 1049 | 677 (65%) | -39.67R (-0.038R/sinal) |
| TODOS | 1248 | 1235 | 732 (59%) | -17.56R (-0.014R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=732, mediana 0.34R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=503, mediana 0.37R, 17% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| XRP/USDT | B | venda | nao | proximo | 2.62 | 1.60 | -1.00 | 1.069 | 0.113 | 1 | 2026-12-31 08:06 |
| DOGE/USDT | B | venda | nao | proximo | 7.96 | 0.54 | aberto | 0.474 | 0.379 | — | 2026-12-31 08:06 |
| LINK/USDT | B | venda | nao | proximo | 6.96 | 0.74 | -1.00 | 1.093 | 0.226 | 1 | 2026-12-31 08:06 |
| ARB/USDT | B | venda | sim | proximo | 8.98 | 4.33 | aberto | 0.269 | 2.135 | — | 2026-12-31 06:06 |
| SUI/USDT | B | venda | nao | proximo | 5.11 | 0.01 | +0.01 | 0.205 | 0.968 | 1 | 2026-12-31 06:06 |
| LINK/USDT | B | venda | nao | proximo | 6.26 | 1.34 | aberto | 0.313 | 0.939 | — | 2026-12-31 06:06 |
| ARB/USDT | B | venda | sim | proximo | 6.98 | 3.76 | aberto | 0.264 | 2.242 | — | 2026-12-31 04:06 |
| LINK/USDT | B | venda | nao | proximo | 6.47 | 0.27 | +0.27 | 0.324 | 0.62 | 1 | 2026-12-31 04:06 |
| SOL/USDT | A | compra | nao | proximo | 0.53 | 0.24 | -1.00 | 1.058 | 0.068 | 6 | 2026-12-31 00:06 |
| DOGE/USDT | B | venda | nao | proximo | 3.17 | 1.18 | aberto | 0.947 | 0.162 | — | 2026-12-30 23:06 |
| ARB/USDT | B | venda | nao | proximo | 2.76 | 1.47 | aberto | 0.605 | 0.856 | — | 2026-12-30 23:06 |
| UNI/USDT | A | compra | nao | proximo | — | — | aberto | 0.412 | 2.697 | — | 2026-12-30 21:06 |
| BTC/USDT | B | compra | nao | proximo | 0.58 | 0.16 | +0.16 | 0.103 | 1.711 | 1 | 2026-12-30 19:06 |
| DOGE/USDT | B | venda | nao | proximo | 1.07 | 0.51 | +0.51 | 0.134 | 0.908 | 1 | 2026-12-30 15:06 |
| UNI/USDT | A | compra | nao | proximo | 3.27 | 0.80 | +0.80 | 0.021 | 3.231 | 1 | 2026-12-30 11:06 |
| SOL/USDT | B | venda | nao | proximo | 4.12 | 0.54 | +0.54 | 0.321 | 0.589 | 2 | 2026-12-30 09:06 |
| SUI/USDT | B | compra | nao | proximo | 0.95 | 0.95 | -1.00 | 1.453 | 0.919 | 5 | 2026-12-30 08:06 |
| ETH/USDT | B | venda | nao | proximo | 3.14 | 0.52 | -1.00 | 1.486 | 0.24 | 2 | 2026-12-30 07:06 |
| SUI/USDT | B | compra | nao | proximo | 0.97 | 0.97 | -1.00 | 1.398 | 0.938 | 7 | 2026-12-30 06:06 |
| UNI/USDT | A | compra | sim | proximo | 4.54 | 2.12 | +2.12 | 0.666 | 4.503 | 6 | 2026-12-30 06:06 |
| SOL/USDT | B | venda | nao | proximo | 3.29 | 0.38 | +0.38 | 0.308 | 0.497 | 1 | 2026-12-30 04:06 |
| XRP/USDT | B | venda | sim | proximo | 2.21 | 2.21 | -1.00 | 1.251 | 0.233 | 3 | 2026-12-30 04:06 |
| WLD/USDT | B | venda | nao | proximo | 3.94 | 0.82 | +0.82 | 0.328 | 0.985 | 1 | 2026-12-29 22:06 |
| ETH/USDT | A | venda | nao | proximo | 3.05 | 1.27 | -1.00 | 1.259 | 0.334 | 1 | 2026-12-29 21:06 |
| ARB/USDT | A | venda | nao | proximo | 0.42 | 0.42 | +0.42 | 0.177 | 0.637 | 1 | 2026-12-29 15:06 |
