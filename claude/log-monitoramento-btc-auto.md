# Log de Monitoramento Automatico -- Multi-Par (script gratuito, GitHub Actions)

> Gerado por script Python sem LLM (ver monitor/fetch_and_check.py). Fonte: OKX. Cobre os pares em PAIRS (configuracao no topo do script) -- BTC-USDT-SWAP e os demais adicionados na expansao de 07/09/2026. Leitura e MECANICA (regras objetivas da secao 4 do plano), sem a prosa qualitativa que o Claude gerava -- cole este log numa conversa do Claude se quiser a leitura interpretativa.

| Data/Hora (BRT) | Par | Close 1h | High/Low 1h | Close 4h | Swing 1h ref | ATR 1h | Funding | Zona ativa | Status checklist |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-29 12:06 | BTC-USDT-SWAP | 48348.2 | 48630.0/48135.1 | 48261.8 | — | 358.68 | 0.0063% | — | sem_zona |
| 2026-12-29 12:06 | ETH-USDT-SWAP | 1550.8 | 1561.6/1543.6 | 1547.9 | sup 1541.8 (ha 6 candles) | 12.99 | 0.0041% | — | sem_zona |
| 2026-12-29 12:06 | SOL-USDT-SWAP | 59.74 | 60.03/59.34 | 59.50 | — | 0.44143 | 0.0100% | B/compra@59.38 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-29 12:06 | XRP-USDT-SWAP | 0.75400 | 0.75760/0.75060 | 0.75470 | sup 0.76520 (ha 12 candles) | 0.00571 | 0.0041% | A/venda@0.76520 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-29 12:06 | DOGE-USDT-SWAP | 0.04636 | 0.04667/0.04601 | 0.04630 | sup 0.04583 (ha 3 candles) | 0.00047 | 0.0097% | A/venda@0.04680 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-29 12:06 | ARB-USDT-SWAP | 0.09688 | 0.09782/0.09643 | 0.09746 | sup 0.09654 (ha 4 candles) | 0.00126 | 0.0100% | — | sem_zona |
| 2026-12-29 12:06 | WLD-USDT-SWAP | 0.24100 | 0.24210/0.23850 | 0.24210 | sup 0.23710 (ha 19 candles) | 0.00355 | -0.0105% | — | invalidado_setup_B |
| 2026-12-29 12:06 | SUI-USDT-SWAP | 0.55170 | 0.55830/0.54920 | 0.55380 | sup 0.54180 (ha 18 candles) | 0.00599 | 0.0085% | — | sem_zona |
| 2026-12-29 12:06 | UNI-USDT-SWAP | 4.6230 | 4.6680/4.6110 | 4.6560 | res 4.8550 (ha 11 candles) | 0.07636 | -0.0007% | — | sem_zona |
| 2026-12-29 12:06 | LINK-USDT-SWAP | 7.5410 | 7.5930/7.4970 | 7.5420 | — | 0.08179 | -0.0035% | B/compra@7.4740 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-29 13:06 | BTC-USDT-SWAP | 48257.3 | 48403.2/47858.4 | 48257.3 | sup 48166.6 (ha 23 candles) | 362.24 | 0.0054% | — | sem_zona |
| 2026-12-29 13:06 | ETH-USDT-SWAP | 1544.0 | 1552.2/1533.4 | 1544.0 | sup 1541.8 (ha 7 candles) | 12.98 | 0.0041% | — | sem_zona |
| 2026-12-29 13:06 | SOL-USDT-SWAP | 59.58 | 59.79/59.10 | 59.58 | sup 59.29 (ha 4 candles) | 0.44929 | 0.0100% | B/compra@59.38 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-29 13:06 | XRP-USDT-SWAP | 0.74930 | 0.75470/0.74570 | 0.74930 | sup 0.76520 (ha 13 candles) | 0.00582 | 0.0023% | A/venda@0.76520 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-29 13:06 | DOGE-USDT-SWAP | 0.04609 | 0.04641/0.04575 | 0.04609 | sup 0.04583 (ha 4 candles) | 0.00049 | 0.0092% | A/venda@0.04680 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-29 13:06 | ARB-USDT-SWAP | 0.09623 | 0.09695/0.09569 | 0.09623 | sup 0.09654 (ha 5 candles) | 0.00122 | 0.0100% | A/venda@0.09654 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-29 13:06 | WLD-USDT-SWAP | 0.23940 | 0.24140/0.23810 | 0.23940 | sup 0.23710 (ha 20 candles) | 0.00320 | -0.0110% | — | sem_zona |
| 2026-12-29 13:06 | SUI-USDT-SWAP | 0.55120 | 0.55280/0.54580 | 0.55120 | sup 0.54180 (ha 19 candles) | 0.00602 | 0.0054% | — | sem_zona |
| 2026-12-29 13:06 | UNI-USDT-SWAP | 4.6140 | 4.6390/4.5790 | 4.6140 | res 4.8550 (ha 12 candles) | 0.07171 | -0.0016% | — | sem_zona |
| 2026-12-29 13:06 | LINK-USDT-SWAP | 7.4990 | 7.5440/7.4680 | 7.4990 | — | 0.08050 | -0.0024% | B/compra@7.4740 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-29 14:06 | BTC-USDT-SWAP | 48188.2 | 48267.0/47950.2 | 48257.3 | sup 48166.6 (ha 24 candles) | 355.14 | 0.0067% | — | sem_zona |
| 2026-12-29 14:06 | ETH-USDT-SWAP | 1542.7 | 1546.2/1535.0 | 1544.0 | sup 1541.8 (ha 8 candles) | 12.74 | 0.0045% | — | sem_zona |
| 2026-12-29 14:06 | SOL-USDT-SWAP | 59.54 | 59.72/59.20 | 59.58 | sup 59.29 (ha 5 candles) | 0.44286 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-29 14:06 | XRP-USDT-SWAP | 0.75050 | 0.75190/0.74620 | 0.74930 | sup 0.76520 (ha 14 candles) | 0.00582 | 0.0041% | A/venda@0.76520 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-29 14:06 | DOGE-USDT-SWAP | 0.04610 | 0.04614/0.04577 | 0.04609 | sup 0.04583 (ha 5 candles) | 0.00048 | 0.0100% | A/venda@0.04680 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-29 14:06 | ARB-USDT-SWAP | 0.09643 | 0.09681/0.09555 | 0.09623 | sup 0.09654 (ha 6 candles) | 0.00120 | 0.0100% | A/venda@0.09654 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-29 14:06 | WLD-USDT-SWAP | 0.23860 | 0.24030/0.23730 | 0.23940 | sup 0.23710 (ha 21 candles) | 0.00319 | -0.0105% | — | sem_zona |
| 2026-12-29 14:06 | SUI-USDT-SWAP | 0.55120 | 0.55390/0.54880 | 0.55120 | sup 0.54180 (ha 20 candles) | 0.00594 | 0.0062% | — | sem_zona |
| 2026-12-29 14:06 | UNI-USDT-SWAP | 4.5960 | 4.6420/4.5740 | 4.6140 | res 4.8550 (ha 13 candles) | 0.06943 | -0.0006% | — | sem_zona |
| 2026-12-29 14:06 | LINK-USDT-SWAP | 7.4910 | 7.5100/7.4460 | 7.4990 | — | 0.07864 | 0.0003% | B/compra@7.4740 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-29 15:06 | BTC-USDT-SWAP | 48034.6 | 48342.9/47980.0 | 48257.3 | sup 48166.6 (ha 25 candles) | 352.41 | 0.0088% | A/venda@48166.6 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-29 15:06 | ETH-USDT-SWAP | 1533.0 | 1549.4/1531.8 | 1544.0 | sup 1541.8 (ha 9 candles) | 12.93 | 0.0062% | A/venda@1541.8 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-29 15:06 | SOL-USDT-SWAP | 59.06 | 59.81/59.05 | 59.58 | sup 59.29 (ha 6 candles) | 0.46143 | 0.0100% | A/venda@59.29 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-29 15:06 | XRP-USDT-SWAP | 0.74620 | 0.75190/0.74600 | 0.74930 | sup 0.76520 (ha 15 candles) | 0.00577 | 0.0046% | A/venda@0.76520 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-29 15:06 | DOGE-USDT-SWAP | 0.04595 | 0.04643/0.04595 | 0.04609 | sup 0.04583 (ha 6 candles) | 0.00048 | 0.0100% | A/venda@0.04680 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-29 15:06 | ARB-USDT-SWAP | 0.09570 | 0.09700/0.09561 | 0.09623 | sup 0.09654 (ha 7 candles) | 0.00113 | 0.0100% | — | descartado_rr_baixo_setup_A |
| 2026-12-29 15:06 | WLD-USDT-SWAP | 0.23770 | 0.24140/0.23770 | 0.23940 | sup 0.23710 (ha 22 candles) | 0.00313 | -0.0163% | — | sem_zona |
| 2026-12-29 15:06 | SUI-USDT-SWAP | 0.54890 | 0.55570/0.54880 | 0.55120 | sup 0.54180 (ha 21 candles) | 0.00573 | 0.0058% | — | sem_zona |
| 2026-12-29 15:06 | UNI-USDT-SWAP | 4.5380 | 4.6370/4.5360 | 4.6140 | res 4.8550 (ha 14 candles) | 0.06357 | -0.0012% | — | sem_zona |
| 2026-12-29 15:06 | LINK-USDT-SWAP | 7.4340 | 7.5370/7.4320 | 7.4990 | — | 0.07450 | 0.0011% | — | invalidado_setup_B |
| 2026-12-29 16:06 | BTC-USDT-SWAP | 47949.0 | 48125.0/47765.2 | 48257.3 | sup 48166.6 (ha 26 candles) | 364.46 | 0.0094% | A/venda@48166.6 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-29 16:06 | ETH-USDT-SWAP | 1533.1 | 1536.3/1527.0 | 1544.0 | sup 1541.8 (ha 10 candles) | 13.24 | 0.0066% | A/venda@1541.8 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-29 16:06 | SOL-USDT-SWAP | 59.16 | 59.22/58.69 | 59.58 | sup 59.29 (ha 7 candles) | 0.48643 | 0.0100% | A/venda@59.29 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-29 16:06 | XRP-USDT-SWAP | 0.74760 | 0.74810/0.74370 | 0.74930 | sup 0.76520 (ha 16 candles) | 0.00582 | 0.0049% | A/venda@0.76520 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-29 16:06 | DOGE-USDT-SWAP | 0.04605 | 0.04609/0.04564 | 0.04609 | sup 0.04583 (ha 7 candles) | 0.00050 | 0.0100% | A/venda@0.04680 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-29 16:06 | ARB-USDT-SWAP | 0.09494 | 0.09595/0.09480 | 0.09623 | sup 0.09654 (ha 8 candles) | 0.00114 | 0.0068% | — | sem_zona |
| 2026-12-29 16:06 | WLD-USDT-SWAP | 0.23690 | 0.23870/0.23460 | 0.23940 | sup 0.23710 (ha 23 candles) | 0.00327 | -0.0290% | A/venda@0.23710 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-29 16:06 | SUI-USDT-SWAP | 0.54720 | 0.54930/0.54340 | 0.55120 | sup 0.54180 (ha 22 candles) | 0.00591 | 0.0071% | — | sem_zona |
| 2026-12-29 16:06 | UNI-USDT-SWAP | 4.5280 | 4.5460/4.4930 | 4.6140 | res 4.8550 (ha 15 candles) | 0.06064 | -0.0015% | — | sem_zona |
| 2026-12-29 16:06 | LINK-USDT-SWAP | 7.3910 | 7.4370/7.3350 | 7.4990 | — | 0.07764 | -0.0003% | B/venda@7.3470 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 17:06 | BTC-USDT-SWAP | 47829.2 | 47959.0/47711.8 | 47829.2 | sup 48166.6 (ha 27 candles) | 360.82 | 0.0099% | A/venda@48166.6 (1t/1c) | zona_mapeada_setup_A |
| 2026-12-29 17:06 | ETH-USDT-SWAP | 1530.5 | 1533.4/1523.3 | 1530.5 | sup 1541.8 (ha 11 candles) | 13.13 | 0.0071% | A/venda@1541.8 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-29 17:06 | SOL-USDT-SWAP | 58.93 | 59.19/58.64 | 58.93 | sup 59.29 (ha 8 candles) | 0.49857 | 0.0100% | A/venda@59.29 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-29 17:06 | XRP-USDT-SWAP | 0.74710 | 0.74760/0.74380 | 0.74710 | sup 0.76520 (ha 17 candles) | 0.00574 | 0.0052% | — | zona_expirada_setup_A |
| 2026-12-29 17:06 | DOGE-USDT-SWAP | 0.04588 | 0.04606/0.04572 | 0.04588 | sup 0.04583 (ha 8 candles) | 0.00050 | 0.0100% | A/venda@0.04680 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-29 17:06 | ARB-USDT-SWAP | 0.09451 | 0.09497/0.09359 | 0.09451 | sup 0.09654 (ha 9 candles) | 0.00118 | 0.0069% | — | sem_zona |
| 2026-12-29 17:06 | WLD-USDT-SWAP | 0.23520 | 0.23730/0.23240 | 0.23520 | sup 0.23710 (ha 24 candles) | 0.00329 | -0.0430% | A/venda@0.23710 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-29 17:06 | SUI-USDT-SWAP | 0.54600 | 0.54820/0.54300 | 0.54600 | sup 0.54180 (ha 23 candles) | 0.00591 | 0.0076% | — | sem_zona |
| 2026-12-29 17:06 | UNI-USDT-SWAP | 4.5210 | 4.5390/4.4960 | 4.5210 | res 4.8550 (ha 16 candles) | 0.05943 | -0.0027% | — | sem_zona |
| 2026-12-29 17:06 | LINK-USDT-SWAP | 7.3800 | 7.4040/7.3460 | 7.3800 | sup 7.3970 (ha 24 candles) | 0.07636 | -0.0006% | — | invalidado_setup_B |
| 2026-12-29 18:06 | BTC-USDT-SWAP | 47937.4 | 47988.8/47805.5 | 47829.2 | sup 48166.6 (ha 28 candles) | 362.53 | 0.0092% | A/venda@48166.6 (1t/2c) | zona_mapeada_setup_A |
| 2026-12-29 18:06 | ETH-USDT-SWAP | 1534.4 | 1535.4/1529.3 | 1530.5 | sup 1541.8 (ha 12 candles) | 12.98 | 0.0068% | A/venda@1541.8 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-29 18:06 | SOL-USDT-SWAP | 58.99 | 59.05/58.83 | 58.93 | sup 59.29 (ha 9 candles) | 0.49571 | 0.0100% | A/venda@59.29 (2t/1c) | zona_mapeada_setup_A |
| 2026-12-29 18:06 | XRP-USDT-SWAP | 0.74680 | 0.74920/0.74630 | 0.74710 | sup 0.76520 (ha 18 candles) | 0.00579 | 0.0054% | — | sem_zona |
| 2026-12-29 18:06 | DOGE-USDT-SWAP | 0.04611 | 0.04615/0.04586 | 0.04588 | sup 0.04583 (ha 9 candles) | 0.00050 | 0.0100% | — | zona_expirada_setup_A |
| 2026-12-29 18:06 | ARB-USDT-SWAP | 0.09411 | 0.09475/0.09379 | 0.09451 | sup 0.09654 (ha 10 candles) | 0.00120 | 0.0048% | — | sem_zona |
| 2026-12-29 18:06 | WLD-USDT-SWAP | 0.23650 | 0.23880/0.23510 | 0.23520 | sup 0.23710 (ha 25 candles) | 0.00341 | -0.0560% | A/venda@0.23710 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-29 18:06 | SUI-USDT-SWAP | 0.54550 | 0.54790/0.54300 | 0.54600 | sup 0.54180 (ha 24 candles) | 0.00600 | 0.0076% | — | sem_zona |
| 2026-12-29 18:06 | UNI-USDT-SWAP | 4.5070 | 4.5300/4.4830 | 4.5210 | res 4.8550 (ha 17 candles) | 0.05943 | -0.0015% | — | sem_zona |
| 2026-12-29 18:06 | LINK-USDT-SWAP | 7.3710 | 7.4060/7.3500 | 7.3800 | sup 7.3970 (ha 25 candles) | 0.07664 | 0.0006% | A/venda@7.3970 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-29 19:06 | BTC-USDT-SWAP | 48115.9 | 48147.4/47923.3 | 47829.2 | sup 48166.6 (ha 29 candles) | 342.21 | 0.0092% | A/venda@48166.6 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-29 19:06 | ETH-USDT-SWAP | 1539.4 | 1541.7/1533.7 | 1530.5 | sup 1541.8 (ha 13 candles) | 12.13 | 0.0071% | A/venda@1541.8 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-29 19:06 | SOL-USDT-SWAP | 59.32 | 59.36/58.93 | 58.93 | sup 59.29 (ha 10 candles) | 0.48786 | 0.0100% | — | zona_expirada_setup_A |
| 2026-12-29 19:06 | XRP-USDT-SWAP | 0.74890 | 0.75010/0.74460 | 0.74710 | sup 0.74370 (ha 3 candles) | 0.00554 | 0.0057% | — | sem_zona |
| 2026-12-29 19:06 | DOGE-USDT-SWAP | 0.04624 | 0.04630/0.04603 | 0.04588 | sup 0.04564 (ha 3 candles) | 0.00047 | 0.0100% | B/venda@0.04597 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 19:06 | ARB-USDT-SWAP | 0.09460 | 0.09481/0.09391 | 0.09451 | sup 0.09654 (ha 11 candles) | 0.00116 | 0.0047% | — | sem_zona |
| 2026-12-29 19:06 | WLD-USDT-SWAP | 0.23810 | 0.23830/0.23600 | 0.23520 | sup 0.23710 (ha 26 candles) | 0.00331 | -0.0614% | — | invalidado_setup_A |
| 2026-12-29 19:06 | SUI-USDT-SWAP | 0.54900 | 0.54960/0.54470 | 0.54600 | sup 0.54180 (ha 25 candles) | 0.00583 | 0.0082% | — | sem_zona |
| 2026-12-29 19:06 | UNI-USDT-SWAP | 4.5280 | 4.5390/4.5030 | 4.5210 | res 4.8550 (ha 18 candles) | 0.05621 | -0.0009% | — | sem_zona |
| 2026-12-29 19:06 | LINK-USDT-SWAP | 7.4110 | 7.4170/7.3680 | 7.3800 | sup 7.3350 (ha 3 candles) | 0.07271 | 0.0001% | A/venda@7.3970 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-29 20:06 | BTC-USDT-SWAP | 48131.9 | 48254.4/47956.1 | 47829.2 | sup 47711.8 (ha 3 candles) | 322.39 | 0.0077% | — | zona_expirada_setup_A |
| 2026-12-29 20:06 | ETH-USDT-SWAP | 1538.0 | 1543.8/1532.2 | 1530.5 | sup 1523.3 (ha 3 candles) | 11.23 | 0.0068% | A/venda@1541.8 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-29 20:06 | SOL-USDT-SWAP | 59.46 | 59.66/59.18 | 58.93 | sup 58.64 (ha 3 candles) | 0.47286 | 0.0100% | — | sem_zona |
| 2026-12-29 20:06 | XRP-USDT-SWAP | 0.75080 | 0.75320/0.74850 | 0.74710 | sup 0.74370 (ha 4 candles) | 0.00528 | 0.0035% | — | sem_zona |
| 2026-12-29 20:06 | DOGE-USDT-SWAP | 0.04628 | 0.04646/0.04615 | 0.04588 | sup 0.04564 (ha 4 candles) | 0.00045 | 0.0100% | B/venda@0.04597 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-29 20:06 | ARB-USDT-SWAP | 0.09501 | 0.09536/0.09430 | 0.09451 | sup 0.09359 (ha 3 candles) | 0.00111 | 0.0024% | — | sem_zona |
| 2026-12-29 20:06 | WLD-USDT-SWAP | 0.23980 | 0.24100/0.23710 | 0.23520 | sup 0.23240 (ha 3 candles) | 0.00341 | -0.0619% | B/venda@0.23930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 20:06 | SUI-USDT-SWAP | 0.55050 | 0.55330/0.54740 | 0.54600 | sup 0.54300 (ha 3 candles) | 0.00571 | 0.0100% | B/venda@0.55470 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 20:06 | UNI-USDT-SWAP | 4.5540 | 4.5740/4.5120 | 4.5210 | res 4.8550 (ha 19 candles) | 0.05421 | 0.0010% | — | sem_zona |
| 2026-12-29 20:06 | LINK-USDT-SWAP | 7.4340 | 7.4430/7.3920 | 7.3800 | sup 7.3350 (ha 4 candles) | 0.06771 | 0.0024% | — | invalidado_setup_A |
| 2026-12-29 21:06 | BTC-USDT-SWAP | 48050.1 | 48196.8/48026.1 | 48050.1 | sup 47711.8 (ha 4 candles) | 319.84 | 0.0062% | — | sem_zona |
| 2026-12-29 21:06 | ETH-USDT-SWAP | 1537.0 | 1540.4/1535.8 | 1537.0 | sup 1523.3 (ha 4 candles) | 11.07 | 0.0064% | — | descartado_rr_baixo_setup_A |
| 2026-12-29 21:06 | SOL-USDT-SWAP | 59.32 | 59.55/59.25 | 59.32 | sup 58.64 (ha 4 candles) | 0.47500 | 0.0100% | — | sem_zona |
| 2026-12-29 21:06 | XRP-USDT-SWAP | 0.74990 | 0.75180/0.74890 | 0.74990 | sup 0.74370 (ha 5 candles) | 0.00526 | 0.0035% | — | sem_zona |
| 2026-12-29 21:06 | DOGE-USDT-SWAP | 0.04623 | 0.04635/0.04621 | 0.04623 | sup 0.04564 (ha 5 candles) | 0.00044 | 0.0100% | B/venda@0.04597 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-29 21:06 | ARB-USDT-SWAP | 0.09460 | 0.09523/0.09450 | 0.09460 | sup 0.09359 (ha 4 candles) | 0.00112 | -0.0022% | — | sem_zona |
| 2026-12-29 21:06 | WLD-USDT-SWAP | 0.23980 | 0.24100/0.23890 | 0.23980 | sup 0.23240 (ha 4 candles) | 0.00345 | -0.0561% | B/venda@0.23930 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-29 21:06 | SUI-USDT-SWAP | 0.54850 | 0.55210/0.54840 | 0.54850 | sup 0.54300 (ha 3 candles) | 0.00580 | 0.0100% | B/venda@0.55470 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-29 21:06 | UNI-USDT-SWAP | 4.5130 | 4.5640/4.5120 | 4.5130 | res 4.8550 (ha 20 candles) | 0.05493 | -0.0000% | — | sem_zona |
| 2026-12-29 21:06 | LINK-USDT-SWAP | 7.4030 | 7.4430/7.4000 | 7.4030 | sup 7.3350 (ha 5 candles) | 0.06650 | 0.0068% | — | sem_zona |
| 2026-12-29 22:06 | BTC-USDT-SWAP | 48170.1 | 48214.3/47966.4 | 48050.1 | sup 47711.8 (ha 5 candles) | 304.54 | 0.0058% | — | sem_zona |
| 2026-12-29 22:06 | ETH-USDT-SWAP | 1540.4 | 1542.7/1535.5 | 1537.0 | sup 1523.3 (ha 5 candles) | 10.62 | 0.0054% | — | sem_zona |
| 2026-12-29 22:06 | SOL-USDT-SWAP | 59.48 | 59.55/59.27 | 59.32 | sup 58.64 (ha 5 candles) | 0.45643 | 0.0100% | — | sem_zona |
| 2026-12-29 22:06 | XRP-USDT-SWAP | 0.75120 | 0.75170/0.74860 | 0.74990 | sup 0.74370 (ha 6 candles) | 0.00494 | 0.0044% | — | sem_zona |
| 2026-12-29 22:06 | DOGE-USDT-SWAP | 0.04628 | 0.04639/0.04618 | 0.04623 | sup 0.04564 (ha 6 candles) | 0.00040 | 0.0100% | B/venda@0.04597 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-29 22:06 | ARB-USDT-SWAP | 0.09472 | 0.09507/0.09440 | 0.09460 | sup 0.09359 (ha 5 candles) | 0.00105 | -0.0002% | — | sem_zona |
| 2026-12-29 22:06 | WLD-USDT-SWAP | 0.23960 | 0.24110/0.23920 | 0.23980 | sup 0.23240 (ha 5 candles) | 0.00328 | -0.0529% | — | descartado_rr_baixo_setup_B |
| 2026-12-29 22:06 | SUI-USDT-SWAP | 0.55040 | 0.55200/0.54800 | 0.54850 | sup 0.54300 (ha 4 candles) | 0.00557 | 0.0100% | B/venda@0.55470 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-29 22:06 | UNI-USDT-SWAP | 4.5610 | 4.5660/4.5100 | 4.5130 | res 4.8550 (ha 21 candles) | 0.05529 | 0.0004% | — | sem_zona |
| 2026-12-29 22:06 | LINK-USDT-SWAP | 7.4150 | 7.4200/7.3840 | 7.4030 | sup 7.3350 (ha 6 candles) | 0.06321 | 0.0100% | — | sem_zona |
| 2026-12-29 23:06 | BTC-USDT-SWAP | 48159.9 | 48325.0/47970.7 | 48050.1 | sup 47711.8 (ha 6 candles) | 308.39 | 0.0058% | — | sem_zona |
| 2026-12-29 23:06 | ETH-USDT-SWAP | 1539.7 | 1546.5/1533.3 | 1537.0 | sup 1523.3 (ha 6 candles) | 10.90 | 0.0053% | — | sem_zona |
| 2026-12-29 23:06 | SOL-USDT-SWAP | 59.39 | 59.65/59.14 | 59.32 | sup 58.64 (ha 6 candles) | 0.46286 | 0.0100% | — | sem_zona |
| 2026-12-29 23:06 | XRP-USDT-SWAP | 0.74950 | 0.75230/0.74750 | 0.74990 | sup 0.74370 (ha 7 candles) | 0.00487 | 0.0043% | — | sem_zona |
| 2026-12-29 23:06 | DOGE-USDT-SWAP | 0.04614 | 0.04640/0.04605 | 0.04623 | sup 0.04564 (ha 7 candles) | 0.00038 | 0.0100% | — | invalidado_setup_B |
| 2026-12-29 23:06 | ARB-USDT-SWAP | 0.09432 | 0.09509/0.09408 | 0.09460 | sup 0.09359 (ha 6 candles) | 0.00104 | -0.0014% | — | sem_zona |
| 2026-12-29 23:06 | WLD-USDT-SWAP | 0.23840 | 0.24020/0.23780 | 0.23980 | sup 0.23240 (ha 6 candles) | 0.00323 | -0.0454% | — | sem_zona |
| 2026-12-29 23:06 | SUI-USDT-SWAP | 0.54840 | 0.55150/0.54640 | 0.54850 | sup 0.54300 (ha 5 candles) | 0.00554 | 0.0100% | B/venda@0.55470 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-29 23:06 | UNI-USDT-SWAP | 4.5190 | 4.5670/4.5180 | 4.5130 | res 4.5740 (ha 3 candles) | 0.05479 | 0.0000% | — | sem_zona |
| 2026-12-29 23:06 | LINK-USDT-SWAP | 7.3860 | 7.4340/7.3680 | 7.4030 | sup 7.3350 (ha 7 candles) | 0.06314 | 0.0100% | B/venda@7.3470 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 00:06 | BTC-USDT-SWAP | 48207.7 | 48431.3/47914.1 | 48050.1 | sup 47711.8 (ha 7 candles) | 329.07 | 0.0056% | — | sem_zona |
| 2026-12-30 00:06 | ETH-USDT-SWAP | 1544.5 | 1549.9/1536.0 | 1537.0 | sup 1523.3 (ha 7 candles) | 11.40 | 0.0050% | — | sem_zona |
| 2026-12-30 00:06 | SOL-USDT-SWAP | 59.40 | 59.61/59.04 | 59.32 | sup 58.64 (ha 7 candles) | 0.48643 | 0.0100% | — | sem_zona |
| 2026-12-30 00:06 | XRP-USDT-SWAP | 0.75040 | 0.75330/0.74680 | 0.74990 | sup 0.74370 (ha 8 candles) | 0.00506 | 0.0042% | — | sem_zona |
| 2026-12-30 00:06 | DOGE-USDT-SWAP | 0.04611 | 0.04628/0.04585 | 0.04623 | sup 0.04564 (ha 8 candles) | 0.00039 | 0.0100% | — | sem_zona |
| 2026-12-30 00:06 | ARB-USDT-SWAP | 0.09473 | 0.09478/0.09394 | 0.09460 | sup 0.09359 (ha 7 candles) | 0.00106 | -0.0022% | — | sem_zona |
| 2026-12-30 00:06 | WLD-USDT-SWAP | 0.23910 | 0.23940/0.23730 | 0.23980 | sup 0.23240 (ha 7 candles) | 0.00319 | -0.0374% | — | sem_zona |
| 2026-12-30 00:06 | SUI-USDT-SWAP | 0.54940 | 0.55080/0.54580 | 0.54850 | sup 0.54300 (ha 6 candles) | 0.00561 | 0.0100% | B/venda@0.55470 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-30 00:06 | UNI-USDT-SWAP | 4.5310 | 4.5380/4.4870 | 4.5130 | res 4.5740 (ha 4 candles) | 0.05607 | 0.0017% | — | sem_zona |
| 2026-12-30 00:06 | LINK-USDT-SWAP | 7.4010 | 7.4180/7.3410 | 7.4030 | sup 7.3350 (ha 8 candles) | 0.06579 | 0.0100% | — | invalidado_setup_B |
| 2026-12-30 01:06 | BTC-USDT-SWAP | 47875.1 | 48345.0/47848.6 | 47875.1 | sup 47711.8 (ha 8 candles) | 344.19 | 0.0060% | — | sem_zona |
| 2026-12-30 01:06 | ETH-USDT-SWAP | 1538.3 | 1550.8/1537.3 | 1538.3 | sup 1523.3 (ha 8 candles) | 11.64 | 0.0035% | — | sem_zona |
| 2026-12-30 01:06 | SOL-USDT-SWAP | 59.06 | 59.58/59.00 | 59.06 | sup 58.64 (ha 8 candles) | 0.50786 | 0.0100% | — | sem_zona |
| 2026-12-30 01:06 | XRP-USDT-SWAP | 0.74780 | 0.75220/0.74710 | 0.74780 | sup 0.74370 (ha 9 candles) | 0.00509 | 0.0058% | — | sem_zona |
| 2026-12-30 01:06 | DOGE-USDT-SWAP | 0.04578 | 0.04623/0.04572 | 0.04578 | sup 0.04564 (ha 9 candles) | 0.00039 | 0.0100% | — | sem_zona |
| 2026-12-30 01:06 | ARB-USDT-SWAP | 0.09405 | 0.09499/0.09393 | 0.09405 | sup 0.09359 (ha 8 candles) | 0.00108 | -0.0051% | — | sem_zona |
| 2026-12-30 01:06 | WLD-USDT-SWAP | 0.23710 | 0.24010/0.23680 | 0.23710 | sup 0.23240 (ha 8 candles) | 0.00316 | -0.0327% | — | sem_zona |
| 2026-12-30 01:06 | SUI-USDT-SWAP | 0.54620 | 0.55130/0.54500 | 0.54620 | sup 0.54300 (ha 7 candles) | 0.00564 | 0.0100% | B/venda@0.55470 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-30 01:06 | UNI-USDT-SWAP | 4.5130 | 4.5550/4.5030 | 4.5130 | res 4.5740 (ha 5 candles) | 0.05621 | 0.0014% | — | sem_zona |
| 2026-12-30 01:06 | LINK-USDT-SWAP | 7.3520 | 7.4220/7.3420 | 7.3520 | sup 7.3350 (ha 9 candles) | 0.06850 | 0.0100% | — | sem_zona |
| 2026-12-30 02:06 | BTC-USDT-SWAP | 47906.7 | 48088.8/47660.3 | 47875.1 | sup 47711.8 (ha 9 candles) | 339.44 | 0.0060% | — | sem_zona |
| 2026-12-30 02:06 | ETH-USDT-SWAP | 1542.9 | 1545.4/1533.0 | 1538.3 | sup 1523.3 (ha 9 candles) | 11.24 | 0.0028% | — | sem_zona |
| 2026-12-30 02:06 | SOL-USDT-SWAP | 59.08 | 59.25/58.82 | 59.06 | sup 58.64 (ha 9 candles) | 0.48929 | 0.0100% | — | sem_zona |
| 2026-12-30 02:06 | XRP-USDT-SWAP | 0.74820 | 0.74950/0.74510 | 0.74780 | sup 0.74370 (ha 10 candles) | 0.00491 | 0.0056% | — | sem_zona |
| 2026-12-30 02:06 | DOGE-USDT-SWAP | 0.04596 | 0.04602/0.04562 | 0.04578 | sup 0.04564 (ha 10 candles) | 0.00037 | 0.0100% | — | sem_zona |
| 2026-12-30 02:06 | ARB-USDT-SWAP | 0.09432 | 0.09445/0.09377 | 0.09405 | sup 0.09359 (ha 9 candles) | 0.00103 | 0.0006% | — | sem_zona |
| 2026-12-30 02:06 | WLD-USDT-SWAP | 0.23820 | 0.23870/0.23640 | 0.23710 | sup 0.23240 (ha 9 candles) | 0.00307 | -0.0286% | — | sem_zona |
| 2026-12-30 02:06 | SUI-USDT-SWAP | 0.54750 | 0.54840/0.54420 | 0.54620 | sup 0.54300 (ha 8 candles) | 0.00529 | 0.0100% | B/venda@0.55470 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-30 02:06 | UNI-USDT-SWAP | 4.5270 | 4.5410/4.4970 | 4.5130 | res 4.5740 (ha 6 candles) | 0.05529 | 0.0009% | — | sem_zona |
| 2026-12-30 02:06 | LINK-USDT-SWAP | 7.3700 | 7.3800/7.3230 | 7.3520 | sup 7.3350 (ha 10 candles) | 0.06571 | 0.0100% | — | sem_zona |
| 2026-12-30 03:06 | BTC-USDT-SWAP | 48653.4 | 48813.6/47901.6 | 47875.1 | sup 47711.8 (ha 10 candles) | 365.67 | 0.0056% | — | sem_zona |
| 2026-12-30 03:06 | ETH-USDT-SWAP | 1574.4 | 1578.7/1542.8 | 1538.3 | sup 1523.3 (ha 10 candles) | 12.47 | 0.0022% | — | sem_zona |
| 2026-12-30 03:06 | SOL-USDT-SWAP | 60.14 | 60.32/59.06 | 59.06 | sup 58.64 (ha 10 candles) | 0.53000 | 0.0100% | B/venda@60.44 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 03:06 | XRP-USDT-SWAP | 0.75620 | 0.76050/0.74810 | 0.74780 | sup 0.74370 (ha 11 candles) | 0.00515 | 0.0061% | B/venda@0.75930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 03:06 | DOGE-USDT-SWAP | 0.04671 | 0.04681/0.04596 | 0.04578 | sup 0.04564 (ha 11 candles) | 0.00039 | 0.0100% | — | sem_zona |
| 2026-12-30 03:06 | ARB-USDT-SWAP | 0.09582 | 0.09649/0.09430 | 0.09405 | sup 0.09359 (ha 10 candles) | 0.00109 | 0.0019% | — | sem_zona |
| 2026-12-30 03:06 | WLD-USDT-SWAP | 0.24760 | 0.24830/0.23800 | 0.23710 | sup 0.23240 (ha 10 candles) | 0.00357 | -0.0257% | — | sem_zona |
| 2026-12-30 03:06 | SUI-USDT-SWAP | 0.55870 | 0.56130/0.54740 | 0.54620 | sup 0.54300 (ha 9 candles) | 0.00579 | 0.0100% | — | invalidado_setup_B |
| 2026-12-30 03:06 | UNI-USDT-SWAP | 4.6340 | 4.6470/4.5230 | 4.5130 | res 4.5740 (ha 7 candles) | 0.05986 | 0.0067% | A/compra@4.5740 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-30 03:06 | LINK-USDT-SWAP | 7.4970 | 7.5230/7.3670 | 7.3520 | sup 7.3350 (ha 11 candles) | 0.07143 | 0.0100% | — | sem_zona |
| 2026-12-30 04:06 | BTC-USDT-SWAP | 48632.7 | 48857.0/48512.6 | 47875.1 | sup 47711.8 (ha 11 candles) | 367.64 | 0.0043% | — | sem_zona |
| 2026-12-30 04:06 | ETH-USDT-SWAP | 1570.8 | 1581.5/1568.5 | 1538.3 | sup 1523.3 (ha 11 candles) | 12.59 | 0.0009% | — | sem_zona |
| 2026-12-30 04:06 | SOL-USDT-SWAP | 60.03 | 60.40/59.95 | 59.06 | sup 58.64 (ha 11 candles) | 0.52500 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-30 04:06 | XRP-USDT-SWAP | 0.75410 | 0.75830/0.75250 | 0.74780 | sup 0.74370 (ha 12 candles) | 0.00516 | 0.0037% | — | confirmado_calibracao_setup_B |
| 2026-12-30 04:06 | DOGE-USDT-SWAP | 0.04646 | 0.04684/0.04637 | 0.04578 | sup 0.04564 (ha 12 candles) | 0.00039 | 0.0100% | — | sem_zona |
| 2026-12-30 04:06 | ARB-USDT-SWAP | 0.09523 | 0.09631/0.09508 | 0.09405 | sup 0.09359 (ha 11 candles) | 0.00109 | -0.0001% | — | sem_zona |
| 2026-12-30 04:06 | WLD-USDT-SWAP | 0.24600 | 0.25050/0.24590 | 0.23710 | sup 0.23240 (ha 11 candles) | 0.00369 | -0.0197% | — | sem_zona |
| 2026-12-30 04:06 | SUI-USDT-SWAP | 0.55470 | 0.56160/0.55430 | 0.54620 | sup 0.54300 (ha 10 candles) | 0.00594 | 0.0100% | — | sem_zona |
| 2026-12-30 04:06 | UNI-USDT-SWAP | 4.6050 | 4.6570/4.6050 | 4.5130 | res 4.5740 (ha 8 candles) | 0.05871 | 0.0073% | A/compra@4.5740 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-30 04:06 | LINK-USDT-SWAP | 7.4550 | 7.5280/7.4450 | 7.3520 | sup 7.3350 (ha 12 candles) | 0.07279 | 0.0100% | — | sem_zona |
| 2026-12-30 05:06 | BTC-USDT-SWAP | 48596.5 | 48720.1/48437.7 | 48596.5 | sup 47660.3 (ha 3 candles) | 361.89 | 0.0030% | — | sem_zona |
| 2026-12-30 05:06 | ETH-USDT-SWAP | 1574.0 | 1577.0/1564.3 | 1574.0 | — | 12.24 | 0.0007% | — | sem_zona |
| 2026-12-30 05:06 | SOL-USDT-SWAP | 60.02 | 60.16/59.82 | 60.02 | — | 0.49500 | 0.0100% | B/venda@59.85 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 05:06 | XRP-USDT-SWAP | 0.75590 | 0.75710/0.75300 | 0.75590 | sup 0.74510 (ha 3 candles) | 0.00503 | 0.0024% | — | sem_zona |
| 2026-12-30 05:06 | DOGE-USDT-SWAP | 0.04660 | 0.04666/0.04636 | 0.04660 | sup 0.04562 (ha 3 candles) | 0.00038 | 0.0074% | — | sem_zona |
| 2026-12-30 05:06 | ARB-USDT-SWAP | 0.09594 | 0.09641/0.09510 | 0.09594 | sup 0.09377 (ha 3 candles) | 0.00108 | -0.0026% | — | sem_zona |
| 2026-12-30 05:06 | WLD-USDT-SWAP | 0.24620 | 0.24770/0.24450 | 0.24620 | sup 0.23640 (ha 3 candles) | 0.00365 | -0.0129% | — | sem_zona |
| 2026-12-30 05:06 | SUI-USDT-SWAP | 0.55640 | 0.55830/0.55300 | 0.55640 | — | 0.00583 | 0.0100% | B/compra@0.55570 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 05:06 | UNI-USDT-SWAP | 4.6040 | 4.6270/4.5900 | 4.6040 | res 4.5740 (ha 9 candles) | 0.05414 | 0.0055% | A/compra@4.5740 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-30 05:06 | LINK-USDT-SWAP | 7.4910 | 7.5160/7.4270 | 7.4910 | sup 7.3230 (ha 3 candles) | 0.07164 | 0.0100% | — | sem_zona |
| 2026-12-30 06:06 | BTC-USDT-SWAP | 48810.0 | 48810.0/48505.5 | 48596.5 | sup 47660.3 (ha 4 candles) | 357.94 | 0.0012% | — | sem_zona |
| 2026-12-30 06:06 | ETH-USDT-SWAP | 1578.5 | 1579.5/1570.8 | 1574.0 | — | 12.20 | 0.0008% | B/venda@1584.6 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 06:06 | SOL-USDT-SWAP | 60.72 | 60.74/59.94 | 60.02 | — | 0.51429 | 0.0100% | — | invalidado_setup_B |
| 2026-12-30 06:06 | XRP-USDT-SWAP | 0.75760 | 0.75880/0.75380 | 0.75590 | sup 0.74510 (ha 4 candles) | 0.00507 | 0.0020% | — | sem_zona |
| 2026-12-30 06:06 | DOGE-USDT-SWAP | 0.04686 | 0.04693/0.04649 | 0.04660 | sup 0.04562 (ha 4 candles) | 0.00038 | 0.0057% | — | sem_zona |
| 2026-12-30 06:06 | ARB-USDT-SWAP | 0.09673 | 0.09677/0.09561 | 0.09594 | sup 0.09377 (ha 4 candles) | 0.00108 | -0.0043% | — | sem_zona |
| 2026-12-30 06:06 | WLD-USDT-SWAP | 0.25280 | 0.25330/0.24600 | 0.24620 | sup 0.23640 (ha 4 candles) | 0.00388 | -0.0087% | — | sem_zona |
| 2026-12-30 06:06 | SUI-USDT-SWAP | 0.56050 | 0.56050/0.55500 | 0.55640 | — | 0.00580 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-30 06:06 | UNI-USDT-SWAP | 4.6300 | 4.6540/4.5860 | 4.6040 | res 4.5740 (ha 10 candles) | 0.05521 | 0.0030% | — | confirmado_calibracao_setup_A |
| 2026-12-30 06:06 | LINK-USDT-SWAP | 7.5310 | 7.5360/7.4680 | 7.4910 | sup 7.3230 (ha 4 candles) | 0.06921 | 0.0100% | — | sem_zona |
| 2026-12-30 07:06 | BTC-USDT-SWAP | 48630.0 | 48981.0/48573.4 | 48596.5 | sup 47660.3 (ha 5 candles) | 369.40 | 0.0011% | — | sem_zona |
| 2026-12-30 07:06 | ETH-USDT-SWAP | 1572.6 | 1584.0/1569.4 | 1574.0 | — | 12.52 | 0.0019% | — | descartado_rr_baixo_setup_B |
| 2026-12-30 07:06 | SOL-USDT-SWAP | 60.19 | 60.91/60.19 | 60.02 | — | 0.52643 | 0.0100% | B/venda@60.44 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 07:06 | XRP-USDT-SWAP | 0.75490 | 0.76000/0.75430 | 0.75590 | sup 0.74510 (ha 5 candles) | 0.00521 | 0.0009% | — | sem_zona |
| 2026-12-30 07:06 | DOGE-USDT-SWAP | 0.04661 | 0.04698/0.04658 | 0.04660 | sup 0.04562 (ha 5 candles) | 0.00038 | 0.0036% | — | sem_zona |
| 2026-12-30 07:06 | ARB-USDT-SWAP | 0.09686 | 0.09741/0.09670 | 0.09594 | sup 0.09377 (ha 5 candles) | 0.00104 | -0.0057% | — | sem_zona |
| 2026-12-30 07:06 | WLD-USDT-SWAP | 0.25190 | 0.25330/0.25020 | 0.24620 | sup 0.23640 (ha 5 candles) | 0.00375 | -0.0005% | — | sem_zona |
| 2026-12-30 07:06 | SUI-USDT-SWAP | 0.55670 | 0.56210/0.55670 | 0.55640 | — | 0.00581 | 0.0100% | B/compra@0.56080 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 07:06 | UNI-USDT-SWAP | 4.6350 | 4.6520/4.5970 | 4.6040 | res 4.6570 (ha 3 candles) | 0.05607 | 0.0000% | — | sem_zona |
| 2026-12-30 07:06 | LINK-USDT-SWAP | 7.5160 | 7.5530/7.4840 | 7.4910 | sup 7.3230 (ha 5 candles) | 0.07000 | 0.0100% | — | sem_zona |
| 2026-12-30 08:06 | BTC-USDT-SWAP | 48811.0 | 48811.0/48518.5 | 48596.5 | sup 47660.3 (ha 6 candles) | 377.20 | 0.0016% | — | sem_zona |
| 2026-12-30 08:06 | ETH-USDT-SWAP | 1579.5 | 1579.9/1569.6 | 1574.0 | — | 12.81 | 0.0018% | — | sem_zona |
| 2026-12-30 08:06 | SOL-USDT-SWAP | 60.44 | 60.47/60.10 | 60.02 | — | 0.53714 | 0.0100% | B/venda@60.44 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-30 08:06 | XRP-USDT-SWAP | 0.75750 | 0.75760/0.75330 | 0.75590 | sup 0.74510 (ha 6 candles) | 0.00531 | 0.0003% | — | sem_zona |
| 2026-12-30 08:06 | DOGE-USDT-SWAP | 0.04687 | 0.04688/0.04651 | 0.04660 | sup 0.04562 (ha 6 candles) | 0.00039 | 0.0053% | — | sem_zona |
| 2026-12-30 08:06 | ARB-USDT-SWAP | 0.09742 | 0.09746/0.09664 | 0.09594 | sup 0.09377 (ha 6 candles) | 0.00103 | -0.0080% | — | sem_zona |
| 2026-12-30 08:06 | WLD-USDT-SWAP | 0.25460 | 0.25480/0.25160 | 0.24620 | sup 0.23640 (ha 6 candles) | 0.00371 | 0.0040% | — | sem_zona |
| 2026-12-30 08:06 | SUI-USDT-SWAP | 0.56070 | 0.56090/0.55530 | 0.55640 | — | 0.00586 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-30 08:06 | UNI-USDT-SWAP | 4.6360 | 4.6540/4.6200 | 4.6040 | res 4.6570 (ha 4 candles) | 0.05514 | -0.0028% | — | sem_zona |
| 2026-12-30 08:06 | LINK-USDT-SWAP | 7.5610 | 7.5610/7.5020 | 7.4910 | sup 7.3230 (ha 6 candles) | 0.07021 | 0.0097% | — | sem_zona |
| 2026-12-30 09:06 | BTC-USDT-SWAP | 48657.1 | 48943.4/48614.0 | 48657.1 | sup 47660.3 (ha 7 candles) | 384.72 | 0.0017% | — | sem_zona |
| 2026-12-30 09:06 | ETH-USDT-SWAP | 1578.7 | 1591.4/1575.4 | 1578.7 | — | 13.39 | 0.0023% | — | sem_zona |
| 2026-12-30 09:06 | SOL-USDT-SWAP | 60.36 | 60.68/60.24 | 60.36 | — | 0.53786 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-30 09:06 | XRP-USDT-SWAP | 0.75580 | 0.75950/0.75470 | 0.75580 | sup 0.74510 (ha 7 candles) | 0.00526 | 0.0015% | — | sem_zona |
| 2026-12-30 09:06 | DOGE-USDT-SWAP | 0.04681 | 0.04711/0.04672 | 0.04681 | sup 0.04562 (ha 7 candles) | 0.00040 | 0.0045% | — | sem_zona |
| 2026-12-30 09:06 | ARB-USDT-SWAP | 0.09725 | 0.09822/0.09690 | 0.09725 | sup 0.09377 (ha 7 candles) | 0.00106 | -0.0072% | — | sem_zona |
| 2026-12-30 09:06 | WLD-USDT-SWAP | 0.25060 | 0.25570/0.25020 | 0.25060 | sup 0.23640 (ha 7 candles) | 0.00394 | 0.0100% | — | sem_zona |
| 2026-12-30 09:06 | SUI-USDT-SWAP | 0.55960 | 0.56270/0.55860 | 0.55960 | — | 0.00581 | 0.0100% | B/compra@0.55570 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 09:06 | UNI-USDT-SWAP | 4.6560 | 4.6790/4.6110 | 4.6560 | res 4.6570 (ha 5 candles) | 0.05743 | -0.0047% | — | sem_zona |
| 2026-12-30 09:06 | LINK-USDT-SWAP | 7.5570 | 7.6080/7.5390 | 7.5570 | sup 7.3230 (ha 7 candles) | 0.07164 | 0.0069% | — | sem_zona |
| 2026-12-30 10:06 | BTC-USDT-SWAP | 48657.7 | 48798.4/48588.0 | 48657.1 | sup 47660.3 (ha 8 candles) | 378.44 | 0.0021% | — | sem_zona |
| 2026-12-30 10:06 | ETH-USDT-SWAP | 1577.6 | 1582.5/1571.3 | 1578.7 | — | 13.36 | 0.0037% | — | sem_zona |
| 2026-12-30 10:06 | SOL-USDT-SWAP | 60.31 | 60.48/60.23 | 60.36 | — | 0.52143 | 0.0100% | B/venda@60.67 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 10:06 | XRP-USDT-SWAP | 0.75500 | 0.75720/0.75420 | 0.75580 | sup 0.74510 (ha 8 candles) | 0.00514 | 0.0020% | — | sem_zona |
| 2026-12-30 10:06 | DOGE-USDT-SWAP | 0.04679 | 0.04695/0.04670 | 0.04681 | sup 0.04562 (ha 8 candles) | 0.00039 | 0.0031% | — | sem_zona |
| 2026-12-30 10:06 | ARB-USDT-SWAP | 0.09747 | 0.09781/0.09703 | 0.09725 | sup 0.09377 (ha 8 candles) | 0.00104 | -0.0021% | — | sem_zona |
| 2026-12-30 10:06 | WLD-USDT-SWAP | 0.25340 | 0.25400/0.25030 | 0.25060 | sup 0.23640 (ha 8 candles) | 0.00393 | 0.0100% | — | sem_zona |
| 2026-12-30 10:06 | SUI-USDT-SWAP | 0.56160 | 0.56360/0.55840 | 0.55960 | — | 0.00576 | 0.0100% | B/compra@0.55570 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-30 10:06 | UNI-USDT-SWAP | 4.6610 | 4.6850/4.6450 | 4.6560 | res 4.6570 (ha 6 candles) | 0.05586 | -0.0033% | A/compra@4.6570 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-30 10:06 | LINK-USDT-SWAP | 7.5210 | 7.5790/7.5180 | 7.5570 | sup 7.3230 (ha 8 candles) | 0.07236 | 0.0082% | — | sem_zona |
| 2026-12-30 11:06 | BTC-USDT-SWAP | 48787.4 | 48811.6/48520.0 | 48657.1 | sup 47660.3 (ha 9 candles) | 387.08 | 0.0035% | — | sem_zona |
| 2026-12-30 11:06 | ETH-USDT-SWAP | 1579.8 | 1581.4/1571.0 | 1578.7 | — | 13.77 | 0.0046% | B/venda@1589.5 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 11:06 | SOL-USDT-SWAP | 60.41 | 60.42/60.14 | 60.36 | — | 0.52000 | 0.0100% | B/venda@60.67 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-30 11:06 | XRP-USDT-SWAP | 0.75500 | 0.75600/0.75270 | 0.75580 | sup 0.74510 (ha 9 candles) | 0.00516 | 0.0041% | — | sem_zona |
| 2026-12-30 11:06 | DOGE-USDT-SWAP | 0.04686 | 0.04691/0.04670 | 0.04681 | sup 0.04562 (ha 9 candles) | 0.00040 | 0.0042% | — | sem_zona |
| 2026-12-30 11:06 | ARB-USDT-SWAP | 0.09783 | 0.09783/0.09687 | 0.09725 | sup 0.09377 (ha 9 candles) | 0.00105 | 0.0073% | — | sem_zona |
| 2026-12-30 11:06 | WLD-USDT-SWAP | 0.25340 | 0.25540/0.25260 | 0.25060 | sup 0.23640 (ha 9 candles) | 0.00398 | 0.0100% | — | sem_zona |
| 2026-12-30 11:06 | SUI-USDT-SWAP | 0.56220 | 0.56290/0.55970 | 0.55960 | — | 0.00572 | 0.0100% | B/compra@0.55570 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-30 11:06 | UNI-USDT-SWAP | 4.6960 | 4.7060/4.6530 | 4.6560 | res 4.6570 (ha 7 candles) | 0.05593 | 0.0012% | — | descartado_rr_baixo_setup_A |
| 2026-12-30 11:06 | LINK-USDT-SWAP | 7.5350 | 7.5420/7.4940 | 7.5570 | sup 7.3230 (ha 9 candles) | 0.07271 | 0.0100% | — | sem_zona |
| 2026-12-30 12:06 | BTC-USDT-SWAP | 49102.4 | 49235.4/48572.8 | 48657.1 | sup 47660.3 (ha 10 candles) | 416.70 | 0.0048% | — | sem_zona |
| 2026-12-30 12:06 | ETH-USDT-SWAP | 1585.3 | 1598.8/1574.0 | 1578.7 | — | 15.03 | 0.0055% | B/venda@1589.5 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-30 12:06 | SOL-USDT-SWAP | 60.48 | 60.88/60.06 | 60.36 | — | 0.55857 | 0.0100% | B/venda@60.67 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-30 12:06 | XRP-USDT-SWAP | 0.75510 | 0.76040/0.75110 | 0.75580 | sup 0.74510 (ha 10 candles) | 0.00561 | 0.0069% | B/venda@0.75930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 12:06 | DOGE-USDT-SWAP | 0.04687 | 0.04723/0.04657 | 0.04681 | sup 0.04562 (ha 10 candles) | 0.00043 | 0.0048% | — | sem_zona |
| 2026-12-30 12:06 | ARB-USDT-SWAP | 0.09755 | 0.09873/0.09691 | 0.09725 | sup 0.09377 (ha 10 candles) | 0.00114 | 0.0100% | — | sem_zona |
| 2026-12-30 12:06 | WLD-USDT-SWAP | 0.25470 | 0.25660/0.25210 | 0.25060 | sup 0.23640 (ha 10 candles) | 0.00416 | 0.0100% | — | sem_zona |
| 2026-12-30 12:06 | SUI-USDT-SWAP | 0.56010 | 0.56620/0.55640 | 0.55960 | — | 0.00614 | 0.0100% | B/compra@0.55570 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-30 12:06 | UNI-USDT-SWAP | 4.7860 | 4.8530/4.6950 | 4.6560 | res 4.6570 (ha 8 candles) | 0.06321 | 0.0087% | — | sem_zona |
| 2026-12-30 12:06 | LINK-USDT-SWAP | 7.5560 | 7.6150/7.5040 | 7.5570 | sup 7.3230 (ha 10 candles) | 0.07807 | 0.0100% | — | sem_zona |
| 2026-12-30 13:06 | BTC-USDT-SWAP | 48862.2 | 49160.0/48634.8 | 48862.2 | sup 47660.3 (ha 11 candles) | 428.91 | 0.0037% | — | sem_zona |
| 2026-12-30 13:06 | ETH-USDT-SWAP | 1576.8 | 1591.6/1563.3 | 1576.8 | — | 16.12 | 0.0035% | B/venda@1589.5 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-30 13:06 | SOL-USDT-SWAP | 59.95 | 60.50/59.64 | 59.95 | — | 0.58357 | 0.0100% | B/venda@60.67 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-30 13:06 | XRP-USDT-SWAP | 0.74920 | 0.75580/0.74670 | 0.74920 | sup 0.74510 (ha 11 candles) | 0.00591 | 0.0078% | B/venda@0.75930 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-30 13:06 | DOGE-USDT-SWAP | 0.04649 | 0.04693/0.04627 | 0.04649 | sup 0.04562 (ha 11 candles) | 0.00045 | 0.0061% | — | sem_zona |
| 2026-12-30 13:06 | ARB-USDT-SWAP | 0.09674 | 0.09770/0.09592 | 0.09674 | sup 0.09377 (ha 11 candles) | 0.00119 | 0.0100% | — | sem_zona |
| 2026-12-30 13:06 | WLD-USDT-SWAP | 0.25190 | 0.25530/0.25020 | 0.25190 | sup 0.23640 (ha 11 candles) | 0.00436 | 0.0083% | — | sem_zona |
| 2026-12-30 13:06 | SUI-USDT-SWAP | 0.55450 | 0.56060/0.55200 | 0.55450 | — | 0.00639 | 0.0100% | B/compra@0.55570 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-30 13:06 | UNI-USDT-SWAP | 4.8320 | 4.8390/4.7420 | 4.8320 | res 4.6570 (ha 9 candles) | 0.06664 | 0.0100% | — | sem_zona |
| 2026-12-30 13:06 | LINK-USDT-SWAP | 7.4800 | 7.5680/7.4400 | 7.4800 | sup 7.3230 (ha 11 candles) | 0.08250 | 0.0100% | — | sem_zona |
| 2026-12-30 14:06 | BTC-USDT-SWAP | 48666.8 | 48939.4/48600.0 | 48862.2 | sup 47660.3 (ha 12 candles) | 416.21 | 0.0035% | — | sem_zona |
| 2026-12-30 14:06 | ETH-USDT-SWAP | 1570.3 | 1578.9/1567.8 | 1576.8 | — | 15.92 | 0.0028% | B/venda@1589.5 (2t/1c) | zona_mapeada_setup_B |
| 2026-12-30 14:06 | SOL-USDT-SWAP | 59.50 | 59.99/59.43 | 59.95 | — | 0.58286 | 0.0100% | B/venda@60.67 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-30 14:06 | XRP-USDT-SWAP | 0.74670 | 0.75000/0.74560 | 0.74920 | sup 0.74510 (ha 12 candles) | 0.00576 | 0.0068% | B/venda@0.75930 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-30 14:06 | DOGE-USDT-SWAP | 0.04628 | 0.04652/0.04614 | 0.04649 | sup 0.04562 (ha 12 candles) | 0.00045 | 0.0092% | B/venda@0.04597 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 14:06 | ARB-USDT-SWAP | 0.09587 | 0.09690/0.09569 | 0.09674 | sup 0.09377 (ha 12 candles) | 0.00122 | 0.0100% | — | sem_zona |
| 2026-12-30 14:06 | WLD-USDT-SWAP | 0.25100 | 0.25230/0.24930 | 0.25190 | sup 0.23640 (ha 12 candles) | 0.00442 | 0.0097% | — | sem_zona |
| 2026-12-30 14:06 | SUI-USDT-SWAP | 0.54920 | 0.55580/0.54920 | 0.55450 | — | 0.00650 | 0.0100% | — | invalidado_setup_B |
| 2026-12-30 14:06 | UNI-USDT-SWAP | 4.7750 | 4.8450/4.7440 | 4.8320 | res 4.6570 (ha 10 candles) | 0.07021 | 0.0100% | — | sem_zona |
| 2026-12-30 14:06 | LINK-USDT-SWAP | 7.4310 | 7.4900/7.4230 | 7.4800 | sup 7.3230 (ha 12 candles) | 0.08179 | 0.0063% | — | sem_zona |
| 2026-12-30 15:06 | BTC-USDT-SWAP | 48394.0 | 48740.0/48314.0 | 48862.2 | sup 47660.3 (ha 13 candles) | 411.18 | 0.0044% | — | sem_zona |
| 2026-12-30 15:06 | ETH-USDT-SWAP | 1557.8 | 1571.3/1555.2 | 1576.8 | — | 16.10 | 0.0038% | B/venda@1589.5 (2t/2c) | zona_mapeada_setup_B |
| 2026-12-30 15:06 | SOL-USDT-SWAP | 58.87 | 59.52/58.78 | 59.95 | — | 0.59429 | 0.0100% | B/venda@60.67 (1t/3c) | zona_mapeada_setup_B |
| 2026-12-30 15:06 | XRP-USDT-SWAP | 0.74310 | 0.74730/0.74150 | 0.74920 | sup 0.74510 (ha 13 candles) | 0.00581 | 0.0059% | B/venda@0.75930 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-30 15:06 | DOGE-USDT-SWAP | 0.04602 | 0.04635/0.04591 | 0.04649 | sup 0.04562 (ha 13 candles) | 0.00044 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-30 15:06 | ARB-USDT-SWAP | 0.09538 | 0.09612/0.09508 | 0.09674 | sup 0.09377 (ha 13 candles) | 0.00121 | 0.0100% | — | sem_zona |
| 2026-12-30 15:06 | WLD-USDT-SWAP | 0.24810 | 0.25140/0.24650 | 0.25190 | sup 0.23640 (ha 13 candles) | 0.00454 | 0.0100% | — | sem_zona |
| 2026-12-30 15:06 | SUI-USDT-SWAP | 0.54650 | 0.55000/0.54530 | 0.55450 | — | 0.00639 | 0.0100% | B/compra@0.54180 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 15:06 | UNI-USDT-SWAP | 4.7030 | 4.7860/4.6960 | 4.8320 | res 4.8530 (ha 3 candles) | 0.07293 | 0.0100% | — | sem_zona |
| 2026-12-30 15:06 | LINK-USDT-SWAP | 7.3840 | 7.4460/7.3730 | 7.4800 | sup 7.3230 (ha 13 candles) | 0.08129 | 0.0011% | — | sem_zona |
| 2026-12-30 16:06 | BTC-USDT-SWAP | 48306.5 | 48477.9/48168.1 | 48862.2 | sup 47660.3 (ha 14 candles) | 402.70 | 0.0033% | — | sem_zona |
| 2026-12-30 16:06 | ETH-USDT-SWAP | 1558.8 | 1564.5/1548.4 | 1576.8 | — | 16.37 | 0.0041% | B/venda@1589.5 (2t/3c) | zona_mapeada_setup_B |
| 2026-12-30 16:06 | SOL-USDT-SWAP | 58.68 | 58.97/58.45 | 59.95 | — | 0.60071 | 0.0100% | B/venda@60.67 (1t/4c) | zona_mapeada_setup_B |
| 2026-12-30 16:06 | XRP-USDT-SWAP | 0.74210 | 0.74560/0.73950 | 0.74920 | sup 0.74510 (ha 14 candles) | 0.00594 | 0.0027% | B/venda@0.75930 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-30 16:06 | DOGE-USDT-SWAP | 0.04577 | 0.04607/0.04568 | 0.04649 | sup 0.04562 (ha 14 candles) | 0.00044 | 0.0100% | — | sem_zona |
| 2026-12-30 16:06 | ARB-USDT-SWAP | 0.09429 | 0.09539/0.09390 | 0.09674 | sup 0.09377 (ha 14 candles) | 0.00127 | 0.0100% | — | sem_zona |
| 2026-12-30 16:06 | WLD-USDT-SWAP | 0.24660 | 0.24830/0.24590 | 0.25190 | sup 0.23640 (ha 14 candles) | 0.00454 | 0.0100% | — | sem_zona |
| 2026-12-30 16:06 | SUI-USDT-SWAP | 0.54040 | 0.54660/0.53910 | 0.55450 | — | 0.00662 | 0.0051% | B/compra@0.54180 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-30 16:06 | UNI-USDT-SWAP | 4.7170 | 4.7530/4.6820 | 4.8320 | res 4.8530 (ha 4 candles) | 0.07486 | 0.0100% | — | sem_zona |
| 2026-12-30 16:06 | LINK-USDT-SWAP | 7.3510 | 7.3920/7.3250 | 7.4800 | sup 7.3230 (ha 14 candles) | 0.08200 | -0.0026% | — | sem_zona |
| 2026-12-30 17:06 | BTC-USDT-SWAP | 48393.6 | 48428.2/48182.5 | 48393.6 | — | 355.11 | 0.0031% | B/compra@48610.8 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 17:06 | ETH-USDT-SWAP | 1560.1 | 1564.4/1550.4 | 1560.1 | — | 14.80 | 0.0046% | B/venda@1589.5 (2t/4c) | zona_mapeada_setup_B |
| 2026-12-30 17:06 | SOL-USDT-SWAP | 58.78 | 58.85/58.42 | 58.78 | — | 0.54143 | 0.0100% | B/venda@60.67 (1t/5c) | zona_mapeada_setup_B |
| 2026-12-30 17:06 | XRP-USDT-SWAP | 0.74460 | 0.74530/0.73880 | 0.74460 | sup 0.74510 (ha 15 candles) | 0.00551 | -0.0004% | B/venda@0.75930 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-30 17:06 | DOGE-USDT-SWAP | 0.04579 | 0.04596/0.04533 | 0.04579 | sup 0.04562 (ha 15 candles) | 0.00043 | 0.0100% | — | sem_zona |
| 2026-12-30 17:06 | ARB-USDT-SWAP | 0.09452 | 0.09460/0.09325 | 0.09452 | sup 0.09377 (ha 15 candles) | 0.00121 | 0.0100% | — | sem_zona |
| 2026-12-30 17:06 | WLD-USDT-SWAP | 0.24540 | 0.24710/0.24310 | 0.24540 | sup 0.23640 (ha 15 candles) | 0.00409 | 0.0099% | — | sem_zona |
| 2026-12-30 17:06 | SUI-USDT-SWAP | 0.53840 | 0.54100/0.53180 | 0.53840 | — | 0.00629 | 0.0004% | — | invalidado_setup_B |
| 2026-12-30 17:06 | UNI-USDT-SWAP | 4.7390 | 4.7430/4.6880 | 4.7390 | res 4.8530 (ha 5 candles) | 0.06993 | 0.0100% | — | sem_zona |
| 2026-12-30 17:06 | LINK-USDT-SWAP | 7.3750 | 7.3900/7.2940 | 7.3750 | sup 7.3230 (ha 15 candles) | 0.07771 | -0.0045% | — | sem_zona |
| 2026-12-30 18:06 | BTC-USDT-SWAP | 48258.9 | 48457.6/48238.6 | 48393.6 | — | 346.15 | 0.0042% | B/compra@48610.8 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-30 18:06 | ETH-USDT-SWAP | 1557.7 | 1566.8/1557.1 | 1560.1 | — | 14.57 | 0.0059% | B/venda@1589.5 (2t/5c) | zona_mapeada_setup_B |
| 2026-12-30 18:06 | SOL-USDT-SWAP | 58.72 | 59.00/58.64 | 58.78 | — | 0.53500 | 0.0046% | B/venda@60.67 (1t/6c) | zona_mapeada_setup_B |
| 2026-12-30 18:06 | XRP-USDT-SWAP | 0.74010 | 0.74480/0.74010 | 0.74460 | sup 0.74510 (ha 16 candles) | 0.00544 | -0.0023% | B/venda@0.75930 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-30 18:06 | DOGE-USDT-SWAP | 0.04560 | 0.04585/0.04558 | 0.04579 | sup 0.04562 (ha 16 candles) | 0.00041 | 0.0077% | A/venda@0.04562 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-30 18:06 | ARB-USDT-SWAP | 0.09423 | 0.09479/0.09384 | 0.09452 | sup 0.09377 (ha 16 candles) | 0.00119 | 0.0100% | — | sem_zona |
| 2026-12-30 18:06 | WLD-USDT-SWAP | 0.24560 | 0.24640/0.24460 | 0.24540 | sup 0.23640 (ha 16 candles) | 0.00389 | 0.0099% | — | sem_zona |
| 2026-12-30 18:06 | SUI-USDT-SWAP | 0.53340 | 0.53910/0.53300 | 0.53840 | — | 0.00620 | -0.0025% | — | sem_zona |
| 2026-12-30 18:06 | UNI-USDT-SWAP | 4.7480 | 4.7830/4.7350 | 4.7390 | res 4.8530 (ha 6 candles) | 0.06964 | 0.0100% | — | sem_zona |
| 2026-12-30 18:06 | LINK-USDT-SWAP | 7.3730 | 7.4110/7.3650 | 7.3750 | sup 7.3230 (ha 16 candles) | 0.07507 | -0.0065% | — | sem_zona |
| 2026-12-30 19:06 | BTC-USDT-SWAP | 48844.5 | 49066.8/48208.0 | 48393.6 | — | 387.32 | 0.0049% | — | descartado_rr_baixo_setup_B |
| 2026-12-30 19:06 | ETH-USDT-SWAP | 1568.3 | 1576.6/1555.6 | 1560.1 | — | 15.16 | 0.0061% | B/venda@1589.5 (2t/6c) | zona_mapeada_setup_B |
| 2026-12-30 19:06 | SOL-USDT-SWAP | 59.08 | 59.52/58.65 | 58.78 | — | 0.57286 | -0.0006% | B/venda@60.67 (1t/7c) | zona_mapeada_setup_B |
| 2026-12-30 19:06 | XRP-USDT-SWAP | 0.74690 | 0.74960/0.73930 | 0.74460 | sup 0.74510 (ha 17 candles) | 0.00588 | -0.0018% | B/venda@0.75930 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-30 19:06 | DOGE-USDT-SWAP | 0.04595 | 0.04620/0.04549 | 0.04579 | sup 0.04562 (ha 17 candles) | 0.00044 | 0.0066% | — | invalidado_setup_A |
| 2026-12-30 19:06 | ARB-USDT-SWAP | 0.09531 | 0.09569/0.09394 | 0.09452 | sup 0.09377 (ha 17 candles) | 0.00122 | 0.0100% | — | sem_zona |
| 2026-12-30 19:06 | WLD-USDT-SWAP | 0.24710 | 0.24860/0.24420 | 0.24540 | sup 0.23640 (ha 17 candles) | 0.00398 | 0.0097% | — | sem_zona |
| 2026-12-30 19:06 | SUI-USDT-SWAP | 0.54030 | 0.54350/0.53090 | 0.53840 | — | 0.00672 | -0.0034% | B/compra@0.54420 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 19:06 | UNI-USDT-SWAP | 4.8620 | 4.9210/4.7310 | 4.7390 | res 4.8530 (ha 7 candles) | 0.08057 | 0.0100% | A/compra@4.8530 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-30 19:06 | LINK-USDT-SWAP | 7.4340 | 7.4750/7.3480 | 7.3750 | sup 7.3230 (ha 17 candles) | 0.07779 | -0.0062% | — | sem_zona |
| 2026-12-30 20:06 | BTC-USDT-SWAP | 49624.2 | 50000.0/48774.9 | 48393.6 | — | 453.08 | 0.0043% | B/venda@49300.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 20:06 | ETH-USDT-SWAP | 1579.6 | 1597.9/1566.2 | 1560.1 | — | 16.80 | 0.0071% | — | zona_expirada_setup_B |
| 2026-12-30 20:06 | SOL-USDT-SWAP | 59.83 | 60.28/58.99 | 58.78 | — | 0.60786 | -0.0001% | — | zona_expirada_setup_B |
| 2026-12-30 20:06 | XRP-USDT-SWAP | 0.75320 | 0.76030/0.74600 | 0.74460 | sup 0.73880 (ha 3 candles) | 0.00654 | 0.0005% | B/venda@0.75930 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-30 20:06 | DOGE-USDT-SWAP | 0.04661 | 0.04712/0.04588 | 0.04579 | sup 0.04533 (ha 3 candles) | 0.00050 | 0.0081% | — | sem_zona |
| 2026-12-30 20:06 | ARB-USDT-SWAP | 0.09637 | 0.09839/0.09515 | 0.09452 | sup 0.09325 (ha 3 candles) | 0.00137 | 0.0100% | — | sem_zona |
| 2026-12-30 20:06 | WLD-USDT-SWAP | 0.25140 | 0.25540/0.24690 | 0.24540 | sup 0.24310 (ha 3 candles) | 0.00406 | 0.0087% | — | sem_zona |
| 2026-12-30 20:06 | SUI-USDT-SWAP | 0.54750 | 0.55380/0.53940 | 0.53840 | — | 0.00736 | -0.0021% | B/compra@0.54420 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-30 20:06 | UNI-USDT-SWAP | 4.8780 | 4.9670/4.8530 | 4.7390 | res 4.8530 (ha 8 candles) | 0.08386 | 0.0100% | A/compra@4.8530 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-30 20:06 | LINK-USDT-SWAP | 7.5240 | 7.5970/7.4230 | 7.3750 | sup 7.2940 (ha 3 candles) | 0.08536 | 0.0001% | — | sem_zona |
| 2026-12-30 21:06 | BTC-USDT-SWAP | 49975.4 | 50170.0/49624.1 | 49975.4 | — | 462.96 | 0.0044% | B/venda@49300.0 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-30 21:06 | ETH-USDT-SWAP | 1595.5 | 1603.0/1579.6 | 1595.5 | — | 17.43 | 0.0082% | B/venda@1603.9 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 21:06 | SOL-USDT-SWAP | 60.38 | 60.53/59.82 | 60.38 | res 60.88 (ha 9 candles) | 0.60714 | 0.0025% | — | sem_zona |
| 2026-12-30 21:06 | XRP-USDT-SWAP | 0.75680 | 0.75880/0.75290 | 0.75680 | sup 0.73880 (ha 4 candles) | 0.00656 | 0.0040% | B/venda@0.75930 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-30 21:06 | DOGE-USDT-SWAP | 0.04700 | 0.04715/0.04659 | 0.04700 | sup 0.04533 (ha 4 candles) | 0.00051 | 0.0077% | — | sem_zona |
| 2026-12-30 21:06 | ARB-USDT-SWAP | 0.09768 | 0.09794/0.09637 | 0.09768 | sup 0.09325 (ha 4 candles) | 0.00143 | 0.0094% | — | sem_zona |
| 2026-12-30 21:06 | WLD-USDT-SWAP | 0.25910 | 0.26090/0.25150 | 0.25910 | sup 0.24310 (ha 4 candles) | 0.00452 | 0.0086% | B/venda@0.25590 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 21:06 | SUI-USDT-SWAP | 0.55540 | 0.55690/0.54760 | 0.55540 | — | 0.00764 | 0.0019% | B/compra@0.54420 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-30 21:06 | UNI-USDT-SWAP | 4.9130 | 4.9230/4.8680 | 4.9130 | res 4.8530 (ha 9 candles) | 0.08386 | 0.0100% | — | descartado_rr_baixo_setup_A |
| 2026-12-30 21:06 | LINK-USDT-SWAP | 7.6310 | 7.6540/7.5240 | 7.6310 | sup 7.2940 (ha 4 candles) | 0.08971 | 0.0059% | B/venda@7.6710 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 22:06 | BTC-USDT-SWAP | 51018.5 | 51198.0/49916.9 | 49975.4 | — | 533.57 | 0.0048% | B/venda@49300.0 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-30 22:06 | ETH-USDT-SWAP | 1635.9 | 1641.0/1595.4 | 1595.5 | — | 19.96 | 0.0085% | — | invalidado_setup_B |
| 2026-12-30 22:06 | SOL-USDT-SWAP | 61.47 | 61.56/60.26 | 60.38 | res 60.88 (ha 10 candles) | 0.67357 | 0.0069% | A/compra@60.88 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-30 22:06 | XRP-USDT-SWAP | 0.76750 | 0.76810/0.75510 | 0.75680 | sup 0.73880 (ha 5 candles) | 0.00718 | 0.0085% | — | invalidado_setup_B |
| 2026-12-30 22:06 | DOGE-USDT-SWAP | 0.04786 | 0.04792/0.04686 | 0.04700 | sup 0.04533 (ha 5 candles) | 0.00056 | 0.0066% | B/venda@0.04788 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 22:06 | ARB-USDT-SWAP | 0.10090 | 0.10099/0.09709 | 0.09768 | sup 0.09325 (ha 5 candles) | 0.00165 | 0.0027% | B/venda@0.10110 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 22:06 | WLD-USDT-SWAP | 0.26200 | 0.26240/0.25750 | 0.25910 | sup 0.24310 (ha 5 candles) | 0.00464 | 0.0100% | B/venda@0.25590 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-30 22:06 | SUI-USDT-SWAP | 0.56990 | 0.57070/0.55350 | 0.55540 | — | 0.00847 | 0.0054% | B/compra@0.54420 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-30 22:06 | UNI-USDT-SWAP | 5.0040 | 5.0170/4.9120 | 4.9130 | res 4.8530 (ha 10 candles) | 0.08893 | 0.0100% | — | sem_zona |
| 2026-12-30 22:06 | LINK-USDT-SWAP | 7.8520 | 7.8550/7.6240 | 7.6310 | sup 7.2940 (ha 5 candles) | 0.10200 | 0.0100% | — | invalidado_setup_B |
| 2026-12-30 23:06 | BTC-USDT-SWAP | 50838.1 | 51724.4/50704.5 | 49975.4 | — | 582.89 | 0.0080% | B/venda@49300.0 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-30 23:06 | ETH-USDT-SWAP | 1640.6 | 1660.2/1632.8 | 1595.5 | — | 20.78 | 0.0074% | — | sem_zona |
| 2026-12-30 23:06 | SOL-USDT-SWAP | 61.00 | 62.12/60.88 | 60.38 | res 60.88 (ha 11 candles) | 0.73071 | 0.0100% | A/compra@60.88 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-30 23:06 | XRP-USDT-SWAP | 0.76620 | 0.77730/0.76440 | 0.75680 | sup 0.73880 (ha 6 candles) | 0.00776 | 0.0100% | B/venda@0.76180 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-30 23:06 | DOGE-USDT-SWAP | 0.04767 | 0.04835/0.04751 | 0.04700 | sup 0.04533 (ha 6 candles) | 0.00059 | 0.0083% | — | descartado_rr_baixo_setup_B |
| 2026-12-30 23:06 | ARB-USDT-SWAP | 0.10027 | 0.10264/0.09987 | 0.09768 | sup 0.09325 (ha 6 candles) | 0.00176 | -0.0012% | — | descartado_rr_baixo_setup_B |
| 2026-12-30 23:06 | WLD-USDT-SWAP | 0.25910 | 0.26570/0.25780 | 0.25910 | sup 0.24310 (ha 6 candles) | 0.00481 | 0.0100% | B/venda@0.25590 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-30 23:06 | SUI-USDT-SWAP | 0.56650 | 0.57670/0.56420 | 0.55540 | — | 0.00907 | 0.0088% | B/compra@0.54420 (1t/3c) | zona_mapeada_setup_B |
| 2026-12-30 23:06 | UNI-USDT-SWAP | 4.9840 | 5.0570/4.9760 | 4.9130 | res 4.8530 (ha 11 candles) | 0.08986 | 0.0100% | — | sem_zona |
| 2026-12-30 23:06 | LINK-USDT-SWAP | 7.8170 | 7.9440/7.7890 | 7.6310 | sup 7.2940 (ha 6 candles) | 0.10814 | 0.0100% | B/venda@7.7630 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 00:06 | BTC-USDT-SWAP | 50994.6 | 51145.7/50650.0 | 49975.4 | — | 603.27 | 0.0097% | B/venda@49300.0 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-31 00:06 | ETH-USDT-SWAP | 1648.6 | 1651.8/1635.5 | 1595.5 | — | 21.14 | 0.0054% | — | sem_zona |
| 2026-12-31 00:06 | SOL-USDT-SWAP | 61.44 | 61.58/60.78 | 60.38 | res 60.88 (ha 12 candles) | 0.77000 | 0.0100% | — | descartado_rr_baixo_setup_A |
| 2026-12-31 00:06 | XRP-USDT-SWAP | 0.76930 | 0.77180/0.76380 | 0.75680 | sup 0.73880 (ha 7 candles) | 0.00811 | 0.0100% | B/venda@0.76180 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-31 00:06 | DOGE-USDT-SWAP | 0.04790 | 0.04803/0.04755 | 0.04700 | sup 0.04533 (ha 7 candles) | 0.00061 | 0.0100% | — | sem_zona |
| 2026-12-31 00:06 | ARB-USDT-SWAP | 0.10053 | 0.10087/0.09969 | 0.09768 | sup 0.09325 (ha 7 candles) | 0.00179 | -0.0004% | B/venda@0.10056 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 00:06 | WLD-USDT-SWAP | 0.25870 | 0.26140/0.25780 | 0.25910 | sup 0.24310 (ha 7 candles) | 0.00481 | 0.0100% | B/venda@0.25590 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-31 00:06 | SUI-USDT-SWAP | 0.57080 | 0.57240/0.56480 | 0.55540 | — | 0.00924 | 0.0098% | B/compra@0.54420 (1t/4c) | zona_mapeada_setup_B |
| 2026-12-31 00:06 | UNI-USDT-SWAP | 5.0110 | 5.0260/4.9740 | 4.9130 | res 4.8530 (ha 12 candles) | 0.09071 | 0.0100% | — | sem_zona |
| 2026-12-31 00:06 | LINK-USDT-SWAP | 7.8400 | 7.8700/7.7890 | 7.6310 | sup 7.2940 (ha 7 candles) | 0.10957 | 0.0100% | — | invalidado_setup_B |
| 2026-12-31 01:06 | BTC-USDT-SWAP | 51105.8 | 51179.1/50741.0 | 51105.8 | — | 613.74 | 0.0090% | B/venda@49300.0 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-31 01:06 | ETH-USDT-SWAP | 1644.4 | 1649.5/1638.6 | 1644.4 | — | 21.18 | 0.0053% | — | sem_zona |
| 2026-12-31 01:06 | SOL-USDT-SWAP | 61.18 | 61.49/61.15 | 61.18 | res 60.88 (ha 13 candles) | 0.77429 | 0.0100% | — | sem_zona |
| 2026-12-31 01:06 | XRP-USDT-SWAP | 0.76920 | 0.76990/0.76490 | 0.76920 | sup 0.73880 (ha 8 candles) | 0.00824 | 0.0100% | B/venda@0.76180 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-31 01:06 | DOGE-USDT-SWAP | 0.04809 | 0.04813/0.04762 | 0.04809 | sup 0.04533 (ha 8 candles) | 0.00063 | 0.0100% | — | sem_zona |
| 2026-12-31 01:06 | ARB-USDT-SWAP | 0.10147 | 0.10155/0.09995 | 0.10147 | sup 0.09325 (ha 8 candles) | 0.00183 | 0.0019% | — | invalidado_setup_B |
| 2026-12-31 01:06 | WLD-USDT-SWAP | 0.26160 | 0.26240/0.25760 | 0.26160 | sup 0.24310 (ha 8 candles) | 0.00495 | 0.0100% | B/venda@0.25590 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-31 01:06 | SUI-USDT-SWAP | 0.57440 | 0.57510/0.56870 | 0.57440 | — | 0.00947 | 0.0090% | B/compra@0.54420 (1t/5c) | zona_mapeada_setup_B |
| 2026-12-31 01:06 | UNI-USDT-SWAP | 5.0250 | 5.0350/4.9890 | 5.0250 | res 4.8530 (ha 13 candles) | 0.09021 | 0.0100% | — | sem_zona |
| 2026-12-31 01:06 | LINK-USDT-SWAP | 7.8360 | 7.8570/7.7990 | 7.8360 | sup 7.2940 (ha 8 candles) | 0.11029 | 0.0100% | B/venda@7.8640 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 02:06 | BTC-USDT-SWAP | 51325.1 | 51430.0/51063.5 | 51105.8 | — | 592.59 | 0.0062% | B/venda@49300.0 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-31 02:06 | ETH-USDT-SWAP | 1647.6 | 1651.4/1641.5 | 1644.4 | — | 20.12 | 0.0047% | — | sem_zona |
| 2026-12-31 02:06 | SOL-USDT-SWAP | 61.36 | 61.48/61.04 | 61.18 | res 62.12 (ha 3 candles) | 0.74714 | 0.0100% | — | sem_zona |
| 2026-12-31 02:06 | XRP-USDT-SWAP | 0.76980 | 0.77100/0.76710 | 0.76920 | sup 0.73880 (ha 9 candles) | 0.00785 | 0.0098% | B/venda@0.76180 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-31 02:06 | DOGE-USDT-SWAP | 0.04824 | 0.04832/0.04799 | 0.04809 | sup 0.04533 (ha 9 candles) | 0.00061 | 0.0100% | — | sem_zona |
| 2026-12-31 02:06 | ARB-USDT-SWAP | 0.10150 | 0.10174/0.10085 | 0.10147 | sup 0.09325 (ha 9 candles) | 0.00177 | 0.0021% | B/venda@0.10110 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 02:06 | WLD-USDT-SWAP | 0.26080 | 0.26300/0.26060 | 0.26160 | sup 0.24310 (ha 9 candles) | 0.00480 | 0.0100% | B/venda@0.25590 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-31 02:06 | SUI-USDT-SWAP | 0.57500 | 0.57690/0.57220 | 0.57440 | — | 0.00911 | 0.0070% | B/compra@0.54420 (1t/6c) | zona_mapeada_setup_B |
| 2026-12-31 02:06 | UNI-USDT-SWAP | 4.9890 | 5.0320/4.9560 | 5.0250 | res 5.0570 (ha 3 candles) | 0.08436 | 0.0100% | — | sem_zona |
| 2026-12-31 02:06 | LINK-USDT-SWAP | 7.8310 | 7.8610/7.8030 | 7.8360 | sup 7.2940 (ha 9 candles) | 0.10650 | 0.0100% | B/venda@7.8640 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-31 03:06 | BTC-USDT-SWAP | 51384.9 | 51459.9/51100.0 | 51105.8 | — | 580.78 | 0.0038% | B/venda@49300.0 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-31 03:06 | ETH-USDT-SWAP | 1653.6 | 1654.8/1642.9 | 1644.4 | — | 18.95 | 0.0043% | — | sem_zona |
| 2026-12-31 03:06 | SOL-USDT-SWAP | 61.31 | 61.39/61.05 | 61.18 | res 62.12 (ha 4 candles) | 0.71000 | 0.0100% | — | sem_zona |
| 2026-12-31 03:06 | XRP-USDT-SWAP | 0.76800 | 0.77000/0.76510 | 0.76920 | sup 0.73880 (ha 10 candles) | 0.00755 | 0.0068% | B/venda@0.76180 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-31 03:06 | DOGE-USDT-SWAP | 0.04823 | 0.04826/0.04794 | 0.04809 | sup 0.04533 (ha 10 candles) | 0.00058 | 0.0100% | — | sem_zona |
| 2026-12-31 03:06 | ARB-USDT-SWAP | 0.10119 | 0.10181/0.10043 | 0.10147 | sup 0.09325 (ha 10 candles) | 0.00174 | 0.0041% | B/venda@0.10110 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-31 03:06 | WLD-USDT-SWAP | 0.25800 | 0.26170/0.25590 | 0.26160 | sup 0.24310 (ha 10 candles) | 0.00485 | 0.0100% | — | invalidado_setup_B |
| 2026-12-31 03:06 | SUI-USDT-SWAP | 0.57050 | 0.57520/0.56760 | 0.57440 | — | 0.00904 | 0.0047% | B/compra@0.54420 (1t/7c) | zona_mapeada_setup_B |
| 2026-12-31 03:06 | UNI-USDT-SWAP | 4.9890 | 4.9980/4.9610 | 5.0250 | res 5.0570 (ha 4 candles) | 0.08007 | 0.0100% | — | sem_zona |
| 2026-12-31 03:06 | LINK-USDT-SWAP | 7.8330 | 7.8340/7.7840 | 7.8360 | sup 7.2940 (ha 10 candles) | 0.10093 | 0.0100% | B/venda@7.8640 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-31 04:06 | BTC-USDT-SWAP | 50954.8 | 51411.7/50944.8 | 51105.8 | — | 589.89 | 0.0022% | — | zona_expirada_setup_B |
| 2026-12-31 04:06 | ETH-USDT-SWAP | 1642.0 | 1656.1/1641.0 | 1644.4 | — | 19.23 | 0.0048% | — | sem_zona |
| 2026-12-31 04:06 | SOL-USDT-SWAP | 61.04 | 61.46/61.04 | 61.18 | res 62.12 (ha 5 candles) | 0.70000 | 0.0100% | — | sem_zona |
| 2026-12-31 04:06 | XRP-USDT-SWAP | 0.76510 | 0.76910/0.76510 | 0.76920 | sup 0.73880 (ha 11 candles) | 0.00752 | 0.0050% | B/venda@0.76180 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-31 04:06 | DOGE-USDT-SWAP | 0.04810 | 0.04837/0.04805 | 0.04809 | sup 0.04533 (ha 11 candles) | 0.00058 | 0.0100% | — | sem_zona |
| 2026-12-31 04:06 | ARB-USDT-SWAP | 0.10038 | 0.10123/0.10035 | 0.10147 | sup 0.09325 (ha 11 candles) | 0.00171 | 0.0062% | — | confirmado_calibracao_setup_B |
| 2026-12-31 04:06 | WLD-USDT-SWAP | 0.25520 | 0.25820/0.25500 | 0.26160 | sup 0.24310 (ha 11 candles) | 0.00486 | 0.0100% | B/venda@0.25880 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 04:06 | SUI-USDT-SWAP | 0.56990 | 0.57340/0.56850 | 0.57440 | — | 0.00891 | 0.0022% | — | zona_expirada_setup_B |
| 2026-12-31 04:06 | UNI-USDT-SWAP | 4.9380 | 4.9970/4.9370 | 5.0250 | res 5.0570 (ha 5 candles) | 0.07714 | 0.0100% | — | sem_zona |
| 2026-12-31 04:06 | LINK-USDT-SWAP | 7.7740 | 7.8380/7.7650 | 7.8360 | sup 7.2940 (ha 11 candles) | 0.10136 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-31 05:06 | BTC-USDT-SWAP | 51238.6 | 51335.0/50830.1 | 51238.6 | — | 595.52 | 0.0018% | — | sem_zona |
| 2026-12-31 05:06 | ETH-USDT-SWAP | 1645.0 | 1651.0/1637.5 | 1645.0 | — | 19.05 | 0.0059% | — | sem_zona |
| 2026-12-31 05:06 | SOL-USDT-SWAP | 61.00 | 61.31/60.76 | 61.00 | — | 0.68643 | 0.0100% | B/venda@61.32 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 05:06 | XRP-USDT-SWAP | 0.76650 | 0.76860/0.76130 | 0.76650 | sup 0.73880 (ha 12 candles) | 0.00763 | 0.0035% | — | invalidado_setup_B |
| 2026-12-31 05:06 | DOGE-USDT-SWAP | 0.04817 | 0.04833/0.04780 | 0.04817 | sup 0.04533 (ha 12 candles) | 0.00058 | 0.0100% | — | sem_zona |
| 2026-12-31 05:06 | ARB-USDT-SWAP | 0.10012 | 0.10065/0.09956 | 0.10012 | sup 0.09325 (ha 12 candles) | 0.00172 | 0.0073% | B/venda@0.10056 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 05:06 | WLD-USDT-SWAP | 0.25650 | 0.25880/0.25390 | 0.25650 | sup 0.24310 (ha 12 candles) | 0.00486 | 0.0080% | B/venda@0.25880 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-31 05:06 | SUI-USDT-SWAP | 0.57090 | 0.57400/0.56520 | 0.57090 | — | 0.00921 | 0.0016% | B/venda@0.56640 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 05:06 | UNI-USDT-SWAP | 4.9430 | 4.9660/4.9280 | 4.9430 | res 5.0570 (ha 6 candles) | 0.07343 | 0.0100% | — | sem_zona |
| 2026-12-31 05:06 | LINK-USDT-SWAP | 7.7660 | 7.7980/7.7280 | 7.7660 | sup 7.2940 (ha 12 candles) | 0.10114 | 0.0100% | B/venda@7.7630 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 06:06 | BTC-USDT-SWAP | 50978.3 | 51283.5/50970.5 | 51238.6 | — | 595.75 | 0.0019% | B/venda@50686.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 06:06 | ETH-USDT-SWAP | 1635.8 | 1646.9/1634.2 | 1645.0 | — | 18.80 | 0.0084% | B/venda@1625.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 06:06 | SOL-USDT-SWAP | 60.75 | 61.05/60.66 | 61.00 | — | 0.67714 | 0.0100% | B/venda@61.32 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-31 06:06 | XRP-USDT-SWAP | 0.76240 | 0.76720/0.76200 | 0.76650 | sup 0.73880 (ha 13 candles) | 0.00756 | 0.0026% | B/venda@0.75930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 06:06 | DOGE-USDT-SWAP | 0.04810 | 0.04821/0.04791 | 0.04817 | sup 0.04533 (ha 13 candles) | 0.00058 | 0.0100% | — | sem_zona |
| 2026-12-31 06:06 | ARB-USDT-SWAP | 0.09960 | 0.10014/0.09928 | 0.10012 | sup 0.09325 (ha 13 candles) | 0.00167 | 0.0073% | — | confirmado_calibracao_setup_B |
| 2026-12-31 06:06 | WLD-USDT-SWAP | 0.25650 | 0.25770/0.25420 | 0.25650 | sup 0.24310 (ha 13 candles) | 0.00494 | 0.0062% | B/venda@0.25880 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-31 06:06 | SUI-USDT-SWAP | 0.56570 | 0.57160/0.56470 | 0.57090 | — | 0.00916 | 0.0048% | — | descartado_rr_baixo_setup_B |
| 2026-12-31 06:06 | UNI-USDT-SWAP | 4.9400 | 4.9450/4.9120 | 4.9430 | res 5.0570 (ha 7 candles) | 0.07071 | 0.0100% | — | sem_zona |
| 2026-12-31 06:06 | LINK-USDT-SWAP | 7.7140 | 7.7710/7.7050 | 7.7660 | sup 7.2940 (ha 13 candles) | 0.10107 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-31 07:06 | BTC-USDT-SWAP | 50874.0 | 51117.1/50665.0 | 51238.6 | — | 610.49 | 0.0032% | — | invalidado_setup_B |
| 2026-12-31 07:06 | ETH-USDT-SWAP | 1633.9 | 1640.7/1627.4 | 1645.0 | — | 18.75 | 0.0089% | — | invalidado_setup_B |
| 2026-12-31 07:06 | SOL-USDT-SWAP | 60.66 | 60.90/60.30 | 61.00 | — | 0.68929 | 0.0100% | B/venda@61.32 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-31 07:06 | XRP-USDT-SWAP | 0.75950 | 0.76340/0.75610 | 0.76650 | sup 0.73880 (ha 14 candles) | 0.00762 | 0.0023% | B/venda@0.75930 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-31 07:06 | DOGE-USDT-SWAP | 0.04798 | 0.04819/0.04774 | 0.04817 | sup 0.04533 (ha 14 candles) | 0.00057 | 0.0100% | B/venda@0.04788 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 07:06 | ARB-USDT-SWAP | 0.09900 | 0.09979/0.09846 | 0.10012 | sup 0.09325 (ha 14 candles) | 0.00167 | 0.0064% | — | sem_zona |
| 2026-12-31 07:06 | WLD-USDT-SWAP | 0.25510 | 0.25690/0.25380 | 0.25650 | sup 0.24310 (ha 14 candles) | 0.00488 | 0.0037% | B/venda@0.25880 (2t/1c) | zona_mapeada_setup_B |
| 2026-12-31 07:06 | SUI-USDT-SWAP | 0.56300 | 0.56710/0.55910 | 0.57090 | — | 0.00908 | 0.0065% | B/compra@0.56080 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 07:06 | UNI-USDT-SWAP | 4.9560 | 4.9580/4.8910 | 4.9430 | res 5.0570 (ha 8 candles) | 0.07157 | 0.0100% | — | sem_zona |
| 2026-12-31 07:06 | LINK-USDT-SWAP | 7.7010 | 7.7350/7.6560 | 7.7660 | sup 7.2940 (ha 14 candles) | 0.09986 | 0.0100% | B/venda@7.6710 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 08:06 | BTC-USDT-SWAP | 50883.9 | 51032.4/50717.2 | 51238.6 | — | 617.36 | 0.0046% | B/venda@50440.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 08:06 | ETH-USDT-SWAP | 1632.7 | 1637.3/1629.2 | 1645.0 | — | 18.63 | 0.0072% | — | sem_zona |
| 2026-12-31 08:06 | SOL-USDT-SWAP | 60.74 | 60.92/60.54 | 61.00 | — | 0.69071 | 0.0100% | B/venda@61.32 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-31 08:06 | XRP-USDT-SWAP | 0.75500 | 0.76040/0.75410 | 0.76650 | sup 0.73880 (ha 15 candles) | 0.00774 | 0.0039% | — | descartado_rr_baixo_setup_B |
| 2026-12-31 08:06 | DOGE-USDT-SWAP | 0.04785 | 0.04811/0.04782 | 0.04817 | sup 0.04533 (ha 15 candles) | 0.00057 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-31 08:06 | ARB-USDT-SWAP | 0.09852 | 0.09911/0.09829 | 0.10012 | sup 0.09325 (ha 15 candles) | 0.00166 | 0.0053% | — | sem_zona |
| 2026-12-31 08:06 | WLD-USDT-SWAP | 0.25380 | 0.25540/0.25260 | 0.25650 | sup 0.24310 (ha 15 candles) | 0.00495 | 0.0006% | B/venda@0.25880 (2t/2c) | zona_mapeada_setup_B |
| 2026-12-31 08:06 | SUI-USDT-SWAP | 0.56190 | 0.56420/0.56020 | 0.57090 | — | 0.00893 | 0.0064% | B/compra@0.56080 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-31 08:06 | UNI-USDT-SWAP | 4.9990 | 5.0070/4.9520 | 4.9430 | res 5.0570 (ha 9 candles) | 0.07207 | 0.0100% | — | sem_zona |
| 2026-12-31 08:06 | LINK-USDT-SWAP | 7.6630 | 7.7060/7.6520 | 7.7660 | sup 7.2940 (ha 15 candles) | 0.10043 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-31 09:06 | BTC-USDT-SWAP | 51048.4 | 51169.8/50842.9 | 51048.4 | — | 579.37 | 0.0060% | B/venda@50440.0 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-31 09:06 | ETH-USDT-SWAP | 1641.5 | 1643.8/1631.5 | 1641.5 | — | 18.01 | 0.0052% | — | sem_zona |
| 2026-12-31 09:06 | SOL-USDT-SWAP | 61.38 | 61.42/60.70 | 61.38 | — | 0.68000 | 0.0100% | B/venda@61.32 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-31 09:06 | XRP-USDT-SWAP | 0.75910 | 0.76160/0.75430 | 0.75910 | sup 0.73880 (ha 16 candles) | 0.00752 | 0.0058% | B/venda@0.76180 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 09:06 | DOGE-USDT-SWAP | 0.04791 | 0.04800/0.04773 | 0.04791 | sup 0.04533 (ha 16 candles) | 0.00054 | 0.0100% | — | sem_zona |
| 2026-12-31 09:06 | ARB-USDT-SWAP | 0.09909 | 0.09937/0.09809 | 0.09909 | sup 0.09325 (ha 16 candles) | 0.00163 | 0.0092% | — | sem_zona |
| 2026-12-31 09:06 | WLD-USDT-SWAP | 0.25550 | 0.25570/0.25320 | 0.25550 | sup 0.24310 (ha 16 candles) | 0.00481 | -0.0023% | B/venda@0.25880 (2t/3c) | zona_mapeada_setup_B |
| 2026-12-31 09:06 | SUI-USDT-SWAP | 0.56770 | 0.56850/0.56060 | 0.56770 | sup 0.53090 (ha 14 candles) | 0.00859 | 0.0058% | — | invalidado_tendencia_virou_setup_B |
| 2026-12-31 09:06 | UNI-USDT-SWAP | 5.0070 | 5.0300/4.9810 | 5.0070 | res 5.0570 (ha 10 candles) | 0.06200 | 0.0100% | — | sem_zona |
| 2026-12-31 09:06 | LINK-USDT-SWAP | 7.7180 | 7.7210/7.6510 | 7.7180 | sup 7.2940 (ha 16 candles) | 0.09636 | 0.0076% | B/venda@7.7630 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 10:06 | BTC-USDT-SWAP | 50988.0 | 51062.7/50837.5 | 51048.4 | — | 507.95 | 0.0080% | B/venda@50440.0 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-31 10:06 | ETH-USDT-SWAP | 1638.8 | 1641.4/1633.1 | 1641.5 | — | 16.34 | 0.0049% | — | sem_zona |
| 2026-12-31 10:06 | SOL-USDT-SWAP | 62.48 | 62.73/61.18 | 61.38 | — | 0.69857 | 0.0100% | — | invalidado_setup_B |
| 2026-12-31 10:06 | XRP-USDT-SWAP | 0.76110 | 0.76230/0.75540 | 0.75910 | sup 0.73880 (ha 17 candles) | 0.00699 | 0.0100% | B/venda@0.76180 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-31 10:06 | DOGE-USDT-SWAP | 0.04807 | 0.04814/0.04768 | 0.04791 | sup 0.04533 (ha 17 candles) | 0.00048 | 0.0100% | — | sem_zona |
| 2026-12-31 10:06 | ARB-USDT-SWAP | 0.09921 | 0.09942/0.09835 | 0.09909 | sup 0.09325 (ha 17 candles) | 0.00147 | 0.0097% | — | sem_zona |
| 2026-12-31 10:06 | WLD-USDT-SWAP | 0.25440 | 0.25560/0.25380 | 0.25550 | sup 0.24310 (ha 17 candles) | 0.00434 | -0.0030% | B/venda@0.25880 (2t/4c) | zona_mapeada_setup_B |
| 2026-12-31 10:06 | SUI-USDT-SWAP | 0.57370 | 0.57450/0.56580 | 0.56770 | sup 0.55910 (ha 3 candles) | 0.00819 | 0.0030% | B/venda@0.57630 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 10:06 | UNI-USDT-SWAP | 5.0040 | 5.0250/4.9940 | 5.0070 | res 5.0570 (ha 11 candles) | 0.05607 | 0.0100% | — | sem_zona |
| 2026-12-31 10:06 | LINK-USDT-SWAP | 7.7870 | 7.7950/7.7060 | 7.7180 | sup 7.2940 (ha 17 candles) | 0.09029 | 0.0038% | B/venda@7.7630 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-31 11:06 | BTC-USDT-SWAP | 50942.8 | 51055.0/50791.1 | 51048.4 | — | 487.81 | 0.0100% | B/venda@50440.0 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-31 11:06 | ETH-USDT-SWAP | 1640.4 | 1641.8/1633.6 | 1641.5 | — | 15.25 | 0.0047% | — | sem_zona |
| 2026-12-31 11:06 | SOL-USDT-SWAP | 62.67 | 62.84/62.23 | 61.38 | — | 0.69143 | 0.0100% | B/venda@62.65 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 11:06 | XRP-USDT-SWAP | 0.76010 | 0.76240/0.75710 | 0.75910 | sup 0.75410 (ha 3 candles) | 0.00695 | 0.0100% | B/venda@0.76180 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-31 11:06 | DOGE-USDT-SWAP | 0.04806 | 0.04817/0.04791 | 0.04791 | sup 0.04533 (ha 18 candles) | 0.00046 | 0.0100% | — | sem_zona |
| 2026-12-31 11:06 | ARB-USDT-SWAP | 0.09856 | 0.09960/0.09794 | 0.09909 | sup 0.09325 (ha 18 candles) | 0.00148 | 0.0100% | — | sem_zona |
| 2026-12-31 11:06 | WLD-USDT-SWAP | 0.24920 | 0.25490/0.24860 | 0.25550 | sup 0.24310 (ha 18 candles) | 0.00411 | -0.0045% | B/venda@0.25880 (2t/5c) | zona_mapeada_setup_B |
| 2026-12-31 11:06 | SUI-USDT-SWAP | 0.57220 | 0.57570/0.57040 | 0.56770 | sup 0.55910 (ha 4 candles) | 0.00789 | 0.0038% | — | descartado_rr_baixo_setup_B |
| 2026-12-31 11:06 | UNI-USDT-SWAP | 4.9810 | 5.0110/4.9700 | 5.0070 | res 5.0570 (ha 12 candles) | 0.05507 | 0.0100% | — | sem_zona |
| 2026-12-31 11:06 | LINK-USDT-SWAP | 7.7660 | 7.8040/7.7370 | 7.7180 | sup 7.2940 (ha 18 candles) | 0.08579 | -0.0009% | B/venda@7.7630 (2t/0c) | zona_mapeada_setup_B |
