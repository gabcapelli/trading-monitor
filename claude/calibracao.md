# Calibracao — registro mecanico de sinais (atualizado 2026-12-18 01:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 168 | 167 | 51 (31%) | +25.69R (+0.154R/sinal) |
| Descartados por R:R baixo | 908 | 898 | 571 (64%) | -43.73R (-0.049R/sinal) |
| TODOS | 1076 | 1065 | 622 (58%) | -18.04R (-0.017R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=622, mediana 0.34R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=443, mediana 0.37R, 17% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DOGE/USDT | B | venda | nao | proximo | 0.50 | 0.03 | +0.03 | 0.348 | 0.227 | 1 | 2026-12-18 00:06 |
| UNI/USDT | B | venda | nao | proximo | 0.23 | 0.23 | aberto | 0.316 | 0.158 | — | 2026-12-18 00:06 |
| SOL/USDT | A | venda | sim | proximo | 5.99 | 2.67 | aberto | 0.056 | 2.003 | — | 2026-12-17 23:06 |
| ETH/USDT | B | venda | nao | proximo | 3.44 | 1.59 | aberto | 0.564 | 0.592 | — | 2026-12-17 21:06 |
| UNI/USDT | B | venda | nao | proximo | 3.22 | 0.50 | aberto | 0.867 | 0.219 | — | 2026-12-17 21:06 |
| XRP/USDT | B | venda | nao | proximo | 1.95 | 0.05 | +0.05 | 0.0 | 0.762 | 1 | 2026-12-17 19:06 |
| SOL/USDT | B | venda | nao | proximo | 1.99 | 0.47 | +0.47 | 0.355 | 1.196 | 4 | 2026-12-17 16:06 |
| BTC/USDT | B | venda | nao | proximo | 0.88 | 0.59 | -1.00 | 1.046 | 0.075 | 2 | 2026-12-17 13:06 |
| ETH/USDT | B | venda | nao | proximo | 5.84 | 0.00 | +0.00 | 0.645 | 0.072 | 1 | 2026-12-17 13:06 |
| LINK/USDT | B | venda | sim | proximo | 6.60 | 2.77 | -1.00 | 1.178 | 0.113 | 2 | 2026-12-17 13:06 |
| WLD/USDT | B | compra | nao | proximo | 1.07 | 0.58 | +0.58 | 0.0 | 2.233 | 1 | 2026-12-17 10:06 |
| UNI/USDT | B | venda | sim | proximo | 11.98 | 2.31 | -1.00 | 3.461 | 0.633 | 2 | 2026-12-17 10:06 |
| ARB/USDT | B | venda | nao | proximo | 2.69 | 1.01 | -1.00 | 1.795 | 0.702 | 2 | 2026-12-17 07:06 |
| WLD/USDT | B | venda | nao | proximo | 2.90 | 1.08 | -1.00 | 1.285 | 0.249 | 3 | 2026-12-17 00:06 |
| ARB/USDT | B | compra | nao | proximo | 0.49 | 0.01 | +0.01 | 0.511 | 0.312 | 1 | 2026-12-16 16:06 |
| ARB/USDT | B | compra | nao | proximo | 1.35 | 0.30 | -1.00 | 1.11 | 0.503 | 1 | 2026-12-16 14:06 |
| SOL/USDT | A | venda | nao | proximo | — | — | -1.00 | 1.684 | 0.696 | 10 | 2026-12-16 13:06 |
| XRP/USDT | A | venda | nao | proximo | — | — | -1.00 | 1.287 | 0.744 | 3 | 2026-12-16 13:06 |
| LINK/USDT | A | venda | nao | proximo | 0.29 | 0.03 | +0.03 | 0.499 | 0.604 | 1 | 2026-12-16 13:06 |
| SUI/USDT | A | venda | nao | proximo | — | — | -1.00 | 1.187 | 1.529 | 7 | 2026-12-16 09:06 |
| BTC/USDT | A | venda | nao | proximo | 0.15 | 0.15 | -1.00 | 1.612 | 0.127 | 2 | 2026-12-16 08:06 |
| ETH/USDT | A | venda | nao | proximo | 1.89 | 0.24 | -1.00 | 1.574 | 0.17 | 1 | 2026-12-16 08:06 |
| LINK/USDT | B | compra | nao | proximo | 4.58 | 1.76 | +1.76 | 0.121 | 1.964 | 1 | 2026-12-15 23:06 |
| ARB/USDT | B | compra | nao | proximo | 3.31 | 0.87 | +0.87 | 0.474 | 1.105 | 1 | 2026-12-15 22:06 |
| ETH/USDT | B | compra | nao | proximo | 1.71 | 0.78 | -1.00 | 2.16 | 0.079 | 1 | 2026-12-15 20:06 |
