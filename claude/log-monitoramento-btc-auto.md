# Log de Monitoramento Automatico -- Multi-Par (script gratuito, GitHub Actions)

> Gerado por script Python sem LLM (ver monitor/fetch_and_check.py). Fonte: OKX. Cobre os pares em PAIRS (configuracao no topo do script) -- BTC-USDT-SWAP e os demais adicionados na expansao de 07/09/2026. Leitura e MECANICA (regras objetivas da secao 4 do plano), sem a prosa qualitativa que o Claude gerava -- cole este log numa conversa do Claude se quiser a leitura interpretativa.

| Data/Hora (BRT) | Par | Close 1h | High/Low 1h | Close 4h | Swing 1h ref | ATR 1h | Funding | Zona ativa | Status checklist |
|---|---|---|---|---|---|---|---|---|---|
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
| 2026-12-28 13:06 | BTC-USDT-SWAP | 48531.6 | 48935.9/48430.0 | 48531.6 | res 50440.0 (ha 22 candles) | 399.53 | 0.0031% | — | zona_expirada_setup_B |
| 2026-12-28 13:06 | ETH-USDT-SWAP | 1540.6 | 1551.6/1535.3 | 1540.6 | — | 13.48 | 0.0026% | — | invalidado_setup_B |
| 2026-12-28 13:06 | SOL-USDT-SWAP | 58.85 | 59.37/58.76 | 58.85 | — | 0.50143 | -0.0040% | B/compra@58.82 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 13:06 | XRP-USDT-SWAP | 0.76000 | 0.76740/0.75880 | 0.76000 | res 0.77110 (ha 4 candles) | 0.00627 | 0.0001% | B/compra@0.77370 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-28 13:06 | DOGE-USDT-SWAP | 0.04701 | 0.04739/0.04695 | 0.04701 | sup 0.04666 (ha 8 candles) | 0.00040 | 0.0045% | — | sem_zona |
| 2026-12-28 13:06 | ARB-USDT-SWAP | 0.09570 | 0.09694/0.09557 | 0.09570 | — | 0.00116 | -0.0230% | — | invalidado_setup_B |
| 2026-12-28 13:06 | WLD-USDT-SWAP | 0.24060 | 0.24370/0.24030 | 0.24060 | sup 0.23810 (ha 5 candles) | 0.00291 | -0.0100% | — | descartado_rr_baixo_setup_A |
| 2026-12-28 13:06 | SUI-USDT-SWAP | 0.54530 | 0.55180/0.54430 | 0.54530 | sup 0.54250 (ha 8 candles) | 0.00576 | -0.0054% | — | zona_expirada_setup_A |
| 2026-12-28 13:06 | UNI-USDT-SWAP | 4.4710 | 4.5260/4.4420 | 4.4710 | — | 0.05814 | 0.0100% | — | sem_zona |
| 2026-12-28 13:06 | LINK-USDT-SWAP | 7.4640 | 7.5410/7.4410 | 7.4640 | — | 0.06550 | -0.0004% | B/compra@7.4740 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-28 14:06 | BTC-USDT-SWAP | 48627.3 | 48638.6/48166.6 | 48531.6 | res 48949.9 (ha 3 candles) | 403.77 | 0.0049% | — | sem_zona |
| 2026-12-28 14:06 | ETH-USDT-SWAP | 1547.3 | 1547.3/1531.3 | 1540.6 | — | 13.76 | 0.0042% | — | sem_zona |
| 2026-12-28 14:06 | SOL-USDT-SWAP | 59.10 | 59.10/58.50 | 58.85 | — | 0.50786 | -0.0016% | — | descartado_rr_baixo_setup_B |
| 2026-12-28 14:06 | XRP-USDT-SWAP | 0.76110 | 0.76120/0.75510 | 0.76000 | res 0.77110 (ha 5 candles) | 0.00628 | -0.0004% | — | zona_expirada_setup_B |
| 2026-12-28 14:06 | DOGE-USDT-SWAP | 0.04722 | 0.04722/0.04678 | 0.04701 | sup 0.04666 (ha 9 candles) | 0.00040 | 0.0069% | — | sem_zona |
| 2026-12-28 14:06 | ARB-USDT-SWAP | 0.09588 | 0.09618/0.09522 | 0.09570 | — | 0.00113 | -0.0193% | B/compra@0.09591 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 14:06 | WLD-USDT-SWAP | 0.24120 | 0.24210/0.23980 | 0.24060 | sup 0.23810 (ha 6 candles) | 0.00281 | -0.0144% | B/venda@0.23930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 14:06 | SUI-USDT-SWAP | 0.54800 | 0.54800/0.54320 | 0.54530 | sup 0.54250 (ha 9 candles) | 0.00561 | -0.0020% | — | sem_zona |
| 2026-12-28 14:06 | UNI-USDT-SWAP | 4.4710 | 4.4890/4.4470 | 4.4710 | — | 0.05671 | 0.0100% | — | sem_zona |
| 2026-12-28 14:06 | LINK-USDT-SWAP | 7.4760 | 7.4760/7.4130 | 7.4640 | — | 0.06679 | 0.0021% | — | confirmado_calibracao_setup_B |
| 2026-12-28 15:06 | BTC-USDT-SWAP | 48588.0 | 48677.1/48525.0 | 48531.6 | res 48949.9 (ha 4 candles) | 398.71 | 0.0057% | — | sem_zona |
| 2026-12-28 15:06 | ETH-USDT-SWAP | 1543.3 | 1547.9/1541.3 | 1540.6 | — | 13.47 | 0.0048% | — | sem_zona |
| 2026-12-28 15:06 | SOL-USDT-SWAP | 59.13 | 59.25/58.98 | 58.85 | — | 0.49286 | 0.0003% | — | sem_zona |
| 2026-12-28 15:06 | XRP-USDT-SWAP | 0.76060 | 0.76170/0.75840 | 0.76000 | res 0.77110 (ha 6 candles) | 0.00614 | -0.0006% | — | sem_zona |
| 2026-12-28 15:06 | DOGE-USDT-SWAP | 0.04711 | 0.04730/0.04704 | 0.04701 | sup 0.04666 (ha 10 candles) | 0.00039 | 0.0074% | — | sem_zona |
| 2026-12-28 15:06 | ARB-USDT-SWAP | 0.09591 | 0.09611/0.09543 | 0.09570 | — | 0.00112 | -0.0150% | — | confirmado_calibracao_setup_B |
| 2026-12-28 15:06 | WLD-USDT-SWAP | 0.24050 | 0.24140/0.23970 | 0.24060 | sup 0.23810 (ha 7 candles) | 0.00279 | -0.0189% | — | invalidado_setup_B |
| 2026-12-28 15:06 | SUI-USDT-SWAP | 0.54540 | 0.54860/0.54390 | 0.54530 | sup 0.54250 (ha 10 candles) | 0.00564 | -0.0006% | — | sem_zona |
| 2026-12-28 15:06 | UNI-USDT-SWAP | 4.4480 | 4.4730/4.4280 | 4.4710 | — | 0.05586 | 0.0055% | B/compra@4.4070 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 15:06 | LINK-USDT-SWAP | 7.4410 | 7.4810/7.4300 | 7.4640 | — | 0.06750 | 0.0026% | — | sem_zona |
| 2026-12-28 16:06 | BTC-USDT-SWAP | 48443.5 | 48624.9/48366.0 | 48531.6 | res 48949.9 (ha 5 candles) | 390.76 | 0.0068% | — | sem_zona |
| 2026-12-28 16:06 | ETH-USDT-SWAP | 1540.9 | 1545.5/1538.3 | 1540.6 | — | 13.08 | 0.0050% | — | sem_zona |
| 2026-12-28 16:06 | SOL-USDT-SWAP | 59.00 | 59.23/58.91 | 58.85 | — | 0.47857 | 0.0025% | — | sem_zona |
| 2026-12-28 16:06 | XRP-USDT-SWAP | 0.76190 | 0.76390/0.76030 | 0.76000 | res 0.77110 (ha 7 candles) | 0.00600 | 0.0007% | — | sem_zona |
| 2026-12-28 16:06 | DOGE-USDT-SWAP | 0.04706 | 0.04722/0.04700 | 0.04701 | sup 0.04666 (ha 11 candles) | 0.00037 | 0.0068% | — | sem_zona |
| 2026-12-28 16:06 | ARB-USDT-SWAP | 0.09648 | 0.09694/0.09578 | 0.09570 | — | 0.00113 | -0.0113% | B/compra@0.09664 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 16:06 | WLD-USDT-SWAP | 0.24050 | 0.24140/0.23920 | 0.24060 | sup 0.23810 (ha 8 candles) | 0.00276 | -0.0238% | — | sem_zona |
| 2026-12-28 16:06 | SUI-USDT-SWAP | 0.54790 | 0.54890/0.54530 | 0.54530 | sup 0.54250 (ha 11 candles) | 0.00536 | 0.0013% | — | sem_zona |
| 2026-12-28 16:06 | UNI-USDT-SWAP | 4.4510 | 4.4640/4.4370 | 4.4710 | — | 0.05543 | 0.0042% | B/compra@4.4070 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-28 16:06 | LINK-USDT-SWAP | 7.4260 | 7.4650/7.4140 | 7.4640 | — | 0.06543 | 0.0032% | — | sem_zona |
| 2026-12-28 17:06 | BTC-USDT-SWAP | 48571.6 | 48595.7/48400.0 | 48571.6 | — | 389.04 | 0.0077% | B/venda@48733.5 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 17:06 | ETH-USDT-SWAP | 1549.2 | 1550.9/1539.3 | 1549.2 | sup 1531.3 (ha 3 candles) | 13.31 | 0.0041% | — | sem_zona |
| 2026-12-28 17:06 | SOL-USDT-SWAP | 59.19 | 59.22/58.91 | 59.19 | — | 0.48357 | 0.0043% | B/compra@59.38 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 17:06 | XRP-USDT-SWAP | 0.76240 | 0.76300/0.75980 | 0.76240 | res 0.77110 (ha 8 candles) | 0.00605 | 0.0018% | — | sem_zona |
| 2026-12-28 17:06 | DOGE-USDT-SWAP | 0.04695 | 0.04715/0.04690 | 0.04695 | sup 0.04678 (ha 3 candles) | 0.00037 | 0.0078% | — | sem_zona |
| 2026-12-28 17:06 | ARB-USDT-SWAP | 0.09614 | 0.09672/0.09607 | 0.09614 | — | 0.00111 | -0.0137% | — | invalidado_setup_B |
| 2026-12-28 17:06 | WLD-USDT-SWAP | 0.23770 | 0.24090/0.23710 | 0.23770 | sup 0.23810 (ha 9 candles) | 0.00290 | -0.0252% | A/venda@0.23810 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-28 17:06 | SUI-USDT-SWAP | 0.54520 | 0.54880/0.54410 | 0.54520 | sup 0.54320 (ha 3 candles) | 0.00547 | 0.0038% | — | sem_zona |
| 2026-12-28 17:06 | UNI-USDT-SWAP | 4.4480 | 4.4590/4.4310 | 4.4480 | res 4.5260 (ha 4 candles) | 0.05400 | 0.0046% | B/compra@4.4070 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-28 17:06 | LINK-USDT-SWAP | 7.4200 | 7.4350/7.3970 | 7.4200 | — | 0.06579 | 0.0041% | — | sem_zona |
| 2026-12-28 18:06 | BTC-USDT-SWAP | 48645.8 | 48784.4/48516.3 | 48571.6 | — | 382.64 | 0.0072% | B/venda@48733.5 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-28 18:06 | ETH-USDT-SWAP | 1554.5 | 1558.4/1548.7 | 1549.2 | sup 1531.3 (ha 4 candles) | 12.76 | 0.0032% | — | sem_zona |
| 2026-12-28 18:06 | SOL-USDT-SWAP | 59.22 | 59.62/59.04 | 59.19 | — | 0.49214 | 0.0039% | — | invalidado_setup_B |
| 2026-12-28 18:06 | XRP-USDT-SWAP | 0.76320 | 0.76760/0.76220 | 0.76240 | res 0.77110 (ha 9 candles) | 0.00605 | 0.0001% | — | sem_zona |
| 2026-12-28 18:06 | DOGE-USDT-SWAP | 0.04693 | 0.04733/0.04680 | 0.04695 | sup 0.04678 (ha 4 candles) | 0.00039 | 0.0090% | — | sem_zona |
| 2026-12-28 18:06 | ARB-USDT-SWAP | 0.09637 | 0.09728/0.09588 | 0.09614 | — | 0.00112 | -0.0128% | B/compra@0.09591 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 18:06 | WLD-USDT-SWAP | 0.23990 | 0.24020/0.23750 | 0.23770 | sup 0.23810 (ha 10 candles) | 0.00290 | -0.0241% | — | invalidado_setup_A |
| 2026-12-28 18:06 | SUI-USDT-SWAP | 0.54360 | 0.54950/0.54180 | 0.54520 | sup 0.54320 (ha 4 candles) | 0.00554 | 0.0043% | — | sem_zona |
| 2026-12-28 18:06 | UNI-USDT-SWAP | 4.4690 | 4.4970/4.4420 | 4.4480 | res 4.5260 (ha 5 candles) | 0.05150 | 0.0017% | B/compra@4.4070 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-28 18:06 | LINK-USDT-SWAP | 7.4520 | 7.4850/7.4100 | 7.4200 | — | 0.06514 | 0.0049% | — | sem_zona |
| 2026-12-28 19:06 | BTC-USDT-SWAP | 48613.5 | 48899.8/48580.5 | 48571.6 | — | 346.45 | 0.0054% | — | descartado_rr_baixo_setup_B |
| 2026-12-28 19:06 | ETH-USDT-SWAP | 1554.3 | 1567.0/1553.2 | 1549.2 | sup 1531.3 (ha 5 candles) | 11.57 | 0.0020% | — | sem_zona |
| 2026-12-28 19:06 | SOL-USDT-SWAP | 59.17 | 59.69/59.14 | 59.19 | — | 0.45571 | 0.0033% | B/compra@59.51 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 19:06 | XRP-USDT-SWAP | 0.76450 | 0.76900/0.76330 | 0.76240 | res 0.77110 (ha 10 candles) | 0.00533 | -0.0003% | — | sem_zona |
| 2026-12-28 19:06 | DOGE-USDT-SWAP | 0.04692 | 0.04724/0.04683 | 0.04695 | sup 0.04678 (ha 5 candles) | 0.00034 | 0.0093% | — | sem_zona |
| 2026-12-28 19:06 | ARB-USDT-SWAP | 0.09684 | 0.09723/0.09630 | 0.09614 | — | 0.00103 | -0.0117% | B/compra@0.09591 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-28 19:06 | WLD-USDT-SWAP | 0.24100 | 0.24230/0.23960 | 0.23770 | sup 0.23810 (ha 11 candles) | 0.00264 | -0.0249% | B/venda@0.23930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 19:06 | SUI-USDT-SWAP | 0.54600 | 0.54860/0.54360 | 0.54520 | sup 0.54320 (ha 5 candles) | 0.00504 | 0.0038% | — | sem_zona |
| 2026-12-28 19:06 | UNI-USDT-SWAP | 4.4490 | 4.5040/4.4450 | 4.4480 | res 4.5260 (ha 6 candles) | 0.04993 | -0.0011% | B/compra@4.4070 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-28 19:06 | LINK-USDT-SWAP | 7.4390 | 7.4940/7.4340 | 7.4200 | — | 0.05914 | 0.0045% | — | sem_zona |
| 2026-12-28 20:06 | BTC-USDT-SWAP | 48682.1 | 48800.0/48446.3 | 48571.6 | — | 338.77 | 0.0050% | — | sem_zona |
| 2026-12-28 20:06 | ETH-USDT-SWAP | 1558.8 | 1563.2/1551.5 | 1549.2 | sup 1531.3 (ha 6 candles) | 11.56 | 0.0001% | — | sem_zona |
| 2026-12-28 20:06 | SOL-USDT-SWAP | 59.52 | 59.67/59.16 | 59.19 | — | 0.45857 | 0.0032% | — | descartado_rr_baixo_setup_B |
| 2026-12-28 20:06 | XRP-USDT-SWAP | 0.76800 | 0.76970/0.76420 | 0.76240 | res 0.77110 (ha 11 candles) | 0.00530 | -0.0010% | — | sem_zona |
| 2026-12-28 20:06 | DOGE-USDT-SWAP | 0.04713 | 0.04727/0.04687 | 0.04695 | sup 0.04678 (ha 6 candles) | 0.00035 | 0.0100% | — | sem_zona |
| 2026-12-28 20:06 | ARB-USDT-SWAP | 0.09706 | 0.09762/0.09677 | 0.09614 | — | 0.00104 | -0.0115% | B/compra@0.09591 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-28 20:06 | WLD-USDT-SWAP | 0.24080 | 0.24240/0.24040 | 0.23770 | sup 0.23710 (ha 3 candles) | 0.00263 | -0.0230% | B/venda@0.23930 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-28 20:06 | SUI-USDT-SWAP | 0.54650 | 0.55010/0.54580 | 0.54520 | sup 0.54320 (ha 6 candles) | 0.00496 | 0.0031% | — | sem_zona |
| 2026-12-28 20:06 | UNI-USDT-SWAP | 4.4780 | 4.4860/4.4390 | 4.4480 | res 4.5260 (ha 7 candles) | 0.04900 | -0.0006% | B/compra@4.4070 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-28 20:06 | LINK-USDT-SWAP | 7.4740 | 7.4920/7.4270 | 7.4200 | — | 0.05993 | 0.0061% | — | sem_zona |
| 2026-12-28 21:06 | BTC-USDT-SWAP | 48991.0 | 49160.0/48547.1 | 48991.0 | — | 362.30 | 0.0042% | — | sem_zona |
| 2026-12-28 21:06 | ETH-USDT-SWAP | 1573.6 | 1579.4/1554.3 | 1573.6 | sup 1531.3 (ha 7 candles) | 12.91 | -0.0016% | — | sem_zona |
| 2026-12-28 21:06 | SOL-USDT-SWAP | 60.07 | 60.18/59.37 | 60.07 | — | 0.49214 | 0.0020% | B/venda@59.85 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 21:06 | XRP-USDT-SWAP | 0.77240 | 0.77470/0.76630 | 0.77240 | res 0.77110 (ha 12 candles) | 0.00561 | -0.0020% | A/compra@0.77110 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-28 21:06 | DOGE-USDT-SWAP | 0.04749 | 0.04765/0.04703 | 0.04749 | sup 0.04680 (ha 3 candles) | 0.00037 | 0.0100% | — | sem_zona |
| 2026-12-28 21:06 | ARB-USDT-SWAP | 0.09895 | 0.09928/0.09681 | 0.09895 | sup 0.09510 (ha 12 candles) | 0.00114 | -0.0111% | B/compra@0.09591 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-28 21:06 | WLD-USDT-SWAP | 0.24640 | 0.24680/0.24060 | 0.24640 | sup 0.23710 (ha 4 candles) | 0.00285 | -0.0182% | B/venda@0.23930 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-28 21:06 | SUI-USDT-SWAP | 0.55570 | 0.55760/0.54570 | 0.55570 | sup 0.54180 (ha 3 candles) | 0.00552 | 0.0018% | B/venda@0.55470 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 21:06 | UNI-USDT-SWAP | 4.6350 | 4.6450/4.4670 | 4.6350 | res 4.5260 (ha 8 candles) | 0.05893 | 0.0066% | B/compra@4.4070 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-28 21:06 | LINK-USDT-SWAP | 7.5820 | 7.6050/7.4560 | 7.5820 | — | 0.06707 | 0.0071% | — | sem_zona |
| 2026-12-28 22:06 | BTC-USDT-SWAP | 48916.0 | 49127.7/48882.6 | 48991.0 | — | 363.86 | 0.0025% | — | sem_zona |
| 2026-12-28 22:06 | ETH-USDT-SWAP | 1568.4 | 1578.4/1567.7 | 1573.6 | sup 1531.3 (ha 8 candles) | 13.24 | -0.0032% | — | sem_zona |
| 2026-12-28 22:06 | SOL-USDT-SWAP | 59.71 | 60.19/59.69 | 60.07 | — | 0.50429 | 0.0012% | — | descartado_rr_baixo_setup_B |
| 2026-12-28 22:06 | XRP-USDT-SWAP | 0.76740 | 0.77300/0.76730 | 0.77240 | res 0.77110 (ha 13 candles) | 0.00576 | -0.0035% | — | invalidado_setup_A |
| 2026-12-28 22:06 | DOGE-USDT-SWAP | 0.04718 | 0.04757/0.04716 | 0.04749 | sup 0.04680 (ha 4 candles) | 0.00038 | 0.0100% | — | sem_zona |
| 2026-12-28 22:06 | ARB-USDT-SWAP | 0.09804 | 0.09919/0.09786 | 0.09895 | sup 0.09510 (ha 13 candles) | 0.00119 | -0.0102% | B/compra@0.09591 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-28 22:06 | WLD-USDT-SWAP | 0.24430 | 0.24770/0.24410 | 0.24640 | sup 0.23710 (ha 5 candles) | 0.00301 | -0.0167% | B/venda@0.23930 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-28 22:06 | SUI-USDT-SWAP | 0.55210 | 0.55680/0.55180 | 0.55570 | sup 0.54180 (ha 4 candles) | 0.00565 | -0.0022% | — | descartado_rr_baixo_setup_B |
| 2026-12-28 22:06 | UNI-USDT-SWAP | 4.5750 | 4.6510/4.5750 | 4.6350 | res 4.5260 (ha 9 candles) | 0.06179 | 0.0100% | B/compra@4.4070 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-28 22:06 | LINK-USDT-SWAP | 7.5040 | 7.5850/7.5020 | 7.5820 | — | 0.07007 | 0.0058% | B/compra@7.5280 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-28 23:06 | BTC-USDT-SWAP | 48946.0 | 49300.0/48805.0 | 48991.0 | — | 372.14 | 0.0027% | — | sem_zona |
| 2026-12-28 23:06 | ETH-USDT-SWAP | 1571.8 | 1585.0/1566.1 | 1573.6 | sup 1531.3 (ha 9 candles) | 13.49 | -0.0044% | — | sem_zona |
| 2026-12-28 23:06 | SOL-USDT-SWAP | 59.91 | 60.17/59.59 | 60.07 | — | 0.51571 | 0.0013% | — | sem_zona |
| 2026-12-28 23:06 | XRP-USDT-SWAP | 0.76830 | 0.77390/0.76640 | 0.77240 | res 0.77110 (ha 14 candles) | 0.00575 | -0.0038% | — | sem_zona |
| 2026-12-28 23:06 | DOGE-USDT-SWAP | 0.04734 | 0.04756/0.04709 | 0.04749 | sup 0.04680 (ha 5 candles) | 0.00039 | 0.0100% | — | sem_zona |
| 2026-12-28 23:06 | ARB-USDT-SWAP | 0.09872 | 0.09952/0.09770 | 0.09895 | sup 0.09510 (ha 14 candles) | 0.00122 | -0.0105% | B/compra@0.09591 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-28 23:06 | WLD-USDT-SWAP | 0.25090 | 0.25220/0.24400 | 0.24640 | sup 0.23710 (ha 6 candles) | 0.00337 | -0.0156% | B/venda@0.23930 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-28 23:06 | SUI-USDT-SWAP | 0.55490 | 0.55750/0.55100 | 0.55570 | sup 0.54180 (ha 5 candles) | 0.00578 | -0.0013% | — | sem_zona |
| 2026-12-28 23:06 | UNI-USDT-SWAP | 4.6270 | 4.6950/4.5700 | 4.6350 | res 4.5260 (ha 10 candles) | 0.06707 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-28 23:06 | LINK-USDT-SWAP | 7.5600 | 7.5840/7.4900 | 7.5820 | — | 0.07329 | 0.0075% | — | confirmado_calibracao_setup_B |
| 2026-12-29 00:06 | BTC-USDT-SWAP | 48869.2 | 49092.6/48676.5 | 48991.0 | — | 382.84 | 0.0033% | B/compra@48610.8 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 00:06 | ETH-USDT-SWAP | 1573.3 | 1578.5/1563.9 | 1573.6 | sup 1531.3 (ha 10 candles) | 13.87 | -0.0050% | — | sem_zona |
| 2026-12-29 00:06 | SOL-USDT-SWAP | 60.00 | 60.29/59.68 | 60.07 | — | 0.53143 | 0.0027% | — | sem_zona |
| 2026-12-29 00:06 | XRP-USDT-SWAP | 0.76730 | 0.77090/0.76520 | 0.77240 | res 0.77470 (ha 3 candles) | 0.00582 | -0.0034% | — | sem_zona |
| 2026-12-29 00:06 | DOGE-USDT-SWAP | 0.04739 | 0.04757/0.04710 | 0.04749 | sup 0.04680 (ha 6 candles) | 0.00040 | 0.0100% | — | sem_zona |
| 2026-12-29 00:06 | ARB-USDT-SWAP | 0.09865 | 0.09956/0.09804 | 0.09895 | sup 0.09510 (ha 15 candles) | 0.00126 | -0.0075% | B/compra@0.09591 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-29 00:06 | WLD-USDT-SWAP | 0.25180 | 0.25270/0.24960 | 0.24640 | sup 0.23710 (ha 7 candles) | 0.00348 | -0.0128% | B/venda@0.23930 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-29 00:06 | SUI-USDT-SWAP | 0.55660 | 0.55830/0.55210 | 0.55570 | sup 0.54180 (ha 6 candles) | 0.00591 | 0.0007% | — | sem_zona |
| 2026-12-29 00:06 | UNI-USDT-SWAP | 4.6720 | 4.7000/4.6000 | 4.6350 | res 4.5260 (ha 11 candles) | 0.07071 | 0.0100% | A/compra@4.5260 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-29 00:06 | LINK-USDT-SWAP | 7.5720 | 7.6020/7.5120 | 7.5820 | — | 0.07700 | 0.0072% | — | sem_zona |
| 2026-12-29 01:06 | BTC-USDT-SWAP | 49125.8 | 49218.2/48817.1 | 49125.8 | — | 362.26 | 0.0039% | B/compra@48610.8 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-29 01:06 | ETH-USDT-SWAP | 1582.3 | 1588.0/1572.9 | 1582.3 | sup 1531.3 (ha 11 candles) | 13.58 | -0.0046% | B/venda@1584.6 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 01:06 | SOL-USDT-SWAP | 60.26 | 60.47/59.97 | 60.26 | — | 0.51857 | 0.0062% | B/venda@60.44 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 01:06 | XRP-USDT-SWAP | 0.77180 | 0.77380/0.76720 | 0.77180 | res 0.77470 (ha 4 candles) | 0.00583 | -0.0020% | — | sem_zona |
| 2026-12-29 01:06 | DOGE-USDT-SWAP | 0.04770 | 0.04788/0.04737 | 0.04770 | sup 0.04680 (ha 7 candles) | 0.00041 | 0.0100% | B/venda@0.04799 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 01:06 | ARB-USDT-SWAP | 0.10042 | 0.10110/0.09863 | 0.10042 | sup 0.09510 (ha 16 candles) | 0.00133 | -0.0055% | B/compra@0.09591 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-29 01:06 | WLD-USDT-SWAP | 0.25430 | 0.25590/0.25130 | 0.25430 | sup 0.23710 (ha 8 candles) | 0.00355 | -0.0066% | B/venda@0.23930 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-29 01:06 | SUI-USDT-SWAP | 0.56330 | 0.56640/0.55650 | 0.56330 | sup 0.54180 (ha 7 candles) | 0.00619 | 0.0035% | — | sem_zona |
| 2026-12-29 01:06 | UNI-USDT-SWAP | 4.8330 | 4.8550/4.6720 | 4.8330 | res 4.5260 (ha 12 candles) | 0.07857 | 0.0100% | A/compra@4.5260 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-29 01:06 | LINK-USDT-SWAP | 7.7250 | 7.7330/7.5700 | 7.7250 | — | 0.08221 | 0.0100% | B/venda@7.6710 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 02:06 | BTC-USDT-SWAP | 49167.3 | 49279.9/49088.8 | 49125.8 | — | 349.07 | 0.0036% | B/compra@48610.8 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-29 02:06 | ETH-USDT-SWAP | 1580.3 | 1583.9/1578.9 | 1582.3 | sup 1531.3 (ha 12 candles) | 13.00 | -0.0045% | — | descartado_rr_baixo_setup_B |
| 2026-12-29 02:06 | SOL-USDT-SWAP | 60.15 | 60.28/60.10 | 60.26 | — | 0.49500 | 0.0092% | B/venda@60.44 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-29 02:06 | XRP-USDT-SWAP | 0.77110 | 0.77420/0.77050 | 0.77180 | res 0.77470 (ha 5 candles) | 0.00565 | -0.0016% | — | sem_zona |
| 2026-12-29 02:06 | DOGE-USDT-SWAP | 0.04765 | 0.04778/0.04762 | 0.04770 | sup 0.04680 (ha 8 candles) | 0.00040 | 0.0100% | B/venda@0.04799 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-29 02:06 | ARB-USDT-SWAP | 0.09967 | 0.10047/0.09958 | 0.10042 | sup 0.09510 (ha 17 candles) | 0.00132 | -0.0073% | — | zona_expirada_setup_B |
| 2026-12-29 02:06 | WLD-USDT-SWAP | 0.25410 | 0.25570/0.25360 | 0.25430 | sup 0.23710 (ha 9 candles) | 0.00347 | -0.0019% | B/venda@0.23930 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-29 02:06 | SUI-USDT-SWAP | 0.56330 | 0.56520/0.56180 | 0.56330 | sup 0.54180 (ha 8 candles) | 0.00609 | 0.0039% | — | sem_zona |
| 2026-12-29 02:06 | UNI-USDT-SWAP | 4.7450 | 4.8360/4.7420 | 4.8330 | res 4.5260 (ha 13 candles) | 0.08164 | 0.0100% | A/compra@4.5260 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-29 02:06 | LINK-USDT-SWAP | 7.7110 | 7.7630/7.7050 | 7.7250 | — | 0.08143 | 0.0100% | B/venda@7.6710 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-29 03:06 | BTC-USDT-SWAP | 49019.6 | 49266.7/48968.5 | 49125.8 | — | 334.24 | 0.0022% | B/compra@48610.8 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-29 03:06 | ETH-USDT-SWAP | 1576.9 | 1585.9/1574.2 | 1582.3 | sup 1531.3 (ha 13 candles) | 12.67 | -0.0039% | — | sem_zona |
| 2026-12-29 03:06 | SOL-USDT-SWAP | 60.13 | 60.38/60.00 | 60.26 | — | 0.47857 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-29 03:06 | XRP-USDT-SWAP | 0.76720 | 0.77110/0.76620 | 0.77180 | res 0.77470 (ha 6 candles) | 0.00539 | -0.0027% | — | sem_zona |
| 2026-12-29 03:06 | DOGE-USDT-SWAP | 0.04756 | 0.04784/0.04747 | 0.04770 | sup 0.04680 (ha 9 candles) | 0.00039 | 0.0071% | B/venda@0.04799 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-29 03:06 | ARB-USDT-SWAP | 0.09957 | 0.10005/0.09916 | 0.10042 | sup 0.09510 (ha 18 candles) | 0.00129 | -0.0062% | — | sem_zona |
| 2026-12-29 03:06 | WLD-USDT-SWAP | 0.24990 | 0.25400/0.24950 | 0.25430 | sup 0.23710 (ha 10 candles) | 0.00356 | -0.0002% | — | zona_expirada_setup_B |
| 2026-12-29 03:06 | SUI-USDT-SWAP | 0.56050 | 0.56440/0.55930 | 0.56330 | sup 0.54180 (ha 9 candles) | 0.00591 | 0.0036% | — | sem_zona |
| 2026-12-29 03:06 | UNI-USDT-SWAP | 4.7290 | 4.7770/4.7170 | 4.8330 | res 4.5260 (ha 14 candles) | 0.07993 | 0.0100% | A/compra@4.5260 (0t/3c) | zona_mapeada_setup_A |
| 2026-12-29 03:06 | LINK-USDT-SWAP | 7.6800 | 7.7440/7.6680 | 7.7250 | — | 0.07971 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-29 04:06 | BTC-USDT-SWAP | 48915.6 | 49039.9/48880.5 | 49125.8 | — | 311.91 | 0.0017% | B/compra@48610.8 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-29 04:06 | ETH-USDT-SWAP | 1571.2 | 1577.7/1569.6 | 1582.3 | sup 1531.3 (ha 14 candles) | 12.11 | -0.0018% | — | sem_zona |
| 2026-12-29 04:06 | SOL-USDT-SWAP | 60.07 | 60.27/60.01 | 60.26 | — | 0.45429 | 0.0100% | B/venda@59.85 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 04:06 | XRP-USDT-SWAP | 0.76680 | 0.76830/0.76610 | 0.77180 | res 0.77470 (ha 7 candles) | 0.00511 | -0.0023% | — | sem_zona |
| 2026-12-29 04:06 | DOGE-USDT-SWAP | 0.04742 | 0.04763/0.04738 | 0.04770 | sup 0.04680 (ha 10 candles) | 0.00038 | 0.0082% | B/venda@0.04799 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-29 04:06 | ARB-USDT-SWAP | 0.09928 | 0.09975/0.09908 | 0.10042 | sup 0.09510 (ha 19 candles) | 0.00127 | -0.0035% | — | sem_zona |
| 2026-12-29 04:06 | WLD-USDT-SWAP | 0.24860 | 0.25050/0.24840 | 0.25430 | sup 0.23710 (ha 11 candles) | 0.00354 | 0.0042% | — | sem_zona |
| 2026-12-29 04:06 | SUI-USDT-SWAP | 0.56090 | 0.56250/0.55880 | 0.56330 | sup 0.54180 (ha 10 candles) | 0.00584 | 0.0045% | — | sem_zona |
| 2026-12-29 04:06 | UNI-USDT-SWAP | 4.6950 | 4.7390/4.6920 | 4.8330 | res 4.8550 (ha 3 candles) | 0.08029 | 0.0100% | A/compra@4.5260 (0t/4c) | zona_mapeada_setup_A |
| 2026-12-29 04:06 | LINK-USDT-SWAP | 7.6500 | 7.6990/7.6470 | 7.7250 | — | 0.07893 | 0.0100% | — | sem_zona |
| 2026-12-29 05:06 | BTC-USDT-SWAP | 48484.4 | 48949.4/48440.9 | 48484.4 | — | 337.36 | 0.0013% | — | invalidado_setup_B |
| 2026-12-29 05:06 | ETH-USDT-SWAP | 1555.3 | 1573.3/1553.3 | 1555.3 | sup 1531.3 (ha 15 candles) | 13.07 | 0.0008% | — | sem_zona |
| 2026-12-29 05:06 | SOL-USDT-SWAP | 59.62 | 60.08/59.54 | 59.62 | — | 0.47357 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-29 05:06 | XRP-USDT-SWAP | 0.75920 | 0.76690/0.75790 | 0.75920 | — | 0.00551 | -0.0010% | B/venda@0.75930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 05:06 | DOGE-USDT-SWAP | 0.04689 | 0.04744/0.04681 | 0.04689 | sup 0.04680 (ha 11 candles) | 0.00041 | 0.0074% | B/venda@0.04799 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-29 05:06 | ARB-USDT-SWAP | 0.09799 | 0.09930/0.09786 | 0.09799 | sup 0.09510 (ha 20 candles) | 0.00132 | -0.0009% | — | sem_zona |
| 2026-12-29 05:06 | WLD-USDT-SWAP | 0.24590 | 0.24870/0.24510 | 0.24590 | sup 0.23710 (ha 12 candles) | 0.00368 | 0.0063% | — | sem_zona |
| 2026-12-29 05:06 | SUI-USDT-SWAP | 0.55650 | 0.56250/0.55520 | 0.55650 | sup 0.54180 (ha 11 candles) | 0.00602 | 0.0040% | — | sem_zona |
| 2026-12-29 05:06 | UNI-USDT-SWAP | 4.6410 | 4.7060/4.6250 | 4.6410 | res 4.8550 (ha 4 candles) | 0.08286 | 0.0100% | A/compra@4.5260 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-29 05:06 | LINK-USDT-SWAP | 7.5840 | 7.6720/7.5680 | 7.5840 | — | 0.08271 | 0.0074% | — | sem_zona |
| 2026-12-29 06:06 | BTC-USDT-SWAP | 48666.1 | 48835.8/48260.0 | 48484.4 | — | 360.00 | 0.0007% | — | sem_zona |
| 2026-12-29 06:06 | ETH-USDT-SWAP | 1559.7 | 1565.9/1541.8 | 1555.3 | sup 1531.3 (ha 16 candles) | 14.27 | 0.0016% | — | sem_zona |
| 2026-12-29 06:06 | SOL-USDT-SWAP | 59.86 | 60.04/59.35 | 59.62 | — | 0.50000 | 0.0100% | B/compra@59.51 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 06:06 | XRP-USDT-SWAP | 0.76170 | 0.76440/0.75600 | 0.75920 | — | 0.00586 | -0.0004% | — | invalidado_setup_B |
| 2026-12-29 06:06 | DOGE-USDT-SWAP | 0.04699 | 0.04721/0.04651 | 0.04689 | sup 0.04680 (ha 12 candles) | 0.00044 | 0.0065% | B/venda@0.04799 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-29 06:06 | ARB-USDT-SWAP | 0.09846 | 0.09917/0.09735 | 0.09799 | sup 0.09510 (ha 21 candles) | 0.00137 | -0.0005% | — | sem_zona |
| 2026-12-29 06:06 | WLD-USDT-SWAP | 0.24530 | 0.24710/0.24460 | 0.24590 | sup 0.23710 (ha 13 candles) | 0.00370 | 0.0081% | — | sem_zona |
| 2026-12-29 06:06 | SUI-USDT-SWAP | 0.55870 | 0.56120/0.55370 | 0.55650 | sup 0.54180 (ha 12 candles) | 0.00630 | 0.0063% | B/venda@0.55470 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 06:06 | UNI-USDT-SWAP | 4.6750 | 4.7090/4.6190 | 4.6410 | res 4.8550 (ha 5 candles) | 0.08736 | 0.0083% | A/compra@4.5260 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-29 06:06 | LINK-USDT-SWAP | 7.6320 | 7.6630/7.5420 | 7.5840 | — | 0.08771 | 0.0038% | — | sem_zona |
| 2026-12-29 07:06 | BTC-USDT-SWAP | 48635.8 | 48807.9/48601.4 | 48484.4 | — | 360.77 | 0.0001% | — | sem_zona |
| 2026-12-29 07:06 | ETH-USDT-SWAP | 1557.6 | 1563.2/1556.3 | 1555.3 | sup 1531.3 (ha 17 candles) | 13.94 | 0.0032% | — | sem_zona |
| 2026-12-29 07:06 | SOL-USDT-SWAP | 59.81 | 59.99/59.72 | 59.62 | — | 0.49714 | 0.0100% | B/compra@59.51 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-29 07:06 | XRP-USDT-SWAP | 0.76030 | 0.76280/0.75960 | 0.75920 | — | 0.00586 | 0.0008% | B/venda@0.76180 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 07:06 | DOGE-USDT-SWAP | 0.04688 | 0.04703/0.04682 | 0.04689 | sup 0.04680 (ha 13 candles) | 0.00044 | 0.0082% | B/venda@0.04799 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-29 07:06 | ARB-USDT-SWAP | 0.09806 | 0.09857/0.09797 | 0.09799 | sup 0.09510 (ha 22 candles) | 0.00136 | -0.0009% | — | sem_zona |
| 2026-12-29 07:06 | WLD-USDT-SWAP | 0.24450 | 0.24600/0.24440 | 0.24590 | sup 0.23710 (ha 14 candles) | 0.00354 | 0.0065% | — | sem_zona |
| 2026-12-29 07:06 | SUI-USDT-SWAP | 0.55710 | 0.55960/0.55710 | 0.55650 | sup 0.54180 (ha 13 candles) | 0.00614 | 0.0080% | B/venda@0.55470 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-29 07:06 | UNI-USDT-SWAP | 4.6510 | 4.6920/4.6500 | 4.6410 | res 4.8550 (ha 6 candles) | 0.08836 | 0.0065% | A/compra@4.5260 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-29 07:06 | LINK-USDT-SWAP | 7.5870 | 7.6430/7.5830 | 7.5840 | — | 0.08929 | 0.0001% | B/compra@7.5280 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 08:06 | BTC-USDT-SWAP | 48300.1 | 48671.4/48209.4 | 48484.4 | — | 374.62 | 0.0007% | — | sem_zona |
| 2026-12-29 08:06 | ETH-USDT-SWAP | 1548.2 | 1558.6/1545.1 | 1555.3 | sup 1531.3 (ha 18 candles) | 14.21 | 0.0029% | — | sem_zona |
| 2026-12-29 08:06 | SOL-USDT-SWAP | 59.41 | 59.85/59.31 | 59.62 | — | 0.49429 | 0.0100% | B/compra@59.51 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-29 08:06 | XRP-USDT-SWAP | 0.75390 | 0.76060/0.75300 | 0.75920 | — | 0.00601 | 0.0022% | — | descartado_rr_baixo_setup_B |
| 2026-12-29 08:06 | DOGE-USDT-SWAP | 0.04630 | 0.04691/0.04616 | 0.04689 | sup 0.04680 (ha 14 candles) | 0.00045 | 0.0092% | B/venda@0.04799 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-29 08:06 | ARB-USDT-SWAP | 0.09701 | 0.09816/0.09654 | 0.09799 | sup 0.09510 (ha 23 candles) | 0.00138 | 0.0011% | — | sem_zona |
| 2026-12-29 08:06 | WLD-USDT-SWAP | 0.24170 | 0.24490/0.24060 | 0.24590 | sup 0.23710 (ha 15 candles) | 0.00366 | 0.0033% | — | sem_zona |
| 2026-12-29 08:06 | SUI-USDT-SWAP | 0.55250 | 0.55860/0.55140 | 0.55650 | sup 0.54180 (ha 14 candles) | 0.00611 | 0.0087% | — | descartado_rr_baixo_setup_B |
| 2026-12-29 08:06 | UNI-USDT-SWAP | 4.6350 | 4.6660/4.6150 | 4.6410 | res 4.8550 (ha 7 candles) | 0.08807 | 0.0062% | — | zona_expirada_setup_A |
| 2026-12-29 08:06 | LINK-USDT-SWAP | 7.5260 | 7.5890/7.5070 | 7.5840 | — | 0.08979 | -0.0023% | B/compra@7.5280 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-29 09:06 | BTC-USDT-SWAP | 48261.8 | 48449.9/48149.4 | 48261.8 | — | 373.28 | 0.0020% | — | sem_zona |
| 2026-12-29 09:06 | ETH-USDT-SWAP | 1547.9 | 1553.5/1544.3 | 1547.9 | sup 1541.8 (ha 3 candles) | 13.88 | 0.0029% | — | sem_zona |
| 2026-12-29 09:06 | SOL-USDT-SWAP | 59.50 | 59.71/59.29 | 59.50 | — | 0.48500 | 0.0100% | B/compra@59.51 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-29 09:06 | XRP-USDT-SWAP | 0.75470 | 0.75770/0.75200 | 0.75470 | sup 0.76520 (ha 9 candles) | 0.00601 | 0.0029% | A/venda@0.76520 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-29 09:06 | DOGE-USDT-SWAP | 0.04630 | 0.04650/0.04583 | 0.04630 | sup 0.04680 (ha 15 candles) | 0.00047 | 0.0088% | — | zona_expirada_setup_B |
| 2026-12-29 09:06 | ARB-USDT-SWAP | 0.09746 | 0.09793/0.09678 | 0.09746 | sup 0.09510 (ha 24 candles) | 0.00140 | 0.0058% | — | sem_zona |
| 2026-12-29 09:06 | WLD-USDT-SWAP | 0.24210 | 0.24320/0.24010 | 0.24210 | sup 0.23710 (ha 16 candles) | 0.00369 | -0.0005% | — | sem_zona |
| 2026-12-29 09:06 | SUI-USDT-SWAP | 0.55380 | 0.55610/0.55050 | 0.55380 | sup 0.54180 (ha 15 candles) | 0.00615 | 0.0096% | — | sem_zona |
| 2026-12-29 09:06 | UNI-USDT-SWAP | 4.6560 | 4.6760/4.6200 | 4.6560 | res 4.8550 (ha 8 candles) | 0.08786 | 0.0052% | — | sem_zona |
| 2026-12-29 09:06 | LINK-USDT-SWAP | 7.5420 | 7.5670/7.5000 | 7.5420 | — | 0.09029 | -0.0023% | — | descartado_rr_baixo_setup_B |
| 2026-12-29 10:06 | BTC-USDT-SWAP | 48345.6 | 48427.6/48200.0 | 48261.8 | — | 364.27 | 0.0029% | — | sem_zona |
| 2026-12-29 10:06 | ETH-USDT-SWAP | 1549.3 | 1552.5/1545.6 | 1547.9 | sup 1541.8 (ha 4 candles) | 13.53 | 0.0033% | — | sem_zona |
| 2026-12-29 10:06 | SOL-USDT-SWAP | 59.58 | 59.61/59.37 | 59.50 | — | 0.46571 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-29 10:06 | XRP-USDT-SWAP | 0.75370 | 0.75610/0.75220 | 0.75470 | sup 0.76520 (ha 10 candles) | 0.00589 | 0.0041% | A/venda@0.76520 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-29 10:06 | DOGE-USDT-SWAP | 0.04641 | 0.04649/0.04615 | 0.04630 | sup 0.04680 (ha 16 candles) | 0.00047 | 0.0093% | A/venda@0.04680 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-29 10:06 | ARB-USDT-SWAP | 0.09716 | 0.09758/0.09704 | 0.09746 | sup 0.09510 (ha 25 candles) | 0.00137 | 0.0079% | — | sem_zona |
| 2026-12-29 10:06 | WLD-USDT-SWAP | 0.24190 | 0.24350/0.24080 | 0.24210 | sup 0.23710 (ha 17 candles) | 0.00374 | -0.0044% | — | sem_zona |
| 2026-12-29 10:06 | SUI-USDT-SWAP | 0.55390 | 0.55590/0.55200 | 0.55380 | sup 0.54180 (ha 16 candles) | 0.00612 | 0.0088% | — | sem_zona |
| 2026-12-29 10:06 | UNI-USDT-SWAP | 4.6590 | 4.6650/4.6320 | 4.6560 | res 4.8550 (ha 9 candles) | 0.08686 | 0.0028% | — | sem_zona |
| 2026-12-29 10:06 | LINK-USDT-SWAP | 7.5430 | 7.5500/7.5100 | 7.5420 | — | 0.08850 | -0.0035% | — | sem_zona |
| 2026-12-29 11:06 | BTC-USDT-SWAP | 48240.0 | 48366.7/48081.9 | 48261.8 | — | 340.84 | 0.0043% | — | sem_zona |
| 2026-12-29 11:06 | ETH-USDT-SWAP | 1546.3 | 1551.3/1541.2 | 1547.9 | sup 1541.8 (ha 5 candles) | 12.47 | 0.0030% | — | sem_zona |
| 2026-12-29 11:06 | SOL-USDT-SWAP | 59.45 | 59.62/59.34 | 59.50 | — | 0.42786 | 0.0100% | B/compra@59.38 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 11:06 | XRP-USDT-SWAP | 0.75210 | 0.75430/0.74970 | 0.75470 | sup 0.76520 (ha 11 candles) | 0.00562 | 0.0041% | A/venda@0.76520 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-29 11:06 | DOGE-USDT-SWAP | 0.04612 | 0.04644/0.04601 | 0.04630 | sup 0.04680 (ha 17 candles) | 0.00046 | 0.0100% | A/venda@0.04680 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-29 11:06 | ARB-USDT-SWAP | 0.09672 | 0.09755/0.09671 | 0.09746 | sup 0.09654 (ha 3 candles) | 0.00126 | 0.0094% | — | sem_zona |
| 2026-12-29 11:06 | WLD-USDT-SWAP | 0.23920 | 0.24200/0.23840 | 0.24210 | sup 0.23710 (ha 18 candles) | 0.00355 | -0.0075% | B/venda@0.23930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 11:06 | SUI-USDT-SWAP | 0.55070 | 0.55510/0.54920 | 0.55380 | sup 0.54180 (ha 17 candles) | 0.00569 | 0.0090% | — | sem_zona |
| 2026-12-29 11:06 | UNI-USDT-SWAP | 4.6320 | 4.6670/4.6170 | 4.6560 | res 4.8550 (ha 10 candles) | 0.07771 | 0.0008% | — | sem_zona |
| 2026-12-29 11:06 | LINK-USDT-SWAP | 7.5200 | 7.5460/7.5040 | 7.5420 | — | 0.08086 | -0.0044% | B/compra@7.4740 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 11:20 | BTC-USDT-SWAP | 48240.0 | 48366.7/48081.9 | 48261.8 | — | 340.84 | 0.0048% | — | sem_zona |
| 2026-12-29 11:20 | ETH-USDT-SWAP | 1546.3 | 1551.3/1541.2 | 1547.9 | sup 1541.8 (ha 5 candles) | 12.47 | 0.0032% | — | sem_zona |
| 2026-12-29 11:20 | SOL-USDT-SWAP | 59.45 | 59.62/59.34 | 59.50 | — | 0.42786 | 0.0100% | B/compra@59.38 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 11:20 | XRP-USDT-SWAP | 0.75210 | 0.75430/0.74970 | 0.75470 | sup 0.76520 (ha 11 candles) | 0.00562 | 0.0041% | A/venda@0.76520 (0t/2c) | zona_mapeada_setup_A |
| 2026-12-29 11:20 | DOGE-USDT-SWAP | 0.04612 | 0.04644/0.04601 | 0.04630 | sup 0.04680 (ha 17 candles) | 0.00046 | 0.0100% | A/venda@0.04680 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-29 11:20 | ARB-USDT-SWAP | 0.09672 | 0.09755/0.09671 | 0.09746 | sup 0.09654 (ha 3 candles) | 0.00126 | 0.0097% | — | sem_zona |
| 2026-12-29 11:20 | WLD-USDT-SWAP | 0.23920 | 0.24200/0.23840 | 0.24210 | sup 0.23710 (ha 18 candles) | 0.00355 | -0.0088% | B/venda@0.23930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-29 11:20 | SUI-USDT-SWAP | 0.55070 | 0.55510/0.54920 | 0.55380 | sup 0.54180 (ha 17 candles) | 0.00569 | 0.0088% | — | sem_zona |
| 2026-12-29 11:20 | UNI-USDT-SWAP | 4.6320 | 4.6670/4.6170 | 4.6560 | res 4.8550 (ha 10 candles) | 0.07771 | 0.0002% | — | sem_zona |
| 2026-12-29 11:20 | LINK-USDT-SWAP | 7.5200 | 7.5460/7.5040 | 7.5420 | — | 0.08086 | -0.0055% | B/compra@7.4740 (0t/0c) | zona_mapeada_setup_B |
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
