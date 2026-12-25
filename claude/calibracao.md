# Calibracao — registro mecanico de sinais (atualizado 2026-12-25 09:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 179 | 179 | 52 (29%) | +17.36R (+0.097R/sinal) |
| Descartados por R:R baixo | 990 | 983 | 631 (64%) | -39.81R (-0.040R/sinal) |
| TODOS | 1169 | 1162 | 683 (59%) | -22.45R (-0.019R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=683, mediana 0.33R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=479, mediana 0.37R, 18% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC/USDT | A | compra | nao | proximo | — | — | aberto | 0.587 | 0.675 | — | 2026-12-25 07:06 |
| ARB/USDT | A | compra | nao | proximo | 3.37 | 0.14 | +0.14 | 0.105 | 2.01 | 1 | 2026-12-25 07:06 |
| UNI/USDT | A | compra | nao | proximo | 0.34 | 0.22 | +0.22 | 0.559 | 0.671 | 1 | 2026-12-25 06:06 |
| SOL/USDT | A | compra | nao | proximo | 0.61 | 0.61 | +0.61 | 0.47 | 0.758 | 2 | 2026-12-25 05:06 |
| SUI/USDT | A | compra | nao | proximo | 0.39 | 0.39 | +0.39 | 0.148 | 0.579 | 1 | 2026-12-25 05:06 |
| DOGE/USDT | B | venda | sim | proximo | 2.36 | 2.19 | -1.00 | 1.531 | 1.312 | 1 | 2026-12-25 04:06 |
| ARB/USDT | B | compra | nao | proximo | 1.20 | 0.36 | +0.36 | 0.28 | 1.536 | 2 | 2026-12-25 01:06 |
| SOL/USDT | B | venda | sim | proximo | 4.77 | 3.11 | -1.00 | 1.34 | 0.482 | 3 | 2026-12-25 00:06 |
| WLD/USDT | B | venda | nao | proximo | 1.75 | 1.13 | -1.00 | 1.021 | 1.021 | 5 | 2026-12-25 00:06 |
| ETH/USDT | B | compra | nao | proximo | 2.66 | 0.60 | +0.60 | 0.12 | 1.031 | 2 | 2026-12-24 18:06 |
| XRP/USDT | A | compra | nao | proximo | 2.86 | 0.17 | +0.17 | 0.423 | 1.444 | 2 | 2026-12-24 18:06 |
| SUI/USDT | B | compra | nao | proximo | 2.49 | 0.18 | +0.18 | 0.296 | 0.193 | 1 | 2026-12-24 18:06 |
| LINK/USDT | B | compra | nao | proximo | 3.55 | 0.89 | +0.89 | 0.121 | 1.846 | 2 | 2026-12-24 18:06 |
| WLD/USDT | B | venda | nao | proximo | 0.16 | 0.16 | +0.16 | 0.035 | 0.375 | 1 | 2026-12-24 16:06 |
| SUI/USDT | B | venda | nao | proximo | 0.13 | 0.13 | +0.13 | 0.054 | 0.583 | 1 | 2026-12-24 16:06 |
| ARB/USDT | B | venda | nao | proximo | 3.31 | 1.59 | +1.59 | 0.524 | 2.8 | 2 | 2026-12-24 14:06 |
| WLD/USDT | B | venda | nao | proximo | 1.37 | 1.04 | +1.04 | 0.434 | 1.184 | 6 | 2026-12-24 11:06 |
| WLD/USDT | B | venda | nao | proximo | 1.33 | 0.98 | -1.00 | 1.12 | 0.294 | 2 | 2026-12-24 09:06 |
| SOL/USDT | B | venda | nao | proximo | 5.21 | 1.65 | -1.00 | 1.097 | 0.366 | 2 | 2026-12-24 08:06 |
| ARB/USDT | B | venda | sim | proximo | 4.44 | 2.68 | -1.00 | 1.41 | 0.312 | 1 | 2026-12-24 07:06 |
| ETH/USDT | A | compra | nao | proximo | 2.10 | 0.33 | +0.33 | 0.058 | 1.301 | 1 | 2026-12-24 05:06 |
| DOGE/USDT | A | compra | nao | proximo | 7.97 | 0.52 | +0.52 | 0.097 | 1.685 | 1 | 2026-12-24 05:06 |
| XRP/USDT | B | compra | nao | proximo | 0.53 | 0.53 | +0.53 | 0.778 | 1.273 | 1 | 2026-12-24 00:06 |
| SOL/USDT | B | compra | nao | proximo | 1.24 | 0.28 | +0.28 | 0.769 | 1.107 | 6 | 2026-12-23 21:06 |
| LINK/USDT | B | venda | nao | proximo | 1.89 | 0.16 | -1.00 | 1.088 | 0.045 | 1 | 2026-12-23 19:06 |
