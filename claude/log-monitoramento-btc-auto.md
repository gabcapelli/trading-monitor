# Log de Monitoramento Automatico -- Multi-Par (script gratuito, GitHub Actions)

> Gerado por script Python sem LLM (ver monitor/fetch_and_check.py). Fonte: OKX. Cobre os pares em PAIRS (configuracao no topo do script) -- BTC-USDT-SWAP e os demais adicionados na expansao de 07/09/2026. Leitura e MECANICA (regras objetivas da secao 4 do plano), sem a prosa qualitativa que o Claude gerava -- cole este log numa conversa do Claude se quiser a leitura interpretativa.

| Data/Hora (BRT) | Par | Close 1h | High/Low 1h | Close 4h | Swing 1h ref | ATR 1h | Funding | Zona ativa | Status checklist |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 13:06 | BTC-USDT-SWAP | 49355.9 | 49442.8/49278.1 | 49355.9 | res 50137.0 (ha 13 candles) | 373.57 | 0.0013% | — | sem_zona |
| 2026-12-26 13:06 | ETH-USDT-SWAP | 1574.7 | 1580.6/1571.2 | 1574.7 | res 1604.4 (ha 17 candles) | 12.05 | -0.0008% | — | sem_zona |
| 2026-12-26 13:06 | SOL-USDT-SWAP | 60.00 | 60.24/59.95 | 60.00 | res 60.32 (ha 4 candles) | 0.42429 | -0.0071% | — | sem_zona |
| 2026-12-26 13:06 | XRP-USDT-SWAP | 0.80530 | 0.80840/0.80420 | 0.80530 | res 0.82390 (ha 17 candles) | 0.00546 | 0.0014% | — | sem_zona |
| 2026-12-26 13:06 | DOGE-USDT-SWAP | 0.04930 | 0.04953/0.04923 | 0.04930 | — | 0.00036 | 0.0035% | B/compra@0.04906 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-26 13:06 | ARB-USDT-SWAP | 0.10623 | 0.10678/0.10594 | 0.10623 | — | 0.00110 | -0.0033% | B/compra@0.10724 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-26 13:06 | WLD-USDT-SWAP | 0.25650 | 0.25790/0.25510 | 0.25650 | sup 0.25490 (ha 10 candles) | 0.00376 | -0.0143% | — | sem_zona |
| 2026-12-26 13:06 | SUI-USDT-SWAP | 0.56970 | 0.57270/0.56840 | 0.56970 | res 0.57850 (ha 6 candles) | 0.00467 | 0.0100% | B/compra@0.57430 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-26 13:06 | UNI-USDT-SWAP | 4.4490 | 4.4520/4.4190 | 4.4490 | res 4.5120 (ha 14 candles) | 0.04000 | 0.0049% | — | sem_zona |
| 2026-12-26 13:06 | LINK-USDT-SWAP | 7.8180 | 7.8530/7.8080 | 7.8180 | — | 0.05800 | 0.0100% | B/compra@7.7760 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-26 14:06 | BTC-USDT-SWAP | 49335.0 | 49415.0/49238.9 | 49355.9 | res 50137.0 (ha 14 candles) | 335.04 | 0.0012% | — | sem_zona |
| 2026-12-26 14:06 | ETH-USDT-SWAP | 1576.4 | 1578.0/1572.0 | 1574.7 | res 1582.0 (ha 3 candles) | 10.52 | -0.0003% | — | sem_zona |
| 2026-12-26 14:06 | SOL-USDT-SWAP | 60.09 | 60.13/59.87 | 60.00 | res 60.32 (ha 5 candles) | 0.37929 | -0.0063% | — | sem_zona |
| 2026-12-26 14:06 | XRP-USDT-SWAP | 0.80340 | 0.80550/0.80240 | 0.80530 | res 0.82390 (ha 18 candles) | 0.00502 | 0.0021% | — | sem_zona |
| 2026-12-26 14:06 | DOGE-USDT-SWAP | 0.04925 | 0.04937/0.04916 | 0.04930 | — | 0.00033 | 0.0030% | B/compra@0.04906 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-26 14:06 | ARB-USDT-SWAP | 0.10588 | 0.10632/0.10573 | 0.10623 | — | 0.00105 | -0.0068% | B/compra@0.10724 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-26 14:06 | WLD-USDT-SWAP | 0.25480 | 0.25660/0.25360 | 0.25650 | sup 0.25490 (ha 11 candles) | 0.00366 | -0.0228% | A/venda@0.25490 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-26 14:06 | SUI-USDT-SWAP | 0.56770 | 0.57030/0.56590 | 0.56970 | res 0.57850 (ha 7 candles) | 0.00446 | 0.0100% | B/compra@0.57430 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-26 14:06 | UNI-USDT-SWAP | 4.4680 | 4.4720/4.4330 | 4.4490 | res 4.5120 (ha 15 candles) | 0.03700 | 0.0062% | — | sem_zona |
| 2026-12-26 14:06 | LINK-USDT-SWAP | 7.7990 | 7.8240/7.7930 | 7.8180 | — | 0.05414 | 0.0100% | B/compra@7.7760 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-26 15:06 | BTC-USDT-SWAP | 49366.3 | 49433.6/49317.5 | 49355.9 | res 49536.0 (ha 3 candles) | 287.61 | 0.0005% | — | sem_zona |
| 2026-12-26 15:06 | ETH-USDT-SWAP | 1577.7 | 1579.5/1576.4 | 1574.7 | res 1582.0 (ha 4 candles) | 9.2621 | -0.0002% | — | sem_zona |
| 2026-12-26 15:06 | SOL-USDT-SWAP | 60.04 | 60.21/59.98 | 60.00 | res 60.32 (ha 6 candles) | 0.33214 | -0.0062% | — | sem_zona |
| 2026-12-26 15:06 | XRP-USDT-SWAP | 0.80310 | 0.80460/0.80220 | 0.80530 | res 0.80860 (ha 3 candles) | 0.00453 | 0.0031% | — | sem_zona |
| 2026-12-26 15:06 | DOGE-USDT-SWAP | 0.04912 | 0.04933/0.04904 | 0.04930 | — | 0.00029 | 0.0040% | B/compra@0.04906 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-26 15:06 | ARB-USDT-SWAP | 0.10550 | 0.10626/0.10542 | 0.10623 | — | 0.00098 | -0.0075% | B/compra@0.10724 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-26 15:06 | WLD-USDT-SWAP | 0.25430 | 0.25590/0.25160 | 0.25650 | sup 0.25490 (ha 12 candles) | 0.00359 | -0.0294% | A/venda@0.25490 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-26 15:06 | SUI-USDT-SWAP | 0.56870 | 0.57060/0.56750 | 0.56970 | res 0.57850 (ha 8 candles) | 0.00414 | 0.0100% | B/compra@0.57430 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-26 15:06 | UNI-USDT-SWAP | 4.4680 | 4.4920/4.4530 | 4.4490 | res 4.5120 (ha 16 candles) | 0.03557 | 0.0072% | — | sem_zona |
| 2026-12-26 15:06 | LINK-USDT-SWAP | 7.8000 | 7.8160/7.7910 | 7.8180 | — | 0.04843 | 0.0091% | B/compra@7.7760 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-26 16:06 | BTC-USDT-SWAP | 49608.4 | 49726.9/49366.3 | 49355.9 | res 49536.0 (ha 4 candles) | 285.36 | 0.0008% | A/compra@49536.0 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-26 16:06 | ETH-USDT-SWAP | 1582.4 | 1591.0/1577.7 | 1574.7 | res 1582.0 (ha 5 candles) | 9.2471 | 0.0004% | A/compra@1582.0 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-26 16:06 | SOL-USDT-SWAP | 60.35 | 60.44/60.02 | 60.00 | res 60.32 (ha 7 candles) | 0.33214 | -0.0064% | A/compra@60.32 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-26 16:06 | XRP-USDT-SWAP | 0.80810 | 0.80930/0.80300 | 0.80530 | res 0.80860 (ha 4 candles) | 0.00457 | 0.0037% | — | sem_zona |
| 2026-12-26 16:06 | DOGE-USDT-SWAP | 0.04933 | 0.04943/0.04912 | 0.04930 | — | 0.00028 | 0.0046% | — | descartado_rr_baixo_setup_B |
| 2026-12-26 16:06 | ARB-USDT-SWAP | 0.10571 | 0.10613/0.10547 | 0.10623 | — | 0.00092 | -0.0093% | B/compra@0.10724 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-26 16:06 | WLD-USDT-SWAP | 0.25570 | 0.25680/0.25420 | 0.25650 | sup 0.25490 (ha 13 candles) | 0.00352 | -0.0363% | A/venda@0.25490 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-26 16:06 | SUI-USDT-SWAP | 0.57300 | 0.57400/0.56870 | 0.56970 | res 0.57850 (ha 9 candles) | 0.00409 | 0.0100% | — | invalidado_setup_B |
| 2026-12-26 16:06 | UNI-USDT-SWAP | 4.4770 | 4.5060/4.4650 | 4.4490 | res 4.5120 (ha 17 candles) | 0.03429 | 0.0063% | — | sem_zona |
| 2026-12-26 16:06 | LINK-USDT-SWAP | 7.8550 | 7.8640/7.7980 | 7.8180 | — | 0.04764 | 0.0056% | B/compra@7.7760 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-26 17:06 | BTC-USDT-SWAP | 49480.7 | 49608.5/49351.6 | 49480.7 | res 49536.0 (ha 5 candles) | 286.88 | 0.0006% | A/compra@49536.0 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-26 17:06 | ETH-USDT-SWAP | 1580.3 | 1582.4/1573.3 | 1580.3 | res 1582.0 (ha 6 candles) | 9.5043 | 0.0013% | A/compra@1582.0 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-26 17:06 | SOL-USDT-SWAP | 60.27 | 60.36/60.06 | 60.27 | — | 0.33429 | -0.0070% | A/compra@60.32 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-26 17:06 | XRP-USDT-SWAP | 0.80720 | 0.80810/0.80420 | 0.80720 | res 0.80860 (ha 5 candles) | 0.00460 | 0.0046% | — | sem_zona |
| 2026-12-26 17:06 | DOGE-USDT-SWAP | 0.04920 | 0.04934/0.04905 | 0.04920 | sup 0.04887 (ha 9 candles) | 0.00028 | 0.0068% | B/venda@0.04914 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-26 17:06 | ARB-USDT-SWAP | 0.10546 | 0.10570/0.10478 | 0.10546 | — | 0.00089 | -0.0088% | B/compra@0.10724 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-26 17:06 | WLD-USDT-SWAP | 0.25510 | 0.25620/0.25450 | 0.25510 | sup 0.25490 (ha 14 candles) | 0.00333 | -0.0409% | — | descartado_rr_baixo_setup_A |
| 2026-12-26 17:06 | SUI-USDT-SWAP | 0.57240 | 0.57360/0.57020 | 0.57240 | res 0.57850 (ha 10 candles) | 0.00409 | 0.0094% | B/compra@0.57170 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-26 17:06 | UNI-USDT-SWAP | 4.4820 | 4.4930/4.4510 | 4.4820 | — | 0.03536 | 0.0074% | — | sem_zona |
| 2026-12-26 17:06 | LINK-USDT-SWAP | 7.8420 | 7.8540/7.8130 | 7.8420 | — | 0.04800 | 0.0045% | B/compra@7.7760 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-26 18:06 | BTC-USDT-SWAP | 49423.8 | 49480.7/49269.2 | 49480.7 | res 49536.0 (ha 6 candles) | 291.16 | -0.0002% | — | invalidado_setup_A |
| 2026-12-26 18:06 | ETH-USDT-SWAP | 1579.2 | 1580.3/1574.1 | 1580.3 | res 1582.0 (ha 7 candles) | 9.5593 | 0.0011% | — | invalidado_setup_A |
| 2026-12-26 18:06 | SOL-USDT-SWAP | 60.27 | 60.30/60.08 | 60.27 | — | 0.33500 | -0.0075% | A/compra@60.32 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-26 18:06 | XRP-USDT-SWAP | 0.80680 | 0.80740/0.80470 | 0.80720 | res 0.80860 (ha 6 candles) | 0.00458 | 0.0054% | — | sem_zona |
| 2026-12-26 18:06 | DOGE-USDT-SWAP | 0.04921 | 0.04923/0.04906 | 0.04920 | sup 0.04904 (ha 3 candles) | 0.00028 | 0.0060% | B/venda@0.04914 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-26 18:06 | ARB-USDT-SWAP | 0.10528 | 0.10558/0.10524 | 0.10546 | — | 0.00085 | -0.0085% | B/compra@0.10724 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-26 18:06 | WLD-USDT-SWAP | 0.25520 | 0.25570/0.25420 | 0.25510 | sup 0.25160 (ha 3 candles) | 0.00306 | -0.0418% | — | sem_zona |
| 2026-12-26 18:06 | SUI-USDT-SWAP | 0.57190 | 0.57260/0.57030 | 0.57240 | res 0.57850 (ha 11 candles) | 0.00413 | 0.0067% | B/compra@0.57170 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-26 18:06 | UNI-USDT-SWAP | 4.5020 | 4.5180/4.4760 | 4.4820 | — | 0.03679 | 0.0089% | — | sem_zona |
| 2026-12-26 18:06 | LINK-USDT-SWAP | 7.8380 | 7.8450/7.8210 | 7.8420 | — | 0.04700 | 0.0023% | B/compra@7.7760 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-26 19:06 | BTC-USDT-SWAP | 49198.1 | 49423.9/49100.1 | 49480.7 | res 49726.9 (ha 3 candles) | 288.31 | -0.0006% | — | sem_zona |
| 2026-12-26 19:06 | ETH-USDT-SWAP | 1572.8 | 1579.3/1566.0 | 1580.3 | res 1591.0 (ha 3 candles) | 9.6443 | -0.0001% | — | sem_zona |
| 2026-12-26 19:06 | SOL-USDT-SWAP | 59.92 | 60.29/59.64 | 60.27 | — | 0.35857 | -0.0072% | — | invalidado_setup_A |
| 2026-12-26 19:06 | XRP-USDT-SWAP | 0.80330 | 0.80680/0.79950 | 0.80720 | res 0.80930 (ha 3 candles) | 0.00464 | 0.0052% | — | sem_zona |
| 2026-12-26 19:06 | DOGE-USDT-SWAP | 0.04890 | 0.04921/0.04870 | 0.04920 | sup 0.04904 (ha 4 candles) | 0.00030 | 0.0046% | — | descartado_rr_baixo_setup_B |
| 2026-12-26 19:06 | ARB-USDT-SWAP | 0.10479 | 0.10529/0.10405 | 0.10546 | — | 0.00083 | -0.0045% | — | zona_expirada_setup_B |
| 2026-12-26 19:06 | WLD-USDT-SWAP | 0.25620 | 0.25650/0.25250 | 0.25510 | sup 0.25160 (ha 4 candles) | 0.00310 | -0.0391% | — | sem_zona |
| 2026-12-26 19:06 | SUI-USDT-SWAP | 0.56840 | 0.57190/0.56470 | 0.57240 | res 0.57400 (ha 3 candles) | 0.00436 | 0.0055% | — | invalidado_setup_B |
| 2026-12-26 19:06 | UNI-USDT-SWAP | 4.4820 | 4.5150/4.4670 | 4.4820 | — | 0.03764 | 0.0100% | — | sem_zona |
| 2026-12-26 19:06 | LINK-USDT-SWAP | 7.7930 | 7.8380/7.7670 | 7.8420 | — | 0.04943 | 0.0004% | B/compra@7.7760 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-26 20:06 | BTC-USDT-SWAP | 49243.8 | 49430.8/48888.0 | 49480.7 | res 49726.9 (ha 4 candles) | 310.04 | 0.0006% | — | sem_zona |
| 2026-12-26 20:06 | ETH-USDT-SWAP | 1575.5 | 1580.5/1566.5 | 1580.3 | res 1591.0 (ha 4 candles) | 10.07 | 0.0002% | — | sem_zona |
| 2026-12-26 20:06 | SOL-USDT-SWAP | 59.94 | 60.10/59.64 | 60.27 | — | 0.37000 | -0.0063% | B/venda@59.85 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-26 20:06 | XRP-USDT-SWAP | 0.80390 | 0.80570/0.79860 | 0.80720 | res 0.80930 (ha 4 candles) | 0.00497 | 0.0055% | — | sem_zona |
| 2026-12-26 20:06 | DOGE-USDT-SWAP | 0.04879 | 0.04908/0.04855 | 0.04920 | sup 0.04904 (ha 5 candles) | 0.00032 | 0.0026% | A/venda@0.04904 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-26 20:06 | ARB-USDT-SWAP | 0.10551 | 0.10554/0.10467 | 0.10546 | — | 0.00085 | -0.0054% | — | sem_zona |
| 2026-12-26 20:06 | WLD-USDT-SWAP | 0.25550 | 0.25730/0.25430 | 0.25510 | sup 0.25160 (ha 5 candles) | 0.00306 | -0.0344% | — | sem_zona |
| 2026-12-26 20:06 | SUI-USDT-SWAP | 0.57010 | 0.57100/0.56620 | 0.57240 | res 0.57400 (ha 4 candles) | 0.00444 | 0.0035% | B/compra@0.56780 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-26 20:06 | UNI-USDT-SWAP | 4.5300 | 4.5360/4.4760 | 4.4820 | — | 0.03971 | 0.0100% | B/venda@4.5560 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-26 20:06 | LINK-USDT-SWAP | 7.7980 | 7.8200/7.7460 | 7.8420 | — | 0.05207 | 0.0004% | — | descartado_rr_baixo_setup_B |
| 2026-12-26 21:06 | BTC-USDT-SWAP | 49325.4 | 49350.0/49221.0 | 49325.4 | res 49726.9 (ha 5 candles) | 288.44 | 0.0022% | — | sem_zona |
| 2026-12-26 21:06 | ETH-USDT-SWAP | 1578.5 | 1579.2/1573.6 | 1578.5 | res 1591.0 (ha 5 candles) | 9.5464 | -0.0002% | — | sem_zona |
| 2026-12-26 21:06 | SOL-USDT-SWAP | 59.94 | 60.04/59.87 | 59.94 | — | 0.35071 | -0.0059% | B/venda@59.85 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-26 21:06 | XRP-USDT-SWAP | 0.80430 | 0.80520/0.80230 | 0.80430 | res 0.80930 (ha 5 candles) | 0.00471 | 0.0060% | — | sem_zona |
| 2026-12-26 21:06 | DOGE-USDT-SWAP | 0.04888 | 0.04893/0.04877 | 0.04888 | sup 0.04904 (ha 6 candles) | 0.00030 | -0.0002% | A/venda@0.04904 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-26 21:06 | ARB-USDT-SWAP | 0.10542 | 0.10573/0.10529 | 0.10542 | — | 0.00082 | -0.0034% | — | sem_zona |
| 2026-12-26 21:06 | WLD-USDT-SWAP | 0.25540 | 0.25650/0.25520 | 0.25540 | sup 0.25160 (ha 6 candles) | 0.00297 | -0.0302% | — | sem_zona |
| 2026-12-26 21:06 | SUI-USDT-SWAP | 0.57030 | 0.57160/0.56960 | 0.57030 | res 0.57400 (ha 5 candles) | 0.00429 | 0.0042% | B/compra@0.56780 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-26 21:06 | UNI-USDT-SWAP | 4.5430 | 4.5620/4.5230 | 4.5430 | — | 0.03971 | 0.0100% | B/venda@4.5560 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-26 21:06 | LINK-USDT-SWAP | 7.8150 | 7.8210/7.7930 | 7.8150 | sup 7.7910 (ha 6 candles) | 0.04929 | -0.0004% | — | sem_zona |
| 2026-12-26 22:06 | BTC-USDT-SWAP | 49216.0 | 49457.9/49205.6 | 49325.4 | res 49726.9 (ha 6 candles) | 247.59 | 0.0032% | — | sem_zona |
| 2026-12-26 22:06 | ETH-USDT-SWAP | 1576.4 | 1582.4/1576.0 | 1578.5 | res 1591.0 (ha 6 candles) | 8.2929 | -0.0018% | — | sem_zona |
| 2026-12-26 22:06 | SOL-USDT-SWAP | 59.70 | 60.07/59.67 | 59.94 | — | 0.33214 | -0.0051% | — | descartado_rr_baixo_setup_B |
| 2026-12-26 22:06 | XRP-USDT-SWAP | 0.80050 | 0.80500/0.80020 | 0.80430 | res 0.80930 (ha 6 candles) | 0.00441 | 0.0065% | — | sem_zona |
| 2026-12-26 22:06 | DOGE-USDT-SWAP | 0.04863 | 0.04889/0.04861 | 0.04888 | sup 0.04904 (ha 7 candles) | 0.00028 | -0.0022% | A/venda@0.04904 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-26 22:06 | ARB-USDT-SWAP | 0.10451 | 0.10551/0.10446 | 0.10542 | — | 0.00078 | -0.0104% | B/venda@0.10418 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-26 22:06 | WLD-USDT-SWAP | 0.25190 | 0.25540/0.25150 | 0.25540 | sup 0.25160 (ha 7 candles) | 0.00296 | -0.0308% | — | sem_zona |
| 2026-12-26 22:06 | SUI-USDT-SWAP | 0.56430 | 0.57040/0.56370 | 0.57030 | res 0.57400 (ha 6 candles) | 0.00434 | 0.0021% | — | invalidado_setup_B |
| 2026-12-26 22:06 | UNI-USDT-SWAP | 4.4830 | 4.5440/4.4780 | 4.5430 | — | 0.04021 | 0.0097% | B/venda@4.5560 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-26 22:06 | LINK-USDT-SWAP | 7.7770 | 7.8310/7.7750 | 7.8150 | sup 7.7910 (ha 7 candles) | 0.04543 | -0.0008% | A/venda@7.7910 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-26 23:06 | BTC-USDT-SWAP | 49262.2 | 49337.6/49127.9 | 49325.4 | res 49726.9 (ha 7 candles) | 245.81 | 0.0035% | — | sem_zona |
| 2026-12-26 23:06 | ETH-USDT-SWAP | 1579.8 | 1581.1/1575.2 | 1578.5 | res 1591.0 (ha 7 candles) | 8.1664 | -0.0026% | — | sem_zona |
| 2026-12-26 23:06 | SOL-USDT-SWAP | 59.80 | 59.89/59.61 | 59.94 | — | 0.32000 | -0.0038% | — | sem_zona |
| 2026-12-26 23:06 | XRP-USDT-SWAP | 0.80230 | 0.80300/0.79910 | 0.80430 | res 0.80930 (ha 7 candles) | 0.00443 | 0.0052% | — | sem_zona |
| 2026-12-26 23:06 | DOGE-USDT-SWAP | 0.04858 | 0.04870/0.04844 | 0.04888 | sup 0.04904 (ha 8 candles) | 0.00028 | -0.0001% | A/venda@0.04904 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-26 23:06 | ARB-USDT-SWAP | 0.10458 | 0.10472/0.10376 | 0.10542 | — | 0.00078 | -0.0040% | — | invalidado_setup_B |
| 2026-12-26 23:06 | WLD-USDT-SWAP | 0.25450 | 0.25470/0.25070 | 0.25540 | sup 0.25160 (ha 8 candles) | 0.00297 | -0.0301% | — | sem_zona |
| 2026-12-26 23:06 | SUI-USDT-SWAP | 0.56460 | 0.56630/0.56190 | 0.57030 | res 0.57400 (ha 7 candles) | 0.00432 | 0.0003% | — | sem_zona |
| 2026-12-26 23:06 | UNI-USDT-SWAP | 4.5010 | 4.5100/4.4670 | 4.5430 | — | 0.04121 | 0.0081% | B/venda@4.5560 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-26 23:06 | LINK-USDT-SWAP | 7.7950 | 7.8030/7.7670 | 7.8150 | sup 7.7460 (ha 3 candles) | 0.04400 | -0.0006% | A/venda@7.7910 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-27 00:06 | BTC-USDT-SWAP | 49194.4 | 49409.4/49115.0 | 49325.4 | res 49726.9 (ha 8 candles) | 254.16 | 0.0038% | — | sem_zona |
| 2026-12-27 00:06 | ETH-USDT-SWAP | 1575.7 | 1584.3/1573.8 | 1578.5 | res 1591.0 (ha 8 candles) | 8.4871 | -0.0032% | — | sem_zona |
| 2026-12-27 00:06 | SOL-USDT-SWAP | 59.52 | 59.98/59.38 | 59.94 | — | 0.34571 | -0.0030% | B/compra@59.54 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 00:06 | XRP-USDT-SWAP | 0.79850 | 0.80440/0.79670 | 0.80430 | res 0.80930 (ha 8 candles) | 0.00473 | 0.0044% | — | sem_zona |
| 2026-12-27 00:06 | DOGE-USDT-SWAP | 0.04832 | 0.04871/0.04817 | 0.04888 | sup 0.04904 (ha 9 candles) | 0.00031 | -0.0003% | A/venda@0.04904 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-27 00:06 | ARB-USDT-SWAP | 0.10368 | 0.10481/0.10352 | 0.10542 | — | 0.00083 | -0.0005% | B/compra@0.10323 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 00:06 | WLD-USDT-SWAP | 0.25090 | 0.25490/0.25040 | 0.25540 | sup 0.25160 (ha 9 candles) | 0.00313 | -0.0310% | A/venda@0.25160 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-27 00:06 | SUI-USDT-SWAP | 0.56190 | 0.56620/0.56080 | 0.57030 | res 0.57400 (ha 8 candles) | 0.00439 | -0.0025% | B/compra@0.56080 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 00:06 | UNI-USDT-SWAP | 4.4870 | 4.5190/4.4740 | 4.5430 | — | 0.04271 | 0.0065% | B/venda@4.5560 (1t/3c) | zona_mapeada_setup_B |
| 2026-12-27 00:06 | LINK-USDT-SWAP | 7.7600 | 7.8140/7.7530 | 7.8150 | sup 7.7460 (ha 4 candles) | 0.04600 | 0.0008% | — | descartado_rr_baixo_setup_A |
| 2026-12-27 01:06 | BTC-USDT-SWAP | 49273.3 | 49317.9/49125.0 | 49273.3 | res 49457.9 (ha 3 candles) | 248.87 | 0.0048% | — | sem_zona |
| 2026-12-27 01:06 | ETH-USDT-SWAP | 1578.8 | 1580.4/1573.0 | 1578.8 | res 1591.0 (ha 9 candles) | 8.3707 | -0.0029% | — | sem_zona |
| 2026-12-27 01:06 | SOL-USDT-SWAP | 59.79 | 59.85/59.42 | 59.79 | — | 0.35500 | -0.0020% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 01:06 | XRP-USDT-SWAP | 0.80280 | 0.80320/0.79750 | 0.80280 | res 0.80930 (ha 9 candles) | 0.00476 | 0.0041% | — | sem_zona |
| 2026-12-27 01:06 | DOGE-USDT-SWAP | 0.04845 | 0.04857/0.04824 | 0.04845 | sup 0.04904 (ha 10 candles) | 0.00031 | 0.0004% | A/venda@0.04904 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-27 01:06 | ARB-USDT-SWAP | 0.10391 | 0.10415/0.10348 | 0.10391 | — | 0.00081 | 0.0045% | B/compra@0.10323 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-27 01:06 | WLD-USDT-SWAP | 0.25220 | 0.25270/0.25020 | 0.25220 | sup 0.25160 (ha 10 candles) | 0.00295 | -0.0302% | A/venda@0.25160 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-27 01:06 | SUI-USDT-SWAP | 0.56430 | 0.56480/0.56110 | 0.56430 | res 0.57400 (ha 9 candles) | 0.00434 | -0.0029% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 01:06 | UNI-USDT-SWAP | 4.5050 | 4.5330/4.4770 | 4.5050 | — | 0.04429 | 0.0041% | B/venda@4.5560 (1t/4c) | zona_mapeada_setup_B |
| 2026-12-27 01:06 | LINK-USDT-SWAP | 7.7790 | 7.7960/7.7490 | 7.7790 | sup 7.7460 (ha 5 candles) | 0.04593 | 0.0016% | — | sem_zona |
| 2026-12-27 02:06 | BTC-USDT-SWAP | 49173.4 | 49410.6/49152.3 | 49273.3 | res 49457.9 (ha 4 candles) | 249.22 | 0.0051% | — | sem_zona |
| 2026-12-27 02:06 | ETH-USDT-SWAP | 1576.9 | 1581.7/1575.7 | 1578.8 | res 1591.0 (ha 10 candles) | 8.3136 | -0.0028% | — | sem_zona |
| 2026-12-27 02:06 | SOL-USDT-SWAP | 59.88 | 60.04/59.76 | 59.79 | — | 0.35643 | -0.0016% | — | sem_zona |
| 2026-12-27 02:06 | XRP-USDT-SWAP | 0.80180 | 0.80610/0.80090 | 0.80280 | res 0.80930 (ha 10 candles) | 0.00480 | 0.0054% | — | sem_zona |
| 2026-12-27 02:06 | DOGE-USDT-SWAP | 0.04842 | 0.04857/0.04833 | 0.04845 | sup 0.04904 (ha 11 candles) | 0.00032 | 0.0013% | A/venda@0.04904 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-27 02:06 | ARB-USDT-SWAP | 0.10352 | 0.10413/0.10334 | 0.10391 | — | 0.00082 | 0.0043% | B/compra@0.10323 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-27 02:06 | WLD-USDT-SWAP | 0.25220 | 0.25340/0.25190 | 0.25220 | sup 0.25160 (ha 11 candles) | 0.00290 | -0.0281% | A/venda@0.25160 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-27 02:06 | SUI-USDT-SWAP | 0.56480 | 0.56610/0.56350 | 0.56430 | res 0.57400 (ha 10 candles) | 0.00426 | -0.0035% | B/compra@0.56780 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 02:06 | UNI-USDT-SWAP | 4.4880 | 4.5130/4.4620 | 4.5050 | — | 0.04600 | -0.0014% | B/venda@4.5560 (1t/5c) | zona_mapeada_setup_B |
| 2026-12-27 02:06 | LINK-USDT-SWAP | 7.7680 | 7.7980/7.7610 | 7.7790 | sup 7.7460 (ha 6 candles) | 0.04593 | 0.0002% | — | sem_zona |
| 2026-12-27 03:06 | BTC-USDT-SWAP | 49230.6 | 49285.7/49166.3 | 49273.3 | res 49457.9 (ha 5 candles) | 245.99 | 0.0049% | — | sem_zona |
| 2026-12-27 03:06 | ETH-USDT-SWAP | 1577.8 | 1579.9/1576.2 | 1578.8 | res 1584.3 (ha 3 candles) | 7.9100 | -0.0023% | — | sem_zona |
| 2026-12-27 03:06 | SOL-USDT-SWAP | 59.91 | 60.03/59.80 | 59.79 | — | 0.35214 | -0.0008% | — | sem_zona |
| 2026-12-27 03:06 | XRP-USDT-SWAP | 0.80270 | 0.80310/0.80100 | 0.80280 | res 0.80930 (ha 11 candles) | 0.00465 | 0.0066% | — | sem_zona |
| 2026-12-27 03:06 | DOGE-USDT-SWAP | 0.04845 | 0.04849/0.04835 | 0.04845 | sup 0.04817 (ha 3 candles) | 0.00030 | 0.0029% | A/venda@0.04904 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-27 03:06 | ARB-USDT-SWAP | 0.10348 | 0.10355/0.10323 | 0.10391 | — | 0.00078 | 0.0052% | B/compra@0.10323 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-27 03:06 | WLD-USDT-SWAP | 0.25240 | 0.25300/0.25160 | 0.25220 | sup 0.25160 (ha 12 candles) | 0.00280 | -0.0275% | — | invalidado_setup_A |
| 2026-12-27 03:06 | SUI-USDT-SWAP | 0.56630 | 0.56700/0.56450 | 0.56430 | res 0.57400 (ha 11 candles) | 0.00413 | -0.0049% | — | invalidado_setup_B |
| 2026-12-27 03:06 | UNI-USDT-SWAP | 4.5320 | 4.5430/4.4850 | 4.5050 | — | 0.04779 | -0.0001% | B/venda@4.5560 (1t/6c) | zona_mapeada_setup_B |
| 2026-12-27 03:06 | LINK-USDT-SWAP | 7.7820 | 7.7900/7.7650 | 7.7790 | sup 7.7460 (ha 7 candles) | 0.04450 | -0.0010% | — | sem_zona |
| 2026-12-27 04:06 | BTC-USDT-SWAP | 49307.5 | 49344.2/49190.1 | 49273.3 | res 49457.9 (ha 6 candles) | 244.41 | 0.0038% | — | sem_zona |
| 2026-12-27 04:06 | ETH-USDT-SWAP | 1581.6 | 1582.8/1575.9 | 1578.8 | res 1584.3 (ha 4 candles) | 7.9721 | -0.0014% | — | sem_zona |
| 2026-12-27 04:06 | SOL-USDT-SWAP | 60.03 | 60.17/59.83 | 59.79 | — | 0.35786 | -0.0009% | — | sem_zona |
| 2026-12-27 04:06 | XRP-USDT-SWAP | 0.80280 | 0.80380/0.80070 | 0.80280 | res 0.80930 (ha 12 candles) | 0.00465 | 0.0058% | — | sem_zona |
| 2026-12-27 04:06 | DOGE-USDT-SWAP | 0.04861 | 0.04866/0.04841 | 0.04845 | sup 0.04817 (ha 4 candles) | 0.00031 | 0.0037% | — | zona_expirada_setup_A |
| 2026-12-27 04:06 | ARB-USDT-SWAP | 0.10436 | 0.10451/0.10333 | 0.10391 | — | 0.00083 | 0.0061% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 04:06 | WLD-USDT-SWAP | 0.25390 | 0.25450/0.25160 | 0.25220 | sup 0.25020 (ha 3 candles) | 0.00279 | -0.0242% | — | sem_zona |
| 2026-12-27 04:06 | SUI-USDT-SWAP | 0.57000 | 0.57030/0.56580 | 0.56430 | res 0.57400 (ha 12 candles) | 0.00414 | -0.0052% | B/compra@0.57170 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 04:06 | UNI-USDT-SWAP | 4.5710 | 4.5860/4.5270 | 4.5050 | — | 0.04921 | -0.0004% | — | invalidado_setup_B |
| 2026-12-27 04:06 | LINK-USDT-SWAP | 7.7970 | 7.8070/7.7740 | 7.7790 | sup 7.7490 (ha 3 candles) | 0.04464 | 0.0007% | — | sem_zona |
| 2026-12-27 05:06 | BTC-USDT-SWAP | 49588.1 | 49672.4/49307.5 | 49588.1 | — | 262.19 | 0.0035% | B/venda@49577.9 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 05:06 | ETH-USDT-SWAP | 1590.3 | 1598.7/1581.6 | 1590.3 | res 1584.3 (ha 5 candles) | 8.9729 | -0.0011% | A/compra@1584.3 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-27 05:06 | SOL-USDT-SWAP | 60.23 | 60.41/60.03 | 60.23 | sup 59.38 (ha 5 candles) | 0.36857 | -0.0007% | — | sem_zona |
| 2026-12-27 05:06 | XRP-USDT-SWAP | 0.80640 | 0.80890/0.80270 | 0.80640 | — | 0.00492 | 0.0051% | — | sem_zona |
| 2026-12-27 05:06 | DOGE-USDT-SWAP | 0.04883 | 0.04895/0.04860 | 0.04883 | sup 0.04817 (ha 5 candles) | 0.00031 | 0.0012% | — | sem_zona |
| 2026-12-27 05:06 | ARB-USDT-SWAP | 0.10446 | 0.10463/0.10388 | 0.10446 | — | 0.00082 | -0.0015% | B/compra@0.10435 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 05:06 | WLD-USDT-SWAP | 0.25380 | 0.25500/0.25320 | 0.25380 | sup 0.25020 (ha 4 candles) | 0.00261 | -0.0231% | — | sem_zona |
| 2026-12-27 05:06 | SUI-USDT-SWAP | 0.57360 | 0.57550/0.56990 | 0.57360 | res 0.57400 (ha 13 candles) | 0.00431 | -0.0067% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 05:06 | UNI-USDT-SWAP | 4.5860 | 4.6020/4.5600 | 4.5860 | — | 0.04943 | -0.0009% | B/venda@4.6150 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 05:06 | LINK-USDT-SWAP | 7.8260 | 7.8480/7.7960 | 7.8260 | sup 7.7490 (ha 4 candles) | 0.04657 | 0.0004% | — | sem_zona |
| 2026-12-27 06:06 | BTC-USDT-SWAP | 49742.4 | 49887.8/49521.2 | 49588.1 | — | 262.61 | 0.0031% | — | invalidado_setup_B |
| 2026-12-27 06:06 | ETH-USDT-SWAP | 1598.6 | 1602.2/1588.2 | 1590.3 | res 1584.3 (ha 6 candles) | 9.0229 | 0.0004% | A/compra@1584.3 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-27 06:06 | SOL-USDT-SWAP | 60.46 | 60.57/60.13 | 60.23 | sup 59.38 (ha 6 candles) | 0.37000 | -0.0001% | B/venda@60.67 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 06:06 | XRP-USDT-SWAP | 0.80720 | 0.80930/0.80500 | 0.80640 | — | 0.00478 | 0.0042% | — | sem_zona |
| 2026-12-27 06:06 | DOGE-USDT-SWAP | 0.04888 | 0.04903/0.04874 | 0.04883 | sup 0.04817 (ha 6 candles) | 0.00031 | 0.0005% | — | sem_zona |
| 2026-12-27 06:06 | ARB-USDT-SWAP | 0.10534 | 0.10567/0.10419 | 0.10446 | — | 0.00088 | -0.0076% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 06:06 | WLD-USDT-SWAP | 0.25530 | 0.25620/0.25310 | 0.25380 | sup 0.25020 (ha 5 candles) | 0.00265 | -0.0256% | — | sem_zona |
| 2026-12-27 06:06 | SUI-USDT-SWAP | 0.57570 | 0.57820/0.57240 | 0.57360 | res 0.57400 (ha 14 candles) | 0.00435 | -0.0075% | A/compra@0.57400 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-27 06:06 | UNI-USDT-SWAP | 4.6950 | 4.7230/4.5780 | 4.5860 | — | 0.05686 | 0.0012% | — | invalidado_setup_B |
| 2026-12-27 06:06 | LINK-USDT-SWAP | 7.8800 | 7.8940/7.8170 | 7.8260 | sup 7.7490 (ha 5 candles) | 0.04736 | -0.0002% | — | sem_zona |
| 2026-12-27 07:06 | BTC-USDT-SWAP | 49652.1 | 49945.6/49634.5 | 49588.1 | — | 266.49 | 0.0015% | — | sem_zona |
| 2026-12-27 07:06 | ETH-USDT-SWAP | 1592.7 | 1603.0/1592.1 | 1590.3 | res 1584.3 (ha 7 candles) | 9.1514 | 0.0013% | A/compra@1584.3 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-27 07:06 | SOL-USDT-SWAP | 60.28 | 60.59/60.27 | 60.23 | sup 59.38 (ha 7 candles) | 0.37143 | 0.0007% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 07:06 | XRP-USDT-SWAP | 0.80510 | 0.80840/0.80500 | 0.80640 | — | 0.00474 | 0.0025% | B/venda@0.80260 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 07:06 | DOGE-USDT-SWAP | 0.04872 | 0.04895/0.04871 | 0.04883 | sup 0.04817 (ha 7 candles) | 0.00031 | 0.0008% | — | sem_zona |
| 2026-12-27 07:06 | ARB-USDT-SWAP | 0.10511 | 0.10564/0.10495 | 0.10446 | — | 0.00086 | -0.0133% | — | sem_zona |
| 2026-12-27 07:06 | WLD-USDT-SWAP | 0.25510 | 0.25540/0.25390 | 0.25380 | sup 0.25020 (ha 6 candles) | 0.00264 | -0.0239% | — | sem_zona |
| 2026-12-27 07:06 | SUI-USDT-SWAP | 0.57590 | 0.57800/0.57480 | 0.57360 | res 0.57400 (ha 15 candles) | 0.00434 | -0.0068% | A/compra@0.57400 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-27 07:06 | UNI-USDT-SWAP | 4.6840 | 4.7350/4.6830 | 4.5860 | — | 0.05757 | 0.0007% | — | sem_zona |
| 2026-12-27 07:06 | LINK-USDT-SWAP | 7.8690 | 7.9000/7.8650 | 7.8260 | sup 7.7490 (ha 6 candles) | 0.04686 | -0.0002% | — | sem_zona |
| 2026-12-27 08:06 | BTC-USDT-SWAP | 49764.1 | 49848.1/49531.6 | 49588.1 | — | 273.99 | -0.0002% | — | sem_zona |
| 2026-12-27 08:06 | ETH-USDT-SWAP | 1591.9 | 1595.0/1588.1 | 1590.3 | res 1584.3 (ha 8 candles) | 9.1907 | 0.0020% | A/compra@1584.3 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-27 08:06 | SOL-USDT-SWAP | 60.27 | 60.46/60.15 | 60.23 | sup 59.38 (ha 8 candles) | 0.37786 | 0.0011% | — | sem_zona |
| 2026-12-27 08:06 | XRP-USDT-SWAP | 0.80500 | 0.80740/0.80360 | 0.80640 | — | 0.00482 | 0.0007% | — | invalidado_setup_B |
| 2026-12-27 08:06 | DOGE-USDT-SWAP | 0.04870 | 0.04885/0.04854 | 0.04883 | sup 0.04817 (ha 8 candles) | 0.00032 | 0.0014% | B/venda@0.04848 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 08:06 | ARB-USDT-SWAP | 0.10467 | 0.10531/0.10466 | 0.10446 | — | 0.00088 | -0.0152% | B/venda@0.10418 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 08:06 | WLD-USDT-SWAP | 0.25430 | 0.25620/0.25420 | 0.25380 | sup 0.25020 (ha 7 candles) | 0.00267 | -0.0246% | — | sem_zona |
| 2026-12-27 08:06 | SUI-USDT-SWAP | 0.57480 | 0.57650/0.57340 | 0.57360 | res 0.57400 (ha 16 candles) | 0.00439 | -0.0049% | A/compra@0.57400 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-27 08:06 | UNI-USDT-SWAP | 4.6430 | 4.6900/4.6370 | 4.5860 | — | 0.05836 | -0.0010% | — | sem_zona |
| 2026-12-27 08:06 | LINK-USDT-SWAP | 7.8620 | 7.8810/7.8480 | 7.8260 | sup 7.7490 (ha 7 candles) | 0.04750 | -0.0000% | — | sem_zona |
| 2026-12-27 09:06 | BTC-USDT-SWAP | 49987.0 | 50222.0/49706.0 | 49987.0 | — | 287.71 | -0.0008% | — | sem_zona |
| 2026-12-27 09:06 | ETH-USDT-SWAP | 1597.6 | 1605.0/1588.5 | 1597.6 | res 1584.3 (ha 9 candles) | 9.4236 | 0.0024% | A/compra@1584.3 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-27 09:06 | SOL-USDT-SWAP | 60.53 | 60.72/60.14 | 60.53 | sup 59.38 (ha 9 candles) | 0.37286 | 0.0001% | — | sem_zona |
| 2026-12-27 09:06 | XRP-USDT-SWAP | 0.80830 | 0.81040/0.80370 | 0.80830 | — | 0.00478 | -0.0006% | — | sem_zona |
| 2026-12-27 09:06 | DOGE-USDT-SWAP | 0.04895 | 0.04904/0.04858 | 0.04895 | sup 0.04817 (ha 9 candles) | 0.00031 | 0.0004% | B/venda@0.04848 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-27 09:06 | ARB-USDT-SWAP | 0.10507 | 0.10545/0.10451 | 0.10507 | — | 0.00086 | -0.0143% | B/venda@0.10418 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-27 09:06 | WLD-USDT-SWAP | 0.25400 | 0.25470/0.25260 | 0.25400 | sup 0.25020 (ha 8 candles) | 0.00254 | -0.0292% | — | sem_zona |
| 2026-12-27 09:06 | SUI-USDT-SWAP | 0.57670 | 0.57830/0.57340 | 0.57670 | res 0.57400 (ha 17 candles) | 0.00423 | -0.0045% | — | descartado_rr_baixo_setup_A |
| 2026-12-27 09:06 | UNI-USDT-SWAP | 4.6530 | 4.6650/4.6240 | 4.6530 | — | 0.05786 | -0.0049% | — | sem_zona |
| 2026-12-27 09:06 | LINK-USDT-SWAP | 7.8900 | 7.9120/7.8530 | 7.8900 | sup 7.7490 (ha 8 candles) | 0.04664 | 0.0009% | — | sem_zona |
| 2026-12-27 10:06 | BTC-USDT-SWAP | 49777.1 | 50008.0/49636.1 | 49987.0 | — | 275.51 | -0.0005% | — | sem_zona |
| 2026-12-27 10:06 | ETH-USDT-SWAP | 1592.1 | 1599.5/1589.6 | 1597.6 | res 1584.3 (ha 10 candles) | 9.1314 | 0.0029% | A/compra@1584.3 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-27 10:06 | SOL-USDT-SWAP | 60.45 | 60.59/60.24 | 60.53 | sup 59.38 (ha 10 candles) | 0.36500 | 0.0002% | — | sem_zona |
| 2026-12-27 10:06 | XRP-USDT-SWAP | 0.80520 | 0.80870/0.80370 | 0.80830 | — | 0.00463 | -0.0006% | — | sem_zona |
| 2026-12-27 10:06 | DOGE-USDT-SWAP | 0.04874 | 0.04901/0.04869 | 0.04895 | sup 0.04817 (ha 10 candles) | 0.00030 | -0.0007% | B/venda@0.04848 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-27 10:06 | ARB-USDT-SWAP | 0.10458 | 0.10525/0.10442 | 0.10507 | — | 0.00086 | -0.0115% | B/venda@0.10418 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-27 10:06 | WLD-USDT-SWAP | 0.25510 | 0.25520/0.25350 | 0.25400 | sup 0.25020 (ha 9 candles) | 0.00244 | -0.0329% | — | sem_zona |
| 2026-12-27 10:06 | SUI-USDT-SWAP | 0.57550 | 0.57740/0.57320 | 0.57670 | res 0.57400 (ha 18 candles) | 0.00419 | -0.0038% | — | sem_zona |
| 2026-12-27 10:06 | UNI-USDT-SWAP | 4.6800 | 4.7000/4.6480 | 4.6530 | — | 0.05729 | -0.0089% | — | sem_zona |
| 2026-12-27 10:06 | LINK-USDT-SWAP | 7.8750 | 7.8990/7.8520 | 7.8900 | sup 7.7490 (ha 9 candles) | 0.04471 | 0.0025% | — | sem_zona |
| 2026-12-27 11:06 | BTC-USDT-SWAP | 49568.0 | 49884.6/49232.0 | 49987.0 | — | 312.91 | -0.0010% | — | sem_zona |
| 2026-12-27 11:06 | ETH-USDT-SWAP | 1585.0 | 1596.0/1565.1 | 1597.6 | res 1584.3 (ha 11 candles) | 10.94 | 0.0014% | A/compra@1584.3 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-27 11:06 | SOL-USDT-SWAP | 60.12 | 60.55/59.63 | 60.53 | sup 59.38 (ha 11 candles) | 0.41857 | -0.0004% | B/venda@59.85 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 11:06 | XRP-USDT-SWAP | 0.79930 | 0.80680/0.79250 | 0.80830 | — | 0.00544 | -0.0010% | B/venda@0.80120 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 11:06 | DOGE-USDT-SWAP | 0.04835 | 0.04889/0.04768 | 0.04895 | sup 0.04817 (ha 11 candles) | 0.00037 | -0.0022% | B/venda@0.04848 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-27 11:06 | ARB-USDT-SWAP | 0.10310 | 0.10487/0.10208 | 0.10507 | — | 0.00103 | -0.0126% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 11:06 | WLD-USDT-SWAP | 0.25200 | 0.25610/0.24710 | 0.25400 | sup 0.25020 (ha 10 candles) | 0.00299 | -0.0350% | — | sem_zona |
| 2026-12-27 11:06 | SUI-USDT-SWAP | 0.57150 | 0.57690/0.56560 | 0.57670 | res 0.57400 (ha 19 candles) | 0.00485 | -0.0036% | B/compra@0.57170 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 11:06 | UNI-USDT-SWAP | 4.5750 | 4.6820/4.5080 | 4.6530 | — | 0.06693 | -0.0092% | B/venda@4.5560 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 11:06 | LINK-USDT-SWAP | 7.8250 | 7.8920/7.7520 | 7.8900 | sup 7.7490 (ha 10 candles) | 0.05271 | 0.0034% | — | sem_zona |
| 2026-12-27 12:06 | BTC-USDT-SWAP | 49819.5 | 50148.9/49550.6 | 49987.0 | — | 337.62 | -0.0026% | — | sem_zona |
| 2026-12-27 12:06 | ETH-USDT-SWAP | 1593.4 | 1603.0/1584.5 | 1597.6 | res 1605.0 (ha 3 candles) | 11.79 | 0.0005% | A/compra@1584.3 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-27 12:06 | SOL-USDT-SWAP | 60.40 | 60.79/60.09 | 60.53 | sup 59.38 (ha 12 candles) | 0.44000 | -0.0010% | B/venda@59.85 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-27 12:06 | XRP-USDT-SWAP | 0.80290 | 0.80700/0.79900 | 0.80830 | — | 0.00567 | -0.0017% | — | invalidado_setup_B |
| 2026-12-27 12:06 | DOGE-USDT-SWAP | 0.04849 | 0.04882/0.04833 | 0.04895 | sup 0.04817 (ha 12 candles) | 0.00039 | -0.0035% | B/venda@0.04848 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-27 12:06 | ARB-USDT-SWAP | 0.10357 | 0.10448/0.10298 | 0.10507 | — | 0.00106 | -0.0134% | B/compra@0.10323 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 12:06 | WLD-USDT-SWAP | 0.25240 | 0.25450/0.25150 | 0.25400 | sup 0.25020 (ha 11 candles) | 0.00293 | -0.0371% | — | sem_zona |
| 2026-12-27 12:06 | SUI-USDT-SWAP | 0.57340 | 0.57770/0.57090 | 0.57670 | res 0.57830 (ha 3 candles) | 0.00486 | -0.0016% | B/compra@0.57170 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-27 12:06 | UNI-USDT-SWAP | 4.5880 | 4.6360/4.5740 | 4.6530 | — | 0.06664 | -0.0105% | B/venda@4.5560 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-27 12:06 | LINK-USDT-SWAP | 7.8590 | 7.9250/7.8210 | 7.8900 | sup 7.7490 (ha 11 candles) | 0.05614 | 0.0043% | — | sem_zona |
| 2026-12-27 13:06 | BTC-USDT-SWAP | 49917.7 | 49965.0/49738.0 | 49917.7 | — | 338.86 | -0.0029% | — | sem_zona |
| 2026-12-27 13:06 | ETH-USDT-SWAP | 1598.5 | 1599.8/1590.6 | 1598.5 | res 1605.0 (ha 4 candles) | 12.03 | 0.0001% | A/compra@1584.3 (2t/1c) | zona_mapeada_setup_A |
| 2026-12-27 13:06 | SOL-USDT-SWAP | 60.74 | 60.74/60.33 | 60.74 | sup 59.38 (ha 13 candles) | 0.44929 | 0.0002% | B/venda@59.85 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-27 13:06 | XRP-USDT-SWAP | 0.80390 | 0.80520/0.80100 | 0.80390 | — | 0.00569 | 0.0002% | — | sem_zona |
| 2026-12-27 13:06 | DOGE-USDT-SWAP | 0.04863 | 0.04869/0.04839 | 0.04863 | sup 0.04817 (ha 13 candles) | 0.00039 | -0.0023% | — | invalidado_setup_B |
| 2026-12-27 13:06 | ARB-USDT-SWAP | 0.10380 | 0.10395/0.10334 | 0.10380 | — | 0.00103 | -0.0135% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 13:06 | WLD-USDT-SWAP | 0.25350 | 0.25490/0.25210 | 0.25350 | sup 0.25020 (ha 12 candles) | 0.00284 | -0.0325% | — | sem_zona |
| 2026-12-27 13:06 | SUI-USDT-SWAP | 0.57340 | 0.57560/0.57230 | 0.57340 | — | 0.00478 | -0.0011% | B/compra@0.57170 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-27 13:06 | UNI-USDT-SWAP | 4.6450 | 4.6530/4.5850 | 4.6450 | — | 0.06843 | -0.0060% | B/venda@4.5560 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-27 13:06 | LINK-USDT-SWAP | 7.8810 | 7.8910/7.8500 | 7.8810 | sup 7.7490 (ha 12 candles) | 0.05650 | 0.0051% | — | sem_zona |
| 2026-12-27 14:06 | BTC-USDT-SWAP | 49868.5 | 50037.5/49810.0 | 49917.7 | — | 334.08 | -0.0021% | — | sem_zona |
| 2026-12-27 14:06 | ETH-USDT-SWAP | 1594.5 | 1601.8/1593.2 | 1598.5 | res 1605.0 (ha 5 candles) | 11.89 | 0.0004% | A/compra@1584.3 (2t/2c) | zona_mapeada_setup_A |
| 2026-12-27 14:06 | SOL-USDT-SWAP | 60.58 | 60.96/60.50 | 60.74 | sup 59.63 (ha 3 candles) | 0.43929 | 0.0026% | B/venda@59.85 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-27 14:06 | XRP-USDT-SWAP | 0.80150 | 0.80590/0.80080 | 0.80390 | — | 0.00551 | 0.0011% | B/venda@0.80260 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 14:06 | DOGE-USDT-SWAP | 0.04847 | 0.04877/0.04839 | 0.04863 | sup 0.04768 (ha 3 candles) | 0.00038 | -0.0020% | — | sem_zona |
| 2026-12-27 14:06 | ARB-USDT-SWAP | 0.10315 | 0.10404/0.10282 | 0.10380 | — | 0.00103 | -0.0129% | B/venda@0.10247 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 14:06 | WLD-USDT-SWAP | 0.25280 | 0.25460/0.25210 | 0.25350 | sup 0.24710 (ha 3 candles) | 0.00270 | -0.0305% | — | sem_zona |
| 2026-12-27 14:06 | SUI-USDT-SWAP | 0.57240 | 0.57630/0.57190 | 0.57340 | — | 0.00471 | 0.0005% | — | zona_expirada_setup_B |
| 2026-12-27 14:06 | UNI-USDT-SWAP | 4.5900 | 4.6560/4.5750 | 4.6450 | — | 0.07100 | -0.0046% | B/venda@4.5560 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-27 14:06 | LINK-USDT-SWAP | 7.8490 | 7.9020/7.8420 | 7.8810 | sup 7.7520 (ha 3 candles) | 0.05643 | 0.0060% | — | sem_zona |
| 2026-12-27 15:06 | BTC-USDT-SWAP | 50160.7 | 50440.0/49830.5 | 49917.7 | — | 363.84 | -0.0004% | — | sem_zona |
| 2026-12-27 15:06 | ETH-USDT-SWAP | 1609.4 | 1618.2/1593.4 | 1598.5 | res 1605.0 (ha 6 candles) | 13.14 | 0.0012% | A/compra@1584.3 (2t/3c) | zona_mapeada_setup_A |
| 2026-12-27 15:06 | SOL-USDT-SWAP | 60.97 | 61.19/60.48 | 60.74 | sup 59.63 (ha 4 candles) | 0.45929 | 0.0044% | B/venda@59.85 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-27 15:06 | XRP-USDT-SWAP | 0.80630 | 0.80860/0.79990 | 0.80390 | — | 0.00572 | 0.0003% | — | invalidado_setup_B |
| 2026-12-27 15:06 | DOGE-USDT-SWAP | 0.04904 | 0.04921/0.04844 | 0.04863 | sup 0.04768 (ha 4 candles) | 0.00041 | -0.0025% | B/venda@0.04914 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 15:06 | ARB-USDT-SWAP | 0.10430 | 0.10481/0.10308 | 0.10380 | — | 0.00111 | -0.0155% | B/venda@0.10247 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-27 15:06 | WLD-USDT-SWAP | 0.25590 | 0.25740/0.25280 | 0.25350 | sup 0.24710 (ha 4 candles) | 0.00285 | -0.0304% | — | sem_zona |
| 2026-12-27 15:06 | SUI-USDT-SWAP | 0.57630 | 0.57840/0.57180 | 0.57340 | — | 0.00491 | 0.0009% | B/venda@0.57630 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 15:06 | UNI-USDT-SWAP | 4.6110 | 4.6240/4.5710 | 4.6450 | — | 0.07079 | -0.0049% | — | invalidado_setup_B |
| 2026-12-27 15:06 | LINK-USDT-SWAP | 7.8940 | 7.9200/7.8370 | 7.8810 | sup 7.7520 (ha 4 candles) | 0.05900 | 0.0050% | — | sem_zona |
| 2026-12-27 16:06 | BTC-USDT-SWAP | 50177.5 | 50328.7/50060.2 | 49917.7 | — | 364.56 | 0.0024% | — | sem_zona |
| 2026-12-27 16:06 | ETH-USDT-SWAP | 1607.1 | 1610.8/1603.2 | 1598.5 | res 1605.0 (ha 7 candles) | 13.26 | 0.0028% | A/compra@1584.3 (2t/4c) | zona_mapeada_setup_A |
| 2026-12-27 16:06 | SOL-USDT-SWAP | 61.09 | 61.26/60.85 | 60.74 | sup 59.63 (ha 5 candles) | 0.46857 | 0.0077% | B/venda@59.85 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-27 16:06 | XRP-USDT-SWAP | 0.80570 | 0.80920/0.80420 | 0.80390 | — | 0.00571 | 0.0012% | — | sem_zona |
| 2026-12-27 16:06 | DOGE-USDT-SWAP | 0.04904 | 0.04927/0.04893 | 0.04863 | sup 0.04768 (ha 5 candles) | 0.00042 | -0.0008% | B/venda@0.04914 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-27 16:06 | ARB-USDT-SWAP | 0.10430 | 0.10515/0.10403 | 0.10380 | — | 0.00113 | -0.0181% | B/venda@0.10247 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-27 16:06 | WLD-USDT-SWAP | 0.25490 | 0.25880/0.25430 | 0.25350 | sup 0.24710 (ha 5 candles) | 0.00306 | -0.0252% | — | sem_zona |
| 2026-12-27 16:06 | SUI-USDT-SWAP | 0.57540 | 0.58120/0.57500 | 0.57340 | — | 0.00517 | 0.0012% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 16:06 | UNI-USDT-SWAP | 4.6200 | 4.6550/4.6020 | 4.6450 | — | 0.07093 | -0.0031% | B/venda@4.6150 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 16:06 | LINK-USDT-SWAP | 7.9250 | 7.9480/7.8790 | 7.8810 | sup 7.7520 (ha 5 candles) | 0.06129 | 0.0065% | — | sem_zona |
| 2026-12-27 17:06 | BTC-USDT-SWAP | 50175.6 | 50296.9/50110.0 | 50175.6 | — | 369.39 | 0.0044% | — | sem_zona |
| 2026-12-27 17:06 | ETH-USDT-SWAP | 1606.8 | 1612.0/1606.0 | 1606.8 | res 1605.0 (ha 8 candles) | 13.42 | 0.0048% | A/compra@1584.3 (2t/5c) | zona_mapeada_setup_A |
| 2026-12-27 17:06 | SOL-USDT-SWAP | 61.07 | 61.32/61.03 | 61.07 | sup 59.63 (ha 6 candles) | 0.47286 | 0.0100% | B/venda@59.85 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-27 17:06 | XRP-USDT-SWAP | 0.80610 | 0.80820/0.80490 | 0.80610 | — | 0.00579 | 0.0016% | — | sem_zona |
| 2026-12-27 17:06 | DOGE-USDT-SWAP | 0.04900 | 0.04916/0.04893 | 0.04900 | sup 0.04768 (ha 6 candles) | 0.00042 | -0.0008% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 17:06 | ARB-USDT-SWAP | 0.10403 | 0.10470/0.10403 | 0.10403 | — | 0.00115 | -0.0189% | B/venda@0.10247 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-27 17:06 | WLD-USDT-SWAP | 0.25520 | 0.25650/0.25430 | 0.25520 | sup 0.24710 (ha 6 candles) | 0.00312 | -0.0236% | — | sem_zona |
| 2026-12-27 17:06 | SUI-USDT-SWAP | 0.57480 | 0.57760/0.57370 | 0.57480 | — | 0.00527 | 0.0037% | B/compra@0.57430 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 17:06 | UNI-USDT-SWAP | 4.6440 | 4.6510/4.6180 | 4.6440 | — | 0.06914 | 0.0009% | — | invalidado_setup_B |
| 2026-12-27 17:06 | LINK-USDT-SWAP | 7.9220 | 7.9550/7.9200 | 7.9220 | sup 7.7520 (ha 6 candles) | 0.06200 | 0.0091% | — | sem_zona |
| 2026-12-27 18:06 | BTC-USDT-SWAP | 49746.2 | 50299.4/49658.0 | 50175.6 | — | 404.19 | 0.0049% | B/venda@49577.9 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 18:06 | ETH-USDT-SWAP | 1589.2 | 1609.5/1586.0 | 1606.8 | res 1618.2 (ha 3 candles) | 14.60 | 0.0045% | — | zona_expirada_setup_A |
| 2026-12-27 18:06 | SOL-USDT-SWAP | 60.41 | 61.10/60.28 | 61.07 | sup 59.63 (ha 7 candles) | 0.50714 | 0.0100% | B/venda@59.85 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-27 18:06 | XRP-USDT-SWAP | 0.79880 | 0.80740/0.79680 | 0.80610 | — | 0.00633 | -0.0013% | B/venda@0.79470 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 18:06 | DOGE-USDT-SWAP | 0.04850 | 0.04906/0.04841 | 0.04900 | sup 0.04768 (ha 7 candles) | 0.00045 | -0.0008% | B/venda@0.04848 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 18:06 | ARB-USDT-SWAP | 0.10251 | 0.10405/0.10226 | 0.10403 | — | 0.00120 | -0.0179% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 18:06 | WLD-USDT-SWAP | 0.25110 | 0.25520/0.25030 | 0.25520 | sup 0.24710 (ha 7 candles) | 0.00326 | -0.0243% | — | sem_zona |
| 2026-12-27 18:06 | SUI-USDT-SWAP | 0.56910 | 0.57540/0.56810 | 0.57480 | — | 0.00547 | 0.0051% | — | invalidado_setup_B |
| 2026-12-27 18:06 | UNI-USDT-SWAP | 4.6040 | 4.6480/4.5940 | 4.6440 | — | 0.06879 | 0.0005% | B/venda@4.5560 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 18:06 | LINK-USDT-SWAP | 7.8280 | 7.9230/7.8080 | 7.9220 | sup 7.7520 (ha 7 candles) | 0.06786 | 0.0076% | — | sem_zona |
| 2026-12-27 19:06 | BTC-USDT-SWAP | 49632.6 | 49868.5/49436.3 | 50175.6 | — | 409.00 | 0.0042% | B/venda@49577.9 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-27 19:06 | ETH-USDT-SWAP | 1584.8 | 1592.6/1580.4 | 1606.8 | res 1618.2 (ha 4 candles) | 14.25 | 0.0030% | — | sem_zona |
| 2026-12-27 19:06 | SOL-USDT-SWAP | 60.22 | 60.56/60.10 | 61.07 | sup 59.63 (ha 8 candles) | 0.51286 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-27 19:06 | XRP-USDT-SWAP | 0.79800 | 0.80120/0.79540 | 0.80610 | — | 0.00630 | -0.0021% | — | invalidado_setup_B |
| 2026-12-27 19:06 | DOGE-USDT-SWAP | 0.04841 | 0.04860/0.04819 | 0.04900 | sup 0.04768 (ha 8 candles) | 0.00046 | -0.0002% | B/venda@0.04848 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-27 19:06 | ARB-USDT-SWAP | 0.10187 | 0.10324/0.10158 | 0.10403 | — | 0.00126 | -0.0106% | B/venda@0.10174 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 19:06 | WLD-USDT-SWAP | 0.25080 | 0.25340/0.24960 | 0.25520 | sup 0.24710 (ha 8 candles) | 0.00341 | -0.0240% | — | sem_zona |
| 2026-12-27 19:06 | SUI-USDT-SWAP | 0.56850 | 0.57150/0.56540 | 0.57480 | — | 0.00551 | 0.0037% | B/compra@0.56780 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 19:06 | UNI-USDT-SWAP | 4.5660 | 4.6130/4.5440 | 4.6440 | — | 0.07071 | -0.0010% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 19:06 | LINK-USDT-SWAP | 7.7770 | 7.8430/7.7570 | 7.9220 | sup 7.7520 (ha 8 candles) | 0.07029 | 0.0081% | — | sem_zona |
| 2026-12-27 20:06 | BTC-USDT-SWAP | 49554.6 | 49921.2/49333.0 | 50175.6 | — | 424.83 | 0.0033% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 20:06 | ETH-USDT-SWAP | 1586.4 | 1595.8/1576.2 | 1606.8 | res 1618.2 (ha 5 candles) | 14.65 | 0.0019% | — | sem_zona |
| 2026-12-27 20:06 | SOL-USDT-SWAP | 60.09 | 60.58/59.76 | 61.07 | sup 59.63 (ha 9 candles) | 0.54000 | 0.0099% | — | sem_zona |
| 2026-12-27 20:06 | XRP-USDT-SWAP | 0.79660 | 0.80270/0.79260 | 0.80610 | — | 0.00671 | -0.0018% | B/venda@0.80120 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 20:06 | DOGE-USDT-SWAP | 0.04831 | 0.04874/0.04797 | 0.04900 | sup 0.04768 (ha 9 candles) | 0.00049 | -0.0002% | B/venda@0.04848 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-27 20:06 | ARB-USDT-SWAP | 0.10166 | 0.10262/0.10081 | 0.10403 | — | 0.00129 | -0.0043% | B/venda@0.10174 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-27 20:06 | WLD-USDT-SWAP | 0.25000 | 0.25330/0.24740 | 0.25520 | sup 0.24710 (ha 9 candles) | 0.00361 | -0.0240% | — | sem_zona |
| 2026-12-27 20:06 | SUI-USDT-SWAP | 0.56670 | 0.57250/0.56200 | 0.57480 | — | 0.00584 | 0.0018% | B/compra@0.56780 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-27 20:06 | UNI-USDT-SWAP | 4.5640 | 4.5960/4.5300 | 4.6440 | — | 0.06507 | -0.0029% | B/venda@4.5730 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 20:06 | LINK-USDT-SWAP | 7.7470 | 7.8220/7.6900 | 7.9220 | sup 7.7520 (ha 9 candles) | 0.07421 | 0.0058% | A/venda@7.7520 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-27 21:06 | BTC-USDT-SWAP | 49256.1 | 49636.5/48867.5 | 49256.1 | — | 457.54 | 0.0022% | — | sem_zona |
| 2026-12-27 21:06 | ETH-USDT-SWAP | 1578.0 | 1587.8/1566.3 | 1578.0 | res 1618.2 (ha 6 candles) | 15.41 | 0.0005% | — | sem_zona |
| 2026-12-27 21:06 | SOL-USDT-SWAP | 59.75 | 60.22/59.16 | 59.75 | sup 59.63 (ha 10 candles) | 0.59286 | 0.0063% | — | sem_zona |
| 2026-12-27 21:06 | XRP-USDT-SWAP | 0.78900 | 0.79840/0.78450 | 0.78900 | res 0.80920 (ha 5 candles) | 0.00746 | -0.0012% | B/venda@0.80120 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-27 21:06 | DOGE-USDT-SWAP | 0.04802 | 0.04846/0.04762 | 0.04802 | sup 0.04768 (ha 10 candles) | 0.00053 | 0.0008% | — | zona_expirada_setup_B |
| 2026-12-27 21:06 | ARB-USDT-SWAP | 0.10109 | 0.10206/0.09991 | 0.10109 | — | 0.00139 | 0.0008% | B/venda@0.10174 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-27 21:06 | WLD-USDT-SWAP | 0.24650 | 0.25070/0.24390 | 0.24650 | sup 0.24710 (ha 10 candles) | 0.00399 | -0.0229% | A/venda@0.24710 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-27 21:06 | SUI-USDT-SWAP | 0.56370 | 0.56830/0.55840 | 0.56370 | — | 0.00632 | -0.0027% | — | invalidado_setup_B |
| 2026-12-27 21:06 | UNI-USDT-SWAP | 4.5500 | 4.5730/4.4910 | 4.5500 | — | 0.06721 | -0.0052% | B/venda@4.5730 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-27 21:06 | LINK-USDT-SWAP | 7.6980 | 7.7660/7.6240 | 7.6980 | sup 7.7520 (ha 10 candles) | 0.08186 | 0.0024% | A/venda@7.7520 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-27 22:06 | BTC-USDT-SWAP | 49193.8 | 49276.0/48990.6 | 49256.1 | — | 455.31 | 0.0025% | — | sem_zona |
| 2026-12-27 22:06 | ETH-USDT-SWAP | 1575.7 | 1580.5/1570.9 | 1578.0 | res 1618.2 (ha 7 candles) | 15.61 | -0.0000% | — | sem_zona |
| 2026-12-27 22:06 | SOL-USDT-SWAP | 59.74 | 59.78/59.44 | 59.75 | sup 59.63 (ha 11 candles) | 0.59500 | 0.0030% | — | sem_zona |
| 2026-12-27 22:06 | XRP-USDT-SWAP | 0.78930 | 0.79010/0.78520 | 0.78900 | res 0.80920 (ha 6 candles) | 0.00754 | -0.0017% | B/venda@0.80120 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-27 22:06 | DOGE-USDT-SWAP | 0.04810 | 0.04816/0.04792 | 0.04802 | sup 0.04768 (ha 11 candles) | 0.00053 | 0.0018% | B/venda@0.04799 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 22:06 | ARB-USDT-SWAP | 0.10045 | 0.10112/0.10005 | 0.10109 | — | 0.00142 | 0.0055% | B/venda@0.10174 (2t/1c) | zona_mapeada_setup_B |
| 2026-12-27 22:06 | WLD-USDT-SWAP | 0.24560 | 0.24690/0.24360 | 0.24650 | sup 0.24710 (ha 11 candles) | 0.00408 | -0.0196% | A/venda@0.24710 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-27 22:06 | SUI-USDT-SWAP | 0.56330 | 0.56480/0.56090 | 0.56370 | — | 0.00638 | -0.0035% | — | sem_zona |
| 2026-12-27 22:06 | UNI-USDT-SWAP | 4.5650 | 4.5760/4.5220 | 4.5500 | — | 0.06729 | -0.0056% | B/venda@4.5730 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-27 22:06 | LINK-USDT-SWAP | 7.6850 | 7.6970/7.6420 | 7.6980 | sup 7.7520 (ha 11 candles) | 0.08350 | 0.0008% | A/venda@7.7520 (1t/1c) | zona_mapeada_setup_A |
| 2026-12-27 23:06 | BTC-USDT-SWAP | 48789.8 | 49420.0/48714.4 | 49256.1 | — | 468.86 | 0.0036% | B/venda@48733.5 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-27 23:06 | ETH-USDT-SWAP | 1564.6 | 1583.6/1560.8 | 1578.0 | res 1618.2 (ha 8 candles) | 16.06 | -0.0001% | — | sem_zona |
| 2026-12-27 23:06 | SOL-USDT-SWAP | 59.38 | 60.08/59.21 | 59.75 | sup 59.63 (ha 12 candles) | 0.61571 | 0.0005% | A/venda@59.63 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-27 23:06 | XRP-USDT-SWAP | 0.78370 | 0.79260/0.78120 | 0.78900 | res 0.80920 (ha 7 candles) | 0.00788 | -0.0005% | B/venda@0.80120 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-27 23:06 | DOGE-USDT-SWAP | 0.04787 | 0.04840/0.04772 | 0.04802 | sup 0.04768 (ha 12 candles) | 0.00055 | 0.0016% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 23:06 | ARB-USDT-SWAP | 0.09999 | 0.10096/0.09958 | 0.10109 | — | 0.00145 | 0.0075% | B/venda@0.10174 (2t/2c) | zona_mapeada_setup_B |
| 2026-12-27 23:06 | WLD-USDT-SWAP | 0.24490 | 0.24680/0.24320 | 0.24650 | sup 0.24710 (ha 12 candles) | 0.00419 | -0.0138% | A/venda@0.24710 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-27 23:06 | SUI-USDT-SWAP | 0.56130 | 0.56700/0.55940 | 0.56370 | — | 0.00657 | -0.0005% | — | sem_zona |
| 2026-12-27 23:06 | UNI-USDT-SWAP | 4.5330 | 4.5890/4.5130 | 4.5500 | — | 0.06979 | -0.0070% | — | descartado_rr_baixo_setup_B |
| 2026-12-27 23:06 | LINK-USDT-SWAP | 7.6520 | 7.7260/7.6260 | 7.6980 | sup 7.7520 (ha 12 candles) | 0.08643 | -0.0015% | A/venda@7.7520 (1t/2c) | zona_mapeada_setup_A |
| 2026-12-28 00:06 | BTC-USDT-SWAP | 48501.1 | 48842.6/48430.0 | 49256.1 | — | 471.76 | 0.0061% | — | descartado_rr_baixo_setup_B |
| 2026-12-28 00:06 | ETH-USDT-SWAP | 1558.6 | 1567.2/1555.1 | 1578.0 | res 1618.2 (ha 9 candles) | 16.21 | 0.0020% | B/compra@1550.2 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 00:06 | SOL-USDT-SWAP | 59.08 | 59.54/59.03 | 59.75 | sup 59.63 (ha 13 candles) | 0.62714 | -0.0008% | — | descartado_rr_baixo_setup_A |
| 2026-12-28 00:06 | XRP-USDT-SWAP | 0.77950 | 0.78540/0.77940 | 0.78900 | res 0.80920 (ha 8 candles) | 0.00795 | 0.0014% | B/venda@0.80120 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-28 00:06 | DOGE-USDT-SWAP | 0.04754 | 0.04794/0.04742 | 0.04802 | sup 0.04768 (ha 13 candles) | 0.00056 | 0.0051% | A/venda@0.04768 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-28 00:06 | ARB-USDT-SWAP | 0.09923 | 0.10031/0.09902 | 0.10109 | — | 0.00148 | 0.0076% | B/venda@0.10174 (2t/3c) | zona_mapeada_setup_B |
| 2026-12-28 00:06 | WLD-USDT-SWAP | 0.24410 | 0.24730/0.24370 | 0.24650 | sup 0.24710 (ha 13 candles) | 0.00432 | -0.0083% | — | descartado_rr_baixo_setup_A |
| 2026-12-28 00:06 | SUI-USDT-SWAP | 0.55800 | 0.56410/0.55710 | 0.56370 | — | 0.00677 | 0.0045% | B/venda@0.55470 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 00:06 | UNI-USDT-SWAP | 4.4920 | 4.5480/4.4860 | 4.5500 | — | 0.07050 | -0.0072% | — | sem_zona |
| 2026-12-28 00:06 | LINK-USDT-SWAP | 7.6380 | 7.6770/7.6320 | 7.6980 | sup 7.6240 (ha 3 candles) | 0.08629 | 0.0014% | A/venda@7.7520 (1t/3c) | zona_mapeada_setup_A |
| 2026-12-28 01:06 | BTC-USDT-SWAP | 48578.3 | 48622.9/48400.0 | 48578.3 | — | 441.07 | 0.0082% | B/venda@48287.9 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 01:06 | ETH-USDT-SWAP | 1564.2 | 1565.7/1555.1 | 1564.2 | res 1618.2 (ha 10 candles) | 14.76 | 0.0054% | B/compra@1550.2 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-28 01:06 | SOL-USDT-SWAP | 59.34 | 59.42/58.94 | 59.34 | sup 59.63 (ha 14 candles) | 0.59571 | -0.0016% | — | sem_zona |
| 2026-12-28 01:06 | XRP-USDT-SWAP | 0.78220 | 0.78340/0.77810 | 0.78220 | res 0.80920 (ha 9 candles) | 0.00731 | 0.0026% | B/venda@0.80120 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-28 01:06 | DOGE-USDT-SWAP | 0.04771 | 0.04778/0.04738 | 0.04771 | sup 0.04768 (ha 14 candles) | 0.00050 | 0.0070% | A/venda@0.04768 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-28 01:06 | ARB-USDT-SWAP | 0.09940 | 0.09945/0.09863 | 0.09940 | — | 0.00134 | 0.0079% | B/venda@0.10174 (2t/4c) | zona_mapeada_setup_B |
| 2026-12-28 01:06 | WLD-USDT-SWAP | 0.24520 | 0.24540/0.24330 | 0.24520 | sup 0.24710 (ha 14 candles) | 0.00383 | -0.0042% | — | sem_zona |
| 2026-12-28 01:06 | SUI-USDT-SWAP | 0.56110 | 0.56150/0.55720 | 0.56110 | — | 0.00627 | 0.0084% | B/venda@0.55470 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-28 01:06 | UNI-USDT-SWAP | 4.5340 | 4.5380/4.4810 | 4.5340 | — | 0.06214 | -0.0084% | B/venda@4.5560 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 01:06 | LINK-USDT-SWAP | 7.6460 | 7.6530/7.6120 | 7.6460 | sup 7.6240 (ha 4 candles) | 0.07921 | 0.0053% | A/venda@7.7520 (1t/4c) | zona_mapeada_setup_A |
| 2026-12-28 02:06 | BTC-USDT-SWAP | 48322.2 | 48590.2/48220.0 | 48578.3 | — | 424.78 | 0.0082% | — | descartado_rr_baixo_setup_B |
| 2026-12-28 02:06 | ETH-USDT-SWAP | 1557.9 | 1564.2/1551.5 | 1564.2 | res 1618.2 (ha 11 candles) | 14.35 | 0.0077% | B/compra@1550.2 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-28 02:06 | SOL-USDT-SWAP | 59.21 | 59.36/58.84 | 59.34 | sup 59.63 (ha 15 candles) | 0.58286 | -0.0008% | — | sem_zona |
| 2026-12-28 02:06 | XRP-USDT-SWAP | 0.77930 | 0.78230/0.77680 | 0.78220 | res 0.80920 (ha 10 candles) | 0.00713 | 0.0031% | B/venda@0.80120 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-28 02:06 | DOGE-USDT-SWAP | 0.04750 | 0.04771/0.04726 | 0.04771 | sup 0.04768 (ha 15 candles) | 0.00050 | 0.0100% | A/venda@0.04768 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-28 02:06 | ARB-USDT-SWAP | 0.09854 | 0.09943/0.09828 | 0.09940 | — | 0.00132 | 0.0075% | B/venda@0.10174 (2t/5c) | zona_mapeada_setup_B |
| 2026-12-28 02:06 | WLD-USDT-SWAP | 0.24460 | 0.24570/0.24320 | 0.24520 | sup 0.24320 (ha 3 candles) | 0.00379 | 0.0005% | — | sem_zona |
| 2026-12-28 02:06 | SUI-USDT-SWAP | 0.55800 | 0.56100/0.55370 | 0.56110 | — | 0.00631 | 0.0100% | — | invalidado_setup_B |
| 2026-12-28 02:06 | UNI-USDT-SWAP | 4.5330 | 4.5450/4.5120 | 4.5340 | — | 0.06007 | -0.0081% | B/venda@4.5560 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-28 02:06 | LINK-USDT-SWAP | 7.6040 | 7.6460/7.5660 | 7.6460 | sup 7.6240 (ha 5 candles) | 0.07750 | 0.0071% | A/venda@7.7520 (1t/5c) | zona_mapeada_setup_A |
| 2026-12-28 03:06 | BTC-USDT-SWAP | 48397.0 | 48429.9/48210.0 | 48578.3 | — | 424.27 | 0.0082% | B/compra@48610.8 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 03:06 | ETH-USDT-SWAP | 1556.6 | 1559.0/1550.7 | 1564.2 | res 1618.2 (ha 12 candles) | 14.28 | 0.0084% | B/compra@1550.2 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-28 03:06 | SOL-USDT-SWAP | 59.11 | 59.25/59.01 | 59.34 | sup 59.63 (ha 16 candles) | 0.57071 | -0.0016% | B/venda@58.69 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 03:06 | XRP-USDT-SWAP | 0.77970 | 0.78040/0.77790 | 0.78220 | res 0.80920 (ha 11 candles) | 0.00701 | 0.0046% | B/venda@0.80120 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-28 03:06 | DOGE-USDT-SWAP | 0.04761 | 0.04766/0.04744 | 0.04771 | sup 0.04768 (ha 16 candles) | 0.00049 | 0.0100% | — | zona_expirada_setup_A |
| 2026-12-28 03:06 | ARB-USDT-SWAP | 0.09861 | 0.09924/0.09834 | 0.09940 | — | 0.00134 | 0.0035% | B/venda@0.10174 (2t/6c) | zona_mapeada_setup_B |
| 2026-12-28 03:06 | WLD-USDT-SWAP | 0.24530 | 0.24570/0.24380 | 0.24520 | sup 0.24320 (ha 4 candles) | 0.00373 | 0.0050% | — | sem_zona |
| 2026-12-28 03:06 | SUI-USDT-SWAP | 0.55710 | 0.55910/0.55590 | 0.56110 | — | 0.00631 | 0.0076% | B/compra@0.55570 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 03:06 | UNI-USDT-SWAP | 4.5020 | 4.5410/4.4930 | 4.5340 | — | 0.05864 | -0.0084% | — | descartado_rr_baixo_setup_B |
| 2026-12-28 03:06 | LINK-USDT-SWAP | 7.6140 | 7.6180/7.5850 | 7.6460 | sup 7.6240 (ha 6 candles) | 0.07693 | 0.0059% | A/venda@7.7520 (1t/6c) | zona_mapeada_setup_A |
| 2026-12-28 04:06 | BTC-USDT-SWAP | 48370.8 | 48447.2/48089.6 | 48578.3 | — | 433.56 | 0.0054% | B/compra@48610.8 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-28 04:06 | ETH-USDT-SWAP | 1548.8 | 1558.4/1541.0 | 1564.2 | res 1618.2 (ha 13 candles) | 14.91 | 0.0076% | — | zona_expirada_setup_B |
| 2026-12-28 04:06 | SOL-USDT-SWAP | 58.93 | 59.20/58.74 | 59.34 | sup 59.63 (ha 17 candles) | 0.57071 | -0.0014% | — | invalidado_setup_B |
| 2026-12-28 04:06 | XRP-USDT-SWAP | 0.77770 | 0.78060/0.77520 | 0.78220 | res 0.80920 (ha 12 candles) | 0.00703 | 0.0053% | — | zona_expirada_setup_B |
| 2026-12-28 04:06 | DOGE-USDT-SWAP | 0.04765 | 0.04776/0.04746 | 0.04771 | sup 0.04768 (ha 17 candles) | 0.00049 | 0.0100% | B/venda@0.04799 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 04:06 | ARB-USDT-SWAP | 0.09759 | 0.09863/0.09738 | 0.09940 | — | 0.00134 | 0.0006% | B/venda@0.10174 (2t/7c) | zona_mapeada_setup_B |
| 2026-12-28 04:06 | WLD-USDT-SWAP | 0.24430 | 0.24660/0.24390 | 0.24520 | sup 0.24320 (ha 5 candles) | 0.00374 | 0.0066% | — | sem_zona |
| 2026-12-28 04:06 | SUI-USDT-SWAP | 0.55380 | 0.55770/0.55100 | 0.56110 | — | 0.00647 | 0.0056% | — | invalidado_setup_B |
| 2026-12-28 04:06 | UNI-USDT-SWAP | 4.4400 | 4.5090/4.4190 | 4.5340 | — | 0.05929 | -0.0074% | B/compra@4.4070 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 04:06 | LINK-USDT-SWAP | 7.5550 | 7.6230/7.5390 | 7.6460 | sup 7.6240 (ha 7 candles) | 0.07864 | 0.0033% | A/venda@7.7520 (1t/7c) | zona_mapeada_setup_A |
| 2026-12-28 05:06 | BTC-USDT-SWAP | 47980.8 | 48476.0/47650.0 | 47980.8 | res 50440.0 (ha 14 candles) | 449.03 | 0.0032% | B/compra@48610.8 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-28 05:06 | ETH-USDT-SWAP | 1530.0 | 1551.1/1520.7 | 1530.0 | — | 15.30 | 0.0045% | B/compra@1525.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 05:06 | SOL-USDT-SWAP | 58.44 | 59.06/58.00 | 58.44 | — | 0.59571 | -0.0022% | B/venda@58.31 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 05:06 | XRP-USDT-SWAP | 0.76740 | 0.77910/0.76320 | 0.76740 | res 0.80920 (ha 13 candles) | 0.00754 | 0.0040% | — | sem_zona |
| 2026-12-28 05:06 | DOGE-USDT-SWAP | 0.04702 | 0.04772/0.04666 | 0.04702 | sup 0.04768 (ha 18 candles) | 0.00051 | 0.0100% | B/venda@0.04799 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-28 05:06 | ARB-USDT-SWAP | 0.09604 | 0.09772/0.09556 | 0.09604 | — | 0.00137 | -0.0001% | — | zona_expirada_setup_B |
| 2026-12-28 05:06 | WLD-USDT-SWAP | 0.24130 | 0.24500/0.23860 | 0.24130 | sup 0.24320 (ha 6 candles) | 0.00387 | 0.0091% | A/venda@0.24320 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-28 05:06 | SUI-USDT-SWAP | 0.54630 | 0.55460/0.54250 | 0.54630 | sup 0.56560 (ha 18 candles) | 0.00686 | 0.0019% | A/venda@0.56560 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-28 05:06 | UNI-USDT-SWAP | 4.3970 | 4.4460/4.3650 | 4.3970 | — | 0.06129 | -0.0038% | B/compra@4.4070 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-28 05:06 | LINK-USDT-SWAP | 7.4590 | 7.5660/7.4220 | 7.4590 | — | 0.08300 | 0.0033% | — | zona_expirada_setup_A |
| 2026-12-28 06:06 | BTC-USDT-SWAP | 48194.8 | 48352.8/47891.6 | 47980.8 | res 50440.0 (ha 15 candles) | 462.79 | 0.0021% | B/compra@48610.8 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-28 06:06 | ETH-USDT-SWAP | 1533.2 | 1538.3/1526.5 | 1530.0 | — | 15.60 | 0.0001% | B/compra@1525.0 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-28 06:06 | SOL-USDT-SWAP | 58.60 | 58.79/58.32 | 58.44 | — | 0.60000 | -0.0038% | — | invalidado_setup_B |
| 2026-12-28 06:06 | XRP-USDT-SWAP | 0.76850 | 0.77100/0.76510 | 0.76740 | res 0.80920 (ha 14 candles) | 0.00761 | 0.0020% | B/compra@0.77370 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 06:06 | DOGE-USDT-SWAP | 0.04684 | 0.04705/0.04669 | 0.04702 | sup 0.04768 (ha 19 candles) | 0.00051 | 0.0100% | B/venda@0.04799 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-28 06:06 | ARB-USDT-SWAP | 0.09591 | 0.09617/0.09540 | 0.09604 | — | 0.00135 | -0.0048% | B/compra@0.09591 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 06:06 | WLD-USDT-SWAP | 0.24060 | 0.24140/0.23930 | 0.24130 | sup 0.24320 (ha 7 candles) | 0.00370 | 0.0100% | A/venda@0.24320 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-28 06:06 | SUI-USDT-SWAP | 0.54720 | 0.54940/0.54410 | 0.54630 | sup 0.56560 (ha 19 candles) | 0.00680 | -0.0030% | A/venda@0.56560 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-28 06:06 | UNI-USDT-SWAP | 4.4090 | 4.4340/4.3740 | 4.3970 | — | 0.06179 | -0.0035% | B/compra@4.4070 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-28 06:06 | LINK-USDT-SWAP | 7.4680 | 7.4980/7.4440 | 7.4590 | — | 0.08193 | 0.0025% | B/compra@7.5280 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 07:06 | BTC-USDT-SWAP | 48308.1 | 48412.9/48129.4 | 47980.8 | res 50440.0 (ha 16 candles) | 469.69 | 0.0008% | B/compra@48610.8 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-28 07:06 | ETH-USDT-SWAP | 1535.5 | 1537.9/1531.7 | 1530.0 | — | 15.62 | -0.0038% | B/compra@1525.0 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-28 07:06 | SOL-USDT-SWAP | 58.69 | 58.89/58.55 | 58.44 | — | 0.60357 | -0.0057% | B/venda@58.64 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 07:06 | XRP-USDT-SWAP | 0.76940 | 0.77090/0.76680 | 0.76740 | res 0.80920 (ha 15 candles) | 0.00766 | 0.0012% | B/compra@0.77370 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-28 07:06 | DOGE-USDT-SWAP | 0.04702 | 0.04712/0.04682 | 0.04702 | sup 0.04768 (ha 20 candles) | 0.00051 | 0.0100% | B/venda@0.04799 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-28 07:06 | ARB-USDT-SWAP | 0.09581 | 0.09657/0.09562 | 0.09604 | — | 0.00137 | -0.0121% | B/compra@0.09591 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-28 07:06 | WLD-USDT-SWAP | 0.23910 | 0.24210/0.23900 | 0.24130 | sup 0.24320 (ha 8 candles) | 0.00376 | 0.0100% | A/venda@0.24320 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-28 07:06 | SUI-USDT-SWAP | 0.54720 | 0.55000/0.54590 | 0.54630 | sup 0.56560 (ha 20 candles) | 0.00681 | -0.0057% | A/venda@0.56560 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-28 07:06 | UNI-USDT-SWAP | 4.4060 | 4.4410/4.4020 | 4.3970 | — | 0.06221 | -0.0041% | — | zona_expirada_setup_B |
| 2026-12-28 07:06 | LINK-USDT-SWAP | 7.4690 | 7.5050/7.4560 | 7.4590 | — | 0.08293 | 0.0032% | B/compra@7.5280 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-28 08:06 | BTC-USDT-SWAP | 48177.6 | 48343.2/48120.0 | 47980.8 | res 50440.0 (ha 17 candles) | 439.82 | -0.0006% | B/compra@48610.8 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-28 08:06 | ETH-USDT-SWAP | 1533.8 | 1536.8/1530.9 | 1530.0 | — | 14.37 | -0.0057% | B/compra@1525.0 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-28 08:06 | SOL-USDT-SWAP | 58.55 | 58.76/58.43 | 58.44 | — | 0.56857 | -0.0069% | — | descartado_rr_baixo_setup_B |
| 2026-12-28 08:06 | XRP-USDT-SWAP | 0.76720 | 0.76990/0.76630 | 0.76740 | res 0.80920 (ha 16 candles) | 0.00716 | 0.0007% | B/compra@0.77370 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-28 08:06 | DOGE-USDT-SWAP | 0.04701 | 0.04720/0.04697 | 0.04702 | sup 0.04666 (ha 3 candles) | 0.00048 | 0.0100% | B/venda@0.04799 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-28 08:06 | ARB-USDT-SWAP | 0.09598 | 0.09608/0.09534 | 0.09604 | — | 0.00129 | -0.0151% | — | confirmado_calibracao_setup_B |
| 2026-12-28 08:06 | WLD-USDT-SWAP | 0.23890 | 0.23950/0.23810 | 0.24130 | sup 0.24320 (ha 9 candles) | 0.00351 | 0.0100% | A/venda@0.24320 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-28 08:06 | SUI-USDT-SWAP | 0.54650 | 0.54790/0.54470 | 0.54630 | sup 0.54250 (ha 3 candles) | 0.00652 | -0.0063% | A/venda@0.56560 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-28 08:06 | UNI-USDT-SWAP | 4.4080 | 4.4210/4.3850 | 4.3970 | — | 0.06093 | -0.0021% | — | sem_zona |
| 2026-12-28 08:06 | LINK-USDT-SWAP | 7.4570 | 7.4800/7.4390 | 7.4590 | — | 0.07764 | 0.0037% | B/compra@7.5280 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-28 09:06 | BTC-USDT-SWAP | 48127.4 | 48440.0/48060.8 | 48127.4 | res 50440.0 (ha 18 candles) | 436.04 | -0.0009% | B/compra@48610.8 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-28 09:06 | ETH-USDT-SWAP | 1528.0 | 1542.7/1527.1 | 1528.0 | — | 14.61 | -0.0058% | B/compra@1525.0 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-28 09:06 | SOL-USDT-SWAP | 58.51 | 58.87/58.45 | 58.51 | — | 0.56571 | -0.0078% | B/venda@58.31 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 09:06 | XRP-USDT-SWAP | 0.76480 | 0.77110/0.76350 | 0.76480 | res 0.80920 (ha 17 candles) | 0.00729 | 0.0011% | B/compra@0.77370 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-28 09:06 | DOGE-USDT-SWAP | 0.04692 | 0.04726/0.04691 | 0.04692 | sup 0.04666 (ha 4 candles) | 0.00048 | 0.0100% | B/venda@0.04799 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-28 09:06 | ARB-USDT-SWAP | 0.09534 | 0.09639/0.09510 | 0.09534 | — | 0.00127 | -0.0137% | — | sem_zona |
| 2026-12-28 09:06 | WLD-USDT-SWAP | 0.24050 | 0.24130/0.23820 | 0.24050 | sup 0.24320 (ha 10 candles) | 0.00346 | 0.0070% | A/venda@0.24320 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-28 09:06 | SUI-USDT-SWAP | 0.54590 | 0.54950/0.54480 | 0.54590 | sup 0.54250 (ha 4 candles) | 0.00642 | -0.0032% | A/venda@0.56560 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-28 09:06 | UNI-USDT-SWAP | 4.3980 | 4.4430/4.3920 | 4.3980 | — | 0.05964 | 0.0017% | — | sem_zona |
| 2026-12-28 09:06 | LINK-USDT-SWAP | 7.4580 | 7.4920/7.4430 | 7.4580 | — | 0.07500 | 0.0049% | B/compra@7.5280 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-28 10:06 | BTC-USDT-SWAP | 48299.8 | 48349.9/48083.6 | 48127.4 | res 50440.0 (ha 19 candles) | 413.04 | -0.0010% | B/compra@48610.8 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-28 10:06 | ETH-USDT-SWAP | 1534.5 | 1536.5/1527.3 | 1528.0 | — | 13.87 | -0.0053% | — | descartado_rr_baixo_setup_B |
| 2026-12-28 10:06 | SOL-USDT-SWAP | 58.79 | 58.84/58.45 | 58.51 | — | 0.53500 | -0.0083% | — | invalidado_setup_B |
| 2026-12-28 10:06 | XRP-USDT-SWAP | 0.76580 | 0.76650/0.76180 | 0.76480 | res 0.80920 (ha 18 candles) | 0.00691 | 0.0018% | B/compra@0.77370 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-28 10:06 | DOGE-USDT-SWAP | 0.04712 | 0.04715/0.04687 | 0.04692 | sup 0.04666 (ha 5 candles) | 0.00045 | 0.0100% | B/venda@0.04799 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-28 10:06 | ARB-USDT-SWAP | 0.09572 | 0.09624/0.09516 | 0.09534 | — | 0.00121 | -0.0150% | — | sem_zona |
| 2026-12-28 10:06 | WLD-USDT-SWAP | 0.24020 | 0.24140/0.23980 | 0.24050 | sup 0.24320 (ha 11 candles) | 0.00316 | 0.0026% | A/venda@0.24320 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-28 10:06 | SUI-USDT-SWAP | 0.54910 | 0.54970/0.54530 | 0.54590 | sup 0.54250 (ha 5 candles) | 0.00599 | -0.0011% | A/venda@0.56560 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-28 10:06 | UNI-USDT-SWAP | 4.4410 | 4.4440/4.3950 | 4.3980 | — | 0.05843 | 0.0049% | — | sem_zona |
| 2026-12-28 10:06 | LINK-USDT-SWAP | 7.4510 | 7.4800/7.4420 | 7.4580 | — | 0.06829 | 0.0029% | B/compra@7.5280 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-28 11:06 | BTC-USDT-SWAP | 48602.8 | 48949.9/48260.8 | 48127.4 | res 50440.0 (ha 20 candles) | 407.34 | 0.0003% | B/compra@48610.8 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-28 11:06 | ETH-USDT-SWAP | 1542.7 | 1553.2/1534.1 | 1528.0 | — | 13.69 | -0.0039% | B/compra@1550.2 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 11:06 | SOL-USDT-SWAP | 59.06 | 59.40/58.72 | 58.51 | — | 0.50786 | -0.0086% | B/venda@58.69 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 11:06 | XRP-USDT-SWAP | 0.76610 | 0.77090/0.76440 | 0.76480 | res 0.80920 (ha 19 candles) | 0.00638 | 0.0011% | B/compra@0.77370 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-28 11:06 | DOGE-USDT-SWAP | 0.04714 | 0.04747/0.04709 | 0.04692 | sup 0.04666 (ha 6 candles) | 0.00041 | 0.0076% | B/venda@0.04799 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-28 11:06 | ARB-USDT-SWAP | 0.09562 | 0.09656/0.09520 | 0.09534 | — | 0.00116 | -0.0171% | — | sem_zona |
| 2026-12-28 11:06 | WLD-USDT-SWAP | 0.24130 | 0.24290/0.23930 | 0.24050 | sup 0.23810 (ha 3 candles) | 0.00293 | -0.0015% | A/venda@0.24320 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-28 11:06 | SUI-USDT-SWAP | 0.54930 | 0.55270/0.54680 | 0.54590 | sup 0.54250 (ha 6 candles) | 0.00570 | -0.0028% | A/venda@0.56560 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-28 11:06 | UNI-USDT-SWAP | 4.4610 | 4.5010/4.4280 | 4.3980 | — | 0.05779 | 0.0079% | — | sem_zona |
| 2026-12-28 11:06 | LINK-USDT-SWAP | 7.4760 | 7.5240/7.4340 | 7.4580 | — | 0.06457 | 0.0008% | — | invalidado_setup_B |
| 2026-12-28 12:06 | BTC-USDT-SWAP | 48511.1 | 48648.7/48272.9 | 48127.4 | res 50440.0 (ha 21 candles) | 413.79 | 0.0023% | B/compra@48610.8 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-28 12:06 | ETH-USDT-SWAP | 1539.1 | 1544.5/1531.4 | 1528.0 | — | 13.94 | -0.0004% | B/compra@1550.2 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-28 12:06 | SOL-USDT-SWAP | 58.97 | 59.15/58.64 | 58.51 | — | 0.52000 | -0.0069% | — | invalidado_setup_B |
| 2026-12-28 12:06 | XRP-USDT-SWAP | 0.76400 | 0.76680/0.76060 | 0.76480 | res 0.77110 (ha 3 candles) | 0.00647 | 0.0008% | B/compra@0.77370 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-28 12:06 | DOGE-USDT-SWAP | 0.04715 | 0.04723/0.04686 | 0.04692 | sup 0.04666 (ha 7 candles) | 0.00042 | 0.0062% | — | zona_expirada_setup_B |
| 2026-12-28 12:06 | ARB-USDT-SWAP | 0.09604 | 0.09641/0.09533 | 0.09534 | — | 0.00116 | -0.0222% | B/compra@0.09664 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 12:06 | WLD-USDT-SWAP | 0.24240 | 0.24400/0.24080 | 0.24050 | sup 0.23810 (ha 4 candles) | 0.00292 | -0.0061% | A/venda@0.24320 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-28 12:06 | SUI-USDT-SWAP | 0.54840 | 0.55110/0.54620 | 0.54590 | sup 0.54250 (ha 7 candles) | 0.00577 | -0.0051% | A/venda@0.56560 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-28 12:06 | UNI-USDT-SWAP | 4.4590 | 4.4860/4.4350 | 4.3980 | — | 0.05757 | 0.0100% | — | sem_zona |
| 2026-12-28 12:06 | LINK-USDT-SWAP | 7.4610 | 7.5000/7.4310 | 7.4580 | — | 0.06550 | -0.0002% | B/compra@7.4740 (0t/0c) | zona_mapeada_setup_B |
