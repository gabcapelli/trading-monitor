# Calibracao — registro mecanico de sinais (atualizado 2026-12-11 11:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 161 | 160 | 50 (31%) | +28.68R (+0.179R/sinal) |
| Descartados por R:R baixo | 845 | 836 | 529 (63%) | -42.06R (-0.050R/sinal) |
| TODOS | 1006 | 996 | 579 (58%) | -13.38R (-0.013R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=579, mediana 0.33R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=417, mediana 0.37R, 18% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ARB/USDT | B | compra | nao | proximo | 1.13 | 1.13 | aberto | 0.995 | 0.344 | — | 2026-12-11 10:06 |
| XRP/USDT | B | compra | nao | proximo | 4.08 | 0.52 | -1.00 | 1.673 | 0.393 | 4 | 2026-12-11 07:06 |
| WLD/USDT | B | compra | nao | proximo | 1.29 | 1.29 | aberto | 0.575 | 0.767 | — | 2026-12-11 07:06 |
| UNI/USDT | A | venda | sim | proximo | 5.43 | 5.43 | -1.00 | 1.531 | 0.318 | 1 | 2026-12-11 05:06 |
| XRP/USDT | B | compra | nao | proximo | 3.10 | 0.13 | +0.13 | 0.551 | 0.169 | 1 | 2026-12-10 22:06 |
| WLD/USDT | B | compra | sim | proximo | 2.69 | 2.18 | aberto | 0.874 | 1.143 | — | 2026-12-10 21:06 |
| SUI/USDT | B | compra | sim | proximo | 6.43 | 3.60 | -1.00 | 2.701 | 0.18 | 1 | 2026-12-10 19:06 |
| SUI/USDT | B | compra | nao | proximo | 3.64 | 0.94 | +0.94 | 0.229 | 1.289 | 1 | 2026-12-10 08:06 |
| WLD/USDT | B | venda | nao | proximo | 1.02 | 1.02 | +1.02 | 0.359 | 1.215 | 7 | 2026-12-10 06:06 |
| UNI/USDT | B | compra | nao | proximo | 0.15 | 0.11 | +0.11 | 0.275 | 0.198 | 1 | 2026-12-10 04:06 |
| XRP/USDT | B | venda | nao | proximo | 1.71 | 1.53 | -1.00 | 1.02 | 0.976 | 4 | 2026-12-09 22:06 |
| WLD/USDT | B | venda | nao | proximo | 1.64 | 1.03 | +1.03 | 0.029 | 1.034 | 1 | 2026-12-09 22:06 |
| SOL/USDT | B | compra | nao | proximo | 1.58 | 0.16 | -1.00 | 1.724 | 0.089 | 1 | 2026-12-09 21:06 |
| ETH/USDT | B | compra | nao | proximo | 1.14 | 0.44 | -1.00 | 1.089 | 0.383 | 5 | 2026-12-09 18:06 |
| SUI/USDT | B | compra | nao | proximo | 1.40 | 0.03 | +0.03 | 0.672 | 0.194 | 1 | 2026-12-09 18:06 |
| SOL/USDT | B | venda | nao | proximo | 3.44 | 1.87 | +1.87 | 0.601 | 1.956 | 9 | 2026-12-09 14:06 |
| DOGE/USDT | B | venda | sim | proximo | 3.01 | 2.23 | +2.23 | 0.093 | 2.834 | 4 | 2026-12-09 13:06 |
| XRP/USDT | B | venda | nao | proximo | 2.68 | 1.95 | -1.00 | 2.629 | 0.151 | 1 | 2026-12-09 11:06 |
| SUI/USDT | B | venda | nao | proximo | 3.57 | 1.29 | -1.00 | 3.276 | 0.096 | 1 | 2026-12-09 11:06 |
| BTC/USDT | B | venda | nao | proximo | 2.56 | 1.77 | -1.00 | 2.12 | 0.041 | 1 | 2026-12-09 07:06 |
| SUI/USDT | B | compra | nao | proximo | 2.01 | 1.26 | -1.00 | 1.707 | 0.384 | 1 | 2026-12-08 23:06 |
| LINK/USDT | A | venda | nao | proximo | 1.93 | 1.93 | -1.00 | 2.745 | 0.957 | 3 | 2026-12-08 13:06 |
| SUI/USDT | A | compra | nao | proximo | 1.54 | 1.16 | +1.16 | 0.998 | 1.214 | 2 | 2026-12-08 08:06 |
| ARB/USDT | B | compra | nao | proximo | 0.51 | 0.20 | -1.00 | 1.126 | 0.151 | 1 | 2026-12-08 06:06 |
| SUI/USDT | B | compra | nao | proximo | 0.31 | 0.31 | +0.31 | 0.157 | 0.871 | 1 | 2026-12-08 06:06 |
