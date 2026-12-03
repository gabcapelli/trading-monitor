# Log de Monitoramento Automatico -- Multi-Par (script gratuito, GitHub Actions)

> Gerado por script Python sem LLM (ver monitor/fetch_and_check.py). Fonte: OKX. Cobre os pares em PAIRS (configuracao no topo do script) -- BTC-USDT-SWAP e os demais adicionados na expansao de 07/09/2026. Leitura e MECANICA (regras objetivas da secao 4 do plano), sem a prosa qualitativa que o Claude gerava -- cole este log numa conversa do Claude se quiser a leitura interpretativa.

| Data/Hora (BRT) | Par | Close 1h | High/Low 1h | Close 4h | Swing 1h ref | ATR 1h | Funding | Zona ativa | Status checklist |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-01 00:06 | BTC-USDT-SWAP | 60203.1 | 60525.0/59318.6 | 59581.4 | sup 57831.3 (ha 6 candles) | 632.71 | 0.0012% | — | sem_zona |
| 2026-12-01 00:06 | ETH-USDT-SWAP | 1688.9 | 1703.9/1656.6 | 1664.8 | sup 1616.8 (ha 6 candles) | 20.42 | 0.0021% | — | sem_zona |
| 2026-12-01 00:06 | SOL-USDT-SWAP | 73.61 | 74.06/72.06 | 72.51 | sup 70.16 (ha 6 candles) | 0.85500 | 0.0061% | B/venda@73.89 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 00:06 | XRP-USDT-SWAP | 0.95270 | 0.95730/0.93740 | 0.94250 | sup 0.92150 (ha 6 candles) | 0.00959 | 0.0100% | — | sem_zona |
| 2026-12-01 00:06 | DOGE-USDT-SWAP | 0.06034 | 0.06080/0.05911 | 0.05929 | sup 0.05710 (ha 11 candles) | 0.00076 | 0.0070% | B/venda@0.06022 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 00:06 | ARB-USDT-SWAP | 0.11681 | 0.11813/0.11404 | 0.11502 | — | 0.00190 | 0.0086% | B/compra@0.11198 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-01 00:06 | WLD-USDT-SWAP | 0.25070 | 0.25260/0.24400 | 0.24670 | sup 0.23850 (ha 6 candles) | 0.00366 | 0.0001% | — | sem_zona |
| 2026-12-01 00:06 | SUI-USDT-SWAP | 0.67870 | 0.68480/0.66330 | 0.67010 | sup 0.64400 (ha 6 candles) | 0.00898 | 0.0079% | B/venda@0.68400 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 00:06 | UNI-USDT-SWAP | 4.8850 | 4.9400/4.7570 | 4.8270 | sup 4.5940 (ha 6 candles) | 0.08200 | 0.0100% | B/venda@4.9300 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 00:06 | LINK-USDT-SWAP | 9.3470 | 9.4070/9.1520 | 9.2050 | sup 8.9780 (ha 7 candles) | 0.10636 | 0.0010% | — | invalidado_setup_B |
| 2026-12-01 01:06 | BTC-USDT-SWAP | 60535.4 | 60596.7/60177.8 | 60535.4 | sup 57831.3 (ha 7 candles) | 618.56 | 0.0028% | B/venda@60970.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 01:06 | ETH-USDT-SWAP | 1705.2 | 1708.7/1687.7 | 1705.2 | sup 1616.8 (ha 7 candles) | 20.04 | 0.0021% | B/venda@1716.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 01:06 | SOL-USDT-SWAP | 73.89 | 73.99/73.52 | 73.89 | — | 0.81929 | 0.0064% | B/venda@73.89 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 01:06 | XRP-USDT-SWAP | 0.95660 | 0.95870/0.95250 | 0.95660 | sup 0.92150 (ha 7 candles) | 0.00919 | 0.0100% | B/venda@0.96340 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 01:06 | DOGE-USDT-SWAP | 0.06038 | 0.06060/0.06003 | 0.06038 | sup 0.05710 (ha 12 candles) | 0.00077 | 0.0066% | B/venda@0.06022 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 01:06 | ARB-USDT-SWAP | 0.11842 | 0.11920/0.11645 | 0.11842 | sup 0.10592 (ha 12 candles) | 0.00202 | 0.0089% | B/compra@0.11198 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-01 01:06 | WLD-USDT-SWAP | 0.25180 | 0.25280/0.25020 | 0.25180 | — | 0.00359 | -0.0027% | — | sem_zona |
| 2026-12-01 01:06 | SUI-USDT-SWAP | 0.68530 | 0.68730/0.67860 | 0.68530 | — | 0.00898 | 0.0067% | B/venda@0.68400 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 01:06 | UNI-USDT-SWAP | 4.9830 | 5.0130/4.8840 | 4.9830 | — | 0.08614 | 0.0100% | — | invalidado_setup_B |
| 2026-12-01 01:06 | LINK-USDT-SWAP | 9.4000 | 9.4530/9.3390 | 9.4000 | — | 0.10886 | -0.0027% | B/venda@9.4030 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 02:06 | BTC-USDT-SWAP | 60519.9 | 60634.2/60266.8 | 60535.4 | sup 57831.3 (ha 8 candles) | 579.88 | 0.0043% | B/venda@60970.0 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-01 02:06 | ETH-USDT-SWAP | 1699.3 | 1706.4/1692.8 | 1705.2 | sup 1616.8 (ha 8 candles) | 18.78 | 0.0016% | B/venda@1716.0 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-01 02:06 | SOL-USDT-SWAP | 73.48 | 73.92/73.42 | 73.89 | — | 0.78357 | 0.0071% | — | confirmado_calibracao_setup_B |
| 2026-12-01 02:06 | XRP-USDT-SWAP | 0.95140 | 0.95700/0.95020 | 0.95660 | sup 0.92150 (ha 8 candles) | 0.00882 | 0.0100% | B/venda@0.96340 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-01 02:06 | DOGE-USDT-SWAP | 0.05994 | 0.06046/0.05993 | 0.06038 | sup 0.05710 (ha 13 candles) | 0.00074 | 0.0055% | — | confirmado_calibracao_setup_B |
| 2026-12-01 02:06 | ARB-USDT-SWAP | 0.11769 | 0.11890/0.11732 | 0.11842 | sup 0.10592 (ha 13 candles) | 0.00202 | 0.0083% | B/compra@0.11198 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-01 02:06 | WLD-USDT-SWAP | 0.25010 | 0.25190/0.24920 | 0.25180 | — | 0.00346 | -0.0052% | — | sem_zona |
| 2026-12-01 02:06 | SUI-USDT-SWAP | 0.68150 | 0.68610/0.67880 | 0.68530 | — | 0.00871 | 0.0059% | — | confirmado_calibracao_setup_B |
| 2026-12-01 02:06 | UNI-USDT-SWAP | 4.9950 | 5.0200/4.9490 | 4.9830 | — | 0.08379 | 0.0100% | B/compra@5.0460 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 02:06 | LINK-USDT-SWAP | 9.3630 | 9.4120/9.3300 | 9.4000 | — | 0.10471 | -0.0063% | B/venda@9.4030 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 03:06 | BTC-USDT-SWAP | 60422.7 | 60740.4/60385.0 | 60535.4 | sup 57831.3 (ha 9 candles) | 553.71 | 0.0056% | B/venda@60970.0 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-01 03:06 | ETH-USDT-SWAP | 1697.1 | 1702.2/1695.3 | 1705.2 | sup 1616.8 (ha 9 candles) | 17.72 | 0.0012% | B/venda@1716.0 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-01 03:06 | SOL-USDT-SWAP | 73.40 | 73.65/73.28 | 73.89 | — | 0.75071 | 0.0082% | B/venda@72.90 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 03:06 | XRP-USDT-SWAP | 0.95150 | 0.95460/0.94930 | 0.95660 | sup 0.92150 (ha 9 candles) | 0.00855 | 0.0100% | B/venda@0.96340 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-01 03:06 | DOGE-USDT-SWAP | 0.05946 | 0.06005/0.05943 | 0.06038 | sup 0.05710 (ha 14 candles) | 0.00072 | 0.0061% | B/venda@0.05906 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 03:06 | ARB-USDT-SWAP | 0.11702 | 0.11768/0.11664 | 0.11842 | sup 0.10592 (ha 14 candles) | 0.00197 | 0.0076% | B/compra@0.11198 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-01 03:06 | WLD-USDT-SWAP | 0.24840 | 0.25010/0.24830 | 0.25180 | — | 0.00334 | -0.0050% | — | sem_zona |
| 2026-12-01 03:06 | SUI-USDT-SWAP | 0.67730 | 0.68150/0.67630 | 0.68530 | — | 0.00845 | 0.0044% | — | sem_zona |
| 2026-12-01 03:06 | UNI-USDT-SWAP | 4.9320 | 4.9960/4.9300 | 4.9830 | — | 0.08314 | 0.0080% | B/compra@5.0460 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-01 03:06 | LINK-USDT-SWAP | 9.3520 | 9.3900/9.3280 | 9.4000 | — | 0.10107 | -0.0084% | — | confirmado_calibracao_setup_B |
| 2026-12-01 04:06 | BTC-USDT-SWAP | 60561.7 | 60608.3/60211.0 | 60535.4 | sup 57831.3 (ha 10 candles) | 542.43 | 0.0063% | B/venda@60970.0 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-01 04:06 | ETH-USDT-SWAP | 1697.3 | 1699.4/1688.5 | 1705.2 | sup 1616.8 (ha 10 candles) | 17.29 | 0.0015% | B/venda@1716.0 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-01 04:06 | SOL-USDT-SWAP | 73.07 | 73.46/72.88 | 73.89 | — | 0.74286 | 0.0100% | — | confirmado_calibracao_setup_B |
| 2026-12-01 04:06 | XRP-USDT-SWAP | 0.95130 | 0.95260/0.94840 | 0.95660 | sup 0.92150 (ha 10 candles) | 0.00826 | 0.0100% | B/venda@0.96340 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-01 04:06 | DOGE-USDT-SWAP | 0.05922 | 0.05949/0.05911 | 0.06038 | sup 0.05710 (ha 15 candles) | 0.00070 | 0.0073% | — | confirmado_calibracao_setup_B |
| 2026-12-01 04:06 | ARB-USDT-SWAP | 0.11661 | 0.11744/0.11632 | 0.11842 | sup 0.10592 (ha 15 candles) | 0.00195 | 0.0074% | — | zona_expirada_setup_B |
| 2026-12-01 04:06 | WLD-USDT-SWAP | 0.24800 | 0.24910/0.24690 | 0.25180 | — | 0.00321 | -0.0056% | — | sem_zona |
| 2026-12-01 04:06 | SUI-USDT-SWAP | 0.67600 | 0.67840/0.67370 | 0.68530 | — | 0.00820 | 0.0034% | — | sem_zona |
| 2026-12-01 04:06 | UNI-USDT-SWAP | 4.9040 | 4.9390/4.8920 | 4.9830 | — | 0.08193 | 0.0060% | B/compra@5.0460 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-01 04:06 | LINK-USDT-SWAP | 9.3380 | 9.3570/9.3110 | 9.4000 | — | 0.09750 | -0.0052% | B/venda@9.2750 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 05:06 | BTC-USDT-SWAP | 60676.1 | 60727.2/60433.2 | 60676.1 | sup 57831.3 (ha 11 candles) | 520.24 | 0.0067% | B/venda@60970.0 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-01 05:06 | ETH-USDT-SWAP | 1703.6 | 1704.9/1694.7 | 1703.6 | sup 1616.8 (ha 11 candles) | 16.72 | 0.0025% | B/venda@1716.0 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-01 05:06 | SOL-USDT-SWAP | 73.15 | 73.28/72.90 | 73.15 | — | 0.71643 | 0.0100% | B/venda@73.23 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 05:06 | XRP-USDT-SWAP | 0.95490 | 0.95680/0.95030 | 0.95490 | sup 0.92150 (ha 11 candles) | 0.00812 | 0.0100% | B/venda@0.96340 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-01 05:06 | DOGE-USDT-SWAP | 0.05928 | 0.05942/0.05908 | 0.05928 | sup 0.05710 (ha 16 candles) | 0.00066 | 0.0063% | — | sem_zona |
| 2026-12-01 05:06 | ARB-USDT-SWAP | 0.11720 | 0.11774/0.11612 | 0.11720 | sup 0.10592 (ha 16 candles) | 0.00192 | 0.0054% | B/venda@0.11639 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 05:06 | WLD-USDT-SWAP | 0.24910 | 0.24930/0.24760 | 0.24910 | — | 0.00309 | -0.0010% | — | sem_zona |
| 2026-12-01 05:06 | SUI-USDT-SWAP | 0.67950 | 0.68000/0.67500 | 0.67950 | — | 0.00784 | 0.0040% | — | sem_zona |
| 2026-12-01 05:06 | UNI-USDT-SWAP | 4.9470 | 4.9500/4.8900 | 4.9470 | — | 0.08164 | 0.0048% | B/compra@5.0460 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-01 05:06 | LINK-USDT-SWAP | 9.3620 | 9.3690/9.3210 | 9.3620 | — | 0.09386 | -0.0007% | B/venda@9.2750 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-01 06:06 | BTC-USDT-SWAP | 60878.7 | 60999.0/60544.2 | 60676.1 | sup 57831.3 (ha 12 candles) | 505.96 | 0.0062% | B/venda@60970.0 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 06:06 | ETH-USDT-SWAP | 1702.2 | 1713.1/1693.8 | 1703.6 | sup 1616.8 (ha 12 candles) | 16.89 | 0.0032% | B/venda@1716.0 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 06:06 | SOL-USDT-SWAP | 73.28 | 73.39/72.94 | 73.15 | — | 0.70571 | 0.0100% | B/venda@73.23 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 06:06 | XRP-USDT-SWAP | 0.95350 | 0.95730/0.95010 | 0.95490 | sup 0.92150 (ha 12 candles) | 0.00819 | 0.0100% | B/venda@0.96340 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-01 06:06 | DOGE-USDT-SWAP | 0.05907 | 0.05938/0.05889 | 0.05928 | sup 0.05710 (ha 17 candles) | 0.00065 | 0.0064% | — | sem_zona |
| 2026-12-01 06:06 | ARB-USDT-SWAP | 0.11644 | 0.11752/0.11583 | 0.11720 | sup 0.10592 (ha 17 candles) | 0.00194 | 0.0048% | — | confirmado_calibracao_setup_B |
| 2026-12-01 06:06 | WLD-USDT-SWAP | 0.24790 | 0.24960/0.24700 | 0.24910 | — | 0.00312 | 0.0006% | — | sem_zona |
| 2026-12-01 06:06 | SUI-USDT-SWAP | 0.67770 | 0.68080/0.67520 | 0.67950 | — | 0.00785 | 0.0034% | — | sem_zona |
| 2026-12-01 06:06 | UNI-USDT-SWAP | 4.8950 | 4.9710/4.8950 | 4.9470 | — | 0.08407 | 0.0049% | B/compra@5.0460 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-01 06:06 | LINK-USDT-SWAP | 9.3450 | 9.3820/9.3020 | 9.3620 | — | 0.09271 | 0.0014% | B/venda@9.2750 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-01 07:06 | BTC-USDT-SWAP | 60930.1 | 61287.9/60782.9 | 60676.1 | sup 57831.3 (ha 13 candles) | 517.05 | 0.0064% | B/venda@60970.0 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-01 07:06 | ETH-USDT-SWAP | 1702.8 | 1717.8/1699.4 | 1703.6 | sup 1616.8 (ha 13 candles) | 17.57 | 0.0051% | B/venda@1716.0 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-01 07:06 | SOL-USDT-SWAP | 73.42 | 73.88/73.20 | 73.15 | — | 0.72143 | 0.0100% | — | invalidado_setup_B |
| 2026-12-01 07:06 | XRP-USDT-SWAP | 0.95800 | 0.96260/0.95340 | 0.95490 | sup 0.94840 (ha 3 candles) | 0.00841 | 0.0100% | B/venda@0.96340 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 07:06 | DOGE-USDT-SWAP | 0.05910 | 0.05943/0.05900 | 0.05928 | sup 0.05710 (ha 18 candles) | 0.00064 | 0.0039% | — | sem_zona |
| 2026-12-01 07:06 | ARB-USDT-SWAP | 0.11694 | 0.11820/0.11644 | 0.11720 | sup 0.10592 (ha 18 candles) | 0.00200 | 0.0046% | B/venda@0.11698 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 07:06 | WLD-USDT-SWAP | 0.24840 | 0.25070/0.24780 | 0.24910 | — | 0.00311 | -0.0017% | — | sem_zona |
| 2026-12-01 07:06 | SUI-USDT-SWAP | 0.68080 | 0.68530/0.67760 | 0.67950 | — | 0.00807 | 0.0015% | — | sem_zona |
| 2026-12-01 07:06 | UNI-USDT-SWAP | 4.9160 | 4.9590/4.8950 | 4.9470 | — | 0.08529 | 0.0021% | B/compra@5.0460 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-01 07:06 | LINK-USDT-SWAP | 9.3200 | 9.4120/9.3150 | 9.3620 | — | 0.09557 | 0.0013% | B/venda@9.2750 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-01 08:06 | BTC-USDT-SWAP | 61271.4 | 61348.7/60888.0 | 60676.1 | sup 57831.3 (ha 14 candles) | 512.21 | 0.0058% | — | invalidado_setup_B |
| 2026-12-01 08:06 | ETH-USDT-SWAP | 1710.6 | 1713.3/1702.3 | 1703.6 | sup 1616.8 (ha 14 candles) | 17.15 | 0.0061% | — | zona_expirada_setup_B |
| 2026-12-01 08:06 | SOL-USDT-SWAP | 73.65 | 73.72/73.27 | 73.15 | — | 0.70071 | 0.0100% | B/venda@73.89 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 08:06 | XRP-USDT-SWAP | 0.96080 | 0.96340/0.95690 | 0.95490 | sup 0.94840 (ha 4 candles) | 0.00817 | 0.0100% | B/venda@0.96340 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-01 08:06 | DOGE-USDT-SWAP | 0.05923 | 0.05927/0.05901 | 0.05928 | sup 0.05710 (ha 19 candles) | 0.00061 | 0.0024% | — | sem_zona |
| 2026-12-01 08:06 | ARB-USDT-SWAP | 0.11715 | 0.11722/0.11664 | 0.11720 | sup 0.10592 (ha 19 candles) | 0.00189 | 0.0025% | B/venda@0.11698 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 08:06 | WLD-USDT-SWAP | 0.25010 | 0.25020/0.24830 | 0.24910 | — | 0.00301 | -0.0021% | — | sem_zona |
| 2026-12-01 08:06 | SUI-USDT-SWAP | 0.68290 | 0.68420/0.68050 | 0.67950 | — | 0.00771 | 0.0001% | — | sem_zona |
| 2026-12-01 08:06 | UNI-USDT-SWAP | 4.9490 | 4.9560/4.9140 | 4.9470 | — | 0.08221 | 0.0022% | B/compra@5.0460 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-01 08:06 | LINK-USDT-SWAP | 9.3140 | 9.3560/9.3030 | 9.3620 | — | 0.09100 | 0.0002% | B/venda@9.2750 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-01 09:06 | BTC-USDT-SWAP | 61193.9 | 61485.0/61171.4 | 61193.9 | sup 57831.3 (ha 15 candles) | 480.52 | 0.0072% | — | sem_zona |
| 2026-12-01 09:06 | ETH-USDT-SWAP | 1708.5 | 1719.9/1708.1 | 1708.5 | — | 16.69 | 0.0067% | — | sem_zona |
| 2026-12-01 09:06 | SOL-USDT-SWAP | 73.58 | 73.92/73.58 | 73.58 | — | 0.66643 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 09:06 | XRP-USDT-SWAP | 0.95580 | 0.96360/0.95580 | 0.95580 | — | 0.00809 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 09:06 | DOGE-USDT-SWAP | 0.05930 | 0.05948/0.05919 | 0.05930 | sup 0.05889 (ha 3 candles) | 0.00059 | 0.0008% | — | sem_zona |
| 2026-12-01 09:06 | ARB-USDT-SWAP | 0.11709 | 0.11790/0.11693 | 0.11709 | sup 0.11583 (ha 3 candles) | 0.00184 | 0.0042% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 09:06 | WLD-USDT-SWAP | 0.24930 | 0.25120/0.24930 | 0.24930 | — | 0.00296 | -0.0015% | — | sem_zona |
| 2026-12-01 09:06 | SUI-USDT-SWAP | 0.68110 | 0.68580/0.68100 | 0.68110 | — | 0.00749 | 0.0006% | — | sem_zona |
| 2026-12-01 09:06 | UNI-USDT-SWAP | 4.9380 | 4.9810/4.9340 | 4.9380 | — | 0.08143 | 0.0034% | B/compra@5.0460 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-01 09:06 | LINK-USDT-SWAP | 9.2700 | 9.3470/9.2650 | 9.2700 | — | 0.09129 | 0.0017% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 10:06 | BTC-USDT-SWAP | 61187.9 | 61384.9/61125.8 | 61193.9 | sup 57831.3 (ha 16 candles) | 448.69 | 0.0086% | — | sem_zona |
| 2026-12-01 10:06 | ETH-USDT-SWAP | 1715.9 | 1726.4/1707.9 | 1708.5 | — | 16.25 | 0.0075% | — | sem_zona |
| 2026-12-01 10:06 | SOL-USDT-SWAP | 73.89 | 74.22/73.53 | 73.58 | — | 0.64071 | 0.0089% | — | sem_zona |
| 2026-12-01 10:06 | XRP-USDT-SWAP | 0.95590 | 0.95870/0.95470 | 0.95580 | — | 0.00744 | 0.0100% | B/venda@0.95520 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 10:06 | DOGE-USDT-SWAP | 0.05948 | 0.05962/0.05928 | 0.05930 | sup 0.05889 (ha 4 candles) | 0.00055 | -0.0023% | B/venda@0.05984 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 10:06 | ARB-USDT-SWAP | 0.11690 | 0.11742/0.11669 | 0.11709 | sup 0.11583 (ha 4 candles) | 0.00168 | 0.0036% | B/venda@0.11639 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 10:06 | WLD-USDT-SWAP | 0.24910 | 0.24990/0.24860 | 0.24930 | — | 0.00275 | -0.0010% | — | sem_zona |
| 2026-12-01 10:06 | SUI-USDT-SWAP | 0.68200 | 0.68450/0.68090 | 0.68110 | — | 0.00699 | 0.0016% | B/venda@0.68400 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 10:06 | UNI-USDT-SWAP | 4.9600 | 4.9780/4.9380 | 4.9380 | — | 0.07614 | 0.0045% | — | zona_expirada_setup_B |
| 2026-12-01 10:06 | LINK-USDT-SWAP | 9.2790 | 9.3230/9.2600 | 9.2700 | — | 0.08586 | 0.0023% | — | sem_zona |
| 2026-12-01 11:06 | BTC-USDT-SWAP | 60629.6 | 61197.5/60600.0 | 61193.9 | sup 57831.3 (ha 17 candles) | 449.68 | 0.0094% | — | sem_zona |
| 2026-12-01 11:06 | ETH-USDT-SWAP | 1703.3 | 1718.3/1700.0 | 1708.5 | — | 16.37 | 0.0080% | — | sem_zona |
| 2026-12-01 11:06 | SOL-USDT-SWAP | 73.20 | 73.96/73.16 | 73.58 | — | 0.62429 | 0.0075% | B/venda@72.85 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 11:06 | XRP-USDT-SWAP | 0.95130 | 0.95690/0.94890 | 0.95580 | — | 0.00748 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 11:06 | DOGE-USDT-SWAP | 0.05901 | 0.05953/0.05897 | 0.05930 | sup 0.05889 (ha 5 candles) | 0.00053 | -0.0032% | B/venda@0.05984 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-01 11:06 | ARB-USDT-SWAP | 0.11691 | 0.11735/0.11632 | 0.11709 | sup 0.11583 (ha 5 candles) | 0.00155 | 0.0062% | — | invalidado_setup_B |
| 2026-12-01 11:06 | WLD-USDT-SWAP | 0.24500 | 0.24930/0.24410 | 0.24930 | — | 0.00286 | 0.0033% | B/venda@0.24670 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 11:06 | SUI-USDT-SWAP | 0.67660 | 0.68340/0.67580 | 0.68110 | — | 0.00694 | 0.0038% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 11:06 | UNI-USDT-SWAP | 4.9300 | 4.9670/4.9120 | 4.9380 | — | 0.07350 | 0.0039% | B/venda@4.9300 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 11:06 | LINK-USDT-SWAP | 9.2020 | 9.2960/9.1770 | 9.2700 | — | 0.08686 | 0.0069% | — | sem_zona |
| 2026-12-01 12:06 | BTC-USDT-SWAP | 61066.6 | 61289.0/60112.0 | 61193.9 | sup 57831.3 (ha 18 candles) | 506.36 | 0.0095% | — | sem_zona |
| 2026-12-01 12:06 | ETH-USDT-SWAP | 1707.8 | 1718.7/1683.8 | 1708.5 | — | 18.06 | 0.0068% | — | sem_zona |
| 2026-12-01 12:06 | SOL-USDT-SWAP | 73.57 | 73.80/72.56 | 73.58 | — | 0.66786 | 0.0073% | — | invalidado_setup_B |
| 2026-12-01 12:06 | XRP-USDT-SWAP | 0.95550 | 0.95760/0.94330 | 0.95580 | — | 0.00798 | 0.0100% | B/compra@0.95390 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 12:06 | DOGE-USDT-SWAP | 0.05915 | 0.05933/0.05835 | 0.05930 | sup 0.05889 (ha 6 candles) | 0.00056 | -0.0032% | B/venda@0.05984 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-01 12:06 | ARB-USDT-SWAP | 0.11719 | 0.11766/0.11510 | 0.11709 | sup 0.11583 (ha 6 candles) | 0.00164 | 0.0047% | B/venda@0.11698 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 12:06 | WLD-USDT-SWAP | 0.24610 | 0.24730/0.24180 | 0.24930 | — | 0.00306 | 0.0010% | B/venda@0.24670 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 12:06 | SUI-USDT-SWAP | 0.67890 | 0.68170/0.66810 | 0.68110 | — | 0.00740 | 0.0052% | — | sem_zona |
| 2026-12-01 12:06 | UNI-USDT-SWAP | 4.9480 | 4.9760/4.8610 | 4.9380 | — | 0.07621 | 0.0019% | B/venda@4.9300 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 12:06 | LINK-USDT-SWAP | 9.2110 | 9.2460/9.0780 | 9.2700 | — | 0.09486 | 0.0071% | — | sem_zona |
| 2026-12-01 13:06 | BTC-USDT-SWAP | 60998.9 | 61146.0/60411.0 | 60998.9 | sup 57831.3 (ha 19 candles) | 538.72 | 0.0074% | — | sem_zona |
| 2026-12-01 13:06 | ETH-USDT-SWAP | 1698.5 | 1708.4/1686.2 | 1698.5 | — | 18.88 | 0.0062% | — | sem_zona |
| 2026-12-01 13:06 | SOL-USDT-SWAP | 73.41 | 73.68/72.72 | 73.41 | — | 0.70786 | 0.0082% | B/venda@73.89 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 13:06 | XRP-USDT-SWAP | 0.95630 | 0.95960/0.94660 | 0.95630 | — | 0.00849 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 13:06 | DOGE-USDT-SWAP | 0.05926 | 0.05944/0.05867 | 0.05926 | — | 0.00059 | -0.0005% | B/venda@0.05984 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-01 13:06 | ARB-USDT-SWAP | 0.11778 | 0.11859/0.11586 | 0.11778 | — | 0.00173 | 0.0029% | — | invalidado_setup_B |
| 2026-12-01 13:06 | WLD-USDT-SWAP | 0.24780 | 0.24900/0.24290 | 0.24780 | res 0.25120 (ha 4 candles) | 0.00336 | -0.0047% | — | invalidado_setup_B |
| 2026-12-01 13:06 | SUI-USDT-SWAP | 0.67970 | 0.68250/0.66990 | 0.67970 | res 0.68580 (ha 4 candles) | 0.00797 | 0.0067% | — | sem_zona |
| 2026-12-01 13:06 | UNI-USDT-SWAP | 4.9480 | 4.9750/4.8680 | 4.9480 | — | 0.07871 | 0.0013% | B/venda@4.9300 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-01 13:06 | LINK-USDT-SWAP | 9.1800 | 9.2180/9.1050 | 9.1800 | res 9.4120 (ha 6 candles) | 0.09871 | 0.0079% | — | sem_zona |
| 2026-12-01 14:06 | BTC-USDT-SWAP | 60693.0 | 61111.0/60549.8 | 60998.9 | sup 57831.3 (ha 20 candles) | 492.64 | 0.0063% | — | sem_zona |
| 2026-12-01 14:06 | ETH-USDT-SWAP | 1686.1 | 1703.1/1682.3 | 1698.5 | — | 16.98 | 0.0068% | — | sem_zona |
| 2026-12-01 14:06 | SOL-USDT-SWAP | 73.23 | 73.59/73.07 | 73.41 | — | 0.60214 | 0.0089% | B/venda@73.89 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-01 14:06 | XRP-USDT-SWAP | 0.95140 | 0.95910/0.95030 | 0.95630 | — | 0.00770 | 0.0100% | — | sem_zona |
| 2026-12-01 14:06 | DOGE-USDT-SWAP | 0.05909 | 0.05945/0.05895 | 0.05926 | — | 0.00050 | 0.0012% | B/venda@0.05984 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-01 14:06 | ARB-USDT-SWAP | 0.11865 | 0.11927/0.11740 | 0.11778 | — | 0.00157 | -0.0016% | — | sem_zona |
| 2026-12-01 14:06 | WLD-USDT-SWAP | 0.24790 | 0.25000/0.24660 | 0.24780 | res 0.25120 (ha 5 candles) | 0.00299 | -0.0028% | — | sem_zona |
| 2026-12-01 14:06 | SUI-USDT-SWAP | 0.67900 | 0.68380/0.67860 | 0.67970 | res 0.68580 (ha 5 candles) | 0.00681 | 0.0064% | — | sem_zona |
| 2026-12-01 14:06 | UNI-USDT-SWAP | 4.9210 | 4.9760/4.9030 | 4.9480 | — | 0.07086 | 0.0015% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 14:06 | LINK-USDT-SWAP | 9.1330 | 9.2000/9.1110 | 9.1800 | res 9.4120 (ha 7 candles) | 0.08686 | 0.0072% | B/compra@9.0920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 15:06 | BTC-USDT-SWAP | 60480.0 | 60860.3/60450.0 | 60998.9 | sup 60112.0 (ha 3 candles) | 492.02 | 0.0061% | — | sem_zona |
| 2026-12-01 15:06 | ETH-USDT-SWAP | 1680.7 | 1692.0/1678.6 | 1698.5 | — | 16.44 | 0.0068% | — | sem_zona |
| 2026-12-01 15:06 | SOL-USDT-SWAP | 73.04 | 73.46/72.97 | 73.41 | — | 0.60357 | 0.0094% | B/venda@73.89 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-01 15:06 | XRP-USDT-SWAP | 0.95230 | 0.95710/0.95080 | 0.95630 | — | 0.00771 | 0.0100% | — | sem_zona |
| 2026-12-01 15:06 | DOGE-USDT-SWAP | 0.05899 | 0.05935/0.05897 | 0.05926 | — | 0.00049 | 0.0049% | B/venda@0.05984 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-01 15:06 | ARB-USDT-SWAP | 0.11698 | 0.11919/0.11678 | 0.11778 | — | 0.00155 | -0.0033% | B/venda@0.11639 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 15:06 | WLD-USDT-SWAP | 0.24780 | 0.24940/0.24700 | 0.24780 | res 0.25120 (ha 6 candles) | 0.00297 | -0.0031% | — | sem_zona |
| 2026-12-01 15:06 | SUI-USDT-SWAP | 0.68020 | 0.68470/0.67860 | 0.67970 | res 0.68580 (ha 6 candles) | 0.00662 | 0.0064% | — | sem_zona |
| 2026-12-01 15:06 | UNI-USDT-SWAP | 4.9220 | 4.9560/4.9160 | 4.9480 | — | 0.06450 | 0.0019% | — | sem_zona |
| 2026-12-01 15:06 | LINK-USDT-SWAP | 9.1200 | 9.1720/9.1170 | 9.1800 | res 9.4120 (ha 8 candles) | 0.08264 | 0.0030% | B/compra@9.0920 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-01 16:06 | BTC-USDT-SWAP | 60743.4 | 60955.0/60325.0 | 60998.9 | sup 60112.0 (ha 4 candles) | 510.78 | 0.0061% | B/venda@60987.2 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 16:06 | ETH-USDT-SWAP | 1689.2 | 1694.8/1677.2 | 1698.5 | — | 16.73 | 0.0067% | — | sem_zona |
| 2026-12-01 16:06 | SOL-USDT-SWAP | 73.66 | 73.95/72.85 | 73.41 | — | 0.64643 | 0.0100% | B/venda@73.89 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 16:06 | XRP-USDT-SWAP | 0.95710 | 0.96080/0.94930 | 0.95630 | — | 0.00804 | 0.0100% | — | sem_zona |
| 2026-12-01 16:06 | DOGE-USDT-SWAP | 0.05921 | 0.05954/0.05883 | 0.05926 | — | 0.00050 | 0.0066% | B/venda@0.05984 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-01 16:06 | ARB-USDT-SWAP | 0.11987 | 0.12026/0.11696 | 0.11778 | — | 0.00167 | 0.0022% | B/venda@0.11639 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-01 16:06 | WLD-USDT-SWAP | 0.25030 | 0.25290/0.24750 | 0.24780 | res 0.25120 (ha 7 candles) | 0.00316 | -0.0023% | — | sem_zona |
| 2026-12-01 16:06 | SUI-USDT-SWAP | 0.68310 | 0.68990/0.67940 | 0.67970 | res 0.68580 (ha 7 candles) | 0.00685 | 0.0064% | — | sem_zona |
| 2026-12-01 16:06 | UNI-USDT-SWAP | 4.9410 | 4.9800/4.8900 | 4.9480 | — | 0.06586 | 0.0044% | — | sem_zona |
| 2026-12-01 16:06 | LINK-USDT-SWAP | 9.1160 | 9.1710/9.0740 | 9.1800 | res 9.4120 (ha 9 candles) | 0.08371 | -0.0019% | B/compra@9.0920 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 17:06 | BTC-USDT-SWAP | 60629.6 | 60858.7/60587.2 | 60629.6 | sup 60112.0 (ha 5 candles) | 504.79 | 0.0038% | B/venda@60987.2 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-01 17:06 | ETH-USDT-SWAP | 1688.7 | 1694.0/1687.7 | 1688.7 | — | 16.69 | 0.0066% | — | sem_zona |
| 2026-12-01 17:06 | SOL-USDT-SWAP | 73.66 | 73.91/73.57 | 73.66 | — | 0.64429 | 0.0088% | B/venda@73.89 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-01 17:06 | XRP-USDT-SWAP | 0.95770 | 0.96030/0.95690 | 0.95770 | — | 0.00791 | 0.0100% | B/venda@0.96340 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 17:06 | DOGE-USDT-SWAP | 0.05924 | 0.05939/0.05907 | 0.05924 | — | 0.00048 | 0.0050% | B/venda@0.05984 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-01 17:06 | ARB-USDT-SWAP | 0.11939 | 0.12146/0.11920 | 0.11939 | — | 0.00176 | 0.0012% | B/venda@0.11639 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-01 17:06 | WLD-USDT-SWAP | 0.24880 | 0.25140/0.24880 | 0.24880 | res 0.25120 (ha 8 candles) | 0.00322 | -0.0039% | — | sem_zona |
| 2026-12-01 17:06 | SUI-USDT-SWAP | 0.68010 | 0.68730/0.67980 | 0.68010 | res 0.68580 (ha 8 candles) | 0.00701 | 0.0070% | — | sem_zona |
| 2026-12-01 17:06 | UNI-USDT-SWAP | 4.9290 | 4.9690/4.9260 | 4.9290 | res 4.9810 (ha 8 candles) | 0.06421 | 0.0053% | — | sem_zona |
| 2026-12-01 17:06 | LINK-USDT-SWAP | 9.1280 | 9.1480/9.0910 | 9.1280 | res 9.4120 (ha 10 candles) | 0.08336 | -0.0062% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 18:06 | BTC-USDT-SWAP | 60460.7 | 60655.0/60398.4 | 60629.6 | sup 60112.0 (ha 6 candles) | 494.74 | 0.0047% | B/venda@60987.2 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-01 18:06 | ETH-USDT-SWAP | 1685.5 | 1690.3/1683.2 | 1688.7 | — | 16.41 | 0.0082% | — | sem_zona |
| 2026-12-01 18:06 | SOL-USDT-SWAP | 73.60 | 73.83/73.42 | 73.66 | — | 0.63214 | 0.0075% | — | zona_expirada_setup_B |
| 2026-12-01 18:06 | XRP-USDT-SWAP | 0.96050 | 0.96180/0.95530 | 0.95770 | — | 0.00807 | 0.0100% | B/venda@0.96340 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 18:06 | DOGE-USDT-SWAP | 0.05931 | 0.05938/0.05903 | 0.05924 | — | 0.00048 | 0.0028% | — | zona_expirada_setup_B |
| 2026-12-01 18:06 | ARB-USDT-SWAP | 0.11853 | 0.11968/0.11821 | 0.11939 | — | 0.00178 | 0.0020% | B/venda@0.11639 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-01 18:06 | WLD-USDT-SWAP | 0.24840 | 0.24930/0.24760 | 0.24880 | res 0.25120 (ha 9 candles) | 0.00319 | -0.0033% | — | sem_zona |
| 2026-12-01 18:06 | SUI-USDT-SWAP | 0.68160 | 0.68160/0.67690 | 0.68010 | res 0.68580 (ha 9 candles) | 0.00701 | 0.0078% | — | sem_zona |
| 2026-12-01 18:06 | UNI-USDT-SWAP | 4.9460 | 4.9550/4.9230 | 4.9290 | res 4.9810 (ha 9 candles) | 0.06314 | 0.0058% | — | sem_zona |
| 2026-12-01 18:06 | LINK-USDT-SWAP | 9.1210 | 9.1400/9.0900 | 9.1280 | res 9.4120 (ha 11 candles) | 0.08364 | -0.0091% | — | sem_zona |
| 2026-12-01 19:06 | BTC-USDT-SWAP | 60378.1 | 60499.3/60160.0 | 60629.6 | sup 60112.0 (ha 7 candles) | 497.97 | 0.0073% | B/venda@60987.2 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-01 19:06 | ETH-USDT-SWAP | 1680.1 | 1686.3/1674.2 | 1688.7 | — | 16.55 | 0.0083% | — | sem_zona |
| 2026-12-01 19:06 | SOL-USDT-SWAP | 73.22 | 73.63/73.04 | 73.66 | — | 0.64714 | 0.0045% | B/venda@72.85 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 19:06 | XRP-USDT-SWAP | 0.95750 | 0.96130/0.95580 | 0.95770 | — | 0.00800 | 0.0100% | B/venda@0.96340 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-01 19:06 | DOGE-USDT-SWAP | 0.05899 | 0.05931/0.05885 | 0.05924 | — | 0.00049 | 0.0045% | B/venda@0.05869 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 19:06 | ARB-USDT-SWAP | 0.11833 | 0.11876/0.11769 | 0.11939 | — | 0.00175 | 0.0039% | B/venda@0.11639 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-01 19:06 | WLD-USDT-SWAP | 0.24570 | 0.24850/0.24460 | 0.24880 | res 0.25290 (ha 3 candles) | 0.00334 | -0.0046% | — | sem_zona |
| 2026-12-01 19:06 | SUI-USDT-SWAP | 0.67810 | 0.68210/0.67580 | 0.68010 | res 0.68990 (ha 3 candles) | 0.00711 | 0.0072% | — | sem_zona |
| 2026-12-01 19:06 | UNI-USDT-SWAP | 4.8850 | 4.9470/4.8680 | 4.9290 | res 4.9800 (ha 3 candles) | 0.06450 | 0.0049% | — | sem_zona |
| 2026-12-01 19:06 | LINK-USDT-SWAP | 9.0520 | 9.1230/9.0200 | 9.1280 | res 9.4120 (ha 12 candles) | 0.08757 | -0.0104% | B/compra@9.0340 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 20:06 | BTC-USDT-SWAP | 59838.3 | 60378.1/59603.0 | 60629.6 | sup 60112.0 (ha 8 candles) | 520.85 | 0.0079% | B/venda@60987.2 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-01 20:06 | ETH-USDT-SWAP | 1662.4 | 1680.1/1647.8 | 1688.7 | — | 17.48 | 0.0067% | B/compra@1666.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 20:06 | SOL-USDT-SWAP | 72.46 | 73.22/72.08 | 73.66 | — | 0.69643 | 0.0036% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 20:06 | XRP-USDT-SWAP | 0.94720 | 0.95760/0.94210 | 0.95770 | — | 0.00859 | 0.0100% | B/venda@0.96340 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-01 20:06 | DOGE-USDT-SWAP | 0.05856 | 0.05899/0.05805 | 0.05924 | — | 0.00052 | 0.0039% | B/venda@0.05869 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 20:06 | ARB-USDT-SWAP | 0.11632 | 0.11833/0.11551 | 0.11939 | — | 0.00183 | 0.0076% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 20:06 | WLD-USDT-SWAP | 0.24240 | 0.24580/0.24030 | 0.24880 | res 0.25290 (ha 4 candles) | 0.00355 | -0.0065% | — | sem_zona |
| 2026-12-01 20:06 | SUI-USDT-SWAP | 0.66830 | 0.67820/0.66480 | 0.68010 | res 0.68990 (ha 4 candles) | 0.00766 | 0.0067% | — | sem_zona |
| 2026-12-01 20:06 | UNI-USDT-SWAP | 4.8040 | 4.8860/4.7760 | 4.9290 | res 4.9800 (ha 4 candles) | 0.06693 | 0.0054% | — | sem_zona |
| 2026-12-01 20:06 | LINK-USDT-SWAP | 8.9240 | 9.0550/8.8540 | 9.1280 | res 9.4120 (ha 13 candles) | 0.09621 | -0.0099% | — | invalidado_setup_B |
| 2026-12-01 21:06 | BTC-USDT-SWAP | 59672.8 | 59950.0/59522.0 | 59672.8 | — | 515.35 | 0.0085% | B/venda@60987.2 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-01 21:06 | ETH-USDT-SWAP | 1662.6 | 1668.1/1659.4 | 1662.6 | — | 16.79 | 0.0056% | B/compra@1666.7 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 21:06 | SOL-USDT-SWAP | 72.44 | 72.75/72.40 | 72.44 | — | 0.67286 | 0.0044% | B/compra@72.16 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 21:06 | XRP-USDT-SWAP | 0.94700 | 0.94970/0.94590 | 0.94700 | res 0.96180 (ha 3 candles) | 0.00821 | 0.0100% | B/venda@0.96340 (1t/3c) | zona_mapeada_setup_B |
| 2026-12-01 21:06 | DOGE-USDT-SWAP | 0.05868 | 0.05890/0.05853 | 0.05868 | — | 0.00052 | -0.0013% | B/venda@0.05869 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-01 21:06 | ARB-USDT-SWAP | 0.11640 | 0.11711/0.11596 | 0.11640 | — | 0.00178 | 0.0087% | B/venda@0.11698 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 21:06 | WLD-USDT-SWAP | 0.24280 | 0.24400/0.24210 | 0.24280 | res 0.25290 (ha 5 candles) | 0.00348 | -0.0102% | — | sem_zona |
| 2026-12-01 21:06 | SUI-USDT-SWAP | 0.66760 | 0.67130/0.66730 | 0.66760 | res 0.68990 (ha 5 candles) | 0.00740 | 0.0053% | — | sem_zona |
| 2026-12-01 21:06 | UNI-USDT-SWAP | 4.8090 | 4.8350/4.7990 | 4.8090 | res 4.9800 (ha 5 candles) | 0.06493 | 0.0028% | — | sem_zona |
| 2026-12-01 21:06 | LINK-USDT-SWAP | 8.9050 | 8.9550/8.9000 | 8.9050 | res 9.4120 (ha 14 candles) | 0.09321 | -0.0101% | B/compra@8.9550 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 22:06 | BTC-USDT-SWAP | 59834.1 | 59862.9/59555.7 | 59672.8 | — | 504.39 | 0.0082% | B/venda@60987.2 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-01 22:06 | ETH-USDT-SWAP | 1664.8 | 1665.3/1657.1 | 1662.6 | — | 16.59 | 0.0046% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 22:06 | SOL-USDT-SWAP | 72.57 | 72.62/72.28 | 72.44 | — | 0.66500 | 0.0061% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 22:06 | XRP-USDT-SWAP | 0.94840 | 0.94900/0.94570 | 0.94700 | res 0.96180 (ha 4 candles) | 0.00798 | 0.0100% | B/venda@0.96340 (1t/4c) | zona_mapeada_setup_B |
| 2026-12-01 22:06 | DOGE-USDT-SWAP | 0.05871 | 0.05886/0.05852 | 0.05868 | — | 0.00052 | -0.0037% | — | zona_expirada_setup_B |
| 2026-12-01 22:06 | ARB-USDT-SWAP | 0.11639 | 0.11665/0.11589 | 0.11640 | — | 0.00180 | 0.0100% | B/venda@0.11698 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-01 22:06 | WLD-USDT-SWAP | 0.24320 | 0.24350/0.24180 | 0.24280 | res 0.25290 (ha 6 candles) | 0.00346 | -0.0171% | — | sem_zona |
| 2026-12-01 22:06 | SUI-USDT-SWAP | 0.66720 | 0.66850/0.66480 | 0.66760 | res 0.68990 (ha 6 candles) | 0.00740 | 0.0059% | — | sem_zona |
| 2026-12-01 22:06 | UNI-USDT-SWAP | 4.8110 | 4.8170/4.7880 | 4.8090 | res 4.9800 (ha 6 candles) | 0.06400 | 0.0012% | — | sem_zona |
| 2026-12-01 22:06 | LINK-USDT-SWAP | 8.9100 | 8.9130/8.8480 | 8.9050 | res 9.4120 (ha 15 candles) | 0.09407 | -0.0112% | B/compra@8.9550 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-01 23:06 | BTC-USDT-SWAP | 59681.8 | 59845.0/59600.0 | 59672.8 | — | 499.49 | 0.0078% | B/venda@60987.2 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-01 23:06 | ETH-USDT-SWAP | 1660.5 | 1665.6/1657.5 | 1662.6 | — | 16.32 | 0.0040% | — | sem_zona |
| 2026-12-01 23:06 | SOL-USDT-SWAP | 72.17 | 72.59/72.03 | 72.44 | — | 0.68071 | 0.0073% | B/venda@71.90 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-01 23:06 | XRP-USDT-SWAP | 0.94270 | 0.94840/0.94150 | 0.94700 | res 0.96180 (ha 5 candles) | 0.00791 | 0.0084% | B/venda@0.96340 (1t/5c) | zona_mapeada_setup_B |
| 2026-12-01 23:06 | DOGE-USDT-SWAP | 0.05843 | 0.05878/0.05835 | 0.05868 | — | 0.00053 | -0.0029% | — | sem_zona |
| 2026-12-01 23:06 | ARB-USDT-SWAP | 0.11570 | 0.11674/0.11556 | 0.11640 | — | 0.00181 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-01 23:06 | WLD-USDT-SWAP | 0.24130 | 0.24350/0.24060 | 0.24280 | res 0.25290 (ha 7 candles) | 0.00354 | -0.0220% | — | sem_zona |
| 2026-12-01 23:06 | SUI-USDT-SWAP | 0.66460 | 0.66790/0.66360 | 0.66760 | res 0.68990 (ha 7 candles) | 0.00736 | 0.0049% | — | sem_zona |
| 2026-12-01 23:06 | UNI-USDT-SWAP | 4.7820 | 4.8160/4.7750 | 4.8090 | res 4.9800 (ha 7 candles) | 0.06357 | 0.0012% | — | sem_zona |
| 2026-12-01 23:06 | LINK-USDT-SWAP | 8.9100 | 8.9190/8.8840 | 8.9050 | res 9.4120 (ha 16 candles) | 0.09071 | -0.0113% | B/compra@8.9550 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-02 00:06 | BTC-USDT-SWAP | 59768.0 | 60095.0/59563.9 | 59672.8 | — | 518.91 | 0.0073% | — | zona_expirada_setup_B |
| 2026-12-02 00:06 | ETH-USDT-SWAP | 1662.6 | 1671.7/1656.1 | 1662.6 | — | 16.11 | 0.0039% | — | sem_zona |
| 2026-12-02 00:06 | SOL-USDT-SWAP | 72.31 | 72.69/72.08 | 72.44 | — | 0.67500 | 0.0077% | B/venda@71.90 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 00:06 | XRP-USDT-SWAP | 0.94560 | 0.94920/0.94150 | 0.94700 | res 0.96180 (ha 6 candles) | 0.00818 | 0.0069% | B/venda@0.96340 (1t/6c) | zona_mapeada_setup_B |
| 2026-12-02 00:06 | DOGE-USDT-SWAP | 0.05882 | 0.05911/0.05836 | 0.05868 | — | 0.00056 | -0.0046% | B/venda@0.05906 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 00:06 | ARB-USDT-SWAP | 0.11533 | 0.11584/0.11505 | 0.11640 | — | 0.00181 | 0.0098% | B/venda@0.11639 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 00:06 | WLD-USDT-SWAP | 0.24200 | 0.24330/0.24100 | 0.24280 | res 0.25290 (ha 8 candles) | 0.00361 | -0.0288% | — | sem_zona |
| 2026-12-02 00:06 | SUI-USDT-SWAP | 0.66610 | 0.66940/0.66320 | 0.66760 | res 0.68990 (ha 8 candles) | 0.00755 | 0.0046% | — | sem_zona |
| 2026-12-02 00:06 | UNI-USDT-SWAP | 4.7990 | 4.8190/4.7680 | 4.8090 | res 4.9800 (ha 8 candles) | 0.06436 | -0.0012% | — | sem_zona |
| 2026-12-02 00:06 | LINK-USDT-SWAP | 8.9250 | 8.9540/8.8880 | 8.9050 | res 9.4120 (ha 17 candles) | 0.09093 | -0.0084% | — | invalidado_setup_B |
| 2026-12-02 01:06 | BTC-USDT-SWAP | 59833.6 | 59945.0/59500.0 | 59833.6 | — | 508.02 | 0.0059% | B/compra@59886.8 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 01:06 | ETH-USDT-SWAP | 1664.2 | 1667.2/1653.3 | 1664.2 | res 1726.4 (ha 15 candles) | 15.79 | 0.0039% | — | sem_zona |
| 2026-12-02 01:06 | SOL-USDT-SWAP | 72.42 | 72.59/71.89 | 72.42 | res 73.95 (ha 9 candles) | 0.66786 | 0.0074% | — | invalidado_setup_B |
| 2026-12-02 01:06 | XRP-USDT-SWAP | 0.94560 | 0.94730/0.94040 | 0.94560 | res 0.96180 (ha 7 candles) | 0.00810 | 0.0047% | B/venda@0.96340 (1t/7c) | zona_mapeada_setup_B |
| 2026-12-02 01:06 | DOGE-USDT-SWAP | 0.05890 | 0.05906/0.05854 | 0.05890 | — | 0.00056 | -0.0070% | B/venda@0.05906 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-02 01:06 | ARB-USDT-SWAP | 0.11573 | 0.11590/0.11450 | 0.11573 | — | 0.00184 | 0.0100% | B/venda@0.11639 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 01:06 | WLD-USDT-SWAP | 0.24190 | 0.24230/0.23990 | 0.24190 | res 0.25290 (ha 9 candles) | 0.00341 | -0.0337% | — | sem_zona |
| 2026-12-02 01:06 | SUI-USDT-SWAP | 0.66620 | 0.66710/0.65970 | 0.66620 | res 0.68990 (ha 9 candles) | 0.00754 | 0.0039% | — | sem_zona |
| 2026-12-02 01:06 | UNI-USDT-SWAP | 4.7890 | 4.8050/4.7510 | 4.7890 | res 4.9800 (ha 9 candles) | 0.06429 | -0.0028% | — | sem_zona |
| 2026-12-02 01:06 | LINK-USDT-SWAP | 8.9060 | 8.9400/8.8710 | 8.9060 | res 9.4120 (ha 18 candles) | 0.08736 | -0.0042% | B/compra@8.8810 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 02:06 | BTC-USDT-SWAP | 60119.9 | 60274.0/59793.1 | 59833.6 | — | 458.30 | 0.0054% | — | descartado_rr_baixo_setup_B |
| 2026-12-02 02:06 | ETH-USDT-SWAP | 1673.2 | 1677.6/1663.8 | 1664.2 | res 1726.4 (ha 16 candles) | 14.28 | 0.0031% | — | sem_zona |
| 2026-12-02 02:06 | SOL-USDT-SWAP | 72.75 | 72.93/72.38 | 72.42 | res 73.95 (ha 10 candles) | 0.61857 | 0.0060% | — | sem_zona |
| 2026-12-02 02:06 | XRP-USDT-SWAP | 0.94810 | 0.95070/0.94530 | 0.94560 | res 0.96180 (ha 8 candles) | 0.00746 | 0.0029% | — | zona_expirada_setup_B |
| 2026-12-02 02:06 | DOGE-USDT-SWAP | 0.05920 | 0.05935/0.05889 | 0.05890 | — | 0.00052 | -0.0092% | B/venda@0.05906 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-02 02:06 | ARB-USDT-SWAP | 0.11647 | 0.11731/0.11563 | 0.11573 | — | 0.00178 | 0.0100% | B/venda@0.11639 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-02 02:06 | WLD-USDT-SWAP | 0.24290 | 0.24390/0.24160 | 0.24190 | res 0.25290 (ha 10 candles) | 0.00318 | -0.0384% | — | sem_zona |
| 2026-12-02 02:06 | SUI-USDT-SWAP | 0.66940 | 0.67280/0.66570 | 0.66620 | res 0.68990 (ha 10 candles) | 0.00707 | 0.0025% | — | sem_zona |
| 2026-12-02 02:06 | UNI-USDT-SWAP | 4.8290 | 4.8520/4.7860 | 4.7890 | res 4.9800 (ha 10 candles) | 0.06079 | -0.0042% | — | sem_zona |
| 2026-12-02 02:06 | LINK-USDT-SWAP | 8.9680 | 8.9850/8.9050 | 8.9060 | res 9.4120 (ha 19 candles) | 0.08107 | -0.0046% | B/compra@8.8810 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 03:06 | BTC-USDT-SWAP | 59894.2 | 60242.7/59773.1 | 59833.6 | — | 439.34 | 0.0055% | — | sem_zona |
| 2026-12-02 03:06 | ETH-USDT-SWAP | 1669.5 | 1677.2/1665.6 | 1664.2 | res 1726.4 (ha 17 candles) | 13.53 | 0.0017% | — | sem_zona |
| 2026-12-02 03:06 | SOL-USDT-SWAP | 72.39 | 72.85/72.30 | 72.42 | res 73.95 (ha 11 candles) | 0.58929 | 0.0048% | — | sem_zona |
| 2026-12-02 03:06 | XRP-USDT-SWAP | 0.94610 | 0.94990/0.94550 | 0.94560 | res 0.96180 (ha 9 candles) | 0.00685 | 0.0020% | B/compra@0.94500 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 03:06 | DOGE-USDT-SWAP | 0.05933 | 0.05965/0.05917 | 0.05890 | — | 0.00050 | -0.0101% | — | invalidado_setup_B |
| 2026-12-02 03:06 | ARB-USDT-SWAP | 0.11582 | 0.11679/0.11545 | 0.11573 | — | 0.00168 | 0.0078% | — | descartado_rr_baixo_setup_B |
| 2026-12-02 03:06 | WLD-USDT-SWAP | 0.24190 | 0.24360/0.24150 | 0.24190 | res 0.25290 (ha 11 candles) | 0.00289 | -0.0383% | — | sem_zona |
| 2026-12-02 03:06 | SUI-USDT-SWAP | 0.66930 | 0.67140/0.66780 | 0.66620 | res 0.68990 (ha 11 candles) | 0.00643 | 0.0006% | — | sem_zona |
| 2026-12-02 03:06 | UNI-USDT-SWAP | 4.8100 | 4.8480/4.8030 | 4.7890 | res 4.9800 (ha 11 candles) | 0.05636 | -0.0034% | — | sem_zona |
| 2026-12-02 03:06 | LINK-USDT-SWAP | 8.9250 | 8.9910/8.9230 | 8.9060 | res 9.4120 (ha 20 candles) | 0.07786 | -0.0055% | B/compra@8.8810 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-02 04:06 | BTC-USDT-SWAP | 59862.8 | 59959.6/59733.3 | 59833.6 | — | 415.42 | 0.0051% | — | sem_zona |
| 2026-12-02 04:06 | ETH-USDT-SWAP | 1667.5 | 1672.0/1664.2 | 1664.2 | res 1726.4 (ha 18 candles) | 12.60 | 0.0019% | — | sem_zona |
| 2026-12-02 04:06 | SOL-USDT-SWAP | 72.40 | 72.48/72.11 | 72.42 | res 73.95 (ha 12 candles) | 0.57857 | 0.0041% | — | sem_zona |
| 2026-12-02 04:06 | XRP-USDT-SWAP | 0.94670 | 0.94720/0.94350 | 0.94560 | res 0.96180 (ha 10 candles) | 0.00649 | 0.0017% | — | descartado_rr_baixo_setup_B |
| 2026-12-02 04:06 | DOGE-USDT-SWAP | 0.05946 | 0.05957/0.05925 | 0.05890 | — | 0.00049 | -0.0079% | — | sem_zona |
| 2026-12-02 04:06 | ARB-USDT-SWAP | 0.11613 | 0.11628/0.11540 | 0.11573 | — | 0.00161 | 0.0083% | B/venda@0.11698 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 04:06 | WLD-USDT-SWAP | 0.24100 | 0.24260/0.24060 | 0.24190 | res 0.25290 (ha 12 candles) | 0.00279 | -0.0376% | — | sem_zona |
| 2026-12-02 04:06 | SUI-USDT-SWAP | 0.66870 | 0.67040/0.66740 | 0.66620 | res 0.68990 (ha 12 candles) | 0.00627 | -0.0016% | — | sem_zona |
| 2026-12-02 04:06 | UNI-USDT-SWAP | 4.8030 | 4.8220/4.7940 | 4.7890 | res 4.9800 (ha 12 candles) | 0.05314 | -0.0012% | — | sem_zona |
| 2026-12-02 04:06 | LINK-USDT-SWAP | 8.9050 | 8.9440/8.8910 | 8.9060 | res 9.4120 (ha 21 candles) | 0.07529 | -0.0055% | B/compra@8.8810 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-02 05:06 | BTC-USDT-SWAP | 60157.1 | 60210.0/59650.7 | 60157.1 | — | 426.06 | 0.0047% | B/compra@60339.6 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 05:06 | ETH-USDT-SWAP | 1676.4 | 1680.8/1661.2 | 1676.4 | res 1726.4 (ha 19 candles) | 13.04 | 0.0018% | — | sem_zona |
| 2026-12-02 05:06 | SOL-USDT-SWAP | 72.76 | 72.86/72.25 | 72.76 | res 72.93 (ha 3 candles) | 0.58714 | 0.0044% | — | sem_zona |
| 2026-12-02 05:06 | XRP-USDT-SWAP | 0.94570 | 0.94760/0.94300 | 0.94570 | res 0.95070 (ha 3 candles) | 0.00636 | 0.0018% | B/compra@0.94130 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 05:06 | DOGE-USDT-SWAP | 0.05946 | 0.05964/0.05923 | 0.05946 | — | 0.00049 | -0.0032% | — | sem_zona |
| 2026-12-02 05:06 | ARB-USDT-SWAP | 0.11614 | 0.11655/0.11551 | 0.11614 | — | 0.00151 | 0.0093% | B/venda@0.11698 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 05:06 | WLD-USDT-SWAP | 0.24150 | 0.24210/0.24040 | 0.24150 | res 0.24390 (ha 3 candles) | 0.00274 | -0.0327% | — | sem_zona |
| 2026-12-02 05:06 | SUI-USDT-SWAP | 0.67120 | 0.67170/0.66700 | 0.67120 | res 0.67280 (ha 3 candles) | 0.00617 | -0.0017% | — | sem_zona |
| 2026-12-02 05:06 | UNI-USDT-SWAP | 4.8160 | 4.8290/4.7820 | 4.8160 | res 4.8520 (ha 3 candles) | 0.05364 | 0.0014% | — | sem_zona |
| 2026-12-02 05:06 | LINK-USDT-SWAP | 8.9270 | 8.9340/8.8770 | 8.9270 | res 9.4120 (ha 22 candles) | 0.07543 | -0.0044% | — | confirmado_calibracao_setup_B |
| 2026-12-02 06:06 | BTC-USDT-SWAP | 60063.0 | 60728.6/59925.2 | 60157.1 | — | 438.45 | 0.0048% | — | invalidado_setup_B |
| 2026-12-02 06:06 | ETH-USDT-SWAP | 1679.2 | 1697.9/1675.3 | 1676.4 | res 1726.4 (ha 20 candles) | 13.40 | 0.0027% | — | sem_zona |
| 2026-12-02 06:06 | SOL-USDT-SWAP | 72.89 | 73.73/72.76 | 72.76 | res 72.93 (ha 4 candles) | 0.57786 | 0.0045% | — | sem_zona |
| 2026-12-02 06:06 | XRP-USDT-SWAP | 0.94710 | 0.95720/0.94560 | 0.94570 | res 0.95070 (ha 4 candles) | 0.00637 | 0.0036% | B/compra@0.94130 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 06:06 | DOGE-USDT-SWAP | 0.05956 | 0.06033/0.05945 | 0.05946 | — | 0.00050 | 0.0009% | B/venda@0.05984 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 06:06 | ARB-USDT-SWAP | 0.11737 | 0.11790/0.11615 | 0.11614 | — | 0.00140 | 0.0092% | B/venda@0.11698 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-02 06:06 | WLD-USDT-SWAP | 0.24310 | 0.24490/0.24140 | 0.24150 | res 0.24390 (ha 4 candles) | 0.00261 | -0.0377% | — | sem_zona |
| 2026-12-02 06:06 | SUI-USDT-SWAP | 0.67380 | 0.68120/0.67100 | 0.67120 | res 0.67280 (ha 4 candles) | 0.00615 | -0.0029% | A/compra@0.67280 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-02 06:06 | UNI-USDT-SWAP | 4.8500 | 4.9060/4.8140 | 4.8160 | res 4.8520 (ha 4 candles) | 0.05379 | 0.0029% | — | sem_zona |
| 2026-12-02 06:06 | LINK-USDT-SWAP | 8.9690 | 9.0340/8.9260 | 8.9270 | res 9.4120 (ha 23 candles) | 0.07621 | -0.0037% | B/compra@8.9610 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 07:06 | BTC-USDT-SWAP | 59686.0 | 60063.3/59615.4 | 60157.1 | — | 451.05 | 0.0067% | B/compra@59886.8 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 07:06 | ETH-USDT-SWAP | 1667.6 | 1679.3/1664.0 | 1676.4 | res 1726.4 (ha 21 candles) | 14.03 | 0.0046% | B/compra@1666.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 07:06 | SOL-USDT-SWAP | 72.34 | 72.90/72.18 | 72.76 | res 72.93 (ha 5 candles) | 0.60500 | 0.0045% | B/compra@72.16 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 07:06 | XRP-USDT-SWAP | 0.93990 | 0.94710/0.93770 | 0.94570 | res 0.95070 (ha 5 candles) | 0.00680 | 0.0041% | B/compra@0.94130 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-02 07:06 | DOGE-USDT-SWAP | 0.05907 | 0.05964/0.05895 | 0.05946 | — | 0.00053 | 0.0063% | B/venda@0.05984 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 07:06 | ARB-USDT-SWAP | 0.11711 | 0.11803/0.11682 | 0.11614 | — | 0.00133 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-02 07:06 | WLD-USDT-SWAP | 0.24070 | 0.24320/0.23970 | 0.24150 | res 0.24390 (ha 5 candles) | 0.00267 | -0.0398% | — | sem_zona |
| 2026-12-02 07:06 | SUI-USDT-SWAP | 0.66780 | 0.67480/0.66640 | 0.67120 | res 0.67280 (ha 5 candles) | 0.00621 | -0.0012% | — | invalidado_setup_A |
| 2026-12-02 07:06 | UNI-USDT-SWAP | 4.8190 | 4.8500/4.8000 | 4.8160 | res 4.8520 (ha 5 candles) | 0.05429 | 0.0051% | — | sem_zona |
| 2026-12-02 07:06 | LINK-USDT-SWAP | 8.9210 | 8.9700/8.9020 | 8.9270 | res 9.4120 (ha 24 candles) | 0.07700 | -0.0033% | — | invalidado_setup_B |
| 2026-12-02 08:06 | BTC-USDT-SWAP | 59623.5 | 59739.0/59560.0 | 60157.1 | — | 445.51 | 0.0086% | B/compra@59886.8 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 08:06 | ETH-USDT-SWAP | 1665.1 | 1669.1/1662.6 | 1676.4 | res 1726.4 (ha 22 candles) | 13.99 | 0.0061% | B/compra@1666.7 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-02 08:06 | SOL-USDT-SWAP | 72.27 | 72.52/72.18 | 72.76 | res 72.93 (ha 6 candles) | 0.60000 | 0.0044% | B/compra@72.16 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-02 08:06 | XRP-USDT-SWAP | 0.93790 | 0.94080/0.93650 | 0.94570 | res 0.95070 (ha 6 candles) | 0.00664 | 0.0033% | — | invalidado_setup_B |
| 2026-12-02 08:06 | DOGE-USDT-SWAP | 0.05889 | 0.05910/0.05877 | 0.05946 | — | 0.00053 | 0.0090% | B/venda@0.05984 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-02 08:06 | ARB-USDT-SWAP | 0.11653 | 0.11717/0.11624 | 0.11614 | — | 0.00129 | 0.0086% | B/venda@0.11639 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 08:06 | WLD-USDT-SWAP | 0.23980 | 0.24080/0.23900 | 0.24150 | res 0.24390 (ha 6 candles) | 0.00268 | -0.0388% | B/compra@0.23820 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 08:06 | SUI-USDT-SWAP | 0.66700 | 0.66850/0.66570 | 0.67120 | res 0.67280 (ha 6 candles) | 0.00608 | -0.0003% | — | sem_zona |
| 2026-12-02 08:06 | UNI-USDT-SWAP | 4.8140 | 4.8250/4.8020 | 4.8160 | res 4.8520 (ha 6 candles) | 0.05364 | 0.0070% | — | sem_zona |
| 2026-12-02 08:06 | LINK-USDT-SWAP | 8.8990 | 8.9290/8.8840 | 8.9270 | res 9.4120 (ha 25 candles) | 0.07664 | -0.0024% | B/compra@8.8810 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 09:06 | BTC-USDT-SWAP | 60000.7 | 60088.0/59612.0 | 60000.7 | — | 455.27 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-02 09:06 | ETH-USDT-SWAP | 1681.0 | 1684.5/1664.3 | 1681.0 | res 1697.9 (ha 3 candles) | 14.57 | 0.0074% | — | descartado_rr_baixo_setup_B |
| 2026-12-02 09:06 | SOL-USDT-SWAP | 72.53 | 72.66/72.16 | 72.53 | res 73.73 (ha 3 candles) | 0.59357 | 0.0065% | — | descartado_rr_baixo_setup_B |
| 2026-12-02 09:06 | XRP-USDT-SWAP | 0.94190 | 0.94410/0.93750 | 0.94190 | res 0.95720 (ha 3 candles) | 0.00672 | 0.0039% | B/compra@0.94500 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 09:06 | DOGE-USDT-SWAP | 0.05913 | 0.05925/0.05885 | 0.05913 | res 0.06033 (ha 3 candles) | 0.00052 | 0.0100% | B/venda@0.05984 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-02 09:06 | ARB-USDT-SWAP | 0.11771 | 0.11856/0.11640 | 0.11771 | — | 0.00136 | 0.0100% | — | invalidado_setup_B |
| 2026-12-02 09:06 | WLD-USDT-SWAP | 0.24210 | 0.24290/0.23950 | 0.24210 | res 0.24490 (ha 3 candles) | 0.00264 | -0.0413% | B/compra@0.23820 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 09:06 | SUI-USDT-SWAP | 0.67320 | 0.67500/0.66630 | 0.67320 | res 0.68120 (ha 3 candles) | 0.00625 | 0.0005% | — | sem_zona |
| 2026-12-02 09:06 | UNI-USDT-SWAP | 4.8910 | 4.9070/4.8130 | 4.8910 | res 4.8520 (ha 7 candles) | 0.05471 | 0.0081% | A/compra@4.8520 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-02 09:06 | LINK-USDT-SWAP | 8.9730 | 9.0020/8.8940 | 8.9730 | res 9.0340 (ha 3 candles) | 0.07700 | 0.0013% | — | descartado_rr_baixo_setup_B |
| 2026-12-02 10:06 | BTC-USDT-SWAP | 60001.9 | 60134.0/59909.5 | 60000.7 | — | 415.94 | 0.0100% | — | sem_zona |
| 2026-12-02 10:06 | ETH-USDT-SWAP | 1683.2 | 1686.7/1679.8 | 1681.0 | res 1697.9 (ha 4 candles) | 12.76 | 0.0077% | — | sem_zona |
| 2026-12-02 10:06 | SOL-USDT-SWAP | 72.37 | 72.76/72.31 | 72.53 | res 73.73 (ha 4 candles) | 0.54429 | 0.0085% | — | sem_zona |
| 2026-12-02 10:06 | XRP-USDT-SWAP | 0.94010 | 0.94390/0.93910 | 0.94190 | res 0.95720 (ha 4 candles) | 0.00596 | 0.0048% | — | invalidado_setup_B |
| 2026-12-02 10:06 | DOGE-USDT-SWAP | 0.05914 | 0.05939/0.05908 | 0.05913 | res 0.06033 (ha 4 candles) | 0.00048 | 0.0098% | B/venda@0.05984 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-02 10:06 | ARB-USDT-SWAP | 0.11724 | 0.11889/0.11723 | 0.11771 | — | 0.00128 | 0.0082% | B/venda@0.11698 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 10:06 | WLD-USDT-SWAP | 0.24260 | 0.24320/0.24170 | 0.24210 | res 0.24490 (ha 4 candles) | 0.00236 | -0.0391% | B/compra@0.23820 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-02 10:06 | SUI-USDT-SWAP | 0.67380 | 0.67580/0.67220 | 0.67320 | res 0.68120 (ha 4 candles) | 0.00555 | 0.0017% | — | sem_zona |
| 2026-12-02 10:06 | UNI-USDT-SWAP | 4.9230 | 4.9480/4.8840 | 4.8910 | res 4.8520 (ha 8 candles) | 0.05143 | 0.0095% | A/compra@4.8520 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-02 10:06 | LINK-USDT-SWAP | 8.9670 | 9.0010/8.9670 | 8.9730 | res 9.0340 (ha 4 candles) | 0.06507 | 0.0039% | B/compra@8.9610 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 11:06 | BTC-USDT-SWAP | 59822.6 | 60007.4/59751.0 | 60000.7 | — | 403.69 | 0.0100% | — | sem_zona |
| 2026-12-02 11:06 | ETH-USDT-SWAP | 1678.7 | 1685.5/1675.6 | 1681.0 | res 1697.9 (ha 5 candles) | 12.85 | 0.0078% | — | sem_zona |
| 2026-12-02 11:06 | SOL-USDT-SWAP | 72.42 | 72.52/72.05 | 72.53 | res 73.73 (ha 5 candles) | 0.55286 | 0.0100% | — | sem_zona |
| 2026-12-02 11:06 | XRP-USDT-SWAP | 0.93950 | 0.94080/0.93720 | 0.94190 | res 0.95720 (ha 5 candles) | 0.00594 | 0.0048% | — | sem_zona |
| 2026-12-02 11:06 | DOGE-USDT-SWAP | 0.05939 | 0.05950/0.05898 | 0.05913 | res 0.06033 (ha 5 candles) | 0.00049 | 0.0098% | B/venda@0.05984 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-02 11:06 | ARB-USDT-SWAP | 0.11876 | 0.11898/0.11682 | 0.11771 | — | 0.00135 | 0.0100% | — | invalidado_setup_B |
| 2026-12-02 11:06 | WLD-USDT-SWAP | 0.24410 | 0.24450/0.24150 | 0.24210 | res 0.24490 (ha 5 candles) | 0.00244 | -0.0307% | B/compra@0.23820 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-02 11:06 | SUI-USDT-SWAP | 0.67440 | 0.67680/0.67090 | 0.67320 | res 0.68120 (ha 5 candles) | 0.00569 | 0.0042% | — | sem_zona |
| 2026-12-02 11:06 | UNI-USDT-SWAP | 4.9260 | 4.9520/4.8920 | 4.8910 | res 4.8520 (ha 9 candles) | 0.05314 | 0.0094% | A/compra@4.8520 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-02 11:06 | LINK-USDT-SWAP | 8.9850 | 9.0140/8.9430 | 8.9730 | res 9.0340 (ha 5 candles) | 0.06621 | 0.0047% | B/compra@8.9610 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-02 12:06 | BTC-USDT-SWAP | 59581.1 | 59888.9/59194.6 | 60000.7 | — | 431.34 | 0.0090% | — | sem_zona |
| 2026-12-02 12:06 | ETH-USDT-SWAP | 1669.2 | 1680.0/1656.8 | 1681.0 | res 1697.9 (ha 6 candles) | 13.92 | 0.0062% | — | sem_zona |
| 2026-12-02 12:06 | SOL-USDT-SWAP | 72.23 | 72.53/71.77 | 72.53 | res 73.73 (ha 6 candles) | 0.58286 | 0.0100% | — | sem_zona |
| 2026-12-02 12:06 | XRP-USDT-SWAP | 0.93980 | 0.94350/0.93330 | 0.94190 | res 0.95720 (ha 6 candles) | 0.00644 | 0.0042% | — | sem_zona |
| 2026-12-02 12:06 | DOGE-USDT-SWAP | 0.05913 | 0.05946/0.05881 | 0.05913 | res 0.06033 (ha 6 candles) | 0.00051 | 0.0092% | B/venda@0.05984 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-02 12:06 | ARB-USDT-SWAP | 0.11856 | 0.11926/0.11721 | 0.11771 | — | 0.00145 | 0.0100% | — | sem_zona |
| 2026-12-02 12:06 | WLD-USDT-SWAP | 0.24440 | 0.24600/0.24110 | 0.24210 | res 0.24490 (ha 6 candles) | 0.00266 | -0.0223% | B/compra@0.23820 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-02 12:06 | SUI-USDT-SWAP | 0.67410 | 0.67780/0.66710 | 0.67320 | res 0.68120 (ha 6 candles) | 0.00619 | 0.0067% | — | sem_zona |
| 2026-12-02 12:06 | UNI-USDT-SWAP | 4.9100 | 4.9420/4.8610 | 4.8910 | res 4.8520 (ha 10 candles) | 0.05686 | 0.0079% | A/compra@4.8520 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-02 12:06 | LINK-USDT-SWAP | 8.9630 | 9.0010/8.8910 | 8.9730 | res 9.0340 (ha 6 candles) | 0.06943 | 0.0038% | B/compra@8.9610 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-02 13:06 | BTC-USDT-SWAP | 59671.8 | 59724.0/59181.0 | 59671.8 | — | 452.62 | 0.0064% | — | sem_zona |
| 2026-12-02 13:06 | ETH-USDT-SWAP | 1667.0 | 1669.2/1655.1 | 1667.0 | res 1686.7 (ha 3 candles) | 14.35 | 0.0052% | — | sem_zona |
| 2026-12-02 13:06 | SOL-USDT-SWAP | 72.21 | 72.26/71.63 | 72.21 | res 73.73 (ha 7 candles) | 0.58786 | 0.0098% | — | sem_zona |
| 2026-12-02 13:06 | XRP-USDT-SWAP | 0.93550 | 0.93970/0.93180 | 0.93550 | res 0.95720 (ha 7 candles) | 0.00651 | 0.0014% | B/compra@0.93230 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 13:06 | DOGE-USDT-SWAP | 0.05882 | 0.05913/0.05834 | 0.05882 | res 0.06033 (ha 7 candles) | 0.00054 | 0.0094% | B/venda@0.05984 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-02 13:06 | ARB-USDT-SWAP | 0.11771 | 0.11855/0.11654 | 0.11771 | res 0.11731 (ha 11 candles) | 0.00151 | 0.0094% | A/compra@0.11731 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-02 13:06 | WLD-USDT-SWAP | 0.24170 | 0.24440/0.23930 | 0.24170 | res 0.24490 (ha 7 candles) | 0.00282 | -0.0145% | B/compra@0.23820 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-02 13:06 | SUI-USDT-SWAP | 0.66950 | 0.67400/0.66360 | 0.66950 | res 0.68120 (ha 7 candles) | 0.00663 | 0.0070% | — | sem_zona |
| 2026-12-02 13:06 | UNI-USDT-SWAP | 4.8560 | 4.9090/4.8060 | 4.8560 | res 4.8520 (ha 11 candles) | 0.06136 | 0.0042% | A/compra@4.8520 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-02 13:06 | LINK-USDT-SWAP | 8.9580 | 8.9680/8.8840 | 8.9580 | — | 0.07293 | 0.0040% | — | zona_expirada_setup_B |
| 2026-12-02 14:06 | BTC-USDT-SWAP | 59730.1 | 60179.8/59483.4 | 59671.8 | — | 464.43 | 0.0061% | — | sem_zona |
| 2026-12-02 14:06 | ETH-USDT-SWAP | 1672.0 | 1683.8/1661.5 | 1667.0 | res 1686.7 (ha 4 candles) | 14.83 | 0.0043% | — | sem_zona |
| 2026-12-02 14:06 | SOL-USDT-SWAP | 72.46 | 72.89/71.90 | 72.21 | res 73.73 (ha 8 candles) | 0.61500 | 0.0087% | — | sem_zona |
| 2026-12-02 14:06 | XRP-USDT-SWAP | 0.93780 | 0.94330/0.93290 | 0.93550 | res 0.95720 (ha 8 candles) | 0.00671 | 0.0009% | B/compra@0.93230 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-02 14:06 | DOGE-USDT-SWAP | 0.05899 | 0.05933/0.05859 | 0.05882 | res 0.05950 (ha 3 candles) | 0.00054 | 0.0090% | — | zona_expirada_setup_B |
| 2026-12-02 14:06 | ARB-USDT-SWAP | 0.11841 | 0.11984/0.11693 | 0.11771 | res 0.11731 (ha 12 candles) | 0.00166 | 0.0086% | A/compra@0.11731 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-02 14:06 | WLD-USDT-SWAP | 0.24280 | 0.24510/0.23970 | 0.24170 | res 0.24490 (ha 8 candles) | 0.00304 | -0.0156% | B/compra@0.23820 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-02 14:06 | SUI-USDT-SWAP | 0.67150 | 0.67640/0.66570 | 0.66950 | res 0.68120 (ha 8 candles) | 0.00695 | 0.0070% | — | sem_zona |
| 2026-12-02 14:06 | UNI-USDT-SWAP | 4.8590 | 4.9000/4.8090 | 4.8560 | res 4.9520 (ha 3 candles) | 0.06421 | -0.0004% | — | zona_expirada_setup_A |
| 2026-12-02 14:06 | LINK-USDT-SWAP | 8.9530 | 9.0030/8.8990 | 8.9580 | — | 0.07564 | 0.0033% | B/compra@8.9860 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 15:06 | BTC-USDT-SWAP | 59546.3 | 59759.9/59337.0 | 59671.8 | — | 462.85 | 0.0069% | — | sem_zona |
| 2026-12-02 15:06 | ETH-USDT-SWAP | 1667.7 | 1672.6/1661.1 | 1667.0 | res 1686.7 (ha 5 candles) | 14.67 | 0.0046% | — | sem_zona |
| 2026-12-02 15:06 | SOL-USDT-SWAP | 72.11 | 72.50/72.04 | 72.21 | res 73.73 (ha 9 candles) | 0.59786 | 0.0083% | — | sem_zona |
| 2026-12-02 15:06 | XRP-USDT-SWAP | 0.93710 | 0.94000/0.93320 | 0.93550 | res 0.95720 (ha 9 candles) | 0.00670 | 0.0007% | B/compra@0.93230 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-02 15:06 | DOGE-USDT-SWAP | 0.05883 | 0.05907/0.05875 | 0.05882 | res 0.05950 (ha 4 candles) | 0.00052 | 0.0100% | — | sem_zona |
| 2026-12-02 15:06 | ARB-USDT-SWAP | 0.11802 | 0.11913/0.11780 | 0.11771 | res 0.11731 (ha 13 candles) | 0.00165 | 0.0084% | A/compra@0.11731 (1t/1c) | zona_mapeada_setup_A |
| 2026-12-02 15:06 | WLD-USDT-SWAP | 0.24340 | 0.24390/0.24140 | 0.24170 | res 0.24600 (ha 3 candles) | 0.00305 | -0.0166% | B/compra@0.23820 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-02 15:06 | SUI-USDT-SWAP | 0.67070 | 0.67220/0.66780 | 0.66950 | res 0.67780 (ha 3 candles) | 0.00674 | 0.0085% | — | sem_zona |
| 2026-12-02 15:06 | UNI-USDT-SWAP | 4.8600 | 4.8790/4.8330 | 4.8560 | res 4.9520 (ha 4 candles) | 0.06364 | -0.0020% | — | sem_zona |
| 2026-12-02 15:06 | LINK-USDT-SWAP | 8.9510 | 8.9720/8.9130 | 8.9580 | — | 0.07493 | 0.0000% | — | invalidado_setup_B |
| 2026-12-02 16:06 | BTC-USDT-SWAP | 59385.3 | 59594.0/59319.5 | 59671.8 | — | 448.11 | 0.0080% | — | sem_zona |
| 2026-12-02 16:06 | ETH-USDT-SWAP | 1664.0 | 1670.8/1662.4 | 1667.0 | res 1686.7 (ha 6 candles) | 14.29 | 0.0046% | — | sem_zona |
| 2026-12-02 16:06 | SOL-USDT-SWAP | 71.98 | 72.20/71.76 | 72.21 | res 73.73 (ha 10 candles) | 0.59000 | 0.0078% | — | sem_zona |
| 2026-12-02 16:06 | XRP-USDT-SWAP | 0.93350 | 0.93730/0.93200 | 0.93550 | res 0.95720 (ha 10 candles) | 0.00669 | 0.0012% | — | zona_expirada_setup_B |
| 2026-12-02 16:06 | DOGE-USDT-SWAP | 0.05858 | 0.05890/0.05843 | 0.05882 | res 0.05950 (ha 5 candles) | 0.00052 | 0.0100% | — | sem_zona |
| 2026-12-02 16:06 | ARB-USDT-SWAP | 0.11754 | 0.11811/0.11725 | 0.11771 | res 0.11731 (ha 14 candles) | 0.00159 | 0.0100% | A/compra@0.11731 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-02 16:06 | WLD-USDT-SWAP | 0.24120 | 0.24330/0.24020 | 0.24170 | res 0.24600 (ha 4 candles) | 0.00311 | -0.0166% | — | zona_expirada_setup_B |
| 2026-12-02 16:06 | SUI-USDT-SWAP | 0.66710 | 0.67060/0.66520 | 0.66950 | res 0.67780 (ha 4 candles) | 0.00662 | 0.0096% | — | sem_zona |
| 2026-12-02 16:06 | UNI-USDT-SWAP | 4.8310 | 4.8630/4.8150 | 4.8560 | res 4.9520 (ha 5 candles) | 0.06236 | -0.0035% | — | sem_zona |
| 2026-12-02 16:06 | LINK-USDT-SWAP | 8.9280 | 8.9670/8.9180 | 8.9580 | — | 0.07271 | -0.0007% | B/compra@8.9610 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 17:06 | BTC-USDT-SWAP | 59772.6 | 59829.3/59375.2 | 59772.6 | — | 447.00 | 0.0080% | B/compra@59886.8 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 17:06 | ETH-USDT-SWAP | 1677.0 | 1678.8/1663.8 | 1677.0 | res 1686.7 (ha 7 candles) | 14.53 | 0.0048% | B/compra@1666.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 17:06 | SOL-USDT-SWAP | 72.71 | 72.82/71.97 | 72.71 | res 72.89 (ha 3 candles) | 0.61143 | 0.0076% | — | sem_zona |
| 2026-12-02 17:06 | XRP-USDT-SWAP | 0.94050 | 0.94240/0.93330 | 0.94050 | res 0.95720 (ha 11 candles) | 0.00703 | 0.0027% | B/compra@0.94500 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 17:06 | DOGE-USDT-SWAP | 0.05889 | 0.05900/0.05857 | 0.05889 | res 0.05950 (ha 6 candles) | 0.00052 | 0.0100% | — | sem_zona |
| 2026-12-02 17:06 | ARB-USDT-SWAP | 0.11857 | 0.11904/0.11748 | 0.11857 | res 0.11984 (ha 3 candles) | 0.00161 | 0.0100% | — | descartado_rr_baixo_setup_A |
| 2026-12-02 17:06 | WLD-USDT-SWAP | 0.24280 | 0.24350/0.24100 | 0.24280 | res 0.24600 (ha 5 candles) | 0.00314 | -0.0187% | — | sem_zona |
| 2026-12-02 17:06 | SUI-USDT-SWAP | 0.67080 | 0.67310/0.66690 | 0.67080 | res 0.67780 (ha 5 candles) | 0.00681 | 0.0100% | — | sem_zona |
| 2026-12-02 17:06 | UNI-USDT-SWAP | 4.8740 | 4.8880/4.8290 | 4.8740 | res 4.9520 (ha 6 candles) | 0.06336 | -0.0017% | — | sem_zona |
| 2026-12-02 17:06 | LINK-USDT-SWAP | 9.0060 | 9.0220/8.9250 | 9.0060 | — | 0.07479 | 0.0015% | — | descartado_rr_baixo_setup_B |
| 2026-12-02 18:06 | BTC-USDT-SWAP | 59625.5 | 59824.8/59602.1 | 59772.6 | — | 446.74 | 0.0070% | — | invalidado_setup_B |
| 2026-12-02 18:06 | ETH-USDT-SWAP | 1673.0 | 1680.4/1672.6 | 1677.0 | res 1686.7 (ha 8 candles) | 14.53 | 0.0047% | B/compra@1666.7 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 18:06 | SOL-USDT-SWAP | 72.46 | 72.86/72.40 | 72.71 | res 72.89 (ha 4 candles) | 0.61786 | 0.0081% | B/compra@72.16 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 18:06 | XRP-USDT-SWAP | 0.93980 | 0.94320/0.93910 | 0.94050 | res 0.95720 (ha 12 candles) | 0.00706 | 0.0038% | B/compra@0.94500 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 18:06 | DOGE-USDT-SWAP | 0.05887 | 0.05910/0.05877 | 0.05889 | res 0.05950 (ha 7 candles) | 0.00052 | 0.0100% | — | sem_zona |
| 2026-12-02 18:06 | ARB-USDT-SWAP | 0.11815 | 0.11944/0.11805 | 0.11857 | res 0.11984 (ha 4 candles) | 0.00165 | 0.0100% | — | sem_zona |
| 2026-12-02 18:06 | WLD-USDT-SWAP | 0.24370 | 0.24620/0.24200 | 0.24280 | res 0.24600 (ha 6 candles) | 0.00330 | -0.0204% | — | sem_zona |
| 2026-12-02 18:06 | SUI-USDT-SWAP | 0.67340 | 0.67720/0.66960 | 0.67080 | res 0.67780 (ha 6 candles) | 0.00714 | 0.0100% | — | sem_zona |
| 2026-12-02 18:06 | UNI-USDT-SWAP | 4.8600 | 4.9010/4.8570 | 4.8740 | res 4.9520 (ha 7 candles) | 0.06450 | 0.0000% | — | sem_zona |
| 2026-12-02 18:06 | LINK-USDT-SWAP | 8.9650 | 9.0270/8.9620 | 9.0060 | — | 0.07564 | 0.0059% | B/compra@8.9860 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 19:06 | BTC-USDT-SWAP | 59133.0 | 59637.0/58931.6 | 59772.6 | — | 457.18 | 0.0056% | B/compra@58903.8 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 19:06 | ETH-USDT-SWAP | 1657.4 | 1673.2/1647.1 | 1677.0 | res 1686.7 (ha 9 candles) | 14.99 | 0.0036% | — | invalidado_setup_B |
| 2026-12-02 19:06 | SOL-USDT-SWAP | 71.56 | 72.50/71.20 | 72.71 | res 72.89 (ha 5 candles) | 0.66714 | 0.0072% | — | invalidado_setup_B |
| 2026-12-02 19:06 | XRP-USDT-SWAP | 0.93380 | 0.94030/0.92770 | 0.94050 | res 0.95720 (ha 13 candles) | 0.00763 | 0.0025% | B/compra@0.94500 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-02 19:06 | DOGE-USDT-SWAP | 0.05840 | 0.05889/0.05797 | 0.05889 | res 0.05950 (ha 8 candles) | 0.00056 | 0.0100% | — | sem_zona |
| 2026-12-02 19:06 | ARB-USDT-SWAP | 0.11757 | 0.11850/0.11649 | 0.11857 | res 0.11984 (ha 5 candles) | 0.00172 | 0.0100% | — | sem_zona |
| 2026-12-02 19:06 | WLD-USDT-SWAP | 0.24160 | 0.24390/0.23870 | 0.24280 | res 0.24600 (ha 7 candles) | 0.00355 | -0.0231% | — | sem_zona |
| 2026-12-02 19:06 | SUI-USDT-SWAP | 0.66860 | 0.67370/0.66310 | 0.67080 | res 0.67780 (ha 7 candles) | 0.00756 | 0.0085% | — | sem_zona |
| 2026-12-02 19:06 | UNI-USDT-SWAP | 4.8230 | 4.8700/4.7810 | 4.8740 | res 4.9520 (ha 8 candles) | 0.06750 | -0.0015% | — | sem_zona |
| 2026-12-02 19:06 | LINK-USDT-SWAP | 8.9230 | 8.9670/8.8580 | 9.0060 | — | 0.07936 | 0.0047% | B/compra@8.9860 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 20:06 | BTC-USDT-SWAP | 59173.5 | 59414.4/59125.5 | 59772.6 | — | 420.43 | 0.0037% | B/compra@58903.8 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 20:06 | ETH-USDT-SWAP | 1657.3 | 1664.1/1656.6 | 1677.0 | res 1686.7 (ha 10 candles) | 13.91 | 0.0040% | B/compra@1647.1 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 20:06 | SOL-USDT-SWAP | 71.32 | 71.76/71.28 | 72.71 | res 72.89 (ha 6 candles) | 0.63214 | 0.0063% | B/compra@71.00 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 20:06 | XRP-USDT-SWAP | 0.93320 | 0.93570/0.93170 | 0.94050 | res 0.95720 (ha 14 candles) | 0.00709 | 0.0025% | B/compra@0.94500 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-02 20:06 | DOGE-USDT-SWAP | 0.05822 | 0.05847/0.05816 | 0.05889 | res 0.05950 (ha 9 candles) | 0.00051 | 0.0100% | — | sem_zona |
| 2026-12-02 20:06 | ARB-USDT-SWAP | 0.11745 | 0.11784/0.11701 | 0.11857 | res 0.11984 (ha 6 candles) | 0.00165 | 0.0096% | — | sem_zona |
| 2026-12-02 20:06 | WLD-USDT-SWAP | 0.24130 | 0.24290/0.24080 | 0.24280 | res 0.24600 (ha 8 candles) | 0.00345 | -0.0207% | — | sem_zona |
| 2026-12-02 20:06 | SUI-USDT-SWAP | 0.66710 | 0.67100/0.66700 | 0.67080 | res 0.67780 (ha 8 candles) | 0.00711 | 0.0060% | — | sem_zona |
| 2026-12-02 20:06 | UNI-USDT-SWAP | 4.7990 | 4.8390/4.7880 | 4.8740 | res 4.9520 (ha 9 candles) | 0.06457 | 0.0024% | — | sem_zona |
| 2026-12-02 20:06 | LINK-USDT-SWAP | 8.9020 | 8.9500/8.9000 | 9.0060 | — | 0.07521 | 0.0053% | B/compra@8.9860 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-02 21:06 | BTC-USDT-SWAP | 58904.3 | 59211.6/58750.0 | 58904.3 | sup 59181.0 (ha 8 candles) | 421.41 | 0.0025% | B/compra@58903.8 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-02 21:06 | ETH-USDT-SWAP | 1646.3 | 1657.7/1636.0 | 1646.3 | — | 14.36 | 0.0029% | B/compra@1647.1 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-02 21:06 | SOL-USDT-SWAP | 70.50 | 71.35/70.33 | 70.50 | res 72.86 (ha 3 candles) | 0.65357 | 0.0030% | — | invalidado_setup_B |
| 2026-12-02 21:06 | XRP-USDT-SWAP | 0.92660 | 0.93380/0.92340 | 0.92660 | res 0.94320 (ha 3 candles) | 0.00716 | -0.0017% | B/compra@0.94500 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-02 21:06 | DOGE-USDT-SWAP | 0.05774 | 0.05822/0.05741 | 0.05774 | — | 0.00052 | 0.0088% | B/compra@0.05764 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 21:06 | ARB-USDT-SWAP | 0.11615 | 0.11778/0.11530 | 0.11615 | res 0.11944 (ha 3 candles) | 0.00174 | 0.0064% | — | sem_zona |
| 2026-12-02 21:06 | WLD-USDT-SWAP | 0.23930 | 0.24130/0.23670 | 0.23930 | res 0.24620 (ha 3 candles) | 0.00353 | -0.0223% | B/compra@0.23680 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 21:06 | SUI-USDT-SWAP | 0.65840 | 0.66750/0.65430 | 0.65840 | res 0.67720 (ha 3 candles) | 0.00746 | 0.0011% | B/compra@0.65310 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 21:06 | UNI-USDT-SWAP | 4.7330 | 4.7980/4.7070 | 4.7330 | res 4.9010 (ha 3 candles) | 0.06757 | 0.0016% | — | sem_zona |
| 2026-12-02 21:06 | LINK-USDT-SWAP | 8.8460 | 8.9080/8.7720 | 8.8460 | — | 0.08007 | 0.0052% | B/compra@8.9860 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-02 22:06 | BTC-USDT-SWAP | 59235.9 | 59264.2/58904.3 | 58904.3 | sup 59181.0 (ha 9 candles) | 434.33 | 0.0023% | — | invalidado_tendencia_virou_setup_B |
| 2026-12-02 22:06 | ETH-USDT-SWAP | 1658.0 | 1659.0/1645.8 | 1646.3 | — | 14.84 | 0.0036% | — | descartado_rr_baixo_setup_B |
| 2026-12-02 22:06 | SOL-USDT-SWAP | 70.91 | 70.98/70.37 | 70.50 | res 72.86 (ha 4 candles) | 0.67286 | 0.0001% | — | sem_zona |
| 2026-12-02 22:06 | XRP-USDT-SWAP | 0.92990 | 0.93180/0.92600 | 0.92660 | res 0.94320 (ha 4 candles) | 0.00726 | -0.0046% | B/compra@0.94500 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-02 22:06 | DOGE-USDT-SWAP | 0.05789 | 0.05796/0.05763 | 0.05774 | — | 0.00052 | 0.0032% | — | descartado_rr_baixo_setup_B |
| 2026-12-02 22:06 | ARB-USDT-SWAP | 0.11795 | 0.11800/0.11615 | 0.11615 | res 0.11944 (ha 4 candles) | 0.00180 | 0.0087% | — | sem_zona |
| 2026-12-02 22:06 | WLD-USDT-SWAP | 0.24120 | 0.24200/0.23850 | 0.23930 | res 0.24620 (ha 4 candles) | 0.00365 | -0.0284% | B/compra@0.23680 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 22:06 | SUI-USDT-SWAP | 0.66210 | 0.66280/0.65680 | 0.65840 | res 0.67720 (ha 4 candles) | 0.00769 | 0.0004% | B/compra@0.65310 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-02 22:06 | UNI-USDT-SWAP | 4.7960 | 4.7980/4.7320 | 4.7330 | res 4.9010 (ha 4 candles) | 0.07064 | 0.0009% | — | sem_zona |
| 2026-12-02 22:06 | LINK-USDT-SWAP | 8.8680 | 8.8760/8.8180 | 8.8460 | — | 0.08100 | 0.0048% | B/compra@8.9860 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-02 23:06 | BTC-USDT-SWAP | 59503.6 | 59599.4/59092.5 | 58904.3 | sup 59181.0 (ha 10 candles) | 436.54 | 0.0033% | — | sem_zona |
| 2026-12-02 23:06 | ETH-USDT-SWAP | 1666.9 | 1669.0/1654.5 | 1646.3 | — | 14.43 | 0.0035% | B/compra@1666.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-02 23:06 | SOL-USDT-SWAP | 71.29 | 71.49/70.75 | 70.50 | res 72.86 (ha 5 candles) | 0.69000 | -0.0015% | — | sem_zona |
| 2026-12-02 23:06 | XRP-USDT-SWAP | 0.93270 | 0.93440/0.92690 | 0.92660 | res 0.94320 (ha 5 candles) | 0.00733 | -0.0069% | B/compra@0.94500 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-02 23:06 | DOGE-USDT-SWAP | 0.05819 | 0.05825/0.05773 | 0.05774 | — | 0.00053 | -0.0010% | — | sem_zona |
| 2026-12-02 23:06 | ARB-USDT-SWAP | 0.11785 | 0.11835/0.11704 | 0.11615 | res 0.11944 (ha 5 candles) | 0.00174 | 0.0081% | — | sem_zona |
| 2026-12-02 23:06 | WLD-USDT-SWAP | 0.24290 | 0.24370/0.24030 | 0.23930 | res 0.24620 (ha 5 candles) | 0.00365 | -0.0336% | B/compra@0.23680 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-02 23:06 | SUI-USDT-SWAP | 0.66510 | 0.66710/0.65930 | 0.65840 | res 0.67720 (ha 5 candles) | 0.00762 | 0.0004% | B/compra@0.65310 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-02 23:06 | UNI-USDT-SWAP | 4.8210 | 4.8430/4.7720 | 4.7330 | res 4.9010 (ha 5 candles) | 0.06900 | 0.0004% | — | sem_zona |
| 2026-12-02 23:06 | LINK-USDT-SWAP | 8.9190 | 8.9340/8.8490 | 8.8460 | — | 0.07936 | 0.0046% | B/compra@8.9860 (0t/5c) | zona_mapeada_setup_B |
