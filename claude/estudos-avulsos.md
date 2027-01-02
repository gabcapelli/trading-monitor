# Estudos avulsos — setups de terceiros testados fora dos Setups A/B/C

Testes pontuais de setups vistos em vídeo, **pré-registrados** (regras e critério escritos no docstring do script antes de baixar os dados). Nenhum deles faz parte do checklist nem do monitor de produção. Objetivo: descartar ou promover com critério objetivo, sem garimpar subconjuntos depois de ver o resultado.

Critério comum: por tempo gráfico, **PASSA** se a expectância líquida (em R, já com custo de 0.18% do nocional ida+volta convertido em R pela distância do stop) tiver **IC95 inteiro acima de zero**, bootstrap reamostrando **dias de entrada** (respeita a correlação entre pares). Só os tempos gráficos marcados "decide" contam; os demais são descritivos.

Universo final: 20 perpétuos USDT da OKX — os 10 do monitor (`PAIRS`) + BNB, TRX, ZEC, HYPE, ADA, XLM, NEAR, AVAX, LTC, BCH (`UNIVERSO` em `monitor/replay_ema_ribbon.py`). A primeira rodada (10 pares) teve o mesmo veredito; a decisão registrada é a dos 20.

## 1. Leque de médias (EMA 20–50) — 21/09/2026

Script: `monitor/replay_ema_ribbon.py` · log: `claude/ema_ribbon_20pares.log` (rodada de 10 pares: `claude/ema_ribbon.log`)

Regras em resumo: EMAs 20/25/30/35/40/45/50 empilhadas e todas subindo (baixa: espelho); candle toca a EMA20 → compra stop na máxima, arrastada para a máxima de cada candle seguinte, cancelada se um candle fechar além da EMA50; stop abaixo da primeira média não tocada no recuo; saída metade em 2R, metade em 3R. Desvios do vídeo (média por "raiz do topo", redução discricionária para 2:1) documentados no docstring.

| Tempo gráfico | Papel | n | Expectância | IC95 | % positivos |
|---|---|---|---|---|---|
| 4H (até 2000 d) | decide | 5786 | -0.099R | [-0.158, -0.040] | 32.8% |
| 1D (até 2000 d) | decide | 845 | +0.009R | [-0.118, +0.137] | 34.1% |
| 1H (300 d) | descritivo | 4056 | -0.306R | [-0.385, -0.226] | 30.8% |
| 15m (300 d) | descritivo | 16931 | -0.531R | [-0.589, -0.472] | 30.0% |

**Veredito: NÃO PASSA** (4H negativo com confiança; 1D indistinguível de zero). Custo médio vai de 0.035R no 1D a 0.54R no 15m — em prazo curto o custo sozinho inviabiliza.

Não tratar como pista: no 1D, o recorte "só 10 pares novos" dá +0.130R, IC [-0.042, +0.302], e "só vendas" +0.060R — são subconjuntos pós-hoc, com IC cruzando zero, e o recorte complementar (10 originais) é -0.097R. Promover um deles seria garimpo.

## 2. 1-2-3 de Mark Crisp — 21/09/2026

Script: `monitor/replay_123_crisp.py` (reusa fetch/cache/bootstrap do anterior) · log: `claude/123_crisp_20pares.log` (rodada de 10 pares: `claude/123_crisp.log`)

Regras em resumo: movimento 1 (≥2 fechamentos seguidos mais baixos) → movimento 2 (fechamentos mais altos, define topo 2) → movimento 3; fechar abaixo do fundo 1 cancela; compra stop na máxima do topo 2, puxada para a máxima de cada candle que fecha mais alto; stop abaixo do fundo 3 (opção preferida do autor); alvo = amplitude fundo 1→topo 2 projetada da entrada. Venda: espelho.

| Tempo gráfico | Papel | n | Expectância | IC95 | Acerto | Payoff |
|---|---|---|---|---|---|---|
| 1D (até 3000 d) | decide | 2743 | -0.112R | [-0.187, -0.036] | 29.7% | 2.14 |
| 1W (até 3000 d) | decide | 350 | -0.225R | [-0.397, -0.035] | 27.4% | 1.88 |
| 4H (até 2000 d) | descritivo | 15326 | -0.258R | [-0.292, -0.222] | 28.2% | 2.07 |
| 1H (300 d) | descritivo | 10588 | -0.428R | [-0.474, -0.381] | 29.2% | 2.01 |

**Veredito: NÃO PASSA** — negativo com confiança nos dois tempos gráficos que decidem.

O vídeo afirma 66–68% de acerto com payoff 1.3–1.4 no diário/semanal. Observado: ~30% de acerto com payoff ~2.1 (stop no fundo 3); mesmo com o stop mais largo no fundo 1 (descritivo), o acerto sobe só para ~45% e a expectância segue ≤ 0 (1D: -0.034R, IC [-0.105, +0.037]). A alegação do vídeo não se reproduz com as regras objetivadas.

## Protocolo com grade (a partir de 22/09/2026, estudos 3–5)

Quando o vídeo deixa parâmetros em aberto e testamos uma grade de combinações, o IC95 célula a célula quase garante um falso positivo. Por isso, **holdout temporal**:
1. Cada tempo gráfico é dividido no ponto médio do histórico.
2. Na **primeira metade**, escolhe-se a célula (combinação × tempo gráfico) de maior expectância líquida (n ≥ 30).
3. **Só essa célula** é testada na **segunda metade**. PASSA se o IC95 ficar inteiro acima de zero.

A grade completa fica no log, sem poder de decisão. Esses três estudos usam o cache com volume de `monitor/replay_stoch_vwap.py`; os logs estão em `claude/`.

**Atualizações do protocolo (valem para os estudos seguintes; os anteriores não são refeitos):**
- **Confirmação fora da amostra** (desde o estudo 8): a célula escolhida também precisa ter IC95 > 0 nos 80 pares de `replay_91_beta.UNIVERSO_B`. PASSA só se as duas etapas passarem.
- **Bootstrap por bloco de semana** (não por dia) quando a duração média do trade passar de ~5 dias, e **teste de beta obrigatório** (excesso sobre entrada aleatória de mesma duração, mesmo par e mesmo lado) antes de declarar PASSA em qualquer estratégia direcional. Ambos decididos em 22/09/2026, depois de o estudo 13 passar no critério antigo e cair nos dois testes.
- **Mínimo de n ≥ 200 trades no treino** para uma célula concorrer (decidido em 22/09/2026, depois do estudo 9). No estudo 9, o mínimo de 30 deixou uma célula semanal com 40 trades vencer por sorte. A alternativa — seleção separada por tempo gráfico com o erro dividido entre eles — foi descartada por tirar poder justamente do diário, que tem mais dados. Se nenhuma célula tiver n ≥ 200 no treino, o estudo não tem amostra para decidir e é registrado assim, não como NÃO PASSA.

## 3. Estocástico + bandas VWAP / MM144 ("scalp em 5 minutos") — 22/09/2026

Script: `monitor/replay_stoch_vwap.py` · log: `claude/stoch_vwap.log`

- **V1:** toque na banda VWAP (dia UTC, 1σ ou 2σ) + cruzamento do estocástico; roda no 5m e no 10m.
- **V2:** cruzamento do estocástico a favor da inclinação da MM144; roda no 2H e no 4H.
- **Comum:** entrada na abertura seguinte ou no rompimento do candle de sinal; stop no extremo do recuo; alvo 2R.
- **Grade:** estocásticos 14/8/5, somando 36 células concorrendo.

| Variante | Célula escolhida no treino | Treino | **Teste (decide)** | IC95 teste |
|---|---|---|---|---|
| V1 | 10m, st 8-3-3, 2σ, rompimento | -0.340R | **-0.428R** (n=9330) | [-0.483, -0.372] |
| V2 | 4H, st 14-3-3, MM144, rompimento | -0.103R | **-0.157R** (n=6852) | [-0.211, -0.100] |

**Veredito: NÃO PASSA** (as duas variantes). Na V1, a expectância **bruta** fica em ±0.03R em **todas** as 36 células (5m, 10m e 15m): o sinal não carrega informação. O custo (0.3–1.0R por trade) só define o tamanho do prejuízo. Na V2, o resultado bruto é levemente negativo (-0.03 a -0.10R).

## 4. 9.1 de Larry Williams (MM9, stop and reverse) — 22/09/2026

Script: `monitor/replay_91_williams.py` · log: `claude/91_williams.log`

- **Regras:** a média de 9 vira; compra stop na máxima do candle que virou; saída e reversão na perda da mínima do candle que vira a média de volta.
- **Grade:** MME9/MMA9 × sem stop/stop na mínima × sem filtro/MM50 × 1H/4H/1D/1W = 32 células.
- **Medida:** R = distância até a mínima do candle de referência. Sem stop, uma perda pode passar de -1R.

| Célula escolhida no treino | Treino | **Teste (decide)** | IC95 teste |
|---|---|---|---|
| 1D, MMA9, sem stop, sem filtro | +0.394R (IC [+0.026, +0.872]) | **+0.115R** (n=2069) | [-0.141, +0.399] |

**Veredito: NÃO PASSA.** Mesmo assim, é o único estudo até agora com uma regularidade que vale registrar. No **1D, as 8 combinações têm expectância pontual positiva nas duas metades** (+0.11 a +0.27R). No 4H ficam perto de zero; no 1H, negativas (custo).

Não tratar como edge sem teste próprio: no teste, **compras +0.541R** (IC [+0.070, +1.075]) e **vendas −0.309R** (IC [−0.508, −0.100]). Um sistema sempre posicionado cujo lucro vem só do lado comprado, num universo formado pelas moedas grandes **de hoje** (viés de sobrevivência), é compatível com simples exposição à alta do mercado (beta), não com timing. Separar as duas coisas exige outro estudo pré-registrado (ex.: 9.1 só compra no 1D contra uma linha de base de entradas comprando aleatoriamente com a mesma duração média) — não um recorte destes dados.

## 5. IFR curto no recuo ("mais de 80% de acerto") — 22/09/2026

Script: `monitor/replay_ifr_recuo.py` · log: `claude/ifr_recuo.log`

- **Regras:** só compra; MME rápida acima da lenta + IFR curto sobrevendido; entrada na abertura seguinte; stop na mínima do candle de sinal (folga zero ou 1 ATR); saída no primeiro fechamento lucrativo.
- **Grade:** médias 9×11/17×20, IFR 2/4, níveis 25/35, 2 stops, 2 saídas, 1H e 1D = 64 células.
- **Sem stop:** entra só como descritivo, em %.
- **Trades abertos no fim do histórico:** fechados a mercado, não descartados. Descartar esconderia a compra que nunca voltou ao lucro.

| Célula escolhida no treino | Treino | **Teste (decide)** | IC95 teste |
|---|---|---|---|
| 1D, MME 17×20, IFR4<25, stop na mínima, 1º lucro após 1 candle | +0.709R | **−0.134R** (n=465) | [−0.545, +0.368] |

**Veredito: NÃO PASSA.**
- **Com stop de 1 ATR no 1D:** acerto de 70–80% (perto do que o vídeo promete), mas expectância líquida entre −0.01 e +0.08R, praticamente zero.
- **Sem stop no 1D:** acerto de 92–95% e +2–3% por trade, o número do vídeo. Mas é compra sem stop, só do lado comprado, num universo com viés de sobrevivência, e o plano de risco não consegue dimensionar essa posição.
- **Stop na mínima sem folga:** às vezes o stop fica em ~0.01% da entrada, e o custo convertido em R explode (pior trade: −1580R no 1H). Refeito com o dimensionamento do plano (1% de risco, teto de 3x), a célula que decidiu dá −0.133R contra −0.134R em R puro: o teto corta as duas caudas e o veredito não muda.

## 6. 9.1 — follow-up: timing ou beta? — 22/09/2026

Script: `monitor/replay_91_beta.py` · log: `claude/91_beta.log`

**Pergunta:** as compras do 9.1 rendem mais do que compras em datas aleatórias no mesmo par, com a mesma duração?

- **Regra:** uma só, o original (MME9, sem stop, sem filtro).
- **Linha de base:** 500 compras aleatórias por trade.
- **Excesso:** retorno bruto do 9.1 − 0.10% de margem de slippage − média da linha de base.
- **Por que a margem:** no teste sintético, o simulador preenche a ordem stop exatamente no gatilho e ganha ~0.3% por trade num passeio aleatório; o viés some com caminhos intra-candle mais finos.
- **Quem decide:** o **universo B**, com 80 perpétuos USDT de cripto da OKX listados há ≥ 1000 dias, **fora dos 20**. O universo A (os 20 de sempre, 18 com ≥ 1000 dias) é só descritivo.

| | Universo B (decide) | Universo A (descritivo) |
|---|---|---|
| **Compras: excesso sobre aleatório** | **+0.29%**, IC [−0.83, +1.46] | +0.90%, IC [−0.48, +2.38] |
| Compras: retorno absoluto (custo + funding) | +0.25%, IC [−0.88, +1.44] | +2.23%, IC [+0.76, +3.80] |
| Vendas: excesso sobre aleatório | +0.48%, IC [−0.39, +1.40] | +1.08%, IC [+0.15, +2.04] |
| Vendas: retorno absoluto | +0.12% | −0.75% |

**Veredito: NÃO PASSA.**

- **De onde vinha o resultado do A:** no universo onde a hipótese nasceu, ~2/3 do retorno bruto das compras (+2.65%) é o que uma compra aleatória de mesma duração também faria. Era sobretudo beta das moedas que sobreviveram e subiram.
- **Fora da amostra:** nos 80 pares, as compras do 9.1 **nem sequer ganham em termos absolutos** com confiança (+0.25%).
- **O que sobra:** as estimativas pontuais de excesso são positivas nos dois universos e nos dois lados. Isso é compatível com algum timing de seguidor de tendência, de no máximo ~1% por trade, mas não está demonstrado.
- **Poder do teste:** o IC no B tem ±1.1% de largura (os 80 pares se movem juntos, e o bootstrap é por dia), então o teste não detecta excesso menor que ~1% por trade.

Não há como estreitar isso com estes dados. O que resta é paper trade daqui para frente, se valer a pena.

## 7. Renko + VWAP ("um dos melhores sistemas de daytrade") — 22/09/2026

Script: `monitor/replay_renko_vwap.py` · log: `claude/renko_vwap.log`

O vídeo é quase todo um relato de um dia de operações; o setup Renko ocupa ~2 minutos e não diz o tamanho do tijolo. Versão objetivada:
- **Renko:** percentual, construído com os fechamentos de 5m (reversão de 2 tijolos).
- **Sinal:** tijolo de baixa cuja faixa contém a VWAP diária, seguido de tijolo de reversão.
- **Entrada:** no fechamento que completa a reversão.
- **Stop:** na base do tijolo de baixa.
- **Alvo:** a amplitude do padrão, em 1× ou 1.618×.
- **Grade:** tijolo 0.3/0.5/1% = 6 células, 300 dias, 20 pares.

"Parede de proteção" e "falha de rompimento" não foram testadas: dependem de gap e do primeiro candle do pregão, que cripto não tem.

| Célula escolhida no treino | Treino | **Teste (decide)** | IC95 teste |
|---|---|---|---|
| tijolo 1.0%, alvo 1× | −0.124R | **−0.106R** (n=1056) | [−0.186, −0.026] |

**Veredito: NÃO PASSA.**
- **Sinal:** o bruto fica entre −0.04 e +0.01R em todas as células; o padrão não carrega informação.
- **VWAP:** o mesmo padrão **sem** a condição da VWAP dá resultado igual. A VWAP não acrescenta nada.
- **Custo:** 0.08R com tijolo de 1%, 0.25R com tijolo de 0.3%.

## 8. Inside bar + estocástico lento (tendência e "V15") — 22/09/2026

Script: `monitor/replay_inside_bar.py` · log: `claude/inside_bar.log`

- **Sinal:** inside bar com o estocástico lento abaixo de 20 (compra) ou acima de 80 (venda).
- **Entrada e stop:** entrada por stop no rompimento, válida só no candle seguinte; stop no outro extremo do inside bar.
- **Contextos:**
  - *tendência*: MMA80 a favor, no 1D e no 1W.
  - *V15*: o sinal de calendário do vídeo; perto do dia 15 ou do dia 1º, depois de a quinzena ter andado contra; só no 1D.
- **Alvos:** 2R, topo anterior (máxima de 20 candles) ou banda de Bollinger(20,2).
- **Grade:** 3 estocásticos, somando 27 células.
- **Critério:** holdout **e** confirmação obrigatória nos 80 pares fora da amostra.

| Célula escolhida no treino | Treino | 1) Teste (2ª metade) | 2) 80 pares fora da amostra |
|---|---|---|---|
| V15, 1D, st 8-3-3, alvo topo | +0.457R (n=90) | **+0.197R**, IC [−0.227, +0.664] | **−0.150R**, IC [−0.402, +0.133] |

**Veredito: NÃO PASSA** — nenhuma das duas etapas.
- **V15:** o +0.197R da 2ª metade, com n=181 e acerto de 21%, não se sustenta; nos 80 pares o acerto cai para 13% e a expectância fica negativa.
- **Semanal:** as células têm n de 22 a 45, pouco demais para ler qualquer coisa.

### Viés do simulador encontrado aqui — afeta estudos anteriores

Até o estudo 7, os scripts usavam a regra "conservadora": no candle da entrada, qualquer toque no stop conta como perda.

- **O problema:** quando a entrada é por ordem **stop** e o stop está a menos de um candle de distância, essa regra é enviesada contra o trade. Muitas vezes o preço tocou o stop **antes** de acionar a entrada.
- **Medida:** num passeio aleatório com caminho intra-candle fino (480 passos), a regra conservadora dá **−0.13 a −0.21R** bruto no inside bar; a heurística OHLC (candle a favor: extremo contra antes do gatilho; candle contra: o inverso) dá **−0.01 a +0.04R**, dentro do ruído. Daqui em diante, OHLC.
- **Quem não é afetado:** entrada na abertura (IFR, `abertura` do estocástico+VWAP), entrada no fechamento (Renko) e sem stop (9.1 original, estudo 6). Nesses casos, qualquer toque no stop depois da entrada é perda de fato.
- **Afetados, com viés negativo:** leque de médias (1), 1-2-3 (2), células `rompimento` do estocástico+VWAP (3) e variante `stop=minima` do 9.1 (4). O tamanho depende da distância entre gatilho e stop em relação ao candle. Refeitos logo abaixo.

### Reexecução dos estudos 1–4 com a regra corrigida — 22/09/2026

A regra agora fica num lugar só: `stop_vale_no_candle_entrada` em `monitor/replay_ema_ribbon.py`, padrão OHLC; `REGRA_CANDLE_ENTRADA=conservadora` reproduz a antiga.

- **Mesmos dados nas duas rodadas:** os estudos 1 e 2 passaram a ler o cache com volume, porque o cache original não estava nesta máquina. Cada estudo rodou duas vezes nesses dados, uma com cada regra, então a diferença é só a regra. A regra antiga nos dados novos reproduz os números originais (ex.: 1-2-3 1D, n=2743, −0.112R).
- **Critérios:** os pré-registrados, inalterados. É correção de bug, não mudança de regra.
- **Logs novos:** `*_ohlc.log`. Os antigos ficam como histórico.

| Estudo | Regra antiga | **Regra OHLC** | IC95 (OHLC) | Veredito |
|---|---|---|---|---|
| 1. Leque, 4H | −0.099R | −0.045R | [−0.106, +0.017] | não passa |
| 1. Leque, 1D | +0.015R | +0.058R | [−0.069, +0.192] | não passa |
| 2. 1-2-3, 1D | −0.112R | **+0.078R** | [−0.004, +0.160] | não passa (no limite) |
| 2. 1-2-3, 1W | −0.225R | −0.107R | [−0.285, +0.085] | não passa |
| 3. Estocástico+VWAP V1 (teste) | −0.428R | −0.407R | [−0.462, −0.352] | não passa |
| 3. Estocástico+MM144 V2 (teste) | −0.157R | −0.081R | [−0.140, −0.021] | não passa |
| 4. 9.1 (célula escolhida, sem stop) | +0.115R | +0.115R | não afetada | não passa |

Nos intraday descritivos, a correção melhora bastante, mas continua negativo (1-2-3 4H: −0.258 → −0.057R; 1H: −0.428 → −0.264R). No 9.1 com stop, as células do 1D sobem para +0.17 a +0.28R, parecidas com as sem stop — valem as mesmas ressalvas de beta do estudo 6.

**1-2-3 no diário — confirmação fora da amostra** (pré-registrada antes de rodar, no docstring de `replay_123_crisp.py`): a mesma regra, sem mudança, nos 80 pares do estudo 6. Log: `claude/123_crisp_fora_amostra.log`.

| | n | Expectância | IC95 |
|---|---|---|---|
| **80 pares fora da amostra** | 8991 | **+0.043R** | [−0.026, +0.115] |
| só compras | 4993 | −0.011R | [−0.111, +0.088] |
| só vendas | 3998 | +0.110R | [+0.005, +0.219] |

**Não passa.** O resultado no limite dos 20 pares encolhe fora da amostra. Não tratar "só vendas" como pista: é um recorte depois de ver o resultado, e nos 20 pares eram as compras que iam melhor.

## 9. Pullback de Dave Landry ("Setup de Swing Trade") — 22/09/2026

Script: `monitor/replay_landry.py` · log: `claude/landry.log`

- **Tendência:** MMA21 subindo (original) ou MMA 9, 20 e 50 subindo juntas (a modificação do autor).
- **Sinal:** candle com mínima abaixo das mínimas dos 2 anteriores.
- **Ordem:** compra stop na máxima, stop na mínima, alvo 2R. A cada novo sinal, a ordem desce para o candle novo; cancela se a média virar.
- **Candle sem sinal e sem acionamento:** duas leituras — a ordem persiste, ou cai (1 candle).
- **Grade e critério:** 1D e 1W, 8 células; holdout **e** confirmação nos 80 pares.
- **Validação:** passeio aleatório com caminho fino dá bruto −0.006 a +0.025R e acerto ~33% (o esperado para 2R sem edge).

| Célula escolhida no treino | Treino | 1) Teste (2ª metade) | 2) 80 pares fora da amostra |
|---|---|---|---|
| 1W, 9-20-50, 1 candle | +0.338R (**n=40**) | **−0.122R**, IC [−0.520, +0.340] | **−0.097R**, IC [−0.343, +0.160] |

**Veredito: NÃO PASSA.**
- **Diário (grade descritiva):** o original (MMA21) fica levemente positivo, +0.02 a +0.05R líquido, nas duas metades (n≈2.500) — pequeno demais para distinguir de zero.
- **Acerto:** 33–36%, não os ~50% do vídeo; no semanal, 28–35%, não os ~68%.
- **4H e 1H:** o bruto fica em +0.01 a +0.05R, e o custo (0.10–0.28R) o transforma em negativo.

**Falha de protocolo exposta aqui:** o mínimo de n ≥ 30 na seleção deixou uma célula semanal com 40 trades vencer diárias com ~1.000. Com amostra tão pequena, a "melhor" célula é quase sempre a de mais sorte. O holdout pegou (−0.122R), mas o teste foi gasto numa célula ruim.

**Proposta para os próximos estudos (a decidir antes de rodar):** mínimo de n ≥ 200 no treino para concorrer, ou seleção separada por tempo gráfico.

## 10. 123 de três candles (contexto MM8/MM80) — 22/09/2026

Script: `monitor/replay_123_candles.py` · log: `claude/123_candles.log`

Não é o 1-2-3 do Crisp (estudo 2); aqui o padrão tem exatamente 3 candles.
- **Padrão de compra:** a mínima do candle 2 fica abaixo da do 1 e da do 3; compra stop na máxima do candle 3, válida no candle seguinte.
- **Stops (as 3 opções do vídeo):** mínima do candle 3; mínima do candle 2; mínima do candle 2 menos a amplitude do padrão.
- **Alvo:** 1× ou 1.618× a amplitude dos 3 candles.
- **Contexto:** *tendência* (MME80 inclinada a favor e candle 3 do lado certo dela) ou *tendência + MM8* (também MME8 a favor, com os 3 candles fechando além dela — o "123 fantástico", fora da "zona neutra").
- **Grade e critério:** 1D e 4H, 24 células, primeiro estudo com **n ≥ 200** na seleção (as 24 atingiram); holdout **e** 80 pares.
- **Validação:** passeio aleatório com caminho fino dá bruto −0.02 a +0.035R.

| Célula escolhida no treino | Treino | 1) Teste (2ª metade) | 2) 80 pares fora da amostra |
|---|---|---|---|
| 1D, tendência+MM8, stop no candle 2, alvo 1.618× | +0.095R (n=411) | **+0.007R**, IC [−0.143, +0.157] | **−0.017R**, IC [−0.117, +0.083] |

**Veredito: NÃO PASSA.**
- **Diário:** todas as 12 combinações ficam entre −0.01 e +0.05R líquido — o mesmo "levemente positivo, indistinguível de zero" do Landry e do 1-2-3 corrigido.
- **Contexto da MM8:** não acrescenta nada; os resultados com e sem ela são parecidos.
- **4H:** o bruto fica em 0 a +0.09R, e o custo (0.03–0.12R) deixa tudo negativo.
- **Semanal (descritivo):** todas as combinações negativas.
- **Acerto:** vai de 28% (stop curto, alvo longo) a 65% (stop amplo, alvo 1×) sem mudar a expectância. É o trade-off que o vídeo descreve, sem edge por trás.

## 11. Agulhada do Didi — 22/09/2026

Script: `monitor/replay_didi.py` · log: `claude/didi.log`

- **Agulhada:** Didi Index (MMA3/MMA8 e MMA20/MMA8); a curta cruza 1 para cima e a longa para baixo, com 1 candle de tolerância.
- **Confirmações** (os "quatro indicadores sincronizados"): Bollinger(8,2) abrindo, TRIX(9) acima do sinal, estocástico lento (8,3,3) — testadas isoladas, todas juntas e nenhuma.
- **Entrada:** abertura do candle seguinte. **Stop:** mínima do candle da agulhada (o vídeo não define stop). **Saída:** 2R ou quando a agulhada se desfaz.
- **Grade:** 1D e 4H, 20 células; 1H descritivo.

| | n | Expectância | IC95 |
|---|---|---|---|
| Treino — **melhor** célula da grade (4H, Bollinger, 2R) | 536 | **−0.232R** | [−0.440, −0.006] |
| Teste (2ª metade) | 698 | **−0.036R** | [−0.179, +0.109] |

**Veredito: NÃO PASSA** pelo holdout. A confirmação nos 80 pares não chegou a rodar (exigia baixar o 4H desses pares, ~1h20; interrompido, já que o veredito estava decidido).

- **Único estudo em que a melhor célula do treino já era negativa.** Nos anteriores a vencedora sempre parecia positiva por sorte e morria no teste.
- **O motivo é o custo:** o bruto fica em −0.05 a +0.15R e o custo sozinho é de 0.19R no 4H e 0.43–0.62R no 1H. O stop na mínima do candle da agulhada é curtíssimo, e 0.18% de custo vira um R inteiro.
- **Lookahead corrigido antes de rodar:** a tolerância de 1 candle aceitava o cruzamento da linha longa no candle seguinte, que ainda não fechou quando a entrada acontece na abertura dele. Num passeio aleatório isso dava +0.17 a +0.38R de vantagem falsa; corrigido (o sinal vale no último dos dois cruzamentos), o viés some. **Vale como alerta para os próximos estudos:** qualquer "tolerância de N candles" precisa ser checada nesse sentido.
- **Sinal raro:** ~22 agulhadas em 2.456 candles diários do BTC; só 10 das 20 células chegaram a n ≥ 200 no treino.

## 12. 1-2-3 do Crisp — follow-up: custo fiel, carteira e 3ª amostra — 22/09/2026

Script: `monitor/replay_123_carteira.py` · log: `claude/123_carteira.log`

**Não varre nenhum parâmetro do setup.** As regras do estudo 2 ficam intactas. Duas mudanças de mecanismo, decididas antes de rodar, mais uma amostra nova.

**Universo C (novo, decide):** perpétuos USDT de cripto da OKX listados há 400–1000 dias, fora de A e B → 83 pares. Ressalva: moedas recentes, muitas memecoins, histórico só de 2024–2026.

| Amostra | n | Expectância (custo fiel) | IC95 |
|---|---|---|---|
| A (20 pares, in-sample) | 2576 | +0.073R | [−0.011, +0.157] |
| B (80 pares) | 8991 | +0.044R | [−0.025, +0.116] |
| **C (83 novos, decide)** | 3451 | **+0.073R** | **[−0.022, +0.170]** |

**Veredito: NÃO PASSA** — terceira amostra positiva, IC ainda cruzando zero. As três estimativas pontuais positivas (+0.073, +0.044, +0.073) são consistentes, mas os períodos se sobrepõem e os pares são correlacionados, então não são três evidências independentes.

**1. Custo por tipo de saída (entrada taker 0.05%+0.05% slippage; saída no alvo maker 0.02% sem slippage; saída no stop taker).** Efeito: **+0.001 a +0.002R**, desprezível. O custo já era pequeno no diário (0.03–0.04R). Fica registrado: **não há ganho relevante a extrair do modelo de custo neste tempo gráfico** — ao contrário do intraday, onde o custo é o que mata.

**2. Carteira (1% de risco, 3x, 2 posições, trava −6R/semana, 200 sorteios da ordem dos sinais do mesmo dia):**

| Amostra | Período | Patrimônio (mediana) | CAGR | Drawdown mediano |
|---|---|---|---|---|
| A | 6.7 anos | 1.90× (p5 1.29 – p95 2.81) | +10.1%/ano | 27% |
| B | 6.7 anos | 1.37× (p5 0.81 – p95 2.10) | +4.8%/ano | 37% |
| C | 2.7 anos | 1.33× (p5 0.87 – p95 1.85) | +10.9%/ano | 19% |

**3. Mapa risco × posições (descritivo, bloco 4 do log).** Mais posições simultâneas aumentam CAGR e drawdown quase na mesma proporção, e reduzem a dispersão entre sorteios (menos dependência de qual sinal chegou primeiro). Ex. no universo A com 1% de risco: 1 posição → +5.4%/ano com DD 19%; 2 → +10.1% com DD 27%; 4 → +18.9% com DD 41%; 6 → +21.5% com DD 55%. **Escolher aqui o ponto de maior retorno seria ajuste a dados** — a escolha é do operador, pelo drawdown que tolera, e todos esses números pressupõem um edge que não está demonstrado.

### Amostras disponíveis e como estão sendo gastas

Amostra limpa é recurso finito. Situação em 22/09/2026:

| Amostra | O que é | Estado |
|---|---|---|
| A — 20 pares OKX | onde tudo nasceu | in-sample, gasta |
| B — 80 pares OKX | listados há ≥1000 dias, fora de A | gasta no 9.1 (estudo 6), inside bar (8), Landry (9), 123 de candles (10) e 1-2-3 (reexecução) |
| C — 83 pares OKX | listados há 400–1000 dias | gasta neste estudo |
| **D — 215 perps só da Binance** | não existem na OKX, ≥400 dias | **ainda limpa** |
| Paper trade | daqui para frente | único teste realmente fora da amostra no tempo |

**Infra da Binance** (`monitor/dados_binance.py`, criada em 22/09/2026): mesma interface de `baixar`, cache em `cache_binance/`, aceita os `instId` da OKX. Os 20 pares de A já estão baixados no diário.

**Atenção ao usar a Binance:** os *mesmos* pares na Binance **não são amostra independente** — é o mesmo mercado, no mesmo período, com séries quase idênticas. Servem para testar robustez de execução e diferença entre corretoras. A amostra realmente nova é a **D**: os 215 perpétuos que só existem na Binance.

## 13. 1-2-3 do Crisp — varredura de parâmetros + universo D — 22/09/2026

Script: `monitor/replay_123_varredura.py` · log: `claude/123_varredura.log`

Primeira varredura de parâmetros do projeto, feita a pedido e **assumida como exploratória**: os números da varredura não são evidência, porque a seleção infla o vencedor.

- **Varredura (20 pares OKX, 1D, 36 células):** mínimo do movimento 1 (2 ou 3), stop no fundo 3 ou 1, alvo 1.0/1.5/2.0× a amplitude, filtro de tendência (nenhum/MMA80/MME21).
- **Vencedora:** mov1≥3, stop no fundo 1, alvo 1.0×, filtro MME21 → +0.111R (n=632). Original: +0.066R.
- **Validação (universo D, amostra nova):** os 215 perpétuos USDT-M que só existem na **Binance**, fora de A, B e C, listados há ≥400 dias (lista congelada em `monitor/universo_d.txt`).
- **Critério pré-registrado:** IC95 > 0 no universo D **e** superar a regra original lá.

| Universo D (215 pares) | n | Expectância | IC95 |
|---|---|---|---|
| **Vencedora** | 2720 | **+0.071R** | [+0.004, +0.143] |
| Original | 11227 | −0.048R | [−0.137, +0.031] |

**Pelo critério pré-registrado: PASSA** (o primeiro em 13 estudos). A regra também fica positiva nos quatro universos: A +0.111R, B +0.064R, C +0.118R, D +0.071R.

### Mas não sobrevive aos testes de robustez — não usar

Três verificações feitas depois (todas enfraquecem, nenhuma foi usada para escolher nada):

1. **Bootstrap por semana em vez de por dia:** IC95 vai de [+0.004, +0.143] para **[−0.020, +0.159]**, cruzando zero. O critério usava reamostragem por dia; com trades de 23 dias de duração média, o dia é uma unidade otimista.
2. **O lucro é todo do lado vendido:** compras +0.019R (IC cruza zero), vendas +0.105R. Num universo de memecoins que caíram muito, isso é suspeito.
3. **Teste de beta (mesmo do estudo 6):** contra entradas aleatórias no mesmo par, mesma direção e mesma duração, o **excesso é +0.33%, IC [−1.12, +1.70]** — zero. Nas vendas, −0.14%. **O ganho é exposição à queda do universo, não timing.**

O que está saudável: 124 dos 212 pares positivos, mediana por par +0.092R, sem depender de um par isolado.

**Conclusão:** o critério pré-registrado era fraco demais para este caso. Duas lições incorporadas ao protocolo:
- **Bootstrap por bloco de semana** quando a duração média do trade passar de ~5 dias.
- **Teste de beta obrigatório** (excesso sobre entrada aleatória de mesma duração) antes de qualquer PASSA em estratégia direcional.

## 14. Carry do Carver (estratégias 10 e 20) — 22/09/2026

Script: `monitor/replay_carver_carry.py` · log: `claude/carver_carry.log` · fonte: *Advanced Futures Trading Strategies*, Robert Carver (2023)

Primeiro estudo **fora da família price action**: o sinal vem do **funding**, não do preço; a posição é contínua e dimensionada por volatilidade, sem stop nem alvo; a medida é Sharpe de carteira.

- **Carry no perpétuo** [interp]: `carry_anual = −funding médio do dia × 3 × 365`. Positivo = ficar comprado paga.
- **Forecast** = carry ÷ volatilidade (ambos anualizados) × 30 (estratégia 10) ou, relativo à mediana do dia e suavizado em 90 dias, × 50 (estratégia 20); limite ±20. Volatilidade como no livro: 0.3 da média de 10 anos + 0.7 de EWMA(32), anualizada.
- **Posição** = forecast/10 × peso × 20% de risco ÷ volatilidade, com buffer de 10%; funding pago/recebido na simulação; custo de 0.06% do nocional negociado.
- **Amostras:** A (20 pares) só desenvolvimento; **D (215 perps só da Binance) decide**.
- **Critério:** Sharpe com IC95 > 0 **e** alfa contra a carteira equal-weight com IC95 > 0.

| | Amostra A (desenvolvimento) | **Amostra D (decide)** |
|---|---|---|
| Estratégia 10 (carry simples) | Sharpe −0.40 | **Sharpe −0.20**, IC [−0.98, +0.61] |
| Estratégia 20 (carry relativo) | Sharpe **+1.77**, alfa +5.6%/ano (IC [+2.6, +8.8]) | **Sharpe +0.30**, IC [−0.48, +1.06]; alfa **−1.0%/ano**, IC [−4.2, +2.1] |

**Veredito: NÃO PASSA** (as duas). O Sharpe de +1.77 nos 20 pares não se replicou nos 215 — e ele já tinha acionado o alerta de sanidade pré-registrado (o livro reporta 0.8–1.0 para carry em futuros diversificados).

- **Por que a estratégia 10 é negativa:** o funding em cripto é quase sempre positivo (BTC: +11.6%/ano em média), então o carry simples fica quase sempre vendido, num período em que o mercado subiu. O carry relativo (20) é neutro por construção.
- **Erro de implementação encontrado na rodada de fumaça** (corrigido antes da rodada que decide, e registrado no docstring): nos primeiros dias de cada série a EWMA de volatilidade começa fria (chegava a 0.002% ao ano) e, como a posição divide pela volatilidade, isso gerava **posição de 1250× o capital** e retorno de +9376%/ano. Correções: descartar 60 dias de aquecimento, piso de 10% na volatilidade anual, teto de 1× por instrumento e 3× de alavancagem bruta.
- **Infra nova:** `dados_binance.baixar_funding` (histórico de funding desde 2019; a OKX limita a ~96 dias).

**Estado das amostras:** A, B, C gastas; **D agora foi usada duas vezes** (varredura do 1-2-3 e carry). Para o próximo estudo, a amostra limpa restante é o paper trade ou um universo novo (ex.: perps de outra corretora).

## 15. Skew do Carver (estratégia 24) — 22/09/2026

Script: `monitor/replay_carver_skew.py` · log: `claude/carver_skew.log`

**Tese:** investidor gosta de ativo-loteria (skew positiva) e paga prêmio para não carregar skew negativa. Então compra-se o que teve skew negativa recente e vende-se o que teve skew positiva. Em cripto isso é especialmente testável, porque memecoin é o caso extremo de ativo-loteria.

- **Forecast = −skew** dos retornos diários em janelas de 60, 120 e 240 dias, suavizado por EWMA de span = janela/4, escalas 33.3 / 37.2 / 39.2, limite ±20; a primária é a média das três.
- **Cross-sectional:** o mesmo forecast menos a mediana do dia.
- Dimensionamento, custo e limites: idênticos ao estudo 14.

| | Amostra A (desenvolvimento) | **Amostra D (decide)** |
|---|---|---|
| Skew combinada | Sharpe −0.65 | **Sharpe −0.26**, IC [−1.06, +0.51] |
| **Skew cross-sectional** | Sharpe **+0.64**, alfa +1.7%/ano | **Sharpe +0.67**, IC [−0.13, +1.44]; alfa +2.5%/ano, IC [−1.9, +7.0] |

**Veredito: NÃO PASSA** — mas é o resultado mais interessante dos 15 estudos, e por um motivo diferente dos outros.

- **Replicou:** +0.64 nos 20 pares e +0.67 nos 215 pares da Binance. Nenhum outro estudo repetiu o número fora da amostra.
- **A magnitude é plausível:** o livro reporta 0.3–0.6 para skew isolada em futuros. Não acionou o alerta de sanidade (ao contrário do carry relativo, que deu +1.77 e não replicou).
- **A versão direcional (combinada) é negativa,** o que também faz sentido: ela fica comprada em quase tudo que caiu feio, num mercado de memecoins.

### Por que este estudo não pode ser decidido com os dados que existem

Com Sharpe de 0.65 e ~6.3 anos de histórico, o erro padrão do Sharpe é ≈ 1/√anos ≈ 0.40. Ou seja, o IC95 tem largura de ±0.78 **independentemente de quantos pares usemos** — os pares são correlacionados e o que conta é o tempo. Para o IC95 sair de cima do zero com Sharpe 0.65, seriam necessários **~9 a 10 anos** de histórico. Perpétuo de cripto só existe desde 2019/2020.

**Consequência:** não é possível "provar" esta estratégia com dados históricos de cripto, nem gastando mais amostras. As saídas são (a) paper trade adiante, sabendo que levaria anos para confirmar; (b) aceitar operar com evidência fraca e tamanho pequeno, o que é decisão do operador, não do teste; ou (c) arquivar.

**Estado das amostras:** A, B, C gastas; D usada três vezes (varredura do 1-2-3, carry, skew). Depois deste estudo, a amostra limpa restante é o paper trade.

## 16. Mais quatro do Carver: momentum XS, aceleração e mean reversion rápida — 22/09/2026

Scripts: `monitor/replay_carver_outras.py` (19 e 23) e `monitor/replay_carver_mr.py` (26 e 27) · logs: `claude/carver_outras.log`, `claude/carver_mr.log`

Família de **quatro testes na mesma amostra D**, então cada um usa **IC de 98.75%** (Bonferroni, 0.05/4) em vez de 95%. Mesmo arcabouço dos estudos 14 e 15.

| Estratégia | Sharpe no livro | Amostra A | **Amostra D (decide)** | Veredito |
|---|---|---|---|---|
| 19 — momentum cross-section | — | −0.00 | **−0.19** | não passa |
| 23 — aceleração | 0.20–0.59 | +0.25 | **+0.02** | não passa |
| 26 — mean reversion rápida (1H) | 0.44–0.75 | −1.29 | **−0.46** | não passa |
| 27 — idem, com filtro de tendência | — | −0.81 | **−0.34** | não passa |

**Value (estratégia 22) não foi testada:** o próprio livro reporta **SR −0.06** para ela isolada e só a usa com 5% de peso numa combinação. Gastar amostra nela não se justifica.

### O achado que vale: mean reversion tem o sinal invertido em cripto

Separei custo de sinal rodando a 26 com custo zero (8 pares, amostra A):

| | Sharpe |
|---|---|
| Com custo (0.06% por giro) | −1.53 |
| **Sem custo nenhum (bruto)** | **−0.80** |

**O custo não é a causa.** Comprar quando o preço cai abaixo do equilíbrio de 5 dias — que rende 0.44–0.75 em futuros — perde dinheiro em cripto **antes de qualquer custo**. No horizonte de horas, cripto **continua** o movimento em vez de reverter.

E o espelho (comprar o que se afastou para cima) não resolve: o bruto seria ≈ +0.80, mas girar de hora em hora custa ~0.73 de Sharpe, sobrando ~+0.07. É o mesmo muro dos 11 setups intradiários dos vídeos.

### Balanço do livro

Das 30 estratégias, 6 foram testadas — as que fazem sentido em perpétuo e não são pura tendência (carry 10/20, skew 24, momentum XS 19, aceleração 23, mean reversion 26/27). Só a **skew relativa** sobreviveu, com +0.67 contra os 0.60–0.75 que o livro reporta em futuros. As de tendência confirmaram o que 11 estudos de vídeo já indicavam, e o carry e a mean reversion falharam com mecanismo identificável.

## 17. Três de "151 Trading Strategies" (Kakushadze & Serur) — 22/09/2026

Script: `monitor/replay_k151.py` · log: `claude/k151.log` · fonte: *151 Trading Strategies*, cap. 3 (Stocks)

Famílias que ainda não tinham sido testadas: reversão **cross-sectional** (o estudo 16 testou reversão temporal) e anomalia de **baixa volatilidade**. Três testes na amostra D → IC de 98.33% (Bonferroni).

| Estratégia | Amostra A | **Amostra D (decide)** | Veredito |
|---|---|---|---|
| 3.9 reversão XS, 1 dia | Sharpe −1.96 | **−0.09** | não passa |
| 3.9 reversão XS, 5 dias | Sharpe −1.75 | **−0.37** | não passa |
| 3.4 baixa volatilidade | Sharpe −0.16 | **+0.49**, IC [−0.50, +1.45] | não passa |

**O que se aprende:**
- **Reversão cross-sectional é fortemente negativa nos 20 majors** (−1.96), ou seja, quem sobe mais que o grupo *continua* subindo no dia seguinte. É o mesmo sinal do estudo 16 (continuação, não reversão), agora no corte transversal.
- **Mas o espelho não serve:** momentum XS de 1 dia daria +1.96 nos majors e apenas **+0.09** nos 215 alts. O efeito existe só onde já olhamos, e some fora da amostra.
- **Baixa volatilidade inverte de sinal entre as amostras** (−0.16 e +0.49), o que é assinatura de ruído, não de prêmio de risco.

Pairs trading (3.8) não foi testada: é o caso N=2 da 3.9, que falhou.

## 18. Momentum de qualidade — "frog in the pan" (Gray & Vogel) — 22/09/2026

Script: `monitor/replay_qmom.py` · log: `claude/qmom.log` · fonte: *Quantitative Momentum*

**Tese:** alta construída devagar (muitos dias pequenos positivos) passa despercebida e continua; alta aos trancos vem de atenção e reverte. Mede-se com **FIP = sinal(retorno) × (% dias negativos − % dias positivos)** em 252 dias — quanto menor, mais suave a trajetória.

- Momentum 252 dias pulando os últimos 21 (o "12-2" do livro), rebalanceado a cada 21 dias.
- Versão "qualidade": dentro do quintil de maior momentum, compra os de menor FIP; no quintil inferior, vende os de maior FIP.
- Controle: momentum XS puro, sem o filtro.

| | Amostra A | **Amostra D (decide)** |
|---|---|---|
| Momentum XS puro (controle) | Sharpe −0.04 | **−0.24**, IC [−1.22, +0.75] |
| Momentum de qualidade (FIP) | Sharpe −0.22 | **−0.01**, IC [−1.05, +1.04] |

**Veredito: NÃO PASSA** (as duas). Momentum de 12 meses no corte transversal não funciona em cripto, com ou sem o filtro de qualidade — os dois ficam em torno de zero, sem diferença entre si. O prêmio que o livro documenta em ações não aparece aqui.

## 19. Combo de três prêmios transversais — e o que ele revela sobre a skew — 22/09/2026

Script: `monitor/replay_combo_premios.py` · log: `claude/combo_premios.log`

**Hipótese (não é garimpo de parâmetro):** skew (estudo 15, +0.67), baixa volatilidade (17, +0.49) e carry relativo (14, +0.30) medem a mesma ideia — comprar o "chato", vender o "loteria". Se são medidas ruidosas do mesmo prêmio, combiná-las cancela ruído idiossincrático. As correlações entre os forecasts confirmam que são medidas diferentes: +0.42 (skew × vol), −0.15 (skew × carry), −0.21 (vol × carry).

**Amostra nova (E):** os 153 perpétuos da Binance correspondentes aos pares OKX de B e C, fora de A e D (`monitor/universo_e.txt`). Nenhum componente deste combo os tinha visto.

| | Amostra A (desenvolvimento) | **Amostra E (decide)** |
|---|---|---|
| **Combo dos três** | Sharpe +1.29, alfa +3.2%/ano | **Sharpe +0.42**, IC [−0.30, +1.21], **alfa −0.1%/ano** |
| skew isolada | +0.59 | +0.20 |
| baixa volatilidade | −0.16 | +0.24 |
| carry relativo | +1.63 | +0.36 |

**Veredito: NÃO PASSA.**

### O que isso corrige no estudo 15

A skew deu **+0.64 (A), +0.67 (D) e agora +0.20 (E)**. A "replicação" que parecia forte não se sustentou numa terceira amostra. A leitura honesta passa a ser: **todos os prêmios transversais em cripto ficam entre +0.2 e +0.4 de Sharpe, com alfa contra o mercado ≈ 0**. Isso é indistinguível de zero com o histórico disponível, e a diferença entre eles é ruído.

Combinar não resolveu: o combo (+0.42) ficou na mesma faixa dos componentes, e não acima deles, o que indica que o pouco que existe é o mesmo pedaço de exposição em todos — não três fontes independentes de retorno.

## 20. Cash-and-carry (spot + perpétuo) — **PASSA**, com ressalva grande — 22/09/2026

Script: `monitor/replay_cash_and_carry.py` · log: `claude/cash_and_carry.log` · fonte: *151 Trading Strategies*, estratégia 6.2

**É a primeira estratégia a passar no critério pré-registrado, em 20 estudos.** Também é a única cujo retorno **não depende de prever nada**: compra-se o ativo no mercado à vista e vende-se o perpétuo na mesma quantidade. A posição fica neutra em preço e o que sobra é o funding, pago por quem está alavancado comprado. Ataca diretamente o achado do estudo 14 ("o carry é real e coletável, mas a variância do preço o engole").

- **Variante primária ("condicional"):** carrega o par só quando a média de funding dos últimos 7 dias é positiva.
- **Capital:** metade no spot, metade como margem do perpétuo (sem alavancagem; sem risco de liquidação).
- **Custo:** 0.30% por ciclo completo (as duas pernas, ida e volta).

| Amostra | Retorno | IC95 | Sharpe | Vol |
|---|---|---|---|---|
| A (19 majors, desenvolvimento) | +5.4%/ano | [+4.1%, +6.7%] | +5.50 | 1.0% |
| **D (144 alts, decide)** | **+6.3%/ano** | **[+4.8%, +8.0%]** | **+5.56** | 1.1% |

Drawdown máximo de **2.03%** em 6.6 anos; pior dia −0.30%. Média de 47 pares carregados por dia.

### A ressalva que muda a conclusão prática: o prêmio secou

| Período | D (alts) | A (majors) |
|---|---|---|
| 2020–2026 | +6.3%/ano | +5.4%/ano |
| 2024–2026 | +3.1%/ano | +1.6%/ano |
| **2025–2026** | **+1.0%/ano** (IC [+0.5, +1.5]) | **−0.9%/ano** (IC [−1.6, −0.2]) |

Ano a ano nos alts: 2020 +10.2%, 2021 +20.7%, **2022 −1.5%**, 2023 +4.1%, 2024 +6.6%, 2025 +0.9%, 2026 +0.9%.

O grosso do retorno veio de 2020–2021, quando havia alavancagem comprada em excesso. Depois disso o prêmio foi competido: hoje rende ~1%/ano nos alts e **negativo nos majors**. Isso bate com a literatura, que reporta o Sharpe do carry em cripto caindo de 6.4 (2020–2025) para negativo em 2025.

**Sensibilidade ao custo** (o risco operacional principal, porque em alt ilíquido 0.30% é otimista):

| Custo por ciclo | Retorno | Sharpe |
|---|---|---|
| 0.3% (modelado) | +6.3%/ano | +5.56 |
| 0.6% | +4.7%/ano | +3.95 |
| 1.0% | +2.6%/ano | +1.99 |
| 2.0% | **−2.7%/ano** | −1.56 |

**O que o teste não modela:** slippage real em alts ilíquidos, risco de delistagem do perpétuo enquanto a posição está montada (a amostra só tem pares vivos hoje), risco de corretora/custódia, e mudanças de taxa por nível de volume.

**Veredito: PASSA o critério, e é mecanicamente operável — mas no regime atual rende ~1%/ano**, abaixo de aplicações em stablecoin, e com o custo real podendo zerar isso. A leitura honesta: a estratégia é real e o mecanismo existe, só que o prêmio hoje é pequeno demais para justificar o trabalho e os riscos operacionais. Se o funding voltar a níveis de 2020–2021, ela volta a fazer sentido — e é fácil monitorar isso, porque o próprio sinal (média de funding de 7 dias) diz quando o prêmio está de volta.

## 21. Sazonalidade (hora do dia e dia da semana) — 22/09/2026

Script: `monitor/replay_sazonalidade.py` · log: `claude/sazonalidade.log`

Cripto negocia 24/7, mas Ásia, Europa e EUA têm fluxos diferentes, e fim de semana tem menos liquidez. Se houver padrão, ele roda 100% mecanicamente — é só um relógio.

**Seleção sem garimpo:** a melhor hora e o melhor dia foram escolhidos na **primeira metade** do histórico dos 20 pares; só eles foram testados nos 60 pares da amostra E, que a seleção nunca viu.

| Escolhido no desenvolvimento | Amostra A (todo o histórico) | **Amostra E (decide)** |
|---|---|---|
| Comprado às 15h UTC | −10.1%/ano, Sharpe −0.53 | **−12.0%/ano**, Sharpe −0.54 |
| Comprado no sábado | +19.8%/ano, Sharpe +0.95 | **+16.0%/ano**, IC97.5 [−7.7%, +38.5%], Sharpe +0.60 |

**Veredito: NÃO PASSA** (as duas). O efeito de sábado aparece nas duas amostras com sinal positivo e tamanho parecido, mas o intervalo cruza zero: são só ~350 sábados em 6,6 anos, e cada um é um evento ruidoso. É o mesmo problema de poder estatístico da skew — não há amostra suficiente no tempo.

### Onde o efeito está (descritivo)

| Cesta | Média por sábado | % positivos | t | ~ao ano |
|---|---|---|---|---|
| Só BTC | +0.040% | 53.4% | +0.42 | +2.1% |
| Só ETH | +0.237% | 56.2% | +1.49 | +12.3% |
| 5 maiores | +0.409% | 58.9% | +2.77 | +21.3% |
| **20 majors** | **+0.441%** | **64.6%** | **+2.93** | +22.9% |
| 60 alts | +0.368% | 59.0% | +1.86 | +19.1% |

**Só BTC não tem efeito.** Ele aparece por diversificação: 83% dos pares individuais (35 de 42) têm sábado positivo, mas só 3 têm significância sozinhos — padrão de efeito pequeno e difuso. A sexta também aparece forte (+0.616% nos alts, t=+2.22), então parece ser um efeito de "fim de semana", não de sábado isolado.

**Fragilidades registradas:** os 5 melhores sábados somam +45.7% de um total de +106.6% (metade do retorno em 5 de 350 dias); 2022 ficou em −0.9% e 2026 está em −4.2% com 45% de acerto.

### Em teste de papel desde 23/09/2026

Script: `monitor/sabado_paper.py` · registro: `claude/sabado-paper.md` · workflow: `.github/workflows/sabado-paper.yml`

Regra **congelada** (não alterar durante o teste): comprar a cesta de peso igual no fechamento de sexta UTC, vender no fechamento de sábado, custo de 0.06% e funding descontados. Registra em paralelo a cesta de 20 majors (principal) e a de 5 maiores (operacionalmente mais simples). **Nenhuma ordem é enviada.**

**Critério de leitura, fixado antes de começar:** só reavaliar com **104 sábados novos (~2 anos)**. Qualquer leitura antes disso é ruído — com 52 observações por ano e a dispersão medida, nada menos que isso distingue +20%/ano de zero.

## 22. Trend following canônico (Carver, estratégia 9) — 22/09/2026

Script: `monitor/replay_carver_trend.py` · log: `claude/carver_trend.log`

Fecha um buraco: os 11 estudos de vídeo testaram tendência com stop e alvo; o estudo 16 testou a versão transversal e a aceleração. Faltava a **forma canônica**: posição contínua e direcional, combinando EWMAC(8,32), (16,64), (32,128) e (64,256), com alvo de risco — a base da indústria de managed futures.

| | Amostra A | **Amostra E (decide)** |
|---|---|---|
| Trend canônico | Sharpe +0.20, alfa +5.6%/ano | **Sharpe +0.01**, IC [−0.72, +0.75]; alfa +6.2%/ano, IC [−5.9%, +18.5%] |

**Veredito: NÃO PASSA.** Com isso, a família tendência foi testada em três formas independentes (setup com stop/alvo, transversal e canônica direcional) e as três dão zero em cripto.

## 23. Acervo FMZ (strategies-for-test) — triagem por amostra sorteada — 23/09/2026

Scripts: `monitor/fmz/` (índice, classificação, sorteio), `monitor/fmz_motor.py` (emulador do broker do Pine) e `monitor/replay_fmz_triagem.py` · log: `claude/fmz_triagem.log`

**O acervo:** 5.807 estratégias da biblioteca da FMZ (repo `strategies-for-test`). 91% são PineScript, e 80% foram republicadas em série pela conta "ChaoZhang" a partir de scripts do TradingView. Pela classificação por nome, ~85% são combinações de indicadores das famílias que os estudos 1–22 já cobriram:

| Família (rótulo primário, pelo nome) | Estratégias |
|---|---|
| rompimento de canal / Donchian / breakout | 1.590 |
| tendência / médias / MACD / Supertrend | 1.415 |
| oscilador / reversão (RSI, Bollinger, CCI) | 1.158 |
| sem rótulo / ferramentas / utilitários | 704 |
| SMC / pivôs / suporte-resistência | 188 |
| volume / VWAP | 182 |
| grid / martingale / DCA | 141 |
| padrões de candle | 119 |
| market making / HFT / order book | 116 |
| arbitragem / hedge / base | 88 |
| sazonal, rompimento de volatilidade, pares, ML | 106 |

**Amostra representativa, sem escolha a dedo:** população de 3.764 scripts (Pine com `strategy()`, sem `request.security`, até 6.000 caracteres, família de indicador). Sorteio com semente 20260923 (`monitor/fmz/fila_sorteio.json`). Foram traduzidas as 12 primeiras traduzíveis, com os **parâmetros padrão de cada script**; uma foi pulada (stop e alvo em *ticks*). No diário, com custo de 0.18%, 0.05% de slippage por ordem stop e o funding real da Binance.

**Critério:** etapa 1 em A (avança com n ≥ 100, líquido > 0 e excesso > 0); etapa 2 em DE (368 perps da Binance = D + E), decide com `abs` e `excesso` IC > 0 a 1 − 0.05/K. K = 7 que avançaram + 4 hipóteses do estudo 24 = **11**, confiança 99.55%.

| Estratégia sorteada | A: líquido | A: excesso | **DE: absoluto** | **DE: excesso** | Veredito |
|---|---|---|---|---|---|
| 00 bandpass (SAR) | +1.12% | +1.30% | +0.61% | +0.38% | não passa |
| 01 EMA/HMA200 + RSI | +6.91% | −2.10% | — | — | parou em A |
| 02 SMA 9×21 + RSI (SAR) | +4.30% | **+2.08%** | +0.63% | +0.09% | não passa |
| 03 Chandelier exit | +30.8% | +16.3% | +2.55% | +0.11% | não passa |
| 04 vende sempre, 7 dias | −1.09% | +0.09% | — | — | parou em A |
| 05 Jim's MACD | +3.41% | **+1.24%** | +0.42% | +0.17% | não passa |
| 06 bandas EMA300 | −1.25% | +0.10% | — | — | parou em A |
| 07 máxima de 200 / ATR | +17.1% | +5.55% | +1.01% | −0.43% | não passa |
| 08 SMA 14×28 (SAR) | +6.88% | **+3.03%** | +1.17% | +0.54% | não passa |
| 09 CCI ±100 (SAR) | −4.68% | −0.93% | — | — | parou em A |
| 10 Big 3 (SMA 20/40/80) | +5.84% | +0.67% | +0.78% | −0.31% | não passa |
| 11 BB/Fib/MACD/RSI ("GPT") | −0.34% | −0.08% | — | — | parou em A |

(% por trade; em negrito, excesso com IC95 > 0 em A. Todos os IC de DE cruzam zero.)

**Veredito: NÃO PASSA** — nenhuma das 12.
- **Em A, 7 de 12 pareciam boas**, e três cruzamentos de médias tinham até excesso transversal significativo. Em 368 pares, tudo cai para ±0.5% por trade, indistinguível de zero. É o mesmo padrão de todos os estudos anteriores: o que "funciona" nos 20 majors é a história desses 20 ativos em 2019–2026.
- **Custo:** a de maior giro (11, "GPT", 0.8 dia por trade) perde com confiança; o custo sozinho a mata.
- **Leitura para o acervo inteiro:** com 12 sorteadas e nenhuma sobrevivendo, a proporção de estratégias com edge nesse acervo é baixa (IC95 de Clopper-Pearson para 0/12: até 26%). Isso não prova que nenhuma das 3.764 funciona. Diz que achar uma exigiria testar muitas, e cada teste consome a mesma amostra.

### Viés da linha de base de mesmo par — encontrado aqui, afeta o teste de beta dos estudos 6 e 13

Antes de rodar dado real, as 12 traduções rodaram num passeio aleatório sem drift (`monitor/fmz_teste_passeio.py`, 120 séries, 480 passos intra-candle):
- **O motor está limpo:** o bruto fica em zero nas 12.
- **A linha de base do estudo 6 não está:** o "excesso sobre entrada aleatória no mesmo par" sai significativo em 5 das 12. Dá +1.7% numa estratégia de contra-tendência e −0.5 a −1.2% nos seguidores de tendência.
- **Causa:** a linha de base usa a deriva realizada da série inteira, inclusive o futuro do trade, e a direção da estratégia se correlaciona com ela.

**Correção adotada daqui em diante:** linha de base **transversal**, com o mesmo lado e as mesmas datas exatas em até 30 outros pares do universo. No passeio aleatório ela acompanha o bruto e não gera falso positivo. Em dado real, remove a exposição ao mercado no período do trade, que era exatamente a preocupação dos estudos 6 e 13. A de mesmo par fica impressa como descritivo (`excesso_par`).

Nos estudos 6 e 13 o viés não mudaria o veredito: os dois eram NÃO PASSA pelo teste de beta. O 9.1 e o 1-2-3 são seguidores de tendência, e para eles a linha de base antiga é enviesada **contra** a estratégia. O excesso "zero" de lá pode ter sido levemente pessimista. Fica o alerta: essa linha de base não serve para aprovar nada, e sobretudo não serve para aprovar contra-tendência.

## 24. Acervo FMZ — os mecanismos distintos — 23/09/2026

Scripts: `monitor/replay_fmz_mecanismos.py` e `monitor/replay_fmz_base_trimestral.py` · logs: `claude/fmz_mecanismos.log`, `claude/fmz_base_trimestral.log`

Fora da sopa de indicadores, o acervo tem poucos mecanismos testáveis com candles. Market making, HFT e arbitragem entre corretoras (~200 scripts) precisam de livro de ofertas e ficaram de fora. Martingale também: o plano de risco (1% por trade) o proíbe por construção. Quatro hipóteses com poder de decisão, pré-registradas com o estudo 23 e dentro do mesmo K = 11 (confiança 99.55% em DE):

- **M1a Dual Thrust (stop and reverse):** parâmetros do acervo, N=4 e K=0.5, executado no caminho de 1h. Sempre posicionado.
- **M1b Dual Thrust intradiário:** as mesmas linhas, zerando no fim do dia UTC.
- **M2 Balanceamento 50/50:** gatilho de 5%, checado de hora em hora, custo de spot 0.15%. Medido contra o 50/50 parado.
- **M4 Pares:** Bollinger(20, 2) na razão moeda/BTC, saída na média, duas pernas (0.36% de custo).

Validação no passeio aleatório (`monitor/fmz_teste_passeio_mec.py`): pares e Dual Thrust SAR dão bruto zero. O intradiário tinha +0.11% com 20 passos por hora, que cai para +0.04% (não significativo, abaixo do slippage cobrado) com 120 passos. Era discretização do sintético.

**Correção de registro feita em A, antes de rodar DE:** a medida do M2 estava registrada como diferença **aritmética** de retornos diários. Em A ela deu −10.6%/ano, enquanto o balanceado terminava acima do parado em 15 de 20 pares (mediana 4.71× contra 2.75×). A hipótese ("demônio de Shannon") é de ganho **geométrico**, então a medida que decide passou a ser a diferença de **log-retornos**. A aritmética segue no log.

| Hipótese | A (descritivo) | **DE: absoluto** | **DE: excesso** | Veredito |
|---|---|---|---|---|
| M1a Dual Thrust SAR (5.1 dias/trade) | +0.31%, excesso +0.31% (IC95 > 0) | −0.11% | **−0.26%**, IC99.5 [−0.48, −0.05] | não passa |
| M1b Dual Thrust intradiário | −0.14% | −0.27% | **−0.16%**, IC99.5 [−0.24, −0.09] | não passa |
| M4 pares moeda/BTC | **−3.59%**, IC95 [−6.5, −1.3] | +0.14% | +0.23%, IC99.5 [−0.45, +0.82] | não passa |
| M2 balanceamento (excesso de log-retorno) | +5.3%/ano, IC95 [−8, +19] | — | +7.0%/ano, IC99.5 [−8.3, +22.6] | não passa |

**Veredito: NÃO PASSA** (os quatro).
- **Dual Thrust:** o excesso positivo em A se inverte em DE e fica **negativo com confiança** nas duas versões. O rompimento de 0.5× o range de 4 dias entra tarde. O intradiário, com ~150 mil trades, perde até o custo.
- **Pares:** em A, comprar a moeda que caiu contra o BTC perde com confiança (−3.6%/trade). Em DE fica em zero. É o mesmo "continuação, não reversão" dos estudos 16 e 17.
- **Balanceamento:** centro positivo nas duas amostras (+5 a +7%/ano de log-retorno), mas com IC de ±15%/ano. Terminou acima do parado em 75% dos majors e só em 55% dos 368 pares, onde a mediana dos dois é de **perda** (0.66× contra 0.58×). Mesmo que o excesso fosse real, é 50% comprado em cripto: ele reduz o arrasto de volatilidade, mas não cria retorno positivo onde o ativo cai.

**Uso das amostras:** D e E foram usados de novo, agora para 11 hipóteses (estudos 23 e 24), com Bonferroni.

### M3 — base de futuros trimestrais (medição, sem teste)

É o 期现对冲 / 跨期对冲 do acervo e a versão com vencimento do cash-and-carry do estudo 20. **A diferença que importa:** no perpétuo o retorno depende do funding *futuro*; no trimestral, a base fica **travada na entrada**. A montagem coin-M funciona assim: compra a moeda, deposita como margem e vende o trimestral inverso no mesmo valor em USD. Fica neutra em dólar sem capital extra e é **praticamente não liquidável**: patrimônio e margem de manutenção escalam juntos com 1/preço, e só a divergência entre marcação e índice mexe nisso. O retorno sobre o capital é F/S − 1 no vencimento.

| Coin-M | Carry realizado 2020–2026 (1º dia do contrato até o vencimento, líquido de 0.30%/ciclo) | Pior trimestre (anualizado) | Base hoje (mediana 30 d, anualizada) |
|---|---|---|---|
| **BTC** | **+7.1%/ano** (+50% em 6.0 anos) | −0.7% | 4.2% (trimestre atual), 4.7% (próximo) |
| **ETH** | **+7.0%/ano** (+49% em 5.9 anos) | −2.4% | 4.5% / 3.4% |
| XRP | +5.5%/ano | −8.4% | 1.5% / 4.1% |
| SOL (1.7 ano) | +1.2%/ano | −3.8% | 3.3% / 2.1% |
| BNB | −1.7%/ano (base negativa 2022–2024) | −11.4% | 8.3% / 5.5% |

Base anualizada mediana do trimestre corrente, BTC: 2020 11.2% · 2021 13.0% · 2022 1.6% · 2023 5.5% · 2024 10.0% · 2025 6.1% · **2026 2.6%**.

**Leitura:** dos três mecanismos sem previsão nenhuma (estudo 20, este e o balanceamento), o trimestral em BTC/ETH é o de melhor histórico. Rendeu ~7%/ano por seis anos, com o pior trimestre em −0.7%, e o prêmio **não secou como o do perpétuo**: em 2025 ainda pagou 6%. Em 2026, porém, a mediana caiu para ~2–3%. Nos últimos 30 dias ele trava ~4.5%/ano bruto. O custo é de ~1.2%/ano rolando a cada trimestre, ou ~0.6% no contrato do semestre seguinte, o que deixa **~3.5–4%/ano líquido**. É mecanicamente operável, sem risco de preço e praticamente sem risco de liquidação na montagem coin-M. Mas o retorno atual é de renda fixa, não de trading, e só se justifica se vencer o que o mesmo capital renderia parado em stablecoin. Riscos não modelados: corretora e custódia, USDT contra USD, e o preço executável contra o fechamento diário.

## 25. Desbloqueio de tokens para insiders — teste de papel desde 23/09/2026

Estudo feito no repo separado `token-unlocks` (desenho, resultado e robustez no README de lá). Vender o perpétuo 7 dias antes de um desbloqueio ≥ 1% da oferta com ≥ 50% para insiders **passou** no teste pré-registrado de 2025–2026: excesso de +2.1% por evento, IC98.75 [+0.8, +3.4], e +2.9% absoluto. Sobreviveu a bootstrap por token, placebo e dose-resposta. A ressalva é de concentração: sem os 3 maiores contribuidores, o IC toca zero.

**Teste de papel:** `monitor/unlock_paper.py` · registro: `claude/unlock-paper.md` · roda no workflow horário (`btc-monitor.yml`), com `continue-on-error`.
- **Regra congelada:** descrita no docstring. Registra a versão **pura** (só a venda) e a **com hedge** (venda + cesta dos 20 majors), com custo e funding real. **Nenhuma ordem é enviada.**
- **Calendário:** a DefiLlama é atualizada 1× por dia. Evento que aparece depois da data de entrada é descartado ("conhecido tarde"), para não olhar o futuro.
- **Preços:** vêm do data.binance.vision, com a API como reserva, porque os runners do GitHub ficam nos EUA. Sem a API, o funding fica pendente até o arquivo mensal sair. Os dois caminhos foram validados em simulação.
- **Critério de leitura, fixado antes de começar:** só reavaliar com **150 trades fechados** (~7–8 meses no ritmo de 2025–2026).

## 26. Perpétuo recém-lançado com stop — teste de papel desde 23/09/2026

Estudo no repo separado `binance-listings`. Vender perpétuo novo **não passou**: em 654 lançamentos (2020–2026, inclusive deslistados), 73% caem em 30 dias (mediana −27% no teste), mas altas de até +3.072% deixam a média negativa, e o vendido ainda paga funding. Uma versão com stop só pode ser testada em lançamentos futuros, porque foi imaginada depois de ver os dados.

**Teste de papel:** `monitor/novos_paper.py` · registro: `claude/novos-paper.md` · workflow horário, com `continue-on-error`. **Encerrado em 02/01/2027** pelo Gabriel, por falta de eventos (1 trade de 100 em mais de três meses; a Binance lança quase só ação e ETF).
- **Regra congelada, com parâmetros redondos e sem otimizar no histórico:** vender na abertura do 2º dia após o lançamento, recompra obrigatória a +50%, saída em 30 dias.
- **Comparação:** registra junto a versão sem stop e o excesso sobre os 20 majors.
- **Leitura:** só com **100 trades fechados**. A maioria dos lançamentos de 2026 é de ações e commodities (69 de 73 nos últimos 70 dias), então isso leva ~1.5–2 anos.

## 27. Funding extremo como gatilho de squeeze — 04/10/2026

Script: `monitor/replay_funding_squeeze.py` · log: `claude/funding_squeeze.log`

Primeiro uso do funding como **timing direcional**; até aqui ele só tinha sido prêmio contínuo (14, 19, 20). Mecanismo: funding extremo indica um lado alavancado lotado, e o preço começando a andar contra ele dispara liquidação em cascata.

- **Regra (diário UTC):**
  - **Venda:** funding do dia ≥ p95 dos 180 dias anteriores e ≥ +0.06%/dia, com fechamento abaixo da mínima de ontem.
  - **Compra:** funding ≤ p5 e ≤ −0.03%/dia, com fechamento acima da máxima de ontem.
  - **Execução:** entra na abertura seguinte e sai em 3 dias, sem stop, uma posição por par.
- **Critério:** universo DE (368 pares), `abs` **e** `excesso` transversal com IC95 > 0 e bootstrap por semana. A é só descritivo. Não houve grade.
- **Placebo pré-registrado:** a mesma regra com o funding de 365 dias antes.
- **Contagem feita antes de qualquer retorno:** 4.103 trades no DE, em 314 semanas.

| Universo DE | n | Absoluto | Excesso transversal |
|---|---|---|---|
| **Primária (decide)** | 4103 | −0.40%, IC [−1.38, +0.62] | **−0.56%**, IC [−1.05, −0.04] |
| Placebo (funding de 365 d antes) | 3376 | +0.00% | **−0.45%**, IC [−0.85, −0.10] |
| Sem gatilho de preço | 14346 | +0.26% | +0.01%, IC [−0.21, +0.25] |
| Gatilho, H=1 / H=7 | 4759 / 3558 | −0.04% / −0.48% | −0.22% / −0.90% |

**Veredito: NÃO PASSA.** O excesso fica até negativo com confiança.
- **O funding não acrescenta nada:**
  - **Primária vs. placebo:** a primária (−0.56%) e o placebo (−0.45%) têm praticamente o mesmo excesso. O negativo vem do gatilho de preço: no diário, em alts, o rompimento da máxima ou mínima de ontem tende a voltar nos 3 dias seguintes em relação ao mercado.
  - **Sem o gatilho:** o funding extremo sozinho tem excesso zero (+0.01%, n=14.346).
- **Mesmo padrão de sempre em A:** nos 20 majors a primária parecia boa (excesso +0.97%, IC [−0.00, +1.96]; H=7 +1.99%, IC > 0). Nos 368 pares virou negativa.
- **Não tratar como pista:** "só compras, sem gatilho" tem `abs` +1.07% com IC > 0 no DE, mas o excesso é −0.13%. É o funding negativo **recebido** pelo comprado (carry), não timing, e o carry já foi estudado (estudo 20: o prêmio secou).

## 28. Vender o perpétuo após anúncio de deslistagem na Binance — 04/10/2026

Script: `monitor/replay_deslistagem.py` · log: `claude/deslistagem.log` (1ª rodada, com dois bugs: `claude/deslistagem_v1.log`)

- **Eventos:** feed público de anúncios da Binance (catálogo 161 desde 02/2022, mais 2020–2021 dos catálogos 48/49). Cada evento é um token num título "Binance Will Delist A, B on data", sem stablecoins/wrapped. São 162 eventos em 45 anúncios; **62 com perpétuo USDT-M negociando, em 24 anúncios**.
- **Regra:** vende o perpétuo na abertura da 2ª hora cheia após o anúncio. Sai 24h antes do primeiro dos dois prazos (deslistagem do spot ou fim do perpétuo), em média após 11 dias. Sem stop.
- **Critério:** `abs` (custo de 0.18% + funding real) **e** `excesso` sobre vender os 20 majors, com IC95 > 0. Bootstrap **por anúncio**. Mínimo de 20 anúncios.
- **Dados:** candles de 1h e funding do `data.binance.vision`, que preserva contratos removidos.

| Perpétuo (positivo = vendido ganhou) | n | Média | IC95 |
|---|---|---|---|
| **Absoluto (decide)** | 62 | **−25.5%** | [−115.4, +19.2] |
| **Excesso sobre majors (decide)** | 62 | **−20.6%** | [−105.4, +23.7] |
| Funding recebido | 62 | −2.8% | [−6.7, −0.4] |
| Reação perdida (anúncio → entrada) | 62 | +13.8% | [+8.3, +18.9] |
| Placebo (mesma janela, 30 dias antes): excesso | 62 | +4.0% | [−0.9, +9.0] |

**Veredito: NÃO PASSA.**

- **O trade típico ganha, a cauda destrói.** 46 de 62 trades são positivos, com mediana de +19%. Os cinco piores, porém, são −2245% (ALPACA), −204% (HFT), −94% (A2Z), −69% (HIFI) e −59% (NFP). O ALPACA é real: o perpétuo subiu ~33x num short squeeze após o anúncio de 24/04/2025, com funding de −2% por hora. Retirar os piores leva a média para +11% a +19%, mas esse recorte é pós-hoc e não serve como evidência. A distribuição é de vendido em ativo de pouca liquidez: perda sem limite e assimetria contra o vendido.
- **O funding cobra o vendido** (−2.8% em média): o lado vendido fica lotado depois do anúncio.
- **O mecanismo existe no spot** (descritivo, 116 eventos em 31 anúncios): queda de −20% já antes da entrada e **mais −21%** até a deslistagem (IC [−34.7, +0.7]). No perpétuo, porém, a queda vira alvo de squeeze, porque a liquidez do spot some e o perpétuo fica livre para ser manipulado.
- **Placebo:** esses tokens já caíam ~4–5% na mesma janela um mês antes ("token morrendo"). É pequeno perto da mediana pós-anúncio.

**Correções de bug feitas depois da 1ª rodada** (registradas no docstring). Nenhuma muda regra:
1. `_meses()` perdia o último mês quando a saída caía no dia 1º. Isso deixou a cesta do ALPACA vazia, e só por isso a 1ª rodada mostrava excesso de +12.5% com IC > 0.
2. Seis perpétuos já encerrados (candles planos, volume zero) entravam como trades de 0%.

**Não tratar como pista para variar aqui:** uma versão com stop é hipótese nova, imaginada depois de ver a cauda. Só pode ser testada com anúncios futuros, no papel (como o estudo 26). Mesmo assim, stop horário não protege contra um squeeze que abre com salto de 93% em uma hora.

## 29. Comprar o perpétuo após anúncio de listagem no spot da Binance — 04/10/2026

Script: `monitor/replay_listagem.py` (reusa a infra do 28) · logs: `claude/listagem.log`, `claude/listagem_contagem.log`

- **Eventos (critério estrutural, sem classificar título):** anúncio do catálogo 48 (desde 2017) que cita "(TKR)" cujo spot começa a negociar na Binance (1º candle de 1h, qualquer cotação) até 7 dias depois. São 465 eventos em 427 anúncios.
- **Operável:** perpétuo USDT-M negociando no horário de entrada. **62 trades em 53 anúncios**, quase todos de 2025–2026. Em 113 eventos o perpétuo só foi lançado depois da entrada; em 263 não havia perpétuo.
- **Regra:** compra na abertura da 2ª hora cheia após o anúncio; vende na abertura do spot (duração mediana de 4h). Sem stop.
- **Critério:** igual ao do 28 (`abs` e `excesso` com IC95 > 0, bootstrap por anúncio).

| Comprado no perpétuo | n | Média | IC95 |
|---|---|---|---|
| **Absoluto (decide)** | 62 | **−0.43%** | [−4.24, +3.27] |
| **Excesso sobre majors (decide)** | 62 | **−1.21%** | [−5.15, +2.60] |
| Reação perdida (anúncio → entrada) | 62 | +21.9% | [+12.7, +31.7] |
| Depois: abertura do spot → +24h | 62 | −9.9% | [−15.4, −3.9] |
| Depois: abertura do spot → +7d | 62 | **−20.6%** | [−28.1, −12.8] |

**Veredito: NÃO PASSA.**
- **O efeito do anúncio acontece em menos de 2 horas:** +21.9% entre o anúncio e a entrada, e daí até a abertura do spot sobra zero (mediana +0.5%, 33 de 62 positivos). Confirma a literatura: o prêmio está no anúncio, e uma latência horária já chega tarde.
- **Descritivo pré-registrado que chama atenção:** depois da abertura do spot, o perpétuo **devolve −9.9% em 24h e −20.6% em 7 dias**, com IC inteiro abaixo de zero. Bate com a literatura ("reverte em ~2 semanas"). **Não é resultado de decisão:** foi visto nesta amostra, sem excesso calculado e sem custo de vendido (funding, squeeze). Vira hipótese nova, a testar em amostra que ainda não foi vista (ver abaixo).
- **2026 é o pior ano** (abs −2.35%, excesso −4.50%), na direção da compressão relatada.

**Amostra limpa para a hipótese "vender o perpétuo na abertura do spot":** os 113 eventos em que o perpétuo foi lançado depois da entrada, mas pode existir na abertura do spot. Eles ficaram fora deste estudo, então seu pós-listagem não foi medido. Além deles, os 27 em que o spot abriu antes da entrada e as listagens futuras (papel).

## 30. Vender o perpétuo na abertura do spot de uma listagem nova — 04/10/2026

Script: `monitor/replay_pos_listagem.py` · log: `claude/pos_listagem.log`

- **Origem:** descritivo pré-registrado do estudo 29. Nos 62 eventos de lá, o perpétuo devolvia −20.6% em 7 dias após a abertura do spot.
- **Amostra limpa:** os eventos do 29 que **não** foram trade lá (403). Destes, **56 têm perpétuo negociando na abertura do spot, em 56 anúncios** (41 de 2025). É o mesmo período e o mesmo mercado dos 62: são eventos diferentes, mas não uma amostra independente no tempo.
- **Regra:** vende na abertura da hora em que o spot começa e recompra 7 dias depois, sem stop.
- **Critério:** `abs` (custo de 0.18% + funding real) **e** `excesso` sobre vender os 20 majors, com IC95 > 0 e bootstrap por anúncio.

| Vendido no perpétuo, amostra limpa | n | Média | IC95 |
|---|---|---|---|
| Bruto | 56 | +13.1% | [+0.9, +24.6] |
| Funding recebido | 56 | **−4.3%** | [−5.9, −2.9] |
| **Absoluto, H=7d (decide)** | 56 | **+8.6%** | **[−4.0, +20.5]** |
| **Excesso, H=7d (decide)** | 56 | **+13.0%** | [+0.6, +24.5] |
| Absoluto, H=24h (descritivo) | 56 | −0.8% | [−14.0, +10.5] |
| Absoluto, H=14d (descritivo) | 56 | +17.4% | [+6.3, +27.7] |
| Referência: os 62 do estudo 29, H=7d (já vistos) | 62 | +17.7% | [+9.5, +25.6] |

**Veredito: NÃO PASSA** — o excesso passa, o absoluto não.
- **O preço replica:** em eventos que o estudo 29 não mediu, o perpétuo cai em relação ao mercado depois da abertura do spot (excesso +13.0%, IC > 0; mediana do `abs` +23.9%, com 38 de 56 positivos).
- **O que derruba é o custo de ficar vendido:** −4.3% de funding em 7 dias (o vendido fica lotado) e uma cauda de squeeze (piores trades −121%, −93%, −92%, −92%, −78%). É o mesmo padrão do estudo 28 em escala menor.
- **H=14d dá IC > 0 no absoluto, mas é descritivo:** trocar o horizonte depois de ver o resultado seria garimpo. A amostra limpa agora está gasta.
- **2026 vai contra** (n=8: abs −15.6%, IC [−34.9, +4.4]), na direção da compressão relatada pela literatura. É pouco para ler, mas é o ano mais recente.

**Se for adiante, só no papel:** regra congelada com anúncios futuros, H=7d (o pré-registrado) e H=14d registrados lado a lado, dizendo explicitamente que o 14d foi escolhido depois de ver os dados. Ritmo de eventos operáveis (perpétuo na abertura do spot, somando as amostras dos estudos 29 e 30): 82 em 2025, mas só 22 de janeiro a setembro de 2026 (~30/ano). Nesse ritmo, ~50 trades levam cerca de um ano e meio a dois anos.

**Decisão (04/10/2026): não vai para o papel.** O Gabriel decidiu não testar adiante. O resultado é inconclusivo (absoluto positivo, mas com IC cruzando zero), e o custo de um teste de 1,5–2 anos não se justifica diante do funding contra o vendido, da cauda de squeeze e de 2026 negativo. Encerrado.

## 31. Capitulação (queda forte + open interest despencando) — 04/10/2026

Script: `monitor/replay_capitulacao.py` · logs: `claude/capitulacao.log`, `claude/capitulacao_contagem.log`

- **Dados novos:** open interest histórico da Binance (`data.binance.vision`, `futures/um/daily/metrics`, a cada 5 min, desde 09/2020), campo de **quantidade** de contratos. Vem em um arquivo por par por dia, então foram baixados só os dias candidatos (8.624 no DE). Cache em `monitor/cache_vision/oi/`.
- **Regra:**
  - **Sinal:** queda no dia ≥ 2 desvios-padrão dos 60 dias anteriores **e** open interest do mesmo dia (23:55 vs. 00:00) caindo ≥ 10%.
  - **Execução:** compra na abertura seguinte e vende 3 dias depois, sem stop.
- **Critério:** igual ao do estudo 27 (A descritivo; DE decide com `abs` e `excesso` transversal, IC95 > 0, bootstrap por semana).
- **Contraste pré-registrado:** a mesma queda com open interest **subindo** ≥ 10%.

| | A: absoluto | A: excesso | **DE: absoluto** | **DE: excesso** |
|---|---|---|---|---|
| **Capitulação, H=3 (decide)** | +3.89% [+1.21, +6.69] | +1.37% [+0.20, +2.81] | **+3.38%** [−0.08, +7.10] | **+0.34%** [−0.51, +1.66] |
| Capitulação, H=1 / H=7 | −0.16% / +0.55% | −0.26% / +0.18% | −0.51% / +0.29% | −0.20% / −0.45% |
| Contraste (OI subindo), H=3 | +1.63% | −1.09% | +1.76% | +0.27% |
| Queda sem filtro de OI, H=3 | +0.75% | −0.15% | +1.33% | +0.08% |

**Veredito: NÃO PASSA.** O DE tem 1.634 trades em 175 semanas.
- **O repique existe, mas é do mercado inteiro.** Depois de dia de crash o absoluto fica positivo (+3.4% no DE, IC tocando zero), só que o excesso sobre outros pares nas mesmas datas é **+0.34%**, indistinguível de zero. Comprar o par que capitulou rende o mesmo que comprar qualquer outro par no dia seguinte ao crash. O open interest não seleciona nada.
- **O open interest não separa capitulação de não capitulação:** o contraste (OI subindo) tem excesso parecido (+0.27%).
- **H=3 fica isolado:** H=1 e H=7 dão zero, e um efeito real não deveria aparecer só num horizonte.
- **Mesmo padrão de sempre em A:** nos 20 majors, o excesso de +1.37% tinha IC > 0. Em 368 pares, sumiu.

## 32. Drift pré-FOMC — 04/10/2026

Script: `monitor/replay_pre_fomc.py` · log: `claude/pre_fomc.log` · fonte: Lucca & Moench (2015), *The Pre-FOMC Announcement Drift*

- **Hipótese:** é a única de calendário macro com direção esperada documentada. Em ações, o preço sobe nas 24h antes do comunicado do Fed. CPI e vencimento de opções ficaram de fora por não terem direção esperada.
- **Eventos:** as 53 reuniões regulares de 2020 a 09/2026 (datas do federalreserve.gov), sem as de emergência de março/2020. Comunicado às 14:00 de Nova York (18:00 ou 19:00 UTC).
- **Regra:** comprado no perpétuo BTCUSDT da Binance de T−24h até T, sem stop.
- **Critério:** `abs` (custo + funding) **e** `excesso` sobre o retorno de 24h típico (mesma hora, nos 365 dias anteriores; só passado) com IC95 > 0, bootstrap por evento.
- **Poder declarado antes de rodar:** só um drift acima de ~1% por evento seria detectável.

| | n | Média | IC95 |
|---|---|---|---|
| **BTC absoluto (decide)** | 53 | **+0.64%** | [−0.21, +1.52] |
| **BTC excesso (decide)** | 50 | **+0.39%** | [−0.37, +1.15] |
| ETH, T−24h → T | 53 | +0.80% | [−0.15, +1.76] |
| Cesta dos 20 majors | 53 | +0.58% | [−0.21, +1.38] |
| BTC depois do comunicado (T → T+24h) | 53 | +0.03% | [−1.02, +1.21] |
| BTC absoluto 2020–2022 | 23 | +1.66% | [−0.05, +3.34] |
| BTC absoluto 2023–2026 | 30 | **−0.14%** | [−0.84, +0.55] |

**Veredito: NÃO PASSA.**
- **Centro positivo em tudo, sem poder para separar de zero:** BTC, ETH e cesta ficam todos entre +0.6% e +0.8%, com 33–34 de 53 eventos positivos. É o tamanho de efeito que o teste, com 53 eventos, não consegue distinguir de zero, como previsto no pré-registro.
- **O efeito, se existiu, ficou em 2020–2022.** Em 2023–2026 é −0.14%. Bate com a literatura de ações, onde o drift pré-FOMC enfraqueceu depois de publicado. Não há como operar algo que, no período recente, é zero.
- **Excesso menor que o absoluto:** parte do +0.64% é só a deriva de alta do BTC no período.

## 33 e 34. Lead-lag BTC → alts e Turtle canônico — 04/10/2026

Família de 2 hipóteses no DE → IC de **97.5%** (Bonferroni, K=2), fixado antes de rodar as duas. Eram as "menos promissoras" da lista de ideias; a compressão de volatilidade (NR7/squeeze) foi descartada sem teste: é rompimento com um filtro a mais, com parâmetros em aberto que exigiriam grade.

### 33. Lead-lag BTC → altcoins em 1h

Script: `monitor/replay_lead_lag.py` · log: `claude/lead_lag.log`

- **Regra:** hora com |retorno do BTC| ≥ 2σ das 720h anteriores (3.242 sinais) → entra em cada alt na mesma direção na abertura da hora seguinte e sai 1h depois. A execução é **otimista**: entra no instante em que o sinal fecha.
- **Decide:** `abs` e excesso **sobre o próprio BTC** na mesma hora. O excesso separa atraso das alts de momentum do BTC.
- **Portão pré-registrado (etapa 1, universo A):** se o bruto médio não cobrir o custo de 0.18%, o estudo para e o DE não é usado.

| Universo A (19 alts) | n | Média | IC95 |
|---|---|---|---|
| Bruto | 51.077 | **−0.029%** | [−0.070, +0.012] |
| Excesso sobre o BTC | 51.077 | −0.015% | [−0.040, +0.010] |
| 2ª hora / 4 horas (bruto) | 51.077 | −0.029% / −0.080% | — |
| O próprio BTC na hora seguinte | 3.242 | −0.019% | [−0.055, +0.016] |

**Veredito: NÃO PASSA (por custo, na etapa 1).** O DE não foi usado. Em resolução de 1h não há atraso mensurável: as alts ajustam ao BTC dentro da mesma hora, e o próprio BTC não continua na hora seguinte. Com 3σ também dá zero. Se existir atraso, ele é de minutos e só um robô com dados em tempo real conseguiria explorar, o que está fora do escopo do projeto.

### 34. Turtle canônico (Donchian)

Script: `monitor/replay_turtle.py` · log: `claude/turtle.log`

- **Regra (Sistema 2, parâmetros originais, diário):**
  - **Entrada:** fechamento rompe a máxima (mínima) de 55 dias → entra na abertura seguinte.
  - **Stop:** 2N (ATR 20).
  - **Saída:** rompimento contrário de 20 dias.
  - Sem piramidação; os dois lados.
- **Critério:** motor do acervo FMZ; DE decide com `abs` e `excesso` transversal (IC97.5).

| | A: absoluto | A: excesso | **DE: absoluto** | **DE: excesso** |
|---|---|---|---|---|
| **Sistema 2, 55/20 (decide)** | +16.4% | −1.1% | **+0.34%** [−2.8, +4.0] | **−1.25%** [−2.48, −0.02] |
| Sistema 1, 20/10 | +5.9% | +1.8% | +0.07% | −0.53% |

**Veredito: NÃO PASSA.** O excesso no DE fica até negativo com confiança.
- **Os +16% por trade nos 20 majors são beta.** Vêm todos das compras num universo que subiu (+29%), e o excesso transversal é −1.1%. Nos 368 pares o absoluto cai para +0.3%.
- **A família tendência fecha aqui:** foram quatro formas independentes (setup com stop/alvo, transversal, EWMAC do Carver e Donchian/Turtle), todas com zero em cripto.

## 35. "O gap da CME sempre fecha" (BTC) — 04/10/2026

Script: `monitor/replay_gap_cme.py` · log: `claude/gap_cme.log`

- **Horários:** a CME fecha na sexta às 16:00 de Chicago e reabre no domingo às 17:00, o que dá 21:00/22:00 UTC no horário de verão americano e 22:00/23:00 UTC fora dele. Preço do perpétuo BTCUSDT da Binance, 1h, de 09/2019 a 09/2026 (368 fins de semana).
- **Regra:** com |gap| ≥ 1%, entra na reabertura na direção do fechamento do gap. O alvo é o fechamento de sexta (ordem limitada); se não for tocado, sai por tempo no fechamento da CME da sexta seguinte. Sem stop.
- **Critério:** `abs` e excesso sobre a deriva passada do BTC, IC95 > 0, bootstrap por evento.
- **Placebo:** o mesmo procedimento com um "gap" falso de terça para quinta, com a mesma distância em horas.

| | Eventos | Gap fechou | Absoluto | Excesso |
|---|---|---|---|---|
| **CME, gap ≥ 1% (decide)** | 179 | **69%** | **−0.65%** [−1.67, +0.28] | −0.36% [−1.36, +0.59] |
| CME, gap ≥ 2% | 97 | 59% | −1.14% | −0.80% |
| Placebo terça → quinta, ≥ 1% | 265 | 47% | −0.92% | −0.70% |

**Veredito: NÃO PASSA.** A alegação é meio verdadeira:
- **O gap fecha mais que o acaso:** 69% contra 47% no placebo de meio de semana. O movimento de fim de semana, com pouca liquidez, tem mais tendência a voltar.
- **Mesmo assim, operar perde:** o ganho, quando fecha, é só o tamanho do gap (~1–2%), e a perda, quando não fecha, é o movimento da semana inteira. É acerto alto com expectância negativa, como o IFR do estudo 5. Um stop não resolveria sem virar outra hipótese, escolhida depois de ver os dados.

## 36. Prêmio extremo do perpétuo sobre o índice (horário) — 04/10/2026

Script: `monitor/replay_premio.py` · logs: `claude/premio.log`, `claude/premio_contagem.log`

- **Dados novos:** histórico do prêmio horário (perpétuo − índice)/índice, de `data.binance.vision` (`premiumIndexKlines`, desde 2020). Cache em `monitor/cache_vision/premio/`.
- **Sobreposição assumida com o estudo 27:** o prêmio é o que gera o funding. A diferença testada aqui é a escala: sinal horário e saída em horas.
- **Regra:**
  - **Venda:** prêmio da hora ≥ p99 das 720h anteriores **e** ≥ +0.3%.
  - **Compra:** prêmio ≤ p1 **e** ≤ −0.3%.
  - **Execução:** entra na abertura seguinte e sai 8h depois (um período de funding).
- **Critério:** DE decide com `abs` e excesso sobre o BTC nas mesmas horas, IC95 > 0, bootstrap por semana.

| | A: absoluto | A: excesso | **DE: absoluto** | **DE: excesso** |
|---|---|---|---|---|
| **Primária, 8h (decide)** | +0.32% | +0.05% | **+0.07%** [−0.07, +0.23] | **−0.01%** [−0.15, +0.15] |
| Saída em 1h | +0.27% | +0.26% | −0.03% (bruto +0.11%) | +0.08% |
| Saída em 24h | −0.38% | −0.98% | +0.24% | +0.00% |
| Sem piso absoluto, 8h | −0.06% | +0.06% | −0.12% | +0.05% |

**Veredito: NÃO PASSA.** Foram 27.223 trades no DE, e o resultado é zero.
- **O mesmo filme dos outros estudos:** nos 20 majors, as compras com prêmio muito negativo pareciam fortes (+2.3% de absoluto, excesso de +1.5% com IC > 0). Nos 364 pares, isso cai para +0.25% e +0.06%.
- **Há um sinal minúsculo de reversão na hora seguinte** (bruto de +0.11% em 1h, excesso de +0.08% com IC > 0 no DE). Ele fica abaixo do custo de 0.18% por giro, como os setups intraday dos estudos 3, 7 e 11.
- **Confirma o estudo 27:** prêmio e funding extremos não preveem a direção do perpétuo em nenhuma escala testada (horas ou dias).

## 37. Vender o perpétuo depois da Monitoring Tag da Binance — 05/10/2026

Script: `monitor/replay_monitoring_tag.py` · logs: `claude/monitoring_tag.log`, `claude/monitoring_tag_passeio.log`, `claude/monitoring_tag_passeio_sementes.log`

- **Mecanismo:** a Binance marca o token como de alto risco e candidato a deslistagem. A hipótese era de venda lenta (dias) por quem não quer carregar o risco. A diferença para o estudo 28 é que o spot continua listado, então o squeeze no perpétuo deveria ser menor.
- **Dados novos, nunca usados:** 25 anúncios de 10/2023 a 09/2026 (feed da Binance, catálogos 49 e 161), 137 tokens, **85 trades com perpétuo em 23 anúncios**.
- **Regra:**
  - **Direção:** vendido, fixada *a priori*. Sem parâmetro a escolher, então a amostra inteira decide.
  - **Execução:** entra na 2ª hora cheia após o anúncio e sai em +7 e +14 dias.
- **Linha de base nova:** 30 perpétuos sorteados entre **todos** os que existiam na data, inclusive os deslistados depois (lista do S3 do `data.binance.vision`), para não ter viés de sobrevivência.
- **Critério:** absoluto (custo 0.18% + funding) e excesso com IC 97.5% > 0 (Bonferroni para 2 janelas), bootstrap por anúncio.
- **Validação em 20 sementes de passeio aleatório:** sem viés (médias perto de zero), mas o IC é otimista com caudas tão pesadas e só 23 grupos. A decisão deu PASSA falso em 1 de 20 sementes. Isso foi registrado antes de rodar com preços reais.

| Janela | Absoluto (decide) | **Excesso (decide)** | Placebo −30d: excesso | Funding pago pelo vendido |
|---|---|---|---|---|
| +7 dias | +1.1% [−9.7, +11.1] | **+1.9%** [−8.0, +10.8] | +1.5% [−1.6, +4.7] | 0.8% |
| +14 dias | +1.5% [−6.2, +9.6] | **+2.7%** [−6.5, +11.3] | +2.5% [−1.2, +6.4] | 1.4% |

**Veredito: NÃO PASSA.** É o mesmo padrão dos estudos 26 e 28.
- **O trade típico ganha:** mediana de +10% de excesso em 14 dias, com o vendido à frente em 58 de 85 trades.
- **A cauda destrói:** DEGO −233% e HIGH −165% em 7 dias, EPIC −170% em 14 dias. O spot listado não protegeu o perpétuo de alts pequenas contra squeeze.
- **O efeito do anúncio é imediato:** o preço cai **−9.2% entre o anúncio e a entrada** (IC [−12.6, −6.4]; caiu em 80 de 85). É o "efeito rápido demais para latência horária" do estudo 29.
- **O que sobra depois da entrada é "token morrendo", não o anúncio:** o placebo (mesma janela, 30 dias antes) dá praticamente o mesmo excesso (+1.5% e +2.5% contra +1.9% e +2.7%).
- **No spot (descritivo, 133 tokens, inclusive sem perpétuo):** −5.3% em 7 dias e −6.9% em 14 dias (IC95 [−12.5, −1.2]). O mecanismo existe onde não dá para vender.
- **Não testar "com stop" sobre estes dados:** a mediana de +10% convida a isso, mas um stop escolhido depois de ver a cauda é garimpo. Se quiser, só como teste de papel adiante, como no estudo 26. O placebo indica que esse papel estaria testando "vender token morrendo" (o mesmo do 26), não o anúncio.

## 38. Latência: quanto do efeito dos anúncios sobra para quem chega em minutos — 05/10/2026 (descritivo)

Script: `monitor/replay_latencia.py` · logs: `claude/latencia.log`, `claude/latencia_beta.log`

- **Por quê:** os estudos 29 e 37 acharam efeito real perdido só pela latência horária. Antes de pensar em infraestrutura de execução rápida, a pergunta era quanto sobra entrando 1, 2, 5, 15, 30 e 60 minutos depois do anúncio.
- **Natureza:** **descritivo, sem poder de aprovar.** Os eventos são os mesmos dos estudos 28, 29 e 37. O que ele decide é só se vale montar um **teste de papel adiante**.
- **Regra de decisão, fixada antes de rodar:** vale o papel se, em alguma família, a entrada com **2 min** de latência e **custo de 0.5%** tiver IC95 > 0 em algum horizonte (60 min, 4h, 24h). Foram 9 olhares, então um acerto isolado é fraco.
- **Dados:** candles de 1 minuto do perpétuo (`data.binance.vision`). p0 = abertura do minuto do anúncio.

| Família | Total (p0 → saída) | Entra +1 min | **Entra +2 min** | Entra +60 min |
|---|---|---|---|---|
| Listagem, comprado, saída 4h | +21.3% | +5.6% [+0.4, +10.9] | +2.4% [−1.3, +6.5], mediana +0.8% | +0.1% |
| Deslistagem, vendido, saída 4h | +14.9% | +4.7% [−1.5, +9.2] | +5.1% [−0.5, +9.4] | **+4.1% [+1.1, +6.9]** |
| **Monitoring Tag, vendido, saída 24h** | +10.6% | +5.5% [+2.1, +8.6] | **+5.2% [+2.1, +8.1]**, mediana +5.3% | **+3.4% [+1.8, +5.2]** |

(custo de 0.5% descontado das colunas de entrada; IC95 por anúncio)

**Leitura:**
- **Listagem:** é corrida de robô. Dos +21%, sobra ~2% (mediana perto de zero) já com 2 minutos de atraso. A linha morre aqui.
- **Monitoring Tag:** **cumpre a regra.** O vendido segura até 24h depois do anúncio e ganha +5.2% entrando com 2 min de atraso. O que não se esperava: com **60 min** ainda sobra +3.4%, ou seja, **não precisa de execução rápida**. O workflow horário alcança. A mediana acompanha a média (não depende de outlier). Não é beta: o BTC dá +0.3% nas mesmas janelas e o excesso fica em +4.9% e +3.1% (`--beta`).
- **Como conciliar com o estudo 37:** o efeito existe nas primeiras 24h. O 37 segurava 7–14 dias, e aí a deriva some no ruído e os squeezes destroem a média.
- **Deslistagem, 4h:** a célula da regra (+2 min) cruza zero, mas de +5 a +60 min o IC fica > 0 (+4 a +5%, sem beta). Fica **fora da regra pré-registrada** e conta só como exploratório.
- **Ressalvas:**
  - As 24h foram escolhidas entre 3 horizontes e olhadas depois do 37 nos mesmos eventos.
  - São 24 anúncios, e o passeio do 37 mostrou que o IC bootstrap é otimista nesse tamanho.
  - O custo de 0.5% pode ser pouco para perpétuos ilíquidos logo após a notícia.
  - **Nada disso é prova.** Por isso o próximo passo é papel adiante, não operar.

**Teste de papel desde 05/10/2026:** `monitor/monitoring_paper.py` · registro: `claude/monitoring-paper.md` · workflow horário, com `continue-on-error`.
- **Regra congelada no docstring:**
  - **Entrada:** venda no minuto em que o anúncio é detectado (5–65 min no workflow horário). Anúncio detectado com mais de 90 min de atraso é descartado.
  - **Saída:** recompra 24h após o anúncio.
  - **Filtro:** perpétuo cripto listado há ≥ 30 dias.
  - **Medidas:** custo de 0.5%, funding real e excesso sobre o BTC.
- **Braço exploratório:** deslistagem com saída em 4h. Não decide.
- **Leitura:** só com **24 anúncios** fechados (~2 anos).
- **Leitura antecipada (acrescentada em 28/12/2026, depois de ver os 3 primeiros anúncios; a regra do trade não mudou):** uma única vez, com os 12 primeiros anúncios fechados, bootstrap por anúncio. O script calcula sozinho.
  - Líquido e excesso com IC de 99.5% inteiro acima de zero: aprova antes.
  - Líquido médio ≤ 0: encerra.
  - Fora disso, segue até os 24 com o critério original. Com 12 grupos o IC bootstrap é otimista, por isso a barra mais alta.
- **Réplica na KuCoin (viabilidade, 28/12/2026): SEM AMOSTRA.** Nenhum retorno foi olhado. O "ST" dos títulos da KuCoin é aviso de **retirada**, não um selo de alerta separado.
  - Dos 13.274 avisos desde 2021, 133 são de retirada (2 sem token lido). Depois de tirar pares removidos sem retirada do token e homônimos, sobram 64 tokens com nome de perpétuo da Binance.
  - Em 45 deles o perpétuo já estava sem negócios na data. Restam **19 trades em 11 avisos**, 7 com volume abaixo de US$ 1 milhão no dia, e o KDA veio 6 dias depois do aviso da própria Binance.
- **Validação:** a simulação do anúncio de 04/09/2026 reproduziu ao centésimo o cálculo do estudo 38.

## 39. Réplica na Upbit: venda nas 24h após a designação de "token de alerta" — 05/10/2026

Script: `monitor/replay_upbit_alerta.py` · log: `claude/upbit_alerta.log`

- **Objetivo:** confirmar o achado do estudo 38 em eventos **independentes**. A Upbit tem o equivalente da Monitoring Tag (유의 종목 지정, designação de token de alerta). O "유의 촉구 안내" (apelo à cautela, mais brando) ficou de fora.
- **Regra:** a do teste de papel, sem nada a ajustar.
  - **Execução:** vendido no perpétuo da Binance, entrada 60 min depois do anúncio (pior caso do workflow), saída 24h depois do anúncio.
  - **Medidas:** custo de 0.5% e funding real.
  - **Exclusão:** token com anúncio da Binance colado (nenhum caso).
- **Critério:** líquido e excesso sobre o BTC com IC95 > 0, bootstrap por anúncio.
- **Leitura fixada antes:**
  - **Passa:** confirmação independente.
  - **Não passa:** sinal de que o 38 foi sorte, mas sem matá-lo sozinho, porque o público e as regras da Upbit diferem.
- **Eventos:** 93 tokens em 76 designações (2019–2026), **31 trades com perpétuo em 31 anúncios** (25 em 2025–26).

| | Média | IC95 | Mediana |
|---|---|---|---|
| **Líquido (decide)** | **+0.55%** | [−1.6, +2.8] | +0.25% |
| **Excesso sobre o BTC (decide)** | **+2.0%** | [−0.1, +4.3] | +1.4% |
| Excesso, entrada com 2 min | +4.1% | [+0.6, +7.4] | +3.6% |
| Placebo −30d: excesso | +0.5% | [−0.4, +1.5] | |
| Referência, estudo 38 (Binance, 60 min) | +3.4% líquido / +3.1% excesso | | |

**Veredito: NÃO PASSA.** O resultado não confirma nem desmente o estudo 38.
- **A favor do 38:** a direção é a mesma. O excesso fica em +2.0% com o IC encostando no zero, e o placebo fica em zero (+0.5%), então o que aparece é efeito do anúncio, não "token morrendo".
- **Contra o 38:** o tamanho é menor. Depois do custo e de o mercado ter subido nessas janelas, o líquido fica em +0.5%, próximo de zero. É compatível com o efeito real ser menor do que os +3.4% da Binance (a estimativa do 38 tende a vir inflada) ou com ruído.
- **O que não fazer:** juntar as duas amostras depois de ver os resultados para "passar" seria garimpo.
- **Consequência prática:** nada muda. O papel da Binance segue como o teste que decide, e é razoável esperar ali um resultado abaixo dos +3.4%.

## 40. Réplica na Upbit: venda nas 4h após o fim de suporte (deslistagem) — 05/10/2026

Script: `monitor/replay_upbit_deslistagem.py` (reaproveita o 39) · log: `claude/upbit_deslistagem.log`

- **Objetivo:** testar em eventos independentes o braço exploratório de deslistagem do estudo 38 (vendido de +60 min até 4h após o anúncio). Na Binance esse braço deu +4.1% [+1.1, +6.9], mas fora da regra pré-registrada.
- **Eventos:** "거래지원 종료" (fim de suporte) da Upbit, só o 1º anúncio de cada token.
  - **Fora:** remoção de um único mercado, pares específicos, correções e mudanças de data, e anúncio da Binance colado (nenhum caso).
  - **Amostra:** 53 tokens em 49 anúncios, **15 trades com perpétuo em 15 anúncios**, exatamente o mínimo.
- **Regra e critério:** os do estudo 39, com saída em 4h.

| | Média | IC95 | Mediana |
|---|---|---|---|
| **Líquido (decide)** | **−1.8%** | [−6.3, +1.0] | +0.25% |
| **Excesso sobre o BTC (decide)** | **−1.0%** | [−5.4, +1.7] | +0.4% |
| Perdido (anúncio → entrada com 60 min) | +7.1% | [+3.9, +10.8] | +3.8% |
| Placebo −30d: excesso | −0.7% | [−2.3, +0.4] | |

**Veredito: NÃO PASSA.**
- **O efeito acontece na primeira hora:** a queda média é de 7%, antes da entrada horária.
- **Depois disso não sobra nada:** a mediana fica perto de zero, e a média negativa vem de um squeeze (DENT −30%).
- **Não sustenta o braço de deslistagem do papel.** Ele segue registrando como exploratório, sem expectativa.
- **Ressalva:** são só 15 eventos, e um anúncio da Upbit mexe menos no perpétuo da Binance que um da própria Binance.

## 41. "Efeito Upbit": comprar o perpétuo logo após a Upbit anunciar uma listagem — 05/10/2026

Script: `monitor/replay_upbit_listagem.py` · log: `claude/upbit_listagem.log`

- **Por quê:** o estudo 38 mostrou que o dinheiro dos anúncios está nos primeiros minutos. Antes de montar um servidor de execução rápida, a pergunta era se sobra algo com **1 minuto** de latência num evento nunca usado aqui.
- **Eventos:** "신규 거래지원" (listagem nova) na Upbit. O braço que decide são as listagens **com mercado KRW**.
  - **Filtro:** só tokens que já negociavam havia ≥ 30 dias no perpétuo da Binance, sem listagem da Binance colada (35 excluídos).
  - **Amostra:** **44 trades em 43 anúncios** (2024–2026), mais 27 listagens só em BTC/USDT, como descritivo.
- **Regra:** comprado, entrada na abertura do minuto seguinte ao anúncio (0–60 s depois), saída em 15, 60 ou 240 min, custo de 0.5% (slippage de notícia).
- **Critério:**
  - Líquido e excesso sobre o BTC com IC 98.33% > 0 (Bonferroni, 3 horizontes).
  - **E** a média sem os 3 maiores trades > 0, contra a média puxada por poucos trades, a fragilidade vista no estudo 38.
- **Checagem do horário:** o pré-movimento (−15 min → anúncio) dá +0.4%, mediana 0, então o `listed_at` da Upbit é confiável.

| Saída | Total (anúncio → saída) | **+1 min: líquido (decide)** | +1 min: sem os 3 maiores | +2 min: líquido |
|---|---|---|---|---|
| 15 min | **+16.0%** (mediana +9.4%) | +0.3% [−1.4, +2.2] | −0.7% | −0.2% |
| 60 min | +15.8% | +0.3% [−2.1, +2.7] | −0.7% | −0.2% |
| 240 min | +15.0% | +0.6% [−4.3, +5.6] | −1.7% | 0.0% |

**Veredito: NÃO PASSA.** É o resultado mais nítido da série.
- **O efeito é enorme e real:** +16% em média, mediana de +9% a +12%.
- **Mas acontece inteiro dentro do primeiro minuto:** quem chega com 1 minuto de atraso pega zero. Com custo de 1%, fica negativo.
- **Nas listagens só em BTC/USDT** o atrasado perde (−2.8%).
- **Consequência:** **encerra a ideia de um servidor de execução rápida** para anúncios. Disputar esse efeito exige reação em segundos ou milissegundos, terreno de robôs profissionais com acesso privilegiado ao anúncio.
- **Leitura combinada com o 38:** nos anúncios, o único efeito que dura além do primeiro minuto é a Monitoring Tag (24h), que já está no papel.

## 42. Vender volatilidade em BTC e ETH (prêmio de variância) — 05/10/2026

Script: `monitor/replay_venda_vol.py` · log: `claude/venda_vol.log`

- **Por quê:** é a primeira fonte de retorno testada que não depende de prever direção. Atende ao perfil definido com o Gabriel em 05/10/2026: meta de 20–50% ao ano, aceitando quedas de 50% ou mais.
- **Dados:**
  - **Volatilidade implícita:** DVOL da Deribit (30 dias, no dinheiro), 03/2021 a 10/2026.
  - **Preço:** perpétuo da Binance.
  - **Limite:** sem a superfície completa, então só opções no dinheiro.
- **Fase A (o prêmio existe?):** DVOL² − variância realizada nos 30 dias seguintes, em variância para evitar o viés de Jensen visto no teste sintético.
- **Fase B (a estratégia rende?):**
  - **Execução:** todo dia vende 1 put no dinheiro de 30 dias com garantia em caixa, em escada de 30 fatias marcadas a mercado diariamente.
  - **Preço e custo:** Black-Scholes com DVOL − 2 pontos (spread) mais as taxas da Deribit.
  - **Juro da garantia:** não incluído.
- **Critério:** PASSA com retorno por fatia de IC 97.5% > 0 (2 moedas). Atende a meta com ≥ 20%/ano e queda ≤ 50%.
- **Validação:** em preço sintético sem prêmio (30 sementes), deu −0.07% por fatia (esperado −0.04%) e nenhum PASSA falso. A contabilidade da escada foi corrigida antes de rodar.

| | BTC | ETH |
|---|---|---|
| Prêmio (implícita − realizada) | **+7.9 pts de vol**, IC > 0; implícita maior em 71% dos dias | +2.7 pts, IC cruza zero |
| Prêmio por ano | 2021 +16 · 2022 +10 · 2023–25 +6 · **2026 −3** | 2021–23 +6 · 2024 +2 · **2025–26 −4/−3** |
| **Put vendida: por fatia (decide)** | **+1.3%** [−0.6, +2.9] | +1.0% [−1.5, +3.1] |
| Carteira | **+11.9%/ano**, queda máxima −43.5% | +3.9%/ano, queda −54.8% |
| Comprar e segurar no mesmo período | +9.5%/ano, queda −76.7% | +10.3%/ano, queda −79.4% |
| Custo de 4 pts de vol | +8.8%/ano | +1.1%/ano |
| Straddle vendido (descritivo) | +3.8%/ano, queda −50.5% | −15.8%/ano |

**Veredito: NÃO PASSA e não atende a meta**, nas duas moedas.
- **O prêmio existe no BTC** (fase A), mas está **encolhendo** (de +16 pts em 2021 para −3 em 2026). É o mesmo padrão do cash-and-carry (estudo 20): o prêmio foi competido.
- **A put vendida no BTC** rendeu +11.9%/ano com queda de −43%. Na mesma janela, comprar e segurar deu +9.5%/ano com queda de −77%. O IC por fatia, porém, cruza zero.
- **Parte do retorno é beta:** a put vendida é meio comprada.
- **Mesmo somando ~4%/ano de juro sobre a garantia**, ficaria em ~16%, abaixo da meta.
- **ETH:** o prêmio sumiu desde 2024.
- **O straddle** (vender também a call) piora tudo.
- **Contexto importante para a meta:** de 03/2021 a 10/2026, **nem comprar e segurar BTC ou ETH chegou a 20%/ano** (+9.5% e +10.3%, com quedas de quase 80%). A meta de 20–50% ficou acima do que o próprio mercado entregou na janela com dados.

## 43. Comprado com freio: filtro de tendência + alvo de volatilidade — 05/10/2026

Script: `monitor/replay_tendencia_vol.py` (`--robustez`, `--cesta`) · logs: `claude/tendencia_vol.log`, `claude/tendencia_vol_robustez.log`

- **O que é:** não procura vantagem sobre o mercado (os estudos 22 e 34 já mostraram que tendência não tem excesso). Pergunta se dá para ficar com boa parte do retorno do mercado **com bem menos queda**. É aposta no mercado com freio.
- **Variantes canônicas, sem otimizar:**
  - **T:** comprado se o preço estiver acima da média de 200 dias; caixa se não.
  - **V:** posição = min(1, 40% ÷ vol de 30 dias).
  - **TV:** as duas regras juntas.
- **Execução:** 1 dia de atraso, custo de 0.1% sobre o valor negociado, caixa rende zero. Spot da Binance desde 2017.
- **Critério (perfil de risco, sem teste de significância; um caminho histórico só):**
  - **"Serve":** queda ≤ 50% e retorno ≥ 70% do de comprar e segurar, na janela 2021–26 e no histórico inteiro.
  - **"Atende a meta":** além disso, ≥ 20%/ano em 2021–26.

| 2021–26 (decide) | Comprar e segurar | T | V | **TV** |
|---|---|---|---|---|
| BTC | +9.5%/ano, queda −77% | +8.3%, −55% | +12.8%, −65% | **+9.7%, −37% (serve)** |
| ETH | +10.3%, −79% | +23.6%, −59% | +17.2%, −56% | **+21.4%, −33% (atende a meta)** |

**Robustez (definida depois de ver o resultado, sem poder de decisão):** a mesma regra TV, sem mudar nada, em 14 outras moedas grandes.
- **Queda máxima menor em 14 de 14.** Comprar e segurar caiu de −70% a −99%; TV caiu de −26% a −57%.
- **Rendeu mais que comprar e segurar em 10 de 14** (em 2021–26, muitas moedas caíram). Atingiu ≥ 20%/ano em só 3 de 14 (SOL, TRX, MATIC).
- **Cesta de peso igual, todas as 16 moedas, sem escolher nenhuma:**

| Cesta (16 moedas) | Comprar e segurar | **TV** |
|---|---|---|
| 2021–26 | +12.3%/ano, queda −77% | **+12.8%/ano, queda −26%** |
| 2019–26 | +55.9%/ano, queda −77% | **+22.4%/ano, queda −27%** |

**Leitura:**
- **O freio é robusto:** em todas as moedas e na cesta, TV corta a queda máxima para cerca de um terço.
- **Num mercado lateral (2021–26),** o retorno fica igual ao de comprar e segurar. **Num mercado em alta (2019–26),** abre mão de boa parte da alta: +22% contra +56%.
- **O retorno vem do mercado, não da regra.** Atingir 20%/ano depende de a cesta subir, ou de escolher a moeda certa, o que só se sabe depois. ETH e SOL atingiram a meta, mas apontá-los agora seria escolher o vencedor olhando para trás.
- **Viés de sobrevivência:** as 16 moedas são as que existem hoje. Afeta os dois lados, mas TV sofre menos, porque sai das moedas em queda.
- **É o único resultado da série que se encaixa no perfil do Gabriel** (queda tolerável de até 50%): a cesta TV com alavancagem de ~1.5× daria ~19%/ano com queda de ~−40% em 2021–26. É aritmética, não teste. Alavancar amplifica um caminho histórico só.

## 45. Continuação em movimentos fortes nas moedas líquidas, segurando 48h — 05/10/2026

Script: `monitor/replay_continuacao.py` · logs: `claude/continuacao.log`, `claude/continuacao_passeio.log`

- **Por quê:** o estudo 16 achou que cripto **continua** no curto prazo (bruto do "espelho" ~ Sharpe +0.8), mas girar de hora em hora come o sinal. A literatura diz que moedas grandes e líquidas têm momentum de curto prazo. Pedido do Gabriel: algo mais rápido que o estudo 43, e **papel só se mostrar de fato que pode ser lucrativo**.
- **Regra (sem grade):**
  - **Sinal:** barras de 4h. Compra no fechamento acima da máxima de 7 dias com volume ≥ 2× a média de 30 dias; venda no espelho.
  - **Execução:** entra na barra seguinte e sai 48h depois, sem stop. Custo de 0.18% mais funding real.
- **Universo que decide:** DE (368 pares), só os **50 mais líquidos a cada dia** (volume em dólar dos 30 dias anteriores).
- **Critério para ir ao papel (todos juntos):**
  - líquido e excesso com IC95 > 0;
  - média > 0 nas duas metades do período;
  - média > 0 também nas 20 majors.
- **Validação:** passeio aleatório em 10 sementes deu bruto médio −0.03% e nenhum PASSA falso.

| | Média por trade | IC95 |
|---|---|---|
| **DE líquido: líquido (decide)** | **+0.27%** (n=6.673) | [−0.44, +1.05] |
| **DE líquido: excesso (decide)** | **+0.24%** | [−0.19, +0.73] |
| DE: metades | 1ª +0.19% · 2ª +0.36% | |
| A (20 majors) | +0.93% | [+0.40, +1.47] |
| DE só compras / só vendas | +0.51% / −0.32% | ambos cruzam zero |
| Saída em 24h / 96h | −0.09% / +0.42% | ambos cruzam zero |

**Veredito: NÃO PASSA. Não vai para o papel.**
- **O mesmo filme dos estudos 27, 31 e 36:** nas 20 majors parece bom (+0.93%, IC > 0), mas nos pares líquidos que a ideia não viu cai para +0.27%, com o IC cruzando zero.
- **O sinal de continuação existe, mas é pequeno:** bruto de +0.46%, perto do custo e do ruído.
- **Os anos se alternam:** 2020 e 2024 negativos, os outros positivos. O IC é largo porque as semanas são muito diferentes entre si.
- **Encerra a ideia "continuação de curto prazo com giro menor".**

## 44. Arbitragem de funding Hyperliquid × Binance (neutra em preço) — 05/10/2026

Script: `monitor/replay_funding_hl.py` · log: `claude/funding_hl.log`

- **Contexto:** o CLAUDE.md registrava que o Gabriel não tinha gostado da ideia. Depois da pesquisa na internet de 05/10/2026, ele liberou testar "na ordem que achar melhor".
- **Mecanismo:** vendido onde o funding é mais alto e comprado onde é mais baixo, no mesmo token e no mesmo nocional. O preço se cancela e sobra a diferença.
- **Dados:** funding horário da Hyperliquid desde 05/2023 (API pública); funding e prêmio horário da Binance (vision). Foram **207 tokens** nas duas corretoras.
- **Regra (sem otimizar):**
  - **Sinal:** todo dia, a diferença média de funding das 168h anteriores, anualizada.
  - **Entrada e saída:** até 10 pares com |diferença| ≥ 20%/ano; sai abaixo de 5% ou na inversão.
  - **Base entre as pernas:** aproximada pela diferença dos prêmios de cada corretora.
  - **Custo:** 0.39% do nocional ida e volta (taxas + 0.05% de slippage por perna).
  - **Alavancagem:** 1× por perna.
- **Critério:** retorno sobre o capital com IC95 inteiro acima de 4%/ano (stablecoin).
- **Correção antes do veredito:** a 1ª rodada saiu com "nan" em 2024, por horas sem dado, e não produziu número. Essas horas passaram a ser ignoradas.

| | Resultado |
|---|---|
| Persistência (diferença de 7 dias antes × 7 dias depois) | correlação **+0.41** (n=22.657) |
| **Retorno sobre o capital (decide)** | **+7.0%/ano**, IC95 [+4.8, +9.1] |
| Queda máxima | −1.7% |
| Por ano | 2023 (jun–dez) +16.1% · 2024 +3.2% · 2025 +1.1% · 2026 +13.1% |
| Só funding (sem a base) | +6.5%/ano |
| **Custo dobrado (0.78% ida e volta)** | **−3.9%/ano** |
| Com 3× por perna (aritmética) | ~+21%/ano, queda ~−5% |

**Veredito: PASSA, com fragilidade grande.**
- **É a primeira estratégia de retorno, desde o carry, a passar no critério com IC.** Não prevê direção: a diferença de funding entre as corretoras persiste de uma semana para outra.
- **Fragilidade 1, o custo manda em tudo:** dobrar o custo transforma +7% em −3.9%/ano. O giro come cerca de 11%/ano do bruto (~18%). O custo real de execução, com ordens limitadas ou a mercado e slippage nas alts, decide se existe estratégia. **Só papel ou operação pequena responde isso.**
- **Fragilidade 2, anos fracos:** 2024 e 2025 ficaram abaixo da stablecoin. O prêmio oscila com o apetite do mercado.
- **Fragilidade 3, alavancagem:** com 3× por perna, um token que anda 30% contra uma perna a liquida antes do reequilíbrio. Alts fazem isso num dia. Os ~21%/ano com 3× são aritmética e ignoram esse risco.
- **Não é trading direcional:** o Gabriel registrou em 05/10/2026 que procura trading. A estratégia fica como o único candidato de renda que passou.

## 46. A regra do 45 nas 20 moedas de maior volume de cada dia (sem viés de sobrevivência) — 05/10/2026

Script: `monitor/replay_continuacao_top20.py` · log: `claude/continuacao_top20.log`

- **Por quê:** no estudo 45, nas 20 majors de hoje, a regra deu +0.93% por trade (excesso +0.56%, positivo em todos os anos e em 18 de 20 moedas). O Gabriel perguntou por que não operar só as principais. As "principais de hoje" foram escolhidas olhando para trás, então havia viés de sobrevivência. O teste justo usa as 20 de maior volume **em cada dia**, entre **todos** os perpétuos USDT-M cripto da Binance, inclusive os deslistados.
- **Universo:** 679 perpétuos; 268 estiveram no top 20 em algum dia.
- **Regra e medidas:** idênticas ao estudo 45, sem mudar nada.
- **Critério para o papel (todos juntos):**
  - líquido e excesso com IC95 > 0;
  - média > 0 nas duas metades;
  - média > 0 nos trades fora das 20 majors de hoje.

| | Média por trade | IC95 |
|---|---|---|
| **Líquido (decide)** | **+0.76%** (n=3.253) | **[−0.03, +1.60]** |
| **Excesso sobre o top 20 do dia (decide)** | **+0.79%** | [+0.20, +1.51] |
| Metades | 1ª +0.91% · 2ª +0.60% | |
| Fora das 20 majors de hoje | +0.52% (n=1.223) | [−1.15, +2.48] |
| Só compras | +1.36%, excesso +1.08% | ambos > 0 |
| Só vendas | −0.55%, excesso +0.18% | ambos cruzam zero |
| Por ano | 2020 +0.2 · 2021 +2.2 · 2022 +0.5 · 2023 +0.7 · **2024 −0.5** · 2025 +1.1 · 2026 +1.1 | |

**Veredito: NÃO PASSA, por um fio.**
- **O IC do líquido toca zero** (−0.03). Os outros três itens passam: excesso com IC > 0, as duas metades positivas e a média fora das majors positiva.
- **Este é o melhor resultado direcional do projeto.** Sem o viés de sobrevivência, o efeito encolhe pouco (+0.93 → +0.76%) e o excesso continua com IC > 0. Isso sugere que o viés não explicava tudo.
- **"Só compras" passaria sozinho (+1.36%, IC > 0), mas foi escolhido depois de ver o dado.** Pela regra do projeto (estudo 34), isso é garimpo e não se decide assim.
- **Pela regra do Gabriel**, papel só com o critério completo. Fica registrado como **quase**, e a decisão de abrir uma exceção cabe a ele.

**Exceção aberta pelo Gabriel em 05/10/2026. Teste de papel desde então:** `monitor/continuacao_paper.py` · registro: `claude/continuacao-paper.md` · workflow horário.
- **Regra:** congelada no docstring, idêntica à do estudo. O top 20 do dia é refeito 1× por dia (volume de 30 dias) e os sinais são lidos nas barras de 4h.
- **Registro:** guarda também o preço real alcançável no minuto em que o script roda (~5 min de atraso).
- **Validação:** em 956 barras de 4 moedas, os sinais do papel (API, 4h) bateram 21 de 21 com os do estudo (histórico, 1h). O fechamento foi conferido à mão.
- **Leitura:** só com **300 trades fechados** (~7 meses). Decide com líquido e excesso, ambos com IC95 > 0.

## 47. Reversão do dólar depois da PTAX de fim de mês (B3) — 06/10/2026

Script: `monitor/replay_ptax.py` · log: `claude/ptax.log`

- **Por quê:** primeiro estudo fora de cripto. O Gabriel quer trading direcional numa corretora só, e as amostras de cripto estão gastas. A B3 dá dado nunca usado. A PTAX de venda do último dia útil do mês liquida o dólar futuro (DOL/WDO) que vence no dia seguinte, além de NDFs e contratos comerciais. Daí a hipótese de "briga pela PTAX": quem tem posição atrelada a ela empurra o dólar durante as quatro janelas (10h a 13h), e o preço devolve depois. É fluxo forçado com hora marcada, como o desbloqueio.
- **Dados:** boletins da PTAX da API do Banco Central (dólar nas janelas das ~10h e ~13h), de jul/2011 a set/2026. Carrego ajustado por CDI (SGS 12) − Fed Funds (FRED). 179 fins de mês.
- **Regra (sem parâmetro, amostra inteira decide):** no último dia útil do mês, opera contra o movimento entre as janelas das 10h e das 13h. Entra no boletim das 13h e sai (a) às 10h ou (b) às 13h do dia seguinte. Custo de 0.04% ida e volta.
- **Critério:** líquido e excesso sobre o placebo (a mesma regra nos outros dias do mês) com IC 97.5% > 0 (Bonferroni para 2 saídas).

| Saída | Líquido | IC97.5 | Excesso sobre placebo | IC97.5 |
|---|---|---|---|---|
| (a) 10h do dia seguinte | −0.05% | [−0.20, +0.09] | +0.01% | [−0.15, +0.15] |
| (b) 13h do dia seguinte | −0.03% | [−0.20, +0.15] | +0.03% | [−0.15, +0.21] |

**Veredito: NÃO PASSA.** O bruto fica em zero (−0.01% e +0.01%), com acerto de 50%. O fim de mês não se distingue dos outros dias.
- **Metades:** 2011–18 negativa (−0.15%), 2019–26 levemente positiva (+0.05%), ambas com IC cruzando zero.
- **Tercis de |m|:** não monotônicos (baixo −0.22%, médio +0.19%, alto −0.12%). É ruído e, pelo pré-registro, não vira filtro.
- **Placebo** (3.581 dias): líquido de −0.05%. Também não há reversão do dólar depois das 13h em dia comum; o líquido negativo é o próprio custo.
- **Validação do simulador:** em 300 sementes de passeio aleatório, z médio de ~0 e desvio de 1.04. A cauda é levemente otimista (~2.5% de falso positivo contra 1.25% nominal), o mesmo achado do estudo 37. Isso reforça o NÃO PASSA.
- **Poder:** um efeito de ~0.15% líquido teria saído do zero. Se existir "briga pela PTAX" com efeito no preço depois das 13h, ele é menor que isso, ou o boletim não o captura.

**Infra nova (reaproveitável):**
- `monitor/cache_ptax/`: boletins da PTAX desde 2011, CDI e Fed Funds diários.
- `monitor/arquivo_b3.py`: arquiva daqui para frente, a cada execução do workflow horário, o tick a tick de WIN, WDO, IND e DOL da B3 em candles de 1 minuto (`dados_b3/1min/`, ~50 KB por dia). A B3 só mantém ~4 semanas no ar. Conferido em 05/10/2026: o WDO acompanha o boletim do BC ×1000 mais o carrego, nos mesmos horários.

## 48. Fluxo dos ETFs à vista prevê o dia seguinte? (BTC e ETH) — 07/10/2026

Repo separado: `../etf-flows` (desenho, latência e resultado no README de lá).

- **Origem:** primeira ideia tirada de uma varredura de literatura (2023–2026), em vez de conhecimento prévio. Lim (2025, SSRN 6592830): o fluxo do dia T prevê o retorno de T+1 em jan/2024–abr/2025, e o mecanismo é a compra forçada do participante autorizado.
- **Dado novo:** fluxo diário da Farside via Wayback. A latência foi medida em ~700 cópias: o total sai por volta das 05–07 h UTC, e a entrada ficou nas 09:00 UTC de T+1.
- **Regra:** sinal do fluxo, 24 h, custo de 0.10% e funding real. O desenvolvimento usou o período do artigo e só escolheu a direção. O teste foi de mai/2025 a out/2026, fora da amostra do artigo.
- **Critério:** líquido com IC97.5 > 0 e bruto acima do p97.5 de 5000 permutações do sinal (K = 2).

| | Teste: líquido | IC97.5 | Bruto vs. permutação |
|---|---|---|---|
| BTC (continuação) | +0.088% (n=357) | [−0.174, +0.361] | +0.189% vs. +0.217% |
| ETH (reversão, escolhida no dev) | −0.277% (n=353) | [−0.709, +0.179] | −0.180% vs. +0.357% |

**Veredito: NÃO PASSA.** No BTC o centro é pequeno, e o sinal aleatório com a mesma proporção de compras e vendas faz quase o mesmo. No ETH a direção se inverte entre o desenvolvimento e o teste. O efeito do artigo é sobretudo contemporâneo e não sobra para quem entra depois da publicação. O passeio deu 1% de falso PASSA (o simulador não é otimista). **Não testar outras horas, horizontes ou limiares sobre esses dados.**

## 49. Depósito anormal em corretoras (on-chain, transversal) — 07/10/2026

Repo separado: `../exchange-inflows` (dados, carteiras e auditoria no README de lá).

- **Origem:** segunda varredura de literatura. *"Does what happens on-chain stays on-chain?"* (JIMF 2025): fluxo para corretoras prevê retorno menor. É a família da oferta, a mesma do desbloqueio.
- **Dado novo:** BigQuery (`crypto_ethereum.token_transfers`, sandbox gratuito) com ~5 mil carteiras de corretora do Spellbook do Dune. São 336 perpétuos com ERC-20, inclusive deslistados, e 106 a 185 elegíveis por semana.
- **Regra:** toda segunda, depósito dos últimos 7 dias dividido pela média de 12 semanas. Vendido no terço maior, comprado no menor, por 1 semana. Custo de 0.18% × giro/2, mais funding. Direção fixada pelo artigo.

| | Líquido/semana | IC95 | Bruto | Posto médio (t) |
|---|---|---|---|---|
| Desenvolvimento 2023–24 (100 sem.) | −0.06% | [−0.59, +0.50] | +0.25% | +0.036 (2.95) |
| **Teste 2025–26 (90 sem.)** | **+0.31%** | **[−0.41, +1.45]** | +0.84% (IC > 0) | +0.039 (3.97) |

**Veredito: NÃO PASSA** no critério líquido. É **o primeiro sinal direcional que aparece na direção prevista nas duas amostras**: correlação de posto positiva com t de 3 a 4, as duas pernas contribuindo e bruto do teste com IC > 0. Quem mata o resultado é o custo do giro semanal, ~0.5%/semana. O passeio deu 0% de falso PASSA. **Não variar o desenho sobre 2023–2026.** Uma variante de giro menor só vale em dado não visto (2020–2022 ainda não foi baixado).

## 50. Crescimento da rede (carteiras ativas) — 07/10/2026

Mesmo repo (`../exchange-inflows`, `estudo_rede.py`). Liu & Tsyvinski (RFS 2021): adoção prevê retorno. O sinal são as carteiras ativas nas últimas 4 semanas sobre as 12 anteriores, com long-short em terços e **4 carteiras escalonadas de 4 semanas** (giro baixo). O universo e o custo são os do estudo 49.

| | Líquido/semana | IC95 | Posto 4 sem. (t) |
|---|---|---|---|
| Desenvolvimento 2023–24 | +0.11% | [−0.45, +0.55] | +0.006 (0.49) |
| **Teste 2025–26** | **−0.79%** | [−2.21, +0.12] | −0.031 (−2.34) |

**Veredito: NÃO PASSA.** O desenvolvimento dá zero, e o teste vai no sentido oposto: mais atividade, retorno menor. Não inverter a direção sobre estes dados. O custo ficou em 0.05%/semana, então o escalonamento resolveu o giro. O que falta aqui é sinal.

## 51. Emissão grande de USDT → BTC em 24 h — 07/10/2026

Repo `../usdt-mints`. Griffin & Shams (2020). Usa a oferta diária de USDT da DefiLlama. Em dia de variação no terço superior dos 365 dias anteriores, compra o BTC perpétuo das 01:00 UTC de D+1 por 24 h, com custo de 0.10%. Critério: líquido com IC95 > 0 e bruto acima do p95 de dias sorteados.

| | Trades | Líquido | IC95 | Excesso sobre todos os dias |
|---|---|---|---|---|
| Desenvolvimento 2019–22 | 476 | +0.17% | [−0.27, +0.58] | +0.16% |
| **Teste 2023–26** | 482 | **+0.07%** | [−0.15, +0.29] | **+0.04%** |

**Veredito: NÃO PASSA.** O retorno é o beta do BTC. As metades do teste se invertem (+0.34% e −0.30%). O passeio deu 3% de falso PASSA. Não variar limiar, horizonte ou stablecoin.

## 52. ML multifator (gradient boosting) no corte transversal — 07/10/2026

Repo `../ml-fatores`. São 675 perpétuos de moeda, inclusive deslistados, com 19 características de preço, volume, risco e funding em posto semanal e alvo no posto do retorno de 4 semanas. Re-treino trimestral; long-short em quintis, escalonado em 4 semanas; custo de 0.18% mais funding. A fase de validação (até 02/12/2024) travou a config C entre 4 candidatas, e o teste de 2025–26 rodou uma vez.

| | Líquido/semana | IC95 | Bruto | Posto previsão × retorno (t) |
|---|---|---|---|---|
| Validação 2024 (C) | +0.96% | [−0.64, +1.90] | +0.95% | +0.156 (3.3) |
| **Teste 2025–26** | **−0.01%** | [−1.91, +1.08] | +0.66% | **+0.189 (6.7)** |

**Veredito: NÃO PASSA.** É o **maior poder de ordenação do projeto**: o modelo sabe quais moedas vão cair. Mas elas são as de funding muito negativo, e a perna vendida paga ~1%/semana de funding, contra 0.04% da comprada. A queda de preço é a compensação pelo carry. O passeio deu 2.5% de falso PASSA. Não refazer o teste com outro alvo ou outra config. Fica como **hipótese nova, só em dado futuro**: ML com alvo líquido de funding.

## 53. Prêmio coreano por moeda (Upbit × Binance) — 07/10/2026

Repo `../kimchi-alts`. Ideia vinda da imprensa coreana, que publica o kimchi premium por moeda todo dia. O sinal é o prêmio da moeda na Upbit relativo ao do BTC, em média de 7 dias. Vendido no terço de maior prêmio e comprado no de menor, escalonado em 4 semanas, com custo de 0.18% mais funding; 59 moedas por semana. Só há mercados Upbit ativos, porque os deslistados dão 404, o que gera viés contra a hipótese.

| | Líquido/semana | IC95 | Bruto | Posto (t) |
|---|---|---|---|---|
| Desenvolvimento 2020–22 | +0.21% | [−0.33, +0.83] | +0.42% | +0.045 (1.2) |
| **Teste 2023–26** | **+0.16%** | [−0.13, +0.46] | +0.50% | +0.056 (2.7) |

**Veredito: NÃO PASSA.** A direção prevista aparece nas duas amostras, mas o funding come ~0.3%/semana e o IC líquido cruza zero. O passeio deu 2.5% de falso PASSA. É o terceiro estudo seguido (49, 52, 53) com **sinal bruto real anulado por custo ou carry**.

## Setup "Depósito Gigante" (trade a trade) — encerrado no desenvolvimento, 07/10/2026

`../exchange-inflows/setup_deposito.py`, log `setup_dev.log`. O sinal do estudo 49 foi transformado em setup de trade, no formato do A/B:
- **Gatilho:** depósito em corretoras ≥ K× a média de 90 dias e ≥ S do volume do perpétuo.
- **Filtro:** funding ≥ 0.
- **Trade:** vendido na abertura seguinte, stop de M×ATR, saída em H dias. Resultado em R, contra placebo (mesmo trade em dias sem gatilho).

O desenvolvimento em 2023–26 (24 combinações) deu K=5 e K=10 negativos ou iguais ao placebo e K=20 em +0.01 a +0.08R. O melhor ficou em +0.04R com IC [−0.10, +0.18] e n=228. A checagem com K=40 deu −0.03R, ou seja, **sem dose-resposta**. Mesmo no melhor caso seriam ~+2.4R por ano. **Não segue para o teste de 2020–22.** O sinal do 49 só aparece agregado em carteira; trade a trade, não sustenta.

Checagem anterior, sem estudo: **airdrop/TGE como choque de oferta** não tem amostra limpa. Dos ~85 eventos operáveis da DefiLlama, 49 já foram o controle do token-unlocks e 22 caem na amostra de listagem.

## 54. Copiar os melhores traders da Hyperliquid — 08/10/2026

Repo `../hl-copy` (`baixar_fills.py`, `trades.py`, `persistencia.py`). A base é Barber et al., que acham habilidade persistente em day traders. As posições da Hyperliquid são públicas e o leaderboard é gratuito, com 47 mil contas, inclusive as zeradas, o que reduz o viés de sobrevivência.
- **Amostra:** carteiras sorteadas (seed 42) entre as 34 mil com volume total de US$10M a US$300M. A paginação por tempo da `userFillsByTime` devolve até ~26 mil execuções por carteira, então o histórico vai de meados de 2024 até hoje. O download parou em 299 carteiras (112 mil trades), porque deixar o PC ligado ~30 h para as 2.000 não compensava.
- **Trade:** da posição zerada até zerar ou virar. Para a cópia, preço da 1ª execução contra o da execução que zera.
- **Regra pré-registrada:** no fim do mês M, nota = t-stat do retorno por trade nos 6 meses anteriores (mínimo de 10 trades). Em M+1, copia com tamanho fixo os trades abertos pelas carteiras do decil de cima, com custo de 0.1% ida e volta. Passa se o líquido for > 0 com t > 2 (agrupado por mês) e os decis ficarem em ordem.

| Ranking | Decil 10, cópia líquida | t | PnL real dos traders no mês seguinte |
|---|---|---|---|
| **t-stat do retorno (pré-registrado)** | **−0.20%** | **−2.7** | **−US$1.38M (o pior decil)** |
| PnL em US$ (como o leaderboard) | +0.12% | 1.9 | −US$0.54M |
| PnL / notional | +0.09% | 0.0 | −US$0.14M |

**Veredito: NÃO PASSA.** 84 mil trades copiados de 257 carteiras, de dez/2024 a out/2026. Nos três rankings os decis não ficam em ordem, e as carteiras do decil de cima perdem dinheiro de verdade no mês seguinte. O +0.12% (t=1.9) é o melhor de três rankings, ainda sem o custo do atraso para copiar. Nessa faixa de atividade, o desempenho passado na Hyperliquid não prevê o futuro.

## 55. Salto forte em 1h: puxado pelo spot ou pelo perpétuo? — 08/10/2026

Script: `monitor/replay_fluxo_spot_perp.py` · log: `claude/fluxo_spot_perp.log` · cache novo: `monitor/cache_taker/` (candles de 1h do spot e do perpétuo com a compra agressiva, 10.860 arquivos do vision).
- **Hipótese:** num salto forte de 1h, se o fluxo agressivo anormal veio do spot (dinheiro sem alavancagem), o movimento continua; se veio do perpétuo, devolve. Nenhum estudo anterior separou os dois fluxos. Setup ativo, de horas, com movimento grande por trade, escolhido para escapar do custo e do funding que derrubaram 49, 52 e 53.
- **Universo:** point-in-time como o 46, mas com as 50 de maior volume de cada dia (489 perpétuos, inclusive deslistados), com spot USDT na Binance. 2020-01 a 2026-09.
- **Evento:** |retorno de 1h| ≥ 4× o desvio das 168h anteriores e volume ≥ 3× a média. Fluxo líquido = 2×compra agressiva − volume, normalizado pela média de |fluxo| das 168h, em cada mercado. `lead` = direção × (z_spot − z_perp).
- **Setups (pré-registrados, Bonferroni para 2):** S = lead > 0, a favor do salto; P = lead < 0, contra o salto. Entrada na abertura seguinte, 1R = amplitude da barra do evento, stop 1R, alvo 2R, saída em 24h. Custo de 0.18% mais funding real.
- **Critério (todos juntos):** n ≥ 200; R líquido e excesso sobre placebo (mesmo símbolo, lado e risco, hora aleatória a até 7 dias e fora de eventos) com IC97.5 > 0; as duas metades > 0.

| Setup | R líquido | IC97.5 | Excesso | IC97.5 | n |
|---|---|---|---|---|---|
| **S: puxado pelo spot, a favor** | **−0.02R** | [−0.07, +0.03] | +0.02R | [−0.03, +0.08] | 5.032 |
| **P: puxado pelo perp, contra** | **−0.08R** | [−0.13, −0.02] | −0.02R | [−0.08, +0.03] | 7.059 |

**Veredito: NÃO PASSA nos dois.**
- **O mecanismo saiu ao contrário:** a continuação é **menor** quando o spot puxa (−0.02R) do que quando o perpétuo puxa (+0.03R). A permutação dos rótulos dá p = 0.996 na direção da hipótese, e os quintis de `lead` descem de +0.05R para −0.03R. A diferença é pequena demais para virar setup (o melhor quintil fica em +0.05R antes de qualquer seleção).
- **Os anos:** S fica em zero em quase todos; P é negativo em 6 de 7.
- **Risco médio de ~9% por trade:** saltos de 4 desvios nas 50 maiores são barras enormes. O alvo de 2R quase nunca chega em 24h, e a maioria sai no tempo.
- Separar o fluxo do spot do fluxo do perpétuo não distingue continuação de devolução nesses saltos.

## 56. Embalo depois do dado macro (CPI, payroll, FOMC) em BTC e ETH — 08/10/2026

Script: `monitor/replay_embalo_macro.py` · log: `claude/embalo_macro.log` · cache: `monitor/cache_1m/` (1 minuto de BTCUSDT e ETHUSDT, 2019-12 a 2026-09).
- **Hipótese:** a reação dos primeiros 15 minutos depois de um dado macro grande continua nas horas seguintes. O estudo 32 testou a véspera do FOMC; aqui é o depois, nos três eventos de maior impacto.
- **Eventos:** 80 CPI e 80 payroll, ambos às 8:30 de NY, com datas tiradas dos endereços de arquivo do BLS no Wayback Machine (o bls.gov bloqueia acesso automático). Limpeza fixada antes: só dias úteis; havendo duas datas no mês, fica a de maior volume do BTC às 8:30, regra cega para direção. Mais as 53 reuniões regulares do FOMC do estudo 32, às 14:00. 2020-01 a 2026-09.
- **Setup:** direção da janela de 15 minutos; entrada na abertura do minuto 16; stop no extremo oposto da janela (mínimo de 0.3%); alvo 2R; saída em 4h. Custo de 0.18% mais funding. Resultado = média de BTC e ETH por evento.
- **Critério (todos juntos):** n ≥ 150; R líquido e excesso sobre placebo (mesma hora do relógio nos 10 dias úteis anteriores sem evento) com IC95 > 0; as duas metades > 0.

| | R por evento | IC95 |
|---|---|---|
| **R líquido (decide)** | **−0.19R** (n=212) | [−0.34, −0.03] |
| Excesso sobre placebo | +0.36R | [+0.20, +0.52] (artefato, ver abaixo) |
| R bruto (sem custo e funding) | +0.09R | |
| CPI / payroll / FOMC, líquido | −0.31R / −0.27R / +0.14R | o FOMC cruza zero |
| Metades | −0.28R / −0.09R | |

**Veredito: NÃO PASSA.**
- **O embalo bruto é pequeno:** +0.09R por evento, com stop médio de 1.07% no BTC. O custo de 0.18% vale ~0.2R e passa o resultado para negativo. Mesmo pagando só a taxa de taker, sem slippage (~0.10% ida e volta), o resultado ficaria em ~0R.
- **O excesso positivo é artefato da medida em R:** nos dias calmos do placebo, a janela é estreita, o stop cai no mínimo de 0.3% e o custo vira ~0.4R por trade (placebo bruto: −0.04R). A comparação justa, antes do custo, dá +0.13R para o evento: pequena demais.
- **Só o FOMC fica positivo** (+0.14R, n=53, IC cruzando zero), olhado depois de ver o resultado. Pela regra do projeto, não vira hipótese sem pré-registro novo.
- **Lição de método:** quando o risco do placebo é muito menor que o do evento, comparar em R líquido distorce. Usar o excesso em R bruto ou em % nos próximos estudos.

## 57. SFP / Turtle Soup: o rompimento falso — 08/10/2026

Script: `monitor/replay_sfp.py` · log: `claude/sfp.log` · dados: cache de 1h do estudo 55 (`monitor/cache_taker/`), completado com 26 dias de histórico.
- **Hipótese:** em cripto, os stops se amontoam além das máximas e mínimas. O candle que fura a mínima (máxima) de 20 candles e fecha de volta para dentro consumiu esse estoque e tende a reverter. É a Turtle Soup da Linda Raschke, que em cripto se chama SFP. O estudo 46 olhou os rompimentos que fecham fora; os que falham nunca tinham sido testados.
- **Universo:** point-in-time, as 50 de maior volume de cada dia (489 perpétuos, inclusive deslistados), 2020-01 a 2026-09.
- **Sinal (parâmetros da Raschke, fixos):** fura a mínima de 20 candles feita há pelo menos 4 candles e fecha acima dela; venda no espelho. Entrada na abertura seguinte, stop no pavio (mínimo de 0.3%), alvo 2R, saída em 10 candles. Stop e alvo checados em 1h. Custo de 0.18% mais funding.
- **Duas células (1d e 4h), IC 97.5%.** Critério por célula: n ≥ 200; R líquido e excesso sobre placebo com mesmo risco % e IC97.5 > 0; as duas metades > 0.

| Célula | R líquido | IC97.5 | Excesso | R bruto | Acerto | n |
|---|---|---|---|---|---|---|
| **1d** | **−0.09R** | [−0.17, +0.01] | +0.07R [−0.01, +0.16] | −0.04R | 34.6% | 3.346 |
| **4h** | **−0.15R** | [−0.18, −0.12] | +0.01R [−0.02, +0.05] | −0.03R | 35.2% | 22.801 |

**Veredito: NÃO PASSA nos dois.**
- **O bruto já é negativo** (−0.03 a −0.04R): o rompimento falso não reverte mais que um trade qualquer do mesmo tamanho. O excesso fica em zero.
- **Estável e ruim:** o 4h é negativo em todos os anos, nas compras, nas vendas e fora das majors. Não há subgrupo escondido.
- Os stops amontoados além das máximas e mínimas não deixam rastro operável no fechamento do candle.

## 58 e 59. NR7 do Crabel e PFR — 08/10/2026

Script: `monitor/replay_nr7_pfr.py` · log: `claude/nr7_pfr.log`. Universo, dados e régua iguais aos do estudo 57: as 50 maiores de cada dia, 1d e 4h, IC 97.5%, placebo com o mesmo risco %. Entrada por ordem stop válida só no candle seguinte; se o stop for tocado na hora da entrada, conta como stop.
- **58, NR7 (Crabel, 1990, parâmetros do livro):** amplitude menor dos últimos 7 candles. No candle seguinte, compra stop na máxima e venda stop na mínima (OCO; se os dois forem tocados na mesma hora, não há trade). Stop no outro extremo, alvo 2R, saída no fechamento do candle de entrada.
- **59, PFR:** faz nova mínima e fecha acima do fechamento anterior (espelho na venda). Compra stop na máxima, stop na mínima, alvo 2R, saída em 10 candles.

| Célula | R líquido | IC97.5 | Excesso | IC97.5 | R bruto | n |
|---|---|---|---|---|---|---|
| **NR7 1d** | +0.01R | [−0.03, +0.04] | +0.07R | [+0.03, +0.10] | +0.05R | 19.382 |
| **NR7 4h** | −0.08R | [−0.10, −0.07] | +0.06R | [+0.04, +0.07] | +0.03R | 102.089 |
| **PFR 1d** | −0.01R | [−0.07, +0.05] | +0.00R | [−0.05, +0.06] | +0.02R | 11.059 |
| **PFR 4h** | −0.08R | [−0.10, −0.06] | −0.01R | [−0.03, +0.01] | −0.01R | 68.704 |

**Veredito: NÃO PASSA nos quatro.**
- **O NR7 tem um efeito real, mas pequeno:** o rompimento da compressão rende +0.06R a mais que uma entrada qualquer do mesmo risco, com IC > 0 nos dois tempos gráficos. É a expansão de volatilidade descrita pelo Crabel. Só que vale ~+0.3% bruto por trade no diário, e o custo leva tudo. A 2ª metade do diário é negativa.
- **O PFR é ruído:** bruto em zero e excesso em zero nos dois tempos gráficos.
- **A fila de setups clássicos está fechada.** São 13 setups de gráfico testados (estudos 1–13, 22, 34, 57–59), e nenhum tem resultado bruto que pague o custo.

## 60. SFP com filtro de volume (tentativa única) — 08/10/2026

Script: `monitor/replay_sfp_volume.py` · log: `claude/sfp_volume.log`. Pedido do Gabriel: filtrar o SFP para melhorar o acerto. Combinamos **um** filtro, fixado antes, que testa o mecanismo da própria ideia: se o pavio consome os stops amontoados, o candle do sinal deve ter volume anormal. A regra é a do estudo 57 mais volume em dólar do candle do sinal ≥ 2× a média dos 20 anteriores. Critério idêntico ao 57. Tentativa única: se não passasse, o SFP ficaria encerrado.

| Célula | R líquido | IC97.5 | Excesso | R bruto | Acerto | n |
|---|---|---|---|---|---|---|
| **1d** | **−0.11R** | [−0.23, +0.02] | +0.02R [−0.11, +0.16] | −0.08R | 36.4% | 599 |
| **4h** | **−0.12R** | [−0.17, −0.06] | +0.01R [−0.05, +0.06] | −0.03R | 37.8% | 5.439 |

**Veredito: NÃO PASSA. O SFP está encerrado.** O volume não separa os trades bons: o bruto do diário piora (−0.04R → −0.08R), o excesso continua em zero e o acerto quase não muda (35% → 36–38%). Um pavio que fura a máxima ou a mínima com volume alto não reverte mais do que um sem volume.

## 61. A regra do 46 com entrada por ordem limitada no reteste — 08/10/2026

Script: `monitor/replay_46_limitada.py` · log: `claude/46_limitada.log`.
- **Por quê:** o 46 é o único sinal direcional com bruto grande (+0.76% por trade) e ficou por um fio no líquido. Entrar por ordem limitada no nível rompido (o reteste clássico) paga taxa de maker e entra melhor. O risco era a seleção adversa: perder os rompimentos que não recuam.
- **Regra:** sinal, universo e saída idênticos ao 46 (top 20 do dia, 4h, saída 48h depois da entrada a mercado do 46, sem stop). Ordem limitada no nível rompido (máxima das 42 barras anteriores; espelho na venda), válida por 24h. Custo de 0.11% ida e volta (maker na entrada) mais funding.
- **Critério:** o mesmo do 46.

| | Média por trade | IC95 |
|---|---|---|
| **Limitada, líquido (decide)** | **+0.13%** (n=2.084) | [−0.49, +0.76] |
| Limitada, excesso | +0.82% | [+0.40, +1.25] |
| Metades | 1ª +0.70% · 2ª −0.45% | |
| Fora das 20 majors de hoje | −0.63% (n=812) | |
| Preenchidas | 64% dos 3.253 sinais | |
| 46 a mercado, sinais **preenchidos** | **−2.37%** | [−3.05, −1.70] |
| 46 a mercado, sinais **não preenchidos** | **+6.32%** | [+4.83, +8.28] |

**Veredito: NÃO PASSA.** É pior que entrar a mercado (+0.13% contra +0.76%).
- **A seleção adversa é total:** todo o ganho do 46 está nos rompimentos que **nunca voltam ao nível** (+6.3% a mercado, 36% dos sinais). Os que retestam perdem −2.4% a mercado. A ordem limitada só é preenchida nos ruins.
- **Leitura:** o rompimento do 46 funciona quando é forte de verdade. Voltar ao nível rompido indica que ele falhou.
- **Hipótese nova, nascida deste dado (não decide nada aqui):** entrar a mercado como o 46, com **stop no nível rompido**. Como foi pensada depois de ver o resultado, ela só pode ser testada fora destes dados, por exemplo em papel.

**Em papel desde 08/10/2026:** `monitor/continuacao_paper.py` registra a variante nos mesmos sinais do papel do 46 (colunas `liq_stop` e `r_stop`). A regra do 46 continua decidindo o papel dela. Leitura fixada antes do primeiro trade: com os mesmos 300 trades, `liq_stop` com IC95 > 0 e média de `liq_stop − liq` > 0. O único trade já fechado (ADA, −10.75%) teria saído no stop com −1.00%.

## 62. Compressão antes do rompimento: o sinal do 46 só depois de um NR7 — 08/10/2026

Script: `monitor/replay_nr7_46.py` · log: `claude/nr7_46.log`. Tentativa única.
- **Hipótese:** o 46 só ganha nos rompimentos fortes (estudo 61), e o NR7 é seguido de expansão (estudo 58). Um rompimento de 7 dias logo depois de compressão teria mais chance de ser forte. Ressalva fixada antes: as duas peças já tinham sido vistas nestes dados, então um PASSA só autorizaria papel.
- **Regra:** o sinal do 46 (top 20 do dia, 4h), exigindo um NR7 em alguma das 3 barras antes do rompimento. Entrada a mercado na barra seguinte, stop no nível rompido (checado em 1h, mínimo de 0.3%), saída em 48h. Custo de 0.18% mais funding. Resultado em R.
- **Critério (todos juntos):** n ≥ 200; R líquido e excesso sobre placebo (mesmo risco %) com IC95 > 0; metades e fora das majors > 0.

| | R por trade | IC95 |
|---|---|---|
| **R líquido (decide)** | **+0.40R** (n=1.194) | **[−0.10, +1.16]** |
| Excesso sobre placebo | +0.38R | [−0.14, +1.17] |
| Em % | +1.13% por trade, risco médio 3.3%, 71% stopados, acerto 24% | |
| Metades / fora das majors | +0.48R / +0.33R / +0.26R | |
| Compras / vendas | +0.59R / −0.05R | |
| Por ano | 2020 +0.02 · 2021 +1.50 · 2022 0.00 · 2023 +0.72 · 2024 −0.01 · 2025 +0.22 · 2026 +0.22 | |

**Veredito: NÃO PASSA (o IC cruza zero).** É o maior resultado em R do projeto, mas não é robusto:
- **Cauda gorda:** acerto de 24%, com stops pequenos e poucos ganhos grandes. A média depende de poucos trades e de 2021 (+1.50R); três dos sete anos ficam em zero.
- **Só as compras carregam o resultado.**
- **A compressão parece separar alguma coisa:** sem NR7, o mesmo trade dá −0.13R. Mas essa comparação é dentro da amostra.

**Descritivo importante para o papel (dentro da amostra que gerou a hipótese; não decide):** o 46 com stop no nível em **todos** os sinais dá **+0.03R, ou +0.30% por trade, menos que o 46 sem stop (+0.76%)**. O stop corta os ruins, mas também os rompimentos que tocam o nível e depois disparam (71% são stopados). A variante que entrou no papel em 08/10 provavelmente **não** vai superar a regra original.

**Exceção aberta pelo Gabriel em 08/10/2026. Em papel desde então**, no mesmo `monitor/continuacao_paper.py`: cada sinal do 46 recebe a marca `nr7`, e o subconjunto é lido pelo `r_stop` da variante com stop. Leitura fixada antes do primeiro trade: com 100 trades fechados do subconjunto, `r_stop` com IC95 > 0. No ritmo do estudo (~180 trades por ano), isso leva cerca de 7 meses.

Correção de rótulo junto deste estudo: em `replay_fluxo_spot_perp.fmt`, os intervalos pedidos com 95% (subgrupos descritivos dos estudos 57–60) eram impressos como "IC97.5%". Os números estavam certos; agora o rótulo segue o nível pedido.

## 63 e 64. Divergência de IFR e engolfo/martelo em suporte — 13/10/2026

Script: `monitor/replay_div_engolfo.py` · log: `claude/div_engolfo.log`. Pedido do Gabriel: voltar aos setups de gráfico depois do fechamento da fila no 59. Combinamos testar só os dois clássicos com lógica ainda não coberta. Ressalva fixada antes: depois de 13 setups com bruto em zero, a chance de um 14º passar é pequena e um PASSA só autorizaria papel. Regras congeladas no cabeçalho do script antes de rodar; tentativa única cada; universo, execução e régua iguais aos do estudo 59 (top 50 do dia, 1d e 4h, IC 97.5%, placebo com o mesmo risco %, entrada por stop no rompimento do candle do sinal, alvo 2R, saída em 10 candles, custo 0.18% mais funding).
- **63, divergência regular de IFR(14):** o fundo confirmado (pivô de 2 candles de cada lado) é mais baixo que o fundo anterior de 5 a 30 candles antes, mas o IFR é mais alto, e o IFR do fundo anterior estava abaixo de 30. Venda no espelho (> 70). Stop no fundo da divergência.
- **64, engolfo ou martelo em suporte:** engolfo de alta (corpo maior que o anterior) ou martelo (sombra inferior ≥ 2× o corpo e ≥ 60% da amplitude, superior ≤ 15%) com a mínima a até 0.5 ATR de um fundo de 10 a 100 candles antes, ainda não perdido em fechamento. Venda no espelho (estrela cadente, resistência). Stop no extremo do padrão.

| Célula | R líquido | IC97.5 | Excesso | IC97.5 | R bruto | Acerto | n |
|---|---|---|---|---|---|---|---|
| **Divergência 1d** | +0.06R | [−0.11, +0.24] | +0.31R | [+0.16, +0.46] | +0.06R | 46% | 368 |
| **Divergência 4h** | −0.02R | [−0.11, +0.07] | +0.08R | [−0.01, +0.17] | +0.01R | 45% | 2.278 |
| **Engolfo/martelo 1d** | −0.07R | [−0.15, +0.03] | +0.04R | [−0.05, +0.13] | −0.04R | 38% | 2.477 |
| **Engolfo/martelo 4h** | −0.07R | [−0.10, −0.04] | +0.01R | [−0.02, +0.05] | −0.01R | 39% | 18.948 |

**Veredito: NÃO PASSA nos quatro.**
- **Divergência no diário:** é a única célula com excesso > 0, mas o líquido fica em zero (+0.06R, IC cruzando zero) e a 2ª metade é negativa (+0.21R → −0.10R; 2023–2025 negativos). O excesso vem de o placebo com o mesmo risco perder muito, não de o sinal ganhar: o stop médio é de 24% (o fundo da divergência fica longe), e 3/4 dos trades são vendas. Ou seja, vender depois do topo é melhor que vender num dia qualquer perto dele, mas não paga nada por si. No 4h, ruído.
- **Engolfo/martelo:** bruto em zero ou negativo nos dois tempos gráficos, estável e ruim em todos os anos de 2021 em diante; martelo pior que engolfo (descritivo: −0.11R contra −0.04R líquido no diário). O suporte não muda nada: rejeição no nível não deixa rastro operável.
- **São 15 setups de gráfico testados**, e nenhum tem bruto que pague o custo. A conclusão da "Leitura conjunta" fica reforçada: o sinal de candle e indicador não carrega informação acima de ~1% por trade nestes dados.

## 65. Barra elefante a favor da tendência — 13/10/2026

Script: `monitor/replay_elefante.py` · log: `claude/elefante.log`. Próximo da fila combinada no 63–64, tentativa única, régua idêntica (top 50 do dia, 1d e 4h, IC 97.5%, placebo com o mesmo risco %, custo 0.18% mais funding).
- **Regra:** candle de alta com amplitude ≥ 2× a média dos 20 anteriores e corpo ≥ 70% da amplitude, fechando acima da MM21 com a MM21 subindo. Compra stop na máxima, válida no candle seguinte; stop na mínima da barra; alvo 2R; saída em 10 candles. Venda no espelho.

| Célula | R líquido | IC97.5 | Excesso | IC97.5 | R bruto | Acerto | n |
|---|---|---|---|---|---|---|---|
| **1d** | +0.10R | [−0.01, +0.22] | **−0.22R** | [−0.31, −0.12] | +0.12R | 44% | 1.224 |
| **4h** | +0.01R | [−0.04, +0.07] | +0.00R | [−0.06, +0.06] | +0.04R | 43% | 8.027 |

**Veredito: NÃO PASSA nos dois.**
- **No diário o líquido é positivo, mas é beta, e a entrada atrapalha:** 3/4 dos trades são compras em moeda em alta, e uma compra num dia qualquer perto dele, com o mesmo risco, rende **mais** (+0.32R). O excesso negativo com IC < 0 diz que entrar no rompimento da barra elefante é pior que entrar ao acaso: compra-se o candle esticado. O stop médio de 28% (a mínima da barra) também torna o trade inviável na prática.
- **No 4h, zero** em tudo, todos os anos.
- São **16 setups de gráfico** testados.

## 66 e 67. Ponto Contínuo e rompimento da nuvem do Ichimoku — 13/10/2026

Script: `monitor/replay_pc_ichimoku.py` · log: `claude/pc_ichimoku.log`. Últimos dois da fila combinada no 63–64. Ressalva fixada antes: são parentes do Landry/9.1 e do Turtle, que deram zero. Tentativa única cada, régua idêntica ao 65 (entrada por stop no rompimento do candle do sinal, alvo 2R, saída em 10 candles).
- **66, Ponto Contínuo:** MM21 subindo, o candle toca a média (mínima ≤ MM21) e fecha acima dela. Stop na mínima do candle. Venda no espelho.
- **67, Ichimoku (9/26/52):** o fechamento cruza para cima do topo da nuvem, com Tenkan > Kijun e Chikou acima do preço de 26 candles antes. Stop na Kijun. Venda no espelho.

| Célula | R líquido | IC97.5 | Excesso | IC97.5 | R bruto | Acerto | n |
|---|---|---|---|---|---|---|---|
| **Ponto Contínuo 1d** | +0.04R | [−0.03, +0.11] | −0.02R | [−0.09, +0.04] | +0.08R | 41% | 5.918 |
| **Ponto Contínuo 4h** | −0.03R | [−0.06, −0.00] | +0.03R | [+0.00, +0.06] | +0.04R | 39% | 41.013 |
| **Ichimoku 1d** | +0.07R | [−0.03, +0.17] | −0.04R | [−0.14, +0.05] | +0.09R | 47% | 1.355 |
| **Ichimoku 4h** | −0.05R | [−0.09, −0.02] | +0.00R | [−0.04, +0.04] | +0.00R | 41% | 10.188 |

**Veredito: NÃO PASSA nos quatro.** Mesmo quadro dos parentes:
- **No diário**, o líquido levemente positivo é beta: o excesso sobre uma entrada ao acaso com o mesmo risco é zero ou negativo. O stop do Ichimoku na Kijun fica em 24% em média.
- **No 4h**, o bruto mal passa de zero e o custo deixa o líquido negativo. O excesso de +0.03R do Ponto Contínuo, com 41 mil trades, é real e irrelevante (~0.1% por trade).
- **A fila combinada terminou: são 18 setups de gráfico testados** (estudos 1–13, 22, 34, 57–59, 63–67), e nenhum tem resultado bruto que pague o custo. Os que ficam levemente positivos no diário são compras de tendência (beta), não timing.

## 68 e 69. Setups de fluxo de ordens: absorção e divergência de delta acumulado — 13/10/2026

Script: `monitor/replay_fluxo_setups.py` · log: `claude/fluxo_setups.log`. Pedido do Gabriel: seguir buscando candidatos para o papel. Os dois setups vêm da leitura de fluxo (order flow) usada por traders de futuros, e é o primeiro uso do volume de compra agressiva (taker) do perpétuo **em formato de setup** (o 55 usou o mesmo dado para comparar spot e perp). Tentativa única cada, régua idêntica ao 63–67. Delta do candle = (compra agressiva − venda agressiva) / volume.
- **68, absorção:** delta do candle com z-score ≤ −2 contra os 50 anteriores (venda agressiva anormal), mas o candle fecha em alta e na metade de cima. Compra stop na máxima, stop na mínima. Venda no espelho.
- **69, divergência de CVD:** máxima de 20 candles com CVD da janela negativo (alta sem compra agressiva). Venda stop na mínima, stop na máxima. Compra no espelho.

| Célula | R líquido | IC97.5 | Excesso | IC97.5 | R bruto | n |
|---|---|---|---|---|---|---|
| **Absorção 1d** | −0.07R | [−0.28, +0.15] | −0.14R | [−0.37, +0.11] | −0.03R | 363 |
| **Absorção 4h** | −0.17R | [−0.24, −0.10] | −0.05R | [−0.12, +0.02] | −0.06R | 2.386 |
| **CVD 1d** | −0.07R | [−0.19, +0.05] | +0.12R | [+0.02, +0.23] | −0.07R | 2.981 |
| **CVD 4h** | −0.10R | [−0.14, −0.05] | −0.03R | [−0.07, +0.02] | −0.05R | 17.680 |
| CVD ajustado (69b) 1d | −0.06R | [−0.19, +0.07] | +0.14R | [+0.01, +0.26] | −0.05R | 1.988 |
| CVD ajustado (69b) 4h | −0.06R | [−0.11, −0.01] | +0.04R | [−0.00, +0.09] | −0.01R | 12.798 |

**Veredito: NÃO PASSA em todas as células.**
- **Absorção:** bruto negativo nos dois tempos gráficos e em quase todos os anos. Venda agressiva anormal num candle de alta não marca fundo.
- **Viés de medida encontrado no 69:** o delta do perpétuo é negativo em média (−1% a −4%, pior nas altcoins). Por isso o CVD da janela quase sempre fica negativo, e o 69 virou "vender toda máxima de 20 candles" (95% vendas). O **69b** (rodada única, depois do resultado) desconta o delta médio dos 100 candles anteriores. Equilibra os lados, mas o bruto continua ≤ 0. O excesso positivo do diário vem de o placebo com o mesmo stop de ~12% perder mais, não de o sinal ganhar.
- **Lição para quem usar o delta de novo:** normalizar pelo próprio histórico; o sinal cru carrega o viés vendedor do perpétuo.
- **Funil para o papel** (proposto nesta rodada, descritivo: R bruto > 0, excesso com IC95 > 0, n ≥ 200): nenhuma célula entra.

## 70 e 71. Proporção de comprados e vendidos da Binance: top traders contra o varejo e varejo extremo — 13/10/2026

Script: `monitor/replay_ls_ratio.py` · log: `claude/ls_ratio.log` · dados: `monitor/baixar_metrics.py` → `monitor/cache_metrics/` (metrics diários da Binance Vision, 5 min, último registro de cada hora; 147.582 dias-símbolo, ~2h20 de download). Dado nunca usado no projeto: a API só guarda 30 dias, mas a Binance Vision tem o arquivo desde 2020-09. **Na prática, as proporções de contas só aparecem preenchidas a partir de 2022, e as dos top traders a partir de 2023** (os anos anteriores têm poucas dezenas de sinais; antes disso o arquivo só traz open interest). Regras congeladas antes de olhar os dados, tentativa única cada, régua idêntica ao 63–69.
- **70, top traders contra o varejo:** X = ln(posições dos top traders) − ln(contas). Compra se o z-score contra os 30 dias anteriores ≥ +2; venda se ≤ −2.
- **71, varejo extremo, contrário:** X = ln(contas). Venda se z ≥ +2; compra se z ≤ −2.

| Célula | R líquido | IC97.5 | Excesso | IC97.5 | R bruto | n |
|---|---|---|---|---|---|---|
| **70 1d** | −0.03R | [−0.11, +0.06] | −0.09R | [−0.17, −0.01] | +0.00R | 2.253 |
| **70 4h** | −0.08R | [−0.12, −0.04] | −0.02R | [−0.06, +0.02] | −0.00R | 7.604 |
| **71 1d** | +0.03R | [−0.06, +0.11] | −0.02R | [−0.10, +0.07] | +0.05R | 2.634 |
| **71 4h** | −0.06R | [−0.10, −0.02] | +0.02R | [−0.03, +0.06] | +0.01R | 8.604 |

**Veredito: NÃO PASSA nos quatro; o funil também não aceita nenhuma célula.**
- **Seguir os top traders contra o varejo não dá nada:** bruto zero nos dois tempos gráficos. No diário, o excesso é até negativo: o candle em que os grandes divergem do varejo é pior que uma entrada ao acaso.
- **Apostar contra o varejo lotado também não:** bruto de +0.05R no diário, que o custo come, e a 2ª metade em zero.
- **A proporção de comprados e vendidos não carrega informação de direção** que sobreviva a 10 candles. É o mesmo quadro de funding, prêmio e open interest (27, 31, 36): o posicionamento é público e já está no preço.
- O cache fica disponível (`cache_metrics/`, no `.gitignore`) para hipóteses futuras sobre posicionamento ou open interest de 5 min.

## 72 e 73. Números redondos: cruzamento a favor e rejeição no primeiro toque — 19/10/2026

Script: `monitor/replay_numero_redondo.py` · log: `claude/numero_redondo.log`. Pedido do Gabriel: seguir buscando setups. Mecanismo de Osler (2003, câmbio): stops e take profits se acumulam em números redondos. O take profit faz o preço voltar no toque, e os stops disparados aceleram o cruzamento. Primeiro setup do projeto que olha o **nível de preço em si**, não o formato do candle. Número redondo = múltiplo de 5×10^(k−1), com k = ordem de grandeza da abertura (BTC 70k/100k, SOL 150/200, DOGE 0.15/0.20). Régua idêntica ao 63–71, tentativa única cada.
- **72, cruzamento:** o candle abre de um lado do nível e fecha do outro. Entrada stop no extremo a favor, stop no outro extremo.
- **73, rejeição:** o candle toca o nível e fecha de volta do mesmo lado em que abriu. Entrada contra o toque.

| Célula | R líquido | IC97.5 | Excesso | IC97.5 | R bruto | n |
|---|---|---|---|---|---|---|
| **72 1d** | −0.01R | [−0.06, +0.05] | −0.07R | [−0.12, −0.02] | +0.02R | 11.506 |
| **72 4h** | −0.05R | [−0.07, −0.03] | −0.02R | [−0.05, +0.00] | −0.00R | 38.676 |
| **73 1d** | −0.00R | [−0.05, +0.05] | +0.01R | [−0.04, +0.05] | +0.03R | 10.718 |
| **73 4h** | −0.09R | [−0.11, −0.06] | −0.02R | [−0.04, +0.00] | −0.03R | 36.447 |

**Veredito: NÃO PASSA nas quatro células; o funil também não aceita nenhuma.** Com n de 10 a 38 mil, o bruto fica entre −0.03R e +0.03R, e a 2ª metade é negativa nos dois tempos gráficos. No diário, cruzar o número é até pior que entrar ao acaso (excesso −0.07R). Se o acúmulo de ordens existe em cripto, o efeito é pequeno demais para candles de 4h e 1d.

## 74 e 75. Rompimento do 46 com open interest subindo (a favor) e caindo (contra) — 19/10/2026

Script: `monitor/replay_oi_46.py` · log: `claude/oi_46.log`. Mecanismo: um rompimento feito por posição nova (open interest subindo) tem combustível; um feito por recompra de vendidos (open interest caindo) se esgota. Primeiro uso do open interest de 5 min (`cache_metrics/`) como filtro de setup. Sinais do 46 (top 20, 4h), 2020-10 a 2026-09. Contratos = valor do open interest no fim da barra / fechamento. Critério do 62 (IC95), tentativa única. **Ressalva fixa:** os sinais do 46 já foram usados no 45, 46, 61 e 62.
- **74:** open interest subiu na barra do rompimento. Trade do 62: entrada na abertura seguinte, stop no nível rompido, 48h.
- **75:** open interest caiu. Entra **contra** o rompimento, com stop no extremo da barra e saída em 48h.

5.024 sinais no período: 1.188 sem open interest (quase todos em 2020–21), 2.572 com open interest subindo e 1.264 caindo (mediana de +1.9%).

| Estudo | R líquido | IC95 | Excesso | IC95 | R bruto | n |
|---|---|---|---|---|---|---|
| **74 subindo, a favor** | −0.06R | [−0.24, +0.14] | −0.08R | [−0.27, +0.12] | +0.10R | 1.965 |
| **75 caindo, contra** | −0.35R | [−0.58, −0.06] | −0.11R | [−0.34, +0.18] | −0.14R | 1.264 |

**Veredito: NÃO PASSA nos dois.**
- **74:** bruto de +0.10R (+0.22% por trade), mas o custo leva o líquido para baixo de zero e o excesso é negativo. A 1ª metade dá −0.13R. Com acerto de 21% e 75% dos trades stopados, é a cauda gorda de sempre do 46, sem melhora visível pelo open interest.
- **75:** operar contra o rompimento sem combustível perde com confiança (IC inteiro negativo). O rompimento com open interest caindo não reverte; só não é melhor que o outro.
- Mesmo quadro do 27, 31 e 70–71: **o posicionamento (funding, open interest, proporção de comprados) não carrega direção** que sobreviva ao custo.

## 76. Auditoria: por que o papel do 46 divergiu do backtest — 30/10/2026

Descritivo, sem critério de passar. Script de captura dos trades do backtest na pasta temporária da sessão (chama `replay_continuacao_top20.py` sem alterá-lo). O Gabriel encerrou o papel do 46 em 30/10/2026 (commit `c1db9d1`): 33 de 300 trades, 1 positivo, -9.12% líquido por trade; stop no nível -1.11R; subconjunto NR7 -1.03R (10 trades, 0 positivos).
- **Reprodução:** o backtest refeito dá +0.755% líquido, IC95 [-0.033, +1.602], n = 3253, idêntico ao estudo 46.
- **Sem comparação sinal a sinal:** o backtest termina em 29/09/2026 (atraso do data.binance.vision) e o papel começa em 06/10. Nenhum dos 48 sinais do papel existe no backtest.
- **Poucos dias independentes:** os 33 trades fechados vêm de 12 dias de entrada; 17 são do dia 08/10 (vendas abertas juntas numa alta do mercado, todas negativas, média ~-7%).
- **Cauda:** BTW (-47.4%) e Q (-65.2%), moedas pequenas que entraram no top 20 do dia. Sem os dois, a média é -6.07% (mediana -4.81%). O backtest tem perdas ainda piores (até -152%).
- **Lados:** compras -14.5% (9), vendas -7.1% (24). No backtest, compras +1.36% e vendas -0.55%.
- **Quão raro:** com os 33 trades como independentes, P(média <= -9.12%) = 0.02%; sorteando 12 dias de sinal do backtest, 0.4%. Em janelas de 33 trades consecutivos do backtest, 0.1% têm média <= -9.12% (a pior é -9.5%).
- **Execução:** nada indica bug. A diferença entre o preço da regra e o alcançável foi de 0.5 a 1.5 ponto nos casos olhados (BTW maior, por baixa liquidez).
- **Leitura:** com 12 dias, o papel sozinho não prova nada. Junto de um backtest que já falhava por um fio (IC cruzando zero) e de 2024 negativo (-0.45%), a explicação mais plausível é que o edge era frágil e vinha de 2021 e das compras. O encerramento está apoiado.

## 77 e 78. PRÉ-REGISTRO (30/10/2026, antes de qualquer conta): momentum da abertura dos EUA e prêmio da Coinbase

Pedido do Gabriel: mais estudos de setups cripto ativos, com mecanismo próprio e dado ainda não usado. **Nada abaixo foi calculado.** Tentativa única cada: se falhar, não há variante (janela, limiar, ativo ou horário diferentes só como estudo novo, pré-registrado à parte). Régua do 63–75: custo 0.18% ida e volta mais funding real, bootstrap por semana de entrada, IC95. Ressalva fixa: depois de 75 estudos sem aprovação, a probabilidade a priori de passar é baixa; o objetivo é fechar a hipótese com rigor.

**77. Momentum da primeira meia hora da sessão dos EUA (BTC e ETH, perpétuo).**
- **Mecanismo:** o fluxo institucional na abertura da bolsa americana continua nas horas seguintes (efeito de momentum intradiário em índices de ações).
- **Dado:** candles de 1 minuto do perpétuo USDT-M de BTC e ETH, `monitor/cache_1m/` (2019-12 a 2026-09).
- **Sinal:** `r` = fechamento das 10:00 em Nova York ÷ abertura das 09:30 em Nova York - 1 (horário de Nova York com horário de verão). Só dias úteis. Opera só quando `|r|` >= mediana dos `|r|` dos 90 dias úteis anteriores (ponto no tempo).
- **Trade:** entrada na abertura do minuto seguinte às 10:00 de NY, na direção de `r`; saída na abertura do minuto das 16:00 de NY (6 horas). Um trade por dia por ativo. Sem stop.
- **Janelas:** amostra A de 2020-01-01 a 2023-12-31; amostra B de 2024-01-01 a 2026-09-30.
- **Passa se (todos juntos):** (a) líquido médio > 0 com IC95 inteiro > 0 na amostra toda; (b) líquido médio > 0 em A e em B; (c) líquido médio > 0 em BTC e em ETH; (d) pelo menos 600 trades por ativo.
- **Não passa:** qualquer um falhar. Sem retestes.

**78. Prêmio da Coinbase sobre a Binance (BTC e ETH, horário).**
- **Mecanismo:** pressão de compra de investidores dos EUA aparece primeiro como prêmio da Coinbase (USD) sobre a Binance (USDT) e antecede o movimento do preço global.
- **Dado:** candles de 1h da Coinbase (`api.exchange.coinbase.com`, BTC-USD e ETH-USD, 2020-01 a 2026-09; rota pública testada em 30/10/2026) e candles de 1h do spot BTCUSDT/ETHUSDT da Binance (data.binance.vision, mesmo carregador dos outros estudos). O perpétuo é a ferramenta de execução (cache do estudo 46).
- **Sinal:** `prem` = fechamento da Coinbase ÷ fechamento da Binance spot - 1, por hora. Como o par USDT/USD embute um nível lento, usa-se o desvio: `z = (prem - mediana das 168 horas anteriores) / (1.4826 × MAD das 168 horas anteriores)`, só com dados anteriores à hora.
- **Trade:** compra se `z` >= 2 e venda se `z` <= -2, na abertura da hora seguinte; saída 4 horas depois. Um trade por vez por ativo. Sem stop.
- **Janelas:** as mesmas do 77.
- **Passa se (todos juntos):** (a) líquido médio > 0 com IC95 inteiro > 0 na amostra toda; (b) líquido médio > 0 em A e em B; (c) líquido médio > 0 em BTC e em ETH; (d) pelo menos 400 trades por ativo; (e) o líquido do lado comprado e o do lado vendido não são ambos <= 0.
- **Não passa:** qualquer um falhar.

**Resultado do 77 (30/10/2026): NÃO PASSA.** Script `monitor/replay_momentum_ny.py` · log `claude/momentum_ny.log`. Regra rodada exatamente como pré-registrada, tentativa única.
- **BTC:** n = 831, líquido -0.086% (IC95 [-0.230, +0.055]), bruto +0.094%. **ETH:** n = 832, líquido -0.088% (IC95 [-0.256, +0.080]), bruto +0.093%.
- **Amostra toda:** n = 1663, líquido -0.087%, IC95 [-0.236, +0.057]. Amostra A (2020-23) -0.116%, amostra B (2024-26) -0.050%.
- **Leitura:** há um bruto positivo e consistente (+0.09% em ambos os ativos), mas é metade do custo de 0.18%. O sinal da meia hora carrega algo, só que pequeno demais para pagar o custo: mesmo quadro do 56 (embalo pós-dado macro, bruto +0.09R). Falham o IC e o critério de líquido positivo em A e B. Encerrado, sem variantes.

**Ordem de execução:** 77 primeiro (dado já na máquina), depois 78 (precisa baixar a Coinbase, ~180 chamadas). Cada resultado entra aqui com o veredito e o commit.

**Resultado do 78 (30/10/2026): NÃO PASSA.** Script `monitor/replay_premio_coinbase.py` · log `claude/premio_coinbase.log` · cache da Coinbase em `monitor/cache_coinbase/` (no `.gitignore`; 59.865 horas por ativo, cobertura completa). Regra rodada como pré-registrada, tentativa única.
- **BTC:** n = 3244, líquido -0.092%, IC95 [-0.147, -0.033], bruto +0.088%. **ETH:** n = 3182, líquido -0.051%, IC95 [-0.122, +0.028], bruto +0.130%.
- **Amostra toda:** n = 6426, líquido -0.072%, IC95 [-0.128, -0.010] (inteiro **negativo**). Amostra A (2020-23) -0.034%, B (2024-26) -0.123%. Compras -0.040%, vendas -0.098%.
- **Leitura:** o desvio do prêmio da Coinbase tem um bruto positivo pequeno (+0.09% a +0.13% em 4h), abaixo do custo de 0.18%, e a segunda metade é pior que a primeira. Mesmo quadro do 77 e do 56: há informação, mas o custo a come. Encerrado, sem variantes.

**Rodada de 30/10/2026 (76–78):** a auditoria do 46 não achou erro de método, e os dois setups novos (momentum da abertura dos EUA e prêmio da Coinbase) têm bruto positivo de ~0.09%, metade do custo. Total: 78 estudos, nenhum aprovado.

## 79. PRÉ-REGISTRO (30/10/2026, antes de qualquer conta): venda de pump parabólico em altcoins, com stop

Pedido do Gabriel depois dos 77 e 78. Motivo: nos majors com horizonte curto o bruto fica em ~+0.1%, metade do custo; este setup procura um movimento grande por trade. **Nada abaixo foi calculado.** Tentativa única: se falhar, não há variante.
- **Mecanismo:** uma alta de 50% ou mais em 24h com volume extremo costuma esgotar (compradores atrasados, pump organizado). Contrário do 45/46, que testou continuação só nas 20 maiores.
- **Universo:** todos os perpétuos USDT-M de cripto da Binance (`simbolos()` do estudo 46, inclusive os deslistados depois), candles de 1h do data.binance.vision, de 2020-01-01 a 2026-09-30.
- **Sinal (fecho da barra de 1h aberta em `t`):** (i) fechamento em `t` ÷ fechamento 24 barras antes - 1 >= +50%; (ii) volume em dólar das últimas 24 barras (volume × fechamento) >= 3× a média diária dos 30 dias anteriores a essas 24 horas; (iii) volume em dólar das últimas 24 barras >= US$ 5 milhões (para ser operável).
- **Trade:** venda na abertura da barra seguinte. **Stop:** a primeira barra cuja máxima toca +30% sobre a entrada fecha em max(preço do stop, abertura da barra) (o gap pior que o stop conta). **Saída por tempo:** abertura 72 horas depois da entrada. Um trade por símbolo por vez.
- **Custo:** 0.5% ida e volta (moedas pequenas, como no estudo 38) mais funding real (vendido recebe quando o funding é positivo). Medida em R = líquido ÷ 30.
- **Placebo (mesmo risco %, lição do 56):** para cada trade, a venda na mesma hora de até 30 outros símbolos do universo com volume em dólar de 24h >= US$ 5 milhões, sem exigir o sinal, com o mesmo stop de +30%, a mesma saída em 72 horas e o mesmo custo. Excesso = líquido do trade - média do placebo.
- **Janelas:** A de 2020-01-01 a 2023-12-31, B de 2024-01-01 a 2026-09-30.
- **Passa se (todos juntos):** (a) líquido médio > 0 com IC95 inteiro > 0 (bootstrap por semana de entrada); (b) excesso médio > 0 com IC95 inteiro > 0; (c) líquido médio > 0 em A e em B; (d) pelo menos 150 trades; (e) líquido médio > 0 mesmo sem os 3 melhores trades.
- **Descritivo, não decide:** fração stopada, perda média dos stopados, perda máxima (gap), resultado por ano.
- **Não passa:** qualquer critério falhar. Ressalva fixa: moedas pequenas têm spread e profundidade piores que o custo assumido, e os squeezes do estudo 37 (até -233%) são exatamente a cauda que este stop tenta limitar.

**Resultado do 79 (30/10/2026): NÃO PASSA.** Script `monitor/replay_pump_short.py` · log `claude/pump_short.log`. Regra rodada como pré-registrada, tentativa única (carga de dados de 679 símbolos: 75 min).
- **1458 trades.** Líquido médio **-0.695%**, IC95 [-2.103, +0.775]; excesso sobre o placebo **+0.257%**, IC95 [-1.082, +1.652]. R médio -0.023R.
- **Bruto +0.95%, placebo -0.95%:** vender qualquer altcoin líquida nas mesmas horas, com o mesmo stop, perde ~1% em 72 h; o pump perde menos, mas não o bastante para pagar os 0.5% de custo.
- **Períodos:** A (2020-23) +0.18% (n = 315), B (2024-26) **-0.94%** (n = 1143). Por ano: 2021 -0.82%, 2022 +1.02%, 2023 +1.81%, 2024 -1.01%, 2025 -1.24%, 2026 -0.67%. O setup é mais frequente no período recente e pior nele.
- **Cauda:** 36% stopados (perda média -31.2%), pior trade -50.7% (gap limitado), melhor +93.9%. Sem os 3 melhores: -0.885%.
- **Leitura:** o stop de +30% limitou a cauda (o -233% do estudo 37 não se repetiu), mas o ganho médio do pump que esgota (+0.95% bruto) não paga custo e stops. Falham os critérios (a), (b) e (c). Encerrado, sem variantes.

**Total da rodada de 30/10/2026 (76–79):** 79 estudos, nenhum aprovado. O quadro é o mesmo de 27, 31, 56 e 77–78: há informação, mas pequena demais para o custo.

## 80 a 84. Pré-registro (12/11/2026, antes de qualquer conta) e resultado: 9.2, 9.3, 9.4, rompimento de volatilidade e Bollinger "fechou fora, fechou dentro"

Script: `monitor/replay_lw_bollinger.py` · log: `claude/lw_bollinger.log`. Pedido do Gabriel: mais setups da família do 9.1. Ressalva fixada antes: são parentes do 9.1, do Ponto Contínuo, do NR7 e da divergência de IFR, que deram bruto perto de zero, e os dados já foram muito reusados. Tentativa única cada, régua idêntica ao 59 e ao 63–67: top 50 de volume do dia, 2020-01 a 2026-09, 1d e 4h, custo de 0.18% + funding, placebo com o mesmo risco %, IC 97.5%. Nos estudos 80–82 e 84, entrada por stop no rompimento do candle do sinal (válida só no candle seguinte), alvo 2R, saída em 10 candles. MME9 "subindo" = maior que a do candle anterior. Venda sempre no espelho.
- **80, 9.2:** MME9 subindo e o candle fecha abaixo da mínima do anterior. Stop na mínima do candle.
- **81, 9.3:** MME9 subindo e dois fechamentos seguidos abaixo do fechamento de referência (o de dois candles antes). Stop na menor mínima dos dois.
- **82, 9.4:** a MME9 vira para baixo, nenhum candle perde a mínima do candle que a virou, e a média vira para cima de novo. Stop na mínima do candle da virada para baixo.
- **83, rompimento de volatilidade (Larry Williams), k = 0.5:** compra stop em abertura + 0.5 × amplitude do candle anterior e venda stop no espelho (o primeiro tocado vale). Stop na abertura, alvo 2R, saída na abertura do candle seguinte. Como todo candle é sinal, o placebo é a entrada a mercado em candles ao acaso.
- **84, Bollinger (20, 2):** um fechamento abaixo da banda inferior seguido de um fechamento de volta para dentro. Stop na menor mínima dos dois.

**Critério (por célula, 1d e 4h):** n ≥ 200; R líquido com IC97.5 > 0; excesso sobre o placebo com IC97.5 > 0; R líquido > 0 nas duas metades.

### Resultado (12/11/2026)

| Célula | R líquido | IC97.5 | Excesso | IC97.5 | R bruto | Acerto | n |
|---|---|---|---|---|---|---|---|
| **9.2 1d** | −0.01R | [−0.14, +0.13] | −0.19R | [−0.33, −0.04] | +0.03R | 37% | 1.604 |
| **9.2 4h** | −0.13R | [−0.19, −0.06] | −0.06R | [−0.12, +0.01] | −0.04R | 34% | 10.265 |
| **9.3 1d** | +0.01R | [−0.07, +0.08] | −0.10R | [−0.18, −0.03] | +0.05R | 38% | 7.806 |
| **9.3 4h** | −0.10R | [−0.13, −0.07] | −0.03R | [−0.06, +0.01] | −0.01R | 35% | 53.251 |
| **9.4 1d** | +0.06R | [−0.03, +0.14] | −0.02R | [−0.10, +0.06] | +0.09R | 43% | 3.037 |
| **9.4 4h** | +0.00R | [−0.03, +0.03] | +0.05R | [+0.02, +0.08] | +0.06R | 41% | 20.734 |
| **Rompimento de volatilidade 1d** | −0.17R | [−0.19, −0.14] | −0.09R | [−0.12, −0.07] | −0.11R | 36% | 84.638 |
| **Rompimento de volatilidade 4h** | −0.74R | [−0.75, −0.73] | −0.53R | [−0.53, −0.52] | −0.58R | 16% | 503.082 |
| **Bollinger FFFD 1d** | −0.05R | [−0.14, +0.04] | +0.17R | [+0.08, +0.26] | −0.03R | 42% | 3.852 |
| **Bollinger FFFD 4h** | −0.07R | [−0.11, −0.04] | +0.02R | [−0.02, +0.06] | −0.02R | 40% | 25.744 |

**Veredito: NÃO PASSA nos dez.** Nenhuma célula tem R líquido com IC acima de zero.
- **9.2 e 9.3:** bruto em zero, e no diário perdem para a entrada ao acaso com o mesmo risco (excesso com IC negativo). Comprar o recuo dentro da MME9 subindo é pior do que entrar em qualquer candle.
- **9.4:** o melhor dos cinco. No 4h o excesso é real (+0.05R, 20 mil trades), mas é do tamanho do custo e o líquido fica em zero. Mesmo quadro do Ponto Contínuo 4h (estudo 66): real e irrelevante. No diário, +0.06R com IC cruzando zero, excesso nulo e 2ª metade em +0.01R.
- **Bollinger FFFD:** bruto negativo nas duas células. O excesso de +0.17R no diário não é vantagem: o stop médio é de 17% e o placebo com esse risco perde mais (mesmo efeito da divergência de IFR no estudo 63).
- **Rompimento de volatilidade:** os números pré-registrados estão pessimistas por um viés de execução. Com o stop na abertura do candle, a regra conservadora da régua (toque no stop na hora da entrada = stop) estopa quase toda entrada feita na primeira hora (acerto de 16% no 4h). Sensibilidade acrescentada depois do resultado, só descritiva (`--vol-otimista`, log `claude/lw_bollinger_vol_otimista.log`): com o stop valendo só a partir da hora seguinte, que é o limite oposto, o 1d dá líquido −0.04R [−0.06, −0.01] com bruto +0.03R, e o 4h dá −0.14R [−0.15, −0.12] com bruto +0.02R. **Nem o limite otimista paga o custo**; o veredito não depende do viés.
- **São 23 setups de gráfico testados, nenhum com bruto que pague o custo.** A família 9.x de Larry Williams está fechada (9.1, 9.2, 9.3, 9.4). Não variar parâmetros (k do rompimento, período das bandas, média) sobre estes dados.

## 85 e 86. Pré-registro (13/11/2026, antes de qualquer preço) e resultado: suspensão de depósito/saque na Upbit e remoção de pares à vista na Binance — NÃO PASSA nos dois

Script: `monitor/replay_suspensao_pares.py` · log: `claude/suspensao_pares.log`. Pedido do Gabriel: seguir buscando, fora da família de setups de candle (esgotada no 80–84). Os dois são eventos com data e hora, em dado ainda não usado. A regra de operação é a do papel da Monitoring Tag (estudo 38) e da réplica 39: entrada 60 min depois do aviso, saída 24h depois do aviso, sem stop, custo de 0.5% + funding, excesso sobre o BTC nos mesmos minutos, bootstrap por aviso. Tentativa única cada.
- **85, suspensão na Upbit (compra):** com a carteira travada, a arbitragem fecha e o varejo coreano puxa o preço ("bombeamento de cercado"); a pergunta é se o perpétuo da Binance acompanha. Evento = cada token de um aviso de suspensão de depósito/saque (feed `wallet` da Upbit, horário da primeira publicação). Fora: token com alerta/fim de suporte da Upbit ou anúncio da Binance colado (−2 a +1 dia) e repetição do mesmo token em menos de 14 dias.
- **86, remoção de pares na Binance (venda):** a Binance remove pares de pouca liquidez; para o token-base seria um aviso antecipado de fraqueza. Evento = token-base de par removido com cotação em BTC, ETH ou BNB (pares em stablecoin ou moeda fiduciária refletem a cotação e ficam de fora). Fora: anúncio de Monitoring Tag ou deslistagem colado e repetição em menos de 30 dias.

**Critério (por estudo):** líquido E excesso com IC95 inteiro acima de zero; menos de 15 avisos com trade = sem amostra. Descritivos que não decidem: entrada com 2 min, placebo 30 dias antes, movimento entre o aviso e a entrada, saída em 7 dias, só 2025–26.

### Resultado (13/11/2026)

Pré-registro no commit `c064114d`, antes dos preços. Rodada única, 5890 s.

| Estudo | Trades (avisos) | Bruto | Líquido (decide) | Excesso sobre o BTC (decide) | Placebo −30d | Veredito |
|---|---|---|---|---|---|---|
| 85 Upbit, comprado | 657 (636) | +0.13% [−0.38, +0.69] | −0.31% [−0.83, +0.25] | +0.06% [−0.38, +0.57] | −0.27% [−0.64, +0.11] | NÃO PASSA |
| 86 pares, vendido | 436 (135) | +0.70% [−0.16, +1.61] | +0.17% [−0.68, +1.08] | +0.55% [+0.05, +1.09] | +0.33% [−0.17, +0.80] | NÃO PASSA |

Universo: 1009 eventos na Upbit (325 sem perpétuo na Binance, 27 sem volume ou recém-listados) e 607 na Binance (153 sem perpétuo, 18 sem volume).

- **85:** não há efeito no perpétuo. Bruto de +0.13% com 657 trades, mediana negativa, acerto de 283/657. O preço anda +0.38% [+0.23, +0.54] entre o aviso e a entrada, e depois nada; entrar com 2 min dá o mesmo zero. Em 7 dias o excesso é −0.92%. O "bombeamento de cercado", se existe, fica no preço em won da Upbit e não chega à Binance.
- **86:** o excesso passa (+0.55%, IC > 0, igual em 2025–26 e com entrada em 2 min), mas o líquido não: o efeito é do tamanho do custo de 0.5%. O placebo de 30 dias antes dá +0.33% com IC encostado em zero, então parte do excesso é característica permanente desses tokens (moedas fracas que perdem para o BTC em qualquer dia), não do aviso.
- **Descritivo do 86 em 7 dias:** excesso de +2.11% [+0.70, +3.50], mediana +3.26%. É o número mais interessante da rodada, mas **não decide e não autoriza estudo novo sobre estes eventos**: a saída em 7 dias não era a regra, o placebo de 7 dias não foi medido (o de 24h já mostra viés), e é uma venda de moeda fraca contra o BTC, que é perna de long-short e paga funding. Só valeria como hipótese em avisos futuros, com regra fixada antes.
- Com estes dois, a família "anúncios de corretora" fica com oito estudos (28, 29, 37 a 41, 85, 86); só a Monitoring Tag segue no papel.

## 87. Pré-registro (13/11/2026, antes de qualquer preço) e resultado: BNB depois do anúncio de Launchpool — **PASSA**, com fragilidade

Script: `monitor/replay_launchpool.py` · log: `claude/launchpool.log`. Pedido do Gabriel: seguir buscando. O BNB nunca foi usado como ativo de evento. Tentativa única.
- **Hipótese:** para "farmar" o token novo é preciso travar BNB; o anúncio cria demanda de compra até o farming começar. Fluxo forçado, comprador.
- **Eventos:** avisos "Introducing ... Launchpool" do feed já em cache; o início do farming vem da frase "farming starting from" do corpo do aviso. Fora: os 3 de Megadrop (sem farming), aviso no mesmo minuto de outro (1) e menos de 60 min entre a entrada e o farming. Contagem antes dos preços: **63 eventos** (2020: 6, 2021: 14, 2022: 3, 2023: 10, 2024: 21, 2025: 8, 2026: 1); mediana de 15 h entre a entrada e o farming (mínimo 7 h, máximo 248 h).
- **Operação:** comprado em BNBUSDT perpétuo, entrada 60 min depois do aviso, saída no início do farming, sem stop. Custo de 0.5% + funding real; excesso sobre o BTC nos mesmos minutos; bootstrap por evento.
- **Critério:** líquido E excesso com IC95 inteiro acima de zero; menos de 15 eventos = sem amostra.
- **Descritivos que não decidem:** entrada com 2 min; movimento entre o aviso e a entrada; placebo 30 dias antes; líquido com custo de 0.18%; saída 24h depois do aviso; saída no fim do farming; só 2024–26.

### Resultado (13/11/2026)

Pré-registro no commit `d727ee4a`, antes dos preços. Rodada única, 63 trades, 368 s.

| Medida | Média | IC95 | Mediana |
|---|---|---|---|
| **Líquido (decide)** | **+1.23%** | **[+0.30, +2.22]** | +0.22% |
| **Excesso sobre o BTC (decide)** | **+1.31%** | **[+0.44, +2.25]** | +0.85% |
| Bruto | +1.73% | [+0.80, +2.72] | +0.77% |
| Líquido com entrada em 2 min | +1.24% | [+0.20, +2.39] | +0.48% |
| Movimento entre o aviso e a entrada | +0.97% | [+0.54, +1.43] | +0.59% |
| Placebo −30d, excesso | −0.01% | [−0.66, +0.76] | −0.51% |
| Excesso, saída 24h depois do aviso | +0.95% | [−0.29, +2.48] | +0.48% |
| Excesso, saída no fim do farming | +6.51% | [−2.88, +21.04] | −1.39% |
| Líquido, só 2024–26 (n=30) | +1.34% | [+0.00, +2.94] | +0.38% |

**DECISÃO: PASSA** no critério pré-registrado. É a primeira regra direcional do projeto a passar. Líquido positivo em 34 de 63.

O que sustenta: o placebo dá zero; o efeito não é corrida de robô (entrar com 2 min ou com 60 min dá o mesmo, apesar de o BNB já subir +0.97% na primeira hora); as duas metades são positivas (líquido +0.80% e +1.64%).

**Fragilidades** (robustez descritiva feita depois do resultado, `monitor/replay_launchpool_robustez.py`, log `claude/launchpool_robustez.log`; não decide):
- **Cauda:** os 5 maiores trades somam +54.3% dos +77.2% do total (AI, ETHFI, AEVO, HMSTR, ALICE). Sem os 3 maiores o líquido cai para +0.66% [−0.07, +1.39]; sem os 5, +0.39% [−0.27, +1.03]. A mediana do líquido é só +0.22%. Lembrete do estudo 37: com cauda pesada o IC do bootstrap é otimista.
- **O efeito está nos eventos de espera longa:** com mais de 24 h entre a entrada e o farming (n=11) o líquido é +4.61% [+1.34, +8.12]; com até 24 h (n=52), +0.51% [−0.23, +1.27]. O HMSTR (248 h, líquido +9.56%, excesso −0.58%) é quase todo beta.
- **Pode ter acabado:** em 2025–26 (n=9) o líquido é +0.27% [−0.50, +1.19] e o excesso +0.24%. E a Binance quase parou de fazer Launchpool: 8 em 2025, 1 em 2026 (o programa foi trocado pelo HODLer Airdrops, retroativo, que não cria compra de BNB).

**Leitura:** o mecanismo existiu e era operável com latência horária, sobretudo em 2021 e em dez/2023–mar/2024. Não variar a regra sobre estes 63 eventos (por exemplo, "só espera longa" seria escolha depois de ver o dado). O que resta é teste adiante em papel, sabendo que no ritmo atual (1 a 8 eventos por ano) a leitura leva anos.

**Em papel desde 13/11/2026** (decisão do Gabriel): `monitor/launchpool_paper.py` → `claude/launchpool-paper.md`, regra congelada no docstring, leitura com 20 anúncios fechados. A simulação de dois anúncios antigos reproduziu o estudo (ETHFI: líquido +15.50%, excesso +14.76%; OPN: +2.13% e −2.31%).

## 88 a 90. PRÉ-REGISTRO (13/11/2026, antes de qualquer conta): Holy Grail, Double 7s e TTM Squeeze

Script: `monitor/replay_classicos3.py` · log: `claude/classicos3.log`. Pedido do Gabriel: algo mais parecido com o 9.1. São os três clássicos que restavam da lista proposta em 12/11; com eles a lista de clássicos de gráfico fica fechada. Tentativa única cada, mesma régua do 80–84 (top 50 de volume do dia, inclusive deslistados, 2020-01 a 2026-09, 4h e 1d, custo 0.18% + funding, placebo com o mesmo risco %, IC 97.5%). Execução comum: compra stop na máxima do candle do sinal, válida no candle seguinte, stop na mínima do candle do sinal, alvo 2R, saída na abertura do 11º candle (espelho na venda). As saídas originais dos autores não são usadas.
- **88, Holy Grail (Raschke):** ADX(14) > 30, +DI > −DI, a mínima toca a MME20 depois de um candle inteiro acima dela. Venda no espelho.
- **89, Double 7s (Connors):** fechamento acima da média simples de 200 e o menor dos últimos 7 fechamentos. Venda no espelho (abaixo da média, maior dos 7). Para a média existir, o script carrega até 230 dias antes da entrada no top 50.
- **90, TTM Squeeze (Carter):** Bollinger (20, 2) dentro do Keltner (20, 1.5 ATR) no candle anterior e fora no atual; lado pelo sinal de fechamento − média de (ponto médio do canal de 20, MM20).

**Critério (por estudo e célula):** n ≥ 200; R líquido com IC97.5 > 0; excesso sobre o placebo com IC97.5 > 0; R líquido > 0 nas duas metades.

## Leitura conjunta

Mesma direção do achado da auditoria v6 sobre o checklist mecânico dos Setups A/B. Nenhum dos dez setups de vídeo tem edge mecânico demonstrável nesses 20 pares (o 9.1 também não, fora da amostra, nos 80 pares do estudo 6):
- **Regra do candle da entrada:** vale com a regra corrigida (reexecução acima). O mais perto de passar foi o 1-2-3 no diário, que não se confirmou nos 80 pares.
- **Custo:** todos pioram quanto menor o tempo gráfico, porque o custo em R cresce.
- **Sinal:** nos intraday, o resultado bruto fica em torno de zero; o sinal não carrega informação.
- **Acerto alto:** as taxas de acerto altas prometidas nos vídeos se reproduzem (1-2-3 não; IFR sim), mas vêm de ganhos pequenos e perdas grandes, e não de edge.

A única regularidade, o 9.1 no diário, vinha sobretudo de beta. Fora da amostra, nem o retorno absoluto se sustenta. Se existir algum timing, ele fica abaixo do que estes dados conseguem detectar (~1% por trade).

O acervo FMZ (estudos 23 e 24, 5.807 estratégias) não mudou o quadro:
- **Amostra sorteada:** 12 estratégias de indicador, nenhuma sobreviveu. Sete pareciam boas nos 20 majors e todas desabaram nos 368 pares.
- **Mecanismos distintos:** nenhum dos quatro passou.
- **O único operável** continua sendo carry sem previsão. O trimestral coin-M em BTC/ETH rendeu ~7%/ano em 2020–2026 e hoje trava ~3.5–4%/ano líquido.

Não reabrir esses testes sem uma regra nova pré-registrada. Variar parâmetro sobre estes mesmos dados até algo ficar positivo invalida o critério.

**Rodada de 04/10/2026 (estudos 27–36, evento, fluxo e calendário):** nenhum passou, e o quadro não mudou.
- **Funding, prêmio e open interest** (27, 31, 36) não preveem direção. O que parecia forte nos 20 majors sumiu nos 368 pares.
- **Eventos da Binance** (28–30):
  - Na listagem, o efeito acontece em menos de 2h.
  - Na deslistagem e no pós-listagem, há sinal de preço (o 30 passou no excesso), mas o custo de ficar vendido (funding e squeeze) consome o ganho.
- **Calendário e outros** (32, 33, 35): pré-FOMC sem poder e zero no período recente; lead-lag sem sinal em 1h; gap da CME com acerto alto e expectância negativa.
- **Tendência** fecha com o Turtle (34): quatro formas independentes, todas zero.

**Estudo 37 (05/10/2026, Monitoring Tag):** não passou e reúne duas das três causas recorrentes. O anúncio derruba o preço em −9% antes de qualquer entrada horária, e o que sobra depois é deriva de token fraco (o placebo dá o mesmo), engolida por squeeze no perpétuo.

## Setups A/B — encerrado em 25/09/2026

Não é setup de terceiro, mas o veredito fica registrado aqui junto dos outros.

| Fonte | n | Média | IC 95% |
|---|---|---|---|
| Diário (meta dos 30, `conta_para_validacao = 1`) | 34 | −0.13R | [−0.62, +0.44] |
| Replay de 300 dias, MIN_RR = 2.0 (auditoria v6) | 534 | −0.15R | [−0.28, −0.00] |

**Veredito: NÃO PASSA.**
- O diário ao vivo reproduz o replay. O IC do diário é largo e cruza zero: 30 trades nunca teriam poder para mostrar edge (±0.5R de largura). O que decide é o replay, com o IC inteiramente negativo.
- O n efetivo do diário é menor que 34: há lotes disparados juntos (BTC/ETH/XRP em 07/09, BTC+ETH e SOL+LINK em 15/09, BTC+LINK em 16/09).
- Só 3 dos 34 são Setup A. Não há leitura separada dele.
- O filtro humano (checks de correlação, regime e qualidade) nunca foi preenchido nos 34 trades, então não foi testado. O Gabriel decidiu não testá-lo: o objetivo do projeto é uma regra 100% mecânica.

**O que muda no código:** `SETUP_AB_ENCERRADO = True` em `fetch_and_check.py`. Toda confirmação continua indo para `sinais_mecanicos`, com o desfecho mecânico medido como antes (calibração). A que passa no R:R deixa de virar candidato no diário e não gera push. Os 13 candidatos pendentes (17/09 a 24/09) foram marcados como descartados em `sinais.md`.

## Estudo 88 (24/11/2026) — etapas de airdrop, venda de D−7 a D0 — NÃO PASSA

`token-unlocks/estudo_airdrop.py`, pré-registrado: salto ≥ 1% da oferta com ≥ 50% na categoria `airdrop` da DefiLlama, perpétuo listado há ≥ 30 dias, regra única igual à do desbloqueio, critério IC95 > 0 no excesso e no absoluto (amostra toda, n pequeno demais para dev/teste). 44 eventos, 17 tokens.
- pre7 venda: excesso +2.50% IC95 [−1.62, +6.66]; absoluto +3.14% [−1.08, +7.37]. Mesmo sinal do desbloqueio, sem poder.
- pre14 +1.42% / +5.72%; pos7 +0.60% / −0.66%; pos14 ≈ 0.
- Quase todos os airdrops acontecem no lançamento (sem perpétuo), daí o n baixo. Não somar com o desbloqueio: seria garimpo.

Estudo A (fim de unbonding de staking): não rodado. Não há série histórica pública de unbonding (Cosmos só expõe o estado atual; reconstruir exige nó de arquivo por altura de bloco).

## Estudo 89 (24/11/2026) — vender o perpétuo quando a Binance anuncia a retirada só do perpétuo — NÃO PASSA

`monitor/replay_delist_perp.py`, pré-registrado (mesma régua do 28): vende na 2ª hora cheia após o aviso, recompra 2h antes do fim do contrato; fora BUSD, COIN-M e tokens com retirada do spot a ±7 dias. 75 trades em 30 anúncios (2022–26).
- abs +6.73% IC95 [−2.72, +15.21]; excesso +6.49% [−2.46, +14.46]; placebo −30d +2.74% (n.s.); reação perdida até a entrada +6.2%.
- Saída 24h antes (descritivo): abs +5.80% [−1.14, +12.64], excesso +6.35% [+0.22, +12.23].
- Mediana +6.6%, 48/75 positivos, mas a cauda de squeeze decide: PUMPBTC −91%, 1000000BOB −89%, SRM −64%, XEM −59%; alta máxima contra a venda acima de 100% em 7 trades (ZKJ +217%, DAM +210%), ou seja, liquidação mesmo a 1x — o abs acima ainda é otimista.
- Mesmo filme do 28 e do 37: o trade típico ganha, os squeezes destroem. Não testar "com stop" ou "sem os squeezes" sobre estes 30 anúncios.

Estudo C (comprar antes de queima/recompra programada, 24/11/2026): não rodado. A queima do BNB não tem data anunciada antes (sai o post depois de feita, dia variando de 15 a 1º do mês seguinte), e só 12 datas confiáveis (queimas 26–37, 2024–26) foram encontradas no blog da BNB Chain. Recompras de HYPE/JUP/PUMP são contínuas, sem data discreta. Sem evento pré-datado nem amostra, não há teste.

## Estudo 90 (24/11/2026) — comprar de D+1 a D+7 depois do desbloqueio — NÃO PASSA

`token-unlocks/estudo_pos.py`, comprado com direção fixa, mesmos eventos e mesma linha de base do estudo 25. Todo o período: excesso +0.00% IC95 [−0.75, +0.81], n=676; teste 2025–26: excesso −0.18%, absoluto −1.11% [−3.12, +0.91]. A queda antes do desbloqueio não é devolvida. Confirma a janela pos7 do estudo original.

## Estudo 91 (24/11/2026) — vender o token novo do HODLer Airdrop / Launchpool / Megadrop — PASSA, com ressalvas sérias

`monitor/replay_airdrop_listagem.py` (pré-registro no docstring). Vendido no perpétuo 1h depois da primeira hora negociada, saída em 7 dias, custo 0.18% + funding real. 119 avisos com ticker, 69 com perpétuo listado de −2 a +30 dias do aviso.

| | n | média | IC95 | mediana |
|---|---|---|---|---|
| **liq 7d (decide)** | 69 | **+12.0%** | **[+2.7, +20.6]** | +18.4% |
| **excesso vs. 20 majors (decide)** | 69 | **+15.3%** | **[+6.1, +23.5]** | +23.0% |
| só HODLer (liq) | 31 | +10.9% | [−5.7, +25.1] | +21.9% |
| só Launchpool/Megadrop (liq) | 38 | +12.9% | [+1.7, +22.8] | |
| entrada +24h (liq, descritivo) | 69 | +13.4% | [+7.1, +19.4] | |
| saída 3d / 14d (liq) | 69 | +6.9% / +15.3% | IC > 0 nos dois | |

Acerto de 74%; sem os 5 maiores, +8.3%. Piores: KAITO −127%, PROVE −119%, ENA −101% (squeeze, sem stop). Por ano: 2023 +17% (n=10), **2024 +0.2% (n=17)**, 2025 +12% (n=37).

Ressalvas:
- **Não é amostra limpa:** pelo menos 34 dos 69 tokens já estavam nos estudos 29/30 (vender o perpétuo na abertura do spot). É o mesmo mecanismo do 30, com outro recorte (só tokens distribuídos de graça) e entrada na abertura do perpétuo.
- **2026 ficou de fora:** os 8 eventos de 2026 tiveram o perpétuo listado 6 a 60 dias **antes** do aviso (pré-mercado), e a regra exclui esses casos. O regime atual não está medido, e uma regra para o papel precisa de outro gatilho (abertura do spot / distribuição).
- Cauda de squeeze de −100% ou mais em 3 de 69: com 1% de risco, o tamanho tem de ser pequeno.

## Estudo 92 (24/11/2026) — vender o token distribuído de graça na Bybit e na OKX — SEM AMOSTRA

`monitor/replay_airdrop_outras.py`, mesma regra do papel do 91 (entrada na mais tardia entre anúncio + 1h e abertura do perpétuo da Binance + 1h; 7 dias; vendido no perpétuo da Binance). Eventos: Bybit Launchpool (42), Launchpad (20), Token Splash (40) e OKX Jumpstart (8), sem os tokens do 91. Só 27 de 110 têm perpétuo da Binance na janela.

liq +9.7% IC95 [−7.2, +22.4]; excesso +11.2% [−5.9, +23.8]; mediana +6.8%; pior −163%. Menos de 30 eventos: **SEM AMOSTRA** (o centro aponta na mesma direção do 91). Descritivos: entrada pela abertura do perpétuo +18.7% [+5.1, +32.7] (n=12); entrada no anúncio com o perpétuo já negociando +2.5% [−25, +22] (n=15); 2025 +21.5% (n=13); 2026 −6.2% (n=8, com o −163%).

Ressalva para o papel do 91: o caminho "token já negocia, vende no anúncio" — o mais comum em 2026 — é o mais fraco aqui.

## Estudo 93 (24/11/2026) — o 92 medido no perpétuo da Bybit — NÃO PASSA

`monitor/replay_airdrop_bybit.py`, mesmos 110 eventos e mesma regra do 92, preços e funding do perpétuo linear da Bybit (API não tem contratos removidos: viés contra a hipótese). 47 trades.

liq **+1.9%** IC95 [−11.6, +14.1]; excesso +6.8% [−6.6, +18.5]; mediana +7.7%; acerto 64%; sem os 5 maiores −4.5%; pior −165%.
Descritivos: via abertura do perpétuo liq +7.2% / excesso +12.9% (n=24, IC cruza zero); via anúncio com token já negociando liq −3.6% (n=23). Por ano: 2024 +2.8% (n=20), **2025 +23.4%** [+11.8, +36.1] (n=14), **2026 −25.9%** [−63, +5] (n=11).

Leitura: o efeito do 91 não se replica fora da Binance e **2026 é negativo nas duas réplicas (92 e 93)**. Reforça a suspeita de que o regime mudou (airdrops retroativos, perpétuo em pré-mercado). O papel do 91 segue como está, com a separação por gatilho no registro.

## Estudo 94 (24/11/2026) — vender o perpétuo do anúncio de corte de alavancagem até o horário efetivo — NÃO PASSA

`monitor/replay_corte_alavancagem.py` (pré-registro no docstring). 229 anúncios "Leverage & Margin Tiers" do catálogo 49 (corpos em `cache_anuncios/alavancagem_corpos.json`), 703 contrato-eventos, 232 com corte da alavancagem máxima. Medidos 280 (139 cortes em 39 anúncios; os demais sem 1h entre entrada e efetivo ou sem candle). Mediana de 70h até o efetivo.

liq +2.8% IC95 [−0.2, +5.5]; excesso +2.1% [−0.3, +4.4]. **O controle sem corte dá quase o mesmo** (liq +2.1%, excesso +1.7%), e o placebo −30d dá zero: o que existe é um viés geral dos contratos que recebem atualização de faixas (altcoins em queda), não o corte forçando venda. Corte ≥ 50%: +2.9% [−0.8, +6.2]. Saída 24h depois do efetivo: +1.9%.

## Estudo 95 (24/11/2026) — operar contra o lado lotado quando a Binance aumenta a frequência do funding — NÃO PASSA

`monitor/replay_funding_frequencia.py`. 43 anúncios "Settlement Frequency" do catálogo 49 (sem os de volta ao normal), 39 trades em 37 anúncios; em 36 o funding era negativo (vendidos lotados) → compra. 3 dias, custo 0.18% + funding.

liq +14.9% IC95 [−4.0, +44.7], **mediana −0.7%**; excesso +1.6% [−15.1, +27.6], **mediana −10.5%**. A média vem de um trade de +475% e do funding recebido pelo comprado; o preço em si não reverte. 2023 −10.0% (IC < 0), 2025 +29.3% (IC cruza zero). Placebo −30d +2.5%. Amostra pequena e dominada por cauda.

## Estudo 96 (04/12/2026) — vender depois de pico de visitas na Wikipedia — NÃO PASSA

`monitor/replay_wikipedia.py` (pré-registro no docstring). Dado novo: visitas diárias dos artigos em inglês (API de pageviews, agent=user). Universo: perpétuos do top 50 do dia com artigo próprio, **74 de 489** (a Wikipedia apagou a maioria dos artigos de altcoin; mapa feito à mão antes de ver as visitas). Sinal: visitas ≥ 3× a mediana de 30 dias (mediana ≥ 100). Venda em d+1 12:00 UTC, 5 dias, custo 0.18% + funding. Controle: placebo do mesmo símbolo com retorno do dia parecido e sem pico.

n=216: liq **−3.5%** IC [−7.6, +0.3], mediana +0.6%; excesso −0.4% [−4.7, +3.6]. Metades −5.1% / −1.9%. O pico de visitas vem com +8.6% de alta no dia, e o preço **continua subindo** em média (squeezes de até −180%). Majors −4.5%, resto −2.1%. Único recorte positivo: razão ≥ 10× (+8.8%, n=20), escolhido depois de ver o dado — não levar ao papel. Atenção do varejo na Wikipedia não prevê reversão em cripto.

## Estudo 97 (04/12/2026) — vender o perpétuo quando a Binance Alpha remove o token — SEM AMOSTRA

Anúncios "Binance Alpha Will Remove" do catálogo 161 (`cache_anuncios/alpha_remocao.json`): **10 anúncios, 140 tokens, só desde dez/2025**. Só 15 tinham perpétuo USDT-M na Binance, e em 12 deles o contrato já tinha sido retirado antes (candles parados no preço de liquidação). Sobram 3 trades vivos (G +12.7%, SLX +12.2%, PTB −0.0% após já cair −47% nas 24h anteriores), vendidos 60 min depois e segurados 7 dias. A Alpha remove tokens que já morreram nos outros mercados; o perpétuo sai antes. Não há amostra nem para descritivo; não refazer.

## Estudo 98 (04/12/2026) — efeito índice (Bitwise 10, Grayscale GDLC, CoinDesk 20) — DESCARTADO NA VIABILIDADE

Não rodado. Os fundos que seguem índices cripto são pequenos: Bitwise 10 ~US$ 530 mi (78% BTC), GDLC parecido, produtos do CD20 menores. Um token que entra recebe 1–2% de peso, ou US$ 5–10 mi de compra forçada, menos de 1% do volume de um dia do perpétuo. Cada índice troca 0–2 tokens por trimestre (~30–40 eventos desde 2021, quase só majors). Sem fluxo relevante, não há mecanismo.

## Estudo 99 (04/12/2026) — "Vote to Delist" da Binance, vendido — SEM AMOSTRA

Não rodado. Busca por "vote" nos catálogos 48, 49, 93, 128 e 161 (`cache_anuncios/vote_delist.json`): só **2 rodadas** de Vote to Delist (21/03/2025 e 10/04/2025); depois o programa parou. Os candidatos eram os tokens já com Monitoring Tag (estudo 37 e papel). Resultado da 1ª rodada: 14 deslistados em 16/04/2025, evento já coberto pelos estudos de deslistagem (28, 40).

## Estudo 100 (04/12/2026) — carteira de insider deposita em corretora, vendido — NÃO PASSA

Varredura `../exchange-inflows/insiders.py` (BigQuery, 717 GB da cota de dez/2026): ERC-20 dos perpétuos (mapa do estudo 49); insider = recebeu da emissão ou ≥ 0.5% da emissão de quem recebeu, nos primeiros 180 dias; corretora = as ~5 mil carteiras do 49. Regra em `monitor/replay_insiders.py` (pré-registro no docstring): depósito de insiders ≥ 0.1% da emissão no dia → vender o perpétuo em d+1 00:00 UTC por 7 dias, custo 0.18% + funding; placebo do mesmo símbolo em dias sem depósito.

n=537 (68 tokens): liq **+0.67%** IC [−1.24, +2.49], mediana +1.5%, acerto 55%; excesso +1.25% [−1.14, +3.61] (n=369 com placebo). Metades −0.92% / +2.26%. Anos alternam sinal (2024 −4.3%, 2025 +5.4%). Faixa de 0.5–2% da emissão: +5.65% IC [+1.4, +9.9], n=78 — recorte escolhido depois de ver, não leva ao papel; a faixa maior (≥ 2%, n=32) não confirma. Sinal fraco na mesma direção do Desbloqueio, abaixo do custo de ruído.

## Estudo 101 (04/12/2026) — vender o perpétuo em pré-mercado da Binance — NÃO PASSA

`monitor/replay_premarket.py` (pré-registro no docstring). 29 lançamentos de "Perpetual Contract Pre-Market Trading" (abr/2025–out/2026, `cache_anuncios/premarket.json`). Venda 1h depois do primeiro candle, 7 dias, custo 0.18% + funding; excesso sobre vender o BTC. (Corrigido antes da leitura final: o filtro pegava candles do contrato antigo de mesmo nome em LIT/PUMP.)

liq **−2.8%** IC95 [−35, +22]; excesso −4.1% [−36, +21]. Mediana +18.5%, acerto 20/29: o trade típico ganha bem, mas 4 squeezes (0G −227%, CHIP −228%, BABY −140%, NEWT −72%) apagam tudo. Mesmo filme dos estudos 28, 30, 37 e 89: vender token novo tem mediana boa e cauda que destrói a média. Sem stop testado (seria escolha depois de ver). Não muda o papel do 91.

## Estudo 102 (04/12/2026) — hack de protocolo DeFi, vender o token — NÃO PASSA

`monitor/replay_hacks.py` (pré-registro no docstring). Dado novo: api.llama.fi/hacks (1.388 hacks, data só por dia) → token pelo defillamaId → perpétuo da Binance. Venda em d+1 00:00 UTC, 7 dias, custo 0.18% + funding; excesso sobre vender BTC.

Principal (≥ US$ 10 mi): n=16, liq **−12.0%** IC [−48.5, +11.0], mediana +3.9%, acerto 11/16; pior H (Humanity) −252%. Descritivo (≥ US$ 1 mi): n=44, liq −3.2% IC [−17.7, +6.3]. **A queda acontece no dia do hack (−16.5% em média antes da entrada)**; depois sobra pouco e há repique/squeeze. Mesmo achado dos anúncios (38, 41): notícia pública é precificada no mesmo dia. Amostra pequena: poucos protocolos hackeados têm perpétuo na Binance.

## Estudo 103 (04/12/2026) — a hora antes da cobrança do funding extremo — NÃO PASSA

`monitor/replay_funding_hora.py` (pré-registro no docstring). Top 50 do dia, 2020-01 a 2026-09, funding com |taxa| ≥ 0.05%: operar contra o lado lotado de T−1h a T. Custo 0.18%.

n=52.338: bruto **+0.015%** IC [−0.034, +0.066], líquido −0.165% (IC < 0); excesso sobre cobranças calmas +0.074% [−0.007, +0.153]. Metades negativas. O efeito existe só em taxas ≥ 0.3% (bruto +0.41% [+0.15, +0.68], n=5.513), recorte visto depois — se for testado, só em dado futuro (out/2026 em diante). Descritivo: na hora seguinte à cobrança o preço volta a favor do lado lotado (−0.20% para quem segue vendido), ou seja, há saída antes e volta depois, mas o vaivém (~0.2%) é do tamanho do custo.

## Estudo 104 (04/12/2026) — a hora antes da cobrança, só funding ≥ 0,3%, em dado novo (out–nov/2026) — NÃO PASSA

`monitor/replay_funding_hora_novo.py` (pré-registro no docstring, commit `4935238`, antes de baixar qualquer preço) · log `claude/funding_hora_novo.log`. É o teste em dado futuro do recorte que o 103 viu depois do resultado (bruto +0,41%, n=5.513). Regra do 103, limiar 0,3%, cobranças de 01/10 a 30/11/2026, top 50 de volume, custo 0,18%, bootstrap por semana, IC95. Tentativa única.

n=106 (22 símbolos): bruto **−0,004%** IC [−1,36, +1,12]; líquido −0,18% [−1,54, +0,94]; excesso −0,02% [−1,34, +1,11]. Líquido +0,62% em outubro (n=58) e −1,15% em novembro (n=48). Compra +0,41% (n=92), venda −2,71% (n=14). Taxa ≥ 0,5%: +0,78% [−0,31, +1,79], n=53 (descritivo). Na hora seguinte, o mesmo lado perde −1,90% [−2,54, −1,10].

**Veredito: NÃO PASSA.** O bruto de +0,41% do 103 não se repete (centro em zero). Poder baixo (n=106, IC de ±1,2%), mas o centro nem aponta na direção. Concentração: BTW tem 40 dos 106 eventos, IRYS e ONE 13 cada. Suposição registrada: o filtro de perpétuos de ação/commodity não foi aplicado (a API da Binance é bloqueada no ambiente de nuvem); SKHYNIX, KORU e SNXX aparecem com 3 eventos cada. **Encerra a família "funding na hora da cobrança"**: não variar limiar, hora ou horizonte.

## Estudo 105 (04/12/2026) — vender o straddle de BTC de 24h antes de CPI, payroll e FOMC — NÃO PASSA

`monitor/replay_straddle_macro.py` (pré-registro no docstring, commit `856cf9e`, antes de qualquer dado) · log `claude/straddle_macro.log`. Rodado no computador do Gabriel (a Deribit é bloqueada na nuvem). Straddle no dinheiro de 24h, preço sintético por Black-Scholes com DVOL horário − 2 pontos, entrada 60 min antes do evento, taxa 0,045%, placebo nos mesmos horários de dias úteis sem evento. Tentativa única; nenhuma linha de código mudou depois do pré-registro (só `pip install tzdata` no Windows).

n=174 eventos (2021-04 a 2026-09): líquido **−0,02%** IC95 [−0,40, +0,34]; excesso sobre o placebo **−0,30%** [−0,69, +0,07]; prêmio médio 2,41% do spot. Metades +0,24% / −0,28%. CPI −0,01% (n=65), payroll +0,20% (n=65), FOMC −0,37% (n=44; excesso −0,65% [−1,36, −0,00]). Saída em 4h (descritivo): −0,37% [−0,49, −0,25]. Cinco piores: −13,8%, −9,8%, −8,8%, −7,2%, −7,1%.

**Veredito: NÃO PASSA.** O prêmio de 2,4% é consumido pelo movimento realizado e o evento pior que um dia comum (excesso negativo, nunca positivo). Ressalva: o preço é sintético (DVOL de 30 dias, sem a curva a termo nem o spread real), então o nível absoluto é incerto. Não variar vencimento, antecedência nem tipo de evento sobre estes dados.

## Estudo 106 (04/12/2026) — o fim de semana nos perpétuos de ação/ETF da Binance — NÃO PASSA

`monitor/replay_fimdesemana_acoes.py` (pré-registro no docstring, commit `29c2468`, antes de baixar qualquer candle desses símbolos) · log `claude/fimdesemana_acoes.log`. Dado novo: perpétuos de ação/ETF existem na Binance desde 2026. W = movimento do perpétuo da sexta 16:00 NY à segunda 09:00 NY; com |W| ≥ 1% opera 2h (segunda 09:00–11:00 NY), contra (F) ou a favor (C), custo 0,18%, placebo de terça a quinta no mesmo horário, bootstrap por fim de semana, IC97,5% (Bonferroni 2). Universo de 30 tickers americanos fixado pelo nome.

519 observações em 43 fins de semana: F bruto −0,11%, líquido −0,29% [−0,73, +0,17]; C bruto +0,11%, líquido −0,07% [−0,53, +0,37]; excessos −0,29% e −0,07%, ambos cruzando zero. Metades de F negativas (−0,06/−0,51); C inconsistente (−0,30/+0,15). Metais e energia (descritivo, 49 fins de semana): F líquido −0,36% com IC < 0; C ≈ 0.

**Veredito: NÃO PASSA nos dois.** O centro bruto é ±0,1%, abaixo do custo, e o sinal muda de lado entre F e C sem que nenhum se sustente: o perpétuo não devolve nem prolonga o movimento do fim de semana nas 2 primeiras horas de bolsa. Limitações: só 43 fins de semana (IC largo, ±0,45%), correlacionados entre símbolos (o bootstrap por fim de semana já trata isso), e o custo de 0,18% pode ser alto para ações (spread real desconhecido). Não variar limiar, janela ou horário sobre estes dados.


## Estudo 107 (04/12/2026) — troca de contrato / rebranding / redenominação anunciada pela Binance, vender o perpétuo — NÃO PASSA

`monitor/replay_troca_token.py` (pré-registro no docstring, commit `1ac9eb98`, antes de medir qualquer retorno) · log `claude/troca_token.log`. Anúncios "Binance Will Support ... Swap/Rebranding/Redenomination/Migration" dos catálogos 48/49/161, 2020-01 a 2026-11; venda do perpétuo 60 min depois, saída em 7 dias, custo 0,18% + funding, placebo de 5 dias aleatórios.

70 anúncios, mas só 21 com perpétuo (48 sem perpétuo, 1 sem candle), abaixo do n ≥ 30 pré-fixado. Líquido **−5,2%** IC95 [−27, +9]; excesso −5,0% [−28, +11]; mediana +3,3%, acerto 62%, pior SXP −199% (rebranding para Solar, mar/2023). Metades +4,6% / −14,2%. Por tipo (descritivo): swap +6,0% (n=12), rebranding −41% (n=5), redenominação +6,2% (n=4).

**Veredito: NÃO PASSA (amostra curta e cauda de squeeze).** Mesmo filme dos estudos 28, 37 e 101: mediana positiva, cauda que destrói. "Só swap" foi visto depois do dado e tem n=12; não testar.

## Estudo 108 (06/12/2026) — fim da competição de trading da Binance, vender o perpétuo — NÃO PASSA

`monitor/replay_competicao.py`, pré-registrado, tentativa única. Avisos de "Trading Competition/Tournament" com um ticker (catálogos 93 e 49; `cache_anuncios/cat93.json`, corpos em `competicao_corpos.json`); fim = maior data dos "Period:" do corpo. Vendido de fim+1h a +7 dias, custo 0.18% e funding real.

- n=85 (71 em 2026). **liq −0.56% IC95 [−5.5, +4.2]**, excesso +1.57% [−3.2, +6.3]; medianas +2.6% / +5.1%, pior −90%.
- Descritivos: só Alpha (n=31) excesso +5.9% [−1.4, +13.1]; saída 3d +0.8%; placebo −30d −6.5% (IC < 0: os tokens sobem no mês antes do fim).
- Achado lateral: **comprado durante a competição** perde −7.0% [−13.6, 0.0], excesso −9.9% [−16.8, −2.5] — o token cai enquanto a competição roda, não depois. É descritivo sobre estes eventos; vender no anúncio só pode ser testado em dado novo (anúncios a partir de 07/12/2026), não aqui.

## Estudo 109 (06/12/2026) — devolução depois da listagem em KRW na Upbit, vender o perpétuo — NÃO PASSA

`monitor/replay_upbit_devolucao.py`, pré-registrado, tentativa única. Eventos do estudo 41 (braço KRW, feed atualizado em 06/12), vendido de anúncio+24h a +7 dias, custo 0.18% e funding real.

- n=44. **liq +1.96% IC95 [−5.0, +8.1]**, excesso +5.10% [−1.0, +9.9]; mediana +2.8%, pior −83%.
- A alta existe (anúncio → +24h: +10.9%, IC > 0), mas **o placebo de 30 dias antes dá excesso +4.3% [+1.0, +7.7]**, quase o mesmo do sinal: o que aparece é a deriva comum das alts contra as majors, não devolução da listagem.
- Descritivos com IC > 0 no excesso (entrada +2h +7.9%, saída 14d +8.8%) não decidem e esbarram no mesmo placebo. Não variar janela sobre estes eventos.
- A ideia 2 da lista de 06/12 (alerta de investimento da Upbit) era repetição do estudo 39 e não foi rodada.

**Papel do 108 (06/12/2026):** a pedido do Gabriel, a variante descritiva "vender no anúncio, recomprar no fim da competição" (n=78: líquido +6.7% [−0.4, +13.3], excesso +9.9% [+2.5, +16.8]) foi congelada e vai para papel só com anúncios novos: `monitor/competicao_paper.py` → `claude/competicao-paper.md`, meta 30 trades (~5–6 meses). Regra escolhida depois de ver o dado; não variar sobre os 78 eventos.

## Estudo 110 (06/12/2026) — fim da margem na Binance, comprar até o fechamento forçado — SEM AMOSTRA

`monitor/replay_fim_margem.py`, pré-registrado. No aviso "Binance Margin (And Loan) Will Delist", a Binance fecha à força as posições de margem e os empréstimos do token na hora marcada (empréstimo novo suspenso 3 dias antes): compra forçada de quem está vendido. Comprado no perp de aviso+1h até o corte; fora tokens com deslistagem de spot/perp colada.

- **Correções de extração** (antes de olhar preço além da contagem): o filtro pegava avisos de futuros "USDT-Margined"; remoção só de par (fim do BUSD, X/BTC) não força recompra e saiu; regex de ticker corrigido.
- Dos 42 avisos da Margem, **só 26** tiram o token da margem ou do empréstimo; com perp, **13 trades em 10 avisos**. Abaixo do mínimo de 30 avisos: SEM AMOSTRA.
- Para registro (não decide): liq +6.6% IC [+1.0, +13.8] por aviso, excesso +2.6% [−3.6, +11.6]; 2025–26 (n=9) liq +2.2%, excesso 0; placebo −30d em zero. O líquido é puxado por 2022–23 e não sobrevive ao excesso.
- A Binance faz ~5 avisos por ano com perp; não há amostra nem para papel em prazo razoável.

## Estudo 111 (06/12/2026) — abertura do perp na Binance muito acima do pré-mercado da Hyperliquid, vender — SEM AMOSTRA

`monitor/replay_premarket_hl.py`, pré-registrado (limiar de gap ≥ +20% contra o preço da Hyperliquid 24h antes; vendido 7d). Velas de 4h da HL em `monitor/cache_hl/velas4h/`.

- Só **8 tokens** tiveram pré-mercado real na Hyperliquid ≥ 3 dias antes da abertura na Binance (2 com gap ≥ 20%). Em 69 a HL lista no mesmo dia que a Binance; em 119 a Binance vem antes (o bloco de −24,5 dias é o corte de 5.000 velas da API da HL, não pré-mercado).
- Descritivo dos 8: liq +14% IC [−12, +35], mediana +21%, pior −70%. Não decide.
- Em 2026 a Binance faz o próprio pré-mercado (estudo 101), então o caso "HL antes da Binance" tende a sumir. Sem papel.

## Estudo 112 (06/12/2026) — perpétuo novo de moeda que já negociava no spot, vender até +24h — NÃO PASSA

`monitor/replay_perp_moeda_antiga.py` (pré-registro no docstring). Ideia vinda de levantamento chinês (Odaily/Tencent, 19 casos: o pico vem no 1º minuto do anúncio). Anúncios "Futures Will Launch ... Perpetual" do catálogo 48 (até 01/10/2026); conta só moeda com spot USDT na Binance com volume no anúncio e 30 dias antes, e perp sem candle antes do anúncio. Vende o perp novo na 1ª hora cheia com volume (≥ anúncio+1h), recompra em anúncio+24h; custo 0.18% + funding; bootstrap por anúncio.

- 77 trades em 70 anúncios. **Líquido +2.64% IC95 [−1.38, +6.73]; excesso +3.38% [−0.47, +7.31].**
- Descritivos: o spot sobe +14.9% (mediana +9.7%) do anúncio até a entrada, ou seja, o movimento existe; mediana do trade +5.3%. Saídas 72h/7d: mediana +8 a +10%, mas squeezes até −269% zeram a média. Placebo −30d ≈ 0. Só 2025-26: n=16, +4.1%.
- Mesmo padrão de sempre: trade típico ganha, cauda de squeeze no vendido destrói. Não variar a janela sobre estes eventos.

## Estudo 113 (06/12/2026) — saída da Upbit, vender o perp da Binance do aviso até o fim real — SEM AMOSTRA

`monitor/replay_upbit_ate_fim.py` (pré-registro no docstring). Eventos do estudo 40 (fim de suporte na Upbit); fim = data "(M/D HH:MM)" do título (KST), mediana 31 dias depois do aviso. Vendido de aviso+1h até floor(fim), custo 0.18% + funding, bootstrap por aviso. Só 23 avisos com perpétuo (< 30): SEM AMOSTRA.

- Descritivo: líquido +5.6% [+0.8, +10.5] (mediana +1.4%), excesso +17.1% [+9.0, +25.6].
- **Mas o placebo de 30 dias antes dá o mesmo ou mais** (líquido +12.2%, excesso +17.4%): é a deriva das alts esquecidas contra os majors, não o aviso. Mesma armadilha do 109. Não vale papel.

## Estudo 114 (08/12/2026) — vender o perpétuo quando a Binance põe o token na Margem — NÃO PASSA

`monitor/replay_margem_nova.py` (pré-registro no docstring), log `claude/margem_nova.log`. 164 avisos "Binance Adds X on Cross/Isolated Margin" do catálogo 48, sem os pacotes de listagem (Earn/Futures/Convert) e sem perpétuo com menos de 30 dias. Vendido de aviso+1h até +7d.

liq **−2.97%** IC95 [−7.9, +1.5]; excesso −1.66% [−5.5, +2.0]; 91 trades em 56 avisos; mediana +0.7%; pior −88%. 24h e 3d ≈ 0; placebo −30d igual (−2.2%). Por ano: 2020 −10%, 2021 −8%, 2022–23 ≈ +1%; desde 2024 a Binance só põe token na margem junto da listagem (n=3). Tornar o token emprestável não gera pressão vendedora mensurável.

## Estudo 115 (08/12/2026) — funding extremo + reversão depois do dia a favor da multidão (Shek 2026) — NÃO PASSA

`monitor/replay_funding_condicional.py` (pré-registro no docstring), log `claude/funding_condicional.log`. Ramo "reversão" de Shek ([SSRN 7520320](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7520320)); o ramo "continuação" é o estudo 27. Mesmo funding, janela e pisos do 27; vender com funding ≥ p95 e fechamento acima do de ontem, comprar no espelho; 3 dias.

Universo DE, 9.345 trades em 314 semanas: abs **+0.61%** IC95 [−0.48, +1.80]; excesso +0.27% [−0.02, +0.61]. Placebo (funding de 365 dias antes) dá quase o mesmo (abs +0.62%, excesso +0.15%): o pouco que aparece vem do filtro de preço, não do funding. H=1 e H=7 ≈ 0. Fora de BTC/ETH/SOL igual à primária. "Só compras" abs +1.5% com IC>0 é beta e excesso zero. Família funding como timing (27, 103, 104, 115) encerrada.

## Estudo 116 (08/12/2026) — vender o perp da Binance quando a Hyperliquid lista o token — SEM AMOSTRA

`monitor/replay_listagem_hl.py` (pré-registro no docstring), log `claude/listagem_hl.log`, datas em `cache_anuncios/hl_listagens.json` (1ª vela diária de cada moeda da HL, inclusive deslistadas). Desde 07/2023: 33 sem perp na Binance, **119 com perp da Binance com menos de 30 dias ou inexistente na data** (a HL lista primeiro: WIF, TAO, HYPE, VIRTUAL…), só 4 trades. Liq +3.0% IC [−12, +18]. Mecanismo inviável: a HL é quem lista na frente. O caminho inverso (HL primeiro → listagem na Binance depois) é a família do estudo 30/91 e do perp novo.

## Estudo 118 (12/12/2026) — vencimento mensal das opções da Deribit, só calendário — NÃO PASSA

`monitor/replay_vencimento_deribit.py` (pré-registro no commit `92099681`, antes de qualquer preço), log `claude/vencimento_deribit.log`. Ideia vinda da varredura do GitHub e dos estudos 32/42 (o vencimento de opções ficou de fora do 32 por falta de dado; sem interesse aberto por strike só dá para testar o calendário). 83 vencimentos (última sexta do mês, 08:00 UTC, 2020-01 a 2026-11) contra 274 sextas de controle, perpétuo de BTC e ETH, janelas de 24h antes e depois, custo 0.18% mais funding, IC98.75 bilateral (Bonferroni para 2 janelas e 2 direções).

| Janela | BTC excesso (IC98.75) | BTC líquido | ETH confirma |
|---|---|---|---|
| 24h antes | +0.28% [−0.52, +1.03] | −0.27% [−1.07, +0.48] | não |
| 24h depois | −0.03% [−0.86, +0.70] | −0.22% [−0.95, +0.61] | não |

**Veredito: NÃO PASSA.** Nenhum excesso exclui zero, nem no BTC nem no ETH, e o sinal muda de ano para ano (BTC trimestrais antes: +1.3% em 2020, −1.9% em 2025). Descritivo, sem poder de decisão: a volatilidade absoluta é menor nos dias de vencimento do que nas outras sextas (BTC antes: 2.02% contra 2.51%), compatível com "grudar", mas isso não gera direção. Família do vencimento de opções (calendário) encerrada; só voltaria com interesse aberto por strike, que não há grátis.

## Estudo 117 (12/12/2026) — upgrade de rede / hard fork anunciado pela Binance, comprado do aviso ao upgrade — NÃO PASSA

`monitor/replay_upgrade_rede.py` (pré-registro no commit `92099681`, antes de qualquer preço), logs `claude/upgrade_rede_contagem.log` e `claude/upgrade_rede.log`, catálogo 157 e corpos em `cache_anuncios/` (`cat157.json`, `upgrade_corpos.json`). Ideia da varredura do GitHub: a família "evento agendado conhecido" (desbloqueio, Launchpool) era o que mais passou, e o upgrade de rede nunca tinha sido usado como evento. **253 eventos** (2022: 35, 2023: 60, 2024: 57, 2025: 74, 2026: 27) de 400 candidatos; saíram 72 sem hora do upgrade no corpo e 75 sem perpétuo na Binance. Comprado do aviso +60 min até a hora do upgrade (mediana 35 h), custo 0.5% + funding.

| Medida | Média | IC95 |
|---|---|---|
| **Líquido (decide)** | −0.10% | [−1.30, +1.20] |
| **Excesso sobre o BTC (decide)** | +0.08% | [−0.88, +1.06] |
| Bruto | +0.31% | [−0.93, +1.65] |
| Líquido com custo de 0.18% | +0.22% | [−0.98, +1.52] |
| Movimento entre o aviso e a entrada | +0.28% | [+0.11, +0.45] |

**Veredito: NÃO PASSA.** Líquido positivo em só 110 de 253. Por ano o sinal troca (2023 +1.93% com IC > 0, 2022 −1.65%, 2025 −1.13%), e só "hard fork" ou só "sem fork" não muda nada.

Descritivo, sem poder de decisão e sem poder virar regra sobre estes eventos: o braço B (vendido do upgrade até +24h) deu **excesso +0.84% [+0.28, +1.40]**, mas o líquido fica em +0.11% [−0.58, +0.81], e o placebo de −30 dias do braço A deu excesso −1.21% [−2.16, −0.27], ou seja, os mesmos tokens já rendiam menos que o BTC na mesma janela 30 dias antes. Provável deriva de token fraco (leitura do estudo 37), não testada aqui. Família "upgrade de rede" encerrada.

**Varredura do GitHub (12/12/2026) — o que ela mostrou:** nenhum repositório público trouxe regra nova que passasse. Os repositórios de pesquisa pré-registrada achados (viter999, Rickhaar, rjneibi, Gordo-LAS) dão nulo nas mesmas famílias dos estudos 27, 31, 34, 44, 52, 56, 74/75 e 103/104. O do viter999 inclusive reprova a arbitragem de funding Hyperliquid × Binance (−63.8 bps por par depois de 84 bps de custo), o que reforça a fragilidade do 44. Quase todo o resto é bot sem validação.

## Estudos 119 a 121 (12/12/2026) — bateria na B3 com dado diário

`monitor/replay_b3_diario.py` (pré-registro no commit `96951492`, antes de calcular retorno), log `claude/b3_diario.log`, dado congelado em `monitor/cache_b3/` (Yahoo diário e CDI do BC, até 11/12/2026).

### 119, reversão do spread ON/PN — NÃO PASSA
9 pares, entrada em |z| ≥ 2 (janela de 60 dias), saída no z = 0 ou em 20 pregões, custo 0.40% mais aluguel de 3% a.a. 446 trades: líquido −0.29% [−0.63, +0.07], bruto +0.28% [−0.05, +0.63], 2015–26 −0.47%. Metade sai pelo tempo (duração mediana 20 pregões). USIM e BRAP positivos; não escolher par depois de ver o dado.

### 120, virada do mês no Ibovespa — PASSA (enfraquecido nos últimos anos)
Compra no fechamento do penúltimo pregão do mês e vende no fechamento do 3º pregão do mês seguinte, 2000–2026, líquido do CDI e de 0.05% (operação em WIN). 323 eventos.

| Medida | Média por evento | IC95 |
|---|---|---|
| **Líquido (decide)** | +0.51% | [+0.13, +0.89] |
| **Excesso sobre os outros dias (decide)** | +0.68% | [+0.30, +1.06] |
| Excesso 2015–2026 | +0.41% | [−0.08, +0.91] |
| Líquido 2015–2026 | +0.27% | [−0.22, +0.77] |

**Veredito: PASSA** pelo critério fixado (líquido e excesso com IC > 0 e excesso de 2015–26 positivo). É a primeira regra da B3 a passar, e é um efeito conhecido na literatura (Lakonishok e Smidt).

Checagens descritivas depois do resultado (nenhuma mudou a regra): o Ipeadata dá o mesmo +0.51% nos 323 meses; o BOVA11 dá +0.34% contra +0.35% do índice em 216 meses; mediana +0.31%, 171 de 323 positivos; sem os 10 melhores meses sobra +0.19%. Por período: 2000–04 +1.07%, 2005–09 +1.03%, 2010–14 +0.01%, 2015–19 +0.58%, **2020–26 +0.05%**.

Fragilidades: o efeito recente é pequeno e o IC de 2015–26 cruza zero; em 12 eventos por ano dá cerca de +6% ao ano acima do CDI na média histórica e +3% em 2015–26, sem alavancagem, abaixo da meta de 20–50%. **Não variar a janela (outros dias, filtro por mês) sobre estes dados.**

**Em papel desde 12/12/2026** (decisão do Gabriel): `monitor/virada_mes_paper.py` → `claude/virada-mes-paper.md`. Regra congelada no docstring; reavaliar só com 24 eventos fechados. Primeira entrada em 29/12/2026.

### 121, vencimento mensal das opções sobre Ibovespa — NÃO PASSA
323 vencimentos contra 1042 quartas de controle, IC98.75. Antes: excesso −0.02% [−0.28, +0.22]. Depois: excesso −0.13% [−0.38, +0.11]. Família encerrada.

## Estudo 122 (12/12/2026) — vencimento mensal de opções na Deribit (BTC/ETH), reversão pós-08:00 UTC — NÃO PASSA

`monitor/replay_deribit_expiry.py` (pré-registro no docstring), log `claude/deribit_expiry.log`. Complementar ao estudo 118 (calendário direcional): testa reversão 48h pós-08:00 UTC contra o movimento das 48h anteriores nos 83 vencimentos mensais (2020-01 a 2026-11) em BTCUSDT e ETHUSDT (bootstrap por data, custo 0.18% + funding real); placebo nas 278 outras sextas-feiras.

liq **+0.28%** IC95 [−0.38, +0.95] (mediana +0.22%, 1ª metade +0.16%, 2ª +0.39%); placebo −0.79% [−1.22, −0.36]; diferença vencimentos − placebo **+1.06%** [+0.26, +1.87]. Nos horizontes 24h (+0.85%) e 72h (+1.37%) a diferença sobre o placebo também é positiva com IC > 0, mas o retorno líquido absoluto fica perto de zero (+0.27%) e nos vencimentos trimestrais (maior OI, n=27) dá **−0.01%**. O efeito relativo existe (quebra o momentum de curto prazo das sextas normais), mas não gera retorno absoluto operável (~3%/ano bruto com 12 eventos/ano).

## Estudo 123 (12/12/2026) — propostas de governança DAO com fluxo de caixa (buyback / fee-switch / burn no Snapshot) — NÃO PASSA

`monitor/replay_dao_buyback.py` (pré-registro no docstring), log `claude/dao_buyback.log`, cache `cache_anuncios/dao_buyback_propostas.json`. Varredura de todos os espaços verificados do Snapshot cujo token tem perpétuo USDT-M na Binance (141 espaços, inclusive deslistados); filtro de título sem lookahead (excluindo propostas de pausar/remover e meta-governança `cvx.eth`), dedup 30d e perp ≥ 30d → **38 eventos operáveis** (2020–2026). Comprado de `created + 1h` até +7d, custo 0.18% + funding real.

liq **−1.64%** IC95 [−5.66, +2.57] (mediana −0.39%); excesso sobre os 20 majors **−3.02%** IC95 [−5.07, −1.10] (inteiramente negativo). Mesma direção em 3d (exc −1.01%), 14d (exc −1.89%), pós-votação 7d (exc −0.91%), até 2024 (exc −2.20%), 2025–26 (exc −3.62%) e tanto em buyback/burn (−3.75%) quanto em fee/revenue (−1.62%). O placebo de −30d já dá liq −1.92% e excesso **−2.21%**: DAOs propõem buyback/fee-switch quando o token já está em queda contra o mercado (e a discussão prévia nos fóruns antecipa o Snapshot). **Não inverter para vendido sobre estes dados** — descontando o placebo (−2.21%), sobra ruído (~−0.8%).

## Estudo 124 (12/12/2026) — vencimento do índice futuro WIN/IND na B3 — NÃO PASSA

`monitor/replay_vencimento_win.py` (pré-registro no docstring), log `claude/vencimento_win.log`. 161 vencimentos bimestrais (quarta-feira mais próxima do dia 15 dos meses pares, 2000–2026) no Ibovespa com carrego Meta Selic e custo 0.04%; placebo nas 1.198 outras quartas-feiras; Bonferroni IC 97.5% para 2 braços.

Braço A (reversão V → V+2 contra V−2 → V): liq **+0.20%** IC97.5 [−0.19, +0.58], diff vs. placebo +0.31% [−0.11, +0.71]. Braço B (comprado V−3 → V): liq **+0.10%** [−0.38, +0.56], diff +0.14% [−0.36, +0.63]. Estável perto de zero nas duas metades e em 2020–26. Descritivo: comprado V → V+2 deu −0.51% IC95 [−0.85, −0.17] (diff −0.55%), mas escolhido após ver o dado e com apenas 6 eventos/ano (~3%/ano).

## Estudo 125 (12/12/2026) — drift pré-COPOM em Ibovespa/WIN e Dólar/WDO — NÃO PASSA

`monitor/replay_copom.py` (pré-registro no docstring), log `claude/copom.log`. Reuniões ordinárias oficiais do COPOM via API do BC (241 reuniões em Ibov 2000–2026; 122 em PTAX/WDO 2011–2026 via `cache_ptax/` com carrego CDI−FedFunds); Bonferroni IC 97.5% para 2 braços.

Braço 1 (WIN comprado D−2 → D): liq **+0.25%** IC97.5 [−0.09, +0.62], diff vs. placebo +0.28% [−0.07, +0.65] — e em 2020–26 sumiu (**−0.04%**, diff −0.03%), igual ao pré-FOMC (estudo 32). Braço 2 (WDO vendido J10(D−1) → J13(D)): liq **−0.01%** [−0.25, +0.22], diff +0.04% [−0.19, +0.27]. Pós-COPOM (D → D+1/D+2) também zero nos dois ativos.

## Estudo 126 (12/12/2026) — Follow-on (oferta subsequente de ações) na B3 — **PASSA**, com ressalvas operacionais

`monitor/replay_followon_b3.py` (pré-registro no docstring), log `claude/followon_b3.log`. Ofertas subsequentes de ações da CVM (`oferta_distribuicao.csv` ICVM 400/476 2010–22 + `oferta_resolucao_160.csv` RCVM 160 2023–26, incluindo ofertas caducadas) cruzadas via `CNPJ → ticker` do FCA da CVM com preços diários oficiais do **COTAHIST** da B3 (zero viés de sobrevivência). Deduplicação de 60d por CNPJ e filtro prévio (≥ 15/20 pregões e volume médio ≥ R\$ 5M/dia nos 20 pregões anteriores) → **168 eventos válidos** (2010–2026). Vendido no fechamento de `idx0 + 1` até `idx0 + 11` (10 pregões), custo 0.35% (inclui aluguel BTC padrão).

liq **+1.97%** IC95 [+0.29, +3.59] (mediana +1.60%, pior −32.4%, melhor +52.4%); excesso sobre vender o Ibovespa **+2.34%** IC95 [+0.70, +3.95] (mediana +2.13%). Com custo de 0.60%: liq **+1.72%** [+0.04, +3.34]. Placebo (−30du): liq **−3.41%** [−5.29, −1.75], excesso **−2.16%** [−3.92, −0.59] (as empresas fazem follow-on depois de subir, e caem durante o bookbuilding). Dose-resposta econômica limpa: **Primária** (diluição real, n=120) liq +2.56% [+0.48, +4.73], exc +3.10% [+1.07, +5.24] vs. **Secundária** (n=33) liq −0.69%, exc −0.56%. No regime atual (**RCVM 160**, 2023–26, n=41): liq +3.25% [−0.10, +6.94], excesso **+4.43%** [+1.10, +8.28]. Bootstrap agrupado por mês (96 meses): liq [+0.47, +3.46], exc [+0.87, +3.89]. Sem os 3 maiores trades (`AZUL4`, `IRBR3`, `POSI3`), a média segue em +1.23% líq. / +1.59% exc.

**Ressalvas da auditoria:** (1) `COTAHIST` é nominal; 9 trades tiveram mudança de `DISMES` na janela (2 deles, `LEVE3` e `CURY3`, com queda ex-dividendo que o vendido pagaria). Removendo todos os 9 (`n=159`), o excesso segue significativo em qualquer bootstrap (`+2.00%`, por trade `[+0.33, +3.62]`, por mês `[+0.40, +3.65]`) e o líquido fica em `+1.67%` (por mês `[+0.15, +3.23]`, por trade `[−0.04, +3.32]`); (2) o custo e a disponibilidade reais de aluguel (BTC) em ofertas muito dilutivas (`AZUL4`, `IRBR3`) são mais altos que 0.35% — precisa medir aluguel/disponibilidade real antes de capital real; (3) ritmo recente é ~10 ofertas/ano na RCVM 160; (4) na ICVM 476 (2010–22) a CVM registrava apenas ofertas que avançaram para início/encerramento (na RCVM 160, ofertas caducadas já entram). **Não variar parâmetros (ex.: "só Primária") sobre esta amostra.** Próximo passo: registro em papel lendo `oferta_resolucao_160.csv` da CVM + taxa real de BTC da B3 (`BTBLoanBalance`).

### Auditoria independente do estudo 126 (12/12/2026) — o PASSA se sustenta

Outra sessão, sem mudar a regra. `monitor/auditoria_followon.py` e `monitor/auditoria_followon_datas.py`, logs `claude/followon_auditoria.log` e `claude/followon_datas.log`. O resultado reproduz exatamente (liq +1.97%, excesso +2.34%, n=168).

| Dúvida | Checagem | Resultado |
|---|---|---|
| Data posterior ao que o mercado sabia | 1º fato relevante/comunicado (IPE da CVM) sobre a oferta, contra `t0` | 150 de 168 avisados em `t0` ou antes; 13 no dia seguinte (excesso +0.29%), 5 depois disso, 5 sem documento. Os atrasados não sustentam o resultado |
| Ibovespa é referência ruim | universo das 100 ações mais líquidas, igual peso | excesso **+2.17% [+0.74, +3.66]** (bootstrap por mês) |
| Essas ações já caíam de qualquer jeito | mesma janela 30, 50 e 70 pregões depois | excesso +0.63%, +0.40%, +0.21%, todos com IC cruzando zero; antes da oferta subiam (−1.81% para o vendido) |
| Preço sem ajuste | saltos > 25% e mudanças de DISMES nas janelas | nenhum salto; 8 janelas com DISMES |
| Ofertas canceladas ausentes em 2010–22 (ICVM 476 só tem as encerradas) | status na RCVM 160 | 51 encerradas, 3 caducadas, 1 concedida. Para zerar o efeito, as ausentes teriam de dar cerca de −26% por operação |

**O que continua aberto:** (1) custo e disponibilidade de aluguel não foram medidos; o limite inferior do IC líquido (+0.29%) some com um custo extra de ~0.3% por 10 pregões (cerca de 7% ao ano), e a média só zera com cerca de 50% ao ano a mais; (2) 2010–2018 é zero (−0.38%), o efeito vem de 2019 em diante, e 2023–26 sozinho não passa (+3.34% [−0.18, +6.83]); (3) concentração: sem os 5 maiores trades o IC cruza zero (+1.16% [−0.10, +2.42]); aparando 10 de cada ponta volta a +1.91% [+0.90, +2.92]; (4) o pré-registro não é verificável no git (script e resultado no mesmo commit); (5) com ~130 estudos no projeto, uma aprovação por sorte é possível.

Detecção ao vivo: a CVM atualiza `oferta_distribuicao.zip` diariamente (o IPE é semanal, não serve para sinal).

## Estudos 127 a 129 (12/12/2026) — regras com muitas operações na B3 — nenhuma passa

> Numeração: nos scripts, logs e commits estes quatro estudos aparecem como 122 a 125. Duas sessões numeraram
> em paralelo em 12/12/2026; aqui eles são 127 a 130.

Pedido do Gabriel: a virada do mês (120) opera pouco. `monitor/replay_b3_frequente.py` (pré-registro no commit `ce50550f`, antes de calcular retorno), log `claude/b3_frequente.log`. Fonte nova: **COTAHIST da B3 de 2000 a 2026** (1489 papéis, inclui os que saíram da bolsa; zips em `cache_b3/cotahist/`, fora do git). Universo: 60 ações de maior volume em cada data; 2154 retornos neutralizados como desdobramento/grupamento; dividendo não ajustado.

| Estudo | Operações | Bruto | Líquido (decide) | Excesso | Veredito |
|---|---|---|---|---|---|
| 127, overnight no BOVA11 (2009–26) | 4443 (247/ano) | +0.06% [+0.03, +0.09] | −0.02% [−0.05, +0.01] | — | NÃO PASSA |
| 128, IFR2 < 10 acima da MM200 | 8338 (309/ano) | +0.40% [+0.20, +0.59] | +0.03% [−0.18, +0.22] | +0.19% [+0.10, +0.29] | NÃO PASSA |
| 129, reversão semanal das 6 piores | 1392 (52/ano) | +0.32% [+0.08, +0.56] | −0.10% [−0.34, +0.15] | +0.09% [−0.05, +0.23] | NÃO PASSA |

Líquido = bruto − CDI do período − custo (0.05% no índice, 0.20% em ações).

**Leitura:** o efeito bruto existe nos três, e no 128 o excesso sobre o universo se sustenta nas duas metades (2000–14 +0.22%, 2015–26 +0.17%, IC > 0). O que falta é sobrar dinheiro: CDI mais custo consomem o ganho. É o mesmo padrão dos estudos 49, 52 e 53 em cripto. O 129 perdeu o excesso depois de 2015. **Não variar custo, limiar de IFR, saída ou tamanho do universo sobre estes dados.**

## Estudo 130 (12/12/2026) — comprar na data ex de dividendo/JCP na B3 — NÃO PASSA

`monitor/replay_b3_data_ex.py` (pré-registro no commit `d6ba1cfb`, só os marcadores contados antes), log `claude/b3_data_ex.log`. Compra na abertura da data ex, venda 10 pregões depois, universo das 100 mais líquidas, custo 0.20% + CDI. 5349 eventos (198/ano): bruto +0.60% [+0.20, +0.97], **líquido −0.02% [−0.42, +0.36]**, **excesso −0.01% [−0.18, +0.16]**. O bruto é o mercado: o excesso é zero nas duas metades e tanto em dividendo quanto em JCP. **NÃO PASSA.** Não variar prazo, universo nem separar por tipo de provento sobre estes dados.

## Estudo 131 (12/12/2026) — choque de receita/taxas reais on-chain (DefiLlama Fees) — NÃO PASSA

`monitor/replay_llama_fees.py` (pré-registro no commit `9a31458d`, antes de qualquer retorno), log `claude/llama_fees.log`. 138 protocolos-pai DeFi (agrupados por `parentProtocol`, sem CEX/stablecoins) com perpétuo na Binance (vivos e deslistados no S3, 2020–2026). Sinal: média de 7d das taxas reais ≥ 3× a média dos 90d anteriores (com piso US\$ 100k/dia na semana e US\$ 10k/dia nos 90d), cooldown 30d; comprado de `d+2` até `d+9` (7d), custo 0.18% + funding real, bootstrap por semana.

**129 eventos** (93 semanas): liq **−0.07%** IC95 [−3.36, +3.51] (mediana −1.78%); excesso sobre os 20 majors **−1.19%** IC95 [−3.90, +1.92] (mediana −2.88%). Igual em 3d (exc −0.29%), 14d (exc −0.96%), `>= 5x` (exc −0.67%) e 2024–26 (exc −2.04%). Placebo −30d deu liq +3.70%: o rali acontece antes/durante o pico de taxas. Descritivo (sem poder de decisão): o espelho (queda abrupta de taxas `<= 1/3`, vendido 7d, n=114) deu liq +2.30% [−0.23, +4.90] e excesso +2.58% [+0.94, +4.20] (mediana +3.22%), mas sem validação fora da amostra e sujeito à deriva negativa típica de altcoins DeFi contra os majors.

## Estudo 132 (12/12/2026) — fuga súbita de TVL on-chain ("bank run silencioso", DefiLlama TVL) — NÃO PASSA

`monitor/replay_llama_tvl.py` (pré-registro no commit `9a31458d`, antes de qualquer retorno), log `claude/llama_tvl.log`. 234 protocolos-pai DeFi com perpétuo na Binance (vivos e deslistados, 2020–2026). Sinal: TVL ≥ US\$ 10M caindo ≥ 30% em 7d e pelo menos 20 p.p. pior que o BTC; vendido de `d+2` até `d+9` (7d), custo 0.18% + funding real, bootstrap por semana.

**215 eventos** (130 semanas): liq **+0.56%** IC95 [−1.96, +3.10] (mediana +1.50%, pior −115.4%); excesso sobre os 20 majors **+1.31%** IC95 [−0.58, +3.12] (mediana +2.57%). Descritivos: em 14d o excesso sobe para +3.56% [+0.86, +6.25] (liq +2.50% [−0.91, +5.89]) e em fuga forte (`<= −40%`, n=92) dá excesso +2.82% [+0.70, +5.11] (liq +1.88% [−0.80, +5.07]), com "silencioso" (token caiu < 15% na semana) melhor que "token já caiu" (+1.90% vs. +0.38%). Porém os short squeezes (−58% a −115%) mantêm o líquido cruzando zero e o placebo de −30d já tem mediana de excesso de +2.65% para o vendido (deriva estrutural de altcoins DeFi contra os 20 majors). Espelho (alta de TVL `>= +50%`, comprado 7d): excesso −1.31%. **Não otimizar limiar nem horizonte sobre estes dados.**

## Estudo 133 (12/12/2026) — curva de futuros trimestrais (base anualizada extrema em BTC/ETH) — NÃO PASSA

`monitor/replay_curva_trimestral.py` (pré-registro no commit `5d976750`, antes de qualquer retorno), log `claude/curva_trimestral.log`. 25 contratos trimestrais USD-M por ativo (`BTCUSDT_YYMMDD` e `ETHUSDT_YYMMDD`, 2021–2026) vs. perpétuo; base anualizada do contrato com `15–105` dias até o vencimento; percentis móveis de 180d (100% passado); custo 0.18% + funding real; bootstrap por semana, Bonferroni IC 97.5% para 2 braços.

Braço A (base `<= p10`, comprado 7d, n=162 / 100 semanas): liq **−1.00%** IC97.5 [−3.02, +0.94], diff vs. dias fora **−1.17%** [−3.37, +1.10] (backwardation `< 0%` a.a., n=11: −1.58%). Braço B (base `>= p90`, vendido 7d, n=129 / 81 semanas): liq **−0.81%** [−2.54, +0.88], diff **−0.56%** [−2.55, +1.44]. Combinado A+B: −0.91% IC95 [−2.11, +0.24]. Negativo em 3d, 14d, BTC, ETH e nas duas metades. Encerra a família de base/prêmio/funding de futuros como timing direcional (27, 36, 103, 104, 115, 133).

## Estudo 134 (12/12/2026) — pânico de volatilidade implícita (picos de DVOL na Deribit em BTC/ETH) — NÃO PASSA

`monitor/replay_dvol_extremo.py` (pré-registro no commit `5d976750`, antes de qualquer retorno), log `claude/dvol_extremo.log`. DVOL diário oficial da Deribit (2.080 dias por ativo, 03/2021 a 12/2026); sinal `DVOL(d) >= 1.25 × SMA20`, comprado 7d no perpétuo da Binance, custo 0.18% + funding real, bootstrap por semana.

**32 eventos** (21 semanas): liq **−1.80%** IC95 [−5.85, +1.99], diff vs. dias fora **−1.82%** [−5.86, +1.98] (mediana −0.86%). No recorte de pânico baixista (`ret_3d < 0`, n=16), cai **−5.64%** (mediana −5.98%, pior −36.6%): em cripto, diferente do VIX em ações, o primeiro pico de DVOL na queda tende a marcar o início de liquidações em cascata, não o fundo. Complacência (`DVOL <= p10`, vendido 7d, n=178): +0.37% [−1.25, +2.04]. Família "volatilidade implícita como timing direcional" encerrada.

## Estudo 135 (12/12/2026) — alavancagem on-chain (APY de stablecoins na Aave v3 → BTC/ETH) — NÃO PASSA

`monitor/replay_aave_juros.py` (pré-registro no commit `c42e9523`, antes de qualquer retorno), log `claude/aave_juros.log`. Média diária de `apyBase` de USDC e USDT na Aave v3 Ethereum (`yields.llama.fi`, 1.399 dias, 02/2023 a 12/2026); percentis móveis de 180d, entrada em `d+2`, saída 7d, custo 0.18% + funding real, bootstrap por semana, Bonferroni IC 97.5% para 2 braços.

Braço A (`APY >= p90`, vendido 7d, n=124 / 62 semanas): liq **−0.05%** IC97.5 [−1.73, +1.61], diff vs. fora +0.68% [−1.44, +2.64]. Braço B (`APY <= p10`, comprado 7d, n=68 / 34 semanas): liq **+0.68%** [−1.51, +2.94], diff +0.51% [−2.03, +3.02]. Sinal na direção econômica esperada, mas pequeno e sem significância estatística.

## Estudo 136 (12/12/2026) — virada do mês (*Turn-of-the-Month*) nos EUA (`SPY` e `QQQ`) — NÃO PASSA

`monitor/replay_virada_mes_eua.py` (pré-registro no commit `c42e9523`, antes de qualquer retorno), log `claude/virada_mes_eua.log`. Mesma regra do estudo 120 (penúltimo pregão do mês → 3º pregão do mês seguinte, 4 pregões), `SPY` total return (`adjclose`, 1995–2026, **382 meses**) líquido de T-Bill 3m (`^IRX`) e custo 0.04%.

`SPY`: liq **+0.26%** IC95 [+0.04, +0.48] (mediana +0.38%, 57% positivos), mas excesso sobre as 4.589 janelas de 4du fora da virada fica em **+0.21%** IC95 **[−0.02, +0.43]** (falha por um fio). Por período: 1995–2004 +0.45% (exc +0.43%), 2005–14 +0.14% (exc +0.10%), 2015–19 +0.07% (exc −0.03%), 2020–26 +0.29% (exc +0.24%). `QQQ` (1999–2026, n=332, descritivo): liq +0.34% [+0.00, +0.70], exc +0.26% [−0.09, +0.62]. Efeito clássico real (~+3%/ano sem alavancagem), mas menor que no Ibovespa e longe da meta de 20–50%/ano.

## Estudo 137 (12/12/2026) — rolagem mecânica de commodities ("Goldman Roll", `USO` e `UNG`) — NÃO PASSA

`monitor/replay_goldman_roll.py` (pré-registro no commit `c42e9523`, antes de qualquer retorno), log `claude/goldman_roll.log`. Janela pública de rolagem de índices/ETFs de commodities (dias úteis 5 a 9 do mês) em `USO` e `UNG` (2006–2026, **482 eventos / 247 meses**), líquido de T-Bill (`^IRX`) e custo 0.06%, bootstrap por mês, Bonferroni IC 97.5% para 2 braços.

Braço A (durante o roll du 5–9, vendido): liq **−0.23%** IC97.5 [−0.91, +0.45], diff vs. placebo fim de mês −0.38% [−1.30, +0.54]. Braço B (pós-roll du 10–14, comprado): liq **−0.66%** [−1.35, +0.02], diff −0.40% [−1.38, +0.54]. Igual em `USO`, `UNG`, `CL=F` (2000–26), pré-roll du 1–4 (+0.00%) e nas duas metades. O efeito da rolagem existe no spread entre vencimentos (calendar spread), não na direção do contrato frontal.

## Estudo 145 (15/12/2026; antes numerado 135 por engano) — a Bybit retira o perpétuo, vender o perp da Binance — NÃO PASSA

Origem: varredura de anúncios de dezembro (`claude/busca-mensal/2026-12.md`, método novo). `monitor/replay_delist_bybit.py`, pré-registrado no commit `0b2e699d` antes de calcular retorno (depois só se corrigiu o desempacotamento de `simbolo_perp`, sem mudar a regra), tentativa única. Log em `claude/estudo145.log`. Eventos: API v5 de anúncios da Bybit (`cache_anuncios/bybit_delist.json`), 271 contratos USDT em 262 anúncios de 2023 a 2026. Ficaram fora os 14 anúncios em lote sem ticker e 13 casos com retirada da Binance junto. 153 casos não tinham perp na Binance. Vende na 2ª hora cheia após o aviso e recompra em 7 dias, com custo de 0,18% e funding real.

- n=116 (114 anúncios). **liq +3,07% IC95 [−0,14, +6,41]** (cruza zero), excesso +4,52% [+0,90, +8,13].
- **Placebo −30 dias: +2,41% [−1,5, +5,9]**, quase igual ao efeito. É a deriva das alts pequenas contra os majors (como nos estudos 109 e 113), não o anúncio.
- Mediana −0,18%, positivos 51/116, pior −91% (YALA, squeeze de +222%), depois AIN −54% e OM −50%.
- Por ano: 2025 +9,7% (n=45), **2026 −1,3% (n=58)**, 2024 +0,1% (n=11).
- Descritivos: 24h +0,74% [−0,5, +2,0]; 72h +2,16% [+0,5, +3,8] com placebo +1,74%. Não decidem, e 72h foi escolha de descritivo, não regra.

Conclusão: sem efeito do anúncio além da deriva. **Não testar outras janelas sobre estes eventos.**

## Estudos 138 e 139 (15/12/2026) — ouro: Ásia × Nova York e rolagem da COMEX — NÃO PASSAM

`monitor/replay_ouro.py` (pré-registro no commit `827c2b66`, antes de qualquer retorno; depois só o ajuste de milissegundos na leitura dos candles), log `claude/estudos138-139.log`. Primeiros estudos com ouro. Instrumento alvo: XAUUSDT da Binance; custo 0.10% ida e volta; bootstrap por mês, Bonferroni IC 97.5%.

**138 — Ásia comprado (00→07 UTC) e Nova York vendido (14→20 UTC), PAXGUSDT 1h, 2020–2026** (PAXG × GLD: correlação diária de 0.945):
- Braço A (Ásia): n=1623, líquido **−0.083%** [−0.105, −0.060], excesso sobre o dia −0.091%. Bruto +0.017% [−0.005, +0.040].
- Braço B (NY): n=1630, líquido **−0.079%** [−0.110, −0.045], excesso −0.071%. Bruto +0.021%.
- O efeito descrito na literatura existe na direção certa, mas vale ~0.02% por janela. É 5× menor que o custo, então o líquido fica negativo com certeza. Não testar outras janelas horárias sobre esses dados.

**139 — rolagem do ouro na COMEX (GLD diário, 2005–2026, 132 meses de rolagem)**, placebo = mesma janela nos meses sem rolagem:
- Braço A (vendido do 4º ao 9º pregão): líquido −0.126% [−0.60, +0.37]; rolagem − placebo +0.23% [−0.46, +0.91].
- Braço B (comprado do 9º ao 14º): líquido +0.072% [−0.51, +0.64]; diferença −0.03%.
- O GC=F dá o mesmo resultado. A rolagem troca um contrato por outro e não muda a exposição líquida ao ouro, então não aparece no preço à vista. Junto com o 137, isso fecha a família da rolagem de commodities.

## Estudo 140 (15/12/2026) — ouro antes das festas indianas (Akshaya Tritiya e Dhanteras) — NÃO PASSA

`monitor/replay_festas_india.py` (pré-registro no commit `d9805420`), log `claude/estudo140.log`. Comprado em GLD do 10º pregão antes da festa até o último pregão antes dela, custo 0.10% e carry pelo T-Bill, 44 eventos (2005–2026), placebo = todas as janelas de 9 pregões do mesmo ano.
- Líquido **+0.53%**, IC95 [−0.49, +1.53]; excesso sobre o ano +0.31% [−0.76, +1.30]. Mediana +0.73%, 25 de 44 positivos, pior −12% (Dhanteras 2008, crise).
- Descritivos: Akshaya +0.46%, Dhanteras +0.60%; 2005–15 +0.10%, 2016–26 +0.97% [−0.04, +1.99]; vendido depois da festa +0.36% [−0.37, +1.08].
- O centro é positivo, mas a maior parte é a alta do ouro em geral (excesso de só +0.31%). Com 44 eventos não há poder para separar um efeito de ~0.3%. Não testar outras janelas sobre essas datas; a próxima amostra limpa são as festas de 2027 em diante (2 por ano).

## Estudo 141 (15/12/2026) — ouro tokenizado no fim de semana — NÃO PASSA

`monitor/replay_ouro_fds.py` (pré-registro no commit `99b72e22`), log `claude/estudo141.log`. PAXGUSDT 1h, 2020–2026. Se o PAXG andou ≥ 0.30% de sexta 22h a domingo 21h UTC (COMEX fechada), entra contra o movimento no domingo 21h e sai na segunda 08h UTC, custo 0.10%.
- 132 trades em 327 fins de semana: líquido **+0.010%** [−0.199, +0.201]; excesso −0.004%.
- A reversão existe (inclinação −0.16; bruto +0.11%, 85 de 132 acertam a direção), mas o movimento do fim de semana é pequeno (|W| médio 0.37%) e o custo leva o que sobra.
- 2020–22 +0.17% [+0.01, +0.33], 2023–26 −0.06%: o efeito encolheu quando o ouro tokenizado ganhou liquidez.

O estudo da margem da CME (aumentos forçam a desalavancagem) não foi rodado: a CME bloqueia o acesso automático aos avisos (403) e as listas de terceiros se contradizem. Sem uma lista confiável de datas, não há estudo.

## Estudo 142 (15/12/2026) — ouro contra a posição extrema dos fundos na CFTC — NÃO PASSA

`monitor/replay_cot_ouro.py` (pré-registro no commit `70e902b0`), log `claude/estudo142.log`. COT desagregado da CFTC (ouro COMEX, 1.070 relatórios 2006–2026). Posição líquida do Managed Money ÷ open interest; percentil ≥ 90% das 156 semanas anteriores → vendido, ≤ 10% → comprado; entra no primeiro pregão depois da divulgação e segura 20 pregões (GLD), custo 0.10% e T-Bill.
- 75 trades: líquido **−0.29%** [−1.36, +0.75]; excesso −0.37% [−1.41, +0.65].
- Vender no extremo comprado perdeu −1.20% (14 de 33 positivos): na alta de 2024–25, os fundos ficaram no extremo e o ouro continuou subindo. Comprar no extremo vendido deu +0.42%, com IC de ±1.4%.
- A correlação de posto entre o percentil e o retorno das 4 semanas seguintes é +0.03, ou seja, nenhuma. A posição dos fundos não prevê o ouro. Não variar limiar, janela ou prazo sobre esses relatórios.

## Estudo 143 (15/12/2026) — virada do mês no ouro — NÃO PASSA

`monitor/replay_virada_ouro.py` (pré-registro no commit `b8a5117a`; mesma regra e funções do 120/136), log `claude/estudo143.log`. Comprado em GLD do penúltimo pregão do mês ao 3º pregão do seguinte, custo 0.10% e T-Bill, 264 meses (2004–2026).
- Líquido **+0.17%** [−0.11, +0.44]; excesso sobre as janelas fora da virada +0.15% [−0.13, +0.44]; 53% dos meses positivos.
- Sem os 10 melhores meses: −0.01%. 2005–14 ≈ 0; 2015–26 +0.30% [−0.02, +0.62], quase no limite, mas não decide.
- Fecha a rodada de ouro: 138 a 143, nenhum passa. Não variar a janela sobre esses dados.

## Estudo 144 (15/12/2026) — pares cointegrados nos perpétuos — NÃO PASSA

`monitor/replay_pares.py` (pré-registro no commit `459a0e96`), log `claude/estudo144.log`. Regra mecânica neutra em mercado (Engle-Granger): 20 majors, 190 pares; a cada 30 dias, os 5 pares de menor ADF (< −3.5) nos 180 dias anteriores; abre com |z| ≥ 2, sai em z = 0, |z| ≥ 4 (stop) ou no fim do ciclo; 1h de latência, custo 0.15%, funding real. 65 ciclos (07/2021–11/2026).
- 550 trades: líquido **−0.83%** [−1.31, −0.31], **IC inteiramente negativo**; bruto −0.70%, também negativo antes do custo.
- Placebo (pares não cointegrados) −1.23%; diferença +0.41% [−0.55, +1.29].
- Por saída: z = 0 em só 25 trades (+11.7%), stop em 426 (−1.75%), fim do ciclo em 99 (≈0). **A cointegração da formação não se mantém fora dela**: o spread quase sempre continua abrindo. Pela regra pré-registrada o par pode reabrir depois do stop, então parte dos 426 stops é o mesmo par reabrindo e parando de novo. Mesmo assim, o bruto negativo mostra que não há reversão para colher.
- 2021–23 −0.59%, 2024–26 −0.93%. Carteira: −1.40% por ciclo de 30 dias. Não variar limiares, janelas ou universo sobre esses dados.

## Estudo 149 (12/12/2026; numerado 134 no ramo de origem) — depósito em corretoras, giro menor, 2020–2022 — NÃO PASSA

Versão de giro menor do estudo 49, a única que o registro permitia, em dado nunca baixado. Mesma regra, com 4 carteiras escalonadas de 4 semanas. Script `monitor/replay_depositos_2020.py` (pré-registro `f528f0b0`), log `claude/depositos_2020.log`.

| | Semanas | Tokens/sem. | Líquido/sem. | IC95 | Bruto | Custo + funding |
|---|---|---|---|---|---|---|
| **2020–2022 (decide)** | 122 | 45 | **−0.37%** | **[−1.20, +0.22]** | −0.26% | (custo 0.06%) |
| 2020 | 19 | | +1.08% | [−0.95, +2.62] | +1.58% | |
| 2021 | 52 | | −1.44% | [−2.39, +0.17] | −1.39% | |
| 2022 | 51 | | +0.20% | [−0.21, +0.52] | +0.22% | |

- **O giro caiu** (custo de 0.06%/semana contra 0.5% no 49), mas o bruto foi negativo. O que falhou desta vez foi o sinal, não o custo.
- **A correlação de posto** continua na direção do 49 (−0.033, t = −1.8), mas fraca. Na carteira, a perna vendida subiu mais que a comprada em 2021.
- **Desenho semanal original em 2020–22** (descritivo): −1.07%/semana [−3.17, +0.49].
- **Limites:** só 86 perpétuos tinham preço no período (45 elegíveis por semana), e os rótulos de corretora são os de hoje.

**Encerra o depósito em corretoras.** Não há mais dado não visto antes de 2026, e não se deve variar o desenho sobre 2020–2026.

## Estudos 146 a 148 (12/12/2026; numerados 131 a 133 no ramo de origem) — forex, rodada única — só o 148 passa, com retorno mínimo

Script `monitor/replay_forex.py` (pré-registro `fafe8f8e`), log `claude/forex.log`. Spot do FRED, juro dos bancos centrais (BIS), 1 minuto do HistData. Custo de varejo incluído.

| Estudo | n | Líquido por período | IC95 | Decisão |
|---|---|---|---|---|
| 146 carry (9 moedas, 3 contra 3) | 332 meses | +0.13%/mês (+1.3%/ano, queda −33%) | [−0.11, +0.36] | NÃO PASSA |
| 147 tendência de 12 meses | 321 meses | +0.01%/mês (−0.1%/ano, queda −40%) | [−0.21, +0.23] | NÃO PASSA |
| 148 fix de fim de mês (12h–16h de Londres) | 291 meses | +0.04% por evento | [+0.008, +0.073] | **PASSA** |

- **146:** o bruto tem IC > 0 (+0.30%/mês), mas o spread de swap da corretora de varejo leva mais da metade. Em 2015–26 dá ~0.
- **148, correção de dado:** na 1ª rodada eu assumi que o HistData usava UTC−5 fixo. O salto do payroll aparece às 08:30 no verão e no inverno (2004, 2015, 2024), então o arquivo segue o horário de Nova York, e no verão a janela tinha ficado em 13h–17h de Londres. Naquela rodada (`claude/forex_fuso_errado.log`) o líquido era +0.015% [−0.013, +0.044], NÃO PASSA. Só a conversão de horário mudou, mas o primeiro resultado já tinha sido visto.
- **148, economia:** ~0.5%/ano sem alavancagem, ~1.4%/ano com 3×. Em 2015–26 o líquido cai para +0.018% por evento (+0.2%/ano, 52% positivos; recorte descritivo), e o excesso tem IC cruzando zero. O efeito está encolhendo.

**Não variar** janela, moedas, sinal ou horizonte sobre estes dados.

## Estudo 150 (15/12/2026) — comprar BTC depois do anúncio de compra da Strategy — NÃO PASSA

`monitor/replay_strategy.py` (pré-registro no commit `5913e812`), log `claude/estudo150.log`, lista em `monitor/cache_anuncios/strategy_8k.json` (8-K da SEC lidos mecanicamente: 86 compras, 2 vendas, 19 semanas paradas, 2022–2026). Compra BTCUSDT 1h depois do aceite do 8-K de compra e segura 7 dias, custo 0.10% e funding real; placebo = segundas 14h UTC sem compra.
- 85 eventos: líquido **−0.20%** [−1.69, +1.29]; placebo +0.40%; excesso −0.60% [−2.45, +1.30].
- Por ano: 2023 +4.9% e 2024 +3.9% (alta do BTC), 2025 −0.4%, **2026 −2.6%** [−4.7, −0.6]. Compras ≥ US$500 mi +0.38%, menores −0.53%. Janela de 24h −0.28%.
- O anúncio não traz informação nova: a compra já aconteceu na semana anterior, e a seguinte não é previsível pelo anúncio. As 2 vendas de bitcoin (08/2026, para recomprar preferenciais) são poucas para estudar.

Estudo das liquidações (cascatas) não rodou: não há histórico grátis (o data.binance.vision não publica liquidationSnapshot, a API da Hyperliquid só dá o recente). O proxy por queda de open interest já é o estudo 31.

## Estudo 151 (15/12/2026) — cascatas de liquidação, operar contra — NÃO PASSA

`monitor/replay_liquidacoes.py` (pré-registro no commit `e9a45dd2`; depois só ajustes de leitura: nomes não ASCII e zstd por fora do parquet), log `claude/estudo151.log`. Primeiro estudo com liquidações individuais: CryptoHFTData (grátis, conta sem cartão), Binance Futures, 06/2025–12/2026, 50 perpétuos de maior volume em julho/2025. Sinal: hora com liquidação de um lado acima do percentil 99 das 720 horas anteriores e ≥ US$250 mil → entra contra o movimento (comprados liquidados → compra) e segura 24h; custo 0.15%, funding real; placebo = mesmo trade 7 dias antes; bootstrap por dia, Bonferroni IC 97.5%.
- Braço A (entra na hora seguinte, exigiria tempo real): 2.908 trades, líquido **−0.03%** [−0.64, +0.50]; excesso +0.26% [−0.46, +0.96].
- Braço B (1h de latência): 2.857 trades, líquido −0.07% [−0.63, +0.46]; excesso +0.15%.
- Saídas de 4h (−0.14% / −0.20%) e 12h (−0.12%) também ≈ 0. Comprar depois de liquidar comprados −0.10%; vender depois de liquidar vendidos +0.09%. BTC/ETH −0.11%. Acima do p99.9 +0.07%.
- Até 03/2026 −0.46%, depois +0.35%: as metades se invertem, sinal de ruído.
- **A volta depois da cascata não existe na escala horária**: o que tiver de reversão acontece dentro da própria hora, antes de qualquer entrada. Não variar limiar, janela ou prazo sobre esses dados. O cache (`monitor/cache_liq/`, fora do git) fica para estudos futuros com liquidações.

## Inviáveis sem rodar (15/12/2026): fim do staking, queimas/recompras, lançamento de ETF de altcoin

- **Fim do desbloqueio de staking (fila de saída):** o histórico grátis da fila do ETH (beaconcha.in, `/queues/history`) só começa no fork Pectra (2025) e pede chave; na Solana o histórico de stake em desativação exige estado arquivado (o `getStakeActivation` foi removido). Sem amostra.
- **Queimas e recompras:** a queima trimestral do BNB queima tokens que a Binance já tem, sem compra no mercado, então não há fluxo forçado (e são ~20 eventos). As recompras de protocolo (HYPE, JUP) são contínuas, sem data marcada. Sem mecanismo de evento.
- **Lançamento de ETF à vista de altcoin:** cerca de 10 a 15 primeiros lançamentos por token (SOL, LTC, HBAR, XRP, DOGE, LINK…), abaixo do mínimo de 30. Sem amostra.

## Estudo 152 (15/12/2026) — comprar o token depois do anúncio de tesouraria de altcoin — NÃO PASSA

`monitor/replay_tesourarias.py` (pré-registro `af90f4c0`), log `claude/estudo152.log`. Eventos: busca de texto completo da SEC em 8-K de 2025–26 (`monitor/dat_sec_lista.py`, 919 documentos), token pela contagem de menções (`monitor/dat_sec_classifica.py`), 65 pares empresa/token sem BTC → 57 com perpétuo na Binance depois de juntar o mesmo token em até 5 dias. Comprado na abertura de 04:00 UTC do dia seguinte ao 8-K, custo 0,10% + funding real.

| | 7 dias | 14 dias |
|---|---|---|
| Líquido | **−1,42%** [−4,83, +1,91] | −2,27% [−6,46, +2,44] |
| Excesso sobre BTC | −1,32% [−3,93, +1,67] | −1,59% [−4,48, +1,62] |
| Placebo −30 dias | −0,03% | +6,65% |
| Positivos | 25/57 | 28/57 |

O centro é negativo nos dois braços. A tesouraria não empurrou o token depois do anúncio. Se houve efeito, foi antes ou no próprio dia (o placebo de 14 dias positivo sugere alta anterior: os anúncios vinham depois de o token já ter subido). Limitação: parte das datas é de um 8-K posterior ao comunicado de imprensa. Isso puxaria o resultado para zero, não para negativo.

## Segunda lista de 15/12/2026, inviáveis sem rodar: hash ribbons, distribuições forçadas, skew da Deribit, Polymarket

- **Capitulação dos mineradores (hash ribbons: média de 30 dias do hashrate cruza para cima a de 60 depois de ficar abaixo):** hashrate diário grátis desde 2009 (api.blockchain.info). Contando só os sinais, sem olhar retorno: 44 cruzamentos, que viram **27 eventos** de 2015 a 2026 com 30 dias de intervalo mínimo. Abaixo do mínimo de 30, sem amostra. É também um indicador público e popular.
- **Distribuições de falências e de governos** (Mt.Gox, FTX, venda alemã de 2024, transferências do governo dos EUA): menos de 15 episódios com data clara. Sem amostra.
- **Skew das opções da Deribit:** a API pública dá só o DVOL histórico (já usado no 134); a grade de opções por strike no passado só existe em fonte paga (Tardis). Sem dado.
- **Polymarket:** não há mercado que obrigue alguém a negociar a moeda, e os mercados de preço de cripto derivam do próprio preço. Sem mecanismo.

Com isso, as categorias novas levantadas em 15/12 estão todas fechadas (152 não passou; o resto sem amostra, sem dado ou sem mecanismo).

## 153. PRÉ-REGISTRO (16/12/2026, antes de qualquer conta): execução passiva (maker) no sinal do 77

Pedido do Gabriel (item 3 da lista de 16/12: cortar custo em vez de achar sinal). O 77 tem bruto +0.09% consistente em BTC e ETH, metade do custo. O 61 já mostrou seleção adversa quando a limitada pode *não* entrar; aqui o trade **sempre acontece** (limitada com prazo curto e, se não encher, mercado), então a seleção adversa só aparece como pior preço no fallback. **Nada abaixo foi calculado.** Tentativa única.
- **Sinal, universo, datas, horários:** idênticos ao 77 (`replay_momentum_ny.py`), BTCUSDT e ETHUSDT, candles de 1m.
- **Entrada:** no minuto 10:00 NY, limitada no preço de abertura desse minuto, do lado do trade. Enche se, em algum minuto de [10:00, 10:05), a mínima for **estritamente** menor que o preço (compra; máxima estritamente maior na venda); preço = o da limitada, taxa de maker 0.02%. Se não encher, compra a mercado na abertura de 10:05 com taxa de taker 0.05% + 0.01% de slippage.
- **Saída:** o mesmo no minuto 16:00 (limitada na abertura de 16:00, janela até 16:05, fallback a mercado em 16:05).
- **Funding real** da entrada efetiva à saída efetiva.
- **Passa se (os critérios do 77):** líquido médio > 0 com IC95 > 0 (bootstrap por semana); > 0 em A (2020-23) e B (2024-26); > 0 em BTC e ETH.
- **Descritivo, não decide:** taxa de preenchimento na entrada e na saída; bruto dos trades com entrada cheia × fallback (seleção adversa); 77 só com taker realista (0.06% por perna); janelas de 1 e 15 min.

**Resultado do 153 (16/12/2026): NÃO PASSA.** Script `monitor/replay_maker_77.py` · log `claude/maker_77.log`. Tentativa única, como pré-registrada.
- **Janela de 5 min (decide):** n = 1663, líquido **+0.032%**, IC95 [−0.116, +0.177]. A +0.002%, B +0.071%, BTC +0.037%, ETH +0.028%. Falha só o IC.
- **Custo:** a limitada enche em 97% das entradas e saídas; o custo cai de 0.12% (taker realista) para ~0.05%. O 77 só com taker realista dá −0.027%; o maker vira o sinal para positivo, mas o ganho de ~0.06% é pequeno perto do ruído (desvio do trade ~1.5%).
- **Seleção adversa confirmada:** os 3% que não enchem são justamente os melhores (bruto +0.72% contra +0.07% dos cheios); o bruto efetivo cai de +0.094% para +0.075%. Janelas de 1 e 15 min dão o mesmo quadro.
- **Leitura:** execução passiva em BTC/ETH funciona como engenharia (quase sempre enche, corta ~60% do custo), mas não transforma um bruto de 0.09% em sinal significativo: para o IC sair de zero com n ≈ 1700 seria preciso líquido ≥ ~0.15%. Serve como **multiplicador** para um sinal futuro com bruto ≥ ~0.2%, não como fonte de lucro. Encerrado; não aplicar a 56/78 (mesmo tamanho de bruto, mesmo resultado esperado).

## 154. PRÉ-REGISTRO (16/12/2026, antes de qualquer conta): grade de todos os setups de gráfico × tempos gráficos, com seleção em 2020–24 e validação em 2025–26

Pedido do Gabriel: "testar cada estudo em cada timeframe". Para não cair em testes múltiplos (~120 células, ~6 falsos positivos esperados a 5%), a grade só serve para **escolher**; a decisão é tomada num período que a escolha não viu. **Nada abaixo foi calculado.** Tentativa única.
- **Setups (20), régua comum do 59/80–84** (`replay_grade_tf.py`): SFP, SFP+volume, NR7 (OCO), PFR, divergência de IFR, engolfo/martelo, elefante, número redondo cruzamento (72) e rejeição (73), Ponto Contínuo, Ichimoku, 9.2, 9.3, 9.4, Bollinger FFFD, Holy Grail, Double 7s, TTM Squeeze, **9.1** (MME9 vira para cima em i: compra stop na máxima de i, stop na mínima de i; espelho) e **123** (mínima de i−1 abaixo das mínimas de i−2 e de i: compra stop na máxima de i, stop na mínima de i−1; espelho). Funções de sinal importadas dos scripts originais, sem mudança.
- **Tempos gráficos (6):** 1h, 2h, 4h, 6h, 12h, 1d (UTC, agregados do 1h do vision).
- **Régua (igual para todos):** perpétuos USDT-M no top 50 de volume do dia, inclusive deslistados; entrada por stop no candle seguinte ao sinal; alvo 2R; saída na abertura do 11º candle após o sinal; stop/alvo checados em 1h (toque na hora da entrada conta como stop); 1R mínimo 0.3%; custo 0.18% + funding real; um trade por vez por símbolo, setup e tempo gráfico; placebo com o mesmo risco %.
- **Seleção (2020-01 a 2024-12):** entre as células com n ≥ 200, as **3 de maior R líquido médio**.
- **Validação (2025-01 a 2026-09), só nas 3 escolhidas:** passa a célula que tiver n ≥ 100, R líquido médio com **IC 98.33% (Bonferroni, K=3) inteiro > 0** e excesso sobre o placebo com IC 98.33% > 0 (bootstrap por semana).
- **Descritivo, não decide:** mapa completo setup × tempo gráfico (R líquido e bruto nos dois períodos); quantas células teriam "passado" em 2020–24 sozinho; correlação entre o R da seleção e o da validação nas 120 células.
- *Ajuste anotado antes de rodar (16/12):* SFP e SFP+volume não têm nível de entrada; entram a mercado na abertura do candle seguinte com stop no pavio, como no 57/60. NR7 usa a entrada OCO original, mas sai no 11º candle, como os demais.

**Resultado do 154 (16/12/2026): NÃO PASSA.** Script `monitor/replay_grade_tf.py` · log `claude/grade_tf.log` · 4,85 milhões de trades em 489 símbolos (cache em `monitor/cache_grade/`, fora do git), ~24 min. Tentativa única, como pré-registrada.
- **Seleção 2020–24 → validação 2025–26:** Elefante 1d (+0.140R → +0.013R, excesso −0.24R com IC < 0), Holy Grail 1d (+0.093R → +0.220R, IC [−0.09, +0.54], excesso −0.13R) e Elefante 12h (+0.091R → −0.011R). Nenhuma das 3 passa; nas três o excesso sobre o placebo é negativo (o ganho é beta de comprar alts, não o setup).
- **Mapa:** das 120 células, 4 tinham IC95 > 0 só em 2020–24 (esperado por acaso: ~6). O R bruto médio sobe com o tempo gráfico (1h −0.044R, 4h 0.000R, 1d +0.030R): nos curtos o custo e o stop apertado destroem, nos longos o bruto fica perto de zero.
- **Correlação de +0.86** entre o R das células nos dois períodos: é a estrutura de custo (célula curta perde nos dois períodos), não persistência de sinal; nenhuma célula boa em 2020–24 manteve excesso positivo em 2025–26.
- **Leitura:** fecha a pergunta "e se for outro tempo gráfico?" para os 20 setups clássicos. Família de setups de gráfico encerrada de forma definitiva.

## 155. PRÉ-REGISTRO (16/12/2026, antes de baixar qualquer preço): memecoins da Solana depois da graduação do pump.fun, só compra

Pedido do Gabriel depois da viabilidade on-chain de 16/12. Primeiro estudo fora das corretoras centralizadas. **Nenhum preço foi baixado ou olhado.** Tentativa única; se falhar, não há variante.

**Mecanismo.** Quando um token do pump.fun completa a curva de vínculo, a liquidez migra para um pool da PumpSwap com a liquidez (LP) queimada. A partir daí o preço é livre e o pool nunca fica sem liquidez. O padrão conhecido é a queda logo depois da graduação (os primeiros compradores realizam), mas isso não é operável sem venda a descoberto. A pergunta é se algum momento de **compra** depois da graduação tem retorno que pague o impacto num pool de ~US$ 12 mil.

**Amostra.**
- Graduações = transações bem-sucedidas da conta de migração do pump.fun (`39azUYFWPz3VHgKCf3VChUwbpURdCHRxjWVowf5jUJjg`, RPC público da Solana) entre **2026-06-01 e 2026-11-30**. Do token e do pool, só o que a própria transação de migração informa (mint, pool, reservas iniciais em SOL).
- **Sorteio de 3.000 graduações**, uniforme no período, semente 155, feito antes de baixar qualquer preço.
- Preço: candles de 1 minuto do pool no GeckoTerminal, das primeiras 72 h. Preço do SOL em USD: SOLUSDT da Binance, 1 minuto.
- **Faltas:** um token sem candle no GeckoTerminal fica registrado como falta. Se as faltas passarem de 10% da amostra, o estudo é **INCONCLUSIVO** (as faltas podem ser justamente os tokens que morreram). Minuto sem negócio = preço do último negócio.

**Custo (por trade, US$ 100 de tamanho, convertido em SOL na entrada).**
- Impacto de produto constante: a reserva de SOL do pool no instante t é `R(t) = R0 × √(P(t)/P0)`, válido porque a liquidez é queimada (sem entrada nem saída de LP). Compra de x SOL custa `x / (R + x)` de impacto; venda, o mesmo com a reserva na saída.
- Taxa da PumpSwap de 0.30% por perna, mais 0.10% por perna de taxa de prioridade e de deslizamento.
- **Latência:** toda entrada e saída é feita na abertura do minuto seguinte ao gatilho.

**Regras (3 células; família com Bonferroni, K = 3).** T0 = minuto da graduação; P0 = preço no primeiro minuto do pool.
- **A. Compra na graduação:** compra em T0 + 2 min e vende 24 h depois.
- **B. Sobrevivente:** em T0 + 6 h, se o preço for ≥ P0, compra; vende 24 h depois.
- **C. Embalo:** em T0 + 1 h, se o preço for ≥ 2 × P0, compra; vende 24 h depois.
Nenhuma regra usa volume (o volume nesses pools é em boa parte falso).

**Medidas.** Retorno líquido em % por trade; excesso = líquido menos o retorno de comprar SOL na mesma janela; bootstrap por dia de entrada.

**Passa se (cada célula, todos juntos):**
1. n ≥ 300;
2. líquido médio com **IC 98.33% inteiro > 0**;
3. excesso sobre o SOL com IC 98.33% > 0;
4. líquido médio > 0 em cada metade do período (junho–agosto e setembro–novembro);
5. líquido médio > 0 sem os 1% melhores trades (memecoin tem cauda de bilhete premiado; a média não pode depender de 30 tokens).

**Descritivo, não decide:** tamanhos de US$ 50 e US$ 200; saídas em 4 h e 72 h; mediana e fração de trades que perdem mais de 50%; fração de tokens abaixo de P0 depois de 24 h; reserva inicial R0 média.

**Ressalvas fixas.**
- O modelo de impacto ignora robôs de sandwich e disputas de prioridade nos primeiros minutos; a célula A é a mais exposta e o custo dela é otimista.
- Operar exigiria carteira na Solana e um robô de execução; nada disso existe ainda. Um PASSA autoriza só papel adiante.
- O período (jun–nov/2026) é um único regime de mercado de memecoins.

**Execução prevista:** ~2–3 h de download (RPC: lista de assinaturas + 3.000 `getTransaction`; GeckoTerminal: ~4 consultas por token a 30/min), script `monitor/replay_pumpfun.py`, cache fora do git.
- *Ajustes anotados antes de baixar preço (16/12), depois de abrir 15 transações de migração:* (1) entram só graduações **pareadas com SOL e reserva inicial R0 ≥ 40 SOL** (a graduação padrão tem ~70 SOL; há pares com outro token do pump.fun e pools de 0.1–8 SOL, que são outra coisa); quantos ficam de fora vai para o relatório. (2) O sorteio percorre as transações bem-sucedidas da conta em ordem aleatória (semente 155) até juntar 3.000 graduações válidas. (3) Para caber no limite do GeckoTerminal (2 consultas por token): candles de **1 min nas primeiras ~16 h** (gatilhos e entradas de A, B e C, saída de 4 h) e de **15 min até 72 h** (saídas de 24 h, 30 h e 72 h, com até 15 min de defasagem). P_mig = R0 / reserva do token na migração escala a reserva: `R(t) = R0 × √(P(t)/P_mig)`. Preços em SOL; o retorno em US$ usa o SOLUSDT de 1 h da Binance.
- *Ajuste anotado antes de ver qualquer preço (16/12, durante o download):* a API grátis do GeckoTerminal só entrega dados dos últimos **180 dias** (erro 401 para pools anteriores a ~19/06/2026). O período passa a ser **2026-06-25 a 2026-11-30** (margem para o limite que anda um dia por dia). A 1ª metade fica de 25/06 a 31/08. Graduações já sorteadas antes de 25/06 são ignoradas. Tokens que mesmo assim baterem no limite contam como falta.
- *Ajuste anotado antes de ver qualquer preço (16/12):* o limite real da API grátis está abaixo de 30 consultas/min (respostas 429). Para caber em ~1 consulta por token, os preços passam a vir de **candles de 5 min das primeiras 72 h** (todas as entradas e saídas com precisão de 5 min, em vez de 1 min/15 min). A entrada da regra A vai de T0 + 2 min para **T0 + 5 min**. Os 50 tokens já baixados no formato antigo foram apagados sem ser olhados.
- *Ajuste anotado antes de ver qualquer preço (16/12, decisão do Gabriel):* com ~12 s por token na API grátis, a amostra passa de 3.000 para **1.500 graduações** (as primeiras 1.500 válidas na mesma ordem sorteada). O critério de n ≥ 300 por célula não muda; se a regra C não chegar a 300 trades, ela é registrada como SEM AMOSTRA.

**Resultado do 155 (17/12/2026): NÃO PASSA nas 3 regras.** 1.500 graduações válidas, 17 sem candle (1,1%), R0 médio 147 SOL. 95% dos tokens estão abaixo de P0 depois de 24 h.
- A (compra em T0+5 min, 24 h): n=1.482, líquido −41,4% IC98,3 [−80, +34], mediana −96%, 91% perdem >50%; jun–ago +9,6%, set–nov −73,8%; sem o 1% melhor −84%.
- B (sobrevivente em 6 h): n=131 (abaixo de 300, SEM AMOSTRA de qualquer forma), líquido −7,2% [−47, +49], mediana −86%; descritivo de 4 h com mediana +0,5%.
- C (embalo ≥2× em 1 h): n=218, líquido −73,8% IC [−84, −62], mediana −99,5%.
Comprar memecoin graduada perde em qualquer momento testado; o retorno positivo depende de poucos bilhetes. Território pump.fun encerrado, sem variante.

## 156. PRÉ-REGISTRO (21/12/2026, antes de baixar qualquer preço): a Binance corta o percentual de garantia da moeda, vender o perpétuo

`monitor/replay_garantia.py` (regra congelada no docstring). Avisos "Collateral Ratio" do Portfolio Margin, 05/2024 a 12/2026.
- **Mecanismo:** quem usa a moeda como margem perde poder de garantia numa data marcada e precisa vender, reduzir posição ou depositar outra garantia.
- **Amostra:** 547 cortes em 73 avisos; 187 aumentos em 47 avisos (controle).
- **Regra:** vendido da primeira abertura de 1h pelo menos 55 min depois do aviso até a hora da vigência (mediana de ~3 dias), sem stop, custo de 0.18% e funding real.
- **Passa se** (IC95 por bootstrap de avisos): líquido > 0; excesso sobre vender os 20 majors > 0; excesso maior que o do placebo de −30 dias (pareado, só moedas sem outro corte nos 40 dias anteriores); e os aumentos vendidos sem excesso significativo.
- **Correções do leitor antes de ver preço:** avisos de 2025 têm duas vigências (a primeira versão usava só a primeira) e, em alguns, a tabela de cortes vem depois da tabela do PM Pro (a primeira versão parava antes).

### Resultado (21/12/2026) — NÃO PASSA

Tentativa única, log em `claude/estudo156.log`. 513 trades em 73 avisos (34 cortes sem perpétuo negociando na entrada).

| Medida (vendido) | Cortes | Aumentos (controle) |
|---|---|---|
| Líquido | +0.24% [−1.93, +2.24] | +1.22% [−0.96, +3.11] |
| Excesso sobre os majors | +0.65% [−0.51, +1.68] | +0.22% [−1.27, +1.44] |
| Excesso menos placebo | −0.08% [−1.74, +1.54] | −0.31% [−2.38, +1.54] |

- O placebo de −30 dias dá +0.73% de excesso, o mesmo que o corte: é a deriva das alts contra os majors, não o aviso.
- Cortes que tiram metade ou mais da garantia também não se destacam (excesso +1.43% [−2.96, +4.22], descritivo).
- Pior trade: HFT, −171% (squeeze real, 04 a 07/08/2026). Sem ele, o excesso iria a +1.00% [+0.16, +1.89], mas o líquido (+0.57%) e a diferença para o placebo (+0.31%) seguem cruzando zero. Conta feita depois de ver o dado; não muda a decisão.
- A réplica na Bybit (63 moedas, 34 datas) não será rodada: só valeria se este passasse. **Família "garantia e margem" encerrada (110, 114, 156).** Próximo número livre: 157.

## 157. PRÉ-REGISTRO (21/12/2026, antes de baixar qualquer preço): KCS do aviso do KuCoin GemPool até o início do stake

`monitor/replay_gempool.py` (regra congelada no docstring). Réplica independente do 87 em outra corretora.
- **Mecanismo:** quem trava KCS no GemPool ganha a moeda nova; o aviso sai antes, e quem quer participar compra KCS nesse intervalo.
- **Amostra:** 80 avisos com pool de KCS (08/2024 a 12/2026), 72 com pelo menos 1 h de espera depois da entrada, em 63 grupos sem sobreposição. A hora da API foi conferida com a da publicação em 13 avisos.
- **Regra:** comprado da primeira abertura de 1h pelo menos 55 min depois do aviso até a hora do início do stake de KCS. Custo de 0.5%, como no 87, e funding real no perpétuo.
- **Passa se** (IC95 por grupo): líquido > 0, excesso sobre o BTC > 0 e excesso maior que o do placebo de 7 dias antes.

### Resultado (21/12/2026) — NÃO PASSA

Tentativa única, log em `claude/estudo157.log`. 71 trades em 62 grupos (28 no spot, 43 no perpétuo), espera mediana de 17 h.

- Líquido **−0.22% [−0.79, +0.43]**, excesso sobre o BTC **+0.01% [−0.48, +0.59]**, excesso menos placebo +0.26% [−0.49, +1.04]. Mediana −0.37%, 24 de 71 positivos.
- Não é só custo: o excesso bruto já é zero. Sem os 3 maiores trades, o bruto vira −0.08%.
- Espera de 12 h ou mais também não ajuda (excesso +0.02%, descritivo).
- Achado lateral: o KCS sobe +0.66% [+0.15, +1.17] sobre o BTC nas 24 h **depois** do início do stake. É uma entre mais de dez medidas descritivas, e o custo de 0.5% deixaria ~0.16%. Não vira regra nem deve ser testado nestes eventos.
- **Para o 87:** o mecanismo não se repetiu na KuCoin, e o ganho de +1.23% do BNB fica fora do intervalo daqui. Não derruba o 87 (outra corretora, outro tamanho de prêmio), mas reforça a fragilidade já registrada. O papel segue decidindo. Próximo número livre: 158 (proposto, não rodado).

## 158. PRÉ-REGISTRO (21/12/2026, antes de olhar qualquer preço): vender o token no aviso de competição da Bybit, recomprar no fim

`monitor/replay_competicao_bybit.py` (regra congelada no docstring). Réplica em outra corretora da regra que está em papel desde 06/12 (descritivo do 108).
- **Amostra:** 44 campanhas de 40 tokens (03/2024 a 06/2026), com perp na Binance há pelo menos 14 dias e sem competição ou airdrop da Binance do mesmo token a ±10 dias. Fora: 5 sem data de fim, 2 republicadas depois do fim, 3 com trade já aberto e 1 curso.
- **Regra:** vendido da primeira abertura de 1h pelo menos 55 min depois do aviso até o fim da campanha. Custo de 0.18% e funding real.
- **Passa se** (IC95 por token): líquido > 0, excesso sobre vender os 20 majors > 0 e excesso maior que o do placebo de −30 dias.
- **Ressalva:** parte dos Token Splash já entrou nos estudos 92 e 93; a amostra não é toda nova.

### Resultado do 158 (21/12/2026): NÃO PASSA (2 de 3 critérios)

44 trades, 40 tokens, duração mediana de 13 dias, todos com perp. Log em `claude/estudo158.log`.

| Medida | Média | IC95 | Critério |
|---|---|---|---|
| Líquido (custo e funding) | +10.06% | [+3.80, +16.87] | ok |
| Excesso sobre vender 20 majors | +9.85% | [+4.27, +16.00] | ok |
| Excesso menos placebo de −30 dias (n=33) | +5.39% | [−1.87, +13.62] | **falha** |

- **Leitura:** vender esses tokens rendeu, mas não ficou provado que a causa é o aviso. Os mesmos tokens, vendidos 30 dias antes, já deram +4.62% de excesso [−1.00, +10.46]. O teste também não prova que o aviso não tem efeito: o intervalo é largo.
- **Placebo com n=33:** em 10 trades o perp ainda não existia 30 dias antes e 1 placebo caía sobre outra campanha do token. O excesso é parecido com placebo (+10.0%) e sem (+9.4%), então a falta deles não explica o resultado.
- **Descritivos:** mediana líquida +10.1%, 33/44 positivos; pior −45.4% (AIN), maior alta contra +62%. Excesso positivo nos três anos (+14.6%, +8.6%, +11.0%; o de 2026 com IC cruzando zero, n=6).
- **Conferência:** bruto e funding de 9 trades (4 piores, 4 melhores e AVNT) iguais aos da API da Binance.
- **Papel da competição (Binance):** o excesso aqui (+9.85%) é quase o mesmo do descritivo que originou o papel (+9.9%, n=78). Apoia manter o papel, sem mudar a regra. O critério do papel não compara com placebo, e este estudo mostra que ele pode passar só porque o token já vinha caindo.
- **Sem papel para a Bybit:** foram só 6 campanhas válidas em 2026, a última em junho; 30 trades levariam anos.

Não refazer com outra janela, outro placebo ou só Token Splash. Próximo número livre: 159.

## 159. PRÉ-REGISTRO (21/12/2026, antes de olhar qualquer preço): vender o perpétuo que completou 30 dias, com stop

`monitor/replay_perp_30_60.py` (regra congelada no docstring).
- **De onde veio:** nos estudos 113, 145, 156 e 158 o placebo vendido deu excesso positivo sem aviso nenhum. O estudo 26 vendeu nos primeiros 30 dias e perdeu para os squeezes; a janela seguinte nunca foi olhada nesta população.
- **Amostra:** 654 perpétuos cripto estreados de 03/2020 a 09/2026, inclusive os deslistados (população do repo `binance-listings`).
- **Regra:** vendido da abertura de D+32 à de D+62, stop de +50% (o mesmo do papel do 26), custo de 0.18% e funding real.
- **Passa se** (IC95 por trimestre de entrada): líquido > 0, excesso sobre vender BTC > 0, e as duas médias positivas em 2025–26. O BTC substitui os 20 majors porque a lista de majors foi escolhida hoje e favoreceria o vendido em 2020–22.
- **Ressalva:** os placebos que deram a ideia usaram parte dos mesmos tokens em outras datas. Se passar, vai para papel.

### Resultado do 159 (21/12/2026): NÃO PASSA

Tentativa única, log em `claude/estudo159.log`. 652 trades em 27 trimestres, 171 stops.

| Medida | Média | IC95 | Critério |
|---|---|---|---|
| Líquido (com stop, custo e funding) | +0.84% | [−3.07, +4.84] | **falha** |
| Excesso sobre vender BTC | +4.85% | [+0.46, +9.73] | ok |
| 2025–26 (n=311) | líquido +3.31%, excesso +3.84% | | ok |

- **Leitura:** o perp com 30 a 60 dias de vida cai contra o BTC, e isso explica por que os placebos vendidos dos estudos 113, 145, 156 e 158 davam excesso positivo. Mas a vantagem é relativa: quem só vende fica exposto ao mercado, e o ganho não se distingue de zero.
- **O excesso é bruto:** não desconta custo nem funding. Só viraria trade comprando BTC junto, formato long-short que não interessa ao Gabriel.
- **Stop:** corta a cauda (sem ele, MYX daria −1773% e CHZ −834%), mas 26% dos trades param nele. Sem stop, o líquido é −2.63% [−16.26, +7.91].
- **Não é só idade (descritivo):** a mesma venda com o token de 1 ano dá excesso de +2.89% [−0.77, +7.23].
- **Mediana +7.1%, 381/652 positivos:** o trade típico ganha e a cauda consome, como nos estudos 26, 89 e 112.

**Consequência de método:** em estudo de venda de alt, excesso positivo sozinho não prova evento; o placebo é obrigatório. Não refazer com outra janela, outro stop ou filtro de tendência sobre esta população. Próximo número livre: 160.

## 160. PRÉ-REGISTRO (21/12/2026, antes de olhar qualquer resultado depois da entrada): rebalanceamento diário dos ETFs alavancados de cripto

`monitor/replay_etf_alavancado.py` (regra congelada no docstring).
- **Mecanismo:** o fundo 2x (BITX, ETHU, SOLT, XXRP) volta a 2x todo dia no fechamento de Nova York. Se o ativo subiu, ele é obrigado a comprar; se caiu, a vender. Os inversos operam no mesmo sentido.
- **Regra:** se BTC, ETH, SOL ou XRP andou 3% ou mais desde o fechamento anterior de NY (16h) até as 15h de NY, entra às 15h a favor do movimento e sai às 16h. Só pregão cheio. Custo de 0.18% e funding real.
- **Amostra:** 771 sinais em 144 semanas com fundo existente (BTC desde 01/2024, ETH 07/2024, SOL 04/2025, XRP 05/2025, até 11/2026). Placebo: 1.625 sinais da mesma regra de 2021 até antes dos fundos.
- **Passa se** (IC95 por semana): líquido > 0; bruto com fundo maior que sem fundo; líquido médio > 0 em BTC e em ETH.
- **Por que não repete:** o 77 usava a abertura (9h30–10h) para prever o resto do dia; aqui o gatilho é o tamanho do movimento e a janela é a do fluxo forçado.
- **Ressalvas:** o patrimônio diário dos fundos não entrou na conta, e o fluxo sai nos futuros da CME, não no perp da Binance. A data de lançamento do ETHU não foi confirmada em fonte; a amostra do ETH começa em 07/2024 por folga.

### Resultado do 160 (21/12/2026): NÃO PASSA (falha nos 3 critérios)

Tentativa única, log em `claude/estudo160.log`. 770 trades em 143 semanas (1 sinal sem candle na saída).

| Medida | Média | IC95 | Critério |
|---|---|---|---|
| Líquido, com fundo | −0.091% | [−0.175, −0.011] | **falha** |
| Bruto com fundo menos sem fundo | +0.057% | [−0.069, +0.180] | **falha** |
| Líquido BTC / ETH | −0.185% / −0.153% | os dois inteiros < 0 | **falha** |

- **Leitura:** a favor do movimento, a última hora rende +0.089% bruto [+0.005, +0.169], metade do custo. E não dá para atribuir isso aos fundos: antes deles era +0.032%, e a diferença cruza zero. No BTC, onde está o maior fundo, o bruto é praticamente zero.
- **Descritivos:** só o XRP tem líquido positivo (+0.101% [−0.040, +0.247]), o que não decide nada. Movimento de 5% ou mais não ajuda (bruto +0.091%). Em 2026 o bruto caiu para +0.020%.
- **Devolução das 16h às 20h:** +0.175% bruto [+0.009, +0.333], também igual ao custo. Não virar estudo.
- **Padrão:** mesmo quadro dos estudos 56, 77, 78 e 103. Efeito intradiário nos majors existe, mas fica perto de 0.09% e não paga 0.18%.

Não refazer com outro limiar, outra moeda, outra hora ou ordem limitada. Próximo número livre: 161.

## 161. PRÉ-REGISTRO (21/12/2026, antes de cruzar o sinal com qualquer preço): "baleias da Bitfinex", mudança forte da posição comprada com margem

`monitor/replay_bitfinex_longs.py` (regra congelada no docstring).
- **Dado novo:** posição comprada com margem na Bitfinex, por hora, desde 02/2021 (API pública `stats1 pos.size`), para BTC, ETH, XRP, SOL e LTC. Nenhum estudo usou.
- **Mecanismo:** poucas carteiras grandes montam e desmontam essa posição ao longo de dias. Se têm informação, o preço segue; se é fluxo cego, devolve. O sentido não é suposto: 2021–23 escolhe, 2024–26 decide.
- **Sinal:** variação da posição em 7 dias acima do percentil 95 (ALTA) ou abaixo do 5 (QUEDA) dos 180 dias anteriores, com o dado das 00:00 UTC.
- **Trade:** perp da Binance, entrada às 02:00 UTC, saída 7 dias depois, um por vez por moeda, sem stop. Custo de 0.18% e funding real.
- **Passa se** (teste, dois braços juntos, IC95 por mês): líquido > 0 e bruto maior que o de 10 dias sem sinal da mesma moeda com queda ou alta anterior parecida. Esse controle existe porque a posição cresce quando o preço cai. Menos de 60 trades: sem amostra.

### Resultado do 161 (21/12/2026): NÃO PASSA (falha nos 2 critérios)

Tentativa única, log em `claude/estudo161.log`. Dado completo nas 5 moedas, maior buraco de 8 h. No teste, 166 trades em 34 meses.

| Medida (teste, 2024–26) | Média | IC95 | Critério |
|---|---|---|---|
| Líquido | +1.76% | [−0.91, +5.17] | **falha** |
| Bruto menos controle de mesmo movimento anterior | +1.25% | [−1.23, +4.45] | **falha** |

- **O sinal não separa direção:** o desenvolvimento mandou comprar tanto quando as baleias aumentam (+3.51%) quanto quando diminuem (+1.45%), os dois com IC cruzando zero. Comprar nos dois casos é ficar exposto à alta do mercado.
- **Dois trades fazem mais da metade do ganho:** XRP em 11 e 25/11/2024 (+89.5% e +73.9%), no rali pós-eleição. Sem eles, a média cai para +0.78%.
- **Piora no tempo:** 2024 +5.22%, 2025 −0.23%, 2026 −1.05%. Mediana de +0.33%.
- **Conferência:** 6 trades (3 piores e 3 melhores) iguais aos da API da Binance.

Não refazer com outro percentil, prazo, a posição vendida ou só XRP/BTC. Próximo número livre: 162.

## 162. PRÉ-REGISTRO (21/12/2026, antes de olhar qualquer preço): comprar o fan token antes do jogo da Champions League

`monitor/replay_fan_tokens.py` (regra congelada no docstring).
- **Mecanismo:** atenção com data marcada. O calendário é público semanas antes, e o fan token tem livro pequeno, em que pouca compra move o preço.
- **Amostra:** jogos da Champions de 2020/21 a 11/2026 dos nove clubes com fan token no spot da Binance (PSG, JUV, BAR, ATM, CITY, ACM, ASR, LAZIO, PORTO). Datas conferidas em duas fontes, sem divergência. Preço desde a listagem de cada token.
- **Regra:** compra no spot 72 h antes do apito e vende 1 h antes, sem apostar no placar. Custo de 0.30%, porque o livro é fino.
- **Passa se** (IC95 por semana de jogo): líquido > 0, excesso sobre o BTC > 0 e excesso maior que o da mesma janela 7 dias antes, quando não há outro jogo da Champions por perto.
- **Limite conhecido:** o volume é pequeno; se passar, o tamanho da operação também será.

### Resultado do 162 (21/12/2026): NÃO PASSA (falha nos 3 critérios)

Tentativa única, log em `claude/estudo162.log`. 412 jogos, 345 trades em 90 semanas; 67 fora porque o token ainda não estava listado há 14 dias ou não tinha candle.

| Medida | Média | IC95 | Critério |
|---|---|---|---|
| Líquido | +0.00% | [−1.51, +1.57] | **falha** |
| Excesso sobre o BTC | −0.43% | [−1.81, +1.02] | **falha** |
| Excesso menos placebo de −7 dias (n=304) | +1.13% | [−0.65, +3.02] | **falha** |

- **Leitura:** não há alta confiável antes do jogo. O fan token perde do BTC em semana comum (placebo −1.57% [−2.71, −0.37]) e só cai um pouco menos antes do jogo.
- **A fama vem de 2021:** os três maiores ganhos são PSG x Barcelona (+99%), Milan x Liverpool (+81%) e PSG x Bayern (+66%), todos de 2021. Sem eles, a média é −0.72%. Mediana de −0.79%, 149/345 positivos.
- **Depois do jogo (descritivo):** de 1 h antes até 48 h depois do apito, −2.33% contra o BTC [−3.29, −1.43]. Parte é a queda normal do token (cerca de −1.1% nesse prazo, pela conta do placebo). Não dá para operar: dos nove clubes, só ASR tem perp na Binance, desde 05/2025.
- **Conferência:** 6 trades (3 piores e 3 melhores) iguais aos da API da Binance.

Família fan tokens encerrada. Não refazer com outro prazo, outro torneio ou só PSG/mata-mata. Próximo número livre: 163.

## 163. PRÉ-REGISTRO (21/12/2026, antes de olhar qualquer retorno depois do sinal): rotação de narrativa, comprar os atrasados do setor que disparou

`monitor/replay_rotacao_setor.py` (regra congelada no docstring).
- **Mecanismo:** a compra começa nos líderes de uma narrativa e depois procura "o próximo" do mesmo setor. O 33 só testou o BTC puxando as alts.
- **Amostra:** 542 perps cripto com setor na Binance, 01/2021 a 09/2026; 160 eventos em 105 semanas.
- **Sinal:** setor com 8 tokens ou mais sobe em média 3 pontos ou mais acima do resto no dia, com pelo menos 2 tokens em +20%.
- **Trade:** compra a cesta dos tokens do setor abaixo da mediana dele na abertura do dia seguinte e vende 3 dias depois. Custo de 0.18%; funding real só entra se passar sem ele.
- **Passa se** (IC95 por semana): líquido > 0; ganho sobre 10 tokens de outros setores que andaram parecido no dia do sinal > 0.18%; e as duas médias positivas em 2024–26.
- **Viés conhecido:** o setor é o rótulo de hoje e perps retirados há muito tempo não têm rótulo. O líquido absoluto sai otimista; a comparação sofre menos.

### Resultado do 163 (21/12/2026): NÃO PASSA (falha em 2 dos 3 critérios)

Tentativa única, log em `claude/estudo163.log`. 160 trades em 105 semanas, cesta média de 16 tokens.

| Medida | Média | IC95 | Critério |
|---|---|---|---|
| Líquido (sem funding) | +0.31% | [−1.70, +2.25] | **falha** |
| Atrasados menos parecidos de outros setores | +0.34% | [−0.41, +1.18] | **falha** |
| 2024–26 (n=103) | líquido +0.19%, diferença +0.15% | | ok |

- **Leitura:** o dinheiro não passa de forma confiável dos líderes para os atrasados. Eles andam nos 3 dias seguintes quase o mesmo que tokens de fora do setor.
- **Instável no tempo:** líquido de +4.42% em 2024 e −2.74% em 2025. Mediana de −0.12%, 78/160 positivos, pior −35.1%.
- **Descritivo:** comprar os líderes daria +1.90% bruto, com intervalo de −2.06 a +6.15; não é sinal.
- O funding não foi baixado, porque a regra já falha sem ele.

Não refazer com outro prazo, limiar, um setor só ou comprando os líderes (esse é o momentum dos estudos 45, 46 e 79). Próximo número livre: 164.

## Conferência do papel da competição (21/12/2026): a venda durante a competição ganha da mesma venda 30 dias antes?

`monitor/replay_competicao_placebo.py` → `claude/competicao_placebo.log`. Pedido do Gabriel depois do 158. Usa os 78 eventos de onde a regra saiu (estudo 108), dado já visto: **descritivo, não decide**. A regra e o critério do papel não mudam.

| Medida (vendido do anúncio+1h ao fim) | n | Média | IC95 |
|---|---|---|---|
| Excesso sobre os 20 majors (reproduz o 108) | 78 | +9.91% | [+2.52, +16.80] |
| Excesso da mesma venda 30 dias antes | 50 | −7.95% | [−20.38, +2.76] |
| **Excesso menos placebo** | 50 | **+16.15%** | **[+0.40, +33.04]** |
| idem, sem o pior placebo (BSB, −188%) | 49 | +12.27% | [−2.46, +27.63] |

- **Leitura:** na Binance, diferente da Bybit (158), o token não vinha caindo antes: o placebo dá até excesso negativo, e a diferença tem o IC acima de zero. Mas por pouco e graças a um squeeze no placebo. Sem ele o IC cruza zero; mediana da diferença +4.53%, positiva em 31/50.
- **Os 28 sem placebo:** tokens com perp há menos de 30 dias ou com outra competição perto. Dão excesso maior (+12.95%), coerente com a queda dos tokens novos (159).
- **No papel:** desde 21/12, cada trade fechado registra o excesso da mesma venda 30 dias antes (coluna "Placebo −30d", calculada com a API de 1 minuto). Simulação com o PIEVERSE reproduziu o estudo (+8.13% de excesso, +3.60% de placebo). Na leitura dos 30 trades, olhar essa diferença junto com o critério.

## 164. PRÉ-REGISTRO (21/12/2026, antes de olhar qualquer retorno): virada do mês em BTC e ETH

`monitor/replay_virada_mes_cripto.py` (regra congelada no docstring). Mesma regra do estudo 120 (B3, passou, em papel), nunca testada em cripto.
- **Mecanismo:** compras recorrentes programadas para o dia 1º, salário que entra na virada do mês, aportes de fundos e tesourarias.
- **Regra:** compra no fechamento (00:00 UTC) do penúltimo dia do mês e vende no fechamento do 3º dia do mês seguinte. Spot da Binance de 09/2017 a 11/2026, cerca de 110 meses; cada mês é a média de BTC e ETH. Custo de 0.18% e funding do perp quando existe.
- **Passa se** (IC95 por mês): líquido > 0, excesso sobre 4 dias médios fora da janela > 0, e líquido médio positivo em 2017–21 e em 2022–26.

### Resultado do 164 (21/12/2026): NÃO PASSA (falha nos 3 critérios)

Tentativa única, log em `claude/estudo164.log`. 110 meses (09/2017 a 10/2026).

| Medida | Média | IC95 |
|---|---|---|
| Líquido (BTC+ETH) | +1.28% | [−0.03, +2.58] |
| Excesso sobre 4 dias comuns | +1.14% | [−0.17, +2.45] |
| 2017–2021 | +3.63% | [+1.39, +5.85] |
| **2022–2026** | **−0.83%** | [−2.08, +0.35] |

- **Leitura:** a virada do mês rendeu em cripto até 2021 e acabou. De 2022 em diante, só 2023 e 2025 ficaram levemente positivos, e 2024 deu −2.93% por mês. É a mesma fragilidade do papel da B3 (120), que caiu para +0.05% em 2020–26.
- **Descritivos:** ETH +1.62% [+0.09, +3.24] contra BTC +0.94%, puxado pela primeira metade. Mediana de +0.59%, 60/110 positivos.
- **Conferência:** retornos de 07/2024 e 09/2021 iguais aos da API da Binance.

Não refazer com outra janela, só ETH ou só 2017–21. Próximo número livre: 165.

## 165. PRÉ-REGISTRO (21/12/2026, antes de cruzar com qualquer preço): posição dos fundos nos futuros de bitcoin e ether da CME

`monitor/replay_cot_cripto.py` (regra congelada no docstring).
- **Dado novo:** relatório COT (TFF) da CFTC, posições de gestores e de fundos alavancados nos futuros da CME. BTC desde 04/2018, ETH desde 04/2021. No ouro, o 142 não passou.
- **Sinal:** posição líquida sobre o open interest no percentil ≥ 90 ou ≤ 10 das 104 semanas anteriores, gerando quatro braços.
- **Trade:** perp da Binance, da segunda seguinte ao relatório por 7 dias. Custo de 0.18% e funding real.
- **Desenho:** até 2022 escolhe o sentido de cada braço; 2023–11/2026 decide, com os braços juntos.
- **Ajuste feito ao contar, antes do preço:** braço com menos de 10 trades no desenvolvimento fica fora. É o caso de "gestores baixo", com 4, porque não dá para estimar o sentido.
- **Passa se** (teste, IC95 por semana): líquido > 0 e ganho sobre a semana média do mesmo ativo > 0.

### Resultado do 165 (21/12/2026): NÃO PASSA

Tentativa única, log em `claude/estudo165.log`. O desenvolvimento escolheu vender com gestores altos ou alavancados altos e comprar com alavancados baixos (só este com IC acima de zero, +3.40%, n=39).

| Medida (teste, 2023 a 11/2026) | Média | IC95 |
|---|---|---|
| Líquido | −0.63% | [−1.77, +0.44] |
| Ganho sobre a semana média | −0.22% | [−1.38, +0.85] |

- **Leitura:** nada do que valia até 2022 se manteve. Os três braços deram líquido negativo no teste, inclusive "alavancados baixo" (−0.27%). Mediana de −0.11%, 93/192 positivos.
- **Por que faz sentido:** desde os ETFs à vista (2024), a posição vendida dos fundos alavancados é sobretudo arbitragem de base, e não aposta de direção. O mesmo vale para o ouro (142).
- **Conferência:** o pior e o melhor trade do teste iguais aos da API da Binance.

Família COT encerrada (ouro e cripto). Próximo número livre: 166.

## 166. PRÉ-REGISTRO (21/12/2026, antes de cruzar com qualquer preço): o token estreia na Coinbase, operar o perp da Binance por 72h

`monitor/replay_coinbase_listagem.py` (regra congelada no docstring); estreias em `monitor/coinbase_estreias.py`.
- **Dado novo:** primeira vela de 1h de cada ativo na Coinbase Exchange, em qualquer par (API pública, 852 produtos, deslistados inclusive; só o horário, nenhum preço).
- **Eventos:** estreia na Coinbase desde 03/2020 de ativo que já tinha perp USDT-M na Binance havia pelo menos 35 dias; fora BTC, ETH, stablecoin e não-cripto.
- **Contagem (feita antes de qualquer preço):** 109 eventos, 45 no desenvolvimento (2020–22) e 64 no teste (2023–26). Depois da correção das datas (ver abaixo): **110 eventos, 46 no desenvolvimento e 64 no teste**. Ficaram fora:
  - 182 com perp de menos de 35 dias ou aberto depois da Coinbase;
  - 20 que estrearam na Coinbase antes de 03/2020.
- **Trade:** entrada 2h depois do início da primeira vela (pelo menos 1h depois da abertura), saída 72h depois. Sem stop, custo de 0.18% e funding real.
- **Desenho:** o sinal do excesso bruto sobre o BTC no desenvolvimento escolhe o sentido (comprar ou vender). O teste decide.
- **Passa se** (teste, IC95 por mês): líquido > 0, excesso sobre o BTC > 0 e excesso menos placebo −30d > 0, os três com IC inteiro acima de zero (o critério do 158).
- **Erro de dado achado na 1ª rodada e corrigido (regra igual):** a API da Coinbase devolve velas de enchimento com volume zero antes da abertura, e às vezes uma vela "fantasma" à meia-noite com o agregado do dia. A 1ª rodada tomou essas velas como "primeira hora": 548 estreias à meia-noite, com entradas **antes** da abertura real (MON, por exemplo, em 23/11, com a listagem em 24/11 às 13h UTC). Essa rodada deu PASSA, mas não vale. Está guardada em `claude/estudo166_rodada_invalida.log`.
  - Correção: a primeira hora é a primeira vela com volume cuja hora seguinte também tem volume. As estreias passam a cair às 16–17h UTC (9h no Pacífico).
  - Os 110 eventos foram conferidos um a um, sem nenhum à meia-noite.
  - Regra, horizonte, sentido e critério ficam iguais. A rodada que vale é a seguinte, e é única.

### Resultado do 166 (21/12/2026): NÃO PASSA

Rodada única com as datas corrigidas, log em `claude/estudo166.log`. No desenvolvimento, 46 estreias de 2020–22 deram excesso bruto comprado de +3.76%, e por isso o sentido escolhido foi **comprar**.

| Medida (teste, 2023–26, n=64) | Média | IC95 |
|---|---|---|
| Líquido | −2.25% | [−5.16, +0.76] |
| Excesso sobre o BTC | −3.16% | [−5.79, −0.32] |
| Excesso − placebo −30d | −2.72% | [−8.52, +2.45] |

- **Leitura:** o "efeito Coinbase" comprado só existiu em 2020–21 (+12.7% em 2021). De 2022 em diante, a alta vem **antes** da abertura: o excesso nas 72h anteriores à entrada é de +8.1% no teste e +17.5% no desenvolvimento. Depois o token devolve, com excesso comprado de 7 dias de −7.1% [−11.4, −2.6].
  - Mediana do líquido −1.84%, 23/64 positivos. O melhor trade foi MON (+57%, a venda do token feita pela própria Coinbase).
- **Vender na abertura (o inverso)** teria dado lucro no teste, mas o desenvolvimento mandou comprar, e inverter agora seria escolher olhando o resultado. A venda de 7 dias só pode ser testada em estreias novas, a partir de 22/12/2026. A Coinbase lista ~35 tokens com perp antigo por ano.
- **Conferência:** o melhor (MON +57.27%) e o pior (LINEA −23.60%) trades iguais aos da API da Binance.
- Família "listagem em outra corretora": a Upbit (41, 109) e agora a Coinbase. O efeito de compra sumiu depois de 2021.

Próximo número livre: 167.

## Viabilidade de 21/12/2026, depois do 166: nenhuma ideia vira estudo 167

- **Retirada da Seed Tag e da Monitoring Tag da Binance (comprar):** é o inverso do 37, a única entrada de anúncio que durou 24h. **SEM AMOSTRA:** só 11 avisos de 2024 a 2026 (~40 tokens), e a retirada vale no mesmo dia do aviso. Com o IC agrupado por aviso, 11 grupos não bastam. Recontar quando passar de 30 avisos (no ritmo atual, ~2029).
- **Queima trimestral de BNB:** já descartada em 24/11. Não há fluxo de mercado (a Binance queima moedas que já são dela) nem data prévia exata.
- **Sinal antes da abertura na Coinbase:** as velas de volume zero **não** mostram quando o par foi criado. A API completa com velas vazias qualquer intervalo pedido. Não há gatilho antes da abertura.
- **Venda de 7 dias depois da abertura na Coinbase:** é a sobra descritiva do 166, escolhida depois de ver o dado, então só informativa.

| Venda de 7 dias | Líquido | Excesso sobre o BTC | Excesso − placebo −30d |
|---|---|---|---|
| Teste (2023–26, n=64) | +6.39% [+1.24, +10.97] | +7.13% [+2.58, +11.41] | +3.66% [−2.87, +11.84] |
| Desenvolvimento (2020–22, n=46) | −3.24% [−17.9, +9.5] | −2.54% | −0.64% |

  Mesmo quadro do 158: rende vendido, mas não vence o placebo (deriva das alts), e no desenvolvimento perde. **Não vai para papel.**

Próximo número livre continua 167.

## Viabilidade de 22/12/2026: réplicas do 87 fora da Binance e airdrop por foto — nenhuma vira estudo 167

- **OKB antes do OKX Jumpstart (réplica do 87):** a API `v5/support/announcements?annType=announcements-jumpstart` devolve só 10 avisos (01/2024 a 01/2025), página única. **SEM AMOSTRA.**
- **BGB antes do Bitget Launchpool (réplica do 87):** a API `v2/public/annoucements` só devolve as últimas ~3 semanas (35 avisos, o `cursor` não vai além). Sem histórico grátis. **SEM AMOSTRA.** Com o 157 (KuCoin, não passa), a família "token da corretora antes do launchpool" fica restrita ao 87 da Binance.
- **Comprar o token antes da foto de um airdrop para quem o detém ("Binance Will Support the X Airdrop for Y Holders"):** 53 títulos nos catálogos 48, 49, 93, 157 e 161, mas só ~20 eventos distintos de suporte com data de foto, quase todos de 2018–2021 e poucos com perp. **SEM AMOSTRA.**

Próximo número livre continua 167.

## 167. PRÉ-REGISTRO (22/12/2026, antes de cruzar qualquer ajuste com preço): ajuste grande de dificuldade do bitcoin, vender por 14 dias

`monitor/replay_dificuldade.py` (regra congelada no docstring). Ajustes da `mempool.space` (`/api/v1/mining/difficulty-adjustments/all`, cache `monitor/cache_anuncios/dificuldade.json`).
- **Mecanismo:** quando a dificuldade sobe muito, o minerador produz menos BTC pelo mesmo custo de energia. Os de margem apertada vendem mais das moedas que guardam até o próximo ajuste.
- **Evento:** ajuste de **+5% ou mais**. O limiar foi fixado pela distribuição das variações, sem preço: 72 ajustes de 09/2017 a 12/2026, cerca de 30% dos 247.
- **Regra:** vender BTC na abertura da 1ª hora cheia pelo menos 60 min depois do bloco do ajuste e recomprar 14 dias depois. Spot BTCUSDT 1h da Binance, custo de 0.18% e funding real do perp (recebido pelo vendido) a partir de 10/2019.
- **Controle:** ajustes negativos (< 0%) com a mesma venda.
- **Passa se** (bootstrap por evento, IC95): líquido > 0; excesso sobre 14 dias médios do BTC fora das janelas > 0; excesso do evento − excesso do controle > 0; e líquido médio positivo em 2017–21 e em 2022–26.
- **Descritivos:** limiar de +8%, horizonte de 7 dias, por ano, mediana e pior trade.
- **Expectativa:** baixa. O BTC oscila ~10% em 2 semanas, e com ~70 eventos o efeito precisaria passar de ~1,5% para aparecer.

### Resultado do 167 (22/12/2026): NÃO PASSA (falha nos 4 critérios)

Tentativa única, log em `claude/estudo167.log`. 71 eventos (o de 12/12/2026 ficou de fora, sem 14 dias) e 79 no controle.

| Medida | Média | IC95 |
|---|---|---|
| **Líquido (vendido 14d)** | **−1.43%** | [−5.16, +2.23] |
| Excesso sobre 14 dias médios | +0.25% | [−3.48, +3.93] |
| Excesso evento − controle | +1.44% | [−3.65, +6.64] |
| 2017–2021 | −1.56% | [−6.92, +3.63] |
| 2022–2026 | −1.22% | [−6.09, +3.37] |

- **Leitura:** não há venda de mineradores visível no preço depois de um ajuste grande. O excesso fica em zero, os anos se alternam sem padrão (2024 −12%, 2026 +5%), mediana de +0.43% e 38 de 71 positivos. A diferença para o controle tem o sinal esperado, mas é ruído (IC de ±5%).
- **Descritivos:** ajustes de +8% ou mais dão +0.63% [−6.0, +6.8] (n=32); com 7 dias, +0.11% líquido e +1.05% de excesso, ambos com IC cruzando zero.
- **Conferência:** os 3 trades extremos (02/2018 −47%, 12/2017 −35% e +29%) batem com a API da Binance.

Família mineração encerrada (hash ribbons sem amostra em 15/12; ajuste de dificuldade aqui). Não refazer com outro limiar, horizonte ou ajustes negativos comprados. Próximo número livre: 168.

## Viabilidade de 22/12/2026: estreia na Robinhood — SEM DADO CONFIÁVEL (não vira estudo 168)

- **API pública** (`nummus.robinhood.com/currency_pairs/`, sem login): 353 pares em USD, 94 negociáveis. O histórico (`api.robinhood.com/marketdata/forex/historicals/{id}/?interval=day&span=5year`) abre sem login, mas só vai até 12/2021, tem volume zero e preenche com velas `interpolated` antes do primeiro dado real.
- **O primeiro candle real não é a estreia.** É a entrada no catálogo, muitas vezes em lote: 49 tokens em 27/02/2025 e mais de 150 entre 28/11 e 01/12/2025, quase todos ainda não negociáveis. Conferido contra notícias:
  - XRP e PEPE: candle em 01/11/2024, estreia em 13/11/2024 (newsroom);
  - SUI: candle em 08/07/2025, estreia em ~12/08/2025;
  - HYPE: candle em 22/10/2025, estreia em 23/10/2025;
  - TON (código GRAM): candle em 20/11/2024, estreia em 28/08/2025.
- **EUA e UE misturados:** o resumo de 2025 da Robinhood fala em "mais de 45 ativos" nos EUA e "mais de 65" na UE. Os 94 negociáveis da API incluem os da UE, e a API não diz a região.
- **Sem fonte de datas:** as estreias são anunciadas em posts no X (@RobinhoodApp, sem acesso grátis) e em notícias esparsas que se contradizem (uma diz que HYPE, SOL, ADA e XRP estrearam juntos em 10/2025, o que é falso).
- **Amostra provável mesmo com as datas reconstruídas à mão:** ~35 estreias nos EUA de 2022 a 2026, sem contar BTC, ETH, as moedas antigas e as stablecoins, em lotes no mesmo dia (04/2022, 11/2024, 03/2025, 10/2025). Isso dá menos de 30 datas independentes. Ainda há sobreposição com as estreias da Coinbase do 166 (PEPE, por exemplo). **SEM AMOSTRA.**

Próximo número livre continua 168.

## 168. PRÉ-REGISTRO (22/12/2026, antes de olhar qualquer preço): vencimento mensal dos futuros de bitcoin da CME, reversão da janela de liquidação

`monitor/replay_vencimento_cme.py` (regra congelada no docstring).
- **Por que não repete o 118 e o 122:** esses estudos usam janelas de 24–48h em volta das 08:00 UTC (opções da Deribit). Aqui o alvo é a hora em que a CME forma o preço de liquidação: o BRR das 15:00 às 16:00 de Londres.
- **Mecanismo:** quem desmonta a base vende spot nessa hora para casar com a liquidação, e quem tem interesse no preço pode empurrar o índice. Às 16:00 a pressão acaba e o preço volta.
- **Vencimento:** última sexta-feira do mês, ou o dia útil anterior na Sexta-feira Santa e em 25/12. De 26/01/2018 a 27/11/2026, 107 vencimentos. O calendário foi conferido sem preço (29/03/2018, 24/12/2020, 28/03/2024, horário de verão de Londres).
- **Regra:** contra o sinal do retorno das 15:00 às 16:00 de Londres. Entrada às 16:00 e saída 4h depois. Spot BTCUSDT 1h da Binance, custo de 0.18% e funding do perp.
- **Placebo:** a mesma regra nas outras sextas-feiras.
- **Passa se** (bootstrap por evento, IC95): líquido > 0; vencimento − placebo > 0; e líquido médio positivo em 2018–21 e em 2022–26.
- **Descritivos:** saída em 1h e 24h, só trimestrais, |janela| ≥ 0.5%, ETH (desde 02/2021), por ano.
- **Expectativa:** baixa. Um efeito intradiário em major costuma dar ~0.09% bruto (56, 77, 78, 160), e o custo é de 0.18%.

### Resultado do 168 (22/12/2026): NÃO PASSA (falha em 2 de 3 critérios)

Tentativa única, log em `claude/estudo168.log`. 107 vencimentos e 357 sextas de placebo.

| Medida | Média | IC95 |
|---|---|---|
| **Líquido BTC 4h** | **+0.12%** | [−0.23, +0.45] |
| Bruto BTC 4h | +0.30% | [−0.05, +0.62] |
| Vencimento − placebo | +0.24% | [−0.15, +0.60] |
| 2018–2021 / 2022–2026 | +0.12% / +0.12% | ambos cruzam zero |

- **Leitura:** a reversão tem o sinal esperado e o bruto (+0.30%) é maior que o de costume para um efeito intradiário em major (~0.09%). Mas o custo leva metade, e nada se separa de zero nem do placebo. A janela do vencimento se move só um pouco mais que a das outras sextas (|0.72%| contra |0.66%|).
- **Descritivos (não decidem):** 1h dá −0.00% (vencimento − placebo +0.23% [−0.01, +0.45]); 24h dá −0.32%; trimestrais +0.11% (n=35); |janela| ≥ 0.5% +0.25% (n=54). No ETH, +0.16% líquido, e o vencimento − placebo dá +0.50% [+0.09, +0.90]. Esse é o único IC acima de zero, num descritivo escolhido sem correção, e o líquido absoluto continua cruzando zero.
- **Conferência:** o pior trade (25/10/2019, −12.6%, disparada da China) e o 2º pior (23/02/2018) batem com a API da Binance.

Família vencimento encerrada (118, 122, 124 e 168). Não rodar o ETH como estudo novo nem trocar o horizonte sobre estes vencimentos. Próximo número livre: 169.

## 169. PRÉ-REGISTRO (22/12/2026, antes de baixar qualquer livro ou preço): desequilíbrio do livro de ordens nos 20 maiores perpétuos

`monitor/replay_livro.py` (regra congelada no docstring).
- **Dado novo:** `data.binance.vision/data/futures/um/daily/bookDepth/`. A cada ~30 s, a profundidade acumulada do livro de −5 a −1% (compra) e de +1 a +5% (venda), em dólares. Cobre desde 01/01/2023, 1.044 perpétuos com deslistados. É a mesma medida do gravador, com quase 4 anos de histórico. O livro nunca foi estudado no projeto.
- **Universo:** os 20 perpétuos cripto de maior volume nos 30 dias anteriores, a cada dia, com deslistados (regra do 46).
- **Sinal:** desequilíbrio a ±1% na hora, (compra − venda) ÷ (compra + venda), na média das fotos. O gatilho é passar do percentil 95 ou ficar abaixo do 5 das 720 horas anteriores do próprio par (mínimo de 500 horas).
- **Trade:** entra na hora seguinte e sai 24h depois, com um trade aberto por par, custo de 0.18% e funding real.
- **Sentido:** o desenvolvimento (2023–24) escolhe entre "a favor do lado pesado" e "contra", pelo sinal do excesso bruto. O teste (01/2025 a 11/2026) decide.
- **Passa se** (teste, bootstrap por semana, IC95): líquido > 0; excesso sobre os outros do top 20 nas mesmas horas > 0; excesso − placebo (o mesmo trade 720h antes) > 0; e líquido médio positivo em 2025 e em 2026.
- **Descritivos:** desequilíbrio a 2% e a 5%, saída em 4h, só compras e só vendas, BTC+ETH contra o resto, por trimestre.
- **Expectativa:** incerta. Na literatura, o desequilíbrio do livro prevê segundos a minutos. Em 24h pode não sobrar nada.

## 170. PRÉ-REGISTRO (22/12/2026, antes de cruzar qualquer evento com preço): entrada forte de stablecoins numa rede, comprar o token nativo

`monitor/replay_stables_rede.py` (regra congelada no docstring). Dado novo: estoque diário de stablecoins por rede da DefiLlama (`stablecoins.llama.fi/stablecoincharts/{rede}`, cache em `monitor/cache_anuncios/stables_rede/`). O 51 só olhou a emissão total de USDT contra o BTC.
- **Mecanismo:** dinheiro novo em stablecoin chega a uma rede para comprar os ativos dela, e o token nativo é o primeiro comprado.
- **Evento:** rede com pelo menos US$ 50 mi em stablecoins e alta de 20% ou mais em 7 dias, de 2020 em diante, com no máximo um evento por rede a cada 14 dias. Contagem sem preço: **233 eventos em 37 redes**.
- **Trade:** compra o perp do token nativo na abertura de t + 25h (um dia de folga para a DefiLlama publicar) e vende 7 dias depois. Exige perp listado há 7 dias ou mais, custo de 0.18% e funding real.
- **Passa se** (bootstrap por semana, IC95): líquido > 0; excesso sobre o BTC > 0; excesso − placebo −30d > 0; e líquido médio positivo em 2020–23 e em 2024–26.
- **Riscos conhecidos:** a DefiLlama passar a contar uma stablecoin nova cria salto falso (dilui o efeito, não o cria), e o dinheiro pode entrar depois de o token já ter subido, o que o placebo mede.

## 171. PRÉ-REGISTRO (22/12/2026, antes de cruzar o índice com qualquer preço): medo extremo no índice de Medo e Ganância, comprar BTC por 14 dias

`monitor/replay_medo_ganancia.py` (regra congelada no docstring). Dado novo: `api.alternative.me/fng`, diário desde 02/2018 (cache `monitor/cache_anuncios/medo_ganancia.json`).
- **Mecanismo:** no medo extremo vende quem precisa; depois que os vendedores forçados saem, o preço volta.
- **Evento:** índice ≤ 20, primeiro dia, no máximo um a cada 14 dias. O limiar foi escolhido pela contagem, sem preço: 68 eventos (≤ 15 daria 39). Fica dentro da faixa "medo extremo" do próprio índice (< 25).
- **Trade:** compra BTC à 01:00 UTC do dia e vende 14 dias depois, custo de 0.18% e funding.
- **Passa se** (IC95 por evento): líquido > 0; excesso sobre 14 dias médios do BTC > 0; e líquido médio positivo em 2018–21 e em 2022–26.
- **Descritivos:** limiares 10 e 25, horizontes 7 e 30 dias, venda na ganância ≥ 80 (só 23 eventos).
- **Expectativa:** baixa. É sentimento da multidão, como a proporção de comprados e vendidos e o funding (27, 70, 71), que nunca passaram.

### Resultado do 171 (22/12/2026): NÃO PASSA (falha nos 3 critérios)

Tentativa única, log em `claude/estudo171.log`. 67 trades (o evento de 12/2026 ficou sem 14 dias).

| Medida | Média | IC95 |
|---|---|---|
| **Líquido 14d** | **+0.19%** | [−2.80, +3.33] |
| Excesso sobre 14 dias médios | −1.10% | [−4.10, +2.04] |
| 2018–2021 | +2.74% | [−2.21, +7.71] |
| **2022–2026** | **−2.29%** | [−5.89, +1.13] |

- **Leitura:** comprar no medo extremo rende menos que um dia qualquer. Funcionou até 2021 e virou depois (2022 −2.6%, 2026 −4.8%), como a virada do mês do 164. A mediana é −0.25%, com 32 de 67 positivos.
- **Descritivos:** medo ≤ 10 dá +4.84% [−1.6, +12.7] (n=24), com IC largo, e ≤ 25 dá excesso −2.31%. Com 7 e 30 dias, o excesso é negativo. Vender na ganância ≥ 80 perde −5.4% (n=23): ganância extrema seguiu subindo.

Família sentimento encerrada (27, 70, 71, 171). Não refazer com outro limiar ou horizonte. Próximo número livre: 172.

### Resultado do 170 (22/12/2026): NÃO PASSA (falha nos 4 critérios)

Tentativa única, log em `claude/estudo170.log`. Dos 233 eventos, 204 tinham perp e preço (31 redes).

| Medida | Média | IC95 |
|---|---|---|
| **Líquido 7d** | **+0.13%** | [−2.89, +3.50] |
| Excesso sobre o BTC | +0.53% | [−2.22, +3.75] |
| Excesso − placebo −30d | −1.64% | [−5.62, +2.43] |
| 2020–2023 / 2024–2026 | +7.66% (n=45) / **−2.00%** (n=159) | |

- **Leitura:** a entrada de stablecoins numa rede não antecipa o token nativo. O placebo de 30 dias antes rende mais que o evento: o dinheiro chega depois de o token já ter subido. A mediana é −1.49%, com 94 de 204 positivos. 2020–23 é puxado por poucos casos grandes (MATIC 04/2021 +160%), e a época recente, com a maioria dos eventos, é negativa.
- **Descritivos:** 3 dias +1.00% [−0.97, +3.21]; 14 dias +0.21%; alta ≥ 50% −0.70% (n=61); sem a XRPL +0.12%. O excesso por rede vai de −18% a +25%, sem padrão.
- **Conferência:** o melhor trade (MATIC 23/04/2021, +160.2%) e o pior (APT 16/12/2024, −35.8%) batem com a API da Binance.

Não refazer com outro limiar, horizonte ou subconjunto de redes. Próximo número livre: 172.


### Resultado do 169 (22/12/2026): NÃO PASSA (falha nos 4 critérios)

Log `claude/estudo169.log`. São 15.660 trades em 238 pares (8.267 no desenvolvimento e 7.393 no teste). No desenvolvimento, o excesso "a favor do lado pesado" deu +0,043% (IC [−0,088, +0,171]), quase zero. Pela regra, o teste operou a favor.

| Teste 2025-01 a 2026-11 | Média | IC95 |
|---|---|---|
| **Líquido** | **−0,457%** | [−0,663, −0,254] |
| Excesso sobre o top 20 | −0,085% | [−0,305, +0,122] |
| Excesso − placebo −720h | −0,109% | [−0,491, +0,289] |
| 2025 / 2026 | −0,418% / −0,498% | |

- **Leitura:** o desequilíbrio do livro a ±1% não prevê o retorno de 24h, nem a favor nem contra. O excesso fica em zero, e o líquido é negativo porque o custo e a direção pagam sem compensação. 7 de 8 trimestres são negativos, e a mediana é −0,28% (3.469 de 7.393 positivos).
- **Descritivos (não decidem):** só compras −0,73% e só vendas −0,19%. BTC+ETH −0,19% [−0,42, +0,03]. A 2% o excesso fica em −0,02%, a 5% em −0,07%, e com saída em 4h em −0,04% [−0,10, +0,01]. Zero em todos os níveis e prazos.
- **Dado conferido:** os 3 trades extremos batem com a API da Binance. SIREN em 03/04/2026 subiu +266,32% vendido (o pior trade, −271%), MYX em 07/09/2025 +220,77% vendido, e SIREN em 27/03/2026 +113,72% comprado.
- **Não variar** o nível, a janela do percentil ou o horizonte sobre 2023–26. O sentido contrário (o livro pesado de venda prevê alta, como no artigo do SNB de 2026) também não, porque seria escolha depois de ver o teste. O 172 usa o mesmo arquivo, mas com outra medida (o tamanho do livro, não o lado).

## 172. PRÉ-REGISTRO (22/12/2026, antes de baixar a profundidade e de cruzar com preço): saída dos formadores de mercado

`monitor/replay_formadores.py` (regra congelada no docstring). Tentativa única.
- **Hipótese:** quando a profundidade do livro de um token cai pela metade em relação ao próprio histórico, bem mais que a dos outros grandes e sem o preço ter desabado, é sinal de que o formador de mercado está saindo. O token rende pior depois. O sentido é fixo: **vender**.
- **Dado:** o mesmo `bookDepth` do 169. O 169 só guardou o desequilíbrio, então aqui se baixa de novo e se guarda a profundidade diária P(d) = média de N(−1%) + N(+1%) em dólares (53.357 arquivos-dia, ~3,5h).
- **Universo:** os 20 maiores perpétuos de cada dia (ranking do 169).
- **Sinal ao fim do dia d:** R = média de P em d−6..d ÷ mediana de P em d−66..d−7. R_rel = R ÷ mediana do R dos outros pares do top 20. Dispara com R_rel ≤ 0,5 e preço de 7 dias entre −10% e +10%.
- **Trade:** vende em d+1 01:00 UTC e recompra 7 dias depois. Um trade aberto por par, custo de 0,18% e funding real. Excesso sobre a média dos outros pares do top 20. Placebo: o mesmo trade 720h antes.
- **Amostra:** entradas de 15/03/2023 a 23/11/2026. Com n < 30, fica SEM AMOSTRA.
- **Passa se:** líquido, excesso e excesso − placebo com IC95 inteiro acima de zero, e líquido médio positivo em 2023–24 e em 2025–26.
- **Descritivos (não decidem):** limiar de 0,67, saída em 3 dias, sem o filtro de preço, profundidade a 2%, o inverso (comprar com R_rel ≥ 2) e BTC+ETH contra o resto.
- **Ressalva fixa:** no top 20 o formador raramente sai, então pode faltar amostra ou o efeito ser pequeno.

### Resultado do 172 (24/12/2026, registrado em 28/12): SEM AMOSTRA

Log `claude/estudo172.log`. Só 17 trades em 238 pares (o mínimo era 30), como a ressalva do pré-registro previa: no top 20 o formador raramente sai. Líquido +6,87% [+1,88, +11,78] e excesso +5,82% [+0,13, +11,13], mas excesso − placebo −9,61% [−33,3, +14,7]. 15 dos 17 são de 2025–26. Não decide nada. **Não baixar o limiar nem ampliar o universo para completar a amostra** depois de ter visto este número.

## 173. PRÉ-REGISTRO (22/12/2026, antes de baixar candles de spot e de olhar retorno): quem puxou o movimento, o spot ou o perpétuo

`monitor/replay_spot_perp.py` (regra congelada no docstring). Tentativa única.
- **Hipótese (tese comum de trader):** compra agressora no spot é demanda real, sem alavancagem, e o movimento continua. Um movimento puxado pelo perpétuo devolve quando as posições alavancadas fecham. Os estudos 68 e 69 olharam só o delta do perpétuo. Aqui a medida é a diferença entre o fluxo agressor do spot e o do perpétuo da mesma moeda.
- **Dado:** candles diários mensais de spot e de perpétuo do data.binance.vision (volume e volume comprado a mercado). O par spot tem o mesmo nome ou o nome sem o prefixo 1000000/1000/1M.
- **Universo:** os 20 maiores de cada dia (ranking do 169), só os que têm spot.
- **Fluxo:** f = (2 × compra agressora − volume) ÷ volume em cada mercado. dif = f_spot − f_perp.
- **Evento:** dia com |retorno do perpétuo| ≥ 2 desvios dos 30 dias anteriores. Se dif está no percentil 80 ou acima dos 60 dias anteriores do par, "o spot puxou" e o trade segue o movimento. Se está no percentil 20 ou abaixo, "o perpétuo puxou" e o trade vai contra.
- **Trade:** entra em d+1 01:00 UTC e sai 72h depois. Um trade aberto por par, custo de 0,18% e funding real. Excesso sobre a média dos outros pares do top 20. Placebo: o mesmo trade 720h antes.
- **Amostra:** entradas de 01/03/2023 a 11/2026. Com n < 30, fica SEM AMOSTRA.
- **Passa se:** líquido, excesso e excesso − placebo com IC95 inteiro acima de zero, e líquido médio positivo em 2023–24 e em 2025–26.
- **Descritivos (não decidem):** só "spot puxou", só "perpétuo puxou", dias de alta contra dias de queda, saída em 24h e em 7 dias, evento a 1,5 desvio e BTC+ETH contra o resto.

### Resultado do 173 (28/12/2026): NÃO PASSA (2 de 4 critérios), por um fio

Log `claude/estudo173.log`. Rodada com os preços pré-carregados até 30/11 (o script baixava de novo os diários de dezembro, que a regra não usa); regra intacta.

| 508 trades, 03/2023 a 11/2026 | Média | IC95 | Critério |
|---|---|---|---|
| **Líquido** | **+0,970%** | [−0,017, +1,968] | falha por 0,017 |
| Excesso sobre o top 20 | +0,668% | [+0,025, +1,329] | ok |
| Excesso − placebo −720h | +0,649% | [−0,308, +1,585] | falha |
| 2023–24 / 2025–26 | +0,712% / +1,257% | | ok |

- **Leitura:** melhor resultado direcional desde o 46. A mediana é zero (+0,008%, 254 de 508 positivos): o ganho vem da cauda.
- **Contra:** o 55 testou a mesma tese em 1h e saiu ao contrário. O 46 também falhou por um fio e perdeu no papel.
- **Descritivos (não decidem):** "spot puxou" tem excesso de +1,07% [+0,27, +1,91]; "perpétuo puxou", −0,02%. BTC+ETH −1,23% líquido; o resto +1,38%.
- **Não variar** sobre 2023–26 (só spot, sem BTC/ETH, só quedas seriam escolha depois de ver o dado). O teste honesto é a regra igual em 2020–22, que ela nunca viu: estudo 174.

## 174. PRÉ-REGISTRO (28/12/2026, antes de baixar os candles de 2020–22 e de olhar retorno): repetição do 173 em dado novo

`monitor/replay_spot_perp_2020.py` (regra congelada no docstring). Tentativa única.
- **Regra:** a do 173, sem nenhuma mudança (o script importa a função `trades()`). Entradas de 01/03/2020 com saída antes de 01/03/2023.
- **Única diferença:** a lista de perpétuos inclui os que morreram antes de 2023 (LUNA, SRM), que o arquivo usado no 173 não tem.
- **Passa se:** (1) só na repetição, média acima de zero no líquido, no excesso e no excesso − placebo; (2) juntando 173 e 174 (2020–26), os três com **IC97,5** inteiro acima de zero, porque é a segunda olhada na mesma regra; (3) líquido médio positivo em 2020–21 e em 2022–02/2023. Com n < 30, SEM AMOSTRA.
- **Se falhar:** a tese "quem puxou o movimento" fica encerrada (55, 173, 174).

### Resultado do 174 (28/12/2026): NÃO PASSA (falha nos 3 critérios)

Log `claude/estudo174.log`. São 480 trades em 96 pares; os 508 do 173 foram reproduzidos exatamente na mesma rodada.

| | n | Líquido | Excesso | Excesso − placebo |
|---|---|---|---|---|
| **Só a repetição (2020–22), IC95** | 480 | +0,16% [−1,54, +1,92] | −0,16% [−1,20, +0,84] | −0,63% [−2,16, +0,83] |
| 173 + 174 (2020–26), IC97,5 | 988 | +0,58% [−0,50, +1,70] | +0,27% [−0,44, +0,95] | +0,03% [−0,97, +0,99] |

- **Leitura:** em dado novo o efeito do 173 some. O excesso muda de sinal e, sem os 3 maiores trades, o líquido fica em −0,28%. 2020–21 deu +1,06%, 2022 em diante −1,30%.
- **Descritivo:** "spot puxou" segue com excesso positivo (+0,69%), mas com IC [−0,68, +2,19]. Não é prova.
- **Família "quem puxou o movimento" encerrada** (55, 173, 174). Não testar só o lado do spot sobre 2020–26.

## 175. PRÉ-REGISTRO (28/12/2026, antes de olhar qualquer retorno depois do evento): pump coreano, vender quando a alta vem da Upbit

`monitor/replay_pump_coreano.py` (regra congelada no docstring). Tentativa única. Antes do registro só contei eventos.
- **Hipótese:** no spot em won não há venda a descoberto nem arbitragem fácil, e o público é varejo. Quando a alta vem desse público, o preço passa do ponto e devolve. Sentido fixo: **vender**.
- **Por que não repete:** o 53 usou o prêmio numa carteira long-short; o 79 vendeu qualquer pump; o 41 e o 109 são sobre listagem. Aqui a medida é a fatia do volume coreano, dado nunca usado.
- **Evento:** perpétuo sobe ≥ 10% no dia, a fatia da Upbit (volume em moedas ÷ volume do perpétuo) é ≥ 3× a mediana dos 30 dias anteriores e o volume na Upbit é ≥ US$ 5 milhões.
- **Trade:** vende em d+1 01:00 UTC, recompra 72h depois, sem stop. Custo de 0,5% e funding real. Entradas de 01/2021 a 11/2026.
- **Controle:** altas do mesmo tamanho (faixas de 10–15%, 15–25% e 25%+) nas mesmas moedas, com fatia coreana ≤ 1× a mediana.
- **Passa se:** líquido, excesso sobre vender o top 20 e excesso − controle com IC95 inteiro acima de zero, e líquido médio positivo em 2021–23 e em 2024–26. Com n < 30, SEM AMOSTRA.
- **Ressalvas fixas:** moedas que a Upbit removeu não têm histórico (viés contra a hipótese). Sem stop, a cauda de squeeze aparece inteira: olhar o pior trade.

### Resultado do 175 (28/12/2026): NÃO PASSA (falha nos 4 critérios)

Log `claude/estudo175.log`. São 250 pares com mercado em won, 541 eventos, 470 trades em 164 semanas e 1.309 trades de controle.

| | Média | IC95 |
|---|---|---|
| **Líquido** | **−0,17%** | [−1,76, +1,38] |
| Excesso sobre vender o top 20 | +0,46% | [−0,95, +1,77] |
| Excesso − controle (alta igual sem os coreanos) | +0,89% | [−0,81, +2,50] |
| 2021–23 / 2024–26 | −1,12% / +0,27% | |

- **Leitura:** o quadro dos estudos de venda de pump se repete. O trade típico ganha (mediana +2,64%, 277 de 470 positivos), mas a cauda de alta come tudo (CHZ em 03/2021, −120%). A direção contra o controle é a esperada, sem prova.
- **Descritivos (não decidem):** com alta ≥ 15%, excesso de +1,87% [+0,17, +3,60], mas líquido de +1,03% com IC cruzando zero. É um de vários recortes, visto depois do resultado.
- **Não variar** limiar, prazo ou stop sobre estes eventos.

## 176. PRÉ-REGISTRO (28/12/2026, antes de cruzar qualquer juro com preço): juros de empréstimo da OKX disparam, vender o perpétuo

`monitor/replay_juros_okx.py` (regra congelada no docstring). Tentativa única. Antes do registro só vi uma amostra de juros: 14% das janelas de 100 h em 60 moedas têm pico ≥ 50% ao ano.
- **Hipótese:** o motivo comum para tomar uma alt emprestada é vendê-la a descoberto no spot. Juro alto é gente pagando caro para ficar vendida. Em ações, aluguel caro precede retorno pior. Sentido fixo: **vender**.
- **Contra:** o funding extremo já falhou (27, 103, 104, 115), e o funding negativo dessas moedas é pago pelo vendido. Também se toma emprestado por farm, sem opinião de preço.
- **Dado novo:** `lending-rate-history` da OKX sem informar moeda devolve todas daquela hora, inclusive as removidas depois (sem viés de sobrevivência). Leitura de 4 em 4 horas desde 01/03/2022; campo `rate`, juro anual de quem toma emprestado.
- **Universo:** moedas com perpétuo na Binance e volume médio de 30 dias ≥ US$ 10 milhões/dia.
- **Evento:** juro ≥ 50% ao ano, sem leitura ≥ 50% nas 168 h anteriores.
- **Trade:** vende uma hora depois da leitura, recompra em 72 h, sem stop. Custo de 0,5% e funding real. Entradas de 15/03/2022 a 11/2026.
- **Passa se:** líquido, excesso sobre vender a média das outras moedas do universo e excesso − placebo de −720 h com IC95 inteiro acima de zero, e líquido médio positivo em 2022–24 e em 2025–26. Com n < 30, SEM AMOSTRA.

### Resultado do 176 (28/12/2026): NÃO PASSA (falha nos 4 critérios)

Log `claude/estudo176.log`. São 1.829 trades, 208 pares e 237 semanas, com as moedas que a OKX removeu depois.

| Vendido por 72 h | Média | IC95 |
|---|---|---|
| **Líquido** | **−1,04%** | [−2,04, −0,01] |
| Excesso sobre vender o universo | +0,09% | [−0,42, +0,59] |
| Excesso − placebo −720 h | +0,13% | [−0,54, +0,79] |
| 2022–24 / 2025–26 | −1,15% / −0,87% | |

- **Leitura:** juro alto para tomar a moeda emprestada não prevê queda. O excesso é zero com IC estreito (±0,5%), ou seja, não é falta de amostra: se existisse um efeito que pagasse o custo, teria aparecido. O resultado das ações não se transfere.
- **Descritivos:** pico ≥ 100% dá o mesmo zero (+0,20%). Em 24 h o excesso é +0,32% [+0,01, +0,63], menor que o custo de 0,5%. O funding cobra 0,30% do vendido por trade.
- **Família funding e empréstimo encerrada** (27, 103, 104, 115, 135, 176). Não testar o lado comprado sobre estes eventos.

## 177. PRÉ-REGISTRO (28/12/2026, antes de olhar qualquer preço): a Binance paga rendimento extra a quem trava a moeda, comprar

`monitor/replay_earn.py` e `monitor/avisos_earn.py` (regra congelada nos docstrings). Tentativa única. Antes do registro só vi títulos, datas e volumes.
- **Hipótese:** a mesma do 87 (BNB antes do Launchpool), a única regra comprada de anúncio que passou. Para receber o rendimento é preciso ter a moeda: quem não tem compra, e o que é travado sai da oferta. Sentido fixo: **comprar**.
- **Contra:** há limite por pessoa, boa parte já tinha a moeda, e a promoção pode vir em moeda fraca.
- **Correção da varredura de 15/12:** a família tinha sido descartada olhando só um mês ("quase tudo em stablecoin"). No histórico são 247 avisos desde 2019.
- **Eventos:** escolhidos só pelo título. Uma única moeda, e a moeda travada é ela mesma ("trave ETH e ganhe X" fica fora). Qualquer moeda com par USDT à vista, inclusive as deslistadas depois; exigir perpétuo escolheria as que deram certo.
- **Elegíveis:** 35 dias de vida ou mais e volume médio de 30 dias entre US$ 1 e 200 milhões/dia: **162 avisos, 127 moedas, 133 semanas**.
- **Trade (à vista, sem funding):** compra na primeira abertura de hora a partir de 60 min depois do aviso, vende 72 h depois. Custo de 0,5%.
- **Passa se:** líquido, excesso sobre 20 moedas sorteadas da mesma faixa de volume e excesso − placebo de −720 h com IC95 inteiro acima de zero, e líquido médio positivo em 2020–22 e em 2023–26. Com n < 30, SEM AMOSTRA.

### Resultado do 177 (28/12/2026): NÃO PASSA (falha nos 4 critérios)

Log `claude/estudo177.log`. São 162 trades, 127 moedas e 133 semanas.

| Comprado por 72 h | Média | IC95 |
|---|---|---|
| **Líquido** | **−2,05%** | [−4,12, +0,10] |
| Excesso sobre moedas parecidas | −0,90% | [−2,22, +0,43] |
| Excesso − placebo −720 h | −0,48% | [−2,30, +1,30] |
| 2020–22 / 2023–26 | −2,04% / −2,06% | |

- **Leitura:** a promoção não puxa o preço. O sinal é o contrário do esperado, com 63 de 162 positivos e mediana de −3,15%. O mecanismo do 87 não se estende às moedas promovidas.
- **Visto depois do resultado (não decide):** em 7 dias a moeda fica 2,66% abaixo das parecidas (IC95 [−4,68, −0,56]). Contra o placebo a diferença é de 2,80%, com IC cruzando zero por pouco ([−5,99, +0,23]). Vender é a direção dos estudos 91 e 108, mas aqui foi escolhida depois de ver o dado. **Não testar sobre estes 162 avisos.** Só valeria como regra nova em avisos de outra corretora.
- **Cuidado de dado:** a COCOS trocou 1.000 por 1 em 01/2021 e aparece com +96.103% no spot. Isso distorceu só o placebo de 7 dias, já corrigido. Em estudos com moedas pequenas à vista, conferir retornos acima de 1.000%.

## 178. PRÉ-REGISTRO (28/12/2026, antes de olhar qualquer preço destes avisos): promoção de rendimento na KuCoin, Bybit ou OKX, vender por 7 dias

`monitor/replay_earn_venda.py` e `monitor/avisos_earn_outras.py` (regra congelada nos docstrings). Tentativa única, aprovada pelo Gabriel em 28/12.
- **Origem:** no 177, a moeda promovida pela Binance ficou 2,66% abaixo das parecidas em 7 dias. Isso foi visto depois do resultado, então só vale se repetir em avisos independentes. Sentido e prazo ficam fixos: **vender, 7 dias**.
- **Eventos:** escolhidos só pelo título, entre 14.399 avisos da KuCoin (desde 2020), 9.359 da Bybit e 920 da OKX. Uma única moeda, travada ela mesma. Fora: moeda promovida pela Binance a até 14 dias e repetição em menos de 7 dias.
- **Elegíveis:** perpétuo da Binance com 35 dias ou mais e volume médio de 30 dias entre US$ 5 milhões e US$ 1 bilhão/dia: **82 avisos** (47 KuCoin, 18 Bybit, 17 OKX).
- **Trade:** vende o perpétuo na primeira abertura de hora a partir de 60 min depois do aviso, recompra 168 h depois, sem stop. Custo de 0,5% e funding real.
- **Passa se:** líquido, excesso sobre vender 20 perpétuos sorteados da mesma faixa e excesso − placebo de −720 h com IC95 inteiro acima de zero, e líquido médio positivo em 2020–23 e em 2024–26. Com n < 30, SEM AMOSTRA.
- **Ressalva fixa:** poder baixo. Com 82 trades de 7 dias em alts, só um efeito de uns 3% ou mais apareceria com clareza. Um "não passa" aqui não prova que o efeito não existe.

### Resultado do 178 (28/12/2026): NÃO PASSA (falha nos 4 critérios)

Log `claude/estudo178.log`. São 82 trades, 50 moedas e 65 semanas.

| Vendido por 7 dias | Média | IC95 |
|---|---|---|
| **Líquido** | **−0,90%** | [−5,67, +3,55] |
| Excesso sobre vender parecidas | −1,22% | [−5,13, +2,20] |
| Excesso − placebo −720 h | +0,73% | [−5,43, +8,45] |
| 2020–23 / 2024–26 | +0,02% / −1,31% | |

- **Leitura:** a queda vista no 177 não se repete em avisos independentes; o excesso sai até do lado contrário. Como o registro avisava, o teste é fraco (IC de ±4 a 5 pontos): ele não confirma a pista, mas também não prova que ela é zero.
- **Cauda de sempre:** a mediana é positiva (+3,27%, 49 de 82), e três altas de +35% a +81% em 7 dias (SENT, SPX, BONK) comem o ganho.
- **Descritivo:** Bybit +7,06% líquido (n=18) e OKX −7,81% (n=17). São amostras pequenas em sentidos opostos: ruído. Não separar por corretora.
- **Família "promoção de rendimento" encerrada** (177 e 178).

Próximo número livre: 179.

## 179 a 181. PRÉ-REGISTRO (29/12/2026, antes de olhar qualquer retorno depois do sinal): máxima histórica, força relativa na queda e fraqueza relativa na alta

`monitor/replay_maxima_forca.py` (regras congeladas no docstring). Uma tentativa cada. Antes do registro só contei eventos. Candles diários de 674 perpétuos cripto da Binance, inclusive deslistados, até 30/11/2026, sem ouro tokenizado.

| | 179 | 180 | 181 |
|---|---|---|---|
| **Sinal** | Fechamento acima do maior fechamento da história, feito há 30 dias ou mais | BTC cai ≥ 5% no dia: as 5 que mais seguraram entre as 50 de maior volume | BTC sobe ≥ 5% no dia: as 5 que menos subiram entre as 50 |
| **Trade** | Comprar, 14 dias | Comprar, 7 dias | Vender, 7 dias |
| **Hipótese** | Ninguém está preso no prejuízo esperando empatar para vender | Há comprador absorvendo a queda | Há vendedor segurando a alta |
| **Custo** | 0,5% + funding real | 0,3% + funding real | 0,3% + funding real |
| **Controle** | Rompimento comum de 30 dias, com o preço ainda ≤ 70% da máxima histórica e alta do dia parecida | As 5 mais fortes, 14 dias antes | As 5 mais fracas, 14 dias antes |
| **Amostra** | 368 eventos, 220 moedas, 150 semanas | 62 dias, 310 trades | 81 dias, 405 trades |

- **Por que não repete:** 34, 45, 46 e 62 rompem máximas de 20 a 55 dias sem olhar se há oferta presa acima. Os estudos de momentum (16, 18, 163) não condicionam ao dia de estresse do mercado.
- **Entrada:** abertura do dia seguinte ao sinal (00:00 UTC). Sem stop.
- **Passa se (tudo junto):** líquido, excesso sobre a média das 50 de maior volume e excesso − controle com IC95 inteiro acima de zero (bootstrap por semana), e líquido médio positivo em 2020–23 e em 2024–26. Com n < 30 trades ou < 20 semanas, SEM AMOSTRA.
- **Ressalva fixa:** são três testes na mesma rodada, então um PASSA no limite é fraco. Os trades do mesmo dia andam juntos, e o que vale é o número de semanas.
- **Descartado na viabilidade:** réplica da Monitoring Tag no selo de alerta da Bithumb. A API oficial só devolve os 5 avisos mais recentes e ignora a paginação. SEM DADO.

## 182. PRÉ-REGISTRO (29/12/2026, antes de olhar qualquer retorno destes eventos): repetição do 179 em moedas à vista que ele não usou

`monitor/replay_maxima_spot.py` (regra congelada no docstring). Tentativa única.
- **Por quê:** o 179 passou nos 4 critérios, mas é um entre cerca de 180 estudos, e um PASSA por sorte era esperado. Aqui a mesma regra roda sem ajuste em eventos novos.
- **Eventos:** pares USDT à vista da Binance, inclusive deslistados, só quando a moeda não era elegível no 179 (sem perpétuo, ou perpétuo com menos de 60 dias) e a 14 dias ou mais de um evento dele. **225 eventos, 163 moedas, 91 semanas**; 160 com 5 ou mais controles.
- **Muda só o necessário:** volume médio ≥ US$ 1 milhão/dia (no 179 eram 5) e sem funding. Compra na abertura do dia seguinte, vende 14 dias depois, custo de 0,5%.
- **Leitura fixada antes:** CONFIRMA se o líquido e o excesso − controle tiverem IC95 inteiro acima de zero. NÃO CONFIRMA se uma das duas médias for ≤ 0. No meio, INCONCLUSIVO.
- **Ressalva fixa:** 150 dos 225 eventos são de 2021, ano de alta geral. Por isso o excesso − controle pesa mais que o líquido.

### Resultado do 179 (29/12/2026): PASSA nos 4 critérios

Log `claude/estudo179_181.log`; auditoria `claude/estudo179_auditoria.log`. São 368 trades, 220 moedas e 142 semanas.

| Comprado por 14 dias | Média | IC95 |
|---|---|---|
| **Líquido** | **+9,80%** | [+3,34, +16,70] |
| **Excesso sobre as 50 maiores** | **+6,72%** | [+1,43, +12,71] |
| **Excesso − rompimento comum** | **+8,96%** | [+3,52, +15,41] |
| 2020–23 / 2024–26 | +9,15% / +10,42% | |

- **O ganho vem de poucos trades.** Mediana de −3,08%, 172 de 368 positivos. Sem os 10 maiores, o líquido cai para +3,87%; sem os 20 maiores, +0,55%. Quem pula sinais pode perder justamente os que pagam.
- **Auditoria (descritiva):** entrar 1 h, 6 h ou 24 h depois dá +9,44%, +10,09% e +7,97%, todos com IC acima de zero. Com custo de 1,5%, +8,80%. Agrupando por mês, os três IC95 seguem acima de zero. Os 10 maiores ganhos batem com os candles de 1 h.
- **Ponto fraco:** sem os 3 melhores meses, o líquido é +5,10% com IC tocando o zero ([−0,09, +10,62]).
- **Risco no caminho:** o pior ponto mediano é de −19%, e em 1 de cada 10 trades passa de −54%. Não serve com alavancagem.
- **A hipótese é aproximada.** A máxima é a do histórico na Binance. FLOKI (+426%) já tinha negociado mais alto fora dela em 2021, então "ninguém preso no prejuízo" não vale para todos os casos.

### Resultados do 180 e do 181 (29/12/2026): NÃO PASSAM (falham nos 4 critérios)

| | Líquido | Excesso | Excesso − placebo |
|---|---|---|---|
| 180, comprar as fortes na queda (n=310) | −1,19% [−5,03, +2,89] | −0,07% [−2,87, +3,35] | +0,61% [−2,89, +4,41] |
| 181, vender as fracas na alta (n=405) | −1,64% [−4,63, +1,31] | +1,23% [−0,65, +3,01] | −0,75% [−3,46, +1,90] |

Segurar a queda ou ficar para trás na alta não prevê a semana seguinte. Família encerrada.

### Resultado do 182 (29/12/2026): CONFIRMA pelo critério, com ressalva séria

Log `claude/estudo182.log`; recorte por época em `claude/estudo179_recente.log`. São 225 trades, 163 moedas e 91 semanas.

| Comprado por 14 dias, à vista | Média | IC95 |
|---|---|---|
| **Líquido** | **+18,19%** | [+2,91, +34,13] |
| **Excesso − rompimento comum** | **+14,88%** | [+1,55, +29,32] |
| Excesso sobre o mercado (não decidia) | +5,31% | [−3,13, +14,67] |

- **A confirmação é de 2020–21.** De 2022 a 2026 são só 41 trades, com líquido de −5,64% [−15,75, +6,24]. A amostra é pequena para concluir, mas não apoia a regra nas moedas à vista de hoje.
- **No perpétuo o quadro é o contrário:** de 2022 a 2026 são 209 trades, líquido de +9,53% [+1,14, +18,37] e excesso − controle de +13,23% [+5,88, +21,24]. As moedas que ficam só no spot hoje são as menos disputadas, mas essa explicação veio depois do dado.
- **Não é prova totalmente independente:** as moedas e datas são outras, mas o mercado de 2021 é o mesmo do 179.

**Conclusão da rodada:** o 179 é o resultado direcional mais forte do projeto e vai para o papel se o Gabriel aprovar. Um PASSA em cerca de 180 estudos ainda pode ser sorte. **Não variar** prazo, base, volume ou stop sobre estes eventos.

Próximo número livre: 183.

### Papel do 179 (ligado em 29/12/2026, aprovado pelo Gabriel)

`monitor/maxima_paper.py` → `claude/maxima-paper.md`, no workflow horário.
- **Regra:** a do estudo, congelada no docstring. Todos os sinais entram, sem limite de posições e sem alavancagem.
- **Conferência antes de ligar:** o histórico inteiro passou pela função do papel e deu os mesmos 368 sinais do estudo. Um ciclo completo com preços da API (PIEVERSE, 11/2026) bateu no líquido e no excesso.
- **Leitura fixada antes do 1º trade:** com 60 trades fechados (cerca de 1 ano), líquido ou excesso médio ≤ 0 encerra. Com 120, aprova só se os dois IC95 ficarem acima de zero. O poder é baixo: mesmo com o efeito inteiro do estudo, 120 trades confirmam em menos da metade das vezes.
- **Fora do registro:** os seis sinais de 30/11 a 28/12/2026 (EVAA, FIGHT, BTW, CAP, VVV e MAGMA), anteriores ao início. Os sinais contam a partir do fechamento de 29/12.

## 183 a 186. PRÉ-REGISTRO (29/12/2026, antes de olhar qualquer retorno depois do sinal): quem está preso e quem está comprando

`monitor/replay_presos.py` (regras congeladas no docstring). Uma tentativa cada. Antes do registro só contei eventos. Dado novo: candle diário completo de 674 perpétuos, inclusive deslistados, com máxima, mínima e número de negócios (`monitor/dados_ohlc.py`), até 30/11/2026.

| | Sinal | Trade | Hipótese | Amostra |
|---|---|---|---|---|
| **183** | Fechamento abaixo da mínima histórica, feita há ≥ 30 dias | Vender, 14 dias | Todo comprador no prejuízo, sem preço antigo de referência | 1.209 eventos, 157 semanas |
| **184** | Volume recorde de 60 dias e ≥ 3× a média, com preço parado (< 5%) | Comprar, 14 dias | Prêmio de volume alto das ações: a atenção traz compradores | 1.382 eventos, 306 semanas |
| **185** | Fechamento acima do preço médio de compra depois de ≥ 60 dias abaixo | Vender, 14 dias | Quem ficou preso vende quando empata (a outra face do 179) | 575 eventos, 170 semanas |
| **186** | Negócio médio ≥ 2× o normal em dia de alta de até 10% | Comprar, 7 dias | Comprador grande divide a ordem em vários dias | 563 eventos, 221 semanas |

- **Por que não repete:** o 79 vende alta de 50% com volume; os 68 e 69 usam compra agressiva candle a candle; os 34, 45 e 46 rompem 7 a 55 dias. Nenhum estudo olhou a mínima histórica, o preço médio de compra ou o número de negócios.
- **Comum aos quatro:** volume médio ≥ US$ 5 milhões/dia, ≥ 90 dias de perpétuo, entrada na abertura do dia seguinte, custo de 0,5% e funding real. As vendas têm stop de +30%.
- **Controle:** o mesmo movimento do dia, em outra moeda e a até 15 dias, sem a condição testada.
- **Passa se (tudo junto):** líquido, excesso sobre as 50 maiores e excesso − controle com **IC de 98,75%** inteiro acima de zero (95% corrigido para 4 testes), e líquido médio positivo em 2020–23 e em 2024–26.

### Resultados do 183 ao 186 (29/12/2026): NENHUM PASSA

Log `claude/estudo183_186.log`. Médias por trade, com IC de 98,75%.

| | n | Líquido | Excesso | Excesso − controle |
|---|---|---|---|---|
| 183, vender a mínima histórica | 1.205 | −0,83% [−4,93, +3,35] | +0,67% [−1,65, +2,92] | **+1,93%** [+0,56, +3,30] |
| 184, volume recorde parado | 1.377 | +1,43% [−2,38, +5,42] | +0,62% [−1,50, +2,98] | −0,14% [−2,15, +2,13] |
| 185, volta ao preço médio | 575 | −2,61% [−6,09, +1,03] | +0,66% [−1,57, +3,00] | +3,01% [−0,28, +5,69] |
| 186, negócio médio grande | 563 | −1,75% [−4,64, +1,53] | −1,97% [−4,51, +0,90] | −2,65% [−5,27, +0,28] |

- **183:** a mínima histórica cai mais que uma mínima comum, mas a diferença é de 2 pontos e o trade perde. Dos 1.205, 211 pararam no stop de +30%.
- **184:** o prêmio de volume das ações não aparece em cripto. O ano decide o resultado, não o sinal.
- **185:** quem empata não derruba o preço a ponto de pagar o trade. **Isso não apoia a explicação dada ao 179** (falta de gente presa acima). O resultado do 179 continua o mesmo, mas o motivo dele segue sem prova.
- **186:** o sinal sai ao contrário do esperado (mediana de −5,52%). Vender também não serve: a queda bruta é de 2,4%, e custo mais funding levam 1,7 ponto. O funding de +1,17% para o comprado indica muita gente vendida nesses dias.
- **Não variar** limiar, prazo ou stop, nem testar o lado contrário sobre estes eventos.

Próximo número livre: 187.

## 187 a 190. PRÉ-REGISTRO (29/12/2026, antes de olhar qualquer preço depois do evento): porta nova de varejo e pedido de ETF

`monitor/replay_portas.py` (regras congeladas no docstring), datas em `monitor/estreias_corretoras.py` e `monitor/pedidos_etf.py`. Datas novas, nunca usadas aqui.

| | Evento | Trade no perpétuo da Binance | Amostra |
|---|---|---|---|
| **187** | O token estreia em won na Bithumb | Vender, 7 dias | 112 eventos, 99 semanas |
| **188** | O token estreia à vista na Bybit | Vender, 7 dias | 78 eventos, 36 semanas (56 em 2021) |
| **189** | O token ganha par em lira turca na Binance | Vender, 7 dias | 106 eventos, 85 semanas |
| **190** | Primeiro pedido S-1 de um emissor para ETF de uma altcoin | Comprar, 7 dias | 61 eventos, 43 semanas |

- **Origem do 187 ao 189:** o descritivo do 166 mostrou o token devolvendo 7,1% contra o BTC nos 7 dias depois de estrear na Coinbase. Não dava para decidir nos mesmos eventos, então a mesma hipótese vai para três mercados novos.
- **Origem do 190:** notícia lenta (outros emissores seguem, o institucional chega aos poucos). O lançamento do ETF tinha sido descartado por falta de casos; o pedido tem casos suficientes.
- **Limites conhecidos antes de rodar:** a Bithumb só mostra moedas ainda listadas, o que pesa contra quem vende; a Bybit está quase toda em 2021; no 190, 12 dos 61 pedidos ou perto disso são de SOL.
- **Comum aos quatro:** entrada na primeira meia-noite UTC depois do evento, perpétuo com ≥ 60 dias, volume médio ≥ US$ 5 milhões/dia, sem stop, custo de 0,5% e funding real.
- **Fora:** moeda com listagem na Upbit ou Coinbase a menos de 14 dias (eventos já vistos nos estudos 41, 109 e 166).
- **Controle:** a mesma moeda 30 dias antes.
- **Passa se (tudo junto):** líquido, excesso sobre as 50 maiores e excesso − controle com IC de 98,75% inteiro acima de zero, e líquido médio positivo nas duas metades da amostra.
- **Descartado sem rodar:** prêmio do USDT em dólar (Bitfinex, 2018–2026) contra o BTC. Só 20 sinais de alta e 19 de baixa em 8 anos: SEM AMOSTRA.

### Resultados do 187 ao 190 (29/12/2026): NENHUM PASSA

Logs `claude/estudo187_190.log` e `claude/estudo187_auditoria.log`. Médias por trade, com IC de 98,75%.

| | n | Líquido | Excesso | Excesso − controle |
|---|---|---|---|---|
| 187, estreia na Bithumb, vender | 112 | +1,26% [−3,06, +5,63] | +2,20% [−1,39, +6,31] | **+5,71%** [+0,13, +12,60] |
| 188, estreia na Bybit, vender | 78 | +0,85% [−6,23, +7,24] | +2,61% [−1,57, +6,27] | +2,59% [−2,84, +7,97] |
| 189, par em lira, vender | 106 | +3,01% [−1,95, +7,93] | **+4,39%** [+0,90, +7,71] | **+14,30%** [+6,09, +23,33] |
| 190, pedido de ETF, comprar | 61 | +0,17% [−4,92, +7,00] | +1,28% [−2,88, +7,17] | +0,78% [−4,51, +7,07] |

- **189 falha em um critério só, o líquido.** O 187 falha em dois; o 188 e o 190, nos quatro.
- **O controle de 30 dias antes foi generoso demais:** a moeda costuma ganhar a estreia porque subiu (placebo de −9,9% no 189), o que infla a diferença.
- **Auditoria com controle mais justo (descritiva):** outras moedas, na mesma data, com alta parecida nos 30 dias anteriores e sem estreia. Elas não devolvem (−0,22% [−1,01, +0,52]). As estreantes ficam +3,25% [+1,59, +4,89] à frente na venda, n=233. A devolução relativa existe e vem da estreia, não da alta anterior.
- **Por que não passa mesmo assim:** a venda sozinha carrega o risco do mercado inteiro. Um trade ruim custa de 50% a 68%.
- **190:** o pedido de ETF não move o preço de forma aproveitável. Sem o trade de HBAR (+105%), a média fica negativa.
- **Conferência:** 90 de 91 avisos de par em lira batem com a data usada (o outro é LUNA, trocada de rede), e 5 trades extremos batem com a API da Binance.
- **Não variar** prazo ou sentido sobre estes eventos. A versão protegida com BTC só pode ser decidida em mercados novos.

## 191. PRÉ-REGISTRO (29/12/2026, antes de olhar qualquer preço depois destas estreias): porta nova de varejo, com proteção em BTC

`monitor/replay_portas_hedge.py` (regra congelada no docstring). Repete a ideia do 187 ao 189 em três mercados que nenhum estudo olhou: **Kraken** (par em dólar), **Coinone** (par em won) e **OKX** (par USDT à vista).

- **Trade:** na primeira meia-noite UTC depois da estreia, vende o perpétuo do token e compra o mesmo valor em perpétuo de BTC. Desfaz os dois 7 dias depois. Custo de 0,7% (0,5% + 0,2%) e funding real das duas pernas.
- **Por que com proteção:** nos três estudos anteriores o token ficou atrás do mercado, mas a venda sozinha não passou por carregar o risco do mercado.
- **Amostra:** 205 eventos em 120 semanas (103 Kraken, 71 Coinone, 31 OKX). Fora as moedas com estreia já vista (Upbit, Coinbase, Bithumb, Bybit, lira) a menos de 14 dias.
- **Datas falsas excluídas na contagem:** a OKX dá a mesma data (29/01/2021 08:08) para 58 moedas, e a Coinone tem lotes parecidos. Nessas duas, dia com 5 ou mais moedas fica fora.
- **Controle:** até 20 moedas da mesma data com alta parecida nos 30 dias anteriores.
- **Passa se (tudo junto):** líquido protegido e diferença contra o controle com IC95 inteiro acima de zero, e líquido médio positivo nas duas metades. É um teste só, por isso IC95.

### Resultado do 191 (29/12/2026): NÃO PASSA, e derruba a hipótese do 187 ao 189

Log `claude/estudo191.log`. Falha nos três critérios.

| Medida (n=205) | Média | IC95 |
|---|---|---|
| Líquido protegido | −3,61% | [−7,63, −0,10] |
| Diferença contra moedas parecidas | −1,75% | [−4,76, +0,77] |

- **O efeito não se repete.** No 187 ao 189 a estreante ficava 3,3 pontos atrás das parecidas; aqui ficou à frente. O achado anterior era provavelmente acaso ou particular daqueles mercados.
- **Cauda da venda:** RSR (−215%) e RIVER (−143%) em 7 dias. A mediana é de +0,36%, mas poucos disparos consomem tudo.
- **Limite do 187, visto depois:** a Bithumb também tem dias com 8 a 14 moedas na mesma data, talvez migração e não estreia. Não muda a decisão, porque o 187 não passou.
- **Família "estreia em outro mercado" encerrada:** 29, 41, 109, 111, 116, 166 e 187 a 191. Não abrir com outra corretora, prazo ou proteção.

Próximo número livre: 192.

## 192. PRÉ-REGISTRO (29/12/2026, antes de olhar qualquer retorno destes eventos): repetição do 179 em moedas que a Binance não negociava

`monitor/replay_maxima_bybit.py` (regra congelada no docstring), dado em `monitor/dados_bybit.py`: todos os perpétuos USDT da Bybit, inclusive os encerrados.

- **Por quê:** o 179 é o único que passou nos últimos estudos, e o 182 só o confirmou em 2020–21. Aqui os eventos são de outra corretora, outras moedas e só de 2023 em diante.
- **Eventos:** máxima histórica na Bybit depois de 30 dias ou mais de base, só quando a Binance não negociava a moeda (nem à vista, nem perpétuo com 60 dias). **69 eventos, 53 moedas, 45 semanas** (já sem ETFs); 45 com 5 ou mais controles.
- **Muda só o necessário:** volume médio ≥ US$ 1 milhão/dia, como no 182. Prazo, base, custo e funding são os do 179.
- **Leitura fixada antes (a do 182):** CONFIRMA se o líquido e o excesso − controle tiverem IC95 inteiro acima de zero. NÃO CONFIRMA se uma das duas médias for ≤ 0. No meio, INCONCLUSIVO.
- **Consequência fixada antes:** o papel do 179 segue igual em qualquer caso. NÃO CONFIRMA vira ressalva escrita.

## 193 e 194. PRÉ-REGISTRO (29/12/2026, antes de cruzar os sinais com qualquer preço): disparo do VIX e liquidez do Fed

`monitor/replay_macro.py` (regras congeladas no docstring). Dado novo no projeto: FRED.

| | Sinal | Trade | Amostra |
|---|---|---|---|
| **193** | VIX fecha 15% ou mais acima do dia anterior | Comprar BTC e ETH, 7 dias | 78 sinais desde 2017 |
| **194** | Liquidez líquida do Fed (balanço − conta do Tesouro − recompra reversa) maior que 4 semanas antes | BTC comprado na semana seguinte | 491 semanas, 248 em alta |

- **Hipóteses:** no 193, fundos vendem tudo por regra de risco e o preço volta. No 194, a tese mais repetida do mercado: mais dólar no sistema, BTC sobe.
- **Controles:** no 193, o mesmo trade aberto nos 90 dias em volta. No 194, as semanas de liquidez em baixa.
- **Passa se (tudo junto):** líquido e diferença contra o controle com IC de 97,5% inteiro acima de zero, e os dois positivos nas duas metades.

### Resultado do 192 (29/12/2026): INCONCLUSIVO

Log `claude/estudo192.log`. São 69 trades, 53 moedas e 45 semanas.

| Comprado por 14 dias, perpétuo da Bybit | Média | IC95 |
|---|---|---|
| Líquido | +8,20% | [−5,55, +28,25] |
| Excesso − rompimento comum (n=45) | +1,84% | [−17,47, +30,02] |
| Excesso sobre o mercado (não decidia) | +6,52% | [−7,73, +26,94] |

- **A média é parecida com a do 179 (+9,80%), mas vem de um trade.** TURBO (+464%, 05/2024) responde por 6,7 dos 8,2 pontos. Sem os 3 maiores, −3,03%. Mediana de −6,05%, 31 de 69 positivos.
- **2025 e 2026 somam 21 trades com líquido negativo** (−4,7% e −39,3%), poucos para concluir.
- **Leitura:** não derruba nem reforça o 179. Combina com o que já se sabia: ganho concentrado em pouquíssimos disparos. O papel segue sem mudança.

### Resultados do 193 e do 194 (29/12/2026): NÃO PASSAM

Log `claude/estudo193_194.log`. IC de 97,5%.

| | n | Líquido | Diferença contra o controle |
|---|---|---|---|
| 193, comprar depois do disparo do VIX | 77 | −1,33% [−4,30, +1,65] | −2,37% [−5,30, +0,54] |
| 194, BTC nas semanas de liquidez em alta | 242 de 484 semanas | **+1,82%** [+0,39, +3,56] | +1,67% [−0,20, +3,71] |

- **193:** o tombo da bolsa não é ponto de compra em cripto; em média o preço seguiu caindo. Não testar a venda sobre estes eventos.
- **194 passa em 2 de 3 critérios.** Falha por pouco na diferença contra as semanas de baixa. O efeito encolheu: diferença de +2,20 pontos por semana até 03/2022 e +1,05 depois, e em 2024 saiu ao contrário (+0,43% contra +2,92%).
  - O líquido positivo sozinho não basta: o BTC subiu no período, e ficar comprado em qualquer metade das semanas também renderia.
  - Não há amostra independente (é um ativo e uma história só). Só o tempo decide. **Não variar** a janela de 4 semanas nem a fórmula.

Próximo número livre: 195.

## 195 e 196. PRÉ-REGISTRO (30/12/2026, antes de olhar qualquer retorno depois do sinal): emissão líquida de tokens

`monitor/replay_emissao.py` (regras congeladas no docstring). Uma tentativa cada. Antes do registro só contei eventos e validei o dado. Dado novo: fotos semanais do CoinMarketCap desde 09/2019, com a oferta em circulação que se via na data (`monitor/dados_cmc.py`, API pública, ~2 min de download).

| | Sinal | Trade | Hipótese | Amostra |
|---|---|---|---|---|
| **195** | Oferta em circulação cresceu de 20% a 300% em 13 semanas | Vender, 28 dias, stop de +30% | Emissão vai para time, fundos e mineradores, que vendem aos poucos | 1.629 eventos, 294 moedas, 84 blocos de 4 semanas |
| **196** | Oferta em circulação caiu de 2% a 50% em 13 semanas e a oferta total também caiu ≥ 1% | Comprar, 28 dias, sem stop | Queima e recompra reduzem o que há para vender | 176 eventos, 81 moedas, 61 blocos |

- **Origem:** anomalia da emissão líquida das ações (Pontiff e Woodgate, 2008; recompras: Ikenberry, 1995). Nunca testada aqui.
- **Por que não repete o 25 e o 90:** eles operam a data do desbloqueio. Aqui o sinal é o ritmo de 13 semanas, sem calendário.
- **Validação do dado:** a foto é do fechamento de domingo; o desbloqueio da ARB de 16/03/2024 aparece na foto de 17/03. Erros de uma semana só (MANTA em 19/01/2025) saem com a mediana das 3 últimas fotos. Só um terço das quedas de oferta tinha queda também na oferta total; o resto é reclassificação do CMC, por isso a segunda condição do 196.
- **Comum aos dois:** entrada na abertura de terça (um dia de folga depois da foto), volume ≥ US$ 5 milhões/dia, ≥ 90 dias de perpétuo, custo de 0,5% e funding real.
- **Controle:** moedas com oferta parada (0 a +3%), na mesma data e com retorno de 28 dias parecido (±15 pontos).
- **Passa se (tudo junto):** líquido, excesso sobre as 50 maiores e excesso − controle com **IC de 97,5%** inteiro acima de zero (95% corrigido para 2 testes, blocos de 4 semanas), e líquido médio positivo em 2020–23 e em 2024–26.

### Resultados do 195 e do 196 (30/12/2026): NÃO PASSAM

Log `claude/estudo195_196.log`. Médias por trade, com IC de 97,5% em blocos de 4 semanas.

| | n | Líquido | Excesso | Excesso − controle | 2020–23 | 2024–26 |
|---|---|---|---|---|---|---|
| 195, vender quem emite muito | 1.629 | −1,87% [−5,82, +1,91] | −1,40% [−3,01, +0,28] | **0,00%** [−1,46, +1,40] | −3,32% | −1,04% |
| 196, comprar quem queima | 176 | +6,28% [−5,13, +14,07] | +4,87% [+0,02, +15,23] | +0,93% [−2,38, +7,12] | −4,48% | +8,76% |

- **195 (falha nos 4 critérios):** a moeda que emitiu muito cai igual à de oferta parada com o mesmo retorno recente. O intervalo é estreito, então isso é ausência de efeito, não falta de amostra. A emissão é pública e já está no preço. 639 dos 1.629 trades pararam no stop de +30%.
- **196 (passa em 1 de 4):** o excesso fica acima de zero por 0,02 ponto, mas some contra moedas parecidas. Um trade de ZEC (+374%, set–out/2025) puxa a média; sem os 3 maiores, o líquido cai para +3,06% com IC cruzando zero. Comprado sem stop pegou a LUNA em 05/2022 (−95%).
- **Não variar** limiar, janela, prazo ou stop, nem testar o lado contrário sobre estes eventos. Família "emissão líquida" encerrada. As fotos do CoinMarketCap ficam prontas para outra pergunta (oferta, valor de mercado e entrada no CMC, com moedas mortas).

Próximo número livre: 197.

## Rodada 197 a 206 (30/12/2026): até 10 estudos, com orçamento fixado antes

Pedida pelo Gabriel. Para no 10º estudo ou quando faltar ideia boa, não quando algo passar. Como são até 10 testes, o IC que decide é o de **99,5%** (95% dividido por 10). Só entra mecanismo próprio com dado ainda não usado. O que passar é repetido, sem ajuste, em dado não visto, antes de se falar em papel.

## 197. PRÉ-REGISTRO (30/12/2026, antes de olhar qualquer retorno de token depois do sinal): NVIDIA anda, os tokens de IA seguem?

`monitor/replay_nvda.py` (regras congeladas no docstring). Dado novo: NVDA e QQQ diários (Yahoo).

- **Hipótese:** notícia de uma empresa chega com atraso aos ativos ligados a ela (Cohen e Frazzini, 2008). A NVIDIA é a referência de IA.
- **Sinal:** retorno da NVDA descontado o do QQQ (beta de 120 pregões) de 3% ou mais, para cima ou para baixo, desde 01/2023.
- **Trade:** no sentido do sinal, cesta de peso igual dos tokens de IA (lista fechada no script), entrada às 00:00 UTC seguintes ao pregão, saída em 3 dias, custo de 0,5% e funding real. Cada evento é um trade.
- **Controle:** a mesma cesta em pregões calmos da NVDA (< 1%) a até 30 dias.
- **Amostra:** 95 eventos (57 altas, 38 quedas), 84 semanas.
- **Ressalva:** a lista de tokens é de hoje e favorece a compra.
- **Passa se:** líquido, excesso e excesso − controle com IC de 99,5% acima de zero, e líquido positivo em 2023–24 e em 2025–26.

### Resultado do 197 (30/12/2026): NÃO PASSA (1 de 4 critérios)

Log `claude/estudo197.log`. 95 trades, 83 semanas, IC de 99,5%.

| | Média por trade | IC de 99,5% |
|---|---|---|
| Líquido | +0,29% | [−2,34, +3,15] |
| Excesso sobre as 50 maiores | +0,53% | [−0,71, +1,97] |
| Excesso − controle | +0,35% | [−0,81, +1,70] |

- O sentido sai certo, mas o efeito é pequeno: nem no IC de 95% algum deles se separa de zero. O bruto fica perto de 0,8%, e o custo leva a maior parte.
- Nos movimentos grandes da NVDA (≥ 5%, n=14), onde o atraso deveria aparecer mais, o excesso é −0,30%. Isso enfraquece a hipótese.
- Os tokens negociam durante o pregão e às 00:00 UTC já reagiram. **Não variar** limiar, prazo, horário ou lista, nem trocar a ação (TSLA e DOGE, por exemplo) sobre este desenho.

Próximo número livre: 198 (2º da rodada).

## 198. PRÉ-REGISTRO (30/12/2026, antes de olhar qualquer retorno depois da volta): a corretora cai no meio do movimento

`monitor/replay_panes.py` (regras congeladas no docstring). Dado novo: páginas de status da Coinbase e da Kraken, com hora de abertura e de solução (`monitor/dados_status.py`).

- **Hipótese:** com a corretora fora do ar, parte de quem tomaria o outro lado fica trancada. O preço exagera e devolve quando ela volta.
- **Sinal:** pane de plataforma (site, aplicativo, API ou motor), de 5 minutos a 24 horas, com o BTC andando 1,5% ou mais durante a pane.
- **Trade:** contra o movimento, metade BTC e metade ETH, da primeira hora cheia depois da solução até 24 horas depois. Custo de 0,18% e funding real.
- **Controle:** movimentos do BTC de mesmo sentido, duração e tamanho, a até 90 dias, sem pane por perto.
- **Amostra:** ~85 eventos em 2020–26; as contagens exatas estão no log. Tirei pelo nome os avisos que não são de negociação (chat, cartão, moeda isolada).
- **Passa se:** líquido e trade − controle com IC de 99,5% acima de zero, e líquido positivo em 2020–22 e em 2023–26.
- **Triagem da mesma rodada, sem estudo:** COIN-M × USDT-M (parente do 36 e do funding) descartado; feriados coreanos (o mecanismo não define o lado) e prêmio do USDT (uma série só, poucos eventos) na reserva.

### Resultado do 198 (30/12/2026): NÃO PASSA (falha nos 3 critérios)

Log `claude/estudo198.log`. 85 trades, 72 semanas, IC de 99,5%.

| | Média por trade | IC de 99,5% |
|---|---|---|
| Líquido | −0,07% | [−1,17, +0,95] |
| Trade − controle (movimento igual, sem pane) | −0,12% | [−1,19, +0,95] |

- O movimento feito durante a pane devolve tanto quanto um movimento igual sem pane: nada. Quem ficou trancado numa corretora não faz falta ao preço, porque Binance e as outras seguem abertas.
- Só as panes `major` e `critical` dão +1,65% (n=14, IC de 95% de +0,02 a +3,41). É um recorte entre cinco, visto depois do resultado, com metade do mínimo de amostra. **Não conta.** Só dá para olhar em panes novas, a partir de 31/12/2026, e a cerca de 2 por ano isso não chega a uma amostra.
- **Não variar** tamanho do movimento, prazo, corretora ou gravidade sobre estes eventos.

Próximo número livre: 199 (3º da rodada).

## 199. PRÉ-REGISTRO (30/12/2026, antes de olhar qualquer retorno depois do cruzamento): entrar na primeira página do CoinMarketCap

`monitor/replay_top100.py` (regras congeladas no docstring). Dado novo: posição semanal no CoinMarketCap como aparecia na data (`monitor/dados_cmc_rank.py`).

- **Hipótese:** a página inicial lista exatamente 100 moedas. Passar da 101 para a 100 põe a moeda na vitrine do varejo sem que nada mude no projeto (Barber e Odean, 2008).
- **Sinal:** entre as 100 no domingo e fora delas nas 13 semanas anteriores.
- **Trade:** comprar na abertura de terça e vender 14 dias depois, sem stop, custo de 0,5% e funding real. Volume ≥ US$ 5 milhões/dia, ≥ 60 dias de perpétuo.
- **Controle:** moedas com alta parecida que cruzaram outra linha (60, 70, 80, 120 a 200) no mesmo período. Alta igual, sem a vitrine. A janela do controle foi alargada só pela contagem, antes de ver retorno (de 55 para 102 eventos com controle).
- **Amostra:** 135 eventos, 106 moedas, 113 semanas.
- **Passa se:** líquido, excesso sobre as 50 maiores e excesso − controle com IC de 99,5% acima de zero, e líquido positivo em 2020–23 e em 2024–26.

### Resultado do 199 (30/12/2026): NÃO PASSA (falha nos 4 critérios), com sinal contrário

Log `claude/estudo199.log`. 134 trades, 105 moedas, 113 semanas, IC de 99,5%.

| | Média por trade | IC de 99,5% |
|---|---|---|
| Líquido | −4,04% | [−11,2, +4,1] |
| Excesso sobre as 50 maiores | −5,43% | [−12,5, +1,8] |
| Excesso − controle (cruzou outra linha) | −4,66% | [−13,2, +2,8] |

- Quem entra na vitrine rende **menos**, não mais: mediana de −7,70% e 45 positivos em 134. Quando a moeda chega à primeira página, a alta que a levou até lá (mediana de +58% em 28 dias) já foi.
- Os anos pioram: +1,23% em 2020–23 e −8,19% em 2024–26. O funding médio de +1,15% em 14 dias a favor do comprado mostra muita gente já vendida nessas moedas.
- **Não inverter sobre estes eventos.** O excesso negativo só aparece no IC de 95%, some no de 99,5%, e vender alta forte já é o 79. O vendido pagaria o funding e ficaria exposto a casos como AXS (+139%).

Próximo número livre: 200 (4º da rodada).

## 200. PRÉ-REGISTRO (30/12/2026, antes de olhar qualquer retorno dos rivais): estreia um concorrente grande, vender os rivais

`monitor/replay_rival.py` (regras congeladas no docstring). Dado novo: setor e data de entrada de cada moeda no CoinMarketCap.

- **Hipótese:** quando uma empresa abre capital, as concorrentes já listadas rendem menos (Hsu, Reed e Rocholl, 2010), porque o investidor vende a antiga para comprar a nova.
- **Por que não repete o 163:** lá o gatilho era a alta do setor e a compra dos atrasados. Aqui é a chegada de um token novo, e o lado é a venda.
- **Evento:** estreia de perpétuo na Binance de token com até 120 dias de CoinMarketCap e volume ≥ US$ 200 milhões nos dois primeiros dias.
- **Trade:** vender a cesta dos rivais do setor mais específico (mínimo de 4) na abertura do terceiro dia e recomprar 14 dias depois. Custo de 0,5% e funding real. Cada estreia é um trade.
- **Controle:** nas mesmas datas, as cestas dos setores sem estreia grande.
- **Amostra:** 144 eventos em 92 semanas, 2021–26, com 83 em 2025. Rivais: mediana de 15 por cesta. A etiqueta de setor é a de hoje.
- **Passa se:** líquido, excesso sobre as 50 maiores e excesso − controle com IC de 99,5% acima de zero, e líquido positivo em 2021–23 e em 2024–26.
- **Descartado na triagem:** rodada de captação de projeto com token já negociado (a API da DefiLlama passou a ser paga).

### Resultado do 200 (30/12/2026): NÃO PASSA (falha nos 4 critérios)

Log `claude/estudo200.log`. 144 trades, 92 semanas, IC de 99,5%.

| | Média por trade | IC de 99,5% |
|---|---|---|
| Líquido | +0,17% | [−4,99, +5,13] |
| Excesso sobre as 50 maiores | −0,52% | [−3,18, +1,99] |
| Excesso − controle (setores sem estreia) | +0,22% | [−2,24, +2,95] |

- Os rivais não caem mais que o mercado nem mais que setores sem estreia. O investidor de cripto não parece vender a moeda antiga do tema para comprar a nova.
- O sinal muda com o mercado, não com a estreia: −8,52% em 2021–23 (n=21) e +1,65% em 2024–26. O ganho de 2025 (+3,8%) tem excesso zero, ou seja, foi só estar vendido num ano de queda das altcoins.
- **Não variar** tamanho da estreia, prazo ou setor, nem inverter para compra.

Próximo número livre: 201 (5º da rodada).

## Fechamento da rodada 197 a 206 (30/12/2026): 4 estudos, nenhum passa, parada por falta de ideia boa

Rodaram 197, 198, 199 e 200. Os 6 restantes do orçamento **não foram usados**. Candidatos ao 201 descartados na triagem, sem olhar retorno:

- **Prêmio ou desconto do USDT frente ao dólar:** SEM AMOSTRA. Na Coinbase desde 05/2021, desvio ≥ 0,2% deu 3 episódios de prêmio e 7 de desconto; ≥ 0,3%, 1 e 1.
- **Feriados coreanos:** o mecanismo não diz se é para comprar ou vender. Testar os dois lados seria escolher depois de ver.
- **Conferências de ecossistema (Breakpoint, Devcon), comprar antes:** mesmo mecanismo do 117 e do 162, que falharam.
- **Um ano de estreia como data presumida de desbloqueio:** variação do 25, que está em papel, e do 195.
- **Rodadas de captação de projeto com token já negociado:** a API da DefiLlama passou a ser paga.
- **COIN-M × USDT-M:** parente do 36 e da família do funding.

Próximo número livre: 201.

## 201. PRÉ-REGISTRO (02/01/2027, antes de olhar qualquer retorno depois da entrada): continuação depois do balanço, nos perpétuos de ação da Binance

`monitor/replay_balanco.py` (regras congeladas no docstring). Dado novo: hora de aceite do 8-K na SEC (item 2.02) e candles de 1h dos perpétuos de ação. O Gabriel aprovou rodar mesmo não sendo cripto.

- **Hipótese:** o balanço sai com a bolsa fechada, quando pouca gente negocia, e o preço leva horas para absorver a notícia.
- **Trade:** balanço aceito entre 16:00 e 19:30 de Nova York. Entra na primeira hora cheia pelo menos 30 min depois, a favor do movimento desde as 16:00, se ele for de 2% ou mais. Sai às 16:00 do pregão seguinte, sem stop. Custo de 0,30% e funding real.
- **Placebo:** a mesma ação nas mesmas horas, nos até 20 pregões anteriores sem balanço.
- **Liquidez:** perpétuo com mediana de US$ 1 milhão/dia ou mais antes do balanço.
- **Amostra (contada sem olhar retorno):** 98 trades, 55 ações, 54 dias, de 02 a 12/2026; 38 comprados e 60 vendidos; movimento inicial mediano de 6,0%.
- **Passa se:** líquido e excesso sobre o placebo com IC de 99,5% acima de zero e líquido positivo nas duas metades. Só no IC de 95% = INCONCLUSIVO, decidido apenas por balanços a partir de 03/01/2027.
- **Tentativa única:** não variar limiar, hora de entrada, prazo ou liquidez.

### Resultado do 201 (02/01/2027): NÃO PASSA (falha no líquido e no excesso)

Log `claude/estudo201.log`. 98 trades, 55 ações, 54 dias.

| | Média por trade | IC de 99,5% | IC de 95% |
|---|---|---|---|
| Líquido | +1,21% | [−1,01, +3,22] | [−0,37, +2,62] |
| Excesso sobre o placebo | +1,66% | [−0,85, +3,71] | [+0,01, +3,15] |

- As duas metades são positivas (+1,42% e +1,00%) e a mediana é +1,71%, mas o líquido cruza o zero até no IC de 95%. Por isso não cai na regra do INCONCLUSIVO.
- **O ganho está onde o livro é fino:** com US$ 5 milhões/dia ou mais (67 trades), o líquido é −0,01%. Os outros 31 trades carregam o resultado, e ali o custo de 0,30% pode ser otimista.
- Sem os 3 melhores trades, +0,71% [−0,83, +2,09] no IC de 95%. Comprados (+1,14%) e vendidos (+1,26%) rendem parecido. Piores: FLNC −22,9% e COHR −19,6%.
- **Não variar** limiar, hora de entrada, prazo ou liquidez sobre estes eventos, nem ficar só com as ações de pouco volume.

Próximo número livre: 202.

## Triagem da rodada 202 a 211 (02/01/2027), sem olhar retorno

| Ideia | Motivo para não rodar |
|---|---|
| Vender a moeda da rede que para de produzir blocos | SEM AMOSTRA: ~20 a 25 paradas completas nas páginas de status de 17 redes, abaixo de 30. |
| Fila de saída dos validadores do Ethereum | SEM AMOSTRA: o histórico existe (repositório `etheralpha/validatorqueue-com`, desde 05/2023), mas só há 9 episódios com espera de 2 dias ou mais. |
| Perpétuo desgrudado do índice, no minuto | Variação do 36 (prêmio extremo sobre o índice, horário). |
| Oferta de conversíveis ou de ações, vender o perpétuo da empresa na Binance | SEM AMOSTRA: 6 a 7 eventos em 2026 (busca de texto em 8-K da SEC). E não é cripto. |
| Lista de ativos em análise da Grayscale | SEM AMOSTRA: sai a cada trimestre, ~10 datas desde 2024. |
| Ordens programadas em outras redes (Jupiter DCA) | Mesmo mecanismo do 202; só serviria de réplica. |
| Captação de projeto com token já negociado | API do DefiLlama continua paga (US$ 300/mês em 02/01/2027). |

## 202. PRÉ-REGISTRO (02/01/2027, antes de olhar qualquer retorno depois das ordens): seguir as ordens TWAP grandes da Hyperliquid

`monitor/replay_twap.py` (regras congeladas no docstring) e `monitor/dados_twap_hl.py` (coleta). Dado novo: histórico de ordens TWAP por carteira.

- **Hipótese:** quem abre uma TWAP se compromete a comprar ou vender um valor ao longo de um prazo, e isso fica público na hora. O mercado absorve ordem grande aos poucos, então sobra movimento para quem entra minutos depois.
- **Não repete:** o 54 copiava traders e os 68/69 liam fluxo já executado. Aqui o fluxo é futuro, declarado e com prazo.
- **Carteiras:** 5.333, do leaderboard salvo em 07/10/2026 (patrimônio de US$ 1 milhão ou volume mensal de US$ 10 milhões). Só contam ordens a partir de 08/10/2026, para não escolher quem ganhou depois.
- **Trade:** ordem de 60 min ou mais e de 1% ou mais do volume diário médio do perpétuo na Binance nos 7 dias anteriores. Entra na Binance 5 min depois da ativação, a favor da ordem; sai 1 min depois que ela acaba, no máximo em 24 h. Sem stop. Custo de 0,18% e funding real.
- **Controle:** mesma moeda, lado, hora e duração nos 14 dias anteriores, fora de janelas com ordem grande.
- **Passa se:** líquido e excesso com IC de 99,5% acima de zero (bootstrap por dia) e líquido positivo nas duas metades. Menos de 100 trades ou 40 dias = SEM AMOSTRA.
- **Amostra (contada sem olhar retorno, coleta em cerca de um quinto das carteiras):** 197 trades, 49 moedas, 68 dias, duração mediana de 2,4 h. A contagem final sai com a coleta completa; o estudo só roda depois dela.
- **Se passar:** repetir sem ajuste em carteiras não coletadas (patrimônio de US$ 250 mil a 1 milhão).
- **Tentativa única:** não variar tamanho, prazo, entrada, saída nem lado.

### Resultado do 202 (02/01/2027): NÃO PASSA (falha no líquido, no excesso e na primeira metade)

Log `claude/estudo202.log`. Coleta completa (5.333 carteiras, 1.770 com TWAP): 278 trades, 66 moedas, 88 carteiras, 73 dias, duração mediana de 3,4 h.

| | Média por trade | IC de 99,5% | IC de 95% |
|---|---|---|---|
| Líquido | +0,03% | [−0,53, +0,70] | [−0,37, +0,49] |
| Excesso sobre o controle | +0,15% | [−0,38, +0,79] | [−0,23, +0,59] |

- Metades: −0,22% e +0,28% (corte em 09/11/2026). 132 de 278 positivos.
- **O bruto é de +0,21%, quase igual ao custo de 0,18%.** O atraso de 5 min não explica: da ativação à entrada o preço andou só +0,02%.
- Ordem maior não ajuda: com 5% ou mais do volume diário, −0,97% em 30 trades. Compras −0,14%, vendas +0,21%, só abertura de posição +0,19%; todos cruzam o zero.
- **Limitações:** em 8 carteiras o limite de 2.000 registros cortou ordens antigas do período; só há 3 meses de dado; faltam carteiras abaixo do corte de patrimônio e volume.
- A réplica em carteiras menores não será rodada, pois só valeria se este passasse. **Não variar** tamanho, prazo, entrada, saída nem lado, nem usar ordens programadas de outras redes.

## Fechamento da rodada 202 a 211 (02/01/2027): 1 estudo, não passa, parada por falta de ideia boa

Só o 202 rodou; os outros 9 do orçamento não foram usados. Os descartes estão na triagem acima. Próxima fonte nova: o gravador de dados (`dados_cripto`), a partir de 03/2027.

Próximo número livre: 203.
