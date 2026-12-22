# Calibracao — registro mecanico de sinais (atualizado 2026-12-22 10:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 176 | 176 | 52 (30%) | +20.36R (+0.116R/sinal) |
| Descartados por R:R baixo | 948 | 938 | 594 (63%) | -48.78R (-0.052R/sinal) |
| TODOS | 1124 | 1114 | 646 (58%) | -28.42R (-0.026R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=646, mediana 0.34R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=468, mediana 0.37R, 18% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ETH/USDT | B | venda | nao | proximo | 1.59 | 0.68 | aberto | 0.475 | 0.364 | — | 2026-12-22 09:06 |
| WLD/USDT | B | venda | nao | proximo | 0.77 | 0.28 | +0.28 | 0.01 | 0.297 | 1 | 2026-12-22 09:06 |
| SUI/USDT | B | compra | nao | proximo | 0.21 | 0.21 | -1.00 | 1.355 | 0.103 | 2 | 2026-12-22 08:06 |
| LINK/USDT | B | venda | nao | proximo | 0.57 | 0.57 | aberto | 0.98 | 0.331 | — | 2026-12-22 07:06 |
| ETH/USDT | B | compra | nao | proximo | 1.35 | 0.73 | aberto | 0.457 | 0.325 | — | 2026-12-22 06:06 |
| ETH/USDT | B | venda | sim | proximo | 2.52 | 2.52 | -1.00 | 1.628 | 0.743 | 2 | 2026-12-22 04:06 |
| UNI/USDT | B | venda | sim | proximo | 6.59 | 6.53 | -1.00 | 2.424 | 0.542 | 2 | 2026-12-22 04:06 |
| ETH/USDT | B | venda | nao | proximo | 1.83 | 1.22 | +1.22 | 0.118 | 2.044 | 1 | 2026-12-22 02:06 |
| ARB/USDT | B | compra | nao | proximo | 1.87 | 1.87 | -1.00 | 4.232 | 0.816 | 2 | 2026-12-22 01:06 |
| SUI/USDT | B | compra | nao | proximo | 1.36 | 1.36 | -1.00 | 2.303 | 0.821 | 3 | 2026-12-22 00:06 |
| ETH/USDT | B | venda | sim | proximo | 3.85 | 2.26 | -1.00 | 3.215 | 1.17 | 2 | 2026-12-21 22:06 |
| WLD/USDT | B | venda | nao | proximo | 2.66 | 0.28 | +0.28 | 0.198 | 0.764 | 1 | 2026-12-21 22:06 |
| DOGE/USDT | B | compra | nao | proximo | 0.83 | 0.77 | +0.77 | 0.973 | 1.139 | 6 | 2026-12-21 19:06 |
| LINK/USDT | B | venda | sim | proximo | 4.42 | 4.42 | -1.00 | 1.98 | 2.31 | 3 | 2026-12-21 17:06 |
| LINK/USDT | B | venda | sim | proximo | 2.82 | 2.82 | -1.00 | 1.568 | 1.376 | 5 | 2026-12-21 15:06 |
| XRP/USDT | B | compra | nao | proximo | 2.42 | 0.76 | -1.00 | 1.198 | 0.068 | 3 | 2026-12-21 14:06 |
| ARB/USDT | B | compra | sim | proximo | 9.14 | 4.44 | -1.00 | 2.58 | 0.747 | 4 | 2026-12-21 14:06 |
| LINK/USDT | B | venda | nao | proximo | 0.87 | 0.87 | +0.87 | 0.196 | 1.399 | 1 | 2026-12-21 13:06 |
| LINK/USDT | B | venda | nao | proximo | 0.70 | 0.70 | +0.70 | 0.648 | 1.364 | 2 | 2026-12-21 10:06 |
| DOGE/USDT | B | compra | nao | proximo | 2.14 | 0.22 | -1.00 | 1.301 | 0.136 | 3 | 2026-12-21 09:06 |
| ETH/USDT | B | venda | nao | proximo | 1.97 | 1.97 | aberto | 0.701 | 1.262 | — | 2026-12-21 06:06 |
| XRP/USDT | B | venda | nao | proximo | 1.25 | 0.16 | +0.16 | 0.315 | 0.256 | 2 | 2026-12-21 06:06 |
| WLD/USDT | B | venda | nao | proximo | 0.49 | 0.49 | -1.00 | 1.151 | 0.0 | 1 | 2026-12-21 06:06 |
| SUI/USDT | B | compra | nao | proximo | 0.77 | 0.77 | -1.00 | 2.365 | 0.023 | 1 | 2026-12-21 05:06 |
| BTC/USDT | B | compra | nao | proximo | 3.30 | 0.47 | +0.47 | 0.373 | 0.954 | 2 | 2026-12-21 02:06 |
