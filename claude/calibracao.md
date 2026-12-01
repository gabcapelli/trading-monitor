# Calibracao — registro mecanico de sinais (atualizado 2026-12-01 05:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 150 | 144 | 45 (31%) | +25.97R (+0.180R/sinal) |
| Descartados por R:R baixo | 765 | 760 | 482 (63%) | -36.73R (-0.048R/sinal) |
| TODOS | 915 | 904 | 527 (58%) | -10.77R (-0.012R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=527, mediana 0.32R, maximo 0.99R, 8% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=377, mediana 0.37R, 19% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SOL/USDT | B | venda | sim | proximo | 6.27 | 3.98 | aberto | 0.452 | 0.366 | — | 2026-12-01 04:06 |
| DOGE/USDT | B | venda | sim | proximo | 6.23 | 5.53 | aberto | 0.588 | 0.412 | — | 2026-12-01 04:06 |
| LINK/USDT | B | venda | sim | proximo | 7.77 | 2.29 | aberto | 0.353 | 0.852 | — | 2026-12-01 03:06 |
| SOL/USDT | B | venda | sim | proximo | 6.40 | 4.36 | aberto | 0.328 | 1.158 | — | 2026-12-01 02:06 |
| DOGE/USDT | B | venda | sim | proximo | 4.78 | 4.37 | aberto | 0.185 | 1.447 | — | 2026-12-01 02:06 |
| SUI/USDT | B | venda | sim | proximo | 6.85 | 2.61 | aberto | 0.0 | 1.426 | — | 2026-12-01 02:06 |
| SUI/USDT | B | venda | nao | proximo | 4.10 | 0.19 | +0.19 | 0.281 | 0.58 | 1 | 2026-11-30 22:06 |
| WLD/USDT | B | venda | nao | proximo | 2.20 | 0.61 | +0.61 | 0.22 | 1.486 | 1 | 2026-11-30 16:06 |
| SOL/USDT | B | venda | nao | proximo | 1.04 | 0.14 | +0.14 | 0.802 | 0.344 | 1 | 2026-11-30 11:06 |
| SOL/USDT | B | venda | nao | proximo | 1.55 | 0.23 | +0.23 | 0.932 | 0.387 | 1 | 2026-11-30 09:06 |
| ETH/USDT | B | compra | nao | proximo | 1.28 | 0.16 | -1.00 | 1.228 | 0.271 | 2 | 2026-11-30 08:06 |
| SOL/USDT | B | venda | nao | proximo | 2.83 | 0.77 | -1.00 | 1.189 | 0.132 | 1 | 2026-11-30 07:06 |
| WLD/USDT | B | venda | nao | proximo | 0.40 | 0.40 | -1.00 | 2.123 | 0.344 | 1 | 2026-11-30 07:06 |
| UNI/USDT | B | compra | nao | proximo | 0.56 | 0.35 | -1.00 | 1.284 | 0.112 | 3 | 2026-11-30 04:06 |
| BTC/USDT | B | compra | nao | proximo | 0.91 | 0.42 | -1.00 | 1.411 | 0.369 | 5 | 2026-11-30 00:05 |
| XRP/USDT | B | venda | nao | proximo | 1.81 | 0.17 | +0.17 | 0.812 | 0.226 | 1 | 2026-11-29 23:06 |
| SUI/USDT | B | venda | nao | proximo | 2.29 | 0.13 | +0.13 | 0.728 | 0.328 | 1 | 2026-11-29 23:06 |
| BTC/USDT | B | compra | nao | proximo | 1.95 | 0.19 | -1.00 | 1.324 | 0.633 | 1 | 2026-11-29 22:06 |
| UNI/USDT | B | compra | nao | proximo | 2.93 | 1.22 | -1.00 | 1.671 | 0.998 | 1 | 2026-11-29 22:06 |
| ETH/USDT | B | compra | nao | proximo | 0.62 | 0.00 | +0.00 | 0.114 | 0.22 | 1 | 2026-11-29 21:06 |
| XRP/USDT | B | compra | nao | proximo | 0.85 | 0.10 | +0.10 | 0.187 | 0.125 | 1 | 2026-11-29 21:06 |
| SUI/USDT | B | compra | nao | proximo | 0.97 | 0.02 | +0.02 | 0.142 | 0.136 | 1 | 2026-11-29 21:06 |
| LINK/USDT | B | compra | nao | proximo | 1.07 | 0.03 | +0.03 | 0.26 | 0.079 | 1 | 2026-11-29 21:06 |
| LINK/USDT | B | venda | nao | proximo | 0.62 | 0.11 | +0.11 | 0.095 | 0.935 | 1 | 2026-11-29 19:06 |
| SOL/USDT | B | compra | nao | proximo | 1.65 | 0.13 | -1.00 | 2.647 | 0.122 | 3 | 2026-11-29 16:06 |
