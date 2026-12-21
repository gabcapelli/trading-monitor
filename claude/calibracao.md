# Calibracao — registro mecanico de sinais (atualizado 2026-12-21 03:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 170 | 169 | 52 (31%) | +27.36R (+0.162R/sinal) |
| Descartados por R:R baixo | 930 | 923 | 586 (63%) | -46.53R (-0.050R/sinal) |
| TODOS | 1100 | 1092 | 638 (58%) | -19.17R (-0.018R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=638, mediana 0.34R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=454, mediana 0.37R, 17% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC/USDT | B | compra | nao | proximo | 3.30 | 0.47 | aberto | 0.373 | 0.387 | — | 2026-12-21 02:06 |
| DOGE/USDT | B | compra | sim | proximo | 3.52 | 3.52 | aberto | 0.869 | 0.478 | — | 2026-12-20 23:06 |
| SUI/USDT | B | compra | nao | proximo | 3.46 | 0.08 | +0.08 | 0.312 | 0.598 | 1 | 2026-12-20 23:06 |
| SOL/USDT | B | compra | nao | proximo | 1.28 | 1.12 | -1.00 | 1.083 | 0.033 | 2 | 2026-12-20 21:06 |
| XRP/USDT | B | compra | nao | proximo | 3.25 | 0.42 | +0.42 | 0.037 | 0.881 | 1 | 2026-12-20 14:06 |
| BTC/USDT | B | compra | nao | proximo | 1.14 | 0.44 | +0.44 | 0.189 | 1.651 | 1 | 2026-12-20 13:06 |
| ARB/USDT | A | compra | nao | proximo | 0.50 | 0.43 | +0.43 | 0.581 | 1.904 | 1 | 2026-12-19 23:06 |
| XRP/USDT | A | compra | nao | proximo | 0.18 | 0.18 | +0.18 | 0.45 | 1.438 | 1 | 2026-12-19 04:06 |
| XRP/USDT | B | venda | nao | proximo | 4.95 | 1.01 | -1.00 | 1.031 | 0.236 | 2 | 2026-12-19 00:06 |
| BTC/USDT | B | compra | nao | proximo | 0.31 | 0.31 | +0.31 | 0.412 | 0.405 | 6 | 2026-12-18 23:06 |
| XRP/USDT | B | compra | nao | proximo | 1.10 | 0.02 | +0.02 | 0.155 | 1.341 | 1 | 2026-12-18 22:06 |
| BTC/USDT | B | venda | nao | proximo | 4.03 | 1.40 | -1.00 | 1.47 | 0.247 | 2 | 2026-12-18 20:06 |
| SOL/USDT | B | venda | nao | proximo | 4.00 | 0.74 | -1.00 | 2.537 | 0.295 | 2 | 2026-12-18 20:06 |
| LINK/USDT | B | venda | nao | proximo | 1.83 | 1.83 | -1.00 | 1.216 | 0.268 | 4 | 2026-12-18 15:06 |
| XRP/USDT | B | compra | nao | proximo | 2.63 | 0.25 | +0.25 | 0.578 | 0.598 | 1 | 2026-12-18 13:06 |
| SUI/USDT | B | compra | nao | proximo | 0.59 | 0.59 | +0.59 | 0.387 | 0.763 | 1 | 2026-12-18 13:06 |
| ARB/USDT | B | compra | nao | proximo | 1.90 | 1.90 | +1.90 | 0.706 | 2.186 | 2 | 2026-12-18 10:06 |
| UNI/USDT | B | venda | nao | proximo | 0.93 | 0.86 | +0.86 | 0.123 | 0.907 | 1 | 2026-12-18 10:06 |
| XRP/USDT | B | venda | nao | proximo | 0.22 | 0.22 | +0.22 | 0.654 | 0.784 | 1 | 2026-12-18 09:06 |
| DOGE/USDT | B | venda | nao | proximo | 2.10 | 0.80 | +0.80 | 0.949 | 2.798 | 2 | 2026-12-18 09:06 |
| SUI/USDT | B | compra | sim | proximo | 4.65 | 4.65 | -1.00 | 1.206 | 0.592 | 3 | 2026-12-18 08:06 |
| XRP/USDT | A | venda | nao | proximo | 0.11 | 0.11 | -1.00 | 2.124 | 0.558 | 1 | 2026-12-18 07:06 |
| UNI/USDT | B | venda | nao | proximo | 1.90 | 1.77 | -1.00 | 1.011 | 1.349 | 2 | 2026-12-18 06:06 |
| UNI/USDT | B | venda | nao | proximo | 0.49 | 0.49 | +0.49 | 0.325 | 0.569 | 1 | 2026-12-18 02:06 |
| DOGE/USDT | B | venda | nao | proximo | 0.50 | 0.03 | +0.03 | 0.348 | 0.227 | 1 | 2026-12-18 00:06 |
