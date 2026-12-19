# Log de Monitoramento Automatico -- Multi-Par (script gratuito, GitHub Actions)

> Gerado por script Python sem LLM (ver monitor/fetch_and_check.py). Fonte: OKX. Cobre os pares em PAIRS (configuracao no topo do script) -- BTC-USDT-SWAP e os demais adicionados na expansao de 07/09/2026. Leitura e MECANICA (regras objetivas da secao 4 do plano), sem a prosa qualitativa que o Claude gerava -- cole este log numa conversa do Claude se quiser a leitura interpretativa.

| Data/Hora (BRT) | Par | Close 1h | High/Low 1h | Close 4h | Swing 1h ref | ATR 1h | Funding | Zona ativa | Status checklist |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-17 08:06 | BTC-USDT-SWAP | 45410.5 | 45700.0/44912.0 | 45202.7 | sup 42466.4 (ha 16 candles) | 475.28 | 0.0100% | — | sem_zona |
| 2026-12-17 08:06 | ETH-USDT-SWAP | 1423.0 | 1428.0/1405.7 | 1406.8 | sup 1302.5 (ha 18 candles) | 13.39 | 0.0095% | — | sem_zona |
| 2026-12-17 08:06 | SOL-USDT-SWAP | 56.78 | 57.26/56.24 | 56.08 | sup 52.94 (ha 16 candles) | 0.52857 | 0.0096% | B/venda@56.67 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 08:06 | XRP-USDT-SWAP | 0.76230 | 0.76730/0.75380 | 0.75560 | sup 0.71470 (ha 17 candles) | 0.00629 | 0.0076% | B/venda@0.76180 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 08:06 | DOGE-USDT-SWAP | 0.04567 | 0.04616/0.04555 | 0.04560 | sup 0.04256 (ha 17 candles) | 0.00042 | 0.0100% | B/venda@0.04597 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 08:06 | ARB-USDT-SWAP | 0.10177 | 0.10254/0.10131 | 0.10112 | — | 0.00133 | -0.0001% | B/venda@0.10174 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 08:06 | WLD-USDT-SWAP | 0.20380 | 0.20960/0.20140 | 0.19910 | — | 0.00344 | -0.0064% | B/compra@0.20380 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-17 08:06 | SUI-USDT-SWAP | 0.55980 | 0.56390/0.55100 | 0.54760 | sup 0.52150 (ha 12 candles) | 0.00619 | 0.0043% | — | invalidado_setup_B |
| 2026-12-17 08:06 | UNI-USDT-SWAP | 3.9780 | 4.0070/3.9600 | 3.9640 | sup 3.6720 (ha 18 candles) | 0.04036 | 0.0100% | B/venda@4.0070 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 08:06 | LINK-USDT-SWAP | 7.4410 | 7.5070/7.4140 | 7.3910 | sup 6.7070 (ha 18 candles) | 0.08621 | 0.0100% | — | sem_zona |
| 2026-12-17 09:06 | BTC-USDT-SWAP | 45739.0 | 45872.4/45410.5 | 45739.0 | sup 42466.4 (ha 17 candles) | 476.61 | 0.0093% | — | sem_zona |
| 2026-12-17 09:06 | ETH-USDT-SWAP | 1434.1 | 1442.7/1423.0 | 1434.1 | sup 1302.5 (ha 19 candles) | 14.16 | 0.0100% | — | sem_zona |
| 2026-12-17 09:06 | SOL-USDT-SWAP | 57.02 | 57.10/56.78 | 57.02 | sup 52.94 (ha 17 candles) | 0.51929 | 0.0085% | — | invalidado_setup_B |
| 2026-12-17 09:06 | XRP-USDT-SWAP | 0.76740 | 0.76840/0.76230 | 0.76740 | sup 0.71470 (ha 18 candles) | 0.00641 | 0.0088% | — | invalidado_setup_B |
| 2026-12-17 09:06 | DOGE-USDT-SWAP | 0.04604 | 0.04610/0.04567 | 0.04604 | sup 0.04256 (ha 18 candles) | 0.00043 | 0.0100% | B/venda@0.04597 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-17 09:06 | ARB-USDT-SWAP | 0.10316 | 0.10348/0.10171 | 0.10316 | — | 0.00134 | -0.0029% | — | invalidado_setup_B |
| 2026-12-17 09:06 | WLD-USDT-SWAP | 0.20440 | 0.20640/0.20250 | 0.20440 | — | 0.00337 | -0.0073% | B/compra@0.20380 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-17 09:06 | SUI-USDT-SWAP | 0.56390 | 0.56630/0.55720 | 0.56390 | sup 0.52150 (ha 13 candles) | 0.00637 | 0.0055% | — | sem_zona |
| 2026-12-17 09:06 | UNI-USDT-SWAP | 4.0100 | 4.0180/3.9780 | 4.0100 | sup 3.6720 (ha 19 candles) | 0.04050 | 0.0100% | B/venda@4.0070 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-17 09:06 | LINK-USDT-SWAP | 7.4480 | 7.4950/7.4270 | 7.4480 | sup 6.7070 (ha 19 candles) | 0.08693 | 0.0084% | — | sem_zona |
| 2026-12-17 10:06 | BTC-USDT-SWAP | 45585.0 | 45947.7/45500.0 | 45739.0 | sup 44778.0 (ha 3 candles) | 469.64 | 0.0086% | — | sem_zona |
| 2026-12-17 10:06 | ETH-USDT-SWAP | 1440.6 | 1446.8/1432.4 | 1434.1 | sup 1302.5 (ha 20 candles) | 14.28 | 0.0100% | — | sem_zona |
| 2026-12-17 10:06 | SOL-USDT-SWAP | 56.90 | 57.23/56.86 | 57.02 | sup 52.94 (ha 18 candles) | 0.50071 | 0.0083% | — | sem_zona |
| 2026-12-17 10:06 | XRP-USDT-SWAP | 0.76510 | 0.76890/0.76470 | 0.76740 | sup 0.71470 (ha 19 candles) | 0.00610 | 0.0097% | — | sem_zona |
| 2026-12-17 10:06 | DOGE-USDT-SWAP | 0.04610 | 0.04622/0.04599 | 0.04604 | sup 0.04256 (ha 19 candles) | 0.00041 | 0.0100% | — | invalidado_setup_B |
| 2026-12-17 10:06 | ARB-USDT-SWAP | 0.10348 | 0.10395/0.10291 | 0.10316 | — | 0.00129 | -0.0025% | B/venda@0.10418 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 10:06 | WLD-USDT-SWAP | 0.20710 | 0.20780/0.20350 | 0.20440 | — | 0.00341 | -0.0088% | — | descartado_rr_baixo_setup_B |
| 2026-12-17 10:06 | SUI-USDT-SWAP | 0.56110 | 0.56520/0.56100 | 0.56390 | sup 0.52150 (ha 14 candles) | 0.00613 | 0.0068% | — | sem_zona |
| 2026-12-17 10:06 | UNI-USDT-SWAP | 3.9940 | 4.0170/3.9890 | 4.0100 | sup 3.6720 (ha 20 candles) | 0.03871 | 0.0081% | — | confirmado_calibracao_setup_B |
| 2026-12-17 10:06 | LINK-USDT-SWAP | 7.4790 | 7.5250/7.4430 | 7.4480 | sup 6.7070 (ha 20 candles) | 0.08793 | 0.0068% | — | sem_zona |
| 2026-12-17 11:06 | BTC-USDT-SWAP | 45533.1 | 45612.7/45420.0 | 45739.0 | sup 44778.0 (ha 4 candles) | 461.64 | 0.0073% | — | sem_zona |
| 2026-12-17 11:06 | ETH-USDT-SWAP | 1446.8 | 1450.3/1434.4 | 1434.1 | sup 1302.5 (ha 21 candles) | 14.82 | 0.0100% | — | sem_zona |
| 2026-12-17 11:06 | SOL-USDT-SWAP | 57.00 | 57.20/56.79 | 57.02 | sup 52.94 (ha 19 candles) | 0.49643 | 0.0082% | — | sem_zona |
| 2026-12-17 11:06 | XRP-USDT-SWAP | 0.76280 | 0.76970/0.76020 | 0.76740 | sup 0.71470 (ha 20 candles) | 0.00648 | 0.0100% | — | sem_zona |
| 2026-12-17 11:06 | DOGE-USDT-SWAP | 0.04587 | 0.04633/0.04576 | 0.04604 | sup 0.04256 (ha 20 candles) | 0.00043 | 0.0100% | — | sem_zona |
| 2026-12-17 11:06 | ARB-USDT-SWAP | 0.10361 | 0.10392/0.10299 | 0.10316 | — | 0.00126 | -0.0014% | B/venda@0.10418 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-17 11:06 | WLD-USDT-SWAP | 0.21300 | 0.21590/0.20710 | 0.20440 | — | 0.00384 | -0.0087% | B/venda@0.21130 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 11:06 | SUI-USDT-SWAP | 0.55920 | 0.56170/0.55640 | 0.56390 | sup 0.52150 (ha 15 candles) | 0.00628 | 0.0078% | — | sem_zona |
| 2026-12-17 11:06 | UNI-USDT-SWAP | 4.0050 | 4.0090/3.9770 | 4.0100 | sup 3.6720 (ha 21 candles) | 0.03836 | 0.0082% | B/venda@4.0200 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 11:06 | LINK-USDT-SWAP | 7.4830 | 7.4950/7.4360 | 7.4480 | sup 6.7070 (ha 21 candles) | 0.08821 | 0.0067% | — | sem_zona |
| 2026-12-17 12:06 | BTC-USDT-SWAP | 45987.6 | 46233.0/45135.1 | 45739.0 | sup 44778.0 (ha 5 candles) | 486.28 | 0.0068% | B/venda@46150.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 12:06 | ETH-USDT-SWAP | 1479.4 | 1494.6/1436.8 | 1434.1 | sup 1302.5 (ha 22 candles) | 17.36 | 0.0100% | B/venda@1489.9 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 12:06 | SOL-USDT-SWAP | 57.76 | 57.93/56.54 | 57.02 | sup 52.94 (ha 20 candles) | 0.55357 | 0.0076% | — | sem_zona |
| 2026-12-17 12:06 | XRP-USDT-SWAP | 0.77210 | 0.77450/0.75490 | 0.76740 | sup 0.71470 (ha 21 candles) | 0.00731 | 0.0100% | — | sem_zona |
| 2026-12-17 12:06 | DOGE-USDT-SWAP | 0.04675 | 0.04696/0.04567 | 0.04604 | sup 0.04256 (ha 21 candles) | 0.00048 | 0.0100% | — | sem_zona |
| 2026-12-17 12:06 | ARB-USDT-SWAP | 0.10731 | 0.10756/0.10305 | 0.10316 | — | 0.00146 | 0.0015% | — | invalidado_setup_B |
| 2026-12-17 12:06 | WLD-USDT-SWAP | 0.22620 | 0.22870/0.21260 | 0.20440 | — | 0.00474 | -0.0070% | B/venda@0.21130 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-17 12:06 | SUI-USDT-SWAP | 0.56920 | 0.57120/0.55530 | 0.56390 | sup 0.52150 (ha 16 candles) | 0.00697 | 0.0085% | — | sem_zona |
| 2026-12-17 12:06 | UNI-USDT-SWAP | 4.0620 | 4.0870/3.9800 | 4.0100 | sup 3.6720 (ha 22 candles) | 0.04257 | 0.0086% | — | invalidado_setup_B |
| 2026-12-17 12:06 | LINK-USDT-SWAP | 7.5840 | 7.6380/7.4560 | 7.4480 | sup 6.7070 (ha 22 candles) | 0.09464 | 0.0081% | B/venda@7.5850 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 13:06 | BTC-USDT-SWAP | 45514.6 | 46299.9/45041.8 | 45514.6 | sup 44778.0 (ha 6 candles) | 498.36 | 0.0059% | — | descartado_rr_baixo_setup_B |
| 2026-12-17 13:06 | ETH-USDT-SWAP | 1466.3 | 1492.5/1451.6 | 1466.3 | sup 1302.5 (ha 23 candles) | 18.16 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-17 13:06 | SOL-USDT-SWAP | 57.11 | 58.04/56.86 | 57.11 | sup 52.94 (ha 21 candles) | 0.57000 | 0.0077% | — | sem_zona |
| 2026-12-17 13:06 | XRP-USDT-SWAP | 0.76830 | 0.77950/0.76600 | 0.76830 | sup 0.71470 (ha 22 candles) | 0.00754 | 0.0100% | — | sem_zona |
| 2026-12-17 13:06 | DOGE-USDT-SWAP | 0.04662 | 0.04726/0.04634 | 0.04662 | sup 0.04256 (ha 22 candles) | 0.00050 | 0.0100% | — | sem_zona |
| 2026-12-17 13:06 | ARB-USDT-SWAP | 0.10463 | 0.10828/0.10425 | 0.10463 | — | 0.00160 | 0.0023% | B/venda@0.10475 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 13:06 | WLD-USDT-SWAP | 0.23680 | 0.23930/0.22240 | 0.23680 | — | 0.00561 | -0.0048% | B/venda@0.21130 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-17 13:06 | SUI-USDT-SWAP | 0.56490 | 0.57530/0.56270 | 0.56490 | sup 0.52150 (ha 17 candles) | 0.00714 | 0.0065% | — | sem_zona |
| 2026-12-17 13:06 | UNI-USDT-SWAP | 4.0290 | 4.0820/4.0120 | 4.0290 | sup 3.6720 (ha 23 candles) | 0.04086 | 0.0081% | B/venda@4.0070 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 13:06 | LINK-USDT-SWAP | 7.5250 | 7.6390/7.4690 | 7.5250 | sup 6.7070 (ha 23 candles) | 0.09979 | 0.0069% | — | confirmado_calibracao_setup_B |
| 2026-12-17 14:06 | BTC-USDT-SWAP | 45751.6 | 45892.4/45451.6 | 45514.6 | sup 44778.0 (ha 7 candles) | 505.56 | 0.0056% | — | sem_zona |
| 2026-12-17 14:06 | ETH-USDT-SWAP | 1480.3 | 1484.3/1464.3 | 1466.3 | sup 1302.5 (ha 24 candles) | 19.07 | 0.0100% | B/venda@1479.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 14:06 | SOL-USDT-SWAP | 57.60 | 57.78/56.96 | 57.11 | sup 52.94 (ha 22 candles) | 0.60071 | 0.0088% | — | sem_zona |
| 2026-12-17 14:06 | XRP-USDT-SWAP | 0.77060 | 0.77360/0.76630 | 0.76830 | sup 0.71470 (ha 23 candles) | 0.00784 | 0.0100% | — | sem_zona |
| 2026-12-17 14:06 | DOGE-USDT-SWAP | 0.04716 | 0.04736/0.04659 | 0.04662 | sup 0.04256 (ha 23 candles) | 0.00053 | 0.0100% | — | sem_zona |
| 2026-12-17 14:06 | ARB-USDT-SWAP | 0.10615 | 0.10704/0.10441 | 0.10463 | — | 0.00169 | 0.0084% | — | invalidado_setup_B |
| 2026-12-17 14:06 | WLD-USDT-SWAP | 0.22470 | 0.23880/0.21910 | 0.23680 | — | 0.00685 | -0.0031% | B/venda@0.21130 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-17 14:06 | SUI-USDT-SWAP | 0.57180 | 0.57720/0.56390 | 0.56490 | sup 0.52150 (ha 18 candles) | 0.00789 | 0.0082% | — | sem_zona |
| 2026-12-17 14:06 | UNI-USDT-SWAP | 4.0860 | 4.1110/4.0220 | 4.0290 | sup 3.6720 (ha 24 candles) | 0.04471 | 0.0096% | B/venda@4.0070 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-17 14:06 | LINK-USDT-SWAP | 7.5650 | 7.5920/7.5110 | 7.5250 | sup 6.7070 (ha 24 candles) | 0.09829 | 0.0050% | — | sem_zona |
| 2026-12-17 15:06 | BTC-USDT-SWAP | 46258.1 | 46388.0/45739.7 | 45514.6 | sup 44778.0 (ha 8 candles) | 522.16 | 0.0053% | — | sem_zona |
| 2026-12-17 15:06 | ETH-USDT-SWAP | 1492.0 | 1508.7/1479.7 | 1466.3 | sup 1302.5 (ha 25 candles) | 20.37 | 0.0100% | — | invalidado_setup_B |
| 2026-12-17 15:06 | SOL-USDT-SWAP | 58.33 | 58.64/57.57 | 57.11 | sup 56.54 (ha 3 candles) | 0.64429 | 0.0100% | B/venda@58.27 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 15:06 | XRP-USDT-SWAP | 0.77830 | 0.78050/0.77010 | 0.76830 | sup 0.75490 (ha 3 candles) | 0.00823 | 0.0100% | — | sem_zona |
| 2026-12-17 15:06 | DOGE-USDT-SWAP | 0.04763 | 0.04799/0.04714 | 0.04662 | sup 0.04567 (ha 3 candles) | 0.00056 | 0.0100% | — | sem_zona |
| 2026-12-17 15:06 | ARB-USDT-SWAP | 0.10619 | 0.10777/0.10604 | 0.10463 | — | 0.00174 | 0.0100% | B/venda@0.10736 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 15:06 | WLD-USDT-SWAP | 0.22980 | 0.23090/0.22400 | 0.23680 | — | 0.00721 | -0.0028% | B/venda@0.21130 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-17 15:06 | SUI-USDT-SWAP | 0.57940 | 0.58240/0.57160 | 0.56490 | sup 0.55530 (ha 3 candles) | 0.00836 | 0.0100% | — | sem_zona |
| 2026-12-17 15:06 | UNI-USDT-SWAP | 4.1400 | 4.1730/4.0840 | 4.0290 | sup 3.6720 (ha 25 candles) | 0.04871 | 0.0100% | B/venda@4.0070 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-17 15:06 | LINK-USDT-SWAP | 7.6410 | 7.6710/7.5620 | 7.5250 | sup 6.7070 (ha 25 candles) | 0.09550 | 0.0053% | B/venda@7.6920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 16:06 | BTC-USDT-SWAP | 46186.5 | 46484.8/46050.0 | 45514.6 | sup 45041.8 (ha 3 candles) | 531.91 | 0.0069% | — | sem_zona |
| 2026-12-17 16:06 | ETH-USDT-SWAP | 1487.0 | 1494.5/1482.0 | 1466.3 | sup 1302.5 (ha 26 candles) | 20.59 | 0.0100% | B/venda@1489.9 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 16:06 | SOL-USDT-SWAP | 57.89 | 58.50/57.82 | 57.11 | sup 56.54 (ha 4 candles) | 0.67000 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-17 16:06 | XRP-USDT-SWAP | 0.77590 | 0.78050/0.77530 | 0.76830 | sup 0.75490 (ha 4 candles) | 0.00840 | 0.0100% | — | sem_zona |
| 2026-12-17 16:06 | DOGE-USDT-SWAP | 0.04745 | 0.04774/0.04727 | 0.04662 | sup 0.04567 (ha 4 candles) | 0.00057 | 0.0100% | — | sem_zona |
| 2026-12-17 16:06 | ARB-USDT-SWAP | 0.10700 | 0.10738/0.10552 | 0.10463 | — | 0.00178 | 0.0100% | B/venda@0.10736 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-17 16:06 | WLD-USDT-SWAP | 0.22600 | 0.23160/0.22530 | 0.23680 | — | 0.00755 | -0.0041% | B/venda@0.21130 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-17 16:06 | SUI-USDT-SWAP | 0.57390 | 0.58030/0.57380 | 0.56490 | sup 0.55530 (ha 4 candles) | 0.00846 | 0.0100% | — | sem_zona |
| 2026-12-17 16:06 | UNI-USDT-SWAP | 4.1250 | 4.1620/4.1210 | 4.0290 | sup 3.6720 (ha 26 candles) | 0.04907 | 0.0100% | B/venda@4.0070 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-17 16:06 | LINK-USDT-SWAP | 7.5850 | 7.6520/7.5820 | 7.5250 | sup 6.7070 (ha 26 candles) | 0.09293 | 0.0059% | B/venda@7.6920 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-17 17:06 | BTC-USDT-SWAP | 45870.0 | 46263.0/45821.0 | 45870.0 | sup 45041.8 (ha 4 candles) | 546.98 | 0.0089% | — | sem_zona |
| 2026-12-17 17:06 | ETH-USDT-SWAP | 1488.1 | 1492.1/1481.2 | 1488.1 | sup 1302.5 (ha 27 candles) | 20.48 | 0.0100% | B/venda@1489.9 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-17 17:06 | SOL-USDT-SWAP | 57.69 | 58.07/57.64 | 57.69 | sup 56.54 (ha 5 candles) | 0.67714 | 0.0100% | — | sem_zona |
| 2026-12-17 17:06 | XRP-USDT-SWAP | 0.78030 | 0.78310/0.77410 | 0.78030 | sup 0.75490 (ha 5 candles) | 0.00862 | 0.0100% | — | sem_zona |
| 2026-12-17 17:06 | DOGE-USDT-SWAP | 0.04731 | 0.04758/0.04724 | 0.04731 | sup 0.04567 (ha 5 candles) | 0.00058 | 0.0100% | — | sem_zona |
| 2026-12-17 17:06 | ARB-USDT-SWAP | 0.10686 | 0.10740/0.10626 | 0.10686 | — | 0.00183 | 0.0100% | B/venda@0.10736 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-17 17:06 | WLD-USDT-SWAP | 0.22750 | 0.22870/0.22300 | 0.22750 | — | 0.00784 | -0.0049% | B/venda@0.21130 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-17 17:06 | SUI-USDT-SWAP | 0.57660 | 0.57790/0.57350 | 0.57660 | sup 0.55530 (ha 5 candles) | 0.00838 | 0.0100% | — | sem_zona |
| 2026-12-17 17:06 | UNI-USDT-SWAP | 4.1310 | 4.1350/4.1070 | 4.1310 | sup 3.6720 (ha 27 candles) | 0.04879 | 0.0100% | B/venda@4.0070 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-17 17:06 | LINK-USDT-SWAP | 7.6370 | 7.6530/7.5770 | 7.6370 | sup 6.7070 (ha 27 candles) | 0.08864 | 0.0099% | B/venda@7.6920 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-17 18:06 | BTC-USDT-SWAP | 46090.2 | 46199.1/45783.4 | 45870.0 | sup 45041.8 (ha 5 candles) | 555.50 | 0.0082% | — | sem_zona |
| 2026-12-17 18:06 | ETH-USDT-SWAP | 1489.7 | 1496.1/1486.4 | 1488.1 | sup 1302.5 (ha 28 candles) | 20.52 | 0.0092% | B/venda@1489.9 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-17 18:06 | SOL-USDT-SWAP | 58.06 | 58.12/57.63 | 57.69 | sup 56.54 (ha 6 candles) | 0.68357 | 0.0100% | — | sem_zona |
| 2026-12-17 18:06 | XRP-USDT-SWAP | 0.78860 | 0.79070/0.77920 | 0.78030 | sup 0.75490 (ha 6 candles) | 0.00894 | 0.0100% | B/venda@0.79320 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 18:06 | DOGE-USDT-SWAP | 0.04737 | 0.04747/0.04717 | 0.04731 | sup 0.04567 (ha 6 candles) | 0.00057 | 0.0100% | — | sem_zona |
| 2026-12-17 18:06 | ARB-USDT-SWAP | 0.10684 | 0.10715/0.10617 | 0.10686 | — | 0.00181 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-17 18:06 | WLD-USDT-SWAP | 0.22800 | 0.22810/0.22440 | 0.22750 | — | 0.00775 | -0.0022% | B/venda@0.21130 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-17 18:06 | SUI-USDT-SWAP | 0.57980 | 0.57980/0.57430 | 0.57660 | sup 0.55530 (ha 6 candles) | 0.00848 | 0.0100% | — | sem_zona |
| 2026-12-17 18:06 | UNI-USDT-SWAP | 4.1420 | 4.1450/4.1170 | 4.1310 | sup 3.6720 (ha 28 candles) | 0.04864 | 0.0100% | B/venda@4.0070 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-17 18:06 | LINK-USDT-SWAP | 7.6450 | 7.6640/7.6140 | 7.6370 | sup 6.7070 (ha 28 candles) | 0.08864 | 0.0100% | B/venda@7.6920 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-17 19:06 | BTC-USDT-SWAP | 45968.9 | 46213.8/45822.2 | 45870.0 | sup 45041.8 (ha 6 candles) | 563.83 | 0.0082% | — | sem_zona |
| 2026-12-17 19:06 | ETH-USDT-SWAP | 1490.3 | 1494.8/1486.9 | 1488.1 | sup 1302.5 (ha 29 candles) | 20.63 | 0.0078% | — | zona_expirada_setup_B |
| 2026-12-17 19:06 | SOL-USDT-SWAP | 57.86 | 58.13/57.71 | 57.69 | sup 56.54 (ha 7 candles) | 0.68214 | 0.0100% | — | sem_zona |
| 2026-12-17 19:06 | XRP-USDT-SWAP | 0.78000 | 0.79190/0.77730 | 0.78030 | sup 0.75490 (ha 7 candles) | 0.00969 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-17 19:06 | DOGE-USDT-SWAP | 0.04711 | 0.04744/0.04701 | 0.04731 | sup 0.04567 (ha 7 candles) | 0.00058 | 0.0100% | — | sem_zona |
| 2026-12-17 19:06 | ARB-USDT-SWAP | 0.10612 | 0.10695/0.10607 | 0.10686 | — | 0.00181 | 0.0100% | — | sem_zona |
| 2026-12-17 19:06 | WLD-USDT-SWAP | 0.22590 | 0.22890/0.22450 | 0.22750 | — | 0.00791 | -0.0017% | — | zona_expirada_setup_B |
| 2026-12-17 19:06 | SUI-USDT-SWAP | 0.57710 | 0.58020/0.57650 | 0.57660 | sup 0.55530 (ha 7 candles) | 0.00845 | 0.0100% | — | sem_zona |
| 2026-12-17 19:06 | UNI-USDT-SWAP | 4.1160 | 4.1410/4.1090 | 4.1310 | sup 3.6720 (ha 29 candles) | 0.04921 | 0.0100% | B/venda@4.0070 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-17 19:06 | LINK-USDT-SWAP | 7.6570 | 7.6640/7.6280 | 7.6370 | sup 6.7070 (ha 29 candles) | 0.08700 | 0.0100% | B/venda@7.6920 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-17 20:06 | BTC-USDT-SWAP | 45718.4 | 45972.9/45536.0 | 45870.0 | sup 45041.8 (ha 7 candles) | 560.73 | 0.0067% | — | sem_zona |
| 2026-12-17 20:06 | ETH-USDT-SWAP | 1473.4 | 1491.5/1470.5 | 1488.1 | sup 1302.5 (ha 30 candles) | 21.29 | 0.0058% | B/venda@1479.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 20:06 | SOL-USDT-SWAP | 57.37 | 57.97/57.08 | 57.69 | sup 56.54 (ha 8 candles) | 0.70857 | 0.0099% | — | sem_zona |
| 2026-12-17 20:06 | XRP-USDT-SWAP | 0.77700 | 0.77990/0.77020 | 0.78030 | sup 0.75490 (ha 8 candles) | 0.01000 | 0.0100% | — | sem_zona |
| 2026-12-17 20:06 | DOGE-USDT-SWAP | 0.04670 | 0.04712/0.04650 | 0.04731 | sup 0.04567 (ha 8 candles) | 0.00059 | 0.0100% | — | sem_zona |
| 2026-12-17 20:06 | ARB-USDT-SWAP | 0.10676 | 0.10679/0.10534 | 0.10686 | — | 0.00180 | 0.0100% | B/compra@0.10798 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 20:06 | WLD-USDT-SWAP | 0.22540 | 0.22670/0.22290 | 0.22750 | — | 0.00800 | -0.0007% | — | sem_zona |
| 2026-12-17 20:06 | SUI-USDT-SWAP | 0.57150 | 0.57720/0.56840 | 0.57660 | sup 0.55530 (ha 8 candles) | 0.00859 | 0.0100% | — | sem_zona |
| 2026-12-17 20:06 | UNI-USDT-SWAP | 4.0680 | 4.1170/4.0610 | 4.1310 | sup 3.6720 (ha 30 candles) | 0.05057 | 0.0100% | B/venda@4.0070 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-17 20:06 | LINK-USDT-SWAP | 7.5800 | 7.6580/7.5770 | 7.6370 | sup 6.7070 (ha 30 candles) | 0.08836 | 0.0100% | B/venda@7.6920 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-17 21:06 | BTC-USDT-SWAP | 44818.4 | 45722.4/44467.6 | 44818.4 | sup 45041.8 (ha 8 candles) | 622.23 | 0.0051% | A/venda@45041.8 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-17 21:06 | ETH-USDT-SWAP | 1437.1 | 1473.9/1428.6 | 1437.1 | sup 1302.5 (ha 31 candles) | 23.38 | 0.0048% | — | descartado_rr_baixo_setup_B |
| 2026-12-17 21:06 | SOL-USDT-SWAP | 56.07 | 57.41/55.71 | 56.07 | sup 56.54 (ha 9 candles) | 0.79929 | 0.0056% | A/venda@56.54 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-17 21:06 | XRP-USDT-SWAP | 0.76200 | 0.77720/0.75880 | 0.76200 | sup 0.75490 (ha 9 candles) | 0.01090 | 0.0100% | B/venda@0.76180 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 21:06 | DOGE-USDT-SWAP | 0.04565 | 0.04673/0.04536 | 0.04565 | sup 0.04567 (ha 9 candles) | 0.00066 | 0.0100% | A/venda@0.04567 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-17 21:06 | ARB-USDT-SWAP | 0.10430 | 0.10678/0.10340 | 0.10430 | — | 0.00197 | 0.0100% | B/compra@0.10798 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-17 21:06 | WLD-USDT-SWAP | 0.22120 | 0.22550/0.21970 | 0.22120 | — | 0.00818 | -0.0020% | B/compra@0.21560 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 21:06 | SUI-USDT-SWAP | 0.55850 | 0.57210/0.55620 | 0.55850 | sup 0.55530 (ha 9 candles) | 0.00921 | 0.0100% | B/venda@0.55470 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 21:06 | UNI-USDT-SWAP | 3.9800 | 4.0700/3.9560 | 3.9800 | sup 3.6720 (ha 31 candles) | 0.05729 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-17 21:06 | LINK-USDT-SWAP | 7.4560 | 7.5860/7.4140 | 7.4560 | sup 6.7070 (ha 31 candles) | 0.09493 | 0.0100% | B/venda@7.6920 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-17 22:06 | BTC-USDT-SWAP | 45253.2 | 45443.2/44790.7 | 44818.4 | sup 45041.8 (ha 9 candles) | 612.55 | 0.0037% | — | invalidado_setup_A |
| 2026-12-17 22:06 | ETH-USDT-SWAP | 1452.3 | 1459.2/1436.8 | 1437.1 | sup 1302.5 (ha 32 candles) | 23.39 | 0.0050% | B/venda@1467.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 22:06 | SOL-USDT-SWAP | 56.49 | 56.81/56.06 | 56.07 | sup 56.54 (ha 10 candles) | 0.78000 | 0.0044% | A/venda@56.54 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-17 22:06 | XRP-USDT-SWAP | 0.77290 | 0.77470/0.76170 | 0.76200 | sup 0.75490 (ha 10 candles) | 0.01086 | 0.0100% | — | invalidado_setup_B |
| 2026-12-17 22:06 | DOGE-USDT-SWAP | 0.04633 | 0.04640/0.04558 | 0.04565 | sup 0.04567 (ha 10 candles) | 0.00067 | 0.0100% | — | invalidado_setup_A |
| 2026-12-17 22:06 | ARB-USDT-SWAP | 0.10603 | 0.10644/0.10420 | 0.10430 | — | 0.00204 | 0.0100% | B/compra@0.10798 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-17 22:06 | WLD-USDT-SWAP | 0.22610 | 0.22910/0.22100 | 0.22120 | — | 0.00817 | -0.0065% | B/compra@0.21560 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-17 22:06 | SUI-USDT-SWAP | 0.56920 | 0.56980/0.55760 | 0.55850 | sup 0.55530 (ha 10 candles) | 0.00916 | 0.0100% | B/venda@0.55470 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-17 22:06 | UNI-USDT-SWAP | 4.0390 | 4.0520/3.9680 | 3.9800 | sup 3.6720 (ha 32 candles) | 0.05993 | 0.0077% | B/venda@4.0610 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 22:06 | LINK-USDT-SWAP | 7.5670 | 7.5820/7.4500 | 7.4560 | sup 6.7070 (ha 32 candles) | 0.09771 | 0.0100% | B/venda@7.6920 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-17 23:06 | BTC-USDT-SWAP | 45229.7 | 45532.6/45139.2 | 44818.4 | sup 45041.8 (ha 10 candles) | 607.66 | 0.0039% | — | sem_zona |
| 2026-12-17 23:06 | ETH-USDT-SWAP | 1449.7 | 1459.1/1446.8 | 1437.1 | sup 1302.5 (ha 33 candles) | 22.86 | 0.0053% | B/venda@1467.7 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-17 23:06 | SOL-USDT-SWAP | 56.17 | 56.63/56.13 | 56.07 | sup 56.54 (ha 11 candles) | 0.79286 | 0.0040% | — | confirmado_calibracao_setup_A |
| 2026-12-17 23:06 | XRP-USDT-SWAP | 0.77150 | 0.77470/0.77090 | 0.76200 | sup 0.75490 (ha 11 candles) | 0.01070 | 0.0100% | — | sem_zona |
| 2026-12-17 23:06 | DOGE-USDT-SWAP | 0.04626 | 0.04651/0.04622 | 0.04565 | sup 0.04567 (ha 11 candles) | 0.00066 | 0.0100% | B/venda@0.04597 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-17 23:06 | ARB-USDT-SWAP | 0.10637 | 0.10655/0.10547 | 0.10430 | — | 0.00199 | 0.0100% | B/compra@0.10798 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-17 23:06 | WLD-USDT-SWAP | 0.22860 | 0.22910/0.22520 | 0.22120 | — | 0.00817 | -0.0068% | B/compra@0.21560 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-17 23:06 | SUI-USDT-SWAP | 0.56960 | 0.57220/0.56850 | 0.55850 | sup 0.55530 (ha 11 candles) | 0.00877 | 0.0100% | B/venda@0.55470 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-17 23:06 | UNI-USDT-SWAP | 4.0450 | 4.0630/4.0300 | 3.9800 | sup 3.6720 (ha 33 candles) | 0.05943 | 0.0053% | B/venda@4.0610 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-17 23:06 | LINK-USDT-SWAP | 7.5870 | 7.6120/7.5510 | 7.4560 | sup 6.7070 (ha 33 candles) | 0.09721 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-18 00:06 | BTC-USDT-SWAP | 44526.2 | 45242.7/44321.0 | 44818.4 | sup 45041.8 (ha 11 candles) | 641.51 | 0.0038% | — | sem_zona |
| 2026-12-18 00:06 | ETH-USDT-SWAP | 1421.8 | 1450.4/1413.9 | 1437.1 | sup 1302.5 (ha 34 candles) | 24.44 | 0.0029% | B/venda@1467.7 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-18 00:06 | SOL-USDT-SWAP | 55.36 | 56.20/55.09 | 56.07 | sup 56.54 (ha 12 candles) | 0.84571 | 0.0028% | — | sem_zona |
| 2026-12-18 00:06 | XRP-USDT-SWAP | 0.76230 | 0.77180/0.75930 | 0.76200 | sup 0.75880 (ha 3 candles) | 0.01129 | 0.0100% | — | sem_zona |
| 2026-12-18 00:06 | DOGE-USDT-SWAP | 0.04569 | 0.04628/0.04546 | 0.04565 | sup 0.04536 (ha 3 candles) | 0.00070 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 00:06 | ARB-USDT-SWAP | 0.10477 | 0.10675/0.10414 | 0.10430 | — | 0.00210 | 0.0100% | B/compra@0.10798 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-18 00:06 | WLD-USDT-SWAP | 0.22700 | 0.22970/0.22580 | 0.22120 | — | 0.00814 | -0.0074% | B/compra@0.21560 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-18 00:06 | SUI-USDT-SWAP | 0.56130 | 0.57050/0.55940 | 0.55850 | sup 0.55620 (ha 3 candles) | 0.00926 | 0.0100% | B/venda@0.55470 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-18 00:06 | UNI-USDT-SWAP | 3.9750 | 4.0510/3.9590 | 3.9800 | sup 3.9560 (ha 3 candles) | 0.06400 | 0.0030% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 00:06 | LINK-USDT-SWAP | 7.5070 | 7.5920/7.4640 | 7.4560 | sup 7.4140 (ha 3 candles) | 0.10050 | 0.0100% | — | sem_zona |
| 2026-12-18 01:06 | BTC-USDT-SWAP | 44721.0 | 44820.0/44420.6 | 44721.0 | sup 45041.8 (ha 12 candles) | 656.28 | 0.0027% | — | sem_zona |
| 2026-12-18 01:06 | ETH-USDT-SWAP | 1427.6 | 1429.8/1415.3 | 1427.6 | sup 1302.5 (ha 35 candles) | 24.34 | -0.0010% | B/venda@1467.7 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-18 01:06 | SOL-USDT-SWAP | 55.51 | 55.67/55.24 | 55.51 | sup 56.54 (ha 13 candles) | 0.84714 | 0.0028% | — | sem_zona |
| 2026-12-18 01:06 | XRP-USDT-SWAP | 0.76620 | 0.76850/0.76060 | 0.76620 | sup 0.75880 (ha 4 candles) | 0.01118 | 0.0100% | — | sem_zona |
| 2026-12-18 01:06 | DOGE-USDT-SWAP | 0.04580 | 0.04592/0.04554 | 0.04580 | sup 0.04536 (ha 4 candles) | 0.00069 | 0.0100% | — | sem_zona |
| 2026-12-18 01:06 | ARB-USDT-SWAP | 0.10549 | 0.10584/0.10468 | 0.10549 | res 0.10828 (ha 12 candles) | 0.00212 | 0.0100% | B/compra@0.10798 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-18 01:06 | WLD-USDT-SWAP | 0.22770 | 0.23010/0.22670 | 0.22770 | — | 0.00776 | -0.0137% | B/compra@0.21560 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-18 01:06 | SUI-USDT-SWAP | 0.56400 | 0.56650/0.56010 | 0.56400 | sup 0.55620 (ha 4 candles) | 0.00934 | 0.0100% | B/venda@0.55470 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-18 01:06 | UNI-USDT-SWAP | 3.9870 | 4.0010/3.9620 | 3.9870 | sup 3.9560 (ha 4 candles) | 0.06450 | -0.0002% | B/venda@3.9680 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 01:06 | LINK-USDT-SWAP | 7.5370 | 7.5560/7.4870 | 7.5370 | sup 7.4140 (ha 4 candles) | 0.10121 | 0.0100% | B/venda@7.5850 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 02:06 | BTC-USDT-SWAP | 44624.9 | 44828.0/44466.1 | 44721.0 | sup 45041.8 (ha 13 candles) | 603.71 | 0.0019% | — | sem_zona |
| 2026-12-18 02:06 | ETH-USDT-SWAP | 1426.6 | 1430.9/1421.8 | 1427.6 | sup 1302.5 (ha 36 candles) | 20.87 | -0.0035% | B/venda@1467.7 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-18 02:06 | SOL-USDT-SWAP | 55.51 | 55.71/55.34 | 55.51 | sup 56.54 (ha 14 candles) | 0.77429 | 0.0039% | — | sem_zona |
| 2026-12-18 02:06 | XRP-USDT-SWAP | 0.76200 | 0.76700/0.76050 | 0.76620 | sup 0.75880 (ha 5 candles) | 0.01024 | 0.0100% | — | sem_zona |
| 2026-12-18 02:06 | DOGE-USDT-SWAP | 0.04563 | 0.04590/0.04559 | 0.04580 | sup 0.04536 (ha 5 candles) | 0.00062 | 0.0100% | — | sem_zona |
| 2026-12-18 02:06 | ARB-USDT-SWAP | 0.10606 | 0.10664/0.10549 | 0.10549 | res 0.10828 (ha 13 candles) | 0.00188 | 0.0100% | B/compra@0.10798 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-18 02:06 | WLD-USDT-SWAP | 0.22650 | 0.22910/0.22560 | 0.22770 | — | 0.00686 | -0.0196% | B/compra@0.21560 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-18 02:06 | SUI-USDT-SWAP | 0.56410 | 0.56700/0.56300 | 0.56400 | sup 0.55620 (ha 5 candles) | 0.00849 | 0.0096% | B/venda@0.55470 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-18 02:06 | UNI-USDT-SWAP | 3.9740 | 4.0050/3.9700 | 3.9870 | sup 3.9560 (ha 5 candles) | 0.05936 | -0.0002% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 02:06 | LINK-USDT-SWAP | 7.5240 | 7.5570/7.5170 | 7.5370 | sup 7.4140 (ha 5 candles) | 0.09107 | 0.0100% | B/venda@7.5850 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-18 03:06 | BTC-USDT-SWAP | 44810.4 | 44880.5/44492.4 | 44721.0 | sup 44321.0 (ha 3 candles) | 541.56 | 0.0013% | — | sem_zona |
| 2026-12-18 03:06 | ETH-USDT-SWAP | 1432.8 | 1436.9/1420.4 | 1427.6 | sup 1413.9 (ha 3 candles) | 19.14 | -0.0047% | B/venda@1467.7 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-18 03:06 | SOL-USDT-SWAP | 55.66 | 55.75/55.28 | 55.51 | sup 55.09 (ha 3 candles) | 0.72357 | 0.0051% | — | sem_zona |
| 2026-12-18 03:06 | XRP-USDT-SWAP | 0.76220 | 0.76300/0.75780 | 0.76620 | sup 0.75880 (ha 6 candles) | 0.00965 | 0.0100% | — | sem_zona |
| 2026-12-18 03:06 | DOGE-USDT-SWAP | 0.04568 | 0.04576/0.04541 | 0.04580 | sup 0.04536 (ha 6 candles) | 0.00058 | 0.0100% | — | sem_zona |
| 2026-12-18 03:06 | ARB-USDT-SWAP | 0.10655 | 0.10685/0.10510 | 0.10549 | res 0.10828 (ha 14 candles) | 0.00172 | 0.0100% | B/compra@0.10798 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-18 03:06 | WLD-USDT-SWAP | 0.22800 | 0.22850/0.22340 | 0.22770 | — | 0.00601 | -0.0206% | B/compra@0.21560 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-18 03:06 | SUI-USDT-SWAP | 0.56180 | 0.56440/0.55910 | 0.56400 | sup 0.55620 (ha 6 candles) | 0.00797 | 0.0090% | B/venda@0.55470 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-18 03:06 | UNI-USDT-SWAP | 3.9810 | 3.9860/3.9530 | 3.9870 | sup 3.9560 (ha 6 candles) | 0.05671 | 0.0002% | B/venda@4.0200 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 03:06 | LINK-USDT-SWAP | 7.5720 | 7.5790/7.4830 | 7.5370 | sup 7.4140 (ha 6 candles) | 0.08579 | 0.0100% | B/venda@7.5850 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-18 04:06 | BTC-USDT-SWAP | 44828.7 | 45100.0/44704.7 | 44721.0 | sup 44321.0 (ha 4 candles) | 538.31 | 0.0003% | — | sem_zona |
| 2026-12-18 04:06 | ETH-USDT-SWAP | 1429.0 | 1436.9/1425.5 | 1427.6 | sup 1413.9 (ha 4 candles) | 18.51 | -0.0055% | B/venda@1467.7 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-18 04:06 | SOL-USDT-SWAP | 55.74 | 55.90/55.58 | 55.51 | sup 55.09 (ha 4 candles) | 0.68786 | 0.0058% | — | sem_zona |
| 2026-12-18 04:06 | XRP-USDT-SWAP | 0.76270 | 0.76480/0.75990 | 0.76620 | sup 0.75880 (ha 7 candles) | 0.00948 | 0.0100% | — | sem_zona |
| 2026-12-18 04:06 | DOGE-USDT-SWAP | 0.04588 | 0.04602/0.04563 | 0.04580 | sup 0.04536 (ha 7 candles) | 0.00055 | 0.0100% | — | sem_zona |
| 2026-12-18 04:06 | ARB-USDT-SWAP | 0.10603 | 0.10686/0.10584 | 0.10549 | res 0.10828 (ha 15 candles) | 0.00160 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-18 04:06 | WLD-USDT-SWAP | 0.22640 | 0.22960/0.22560 | 0.22770 | — | 0.00489 | -0.0207% | B/compra@0.21560 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-18 04:06 | SUI-USDT-SWAP | 0.56330 | 0.56450/0.56070 | 0.56400 | sup 0.55620 (ha 7 candles) | 0.00729 | 0.0099% | B/venda@0.55470 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-18 04:06 | UNI-USDT-SWAP | 3.9890 | 4.0090/3.9770 | 3.9870 | sup 3.9560 (ha 7 candles) | 0.05264 | 0.0012% | B/venda@4.0200 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-18 04:06 | LINK-USDT-SWAP | 7.5950 | 7.6220/7.5570 | 7.5370 | sup 7.4140 (ha 7 candles) | 0.08464 | 0.0077% | B/venda@7.5850 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-18 05:06 | BTC-USDT-SWAP | 44800.2 | 44911.3/44724.2 | 44800.2 | — | 505.37 | -0.0013% | — | sem_zona |
| 2026-12-18 05:06 | ETH-USDT-SWAP | 1430.9 | 1433.3/1428.0 | 1430.9 | — | 16.82 | -0.0057% | B/venda@1467.7 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-18 05:06 | SOL-USDT-SWAP | 55.62 | 55.82/55.57 | 55.62 | — | 0.62929 | 0.0064% | B/compra@55.91 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 05:06 | XRP-USDT-SWAP | 0.75990 | 0.76430/0.75930 | 0.75990 | sup 0.75880 (ha 8 candles) | 0.00909 | 0.0098% | — | sem_zona |
| 2026-12-18 05:06 | DOGE-USDT-SWAP | 0.04595 | 0.04609/0.04587 | 0.04595 | — | 0.00051 | 0.0100% | B/compra@0.04589 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 05:06 | ARB-USDT-SWAP | 0.10550 | 0.10637/0.10540 | 0.10550 | res 0.10828 (ha 16 candles) | 0.00155 | 0.0100% | — | sem_zona |
| 2026-12-18 05:06 | WLD-USDT-SWAP | 0.22390 | 0.22660/0.22330 | 0.22390 | — | 0.00464 | -0.0205% | — | zona_expirada_setup_B |
| 2026-12-18 05:06 | SUI-USDT-SWAP | 0.56390 | 0.56640/0.56320 | 0.56390 | — | 0.00675 | 0.0085% | — | zona_expirada_setup_B |
| 2026-12-18 05:06 | UNI-USDT-SWAP | 4.0100 | 4.0190/3.9880 | 4.0100 | — | 0.04850 | 0.0029% | B/venda@4.0200 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-18 05:06 | LINK-USDT-SWAP | 7.5980 | 7.6400/7.5950 | 7.5980 | — | 0.08007 | 0.0039% | — | zona_expirada_setup_B |
| 2026-12-18 06:06 | BTC-USDT-SWAP | 44695.1 | 44891.9/44566.3 | 44800.2 | — | 497.57 | 0.0007% | — | sem_zona |
| 2026-12-18 06:06 | ETH-USDT-SWAP | 1433.0 | 1435.6/1427.7 | 1430.9 | — | 16.49 | -0.0051% | — | zona_expirada_setup_B |
| 2026-12-18 06:06 | SOL-USDT-SWAP | 55.36 | 55.68/55.22 | 55.62 | — | 0.61357 | 0.0075% | B/compra@55.91 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-18 06:06 | XRP-USDT-SWAP | 0.75800 | 0.76070/0.75640 | 0.75990 | sup 0.75880 (ha 9 candles) | 0.00903 | 0.0074% | A/venda@0.75880 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-18 06:06 | DOGE-USDT-SWAP | 0.04591 | 0.04621/0.04580 | 0.04595 | — | 0.00050 | 0.0100% | B/compra@0.04589 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-18 06:06 | ARB-USDT-SWAP | 0.10483 | 0.10570/0.10483 | 0.10550 | res 0.10828 (ha 17 candles) | 0.00148 | 0.0100% | — | sem_zona |
| 2026-12-18 06:06 | WLD-USDT-SWAP | 0.22400 | 0.22510/0.22250 | 0.22390 | — | 0.00437 | -0.0219% | — | sem_zona |
| 2026-12-18 06:06 | SUI-USDT-SWAP | 0.55980 | 0.56460/0.55910 | 0.56390 | — | 0.00668 | 0.0080% | B/compra@0.56080 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 06:06 | UNI-USDT-SWAP | 3.9980 | 4.0170/3.9930 | 4.0100 | — | 0.04729 | 0.0032% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 06:06 | LINK-USDT-SWAP | 7.5630 | 7.6090/7.5460 | 7.5980 | — | 0.07957 | 0.0028% | — | sem_zona |
| 2026-12-18 07:06 | BTC-USDT-SWAP | 44393.0 | 44749.0/44356.0 | 44800.2 | — | 494.07 | 0.0027% | — | sem_zona |
| 2026-12-18 07:06 | ETH-USDT-SWAP | 1427.3 | 1435.0/1422.4 | 1430.9 | — | 16.61 | -0.0043% | B/venda@1422.5 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 07:06 | SOL-USDT-SWAP | 55.04 | 55.42/54.91 | 55.62 | — | 0.61929 | 0.0083% | B/compra@55.91 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-18 07:06 | XRP-USDT-SWAP | 0.75530 | 0.75820/0.75440 | 0.75990 | sup 0.75880 (ha 10 candles) | 0.00866 | 0.0044% | — | descartado_rr_baixo_setup_A |
| 2026-12-18 07:06 | DOGE-USDT-SWAP | 0.04576 | 0.04601/0.04566 | 0.04595 | — | 0.00050 | 0.0100% | — | invalidado_setup_B |
| 2026-12-18 07:06 | ARB-USDT-SWAP | 0.10419 | 0.10485/0.10389 | 0.10550 | res 0.10686 (ha 3 candles) | 0.00146 | 0.0100% | B/compra@0.10339 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 07:06 | WLD-USDT-SWAP | 0.22330 | 0.22490/0.22240 | 0.22390 | — | 0.00414 | -0.0191% | — | sem_zona |
| 2026-12-18 07:06 | SUI-USDT-SWAP | 0.55930 | 0.56120/0.55770 | 0.56390 | — | 0.00661 | 0.0075% | B/compra@0.56080 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-18 07:06 | UNI-USDT-SWAP | 3.9840 | 4.0030/3.9730 | 4.0100 | — | 0.04743 | 0.0019% | B/venda@3.9680 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 07:06 | LINK-USDT-SWAP | 7.5320 | 7.5730/7.5140 | 7.5980 | — | 0.07836 | 0.0025% | — | sem_zona |
| 2026-12-18 08:06 | BTC-USDT-SWAP | 44592.2 | 44680.0/44165.4 | 44800.2 | — | 501.14 | 0.0032% | — | sem_zona |
| 2026-12-18 08:06 | ETH-USDT-SWAP | 1440.2 | 1445.1/1420.5 | 1430.9 | — | 17.68 | -0.0027% | — | invalidado_setup_B |
| 2026-12-18 08:06 | SOL-USDT-SWAP | 55.39 | 55.42/54.86 | 55.62 | — | 0.62429 | 0.0085% | B/compra@55.91 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-18 08:06 | XRP-USDT-SWAP | 0.76180 | 0.76330/0.75320 | 0.75990 | sup 0.75880 (ha 11 candles) | 0.00856 | 0.0038% | B/venda@0.76180 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 08:06 | DOGE-USDT-SWAP | 0.04591 | 0.04605/0.04559 | 0.04595 | — | 0.00052 | 0.0100% | B/venda@0.04597 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 08:06 | ARB-USDT-SWAP | 0.10491 | 0.10508/0.10381 | 0.10550 | res 0.10686 (ha 4 candles) | 0.00149 | 0.0100% | B/compra@0.10339 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-18 08:06 | WLD-USDT-SWAP | 0.22360 | 0.22430/0.22130 | 0.22390 | — | 0.00409 | -0.0147% | — | sem_zona |
| 2026-12-18 08:06 | SUI-USDT-SWAP | 0.56120 | 0.56280/0.55730 | 0.56390 | — | 0.00661 | 0.0090% | — | confirmado_calibracao_setup_B |
| 2026-12-18 08:06 | UNI-USDT-SWAP | 4.0160 | 4.0220/3.9660 | 4.0100 | — | 0.04943 | 0.0019% | — | invalidado_setup_B |
| 2026-12-18 08:06 | LINK-USDT-SWAP | 7.5880 | 7.6070/7.4990 | 7.5980 | — | 0.08250 | 0.0037% | — | sem_zona |
| 2026-12-18 09:06 | BTC-USDT-SWAP | 44511.1 | 44700.0/44408.1 | 44511.1 | — | 494.01 | 0.0037% | — | sem_zona |
| 2026-12-18 09:06 | ETH-USDT-SWAP | 1439.5 | 1448.0/1438.5 | 1439.5 | — | 17.79 | -0.0002% | B/compra@1450.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 09:06 | SOL-USDT-SWAP | 55.28 | 55.50/55.22 | 55.28 | — | 0.61429 | 0.0081% | B/compra@55.91 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-18 09:06 | XRP-USDT-SWAP | 0.75980 | 0.76360/0.75830 | 0.75980 | — | 0.00789 | 0.0036% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 09:06 | DOGE-USDT-SWAP | 0.04583 | 0.04598/0.04575 | 0.04583 | — | 0.00050 | 0.0048% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 09:06 | ARB-USDT-SWAP | 0.10336 | 0.10506/0.10334 | 0.10336 | res 0.10686 (ha 5 candles) | 0.00155 | 0.0100% | B/compra@0.10339 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-18 09:06 | WLD-USDT-SWAP | 0.22130 | 0.22400/0.22050 | 0.22130 | — | 0.00403 | -0.0079% | — | sem_zona |
| 2026-12-18 09:06 | SUI-USDT-SWAP | 0.56030 | 0.56270/0.55880 | 0.56030 | — | 0.00663 | 0.0100% | — | sem_zona |
| 2026-12-18 09:06 | UNI-USDT-SWAP | 4.0080 | 4.0290/3.9990 | 4.0080 | — | 0.04921 | 0.0015% | B/venda@4.0200 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 09:06 | LINK-USDT-SWAP | 7.5700 | 7.6100/7.5460 | 7.5700 | — | 0.08450 | 0.0051% | — | sem_zona |
| 2026-12-18 10:06 | BTC-USDT-SWAP | 44310.1 | 44575.7/44267.1 | 44511.1 | — | 484.85 | 0.0058% | — | sem_zona |
| 2026-12-18 10:06 | ETH-USDT-SWAP | 1430.7 | 1442.4/1430.3 | 1439.5 | — | 17.15 | 0.0002% | B/compra@1450.7 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-18 10:06 | SOL-USDT-SWAP | 55.16 | 55.41/55.11 | 55.28 | — | 0.57214 | 0.0088% | B/compra@55.91 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-18 10:06 | XRP-USDT-SWAP | 0.75670 | 0.76280/0.75620 | 0.75980 | — | 0.00766 | 0.0043% | B/compra@0.75970 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 10:06 | DOGE-USDT-SWAP | 0.04584 | 0.04602/0.04580 | 0.04583 | — | 0.00047 | 0.0049% | — | sem_zona |
| 2026-12-18 10:06 | ARB-USDT-SWAP | 0.10438 | 0.10454/0.10323 | 0.10336 | res 0.10686 (ha 6 candles) | 0.00154 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 10:06 | WLD-USDT-SWAP | 0.22260 | 0.22350/0.22110 | 0.22130 | — | 0.00393 | -0.0034% | — | sem_zona |
| 2026-12-18 10:06 | SUI-USDT-SWAP | 0.56180 | 0.56390/0.56000 | 0.56030 | — | 0.00628 | 0.0100% | — | sem_zona |
| 2026-12-18 10:06 | UNI-USDT-SWAP | 3.9910 | 4.0270/3.9910 | 4.0080 | — | 0.04779 | 0.0011% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 10:06 | LINK-USDT-SWAP | 7.5540 | 7.5810/7.5520 | 7.5700 | — | 0.08079 | 0.0075% | — | sem_zona |
| 2026-12-18 11:06 | BTC-USDT-SWAP | 44083.5 | 44342.4/43806.0 | 44511.1 | — | 433.54 | 0.0061% | — | sem_zona |
| 2026-12-18 11:06 | ETH-USDT-SWAP | 1426.0 | 1434.2/1418.5 | 1439.5 | — | 15.03 | -0.0007% | B/compra@1450.7 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-18 11:06 | SOL-USDT-SWAP | 54.83 | 55.19/54.62 | 55.28 | — | 0.49143 | 0.0080% | B/compra@55.91 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-18 11:06 | XRP-USDT-SWAP | 0.75070 | 0.75690/0.74960 | 0.75980 | — | 0.00687 | 0.0038% | B/compra@0.75970 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-18 11:06 | DOGE-USDT-SWAP | 0.04543 | 0.04586/0.04527 | 0.04583 | — | 0.00042 | 0.0067% | — | sem_zona |
| 2026-12-18 11:06 | ARB-USDT-SWAP | 0.10400 | 0.10459/0.10353 | 0.10336 | res 0.10686 (ha 7 candles) | 0.00137 | 0.0100% | — | sem_zona |
| 2026-12-18 11:06 | WLD-USDT-SWAP | 0.22050 | 0.22320/0.21860 | 0.22130 | — | 0.00384 | -0.0004% | — | sem_zona |
| 2026-12-18 11:06 | SUI-USDT-SWAP | 0.55880 | 0.56190/0.55570 | 0.56030 | — | 0.00559 | 0.0099% | — | sem_zona |
| 2026-12-18 11:06 | UNI-USDT-SWAP | 3.9710 | 3.9960/3.9540 | 4.0080 | — | 0.04264 | -0.0010% | B/venda@3.9680 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 11:06 | LINK-USDT-SWAP | 7.5290 | 7.5610/7.4730 | 7.5700 | — | 0.07479 | 0.0100% | — | sem_zona |
| 2026-12-18 12:06 | BTC-USDT-SWAP | 44740.5 | 45518.5/43983.1 | 44511.1 | — | 496.60 | 0.0064% | — | sem_zona |
| 2026-12-18 12:06 | ETH-USDT-SWAP | 1461.3 | 1487.5/1424.2 | 1439.5 | — | 17.95 | 0.0010% | B/compra@1450.7 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-18 12:06 | SOL-USDT-SWAP | 55.55 | 56.45/54.73 | 55.28 | — | 0.56071 | 0.0074% | — | invalidado_setup_B |
| 2026-12-18 12:06 | XRP-USDT-SWAP | 0.76070 | 0.77020/0.74770 | 0.75980 | — | 0.00755 | 0.0053% | B/compra@0.75970 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-18 12:06 | DOGE-USDT-SWAP | 0.04609 | 0.04691/0.04533 | 0.04583 | — | 0.00047 | 0.0100% | — | sem_zona |
| 2026-12-18 12:06 | ARB-USDT-SWAP | 0.10583 | 0.10723/0.10346 | 0.10336 | res 0.10686 (ha 8 candles) | 0.00148 | 0.0100% | — | sem_zona |
| 2026-12-18 12:06 | WLD-USDT-SWAP | 0.22300 | 0.22630/0.21970 | 0.22130 | — | 0.00374 | 0.0010% | — | sem_zona |
| 2026-12-18 12:06 | SUI-USDT-SWAP | 0.56880 | 0.57900/0.55760 | 0.56030 | — | 0.00624 | 0.0100% | B/compra@0.57170 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 12:06 | UNI-USDT-SWAP | 4.0650 | 4.1320/3.9560 | 4.0080 | — | 0.04921 | 0.0029% | — | invalidado_setup_B |
| 2026-12-18 12:06 | LINK-USDT-SWAP | 7.6300 | 7.7560/7.5000 | 7.5700 | — | 0.08364 | 0.0100% | B/venda@7.6920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 13:06 | BTC-USDT-SWAP | 45346.8 | 45388.0/44645.2 | 45346.8 | — | 521.56 | 0.0042% | B/compra@45610.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 13:06 | ETH-USDT-SWAP | 1496.6 | 1497.0/1456.5 | 1496.6 | res 1508.7 (ha 22 candles) | 19.97 | 0.0022% | B/compra@1450.7 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-18 13:06 | SOL-USDT-SWAP | 56.28 | 56.30/55.35 | 56.28 | — | 0.59286 | 0.0060% | B/venda@56.67 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 13:06 | XRP-USDT-SWAP | 0.76640 | 0.76660/0.75750 | 0.76640 | — | 0.00793 | 0.0068% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 13:06 | DOGE-USDT-SWAP | 0.04686 | 0.04686/0.04607 | 0.04686 | — | 0.00051 | 0.0100% | B/compra@0.04722 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 13:06 | ARB-USDT-SWAP | 0.10717 | 0.10737/0.10520 | 0.10717 | res 0.10686 (ha 9 candles) | 0.00156 | 0.0100% | A/compra@0.10686 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-18 13:06 | WLD-USDT-SWAP | 0.22150 | 0.22320/0.21840 | 0.22150 | — | 0.00380 | -0.0001% | — | sem_zona |
| 2026-12-18 13:06 | SUI-USDT-SWAP | 0.57680 | 0.57680/0.56790 | 0.57680 | — | 0.00661 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 13:06 | UNI-USDT-SWAP | 4.1420 | 4.1450/4.0490 | 4.1420 | — | 0.05371 | 0.0058% | B/venda@4.1170 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 13:06 | LINK-USDT-SWAP | 7.7720 | 7.7770/7.6190 | 7.7720 | — | 0.09057 | 0.0100% | — | invalidado_setup_B |
| 2026-12-18 14:06 | BTC-USDT-SWAP | 45454.5 | 46000.0/45020.7 | 45346.8 | — | 525.67 | 0.0042% | — | invalidado_setup_B |
| 2026-12-18 14:06 | ETH-USDT-SWAP | 1499.4 | 1512.7/1480.9 | 1496.6 | res 1508.7 (ha 23 candles) | 19.64 | 0.0051% | B/compra@1450.7 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-18 14:06 | SOL-USDT-SWAP | 56.82 | 57.30/55.92 | 56.28 | — | 0.61214 | 0.0035% | — | invalidado_setup_B |
| 2026-12-18 14:06 | XRP-USDT-SWAP | 0.76580 | 0.77220/0.76080 | 0.76640 | — | 0.00785 | 0.0095% | — | sem_zona |
| 2026-12-18 14:06 | DOGE-USDT-SWAP | 0.04702 | 0.04752/0.04652 | 0.04686 | — | 0.00052 | 0.0100% | — | invalidado_setup_B |
| 2026-12-18 14:06 | ARB-USDT-SWAP | 0.10711 | 0.10798/0.10659 | 0.10717 | res 0.10686 (ha 10 candles) | 0.00147 | 0.0100% | A/compra@0.10686 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-18 14:06 | WLD-USDT-SWAP | 0.22270 | 0.22450/0.22020 | 0.22150 | — | 0.00383 | -0.0025% | — | sem_zona |
| 2026-12-18 14:06 | SUI-USDT-SWAP | 0.57940 | 0.58410/0.57310 | 0.57680 | — | 0.00661 | 0.0100% | B/compra@0.57930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 14:06 | UNI-USDT-SWAP | 4.1370 | 4.1680/4.1010 | 4.1420 | — | 0.05193 | 0.0071% | — | invalidado_setup_B |
| 2026-12-18 14:06 | LINK-USDT-SWAP | 7.7730 | 7.8400/7.6830 | 7.7720 | — | 0.09264 | 0.0086% | B/venda@7.7570 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 15:06 | BTC-USDT-SWAP | 45643.7 | 45783.0/45193.4 | 45346.8 | — | 539.26 | 0.0054% | — | sem_zona |
| 2026-12-18 15:06 | ETH-USDT-SWAP | 1495.8 | 1504.9/1485.0 | 1496.6 | res 1508.7 (ha 24 candles) | 20.02 | 0.0058% | B/compra@1450.7 (1t/3c) | zona_mapeada_setup_B |
| 2026-12-18 15:06 | SOL-USDT-SWAP | 57.32 | 57.45/56.63 | 56.28 | — | 0.64000 | 0.0021% | — | sem_zona |
| 2026-12-18 15:06 | XRP-USDT-SWAP | 0.76510 | 0.76850/0.76130 | 0.76640 | — | 0.00780 | 0.0100% | — | sem_zona |
| 2026-12-18 15:06 | DOGE-USDT-SWAP | 0.04711 | 0.04724/0.04678 | 0.04686 | — | 0.00053 | 0.0100% | — | sem_zona |
| 2026-12-18 15:06 | ARB-USDT-SWAP | 0.10757 | 0.10819/0.10702 | 0.10717 | res 0.10686 (ha 11 candles) | 0.00147 | 0.0100% | A/compra@0.10686 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-18 15:06 | WLD-USDT-SWAP | 0.22600 | 0.22660/0.22270 | 0.22150 | — | 0.00386 | -0.0026% | — | sem_zona |
| 2026-12-18 15:06 | SUI-USDT-SWAP | 0.58200 | 0.58520/0.57820 | 0.57680 | — | 0.00665 | 0.0100% | B/compra@0.57930 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-18 15:06 | UNI-USDT-SWAP | 4.1230 | 4.1750/4.1100 | 4.1420 | — | 0.05379 | 0.0067% | B/venda@4.0870 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 15:06 | LINK-USDT-SWAP | 7.7050 | 7.8220/7.6960 | 7.7720 | — | 0.09671 | 0.0078% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 16:06 | BTC-USDT-SWAP | 45784.2 | 45988.0/45634.8 | 45346.8 | — | 538.64 | 0.0047% | B/venda@46150.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 16:06 | ETH-USDT-SWAP | 1500.6 | 1508.8/1495.6 | 1496.6 | res 1508.7 (ha 25 candles) | 20.31 | 0.0054% | B/compra@1450.7 (1t/4c) | zona_mapeada_setup_B |
| 2026-12-18 16:06 | SOL-USDT-SWAP | 57.89 | 57.96/57.32 | 56.28 | — | 0.65929 | 0.0015% | B/venda@58.27 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 16:06 | XRP-USDT-SWAP | 0.77090 | 0.77380/0.76480 | 0.76640 | — | 0.00798 | 0.0100% | B/compra@0.77370 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 16:06 | DOGE-USDT-SWAP | 0.04763 | 0.04776/0.04710 | 0.04686 | — | 0.00055 | 0.0100% | B/compra@0.04784 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 16:06 | ARB-USDT-SWAP | 0.10803 | 0.10819/0.10751 | 0.10717 | res 0.10686 (ha 12 candles) | 0.00144 | 0.0100% | A/compra@0.10686 (2t/1c) | zona_mapeada_setup_A |
| 2026-12-18 16:06 | WLD-USDT-SWAP | 0.23010 | 0.23230/0.22600 | 0.22150 | — | 0.00406 | -0.0091% | — | sem_zona |
| 2026-12-18 16:06 | SUI-USDT-SWAP | 0.58860 | 0.58860/0.58200 | 0.57680 | — | 0.00684 | 0.0100% | B/compra@0.57930 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-18 16:06 | UNI-USDT-SWAP | 4.1550 | 4.1680/4.1220 | 4.1420 | — | 0.05457 | 0.0059% | B/venda@4.0870 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-18 16:06 | LINK-USDT-SWAP | 7.7470 | 7.7870/7.7040 | 7.7720 | — | 0.09979 | 0.0088% | B/venda@7.6920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 17:06 | BTC-USDT-SWAP | 45763.9 | 45879.3/45469.5 | 45763.9 | — | 540.19 | 0.0051% | B/venda@46150.0 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-18 17:06 | ETH-USDT-SWAP | 1498.9 | 1505.0/1492.2 | 1498.9 | res 1512.7 (ha 3 candles) | 20.04 | 0.0047% | B/compra@1450.7 (1t/5c) | zona_mapeada_setup_B |
| 2026-12-18 17:06 | SOL-USDT-SWAP | 57.63 | 58.06/57.39 | 57.63 | — | 0.67357 | 0.0014% | B/venda@58.27 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-18 17:06 | XRP-USDT-SWAP | 0.77180 | 0.77410/0.76880 | 0.77180 | — | 0.00799 | 0.0100% | B/compra@0.77370 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-18 17:06 | DOGE-USDT-SWAP | 0.04754 | 0.04771/0.04737 | 0.04754 | — | 0.00055 | 0.0100% | — | invalidado_setup_B |
| 2026-12-18 17:06 | ARB-USDT-SWAP | 0.10886 | 0.10932/0.10789 | 0.10886 | res 0.10686 (ha 13 candles) | 0.00141 | 0.0100% | A/compra@0.10686 (2t/2c) | zona_mapeada_setup_A |
| 2026-12-18 17:06 | WLD-USDT-SWAP | 0.23380 | 0.23420/0.23000 | 0.23380 | — | 0.00400 | -0.0132% | — | sem_zona |
| 2026-12-18 17:06 | SUI-USDT-SWAP | 0.58530 | 0.59060/0.58340 | 0.58530 | — | 0.00697 | 0.0100% | B/compra@0.57930 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-18 17:06 | UNI-USDT-SWAP | 4.2340 | 4.2370/4.1520 | 4.2340 | res 4.1730 (ha 26 candles) | 0.05829 | 0.0100% | B/venda@4.0870 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-18 17:06 | LINK-USDT-SWAP | 7.7570 | 7.7840/7.7320 | 7.7570 | — | 0.09664 | 0.0100% | B/venda@7.6920 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-18 18:06 | BTC-USDT-SWAP | 45666.7 | 45779.2/45437.5 | 45763.9 | — | 536.36 | 0.0061% | B/venda@46150.0 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-18 18:06 | ETH-USDT-SWAP | 1498.2 | 1500.8/1488.2 | 1498.9 | res 1512.7 (ha 4 candles) | 20.13 | 0.0023% | B/compra@1450.7 (1t/6c) | zona_mapeada_setup_B |
| 2026-12-18 18:06 | SOL-USDT-SWAP | 57.30 | 57.67/57.11 | 57.63 | — | 0.69071 | 0.0033% | B/venda@58.27 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-18 18:06 | XRP-USDT-SWAP | 0.76940 | 0.77290/0.76620 | 0.77180 | — | 0.00811 | 0.0100% | — | invalidado_setup_B |
| 2026-12-18 18:06 | DOGE-USDT-SWAP | 0.04757 | 0.04759/0.04732 | 0.04754 | — | 0.00054 | 0.0100% | B/compra@0.04722 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 18:06 | ARB-USDT-SWAP | 0.10892 | 0.10910/0.10828 | 0.10886 | res 0.10686 (ha 14 candles) | 0.00140 | 0.0100% | A/compra@0.10686 (2t/3c) | zona_mapeada_setup_A |
| 2026-12-18 18:06 | WLD-USDT-SWAP | 0.23520 | 0.23530/0.23160 | 0.23380 | — | 0.00398 | -0.0139% | — | sem_zona |
| 2026-12-18 18:06 | SUI-USDT-SWAP | 0.58510 | 0.58600/0.58110 | 0.58530 | — | 0.00705 | 0.0100% | B/compra@0.57930 (1t/3c) | zona_mapeada_setup_B |
| 2026-12-18 18:06 | UNI-USDT-SWAP | 4.2790 | 4.2820/4.2170 | 4.2340 | res 4.1730 (ha 27 candles) | 0.06064 | 0.0100% | B/venda@4.0870 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-18 18:06 | LINK-USDT-SWAP | 7.7100 | 7.7680/7.6710 | 7.7570 | — | 0.09893 | 0.0095% | B/venda@7.6920 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-18 19:06 | BTC-USDT-SWAP | 46008.8 | 46216.1/45494.6 | 45763.9 | — | 574.53 | 0.0067% | B/venda@46150.0 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-18 19:06 | ETH-USDT-SWAP | 1527.8 | 1540.0/1492.5 | 1498.9 | res 1512.7 (ha 5 candles) | 23.14 | 0.0013% | B/compra@1450.7 (1t/7c) | zona_mapeada_setup_B |
| 2026-12-18 19:06 | SOL-USDT-SWAP | 58.18 | 58.49/57.05 | 57.63 | — | 0.77571 | 0.0054% | B/venda@58.27 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-18 19:06 | XRP-USDT-SWAP | 0.77680 | 0.78030/0.76530 | 0.77180 | — | 0.00883 | 0.0100% | B/compra@0.77830 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 19:06 | DOGE-USDT-SWAP | 0.04811 | 0.04851/0.04739 | 0.04754 | — | 0.00061 | 0.0100% | B/compra@0.04722 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-18 19:06 | ARB-USDT-SWAP | 0.11038 | 0.11118/0.10820 | 0.10886 | res 0.10686 (ha 15 candles) | 0.00154 | 0.0100% | A/compra@0.10686 (2t/4c) | zona_mapeada_setup_A |
| 2026-12-18 19:06 | WLD-USDT-SWAP | 0.23680 | 0.23790/0.23340 | 0.23380 | — | 0.00406 | -0.0135% | — | sem_zona |
| 2026-12-18 19:06 | SUI-USDT-SWAP | 0.59250 | 0.59560/0.58240 | 0.58530 | — | 0.00776 | 0.0100% | B/compra@0.57930 (1t/4c) | zona_mapeada_setup_B |
| 2026-12-18 19:06 | UNI-USDT-SWAP | 4.3780 | 4.4050/4.2560 | 4.2340 | res 4.1730 (ha 28 candles) | 0.06907 | 0.0100% | B/venda@4.0870 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-18 19:06 | LINK-USDT-SWAP | 7.8230 | 7.8590/7.6760 | 7.7570 | — | 0.10879 | 0.0063% | — | invalidado_setup_B |
| 2026-12-18 20:06 | BTC-USDT-SWAP | 45697.8 | 46107.9/45521.4 | 45763.9 | — | 593.16 | 0.0071% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 20:06 | ETH-USDT-SWAP | 1519.2 | 1534.5/1508.4 | 1498.9 | res 1512.7 (ha 6 candles) | 24.44 | 0.0020% | — | zona_expirada_setup_B |
| 2026-12-18 20:06 | SOL-USDT-SWAP | 57.74 | 58.44/57.56 | 57.63 | — | 0.80571 | 0.0084% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 20:06 | XRP-USDT-SWAP | 0.77020 | 0.77990/0.76820 | 0.77180 | — | 0.00936 | 0.0100% | — | invalidado_setup_B |
| 2026-12-18 20:06 | DOGE-USDT-SWAP | 0.04789 | 0.04830/0.04770 | 0.04754 | — | 0.00062 | 0.0100% | B/compra@0.04722 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-18 20:06 | ARB-USDT-SWAP | 0.10883 | 0.11064/0.10878 | 0.10886 | res 0.10686 (ha 16 candles) | 0.00161 | 0.0100% | A/compra@0.10686 (2t/5c) | zona_mapeada_setup_A |
| 2026-12-18 20:06 | WLD-USDT-SWAP | 0.23360 | 0.23810/0.23160 | 0.23380 | — | 0.00434 | -0.0072% | — | sem_zona |
| 2026-12-18 20:06 | SUI-USDT-SWAP | 0.58810 | 0.59590/0.58720 | 0.58530 | — | 0.00799 | 0.0100% | B/compra@0.57930 (1t/5c) | zona_mapeada_setup_B |
| 2026-12-18 20:06 | UNI-USDT-SWAP | 4.4100 | 4.4500/4.3570 | 4.2340 | res 4.1730 (ha 29 candles) | 0.07400 | 0.0100% | B/venda@4.0870 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-18 20:06 | LINK-USDT-SWAP | 7.7790 | 7.8650/7.7630 | 7.7570 | — | 0.11157 | 0.0065% | B/venda@7.7570 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 21:06 | BTC-USDT-SWAP | 45717.8 | 45859.4/45581.8 | 45717.8 | — | 584.92 | 0.0056% | — | sem_zona |
| 2026-12-18 21:06 | ETH-USDT-SWAP | 1515.1 | 1520.7/1512.7 | 1515.1 | res 1512.7 (ha 7 candles) | 24.11 | 0.0023% | A/compra@1512.7 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-18 21:06 | SOL-USDT-SWAP | 57.70 | 57.86/57.51 | 57.70 | — | 0.79429 | 0.0096% | — | sem_zona |
| 2026-12-18 21:06 | XRP-USDT-SWAP | 0.77030 | 0.77150/0.76820 | 0.77030 | — | 0.00932 | 0.0100% | B/compra@0.77370 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 21:06 | DOGE-USDT-SWAP | 0.04791 | 0.04807/0.04772 | 0.04791 | — | 0.00062 | 0.0100% | B/compra@0.04722 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-18 21:06 | ARB-USDT-SWAP | 0.10940 | 0.10945/0.10825 | 0.10940 | res 0.10686 (ha 17 candles) | 0.00163 | 0.0100% | A/compra@0.10686 (2t/6c) | zona_mapeada_setup_A |
| 2026-12-18 21:06 | WLD-USDT-SWAP | 0.23470 | 0.23610/0.23290 | 0.23470 | — | 0.00439 | -0.0030% | — | sem_zona |
| 2026-12-18 21:06 | SUI-USDT-SWAP | 0.59030 | 0.59140/0.58610 | 0.59030 | — | 0.00812 | 0.0100% | B/compra@0.57930 (1t/6c) | zona_mapeada_setup_B |
| 2026-12-18 21:06 | UNI-USDT-SWAP | 4.3570 | 4.4250/4.3500 | 4.3570 | res 4.1730 (ha 30 candles) | 0.07721 | 0.0100% | B/venda@4.0870 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-18 21:06 | LINK-USDT-SWAP | 7.8330 | 7.8590/7.7520 | 7.8330 | — | 0.11500 | 0.0065% | — | invalidado_setup_B |
| 2026-12-18 22:06 | BTC-USDT-SWAP | 46238.4 | 46388.0/45690.0 | 45717.8 | — | 598.02 | 0.0056% | B/compra@46176.6 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 22:06 | ETH-USDT-SWAP | 1542.6 | 1565.4/1513.6 | 1515.1 | res 1512.7 (ha 8 candles) | 26.06 | 0.0054% | A/compra@1512.7 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-18 22:06 | SOL-USDT-SWAP | 59.03 | 59.72/57.67 | 57.70 | — | 0.90071 | 0.0100% | B/venda@58.69 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 22:06 | XRP-USDT-SWAP | 0.77980 | 0.78430/0.76980 | 0.77030 | — | 0.00964 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 22:06 | DOGE-USDT-SWAP | 0.04874 | 0.04900/0.04789 | 0.04791 | — | 0.00067 | 0.0100% | B/compra@0.04722 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-18 22:06 | ARB-USDT-SWAP | 0.10985 | 0.11137/0.10911 | 0.10940 | res 0.10686 (ha 18 candles) | 0.00170 | 0.0100% | A/compra@0.10686 (2t/7c) | zona_mapeada_setup_A |
| 2026-12-18 22:06 | WLD-USDT-SWAP | 0.23710 | 0.23980/0.23420 | 0.23470 | — | 0.00458 | 0.0004% | — | sem_zona |
| 2026-12-18 22:06 | SUI-USDT-SWAP | 0.59850 | 0.60260/0.59000 | 0.59030 | — | 0.00863 | 0.0100% | B/compra@0.57930 (1t/7c) | zona_mapeada_setup_B |
| 2026-12-18 22:06 | UNI-USDT-SWAP | 4.3800 | 4.4400/4.3520 | 4.3570 | res 4.1730 (ha 31 candles) | 0.07950 | 0.0100% | B/venda@4.0870 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-18 22:06 | LINK-USDT-SWAP | 7.9460 | 8.0050/7.8290 | 7.8330 | — | 0.11986 | 0.0068% | — | sem_zona |
| 2026-12-18 23:06 | BTC-USDT-SWAP | 47005.2 | 47273.2/46174.9 | 45717.8 | — | 655.62 | 0.0063% | — | descartado_rr_baixo_setup_B |
| 2026-12-18 23:06 | ETH-USDT-SWAP | 1561.2 | 1573.7/1539.5 | 1515.1 | res 1512.7 (ha 9 candles) | 27.82 | 0.0083% | A/compra@1512.7 (1t/1c) | zona_mapeada_setup_A |
| 2026-12-18 23:06 | SOL-USDT-SWAP | 59.50 | 59.82/58.75 | 57.70 | — | 0.95714 | 0.0100% | — | invalidado_setup_B |
| 2026-12-18 23:06 | XRP-USDT-SWAP | 0.79040 | 0.79450/0.77810 | 0.77030 | — | 0.01043 | 0.0100% | B/venda@0.79320 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-18 23:06 | DOGE-USDT-SWAP | 0.04972 | 0.04993/0.04865 | 0.04791 | — | 0.00074 | 0.0100% | B/compra@0.04722 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-18 23:06 | ARB-USDT-SWAP | 0.11157 | 0.11205/0.10928 | 0.10940 | res 0.10686 (ha 19 candles) | 0.00178 | 0.0100% | — | zona_expirada_setup_A |
| 2026-12-18 23:06 | WLD-USDT-SWAP | 0.24510 | 0.24650/0.23650 | 0.23470 | — | 0.00504 | 0.0015% | — | sem_zona |
| 2026-12-18 23:06 | SUI-USDT-SWAP | 0.60860 | 0.61230/0.59680 | 0.59030 | — | 0.00946 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-18 23:06 | UNI-USDT-SWAP | 4.4040 | 4.4460/4.3620 | 4.3570 | res 4.4500 (ha 3 candles) | 0.08336 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-18 23:06 | LINK-USDT-SWAP | 8.0370 | 8.0830/7.9220 | 7.8330 | — | 0.12679 | 0.0085% | — | sem_zona |
| 2026-12-19 00:06 | BTC-USDT-SWAP | 46752.6 | 47186.7/46708.1 | 45717.8 | — | 667.76 | 0.0070% | — | sem_zona |
| 2026-12-19 00:06 | ETH-USDT-SWAP | 1554.8 | 1571.6/1550.5 | 1515.1 | res 1512.7 (ha 10 candles) | 28.47 | 0.0099% | A/compra@1512.7 (1t/2c) | zona_mapeada_setup_A |
| 2026-12-19 00:06 | SOL-USDT-SWAP | 59.26 | 59.96/59.24 | 57.70 | — | 0.98714 | 0.0100% | B/compra@58.53 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-19 00:06 | XRP-USDT-SWAP | 0.78750 | 0.79450/0.78730 | 0.77030 | — | 0.01047 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-19 00:06 | DOGE-USDT-SWAP | 0.04930 | 0.04997/0.04930 | 0.04791 | — | 0.00077 | 0.0100% | B/compra@0.04722 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-19 00:06 | ARB-USDT-SWAP | 0.11126 | 0.11212/0.11110 | 0.10940 | res 0.10686 (ha 20 candles) | 0.00176 | 0.0100% | — | sem_zona |
| 2026-12-19 00:06 | WLD-USDT-SWAP | 0.24440 | 0.24870/0.24420 | 0.23470 | — | 0.00519 | -0.0018% | — | sem_zona |
| 2026-12-19 00:06 | SUI-USDT-SWAP | 0.60500 | 0.61300/0.60470 | 0.59030 | — | 0.00977 | 0.0100% | B/venda@0.60670 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-19 00:06 | UNI-USDT-SWAP | 4.3960 | 4.4490/4.3890 | 4.3570 | res 4.4500 (ha 4 candles) | 0.08507 | 0.0100% | — | sem_zona |
| 2026-12-19 00:06 | LINK-USDT-SWAP | 7.9850 | 8.0690/7.9780 | 7.8330 | — | 0.13121 | 0.0070% | — | sem_zona |
| 2026-12-19 01:06 | BTC-USDT-SWAP | 46911.8 | 46962.5/46635.8 | 46911.8 | res 46000.0 (ha 11 candles) | 652.79 | 0.0070% | A/compra@46000.0 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-19 01:06 | ETH-USDT-SWAP | 1557.6 | 1564.1/1554.0 | 1557.6 | res 1512.7 (ha 11 candles) | 28.07 | 0.0096% | A/compra@1512.7 (1t/3c) | zona_mapeada_setup_A |
| 2026-12-19 01:06 | SOL-USDT-SWAP | 59.81 | 59.91/59.22 | 59.81 | res 55.90 (ha 21 candles) | 0.99571 | 0.0100% | B/compra@58.53 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-19 01:06 | XRP-USDT-SWAP | 0.79170 | 0.79260/0.78560 | 0.79170 | res 0.79190 (ha 30 candles) | 0.01045 | 0.0100% | — | sem_zona |
| 2026-12-19 01:06 | DOGE-USDT-SWAP | 0.04953 | 0.04959/0.04921 | 0.04953 | res 0.04621 (ha 19 candles) | 0.00076 | 0.0100% | B/compra@0.04722 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-19 01:06 | ARB-USDT-SWAP | 0.11195 | 0.11235/0.11107 | 0.11195 | res 0.10686 (ha 21 candles) | 0.00177 | 0.0100% | — | sem_zona |
| 2026-12-19 01:06 | WLD-USDT-SWAP | 0.24900 | 0.24950/0.24340 | 0.24900 | res 0.23010 (ha 24 candles) | 0.00530 | -0.0061% | A/compra@0.23010 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-19 01:06 | SUI-USDT-SWAP | 0.60890 | 0.61030/0.60380 | 0.60890 | res 0.58240 (ha 34 candles) | 0.00979 | 0.0100% | B/venda@0.60670 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-19 01:06 | UNI-USDT-SWAP | 4.4600 | 4.4620/4.3970 | 4.4600 | res 4.4500 (ha 5 candles) | 0.08679 | 0.0100% | A/compra@4.4500 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-19 01:06 | LINK-USDT-SWAP | 7.9930 | 8.0290/7.9790 | 7.9930 | — | 0.12850 | 0.0082% | — | sem_zona |
| 2026-12-19 02:06 | BTC-USDT-SWAP | 46887.7 | 47150.0/46860.1 | 46911.8 | res 47273.2 (ha 3 candles) | 563.82 | 0.0048% | A/compra@46000.0 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-19 02:06 | ETH-USDT-SWAP | 1556.2 | 1562.2/1554.3 | 1557.6 | res 1573.7 (ha 3 candles) | 24.11 | 0.0094% | A/compra@1512.7 (1t/4c) | zona_mapeada_setup_A |
| 2026-12-19 02:06 | SOL-USDT-SWAP | 59.70 | 60.03/59.55 | 59.81 | res 55.90 (ha 22 candles) | 0.90714 | 0.0100% | B/compra@58.53 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-19 02:06 | XRP-USDT-SWAP | 0.79090 | 0.79580/0.79010 | 0.79170 | res 0.79190 (ha 31 candles) | 0.00925 | 0.0100% | — | sem_zona |
| 2026-12-19 02:06 | DOGE-USDT-SWAP | 0.04932 | 0.04970/0.04927 | 0.04953 | res 0.04621 (ha 20 candles) | 0.00068 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-19 02:06 | ARB-USDT-SWAP | 0.11176 | 0.11222/0.11117 | 0.11195 | res 0.10686 (ha 22 candles) | 0.00158 | 0.0089% | — | sem_zona |
| 2026-12-19 02:06 | WLD-USDT-SWAP | 0.25580 | 0.25680/0.24910 | 0.24900 | res 0.23010 (ha 25 candles) | 0.00539 | -0.0104% | A/compra@0.23010 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-19 02:06 | SUI-USDT-SWAP | 0.60970 | 0.61110/0.60720 | 0.60890 | res 0.58240 (ha 35 candles) | 0.00854 | 0.0100% | — | invalidado_setup_B |
| 2026-12-19 02:06 | UNI-USDT-SWAP | 4.4180 | 4.4780/4.4150 | 4.4600 | res 4.4500 (ha 6 candles) | 0.07871 | 0.0100% | — | invalidado_setup_A |
| 2026-12-19 02:06 | LINK-USDT-SWAP | 7.9610 | 8.0050/7.9470 | 7.9930 | — | 0.11436 | 0.0089% | — | sem_zona |
| 2026-12-19 03:06 | BTC-USDT-SWAP | 47031.4 | 47217.4/46773.0 | 46911.8 | res 47273.2 (ha 4 candles) | 542.51 | 0.0041% | A/compra@46000.0 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-19 03:06 | ETH-USDT-SWAP | 1566.6 | 1579.0/1546.3 | 1557.6 | res 1573.7 (ha 4 candles) | 23.55 | 0.0094% | A/compra@1512.7 (1t/5c) | zona_mapeada_setup_A |
| 2026-12-19 03:06 | SOL-USDT-SWAP | 60.16 | 60.38/59.56 | 59.81 | res 55.90 (ha 23 candles) | 0.89786 | 0.0100% | B/compra@58.53 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-19 03:06 | XRP-USDT-SWAP | 0.79220 | 0.79490/0.78880 | 0.79170 | res 0.79190 (ha 32 candles) | 0.00904 | 0.0100% | A/compra@0.79190 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-19 03:06 | DOGE-USDT-SWAP | 0.04962 | 0.04976/0.04917 | 0.04953 | res 0.04997 (ha 3 candles) | 0.00066 | 0.0100% | — | sem_zona |
| 2026-12-19 03:06 | ARB-USDT-SWAP | 0.11190 | 0.11248/0.11160 | 0.11195 | res 0.10686 (ha 23 candles) | 0.00148 | 0.0054% | — | sem_zona |
| 2026-12-19 03:06 | WLD-USDT-SWAP | 0.26290 | 0.26420/0.25560 | 0.24900 | res 0.23010 (ha 26 candles) | 0.00566 | -0.0161% | A/compra@0.23010 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-19 03:06 | SUI-USDT-SWAP | 0.61320 | 0.61470/0.60690 | 0.60890 | res 0.58240 (ha 36 candles) | 0.00846 | 0.0100% | A/compra@0.58240 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-19 03:06 | UNI-USDT-SWAP | 4.4320 | 4.4490/4.4090 | 4.4600 | res 4.4500 (ha 7 candles) | 0.07471 | 0.0090% | — | sem_zona |
| 2026-12-19 03:06 | LINK-USDT-SWAP | 8.0100 | 8.0310/7.9360 | 7.9930 | — | 0.10986 | 0.0081% | — | sem_zona |
| 2026-12-19 04:06 | BTC-USDT-SWAP | 47045.6 | 47201.8/46870.4 | 46911.8 | res 47273.2 (ha 5 candles) | 496.23 | 0.0052% | A/compra@46000.0 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-19 04:06 | ETH-USDT-SWAP | 1565.0 | 1568.8/1560.7 | 1557.6 | res 1573.7 (ha 5 candles) | 21.86 | 0.0081% | A/compra@1512.7 (1t/6c) | zona_mapeada_setup_A |
| 2026-12-19 04:06 | SOL-USDT-SWAP | 60.09 | 60.27/60.00 | 59.81 | res 55.90 (ha 24 candles) | 0.81857 | 0.0100% | B/compra@58.53 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-19 04:06 | XRP-USDT-SWAP | 0.79390 | 0.79410/0.79030 | 0.79170 | res 0.79190 (ha 33 candles) | 0.00849 | 0.0100% | — | descartado_rr_baixo_setup_A |
| 2026-12-19 04:06 | DOGE-USDT-SWAP | 0.04999 | 0.05006/0.04961 | 0.04953 | res 0.04997 (ha 4 candles) | 0.00062 | 0.0100% | A/compra@0.04997 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-19 04:06 | ARB-USDT-SWAP | 0.11206 | 0.11239/0.11165 | 0.11195 | res 0.10686 (ha 24 candles) | 0.00144 | 0.0025% | — | sem_zona |
| 2026-12-19 04:06 | WLD-USDT-SWAP | 0.26630 | 0.26760/0.26120 | 0.24900 | res 0.23010 (ha 27 candles) | 0.00581 | -0.0191% | A/compra@0.23010 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-19 04:06 | SUI-USDT-SWAP | 0.61270 | 0.61410/0.61010 | 0.60890 | res 0.58240 (ha 37 candles) | 0.00796 | 0.0100% | A/compra@0.58240 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-19 04:06 | UNI-USDT-SWAP | 4.4380 | 4.4420/4.4110 | 4.4600 | res 4.4500 (ha 8 candles) | 0.07214 | 0.0060% | — | sem_zona |
| 2026-12-19 04:06 | LINK-USDT-SWAP | 7.9700 | 8.0130/7.9520 | 7.9930 | — | 0.10300 | 0.0062% | — | sem_zona |
| 2026-12-19 05:06 | BTC-USDT-SWAP | 47226.9 | 47367.6/47000.0 | 47226.9 | res 47273.2 (ha 6 candles) | 480.37 | 0.0055% | A/compra@46000.0 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-19 05:06 | ETH-USDT-SWAP | 1575.3 | 1582.2/1563.2 | 1575.3 | res 1573.7 (ha 6 candles) | 21.80 | 0.0070% | A/compra@1512.7 (1t/7c) | zona_mapeada_setup_A |
| 2026-12-19 05:06 | SOL-USDT-SWAP | 60.15 | 60.54/60.03 | 60.15 | res 55.90 (ha 25 candles) | 0.79643 | 0.0100% | B/compra@58.53 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-19 05:06 | XRP-USDT-SWAP | 0.79830 | 0.80030/0.79190 | 0.79830 | res 0.79190 (ha 34 candles) | 0.00858 | 0.0100% | — | sem_zona |
| 2026-12-19 05:06 | DOGE-USDT-SWAP | 0.04998 | 0.05024/0.04974 | 0.04998 | res 0.04997 (ha 5 candles) | 0.00063 | 0.0100% | A/compra@0.04997 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-19 05:06 | ARB-USDT-SWAP | 0.11155 | 0.11223/0.11134 | 0.11155 | res 0.10686 (ha 25 candles) | 0.00142 | 0.0006% | — | sem_zona |
| 2026-12-19 05:06 | WLD-USDT-SWAP | 0.26340 | 0.27330/0.26160 | 0.26340 | res 0.23010 (ha 28 candles) | 0.00636 | -0.0178% | A/compra@0.23010 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-19 05:06 | SUI-USDT-SWAP | 0.61580 | 0.61820/0.61250 | 0.61580 | res 0.58240 (ha 38 candles) | 0.00787 | 0.0100% | A/compra@0.58240 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-19 05:06 | UNI-USDT-SWAP | 4.4310 | 4.4980/4.4260 | 4.4310 | res 4.4500 (ha 9 candles) | 0.07264 | 0.0013% | — | sem_zona |
| 2026-12-19 05:06 | LINK-USDT-SWAP | 7.9690 | 8.0190/7.9540 | 7.9690 | — | 0.09864 | 0.0036% | — | sem_zona |
| 2026-12-19 06:06 | BTC-USDT-SWAP | 47006.2 | 47470.0/46833.3 | 47226.9 | res 47273.2 (ha 7 candles) | 500.62 | 0.0067% | A/compra@46000.0 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-19 06:06 | ETH-USDT-SWAP | 1567.9 | 1589.5/1556.0 | 1575.3 | res 1573.7 (ha 7 candles) | 23.25 | 0.0090% | — | zona_expirada_setup_A |
| 2026-12-19 06:06 | SOL-USDT-SWAP | 60.33 | 60.64/60.07 | 60.15 | res 55.90 (ha 26 candles) | 0.79143 | 0.0100% | B/compra@58.53 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-19 06:06 | XRP-USDT-SWAP | 0.79570 | 0.80260/0.79270 | 0.79830 | res 0.79190 (ha 35 candles) | 0.00864 | 0.0100% | — | sem_zona |
| 2026-12-19 06:06 | DOGE-USDT-SWAP | 0.05018 | 0.05037/0.04990 | 0.04998 | res 0.04997 (ha 6 candles) | 0.00061 | 0.0100% | A/compra@0.04997 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-19 06:06 | ARB-USDT-SWAP | 0.11208 | 0.11224/0.11134 | 0.11155 | res 0.11248 (ha 3 candles) | 0.00143 | 0.0057% | — | sem_zona |
| 2026-12-19 06:06 | WLD-USDT-SWAP | 0.26180 | 0.26370/0.25700 | 0.26340 | res 0.23010 (ha 29 candles) | 0.00639 | -0.0119% | A/compra@0.23010 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-19 06:06 | SUI-USDT-SWAP | 0.62130 | 0.62260/0.61580 | 0.61580 | res 0.58240 (ha 39 candles) | 0.00789 | 0.0100% | A/compra@0.58240 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-19 06:06 | UNI-USDT-SWAP | 4.4650 | 4.4840/4.4280 | 4.4310 | res 4.4500 (ha 10 candles) | 0.07336 | -0.0012% | — | sem_zona |
| 2026-12-19 06:06 | LINK-USDT-SWAP | 7.9800 | 8.0310/7.9460 | 7.9690 | — | 0.09879 | 0.0021% | — | sem_zona |
| 2026-12-19 07:06 | BTC-USDT-SWAP | 47055.7 | 47076.9/46934.8 | 47226.9 | res 47273.2 (ha 8 candles) | 481.50 | 0.0099% | A/compra@46000.0 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-19 07:06 | ETH-USDT-SWAP | 1567.6 | 1570.7/1563.4 | 1575.3 | res 1573.7 (ha 8 candles) | 22.86 | 0.0100% | — | sem_zona |
| 2026-12-19 07:06 | SOL-USDT-SWAP | 60.23 | 60.44/60.08 | 60.15 | res 55.90 (ha 27 candles) | 0.76929 | 0.0100% | B/compra@58.53 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-19 07:06 | XRP-USDT-SWAP | 0.79630 | 0.79790/0.79490 | 0.79830 | res 0.79190 (ha 36 candles) | 0.00848 | 0.0100% | — | sem_zona |
| 2026-12-19 07:06 | DOGE-USDT-SWAP | 0.05007 | 0.05041/0.04997 | 0.04998 | res 0.04997 (ha 7 candles) | 0.00062 | 0.0100% | — | zona_expirada_setup_A |
| 2026-12-19 07:06 | ARB-USDT-SWAP | 0.11182 | 0.11256/0.11178 | 0.11155 | res 0.11248 (ha 4 candles) | 0.00139 | 0.0089% | — | sem_zona |
| 2026-12-19 07:06 | WLD-USDT-SWAP | 0.25910 | 0.26370/0.25820 | 0.26340 | res 0.23010 (ha 30 candles) | 0.00649 | -0.0054% | A/compra@0.23010 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-19 07:06 | SUI-USDT-SWAP | 0.61880 | 0.62460/0.61850 | 0.61580 | res 0.58240 (ha 40 candles) | 0.00781 | 0.0100% | A/compra@0.58240 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-19 07:06 | UNI-USDT-SWAP | 4.4370 | 4.4670/4.4350 | 4.4310 | res 4.4500 (ha 11 candles) | 0.06957 | -0.0021% | — | sem_zona |
| 2026-12-19 07:06 | LINK-USDT-SWAP | 7.9990 | 8.0220/7.9740 | 7.9690 | — | 0.09850 | 0.0016% | — | sem_zona |
