# Calibracao — registro mecanico de sinais (atualizado 2026-12-29 11:20 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 184 | 183 | 54 (30%) | +21.99R (+0.120R/sinal) |
| Descartados por R:R baixo | 1039 | 1031 | 667 (65%) | -36.63R (-0.036R/sinal) |
| TODOS | 1223 | 1214 | 721 (59%) | -14.64R (-0.012R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=721, mediana 0.34R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=493, mediana 0.37R, 17% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SOL/USDT | B | compra | nao | proximo | 3.47 | 1.05 | aberto | 0.935 | 0.156 | — | 2026-12-29 10:06 |
| LINK/USDT | B | compra | nao | proximo | 4.33 | 1.23 | aberto | 0.745 | 0.157 | — | 2026-12-29 09:06 |
| XRP/USDT | B | venda | nao | proximo | 0.10 | 0.10 | +0.10 | 0.52 | 0.26 | 1 | 2026-12-29 08:06 |
| SUI/USDT | B | venda | nao | proximo | 1.59 | 0.10 | +0.10 | 0.536 | 0.298 | 1 | 2026-12-29 08:06 |
| SOL/USDT | B | venda | nao | proximo | 2.21 | 0.08 | +0.08 | 0.828 | 0.532 | 1 | 2026-12-29 05:06 |
| SOL/USDT | B | venda | nao | proximo | 5.47 | 0.87 | +0.87 | 0.47 | 1.981 | 2 | 2026-12-29 03:06 |
| LINK/USDT | B | venda | nao | proximo | 3.93 | 0.51 | +0.51 | 0.264 | 1.556 | 2 | 2026-12-29 03:06 |
| ETH/USDT | B | venda | nao | proximo | 10.12 | 1.51 | -1.00 | 1.142 | 1.26 | 1 | 2026-12-29 02:06 |
| LINK/USDT | B | compra | sim | proximo | 5.11 | 2.35 | +2.35 | 0.621 | 2.625 | 3 | 2026-12-28 23:06 |
| SOL/USDT | B | venda | nao | proximo | 2.28 | 0.13 | +0.13 | 0.867 | 0.226 | 1 | 2026-12-28 22:06 |
| SUI/USDT | B | venda | nao | proximo | 1.96 | 0.06 | -1.00 | 1.026 | 0.209 | 1 | 2026-12-28 22:06 |
| SOL/USDT | B | compra | nao | proximo | 4.44 | 0.81 | +0.81 | 0.37 | 1.626 | 1 | 2026-12-28 20:06 |
| BTC/USDT | B | venda | nao | proximo | 1.39 | 0.01 | +0.01 | 0.581 | 0.521 | 1 | 2026-12-28 19:06 |
| ARB/USDT | B | compra | sim | proximo | 15.60 | 15.60 | aberto | 0.219 | 8.761 | — | 2026-12-28 15:06 |
| SOL/USDT | B | compra | nao | proximo | 0.46 | 0.37 | +0.37 | 0.292 | 0.799 | 4 | 2026-12-28 14:06 |
| LINK/USDT | B | compra | sim | proximo | 6.87 | 3.82 | -1.00 | 1.134 | 0.072 | 3 | 2026-12-28 14:06 |
| WLD/USDT | A | venda | nao | proximo | 0.74 | 0.06 | +0.06 | 0.442 | 0.236 | 1 | 2026-12-28 13:06 |
| ETH/USDT | B | compra | nao | proximo | 9.75 | 0.50 | +0.50 | 0.048 | 2.177 | 1 | 2026-12-28 10:06 |
| SOL/USDT | B | venda | nao | proximo | 2.06 | 1.99 | -1.00 | 1.199 | 0.375 | 1 | 2026-12-28 08:06 |
| ARB/USDT | B | compra | sim | proximo | 11.92 | 8.97 | -1.00 | 1.144 | 0.533 | 1 | 2026-12-28 08:06 |
| UNI/USDT | B | venda | nao | proximo | 0.89 | 0.89 | +0.89 | 0.156 | 1.85 | 1 | 2026-12-28 03:06 |
| BTC/USDT | B | venda | nao | proximo | 0.49 | 0.49 | +0.49 | 0.403 | 0.749 | 2 | 2026-12-28 02:06 |
| BTC/USDT | B | venda | nao | proximo | 0.85 | 0.85 | +0.85 | 0.313 | 1.059 | 4 | 2026-12-28 00:06 |
| SOL/USDT | A | venda | nao | proximo | 0.94 | 0.94 | +0.94 | 0.65 | 2.066 | 5 | 2026-12-28 00:06 |
| WLD/USDT | A | venda | nao | proximo | 1.02 | 1.02 | +1.02 | 0.688 | 1.514 | 5 | 2026-12-28 00:06 |
