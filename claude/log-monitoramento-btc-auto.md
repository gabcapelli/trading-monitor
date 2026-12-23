# Log de Monitoramento Automatico -- Multi-Par (script gratuito, GitHub Actions)

> Gerado por script Python sem LLM (ver monitor/fetch_and_check.py). Fonte: OKX. Cobre os pares em PAIRS (configuracao no topo do script) -- BTC-USDT-SWAP e os demais adicionados na expansao de 07/09/2026. Leitura e MECANICA (regras objetivas da secao 4 do plano), sem a prosa qualitativa que o Claude gerava -- cole este log numa conversa do Claude se quiser a leitura interpretativa.

| Data/Hora (BRT) | Par | Close 1h | High/Low 1h | Close 4h | Swing 1h ref | ATR 1h | Funding | Zona ativa | Status checklist |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-21 00:06 | BTC-USDT-SWAP | 45621.3 | 46213.9/45474.0 | 46421.0 | res 46998.7 (ha 8 candles) | 552.64 | 0.0019% | B/compra@45610.7 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 00:06 | ETH-USDT-SWAP | 1497.6 | 1521.4/1492.1 | 1541.0 | res 1559.0 (ha 6 candles) | 21.38 | 0.0002% | — | sem_zona |
| 2026-12-21 00:06 | SOL-USDT-SWAP | 58.76 | 59.23/58.58 | 59.46 | res 60.62 (ha 6 candles) | 0.82500 | 0.0078% | — | sem_zona |
| 2026-12-21 00:06 | XRP-USDT-SWAP | 0.76580 | 0.77260/0.76340 | 0.77790 | res 0.79050 (ha 8 candles) | 0.00910 | 0.0020% | — | invalidado_setup_B |
| 2026-12-21 00:06 | DOGE-USDT-SWAP | 0.04808 | 0.04848/0.04786 | 0.04881 | res 0.04988 (ha 8 candles) | 0.00073 | 0.0100% | — | sem_zona |
| 2026-12-21 00:06 | ARB-USDT-SWAP | 0.10873 | 0.10984/0.10833 | 0.10997 | res 0.11771 (ha 13 candles) | 0.00192 | 0.0058% | — | sem_zona |
| 2026-12-21 00:06 | WLD-USDT-SWAP | 0.24070 | 0.24210/0.23920 | 0.24330 | — | 0.00477 | 0.0038% | — | sem_zona |
| 2026-12-21 00:06 | SUI-USDT-SWAP | 0.58150 | 0.58620/0.57950 | 0.58480 | res 0.60730 (ha 13 candles) | 0.00787 | 0.0100% | B/compra@0.57930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 00:06 | UNI-USDT-SWAP | 4.3550 | 4.4040/4.3320 | 4.4110 | res 4.6230 (ha 13 candles) | 0.06150 | 0.0050% | — | sem_zona |
| 2026-12-21 00:06 | LINK-USDT-SWAP | 7.7440 | 7.8120/7.7160 | 7.8580 | res 7.9850 (ha 6 candles) | 0.09371 | 0.0100% | — | sem_zona |
| 2026-12-21 01:06 | BTC-USDT-SWAP | 45560.8 | 45812.9/45502.7 | 45560.8 | res 46998.7 (ha 9 candles) | 502.29 | 0.0030% | B/compra@45610.7 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-21 01:06 | ETH-USDT-SWAP | 1503.7 | 1511.7/1495.3 | 1503.7 | — | 20.34 | -0.0000% | B/venda@1508.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 01:06 | SOL-USDT-SWAP | 58.94 | 59.26/58.72 | 58.94 | res 60.62 (ha 7 candles) | 0.74929 | 0.0083% | — | sem_zona |
| 2026-12-21 01:06 | XRP-USDT-SWAP | 0.76560 | 0.76880/0.76450 | 0.76560 | — | 0.00815 | 0.0007% | B/venda@0.76180 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 01:06 | DOGE-USDT-SWAP | 0.04810 | 0.04829/0.04803 | 0.04810 | res 0.04988 (ha 9 candles) | 0.00066 | 0.0100% | — | sem_zona |
| 2026-12-21 01:06 | ARB-USDT-SWAP | 0.10882 | 0.10913/0.10840 | 0.10882 | res 0.11771 (ha 14 candles) | 0.00166 | 0.0097% | — | sem_zona |
| 2026-12-21 01:06 | WLD-USDT-SWAP | 0.24240 | 0.24310/0.23990 | 0.24240 | — | 0.00451 | 0.0023% | — | sem_zona |
| 2026-12-21 01:06 | SUI-USDT-SWAP | 0.58230 | 0.58410/0.58110 | 0.58230 | res 0.60730 (ha 14 candles) | 0.00724 | 0.0100% | B/compra@0.57930 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 01:06 | UNI-USDT-SWAP | 4.3810 | 4.3860/4.3490 | 4.3810 | res 4.6230 (ha 14 candles) | 0.05500 | 0.0067% | — | sem_zona |
| 2026-12-21 01:06 | LINK-USDT-SWAP | 7.7860 | 7.8060/7.7330 | 7.7860 | — | 0.08943 | 0.0100% | B/venda@7.7570 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 02:06 | BTC-USDT-SWAP | 45661.1 | 45707.9/45300.0 | 45560.8 | res 46998.7 (ha 10 candles) | 444.46 | 0.0043% | — | descartado_rr_baixo_setup_B |
| 2026-12-21 02:06 | ETH-USDT-SWAP | 1509.0 | 1510.9/1500.3 | 1503.7 | — | 17.50 | 0.0005% | B/venda@1508.7 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 02:06 | SOL-USDT-SWAP | 59.24 | 59.27/58.88 | 58.94 | res 60.62 (ha 8 candles) | 0.64786 | 0.0098% | — | sem_zona |
| 2026-12-21 02:06 | XRP-USDT-SWAP | 0.76780 | 0.76900/0.76410 | 0.76560 | — | 0.00693 | 0.0021% | B/venda@0.76180 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-21 02:06 | DOGE-USDT-SWAP | 0.04823 | 0.04827/0.04799 | 0.04810 | res 0.04988 (ha 10 candles) | 0.00052 | 0.0100% | — | sem_zona |
| 2026-12-21 02:06 | ARB-USDT-SWAP | 0.10940 | 0.10988/0.10877 | 0.10882 | res 0.11771 (ha 15 candles) | 0.00145 | 0.0093% | — | sem_zona |
| 2026-12-21 02:06 | WLD-USDT-SWAP | 0.24220 | 0.24510/0.24120 | 0.24240 | — | 0.00382 | -0.0006% | — | sem_zona |
| 2026-12-21 02:06 | SUI-USDT-SWAP | 0.58420 | 0.58560/0.58190 | 0.58230 | res 0.60730 (ha 15 candles) | 0.00614 | 0.0100% | B/compra@0.57930 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-21 02:06 | UNI-USDT-SWAP | 4.4130 | 4.4210/4.3750 | 4.3810 | res 4.6230 (ha 15 candles) | 0.04921 | 0.0058% | — | sem_zona |
| 2026-12-21 02:06 | LINK-USDT-SWAP | 7.8130 | 7.8210/7.7730 | 7.7860 | — | 0.07536 | 0.0100% | — | invalidado_setup_B |
| 2026-12-21 03:06 | BTC-USDT-SWAP | 45750.5 | 45818.1/45510.0 | 45560.8 | res 46998.7 (ha 11 candles) | 442.41 | 0.0041% | — | sem_zona |
| 2026-12-21 03:06 | ETH-USDT-SWAP | 1513.5 | 1515.7/1503.8 | 1503.7 | — | 17.36 | 0.0007% | B/venda@1508.7 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-21 03:06 | SOL-USDT-SWAP | 59.22 | 59.31/58.91 | 58.94 | res 60.62 (ha 9 candles) | 0.64286 | 0.0097% | — | sem_zona |
| 2026-12-21 03:06 | XRP-USDT-SWAP | 0.76830 | 0.76900/0.76570 | 0.76560 | — | 0.00686 | 0.0028% | B/venda@0.76180 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-21 03:06 | DOGE-USDT-SWAP | 0.04839 | 0.04840/0.04805 | 0.04810 | res 0.04988 (ha 11 candles) | 0.00051 | 0.0100% | — | sem_zona |
| 2026-12-21 03:06 | ARB-USDT-SWAP | 0.10906 | 0.10960/0.10887 | 0.10882 | res 0.11771 (ha 16 candles) | 0.00139 | 0.0075% | — | sem_zona |
| 2026-12-21 03:06 | WLD-USDT-SWAP | 0.24260 | 0.24410/0.24060 | 0.24240 | — | 0.00369 | -0.0019% | — | sem_zona |
| 2026-12-21 03:06 | SUI-USDT-SWAP | 0.58490 | 0.58620/0.58140 | 0.58230 | res 0.58620 (ha 3 candles) | 0.00619 | 0.0100% | B/compra@0.57930 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-21 03:06 | UNI-USDT-SWAP | 4.4220 | 4.4360/4.3800 | 4.3810 | res 4.6230 (ha 16 candles) | 0.05000 | 0.0061% | — | sem_zona |
| 2026-12-21 03:06 | LINK-USDT-SWAP | 7.8210 | 7.8350/7.7760 | 7.7860 | — | 0.07571 | 0.0100% | — | sem_zona |
| 2026-12-21 04:06 | BTC-USDT-SWAP | 45842.0 | 46047.8/45650.0 | 45560.8 | res 46998.7 (ha 12 candles) | 433.11 | 0.0049% | — | sem_zona |
| 2026-12-21 04:06 | ETH-USDT-SWAP | 1518.1 | 1525.4/1509.8 | 1503.7 | — | 17.18 | 0.0013% | — | invalidado_setup_B |
| 2026-12-21 04:06 | SOL-USDT-SWAP | 59.18 | 59.49/59.09 | 58.94 | res 60.62 (ha 10 candles) | 0.64214 | 0.0087% | — | sem_zona |
| 2026-12-21 04:06 | XRP-USDT-SWAP | 0.76920 | 0.77270/0.76800 | 0.76560 | — | 0.00669 | 0.0024% | B/venda@0.76180 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-21 04:06 | DOGE-USDT-SWAP | 0.04853 | 0.04870/0.04835 | 0.04810 | res 0.04988 (ha 12 candles) | 0.00051 | 0.0100% | — | sem_zona |
| 2026-12-21 04:06 | ARB-USDT-SWAP | 0.10908 | 0.11019/0.10902 | 0.10882 | res 0.11771 (ha 17 candles) | 0.00134 | 0.0038% | — | sem_zona |
| 2026-12-21 04:06 | WLD-USDT-SWAP | 0.24150 | 0.24370/0.24110 | 0.24240 | — | 0.00366 | -0.0040% | — | sem_zona |
| 2026-12-21 04:06 | SUI-USDT-SWAP | 0.58150 | 0.58720/0.58090 | 0.58230 | res 0.58620 (ha 4 candles) | 0.00621 | 0.0100% | B/compra@0.57930 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-21 04:06 | UNI-USDT-SWAP | 4.4490 | 4.4710/4.4190 | 4.3810 | res 4.6230 (ha 17 candles) | 0.05129 | 0.0048% | — | sem_zona |
| 2026-12-21 04:06 | LINK-USDT-SWAP | 7.8220 | 7.8820/7.8180 | 7.7860 | — | 0.07621 | 0.0100% | — | sem_zona |
| 2026-12-21 05:06 | BTC-USDT-SWAP | 45958.7 | 46078.6/45794.0 | 45958.7 | res 46998.7 (ha 13 candles) | 437.46 | 0.0064% | B/compra@46176.6 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 05:06 | ETH-USDT-SWAP | 1523.7 | 1524.1/1516.8 | 1523.7 | — | 16.96 | 0.0035% | B/venda@1517.9 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 05:06 | SOL-USDT-SWAP | 59.14 | 59.23/58.92 | 59.14 | res 60.62 (ha 11 candles) | 0.63000 | 0.0080% | — | sem_zona |
| 2026-12-21 05:06 | XRP-USDT-SWAP | 0.76990 | 0.77120/0.76890 | 0.76990 | — | 0.00650 | 0.0031% | B/venda@0.76180 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-21 05:06 | DOGE-USDT-SWAP | 0.04846 | 0.04867/0.04846 | 0.04846 | res 0.04988 (ha 13 candles) | 0.00049 | 0.0098% | — | sem_zona |
| 2026-12-21 05:06 | ARB-USDT-SWAP | 0.10849 | 0.10925/0.10835 | 0.10849 | res 0.11771 (ha 18 candles) | 0.00131 | 0.0005% | — | sem_zona |
| 2026-12-21 05:06 | WLD-USDT-SWAP | 0.23900 | 0.24230/0.23860 | 0.23900 | — | 0.00368 | -0.0038% | B/venda@0.23930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 05:06 | SUI-USDT-SWAP | 0.58290 | 0.58300/0.57920 | 0.58290 | res 0.58620 (ha 5 candles) | 0.00612 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-21 05:06 | UNI-USDT-SWAP | 4.4710 | 4.4880/4.4460 | 4.4710 | res 4.6230 (ha 18 candles) | 0.05079 | 0.0041% | — | sem_zona |
| 2026-12-21 05:06 | LINK-USDT-SWAP | 7.8570 | 7.8570/7.8180 | 7.8570 | — | 0.07314 | 0.0100% | — | sem_zona |
| 2026-12-21 06:06 | BTC-USDT-SWAP | 45274.6 | 45962.9/45225.4 | 45958.7 | res 46998.7 (ha 14 candles) | 465.84 | 0.0073% | B/compra@46176.6 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-21 06:06 | ETH-USDT-SWAP | 1489.7 | 1524.0/1487.1 | 1523.7 | — | 18.46 | 0.0050% | — | descartado_rr_baixo_setup_B |
| 2026-12-21 06:06 | SOL-USDT-SWAP | 57.87 | 59.15/57.82 | 59.14 | res 60.62 (ha 12 candles) | 0.68357 | 0.0066% | — | sem_zona |
| 2026-12-21 06:06 | XRP-USDT-SWAP | 0.76040 | 0.76990/0.75960 | 0.76990 | — | 0.00674 | 0.0022% | — | descartado_rr_baixo_setup_B |
| 2026-12-21 06:06 | DOGE-USDT-SWAP | 0.04783 | 0.04852/0.04778 | 0.04846 | res 0.04988 (ha 14 candles) | 0.00051 | 0.0093% | B/compra@0.04769 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 06:06 | ARB-USDT-SWAP | 0.10728 | 0.10869/0.10709 | 0.10849 | res 0.11771 (ha 19 candles) | 0.00133 | 0.0019% | — | sem_zona |
| 2026-12-21 06:06 | WLD-USDT-SWAP | 0.23760 | 0.23950/0.23730 | 0.23900 | — | 0.00359 | -0.0047% | — | descartado_rr_baixo_setup_B |
| 2026-12-21 06:06 | SUI-USDT-SWAP | 0.57390 | 0.58300/0.57270 | 0.58290 | res 0.58620 (ha 6 candles) | 0.00654 | 0.0100% | B/compra@0.57170 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 06:06 | UNI-USDT-SWAP | 4.4040 | 4.4860/4.3990 | 4.4710 | res 4.6230 (ha 19 candles) | 0.05464 | 0.0057% | — | sem_zona |
| 2026-12-21 06:06 | LINK-USDT-SWAP | 7.7420 | 7.8610/7.7360 | 7.8570 | — | 0.07686 | 0.0100% | B/venda@7.6920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 07:06 | BTC-USDT-SWAP | 45323.9 | 45459.7/45274.6 | 45958.7 | res 46998.7 (ha 15 candles) | 469.94 | 0.0074% | B/compra@46176.6 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-21 07:06 | ETH-USDT-SWAP | 1496.6 | 1498.8/1488.9 | 1523.7 | — | 18.59 | 0.0057% | B/venda@1508.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 07:06 | SOL-USDT-SWAP | 58.06 | 58.13/57.84 | 59.14 | res 59.49 (ha 3 candles) | 0.68643 | 0.0050% | B/compra@58.53 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 07:06 | XRP-USDT-SWAP | 0.76280 | 0.76360/0.76030 | 0.76990 | — | 0.00677 | 0.0013% | B/compra@0.75970 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 07:06 | DOGE-USDT-SWAP | 0.04807 | 0.04827/0.04783 | 0.04846 | res 0.04870 (ha 3 candles) | 0.00052 | 0.0100% | B/compra@0.04769 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-21 07:06 | ARB-USDT-SWAP | 0.10718 | 0.10806/0.10715 | 0.10849 | res 0.11019 (ha 3 candles) | 0.00131 | 0.0028% | — | sem_zona |
| 2026-12-21 07:06 | WLD-USDT-SWAP | 0.23840 | 0.24020/0.23760 | 0.23900 | — | 0.00364 | -0.0058% | — | sem_zona |
| 2026-12-21 07:06 | SUI-USDT-SWAP | 0.57610 | 0.57720/0.57400 | 0.58290 | res 0.58720 (ha 3 candles) | 0.00658 | 0.0083% | B/compra@0.57170 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-21 07:06 | UNI-USDT-SWAP | 4.4360 | 4.4470/4.4020 | 4.4710 | res 4.6230 (ha 20 candles) | 0.05657 | 0.0083% | — | sem_zona |
| 2026-12-21 07:06 | LINK-USDT-SWAP | 7.7510 | 7.7760/7.7420 | 7.8570 | — | 0.07693 | 0.0100% | B/venda@7.6920 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-21 08:06 | BTC-USDT-SWAP | 45098.0 | 45355.7/45067.3 | 45958.7 | res 46078.6 (ha 3 candles) | 463.32 | 0.0083% | B/compra@46176.6 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-21 08:06 | ETH-USDT-SWAP | 1491.4 | 1497.7/1488.7 | 1523.7 | — | 18.10 | 0.0071% | B/venda@1508.7 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-21 08:06 | SOL-USDT-SWAP | 57.78 | 58.09/57.75 | 59.14 | res 59.49 (ha 4 candles) | 0.66357 | 0.0042% | B/compra@58.53 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-21 08:06 | XRP-USDT-SWAP | 0.75790 | 0.76300/0.75780 | 0.76990 | — | 0.00659 | 0.0017% | — | invalidado_setup_B |
| 2026-12-21 08:06 | DOGE-USDT-SWAP | 0.04776 | 0.04809/0.04768 | 0.04846 | res 0.04870 (ha 4 candles) | 0.00051 | 0.0086% | B/compra@0.04769 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 08:06 | ARB-USDT-SWAP | 0.10617 | 0.10720/0.10616 | 0.10849 | res 0.11019 (ha 4 candles) | 0.00128 | 0.0036% | — | sem_zona |
| 2026-12-21 08:06 | WLD-USDT-SWAP | 0.23650 | 0.23850/0.23640 | 0.23900 | — | 0.00351 | -0.0037% | — | sem_zona |
| 2026-12-21 08:06 | SUI-USDT-SWAP | 0.57070 | 0.57900/0.57070 | 0.58290 | res 0.58720 (ha 4 candles) | 0.00669 | 0.0091% | B/compra@0.57170 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 08:06 | UNI-USDT-SWAP | 4.4070 | 4.4490/4.4030 | 4.4710 | res 4.4880 (ha 3 candles) | 0.05714 | 0.0100% | — | sem_zona |
| 2026-12-21 08:06 | LINK-USDT-SWAP | 7.7190 | 7.7590/7.7060 | 7.8570 | — | 0.07750 | 0.0100% | — | invalidado_setup_B |
| 2026-12-21 09:06 | BTC-USDT-SWAP | 45134.8 | 45268.8/44850.0 | 45134.8 | res 46078.6 (ha 4 candles) | 452.76 | 0.0065% | B/compra@46176.6 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-21 09:06 | ETH-USDT-SWAP | 1496.2 | 1498.5/1482.0 | 1496.2 | — | 17.42 | 0.0078% | B/venda@1508.7 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-21 09:06 | SOL-USDT-SWAP | 57.87 | 57.98/57.52 | 57.87 | res 59.49 (ha 5 candles) | 0.62571 | 0.0036% | B/compra@58.53 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-21 09:06 | XRP-USDT-SWAP | 0.75870 | 0.75970/0.75460 | 0.75870 | — | 0.00624 | 0.0011% | — | sem_zona |
| 2026-12-21 09:06 | DOGE-USDT-SWAP | 0.04791 | 0.04803/0.04759 | 0.04791 | res 0.04870 (ha 5 candles) | 0.00049 | 0.0076% | — | descartado_rr_baixo_setup_B |
| 2026-12-21 09:06 | ARB-USDT-SWAP | 0.10597 | 0.10660/0.10558 | 0.10597 | res 0.11019 (ha 5 candles) | 0.00123 | 0.0057% | — | sem_zona |
| 2026-12-21 09:06 | WLD-USDT-SWAP | 0.23600 | 0.23750/0.23530 | 0.23600 | — | 0.00339 | 0.0007% | — | sem_zona |
| 2026-12-21 09:06 | SUI-USDT-SWAP | 0.57070 | 0.57240/0.56780 | 0.57070 | res 0.58720 (ha 5 candles) | 0.00633 | 0.0090% | B/compra@0.57170 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-21 09:06 | UNI-USDT-SWAP | 4.3970 | 4.4130/4.3510 | 4.3970 | — | 0.05607 | 0.0100% | B/compra@4.4070 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 09:06 | LINK-USDT-SWAP | 7.7280 | 7.7440/7.6830 | 7.7280 | — | 0.07393 | 0.0100% | B/venda@7.7570 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 10:06 | BTC-USDT-SWAP | 45039.7 | 45156.5/44935.5 | 45134.8 | res 46078.6 (ha 5 candles) | 411.30 | 0.0041% | B/compra@46176.6 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-21 10:06 | ETH-USDT-SWAP | 1486.8 | 1496.8/1486.2 | 1496.2 | — | 16.28 | 0.0085% | B/venda@1508.7 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-21 10:06 | SOL-USDT-SWAP | 57.57 | 57.90/57.56 | 57.87 | res 59.49 (ha 6 candles) | 0.55714 | 0.0027% | B/compra@58.53 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-21 10:06 | XRP-USDT-SWAP | 0.75450 | 0.75900/0.75450 | 0.75870 | — | 0.00564 | 0.0012% | — | sem_zona |
| 2026-12-21 10:06 | DOGE-USDT-SWAP | 0.04771 | 0.04794/0.04769 | 0.04791 | res 0.04870 (ha 6 candles) | 0.00043 | 0.0071% | B/compra@0.04784 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 10:06 | ARB-USDT-SWAP | 0.10593 | 0.10649/0.10560 | 0.10597 | res 0.11019 (ha 6 candles) | 0.00110 | 0.0066% | — | sem_zona |
| 2026-12-21 10:06 | WLD-USDT-SWAP | 0.23480 | 0.23770/0.23440 | 0.23600 | — | 0.00323 | 0.0058% | — | sem_zona |
| 2026-12-21 10:06 | SUI-USDT-SWAP | 0.56730 | 0.57200/0.56550 | 0.57070 | res 0.58720 (ha 6 candles) | 0.00589 | 0.0100% | — | invalidado_setup_B |
| 2026-12-21 10:06 | UNI-USDT-SWAP | 4.3460 | 4.4070/4.3420 | 4.3970 | — | 0.05343 | 0.0100% | — | invalidado_setup_B |
| 2026-12-21 10:06 | LINK-USDT-SWAP | 7.7120 | 7.7640/7.6980 | 7.7280 | — | 0.06636 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-21 11:06 | BTC-USDT-SWAP | 45138.7 | 45165.7/44902.7 | 45134.8 | res 46078.6 (ha 6 candles) | 393.91 | 0.0019% | B/compra@46176.6 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-21 11:06 | ETH-USDT-SWAP | 1490.9 | 1493.1/1478.7 | 1496.2 | — | 16.03 | 0.0064% | B/venda@1508.7 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-21 11:06 | SOL-USDT-SWAP | 57.76 | 57.81/57.45 | 57.87 | res 59.49 (ha 7 candles) | 0.52000 | 0.0021% | B/compra@58.53 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-21 11:06 | XRP-USDT-SWAP | 0.75360 | 0.75660/0.75050 | 0.75870 | — | 0.00549 | 0.0008% | — | sem_zona |
| 2026-12-21 11:06 | DOGE-USDT-SWAP | 0.04784 | 0.04796/0.04766 | 0.04791 | res 0.04870 (ha 7 candles) | 0.00042 | 0.0046% | B/compra@0.04784 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 11:06 | ARB-USDT-SWAP | 0.10572 | 0.10602/0.10502 | 0.10597 | res 0.11019 (ha 7 candles) | 0.00105 | 0.0044% | — | sem_zona |
| 2026-12-21 11:06 | WLD-USDT-SWAP | 0.23320 | 0.23520/0.23140 | 0.23600 | — | 0.00306 | 0.0099% | — | sem_zona |
| 2026-12-21 11:06 | SUI-USDT-SWAP | 0.56770 | 0.56890/0.56550 | 0.57070 | res 0.58720 (ha 7 candles) | 0.00568 | 0.0091% | — | sem_zona |
| 2026-12-21 11:06 | UNI-USDT-SWAP | 4.3240 | 4.3520/4.2900 | 4.3970 | — | 0.05436 | 0.0100% | — | sem_zona |
| 2026-12-21 11:06 | LINK-USDT-SWAP | 7.7370 | 7.7420/7.6810 | 7.7280 | — | 0.06514 | 0.0100% | B/venda@7.6920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 12:06 | BTC-USDT-SWAP | 45047.8 | 45349.4/44639.0 | 45134.8 | res 46078.6 (ha 7 candles) | 403.52 | 0.0002% | B/compra@46176.6 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-21 12:06 | ETH-USDT-SWAP | 1478.8 | 1494.9/1468.3 | 1496.2 | — | 16.40 | 0.0041% | B/venda@1508.7 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-21 12:06 | SOL-USDT-SWAP | 57.69 | 57.90/57.25 | 57.87 | res 59.49 (ha 8 candles) | 0.50786 | 0.0009% | B/compra@58.53 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-21 12:06 | XRP-USDT-SWAP | 0.75010 | 0.75470/0.74610 | 0.75870 | — | 0.00550 | -0.0005% | B/compra@0.74770 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 12:06 | DOGE-USDT-SWAP | 0.04781 | 0.04794/0.04743 | 0.04791 | res 0.04870 (ha 8 candles) | 0.00040 | 0.0031% | B/compra@0.04784 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-21 12:06 | ARB-USDT-SWAP | 0.10501 | 0.10574/0.10438 | 0.10597 | res 0.11019 (ha 8 candles) | 0.00105 | 0.0071% | — | sem_zona |
| 2026-12-21 12:06 | WLD-USDT-SWAP | 0.23440 | 0.23460/0.23210 | 0.23600 | — | 0.00291 | 0.0100% | — | sem_zona |
| 2026-12-21 12:06 | SUI-USDT-SWAP | 0.56760 | 0.56910/0.56350 | 0.57070 | res 0.58720 (ha 8 candles) | 0.00553 | 0.0091% | — | sem_zona |
| 2026-12-21 12:06 | UNI-USDT-SWAP | 4.3020 | 4.3480/4.2840 | 4.3970 | — | 0.05529 | 0.0100% | — | sem_zona |
| 2026-12-21 12:06 | LINK-USDT-SWAP | 7.7070 | 7.7500/7.6320 | 7.7280 | — | 0.06807 | 0.0100% | B/venda@7.6920 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 13:06 | BTC-USDT-SWAP | 45166.0 | 45288.0/44907.5 | 45166.0 | res 46078.6 (ha 8 candles) | 403.80 | -0.0000% | — | zona_expirada_setup_B |
| 2026-12-21 13:06 | ETH-USDT-SWAP | 1481.1 | 1484.5/1473.3 | 1481.1 | — | 16.15 | 0.0017% | B/venda@1508.7 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-21 13:06 | SOL-USDT-SWAP | 57.74 | 57.86/57.34 | 57.74 | res 59.49 (ha 9 candles) | 0.49857 | 0.0007% | B/compra@58.53 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-21 13:06 | XRP-USDT-SWAP | 0.74920 | 0.75210/0.74560 | 0.74920 | — | 0.00559 | 0.0001% | B/compra@0.74770 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 13:06 | DOGE-USDT-SWAP | 0.04778 | 0.04796/0.04757 | 0.04778 | res 0.04870 (ha 9 candles) | 0.00040 | 0.0026% | — | zona_expirada_setup_B |
| 2026-12-21 13:06 | ARB-USDT-SWAP | 0.10363 | 0.10553/0.10353 | 0.10363 | res 0.11019 (ha 9 candles) | 0.00114 | 0.0048% | B/compra@0.10323 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 13:06 | WLD-USDT-SWAP | 0.23540 | 0.23630/0.23360 | 0.23540 | — | 0.00294 | 0.0100% | — | sem_zona |
| 2026-12-21 13:06 | SUI-USDT-SWAP | 0.56640 | 0.56970/0.56420 | 0.56640 | res 0.58720 (ha 9 candles) | 0.00541 | 0.0088% | — | sem_zona |
| 2026-12-21 13:06 | UNI-USDT-SWAP | 4.2970 | 4.3230/4.2800 | 4.2970 | — | 0.05564 | 0.0085% | — | sem_zona |
| 2026-12-21 13:06 | LINK-USDT-SWAP | 7.7020 | 7.7310/7.6840 | 7.7020 | — | 0.06743 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-21 14:06 | BTC-USDT-SWAP | 45220.4 | 45458.0/44932.5 | 45166.0 | res 46078.6 (ha 9 candles) | 388.49 | 0.0012% | — | sem_zona |
| 2026-12-21 14:06 | ETH-USDT-SWAP | 1483.7 | 1489.1/1476.1 | 1481.1 | — | 14.99 | 0.0006% | B/venda@1508.7 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-21 14:06 | SOL-USDT-SWAP | 57.64 | 57.88/57.41 | 57.74 | res 59.49 (ha 10 candles) | 0.48571 | 0.0010% | B/compra@58.53 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-21 14:06 | XRP-USDT-SWAP | 0.75490 | 0.75580/0.74810 | 0.74920 | — | 0.00549 | -0.0007% | — | descartado_rr_baixo_setup_B |
| 2026-12-21 14:06 | DOGE-USDT-SWAP | 0.04789 | 0.04802/0.04763 | 0.04778 | res 0.04870 (ha 10 candles) | 0.00038 | 0.0019% | B/compra@0.04769 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 14:06 | ARB-USDT-SWAP | 0.10371 | 0.10395/0.10311 | 0.10363 | res 0.11019 (ha 10 candles) | 0.00109 | 0.0038% | — | confirmado_calibracao_setup_B |
| 2026-12-21 14:06 | WLD-USDT-SWAP | 0.23230 | 0.23700/0.23080 | 0.23540 | — | 0.00318 | 0.0100% | — | sem_zona |
| 2026-12-21 14:06 | SUI-USDT-SWAP | 0.56560 | 0.56800/0.56290 | 0.56640 | res 0.58720 (ha 10 candles) | 0.00530 | 0.0090% | — | sem_zona |
| 2026-12-21 14:06 | UNI-USDT-SWAP | 4.3010 | 4.3080/4.2720 | 4.2970 | — | 0.05307 | 0.0028% | — | sem_zona |
| 2026-12-21 14:06 | LINK-USDT-SWAP | 7.6830 | 7.7090/7.6520 | 7.7020 | — | 0.06464 | 0.0100% | B/venda@7.6710 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 15:06 | BTC-USDT-SWAP | 44849.8 | 45249.9/44800.0 | 45166.0 | res 46078.6 (ha 10 candles) | 398.46 | 0.0025% | — | sem_zona |
| 2026-12-21 15:06 | ETH-USDT-SWAP | 1478.8 | 1486.2/1475.2 | 1481.1 | — | 14.60 | -0.0000% | — | zona_expirada_setup_B |
| 2026-12-21 15:06 | SOL-USDT-SWAP | 57.20 | 57.72/57.06 | 57.74 | res 59.49 (ha 11 candles) | 0.49429 | 0.0016% | — | zona_expirada_setup_B |
| 2026-12-21 15:06 | XRP-USDT-SWAP | 0.74920 | 0.75540/0.74830 | 0.74920 | — | 0.00569 | -0.0021% | — | sem_zona |
| 2026-12-21 15:06 | DOGE-USDT-SWAP | 0.04768 | 0.04798/0.04759 | 0.04778 | res 0.04870 (ha 11 candles) | 0.00039 | 0.0001% | B/compra@0.04769 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 15:06 | ARB-USDT-SWAP | 0.10359 | 0.10411/0.10341 | 0.10363 | res 0.11019 (ha 11 candles) | 0.00109 | 0.0016% | — | sem_zona |
| 2026-12-21 15:06 | WLD-USDT-SWAP | 0.23210 | 0.23310/0.23130 | 0.23540 | — | 0.00308 | 0.0074% | — | sem_zona |
| 2026-12-21 15:06 | SUI-USDT-SWAP | 0.56090 | 0.56600/0.56020 | 0.56640 | res 0.58720 (ha 11 candles) | 0.00550 | 0.0085% | B/compra@0.56080 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 15:06 | UNI-USDT-SWAP | 4.2630 | 4.3040/4.2620 | 4.2970 | — | 0.05343 | 0.0025% | — | sem_zona |
| 2026-12-21 15:06 | LINK-USDT-SWAP | 7.6350 | 7.6860/7.6220 | 7.7020 | — | 0.06400 | 0.0100% | — | confirmado_calibracao_setup_B |
| 2026-12-21 16:06 | BTC-USDT-SWAP | 44806.2 | 44908.6/44714.4 | 45166.0 | res 46078.6 (ha 11 candles) | 383.20 | 0.0042% | — | sem_zona |
| 2026-12-21 16:06 | ETH-USDT-SWAP | 1474.0 | 1482.6/1473.7 | 1481.1 | — | 14.48 | -0.0011% | B/venda@1479.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 16:06 | SOL-USDT-SWAP | 57.19 | 57.52/57.15 | 57.74 | res 59.49 (ha 12 candles) | 0.49286 | 0.0022% | — | sem_zona |
| 2026-12-21 16:06 | XRP-USDT-SWAP | 0.75060 | 0.75320/0.74910 | 0.74920 | — | 0.00563 | -0.0024% | — | sem_zona |
| 2026-12-21 16:06 | DOGE-USDT-SWAP | 0.04766 | 0.04794/0.04766 | 0.04778 | res 0.04870 (ha 12 candles) | 0.00039 | -0.0006% | B/compra@0.04769 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-21 16:06 | ARB-USDT-SWAP | 0.10374 | 0.10397/0.10305 | 0.10363 | res 0.11019 (ha 12 candles) | 0.00108 | 0.0009% | — | sem_zona |
| 2026-12-21 16:06 | WLD-USDT-SWAP | 0.23160 | 0.23270/0.23160 | 0.23540 | — | 0.00288 | 0.0041% | — | sem_zona |
| 2026-12-21 16:06 | SUI-USDT-SWAP | 0.56190 | 0.56370/0.56050 | 0.56640 | res 0.58720 (ha 12 candles) | 0.00546 | 0.0063% | B/compra@0.56080 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 16:06 | UNI-USDT-SWAP | 4.2700 | 4.2960/4.2600 | 4.2970 | — | 0.05271 | 0.0032% | — | sem_zona |
| 2026-12-21 16:06 | LINK-USDT-SWAP | 7.6560 | 7.6860/7.6320 | 7.7020 | — | 0.06443 | 0.0100% | B/venda@7.6920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 17:06 | BTC-USDT-SWAP | 44791.0 | 44876.2/44680.0 | 44791.0 | res 45458.0 (ha 3 candles) | 375.21 | 0.0047% | — | sem_zona |
| 2026-12-21 17:06 | ETH-USDT-SWAP | 1477.7 | 1480.6/1471.2 | 1477.7 | — | 14.31 | -0.0012% | B/venda@1479.0 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 17:06 | SOL-USDT-SWAP | 57.17 | 57.43/57.08 | 57.17 | res 59.49 (ha 13 candles) | 0.48929 | 0.0050% | — | sem_zona |
| 2026-12-21 17:06 | XRP-USDT-SWAP | 0.74980 | 0.75110/0.74610 | 0.74980 | — | 0.00575 | -0.0034% | — | sem_zona |
| 2026-12-21 17:06 | DOGE-USDT-SWAP | 0.04744 | 0.04780/0.04737 | 0.04744 | res 0.04802 (ha 3 candles) | 0.00040 | -0.0011% | — | invalidado_setup_B |
| 2026-12-21 17:06 | ARB-USDT-SWAP | 0.10371 | 0.10424/0.10351 | 0.10371 | res 0.11019 (ha 13 candles) | 0.00108 | -0.0018% | — | sem_zona |
| 2026-12-21 17:06 | WLD-USDT-SWAP | 0.23040 | 0.23260/0.23010 | 0.23040 | — | 0.00281 | 0.0029% | — | sem_zona |
| 2026-12-21 17:06 | SUI-USDT-SWAP | 0.56050 | 0.56390/0.55910 | 0.56050 | res 0.58720 (ha 13 candles) | 0.00546 | 0.0048% | B/compra@0.56080 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-21 17:06 | UNI-USDT-SWAP | 4.2610 | 4.2860/4.2540 | 4.2610 | — | 0.05100 | 0.0051% | — | sem_zona |
| 2026-12-21 17:06 | LINK-USDT-SWAP | 7.6470 | 7.6800/7.6280 | 7.6470 | — | 0.06393 | 0.0100% | — | confirmado_calibracao_setup_B |
| 2026-12-21 18:06 | BTC-USDT-SWAP | 44685.0 | 44818.2/44423.0 | 44791.0 | res 45458.0 (ha 4 candles) | 375.02 | 0.0038% | — | sem_zona |
| 2026-12-21 18:06 | ETH-USDT-SWAP | 1470.3 | 1478.3/1457.1 | 1477.7 | — | 14.72 | -0.0006% | B/venda@1479.0 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-21 18:06 | SOL-USDT-SWAP | 56.98 | 57.23/56.55 | 57.17 | res 59.49 (ha 14 candles) | 0.50929 | 0.0065% | B/compra@56.79 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 18:06 | XRP-USDT-SWAP | 0.74760 | 0.75090/0.74300 | 0.74980 | — | 0.00598 | -0.0025% | — | sem_zona |
| 2026-12-21 18:06 | DOGE-USDT-SWAP | 0.04719 | 0.04747/0.04690 | 0.04744 | res 0.04802 (ha 4 candles) | 0.00041 | -0.0015% | B/compra@0.04722 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 18:06 | ARB-USDT-SWAP | 0.10244 | 0.10373/0.10188 | 0.10371 | res 0.11019 (ha 14 candles) | 0.00113 | -0.0005% | — | sem_zona |
| 2026-12-21 18:06 | WLD-USDT-SWAP | 0.23030 | 0.23110/0.22810 | 0.23040 | — | 0.00284 | 0.0007% | — | sem_zona |
| 2026-12-21 18:06 | SUI-USDT-SWAP | 0.55890 | 0.56100/0.55390 | 0.56050 | res 0.58720 (ha 14 candles) | 0.00552 | 0.0032% | — | invalidado_setup_B |
| 2026-12-21 18:06 | UNI-USDT-SWAP | 4.2580 | 4.2700/4.2190 | 4.2610 | — | 0.05093 | 0.0085% | — | sem_zona |
| 2026-12-21 18:06 | LINK-USDT-SWAP | 7.6050 | 7.6520/7.5560 | 7.6470 | — | 0.06621 | 0.0100% | B/venda@7.5850 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 19:06 | BTC-USDT-SWAP | 44895.3 | 44941.2/44645.6 | 44791.0 | res 45458.0 (ha 5 candles) | 375.81 | 0.0014% | — | sem_zona |
| 2026-12-21 19:06 | ETH-USDT-SWAP | 1476.6 | 1478.5/1469.2 | 1477.7 | — | 14.86 | 0.0001% | — | zona_expirada_setup_B |
| 2026-12-21 19:06 | SOL-USDT-SWAP | 57.56 | 57.62/56.95 | 57.17 | res 59.49 (ha 15 candles) | 0.53500 | 0.0053% | B/compra@56.79 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-21 19:06 | XRP-USDT-SWAP | 0.75150 | 0.75190/0.74690 | 0.74980 | — | 0.00617 | -0.0004% | — | sem_zona |
| 2026-12-21 19:06 | DOGE-USDT-SWAP | 0.04762 | 0.04767/0.04718 | 0.04744 | res 0.04802 (ha 5 candles) | 0.00043 | -0.0009% | — | descartado_rr_baixo_setup_B |
| 2026-12-21 19:06 | ARB-USDT-SWAP | 0.10347 | 0.10353/0.10240 | 0.10371 | res 0.11019 (ha 15 candles) | 0.00114 | -0.0022% | — | sem_zona |
| 2026-12-21 19:06 | WLD-USDT-SWAP | 0.23160 | 0.23240/0.23020 | 0.23040 | — | 0.00273 | -0.0021% | — | sem_zona |
| 2026-12-21 19:06 | SUI-USDT-SWAP | 0.56190 | 0.56240/0.55860 | 0.56050 | res 0.58720 (ha 15 candles) | 0.00552 | 0.0025% | — | sem_zona |
| 2026-12-21 19:06 | UNI-USDT-SWAP | 4.2780 | 4.2940/4.2530 | 4.2610 | — | 0.05086 | 0.0084% | — | sem_zona |
| 2026-12-21 19:06 | LINK-USDT-SWAP | 7.6500 | 7.6580/7.6040 | 7.6470 | — | 0.06729 | 0.0100% | B/venda@7.5850 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-21 20:06 | BTC-USDT-SWAP | 45100.1 | 45243.2/44882.0 | 44791.0 | res 45458.0 (ha 6 candles) | 348.93 | -0.0009% | — | sem_zona |
| 2026-12-21 20:06 | ETH-USDT-SWAP | 1484.4 | 1496.6/1476.0 | 1477.7 | — | 13.69 | 0.0019% | B/venda@1489.9 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 20:06 | SOL-USDT-SWAP | 57.96 | 58.23/57.55 | 57.17 | res 59.49 (ha 16 candles) | 0.48857 | 0.0041% | B/compra@56.79 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-21 20:06 | XRP-USDT-SWAP | 0.75390 | 0.75750/0.75130 | 0.74980 | — | 0.00588 | -0.0001% | — | sem_zona |
| 2026-12-21 20:06 | DOGE-USDT-SWAP | 0.04772 | 0.04797/0.04761 | 0.04744 | res 0.04802 (ha 6 candles) | 0.00040 | -0.0009% | B/compra@0.04784 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 20:06 | ARB-USDT-SWAP | 0.10365 | 0.10487/0.10334 | 0.10371 | res 0.11019 (ha 16 candles) | 0.00114 | -0.0050% | — | sem_zona |
| 2026-12-21 20:06 | WLD-USDT-SWAP | 0.23640 | 0.23910/0.23160 | 0.23040 | — | 0.00311 | -0.0118% | — | sem_zona |
| 2026-12-21 20:06 | SUI-USDT-SWAP | 0.56360 | 0.56620/0.56180 | 0.56050 | res 0.58720 (ha 16 candles) | 0.00510 | 0.0029% | — | sem_zona |
| 2026-12-21 20:06 | UNI-USDT-SWAP | 4.3010 | 4.3260/4.2760 | 4.2610 | — | 0.04821 | 0.0095% | — | sem_zona |
| 2026-12-21 20:06 | LINK-USDT-SWAP | 7.6840 | 7.7250/7.6480 | 7.6470 | — | 0.06386 | 0.0100% | B/venda@7.5850 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-21 21:06 | BTC-USDT-SWAP | 45028.1 | 45100.0/44829.4 | 45028.1 | res 45458.0 (ha 7 candles) | 355.04 | -0.0018% | — | sem_zona |
| 2026-12-21 21:06 | ETH-USDT-SWAP | 1486.8 | 1488.7/1477.7 | 1486.8 | — | 13.77 | 0.0034% | B/venda@1489.9 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 21:06 | SOL-USDT-SWAP | 58.01 | 58.10/57.76 | 58.01 | res 59.49 (ha 17 candles) | 0.49214 | 0.0054% | B/compra@56.79 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-21 21:06 | XRP-USDT-SWAP | 0.75390 | 0.75490/0.75070 | 0.75390 | — | 0.00594 | 0.0010% | — | sem_zona |
| 2026-12-21 21:06 | DOGE-USDT-SWAP | 0.04772 | 0.04778/0.04753 | 0.04772 | res 0.04802 (ha 7 candles) | 0.00039 | -0.0014% | — | invalidado_setup_B |
| 2026-12-21 21:06 | ARB-USDT-SWAP | 0.10368 | 0.10392/0.10336 | 0.10368 | res 0.11019 (ha 17 candles) | 0.00111 | -0.0043% | — | sem_zona |
| 2026-12-21 21:06 | WLD-USDT-SWAP | 0.23920 | 0.24040/0.23550 | 0.23920 | — | 0.00327 | -0.0206% | B/venda@0.23930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 21:06 | SUI-USDT-SWAP | 0.55940 | 0.56360/0.55780 | 0.55940 | res 0.58720 (ha 17 candles) | 0.00528 | 0.0039% | B/compra@0.55570 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 21:06 | UNI-USDT-SWAP | 4.2880 | 4.3060/4.2720 | 4.2880 | — | 0.04743 | 0.0067% | — | sem_zona |
| 2026-12-21 21:06 | LINK-USDT-SWAP | 7.6910 | 7.7010/7.6620 | 7.6910 | — | 0.06421 | 0.0100% | B/venda@7.5850 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-21 22:06 | BTC-USDT-SWAP | 45004.3 | 45150.0/44932.1 | 45028.1 | res 45458.0 (ha 8 candles) | 350.01 | -0.0005% | — | sem_zona |
| 2026-12-21 22:06 | ETH-USDT-SWAP | 1484.3 | 1490.0/1481.9 | 1486.8 | — | 13.71 | 0.0048% | — | confirmado_calibracao_setup_B |
| 2026-12-21 22:06 | SOL-USDT-SWAP | 57.82 | 58.27/57.79 | 58.01 | res 59.49 (ha 18 candles) | 0.50214 | 0.0081% | B/compra@56.79 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-21 22:06 | XRP-USDT-SWAP | 0.75220 | 0.75580/0.75210 | 0.75390 | — | 0.00584 | 0.0037% | — | sem_zona |
| 2026-12-21 22:06 | DOGE-USDT-SWAP | 0.04747 | 0.04776/0.04747 | 0.04772 | res 0.04802 (ha 8 candles) | 0.00038 | 0.0009% | B/compra@0.04722 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 22:06 | ARB-USDT-SWAP | 0.10344 | 0.10372/0.10273 | 0.10368 | res 0.11019 (ha 18 candles) | 0.00111 | -0.0076% | B/compra@0.10323 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 22:06 | WLD-USDT-SWAP | 0.23750 | 0.24070/0.23740 | 0.23920 | — | 0.00336 | -0.0294% | — | descartado_rr_baixo_setup_B |
| 2026-12-21 22:06 | SUI-USDT-SWAP | 0.55690 | 0.56020/0.55640 | 0.55940 | res 0.58720 (ha 18 candles) | 0.00496 | 0.0050% | B/compra@0.55570 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 22:06 | UNI-USDT-SWAP | 4.2750 | 4.3110/4.2750 | 4.2880 | — | 0.04671 | 0.0029% | — | sem_zona |
| 2026-12-21 22:06 | LINK-USDT-SWAP | 7.6730 | 7.7080/7.6680 | 7.6910 | — | 0.06329 | 0.0100% | B/venda@7.5850 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-21 23:06 | BTC-USDT-SWAP | 45063.9 | 45160.0/44786.2 | 45028.1 | res 45243.2 (ha 3 candles) | 346.79 | 0.0019% | — | sem_zona |
| 2026-12-21 23:06 | ETH-USDT-SWAP | 1487.5 | 1490.9/1476.0 | 1486.8 | — | 13.59 | 0.0052% | B/venda@1497.5 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 23:06 | SOL-USDT-SWAP | 57.61 | 57.82/57.36 | 58.01 | res 59.49 (ha 19 candles) | 0.50214 | 0.0100% | B/compra@56.79 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-21 23:06 | XRP-USDT-SWAP | 0.75170 | 0.75340/0.74890 | 0.75390 | — | 0.00579 | 0.0051% | B/compra@0.74770 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-21 23:06 | DOGE-USDT-SWAP | 0.04742 | 0.04752/0.04715 | 0.04772 | res 0.04797 (ha 3 candles) | 0.00038 | 0.0033% | B/compra@0.04722 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 23:06 | ARB-USDT-SWAP | 0.10303 | 0.10343/0.10252 | 0.10368 | res 0.10487 (ha 3 candles) | 0.00110 | -0.0086% | B/compra@0.10323 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-21 23:06 | WLD-USDT-SWAP | 0.23610 | 0.23820/0.23480 | 0.23920 | — | 0.00344 | -0.0288% | — | sem_zona |
| 2026-12-21 23:06 | SUI-USDT-SWAP | 0.55520 | 0.55690/0.55320 | 0.55940 | res 0.56620 (ha 3 candles) | 0.00489 | 0.0059% | B/compra@0.55570 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-21 23:06 | UNI-USDT-SWAP | 4.2820 | 4.2910/4.2550 | 4.2880 | — | 0.04486 | -0.0038% | — | sem_zona |
| 2026-12-21 23:06 | LINK-USDT-SWAP | 7.6710 | 7.6930/7.6440 | 7.6910 | — | 0.06243 | 0.0099% | B/venda@7.5850 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-22 00:06 | BTC-USDT-SWAP | 45452.9 | 45608.1/45000.0 | 45028.1 | res 45243.2 (ha 4 candles) | 374.44 | 0.0026% | A/compra@45243.2 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-22 00:06 | ETH-USDT-SWAP | 1503.4 | 1507.0/1485.2 | 1486.8 | — | 14.39 | 0.0053% | — | invalidado_setup_B |
| 2026-12-22 00:06 | SOL-USDT-SWAP | 57.92 | 58.19/57.44 | 58.01 | res 59.49 (ha 20 candles) | 0.53143 | 0.0100% | B/compra@56.79 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-22 00:06 | XRP-USDT-SWAP | 0.75350 | 0.75750/0.75040 | 0.75390 | — | 0.00598 | 0.0064% | B/compra@0.74770 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-22 00:06 | DOGE-USDT-SWAP | 0.04778 | 0.04796/0.04735 | 0.04772 | res 0.04797 (ha 4 candles) | 0.00040 | 0.0041% | B/compra@0.04722 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-22 00:06 | ARB-USDT-SWAP | 0.10332 | 0.10403/0.10278 | 0.10368 | res 0.10487 (ha 4 candles) | 0.00113 | -0.0105% | B/compra@0.10323 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-22 00:06 | WLD-USDT-SWAP | 0.23720 | 0.23850/0.23430 | 0.23920 | — | 0.00351 | -0.0262% | — | sem_zona |
| 2026-12-22 00:06 | SUI-USDT-SWAP | 0.55940 | 0.56210/0.55490 | 0.55940 | res 0.56620 (ha 4 candles) | 0.00494 | 0.0062% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 00:06 | UNI-USDT-SWAP | 4.3310 | 4.3490/4.2780 | 4.2880 | — | 0.04529 | -0.0077% | — | sem_zona |
| 2026-12-22 00:06 | LINK-USDT-SWAP | 7.7180 | 7.7480/7.6620 | 7.6910 | — | 0.06386 | 0.0065% | B/venda@7.5850 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-22 01:06 | BTC-USDT-SWAP | 45834.4 | 45865.0/45418.0 | 45834.4 | res 45243.2 (ha 5 candles) | 387.59 | 0.0024% | A/compra@45243.2 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-22 01:06 | ETH-USDT-SWAP | 1507.5 | 1515.0/1502.1 | 1507.5 | — | 14.28 | 0.0070% | B/venda@1508.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 01:06 | SOL-USDT-SWAP | 58.13 | 58.31/57.87 | 58.13 | res 59.49 (ha 21 candles) | 0.53714 | 0.0100% | B/compra@56.79 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-22 01:06 | XRP-USDT-SWAP | 0.75640 | 0.75810/0.75320 | 0.75640 | — | 0.00589 | 0.0072% | B/compra@0.74770 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-22 01:06 | DOGE-USDT-SWAP | 0.04810 | 0.04817/0.04777 | 0.04810 | res 0.04797 (ha 5 candles) | 0.00041 | 0.0058% | B/compra@0.04722 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-22 01:06 | ARB-USDT-SWAP | 0.10375 | 0.10391/0.10326 | 0.10375 | res 0.10487 (ha 5 candles) | 0.00110 | -0.0156% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 01:06 | WLD-USDT-SWAP | 0.23790 | 0.24040/0.23680 | 0.23790 | — | 0.00349 | -0.0265% | — | sem_zona |
| 2026-12-22 01:06 | SUI-USDT-SWAP | 0.56200 | 0.56280/0.55910 | 0.56200 | res 0.56620 (ha 5 candles) | 0.00496 | 0.0064% | B/compra@0.56080 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 01:06 | UNI-USDT-SWAP | 4.3470 | 4.3770/4.3270 | 4.3470 | — | 0.04443 | -0.0065% | — | sem_zona |
| 2026-12-22 01:06 | LINK-USDT-SWAP | 7.7230 | 7.7620/7.7120 | 7.7230 | — | 0.06307 | 0.0037% | B/venda@7.5850 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-22 02:06 | BTC-USDT-SWAP | 45599.9 | 45888.8/45555.2 | 45834.4 | res 45243.2 (ha 6 candles) | 360.67 | 0.0022% | A/compra@45243.2 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-22 02:06 | ETH-USDT-SWAP | 1490.9 | 1508.0/1488.4 | 1507.5 | — | 13.78 | 0.0072% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 02:06 | SOL-USDT-SWAP | 57.81 | 58.23/57.77 | 58.13 | res 59.49 (ha 22 candles) | 0.52357 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-22 02:06 | XRP-USDT-SWAP | 0.75420 | 0.75930/0.75350 | 0.75640 | — | 0.00569 | 0.0074% | B/compra@0.74770 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-22 02:06 | DOGE-USDT-SWAP | 0.04792 | 0.04823/0.04789 | 0.04810 | res 0.04797 (ha 6 candles) | 0.00040 | 0.0044% | B/compra@0.04722 (1t/3c) | zona_mapeada_setup_B |
| 2026-12-22 02:06 | ARB-USDT-SWAP | 0.10322 | 0.10424/0.10315 | 0.10375 | res 0.10487 (ha 6 candles) | 0.00108 | -0.0182% | — | sem_zona |
| 2026-12-22 02:06 | WLD-USDT-SWAP | 0.24030 | 0.24230/0.23720 | 0.23790 | — | 0.00368 | -0.0286% | — | sem_zona |
| 2026-12-22 02:06 | SUI-USDT-SWAP | 0.55920 | 0.56350/0.55890 | 0.56200 | res 0.56620 (ha 6 candles) | 0.00489 | 0.0044% | — | invalidado_setup_B |
| 2026-12-22 02:06 | UNI-USDT-SWAP | 4.2990 | 4.3610/4.2970 | 4.3470 | — | 0.04443 | -0.0053% | — | sem_zona |
| 2026-12-22 02:06 | LINK-USDT-SWAP | 7.6540 | 7.7350/7.6510 | 7.7230 | — | 0.06064 | 0.0032% | — | zona_expirada_setup_B |
| 2026-12-22 03:06 | BTC-USDT-SWAP | 44778.8 | 45631.5/44692.8 | 45834.4 | res 45243.2 (ha 7 candles) | 400.54 | 0.0033% | — | invalidado_setup_A |
| 2026-12-22 03:06 | ETH-USDT-SWAP | 1459.8 | 1493.1/1453.2 | 1507.5 | — | 15.83 | 0.0060% | B/venda@1467.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 03:06 | SOL-USDT-SWAP | 56.75 | 57.84/56.55 | 58.13 | res 59.49 (ha 23 candles) | 0.57857 | 0.0100% | — | sem_zona |
| 2026-12-22 03:06 | XRP-USDT-SWAP | 0.74190 | 0.75430/0.73890 | 0.75640 | — | 0.00633 | 0.0051% | — | invalidado_setup_B |
| 2026-12-22 03:06 | DOGE-USDT-SWAP | 0.04710 | 0.04792/0.04692 | 0.04810 | res 0.04797 (ha 7 candles) | 0.00044 | 0.0032% | — | invalidado_setup_B |
| 2026-12-22 03:06 | ARB-USDT-SWAP | 0.10179 | 0.10324/0.10121 | 0.10375 | res 0.10487 (ha 7 candles) | 0.00109 | -0.0153% | — | sem_zona |
| 2026-12-22 03:06 | WLD-USDT-SWAP | 0.24160 | 0.24160/0.23820 | 0.23790 | — | 0.00373 | -0.0263% | — | sem_zona |
| 2026-12-22 03:06 | SUI-USDT-SWAP | 0.55030 | 0.55920/0.54790 | 0.56200 | res 0.56620 (ha 7 candles) | 0.00531 | 0.0027% | — | sem_zona |
| 2026-12-22 03:06 | UNI-USDT-SWAP | 4.1990 | 4.2980/4.1810 | 4.3470 | — | 0.04979 | 0.0007% | B/venda@4.1730 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 03:06 | LINK-USDT-SWAP | 7.5360 | 7.6640/7.5150 | 7.7230 | — | 0.06793 | 0.0044% | — | sem_zona |
| 2026-12-22 04:06 | BTC-USDT-SWAP | 44830.2 | 44989.1/44609.0 | 45834.4 | res 45243.2 (ha 8 candles) | 390.16 | 0.0025% | — | sem_zona |
| 2026-12-22 04:06 | ETH-USDT-SWAP | 1454.7 | 1467.4/1448.0 | 1507.5 | — | 16.29 | 0.0049% | — | confirmado_calibracao_setup_B |
| 2026-12-22 04:06 | SOL-USDT-SWAP | 56.70 | 57.01/56.56 | 58.13 | res 58.31 (ha 3 candles) | 0.57714 | 0.0100% | — | sem_zona |
| 2026-12-22 04:06 | XRP-USDT-SWAP | 0.73850 | 0.74460/0.73680 | 0.75640 | — | 0.00634 | 0.0022% | — | sem_zona |
| 2026-12-22 04:06 | DOGE-USDT-SWAP | 0.04687 | 0.04723/0.04664 | 0.04810 | res 0.04797 (ha 8 candles) | 0.00045 | 0.0014% | — | sem_zona |
| 2026-12-22 04:06 | ARB-USDT-SWAP | 0.10127 | 0.10216/0.10086 | 0.10375 | res 0.10487 (ha 8 candles) | 0.00112 | -0.0150% | — | sem_zona |
| 2026-12-22 04:06 | WLD-USDT-SWAP | 0.24030 | 0.24230/0.23840 | 0.23790 | — | 0.00356 | -0.0265% | — | sem_zona |
| 2026-12-22 04:06 | SUI-USDT-SWAP | 0.54930 | 0.55180/0.54750 | 0.56200 | res 0.56620 (ha 8 candles) | 0.00525 | 0.0015% | — | sem_zona |
| 2026-12-22 04:06 | UNI-USDT-SWAP | 4.1850 | 4.2150/4.1670 | 4.3470 | — | 0.05064 | 0.0061% | — | confirmado_calibracao_setup_B |
| 2026-12-22 04:06 | LINK-USDT-SWAP | 7.5080 | 7.5510/7.4860 | 7.7230 | — | 0.06850 | 0.0079% | — | sem_zona |
| 2026-12-22 05:06 | BTC-USDT-SWAP | 44929.9 | 44970.0/44702.1 | 44929.9 | res 45888.8 (ha 3 candles) | 377.16 | 0.0009% | — | sem_zona |
| 2026-12-22 05:06 | ETH-USDT-SWAP | 1452.0 | 1455.7/1444.0 | 1452.0 | — | 16.33 | 0.0029% | B/compra@1450.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 05:06 | SOL-USDT-SWAP | 56.96 | 57.04/56.44 | 56.96 | res 58.31 (ha 4 candles) | 0.57286 | 0.0080% | — | sem_zona |
| 2026-12-22 05:06 | XRP-USDT-SWAP | 0.74200 | 0.74200/0.73660 | 0.74200 | — | 0.00621 | 0.0013% | — | sem_zona |
| 2026-12-22 05:06 | DOGE-USDT-SWAP | 0.04702 | 0.04717/0.04673 | 0.04702 | res 0.04823 (ha 3 candles) | 0.00046 | 0.0001% | — | sem_zona |
| 2026-12-22 05:06 | ARB-USDT-SWAP | 0.10108 | 0.10129/0.10054 | 0.10108 | res 0.10424 (ha 3 candles) | 0.00112 | -0.0112% | — | sem_zona |
| 2026-12-22 05:06 | WLD-USDT-SWAP | 0.24110 | 0.24390/0.23840 | 0.24110 | — | 0.00383 | -0.0234% | — | sem_zona |
| 2026-12-22 05:06 | SUI-USDT-SWAP | 0.55100 | 0.55110/0.54710 | 0.55100 | res 0.56350 (ha 3 candles) | 0.00512 | 0.0009% | — | sem_zona |
| 2026-12-22 05:06 | UNI-USDT-SWAP | 4.1940 | 4.1980/4.1660 | 4.1940 | — | 0.04993 | 0.0100% | — | sem_zona |
| 2026-12-22 05:06 | LINK-USDT-SWAP | 7.5220 | 7.5240/7.4740 | 7.5220 | — | 0.06750 | 0.0100% | — | sem_zona |
| 2026-12-22 06:06 | BTC-USDT-SWAP | 45522.9 | 45639.0/44803.1 | 44929.9 | res 45888.8 (ha 4 candles) | 422.99 | 0.0013% | B/compra@45610.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 06:06 | ETH-USDT-SWAP | 1474.8 | 1478.0/1446.8 | 1452.0 | — | 17.93 | 0.0036% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 06:06 | SOL-USDT-SWAP | 57.49 | 57.62/56.67 | 56.96 | res 58.31 (ha 5 candles) | 0.61429 | 0.0047% | — | sem_zona |
| 2026-12-22 06:06 | XRP-USDT-SWAP | 0.74780 | 0.74900/0.74030 | 0.74200 | — | 0.00654 | 0.0008% | — | sem_zona |
| 2026-12-22 06:06 | DOGE-USDT-SWAP | 0.04763 | 0.04772/0.04691 | 0.04702 | res 0.04823 (ha 4 candles) | 0.00050 | 0.0001% | B/compra@0.04784 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 06:06 | ARB-USDT-SWAP | 0.10192 | 0.10215/0.10051 | 0.10108 | res 0.10424 (ha 4 candles) | 0.00117 | -0.0111% | — | sem_zona |
| 2026-12-22 06:06 | WLD-USDT-SWAP | 0.24830 | 0.25070/0.23930 | 0.24110 | — | 0.00456 | -0.0276% | — | sem_zona |
| 2026-12-22 06:06 | SUI-USDT-SWAP | 0.55730 | 0.55790/0.54920 | 0.55100 | res 0.56350 (ha 4 candles) | 0.00551 | -0.0001% | B/compra@0.55570 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 06:06 | UNI-USDT-SWAP | 4.2620 | 4.2700/4.1800 | 4.1940 | — | 0.05379 | 0.0100% | — | sem_zona |
| 2026-12-22 06:06 | LINK-USDT-SWAP | 7.6260 | 7.6360/7.5050 | 7.5220 | — | 0.07300 | 0.0100% | B/venda@7.6710 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 07:06 | BTC-USDT-SWAP | 45355.8 | 45664.8/45263.8 | 44929.9 | res 45888.8 (ha 5 candles) | 437.62 | 0.0027% | — | invalidado_setup_B |
| 2026-12-22 07:06 | ETH-USDT-SWAP | 1466.2 | 1478.5/1461.2 | 1452.0 | — | 18.49 | 0.0035% | B/venda@1479.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 07:06 | SOL-USDT-SWAP | 57.28 | 57.74/57.24 | 56.96 | res 58.31 (ha 6 candles) | 0.62500 | 0.0021% | — | sem_zona |
| 2026-12-22 07:06 | XRP-USDT-SWAP | 0.74670 | 0.75110/0.74630 | 0.74200 | — | 0.00653 | 0.0005% | — | sem_zona |
| 2026-12-22 07:06 | DOGE-USDT-SWAP | 0.04752 | 0.04779/0.04741 | 0.04702 | res 0.04823 (ha 5 candles) | 0.00049 | 0.0009% | — | invalidado_setup_B |
| 2026-12-22 07:06 | ARB-USDT-SWAP | 0.10192 | 0.10288/0.10184 | 0.10108 | res 0.10424 (ha 5 candles) | 0.00120 | -0.0072% | — | sem_zona |
| 2026-12-22 07:06 | WLD-USDT-SWAP | 0.25590 | 0.25940/0.24660 | 0.24110 | — | 0.00530 | -0.0324% | — | sem_zona |
| 2026-12-22 07:06 | SUI-USDT-SWAP | 0.55610 | 0.56030/0.55590 | 0.55100 | res 0.56350 (ha 5 candles) | 0.00549 | -0.0003% | B/compra@0.55570 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-22 07:06 | UNI-USDT-SWAP | 4.2630 | 4.2940/4.2550 | 4.1940 | — | 0.05429 | 0.0100% | — | sem_zona |
| 2026-12-22 07:06 | LINK-USDT-SWAP | 7.5970 | 7.6620/7.5920 | 7.5220 | — | 0.07429 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 08:06 | BTC-USDT-SWAP | 45594.0 | 45738.3/45273.9 | 44929.9 | res 45888.8 (ha 6 candles) | 442.56 | 0.0048% | — | sem_zona |
| 2026-12-22 08:06 | ETH-USDT-SWAP | 1478.1 | 1484.5/1463.4 | 1452.0 | — | 18.48 | 0.0028% | B/venda@1479.0 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-22 08:06 | SOL-USDT-SWAP | 57.78 | 57.95/57.22 | 56.96 | res 58.31 (ha 7 candles) | 0.62857 | -0.0000% | — | sem_zona |
| 2026-12-22 08:06 | XRP-USDT-SWAP | 0.74970 | 0.75260/0.74600 | 0.74200 | — | 0.00644 | 0.0008% | — | sem_zona |
| 2026-12-22 08:06 | DOGE-USDT-SWAP | 0.04800 | 0.04801/0.04741 | 0.04702 | res 0.04823 (ha 6 candles) | 0.00049 | 0.0031% | B/compra@0.04769 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 08:06 | ARB-USDT-SWAP | 0.10212 | 0.10233/0.10132 | 0.10108 | res 0.10424 (ha 6 candles) | 0.00114 | -0.0057% | — | sem_zona |
| 2026-12-22 08:06 | WLD-USDT-SWAP | 0.26580 | 0.26630/0.25300 | 0.24110 | — | 0.00604 | -0.0323% | B/venda@0.26540 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 08:06 | SUI-USDT-SWAP | 0.56190 | 0.56190/0.55470 | 0.55100 | res 0.56350 (ha 6 candles) | 0.00549 | 0.0001% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 08:06 | UNI-USDT-SWAP | 4.2770 | 4.2910/4.2360 | 4.1940 | — | 0.05457 | 0.0100% | — | sem_zona |
| 2026-12-22 08:06 | LINK-USDT-SWAP | 7.6550 | 7.6620/7.5820 | 7.5220 | — | 0.07314 | 0.0100% | B/venda@7.6920 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 09:06 | BTC-USDT-SWAP | 45254.9 | 45640.0/45213.7 | 45254.9 | res 45888.8 (ha 7 candles) | 451.90 | 0.0053% | — | sem_zona |
| 2026-12-22 09:06 | ETH-USDT-SWAP | 1466.8 | 1479.3/1464.8 | 1466.8 | — | 18.84 | 0.0019% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 09:06 | SOL-USDT-SWAP | 57.33 | 57.90/57.29 | 57.33 | res 58.31 (ha 8 candles) | 0.62429 | -0.0011% | — | sem_zona |
| 2026-12-22 09:06 | XRP-USDT-SWAP | 0.74340 | 0.75000/0.74330 | 0.74340 | — | 0.00656 | 0.0007% | — | sem_zona |
| 2026-12-22 09:06 | DOGE-USDT-SWAP | 0.04755 | 0.04811/0.04752 | 0.04755 | res 0.04823 (ha 7 candles) | 0.00050 | 0.0041% | — | invalidado_setup_B |
| 2026-12-22 09:06 | ARB-USDT-SWAP | 0.10071 | 0.10214/0.10058 | 0.10071 | res 0.10424 (ha 7 candles) | 0.00117 | -0.0070% | — | sem_zona |
| 2026-12-22 09:06 | WLD-USDT-SWAP | 0.24940 | 0.26820/0.24690 | 0.24940 | — | 0.00740 | -0.0307% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 09:06 | SUI-USDT-SWAP | 0.55620 | 0.56270/0.55560 | 0.55620 | res 0.56350 (ha 7 candles) | 0.00573 | -0.0007% | — | sem_zona |
| 2026-12-22 09:06 | UNI-USDT-SWAP | 4.2150 | 4.2820/4.2110 | 4.2150 | — | 0.05671 | 0.0100% | — | sem_zona |
| 2026-12-22 09:06 | LINK-USDT-SWAP | 7.5800 | 7.6680/7.5750 | 7.5800 | — | 0.07593 | 0.0100% | B/venda@7.6920 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-22 10:06 | BTC-USDT-SWAP | 45209.0 | 45538.0/45174.2 | 45254.9 | res 45888.8 (ha 8 candles) | 452.09 | 0.0066% | — | sem_zona |
| 2026-12-22 10:06 | ETH-USDT-SWAP | 1464.7 | 1473.7/1461.6 | 1466.8 | — | 18.23 | 0.0008% | B/venda@1467.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 10:06 | SOL-USDT-SWAP | 57.27 | 57.52/57.09 | 57.33 | res 58.31 (ha 9 candles) | 0.60643 | -0.0009% | — | sem_zona |
| 2026-12-22 10:06 | XRP-USDT-SWAP | 0.74050 | 0.74580/0.73990 | 0.74340 | — | 0.00654 | 0.0004% | — | sem_zona |
| 2026-12-22 10:06 | DOGE-USDT-SWAP | 0.04737 | 0.04768/0.04725 | 0.04755 | res 0.04823 (ha 8 candles) | 0.00051 | 0.0041% | B/compra@0.04722 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 10:06 | ARB-USDT-SWAP | 0.10126 | 0.10136/0.10038 | 0.10071 | res 0.10288 (ha 3 candles) | 0.00113 | -0.0024% | — | sem_zona |
| 2026-12-22 10:06 | WLD-USDT-SWAP | 0.24500 | 0.24960/0.24360 | 0.24940 | — | 0.00729 | -0.0309% | — | sem_zona |
| 2026-12-22 10:06 | SUI-USDT-SWAP | 0.55370 | 0.55690/0.55140 | 0.55620 | res 0.56350 (ha 8 candles) | 0.00581 | -0.0023% | — | sem_zona |
| 2026-12-22 10:06 | UNI-USDT-SWAP | 4.2390 | 4.2480/4.2100 | 4.2150 | — | 0.05586 | 0.0100% | — | sem_zona |
| 2026-12-22 10:06 | LINK-USDT-SWAP | 7.6110 | 7.6270/7.5730 | 7.5800 | — | 0.07429 | 0.0100% | B/venda@7.6920 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-22 11:06 | BTC-USDT-SWAP | 45136.5 | 45267.5/45023.0 | 45254.9 | res 45738.3 (ha 3 candles) | 450.21 | 0.0074% | — | sem_zona |
| 2026-12-22 11:06 | ETH-USDT-SWAP | 1466.5 | 1470.8/1461.3 | 1466.8 | — | 18.12 | 0.0008% | B/venda@1467.7 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-22 11:06 | SOL-USDT-SWAP | 57.15 | 57.31/56.99 | 57.33 | res 57.95 (ha 3 candles) | 0.60500 | -0.0002% | B/compra@56.79 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 11:06 | XRP-USDT-SWAP | 0.73900 | 0.74140/0.73820 | 0.74340 | — | 0.00646 | -0.0002% | — | sem_zona |
| 2026-12-22 11:06 | DOGE-USDT-SWAP | 0.04715 | 0.04737/0.04706 | 0.04755 | res 0.04823 (ha 9 candles) | 0.00051 | 0.0049% | B/compra@0.04722 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-22 11:06 | ARB-USDT-SWAP | 0.10019 | 0.10134/0.09991 | 0.10071 | res 0.10288 (ha 4 candles) | 0.00119 | 0.0018% | — | sem_zona |
| 2026-12-22 11:06 | WLD-USDT-SWAP | 0.24460 | 0.24720/0.24190 | 0.24940 | — | 0.00732 | -0.0332% | B/venda@0.23930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 11:06 | SUI-USDT-SWAP | 0.55330 | 0.55580/0.55190 | 0.55620 | res 0.56350 (ha 9 candles) | 0.00567 | 0.0004% | — | sem_zona |
| 2026-12-22 11:06 | UNI-USDT-SWAP | 4.2100 | 4.2400/4.2040 | 4.2150 | — | 0.05600 | 0.0100% | — | sem_zona |
| 2026-12-22 11:06 | LINK-USDT-SWAP | 7.5770 | 7.6140/7.5700 | 7.5800 | — | 0.07464 | 0.0100% | B/venda@7.6920 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-22 12:06 | BTC-USDT-SWAP | 45467.7 | 45533.0/45126.4 | 45254.9 | res 45738.3 (ha 4 candles) | 463.69 | 0.0067% | — | sem_zona |
| 2026-12-22 12:06 | ETH-USDT-SWAP | 1473.5 | 1480.5/1466.2 | 1466.8 | — | 18.56 | 0.0007% | — | invalidado_setup_B |
| 2026-12-22 12:06 | SOL-USDT-SWAP | 57.63 | 57.65/57.13 | 57.33 | res 57.95 (ha 4 candles) | 0.60786 | 0.0011% | B/compra@56.79 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-22 12:06 | XRP-USDT-SWAP | 0.74320 | 0.74410/0.73880 | 0.74340 | — | 0.00658 | -0.0000% | B/compra@0.74770 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 12:06 | DOGE-USDT-SWAP | 0.04749 | 0.04768/0.04714 | 0.04755 | res 0.04811 (ha 3 candles) | 0.00053 | 0.0040% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 12:06 | ARB-USDT-SWAP | 0.10044 | 0.10105/0.10003 | 0.10071 | res 0.10288 (ha 5 candles) | 0.00119 | -0.0002% | — | sem_zona |
| 2026-12-22 12:06 | WLD-USDT-SWAP | 0.24230 | 0.24690/0.24110 | 0.24940 | — | 0.00750 | -0.0343% | — | invalidado_setup_B |
| 2026-12-22 12:06 | SUI-USDT-SWAP | 0.55380 | 0.55700/0.55260 | 0.55620 | res 0.56270 (ha 3 candles) | 0.00571 | 0.0021% | — | sem_zona |
| 2026-12-22 12:06 | UNI-USDT-SWAP | 4.2220 | 4.2570/4.2090 | 4.2150 | — | 0.05686 | 0.0087% | — | sem_zona |
| 2026-12-22 12:06 | LINK-USDT-SWAP | 7.5770 | 7.6310/7.5630 | 7.5800 | — | 0.07664 | 0.0100% | B/venda@7.6920 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-22 13:06 | BTC-USDT-SWAP | 45542.7 | 45633.5/45269.0 | 45542.7 | res 45738.3 (ha 5 candles) | 463.03 | 0.0064% | — | sem_zona |
| 2026-12-22 13:06 | ETH-USDT-SWAP | 1475.3 | 1479.5/1461.3 | 1475.3 | — | 18.80 | 0.0006% | B/venda@1479.0 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 13:06 | SOL-USDT-SWAP | 57.61 | 57.74/57.04 | 57.61 | — | 0.62500 | 0.0020% | B/compra@56.79 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-22 13:06 | XRP-USDT-SWAP | 0.74420 | 0.74620/0.73700 | 0.74420 | — | 0.00691 | 0.0010% | — | invalidado_setup_B |
| 2026-12-22 13:06 | DOGE-USDT-SWAP | 0.04767 | 0.04775/0.04713 | 0.04767 | res 0.04811 (ha 4 candles) | 0.00055 | 0.0053% | B/compra@0.04784 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 13:06 | ARB-USDT-SWAP | 0.10071 | 0.10091/0.09953 | 0.10071 | res 0.10288 (ha 6 candles) | 0.00122 | 0.0008% | — | sem_zona |
| 2026-12-22 13:06 | WLD-USDT-SWAP | 0.24010 | 0.24390/0.23860 | 0.24010 | — | 0.00764 | -0.0343% | — | sem_zona |
| 2026-12-22 13:06 | SUI-USDT-SWAP | 0.55440 | 0.55500/0.54930 | 0.55440 | res 0.56270 (ha 4 candles) | 0.00586 | 0.0005% | — | sem_zona |
| 2026-12-22 13:06 | UNI-USDT-SWAP | 4.2280 | 4.2410/4.1910 | 4.2280 | — | 0.05786 | 0.0080% | — | sem_zona |
| 2026-12-22 13:06 | LINK-USDT-SWAP | 7.5780 | 7.5880/7.5130 | 7.5780 | — | 0.07850 | 0.0100% | B/venda@7.6920 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-22 14:06 | BTC-USDT-SWAP | 45352.7 | 45642.5/45224.3 | 45542.7 | res 45738.3 (ha 6 candles) | 449.46 | 0.0067% | — | sem_zona |
| 2026-12-22 14:06 | ETH-USDT-SWAP | 1469.4 | 1478.2/1465.2 | 1475.3 | — | 18.17 | 0.0007% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 14:06 | SOL-USDT-SWAP | 57.40 | 57.76/57.15 | 57.61 | — | 0.61500 | 0.0013% | B/compra@56.79 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-22 14:06 | XRP-USDT-SWAP | 0.73900 | 0.74610/0.73900 | 0.74420 | — | 0.00691 | 0.0026% | — | sem_zona |
| 2026-12-22 14:06 | DOGE-USDT-SWAP | 0.04736 | 0.04773/0.04711 | 0.04767 | res 0.04811 (ha 5 candles) | 0.00055 | 0.0068% | — | invalidado_setup_B |
| 2026-12-22 14:06 | ARB-USDT-SWAP | 0.10009 | 0.10095/0.09946 | 0.10071 | res 0.10288 (ha 7 candles) | 0.00124 | -0.0040% | — | sem_zona |
| 2026-12-22 14:06 | WLD-USDT-SWAP | 0.23700 | 0.24140/0.23560 | 0.24010 | — | 0.00775 | -0.0393% | — | sem_zona |
| 2026-12-22 14:06 | SUI-USDT-SWAP | 0.55060 | 0.55620/0.54990 | 0.55440 | res 0.56270 (ha 5 candles) | 0.00579 | 0.0002% | — | sem_zona |
| 2026-12-22 14:06 | UNI-USDT-SWAP | 4.2000 | 4.2400/4.1840 | 4.2280 | — | 0.05679 | 0.0067% | B/venda@4.1730 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 14:06 | LINK-USDT-SWAP | 7.5450 | 7.5930/7.5130 | 7.5780 | — | 0.07807 | 0.0100% | B/venda@7.6920 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-22 15:06 | BTC-USDT-SWAP | 45042.7 | 45356.5/44928.0 | 45542.7 | res 45738.3 (ha 7 candles) | 448.14 | 0.0063% | — | sem_zona |
| 2026-12-22 15:06 | ETH-USDT-SWAP | 1461.5 | 1469.6/1455.5 | 1475.3 | — | 18.26 | 0.0011% | B/venda@1467.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 15:06 | SOL-USDT-SWAP | 56.98 | 57.43/56.77 | 57.61 | — | 0.63071 | 0.0006% | B/compra@56.79 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-22 15:06 | XRP-USDT-SWAP | 0.73690 | 0.73900/0.73490 | 0.74420 | — | 0.00686 | 0.0029% | — | sem_zona |
| 2026-12-22 15:06 | DOGE-USDT-SWAP | 0.04737 | 0.04746/0.04707 | 0.04767 | res 0.04811 (ha 6 candles) | 0.00055 | 0.0075% | B/compra@0.04722 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 15:06 | ARB-USDT-SWAP | 0.09954 | 0.10028/0.09922 | 0.10071 | res 0.10288 (ha 8 candles) | 0.00127 | -0.0057% | — | sem_zona |
| 2026-12-22 15:06 | WLD-USDT-SWAP | 0.23650 | 0.23740/0.23360 | 0.24010 | — | 0.00776 | -0.0415% | — | sem_zona |
| 2026-12-22 15:06 | SUI-USDT-SWAP | 0.54570 | 0.55090/0.54480 | 0.55440 | res 0.56270 (ha 6 candles) | 0.00596 | 0.0031% | — | sem_zona |
| 2026-12-22 15:06 | UNI-USDT-SWAP | 4.1690 | 4.2000/4.1570 | 4.2280 | — | 0.05629 | 0.0034% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 15:06 | LINK-USDT-SWAP | 7.4910 | 7.5510/7.4800 | 7.5780 | — | 0.07957 | 0.0100% | B/venda@7.6920 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-22 16:06 | BTC-USDT-SWAP | 45293.3 | 45321.0/44980.9 | 45542.7 | res 45738.3 (ha 8 candles) | 448.61 | 0.0062% | B/compra@45610.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 16:06 | ETH-USDT-SWAP | 1475.6 | 1475.6/1459.2 | 1475.3 | — | 18.03 | 0.0023% | — | invalidado_setup_B |
| 2026-12-22 16:06 | SOL-USDT-SWAP | 57.44 | 57.47/56.88 | 57.61 | — | 0.64000 | 0.0011% | — | descartado_rr_baixo_setup_B |
| 2026-12-22 16:06 | XRP-USDT-SWAP | 0.74200 | 0.74310/0.73540 | 0.74420 | — | 0.00699 | 0.0051% | — | sem_zona |
| 2026-12-22 16:06 | DOGE-USDT-SWAP | 0.04780 | 0.04794/0.04737 | 0.04767 | res 0.04811 (ha 7 candles) | 0.00056 | 0.0089% | B/compra@0.04722 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-22 16:06 | ARB-USDT-SWAP | 0.10048 | 0.10056/0.09932 | 0.10071 | res 0.10288 (ha 9 candles) | 0.00128 | -0.0051% | — | sem_zona |
| 2026-12-22 16:06 | WLD-USDT-SWAP | 0.23440 | 0.23680/0.23360 | 0.24010 | — | 0.00763 | -0.0450% | — | sem_zona |
| 2026-12-22 16:06 | SUI-USDT-SWAP | 0.55000 | 0.55110/0.54420 | 0.55440 | res 0.56270 (ha 7 candles) | 0.00613 | 0.0055% | — | sem_zona |
| 2026-12-22 16:06 | UNI-USDT-SWAP | 4.2040 | 4.2120/4.1610 | 4.2280 | — | 0.05536 | 0.0037% | — | sem_zona |
| 2026-12-22 16:06 | LINK-USDT-SWAP | 7.5530 | 7.5610/7.4740 | 7.5780 | — | 0.07979 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-22 17:06 | BTC-USDT-SWAP | 45425.7 | 45580.2/45163.5 | 45425.7 | — | 411.32 | 0.0064% | — | invalidado_setup_B |
| 2026-12-22 17:06 | ETH-USDT-SWAP | 1481.9 | 1491.7/1470.7 | 1481.9 | sup 1461.3 (ha 6 candles) | 16.68 | 0.0033% | B/venda@1489.9 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 17:06 | SOL-USDT-SWAP | 57.92 | 58.08/57.23 | 57.92 | sup 56.99 (ha 6 candles) | 0.60857 | 0.0028% | B/venda@58.27 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 17:06 | XRP-USDT-SWAP | 0.74580 | 0.74730/0.74070 | 0.74580 | — | 0.00636 | 0.0067% | — | sem_zona |
| 2026-12-22 17:06 | DOGE-USDT-SWAP | 0.04836 | 0.04850/0.04761 | 0.04836 | res 0.04811 (ha 8 candles) | 0.00056 | 0.0095% | B/compra@0.04722 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-22 17:06 | ARB-USDT-SWAP | 0.10104 | 0.10123/0.10009 | 0.10104 | res 0.10288 (ha 10 candles) | 0.00122 | -0.0083% | — | sem_zona |
| 2026-12-22 17:06 | WLD-USDT-SWAP | 0.23560 | 0.23660/0.23330 | 0.23560 | — | 0.00762 | -0.0470% | — | sem_zona |
| 2026-12-22 17:06 | SUI-USDT-SWAP | 0.55200 | 0.55310/0.54760 | 0.55200 | res 0.56270 (ha 8 candles) | 0.00571 | 0.0083% | B/compra@0.55570 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-22 17:06 | UNI-USDT-SWAP | 4.2380 | 4.2530/4.1910 | 4.2380 | — | 0.05136 | 0.0027% | — | sem_zona |
| 2026-12-22 17:06 | LINK-USDT-SWAP | 7.5940 | 7.6120/7.5230 | 7.5940 | sup 7.4740 (ha 12 candles) | 0.07550 | 0.0100% | B/venda@7.5850 (0t/0c) | zona_mapeada_setup_B |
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
