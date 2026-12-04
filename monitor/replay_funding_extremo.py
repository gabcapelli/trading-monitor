"""
Estudo 104 -- hora antes da cobranca de funding EXTREMO (>= 0.3%), teste fora da amostra.
PRE-REGISTRADO em 04/12/2026. Regra nascida do recorte do estudo 103 (garimpo), por isso
so vale em dado que o 103 nao viu: cobrancas a partir de 2026-10-01 00:00 UTC.
NAO RODAR antes de 2027-04-01 (cerca de 6 meses de dado novo).

SINAL (fixo)
------------
Universo: top 50 perpetuos USDT-M por volume diario (mesma regra do estudo 103).
Cobranca de funding com |taxa| >= 0.3% (taxa conhecida antes da cobranca).
Entrada: T-1h, contra o lado lotado (taxa > 0 -> vender; taxa < 0 -> comprar).
Saida: T (antes da cobranca, sem pagar nem receber a taxa). Sem stop.
Custo 0.18% por trade. Um trade por simbolo por cobranca.

CONTROLE
--------
Excesso = retorno - media das cobrancas calmas (|taxa| < 0.01%) do mesmo simbolo
no mesmo mes, mesma janela T-1h -> T, mesmo lado.

CRITERIO (todos juntos)
-----------------------
1. n >= 100. 2. Liquido medio com IC95 > 0 (bootstrap por semana).
3. Excesso com IC95 > 0. 4. Liquido > 0 nas duas metades do periodo.
Se n < 100 em 2027-04-01, esperar ate atingir n >= 100 sem olhar o resultado.
Sem recortes novos: qualquer outro filtro vira estudo novo com dado ainda mais novo.
"""

OOS_INICIO = "2026-10-01"
NAO_ANTES_DE = "2027-04-01"
LIMIAR = 0.003
CUSTO = 0.18
