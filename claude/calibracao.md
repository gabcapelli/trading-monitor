# Calibracao — registro mecanico de sinais (atualizado 2026-12-15 12:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 165 | 164 | 50 (30%) | +24.68R (+0.150R/sinal) |
| Descartados por R:R baixo | 885 | 877 | 561 (64%) | -36.97R (-0.042R/sinal) |
| TODOS | 1050 | 1041 | 611 (59%) | -12.29R (-0.012R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=611, mediana 0.33R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=430, mediana 0.37R, 18% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ARB/USDT | B | compra | nao | proximo | 0.89 | 0.20 | aberto | 0.744 | 0.141 | — | 2026-12-15 10:06 |
| UNI/USDT | B | compra | nao | proximo | 0.07 | 0.07 | +0.07 | 0.242 | 0.652 | 1 | 2026-12-15 08:06 |
| LINK/USDT | B | compra | sim | proximo | 5.27 | 3.01 | aberto | 0.238 | 1.903 | — | 2026-12-15 08:06 |
| ARB/USDT | B | compra | nao | proximo | 3.99 | 0.35 | +0.35 | 0.129 | 1.286 | 1 | 2026-12-15 06:06 |
| SUI/USDT | A | venda | nao | proximo | — | — | -1.00 | 2.636 | 1.563 | 7 | 2026-12-15 03:06 |
| ARB/USDT | B | compra | nao | proximo | 3.13 | 0.13 | +0.13 | 0.808 | 0.293 | 1 | 2026-12-15 02:06 |
| UNI/USDT | B | compra | nao | proximo | 3.96 | 0.05 | +0.05 | 0.652 | 0.182 | 1 | 2026-12-15 02:06 |
| ARB/USDT | B | compra | nao | proximo | 3.55 | 0.65 | +0.65 | 0.503 | 0.737 | 4 | 2026-12-14 21:06 |
| WLD/USDT | B | compra | sim | proximo | 5.29 | 2.06 | -1.00 | 1.25 | 0.11 | 1 | 2026-12-14 21:06 |
| UNI/USDT | B | compra | nao | proximo | 3.98 | 0.13 | +0.13 | 0.372 | 0.223 | 1 | 2026-12-14 21:06 |
| LINK/USDT | B | compra | sim | proximo | 3.79 | 2.27 | -1.00 | 1.426 | 0.131 | 7 | 2026-12-14 21:06 |
| XRP/USDT | B | compra | nao | proximo | 1.99 | 1.99 | -1.00 | 1.139 | 0.289 | 2 | 2026-12-14 16:06 |
| SUI/USDT | A | venda | nao | proximo | 1.04 | 0.58 | +0.58 | 0.694 | 1.536 | 3 | 2026-12-14 15:06 |
| SUI/USDT | B | compra | nao | proximo | 2.22 | 0.78 | +0.78 | 0.157 | 1.334 | 1 | 2026-12-14 10:06 |
| ARB/USDT | B | venda | nao | proximo | 3.24 | 0.20 | +0.20 | 0.262 | 0.275 | 1 | 2026-12-14 05:06 |
| ETH/USDT | B | compra | nao | proximo | 1.33 | 0.06 | +0.06 | 0.0 | 1.251 | 1 | 2026-12-14 03:06 |
| XRP/USDT | B | compra | nao | proximo | 0.67 | 0.67 | -1.00 | 1.214 | 0.235 | 6 | 2026-12-14 00:06 |
| DOGE/USDT | B | compra | nao | proximo | 0.63 | 0.12 | +0.12 | 0.29 | 0.557 | 1 | 2026-12-13 20:06 |
| ETH/USDT | B | compra | nao | proximo | 1.43 | 0.16 | +0.16 | 0.827 | 0.342 | 1 | 2026-12-13 18:06 |
| ETH/USDT | B | venda | nao | proximo | 0.18 | 0.18 | +0.18 | 0.881 | 0.26 | 6 | 2026-12-13 14:06 |
| WLD/USDT | B | venda | nao | proximo | 2.33 | 0.57 | +0.57 | 0.642 | 0.574 | 6 | 2026-12-13 14:06 |
| DOGE/USDT | B | compra | nao | proximo | 4.49 | 0.58 | +0.58 | 0.116 | 0.659 | 1 | 2026-12-13 12:06 |
| XRP/USDT | B | compra | nao | proximo | 3.82 | 0.28 | +0.28 | 0.344 | 1.033 | 1 | 2026-12-13 10:06 |
| WLD/USDT | B | venda | sim | proximo | 5.59 | 2.39 | -1.00 | 1.658 | 0.614 | 1 | 2026-12-13 08:06 |
| DOGE/USDT | B | compra | nao | proximo | 0.23 | 0.23 | +0.23 | 0.817 | 0.771 | 1 | 2026-12-13 00:06 |
