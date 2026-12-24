# Calibracao — registro mecanico de sinais (atualizado 2026-12-23 22:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 176 | 176 | 52 (30%) | +20.36R (+0.116R/sinal) |
| Descartados por R:R baixo | 970 | 962 | 614 (64%) | -43.97R (-0.046R/sinal) |
| TODOS | 1146 | 1138 | 666 (59%) | -23.61R (-0.021R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=666, mediana 0.34R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=472, mediana 0.37R, 18% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SOL/USDT | B | compra | nao | proximo | 1.24 | 0.28 | aberto | 0.656 | 0.244 | — | 2026-12-23 21:06 |
| LINK/USDT | B | venda | nao | proximo | 1.89 | 0.16 | -1.00 | 1.088 | 0.045 | 1 | 2026-12-23 19:06 |
| ARB/USDT | B | venda | nao | proximo | 2.50 | 1.97 | aberto | 0.909 | 0.463 | — | 2026-12-23 17:06 |
| ETH/USDT | B | venda | nao | proximo | 0.31 | 0.31 | +0.31 | 0.362 | 1.27 | 1 | 2026-12-23 11:06 |
| SOL/USDT | B | venda | nao | proximo | 0.70 | 0.30 | +0.30 | 0.409 | 0.681 | 1 | 2026-12-23 11:06 |
| ARB/USDT | B | venda | nao | proximo | 0.70 | 0.27 | +0.27 | 0.275 | 0.801 | 1 | 2026-12-23 11:06 |
| LINK/USDT | B | venda | nao | proximo | 1.16 | 0.16 | +0.16 | 0.201 | 0.294 | 1 | 2026-12-23 08:06 |
| SUI/USDT | B | compra | nao | proximo | 5.31 | 0.15 | +0.15 | 0.231 | 0.693 | 1 | 2026-12-23 05:06 |
| XRP/USDT | B | compra | nao | proximo | 5.75 | 1.09 | +1.09 | 0.8 | 1.469 | 3 | 2026-12-23 02:06 |
| SOL/USDT | B | venda | nao | proximo | 2.04 | 0.05 | +0.05 | 0.619 | 0.129 | 1 | 2026-12-23 01:06 |
| BTC/USDT | B | venda | nao | proximo | 4.71 | 1.37 | +1.37 | 0.656 | 2.041 | 13 | 2026-12-22 23:06 |
| SOL/USDT | B | venda | nao | proximo | 3.54 | 0.16 | +0.16 | 0.132 | 1.48 | 1 | 2026-12-22 23:06 |
| LINK/USDT | B | venda | nao | proximo | 3.33 | 0.53 | +0.53 | 0.157 | 1.594 | 1 | 2026-12-22 23:06 |
| SOL/USDT | B | venda | nao | proximo | 2.38 | 0.41 | +0.41 | 0.072 | 0.742 | 1 | 2026-12-22 21:06 |
| XRP/USDT | B | venda | nao | proximo | 3.68 | 0.23 | +0.23 | 0.05 | 0.875 | 1 | 2026-12-22 21:06 |
| XRP/USDT | B | compra | nao | proximo | 0.25 | 0.02 | +0.02 | 0.306 | 0.775 | 1 | 2026-12-22 19:06 |
| UNI/USDT | B | compra | nao | proximo | 0.08 | 0.08 | +0.08 | 0.207 | 0.519 | 1 | 2026-12-22 19:06 |
| SUI/USDT | B | compra | nao | proximo | 1.04 | 0.79 | +0.79 | 0.124 | 0.802 | 1 | 2026-12-22 18:06 |
| SOL/USDT | B | compra | nao | proximo | 0.82 | 0.82 | +0.82 | 0.337 | 1.026 | 1 | 2026-12-22 16:06 |
| UNI/USDT | B | venda | nao | proximo | 0.08 | 0.08 | -1.00 | 1.174 | 0.218 | 1 | 2026-12-22 15:06 |
| ETH/USDT | B | venda | nao | proximo | 0.77 | 0.10 | +0.10 | 0.022 | 1.309 | 1 | 2026-12-22 14:06 |
| DOGE/USDT | B | compra | nao | proximo | 1.54 | 1.19 | -1.00 | 1.042 | 0.645 | 3 | 2026-12-22 12:06 |
| ETH/USDT | B | venda | nao | proximo | 1.59 | 0.68 | +0.68 | 0.951 | 0.788 | 6 | 2026-12-22 09:06 |
| WLD/USDT | B | venda | nao | proximo | 0.77 | 0.28 | +0.28 | 0.01 | 0.297 | 1 | 2026-12-22 09:06 |
| SUI/USDT | B | compra | nao | proximo | 0.21 | 0.21 | -1.00 | 1.355 | 0.103 | 2 | 2026-12-22 08:06 |
