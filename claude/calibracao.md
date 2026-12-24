# Calibracao — registro mecanico de sinais (atualizado 2026-12-24 19:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 177 | 177 | 52 (29%) | +19.36R (+0.109R/sinal) |
| Descartados por R:R baixo | 983 | 974 | 623 (64%) | -42.20R (-0.043R/sinal) |
| TODOS | 1160 | 1151 | 675 (59%) | -22.84R (-0.020R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=675, mediana 0.34R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=476, mediana 0.37R, 17% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ETH/USDT | B | compra | nao | proximo | 2.66 | 0.60 | aberto | 0.12 | 0.201 | — | 2026-12-24 18:06 |
| XRP/USDT | A | compra | nao | proximo | 2.86 | 0.17 | aberto | 0.423 | 0.076 | — | 2026-12-24 18:06 |
| SUI/USDT | B | compra | nao | proximo | 2.49 | 0.18 | +0.18 | 0.296 | 0.193 | 1 | 2026-12-24 18:06 |
| LINK/USDT | B | compra | nao | proximo | 3.55 | 0.89 | aberto | 0.121 | 0.615 | — | 2026-12-24 18:06 |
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
| ARB/USDT | B | venda | nao | proximo | 2.50 | 1.97 | -1.00 | 2.857 | 0.463 | 12 | 2026-12-23 17:06 |
| ETH/USDT | B | venda | nao | proximo | 0.31 | 0.31 | +0.31 | 0.362 | 1.27 | 1 | 2026-12-23 11:06 |
| SOL/USDT | B | venda | nao | proximo | 0.70 | 0.30 | +0.30 | 0.409 | 0.681 | 1 | 2026-12-23 11:06 |
| ARB/USDT | B | venda | nao | proximo | 0.70 | 0.27 | +0.27 | 0.275 | 0.801 | 1 | 2026-12-23 11:06 |
| LINK/USDT | B | venda | nao | proximo | 1.16 | 0.16 | +0.16 | 0.201 | 0.294 | 1 | 2026-12-23 08:06 |
| SUI/USDT | B | compra | nao | proximo | 5.31 | 0.15 | +0.15 | 0.231 | 0.693 | 1 | 2026-12-23 05:06 |
| XRP/USDT | B | compra | nao | proximo | 5.75 | 1.09 | +1.09 | 0.8 | 1.469 | 3 | 2026-12-23 02:06 |
| SOL/USDT | B | venda | nao | proximo | 2.04 | 0.05 | +0.05 | 0.619 | 0.129 | 1 | 2026-12-23 01:06 |
| BTC/USDT | B | venda | nao | proximo | 4.71 | 1.37 | +1.37 | 0.656 | 2.041 | 13 | 2026-12-22 23:06 |
