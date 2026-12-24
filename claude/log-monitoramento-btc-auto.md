# Log de Monitoramento Automatico -- Multi-Par (script gratuito, GitHub Actions)

> Gerado por script Python sem LLM (ver monitor/fetch_and_check.py). Fonte: OKX. Cobre os pares em PAIRS (configuracao no topo do script) -- BTC-USDT-SWAP e os demais adicionados na expansao de 07/09/2026. Leitura e MECANICA (regras objetivas da secao 4 do plano), sem a prosa qualitativa que o Claude gerava -- cole este log numa conversa do Claude se quiser a leitura interpretativa.

| Data/Hora (BRT) | Par | Close 1h | High/Low 1h | Close 4h | Swing 1h ref | ATR 1h | Funding | Zona ativa | Status checklist |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-22 18:06 | BTC-USDT-SWAP | 47038.1 | 47088.9/45406.1 | 45425.7 | — | 504.37 | 0.0081% | — | sem_zona |
| 2026-12-22 18:06 | ETH-USDT-SWAP | 1524.8 | 1526.1/1478.2 | 1481.9 | sup 1455.5 (ha 3 candles) | 18.73 | 0.0030% | — | invalidado_setup_B |
| 2026-12-22 18:06 | SOL-USDT-SWAP | 59.88 | 59.89/57.84 | 57.92 | sup 56.77 (ha 3 candles) | 0.72286 | 0.0052% | — | invalidado_setup_B |
| 2026-12-22 18:06 | XRP-USDT-SWAP | 0.76860 | 0.76880/0.74550 | 0.74580 | — | 0.00747 | 0.0061% | B/compra@0.77370 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 18:06 | DOGE-USDT-SWAP | 0.05031 | 0.05032/0.04825 | 0.04836 | res 0.04811 (ha 9 candles) | 0.00066 | 0.0100% | B/compra@0.04722 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-22 18:06 | ARB-USDT-SWAP | 0.10513 | 0.10517/0.10090 | 0.10104 | res 0.10288 (ha 11 candles) | 0.00143 | -0.0043% | A/compra@0.10288 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-22 18:06 | WLD-USDT-SWAP | 0.24300 | 0.24300/0.23550 | 0.23560 | — | 0.00788 | -0.0478% | — | sem_zona |
| 2026-12-22 18:06 | SUI-USDT-SWAP | 0.56780 | 0.56820/0.54990 | 0.55200 | res 0.56270 (ha 9 candles) | 0.00671 | 0.0088% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 18:06 | UNI-USDT-SWAP | 4.3600 | 4.3650/4.2280 | 4.2380 | — | 0.05771 | 0.0044% | B/compra@4.3270 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 18:06 | LINK-USDT-SWAP | 7.8090 | 7.8160/7.5770 | 7.5940 | sup 7.4740 (ha 13 candles) | 0.08793 | 0.0100% | — | invalidado_setup_B |
| 2026-12-22 19:06 | BTC-USDT-SWAP | 48018.7 | 48222.0/46850.0 | 45425.7 | — | 583.24 | 0.0096% | B/venda@48287.9 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 19:06 | ETH-USDT-SWAP | 1549.6 | 1555.5/1520.2 | 1481.9 | sup 1455.5 (ha 4 candles) | 20.42 | 0.0044% | B/venda@1541.5 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 19:06 | SOL-USDT-SWAP | 61.15 | 61.38/59.54 | 57.92 | sup 56.77 (ha 4 candles) | 0.81143 | 0.0091% | B/venda@61.57 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 19:06 | XRP-USDT-SWAP | 0.78550 | 0.78690/0.76610 | 0.74580 | — | 0.00857 | 0.0076% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 19:06 | DOGE-USDT-SWAP | 0.05137 | 0.05142/0.05016 | 0.04836 | res 0.04811 (ha 10 candles) | 0.00072 | 0.0100% | B/compra@0.04722 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-22 19:06 | ARB-USDT-SWAP | 0.10857 | 0.10888/0.10477 | 0.10104 | res 0.10288 (ha 12 candles) | 0.00167 | 0.0015% | A/compra@0.10288 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-22 19:06 | WLD-USDT-SWAP | 0.24810 | 0.24850/0.24230 | 0.23560 | — | 0.00793 | -0.0513% | — | sem_zona |
| 2026-12-22 19:06 | SUI-USDT-SWAP | 0.58090 | 0.58270/0.56550 | 0.55200 | res 0.56270 (ha 10 candles) | 0.00766 | 0.0086% | A/compra@0.56270 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-22 19:06 | UNI-USDT-SWAP | 4.4770 | 4.4930/4.3390 | 4.2380 | — | 0.06643 | 0.0080% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 19:06 | LINK-USDT-SWAP | 7.9600 | 7.9920/7.7900 | 7.5940 | sup 7.4740 (ha 3 candles) | 0.09879 | 0.0100% | — | sem_zona |
| 2026-12-22 20:06 | BTC-USDT-SWAP | 48734.7 | 49577.9/47936.0 | 45425.7 | — | 640.81 | 0.0100% | — | invalidado_setup_B |
| 2026-12-22 20:06 | ETH-USDT-SWAP | 1565.8 | 1584.6/1545.3 | 1481.9 | sup 1455.5 (ha 5 candles) | 21.00 | 0.0074% | — | invalidado_setup_B |
| 2026-12-22 20:06 | SOL-USDT-SWAP | 61.76 | 62.47/60.85 | 57.92 | sup 56.77 (ha 5 candles) | 0.85929 | 0.0100% | B/venda@61.57 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-22 20:06 | XRP-USDT-SWAP | 0.78930 | 0.80120/0.77930 | 0.74580 | — | 0.00951 | 0.0100% | B/venda@0.79190 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 20:06 | DOGE-USDT-SWAP | 0.05168 | 0.05258/0.05095 | 0.04836 | res 0.04811 (ha 11 candles) | 0.00078 | 0.0100% | B/compra@0.04722 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-22 20:06 | ARB-USDT-SWAP | 0.11024 | 0.11150/0.10817 | 0.10104 | res 0.10288 (ha 13 candles) | 0.00179 | 0.0062% | A/compra@0.10288 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-22 20:06 | WLD-USDT-SWAP | 0.25430 | 0.25610/0.24740 | 0.23560 | — | 0.00774 | -0.0551% | — | sem_zona |
| 2026-12-22 20:06 | SUI-USDT-SWAP | 0.58720 | 0.59620/0.57940 | 0.55200 | res 0.56270 (ha 11 candles) | 0.00824 | 0.0095% | A/compra@0.56270 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-22 20:06 | UNI-USDT-SWAP | 4.4680 | 4.5520/4.4470 | 4.2380 | — | 0.06750 | 0.0093% | — | sem_zona |
| 2026-12-22 20:06 | LINK-USDT-SWAP | 8.0020 | 8.1170/7.9120 | 7.5940 | sup 7.4740 (ha 4 candles) | 0.10407 | 0.0100% | — | sem_zona |
| 2026-12-22 21:06 | BTC-USDT-SWAP | 48024.7 | 48779.7/47921.5 | 48024.7 | — | 673.46 | 0.0100% | — | sem_zona |
| 2026-12-22 21:06 | ETH-USDT-SWAP | 1546.3 | 1567.3/1542.5 | 1546.3 | sup 1455.5 (ha 6 candles) | 21.53 | 0.0091% | — | sem_zona |
| 2026-12-22 21:06 | SOL-USDT-SWAP | 60.39 | 61.82/60.32 | 60.39 | sup 56.77 (ha 6 candles) | 0.93071 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 21:06 | XRP-USDT-SWAP | 0.77910 | 0.79010/0.77790 | 0.77910 | — | 0.01004 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 21:06 | DOGE-USDT-SWAP | 0.05121 | 0.05171/0.05084 | 0.05121 | res 0.04811 (ha 12 candles) | 0.00081 | 0.0100% | B/compra@0.04722 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-22 21:06 | ARB-USDT-SWAP | 0.10804 | 0.11033/0.10783 | 0.10804 | res 0.10288 (ha 14 candles) | 0.00189 | 0.0100% | A/compra@0.10288 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-22 21:06 | WLD-USDT-SWAP | 0.24870 | 0.25670/0.24730 | 0.24870 | res 0.26820 (ha 12 candles) | 0.00749 | -0.0485% | — | sem_zona |
| 2026-12-22 21:06 | SUI-USDT-SWAP | 0.57750 | 0.58750/0.57450 | 0.57750 | res 0.56270 (ha 12 candles) | 0.00885 | 0.0100% | A/compra@0.56270 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-22 21:06 | UNI-USDT-SWAP | 4.3750 | 4.4730/4.3640 | 4.3750 | — | 0.07250 | 0.0086% | B/compra@4.4070 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 21:06 | LINK-USDT-SWAP | 7.8710 | 8.0070/7.8650 | 7.8710 | sup 7.4740 (ha 5 candles) | 0.10921 | 0.0100% | — | sem_zona |
| 2026-12-22 22:06 | BTC-USDT-SWAP | 47480.7 | 48140.0/47322.1 | 48024.7 | — | 698.71 | 0.0100% | B/venda@47488.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 22:06 | ETH-USDT-SWAP | 1528.1 | 1549.4/1524.3 | 1546.3 | sup 1455.5 (ha 7 candles) | 21.82 | 0.0100% | B/venda@1517.9 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 22:06 | SOL-USDT-SWAP | 59.41 | 60.50/59.26 | 60.39 | sup 56.77 (ha 7 candles) | 0.96714 | 0.0100% | B/venda@58.69 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 22:06 | XRP-USDT-SWAP | 0.76980 | 0.77970/0.76860 | 0.77910 | — | 0.01036 | 0.0100% | — | sem_zona |
| 2026-12-22 22:06 | DOGE-USDT-SWAP | 0.05017 | 0.05126/0.05010 | 0.05121 | res 0.04811 (ha 13 candles) | 0.00085 | 0.0100% | B/compra@0.04722 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-22 22:06 | ARB-USDT-SWAP | 0.10648 | 0.10890/0.10627 | 0.10804 | res 0.10288 (ha 15 candles) | 0.00201 | 0.0086% | A/compra@0.10288 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-22 22:06 | WLD-USDT-SWAP | 0.24610 | 0.25280/0.24510 | 0.24870 | res 0.26820 (ha 13 candles) | 0.00709 | -0.0441% | — | sem_zona |
| 2026-12-22 22:06 | SUI-USDT-SWAP | 0.56870 | 0.57810/0.56720 | 0.57750 | res 0.56270 (ha 13 candles) | 0.00911 | 0.0100% | A/compra@0.56270 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-22 22:06 | UNI-USDT-SWAP | 4.3060 | 4.3860/4.2950 | 4.3750 | — | 0.07507 | 0.0076% | B/compra@4.4070 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-22 22:06 | LINK-USDT-SWAP | 7.7660 | 7.8850/7.7540 | 7.8710 | sup 7.4740 (ha 6 candles) | 0.11286 | 0.0100% | B/venda@7.6920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 23:06 | BTC-USDT-SWAP | 47219.5 | 47634.9/47065.0 | 48024.7 | — | 708.97 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 23:06 | ETH-USDT-SWAP | 1524.0 | 1530.0/1516.1 | 1546.3 | sup 1455.5 (ha 8 candles) | 21.77 | 0.0100% | — | invalidado_setup_B |
| 2026-12-22 23:06 | SOL-USDT-SWAP | 58.92 | 59.43/58.64 | 60.39 | sup 56.77 (ha 8 candles) | 0.98000 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 23:06 | XRP-USDT-SWAP | 0.76770 | 0.77290/0.76510 | 0.77910 | — | 0.01044 | 0.0100% | B/venda@0.76180 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 23:06 | DOGE-USDT-SWAP | 0.04988 | 0.05021/0.04959 | 0.05121 | res 0.05258 (ha 3 candles) | 0.00086 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-22 23:06 | ARB-USDT-SWAP | 0.10545 | 0.10667/0.10472 | 0.10804 | res 0.11150 (ha 3 candles) | 0.00204 | 0.0068% | A/compra@0.10288 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-22 23:06 | WLD-USDT-SWAP | 0.24590 | 0.24630/0.24330 | 0.24870 | res 0.26820 (ha 14 candles) | 0.00579 | -0.0402% | — | sem_zona |
| 2026-12-22 23:06 | SUI-USDT-SWAP | 0.56360 | 0.56890/0.55980 | 0.57750 | res 0.59620 (ha 3 candles) | 0.00926 | 0.0100% | A/compra@0.56270 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-22 23:06 | UNI-USDT-SWAP | 4.2760 | 4.3070/4.2460 | 4.3750 | — | 0.07436 | 0.0006% | B/compra@4.4070 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-22 23:06 | LINK-USDT-SWAP | 7.7080 | 7.7670/7.6780 | 7.8710 | sup 7.4740 (ha 7 candles) | 0.11257 | 0.0093% | — | descartado_rr_baixo_setup_B |
| 2026-12-23 00:06 | BTC-USDT-SWAP | 47449.5 | 47538.6/46655.0 | 48024.7 | — | 746.10 | 0.0100% | — | sem_zona |
| 2026-12-23 00:06 | ETH-USDT-SWAP | 1527.9 | 1529.8/1502.4 | 1546.3 | sup 1455.5 (ha 9 candles) | 22.87 | 0.0091% | B/venda@1541.5 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 00:06 | SOL-USDT-SWAP | 58.94 | 59.00/58.02 | 60.39 | sup 56.77 (ha 9 candles) | 1.0193 | 0.0100% | B/venda@58.27 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 00:06 | XRP-USDT-SWAP | 0.76720 | 0.76900/0.75850 | 0.77910 | — | 0.01077 | 0.0100% | — | invalidado_setup_B |
| 2026-12-23 00:06 | DOGE-USDT-SWAP | 0.04970 | 0.04994/0.04909 | 0.05121 | res 0.05258 (ha 4 candles) | 0.00089 | 0.0087% | — | sem_zona |
| 2026-12-23 00:06 | ARB-USDT-SWAP | 0.10482 | 0.10553/0.10333 | 0.10804 | res 0.11150 (ha 4 candles) | 0.00212 | 0.0062% | A/compra@0.10288 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-23 00:06 | WLD-USDT-SWAP | 0.24240 | 0.24680/0.23900 | 0.24870 | res 0.25670 (ha 3 candles) | 0.00591 | -0.0357% | — | sem_zona |
| 2026-12-23 00:06 | SUI-USDT-SWAP | 0.56190 | 0.56410/0.55340 | 0.57750 | res 0.59620 (ha 4 candles) | 0.00963 | 0.0085% | A/compra@0.56270 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-23 00:06 | UNI-USDT-SWAP | 4.2480 | 4.2820/4.1840 | 4.3750 | — | 0.07864 | -0.0048% | B/compra@4.4070 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-23 00:06 | LINK-USDT-SWAP | 7.6940 | 7.7190/7.5960 | 7.8710 | sup 7.4740 (ha 8 candles) | 0.11750 | 0.0057% | B/venda@7.7570 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 01:06 | BTC-USDT-SWAP | 47024.5 | 47493.7/46905.2 | 47024.5 | — | 770.67 | 0.0100% | B/venda@46484.8 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 01:06 | ETH-USDT-SWAP | 1517.2 | 1529.3/1513.1 | 1517.2 | sup 1455.5 (ha 10 candles) | 23.34 | 0.0094% | B/venda@1541.5 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-23 01:06 | SOL-USDT-SWAP | 58.35 | 59.02/58.26 | 58.35 | sup 56.77 (ha 10 candles) | 1.0507 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-23 01:06 | XRP-USDT-SWAP | 0.76220 | 0.76830/0.76060 | 0.76220 | — | 0.01109 | 0.0100% | B/compra@0.75970 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 01:06 | DOGE-USDT-SWAP | 0.04932 | 0.04981/0.04916 | 0.04932 | res 0.05258 (ha 5 candles) | 0.00091 | 0.0070% | — | sem_zona |
| 2026-12-23 01:06 | ARB-USDT-SWAP | 0.10406 | 0.10530/0.10369 | 0.10406 | res 0.11150 (ha 5 candles) | 0.00214 | 0.0028% | A/compra@0.10288 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-23 01:06 | WLD-USDT-SWAP | 0.23970 | 0.24340/0.23820 | 0.23970 | res 0.25670 (ha 4 candles) | 0.00591 | -0.0322% | — | sem_zona |
| 2026-12-23 01:06 | SUI-USDT-SWAP | 0.55700 | 0.56280/0.55570 | 0.55700 | res 0.59620 (ha 5 candles) | 0.00986 | 0.0031% | — | invalidado_setup_A |
| 2026-12-23 01:06 | UNI-USDT-SWAP | 4.2480 | 4.2610/4.2240 | 4.2480 | — | 0.07871 | -0.0078% | B/compra@4.4070 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-23 01:06 | LINK-USDT-SWAP | 7.6480 | 7.7020/7.6200 | 7.6480 | sup 7.4740 (ha 9 candles) | 0.12021 | 0.0037% | B/venda@7.7570 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-23 02:06 | BTC-USDT-SWAP | 47215.5 | 47382.0/46920.0 | 47024.5 | — | 774.63 | 0.0100% | B/venda@46484.8 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-23 02:06 | ETH-USDT-SWAP | 1522.7 | 1528.7/1513.8 | 1517.2 | sup 1455.5 (ha 11 candles) | 23.39 | 0.0073% | B/venda@1541.5 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-23 02:06 | SOL-USDT-SWAP | 58.62 | 58.83/58.25 | 58.35 | sup 56.77 (ha 11 candles) | 1.0550 | 0.0100% | B/venda@58.64 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 02:06 | XRP-USDT-SWAP | 0.76600 | 0.76860/0.76100 | 0.76220 | — | 0.01126 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-23 02:06 | DOGE-USDT-SWAP | 0.04949 | 0.04981/0.04919 | 0.04932 | res 0.05258 (ha 6 candles) | 0.00092 | 0.0078% | — | sem_zona |
| 2026-12-23 02:06 | ARB-USDT-SWAP | 0.10398 | 0.10537/0.10382 | 0.10406 | res 0.11150 (ha 6 candles) | 0.00218 | 0.0032% | — | zona_expirada_setup_A |
| 2026-12-23 02:06 | WLD-USDT-SWAP | 0.24230 | 0.24420/0.23890 | 0.23970 | res 0.25670 (ha 5 candles) | 0.00587 | -0.0315% | — | sem_zona |
| 2026-12-23 02:06 | SUI-USDT-SWAP | 0.56090 | 0.56280/0.55590 | 0.55700 | res 0.59620 (ha 6 candles) | 0.01004 | 0.0002% | B/compra@0.55570 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 02:06 | UNI-USDT-SWAP | 4.2360 | 4.2780/4.2360 | 4.2480 | — | 0.07829 | -0.0086% | B/compra@4.4070 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-23 02:06 | LINK-USDT-SWAP | 7.6770 | 7.7120/7.6350 | 7.6480 | sup 7.4740 (ha 10 candles) | 0.12086 | 0.0048% | B/venda@7.7570 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-23 03:06 | BTC-USDT-SWAP | 47091.1 | 47246.4/46955.1 | 47024.5 | — | 769.40 | 0.0100% | B/venda@46484.8 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-23 03:06 | ETH-USDT-SWAP | 1521.2 | 1524.2/1515.3 | 1517.2 | sup 1502.4 (ha 3 candles) | 22.73 | 0.0048% | B/venda@1541.5 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-23 03:06 | SOL-USDT-SWAP | 58.36 | 58.65/58.15 | 58.35 | sup 58.02 (ha 3 candles) | 1.0407 | 0.0100% | B/venda@58.64 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-23 03:06 | XRP-USDT-SWAP | 0.76400 | 0.76640/0.76110 | 0.76220 | — | 0.01098 | 0.0100% | — | sem_zona |
| 2026-12-23 03:06 | DOGE-USDT-SWAP | 0.04933 | 0.04958/0.04916 | 0.04932 | res 0.05258 (ha 7 candles) | 0.00090 | 0.0048% | — | sem_zona |
| 2026-12-23 03:06 | ARB-USDT-SWAP | 0.10298 | 0.10421/0.10283 | 0.10406 | res 0.11150 (ha 7 candles) | 0.00218 | 0.0003% | — | sem_zona |
| 2026-12-23 03:06 | WLD-USDT-SWAP | 0.24350 | 0.24470/0.24090 | 0.23970 | res 0.25670 (ha 6 candles) | 0.00576 | -0.0346% | — | sem_zona |
| 2026-12-23 03:06 | SUI-USDT-SWAP | 0.55990 | 0.56160/0.55730 | 0.55700 | res 0.59620 (ha 7 candles) | 0.00994 | -0.0037% | B/compra@0.55570 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-23 03:06 | UNI-USDT-SWAP | 4.2260 | 4.2410/4.1990 | 4.2480 | — | 0.07771 | -0.0083% | B/compra@4.4070 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-23 03:06 | LINK-USDT-SWAP | 7.6650 | 7.6830/7.6400 | 7.6480 | sup 7.5960 (ha 3 candles) | 0.11857 | 0.0038% | B/venda@7.7570 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-23 04:06 | BTC-USDT-SWAP | 47250.0 | 47280.0/47050.1 | 47024.5 | — | 755.95 | 0.0088% | B/venda@46484.8 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-23 04:06 | ETH-USDT-SWAP | 1522.4 | 1526.2/1517.8 | 1517.2 | sup 1502.4 (ha 4 candles) | 22.40 | 0.0030% | B/venda@1541.5 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-23 04:06 | SOL-USDT-SWAP | 58.54 | 58.64/58.32 | 58.35 | sup 58.02 (ha 4 candles) | 1.0200 | 0.0094% | B/venda@58.64 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-23 04:06 | XRP-USDT-SWAP | 0.76640 | 0.76780/0.76390 | 0.76220 | — | 0.01075 | 0.0100% | B/compra@0.77370 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 04:06 | DOGE-USDT-SWAP | 0.04924 | 0.04950/0.04920 | 0.04932 | res 0.05258 (ha 8 candles) | 0.00088 | 0.0039% | — | sem_zona |
| 2026-12-23 04:06 | ARB-USDT-SWAP | 0.10373 | 0.10433/0.10290 | 0.10406 | res 0.11150 (ha 8 candles) | 0.00217 | -0.0012% | — | sem_zona |
| 2026-12-23 04:06 | WLD-USDT-SWAP | 0.24190 | 0.24430/0.24180 | 0.23970 | res 0.25670 (ha 7 candles) | 0.00553 | -0.0386% | — | sem_zona |
| 2026-12-23 04:06 | SUI-USDT-SWAP | 0.56080 | 0.56290/0.55910 | 0.55700 | res 0.59620 (ha 8 candles) | 0.00976 | -0.0035% | B/compra@0.55570 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-23 04:06 | UNI-USDT-SWAP | 4.2250 | 4.2400/4.2180 | 4.2480 | — | 0.07529 | -0.0032% | B/compra@4.4070 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-23 04:06 | LINK-USDT-SWAP | 7.6590 | 7.6860/7.6480 | 7.6480 | sup 7.5960 (ha 4 candles) | 0.11557 | 0.0048% | B/venda@7.7570 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-23 05:06 | BTC-USDT-SWAP | 47424.2 | 47480.0/47214.9 | 47424.2 | — | 744.28 | 0.0087% | B/venda@46484.8 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-23 05:06 | ETH-USDT-SWAP | 1527.6 | 1530.7/1521.2 | 1527.6 | sup 1502.4 (ha 5 candles) | 22.07 | 0.0033% | B/venda@1541.5 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-23 05:06 | SOL-USDT-SWAP | 59.20 | 59.23/58.51 | 59.20 | sup 58.02 (ha 5 candles) | 1.0243 | 0.0093% | — | invalidado_setup_B |
| 2026-12-23 05:06 | XRP-USDT-SWAP | 0.77450 | 0.77500/0.76530 | 0.77450 | sup 0.75850 (ha 5 candles) | 0.01115 | 0.0100% | — | invalidado_tendencia_virou_setup_B |
| 2026-12-23 05:06 | DOGE-USDT-SWAP | 0.04960 | 0.04965/0.04911 | 0.04960 | res 0.05258 (ha 9 candles) | 0.00089 | 0.0045% | — | sem_zona |
| 2026-12-23 05:06 | ARB-USDT-SWAP | 0.10429 | 0.10530/0.10266 | 0.10429 | — | 0.00228 | -0.0050% | B/venda@0.10418 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 05:06 | WLD-USDT-SWAP | 0.24350 | 0.24510/0.24110 | 0.24350 | res 0.25670 (ha 8 candles) | 0.00554 | -0.0422% | — | sem_zona |
| 2026-12-23 05:06 | SUI-USDT-SWAP | 0.56170 | 0.56520/0.55620 | 0.56170 | — | 0.00996 | -0.0013% | — | descartado_rr_baixo_setup_B |
| 2026-12-23 05:06 | UNI-USDT-SWAP | 4.2440 | 4.2470/4.2040 | 4.2440 | — | 0.07529 | -0.0003% | — | zona_expirada_setup_B |
| 2026-12-23 05:06 | LINK-USDT-SWAP | 7.7140 | 7.7180/7.6390 | 7.7140 | — | 0.11614 | 0.0059% | B/venda@7.7570 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-23 06:06 | BTC-USDT-SWAP | 47276.0 | 47458.0/47193.6 | 47424.2 | — | 738.87 | 0.0099% | B/venda@46484.8 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-23 06:06 | ETH-USDT-SWAP | 1520.7 | 1529.0/1517.5 | 1527.6 | sup 1502.4 (ha 6 candles) | 21.72 | 0.0046% | B/venda@1541.5 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-23 06:06 | SOL-USDT-SWAP | 59.03 | 59.34/58.94 | 59.20 | sup 58.02 (ha 6 candles) | 1.0107 | 0.0084% | B/venda@58.33 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 06:06 | XRP-USDT-SWAP | 0.77000 | 0.77540/0.76950 | 0.77450 | sup 0.75850 (ha 6 candles) | 0.01102 | 0.0100% | — | sem_zona |
| 2026-12-23 06:06 | DOGE-USDT-SWAP | 0.04964 | 0.04979/0.04944 | 0.04960 | res 0.05258 (ha 10 candles) | 0.00087 | 0.0057% | — | sem_zona |
| 2026-12-23 06:06 | ARB-USDT-SWAP | 0.10498 | 0.10522/0.10393 | 0.10429 | — | 0.00229 | -0.0035% | — | invalidado_setup_B |
| 2026-12-23 06:06 | WLD-USDT-SWAP | 0.24440 | 0.24560/0.24260 | 0.24350 | res 0.25670 (ha 9 candles) | 0.00553 | -0.0477% | — | sem_zona |
| 2026-12-23 06:06 | SUI-USDT-SWAP | 0.56520 | 0.56620/0.56020 | 0.56170 | — | 0.00990 | -0.0009% | B/compra@0.57170 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 06:06 | UNI-USDT-SWAP | 4.2230 | 4.2470/4.2100 | 4.2440 | — | 0.07429 | 0.0009% | B/venda@4.1730 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 06:06 | LINK-USDT-SWAP | 7.7150 | 7.7350/7.6980 | 7.7140 | — | 0.11257 | 0.0094% | B/venda@7.7570 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-23 07:06 | BTC-USDT-SWAP | 47155.2 | 47413.0/47118.6 | 47424.2 | — | 730.14 | 0.0100% | B/venda@46484.8 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-23 07:06 | ETH-USDT-SWAP | 1519.5 | 1524.8/1517.4 | 1527.6 | sup 1502.4 (ha 7 candles) | 20.74 | 0.0060% | B/venda@1541.5 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-23 07:06 | SOL-USDT-SWAP | 58.96 | 59.20/58.79 | 59.20 | sup 58.02 (ha 7 candles) | 0.97929 | 0.0070% | B/venda@58.33 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-23 07:06 | XRP-USDT-SWAP | 0.76970 | 0.77330/0.76950 | 0.77450 | sup 0.75850 (ha 7 candles) | 0.01082 | 0.0100% | — | sem_zona |
| 2026-12-23 07:06 | DOGE-USDT-SWAP | 0.04973 | 0.04993/0.04962 | 0.04960 | res 0.05258 (ha 11 candles) | 0.00083 | 0.0070% | — | sem_zona |
| 2026-12-23 07:06 | ARB-USDT-SWAP | 0.10554 | 0.10632/0.10483 | 0.10429 | — | 0.00231 | 0.0005% | B/compra@0.10724 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 07:06 | WLD-USDT-SWAP | 0.24350 | 0.24710/0.24300 | 0.24350 | res 0.25670 (ha 10 candles) | 0.00559 | -0.0549% | — | sem_zona |
| 2026-12-23 07:06 | SUI-USDT-SWAP | 0.56620 | 0.56970/0.56480 | 0.56170 | — | 0.00986 | -0.0020% | — | invalidado_setup_B |
| 2026-12-23 07:06 | UNI-USDT-SWAP | 4.2410 | 4.2490/4.2180 | 4.2440 | — | 0.07207 | 0.0027% | B/venda@4.1730 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-23 07:06 | LINK-USDT-SWAP | 7.7220 | 7.7560/7.7100 | 7.7140 | — | 0.10950 | 0.0100% | B/venda@7.7570 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-23 08:06 | BTC-USDT-SWAP | 47191.7 | 47359.4/47006.6 | 47424.2 | — | 635.14 | 0.0100% | B/venda@46484.8 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-23 08:06 | ETH-USDT-SWAP | 1516.0 | 1522.2/1511.5 | 1527.6 | sup 1502.4 (ha 8 candles) | 18.08 | 0.0061% | — | zona_expirada_setup_B |
| 2026-12-23 08:06 | SOL-USDT-SWAP | 58.88 | 59.25/58.76 | 59.20 | sup 58.02 (ha 8 candles) | 0.86786 | 0.0070% | B/venda@58.33 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-23 08:06 | XRP-USDT-SWAP | 0.76730 | 0.77290/0.76680 | 0.77450 | sup 0.75850 (ha 8 candles) | 0.00959 | 0.0100% | B/venda@0.76180 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 08:06 | DOGE-USDT-SWAP | 0.04942 | 0.04990/0.04934 | 0.04960 | res 0.05258 (ha 12 candles) | 0.00072 | 0.0063% | — | sem_zona |
| 2026-12-23 08:06 | ARB-USDT-SWAP | 0.10542 | 0.10681/0.10492 | 0.10429 | — | 0.00214 | 0.0025% | — | invalidado_setup_B |
| 2026-12-23 08:06 | WLD-USDT-SWAP | 0.24240 | 0.24520/0.24240 | 0.24350 | res 0.25670 (ha 11 candles) | 0.00525 | -0.0590% | — | sem_zona |
| 2026-12-23 08:06 | SUI-USDT-SWAP | 0.56390 | 0.57010/0.56350 | 0.56170 | — | 0.00902 | -0.0035% | B/compra@0.56080 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 08:06 | UNI-USDT-SWAP | 4.2240 | 4.2660/4.2190 | 4.2440 | — | 0.06564 | 0.0022% | B/venda@4.1730 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-23 08:06 | LINK-USDT-SWAP | 7.6830 | 7.7480/7.6780 | 7.7140 | — | 0.09743 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-23 09:06 | BTC-USDT-SWAP | 47215.5 | 47277.4/47088.0 | 47215.5 | res 47480.0 (ha 4 candles) | 550.66 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-23 09:06 | ETH-USDT-SWAP | 1519.0 | 1521.0/1513.1 | 1519.0 | — | 16.12 | 0.0058% | B/venda@1508.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 09:06 | SOL-USDT-SWAP | 59.03 | 59.20/58.73 | 59.03 | — | 0.77000 | 0.0068% | B/venda@58.33 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-23 09:06 | XRP-USDT-SWAP | 0.76550 | 0.76770/0.76380 | 0.76550 | — | 0.00839 | 0.0100% | — | invalidado_setup_B |
| 2026-12-23 09:06 | DOGE-USDT-SWAP | 0.04945 | 0.04953/0.04928 | 0.04945 | res 0.05258 (ha 13 candles) | 0.00065 | 0.0075% | — | sem_zona |
| 2026-12-23 09:06 | ARB-USDT-SWAP | 0.10496 | 0.10607/0.10490 | 0.10496 | sup 0.10266 (ha 4 candles) | 0.00193 | -0.0019% | B/venda@0.10475 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 09:06 | WLD-USDT-SWAP | 0.24560 | 0.24700/0.24220 | 0.24560 | res 0.25670 (ha 12 candles) | 0.00515 | -0.0617% | — | sem_zona |
| 2026-12-23 09:06 | SUI-USDT-SWAP | 0.56290 | 0.56590/0.56260 | 0.56290 | sup 0.55340 (ha 9 candles) | 0.00803 | -0.0034% | B/compra@0.56080 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-23 09:06 | UNI-USDT-SWAP | 4.2230 | 4.2360/4.2160 | 4.2230 | sup 4.1840 (ha 9 candles) | 0.05607 | 0.0031% | B/venda@4.1730 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-23 09:06 | LINK-USDT-SWAP | 7.6670 | 7.6980/7.6610 | 7.6670 | — | 0.08564 | 0.0100% | B/venda@7.6710 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 10:06 | BTC-USDT-SWAP | 47227.4 | 47399.9/47173.1 | 47215.5 | res 47480.0 (ha 5 candles) | 449.59 | 0.0100% | — | sem_zona |
| 2026-12-23 10:06 | ETH-USDT-SWAP | 1521.3 | 1527.0/1517.8 | 1519.0 | — | 13.96 | 0.0057% | B/venda@1508.7 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-23 10:06 | SOL-USDT-SWAP | 59.06 | 59.41/59.01 | 59.03 | — | 0.68286 | 0.0082% | B/venda@58.33 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-23 10:06 | XRP-USDT-SWAP | 0.76600 | 0.76960/0.76510 | 0.76550 | — | 0.00714 | 0.0100% | — | sem_zona |
| 2026-12-23 10:06 | DOGE-USDT-SWAP | 0.04936 | 0.04960/0.04934 | 0.04945 | res 0.04993 (ha 3 candles) | 0.00055 | 0.0092% | — | sem_zona |
| 2026-12-23 10:06 | ARB-USDT-SWAP | 0.10498 | 0.10578/0.10492 | 0.10496 | sup 0.10266 (ha 5 candles) | 0.00176 | -0.0035% | B/venda@0.10475 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-23 10:06 | WLD-USDT-SWAP | 0.24790 | 0.25140/0.24540 | 0.24560 | res 0.25670 (ha 13 candles) | 0.00496 | -0.0547% | — | sem_zona |
| 2026-12-23 10:06 | SUI-USDT-SWAP | 0.56550 | 0.56840/0.56260 | 0.56290 | sup 0.55340 (ha 10 candles) | 0.00724 | -0.0019% | B/compra@0.56080 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-23 10:06 | UNI-USDT-SWAP | 4.2360 | 4.2560/4.2210 | 4.2230 | sup 4.1840 (ha 10 candles) | 0.05107 | 0.0013% | B/venda@4.1730 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-23 10:06 | LINK-USDT-SWAP | 7.7210 | 7.7300/7.6560 | 7.6670 | — | 0.07629 | 0.0100% | — | invalidado_setup_B |
| 2026-12-23 11:06 | BTC-USDT-SWAP | 46868.6 | 47330.1/46766.0 | 47215.5 | res 47480.0 (ha 6 candles) | 428.58 | 0.0100% | — | sem_zona |
| 2026-12-23 11:06 | ETH-USDT-SWAP | 1508.0 | 1524.6/1503.3 | 1519.0 | — | 13.71 | 0.0057% | — | descartado_rr_baixo_setup_B |
| 2026-12-23 11:06 | SOL-USDT-SWAP | 58.53 | 59.20/58.33 | 59.03 | — | 0.63786 | 0.0077% | — | descartado_rr_baixo_setup_B |
| 2026-12-23 11:06 | XRP-USDT-SWAP | 0.75800 | 0.76740/0.75700 | 0.76550 | — | 0.00701 | 0.0100% | B/compra@0.75970 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 11:06 | DOGE-USDT-SWAP | 0.04902 | 0.04949/0.04882 | 0.04945 | res 0.04993 (ha 4 candles) | 0.00054 | 0.0100% | — | sem_zona |
| 2026-12-23 11:06 | ARB-USDT-SWAP | 0.10386 | 0.10540/0.10354 | 0.10496 | sup 0.10266 (ha 6 candles) | 0.00171 | -0.0035% | — | descartado_rr_baixo_setup_B |
| 2026-12-23 11:06 | WLD-USDT-SWAP | 0.24430 | 0.24970/0.24260 | 0.24560 | res 0.25670 (ha 14 candles) | 0.00479 | -0.0492% | — | sem_zona |
| 2026-12-23 11:06 | SUI-USDT-SWAP | 0.55840 | 0.56690/0.55560 | 0.56290 | sup 0.55340 (ha 11 candles) | 0.00712 | -0.0018% | — | invalidado_setup_B |
| 2026-12-23 11:06 | UNI-USDT-SWAP | 4.2120 | 4.2570/4.1890 | 4.2230 | sup 4.1840 (ha 11 candles) | 0.04814 | 0.0004% | — | invalidado_setup_B |
| 2026-12-23 11:06 | LINK-USDT-SWAP | 7.6030 | 7.7390/7.5910 | 7.6670 | — | 0.07671 | 0.0100% | B/venda@7.5850 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 12:06 | BTC-USDT-SWAP | 46579.9 | 47058.0/46227.0 | 47215.5 | res 47480.0 (ha 7 candles) | 429.51 | 0.0100% | — | sem_zona |
| 2026-12-23 12:06 | ETH-USDT-SWAP | 1495.0 | 1514.5/1485.1 | 1519.0 | — | 14.02 | 0.0045% | B/venda@1489.9 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 12:06 | SOL-USDT-SWAP | 58.48 | 58.83/58.03 | 59.03 | — | 0.60643 | 0.0055% | B/venda@58.64 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 12:06 | XRP-USDT-SWAP | 0.75750 | 0.76150/0.75320 | 0.76550 | — | 0.00681 | 0.0100% | — | invalidado_setup_B |
| 2026-12-23 12:06 | DOGE-USDT-SWAP | 0.04854 | 0.04913/0.04839 | 0.04945 | res 0.04993 (ha 5 candles) | 0.00051 | 0.0100% | — | sem_zona |
| 2026-12-23 12:06 | ARB-USDT-SWAP | 0.10328 | 0.10433/0.10249 | 0.10496 | sup 0.10266 (ha 7 candles) | 0.00165 | -0.0028% | B/venda@0.10418 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 12:06 | WLD-USDT-SWAP | 0.24400 | 0.24610/0.24040 | 0.24560 | res 0.25670 (ha 15 candles) | 0.00465 | -0.0429% | — | sem_zona |
| 2026-12-23 12:06 | SUI-USDT-SWAP | 0.55740 | 0.55930/0.55180 | 0.56290 | sup 0.55340 (ha 12 candles) | 0.00688 | -0.0047% | B/venda@0.55470 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 12:06 | UNI-USDT-SWAP | 4.2150 | 4.2300/4.1710 | 4.2230 | sup 4.1840 (ha 12 candles) | 0.04586 | -0.0007% | — | sem_zona |
| 2026-12-23 12:06 | LINK-USDT-SWAP | 7.5830 | 7.6390/7.5340 | 7.6670 | — | 0.07486 | 0.0100% | B/venda@7.5850 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-23 13:06 | BTC-USDT-SWAP | 46657.7 | 46919.4/46106.4 | 46657.7 | res 47480.0 (ha 8 candles) | 446.88 | 0.0100% | — | sem_zona |
| 2026-12-23 13:06 | ETH-USDT-SWAP | 1500.4 | 1507.6/1481.0 | 1500.4 | — | 14.94 | 0.0041% | — | invalidado_setup_B |
| 2026-12-23 13:06 | SOL-USDT-SWAP | 58.47 | 58.86/57.88 | 58.47 | — | 0.62000 | 0.0049% | B/venda@58.64 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-23 13:06 | XRP-USDT-SWAP | 0.76170 | 0.76340/0.75330 | 0.76170 | — | 0.00698 | 0.0100% | — | sem_zona |
| 2026-12-23 13:06 | DOGE-USDT-SWAP | 0.04869 | 0.04880/0.04813 | 0.04869 | res 0.04993 (ha 6 candles) | 0.00051 | 0.0099% | — | sem_zona |
| 2026-12-23 13:06 | ARB-USDT-SWAP | 0.10427 | 0.10453/0.10259 | 0.10427 | sup 0.10266 (ha 8 candles) | 0.00165 | 0.0002% | B/venda@0.10418 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-23 13:06 | WLD-USDT-SWAP | 0.25170 | 0.25240/0.24320 | 0.25170 | res 0.25670 (ha 16 candles) | 0.00509 | -0.0314% | — | sem_zona |
| 2026-12-23 13:06 | SUI-USDT-SWAP | 0.56050 | 0.56180/0.55380 | 0.56050 | sup 0.55340 (ha 13 candles) | 0.00680 | -0.0048% | — | invalidado_setup_B |
| 2026-12-23 13:06 | UNI-USDT-SWAP | 4.2500 | 4.2540/4.1970 | 4.2500 | sup 4.1840 (ha 13 candles) | 0.04557 | 0.0013% | — | sem_zona |
| 2026-12-23 13:06 | LINK-USDT-SWAP | 7.6210 | 7.6300/7.5280 | 7.6210 | — | 0.07579 | 0.0100% | — | invalidado_setup_B |
| 2026-12-23 14:06 | BTC-USDT-SWAP | 46737.1 | 46940.4/46625.0 | 46657.7 | res 47480.0 (ha 9 candles) | 406.29 | 0.0100% | — | sem_zona |
| 2026-12-23 14:06 | ETH-USDT-SWAP | 1502.0 | 1509.3/1497.0 | 1500.4 | — | 13.85 | 0.0049% | B/venda@1508.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 14:06 | SOL-USDT-SWAP | 58.57 | 58.84/58.44 | 58.47 | — | 0.57857 | 0.0040% | B/venda@58.64 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-23 14:06 | XRP-USDT-SWAP | 0.76190 | 0.76480/0.76080 | 0.76170 | — | 0.00651 | 0.0100% | — | sem_zona |
| 2026-12-23 14:06 | DOGE-USDT-SWAP | 0.04861 | 0.04889/0.04859 | 0.04869 | res 0.04993 (ha 7 candles) | 0.00047 | 0.0092% | — | sem_zona |
| 2026-12-23 14:06 | ARB-USDT-SWAP | 0.10497 | 0.10539/0.10414 | 0.10427 | sup 0.10266 (ha 9 candles) | 0.00159 | 0.0017% | — | invalidado_setup_B |
| 2026-12-23 14:06 | WLD-USDT-SWAP | 0.25560 | 0.25870/0.25120 | 0.25170 | res 0.25670 (ha 17 candles) | 0.00507 | -0.0271% | — | sem_zona |
| 2026-12-23 14:06 | SUI-USDT-SWAP | 0.56250 | 0.56450/0.56020 | 0.56050 | sup 0.55340 (ha 14 candles) | 0.00634 | -0.0063% | — | sem_zona |
| 2026-12-23 14:06 | UNI-USDT-SWAP | 4.2780 | 4.2970/4.2460 | 4.2500 | sup 4.1840 (ha 14 candles) | 0.04221 | 0.0056% | — | sem_zona |
| 2026-12-23 14:06 | LINK-USDT-SWAP | 7.6410 | 7.6660/7.6110 | 7.6210 | — | 0.07093 | 0.0100% | B/venda@7.6710 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 15:06 | BTC-USDT-SWAP | 46922.6 | 47149.8/46707.8 | 46657.7 | res 47480.0 (ha 10 candles) | 395.83 | 0.0092% | — | sem_zona |
| 2026-12-23 15:06 | ETH-USDT-SWAP | 1513.8 | 1517.8/1501.8 | 1500.4 | — | 13.84 | 0.0067% | — | invalidado_setup_B |
| 2026-12-23 15:06 | SOL-USDT-SWAP | 59.04 | 59.16/58.55 | 58.47 | — | 0.56786 | 0.0039% | — | invalidado_setup_B |
| 2026-12-23 15:06 | XRP-USDT-SWAP | 0.76670 | 0.76820/0.76150 | 0.76170 | — | 0.00644 | 0.0100% | — | sem_zona |
| 2026-12-23 15:06 | DOGE-USDT-SWAP | 0.04899 | 0.04910/0.04856 | 0.04869 | res 0.04993 (ha 8 candles) | 0.00047 | 0.0091% | — | sem_zona |
| 2026-12-23 15:06 | ARB-USDT-SWAP | 0.10697 | 0.10704/0.10462 | 0.10427 | sup 0.10249 (ha 3 candles) | 0.00164 | 0.0033% | B/venda@0.10736 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 15:06 | WLD-USDT-SWAP | 0.26480 | 0.26520/0.25480 | 0.25170 | res 0.25670 (ha 18 candles) | 0.00544 | -0.0208% | A/compra@0.25670 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-23 15:06 | SUI-USDT-SWAP | 0.56910 | 0.57010/0.56220 | 0.56050 | sup 0.55180 (ha 3 candles) | 0.00640 | -0.0062% | — | sem_zona |
| 2026-12-23 15:06 | UNI-USDT-SWAP | 4.3820 | 4.3840/4.2670 | 4.2500 | sup 4.1710 (ha 3 candles) | 0.04793 | 0.0080% | — | sem_zona |
| 2026-12-23 15:06 | LINK-USDT-SWAP | 7.6760 | 7.6970/7.6180 | 7.6210 | — | 0.07071 | 0.0100% | B/venda@7.6710 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-23 16:06 | BTC-USDT-SWAP | 46894.5 | 47012.5/46809.4 | 46657.7 | res 47480.0 (ha 11 candles) | 377.34 | 0.0087% | — | sem_zona |
| 2026-12-23 16:06 | ETH-USDT-SWAP | 1511.6 | 1515.5/1508.6 | 1500.4 | — | 13.27 | 0.0100% | — | sem_zona |
| 2026-12-23 16:06 | SOL-USDT-SWAP | 59.53 | 59.85/58.97 | 58.47 | — | 0.58929 | 0.0052% | — | sem_zona |
| 2026-12-23 16:06 | XRP-USDT-SWAP | 0.77210 | 0.77420/0.76640 | 0.76170 | — | 0.00646 | 0.0100% | B/compra@0.77370 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 16:06 | DOGE-USDT-SWAP | 0.04915 | 0.04941/0.04897 | 0.04869 | res 0.04993 (ha 9 candles) | 0.00045 | 0.0097% | — | sem_zona |
| 2026-12-23 16:06 | ARB-USDT-SWAP | 0.10771 | 0.10923/0.10643 | 0.10427 | sup 0.10249 (ha 4 candles) | 0.00173 | 0.0081% | B/venda@0.10736 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-23 16:06 | WLD-USDT-SWAP | 0.25520 | 0.26600/0.25460 | 0.25170 | res 0.25670 (ha 19 candles) | 0.00588 | -0.0126% | — | invalidado_setup_A |
| 2026-12-23 16:06 | SUI-USDT-SWAP | 0.57180 | 0.57630/0.56910 | 0.56050 | sup 0.55180 (ha 4 candles) | 0.00642 | -0.0050% | — | sem_zona |
| 2026-12-23 16:06 | UNI-USDT-SWAP | 4.4160 | 4.4350/4.3490 | 4.2500 | sup 4.1710 (ha 4 candles) | 0.05107 | 0.0100% | — | sem_zona |
| 2026-12-23 16:06 | LINK-USDT-SWAP | 7.7080 | 7.7200/7.6700 | 7.6210 | — | 0.06879 | 0.0100% | — | invalidado_setup_B |
| 2026-12-23 17:06 | BTC-USDT-SWAP | 47073.8 | 47146.0/46868.3 | 47073.8 | res 47480.0 (ha 12 candles) | 376.36 | 0.0093% | — | sem_zona |
| 2026-12-23 17:06 | ETH-USDT-SWAP | 1515.0 | 1519.0/1510.9 | 1515.0 | — | 13.21 | 0.0100% | B/venda@1515.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 17:06 | SOL-USDT-SWAP | 59.37 | 59.70/59.22 | 59.37 | — | 0.58786 | 0.0082% | — | sem_zona |
| 2026-12-23 17:06 | XRP-USDT-SWAP | 0.77040 | 0.77430/0.77010 | 0.77040 | — | 0.00638 | 0.0100% | — | invalidado_setup_B |
| 2026-12-23 17:06 | DOGE-USDT-SWAP | 0.04933 | 0.04939/0.04904 | 0.04933 | res 0.04993 (ha 10 candles) | 0.00045 | 0.0100% | — | sem_zona |
| 2026-12-23 17:06 | ARB-USDT-SWAP | 0.10675 | 0.10828/0.10670 | 0.10675 | sup 0.10249 (ha 5 candles) | 0.00175 | 0.0073% | — | descartado_rr_baixo_setup_B |
| 2026-12-23 17:06 | WLD-USDT-SWAP | 0.25560 | 0.25700/0.25240 | 0.25560 | res 0.25670 (ha 20 candles) | 0.00594 | -0.0081% | — | sem_zona |
| 2026-12-23 17:06 | SUI-USDT-SWAP | 0.57140 | 0.57390/0.56880 | 0.57140 | sup 0.55180 (ha 5 candles) | 0.00648 | -0.0027% | — | sem_zona |
| 2026-12-23 17:06 | UNI-USDT-SWAP | 4.3700 | 4.4420/4.3640 | 4.3700 | sup 4.1710 (ha 5 candles) | 0.05364 | 0.0100% | — | sem_zona |
| 2026-12-23 17:06 | LINK-USDT-SWAP | 7.6880 | 7.7260/7.6730 | 7.6880 | — | 0.06950 | 0.0100% | B/venda@7.6920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 18:06 | BTC-USDT-SWAP | 47176.3 | 47350.0/47023.5 | 47073.8 | res 47480.0 (ha 13 candles) | 383.26 | 0.0096% | — | sem_zona |
| 2026-12-23 18:06 | ETH-USDT-SWAP | 1522.4 | 1526.6/1515.0 | 1515.0 | — | 13.44 | 0.0100% | — | invalidado_setup_B |
| 2026-12-23 18:06 | SOL-USDT-SWAP | 59.25 | 59.64/59.16 | 59.37 | — | 0.59929 | 0.0100% | B/compra@58.82 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 18:06 | XRP-USDT-SWAP | 0.77270 | 0.77540/0.77000 | 0.77040 | — | 0.00649 | 0.0100% | — | sem_zona |
| 2026-12-23 18:06 | DOGE-USDT-SWAP | 0.04953 | 0.04965/0.04923 | 0.04933 | res 0.04993 (ha 11 candles) | 0.00046 | 0.0100% | — | sem_zona |
| 2026-12-23 18:06 | ARB-USDT-SWAP | 0.10722 | 0.10797/0.10655 | 0.10675 | sup 0.10249 (ha 6 candles) | 0.00175 | 0.0064% | B/venda@0.10828 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 18:06 | WLD-USDT-SWAP | 0.25720 | 0.25800/0.25260 | 0.25560 | res 0.25670 (ha 21 candles) | 0.00614 | -0.0047% | — | sem_zona |
| 2026-12-23 18:06 | SUI-USDT-SWAP | 0.57090 | 0.57370/0.56850 | 0.57140 | sup 0.55180 (ha 6 candles) | 0.00658 | -0.0007% | — | sem_zona |
| 2026-12-23 18:06 | UNI-USDT-SWAP | 4.3580 | 4.3890/4.3480 | 4.3700 | sup 4.1710 (ha 6 candles) | 0.05500 | 0.0100% | — | sem_zona |
| 2026-12-23 18:06 | LINK-USDT-SWAP | 7.7090 | 7.7420/7.6800 | 7.6880 | — | 0.07121 | 0.0100% | B/venda@7.6920 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-23 19:06 | BTC-USDT-SWAP | 46949.7 | 47176.3/46815.0 | 47073.8 | res 47480.0 (ha 14 candles) | 390.14 | 0.0096% | — | sem_zona |
| 2026-12-23 19:06 | ETH-USDT-SWAP | 1518.8 | 1523.4/1511.0 | 1515.0 | — | 13.65 | 0.0100% | B/venda@1508.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 19:06 | SOL-USDT-SWAP | 58.86 | 59.34/58.59 | 59.37 | — | 0.60143 | 0.0100% | B/compra@58.82 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-23 19:06 | XRP-USDT-SWAP | 0.77070 | 0.77370/0.76810 | 0.77040 | — | 0.00619 | 0.0100% | — | sem_zona |
| 2026-12-23 19:06 | DOGE-USDT-SWAP | 0.04939 | 0.04956/0.04921 | 0.04933 | res 0.04993 (ha 12 candles) | 0.00044 | 0.0097% | — | sem_zona |
| 2026-12-23 19:06 | ARB-USDT-SWAP | 0.10619 | 0.10742/0.10596 | 0.10675 | sup 0.10249 (ha 7 candles) | 0.00166 | 0.0089% | B/venda@0.10828 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-23 19:06 | WLD-USDT-SWAP | 0.25610 | 0.25890/0.25450 | 0.25560 | res 0.26600 (ha 3 candles) | 0.00617 | -0.0017% | — | sem_zona |
| 2026-12-23 19:06 | SUI-USDT-SWAP | 0.56630 | 0.57150/0.56530 | 0.57140 | sup 0.55180 (ha 7 candles) | 0.00638 | 0.0024% | — | sem_zona |
| 2026-12-23 19:06 | UNI-USDT-SWAP | 4.3420 | 4.3660/4.3160 | 4.3700 | sup 4.1710 (ha 7 candles) | 0.05550 | 0.0100% | — | sem_zona |
| 2026-12-23 19:06 | LINK-USDT-SWAP | 7.6550 | 7.7150/7.6430 | 7.6880 | — | 0.07071 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-23 20:06 | BTC-USDT-SWAP | 47040.7 | 47266.2/46896.5 | 47073.8 | res 47480.0 (ha 15 candles) | 397.66 | 0.0075% | — | sem_zona |
| 2026-12-23 20:06 | ETH-USDT-SWAP | 1519.1 | 1538.8/1513.4 | 1515.0 | — | 14.65 | 0.0100% | B/venda@1508.7 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-23 20:06 | SOL-USDT-SWAP | 58.91 | 59.37/58.69 | 59.37 | — | 0.62143 | 0.0100% | B/compra@58.82 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-23 20:06 | XRP-USDT-SWAP | 0.77280 | 0.77740/0.77050 | 0.77040 | — | 0.00626 | 0.0100% | — | sem_zona |
| 2026-12-23 20:06 | DOGE-USDT-SWAP | 0.04955 | 0.04997/0.04937 | 0.04933 | res 0.04993 (ha 13 candles) | 0.00046 | 0.0084% | — | sem_zona |
| 2026-12-23 20:06 | ARB-USDT-SWAP | 0.10749 | 0.10830/0.10617 | 0.10675 | sup 0.10249 (ha 8 candles) | 0.00172 | 0.0065% | B/venda@0.10828 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-23 20:06 | WLD-USDT-SWAP | 0.25690 | 0.25890/0.25540 | 0.25560 | res 0.26600 (ha 4 candles) | 0.00621 | -0.0014% | — | sem_zona |
| 2026-12-23 20:06 | SUI-USDT-SWAP | 0.57030 | 0.57340/0.56610 | 0.57140 | sup 0.55180 (ha 8 candles) | 0.00647 | 0.0043% | — | sem_zona |
| 2026-12-23 20:06 | UNI-USDT-SWAP | 4.3300 | 4.3890/4.3240 | 4.3700 | sup 4.1710 (ha 8 candles) | 0.05750 | 0.0100% | — | sem_zona |
| 2026-12-23 20:06 | LINK-USDT-SWAP | 7.6790 | 7.7280/7.6520 | 7.6880 | — | 0.07350 | 0.0100% | B/venda@7.6710 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 21:06 | BTC-USDT-SWAP | 47044.4 | 47125.0/46901.0 | 47044.4 | res 47350.0 (ha 3 candles) | 392.63 | 0.0064% | — | sem_zona |
| 2026-12-23 21:06 | ETH-USDT-SWAP | 1525.6 | 1526.3/1514.3 | 1525.6 | — | 14.98 | 0.0100% | B/venda@1508.7 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-23 21:06 | SOL-USDT-SWAP | 59.19 | 59.27/58.72 | 59.19 | — | 0.63143 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-23 21:06 | XRP-USDT-SWAP | 0.77490 | 0.77630/0.77060 | 0.77490 | — | 0.00640 | 0.0100% | B/compra@0.77830 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 21:06 | DOGE-USDT-SWAP | 0.04977 | 0.04980/0.04942 | 0.04977 | res 0.04993 (ha 14 candles) | 0.00047 | 0.0069% | — | sem_zona |
| 2026-12-23 21:06 | ARB-USDT-SWAP | 0.10737 | 0.10777/0.10690 | 0.10737 | sup 0.10249 (ha 9 candles) | 0.00168 | 0.0075% | B/venda@0.10828 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-23 21:06 | WLD-USDT-SWAP | 0.25770 | 0.25840/0.25510 | 0.25770 | res 0.26600 (ha 5 candles) | 0.00615 | -0.0023% | — | sem_zona |
| 2026-12-23 21:06 | SUI-USDT-SWAP | 0.57320 | 0.57320/0.56860 | 0.57320 | sup 0.55180 (ha 9 candles) | 0.00645 | 0.0055% | — | sem_zona |
| 2026-12-23 21:06 | UNI-USDT-SWAP | 4.3540 | 4.3550/4.3160 | 4.3540 | sup 4.1710 (ha 9 candles) | 0.05807 | 0.0100% | — | sem_zona |
| 2026-12-23 21:06 | LINK-USDT-SWAP | 7.7110 | 7.7170/7.6580 | 7.7110 | — | 0.07443 | 0.0100% | — | invalidado_setup_B |
| 2026-12-23 22:06 | BTC-USDT-SWAP | 47002.5 | 47147.8/46896.1 | 47044.4 | res 47350.0 (ha 4 candles) | 385.41 | 0.0066% | — | sem_zona |
| 2026-12-23 22:06 | ETH-USDT-SWAP | 1524.9 | 1533.8/1522.1 | 1525.6 | — | 15.05 | 0.0100% | B/venda@1508.7 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-23 22:06 | SOL-USDT-SWAP | 58.92 | 59.32/58.84 | 59.19 | — | 0.63071 | 0.0100% | B/compra@58.53 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 22:06 | XRP-USDT-SWAP | 0.77290 | 0.77690/0.77170 | 0.77490 | — | 0.00634 | 0.0100% | — | invalidado_setup_B |
| 2026-12-23 22:06 | DOGE-USDT-SWAP | 0.04952 | 0.04989/0.04945 | 0.04977 | res 0.04993 (ha 15 candles) | 0.00046 | 0.0058% | — | sem_zona |
| 2026-12-23 22:06 | ARB-USDT-SWAP | 0.10669 | 0.10774/0.10659 | 0.10737 | sup 0.10596 (ha 3 candles) | 0.00162 | 0.0056% | B/venda@0.10828 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-23 22:06 | WLD-USDT-SWAP | 0.25770 | 0.26050/0.25730 | 0.25770 | res 0.26600 (ha 6 candles) | 0.00618 | -0.0036% | — | sem_zona |
| 2026-12-23 22:06 | SUI-USDT-SWAP | 0.56960 | 0.57380/0.56860 | 0.57320 | sup 0.56530 (ha 3 candles) | 0.00635 | 0.0076% | — | sem_zona |
| 2026-12-23 22:06 | UNI-USDT-SWAP | 4.3680 | 4.3850/4.3510 | 4.3540 | sup 4.3160 (ha 3 candles) | 0.05714 | 0.0100% | — | sem_zona |
| 2026-12-23 22:06 | LINK-USDT-SWAP | 7.7090 | 7.7400/7.6970 | 7.7110 | — | 0.07250 | 0.0100% | B/venda@7.6920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 23:06 | BTC-USDT-SWAP | 47089.1 | 47217.7/46890.0 | 47044.4 | res 47350.0 (ha 5 candles) | 395.29 | 0.0060% | — | sem_zona |
| 2026-12-23 23:06 | ETH-USDT-SWAP | 1530.5 | 1533.0/1520.4 | 1525.6 | — | 15.39 | 0.0100% | B/venda@1508.7 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-23 23:06 | SOL-USDT-SWAP | 59.06 | 59.16/58.78 | 59.19 | — | 0.62429 | 0.0100% | B/compra@58.53 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-23 23:06 | XRP-USDT-SWAP | 0.77420 | 0.77590/0.77150 | 0.77490 | — | 0.00637 | 0.0100% | B/compra@0.77370 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-23 23:06 | DOGE-USDT-SWAP | 0.04973 | 0.04981/0.04941 | 0.04977 | res 0.04997 (ha 3 candles) | 0.00047 | 0.0047% | — | sem_zona |
| 2026-12-23 23:06 | ARB-USDT-SWAP | 0.10640 | 0.10675/0.10630 | 0.10737 | sup 0.10596 (ha 4 candles) | 0.00157 | 0.0054% | B/venda@0.10828 (1t/3c) | zona_mapeada_setup_B |
| 2026-12-23 23:06 | WLD-USDT-SWAP | 0.25590 | 0.25840/0.25560 | 0.25770 | res 0.26600 (ha 7 candles) | 0.00604 | -0.0062% | — | sem_zona |
| 2026-12-23 23:06 | SUI-USDT-SWAP | 0.57100 | 0.57210/0.56840 | 0.57320 | sup 0.56530 (ha 4 candles) | 0.00638 | 0.0100% | — | sem_zona |
| 2026-12-23 23:06 | UNI-USDT-SWAP | 4.3750 | 4.3990/4.3600 | 4.3540 | sup 4.3160 (ha 4 candles) | 0.05850 | 0.0100% | — | sem_zona |
| 2026-12-23 23:06 | LINK-USDT-SWAP | 7.7640 | 7.7740/7.6890 | 7.7110 | — | 0.07593 | 0.0100% | — | invalidado_setup_B |
| 2026-12-24 00:06 | BTC-USDT-SWAP | 47156.4 | 47267.4/47077.1 | 47044.4 | res 47350.0 (ha 6 candles) | 392.68 | 0.0068% | — | sem_zona |
| 2026-12-24 00:06 | ETH-USDT-SWAP | 1534.4 | 1536.4/1529.1 | 1525.6 | — | 15.25 | 0.0100% | B/venda@1508.7 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-24 00:06 | SOL-USDT-SWAP | 59.10 | 59.28/59.05 | 59.19 | — | 0.61214 | 0.0100% | B/compra@58.53 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-24 00:06 | XRP-USDT-SWAP | 0.77590 | 0.77680/0.77370 | 0.77490 | — | 0.00627 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-24 00:06 | DOGE-USDT-SWAP | 0.04983 | 0.04999/0.04972 | 0.04977 | res 0.04997 (ha 4 candles) | 0.00047 | 0.0045% | — | sem_zona |
| 2026-12-24 00:06 | ARB-USDT-SWAP | 0.10659 | 0.10687/0.10626 | 0.10737 | sup 0.10596 (ha 5 candles) | 0.00156 | 0.0036% | B/venda@0.10828 (1t/4c) | zona_mapeada_setup_B |
| 2026-12-24 00:06 | WLD-USDT-SWAP | 0.25710 | 0.25720/0.25480 | 0.25770 | res 0.26600 (ha 8 candles) | 0.00578 | -0.0101% | — | sem_zona |
| 2026-12-24 00:06 | SUI-USDT-SWAP | 0.57010 | 0.57240/0.56970 | 0.57320 | sup 0.56530 (ha 5 candles) | 0.00616 | 0.0100% | — | sem_zona |
| 2026-12-24 00:06 | UNI-USDT-SWAP | 4.3810 | 4.4270/4.3670 | 4.3540 | sup 4.3160 (ha 3 candles) | 0.06029 | 0.0100% | — | sem_zona |
| 2026-12-24 00:06 | LINK-USDT-SWAP | 7.7770 | 7.8020/7.7630 | 7.7110 | — | 0.07343 | 0.0100% | B/compra@7.7760 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 01:06 | BTC-USDT-SWAP | 47146.8 | 47183.4/46981.3 | 47146.8 | res 47350.0 (ha 7 candles) | 366.82 | 0.0075% | — | sem_zona |
| 2026-12-24 01:06 | ETH-USDT-SWAP | 1529.1 | 1534.6/1524.0 | 1529.1 | res 1538.8 (ha 5 candles) | 14.49 | 0.0098% | B/venda@1508.7 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-24 01:06 | SOL-USDT-SWAP | 59.08 | 59.14/58.85 | 59.08 | res 59.85 (ha 9 candles) | 0.57071 | 0.0090% | B/compra@58.53 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-24 01:06 | XRP-USDT-SWAP | 0.77890 | 0.77950/0.77370 | 0.77890 | res 0.77740 (ha 5 candles) | 0.00594 | 0.0100% | A/compra@0.77740 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-24 01:06 | DOGE-USDT-SWAP | 0.04990 | 0.04997/0.04975 | 0.04990 | res 0.04997 (ha 5 candles) | 0.00044 | 0.0031% | — | sem_zona |
| 2026-12-24 01:06 | ARB-USDT-SWAP | 0.10631 | 0.10677/0.10623 | 0.10631 | — | 0.00146 | 0.0039% | B/venda@0.10828 (1t/5c) | zona_mapeada_setup_B |
| 2026-12-24 01:06 | WLD-USDT-SWAP | 0.25720 | 0.26040/0.25570 | 0.25720 | res 0.26050 (ha 3 candles) | 0.00561 | -0.0109% | — | sem_zona |
| 2026-12-24 01:06 | SUI-USDT-SWAP | 0.56980 | 0.57080/0.56830 | 0.56980 | — | 0.00553 | 0.0100% | B/compra@0.57170 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 01:06 | UNI-USDT-SWAP | 4.3860 | 4.3990/4.3780 | 4.3860 | — | 0.05693 | 0.0100% | B/compra@4.4070 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 01:06 | LINK-USDT-SWAP | 7.7390 | 7.7860/7.7310 | 7.7390 | res 7.7420 (ha 7 candles) | 0.06679 | 0.0100% | — | invalidado_setup_B |
| 2026-12-24 02:06 | BTC-USDT-SWAP | 47173.2 | 47277.7/47112.3 | 47146.8 | res 47350.0 (ha 8 candles) | 319.28 | 0.0069% | — | sem_zona |
| 2026-12-24 02:06 | ETH-USDT-SWAP | 1531.0 | 1534.2/1527.4 | 1529.1 | res 1538.8 (ha 6 candles) | 12.88 | 0.0089% | B/venda@1508.7 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-24 02:06 | SOL-USDT-SWAP | 59.12 | 59.20/59.01 | 59.08 | res 59.85 (ha 10 candles) | 0.52714 | 0.0087% | B/compra@58.53 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-24 02:06 | XRP-USDT-SWAP | 0.78120 | 0.78390/0.77770 | 0.77890 | res 0.77740 (ha 6 candles) | 0.00579 | 0.0100% | A/compra@0.77740 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-24 02:06 | DOGE-USDT-SWAP | 0.04996 | 0.05014/0.04989 | 0.04990 | res 0.04997 (ha 6 candles) | 0.00040 | 0.0032% | — | sem_zona |
| 2026-12-24 02:06 | ARB-USDT-SWAP | 0.10632 | 0.10671/0.10620 | 0.10631 | — | 0.00137 | 0.0046% | B/venda@0.10828 (1t/6c) | zona_mapeada_setup_B |
| 2026-12-24 02:06 | WLD-USDT-SWAP | 0.25730 | 0.25850/0.25650 | 0.25720 | res 0.26050 (ha 4 candles) | 0.00534 | -0.0119% | — | sem_zona |
| 2026-12-24 02:06 | SUI-USDT-SWAP | 0.56890 | 0.57100/0.56830 | 0.56980 | — | 0.00519 | 0.0100% | — | invalidado_setup_B |
| 2026-12-24 02:06 | UNI-USDT-SWAP | 4.3860 | 4.3970/4.3800 | 4.3860 | — | 0.05393 | 0.0100% | — | invalidado_setup_B |
| 2026-12-24 02:06 | LINK-USDT-SWAP | 7.7390 | 7.7630/7.7290 | 7.7390 | res 7.7420 (ha 8 candles) | 0.06171 | 0.0100% | — | sem_zona |
| 2026-12-24 03:06 | BTC-USDT-SWAP | 47716.1 | 47888.0/47156.7 | 47146.8 | res 47350.0 (ha 9 candles) | 313.44 | 0.0055% | A/compra@47350.0 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-24 03:06 | ETH-USDT-SWAP | 1544.0 | 1548.2/1530.0 | 1529.1 | res 1538.8 (ha 7 candles) | 12.28 | 0.0087% | — | zona_expirada_setup_B |
| 2026-12-24 03:06 | SOL-USDT-SWAP | 59.59 | 59.78/59.05 | 59.08 | res 59.85 (ha 11 candles) | 0.50929 | 0.0090% | B/compra@58.53 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-24 03:06 | XRP-USDT-SWAP | 0.78500 | 0.78750/0.78060 | 0.77890 | res 0.77740 (ha 7 candles) | 0.00556 | 0.0100% | A/compra@0.77740 (1t/1c) | zona_mapeada_setup_A |
| 2026-12-24 03:06 | DOGE-USDT-SWAP | 0.05010 | 0.05033/0.04987 | 0.04990 | res 0.04997 (ha 7 candles) | 0.00039 | 0.0044% | A/compra@0.04997 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-24 03:06 | ARB-USDT-SWAP | 0.10749 | 0.10776/0.10607 | 0.10631 | — | 0.00135 | 0.0000% | B/venda@0.10828 (1t/7c) | zona_mapeada_setup_B |
| 2026-12-24 03:06 | WLD-USDT-SWAP | 0.25930 | 0.26070/0.25480 | 0.25720 | res 0.26050 (ha 5 candles) | 0.00511 | -0.0117% | — | sem_zona |
| 2026-12-24 03:06 | SUI-USDT-SWAP | 0.57260 | 0.57510/0.56750 | 0.56980 | — | 0.00516 | 0.0100% | B/compra@0.57430 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 03:06 | UNI-USDT-SWAP | 4.4320 | 4.4460/4.3720 | 4.3860 | — | 0.05514 | 0.0100% | — | sem_zona |
| 2026-12-24 03:06 | LINK-USDT-SWAP | 7.7650 | 7.7950/7.7240 | 7.7390 | res 7.8020 (ha 3 candles) | 0.05950 | 0.0100% | — | sem_zona |
| 2026-12-24 04:06 | BTC-USDT-SWAP | 47602.8 | 47975.7/47517.4 | 47146.8 | res 47350.0 (ha 10 candles) | 323.65 | 0.0038% | A/compra@47350.0 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-24 04:06 | ETH-USDT-SWAP | 1540.3 | 1551.8/1537.6 | 1529.1 | res 1538.8 (ha 8 candles) | 12.42 | 0.0079% | A/compra@1538.8 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-24 04:06 | SOL-USDT-SWAP | 59.53 | 59.83/59.34 | 59.08 | res 59.85 (ha 12 candles) | 0.51571 | 0.0093% | B/compra@58.53 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-24 04:06 | XRP-USDT-SWAP | 0.78470 | 0.79070/0.78430 | 0.77890 | res 0.77740 (ha 8 candles) | 0.00574 | 0.0100% | A/compra@0.77740 (1t/2c) | zona_mapeada_setup_A |
| 2026-12-24 04:06 | DOGE-USDT-SWAP | 0.04993 | 0.05035/0.04989 | 0.04990 | res 0.04997 (ha 8 candles) | 0.00040 | 0.0057% | A/compra@0.04997 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-24 04:06 | ARB-USDT-SWAP | 0.10713 | 0.10773/0.10679 | 0.10631 | — | 0.00133 | -0.0030% | — | zona_expirada_setup_B |
| 2026-12-24 04:06 | WLD-USDT-SWAP | 0.25750 | 0.25960/0.25610 | 0.25720 | res 0.26050 (ha 6 candles) | 0.00482 | -0.0107% | — | sem_zona |
| 2026-12-24 04:06 | SUI-USDT-SWAP | 0.57190 | 0.57430/0.57050 | 0.56980 | — | 0.00512 | 0.0086% | — | invalidado_setup_B |
| 2026-12-24 04:06 | UNI-USDT-SWAP | 4.4360 | 4.4580/4.4150 | 4.3860 | — | 0.05457 | 0.0100% | — | sem_zona |
| 2026-12-24 04:06 | LINK-USDT-SWAP | 7.7580 | 7.7810/7.7310 | 7.7390 | res 7.8020 (ha 4 candles) | 0.05914 | 0.0087% | — | sem_zona |
| 2026-12-24 05:06 | BTC-USDT-SWAP | 47800.5 | 47870.0/47596.9 | 47800.5 | res 47350.0 (ha 11 candles) | 311.59 | 0.0031% | A/compra@47350.0 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-24 05:06 | ETH-USDT-SWAP | 1553.5 | 1556.2/1540.0 | 1553.5 | res 1538.8 (ha 9 candles) | 12.44 | 0.0072% | — | descartado_rr_baixo_setup_A |
| 2026-12-24 05:06 | SOL-USDT-SWAP | 59.75 | 59.83/59.48 | 59.75 | — | 0.49714 | 0.0087% | B/compra@58.53 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-24 05:06 | XRP-USDT-SWAP | 0.78960 | 0.79040/0.78450 | 0.78960 | res 0.77740 (ha 9 candles) | 0.00568 | 0.0100% | A/compra@0.77740 (1t/3c) | zona_mapeada_setup_A |
| 2026-12-24 05:06 | DOGE-USDT-SWAP | 0.05012 | 0.05021/0.04985 | 0.05012 | res 0.04997 (ha 9 candles) | 0.00039 | 0.0086% | — | descartado_rr_baixo_setup_A |
| 2026-12-24 05:06 | ARB-USDT-SWAP | 0.11146 | 0.11162/0.10712 | 0.11146 | — | 0.00147 | 0.0012% | B/venda@0.11256 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 05:06 | WLD-USDT-SWAP | 0.25850 | 0.26070/0.25660 | 0.25850 | — | 0.00437 | -0.0084% | — | sem_zona |
| 2026-12-24 05:06 | SUI-USDT-SWAP | 0.57460 | 0.57550/0.57080 | 0.57460 | — | 0.00489 | 0.0083% | B/compra@0.57170 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 05:06 | UNI-USDT-SWAP | 4.4790 | 4.4850/4.4230 | 4.4790 | — | 0.05064 | 0.0100% | — | sem_zona |
| 2026-12-24 05:06 | LINK-USDT-SWAP | 7.8130 | 7.8280/7.7530 | 7.8130 | res 7.8020 (ha 5 candles) | 0.05886 | 0.0079% | A/compra@7.8020 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-24 06:06 | BTC-USDT-SWAP | 48065.7 | 48286.2/47781.5 | 47800.5 | res 47350.0 (ha 12 candles) | 333.13 | 0.0033% | A/compra@47350.0 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-24 06:06 | ETH-USDT-SWAP | 1566.8 | 1572.8/1552.7 | 1553.5 | res 1538.8 (ha 10 candles) | 13.38 | 0.0083% | — | sem_zona |
| 2026-12-24 06:06 | SOL-USDT-SWAP | 60.19 | 60.45/59.72 | 59.75 | — | 0.48643 | 0.0092% | — | zona_expirada_setup_B |
| 2026-12-24 06:06 | XRP-USDT-SWAP | 0.79090 | 0.79400/0.78900 | 0.78960 | res 0.77740 (ha 10 candles) | 0.00548 | 0.0100% | A/compra@0.77740 (1t/4c) | zona_mapeada_setup_A |
| 2026-12-24 06:06 | DOGE-USDT-SWAP | 0.05043 | 0.05064/0.05009 | 0.05012 | res 0.04997 (ha 10 candles) | 0.00039 | 0.0100% | — | sem_zona |
| 2026-12-24 06:06 | ARB-USDT-SWAP | 0.11236 | 0.11336/0.11119 | 0.11146 | — | 0.00143 | 0.0044% | B/venda@0.11256 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-24 06:06 | WLD-USDT-SWAP | 0.26210 | 0.26410/0.25850 | 0.25850 | — | 0.00396 | -0.0109% | — | sem_zona |
| 2026-12-24 06:06 | SUI-USDT-SWAP | 0.57930 | 0.58260/0.57430 | 0.57460 | — | 0.00497 | 0.0070% | B/compra@0.57170 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-24 06:06 | UNI-USDT-SWAP | 4.5350 | 4.5560/4.4790 | 4.4790 | — | 0.05000 | 0.0100% | — | sem_zona |
| 2026-12-24 06:06 | LINK-USDT-SWAP | 7.8530 | 7.8930/7.8130 | 7.8130 | res 7.8020 (ha 6 candles) | 0.06100 | 0.0073% | A/compra@7.8020 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-24 07:06 | BTC-USDT-SWAP | 48226.8 | 48343.9/48022.6 | 47800.5 | res 47350.0 (ha 13 candles) | 336.24 | 0.0041% | A/compra@47350.0 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-24 07:06 | ETH-USDT-SWAP | 1572.8 | 1576.3/1565.0 | 1553.5 | res 1538.8 (ha 11 candles) | 13.61 | 0.0081% | — | sem_zona |
| 2026-12-24 07:06 | SOL-USDT-SWAP | 60.40 | 60.62/60.04 | 59.75 | — | 0.49357 | 0.0088% | B/venda@60.67 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 07:06 | XRP-USDT-SWAP | 0.78870 | 0.79300/0.78820 | 0.78960 | res 0.77740 (ha 11 candles) | 0.00552 | 0.0100% | A/compra@0.77740 (1t/5c) | zona_mapeada_setup_A |
| 2026-12-24 07:06 | DOGE-USDT-SWAP | 0.05047 | 0.05059/0.05035 | 0.05012 | res 0.04997 (ha 11 candles) | 0.00039 | 0.0100% | — | sem_zona |
| 2026-12-24 07:06 | ARB-USDT-SWAP | 0.11177 | 0.11291/0.11125 | 0.11146 | — | 0.00144 | 0.0061% | — | confirmado_calibracao_setup_B |
| 2026-12-24 07:06 | WLD-USDT-SWAP | 0.26740 | 0.26840/0.26160 | 0.25850 | — | 0.00411 | -0.0108% | B/venda@0.26820 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 07:06 | SUI-USDT-SWAP | 0.58060 | 0.58200/0.57860 | 0.57460 | — | 0.00485 | 0.0058% | B/compra@0.57170 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-24 07:06 | UNI-USDT-SWAP | 4.5310 | 4.5500/4.5090 | 4.4790 | — | 0.04736 | 0.0100% | — | sem_zona |
| 2026-12-24 07:06 | LINK-USDT-SWAP | 7.8870 | 7.9060/7.8390 | 7.8130 | res 7.8020 (ha 7 candles) | 0.06200 | 0.0049% | A/compra@7.8020 (1t/1c) | zona_mapeada_setup_A |
| 2026-12-24 08:06 | BTC-USDT-SWAP | 48200.2 | 48393.4/48080.0 | 47800.5 | res 47350.0 (ha 14 candles) | 335.31 | 0.0036% | A/compra@47350.0 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-24 08:06 | ETH-USDT-SWAP | 1566.4 | 1573.7/1561.8 | 1553.5 | res 1538.8 (ha 12 candles) | 13.62 | 0.0075% | — | sem_zona |
| 2026-12-24 08:06 | SOL-USDT-SWAP | 60.30 | 60.58/60.28 | 59.75 | — | 0.48071 | 0.0060% | — | descartado_rr_baixo_setup_B |
| 2026-12-24 08:06 | XRP-USDT-SWAP | 0.78580 | 0.79060/0.78570 | 0.78960 | res 0.77740 (ha 12 candles) | 0.00549 | 0.0100% | A/compra@0.77740 (1t/6c) | zona_mapeada_setup_A |
| 2026-12-24 08:06 | DOGE-USDT-SWAP | 0.05011 | 0.05056/0.05008 | 0.05012 | res 0.04997 (ha 12 candles) | 0.00039 | 0.0100% | — | sem_zona |
| 2026-12-24 08:06 | ARB-USDT-SWAP | 0.11160 | 0.11358/0.11137 | 0.11146 | — | 0.00149 | 0.0100% | — | sem_zona |
| 2026-12-24 08:06 | WLD-USDT-SWAP | 0.26740 | 0.27120/0.26360 | 0.25850 | — | 0.00427 | -0.0067% | B/venda@0.26820 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-24 08:06 | SUI-USDT-SWAP | 0.57990 | 0.58280/0.57970 | 0.57460 | — | 0.00470 | 0.0058% | B/compra@0.57170 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-24 08:06 | UNI-USDT-SWAP | 4.4860 | 4.5420/4.4800 | 4.4790 | — | 0.04886 | 0.0100% | — | sem_zona |
| 2026-12-24 08:06 | LINK-USDT-SWAP | 7.8660 | 7.9140/7.8660 | 7.8130 | res 7.8020 (ha 8 candles) | 0.06100 | 0.0069% | A/compra@7.8020 (1t/2c) | zona_mapeada_setup_A |
| 2026-12-24 09:06 | BTC-USDT-SWAP | 48301.5 | 48499.9/48051.3 | 48301.5 | res 47350.0 (ha 15 candles) | 341.54 | 0.0044% | A/compra@47350.0 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-24 09:06 | ETH-USDT-SWAP | 1563.2 | 1567.8/1557.3 | 1563.2 | res 1538.8 (ha 13 candles) | 13.49 | 0.0066% | — | sem_zona |
| 2026-12-24 09:06 | SOL-USDT-SWAP | 60.45 | 60.53/60.18 | 60.45 | — | 0.45214 | 0.0045% | — | sem_zona |
| 2026-12-24 09:06 | XRP-USDT-SWAP | 0.78850 | 0.78990/0.78370 | 0.78850 | res 0.79400 (ha 3 candles) | 0.00553 | 0.0100% | A/compra@0.77740 (1t/7c) | zona_mapeada_setup_A |
| 2026-12-24 09:06 | DOGE-USDT-SWAP | 0.05016 | 0.05020/0.04989 | 0.05016 | res 0.05064 (ha 3 candles) | 0.00039 | 0.0100% | — | sem_zona |
| 2026-12-24 09:06 | ARB-USDT-SWAP | 0.11194 | 0.11247/0.11093 | 0.11194 | — | 0.00150 | 0.0100% | — | sem_zona |
| 2026-12-24 09:06 | WLD-USDT-SWAP | 0.26430 | 0.27100/0.26420 | 0.26430 | — | 0.00444 | -0.0028% | — | descartado_rr_baixo_setup_B |
| 2026-12-24 09:06 | SUI-USDT-SWAP | 0.58050 | 0.58240/0.57820 | 0.58050 | — | 0.00456 | 0.0072% | B/compra@0.57170 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-24 09:06 | UNI-USDT-SWAP | 4.4700 | 4.4960/4.4510 | 4.4700 | — | 0.04850 | 0.0100% | — | sem_zona |
| 2026-12-24 09:06 | LINK-USDT-SWAP | 7.8880 | 7.9050/7.8440 | 7.8880 | res 7.8020 (ha 9 candles) | 0.06021 | 0.0075% | A/compra@7.8020 (1t/3c) | zona_mapeada_setup_A |
| 2026-12-24 10:06 | BTC-USDT-SWAP | 48489.5 | 48549.5/48199.2 | 48301.5 | res 47350.0 (ha 16 candles) | 340.16 | 0.0069% | A/compra@47350.0 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-24 10:06 | ETH-USDT-SWAP | 1568.6 | 1570.0/1559.8 | 1563.2 | res 1576.3 (ha 3 candles) | 12.40 | 0.0063% | — | sem_zona |
| 2026-12-24 10:06 | SOL-USDT-SWAP | 60.62 | 60.66/60.38 | 60.45 | — | 0.42357 | 0.0032% | — | sem_zona |
| 2026-12-24 10:06 | XRP-USDT-SWAP | 0.78800 | 0.79070/0.78670 | 0.78850 | res 0.79400 (ha 4 candles) | 0.00532 | 0.0100% | — | zona_expirada_setup_A |
| 2026-12-24 10:06 | DOGE-USDT-SWAP | 0.05016 | 0.05025/0.04999 | 0.05016 | res 0.05064 (ha 4 candles) | 0.00036 | 0.0100% | — | sem_zona |
| 2026-12-24 10:06 | ARB-USDT-SWAP | 0.11110 | 0.11244/0.11095 | 0.11194 | — | 0.00145 | 0.0100% | — | sem_zona |
| 2026-12-24 10:06 | WLD-USDT-SWAP | 0.26760 | 0.27020/0.26220 | 0.26430 | — | 0.00476 | -0.0004% | B/venda@0.26540 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 10:06 | SUI-USDT-SWAP | 0.57970 | 0.58110/0.57780 | 0.58050 | — | 0.00427 | 0.0098% | B/compra@0.57170 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-24 10:06 | UNI-USDT-SWAP | 4.4730 | 4.4900/4.4490 | 4.4700 | — | 0.04679 | 0.0100% | — | sem_zona |
| 2026-12-24 10:06 | LINK-USDT-SWAP | 7.8930 | 7.9340/7.8760 | 7.8880 | res 7.8020 (ha 10 candles) | 0.05893 | 0.0043% | A/compra@7.8020 (1t/4c) | zona_mapeada_setup_A |
| 2026-12-24 11:06 | BTC-USDT-SWAP | 48562.5 | 48754.4/48431.4 | 48301.5 | res 47350.0 (ha 17 candles) | 347.23 | 0.0100% | — | zona_expirada_setup_A |
| 2026-12-24 11:06 | ETH-USDT-SWAP | 1567.1 | 1578.6/1564.5 | 1563.2 | res 1576.3 (ha 4 candles) | 12.55 | 0.0058% | — | sem_zona |
| 2026-12-24 11:06 | SOL-USDT-SWAP | 60.44 | 60.89/60.37 | 60.45 | — | 0.42143 | 0.0024% | — | sem_zona |
| 2026-12-24 11:06 | XRP-USDT-SWAP | 0.79350 | 0.79480/0.78790 | 0.78850 | res 0.79400 (ha 5 candles) | 0.00541 | 0.0100% | — | sem_zona |
| 2026-12-24 11:06 | DOGE-USDT-SWAP | 0.05029 | 0.05048/0.05015 | 0.05016 | res 0.05064 (ha 5 candles) | 0.00036 | 0.0100% | — | sem_zona |
| 2026-12-24 11:06 | ARB-USDT-SWAP | 0.11056 | 0.11151/0.11052 | 0.11194 | — | 0.00146 | 0.0100% | — | sem_zona |
| 2026-12-24 11:06 | WLD-USDT-SWAP | 0.26520 | 0.27230/0.26510 | 0.26430 | — | 0.00504 | 0.0016% | — | descartado_rr_baixo_setup_B |
| 2026-12-24 11:06 | SUI-USDT-SWAP | 0.57930 | 0.58240/0.57870 | 0.58050 | — | 0.00421 | 0.0097% | B/compra@0.57170 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-24 11:06 | UNI-USDT-SWAP | 4.4480 | 4.5030/4.4470 | 4.4700 | — | 0.04800 | 0.0100% | — | sem_zona |
| 2026-12-24 11:06 | LINK-USDT-SWAP | 7.8650 | 7.9300/7.8640 | 7.8880 | res 7.8020 (ha 11 candles) | 0.05943 | 0.0029% | A/compra@7.8020 (1t/5c) | zona_mapeada_setup_A |
| 2026-12-24 12:06 | BTC-USDT-SWAP | 49039.5 | 49168.0/48140.1 | 48301.5 | res 47350.0 (ha 18 candles) | 402.67 | 0.0100% | — | sem_zona |
| 2026-12-24 12:06 | ETH-USDT-SWAP | 1574.5 | 1582.0/1555.7 | 1563.2 | res 1576.3 (ha 5 candles) | 13.59 | 0.0063% | — | sem_zona |
| 2026-12-24 12:06 | SOL-USDT-SWAP | 61.03 | 61.28/60.16 | 60.45 | — | 0.46714 | 0.0030% | B/venda@61.11 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 12:06 | XRP-USDT-SWAP | 0.81150 | 0.81780/0.79120 | 0.78850 | res 0.79400 (ha 6 candles) | 0.00694 | 0.0100% | A/compra@0.79400 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-24 12:06 | DOGE-USDT-SWAP | 0.05062 | 0.05076/0.04998 | 0.05016 | res 0.05064 (ha 6 candles) | 0.00038 | 0.0100% | — | sem_zona |
| 2026-12-24 12:06 | ARB-USDT-SWAP | 0.11081 | 0.11113/0.10956 | 0.11194 | — | 0.00149 | 0.0100% | — | sem_zona |
| 2026-12-24 12:06 | WLD-USDT-SWAP | 0.26120 | 0.26710/0.25800 | 0.26430 | — | 0.00546 | 0.0011% | — | sem_zona |
| 2026-12-24 12:06 | SUI-USDT-SWAP | 0.58320 | 0.58470/0.57420 | 0.58050 | — | 0.00459 | 0.0100% | B/compra@0.57170 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-24 12:06 | UNI-USDT-SWAP | 4.4650 | 4.4780/4.4250 | 4.4700 | — | 0.04936 | 0.0100% | — | sem_zona |
| 2026-12-24 12:06 | LINK-USDT-SWAP | 7.9260 | 7.9430/7.8450 | 7.8880 | res 7.8020 (ha 12 candles) | 0.06336 | 0.0046% | A/compra@7.8020 (1t/6c) | zona_mapeada_setup_A |
| 2026-12-24 13:06 | BTC-USDT-SWAP | 49349.8 | 49899.0/49000.1 | 49349.8 | res 47350.0 (ha 19 candles) | 443.47 | 0.0100% | — | sem_zona |
| 2026-12-24 13:06 | ETH-USDT-SWAP | 1577.6 | 1603.9/1566.0 | 1577.6 | res 1576.3 (ha 6 candles) | 15.40 | 0.0074% | A/compra@1576.3 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-24 13:06 | SOL-USDT-SWAP | 61.35 | 62.24/60.89 | 61.35 | — | 0.53643 | 0.0062% | — | invalidado_setup_B |
| 2026-12-24 13:06 | XRP-USDT-SWAP | 0.82010 | 0.82590/0.81010 | 0.82010 | res 0.79400 (ha 7 candles) | 0.00775 | 0.0100% | A/compra@0.79400 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-24 13:06 | DOGE-USDT-SWAP | 0.05086 | 0.05156/0.05058 | 0.05086 | res 0.05064 (ha 7 candles) | 0.00043 | 0.0100% | A/compra@0.05064 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-24 13:06 | ARB-USDT-SWAP | 0.11068 | 0.11237/0.10990 | 0.11068 | — | 0.00164 | 0.0100% | B/venda@0.11150 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 13:06 | WLD-USDT-SWAP | 0.26150 | 0.26480/0.25940 | 0.26150 | — | 0.00565 | -0.0019% | — | sem_zona |
| 2026-12-24 13:06 | SUI-USDT-SWAP | 0.59120 | 0.59430/0.58280 | 0.59120 | — | 0.00514 | 0.0076% | — | zona_expirada_setup_B |
| 2026-12-24 13:06 | UNI-USDT-SWAP | 4.4750 | 4.5330/4.4440 | 4.4750 | — | 0.05293 | 0.0100% | — | sem_zona |
| 2026-12-24 13:06 | LINK-USDT-SWAP | 8.0300 | 8.1020/7.9260 | 8.0300 | res 7.8020 (ha 13 candles) | 0.06986 | 0.0067% | A/compra@7.8020 (1t/7c) | zona_mapeada_setup_A |
| 2026-12-24 14:06 | BTC-USDT-SWAP | 49776.1 | 49970.0/49333.7 | 49349.8 | res 47350.0 (ha 20 candles) | 475.33 | 0.0096% | — | sem_zona |
| 2026-12-24 14:06 | ETH-USDT-SWAP | 1581.6 | 1589.3/1573.4 | 1577.6 | res 1576.3 (ha 7 candles) | 16.01 | 0.0068% | A/compra@1576.3 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-24 14:06 | SOL-USDT-SWAP | 61.48 | 61.90/61.28 | 61.35 | — | 0.56429 | 0.0081% | B/venda@61.57 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 14:06 | XRP-USDT-SWAP | 0.81860 | 0.82070/0.81300 | 0.82010 | res 0.79400 (ha 8 candles) | 0.00808 | 0.0100% | A/compra@0.79400 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-24 14:06 | DOGE-USDT-SWAP | 0.05078 | 0.05128/0.05074 | 0.05086 | res 0.05064 (ha 8 candles) | 0.00044 | 0.0100% | A/compra@0.05064 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-24 14:06 | ARB-USDT-SWAP | 0.11043 | 0.11158/0.11036 | 0.11068 | — | 0.00168 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-24 14:06 | WLD-USDT-SWAP | 0.26450 | 0.26740/0.26150 | 0.26150 | — | 0.00590 | -0.0022% | B/venda@0.26820 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 14:06 | SUI-USDT-SWAP | 0.58710 | 0.59420/0.58680 | 0.59120 | — | 0.00548 | 0.0027% | — | sem_zona |
| 2026-12-24 14:06 | UNI-USDT-SWAP | 4.4710 | 4.4980/4.4510 | 4.4750 | — | 0.05200 | 0.0100% | — | sem_zona |
| 2026-12-24 14:06 | LINK-USDT-SWAP | 7.9900 | 8.0560/7.9860 | 8.0300 | res 7.8020 (ha 14 candles) | 0.07207 | 0.0079% | — | zona_expirada_setup_A |
| 2026-12-24 15:06 | BTC-USDT-SWAP | 49571.0 | 49867.0/49402.5 | 49349.8 | res 47350.0 (ha 21 candles) | 494.07 | 0.0063% | — | sem_zona |
| 2026-12-24 15:06 | ETH-USDT-SWAP | 1572.1 | 1584.5/1563.8 | 1577.6 | res 1576.3 (ha 8 candles) | 16.73 | 0.0059% | — | invalidado_setup_A |
| 2026-12-24 15:06 | SOL-USDT-SWAP | 61.12 | 61.55/60.78 | 61.35 | — | 0.59857 | 0.0100% | B/venda@61.57 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-24 15:06 | XRP-USDT-SWAP | 0.81640 | 0.82140/0.80740 | 0.82010 | res 0.79400 (ha 9 candles) | 0.00866 | 0.0100% | A/compra@0.79400 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-24 15:06 | DOGE-USDT-SWAP | 0.05048 | 0.05093/0.05025 | 0.05086 | res 0.05064 (ha 9 candles) | 0.00048 | 0.0100% | — | invalidado_setup_A |
| 2026-12-24 15:06 | ARB-USDT-SWAP | 0.11026 | 0.11112/0.10991 | 0.11068 | — | 0.00173 | 0.0088% | — | sem_zona |
| 2026-12-24 15:06 | WLD-USDT-SWAP | 0.26700 | 0.26850/0.26360 | 0.26150 | — | 0.00591 | -0.0021% | B/venda@0.26820 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-24 15:06 | SUI-USDT-SWAP | 0.58590 | 0.58930/0.58380 | 0.59120 | — | 0.00569 | 0.0009% | B/venda@0.58240 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 15:06 | UNI-USDT-SWAP | 4.4760 | 4.5050/4.4510 | 4.4750 | — | 0.05436 | 0.0099% | — | sem_zona |
| 2026-12-24 15:06 | LINK-USDT-SWAP | 7.9590 | 8.0180/7.9250 | 8.0300 | res 7.8020 (ha 15 candles) | 0.07479 | 0.0088% | — | sem_zona |
| 2026-12-24 16:06 | BTC-USDT-SWAP | 48660.0 | 49580.0/48451.0 | 49349.8 | res 47350.0 (ha 22 candles) | 562.90 | 0.0034% | — | sem_zona |
| 2026-12-24 16:06 | ETH-USDT-SWAP | 1545.3 | 1572.4/1536.5 | 1577.6 | res 1603.9 (ha 3 candles) | 18.81 | 0.0031% | — | sem_zona |
| 2026-12-24 16:06 | SOL-USDT-SWAP | 60.15 | 61.14/59.84 | 61.35 | — | 0.67786 | 0.0100% | B/venda@61.57 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-24 16:06 | XRP-USDT-SWAP | 0.80340 | 0.81680/0.79610 | 0.82010 | res 0.82590 (ha 3 candles) | 0.00970 | 0.0100% | A/compra@0.79400 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-24 16:06 | DOGE-USDT-SWAP | 0.04969 | 0.05048/0.04939 | 0.05086 | res 0.05156 (ha 3 candles) | 0.00054 | 0.0100% | — | sem_zona |
| 2026-12-24 16:06 | ARB-USDT-SWAP | 0.10761 | 0.11040/0.10674 | 0.11068 | — | 0.00195 | 0.0085% | B/venda@0.10828 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 16:06 | WLD-USDT-SWAP | 0.25940 | 0.26730/0.25840 | 0.26150 | — | 0.00641 | -0.0043% | — | descartado_rr_baixo_setup_B |
| 2026-12-24 16:06 | SUI-USDT-SWAP | 0.57570 | 0.58620/0.57190 | 0.59120 | — | 0.00652 | -0.0002% | — | descartado_rr_baixo_setup_B |
| 2026-12-24 16:06 | UNI-USDT-SWAP | 4.4240 | 4.4790/4.3930 | 4.4750 | — | 0.05929 | 0.0077% | B/compra@4.4070 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 16:06 | LINK-USDT-SWAP | 7.8390 | 7.9630/7.7850 | 8.0300 | res 8.1020 (ha 3 candles) | 0.08507 | 0.0100% | B/compra@7.7760 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 17:06 | BTC-USDT-SWAP | 48331.6 | 48704.6/48245.9 | 48331.6 | res 49970.0 (ha 3 candles) | 543.43 | -0.0008% | — | sem_zona |
| 2026-12-24 17:06 | ETH-USDT-SWAP | 1532.9 | 1547.2/1531.0 | 1532.9 | res 1603.9 (ha 4 candles) | 18.66 | -0.0006% | B/compra@1530.1 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 17:06 | SOL-USDT-SWAP | 59.75 | 60.24/59.66 | 59.75 | — | 0.66714 | 0.0079% | B/venda@61.57 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-24 17:06 | XRP-USDT-SWAP | 0.79740 | 0.80420/0.79400 | 0.79740 | res 0.82590 (ha 4 candles) | 0.00994 | 0.0100% | A/compra@0.79400 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-24 17:06 | DOGE-USDT-SWAP | 0.04928 | 0.04975/0.04920 | 0.04928 | res 0.05156 (ha 4 candles) | 0.00054 | 0.0100% | — | sem_zona |
| 2026-12-24 17:06 | ARB-USDT-SWAP | 0.10539 | 0.10777/0.10530 | 0.10539 | — | 0.00201 | 0.0100% | B/venda@0.10828 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-24 17:06 | WLD-USDT-SWAP | 0.25860 | 0.25970/0.25620 | 0.25860 | — | 0.00624 | -0.0030% | — | sem_zona |
| 2026-12-24 17:06 | SUI-USDT-SWAP | 0.57180 | 0.57630/0.56920 | 0.57180 | — | 0.00649 | -0.0023% | B/compra@0.57430 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-24 17:06 | UNI-USDT-SWAP | 4.3890 | 4.4300/4.3750 | 4.3890 | — | 0.05793 | 0.0078% | — | invalidado_setup_B |
| 2026-12-24 17:06 | LINK-USDT-SWAP | 7.7680 | 7.8460/7.7550 | 7.7680 | res 8.1020 (ha 4 candles) | 0.08650 | 0.0087% | B/compra@7.7760 (1t/0c) | zona_mapeada_setup_B |
