# Calibracao — registro mecanico de sinais (atualizado 2026-12-08 20:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 157 | 157 | 49 (31%) | +28.45R (+0.181R/sinal) |
| Descartados por R:R baixo | 828 | 821 | 522 (64%) | -39.19R (-0.048R/sinal) |
| TODOS | 985 | 978 | 571 (58%) | -10.74R (-0.011R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=571, mediana 0.33R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=407, mediana 0.37R, 18% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LINK/USDT | A | venda | nao | proximo | 1.93 | 1.93 | -1.00 | 2.745 | 0.957 | 3 | 2026-12-08 13:06 |
| SUI/USDT | A | compra | nao | proximo | 1.54 | 1.16 | +1.16 | 0.998 | 1.214 | 2 | 2026-12-08 08:06 |
| ARB/USDT | B | compra | nao | proximo | 0.51 | 0.20 | -1.00 | 1.126 | 0.151 | 1 | 2026-12-08 06:06 |
| SUI/USDT | B | compra | nao | proximo | 0.31 | 0.31 | +0.31 | 0.157 | 0.871 | 1 | 2026-12-08 06:06 |
| ETH/USDT | A | venda | nao | proximo | 1.29 | 1.29 | -1.00 | 1.272 | 0.019 | 1 | 2026-12-07 23:06 |
| DOGE/USDT | A | venda | sim | proximo | 14.86 | 11.64 | -1.00 | 1.271 | 0.0 | 1 | 2026-12-07 23:06 |
| SUI/USDT | B | compra | nao | proximo | 0.37 | 0.37 | +0.37 | 0.559 | 0.716 | 1 | 2026-12-07 02:06 |
| SUI/USDT | B | compra | nao | proximo | 0.72 | 0.72 | +0.72 | 0.657 | 0.851 | 1 | 2026-12-07 00:06 |
| SUI/USDT | B | compra | nao | proximo | 1.89 | 1.89 | -1.00 | 2.024 | 0.971 | 3 | 2026-12-06 17:06 |
| SUI/USDT | B | compra | sim | proximo | 5.33 | 5.33 | -1.00 | 1.088 | 0.533 | 3 | 2026-12-06 13:06 |
| ARB/USDT | B | compra | sim | proximo | 3.84 | 2.32 | +2.32 | 0.31 | 2.497 | 3 | 2026-12-06 07:06 |
| ETH/USDT | A | venda | nao | proximo | — | — | -1.00 | 2.696 | 0.46 | 2 | 2026-12-05 13:06 |
| ARB/USDT | B | venda | nao | proximo | 0.05 | 0.03 | +0.03 | 0.018 | 0.947 | 1 | 2026-12-04 20:06 |
| SUI/USDT | A | venda | nao | proximo | 1.82 | 1.82 | +1.82 | 0.562 | 7.914 | 5 | 2026-12-04 15:06 |
| UNI/USDT | A | venda | nao | proximo | — | — | aberto | 0.426 | 10.333 | — | 2026-12-04 14:06 |
| SOL/USDT | A | venda | nao | proximo | 1.83 | 1.83 | +1.83 | 0.057 | 2.012 | 5 | 2026-12-04 12:06 |
| ARB/USDT | B | venda | nao | proximo | 2.08 | 1.42 | -1.00 | 1.433 | 0.368 | 2 | 2026-12-04 12:06 |
| BTC/USDT | A | venda | nao | proximo | — | — | -1.00 | 1.54 | 0.137 | 1 | 2026-12-04 07:06 |
| DOGE/USDT | B | venda | nao | proximo | 1.29 | 0.12 | +0.12 | 0.399 | 0.843 | 1 | 2026-12-04 05:06 |
| UNI/USDT | A | venda | nao | proximo | 0.19 | 0.19 | +0.19 | 0.246 | 0.737 | 1 | 2026-12-04 05:06 |
| DOGE/USDT | B | venda | nao | proximo | 1.24 | 1.24 | -1.00 | 1.792 | 0.103 | 1 | 2026-12-04 03:06 |
| ARB/USDT | B | venda | nao | proximo | 1.27 | 0.25 | -1.00 | 1.435 | 0.088 | 1 | 2026-12-04 03:06 |
| ARB/USDT | B | venda | nao | proximo | 1.81 | 0.84 | +0.84 | 0.752 | 1.227 | 4 | 2026-12-04 01:06 |
| DOGE/USDT | B | venda | nao | proximo | 2.05 | 0.02 | +0.02 | 0.497 | 0.211 | 1 | 2026-12-04 00:06 |
| DOGE/USDT | B | compra | nao | proximo | 0.76 | 0.11 | +0.11 | 0.711 | 0.613 | 1 | 2026-12-03 22:06 |
