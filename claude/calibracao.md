# Calibracao — registro mecanico de sinais (atualizado 2026-12-13 19:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 162 | 162 | 50 (31%) | +26.68R (+0.165R/sinal) |
| Descartados por R:R baixo | 870 | 861 | 548 (64%) | -37.86R (-0.044R/sinal) |
| TODOS | 1032 | 1023 | 598 (58%) | -11.17R (-0.011R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=598, mediana 0.33R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=425, mediana 0.37R, 18% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ETH/USDT | B | compra | nao | proximo | 1.43 | 0.16 | +0.16 | 0.827 | 0.342 | 1 | 2026-12-13 18:06 |
| ETH/USDT | B | venda | nao | proximo | 0.18 | 0.18 | aberto | 0.881 | 0.137 | — | 2026-12-13 14:06 |
| WLD/USDT | B | venda | nao | proximo | 2.33 | 0.57 | aberto | 0.642 | 0.169 | — | 2026-12-13 14:06 |
| DOGE/USDT | B | compra | nao | proximo | 4.49 | 0.58 | +0.58 | 0.116 | 0.659 | 1 | 2026-12-13 12:06 |
| XRP/USDT | B | compra | nao | proximo | 3.82 | 0.28 | +0.28 | 0.344 | 1.033 | 1 | 2026-12-13 10:06 |
| WLD/USDT | B | venda | sim | proximo | 5.59 | 2.39 | -1.00 | 1.658 | 0.614 | 1 | 2026-12-13 08:06 |
| DOGE/USDT | B | compra | nao | proximo | 0.23 | 0.23 | +0.23 | 0.817 | 0.771 | 1 | 2026-12-13 00:06 |
| DOGE/USDT | B | compra | nao | proximo | 0.91 | 0.35 | +0.35 | 0.088 | 0.441 | 1 | 2026-12-12 22:06 |
| UNI/USDT | B | compra | nao | proximo | 0.30 | 0.11 | +0.11 | 0.106 | 0.744 | 1 | 2026-12-12 22:06 |
| LINK/USDT | A | venda | nao | proximo | 0.45 | 0.39 | -1.00 | 1.135 | 0.059 | 1 | 2026-12-12 21:06 |
| XRP/USDT | B | compra | nao | proximo | 1.58 | 0.47 | +0.47 | 0.475 | 0.765 | 2 | 2026-12-12 17:06 |
| DOGE/USDT | B | compra | nao | proximo | 1.26 | 0.72 | -1.00 | 1.347 | 0.544 | 4 | 2026-12-12 17:06 |
| BTC/USDT | B | venda | nao | proximo | 2.02 | 1.63 | +1.63 | 0.692 | 1.977 | 7 | 2026-12-12 14:06 |
| DOGE/USDT | B | compra | nao | proximo | 0.74 | 0.74 | +0.74 | 0.0 | 1.577 | 1 | 2026-12-12 11:06 |
| ARB/USDT | B | compra | nao | proximo | 9.68 | 0.37 | +0.37 | 0.169 | 1.383 | 1 | 2026-12-12 09:06 |
| XRP/USDT | B | compra | nao | proximo | 0.91 | 0.91 | +0.91 | 0.439 | 1.114 | 2 | 2026-12-12 08:06 |
| DOGE/USDT | B | compra | nao | proximo | 1.00 | 1.00 | -1.00 | 1.093 | 0.856 | 4 | 2026-12-12 06:06 |
| ETH/USDT | A | compra | nao | proximo | 2.04 | 0.08 | +0.08 | 0.099 | 1.593 | 1 | 2026-12-12 01:06 |
| DOGE/USDT | A | compra | nao | proximo | 0.19 | 0.19 | +0.19 | 0.077 | 0.85 | 1 | 2026-12-12 00:06 |
| WLD/USDT | B | compra | nao | proximo | 1.37 | 0.60 | +0.60 | 0.343 | 1.114 | 1 | 2026-12-12 00:06 |
| UNI/USDT | B | compra | nao | proximo | 0.60 | 0.60 | +0.60 | 0.217 | 1.63 | 1 | 2026-12-12 00:06 |
| BTC/USDT | A | compra | nao | proximo | 0.02 | 0.02 | +0.02 | 0.347 | 0.344 | 1 | 2026-12-11 23:06 |
| ARB/USDT | B | compra | nao | proximo | 0.81 | 0.41 | +0.41 | 0.303 | 0.53 | 1 | 2026-12-11 19:06 |
| WLD/USDT | B | compra | nao | proximo | 1.17 | 1.17 | +1.17 | 0.365 | 1.314 | 2 | 2026-12-11 18:06 |
| SUI/USDT | B | compra | nao | proximo | 1.30 | 1.30 | +1.30 | 0.337 | 1.685 | 4 | 2026-12-11 18:06 |
