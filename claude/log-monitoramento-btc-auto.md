# Log de Monitoramento Automatico -- Multi-Par (script gratuito, GitHub Actions)

> Gerado por script Python sem LLM (ver monitor/fetch_and_check.py). Fonte: OKX. Cobre os pares em PAIRS (configuracao no topo do script) -- BTC-USDT-SWAP e os demais adicionados na expansao de 07/09/2026. Leitura e MECANICA (regras objetivas da secao 4 do plano), sem a prosa qualitativa que o Claude gerava -- cole este log numa conversa do Claude se quiser a leitura interpretativa.

| Data/Hora (BRT) | Par | Close 1h | High/Low 1h | Close 4h | Swing 1h ref | ATR 1h | Funding | Zona ativa | Status checklist |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 04:06 | BTC-USDT-SWAP | 56960.9 | 57598.7/56015.7 | 59357.4 | sup 58750.0 (ha 7 candles) | 616.26 | 0.0020% | — | sem_zona |
| 2026-12-03 04:06 | ETH-USDT-SWAP | 1595.0 | 1608.6/1566.2 | 1662.8 | — | 19.69 | 0.0008% | B/compra@1601.3 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 04:06 | SOL-USDT-SWAP | 67.69 | 68.50/66.94 | 71.24 | res 72.86 (ha 10 candles) | 0.90214 | -0.0066% | — | sem_zona |
| 2026-12-03 04:06 | XRP-USDT-SWAP | 0.90190 | 0.90970/0.89400 | 0.93020 | res 0.94320 (ha 10 candles) | 0.00902 | -0.0096% | B/compra@0.90830 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 04:06 | DOGE-USDT-SWAP | 0.05608 | 0.05657/0.05540 | 0.05797 | — | 0.00061 | 0.0008% | B/venda@0.05597 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 04:06 | ARB-USDT-SWAP | 0.11556 | 0.11691/0.11260 | 0.11925 | res 0.11944 (ha 10 candles) | 0.00194 | 0.0056% | — | sem_zona |
| 2026-12-03 04:06 | WLD-USDT-SWAP | 0.23320 | 0.23620/0.22890 | 0.24380 | res 0.24620 (ha 10 candles) | 0.00410 | -0.0312% | B/compra@0.23260 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 04:06 | SUI-USDT-SWAP | 0.63480 | 0.64180/0.62520 | 0.66620 | res 0.66770 (ha 3 candles) | 0.00924 | 0.0008% | B/compra@0.63860 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 04:06 | UNI-USDT-SWAP | 4.5290 | 4.5900/4.4430 | 4.8150 | — | 0.08121 | 0.0029% | B/compra@4.5380 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-03 04:06 | LINK-USDT-SWAP | 8.6520 | 8.7410/8.5590 | 8.9020 | — | 0.09550 | 0.0100% | B/venda@8.7080 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 05:06 | BTC-USDT-SWAP | 56136.4 | 57096.0/55820.9 | 56136.4 | sup 58750.0 (ha 8 candles) | 677.14 | 0.0007% | — | sem_zona |
| 2026-12-03 05:06 | ETH-USDT-SWAP | 1577.0 | 1598.6/1568.7 | 1577.0 | — | 21.01 | 0.0003% | — | invalidado_setup_B |
| 2026-12-03 05:06 | SOL-USDT-SWAP | 67.03 | 67.79/66.14 | 67.03 | res 72.86 (ha 11 candles) | 0.98714 | -0.0074% | — | sem_zona |
| 2026-12-03 05:06 | XRP-USDT-SWAP | 0.89900 | 0.90420/0.89120 | 0.89900 | res 0.94320 (ha 11 candles) | 0.00946 | -0.0088% | B/compra@0.90830 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-03 05:06 | DOGE-USDT-SWAP | 0.05562 | 0.05622/0.05534 | 0.05562 | — | 0.00065 | 0.0012% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 05:06 | ARB-USDT-SWAP | 0.11533 | 0.11609/0.11416 | 0.11533 | — | 0.00198 | 0.0053% | B/venda@0.11639 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 05:06 | WLD-USDT-SWAP | 0.23020 | 0.23380/0.22840 | 0.23020 | res 0.24560 (ha 3 candles) | 0.00431 | -0.0261% | — | invalidado_setup_B |
| 2026-12-03 05:06 | SUI-USDT-SWAP | 0.63150 | 0.63670/0.62480 | 0.63150 | res 0.66770 (ha 3 candles) | 0.00978 | -0.0000% | — | invalidado_setup_B |
| 2026-12-03 05:06 | UNI-USDT-SWAP | 4.4880 | 4.5470/4.4440 | 4.4880 | — | 0.08529 | 0.0008% | — | invalidado_setup_B |
| 2026-12-03 05:06 | LINK-USDT-SWAP | 8.5680 | 8.6730/8.5450 | 8.5680 | — | 0.10043 | 0.0100% | B/venda@8.7080 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-03 06:06 | BTC-USDT-SWAP | 55873.2 | 56440.0/55866.1 | 56136.4 | sup 58750.0 (ha 9 candles) | 698.52 | 0.0002% | — | sem_zona |
| 2026-12-03 06:06 | ETH-USDT-SWAP | 1568.9 | 1585.4/1566.6 | 1577.0 | — | 21.75 | 0.0002% | — | sem_zona |
| 2026-12-03 06:06 | SOL-USDT-SWAP | 66.90 | 67.34/66.68 | 67.03 | res 72.86 (ha 12 candles) | 1.0029 | -0.0074% | — | sem_zona |
| 2026-12-03 06:06 | XRP-USDT-SWAP | 0.89960 | 0.90580/0.89820 | 0.89900 | res 0.94320 (ha 12 candles) | 0.00963 | -0.0034% | B/compra@0.90830 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-03 06:06 | DOGE-USDT-SWAP | 0.05593 | 0.05619/0.05554 | 0.05562 | — | 0.00067 | 0.0012% | B/venda@0.05567 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 06:06 | ARB-USDT-SWAP | 0.11588 | 0.11660/0.11490 | 0.11533 | — | 0.00204 | 0.0075% | B/venda@0.11639 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-03 06:06 | WLD-USDT-SWAP | 0.23300 | 0.23430/0.22960 | 0.23020 | res 0.24560 (ha 4 candles) | 0.00441 | -0.0229% | B/compra@0.23490 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 06:06 | SUI-USDT-SWAP | 0.63560 | 0.63960/0.63050 | 0.63150 | res 0.66770 (ha 4 candles) | 0.01004 | -0.0006% | B/compra@0.63530 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 06:06 | UNI-USDT-SWAP | 4.5050 | 4.5220/4.4690 | 4.4880 | — | 0.08564 | 0.0010% | B/compra@4.5050 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 06:06 | LINK-USDT-SWAP | 8.5540 | 8.6160/8.5460 | 8.5680 | — | 0.10193 | 0.0100% | B/venda@8.7080 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-03 07:06 | BTC-USDT-SWAP | 52994.9 | 55982.9/52037.2 | 56136.4 | sup 58750.0 (ha 10 candles) | 947.92 | -0.0019% | — | sem_zona |
| 2026-12-03 07:06 | ETH-USDT-SWAP | 1530.1 | 1572.5/1503.2 | 1577.0 | — | 25.63 | 0.0009% | B/compra@1536.3 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 07:06 | SOL-USDT-SWAP | 65.32 | 67.06/64.17 | 67.03 | res 72.86 (ha 13 candles) | 1.1486 | -0.0073% | B/compra@65.78 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 07:06 | XRP-USDT-SWAP | 0.87920 | 0.90000/0.86980 | 0.89900 | res 0.94320 (ha 13 candles) | 0.01114 | 0.0000% | B/compra@0.90830 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-03 07:06 | DOGE-USDT-SWAP | 0.05421 | 0.05597/0.05347 | 0.05562 | — | 0.00082 | 0.0028% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 07:06 | ARB-USDT-SWAP | 0.11242 | 0.11630/0.11032 | 0.11533 | — | 0.00235 | 0.0082% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 07:06 | WLD-USDT-SWAP | 0.22540 | 0.23400/0.22090 | 0.23020 | res 0.24560 (ha 5 candles) | 0.00517 | -0.0202% | — | invalidado_setup_B |
| 2026-12-03 07:06 | SUI-USDT-SWAP | 0.61600 | 0.63620/0.60460 | 0.63150 | res 0.66770 (ha 5 candles) | 0.01185 | -0.0020% | — | invalidado_setup_B |
| 2026-12-03 07:06 | UNI-USDT-SWAP | 4.3670 | 4.5100/4.2810 | 4.4880 | — | 0.09779 | 0.0006% | — | invalidado_setup_B |
| 2026-12-03 07:06 | LINK-USDT-SWAP | 8.3150 | 8.5640/8.1760 | 8.5680 | — | 0.12271 | 0.0099% | B/venda@8.7080 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-03 08:06 | BTC-USDT-SWAP | 52893.8 | 54000.0/52764.1 | 56136.4 | sup 58750.0 (ha 11 candles) | 1020.3 | -0.0018% | — | sem_zona |
| 2026-12-03 08:06 | ETH-USDT-SWAP | 1521.1 | 1545.0/1518.4 | 1577.0 | — | 26.98 | 0.0009% | — | invalidado_setup_B |
| 2026-12-03 08:06 | SOL-USDT-SWAP | 64.52 | 65.99/64.48 | 67.03 | res 72.86 (ha 14 candles) | 1.2236 | -0.0098% | — | invalidado_setup_B |
| 2026-12-03 08:06 | XRP-USDT-SWAP | 0.87790 | 0.89350/0.87680 | 0.89900 | res 0.94320 (ha 14 candles) | 0.01204 | 0.0020% | B/compra@0.90830 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-03 08:06 | DOGE-USDT-SWAP | 0.05414 | 0.05465/0.05405 | 0.05562 | — | 0.00083 | 0.0029% | B/compra@0.05432 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 08:06 | ARB-USDT-SWAP | 0.11090 | 0.11380/0.11067 | 0.11533 | — | 0.00248 | 0.0080% | B/compra@0.11198 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 08:06 | WLD-USDT-SWAP | 0.22540 | 0.22790/0.22460 | 0.23020 | res 0.24560 (ha 6 candles) | 0.00511 | -0.0215% | B/compra@0.22170 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 08:06 | SUI-USDT-SWAP | 0.61280 | 0.62380/0.61270 | 0.63150 | res 0.66770 (ha 6 candles) | 0.01210 | -0.0035% | B/compra@0.61360 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 08:06 | UNI-USDT-SWAP | 4.3790 | 4.4340/4.3510 | 4.4880 | — | 0.10057 | 0.0008% | B/compra@4.3610 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 08:06 | LINK-USDT-SWAP | 8.3510 | 8.4290/8.2920 | 8.5680 | — | 0.12786 | 0.0064% | B/venda@8.7080 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-03 09:06 | BTC-USDT-SWAP | 52493.4 | 53187.7/52416.0 | 52493.4 | sup 58750.0 (ha 12 candles) | 1025.0 | -0.0013% | — | sem_zona |
| 2026-12-03 09:06 | ETH-USDT-SWAP | 1521.2 | 1531.8/1513.2 | 1521.2 | — | 26.45 | 0.0000% | — | sem_zona |
| 2026-12-03 09:06 | SOL-USDT-SWAP | 64.15 | 64.76/64.03 | 64.15 | res 72.86 (ha 15 candles) | 1.1829 | -0.0094% | B/compra@64.79 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 09:06 | XRP-USDT-SWAP | 0.86990 | 0.87940/0.86910 | 0.86990 | res 0.94320 (ha 15 candles) | 0.01187 | 0.0044% | B/compra@0.90830 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-03 09:06 | DOGE-USDT-SWAP | 0.05395 | 0.05443/0.05382 | 0.05395 | — | 0.00081 | 0.0050% | — | invalidado_setup_B |
| 2026-12-03 09:06 | ARB-USDT-SWAP | 0.11237 | 0.11313/0.11053 | 0.11237 | — | 0.00252 | 0.0079% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 09:06 | WLD-USDT-SWAP | 0.22630 | 0.22890/0.22410 | 0.22630 | — | 0.00508 | -0.0222% | B/compra@0.22170 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-03 09:06 | SUI-USDT-SWAP | 0.60980 | 0.61640/0.60550 | 0.60980 | res 0.66770 (ha 7 candles) | 0.01212 | -0.0016% | — | invalidado_setup_B |
| 2026-12-03 09:06 | UNI-USDT-SWAP | 4.3850 | 4.4250/4.3530 | 4.3850 | — | 0.09936 | 0.0019% | B/compra@4.3610 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-03 09:06 | LINK-USDT-SWAP | 8.3450 | 8.4070/8.3020 | 8.3450 | — | 0.12757 | 0.0041% | B/venda@8.7080 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-03 10:06 | BTC-USDT-SWAP | 51410.0 | 52569.4/50810.2 | 52493.4 | sup 58750.0 (ha 13 candles) | 1130.0 | 0.0009% | — | sem_zona |
| 2026-12-03 10:06 | ETH-USDT-SWAP | 1509.2 | 1523.2/1478.0 | 1521.2 | — | 29.14 | -0.0006% | — | sem_zona |
| 2026-12-03 10:06 | SOL-USDT-SWAP | 63.34 | 64.21/62.27 | 64.15 | res 72.86 (ha 16 candles) | 1.2871 | -0.0105% | B/compra@64.79 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-03 10:06 | XRP-USDT-SWAP | 0.85760 | 0.87120/0.85060 | 0.86990 | res 0.94320 (ha 16 candles) | 0.01306 | 0.0081% | B/compra@0.90830 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-03 10:06 | DOGE-USDT-SWAP | 0.05347 | 0.05399/0.05256 | 0.05395 | — | 0.00089 | 0.0045% | B/compra@0.05373 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 10:06 | ARB-USDT-SWAP | 0.10981 | 0.11239/0.10798 | 0.11237 | — | 0.00278 | 0.0089% | B/compra@0.10986 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 10:06 | WLD-USDT-SWAP | 0.22340 | 0.22660/0.21560 | 0.22630 | — | 0.00571 | -0.0260% | B/compra@0.22170 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-03 10:06 | SUI-USDT-SWAP | 0.60100 | 0.61040/0.59040 | 0.60980 | res 0.66770 (ha 8 candles) | 0.01326 | 0.0001% | — | sem_zona |
| 2026-12-03 10:06 | UNI-USDT-SWAP | 4.3240 | 4.3880/4.2250 | 4.3850 | — | 0.10736 | 0.0026% | — | invalidado_setup_B |
| 2026-12-03 10:06 | LINK-USDT-SWAP | 8.3350 | 8.3610/8.1420 | 8.3450 | — | 0.13964 | 0.0074% | B/venda@8.7080 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-03 11:06 | BTC-USDT-SWAP | 52451.1 | 52787.4/51342.9 | 52493.4 | sup 58750.0 (ha 14 candles) | 1200.3 | 0.0020% | A/venda@58750.0 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-03 11:06 | ETH-USDT-SWAP | 1547.8 | 1556.4/1508.0 | 1521.2 | — | 31.05 | -0.0025% | — | sem_zona |
| 2026-12-03 11:06 | SOL-USDT-SWAP | 65.29 | 65.50/63.28 | 64.15 | res 72.86 (ha 17 candles) | 1.3729 | -0.0128% | — | confirmado_calibracao_setup_B |
| 2026-12-03 11:06 | XRP-USDT-SWAP | 0.86600 | 0.87100/0.85630 | 0.86990 | res 0.94320 (ha 17 candles) | 0.01336 | 0.0093% | B/compra@0.90830 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-03 11:06 | DOGE-USDT-SWAP | 0.05439 | 0.05476/0.05343 | 0.05395 | — | 0.00093 | 0.0045% | — | confirmado_calibracao_setup_B |
| 2026-12-03 11:06 | ARB-USDT-SWAP | 0.11342 | 0.11444/0.10974 | 0.11237 | — | 0.00294 | 0.0093% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 11:06 | WLD-USDT-SWAP | 0.22860 | 0.23170/0.22330 | 0.22630 | — | 0.00599 | -0.0300% | B/compra@0.22170 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-03 11:06 | SUI-USDT-SWAP | 0.61850 | 0.62190/0.60070 | 0.60980 | res 0.66770 (ha 9 candles) | 0.01384 | 0.0023% | — | sem_zona |
| 2026-12-03 11:06 | UNI-USDT-SWAP | 4.4300 | 4.4790/4.3230 | 4.3850 | — | 0.11193 | 0.0011% | B/compra@4.5050 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 11:06 | LINK-USDT-SWAP | 8.4530 | 8.5200/8.3300 | 8.3450 | — | 0.14350 | 0.0100% | B/venda@8.7080 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-03 12:06 | BTC-USDT-SWAP | 52783.3 | 53764.3/52169.6 | 52493.4 | sup 58750.0 (ha 15 candles) | 1288.5 | 0.0015% | A/venda@58750.0 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-03 12:06 | ETH-USDT-SWAP | 1569.1 | 1587.7/1546.7 | 1521.2 | — | 33.03 | -0.0032% | — | sem_zona |
| 2026-12-03 12:06 | SOL-USDT-SWAP | 66.19 | 67.13/65.27 | 64.15 | res 72.86 (ha 18 candles) | 1.4621 | -0.0120% | B/compra@65.78 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 12:06 | XRP-USDT-SWAP | 0.87940 | 0.89260/0.86570 | 0.86990 | res 0.94320 (ha 18 candles) | 0.01487 | 0.0097% | — | zona_expirada_setup_B |
| 2026-12-03 12:06 | DOGE-USDT-SWAP | 0.05587 | 0.05651/0.05437 | 0.05395 | — | 0.00106 | 0.0020% | B/venda@0.05597 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 12:06 | ARB-USDT-SWAP | 0.11827 | 0.12211/0.11338 | 0.11237 | — | 0.00343 | 0.0095% | B/venda@0.11920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 12:06 | WLD-USDT-SWAP | 0.23680 | 0.24290/0.22850 | 0.22630 | — | 0.00676 | -0.0318% | B/compra@0.22170 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-03 12:06 | SUI-USDT-SWAP | 0.63800 | 0.64520/0.61810 | 0.60980 | res 0.66770 (ha 10 candles) | 0.01534 | 0.0050% | B/compra@0.63860 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 12:06 | UNI-USDT-SWAP | 4.5420 | 4.6310/4.4270 | 4.3850 | — | 0.12179 | 0.0023% | B/compra@4.5050 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-03 12:06 | LINK-USDT-SWAP | 8.5600 | 8.7090/8.4510 | 8.3450 | — | 0.15779 | 0.0100% | B/venda@8.7080 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-03 13:06 | BTC-USDT-SWAP | 54644.3 | 54753.0/52461.3 | 54644.3 | sup 50810.2 (ha 3 candles) | 1415.9 | 0.0001% | A/venda@58750.0 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-03 13:06 | ETH-USDT-SWAP | 1610.2 | 1613.6/1563.3 | 1610.2 | — | 35.59 | -0.0042% | B/compra@1616.8 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 13:06 | SOL-USDT-SWAP | 68.09 | 68.29/65.74 | 68.09 | res 72.86 (ha 19 candles) | 1.5914 | -0.0137% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 13:06 | XRP-USDT-SWAP | 0.88950 | 0.89390/0.87270 | 0.88950 | res 0.94320 (ha 19 candles) | 0.01585 | 0.0077% | B/compra@0.88840 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 13:06 | DOGE-USDT-SWAP | 0.05666 | 0.05678/0.05539 | 0.05666 | — | 0.00112 | -0.0001% | — | invalidado_setup_B |
| 2026-12-03 13:06 | ARB-USDT-SWAP | 0.12112 | 0.12190/0.11759 | 0.12112 | — | 0.00364 | 0.0100% | — | invalidado_setup_B |
| 2026-12-03 13:06 | WLD-USDT-SWAP | 0.23870 | 0.24100/0.23470 | 0.23870 | — | 0.00697 | -0.0279% | B/compra@0.22170 (1t/3c) | zona_mapeada_setup_B |
| 2026-12-03 13:06 | SUI-USDT-SWAP | 0.65390 | 0.65610/0.63190 | 0.65390 | res 0.66770 (ha 11 candles) | 0.01651 | 0.0047% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 13:06 | UNI-USDT-SWAP | 4.6440 | 4.6690/4.5110 | 4.6440 | — | 0.12800 | -0.0018% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 13:06 | LINK-USDT-SWAP | 8.7580 | 8.7750/8.5230 | 8.7580 | — | 0.16971 | 0.0100% | — | invalidado_setup_B |
| 2026-12-03 14:06 | BTC-USDT-SWAP | 54039.6 | 55029.5/53982.9 | 54644.3 | sup 50810.2 (ha 4 candles) | 1465.1 | 0.0015% | A/venda@58750.0 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-03 14:06 | ETH-USDT-SWAP | 1613.2 | 1624.5/1607.0 | 1610.2 | — | 35.97 | -0.0048% | B/compra@1616.8 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-03 14:06 | SOL-USDT-SWAP | 68.44 | 69.05/67.93 | 68.09 | res 72.86 (ha 20 candles) | 1.6371 | -0.0143% | B/compra@69.07 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 14:06 | XRP-USDT-SWAP | 0.87640 | 0.89530/0.87600 | 0.88950 | res 0.94320 (ha 20 candles) | 0.01679 | 0.0056% | — | invalidado_setup_B |
| 2026-12-03 14:06 | DOGE-USDT-SWAP | 0.05599 | 0.05717/0.05596 | 0.05666 | — | 0.00118 | -0.0011% | B/venda@0.05567 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 14:06 | ARB-USDT-SWAP | 0.11770 | 0.12271/0.11755 | 0.12112 | — | 0.00393 | 0.0084% | B/venda@0.11639 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 14:06 | WLD-USDT-SWAP | 0.23450 | 0.24120/0.23430 | 0.23870 | — | 0.00729 | -0.0296% | B/compra@0.22170 (1t/4c) | zona_mapeada_setup_B |
| 2026-12-03 14:06 | SUI-USDT-SWAP | 0.64390 | 0.65890/0.64360 | 0.65390 | res 0.66770 (ha 12 candles) | 0.01732 | 0.0043% | B/compra@0.65310 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 14:06 | UNI-USDT-SWAP | 4.5440 | 4.6930/4.5410 | 4.6440 | — | 0.13457 | -0.0069% | B/compra@4.6190 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 14:06 | LINK-USDT-SWAP | 8.6350 | 8.8200/8.6300 | 8.7580 | — | 0.17864 | 0.0100% | B/compra@8.7100 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 15:06 | BTC-USDT-SWAP | 52794.1 | 54217.9/52777.7 | 54644.3 | sup 50810.2 (ha 5 candles) | 1553.9 | 0.0056% | A/venda@58750.0 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-03 15:06 | ETH-USDT-SWAP | 1597.3 | 1616.6/1596.7 | 1610.2 | — | 36.86 | -0.0042% | — | invalidado_setup_B |
| 2026-12-03 15:06 | SOL-USDT-SWAP | 67.66 | 68.63/67.63 | 68.09 | res 72.86 (ha 21 candles) | 1.6771 | -0.0106% | B/compra@69.07 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-03 15:06 | XRP-USDT-SWAP | 0.86000 | 0.87770/0.85960 | 0.88950 | res 0.94320 (ha 21 candles) | 0.01771 | 0.0041% | B/compra@0.85930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 15:06 | DOGE-USDT-SWAP | 0.05566 | 0.05611/0.05543 | 0.05666 | — | 0.00121 | -0.0030% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 15:06 | ARB-USDT-SWAP | 0.11747 | 0.11902/0.11694 | 0.12112 | — | 0.00395 | 0.0100% | — | invalidado_setup_B |
| 2026-12-03 15:06 | WLD-USDT-SWAP | 0.23400 | 0.23670/0.23310 | 0.23870 | — | 0.00736 | -0.0285% | B/compra@0.22170 (1t/5c) | zona_mapeada_setup_B |
| 2026-12-03 15:06 | SUI-USDT-SWAP | 0.63610 | 0.64510/0.63590 | 0.65390 | res 0.66770 (ha 13 candles) | 0.01764 | 0.0066% | B/compra@0.65310 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-03 15:06 | UNI-USDT-SWAP | 4.4810 | 4.5490/4.4770 | 4.6440 | — | 0.13643 | -0.0106% | B/compra@4.6190 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-03 15:06 | LINK-USDT-SWAP | 8.5700 | 8.6500/8.5650 | 8.7580 | — | 0.18186 | 0.0100% | B/compra@8.7100 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-03 16:06 | BTC-USDT-SWAP | 51834.0 | 52850.0/51450.3 | 54644.3 | sup 50810.2 (ha 6 candles) | 1596.5 | 0.0087% | A/venda@58750.0 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-03 16:06 | ETH-USDT-SWAP | 1577.8 | 1599.5/1565.7 | 1610.2 | — | 37.81 | -0.0021% | B/compra@1601.3 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 16:06 | SOL-USDT-SWAP | 67.12 | 67.92/66.28 | 68.09 | res 72.86 (ha 22 candles) | 1.7321 | -0.0057% | B/compra@69.07 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-03 16:06 | XRP-USDT-SWAP | 0.84470 | 0.86020/0.83650 | 0.88950 | res 0.94320 (ha 22 candles) | 0.01867 | 0.0027% | — | invalidado_setup_B |
| 2026-12-03 16:06 | DOGE-USDT-SWAP | 0.05514 | 0.05570/0.05423 | 0.05666 | — | 0.00127 | -0.0012% | B/compra@0.05528 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 16:06 | ARB-USDT-SWAP | 0.11652 | 0.11787/0.11421 | 0.12112 | — | 0.00407 | 0.0100% | B/venda@0.11920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 16:06 | WLD-USDT-SWAP | 0.23180 | 0.23420/0.22750 | 0.23870 | — | 0.00753 | -0.0282% | B/compra@0.22170 (1t/6c) | zona_mapeada_setup_B |
| 2026-12-03 16:06 | SUI-USDT-SWAP | 0.63510 | 0.63640/0.61970 | 0.65390 | res 0.66770 (ha 14 candles) | 0.01812 | 0.0057% | B/compra@0.65310 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-03 16:06 | UNI-USDT-SWAP | 4.4460 | 4.4840/4.3610 | 4.6440 | — | 0.13793 | -0.0140% | B/compra@4.6190 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-03 16:06 | LINK-USDT-SWAP | 8.4860 | 8.5820/8.3980 | 8.7580 | — | 0.18814 | 0.0100% | B/compra@8.7100 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-03 17:06 | BTC-USDT-SWAP | 51336.7 | 52067.4/51183.1 | 51336.7 | sup 50810.2 (ha 7 candles) | 1517.6 | 0.0100% | A/venda@58750.0 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-03 17:06 | ETH-USDT-SWAP | 1569.3 | 1585.8/1563.3 | 1569.3 | — | 34.58 | 0.0001% | B/compra@1601.3 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-03 17:06 | SOL-USDT-SWAP | 66.45 | 67.71/66.20 | 66.45 | res 69.05 (ha 3 candles) | 1.6314 | -0.0010% | B/compra@69.07 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-03 17:06 | XRP-USDT-SWAP | 0.84480 | 0.85060/0.83520 | 0.84480 | res 0.89530 (ha 3 candles) | 0.01810 | 0.0016% | — | sem_zona |
| 2026-12-03 17:06 | DOGE-USDT-SWAP | 0.05460 | 0.05541/0.05446 | 0.05460 | — | 0.00121 | 0.0005% | — | invalidado_setup_B |
| 2026-12-03 17:06 | ARB-USDT-SWAP | 0.11507 | 0.11757/0.11435 | 0.11507 | — | 0.00399 | 0.0089% | B/venda@0.11920 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-03 17:06 | WLD-USDT-SWAP | 0.22760 | 0.23310/0.22620 | 0.22760 | — | 0.00734 | -0.0250% | B/compra@0.22170 (1t/7c) | zona_mapeada_setup_B |
| 2026-12-03 17:06 | SUI-USDT-SWAP | 0.62460 | 0.63770/0.62430 | 0.62460 | res 0.65890 (ha 3 candles) | 0.01702 | 0.0024% | B/compra@0.65310 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-03 17:06 | UNI-USDT-SWAP | 4.3570 | 4.4770/4.3520 | 4.3570 | — | 0.13143 | -0.0195% | B/compra@4.6190 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-03 17:06 | LINK-USDT-SWAP | 8.3920 | 8.5270/8.3710 | 8.3920 | — | 0.18171 | 0.0100% | B/compra@8.7100 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-03 18:06 | BTC-USDT-SWAP | 52525.7 | 53480.6/51134.2 | 51336.7 | sup 50810.2 (ha 8 candles) | 1572.1 | 0.0100% | A/venda@58750.0 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-03 18:06 | ETH-USDT-SWAP | 1614.6 | 1622.8/1565.1 | 1569.3 | — | 35.68 | 0.0036% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 18:06 | SOL-USDT-SWAP | 68.26 | 68.53/66.21 | 66.45 | res 69.05 (ha 4 candles) | 1.6857 | 0.0028% | B/compra@69.07 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-03 18:06 | XRP-USDT-SWAP | 0.85650 | 0.86590/0.84040 | 0.84480 | res 0.89530 (ha 4 candles) | 0.01880 | 0.0006% | — | sem_zona |
| 2026-12-03 18:06 | DOGE-USDT-SWAP | 0.05581 | 0.05609/0.05437 | 0.05460 | — | 0.00125 | 0.0006% | B/compra@0.05615 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 18:06 | ARB-USDT-SWAP | 0.11800 | 0.11897/0.11441 | 0.11507 | — | 0.00401 | 0.0071% | B/venda@0.11920 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-03 18:06 | WLD-USDT-SWAP | 0.23290 | 0.23410/0.22600 | 0.22760 | — | 0.00740 | -0.0204% | — | zona_expirada_setup_B |
| 2026-12-03 18:06 | SUI-USDT-SWAP | 0.64330 | 0.64850/0.62150 | 0.62460 | res 0.65890 (ha 4 candles) | 0.01776 | 0.0016% | B/compra@0.65310 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-03 18:06 | UNI-USDT-SWAP | 4.4400 | 4.4800/4.3310 | 4.3570 | — | 0.13157 | -0.0232% | B/compra@4.6190 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-03 18:06 | LINK-USDT-SWAP | 8.5300 | 8.5860/8.3520 | 8.3920 | — | 0.18543 | 0.0100% | B/compra@8.7100 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-03 19:06 | BTC-USDT-SWAP | 53721.5 | 54554.8/51979.1 | 51336.7 | sup 50810.2 (ha 9 candles) | 1665.0 | 0.0100% | — | zona_expirada_setup_A |
| 2026-12-03 19:06 | ETH-USDT-SWAP | 1636.9 | 1664.6/1602.9 | 1569.3 | — | 37.95 | 0.0066% | B/compra@1647.8 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 19:06 | SOL-USDT-SWAP | 69.37 | 70.08/67.91 | 66.45 | res 69.05 (ha 5 candles) | 1.7229 | 0.0071% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 19:06 | XRP-USDT-SWAP | 0.86650 | 0.88060/0.85050 | 0.84480 | res 0.89530 (ha 5 candles) | 0.02002 | 0.0018% | — | sem_zona |
| 2026-12-03 19:06 | DOGE-USDT-SWAP | 0.05676 | 0.05770/0.05553 | 0.05460 | — | 0.00135 | 0.0035% | B/compra@0.05615 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-03 19:06 | ARB-USDT-SWAP | 0.12074 | 0.12294/0.11754 | 0.11507 | — | 0.00426 | 0.0065% | — | invalidado_setup_B |
| 2026-12-03 19:06 | WLD-USDT-SWAP | 0.23630 | 0.24140/0.23120 | 0.22760 | — | 0.00774 | -0.0210% | B/venda@0.24120 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 19:06 | SUI-USDT-SWAP | 0.65560 | 0.66510/0.63900 | 0.62460 | res 0.65890 (ha 5 candles) | 0.01878 | 0.0007% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 19:06 | UNI-USDT-SWAP | 4.5340 | 4.5970/4.3960 | 4.3570 | — | 0.13857 | -0.0215% | — | invalidado_setup_B |
| 2026-12-03 19:06 | LINK-USDT-SWAP | 8.6590 | 8.7930/8.4780 | 8.3920 | — | 0.19879 | 0.0100% | — | invalidado_setup_B |
| 2026-12-03 20:06 | BTC-USDT-SWAP | 53689.1 | 54325.0/53468.1 | 51336.7 | sup 50810.2 (ha 10 candles) | 1685.2 | 0.0075% | — | sem_zona |
| 2026-12-03 20:06 | ETH-USDT-SWAP | 1632.6 | 1650.9/1629.5 | 1569.3 | — | 38.13 | 0.0077% | — | invalidado_setup_B |
| 2026-12-03 20:06 | SOL-USDT-SWAP | 69.83 | 70.87/69.38 | 66.45 | res 69.05 (ha 6 candles) | 1.7829 | 0.0099% | B/compra@70.08 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 20:06 | XRP-USDT-SWAP | 0.86510 | 0.87410/0.86380 | 0.84480 | res 0.89530 (ha 6 candles) | 0.02021 | 0.0038% | — | sem_zona |
| 2026-12-03 20:06 | DOGE-USDT-SWAP | 0.05712 | 0.05747/0.05675 | 0.05460 | — | 0.00135 | 0.0071% | B/compra@0.05615 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-03 20:06 | ARB-USDT-SWAP | 0.12135 | 0.12232/0.12053 | 0.11507 | — | 0.00427 | 0.0063% | B/venda@0.12146 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 20:06 | WLD-USDT-SWAP | 0.23840 | 0.24030/0.23620 | 0.22760 | — | 0.00770 | -0.0179% | B/venda@0.24120 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-03 20:06 | SUI-USDT-SWAP | 0.65800 | 0.66420/0.65320 | 0.62460 | res 0.65890 (ha 6 candles) | 0.01891 | 0.0041% | B/compra@0.65970 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 20:06 | UNI-USDT-SWAP | 4.5680 | 4.6140/4.5330 | 4.3570 | — | 0.14057 | -0.0165% | B/compra@4.5380 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 20:06 | LINK-USDT-SWAP | 8.7140 | 8.7530/8.6570 | 8.3920 | — | 0.20064 | 0.0065% | B/compra@8.8480 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 21:06 | BTC-USDT-SWAP | 52827.3 | 53803.3/52681.0 | 52827.3 | sup 51134.2 (ha 3 candles) | 1483.6 | 0.0063% | — | sem_zona |
| 2026-12-03 21:06 | ETH-USDT-SWAP | 1613.8 | 1633.0/1612.1 | 1613.8 | — | 34.67 | 0.0083% | B/compra@1616.8 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 21:06 | SOL-USDT-SWAP | 68.74 | 69.83/68.67 | 68.74 | res 69.05 (ha 7 candles) | 1.6593 | 0.0100% | — | invalidado_setup_B |
| 2026-12-03 21:06 | XRP-USDT-SWAP | 0.85030 | 0.86500/0.84950 | 0.85030 | res 0.89530 (ha 7 candles) | 0.01917 | 0.0049% | — | sem_zona |
| 2026-12-03 21:06 | DOGE-USDT-SWAP | 0.05639 | 0.05711/0.05623 | 0.05639 | — | 0.00124 | 0.0100% | B/compra@0.05615 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-03 21:06 | ARB-USDT-SWAP | 0.11965 | 0.12147/0.11902 | 0.11965 | — | 0.00401 | 0.0078% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 21:06 | WLD-USDT-SWAP | 0.23510 | 0.23840/0.23400 | 0.23510 | — | 0.00708 | -0.0159% | B/venda@0.24120 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-03 21:06 | SUI-USDT-SWAP | 0.65000 | 0.65790/0.64690 | 0.65000 | res 0.65890 (ha 7 candles) | 0.01745 | 0.0086% | — | invalidado_setup_B |
| 2026-12-03 21:06 | UNI-USDT-SWAP | 4.5280 | 4.5920/4.5090 | 4.5280 | — | 0.13014 | -0.0105% | B/compra@4.5380 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-03 21:06 | LINK-USDT-SWAP | 8.5930 | 8.7140/8.5780 | 8.5930 | — | 0.18264 | 0.0075% | B/compra@8.8480 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-03 22:06 | BTC-USDT-SWAP | 52863.4 | 53488.0/52561.3 | 52827.3 | sup 51134.2 (ha 4 candles) | 1461.5 | 0.0070% | — | sem_zona |
| 2026-12-03 22:06 | ETH-USDT-SWAP | 1610.9 | 1627.0/1607.3 | 1613.8 | — | 34.18 | 0.0100% | B/compra@1616.8 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-03 22:06 | SOL-USDT-SWAP | 69.22 | 69.63/68.73 | 68.74 | res 69.05 (ha 8 candles) | 1.6157 | 0.0100% | A/compra@69.05 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-03 22:06 | XRP-USDT-SWAP | 0.86330 | 0.86410/0.84840 | 0.85030 | res 0.88060 (ha 3 candles) | 0.01910 | 0.0067% | — | sem_zona |
| 2026-12-03 22:06 | DOGE-USDT-SWAP | 0.05708 | 0.05731/0.05639 | 0.05639 | — | 0.00126 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 22:06 | ARB-USDT-SWAP | 0.12117 | 0.12214/0.11929 | 0.11965 | — | 0.00399 | 0.0100% | B/venda@0.11920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 22:06 | WLD-USDT-SWAP | 0.23550 | 0.23760/0.23470 | 0.23510 | — | 0.00705 | -0.0141% | B/venda@0.24120 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-03 22:06 | SUI-USDT-SWAP | 0.65620 | 0.65940/0.65010 | 0.65000 | res 0.66510 (ha 3 candles) | 0.01733 | 0.0100% | B/compra@0.65310 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 22:06 | UNI-USDT-SWAP | 4.5360 | 4.5930/4.5090 | 4.5280 | — | 0.13021 | -0.0053% | B/compra@4.5380 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-03 22:06 | LINK-USDT-SWAP | 8.6600 | 8.7090/8.5940 | 8.5930 | — | 0.18114 | 0.0079% | B/compra@8.8480 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-03 23:06 | BTC-USDT-SWAP | 52521.6 | 53610.0/52290.8 | 52827.3 | sup 51134.2 (ha 5 candles) | 1500.6 | 0.0079% | — | sem_zona |
| 2026-12-03 23:06 | ETH-USDT-SWAP | 1600.9 | 1624.6/1594.5 | 1613.8 | — | 35.00 | 0.0100% | — | invalidado_setup_B |
| 2026-12-03 23:06 | SOL-USDT-SWAP | 68.62 | 69.87/68.49 | 68.74 | res 70.87 (ha 3 candles) | 1.6621 | 0.0100% | — | invalidado_setup_A |
| 2026-12-03 23:06 | XRP-USDT-SWAP | 0.85530 | 0.87270/0.85500 | 0.85030 | res 0.88060 (ha 4 candles) | 0.01963 | 0.0076% | — | sem_zona |
| 2026-12-03 23:06 | DOGE-USDT-SWAP | 0.05691 | 0.05758/0.05650 | 0.05639 | — | 0.00129 | 0.0100% | B/venda@0.05597 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 23:06 | ARB-USDT-SWAP | 0.12058 | 0.12232/0.11928 | 0.11965 | — | 0.00403 | 0.0100% | — | invalidado_setup_B |
| 2026-12-03 23:06 | WLD-USDT-SWAP | 0.23620 | 0.23860/0.23320 | 0.23510 | — | 0.00709 | -0.0136% | B/venda@0.24120 (1t/3c) | zona_mapeada_setup_B |
| 2026-12-03 23:06 | SUI-USDT-SWAP | 0.65820 | 0.66470/0.65180 | 0.65000 | res 0.66510 (ha 4 candles) | 0.01747 | 0.0100% | B/compra@0.65310 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-03 23:06 | UNI-USDT-SWAP | 4.5310 | 4.6000/4.4880 | 4.5280 | — | 0.13307 | 0.0006% | — | zona_expirada_setup_B |
| 2026-12-03 23:06 | LINK-USDT-SWAP | 8.6450 | 8.7370/8.6020 | 8.5930 | — | 0.18329 | 0.0087% | B/compra@8.8480 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-04 00:06 | BTC-USDT-SWAP | 51987.2 | 52679.6/51733.5 | 52827.3 | sup 51134.2 (ha 6 candles) | 1442.5 | 0.0090% | — | sem_zona |
| 2026-12-04 00:06 | ETH-USDT-SWAP | 1589.7 | 1608.0/1584.0 | 1613.8 | — | 33.48 | 0.0086% | B/compra@1601.3 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 00:06 | SOL-USDT-SWAP | 68.15 | 68.91/67.91 | 68.74 | res 70.87 (ha 4 candles) | 1.5950 | 0.0100% | — | sem_zona |
| 2026-12-04 00:06 | XRP-USDT-SWAP | 0.84960 | 0.85740/0.84750 | 0.85030 | res 0.88060 (ha 5 candles) | 0.01886 | 0.0077% | B/compra@0.85930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 00:06 | DOGE-USDT-SWAP | 0.05617 | 0.05699/0.05606 | 0.05639 | — | 0.00126 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-04 00:06 | ARB-USDT-SWAP | 0.11901 | 0.12102/0.11868 | 0.11965 | — | 0.00388 | 0.0100% | B/venda@0.12146 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 00:06 | WLD-USDT-SWAP | 0.23240 | 0.23670/0.23140 | 0.23510 | — | 0.00669 | -0.0126% | B/venda@0.24120 (1t/4c) | zona_mapeada_setup_B |
| 2026-12-04 00:06 | SUI-USDT-SWAP | 0.64920 | 0.66080/0.64660 | 0.65000 | res 0.66510 (ha 5 candles) | 0.01706 | 0.0100% | B/compra@0.65310 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-04 00:06 | UNI-USDT-SWAP | 4.4630 | 4.5460/4.4400 | 4.5280 | — | 0.12900 | 0.0058% | B/compra@4.5050 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 00:06 | LINK-USDT-SWAP | 8.5710 | 8.6740/8.5460 | 8.5930 | — | 0.17679 | 0.0100% | B/compra@8.8480 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-04 01:05 | BTC-USDT-SWAP | 52029.6 | 52657.8/51987.1 | 52029.6 | sup 51134.2 (ha 7 candles) | 1387.2 | 0.0088% | — | sem_zona |
| 2026-12-04 01:06 | ETH-USDT-SWAP | 1588.8 | 1603.8/1588.2 | 1588.8 | sup 1563.3 (ha 8 candles) | 31.15 | 0.0063% | — | invalidado_setup_B |
| 2026-12-04 01:06 | SOL-USDT-SWAP | 68.06 | 69.02/68.04 | 68.06 | — | 1.5064 | 0.0100% | — | sem_zona |
| 2026-12-04 01:06 | XRP-USDT-SWAP | 0.85000 | 0.86050/0.84900 | 0.85000 | res 0.88060 (ha 6 candles) | 0.01864 | 0.0075% | — | invalidado_setup_B |
| 2026-12-04 01:06 | DOGE-USDT-SWAP | 0.05610 | 0.05664/0.05597 | 0.05610 | sup 0.05423 (ha 9 candles) | 0.00121 | 0.0100% | — | sem_zona |
| 2026-12-04 01:06 | ARB-USDT-SWAP | 0.11858 | 0.12063/0.11835 | 0.11858 | sup 0.11421 (ha 9 candles) | 0.00370 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-04 01:06 | WLD-USDT-SWAP | 0.23190 | 0.23510/0.23170 | 0.23190 | sup 0.22600 (ha 7 candles) | 0.00633 | -0.0144% | B/venda@0.24120 (1t/5c) | zona_mapeada_setup_B |
| 2026-12-04 01:06 | SUI-USDT-SWAP | 0.64700 | 0.65640/0.64690 | 0.64700 | — | 0.01622 | 0.0100% | — | invalidado_setup_B |
| 2026-12-04 01:06 | UNI-USDT-SWAP | 4.4190 | 4.5060/4.4170 | 4.4190 | sup 4.3310 (ha 7 candles) | 0.12421 | 0.0092% | — | invalidado_setup_B |
| 2026-12-04 01:06 | LINK-USDT-SWAP | 8.5450 | 8.6450/8.5410 | 8.5450 | — | 0.17064 | 0.0100% | B/compra@8.8480 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-04 02:05 | BTC-USDT-SWAP | 51641.9 | 52189.9/51623.0 | 52029.6 | sup 51134.2 (ha 8 candles) | 1313.8 | 0.0100% | — | sem_zona |
| 2026-12-04 02:06 | ETH-USDT-SWAP | 1573.8 | 1592.9/1573.0 | 1588.8 | sup 1563.3 (ha 9 candles) | 29.64 | 0.0068% | — | sem_zona |
| 2026-12-04 02:06 | SOL-USDT-SWAP | 67.40 | 68.18/67.39 | 68.06 | — | 1.4300 | 0.0100% | — | sem_zona |
| 2026-12-04 02:06 | XRP-USDT-SWAP | 0.84090 | 0.85060/0.84060 | 0.85000 | res 0.88060 (ha 7 candles) | 0.01743 | 0.0067% | — | sem_zona |
| 2026-12-04 02:06 | DOGE-USDT-SWAP | 0.05559 | 0.05619/0.05557 | 0.05610 | sup 0.05423 (ha 10 candles) | 0.00110 | 0.0100% | B/venda@0.05567 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 02:06 | ARB-USDT-SWAP | 0.11808 | 0.11957/0.11802 | 0.11858 | sup 0.11421 (ha 10 candles) | 0.00319 | 0.0100% | B/venda@0.11920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 02:06 | WLD-USDT-SWAP | 0.23000 | 0.23260/0.22990 | 0.23190 | sup 0.22600 (ha 8 candles) | 0.00549 | -0.0117% | B/venda@0.24120 (1t/6c) | zona_mapeada_setup_B |
| 2026-12-04 02:06 | SUI-USDT-SWAP | 0.64260 | 0.64940/0.64260 | 0.64700 | — | 0.01477 | 0.0088% | B/compra@0.63860 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 02:06 | UNI-USDT-SWAP | 4.3630 | 4.4300/4.3620 | 4.4190 | sup 4.3310 (ha 8 candles) | 0.11450 | 0.0100% | — | sem_zona |
| 2026-12-04 02:06 | LINK-USDT-SWAP | 8.5070 | 8.5730/8.5050 | 8.5450 | — | 0.15707 | 0.0100% | B/compra@8.8480 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-04 03:06 | BTC-USDT-SWAP | 51500.0 | 51929.9/51356.1 | 52029.6 | sup 51134.2 (ha 9 candles) | 1191.1 | 0.0087% | — | sem_zona |
| 2026-12-04 03:06 | ETH-USDT-SWAP | 1546.9 | 1579.2/1542.8 | 1588.8 | sup 1563.3 (ha 10 candles) | 28.66 | 0.0066% | A/venda@1563.3 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 03:06 | SOL-USDT-SWAP | 66.81 | 67.58/66.57 | 68.06 | — | 1.3200 | 0.0100% | — | sem_zona |
| 2026-12-04 03:06 | XRP-USDT-SWAP | 0.83350 | 0.84470/0.83060 | 0.85000 | res 0.88060 (ha 8 candles) | 0.01692 | 0.0042% | — | sem_zona |
| 2026-12-04 03:06 | DOGE-USDT-SWAP | 0.05519 | 0.05586/0.05508 | 0.05610 | sup 0.05423 (ha 11 candles) | 0.00106 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-04 03:06 | ARB-USDT-SWAP | 0.11712 | 0.11910/0.11669 | 0.11858 | sup 0.11421 (ha 11 candles) | 0.00306 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-04 03:06 | WLD-USDT-SWAP | 0.22670 | 0.23090/0.22580 | 0.23190 | sup 0.22600 (ha 9 candles) | 0.00541 | -0.0091% | B/venda@0.24120 (1t/7c) | zona_mapeada_setup_B |
| 2026-12-04 03:06 | SUI-USDT-SWAP | 0.63320 | 0.64500/0.63090 | 0.64700 | — | 0.01405 | 0.0041% | — | invalidado_setup_B |
| 2026-12-04 03:06 | UNI-USDT-SWAP | 4.3210 | 4.3870/4.3090 | 4.4190 | sup 4.3310 (ha 9 candles) | 0.10879 | 0.0081% | A/venda@4.3310 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 03:06 | LINK-USDT-SWAP | 8.4560 | 8.5320/8.4280 | 8.5450 | — | 0.14650 | 0.0100% | B/compra@8.8480 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-04 04:06 | BTC-USDT-SWAP | 51448.1 | 52655.0/51235.5 | 52029.6 | sup 51134.2 (ha 10 candles) | 1217.7 | 0.0078% | — | sem_zona |
| 2026-12-04 04:06 | ETH-USDT-SWAP | 1554.7 | 1577.6/1543.1 | 1588.8 | sup 1563.3 (ha 11 candles) | 29.87 | 0.0054% | A/venda@1563.3 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-04 04:06 | SOL-USDT-SWAP | 67.72 | 68.28/66.69 | 68.06 | — | 1.3536 | 0.0100% | B/compra@68.68 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 04:06 | XRP-USDT-SWAP | 0.84440 | 0.85360/0.83070 | 0.85000 | res 0.88060 (ha 9 candles) | 0.01718 | 0.0029% | — | sem_zona |
| 2026-12-04 04:06 | DOGE-USDT-SWAP | 0.05609 | 0.05658/0.05511 | 0.05610 | sup 0.05423 (ha 12 candles) | 0.00108 | 0.0100% | B/venda@0.05597 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 04:06 | ARB-USDT-SWAP | 0.11920 | 0.12040/0.11692 | 0.11858 | sup 0.11421 (ha 12 candles) | 0.00294 | 0.0100% | B/venda@0.12010 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 04:06 | WLD-USDT-SWAP | 0.23060 | 0.23310/0.22630 | 0.23190 | sup 0.22600 (ha 10 candles) | 0.00540 | -0.0088% | — | zona_expirada_setup_B |
| 2026-12-04 04:06 | SUI-USDT-SWAP | 0.64410 | 0.65050/0.63210 | 0.64700 | — | 0.01427 | 0.0008% | B/venda@0.65460 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 04:06 | UNI-USDT-SWAP | 4.3430 | 4.4160/4.3120 | 4.4190 | sup 4.3310 (ha 10 candles) | 0.10536 | 0.0065% | A/venda@4.3310 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-04 04:06 | LINK-USDT-SWAP | 8.5300 | 8.6130/8.4490 | 8.5450 | — | 0.14464 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-04 05:06 | BTC-USDT-SWAP | 50586.0 | 51609.1/50135.7 | 50586.0 | sup 51134.2 (ha 11 candles) | 1220.1 | 0.0032% | A/venda@51134.2 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 05:06 | ETH-USDT-SWAP | 1546.4 | 1563.8/1533.5 | 1546.4 | sup 1563.3 (ha 12 candles) | 30.62 | 0.0017% | A/venda@1563.3 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-04 05:06 | SOL-USDT-SWAP | 66.98 | 68.04/66.56 | 66.98 | — | 1.3879 | 0.0100% | B/compra@68.68 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-04 05:06 | XRP-USDT-SWAP | 0.82980 | 0.84430/0.82270 | 0.82980 | res 0.88060 (ha 10 candles) | 0.01744 | 0.0037% | — | sem_zona |
| 2026-12-04 05:06 | DOGE-USDT-SWAP | 0.05539 | 0.05618/0.05497 | 0.05539 | sup 0.05423 (ha 13 candles) | 0.00111 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-04 05:06 | ARB-USDT-SWAP | 0.11659 | 0.11919/0.11561 | 0.11659 | sup 0.11421 (ha 13 candles) | 0.00304 | 0.0100% | B/venda@0.12010 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-04 05:06 | WLD-USDT-SWAP | 0.22740 | 0.23070/0.22500 | 0.22740 | sup 0.22600 (ha 11 candles) | 0.00555 | -0.0040% | — | sem_zona |
| 2026-12-04 05:06 | SUI-USDT-SWAP | 0.63380 | 0.64660/0.62890 | 0.63380 | — | 0.01488 | -0.0005% | B/venda@0.65460 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-04 05:06 | UNI-USDT-SWAP | 4.2470 | 4.3540/4.2080 | 4.2470 | sup 4.3310 (ha 11 candles) | 0.11064 | 0.0017% | — | descartado_rr_baixo_setup_A |
| 2026-12-04 05:06 | LINK-USDT-SWAP | 8.4630 | 8.5440/8.3940 | 8.4630 | — | 0.14929 | 0.0100% | B/compra@8.4530 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 06:06 | BTC-USDT-SWAP | 51150.2 | 51646.1/50068.0 | 50586.0 | sup 51134.2 (ha 12 candles) | 1232.9 | 0.0040% | A/venda@51134.2 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-04 06:06 | ETH-USDT-SWAP | 1550.2 | 1565.5/1534.2 | 1546.4 | sup 1563.3 (ha 13 candles) | 30.44 | -0.0001% | — | zona_expirada_setup_A |
| 2026-12-04 06:06 | SOL-USDT-SWAP | 66.98 | 67.43/66.06 | 66.98 | — | 1.3686 | 0.0100% | B/compra@68.68 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-04 06:06 | XRP-USDT-SWAP | 0.82480 | 0.83390/0.81830 | 0.82980 | res 0.88060 (ha 11 candles) | 0.01686 | 0.0069% | — | sem_zona |
| 2026-12-04 06:06 | DOGE-USDT-SWAP | 0.05508 | 0.05575/0.05463 | 0.05539 | sup 0.05423 (ha 14 candles) | 0.00109 | 0.0100% | B/venda@0.05567 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 06:06 | ARB-USDT-SWAP | 0.11743 | 0.11831/0.11485 | 0.11659 | sup 0.11421 (ha 14 candles) | 0.00303 | 0.0100% | B/venda@0.12010 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-04 06:06 | WLD-USDT-SWAP | 0.22660 | 0.22870/0.22410 | 0.22740 | sup 0.22600 (ha 12 candles) | 0.00540 | -0.0020% | — | sem_zona |
| 2026-12-04 06:06 | SUI-USDT-SWAP | 0.63230 | 0.63970/0.62480 | 0.63380 | — | 0.01475 | 0.0010% | B/venda@0.65460 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-04 06:06 | UNI-USDT-SWAP | 4.2450 | 4.2760/4.1600 | 4.2470 | sup 4.3310 (ha 12 candles) | 0.11014 | -0.0035% | — | sem_zona |
| 2026-12-04 06:06 | LINK-USDT-SWAP | 8.4320 | 8.5180/8.3630 | 8.4630 | — | 0.14721 | 0.0100% | B/compra@8.4530 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-04 07:06 | BTC-USDT-SWAP | 50476.6 | 51270.0/50388.0 | 50586.0 | sup 51134.2 (ha 13 candles) | 1232.7 | 0.0056% | — | descartado_rr_baixo_setup_A |
| 2026-12-04 07:06 | ETH-USDT-SWAP | 1546.3 | 1553.8/1541.4 | 1546.4 | sup 1563.3 (ha 14 candles) | 29.71 | 0.0011% | — | sem_zona |
| 2026-12-04 07:06 | SOL-USDT-SWAP | 66.57 | 67.20/66.44 | 66.98 | — | 1.3150 | 0.0100% | B/compra@68.68 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-04 07:06 | XRP-USDT-SWAP | 0.81380 | 0.82740/0.81270 | 0.82980 | res 0.88060 (ha 12 candles) | 0.01681 | 0.0086% | — | sem_zona |
| 2026-12-04 07:06 | DOGE-USDT-SWAP | 0.05489 | 0.05532/0.05475 | 0.05539 | sup 0.05423 (ha 15 candles) | 0.00106 | 0.0100% | B/venda@0.05567 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-04 07:06 | ARB-USDT-SWAP | 0.11714 | 0.11884/0.11664 | 0.11659 | sup 0.11421 (ha 15 candles) | 0.00296 | 0.0100% | B/venda@0.12010 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-04 07:06 | WLD-USDT-SWAP | 0.22400 | 0.22800/0.22370 | 0.22740 | sup 0.22600 (ha 13 candles) | 0.00521 | -0.0014% | A/venda@0.22600 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 07:06 | SUI-USDT-SWAP | 0.62880 | 0.63670/0.62810 | 0.63380 | — | 0.01441 | 0.0031% | B/venda@0.65460 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-04 07:06 | UNI-USDT-SWAP | 4.2200 | 4.2650/4.2020 | 4.2470 | sup 4.3310 (ha 13 candles) | 0.10571 | -0.0061% | — | sem_zona |
| 2026-12-04 07:06 | LINK-USDT-SWAP | 8.4280 | 8.4820/8.3940 | 8.4630 | — | 0.14236 | 0.0097% | B/compra@8.4530 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-04 08:06 | BTC-USDT-SWAP | 51237.1 | 51888.0/50350.9 | 50586.0 | sup 51134.2 (ha 14 candles) | 1174.9 | 0.0054% | — | sem_zona |
| 2026-12-04 08:06 | ETH-USDT-SWAP | 1568.4 | 1589.4/1544.5 | 1546.4 | sup 1533.5 (ha 3 candles) | 28.80 | 0.0016% | — | sem_zona |
| 2026-12-04 08:06 | SOL-USDT-SWAP | 67.08 | 68.50/66.49 | 66.98 | — | 1.2929 | 0.0100% | — | invalidado_setup_B |
| 2026-12-04 08:06 | XRP-USDT-SWAP | 0.81380 | 0.82990/0.81090 | 0.82980 | res 0.88060 (ha 13 candles) | 0.01634 | 0.0096% | — | sem_zona |
| 2026-12-04 08:06 | DOGE-USDT-SWAP | 0.05528 | 0.05610/0.05481 | 0.05539 | sup 0.05423 (ha 16 candles) | 0.00103 | 0.0100% | B/venda@0.05567 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-04 08:06 | ARB-USDT-SWAP | 0.11836 | 0.12063/0.11666 | 0.11659 | sup 0.11421 (ha 16 candles) | 0.00292 | 0.0100% | B/venda@0.12010 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-04 08:06 | WLD-USDT-SWAP | 0.22650 | 0.23010/0.22370 | 0.22740 | sup 0.22600 (ha 14 candles) | 0.00509 | -0.0029% | A/venda@0.22600 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-04 08:06 | SUI-USDT-SWAP | 0.63330 | 0.64490/0.62800 | 0.63380 | — | 0.01369 | 0.0029% | B/venda@0.65460 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-04 08:06 | UNI-USDT-SWAP | 4.2550 | 4.3440/4.2160 | 4.2470 | sup 4.3310 (ha 14 candles) | 0.10421 | -0.0083% | — | sem_zona |
| 2026-12-04 08:06 | LINK-USDT-SWAP | 8.4760 | 8.6000/8.4150 | 8.4630 | — | 0.13886 | 0.0063% | — | zona_expirada_setup_B |
| 2026-12-04 09:06 | BTC-USDT-SWAP | 51096.9 | 51415.0/50938.2 | 51096.9 | sup 50068.0 (ha 3 candles) | 1025.0 | 0.0065% | — | sem_zona |
| 2026-12-04 09:06 | ETH-USDT-SWAP | 1566.5 | 1572.5/1561.5 | 1566.5 | sup 1533.5 (ha 4 candles) | 25.18 | 0.0022% | — | sem_zona |
| 2026-12-04 09:06 | SOL-USDT-SWAP | 66.61 | 67.28/66.47 | 66.61 | sup 66.06 (ha 3 candles) | 1.1957 | 0.0100% | — | sem_zona |
| 2026-12-04 09:06 | XRP-USDT-SWAP | 0.81640 | 0.82180/0.81060 | 0.81640 | res 0.88060 (ha 14 candles) | 0.01499 | 0.0091% | — | sem_zona |
| 2026-12-04 09:06 | DOGE-USDT-SWAP | 0.05516 | 0.05533/0.05497 | 0.05516 | sup 0.05463 (ha 3 candles) | 0.00090 | 0.0100% | B/venda@0.05567 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-04 09:06 | ARB-USDT-SWAP | 0.11795 | 0.11872/0.11729 | 0.11795 | — | 0.00263 | 0.0100% | B/venda@0.12010 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-04 09:06 | WLD-USDT-SWAP | 0.22520 | 0.22700/0.22390 | 0.22520 | sup 0.22600 (ha 15 candles) | 0.00459 | -0.0084% | A/venda@0.22600 (2t/0c) | zona_mapeada_setup_A |
| 2026-12-04 09:06 | SUI-USDT-SWAP | 0.63080 | 0.63440/0.62810 | 0.63080 | sup 0.62480 (ha 3 candles) | 0.01227 | 0.0004% | B/venda@0.65460 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-04 09:06 | UNI-USDT-SWAP | 4.2430 | 4.2600/4.2160 | 4.2430 | sup 4.1600 (ha 3 candles) | 0.09300 | -0.0097% | — | sem_zona |
| 2026-12-04 09:06 | LINK-USDT-SWAP | 8.4570 | 8.4870/8.4450 | 8.4570 | — | 0.11936 | 0.0036% | B/compra@8.4880 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 10:06 | BTC-USDT-SWAP | 51957.0 | 52566.0/51040.0 | 51096.9 | sup 50068.0 (ha 4 candles) | 1072.8 | 0.0070% | — | sem_zona |
| 2026-12-04 10:06 | ETH-USDT-SWAP | 1579.8 | 1593.7/1564.7 | 1566.5 | sup 1533.5 (ha 5 candles) | 25.73 | 0.0032% | — | sem_zona |
| 2026-12-04 10:06 | SOL-USDT-SWAP | 66.07 | 67.18/65.74 | 66.61 | sup 66.06 (ha 4 candles) | 1.1914 | 0.0100% | — | sem_zona |
| 2026-12-04 10:06 | XRP-USDT-SWAP | 0.82390 | 0.83300/0.81510 | 0.81640 | res 0.88060 (ha 15 candles) | 0.01554 | 0.0078% | — | sem_zona |
| 2026-12-04 10:06 | DOGE-USDT-SWAP | 0.05587 | 0.05620/0.05505 | 0.05516 | sup 0.05463 (ha 4 candles) | 0.00093 | 0.0100% | B/venda@0.05567 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-04 10:06 | ARB-USDT-SWAP | 0.12122 | 0.12269/0.11787 | 0.11795 | — | 0.00285 | 0.0100% | — | invalidado_setup_B |
| 2026-12-04 10:06 | WLD-USDT-SWAP | 0.22870 | 0.23090/0.22500 | 0.22520 | sup 0.22370 (ha 3 candles) | 0.00471 | -0.0144% | — | invalidado_setup_A |
| 2026-12-04 10:06 | SUI-USDT-SWAP | 0.63930 | 0.64680/0.63040 | 0.63080 | sup 0.62480 (ha 4 candles) | 0.01266 | 0.0026% | B/venda@0.65460 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-04 10:06 | UNI-USDT-SWAP | 4.2650 | 4.3380/4.2370 | 4.2430 | sup 4.1600 (ha 4 candles) | 0.09443 | -0.0115% | — | sem_zona |
| 2026-12-04 10:06 | LINK-USDT-SWAP | 8.5240 | 8.6110/8.4530 | 8.4570 | — | 0.12379 | 0.0016% | B/compra@8.4880 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-04 11:06 | BTC-USDT-SWAP | 51862.9 | 52735.6/51717.2 | 51096.9 | sup 50068.0 (ha 5 candles) | 1065.3 | 0.0074% | — | sem_zona |
| 2026-12-04 11:06 | ETH-USDT-SWAP | 1579.0 | 1597.5/1571.5 | 1566.5 | sup 1533.5 (ha 6 candles) | 26.09 | 0.0038% | — | sem_zona |
| 2026-12-04 11:06 | SOL-USDT-SWAP | 65.94 | 66.70/65.28 | 66.61 | sup 66.06 (ha 5 candles) | 1.2100 | 0.0100% | A/venda@66.06 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 11:06 | XRP-USDT-SWAP | 0.82390 | 0.83420/0.81980 | 0.81640 | res 0.88060 (ha 16 candles) | 0.01545 | 0.0052% | — | sem_zona |
| 2026-12-04 11:06 | DOGE-USDT-SWAP | 0.05592 | 0.05649/0.05547 | 0.05516 | sup 0.05463 (ha 5 candles) | 0.00094 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-04 11:06 | ARB-USDT-SWAP | 0.12128 | 0.12362/0.12063 | 0.11795 | — | 0.00289 | 0.0100% | B/venda@0.12146 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 11:06 | WLD-USDT-SWAP | 0.22760 | 0.23180/0.22710 | 0.22520 | sup 0.22370 (ha 3 candles) | 0.00474 | -0.0162% | — | sem_zona |
| 2026-12-04 11:06 | SUI-USDT-SWAP | 0.63640 | 0.64760/0.63540 | 0.63080 | sup 0.62480 (ha 5 candles) | 0.01274 | 0.0047% | B/venda@0.65460 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-04 11:06 | UNI-USDT-SWAP | 4.2780 | 4.3270/4.2380 | 4.2430 | sup 4.1600 (ha 5 candles) | 0.09486 | -0.0111% | — | sem_zona |
| 2026-12-04 11:06 | LINK-USDT-SWAP | 8.5060 | 8.6370/8.4950 | 8.4570 | — | 0.12421 | 0.0013% | B/compra@8.4880 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-04 12:06 | BTC-USDT-SWAP | 51468.9 | 52300.0/51022.0 | 51096.9 | sup 50068.0 (ha 6 candles) | 1090.4 | 0.0074% | — | sem_zona |
| 2026-12-04 12:06 | ETH-USDT-SWAP | 1566.0 | 1597.0/1554.8 | 1566.5 | sup 1533.5 (ha 7 candles) | 27.70 | 0.0025% | — | sem_zona |
| 2026-12-04 12:06 | SOL-USDT-SWAP | 64.85 | 66.13/64.47 | 66.61 | sup 66.06 (ha 6 candles) | 1.2643 | 0.0100% | — | descartado_rr_baixo_setup_A |
| 2026-12-04 12:06 | XRP-USDT-SWAP | 0.81510 | 0.82960/0.80830 | 0.81640 | res 0.88060 (ha 17 candles) | 0.01585 | 0.0015% | — | sem_zona |
| 2026-12-04 12:06 | DOGE-USDT-SWAP | 0.05564 | 0.05654/0.05536 | 0.05516 | sup 0.05463 (ha 6 candles) | 0.00096 | 0.0100% | B/venda@0.05597 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 12:06 | ARB-USDT-SWAP | 0.12017 | 0.12243/0.11879 | 0.11795 | — | 0.00294 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-04 12:06 | WLD-USDT-SWAP | 0.22570 | 0.22900/0.22380 | 0.22520 | sup 0.22370 (ha 4 candles) | 0.00490 | -0.0188% | — | sem_zona |
| 2026-12-04 12:06 | SUI-USDT-SWAP | 0.62920 | 0.64010/0.62410 | 0.63080 | sup 0.62480 (ha 6 candles) | 0.01321 | 0.0013% | — | zona_expirada_setup_B |
| 2026-12-04 12:06 | UNI-USDT-SWAP | 4.2080 | 4.3120/4.1720 | 4.2430 | sup 4.1600 (ha 6 candles) | 0.09886 | -0.0128% | — | sem_zona |
| 2026-12-04 12:06 | LINK-USDT-SWAP | 8.4290 | 8.5560/8.3930 | 8.4570 | — | 0.12757 | 0.0015% | — | invalidado_setup_B |
| 2026-12-04 13:06 | BTC-USDT-SWAP | 51118.3 | 51718.8/50712.0 | 51118.3 | sup 50068.0 (ha 7 candles) | 1068.1 | 0.0076% | — | sem_zona |
| 2026-12-04 13:06 | ETH-USDT-SWAP | 1556.4 | 1569.2/1549.3 | 1556.4 | sup 1533.5 (ha 8 candles) | 26.97 | 0.0019% | — | sem_zona |
| 2026-12-04 13:06 | SOL-USDT-SWAP | 64.27 | 64.93/63.98 | 64.27 | sup 66.06 (ha 7 candles) | 1.2336 | 0.0100% | — | sem_zona |
| 2026-12-04 13:06 | XRP-USDT-SWAP | 0.80210 | 0.81560/0.80080 | 0.80210 | res 0.88060 (ha 18 candles) | 0.01564 | 0.0004% | — | sem_zona |
| 2026-12-04 13:06 | DOGE-USDT-SWAP | 0.05470 | 0.05569/0.05459 | 0.05470 | sup 0.05463 (ha 7 candles) | 0.00096 | 0.0100% | B/venda@0.05597 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-04 13:06 | ARB-USDT-SWAP | 0.12011 | 0.12131/0.11923 | 0.12011 | — | 0.00287 | 0.0100% | B/venda@0.11984 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 13:06 | WLD-USDT-SWAP | 0.22120 | 0.22610/0.22080 | 0.22120 | sup 0.22370 (ha 5 candles) | 0.00489 | -0.0231% | A/venda@0.22370 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 13:06 | SUI-USDT-SWAP | 0.61720 | 0.62980/0.61560 | 0.61720 | sup 0.62480 (ha 7 candles) | 0.01330 | 0.0000% | A/venda@0.62480 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 13:06 | UNI-USDT-SWAP | 4.1460 | 4.2200/4.1210 | 4.1460 | sup 4.1600 (ha 7 candles) | 0.09793 | -0.0150% | A/venda@4.1600 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 13:06 | LINK-USDT-SWAP | 8.3110 | 8.4400/8.3060 | 8.3110 | — | 0.12750 | 0.0018% | — | sem_zona |
| 2026-12-04 14:06 | BTC-USDT-SWAP | 50673.1 | 51434.9/50520.0 | 51118.3 | sup 50068.0 (ha 8 candles) | 1065.9 | 0.0091% | — | sem_zona |
| 2026-12-04 14:06 | ETH-USDT-SWAP | 1554.9 | 1566.9/1548.1 | 1556.4 | sup 1533.5 (ha 9 candles) | 26.60 | 0.0012% | — | sem_zona |
| 2026-12-04 14:06 | SOL-USDT-SWAP | 64.25 | 64.78/63.96 | 64.27 | sup 66.06 (ha 8 candles) | 1.2207 | 0.0100% | — | sem_zona |
| 2026-12-04 14:06 | XRP-USDT-SWAP | 0.80060 | 0.81050/0.79830 | 0.80210 | res 0.83420 (ha 3 candles) | 0.01581 | -0.0008% | — | sem_zona |
| 2026-12-04 14:06 | DOGE-USDT-SWAP | 0.05495 | 0.05529/0.05448 | 0.05470 | sup 0.05463 (ha 8 candles) | 0.00095 | 0.0100% | B/venda@0.05597 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-04 14:06 | ARB-USDT-SWAP | 0.12231 | 0.12383/0.11930 | 0.12011 | — | 0.00303 | 0.0100% | — | invalidado_setup_B |
| 2026-12-04 14:06 | WLD-USDT-SWAP | 0.22110 | 0.22340/0.21950 | 0.22120 | sup 0.22370 (ha 6 candles) | 0.00479 | -0.0294% | A/venda@0.22370 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-04 14:06 | SUI-USDT-SWAP | 0.61980 | 0.62380/0.61360 | 0.61720 | sup 0.62480 (ha 8 candles) | 0.01301 | -0.0027% | A/venda@0.62480 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-04 14:06 | UNI-USDT-SWAP | 4.1210 | 4.1840/4.0800 | 4.1460 | sup 4.1600 (ha 8 candles) | 0.09779 | -0.0165% | — | descartado_rr_baixo_setup_A |
| 2026-12-04 14:06 | LINK-USDT-SWAP | 8.3320 | 8.3750/8.2850 | 8.3110 | — | 0.12479 | 0.0010% | — | sem_zona |
| 2026-12-04 15:06 | BTC-USDT-SWAP | 50166.1 | 50815.5/50069.2 | 51118.3 | sup 50068.0 (ha 9 candles) | 1071.3 | 0.0100% | — | sem_zona |
| 2026-12-04 15:06 | ETH-USDT-SWAP | 1552.0 | 1556.1/1545.0 | 1556.4 | sup 1533.5 (ha 10 candles) | 26.26 | -0.0004% | — | sem_zona |
| 2026-12-04 15:06 | SOL-USDT-SWAP | 63.91 | 64.71/63.73 | 64.27 | sup 66.06 (ha 9 candles) | 1.2207 | 0.0100% | — | sem_zona |
| 2026-12-04 15:06 | XRP-USDT-SWAP | 0.78550 | 0.80160/0.77910 | 0.80210 | res 0.83420 (ha 4 candles) | 0.01659 | 0.0004% | — | sem_zona |
| 2026-12-04 15:06 | DOGE-USDT-SWAP | 0.05452 | 0.05518/0.05433 | 0.05470 | sup 0.05463 (ha 9 candles) | 0.00097 | 0.0100% | B/venda@0.05597 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-04 15:06 | ARB-USDT-SWAP | 0.12203 | 0.12349/0.12088 | 0.12011 | — | 0.00305 | 0.0098% | B/venda@0.12146 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 15:06 | WLD-USDT-SWAP | 0.22000 | 0.22220/0.21870 | 0.22120 | sup 0.22370 (ha 7 candles) | 0.00480 | -0.0383% | A/venda@0.22370 (1t/1c) | zona_mapeada_setup_A |
| 2026-12-04 15:06 | SUI-USDT-SWAP | 0.61210 | 0.62270/0.60940 | 0.61720 | sup 0.62480 (ha 9 candles) | 0.01329 | -0.0066% | — | descartado_rr_baixo_setup_A |
| 2026-12-04 15:06 | UNI-USDT-SWAP | 4.1200 | 4.1520/4.0970 | 4.1460 | sup 4.1600 (ha 9 candles) | 0.09536 | -0.0166% | — | sem_zona |
| 2026-12-04 15:06 | LINK-USDT-SWAP | 8.2810 | 8.3440/8.2610 | 8.3110 | — | 0.12329 | 0.0004% | — | sem_zona |
| 2026-12-04 16:06 | BTC-USDT-SWAP | 48975.0 | 50287.2/48870.2 | 51118.3 | sup 50068.0 (ha 10 candles) | 1132.0 | 0.0100% | A/venda@50068.0 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 16:06 | ETH-USDT-SWAP | 1540.4 | 1562.8/1528.1 | 1556.4 | sup 1533.5 (ha 11 candles) | 27.32 | -0.0012% | — | sem_zona |
| 2026-12-04 16:06 | SOL-USDT-SWAP | 62.44 | 64.03/62.34 | 64.27 | sup 66.06 (ha 10 candles) | 1.2850 | 0.0100% | — | sem_zona |
| 2026-12-04 16:06 | XRP-USDT-SWAP | 0.77840 | 0.79180/0.77490 | 0.80210 | res 0.83420 (ha 5 candles) | 0.01709 | 0.0021% | — | sem_zona |
| 2026-12-04 16:06 | DOGE-USDT-SWAP | 0.05402 | 0.05499/0.05368 | 0.05470 | sup 0.05463 (ha 10 candles) | 0.00102 | 0.0100% | B/venda@0.05597 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-04 16:06 | ARB-USDT-SWAP | 0.12160 | 0.12364/0.11921 | 0.12011 | — | 0.00326 | 0.0091% | B/venda@0.12146 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-04 16:06 | WLD-USDT-SWAP | 0.21620 | 0.22150/0.21520 | 0.22120 | sup 0.22370 (ha 8 candles) | 0.00506 | -0.0423% | A/venda@0.22370 (1t/2c) | zona_mapeada_setup_A |
| 2026-12-04 16:06 | SUI-USDT-SWAP | 0.60640 | 0.61590/0.60050 | 0.61720 | sup 0.62480 (ha 10 candles) | 0.01390 | -0.0093% | — | sem_zona |
| 2026-12-04 16:06 | UNI-USDT-SWAP | 4.0760 | 4.1360/4.0270 | 4.1460 | sup 4.1600 (ha 10 candles) | 0.09829 | -0.0138% | — | sem_zona |
| 2026-12-04 16:06 | LINK-USDT-SWAP | 8.1890 | 8.3230/8.1670 | 8.3110 | — | 0.12957 | 0.0003% | — | sem_zona |
| 2026-12-04 17:06 | BTC-USDT-SWAP | 48761.4 | 49700.0/48570.6 | 48761.4 | sup 50068.0 (ha 11 candles) | 1171.7 | 0.0100% | A/venda@50068.0 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-04 17:06 | ETH-USDT-SWAP | 1548.1 | 1563.6/1537.2 | 1548.1 | sup 1533.5 (ha 12 candles) | 26.60 | 0.0007% | — | sem_zona |
| 2026-12-04 17:06 | SOL-USDT-SWAP | 62.10 | 63.29/62.02 | 62.10 | sup 66.06 (ha 11 candles) | 1.3036 | 0.0100% | — | sem_zona |
| 2026-12-04 17:06 | XRP-USDT-SWAP | 0.77470 | 0.78790/0.77310 | 0.77470 | res 0.83420 (ha 6 candles) | 0.01714 | 0.0030% | — | sem_zona |
| 2026-12-04 17:06 | DOGE-USDT-SWAP | 0.05405 | 0.05470/0.05388 | 0.05405 | sup 0.05463 (ha 11 candles) | 0.00102 | 0.0100% | B/venda@0.05597 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-04 17:06 | ARB-USDT-SWAP | 0.12187 | 0.12432/0.12101 | 0.12187 | — | 0.00332 | 0.0087% | B/venda@0.12146 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-04 17:06 | WLD-USDT-SWAP | 0.21670 | 0.21950/0.21550 | 0.21670 | sup 0.22370 (ha 9 candles) | 0.00498 | -0.0428% | A/venda@0.22370 (1t/3c) | zona_mapeada_setup_A |
| 2026-12-04 17:06 | SUI-USDT-SWAP | 0.60870 | 0.61880/0.60530 | 0.60870 | sup 0.62480 (ha 11 candles) | 0.01386 | -0.0117% | — | sem_zona |
| 2026-12-04 17:06 | UNI-USDT-SWAP | 4.0860 | 4.1480/4.0710 | 4.0860 | sup 4.1600 (ha 11 candles) | 0.09821 | -0.0133% | — | sem_zona |
| 2026-12-04 17:06 | LINK-USDT-SWAP | 8.2300 | 8.3330/8.1810 | 8.2300 | — | 0.13300 | 0.0014% | — | sem_zona |
| 2026-12-04 18:06 | BTC-USDT-SWAP | 48764.5 | 48949.1/47456.0 | 48761.4 | sup 50068.0 (ha 12 candles) | 1177.0 | 0.0100% | A/venda@50068.0 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-04 18:06 | ETH-USDT-SWAP | 1537.7 | 1549.4/1510.0 | 1548.1 | sup 1533.5 (ha 13 candles) | 26.95 | 0.0025% | — | sem_zona |
| 2026-12-04 18:06 | SOL-USDT-SWAP | 62.26 | 62.50/60.37 | 62.10 | sup 66.06 (ha 12 candles) | 1.3421 | 0.0100% | — | sem_zona |
| 2026-12-04 18:06 | XRP-USDT-SWAP | 0.77540 | 0.77830/0.76040 | 0.77470 | res 0.83420 (ha 7 candles) | 0.01678 | 0.0034% | — | sem_zona |
| 2026-12-04 18:06 | DOGE-USDT-SWAP | 0.05385 | 0.05410/0.05261 | 0.05405 | sup 0.05463 (ha 12 candles) | 0.00102 | 0.0100% | B/venda@0.05597 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-04 18:06 | ARB-USDT-SWAP | 0.12291 | 0.12338/0.11864 | 0.12187 | — | 0.00341 | 0.0100% | — | invalidado_setup_B |
| 2026-12-04 18:06 | WLD-USDT-SWAP | 0.21670 | 0.21720/0.21010 | 0.21670 | sup 0.22370 (ha 10 candles) | 0.00500 | -0.0428% | A/venda@0.22370 (1t/4c) | zona_mapeada_setup_A |
| 2026-12-04 18:06 | SUI-USDT-SWAP | 0.61520 | 0.61700/0.59560 | 0.60870 | sup 0.62480 (ha 12 candles) | 0.01407 | -0.0137% | — | sem_zona |
| 2026-12-04 18:06 | UNI-USDT-SWAP | 4.1190 | 4.1280/4.0020 | 4.0860 | sup 4.1600 (ha 12 candles) | 0.09979 | -0.0076% | — | sem_zona |
| 2026-12-04 18:06 | LINK-USDT-SWAP | 8.1840 | 8.2400/7.9970 | 8.2300 | — | 0.13864 | 0.0025% | — | sem_zona |
| 2026-12-04 19:06 | BTC-USDT-SWAP | 48045.0 | 48873.4/47778.2 | 48761.4 | sup 50068.0 (ha 13 candles) | 1149.9 | 0.0100% | A/venda@50068.0 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-04 19:06 | ETH-USDT-SWAP | 1502.5 | 1543.8/1492.8 | 1548.1 | sup 1533.5 (ha 14 candles) | 28.42 | 0.0018% | A/venda@1533.5 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 19:06 | SOL-USDT-SWAP | 60.63 | 62.44/60.50 | 62.10 | sup 66.06 (ha 13 candles) | 1.3750 | 0.0097% | — | sem_zona |
| 2026-12-04 19:06 | XRP-USDT-SWAP | 0.77020 | 0.78210/0.76580 | 0.77470 | res 0.83420 (ha 8 candles) | 0.01639 | 0.0015% | — | sem_zona |
| 2026-12-04 19:06 | DOGE-USDT-SWAP | 0.05267 | 0.05401/0.05243 | 0.05405 | sup 0.05463 (ha 13 candles) | 0.00105 | 0.0100% | B/venda@0.05597 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-04 19:06 | ARB-USDT-SWAP | 0.11967 | 0.12344/0.11824 | 0.12187 | — | 0.00353 | 0.0100% | B/venda@0.11984 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 19:06 | WLD-USDT-SWAP | 0.21320 | 0.21760/0.21160 | 0.21670 | sup 0.22370 (ha 11 candles) | 0.00502 | -0.0450% | A/venda@0.22370 (1t/5c) | zona_mapeada_setup_A |
| 2026-12-04 19:06 | SUI-USDT-SWAP | 0.60480 | 0.61780/0.60140 | 0.60870 | sup 0.62480 (ha 13 candles) | 0.01398 | -0.0129% | — | sem_zona |
| 2026-12-04 19:06 | UNI-USDT-SWAP | 4.0530 | 4.1320/4.0230 | 4.0860 | sup 4.1600 (ha 13 candles) | 0.09714 | -0.0057% | — | sem_zona |
| 2026-12-04 19:06 | LINK-USDT-SWAP | 8.0380 | 8.2030/8.0040 | 8.2300 | — | 0.14214 | 0.0030% | B/compra@7.9650 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 20:06 | BTC-USDT-SWAP | 45984.4 | 48773.3/44500.3 | 48761.4 | sup 50068.0 (ha 14 candles) | 1342.4 | 0.0059% | A/venda@50068.0 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-04 20:06 | ETH-USDT-SWAP | 1406.8 | 1515.2/1344.2 | 1548.1 | sup 1533.5 (ha 15 candles) | 38.40 | 0.0008% | A/venda@1533.5 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-04 20:06 | SOL-USDT-SWAP | 56.47 | 61.13/52.54 | 62.10 | sup 66.06 (ha 14 candles) | 1.8907 | 0.0030% | A/venda@66.06 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 20:06 | XRP-USDT-SWAP | 0.72700 | 0.77890/0.69560 | 0.77470 | res 0.83420 (ha 9 candles) | 0.02123 | -0.0027% | — | sem_zona |
| 2026-12-04 20:06 | DOGE-USDT-SWAP | 0.04737 | 0.05291/0.04326 | 0.05405 | sup 0.05463 (ha 14 candles) | 0.00166 | 0.0074% | — | zona_expirada_setup_B |
| 2026-12-04 20:06 | ARB-USDT-SWAP | 0.10864 | 0.12061/0.10430 | 0.12187 | — | 0.00445 | 0.0079% | — | descartado_rr_baixo_setup_B |
| 2026-12-04 20:06 | WLD-USDT-SWAP | 0.19070 | 0.21400/0.18060 | 0.21670 | sup 0.22370 (ha 12 candles) | 0.00708 | -0.0506% | A/venda@0.22370 (1t/6c) | zona_mapeada_setup_A |
| 2026-12-04 20:06 | SUI-USDT-SWAP | 0.54890 | 0.60790/0.51770 | 0.60870 | sup 0.62480 (ha 14 candles) | 0.01936 | -0.0142% | — | sem_zona |
| 2026-12-04 20:06 | UNI-USDT-SWAP | 3.6620 | 4.0660/3.4830 | 4.0860 | sup 4.1600 (ha 14 candles) | 0.13050 | -0.0040% | — | sem_zona |
| 2026-12-04 20:06 | LINK-USDT-SWAP | 7.4580 | 8.0940/7.1390 | 8.2300 | — | 0.19929 | 0.0004% | — | invalidado_setup_B |
| 2026-12-04 21:06 | BTC-USDT-SWAP | 45463.2 | 46106.3/41540.8 | 45463.2 | sup 50068.0 (ha 15 candles) | 1605.5 | -0.0021% | A/venda@50068.0 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-04 21:06 | ETH-USDT-SWAP | 1413.8 | 1434.5/1322.4 | 1413.8 | sup 1533.5 (ha 16 candles) | 45.52 | 0.0046% | A/venda@1533.5 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-04 21:06 | SOL-USDT-SWAP | 57.55 | 58.23/51.64 | 57.55 | sup 66.06 (ha 15 candles) | 2.3071 | -0.0048% | A/venda@66.06 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-04 21:06 | XRP-USDT-SWAP | 0.73490 | 0.73910/0.64560 | 0.73490 | res 0.83420 (ha 10 candles) | 0.02686 | -0.0023% | — | sem_zona |
| 2026-12-04 21:06 | DOGE-USDT-SWAP | 0.04699 | 0.04781/0.04293 | 0.04699 | sup 0.05463 (ha 15 candles) | 0.00196 | 0.0024% | A/venda@0.05463 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 21:06 | ARB-USDT-SWAP | 0.10390 | 0.10886/0.09688 | 0.10390 | — | 0.00515 | -0.0003% | B/compra@0.10592 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-04 21:06 | WLD-USDT-SWAP | 0.19020 | 0.19200/0.16910 | 0.19020 | sup 0.22370 (ha 13 candles) | 0.00841 | -0.0719% | A/venda@0.22370 (1t/7c) | zona_mapeada_setup_A |
| 2026-12-04 21:06 | SUI-USDT-SWAP | 0.55490 | 0.55760/0.49690 | 0.55490 | sup 0.62480 (ha 15 candles) | 0.02308 | -0.0232% | — | sem_zona |
| 2026-12-04 21:06 | UNI-USDT-SWAP | 3.7220 | 3.7570/3.3690 | 3.7220 | sup 4.1600 (ha 15 candles) | 0.15371 | -0.0019% | — | sem_zona |
| 2026-12-04 21:06 | LINK-USDT-SWAP | 7.5580 | 7.5870/6.9150 | 7.5580 | — | 0.24100 | -0.0039% | — | sem_zona |
| 2026-12-04 22:06 | BTC-USDT-SWAP | 43974.8 | 45888.0/43866.0 | 45463.2 | sup 50068.0 (ha 16 candles) | 1640.2 | -0.0033% | A/venda@50068.0 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-04 22:06 | ETH-USDT-SWAP | 1394.2 | 1428.8/1389.0 | 1413.8 | sup 1533.5 (ha 17 candles) | 45.15 | 0.0036% | A/venda@1533.5 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-04 22:06 | SOL-USDT-SWAP | 56.13 | 57.85/56.04 | 57.55 | sup 66.06 (ha 16 candles) | 2.2929 | -0.0070% | A/venda@66.06 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-04 22:06 | XRP-USDT-SWAP | 0.71970 | 0.74090/0.71760 | 0.73490 | res 0.83420 (ha 11 candles) | 0.02716 | -0.0016% | — | sem_zona |
| 2026-12-04 22:06 | DOGE-USDT-SWAP | 0.04560 | 0.04715/0.04548 | 0.04699 | sup 0.05463 (ha 16 candles) | 0.00199 | -0.0017% | A/venda@0.05463 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-04 22:06 | ARB-USDT-SWAP | 0.09818 | 0.10405/0.09808 | 0.10390 | — | 0.00529 | -0.0024% | B/compra@0.10592 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-04 22:06 | WLD-USDT-SWAP | 0.18430 | 0.19170/0.18340 | 0.19020 | sup 0.22370 (ha 14 candles) | 0.00854 | -0.0999% | — | zona_expirada_setup_A |
| 2026-12-04 22:06 | SUI-USDT-SWAP | 0.54420 | 0.55970/0.54030 | 0.55490 | sup 0.62480 (ha 16 candles) | 0.02326 | -0.0250% | — | sem_zona |
| 2026-12-04 22:06 | UNI-USDT-SWAP | 3.6410 | 3.7600/3.6350 | 3.7220 | sup 4.1600 (ha 16 candles) | 0.15350 | -0.0000% | A/venda@4.1600 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 22:06 | LINK-USDT-SWAP | 7.3670 | 7.6020/7.3610 | 7.5580 | — | 0.24500 | -0.0054% | — | sem_zona |
| 2026-12-04 23:06 | BTC-USDT-SWAP | 43356.8 | 44815.3/43039.1 | 45463.2 | sup 50068.0 (ha 17 candles) | 1733.0 | 0.0019% | A/venda@50068.0 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-04 23:06 | ETH-USDT-SWAP | 1364.4 | 1401.6/1356.7 | 1413.8 | sup 1533.5 (ha 18 candles) | 47.57 | 0.0086% | A/venda@1533.5 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-04 23:06 | SOL-USDT-SWAP | 55.08 | 56.85/54.64 | 57.55 | sup 66.06 (ha 17 candles) | 2.3929 | -0.0076% | A/venda@66.06 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-04 23:06 | XRP-USDT-SWAP | 0.70890 | 0.72680/0.70580 | 0.73490 | res 0.83420 (ha 12 candles) | 0.02786 | 0.0022% | — | sem_zona |
| 2026-12-04 23:06 | DOGE-USDT-SWAP | 0.04443 | 0.04593/0.04417 | 0.04699 | sup 0.05463 (ha 17 candles) | 0.00209 | -0.0019% | A/venda@0.05463 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-04 23:06 | ARB-USDT-SWAP | 0.09586 | 0.10036/0.09513 | 0.10390 | — | 0.00556 | -0.0013% | B/compra@0.10592 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-04 23:06 | WLD-USDT-SWAP | 0.18130 | 0.18640/0.17950 | 0.19020 | sup 0.22370 (ha 15 candles) | 0.00881 | -0.1235% | — | sem_zona |
| 2026-12-04 23:06 | SUI-USDT-SWAP | 0.53310 | 0.55080/0.53110 | 0.55490 | sup 0.62480 (ha 17 candles) | 0.02421 | -0.0244% | A/venda@0.62480 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-04 23:06 | UNI-USDT-SWAP | 3.6220 | 3.6950/3.5870 | 3.7220 | sup 4.1600 (ha 17 candles) | 0.15807 | 0.0025% | A/venda@4.1600 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-04 23:06 | LINK-USDT-SWAP | 7.2450 | 7.4480/7.1930 | 7.5580 | — | 0.26021 | 0.0011% | — | sem_zona |
| 2026-12-05 00:06 | BTC-USDT-SWAP | 44000.7 | 45024.0/43120.0 | 45463.2 | sup 41540.8 (ha 3 candles) | 1760.0 | 0.0063% | — | zona_expirada_setup_A |
| 2026-12-05 00:06 | ETH-USDT-SWAP | 1387.0 | 1407.4/1359.7 | 1413.8 | sup 1322.4 (ha 3 candles) | 48.90 | 0.0100% | A/venda@1533.5 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-05 00:06 | SOL-USDT-SWAP | 56.17 | 56.87/54.80 | 57.55 | sup 51.64 (ha 3 candles) | 2.4379 | -0.0090% | A/venda@66.06 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-05 00:06 | XRP-USDT-SWAP | 0.72280 | 0.73430/0.70550 | 0.73490 | res 0.83420 (ha 13 candles) | 0.02864 | 0.0049% | — | sem_zona |
| 2026-12-05 00:06 | DOGE-USDT-SWAP | 0.04555 | 0.04605/0.04423 | 0.04699 | sup 0.04293 (ha 3 candles) | 0.00214 | -0.0027% | A/venda@0.05463 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-05 00:06 | ARB-USDT-SWAP | 0.09914 | 0.10042/0.09502 | 0.10390 | — | 0.00560 | -0.0021% | B/compra@0.10592 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-05 00:06 | WLD-USDT-SWAP | 0.18720 | 0.18820/0.17990 | 0.19020 | sup 0.16910 (ha 3 candles) | 0.00899 | -0.1328% | — | sem_zona |
| 2026-12-05 00:06 | SUI-USDT-SWAP | 0.54830 | 0.55230/0.53100 | 0.55490 | sup 0.49690 (ha 3 candles) | 0.02456 | -0.0256% | A/venda@0.62480 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-05 00:06 | UNI-USDT-SWAP | 3.7200 | 3.7630/3.6070 | 3.7220 | sup 3.3690 (ha 3 candles) | 0.16200 | 0.0055% | A/venda@4.1600 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-05 00:06 | LINK-USDT-SWAP | 7.3360 | 7.4650/7.1870 | 7.5580 | — | 0.26879 | 0.0054% | — | sem_zona |
| 2026-12-05 01:06 | BTC-USDT-SWAP | 44100.7 | 44617.8/43586.9 | 44100.7 | sup 41540.8 (ha 4 candles) | 1760.9 | 0.0050% | — | sem_zona |
| 2026-12-05 01:06 | ETH-USDT-SWAP | 1389.2 | 1400.8/1376.3 | 1389.2 | sup 1322.4 (ha 4 candles) | 48.79 | 0.0100% | A/venda@1533.5 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-05 01:06 | SOL-USDT-SWAP | 56.23 | 57.20/55.75 | 56.23 | sup 51.64 (ha 4 candles) | 2.4400 | -0.0092% | A/venda@66.06 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-05 01:06 | XRP-USDT-SWAP | 0.71900 | 0.73130/0.71540 | 0.71900 | res 0.83420 (ha 14 candles) | 0.02875 | 0.0050% | — | sem_zona |
| 2026-12-05 01:06 | DOGE-USDT-SWAP | 0.04531 | 0.04606/0.04514 | 0.04531 | sup 0.04293 (ha 4 candles) | 0.00213 | -0.0011% | A/venda@0.05463 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-05 01:06 | ARB-USDT-SWAP | 0.09864 | 0.10166/0.09786 | 0.09864 | — | 0.00566 | -0.0039% | B/compra@0.10592 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-05 01:06 | WLD-USDT-SWAP | 0.18690 | 0.19070/0.18540 | 0.18690 | sup 0.16910 (ha 4 candles) | 0.00903 | -0.1265% | — | sem_zona |
| 2026-12-05 01:06 | SUI-USDT-SWAP | 0.54890 | 0.55960/0.54430 | 0.54890 | sup 0.49690 (ha 4 candles) | 0.02479 | -0.0250% | A/venda@0.62480 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-05 01:06 | UNI-USDT-SWAP | 3.7520 | 3.7870/3.6920 | 3.7520 | sup 3.3690 (ha 4 candles) | 0.16243 | 0.0052% | A/venda@4.1600 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-05 01:06 | LINK-USDT-SWAP | 7.3950 | 7.4400/7.2710 | 7.3950 | — | 0.27071 | 0.0056% | — | sem_zona |
| 2026-12-05 02:06 | BTC-USDT-SWAP | 44536.3 | 44911.0/43961.1 | 44100.7 | sup 41540.8 (ha 5 candles) | 1737.4 | 0.0021% | — | sem_zona |
| 2026-12-05 02:06 | ETH-USDT-SWAP | 1401.3 | 1411.9/1386.4 | 1389.2 | sup 1322.4 (ha 5 candles) | 47.60 | 0.0092% | A/venda@1533.5 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-05 02:06 | SOL-USDT-SWAP | 56.93 | 57.36/56.03 | 56.23 | sup 51.64 (ha 5 candles) | 2.4164 | -0.0101% | A/venda@66.06 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-05 02:06 | XRP-USDT-SWAP | 0.73390 | 0.73520/0.71640 | 0.71900 | res 0.83420 (ha 15 candles) | 0.02857 | 0.0040% | — | sem_zona |
| 2026-12-05 02:06 | DOGE-USDT-SWAP | 0.04580 | 0.04612/0.04517 | 0.04531 | sup 0.04293 (ha 5 candles) | 0.00211 | -0.0001% | A/venda@0.05463 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-05 02:06 | ARB-USDT-SWAP | 0.10095 | 0.10106/0.09818 | 0.09864 | — | 0.00560 | -0.0026% | B/compra@0.10592 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-05 02:06 | WLD-USDT-SWAP | 0.18850 | 0.19080/0.18640 | 0.18690 | sup 0.16910 (ha 5 candles) | 0.00897 | -0.1101% | — | sem_zona |
| 2026-12-05 02:06 | SUI-USDT-SWAP | 0.55820 | 0.56340/0.54730 | 0.54890 | sup 0.49690 (ha 5 candles) | 0.02479 | -0.0252% | A/venda@0.62480 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-05 02:06 | UNI-USDT-SWAP | 3.7740 | 3.8220/3.7440 | 3.7520 | sup 3.3690 (ha 5 candles) | 0.15800 | 0.0033% | A/venda@4.1600 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-05 02:06 | LINK-USDT-SWAP | 7.4810 | 7.5080/7.3700 | 7.3950 | — | 0.26893 | 0.0082% | — | sem_zona |
| 2026-12-05 03:06 | BTC-USDT-SWAP | 44282.4 | 45238.9/44152.6 | 44100.7 | sup 41540.8 (ha 6 candles) | 1743.1 | -0.0003% | — | sem_zona |
| 2026-12-05 03:06 | ETH-USDT-SWAP | 1396.3 | 1417.5/1394.0 | 1389.2 | sup 1322.4 (ha 6 candles) | 47.86 | 0.0062% | — | zona_expirada_setup_A |
| 2026-12-05 03:06 | SOL-USDT-SWAP | 57.01 | 57.87/56.81 | 56.23 | sup 51.64 (ha 6 candles) | 2.4243 | -0.0088% | A/venda@66.06 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-05 03:06 | XRP-USDT-SWAP | 0.73400 | 0.75090/0.73120 | 0.71900 | res 0.83420 (ha 16 candles) | 0.02892 | 0.0043% | — | sem_zona |
| 2026-12-05 03:06 | DOGE-USDT-SWAP | 0.04618 | 0.04703/0.04575 | 0.04531 | sup 0.04293 (ha 6 candles) | 0.00213 | 0.0008% | A/venda@0.05463 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-05 03:06 | ARB-USDT-SWAP | 0.10026 | 0.10356/0.10021 | 0.09864 | — | 0.00570 | -0.0029% | B/compra@0.10592 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-05 03:06 | WLD-USDT-SWAP | 0.19120 | 0.19360/0.18830 | 0.18690 | sup 0.16910 (ha 6 candles) | 0.00897 | -0.0861% | — | sem_zona |
| 2026-12-05 03:06 | SUI-USDT-SWAP | 0.55910 | 0.57410/0.55750 | 0.54890 | sup 0.49690 (ha 6 candles) | 0.02496 | -0.0209% | A/venda@0.62480 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-05 03:06 | UNI-USDT-SWAP | 3.7650 | 3.8510/3.7620 | 3.7520 | sup 3.3690 (ha 6 candles) | 0.15729 | 0.0022% | A/venda@4.1600 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-05 03:06 | LINK-USDT-SWAP | 7.4440 | 7.5780/7.4270 | 7.3950 | — | 0.27014 | 0.0100% | — | sem_zona |
