# Calibracao — registro mecanico de sinais (atualizado 2027-01-01 14:06 BRT)

> **Nao edite este arquivo** — ele e reescrito a cada execucao a partir da tabela `sinais_mecanicos`. Diferente de `sinais.md`, aqui nao ha nenhuma decisao sua: e TODA confirmacao mecanica detectada, inclusive as descartadas por R:R baixo, com desfecho medido por geometria de preco (OHLC de 1h contra stop/alvo sugeridos).
>
> Existe porque medir MAE/MFE so nos trades que voce marcou 'entrado' enviesa o dado pela sua propria selecao — que e justamente a variavel que se quer isolar pra calibrar parametro. Os descartes sao os contrafactuais: sem eles nao da pra saber se `MIN_RR` corta perdedores ou vencedores.
>
> Amostra pequena nao vira evidencia por estar numa tabela. Para varrer parametros com historico de verdade, use `python monitor/replay.py --varrer stop_buffer` (ou `alvo`, ou `min_rr`).

Regra de alvo em vigor agora: **proximo** (coluna `Regra` abaixo mostra qual decidiu cada sinal -- ver CHANGELOG v6).

| Grupo | Sinais | Resolvidos | Acertos | Soma (expectancia) |
|---|---|---|---|---|
| Aceitos (R:R >= 2) | 189 | 189 | 57 (30%) | +29.20R (+0.154R/sinal) |
| Descartados por R:R baixo | 1079 | 1070 | 691 (65%) | -38.04R (-0.036R/sinal) |
| TODOS | 1268 | 1259 | 748 (59%) | -8.84R (-0.007R/sinal) |

**MAE dos acertos** (quanto o preco foi CONTRA antes de dar certo) — n=748, mediana 0.33R, maximo 1.00R, 9% acima de 0.8R.

> Le-se assim: apertar `STOP_BUFFER_ATR_MULT` mata os acertos cujo MAE ja esta perto de 1R. Se essa cauda for gorda, nao ha folga pra apertar o stop.

**MFE dos erros** (quanto o preco foi A FAVOR antes de bater stop) — n=511, mediana 0.37R, 18% chegaram a 1R a favor.

> Le-se assim: se muitos erros chegaram perto de 1R antes de virar, o problema esta no ALVO/saida, nao na entrada. Se a mediana for baixa, o problema esta na entrada e mexer no alvo nao resolve.

## Ultimos 25 sinais mecanicos

| Par | Setup | Direcao | Aceito | Regra | R:R (recente) | R:R (proximo) | Resultado | MAE | MFE | Candles | Quando |
|---|---|---|---|---|---|---|---|---|---|---|---|
| XRP/USDT | B | compra | nao | proximo | 3.31 | 1.27 | aberto | 0.089 | 0.888 | — | 2027-01-01 13:06 |
| SUI/USDT | A | compra | nao | proximo | 3.56 | 1.23 | aberto | 0.418 | 0.909 | — | 2027-01-01 13:06 |
| XRP/USDT | B | compra | nao | proximo | 3.71 | 0.87 | -1.00 | 3.338 | 0.309 | 1 | 2027-01-01 11:06 |
| DOGE/USDT | A | compra | nao | proximo | 5.24 | 1.87 | -1.00 | 3.013 | 0.287 | 1 | 2027-01-01 11:06 |
| ETH/USDT | A | compra | nao | proximo | 5.59 | 0.52 | +0.52 | 0.002 | 1.779 | 1 | 2027-01-01 10:06 |
| UNI/USDT | A | compra | sim | proximo | 2.52 | 2.52 | -1.00 | 1.164 | 1.093 | 2 | 2027-01-01 10:06 |
| SOL/USDT | A | compra | nao | proximo | 5.08 | 0.95 | -1.00 | 1.111 | 0.284 | 2 | 2027-01-01 08:06 |
| ARB/USDT | B | compra | nao | proximo | 1.86 | 0.37 | +0.37 | 0.068 | 0.388 | 1 | 2027-01-01 08:06 |
| XRP/USDT | B | compra | nao | proximo | 3.49 | 1.38 | -1.00 | 1.747 | 1.172 | 5 | 2027-01-01 07:06 |
| LINK/USDT | B | compra | nao | proximo | 4.08 | 0.52 | +0.52 | 0.027 | 0.786 | 1 | 2027-01-01 07:06 |
| WLD/USDT | B | compra | nao | proximo | 0.15 | 0.15 | +0.15 | 0.296 | 1.369 | 1 | 2027-01-01 03:06 |
| ARB/USDT | B | compra | nao | proximo | 2.28 | 1.52 | -1.00 | 1.714 | 0.076 | 2 | 2027-01-01 00:06 |
| SUI/USDT | B | compra | nao | proximo | 1.43 | 0.65 | +0.65 | 0.532 | 0.875 | 4 | 2027-01-01 00:06 |
| XRP/USDT | B | compra | nao | proximo | 3.38 | 1.98 | aberto | 0.505 | 1.837 | — | 2026-12-31 17:06 |
| ARB/USDT | B | compra | nao | proximo | 3.98 | 0.91 | +0.91 | 0.268 | 1.168 | 4 | 2026-12-31 15:06 |
| SOL/USDT | B | venda | nao | proximo | 1.34 | 0.06 | +0.06 | 0.354 | 0.295 | 1 | 2026-12-31 14:06 |
| SOL/USDT | B | venda | nao | proximo | 0.77 | 0.62 | +0.62 | 0.019 | 1.098 | 1 | 2026-12-31 12:06 |
| XRP/USDT | B | venda | nao | proximo | 1.10 | 0.53 | +0.53 | 0.108 | 0.802 | 1 | 2026-12-31 12:06 |
| LINK/USDT | B | venda | nao | proximo | 2.41 | 0.20 | +0.20 | 0.047 | 1.226 | 1 | 2026-12-31 12:06 |
| SUI/USDT | B | venda | nao | proximo | 3.05 | 0.93 | +0.93 | 0.373 | 3.287 | 1 | 2026-12-31 11:06 |
| XRP/USDT | B | venda | nao | proximo | 2.62 | 1.60 | -1.00 | 1.069 | 0.113 | 1 | 2026-12-31 08:06 |
| DOGE/USDT | B | venda | nao | proximo | 7.96 | 0.54 | +0.54 | 0.916 | 0.537 | 2 | 2026-12-31 08:06 |
| LINK/USDT | B | venda | nao | proximo | 6.96 | 0.74 | -1.00 | 1.093 | 0.226 | 1 | 2026-12-31 08:06 |
| ARB/USDT | B | venda | sim | proximo | 8.98 | 4.33 | +4.33 | 0.269 | 5.218 | 6 | 2026-12-31 06:06 |
| SUI/USDT | B | venda | nao | proximo | 5.11 | 0.01 | +0.01 | 0.205 | 0.968 | 1 | 2026-12-31 06:06 |
