# Calibracao — registro mecanico de sinais (atualizado 2026-12-03 16:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 154 | 153 | 47 (31%) | +25.61R (+0.167R/sinal) |
| Descartados por R:R baixo | 802 | 795 | 506 (64%) | -38.81R (-0.049R/sinal) |
| TODOS | 956 | 948 | 553 (58%) | -13.20R (-0.014R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=553, mediana 0.33R, maximo 0.99R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=395, mediana 0.37R, 19% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DOGE/USDT | B | venda | nao | proximo | 5.43 | 0.67 | +0.67 | 0.07 | 2.504 | 1 | 2026-12-03 15:06 |
| SOL/USDT | B | compra | nao | proximo | 1.90 | 1.04 | aberto | 0.721 | 0.383 | — | 2026-12-03 13:06 |
| SUI/USDT | B | compra | nao | proximo | 0.58 | 0.10 | +0.10 | 0.435 | 0.211 | 1 | 2026-12-03 13:06 |
| UNI/USDT | B | compra | nao | proximo | 1.37 | 0.27 | +0.27 | 0.706 | 0.336 | 1 | 2026-12-03 13:06 |
| SOL/USDT | B | compra | sim | proximo | 3.53 | 2.52 | aberto | 0.009 | 1.751 | — | 2026-12-03 11:06 |
| DOGE/USDT | B | compra | sim | proximo | 3.68 | 2.27 | +2.27 | 0.019 | 2.27 | 2 | 2026-12-03 11:06 |
| ARB/USDT | B | compra | nao | proximo | 1.60 | 0.01 | +0.01 | 0.01 | 2.187 | 1 | 2026-12-03 11:06 |
| ARB/USDT | B | compra | nao | proximo | 3.54 | 0.51 | -1.00 | 2.098 | 0.01 | 1 | 2026-12-03 09:06 |
| DOGE/USDT | B | venda | nao | proximo | — | — | -1.00 | 1.249 | 0.896 | 5 | 2026-12-03 07:06 |
| ARB/USDT | B | venda | nao | proximo | 1.58 | 0.11 | +0.11 | 0.335 | 0.425 | 1 | 2026-12-03 07:06 |
| DOGE/USDT | B | venda | nao | proximo | 0.51 | 0.51 | +0.51 | 0.856 | 3.231 | 2 | 2026-12-03 05:06 |
| BTC/USDT | A | venda | nao | proximo | — | — | aberto | 0.4 | 2.963 | — | 2026-12-03 03:06 |
| UNI/USDT | B | venda | nao | proximo | 0.33 | 0.33 | +0.33 | 0.059 | 2.06 | 1 | 2026-12-03 02:06 |
| ETH/USDT | B | compra | nao | proximo | 1.64 | 0.74 | +0.74 | 0.252 | 0.802 | 1 | 2026-12-02 22:06 |
| DOGE/USDT | B | compra | nao | proximo | 3.87 | 0.51 | +0.51 | 0.512 | 1.153 | 1 | 2026-12-02 22:06 |
| ARB/USDT | A | compra | nao | proximo | 1.02 | 0.50 | +0.50 | 0.416 | 0.695 | 1 | 2026-12-02 17:06 |
| LINK/USDT | B | compra | nao | proximo | 0.09 | 0.09 | +0.09 | 0.497 | 0.237 | 1 | 2026-12-02 17:06 |
| BTC/USDT | B | compra | nao | proximo | 1.68 | 0.56 | -1.00 | 1.856 | 0.307 | 3 | 2026-12-02 09:06 |
| ETH/USDT | B | compra | nao | proximo | 0.94 | 0.54 | -1.00 | 1.336 | 0.318 | 3 | 2026-12-02 09:06 |
| SOL/USDT | B | compra | nao | proximo | 2.79 | 0.75 | -1.00 | 1.118 | 0.536 | 2 | 2026-12-02 09:06 |
| LINK/USDT | B | compra | nao | proximo | 0.70 | 0.70 | -1.00 | 1.027 | 0.473 | 4 | 2026-12-02 09:06 |
| ARB/USDT | B | venda | nao | proximo | 2.48 | 1.22 | -1.00 | 1.378 | 0.827 | 2 | 2026-12-02 07:06 |
| LINK/USDT | B | compra | sim | proximo | 8.43 | 3.56 | -1.00 | 1.199 | 1.859 | 14 | 2026-12-02 05:06 |
| XRP/USDT | B | compra | nao | proximo | 3.92 | 0.08 | +0.08 | 0.961 | 0.234 | 1 | 2026-12-02 04:06 |
| ARB/USDT | B | venda | nao | proximo | 0.27 | 0.27 | +0.27 | 0.404 | 0.369 | 1 | 2026-12-02 03:06 |
