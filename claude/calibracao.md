# Calibracao — registro mecanico de sinais (atualizado 2026-12-21 23:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 174 | 173 | 52 (30%) | +23.36R (+0.135R/sinal) |
| Descartados por R:R baixo | 940 | 932 | 591 (63%) | -48.05R (-0.052R/sinal) |
| TODOS | 1114 | 1105 | 643 (58%) | -24.69R (-0.022R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=643, mediana 0.34R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=462, mediana 0.37R, 18% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ETH/USDT | B | venda | sim | proximo | 3.85 | 2.26 | aberto | 0.935 | 1.17 | — | 2026-12-21 22:06 |
| WLD/USDT | B | venda | nao | proximo | 2.66 | 0.28 | +0.28 | 0.198 | 0.764 | 1 | 2026-12-21 22:06 |
| DOGE/USDT | B | compra | nao | proximo | 0.83 | 0.77 | aberto | 0.973 | 0.725 | — | 2026-12-21 19:06 |
| LINK/USDT | B | venda | sim | proximo | 4.42 | 4.42 | -1.00 | 1.98 | 2.31 | 3 | 2026-12-21 17:06 |
| LINK/USDT | B | venda | sim | proximo | 2.82 | 2.82 | -1.00 | 1.568 | 1.376 | 5 | 2026-12-21 15:06 |
| XRP/USDT | B | compra | nao | proximo | 2.42 | 0.76 | -1.00 | 1.198 | 0.068 | 3 | 2026-12-21 14:06 |
| ARB/USDT | B | compra | sim | proximo | 9.14 | 4.44 | -1.00 | 2.58 | 0.747 | 4 | 2026-12-21 14:06 |
| LINK/USDT | B | venda | nao | proximo | 0.87 | 0.87 | +0.87 | 0.196 | 1.399 | 1 | 2026-12-21 13:06 |
| LINK/USDT | B | venda | nao | proximo | 0.70 | 0.70 | +0.70 | 0.648 | 1.364 | 2 | 2026-12-21 10:06 |
| DOGE/USDT | B | compra | nao | proximo | 2.14 | 0.22 | -1.00 | 1.301 | 0.136 | 3 | 2026-12-21 09:06 |
| ETH/USDT | B | venda | nao | proximo | 1.97 | 1.97 | aberto | 0.254 | 0.899 | — | 2026-12-21 06:06 |
| XRP/USDT | B | venda | nao | proximo | 1.25 | 0.16 | +0.16 | 0.315 | 0.256 | 2 | 2026-12-21 06:06 |
| WLD/USDT | B | venda | nao | proximo | 0.49 | 0.49 | -1.00 | 1.151 | 0.0 | 1 | 2026-12-21 06:06 |
| SUI/USDT | B | compra | nao | proximo | 0.77 | 0.77 | -1.00 | 2.365 | 0.023 | 1 | 2026-12-21 05:06 |
| BTC/USDT | B | compra | nao | proximo | 3.30 | 0.47 | +0.47 | 0.373 | 0.954 | 2 | 2026-12-21 02:06 |
| DOGE/USDT | B | compra | sim | proximo | 3.52 | 3.52 | -1.00 | 1.043 | 0.956 | 7 | 2026-12-20 23:06 |
| SUI/USDT | B | compra | nao | proximo | 3.46 | 0.08 | +0.08 | 0.312 | 0.598 | 1 | 2026-12-20 23:06 |
| SOL/USDT | B | compra | nao | proximo | 1.28 | 1.12 | -1.00 | 1.083 | 0.033 | 2 | 2026-12-20 21:06 |
| XRP/USDT | B | compra | nao | proximo | 3.25 | 0.42 | +0.42 | 0.037 | 0.881 | 1 | 2026-12-20 14:06 |
| BTC/USDT | B | compra | nao | proximo | 1.14 | 0.44 | +0.44 | 0.189 | 1.651 | 1 | 2026-12-20 13:06 |
| ARB/USDT | A | compra | nao | proximo | 0.50 | 0.43 | +0.43 | 0.581 | 1.904 | 1 | 2026-12-19 23:06 |
| XRP/USDT | A | compra | nao | proximo | 0.18 | 0.18 | +0.18 | 0.45 | 1.438 | 1 | 2026-12-19 04:06 |
| XRP/USDT | B | venda | nao | proximo | 4.95 | 1.01 | -1.00 | 1.031 | 0.236 | 2 | 2026-12-19 00:06 |
| BTC/USDT | B | compra | nao | proximo | 0.31 | 0.31 | +0.31 | 0.412 | 0.405 | 6 | 2026-12-18 23:06 |
| XRP/USDT | B | compra | nao | proximo | 1.10 | 0.02 | +0.02 | 0.155 | 1.341 | 1 | 2026-12-18 22:06 |
