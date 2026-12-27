# Calibracao — registro mecanico de sinais (atualizado 2026-12-27 10:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 180 | 180 | 53 (29%) | +21.64R (+0.120R/sinal) |
| Descartados por R:R baixo | 1009 | 1001 | 644 (64%) | -40.79R (-0.041R/sinal) |
| TODOS | 1189 | 1181 | 697 (59%) | -19.16R (-0.016R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=697, mediana 0.34R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=484, mediana 0.37R, 18% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SUI/USDT | A | compra | nao | proximo | 0.48 | 0.48 | aberto | 0.94 | 0.188 | — | 2026-12-27 09:06 |
| SOL/USDT | B | venda | nao | proximo | 2.59 | 0.35 | +0.35 | 0.519 | 0.374 | 1 | 2026-12-27 07:06 |
| ARB/USDT | B | compra | nao | proximo | 0.32 | 0.32 | aberto | 0.743 | 0.242 | — | 2026-12-27 06:06 |
| SUI/USDT | B | compra | nao | proximo | 0.10 | 0.05 | +0.05 | 0.29 | 1.113 | 1 | 2026-12-27 05:06 |
| ARB/USDT | B | compra | nao | proximo | 1.23 | 0.46 | +0.46 | 0.431 | 1.177 | 2 | 2026-12-27 04:06 |
| SOL/USDT | B | compra | nao | proximo | 1.60 | 0.15 | +0.15 | 0.074 | 0.617 | 1 | 2026-12-27 01:06 |
| SUI/USDT | B | compra | nao | proximo | 2.67 | 0.52 | +0.52 | 0.22 | 0.743 | 2 | 2026-12-27 01:06 |
| LINK/USDT | A | venda | nao | proximo | 0.24 | 0.10 | +0.10 | 0.614 | 0.188 | 1 | 2026-12-27 00:06 |
| SOL/USDT | B | venda | nao | proximo | 0.15 | 0.15 | +0.15 | 0.471 | 0.223 | 1 | 2026-12-26 22:06 |
| LINK/USDT | B | compra | nao | proximo | 1.15 | 0.07 | +0.07 | 0.087 | 0.402 | 1 | 2026-12-26 20:06 |
| DOGE/USDT | B | venda | nao | proximo | 0.09 | 0.09 | +0.09 | 0.53 | 1.03 | 1 | 2026-12-26 19:06 |
| WLD/USDT | A | venda | nao | proximo | 0.14 | 0.14 | +0.14 | 0.419 | 0.628 | 1 | 2026-12-26 17:06 |
| DOGE/USDT | B | compra | nao | proximo | 0.84 | 0.55 | -1.00 | 1.176 | 0.042 | 1 | 2026-12-26 16:06 |
| UNI/USDT | B | compra | nao | proximo | 3.09 | 0.42 | +0.42 | 0.839 | 0.801 | 2 | 2026-12-26 11:06 |
| DOGE/USDT | B | venda | nao | proximo | 0.39 | 0.39 | -1.00 | 1.257 | 0.288 | 1 | 2026-12-26 07:06 |
| LINK/USDT | B | compra | nao | proximo | 4.11 | 1.74 | -1.00 | 1.152 | 0.587 | 3 | 2026-12-26 04:06 |
| SUI/USDT | B | compra | nao | proximo | 5.79 | 0.22 | -1.00 | 1.093 | 0.174 | 2 | 2026-12-25 16:06 |
| LINK/USDT | B | compra | nao | proximo | 4.76 | 1.03 | +1.03 | 0.497 | 1.645 | 3 | 2026-12-25 16:06 |
| DOGE/USDT | B | venda | nao | proximo | 0.56 | 0.49 | +0.49 | 0.037 | 0.935 | 1 | 2026-12-25 12:06 |
| DOGE/USDT | B | venda | sim | proximo | 4.44 | 4.28 | +4.28 | 0.0 | 5.239 | 3 | 2026-12-25 10:06 |
| BTC/USDT | A | compra | nao | proximo | — | — | -1.00 | 2.01 | 0.675 | 4 | 2026-12-25 07:06 |
| ARB/USDT | A | compra | nao | proximo | 3.37 | 0.14 | +0.14 | 0.105 | 2.01 | 1 | 2026-12-25 07:06 |
| UNI/USDT | A | compra | nao | proximo | 0.34 | 0.22 | +0.22 | 0.559 | 0.671 | 1 | 2026-12-25 06:06 |
| SOL/USDT | A | compra | nao | proximo | 0.61 | 0.61 | +0.61 | 0.47 | 0.758 | 2 | 2026-12-25 05:06 |
| SUI/USDT | A | compra | nao | proximo | 0.39 | 0.39 | +0.39 | 0.148 | 0.579 | 1 | 2026-12-25 05:06 |
