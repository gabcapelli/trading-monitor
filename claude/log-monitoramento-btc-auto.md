# Log de Monitoramento Automatico -- Multi-Par (script gratuito, GitHub Actions)

> Gerado por script Python sem LLM (ver monitor/fetch_and_check.py). Fonte: OKX. Cobre os pares em PAIRS (configuracao no topo do script) -- BTC-USDT-SWAP e os demais adicionados na expansao de 07/09/2026. Leitura e MECANICA (regras objetivas da secao 4 do plano), sem a prosa qualitativa que o Claude gerava -- cole este log numa conversa do Claude se quiser a leitura interpretativa.

| Data/Hora (BRT) | Par | Close 1h | High/Low 1h | Close 4h | Swing 1h ref | ATR 1h | Funding | Zona ativa | Status checklist |
|---|---|---|---|---|---|---|---|---|---|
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
| 2026-12-19 08:06 | BTC-USDT-SWAP | 47150.1 | 47173.4/46858.7 | 47226.9 | res 47273.2 (ha 9 candles) | 479.57 | 0.0100% | A/compra@46000.0 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-19 08:06 | ETH-USDT-SWAP | 1569.2 | 1570.8/1559.1 | 1575.3 | res 1573.7 (ha 9 candles) | 22.79 | 0.0100% | — | sem_zona |
| 2026-12-19 08:06 | SOL-USDT-SWAP | 59.99 | 60.24/59.76 | 60.15 | res 55.90 (ha 28 candles) | 0.76357 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-19 08:06 | XRP-USDT-SWAP | 0.79720 | 0.79840/0.79340 | 0.79830 | res 0.79190 (ha 37 candles) | 0.00836 | 0.0100% | — | sem_zona |
| 2026-12-19 08:06 | DOGE-USDT-SWAP | 0.05039 | 0.05051/0.04995 | 0.04998 | res 0.04997 (ha 8 candles) | 0.00064 | 0.0100% | — | sem_zona |
| 2026-12-19 08:06 | ARB-USDT-SWAP | 0.11137 | 0.11186/0.11120 | 0.11155 | res 0.11248 (ha 5 candles) | 0.00138 | 0.0100% | — | sem_zona |
| 2026-12-19 08:06 | WLD-USDT-SWAP | 0.25660 | 0.26030/0.25510 | 0.26340 | res 0.27330 (ha 3 candles) | 0.00659 | 0.0030% | A/compra@0.23010 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-19 08:06 | SUI-USDT-SWAP | 0.61710 | 0.61910/0.61400 | 0.61580 | res 0.58240 (ha 41 candles) | 0.00782 | 0.0100% | A/compra@0.58240 (0t/5c) | zona_mapeada_setup_A |
| 2026-12-19 08:06 | UNI-USDT-SWAP | 4.4710 | 4.4870/4.4310 | 4.4310 | res 4.4980 (ha 3 candles) | 0.06893 | -0.0029% | — | sem_zona |
| 2026-12-19 08:06 | LINK-USDT-SWAP | 8.0020 | 8.0280/7.9910 | 7.9690 | — | 0.09421 | 0.0011% | — | sem_zona |
| 2026-12-19 09:06 | BTC-USDT-SWAP | 47199.9 | 47287.3/47083.2 | 47199.9 | res 47470.0 (ha 3 candles) | 442.61 | 0.0095% | — | zona_expirada_setup_A |
| 2026-12-19 09:06 | ETH-USDT-SWAP | 1562.8 | 1573.8/1562.3 | 1562.8 | res 1589.5 (ha 3 candles) | 20.22 | 0.0100% | — | sem_zona |
| 2026-12-19 09:06 | SOL-USDT-SWAP | 60.48 | 60.54/59.83 | 60.48 | res 60.64 (ha 3 candles) | 0.71143 | 0.0100% | — | sem_zona |
| 2026-12-19 09:06 | XRP-USDT-SWAP | 0.79930 | 0.80070/0.79700 | 0.79930 | res 0.80260 (ha 3 candles) | 0.00755 | 0.0100% | — | sem_zona |
| 2026-12-19 09:06 | DOGE-USDT-SWAP | 0.05016 | 0.05059/0.05013 | 0.05016 | res 0.04997 (ha 9 candles) | 0.00059 | 0.0100% | — | sem_zona |
| 2026-12-19 09:06 | ARB-USDT-SWAP | 0.11070 | 0.11151/0.11061 | 0.11070 | res 0.11248 (ha 6 candles) | 0.00123 | 0.0100% | — | sem_zona |
| 2026-12-19 09:06 | WLD-USDT-SWAP | 0.25670 | 0.25920/0.25520 | 0.25670 | res 0.27330 (ha 4 candles) | 0.00656 | 0.0080% | — | zona_expirada_setup_A |
| 2026-12-19 09:06 | SUI-USDT-SWAP | 0.61720 | 0.61960/0.61610 | 0.61720 | res 0.58240 (ha 42 candles) | 0.00713 | 0.0100% | A/compra@0.58240 (0t/6c) | zona_mapeada_setup_A |
| 2026-12-19 09:06 | UNI-USDT-SWAP | 4.4470 | 4.5080/4.4420 | 4.4470 | res 4.4980 (ha 4 candles) | 0.06300 | -0.0021% | — | sem_zona |
| 2026-12-19 09:06 | LINK-USDT-SWAP | 7.9720 | 8.0150/7.9690 | 7.9720 | — | 0.08443 | -0.0006% | — | sem_zona |
| 2026-12-19 10:06 | BTC-USDT-SWAP | 47180.4 | 47222.7/47000.0 | 47199.9 | res 47470.0 (ha 4 candles) | 416.63 | 0.0076% | — | sem_zona |
| 2026-12-19 10:06 | ETH-USDT-SWAP | 1562.7 | 1565.4/1551.4 | 1562.8 | res 1589.5 (ha 4 candles) | 19.35 | 0.0100% | — | sem_zona |
| 2026-12-19 10:06 | SOL-USDT-SWAP | 60.22 | 60.49/60.04 | 60.48 | res 60.64 (ha 4 candles) | 0.68071 | 0.0100% | — | sem_zona |
| 2026-12-19 10:06 | XRP-USDT-SWAP | 0.79680 | 0.80020/0.79350 | 0.79930 | res 0.80260 (ha 4 candles) | 0.00719 | 0.0100% | — | sem_zona |
| 2026-12-19 10:06 | DOGE-USDT-SWAP | 0.04996 | 0.05021/0.04976 | 0.05016 | res 0.04997 (ha 10 candles) | 0.00058 | 0.0100% | — | sem_zona |
| 2026-12-19 10:06 | ARB-USDT-SWAP | 0.11072 | 0.11079/0.11010 | 0.11070 | res 0.11256 (ha 3 candles) | 0.00114 | 0.0100% | — | sem_zona |
| 2026-12-19 10:06 | WLD-USDT-SWAP | 0.25770 | 0.25890/0.25340 | 0.25670 | res 0.27330 (ha 5 candles) | 0.00649 | 0.0086% | — | sem_zona |
| 2026-12-19 10:06 | SUI-USDT-SWAP | 0.61570 | 0.61770/0.61200 | 0.61720 | res 0.62460 (ha 3 candles) | 0.00691 | 0.0100% | A/compra@0.58240 (0t/7c) | zona_mapeada_setup_A |
| 2026-12-19 10:06 | UNI-USDT-SWAP | 4.4590 | 4.4660/4.4210 | 4.4470 | res 4.4980 (ha 5 candles) | 0.05957 | 0.0011% | — | sem_zona |
| 2026-12-19 10:06 | LINK-USDT-SWAP | 7.9950 | 7.9950/7.9320 | 7.9720 | — | 0.08164 | 0.0028% | — | sem_zona |
| 2026-12-19 11:06 | BTC-USDT-SWAP | 47277.1 | 47355.7/47125.0 | 47199.9 | res 47470.0 (ha 5 candles) | 413.28 | 0.0053% | — | sem_zona |
| 2026-12-19 11:06 | ETH-USDT-SWAP | 1562.5 | 1565.8/1555.6 | 1562.8 | res 1589.5 (ha 5 candles) | 19.51 | 0.0100% | — | sem_zona |
| 2026-12-19 11:06 | SOL-USDT-SWAP | 60.24 | 60.42/59.93 | 60.48 | res 60.64 (ha 5 candles) | 0.69071 | 0.0094% | — | sem_zona |
| 2026-12-19 11:06 | XRP-USDT-SWAP | 0.79420 | 0.79860/0.79150 | 0.79930 | res 0.80260 (ha 5 candles) | 0.00746 | 0.0100% | — | sem_zona |
| 2026-12-19 11:06 | DOGE-USDT-SWAP | 0.05009 | 0.05021/0.04992 | 0.05016 | res 0.04997 (ha 11 candles) | 0.00058 | 0.0100% | — | sem_zona |
| 2026-12-19 11:06 | ARB-USDT-SWAP | 0.11045 | 0.11078/0.11028 | 0.11070 | res 0.11256 (ha 4 candles) | 0.00109 | 0.0100% | — | sem_zona |
| 2026-12-19 11:06 | WLD-USDT-SWAP | 0.25580 | 0.25940/0.25490 | 0.25670 | res 0.27330 (ha 6 candles) | 0.00658 | 0.0070% | — | sem_zona |
| 2026-12-19 11:06 | SUI-USDT-SWAP | 0.61250 | 0.61750/0.61210 | 0.61720 | res 0.62460 (ha 4 candles) | 0.00692 | 0.0100% | — | zona_expirada_setup_A |
| 2026-12-19 11:06 | UNI-USDT-SWAP | 4.4950 | 4.5030/4.4530 | 4.4470 | res 4.4980 (ha 6 candles) | 0.05779 | 0.0059% | — | sem_zona |
| 2026-12-19 11:06 | LINK-USDT-SWAP | 8.0150 | 8.0260/7.9830 | 7.9720 | — | 0.07707 | 0.0065% | — | sem_zona |
| 2026-12-19 12:06 | BTC-USDT-SWAP | 47267.1 | 47395.2/47201.6 | 47199.9 | res 47470.0 (ha 6 candles) | 377.25 | 0.0043% | — | sem_zona |
| 2026-12-19 12:06 | ETH-USDT-SWAP | 1559.0 | 1567.8/1558.4 | 1562.8 | res 1589.5 (ha 6 candles) | 16.48 | 0.0086% | — | sem_zona |
| 2026-12-19 12:06 | SOL-USDT-SWAP | 60.42 | 60.58/60.20 | 60.48 | res 60.64 (ha 6 candles) | 0.57143 | 0.0067% | — | sem_zona |
| 2026-12-19 12:06 | XRP-USDT-SWAP | 0.79870 | 0.79930/0.79380 | 0.79930 | res 0.80260 (ha 6 candles) | 0.00682 | 0.0100% | — | sem_zona |
| 2026-12-19 12:06 | DOGE-USDT-SWAP | 0.04987 | 0.05016/0.04979 | 0.05016 | res 0.05059 (ha 3 candles) | 0.00052 | 0.0100% | — | sem_zona |
| 2026-12-19 12:06 | ARB-USDT-SWAP | 0.10944 | 0.11052/0.10944 | 0.11070 | res 0.11256 (ha 5 candles) | 0.00101 | 0.0100% | — | sem_zona |
| 2026-12-19 12:06 | WLD-USDT-SWAP | 0.25600 | 0.25810/0.25440 | 0.25670 | res 0.27330 (ha 7 candles) | 0.00644 | 0.0040% | — | sem_zona |
| 2026-12-19 12:06 | SUI-USDT-SWAP | 0.60690 | 0.61260/0.60570 | 0.61720 | res 0.62460 (ha 5 candles) | 0.00651 | 0.0100% | — | sem_zona |
| 2026-12-19 12:06 | UNI-USDT-SWAP | 4.4450 | 4.5030/4.4430 | 4.4470 | res 4.5080 (ha 3 candles) | 0.05579 | 0.0075% | — | sem_zona |
| 2026-12-19 12:06 | LINK-USDT-SWAP | 7.9640 | 8.0260/7.9640 | 7.9720 | — | 0.06893 | 0.0073% | — | sem_zona |
| 2026-12-19 13:06 | BTC-USDT-SWAP | 47223.9 | 47448.9/47219.8 | 47223.9 | res 47470.0 (ha 7 candles) | 315.16 | 0.0041% | — | sem_zona |
| 2026-12-19 13:06 | ETH-USDT-SWAP | 1562.8 | 1566.6/1558.0 | 1562.8 | res 1589.5 (ha 7 candles) | 14.65 | 0.0059% | — | sem_zona |
| 2026-12-19 13:06 | SOL-USDT-SWAP | 60.27 | 60.67/60.25 | 60.27 | res 60.64 (ha 7 candles) | 0.52500 | 0.0044% | — | sem_zona |
| 2026-12-19 13:06 | XRP-USDT-SWAP | 0.79730 | 0.80010/0.79700 | 0.79730 | res 0.80260 (ha 7 candles) | 0.00587 | 0.0100% | — | sem_zona |
| 2026-12-19 13:06 | DOGE-USDT-SWAP | 0.05029 | 0.05036/0.04983 | 0.05029 | res 0.05059 (ha 4 candles) | 0.00047 | 0.0100% | — | sem_zona |
| 2026-12-19 13:06 | ARB-USDT-SWAP | 0.10981 | 0.11103/0.10916 | 0.10981 | res 0.11256 (ha 6 candles) | 0.00095 | 0.0100% | — | sem_zona |
| 2026-12-19 13:06 | WLD-USDT-SWAP | 0.25900 | 0.26180/0.25470 | 0.25900 | res 0.27330 (ha 8 candles) | 0.00624 | 0.0002% | — | sem_zona |
| 2026-12-19 13:06 | SUI-USDT-SWAP | 0.60190 | 0.60700/0.60060 | 0.60190 | res 0.62460 (ha 6 candles) | 0.00586 | 0.0100% | — | sem_zona |
| 2026-12-19 13:06 | UNI-USDT-SWAP | 4.4890 | 4.4930/4.4400 | 4.4890 | res 4.5080 (ha 4 candles) | 0.05357 | 0.0091% | — | sem_zona |
| 2026-12-19 13:06 | LINK-USDT-SWAP | 7.9640 | 7.9920/7.9570 | 7.9640 | — | 0.05993 | 0.0075% | — | sem_zona |
| 2026-12-19 14:06 | BTC-USDT-SWAP | 47168.5 | 47248.0/47100.6 | 47223.9 | res 47470.0 (ha 8 candles) | 291.51 | 0.0068% | — | sem_zona |
| 2026-12-19 14:06 | ETH-USDT-SWAP | 1561.9 | 1564.9/1560.3 | 1562.8 | res 1589.5 (ha 8 candles) | 13.48 | 0.0071% | — | sem_zona |
| 2026-12-19 14:06 | SOL-USDT-SWAP | 60.19 | 60.36/60.11 | 60.27 | res 60.64 (ha 8 candles) | 0.49143 | 0.0090% | — | sem_zona |
| 2026-12-19 14:06 | XRP-USDT-SWAP | 0.79710 | 0.79880/0.79560 | 0.79730 | res 0.80260 (ha 8 candles) | 0.00559 | 0.0100% | — | sem_zona |
| 2026-12-19 14:06 | DOGE-USDT-SWAP | 0.05018 | 0.05049/0.05013 | 0.05029 | res 0.05059 (ha 5 candles) | 0.00045 | 0.0100% | — | sem_zona |
| 2026-12-19 14:06 | ARB-USDT-SWAP | 0.10893 | 0.11001/0.10863 | 0.10981 | res 0.11256 (ha 7 candles) | 0.00097 | 0.0100% | — | sem_zona |
| 2026-12-19 14:06 | WLD-USDT-SWAP | 0.25870 | 0.26200/0.25700 | 0.25900 | res 0.27330 (ha 9 candles) | 0.00627 | -0.0069% | — | sem_zona |
| 2026-12-19 14:06 | SUI-USDT-SWAP | 0.60190 | 0.60230/0.59820 | 0.60190 | res 0.62460 (ha 7 candles) | 0.00556 | 0.0100% | — | sem_zona |
| 2026-12-19 14:06 | UNI-USDT-SWAP | 4.4960 | 4.5130/4.4730 | 4.4890 | res 4.5080 (ha 5 candles) | 0.05214 | 0.0091% | — | sem_zona |
| 2026-12-19 14:06 | LINK-USDT-SWAP | 7.9700 | 7.9800/7.9450 | 7.9640 | — | 0.05593 | 0.0100% | — | sem_zona |
| 2026-12-19 15:06 | BTC-USDT-SWAP | 46818.0 | 47221.2/46555.0 | 47223.9 | res 47470.0 (ha 9 candles) | 315.76 | 0.0066% | — | sem_zona |
| 2026-12-19 15:06 | ETH-USDT-SWAP | 1543.6 | 1565.7/1530.1 | 1562.8 | res 1589.5 (ha 9 candles) | 15.30 | 0.0050% | — | sem_zona |
| 2026-12-19 15:06 | SOL-USDT-SWAP | 59.53 | 60.26/59.11 | 60.27 | res 60.64 (ha 9 candles) | 0.52429 | 0.0078% | — | sem_zona |
| 2026-12-19 15:06 | XRP-USDT-SWAP | 0.78800 | 0.79810/0.78330 | 0.79730 | res 0.80260 (ha 9 candles) | 0.00614 | 0.0100% | — | sem_zona |
| 2026-12-19 15:06 | DOGE-USDT-SWAP | 0.04952 | 0.05021/0.04923 | 0.05029 | res 0.05059 (ha 6 candles) | 0.00049 | 0.0100% | — | sem_zona |
| 2026-12-19 15:06 | ARB-USDT-SWAP | 0.10838 | 0.10911/0.10724 | 0.10981 | res 0.11256 (ha 8 candles) | 0.00101 | 0.0100% | — | sem_zona |
| 2026-12-19 15:06 | WLD-USDT-SWAP | 0.25990 | 0.26250/0.25740 | 0.25900 | res 0.27330 (ha 10 candles) | 0.00620 | -0.0137% | — | sem_zona |
| 2026-12-19 15:06 | SUI-USDT-SWAP | 0.59670 | 0.60210/0.59170 | 0.60190 | res 0.62460 (ha 8 candles) | 0.00584 | 0.0100% | — | sem_zona |
| 2026-12-19 15:06 | UNI-USDT-SWAP | 4.4430 | 4.5040/4.4070 | 4.4890 | res 4.5080 (ha 6 candles) | 0.05436 | 0.0100% | — | sem_zona |
| 2026-12-19 15:06 | LINK-USDT-SWAP | 7.8820 | 7.9770/7.8280 | 7.9640 | — | 0.06300 | 0.0100% | — | sem_zona |
| 2026-12-19 16:06 | BTC-USDT-SWAP | 46843.7 | 47032.2/46655.0 | 47223.9 | res 47448.9 (ha 3 candles) | 321.99 | 0.0071% | — | sem_zona |
| 2026-12-19 16:06 | ETH-USDT-SWAP | 1544.4 | 1549.8/1533.6 | 1562.8 | res 1589.5 (ha 10 candles) | 15.89 | 0.0041% | — | sem_zona |
| 2026-12-19 16:06 | SOL-USDT-SWAP | 59.71 | 59.86/59.43 | 60.27 | res 60.67 (ha 3 candles) | 0.52071 | 0.0068% | — | sem_zona |
| 2026-12-19 16:06 | XRP-USDT-SWAP | 0.78940 | 0.79040/0.78460 | 0.79730 | res 0.80260 (ha 10 candles) | 0.00615 | 0.0100% | — | sem_zona |
| 2026-12-19 16:06 | DOGE-USDT-SWAP | 0.04963 | 0.04977/0.04930 | 0.05029 | res 0.05059 (ha 7 candles) | 0.00049 | 0.0100% | — | sem_zona |
| 2026-12-19 16:06 | ARB-USDT-SWAP | 0.10780 | 0.10848/0.10751 | 0.10981 | res 0.11103 (ha 3 candles) | 0.00101 | 0.0066% | — | sem_zona |
| 2026-12-19 16:06 | WLD-USDT-SWAP | 0.26160 | 0.26470/0.25940 | 0.25900 | res 0.27330 (ha 11 candles) | 0.00602 | -0.0139% | — | sem_zona |
| 2026-12-19 16:06 | SUI-USDT-SWAP | 0.59970 | 0.60040/0.59550 | 0.60190 | res 0.62460 (ha 9 candles) | 0.00591 | 0.0100% | — | sem_zona |
| 2026-12-19 16:06 | UNI-USDT-SWAP | 4.4520 | 4.4570/4.4290 | 4.4890 | res 4.5080 (ha 7 candles) | 0.05186 | 0.0100% | — | sem_zona |
| 2026-12-19 16:06 | LINK-USDT-SWAP | 7.8910 | 7.9110/7.8590 | 7.9640 | — | 0.06257 | 0.0100% | — | sem_zona |
| 2026-12-19 17:06 | BTC-USDT-SWAP | 46905.0 | 47092.6/46843.7 | 46905.0 | res 47448.9 (ha 4 candles) | 308.03 | 0.0065% | — | sem_zona |
| 2026-12-19 17:06 | ETH-USDT-SWAP | 1543.2 | 1551.9/1541.3 | 1543.2 | res 1589.5 (ha 11 candles) | 14.31 | 0.0024% | — | sem_zona |
| 2026-12-19 17:06 | SOL-USDT-SWAP | 59.84 | 60.02/59.69 | 59.84 | res 60.67 (ha 4 candles) | 0.48571 | 0.0046% | — | sem_zona |
| 2026-12-19 17:06 | XRP-USDT-SWAP | 0.79020 | 0.79270/0.78910 | 0.79020 | res 0.80260 (ha 11 candles) | 0.00597 | 0.0100% | — | sem_zona |
| 2026-12-19 17:06 | DOGE-USDT-SWAP | 0.04980 | 0.04991/0.04957 | 0.04980 | res 0.05049 (ha 3 candles) | 0.00048 | 0.0100% | — | sem_zona |
| 2026-12-19 17:06 | ARB-USDT-SWAP | 0.10773 | 0.10833/0.10766 | 0.10773 | res 0.11103 (ha 4 candles) | 0.00099 | 0.0026% | — | sem_zona |
| 2026-12-19 17:06 | WLD-USDT-SWAP | 0.26030 | 0.26190/0.25730 | 0.26030 | res 0.27330 (ha 12 candles) | 0.00574 | -0.0148% | — | sem_zona |
| 2026-12-19 17:06 | SUI-USDT-SWAP | 0.60180 | 0.60340/0.59960 | 0.60180 | res 0.62460 (ha 10 candles) | 0.00563 | 0.0100% | — | sem_zona |
| 2026-12-19 17:06 | UNI-USDT-SWAP | 4.4710 | 4.4870/4.4450 | 4.4710 | res 4.5130 (ha 3 candles) | 0.05200 | 0.0100% | — | sem_zona |
| 2026-12-19 17:06 | LINK-USDT-SWAP | 7.8580 | 7.9120/7.8500 | 7.8580 | — | 0.06021 | 0.0100% | — | sem_zona |
| 2026-12-19 18:06 | BTC-USDT-SWAP | 46968.2 | 47055.0/46813.5 | 46905.0 | res 47448.9 (ha 5 candles) | 301.61 | 0.0060% | — | sem_zona |
| 2026-12-19 18:06 | ETH-USDT-SWAP | 1548.6 | 1550.9/1539.2 | 1543.2 | res 1589.5 (ha 12 candles) | 14.57 | 0.0014% | — | sem_zona |
| 2026-12-19 18:06 | SOL-USDT-SWAP | 59.86 | 59.97/59.57 | 59.84 | res 60.67 (ha 5 candles) | 0.49500 | 0.0040% | — | sem_zona |
| 2026-12-19 18:06 | XRP-USDT-SWAP | 0.78950 | 0.79120/0.78730 | 0.79020 | res 0.80260 (ha 12 candles) | 0.00598 | 0.0100% | — | sem_zona |
| 2026-12-19 18:06 | DOGE-USDT-SWAP | 0.04959 | 0.04984/0.04947 | 0.04980 | res 0.05049 (ha 4 candles) | 0.00047 | 0.0100% | — | sem_zona |
| 2026-12-19 18:06 | ARB-USDT-SWAP | 0.10777 | 0.10792/0.10726 | 0.10773 | res 0.11103 (ha 5 candles) | 0.00099 | 0.0020% | — | sem_zona |
| 2026-12-19 18:06 | WLD-USDT-SWAP | 0.26040 | 0.26140/0.25730 | 0.26030 | res 0.27330 (ha 13 candles) | 0.00557 | -0.0144% | — | sem_zona |
| 2026-12-19 18:06 | SUI-USDT-SWAP | 0.60150 | 0.60350/0.59930 | 0.60180 | res 0.62460 (ha 11 candles) | 0.00564 | 0.0100% | — | sem_zona |
| 2026-12-19 18:06 | UNI-USDT-SWAP | 4.4840 | 4.4990/4.4520 | 4.4710 | res 4.5130 (ha 4 candles) | 0.05314 | 0.0100% | — | sem_zona |
| 2026-12-19 18:06 | LINK-USDT-SWAP | 7.8700 | 7.8740/7.8290 | 7.8580 | — | 0.05907 | 0.0100% | — | sem_zona |
| 2026-12-19 19:06 | BTC-USDT-SWAP | 47197.2 | 47316.9/46944.0 | 46905.0 | res 47448.9 (ha 6 candles) | 301.99 | 0.0051% | — | sem_zona |
| 2026-12-19 19:06 | ETH-USDT-SWAP | 1561.0 | 1565.6/1547.7 | 1543.2 | res 1589.5 (ha 13 candles) | 14.49 | 0.0015% | — | sem_zona |
| 2026-12-19 19:06 | SOL-USDT-SWAP | 60.39 | 60.47/59.82 | 59.84 | res 60.67 (ha 6 candles) | 0.50500 | 0.0046% | — | sem_zona |
| 2026-12-19 19:06 | XRP-USDT-SWAP | 0.79440 | 0.79590/0.78890 | 0.79020 | res 0.80260 (ha 13 candles) | 0.00588 | 0.0100% | — | sem_zona |
| 2026-12-19 19:06 | DOGE-USDT-SWAP | 0.05003 | 0.05010/0.04955 | 0.04980 | res 0.05049 (ha 5 candles) | 0.00047 | 0.0100% | — | sem_zona |
| 2026-12-19 19:06 | ARB-USDT-SWAP | 0.10954 | 0.10990/0.10768 | 0.10773 | res 0.11103 (ha 6 candles) | 0.00108 | -0.0016% | — | sem_zona |
| 2026-12-19 19:06 | WLD-USDT-SWAP | 0.25920 | 0.26320/0.25830 | 0.26030 | res 0.26470 (ha 3 candles) | 0.00509 | -0.0084% | — | sem_zona |
| 2026-12-19 19:06 | SUI-USDT-SWAP | 0.60750 | 0.60890/0.60070 | 0.60180 | res 0.62460 (ha 12 candles) | 0.00582 | 0.0100% | — | sem_zona |
| 2026-12-19 19:06 | UNI-USDT-SWAP | 4.5020 | 4.5310/4.4800 | 4.4710 | res 4.5130 (ha 5 candles) | 0.05164 | 0.0100% | — | sem_zona |
| 2026-12-19 19:06 | LINK-USDT-SWAP | 7.9090 | 7.9300/7.8670 | 7.8580 | — | 0.05893 | 0.0100% | — | sem_zona |
| 2026-12-19 20:06 | BTC-USDT-SWAP | 47143.5 | 47240.6/46972.2 | 46905.0 | res 47448.9 (ha 7 candles) | 275.68 | 0.0047% | — | sem_zona |
| 2026-12-19 20:06 | ETH-USDT-SWAP | 1561.7 | 1563.7/1553.4 | 1543.2 | res 1589.5 (ha 14 candles) | 12.82 | 0.0019% | — | sem_zona |
| 2026-12-19 20:06 | SOL-USDT-SWAP | 60.16 | 60.47/60.06 | 59.84 | res 60.67 (ha 7 candles) | 0.49357 | 0.0047% | — | sem_zona |
| 2026-12-19 20:06 | XRP-USDT-SWAP | 0.79410 | 0.79560/0.79210 | 0.79020 | res 0.80260 (ha 14 candles) | 0.00542 | 0.0100% | — | sem_zona |
| 2026-12-19 20:06 | DOGE-USDT-SWAP | 0.05017 | 0.05028/0.04990 | 0.04980 | res 0.05049 (ha 6 candles) | 0.00047 | 0.0100% | — | sem_zona |
| 2026-12-19 20:06 | ARB-USDT-SWAP | 0.11008 | 0.11059/0.10935 | 0.10773 | res 0.11103 (ha 7 candles) | 0.00111 | -0.0051% | — | sem_zona |
| 2026-12-19 20:06 | WLD-USDT-SWAP | 0.26150 | 0.26310/0.25890 | 0.26030 | res 0.26470 (ha 4 candles) | 0.00491 | -0.0040% | — | sem_zona |
| 2026-12-19 20:06 | SUI-USDT-SWAP | 0.61120 | 0.61190/0.60680 | 0.60180 | res 0.62460 (ha 13 candles) | 0.00570 | 0.0100% | — | sem_zona |
| 2026-12-19 20:06 | UNI-USDT-SWAP | 4.5640 | 4.5710/4.4990 | 4.4710 | res 4.5130 (ha 6 candles) | 0.05279 | 0.0100% | A/compra@4.5130 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-19 20:06 | LINK-USDT-SWAP | 7.8980 | 7.9180/7.8790 | 7.8580 | — | 0.05564 | 0.0100% | — | sem_zona |
| 2026-12-19 21:06 | BTC-USDT-SWAP | 47059.1 | 47188.0/47035.3 | 47059.1 | res 47448.9 (ha 8 candles) | 276.44 | 0.0047% | — | sem_zona |
| 2026-12-19 21:06 | ETH-USDT-SWAP | 1563.4 | 1567.0/1558.4 | 1563.4 | res 1589.5 (ha 15 candles) | 12.92 | 0.0030% | — | sem_zona |
| 2026-12-19 21:06 | SOL-USDT-SWAP | 60.27 | 60.44/60.13 | 60.27 | res 60.67 (ha 8 candles) | 0.49000 | 0.0054% | — | sem_zona |
| 2026-12-19 21:06 | XRP-USDT-SWAP | 0.79310 | 0.79480/0.79190 | 0.79310 | res 0.80260 (ha 15 candles) | 0.00541 | 0.0100% | — | sem_zona |
| 2026-12-19 21:06 | DOGE-USDT-SWAP | 0.05014 | 0.05023/0.05003 | 0.05014 | res 0.05049 (ha 7 candles) | 0.00045 | 0.0100% | — | sem_zona |
| 2026-12-19 21:06 | ARB-USDT-SWAP | 0.11038 | 0.11060/0.10999 | 0.11038 | res 0.11103 (ha 8 candles) | 0.00109 | -0.0114% | — | sem_zona |
| 2026-12-19 21:06 | WLD-USDT-SWAP | 0.26220 | 0.26290/0.26050 | 0.26220 | res 0.26470 (ha 5 candles) | 0.00469 | 0.0025% | — | sem_zona |
| 2026-12-19 21:06 | SUI-USDT-SWAP | 0.61010 | 0.61160/0.60830 | 0.61010 | res 0.62460 (ha 14 candles) | 0.00550 | 0.0100% | — | sem_zona |
| 2026-12-19 21:06 | UNI-USDT-SWAP | 4.5550 | 4.5730/4.5470 | 4.5550 | res 4.5130 (ha 7 candles) | 0.05236 | 0.0100% | A/compra@4.5130 (0t/1c) | zona_mapeada_setup_A |
| 2026-12-19 21:06 | LINK-USDT-SWAP | 7.8980 | 7.9100/7.8850 | 7.8980 | — | 0.05400 | 0.0100% | — | sem_zona |
| 2026-12-19 22:06 | BTC-USDT-SWAP | 46957.9 | 47059.9/46774.1 | 47059.1 | res 47316.9 (ha 3 candles) | 274.37 | 0.0043% | — | sem_zona |
| 2026-12-19 22:06 | ETH-USDT-SWAP | 1562.9 | 1565.6/1553.0 | 1563.4 | res 1589.5 (ha 16 candles) | 12.97 | 0.0035% | — | sem_zona |
| 2026-12-19 22:06 | SOL-USDT-SWAP | 60.16 | 60.29/59.92 | 60.27 | res 60.47 (ha 3 candles) | 0.48214 | 0.0060% | — | sem_zona |
| 2026-12-19 22:06 | XRP-USDT-SWAP | 0.79100 | 0.79310/0.78850 | 0.79310 | res 0.79590 (ha 3 candles) | 0.00539 | 0.0100% | — | sem_zona |
| 2026-12-19 22:06 | DOGE-USDT-SWAP | 0.04999 | 0.05018/0.04983 | 0.05014 | res 0.05049 (ha 8 candles) | 0.00044 | 0.0100% | — | sem_zona |
| 2026-12-19 22:06 | ARB-USDT-SWAP | 0.11110 | 0.11129/0.10956 | 0.11038 | res 0.11103 (ha 9 candles) | 0.00117 | -0.0119% | A/compra@0.11103 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-19 22:06 | WLD-USDT-SWAP | 0.26210 | 0.26540/0.26110 | 0.26220 | res 0.26470 (ha 6 candles) | 0.00462 | 0.0047% | — | sem_zona |
| 2026-12-19 22:06 | SUI-USDT-SWAP | 0.60700 | 0.61040/0.60600 | 0.61010 | res 0.62460 (ha 15 candles) | 0.00545 | 0.0100% | — | sem_zona |
| 2026-12-19 22:06 | UNI-USDT-SWAP | 4.5320 | 4.5650/4.5160 | 4.5550 | res 4.5130 (ha 8 candles) | 0.05186 | 0.0100% | A/compra@4.5130 (1t/0c) | zona_mapeada_setup_A |
| 2026-12-19 22:06 | LINK-USDT-SWAP | 7.8890 | 7.9040/7.8590 | 7.8980 | — | 0.05457 | 0.0100% | — | sem_zona |
| 2026-12-19 23:06 | BTC-USDT-SWAP | 46987.3 | 47058.0/46886.5 | 47059.1 | res 47316.9 (ha 4 candles) | 272.04 | 0.0048% | — | sem_zona |
| 2026-12-19 23:06 | ETH-USDT-SWAP | 1562.5 | 1569.7/1561.8 | 1563.4 | res 1589.5 (ha 17 candles) | 12.71 | 0.0039% | — | sem_zona |
| 2026-12-19 23:06 | SOL-USDT-SWAP | 60.02 | 60.29/59.92 | 60.27 | res 60.47 (ha 3 candles) | 0.45786 | 0.0074% | — | sem_zona |
| 2026-12-19 23:06 | XRP-USDT-SWAP | 0.78790 | 0.79210/0.78700 | 0.79310 | res 0.79590 (ha 4 candles) | 0.00549 | 0.0100% | — | sem_zona |
| 2026-12-19 23:06 | DOGE-USDT-SWAP | 0.04983 | 0.05008/0.04973 | 0.05014 | res 0.05028 (ha 3 candles) | 0.00043 | 0.0100% | — | sem_zona |
| 2026-12-19 23:06 | ARB-USDT-SWAP | 0.11198 | 0.11243/0.11093 | 0.11038 | res 0.11103 (ha 10 candles) | 0.00121 | -0.0117% | — | descartado_rr_baixo_setup_A |
| 2026-12-19 23:06 | WLD-USDT-SWAP | 0.25930 | 0.26290/0.25790 | 0.26220 | res 0.26470 (ha 7 candles) | 0.00469 | 0.0058% | — | sem_zona |
| 2026-12-19 23:06 | SUI-USDT-SWAP | 0.60270 | 0.60740/0.60220 | 0.61010 | res 0.61190 (ha 3 candles) | 0.00557 | 0.0100% | — | sem_zona |
| 2026-12-19 23:06 | UNI-USDT-SWAP | 4.4950 | 4.5320/4.4800 | 4.5550 | res 4.5130 (ha 9 candles) | 0.05086 | 0.0100% | — | invalidado_setup_A |
| 2026-12-19 23:06 | LINK-USDT-SWAP | 7.8660 | 7.9010/7.8650 | 7.8980 | — | 0.05386 | 0.0065% | — | sem_zona |
| 2026-12-20 00:06 | BTC-USDT-SWAP | 46647.3 | 46987.3/46562.1 | 47059.1 | res 47316.9 (ha 5 candles) | 286.51 | 0.0065% | — | sem_zona |
| 2026-12-20 00:06 | ETH-USDT-SWAP | 1549.5 | 1562.6/1546.0 | 1563.4 | res 1589.5 (ha 18 candles) | 12.90 | 0.0036% | — | sem_zona |
| 2026-12-20 00:06 | SOL-USDT-SWAP | 59.52 | 60.03/59.37 | 60.27 | res 60.47 (ha 4 candles) | 0.47286 | 0.0084% | — | sem_zona |
| 2026-12-20 00:06 | XRP-USDT-SWAP | 0.78250 | 0.78800/0.78130 | 0.79310 | res 0.79590 (ha 5 candles) | 0.00549 | 0.0100% | B/compra@0.77930 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-20 00:06 | DOGE-USDT-SWAP | 0.04935 | 0.04983/0.04928 | 0.05014 | res 0.05028 (ha 4 candles) | 0.00044 | 0.0100% | — | sem_zona |
| 2026-12-20 00:06 | ARB-USDT-SWAP | 0.11358 | 0.11421/0.11130 | 0.11038 | res 0.11103 (ha 11 candles) | 0.00137 | -0.0075% | — | sem_zona |
| 2026-12-20 00:06 | WLD-USDT-SWAP | 0.25860 | 0.26030/0.25760 | 0.26220 | res 0.26470 (ha 8 candles) | 0.00449 | 0.0059% | — | sem_zona |
| 2026-12-20 00:06 | SUI-USDT-SWAP | 0.59660 | 0.60270/0.59570 | 0.61010 | res 0.61190 (ha 4 candles) | 0.00566 | 0.0100% | — | sem_zona |
| 2026-12-20 00:06 | UNI-USDT-SWAP | 4.4530 | 4.4970/4.4370 | 4.5550 | res 4.5730 (ha 3 candles) | 0.05193 | 0.0100% | — | sem_zona |
| 2026-12-20 00:06 | LINK-USDT-SWAP | 7.8370 | 7.8670/7.8110 | 7.8980 | — | 0.05336 | 0.0100% | — | sem_zona |
| 2026-12-20 01:06 | BTC-USDT-SWAP | 46480.3 | 46650.6/46082.1 | 46480.3 | res 47316.9 (ha 6 candles) | 310.64 | 0.0063% | — | sem_zona |
| 2026-12-20 01:06 | ETH-USDT-SWAP | 1547.2 | 1549.7/1534.0 | 1547.2 | res 1589.5 (ha 19 candles) | 13.29 | 0.0034% | — | sem_zona |
| 2026-12-20 01:06 | SOL-USDT-SWAP | 59.45 | 59.51/58.82 | 59.45 | res 60.47 (ha 5 candles) | 0.48786 | 0.0084% | — | sem_zona |
| 2026-12-20 01:06 | XRP-USDT-SWAP | 0.78200 | 0.78250/0.77630 | 0.78200 | res 0.79590 (ha 6 candles) | 0.00542 | 0.0098% | B/compra@0.77930 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-20 01:06 | DOGE-USDT-SWAP | 0.04941 | 0.04944/0.04889 | 0.04941 | res 0.05028 (ha 5 candles) | 0.00045 | 0.0100% | — | sem_zona |
| 2026-12-20 01:06 | ARB-USDT-SWAP | 0.11451 | 0.11462/0.11230 | 0.11451 | res 0.11103 (ha 12 candles) | 0.00150 | -0.0040% | — | sem_zona |
| 2026-12-20 01:06 | WLD-USDT-SWAP | 0.25640 | 0.25880/0.25180 | 0.25640 | res 0.26540 (ha 3 candles) | 0.00467 | 0.0100% | — | sem_zona |
| 2026-12-20 01:06 | SUI-USDT-SWAP | 0.59670 | 0.59710/0.59060 | 0.59670 | res 0.61190 (ha 5 candles) | 0.00574 | 0.0100% | — | sem_zona |
| 2026-12-20 01:06 | UNI-USDT-SWAP | 4.4710 | 4.4740/4.4080 | 4.4710 | res 4.5730 (ha 4 candles) | 0.05307 | 0.0100% | — | sem_zona |
| 2026-12-20 01:06 | LINK-USDT-SWAP | 7.8500 | 7.8530/7.7760 | 7.8500 | — | 0.05579 | 0.0100% | — | sem_zona |
| 2026-12-20 02:06 | BTC-USDT-SWAP | 46382.5 | 46512.9/46332.6 | 46480.3 | res 47316.9 (ha 7 candles) | 309.69 | 0.0058% | B/compra@46176.6 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-20 02:06 | ETH-USDT-SWAP | 1544.1 | 1550.0/1540.7 | 1547.2 | res 1569.7 (ha 3 candles) | 13.29 | 0.0031% | — | sem_zona |
| 2026-12-20 02:06 | SOL-USDT-SWAP | 59.25 | 59.46/59.23 | 59.45 | res 60.47 (ha 6 candles) | 0.47714 | 0.0089% | — | sem_zona |
| 2026-12-20 02:06 | XRP-USDT-SWAP | 0.78150 | 0.78350/0.78040 | 0.78200 | res 0.79590 (ha 7 candles) | 0.00525 | 0.0100% | B/compra@0.77930 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-20 02:06 | DOGE-USDT-SWAP | 0.04943 | 0.04948/0.04925 | 0.04941 | res 0.05028 (ha 6 candles) | 0.00044 | 0.0100% | — | sem_zona |
| 2026-12-20 02:06 | ARB-USDT-SWAP | 0.11433 | 0.11500/0.11256 | 0.11451 | res 0.11103 (ha 13 candles) | 0.00160 | -0.0003% | — | sem_zona |
| 2026-12-20 02:06 | WLD-USDT-SWAP | 0.25540 | 0.25650/0.25390 | 0.25640 | res 0.26540 (ha 4 candles) | 0.00459 | 0.0100% | — | sem_zona |
| 2026-12-20 02:06 | SUI-USDT-SWAP | 0.59500 | 0.59730/0.59500 | 0.59670 | res 0.61190 (ha 6 candles) | 0.00541 | 0.0100% | — | sem_zona |
| 2026-12-20 02:06 | UNI-USDT-SWAP | 4.4710 | 4.4830/4.4580 | 4.4710 | res 4.5730 (ha 5 candles) | 0.05057 | 0.0100% | — | sem_zona |
| 2026-12-20 02:06 | LINK-USDT-SWAP | 7.8400 | 7.8580/7.8250 | 7.8500 | — | 0.05371 | 0.0100% | — | sem_zona |
| 2026-12-20 03:06 | BTC-USDT-SWAP | 46449.5 | 46475.2/46256.0 | 46480.3 | res 47316.9 (ha 8 candles) | 308.98 | 0.0052% | B/compra@46176.6 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-20 03:06 | ETH-USDT-SWAP | 1545.0 | 1547.3/1538.1 | 1547.2 | res 1569.7 (ha 4 candles) | 13.34 | 0.0031% | — | sem_zona |
| 2026-12-20 03:06 | SOL-USDT-SWAP | 59.31 | 59.45/59.04 | 59.45 | res 60.47 (ha 7 candles) | 0.47643 | 0.0100% | — | sem_zona |
| 2026-12-20 03:06 | XRP-USDT-SWAP | 0.78130 | 0.78260/0.77900 | 0.78200 | res 0.79590 (ha 8 candles) | 0.00529 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-20 03:06 | DOGE-USDT-SWAP | 0.04952 | 0.04955/0.04922 | 0.04941 | res 0.05028 (ha 7 candles) | 0.00043 | 0.0100% | — | sem_zona |
| 2026-12-20 03:06 | ARB-USDT-SWAP | 0.11443 | 0.11495/0.11303 | 0.11451 | res 0.11103 (ha 14 candles) | 0.00160 | 0.0010% | — | sem_zona |
| 2026-12-20 03:06 | WLD-USDT-SWAP | 0.25730 | 0.25830/0.25440 | 0.25640 | res 0.26540 (ha 5 candles) | 0.00436 | 0.0100% | — | sem_zona |
| 2026-12-20 03:06 | SUI-USDT-SWAP | 0.59480 | 0.59540/0.59140 | 0.59670 | res 0.61190 (ha 7 candles) | 0.00524 | 0.0100% | — | sem_zona |
| 2026-12-20 03:06 | UNI-USDT-SWAP | 4.4490 | 4.4760/4.4320 | 4.4710 | res 4.5730 (ha 6 candles) | 0.04993 | 0.0100% | — | sem_zona |
| 2026-12-20 03:06 | LINK-USDT-SWAP | 7.8440 | 7.8540/7.8150 | 7.8500 | — | 0.05400 | 0.0100% | — | sem_zona |
| 2026-12-20 04:06 | BTC-USDT-SWAP | 46510.7 | 46686.2/46449.6 | 46480.3 | res 47316.9 (ha 9 candles) | 315.36 | 0.0035% | B/compra@46176.6 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-20 04:06 | ETH-USDT-SWAP | 1546.9 | 1554.4/1545.0 | 1547.2 | res 1569.7 (ha 5 candles) | 13.68 | 0.0021% | — | sem_zona |
| 2026-12-20 04:06 | SOL-USDT-SWAP | 59.49 | 59.63/59.30 | 59.45 | res 60.47 (ha 8 candles) | 0.48214 | 0.0100% | — | sem_zona |
| 2026-12-20 04:06 | XRP-USDT-SWAP | 0.78200 | 0.78390/0.78120 | 0.78200 | res 0.79590 (ha 9 candles) | 0.00525 | 0.0100% | — | sem_zona |
| 2026-12-20 04:06 | DOGE-USDT-SWAP | 0.04960 | 0.04982/0.04952 | 0.04941 | res 0.05028 (ha 8 candles) | 0.00042 | 0.0100% | — | sem_zona |
| 2026-12-20 04:06 | ARB-USDT-SWAP | 0.11476 | 0.11534/0.11402 | 0.11451 | res 0.11103 (ha 15 candles) | 0.00160 | 0.0046% | — | sem_zona |
| 2026-12-20 04:06 | WLD-USDT-SWAP | 0.25570 | 0.25970/0.25550 | 0.25640 | res 0.26540 (ha 6 candles) | 0.00431 | 0.0100% | — | sem_zona |
| 2026-12-20 04:06 | SUI-USDT-SWAP | 0.59600 | 0.59800/0.59480 | 0.59670 | res 0.61190 (ha 8 candles) | 0.00518 | 0.0100% | — | sem_zona |
| 2026-12-20 04:06 | UNI-USDT-SWAP | 4.4680 | 4.4740/4.4490 | 4.4710 | res 4.5730 (ha 7 candles) | 0.04886 | 0.0100% | — | sem_zona |
| 2026-12-20 04:06 | LINK-USDT-SWAP | 7.8660 | 7.8730/7.8360 | 7.8500 | — | 0.05414 | 0.0100% | — | sem_zona |
| 2026-12-20 05:06 | BTC-USDT-SWAP | 46528.5 | 46608.1/46380.0 | 46528.5 | res 47316.9 (ha 10 candles) | 284.06 | 0.0021% | B/compra@46176.6 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-20 05:06 | ETH-USDT-SWAP | 1550.3 | 1553.0/1541.3 | 1550.3 | res 1569.7 (ha 6 candles) | 11.97 | 0.0019% | — | sem_zona |
| 2026-12-20 05:06 | SOL-USDT-SWAP | 59.67 | 59.81/59.33 | 59.67 | res 60.47 (ha 9 candles) | 0.43429 | 0.0100% | — | sem_zona |
| 2026-12-20 05:06 | XRP-USDT-SWAP | 0.78330 | 0.78490/0.78050 | 0.78330 | res 0.79590 (ha 10 candles) | 0.00451 | 0.0100% | — | sem_zona |
| 2026-12-20 05:06 | DOGE-USDT-SWAP | 0.04982 | 0.04987/0.04948 | 0.04982 | res 0.05028 (ha 9 candles) | 0.00038 | 0.0100% | — | sem_zona |
| 2026-12-20 05:06 | ARB-USDT-SWAP | 0.11349 | 0.11481/0.11299 | 0.11349 | res 0.11103 (ha 16 candles) | 0.00160 | 0.0087% | — | sem_zona |
| 2026-12-20 05:06 | WLD-USDT-SWAP | 0.25430 | 0.25570/0.25360 | 0.25430 | res 0.26540 (ha 7 candles) | 0.00409 | 0.0100% | — | sem_zona |
| 2026-12-20 05:06 | SUI-USDT-SWAP | 0.59470 | 0.59590/0.59140 | 0.59470 | res 0.61190 (ha 9 candles) | 0.00476 | 0.0100% | — | sem_zona |
| 2026-12-20 05:06 | UNI-USDT-SWAP | 4.4490 | 4.4680/4.4340 | 4.4490 | res 4.5730 (ha 8 candles) | 0.04436 | 0.0100% | — | sem_zona |
| 2026-12-20 05:06 | LINK-USDT-SWAP | 7.8850 | 7.8940/7.8540 | 7.8850 | — | 0.04636 | 0.0100% | — | sem_zona |
| 2026-12-20 06:06 | BTC-USDT-SWAP | 46569.5 | 46648.8/46466.8 | 46528.5 | res 47316.9 (ha 11 candles) | 270.12 | 0.0015% | B/compra@46176.6 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-20 06:06 | ETH-USDT-SWAP | 1551.6 | 1553.3/1546.5 | 1550.3 | res 1569.7 (ha 7 candles) | 11.30 | 0.0018% | — | sem_zona |
| 2026-12-20 06:06 | SOL-USDT-SWAP | 59.72 | 59.80/59.50 | 59.67 | res 60.47 (ha 10 candles) | 0.42500 | 0.0100% | — | sem_zona |
| 2026-12-20 06:06 | XRP-USDT-SWAP | 0.78290 | 0.78390/0.78130 | 0.78330 | res 0.79590 (ha 11 candles) | 0.00428 | 0.0100% | — | sem_zona |
| 2026-12-20 06:06 | DOGE-USDT-SWAP | 0.05011 | 0.05016/0.04980 | 0.04982 | res 0.05028 (ha 10 candles) | 0.00037 | 0.0100% | — | sem_zona |
| 2026-12-20 06:06 | ARB-USDT-SWAP | 0.11255 | 0.11376/0.11211 | 0.11349 | res 0.11103 (ha 17 candles) | 0.00164 | 0.0092% | — | sem_zona |
| 2026-12-20 06:06 | WLD-USDT-SWAP | 0.25430 | 0.25500/0.25310 | 0.25430 | res 0.26540 (ha 8 candles) | 0.00385 | 0.0100% | — | sem_zona |
| 2026-12-20 06:06 | SUI-USDT-SWAP | 0.59450 | 0.59630/0.59300 | 0.59470 | res 0.61190 (ha 10 candles) | 0.00465 | 0.0100% | — | sem_zona |
| 2026-12-20 06:06 | UNI-USDT-SWAP | 4.4800 | 4.4840/4.4470 | 4.4490 | res 4.5730 (ha 9 candles) | 0.04500 | 0.0100% | — | sem_zona |
| 2026-12-20 06:06 | LINK-USDT-SWAP | 7.9050 | 7.9100/7.8810 | 7.8850 | — | 0.04471 | 0.0100% | — | sem_zona |
| 2026-12-20 07:06 | BTC-USDT-SWAP | 46448.8 | 46635.0/46311.9 | 46528.5 | res 46686.2 (ha 3 candles) | 275.42 | 0.0005% | B/compra@46176.6 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-20 07:06 | ETH-USDT-SWAP | 1549.0 | 1558.4/1543.5 | 1550.3 | res 1569.7 (ha 8 candles) | 11.61 | 0.0018% | — | sem_zona |
| 2026-12-20 07:06 | SOL-USDT-SWAP | 59.61 | 59.95/59.49 | 59.67 | res 60.47 (ha 11 candles) | 0.43429 | 0.0100% | — | sem_zona |
| 2026-12-20 07:06 | XRP-USDT-SWAP | 0.78320 | 0.78590/0.78040 | 0.78330 | res 0.79590 (ha 12 candles) | 0.00441 | 0.0100% | — | sem_zona |
| 2026-12-20 07:06 | DOGE-USDT-SWAP | 0.05008 | 0.05037/0.04988 | 0.04982 | res 0.05028 (ha 11 candles) | 0.00039 | 0.0100% | — | sem_zona |
| 2026-12-20 07:06 | ARB-USDT-SWAP | 0.11314 | 0.11387/0.11234 | 0.11349 | res 0.11534 (ha 3 candles) | 0.00171 | 0.0100% | — | sem_zona |
| 2026-12-20 07:06 | WLD-USDT-SWAP | 0.25310 | 0.25540/0.25280 | 0.25430 | res 0.25970 (ha 3 candles) | 0.00371 | 0.0100% | — | sem_zona |
| 2026-12-20 07:06 | SUI-USDT-SWAP | 0.59490 | 0.59780/0.59300 | 0.59470 | res 0.59800 (ha 3 candles) | 0.00472 | 0.0100% | — | sem_zona |
| 2026-12-20 07:06 | UNI-USDT-SWAP | 4.4890 | 4.4970/4.4590 | 4.4490 | res 4.5730 (ha 10 candles) | 0.04471 | 0.0100% | — | sem_zona |
| 2026-12-20 07:06 | LINK-USDT-SWAP | 7.8870 | 7.9160/7.8680 | 7.8850 | — | 0.04371 | 0.0100% | — | sem_zona |
| 2026-12-20 08:06 | BTC-USDT-SWAP | 46365.8 | 46467.3/46225.5 | 46528.5 | res 46686.2 (ha 4 candles) | 275.44 | 0.0002% | B/compra@46176.6 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-20 08:06 | ETH-USDT-SWAP | 1546.7 | 1552.0/1545.1 | 1550.3 | res 1569.7 (ha 9 candles) | 11.26 | 0.0019% | — | sem_zona |
| 2026-12-20 08:06 | SOL-USDT-SWAP | 59.60 | 59.83/59.54 | 59.67 | res 60.47 (ha 12 candles) | 0.42643 | 0.0100% | — | sem_zona |
| 2026-12-20 08:06 | XRP-USDT-SWAP | 0.78180 | 0.78440/0.78050 | 0.78330 | res 0.79590 (ha 13 candles) | 0.00441 | 0.0100% | — | sem_zona |
| 2026-12-20 08:06 | DOGE-USDT-SWAP | 0.04979 | 0.05014/0.04976 | 0.04982 | res 0.05028 (ha 12 candles) | 0.00039 | 0.0100% | — | sem_zona |
| 2026-12-20 08:06 | ARB-USDT-SWAP | 0.11253 | 0.11370/0.11228 | 0.11349 | res 0.11534 (ha 4 candles) | 0.00176 | 0.0078% | — | sem_zona |
| 2026-12-20 08:06 | WLD-USDT-SWAP | 0.25270 | 0.25480/0.25140 | 0.25430 | res 0.25970 (ha 4 candles) | 0.00366 | 0.0100% | — | sem_zona |
| 2026-12-20 08:06 | SUI-USDT-SWAP | 0.59250 | 0.59540/0.59180 | 0.59470 | res 0.59800 (ha 4 candles) | 0.00468 | 0.0100% | — | sem_zona |
| 2026-12-20 08:06 | UNI-USDT-SWAP | 4.4960 | 4.5030/4.4720 | 4.4490 | res 4.5730 (ha 11 candles) | 0.04357 | 0.0076% | — | sem_zona |
| 2026-12-20 08:06 | LINK-USDT-SWAP | 7.8970 | 7.9290/7.8820 | 7.8850 | — | 0.04386 | 0.0100% | — | sem_zona |
| 2026-12-20 09:06 | BTC-USDT-SWAP | 46482.6 | 46539.9/46324.4 | 46482.6 | res 46686.2 (ha 5 candles) | 264.20 | 0.0011% | B/compra@46176.6 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-20 09:06 | ETH-USDT-SWAP | 1551.9 | 1553.4/1543.8 | 1551.9 | res 1569.7 (ha 10 candles) | 10.68 | 0.0033% | — | sem_zona |
| 2026-12-20 09:06 | SOL-USDT-SWAP | 59.86 | 59.93/59.52 | 59.86 | res 60.47 (ha 13 candles) | 0.40929 | 0.0100% | — | sem_zona |
| 2026-12-20 09:06 | XRP-USDT-SWAP | 0.78350 | 0.78490/0.78060 | 0.78350 | res 0.79590 (ha 14 candles) | 0.00422 | 0.0100% | — | sem_zona |
| 2026-12-20 09:06 | DOGE-USDT-SWAP | 0.05006 | 0.05016/0.04975 | 0.05006 | res 0.05028 (ha 13 candles) | 0.00038 | 0.0100% | — | sem_zona |
| 2026-12-20 09:06 | ARB-USDT-SWAP | 0.11263 | 0.11353/0.11240 | 0.11263 | res 0.11534 (ha 5 candles) | 0.00168 | 0.0049% | — | sem_zona |
| 2026-12-20 09:06 | WLD-USDT-SWAP | 0.25220 | 0.25380/0.25180 | 0.25220 | res 0.25970 (ha 5 candles) | 0.00345 | 0.0100% | — | sem_zona |
| 2026-12-20 09:06 | SUI-USDT-SWAP | 0.59340 | 0.59500/0.59180 | 0.59340 | res 0.59800 (ha 5 candles) | 0.00432 | 0.0100% | — | sem_zona |
| 2026-12-20 09:06 | UNI-USDT-SWAP | 4.5050 | 4.5290/4.4920 | 4.5050 | res 4.5730 (ha 12 candles) | 0.04257 | 0.0052% | — | sem_zona |
| 2026-12-20 09:06 | LINK-USDT-SWAP | 7.9270 | 7.9350/7.8910 | 7.9270 | — | 0.04250 | 0.0100% | — | sem_zona |
| 2026-12-20 10:06 | BTC-USDT-SWAP | 46491.3 | 46579.0/46398.0 | 46482.6 | res 46686.2 (ha 6 candles) | 257.96 | 0.0016% | B/compra@46176.6 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-20 10:06 | ETH-USDT-SWAP | 1554.5 | 1557.6/1548.7 | 1551.9 | res 1558.4 (ha 3 candles) | 10.58 | 0.0038% | — | sem_zona |
| 2026-12-20 10:06 | SOL-USDT-SWAP | 60.02 | 60.13/59.77 | 59.86 | res 60.47 (ha 14 candles) | 0.40571 | 0.0092% | — | sem_zona |
| 2026-12-20 10:06 | XRP-USDT-SWAP | 0.78390 | 0.78510/0.78190 | 0.78350 | res 0.78590 (ha 3 candles) | 0.00420 | 0.0100% | — | sem_zona |
| 2026-12-20 10:06 | DOGE-USDT-SWAP | 0.04998 | 0.05014/0.04994 | 0.05006 | res 0.05037 (ha 3 candles) | 0.00036 | 0.0100% | — | sem_zona |
| 2026-12-20 10:06 | ARB-USDT-SWAP | 0.11354 | 0.11379/0.11195 | 0.11263 | res 0.11534 (ha 6 candles) | 0.00172 | 0.0023% | — | sem_zona |
| 2026-12-20 10:06 | WLD-USDT-SWAP | 0.25290 | 0.25320/0.25080 | 0.25220 | res 0.25970 (ha 6 candles) | 0.00332 | 0.0100% | — | sem_zona |
| 2026-12-20 10:06 | SUI-USDT-SWAP | 0.59600 | 0.59630/0.59290 | 0.59340 | res 0.59800 (ha 6 candles) | 0.00420 | 0.0100% | — | sem_zona |
| 2026-12-20 10:06 | UNI-USDT-SWAP | 4.5000 | 4.5110/4.4830 | 4.5050 | res 4.5730 (ha 13 candles) | 0.03943 | 0.0028% | — | sem_zona |
| 2026-12-20 10:06 | LINK-USDT-SWAP | 7.9560 | 7.9570/7.9190 | 7.9270 | — | 0.04243 | 0.0100% | — | sem_zona |
| 2026-12-20 11:06 | BTC-USDT-SWAP | 47060.0 | 47488.0/46473.0 | 46482.6 | res 46686.2 (ha 7 candles) | 319.55 | 0.0033% | B/compra@46176.6 (1t/3c) | zona_mapeada_setup_B |
| 2026-12-20 11:06 | ETH-USDT-SWAP | 1563.7 | 1585.0/1554.0 | 1551.9 | res 1558.4 (ha 4 candles) | 12.18 | 0.0047% | A/compra@1558.4 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-20 11:06 | SOL-USDT-SWAP | 61.26 | 61.57/59.97 | 59.86 | res 60.47 (ha 15 candles) | 0.49786 | 0.0100% | A/compra@60.47 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-20 11:06 | XRP-USDT-SWAP | 0.79460 | 0.80130/0.78370 | 0.78350 | res 0.78590 (ha 4 candles) | 0.00525 | 0.0100% | A/compra@0.78590 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-20 11:06 | DOGE-USDT-SWAP | 0.05073 | 0.05116/0.04995 | 0.05006 | res 0.05037 (ha 4 candles) | 0.00044 | 0.0100% | A/compra@0.05037 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-20 11:06 | ARB-USDT-SWAP | 0.11671 | 0.11771/0.11334 | 0.11263 | res 0.11534 (ha 7 candles) | 0.00199 | -0.0006% | A/compra@0.11534 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-20 11:06 | WLD-USDT-SWAP | 0.25730 | 0.25980/0.25290 | 0.25220 | res 0.25970 (ha 7 candles) | 0.00364 | 0.0064% | — | sem_zona |
| 2026-12-20 11:06 | SUI-USDT-SWAP | 0.60390 | 0.60730/0.59540 | 0.59340 | res 0.59800 (ha 7 candles) | 0.00481 | 0.0100% | A/compra@0.59800 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-20 11:06 | UNI-USDT-SWAP | 4.5630 | 4.6230/4.4950 | 4.5050 | res 4.5730 (ha 14 candles) | 0.04671 | 0.0028% | — | sem_zona |
| 2026-12-20 11:06 | LINK-USDT-SWAP | 8.0190 | 8.0820/7.9490 | 7.9270 | — | 0.05014 | 0.0100% | — | sem_zona |
| 2026-12-20 12:06 | BTC-USDT-SWAP | 46156.6 | 47062.6/45845.0 | 46482.6 | res 46686.2 (ha 8 candles) | 386.11 | 0.0042% | B/compra@46176.6 (2t/0c) | zona_mapeada_setup_B |
| 2026-12-20 12:06 | ETH-USDT-SWAP | 1523.8 | 1563.7/1513.3 | 1551.9 | res 1558.4 (ha 5 candles) | 14.89 | 0.0024% | — | invalidado_setup_A |
| 2026-12-20 12:06 | SOL-USDT-SWAP | 59.95 | 61.31/59.50 | 59.86 | res 60.47 (ha 16 candles) | 0.60071 | 0.0070% | — | invalidado_setup_A |
| 2026-12-20 12:06 | XRP-USDT-SWAP | 0.77970 | 0.79490/0.77290 | 0.78350 | res 0.78590 (ha 5 candles) | 0.00649 | 0.0074% | — | invalidado_setup_A |
| 2026-12-20 12:06 | DOGE-USDT-SWAP | 0.04906 | 0.05075/0.04851 | 0.05006 | res 0.05037 (ha 5 candles) | 0.00057 | 0.0100% | — | invalidado_setup_A |
| 2026-12-20 12:06 | ARB-USDT-SWAP | 0.11399 | 0.11676/0.11272 | 0.11263 | res 0.11534 (ha 8 candles) | 0.00216 | -0.0003% | — | invalidado_setup_A |
| 2026-12-20 12:06 | WLD-USDT-SWAP | 0.25080 | 0.25740/0.24390 | 0.25220 | res 0.25970 (ha 8 candles) | 0.00430 | 0.0028% | — | sem_zona |
| 2026-12-20 12:06 | SUI-USDT-SWAP | 0.59300 | 0.60410/0.58510 | 0.59340 | res 0.59800 (ha 8 candles) | 0.00586 | 0.0100% | — | invalidado_setup_A |
| 2026-12-20 12:06 | UNI-USDT-SWAP | 4.4810 | 4.5650/4.4380 | 4.5050 | res 4.5730 (ha 15 candles) | 0.05229 | 0.0042% | — | sem_zona |
| 2026-12-20 12:06 | LINK-USDT-SWAP | 7.8830 | 8.0220/7.7770 | 7.9270 | — | 0.06443 | 0.0100% | — | sem_zona |
