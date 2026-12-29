# Calibracao — registro mecanico de sinais (atualizado 2026-12-29 00:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 184 | 182 | 53 (29%) | +19.64R (+0.108R/sinal) |
| Descartados por R:R baixo | 1031 | 1025 | 662 (65%) | -37.30R (-0.036R/sinal) |
| TODOS | 1215 | 1207 | 715 (59%) | -17.66R (-0.015R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=715, mediana 0.34R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=492, mediana 0.37R, 17% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LINK/USDT | B | compra | sim | proximo | 5.11 | 2.35 | aberto | 0.621 | 0.543 | — | 2026-12-28 23:06 |
| SOL/USDT | B | venda | nao | proximo | 2.28 | 0.13 | +0.13 | 0.867 | 0.226 | 1 | 2026-12-28 22:06 |
| SUI/USDT | B | venda | nao | proximo | 1.96 | 0.06 | -1.00 | 1.026 | 0.209 | 1 | 2026-12-28 22:06 |
| SOL/USDT | B | compra | nao | proximo | 4.44 | 0.81 | +0.81 | 0.37 | 1.626 | 1 | 2026-12-28 20:06 |
| BTC/USDT | B | venda | nao | proximo | 1.39 | 0.01 | +0.01 | 0.581 | 0.521 | 1 | 2026-12-28 19:06 |
| ARB/USDT | B | compra | sim | proximo | 15.60 | 15.60 | aberto | 0.219 | 6.161 | — | 2026-12-28 15:06 |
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
| DOGE/USDT | B | venda | nao | proximo | 0.33 | 0.33 | +0.33 | 0.12 | 0.77 | 1 | 2026-12-27 23:06 |
| UNI/USDT | B | venda | nao | proximo | 0.40 | 0.40 | +0.40 | 0.238 | 0.746 | 1 | 2026-12-27 23:06 |
| BTC/USDT | B | venda | nao | proximo | 0.79 | 0.79 | +0.79 | 0.2 | 1.68 | 1 | 2026-12-27 20:06 |
| UNI/USDT | B | venda | nao | proximo | 1.07 | 1.07 | +1.07 | 0.555 | 1.387 | 2 | 2026-12-27 19:06 |
| ARB/USDT | B | venda | nao | proximo | 0.26 | 0.01 | +0.01 | 0.44 | 0.56 | 1 | 2026-12-27 18:06 |
| DOGE/USDT | B | venda | nao | proximo | 6.52 | 0.64 | +0.64 | 0.296 | 2.915 | 1 | 2026-12-27 17:06 |
| SUI/USDT | B | venda | nao | proximo | 1.55 | 0.19 | +0.19 | 0.348 | 0.269 | 1 | 2026-12-27 16:06 |
| ARB/USDT | B | compra | nao | proximo | 3.32 | 0.78 | -1.00 | 1.739 | 0.426 | 1 | 2026-12-27 13:06 |
