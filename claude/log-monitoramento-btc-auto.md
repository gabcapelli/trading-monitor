# Log de Monitoramento Automatico -- Multi-Par (script gratuito, GitHub Actions)

> Gerado por script Python sem LLM (ver monitor/fetch_and_check.py). Fonte: OKX. Cobre os pares em PAIRS (configuracao no topo do script) -- BTC-USDT-SWAP e os demais adicionados na expansao de 07/09/2026. Leitura e MECANICA (regras objetivas da secao 4 do plano), sem a prosa qualitativa que o Claude gerava -- cole este log numa conversa do Claude se quiser a leitura interpretativa.

| Data/Hora (BRT) | Par | Close 1h | High/Low 1h | Close 4h | Swing 1h ref | ATR 1h | Funding | Zona ativa | Status checklist |
|---|---|---|---|---|---|---|---|---|---|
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
| 2026-12-31 12:06 | BTC-USDT-SWAP | 50711.9 | 51218.4/50433.3 | 51048.4 | — | 452.38 | 0.0100% | — | invalidado_setup_B |
| 2026-12-31 12:06 | ETH-USDT-SWAP | 1633.7 | 1651.6/1625.1 | 1641.5 | — | 13.88 | 0.0039% | — | sem_zona |
| 2026-12-31 12:06 | SOL-USDT-SWAP | 61.54 | 63.07/61.33 | 61.38 | — | 0.72286 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-31 12:06 | XRP-USDT-SWAP | 0.75100 | 0.76140/0.74750 | 0.75910 | sup 0.75410 (ha 4 candles) | 0.00701 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-31 12:06 | DOGE-USDT-SWAP | 0.04744 | 0.04817/0.04715 | 0.04791 | sup 0.04533 (ha 19 candles) | 0.00046 | 0.0100% | — | sem_zona |
| 2026-12-31 12:06 | ARB-USDT-SWAP | 0.09674 | 0.09918/0.09591 | 0.09909 | sup 0.09325 (ha 19 candles) | 0.00143 | 0.0092% | — | sem_zona |
| 2026-12-31 12:06 | WLD-USDT-SWAP | 0.23580 | 0.24930/0.23400 | 0.25550 | sup 0.24310 (ha 19 candles) | 0.00485 | -0.0077% | B/venda@0.25880 (2t/6c) | zona_mapeada_setup_B |
| 2026-12-31 12:06 | SUI-USDT-SWAP | 0.56250 | 0.57380/0.55810 | 0.56770 | sup 0.55910 (ha 5 candles) | 0.00779 | 0.0045% | B/venda@0.56640 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 12:06 | UNI-USDT-SWAP | 4.9510 | 4.9980/4.9110 | 5.0070 | res 5.0300 (ha 3 candles) | 0.05379 | 0.0100% | — | sem_zona |
| 2026-12-31 12:06 | LINK-USDT-SWAP | 7.6540 | 7.7950/7.6130 | 7.7180 | sup 7.2940 (ha 19 candles) | 0.08229 | -0.0018% | — | descartado_rr_baixo_setup_B |
| 2026-12-31 13:06 | BTC-USDT-SWAP | 49627.2 | 50804.7/49612.1 | 49627.2 | res 51459.9 (ha 10 candles) | 464.71 | 0.0100% | — | sem_zona |
| 2026-12-31 13:06 | ETH-USDT-SWAP | 1609.0 | 1638.8/1608.8 | 1609.0 | res 1656.1 (ha 9 candles) | 14.06 | 0.0042% | — | sem_zona |
| 2026-12-31 13:06 | SOL-USDT-SWAP | 59.85 | 61.57/59.78 | 59.85 | — | 0.76214 | 0.0100% | B/venda@59.85 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 13:06 | XRP-USDT-SWAP | 0.74360 | 0.75220/0.74210 | 0.74360 | — | 0.00681 | 0.0100% | B/compra@0.74370 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 13:06 | DOGE-USDT-SWAP | 0.04649 | 0.04750/0.04647 | 0.04649 | sup 0.04533 (ha 20 candles) | 0.00047 | 0.0100% | — | sem_zona |
| 2026-12-31 13:06 | ARB-USDT-SWAP | 0.09425 | 0.09688/0.09401 | 0.09425 | — | 0.00144 | 0.0040% | B/compra@0.09359 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 13:06 | WLD-USDT-SWAP | 0.22920 | 0.23660/0.22470 | 0.22920 | — | 0.00514 | -0.0151% | B/venda@0.25880 (2t/7c) | zona_mapeada_setup_B |
| 2026-12-31 13:06 | SUI-USDT-SWAP | 0.54610 | 0.56340/0.54570 | 0.54610 | sup 0.55910 (ha 6 candles) | 0.00816 | 0.0036% | B/venda@0.56640 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-31 13:06 | UNI-USDT-SWAP | 4.8430 | 4.9550/4.8410 | 4.8430 | res 5.0300 (ha 4 candles) | 0.05614 | 0.0090% | — | sem_zona |
| 2026-12-31 13:06 | LINK-USDT-SWAP | 7.4740 | 7.6610/7.4710 | 7.4740 | — | 0.08479 | -0.0015% | B/compra@7.5280 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 14:06 | BTC-USDT-SWAP | 49144.1 | 49769.0/48812.4 | 49627.2 | res 51459.9 (ha 11 candles) | 497.64 | 0.0100% | — | sem_zona |
| 2026-12-31 14:06 | ETH-USDT-SWAP | 1586.7 | 1613.8/1579.0 | 1609.0 | res 1656.1 (ha 10 candles) | 15.38 | 0.0036% | — | sem_zona |
| 2026-12-31 14:06 | SOL-USDT-SWAP | 59.33 | 59.93/58.98 | 59.85 | — | 0.77286 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-12-31 14:06 | XRP-USDT-SWAP | 0.73450 | 0.74500/0.73170 | 0.74360 | — | 0.00719 | 0.0087% | — | invalidado_setup_B |
| 2026-12-31 14:06 | DOGE-USDT-SWAP | 0.04613 | 0.04659/0.04592 | 0.04649 | sup 0.04533 (ha 21 candles) | 0.00048 | 0.0100% | — | sem_zona |
| 2026-12-31 14:06 | ARB-USDT-SWAP | 0.09324 | 0.09467/0.09264 | 0.09425 | — | 0.00150 | -0.0023% | B/compra@0.09359 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-31 14:06 | WLD-USDT-SWAP | 0.22450 | 0.23070/0.22350 | 0.22920 | — | 0.00539 | -0.0353% | — | zona_expirada_setup_B |
| 2026-12-31 14:06 | SUI-USDT-SWAP | 0.54160 | 0.54830/0.53840 | 0.54610 | sup 0.55910 (ha 7 candles) | 0.00832 | 0.0020% | B/venda@0.56640 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-31 14:06 | UNI-USDT-SWAP | 4.8040 | 4.8560/4.7760 | 4.8430 | res 5.0300 (ha 5 candles) | 0.05814 | 0.0081% | — | sem_zona |
| 2026-12-31 14:06 | LINK-USDT-SWAP | 7.3810 | 7.4820/7.3460 | 7.4740 | — | 0.08871 | -0.0042% | B/compra@7.5280 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-31 15:06 | BTC-USDT-SWAP | 49123.1 | 49287.9/48990.2 | 49627.2 | res 51218.4 (ha 3 candles) | 487.61 | 0.0100% | — | sem_zona |
| 2026-12-31 15:06 | ETH-USDT-SWAP | 1582.2 | 1588.0/1576.2 | 1609.0 | res 1651.6 (ha 3 candles) | 15.44 | 0.0012% | — | sem_zona |
| 2026-12-31 15:06 | SOL-USDT-SWAP | 59.34 | 59.57/59.13 | 59.85 | — | 0.78000 | 0.0047% | B/compra@59.38 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 15:06 | XRP-USDT-SWAP | 0.73660 | 0.73730/0.73230 | 0.74360 | — | 0.00719 | 0.0052% | B/compra@0.73490 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 15:06 | DOGE-USDT-SWAP | 0.04602 | 0.04619/0.04585 | 0.04649 | sup 0.04533 (ha 22 candles) | 0.00047 | 0.0100% | — | sem_zona |
| 2026-12-31 15:06 | ARB-USDT-SWAP | 0.09411 | 0.09425/0.09288 | 0.09425 | — | 0.00149 | -0.0069% | — | descartado_rr_baixo_setup_B |
| 2026-12-31 15:06 | WLD-USDT-SWAP | 0.22560 | 0.22600/0.22090 | 0.22920 | — | 0.00541 | -0.0489% | B/compra@0.22810 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 15:06 | SUI-USDT-SWAP | 0.54390 | 0.54420/0.53900 | 0.54610 | sup 0.55910 (ha 8 candles) | 0.00824 | -0.0006% | B/venda@0.56640 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-31 15:06 | UNI-USDT-SWAP | 4.7570 | 4.8190/4.7410 | 4.8430 | res 5.0300 (ha 6 candles) | 0.06043 | 0.0060% | — | sem_zona |
| 2026-12-31 15:06 | LINK-USDT-SWAP | 7.3500 | 7.3930/7.3130 | 7.4740 | — | 0.09029 | -0.0058% | B/compra@7.5280 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-31 16:06 | BTC-USDT-SWAP | 49102.8 | 49218.7/49033.0 | 49627.2 | res 51218.4 (ha 4 candles) | 474.69 | 0.0100% | — | sem_zona |
| 2026-12-31 16:06 | ETH-USDT-SWAP | 1579.8 | 1583.9/1577.9 | 1609.0 | res 1651.6 (ha 4 candles) | 15.18 | 0.0004% | — | sem_zona |
| 2026-12-31 16:06 | SOL-USDT-SWAP | 59.12 | 59.45/59.02 | 59.85 | — | 0.77929 | -0.0007% | — | invalidado_setup_B |
| 2026-12-31 16:06 | XRP-USDT-SWAP | 0.73640 | 0.74040/0.73630 | 0.74360 | — | 0.00721 | 0.0023% | B/compra@0.73490 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-31 16:06 | DOGE-USDT-SWAP | 0.04593 | 0.04627/0.04593 | 0.04649 | sup 0.04533 (ha 23 candles) | 0.00047 | 0.0100% | — | sem_zona |
| 2026-12-31 16:06 | ARB-USDT-SWAP | 0.09406 | 0.09472/0.09374 | 0.09425 | — | 0.00149 | -0.0074% | B/compra@0.09510 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 16:06 | WLD-USDT-SWAP | 0.22410 | 0.22780/0.22390 | 0.22920 | — | 0.00552 | -0.0660% | — | invalidado_setup_B |
| 2026-12-31 16:06 | SUI-USDT-SWAP | 0.54470 | 0.54740/0.54370 | 0.54610 | sup 0.55910 (ha 9 candles) | 0.00816 | 0.0000% | B/venda@0.56640 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-31 16:06 | UNI-USDT-SWAP | 4.7870 | 4.7960/4.7470 | 4.8430 | res 5.0300 (ha 7 candles) | 0.05850 | 0.0055% | — | sem_zona |
| 2026-12-31 16:06 | LINK-USDT-SWAP | 7.3640 | 7.3970/7.3460 | 7.4740 | — | 0.08979 | -0.0020% | B/compra@7.5280 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-31 17:06 | BTC-USDT-SWAP | 49316.4 | 49402.5/49100.0 | 49316.4 | res 51218.4 (ha 5 candles) | 470.59 | 0.0099% | — | sem_zona |
| 2026-12-31 17:06 | ETH-USDT-SWAP | 1591.2 | 1591.6/1579.4 | 1591.2 | res 1651.6 (ha 5 candles) | 15.20 | 0.0003% | — | sem_zona |
| 2026-12-31 17:06 | SOL-USDT-SWAP | 59.45 | 59.48/59.08 | 59.45 | — | 0.78357 | -0.0050% | — | sem_zona |
| 2026-12-31 17:06 | XRP-USDT-SWAP | 0.74030 | 0.74090/0.73450 | 0.74030 | — | 0.00731 | -0.0014% | — | descartado_rr_baixo_setup_B |
| 2026-12-31 17:06 | DOGE-USDT-SWAP | 0.04601 | 0.04608/0.04584 | 0.04601 | — | 0.00047 | 0.0100% | — | sem_zona |
| 2026-12-31 17:06 | ARB-USDT-SWAP | 0.09465 | 0.09490/0.09397 | 0.09465 | — | 0.00146 | -0.0078% | — | invalidado_setup_B |
| 2026-12-31 17:06 | WLD-USDT-SWAP | 0.22770 | 0.23140/0.22390 | 0.22770 | — | 0.00564 | -0.0851% | — | sem_zona |
| 2026-12-31 17:06 | SUI-USDT-SWAP | 0.54760 | 0.54910/0.54330 | 0.54760 | — | 0.00804 | -0.0006% | B/venda@0.56640 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-31 17:06 | UNI-USDT-SWAP | 4.7950 | 4.8140/4.7850 | 4.7950 | res 5.0300 (ha 8 candles) | 0.05793 | 0.0020% | — | sem_zona |
| 2026-12-31 17:06 | LINK-USDT-SWAP | 7.4290 | 7.4310/7.3630 | 7.4290 | — | 0.09107 | 0.0003% | B/compra@7.5280 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-31 18:06 | BTC-USDT-SWAP | 49259.8 | 49325.9/49132.5 | 49316.4 | res 51218.4 (ha 6 candles) | 451.06 | 0.0086% | — | sem_zona |
| 2026-12-31 18:06 | ETH-USDT-SWAP | 1586.7 | 1591.5/1582.1 | 1591.2 | res 1651.6 (ha 6 candles) | 14.79 | 0.0011% | — | sem_zona |
| 2026-12-31 18:06 | SOL-USDT-SWAP | 59.47 | 59.52/59.21 | 59.45 | — | 0.77571 | -0.0075% | — | sem_zona |
| 2026-12-31 18:06 | XRP-USDT-SWAP | 0.73950 | 0.74150/0.73800 | 0.74030 | — | 0.00728 | -0.0037% | B/compra@0.74370 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 18:06 | DOGE-USDT-SWAP | 0.04592 | 0.04604/0.04574 | 0.04601 | — | 0.00046 | 0.0100% | — | sem_zona |
| 2026-12-31 18:06 | ARB-USDT-SWAP | 0.09446 | 0.09499/0.09406 | 0.09465 | — | 0.00146 | -0.0091% | B/compra@0.09359 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 18:06 | WLD-USDT-SWAP | 0.22330 | 0.22820/0.22260 | 0.22770 | — | 0.00581 | -0.1017% | — | sem_zona |
| 2026-12-31 18:06 | SUI-USDT-SWAP | 0.54880 | 0.54980/0.54540 | 0.54760 | — | 0.00800 | -0.0018% | B/venda@0.56640 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-31 18:06 | UNI-USDT-SWAP | 4.7700 | 4.8010/4.7680 | 4.7950 | res 5.0300 (ha 9 candles) | 0.05600 | -0.0016% | — | sem_zona |
| 2026-12-31 18:06 | LINK-USDT-SWAP | 7.4020 | 7.4350/7.3750 | 7.4290 | — | 0.09014 | 0.0002% | B/compra@7.5280 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-31 19:06 | BTC-USDT-SWAP | 49394.9 | 49472.2/49156.3 | 49316.4 | res 51218.4 (ha 7 candles) | 437.56 | 0.0077% | — | sem_zona |
| 2026-12-31 19:06 | ETH-USDT-SWAP | 1595.5 | 1598.8/1585.1 | 1591.2 | res 1651.6 (ha 7 candles) | 14.81 | 0.0025% | — | sem_zona |
| 2026-12-31 19:06 | SOL-USDT-SWAP | 59.94 | 60.07/59.47 | 59.45 | — | 0.77929 | -0.0076% | B/venda@60.47 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 19:06 | XRP-USDT-SWAP | 0.74110 | 0.74420/0.73890 | 0.74030 | — | 0.00714 | -0.0042% | — | invalidado_setup_B |
| 2026-12-31 19:06 | DOGE-USDT-SWAP | 0.04606 | 0.04621/0.04582 | 0.04601 | — | 0.00045 | 0.0100% | — | sem_zona |
| 2026-12-31 19:06 | ARB-USDT-SWAP | 0.09526 | 0.09572/0.09426 | 0.09465 | — | 0.00149 | -0.0048% | B/compra@0.09359 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-31 19:06 | WLD-USDT-SWAP | 0.22660 | 0.22760/0.22130 | 0.22770 | — | 0.00591 | -0.1155% | — | sem_zona |
| 2026-12-31 19:06 | SUI-USDT-SWAP | 0.55310 | 0.55570/0.54710 | 0.54760 | — | 0.00799 | -0.0004% | B/venda@0.56640 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-31 19:06 | UNI-USDT-SWAP | 4.8230 | 4.8240/4.7640 | 4.7950 | res 5.0300 (ha 10 candles) | 0.05757 | -0.0013% | — | sem_zona |
| 2026-12-31 19:06 | LINK-USDT-SWAP | 7.4300 | 7.4590/7.3900 | 7.4290 | — | 0.09007 | 0.0006% | B/compra@7.5280 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-31 20:06 | BTC-USDT-SWAP | 49580.0 | 49702.8/49375.8 | 49316.4 | res 51218.4 (ha 8 candles) | 438.56 | 0.0055% | — | sem_zona |
| 2026-12-31 20:06 | ETH-USDT-SWAP | 1607.0 | 1611.2/1594.9 | 1591.2 | res 1651.6 (ha 8 candles) | 15.07 | 0.0042% | — | sem_zona |
| 2026-12-31 20:06 | SOL-USDT-SWAP | 60.08 | 60.47/59.86 | 59.45 | — | 0.79500 | -0.0059% | B/venda@60.47 (1t/0c) | zona_mapeada_setup_B |
| 2026-12-31 20:06 | XRP-USDT-SWAP | 0.74170 | 0.74480/0.74080 | 0.74030 | — | 0.00705 | -0.0018% | — | sem_zona |
| 2026-12-31 20:06 | DOGE-USDT-SWAP | 0.04635 | 0.04650/0.04601 | 0.04601 | — | 0.00047 | 0.0064% | B/compra@0.04666 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 20:06 | ARB-USDT-SWAP | 0.09512 | 0.09586/0.09504 | 0.09465 | — | 0.00149 | -0.0025% | B/compra@0.09359 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-31 20:06 | WLD-USDT-SWAP | 0.22670 | 0.22790/0.22550 | 0.22770 | — | 0.00584 | -0.1203% | — | sem_zona |
| 2026-12-31 20:06 | SUI-USDT-SWAP | 0.55160 | 0.55680/0.55120 | 0.54760 | — | 0.00789 | 0.0018% | — | zona_expirada_setup_B |
| 2026-12-31 20:06 | UNI-USDT-SWAP | 4.8240 | 4.8620/4.8170 | 4.7950 | res 5.0300 (ha 11 candles) | 0.05843 | -0.0020% | — | sem_zona |
| 2026-12-31 20:06 | LINK-USDT-SWAP | 7.4560 | 7.5000/7.4270 | 7.4290 | — | 0.09057 | 0.0033% | B/compra@7.5280 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-31 21:06 | BTC-USDT-SWAP | 49353.5 | 49580.0/49183.0 | 49353.5 | res 51218.4 (ha 9 candles) | 434.62 | 0.0041% | — | sem_zona |
| 2026-12-31 21:06 | ETH-USDT-SWAP | 1598.8 | 1607.0/1593.7 | 1598.8 | res 1651.6 (ha 9 candles) | 15.07 | 0.0037% | — | sem_zona |
| 2026-12-31 21:06 | SOL-USDT-SWAP | 59.77 | 60.09/59.58 | 59.77 | — | 0.78857 | -0.0042% | B/venda@60.47 (1t/1c) | zona_mapeada_setup_B |
| 2026-12-31 21:06 | XRP-USDT-SWAP | 0.73930 | 0.74170/0.73740 | 0.73930 | — | 0.00684 | -0.0015% | B/compra@0.73490 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 21:06 | DOGE-USDT-SWAP | 0.04610 | 0.04637/0.04599 | 0.04610 | — | 0.00046 | 0.0037% | B/compra@0.04666 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-31 21:06 | ARB-USDT-SWAP | 0.09461 | 0.09512/0.09433 | 0.09461 | — | 0.00145 | -0.0037% | B/compra@0.09359 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-31 21:06 | WLD-USDT-SWAP | 0.22510 | 0.22750/0.22510 | 0.22510 | — | 0.00579 | -0.1165% | — | sem_zona |
| 2026-12-31 21:06 | SUI-USDT-SWAP | 0.54930 | 0.55180/0.54630 | 0.54930 | — | 0.00771 | 0.0030% | B/compra@0.55180 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 21:06 | UNI-USDT-SWAP | 4.7950 | 4.8290/4.7740 | 4.7950 | res 5.0300 (ha 12 candles) | 0.05757 | -0.0014% | — | sem_zona |
| 2026-12-31 21:06 | LINK-USDT-SWAP | 7.4030 | 7.4590/7.3870 | 7.4030 | — | 0.09007 | 0.0062% | — | zona_expirada_setup_B |
| 2026-12-31 22:06 | BTC-USDT-SWAP | 49249.9 | 49465.2/49167.1 | 49353.5 | res 51218.4 (ha 10 candles) | 433.40 | 0.0019% | — | sem_zona |
| 2026-12-31 22:06 | ETH-USDT-SWAP | 1594.2 | 1603.5/1592.2 | 1598.8 | res 1651.6 (ha 10 candles) | 15.30 | 0.0037% | — | sem_zona |
| 2026-12-31 22:06 | SOL-USDT-SWAP | 59.87 | 60.05/59.72 | 59.77 | — | 0.78500 | -0.0026% | B/venda@60.47 (1t/2c) | zona_mapeada_setup_B |
| 2026-12-31 22:06 | XRP-USDT-SWAP | 0.73970 | 0.74200/0.73880 | 0.73930 | — | 0.00661 | -0.0013% | B/compra@0.73490 (0t/1c) | zona_mapeada_setup_B |
| 2026-12-31 22:06 | DOGE-USDT-SWAP | 0.04604 | 0.04627/0.04599 | 0.04610 | — | 0.00046 | 0.0042% | B/compra@0.04666 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-31 22:06 | ARB-USDT-SWAP | 0.09492 | 0.09528/0.09458 | 0.09461 | — | 0.00144 | -0.0023% | B/compra@0.09359 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-31 22:06 | WLD-USDT-SWAP | 0.22770 | 0.22770/0.22510 | 0.22510 | — | 0.00577 | -0.1176% | — | sem_zona |
| 2026-12-31 22:06 | SUI-USDT-SWAP | 0.54980 | 0.55550/0.54910 | 0.54930 | — | 0.00789 | 0.0041% | — | invalidado_setup_B |
| 2026-12-31 22:06 | UNI-USDT-SWAP | 4.7990 | 4.8170/4.7840 | 4.7950 | res 5.0300 (ha 13 candles) | 0.05600 | -0.0002% | — | sem_zona |
| 2026-12-31 22:06 | LINK-USDT-SWAP | 7.3850 | 7.4380/7.3800 | 7.4030 | — | 0.09036 | 0.0100% | B/compra@7.3970 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 23:06 | BTC-USDT-SWAP | 49152.7 | 49300.0/49022.1 | 49353.5 | res 49702.8 (ha 3 candles) | 429.90 | 0.0003% | — | sem_zona |
| 2026-12-31 23:06 | ETH-USDT-SWAP | 1587.5 | 1595.3/1585.1 | 1598.8 | res 1611.2 (ha 3 candles) | 15.15 | 0.0038% | — | sem_zona |
| 2026-12-31 23:06 | SOL-USDT-SWAP | 59.54 | 59.93/59.43 | 59.77 | — | 0.76929 | -0.0019% | B/venda@60.47 (1t/3c) | zona_mapeada_setup_B |
| 2026-12-31 23:06 | XRP-USDT-SWAP | 0.73880 | 0.74050/0.73700 | 0.73930 | — | 0.00634 | -0.0012% | B/compra@0.73490 (0t/2c) | zona_mapeada_setup_B |
| 2026-12-31 23:06 | DOGE-USDT-SWAP | 0.04598 | 0.04615/0.04583 | 0.04610 | — | 0.00047 | 0.0044% | B/compra@0.04666 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-31 23:06 | ARB-USDT-SWAP | 0.09416 | 0.09515/0.09409 | 0.09461 | — | 0.00142 | -0.0032% | B/compra@0.09359 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-31 23:06 | WLD-USDT-SWAP | 0.23080 | 0.23130/0.22740 | 0.22510 | — | 0.00587 | -0.1203% | B/compra@0.23240 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 23:06 | SUI-USDT-SWAP | 0.54570 | 0.55100/0.54560 | 0.54930 | — | 0.00771 | 0.0048% | B/compra@0.54300 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-31 23:06 | UNI-USDT-SWAP | 4.7640 | 4.8150/4.7620 | 4.7950 | res 4.8620 (ha 3 candles) | 0.05629 | -0.0008% | — | sem_zona |
| 2026-12-31 23:06 | LINK-USDT-SWAP | 7.3640 | 7.4040/7.3430 | 7.4030 | — | 0.08971 | 0.0100% | — | invalidado_setup_B |
| 2027-01-01 00:06 | BTC-USDT-SWAP | 49316.3 | 49325.0/49123.1 | 49353.5 | res 49702.8 (ha 4 candles) | 428.24 | 0.0004% | — | sem_zona |
| 2027-01-01 00:06 | ETH-USDT-SWAP | 1594.5 | 1594.6/1585.3 | 1598.8 | res 1611.2 (ha 4 candles) | 15.22 | 0.0030% | — | sem_zona |
| 2027-01-01 00:06 | SOL-USDT-SWAP | 60.12 | 60.14/59.47 | 59.77 | — | 0.70643 | 0.0005% | B/venda@60.47 (1t/4c) | zona_mapeada_setup_B |
| 2027-01-01 00:06 | XRP-USDT-SWAP | 0.74160 | 0.74160/0.73800 | 0.73930 | — | 0.00611 | 0.0002% | B/compra@0.73490 (0t/3c) | zona_mapeada_setup_B |
| 2027-01-01 00:06 | DOGE-USDT-SWAP | 0.04623 | 0.04624/0.04589 | 0.04610 | — | 0.00046 | 0.0055% | B/compra@0.04666 (0t/4c) | zona_mapeada_setup_B |
| 2027-01-01 00:06 | ARB-USDT-SWAP | 0.09436 | 0.09445/0.09384 | 0.09461 | — | 0.00139 | -0.0019% | — | descartado_rr_baixo_setup_B |
| 2027-01-01 00:06 | WLD-USDT-SWAP | 0.23000 | 0.23200/0.22910 | 0.22510 | — | 0.00595 | -0.1173% | — | invalidado_setup_B |
| 2027-01-01 00:06 | SUI-USDT-SWAP | 0.54930 | 0.55190/0.54480 | 0.54930 | — | 0.00759 | 0.0071% | — | descartado_rr_baixo_setup_B |
| 2027-01-01 00:06 | UNI-USDT-SWAP | 4.8410 | 4.8410/4.7580 | 4.7950 | res 4.8620 (ha 4 candles) | 0.06000 | 0.0030% | — | sem_zona |
| 2027-01-01 00:06 | LINK-USDT-SWAP | 7.4120 | 7.4130/7.3530 | 7.4030 | — | 0.08764 | 0.0084% | B/compra@7.4740 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 01:06 | BTC-USDT-SWAP | 49203.8 | 49390.0/49190.0 | 49203.8 | res 49702.8 (ha 5 candles) | 423.67 | 0.0012% | — | sem_zona |
| 2027-01-01 01:06 | ETH-USDT-SWAP | 1592.1 | 1596.3/1590.0 | 1592.1 | res 1611.2 (ha 5 candles) | 15.09 | 0.0015% | — | sem_zona |
| 2027-01-01 01:06 | SOL-USDT-SWAP | 59.99 | 60.20/59.92 | 59.99 | — | 0.68286 | 0.0023% | B/venda@60.47 (1t/5c) | zona_mapeada_setup_B |
| 2027-01-01 01:06 | XRP-USDT-SWAP | 0.74070 | 0.74320/0.74040 | 0.74070 | — | 0.00593 | 0.0015% | B/compra@0.73490 (0t/4c) | zona_mapeada_setup_B |
| 2027-01-01 01:06 | DOGE-USDT-SWAP | 0.04611 | 0.04633/0.04610 | 0.04611 | — | 0.00046 | 0.0077% | B/compra@0.04666 (0t/5c) | zona_mapeada_setup_B |
| 2027-01-01 01:06 | ARB-USDT-SWAP | 0.09390 | 0.09441/0.09387 | 0.09390 | — | 0.00131 | -0.0023% | — | sem_zona |
| 2027-01-01 01:06 | WLD-USDT-SWAP | 0.23040 | 0.23060/0.22850 | 0.23040 | — | 0.00565 | -0.1189% | B/compra@0.22810 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 01:06 | SUI-USDT-SWAP | 0.54870 | 0.55000/0.54810 | 0.54870 | — | 0.00735 | 0.0053% | B/compra@0.55180 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 01:06 | UNI-USDT-SWAP | 4.7920 | 4.8440/4.7870 | 4.7920 | res 4.8620 (ha 5 candles) | 0.06114 | 0.0035% | — | sem_zona |
| 2027-01-01 01:06 | LINK-USDT-SWAP | 7.3800 | 7.4240/7.3750 | 7.3800 | — | 0.08636 | 0.0034% | B/compra@7.4740 (0t/1c) | zona_mapeada_setup_B |
| 2027-01-01 02:06 | BTC-USDT-SWAP | 49120.9 | 49248.9/49072.4 | 49203.8 | res 49702.8 (ha 6 candles) | 380.20 | 0.0031% | — | sem_zona |
| 2027-01-01 02:06 | ETH-USDT-SWAP | 1589.0 | 1592.7/1586.4 | 1592.1 | res 1611.2 (ha 6 candles) | 13.64 | 0.0013% | — | sem_zona |
| 2027-01-01 02:06 | SOL-USDT-SWAP | 59.87 | 60.08/59.75 | 59.99 | — | 0.58214 | 0.0043% | B/venda@60.47 (1t/6c) | zona_mapeada_setup_B |
| 2027-01-01 02:06 | XRP-USDT-SWAP | 0.73940 | 0.74140/0.73850 | 0.74070 | — | 0.00514 | 0.0015% | B/compra@0.73490 (0t/5c) | zona_mapeada_setup_B |
| 2027-01-01 02:06 | DOGE-USDT-SWAP | 0.04595 | 0.04615/0.04588 | 0.04611 | — | 0.00040 | 0.0100% | B/compra@0.04666 (0t/6c) | zona_mapeada_setup_B |
| 2027-01-01 02:06 | ARB-USDT-SWAP | 0.09353 | 0.09394/0.09323 | 0.09390 | — | 0.00113 | -0.0008% | — | sem_zona |
| 2027-01-01 02:06 | WLD-USDT-SWAP | 0.22990 | 0.23090/0.22910 | 0.23040 | — | 0.00469 | -0.1168% | B/compra@0.22810 (1t/0c) | zona_mapeada_setup_B |
| 2027-01-01 02:06 | SUI-USDT-SWAP | 0.54760 | 0.54930/0.54650 | 0.54870 | — | 0.00643 | 0.0023% | B/compra@0.55180 (0t/1c) | zona_mapeada_setup_B |
| 2027-01-01 02:06 | UNI-USDT-SWAP | 4.7840 | 4.7940/4.7640 | 4.7920 | res 4.8620 (ha 6 candles) | 0.05707 | 0.0023% | — | sem_zona |
| 2027-01-01 02:06 | LINK-USDT-SWAP | 7.3550 | 7.3910/7.3440 | 7.3800 | — | 0.07671 | 0.0013% | B/compra@7.4740 (0t/2c) | zona_mapeada_setup_B |
| 2027-01-01 03:06 | BTC-USDT-SWAP | 49143.8 | 49213.5/49095.0 | 49203.8 | res 49702.8 (ha 7 candles) | 303.48 | 0.0054% | — | sem_zona |
| 2027-01-01 03:06 | ETH-USDT-SWAP | 1592.1 | 1594.2/1588.5 | 1592.1 | res 1611.2 (ha 7 candles) | 11.91 | 0.0007% | — | sem_zona |
| 2027-01-01 03:06 | SOL-USDT-SWAP | 59.84 | 60.03/59.82 | 59.99 | — | 0.46929 | 0.0060% | B/venda@60.47 (1t/7c) | zona_mapeada_setup_B |
| 2027-01-01 03:06 | XRP-USDT-SWAP | 0.73980 | 0.74070/0.73910 | 0.74070 | — | 0.00454 | 0.0002% | B/compra@0.73490 (0t/6c) | zona_mapeada_setup_B |
| 2027-01-01 03:06 | DOGE-USDT-SWAP | 0.04599 | 0.04611/0.04591 | 0.04611 | — | 0.00034 | 0.0100% | B/compra@0.04666 (0t/7c) | zona_mapeada_setup_B |
| 2027-01-01 03:06 | ARB-USDT-SWAP | 0.09333 | 0.09376/0.09330 | 0.09390 | — | 0.00096 | 0.0029% | — | sem_zona |
| 2027-01-01 03:06 | WLD-USDT-SWAP | 0.23160 | 0.23200/0.22930 | 0.23040 | — | 0.00403 | -0.1082% | — | descartado_rr_baixo_setup_B |
| 2027-01-01 03:06 | SUI-USDT-SWAP | 0.54890 | 0.55040/0.54750 | 0.54870 | — | 0.00537 | 0.0002% | — | invalidado_setup_B |
| 2027-01-01 03:06 | UNI-USDT-SWAP | 4.7990 | 4.8070/4.7800 | 4.7920 | res 4.8620 (ha 7 candles) | 0.05086 | 0.0030% | — | sem_zona |
| 2027-01-01 03:06 | LINK-USDT-SWAP | 7.3800 | 7.3930/7.3530 | 7.3800 | — | 0.06600 | 0.0033% | B/compra@7.4740 (0t/3c) | zona_mapeada_setup_B |
| 2027-01-01 04:06 | BTC-USDT-SWAP | 49366.0 | 49443.2/49142.8 | 49203.8 | res 49702.8 (ha 8 candles) | 256.61 | 0.0058% | — | sem_zona |
| 2027-01-01 04:06 | ETH-USDT-SWAP | 1602.0 | 1604.9/1592.1 | 1592.1 | res 1611.2 (ha 8 candles) | 10.34 | 0.0002% | — | sem_zona |
| 2027-01-01 04:06 | SOL-USDT-SWAP | 60.17 | 60.21/59.82 | 59.99 | — | 0.42929 | 0.0073% | — | zona_expirada_setup_B |
| 2027-01-01 04:06 | XRP-USDT-SWAP | 0.74290 | 0.74380/0.73970 | 0.74070 | — | 0.00388 | -0.0013% | B/compra@0.73490 (0t/7c) | zona_mapeada_setup_B |
| 2027-01-01 04:06 | DOGE-USDT-SWAP | 0.04648 | 0.04651/0.04599 | 0.04611 | — | 0.00033 | 0.0100% | — | zona_expirada_setup_B |
| 2027-01-01 04:06 | ARB-USDT-SWAP | 0.09437 | 0.09443/0.09333 | 0.09390 | — | 0.00089 | 0.0083% | — | sem_zona |
| 2027-01-01 04:06 | WLD-USDT-SWAP | 0.23500 | 0.23530/0.23080 | 0.23040 | — | 0.00384 | -0.0915% | B/compra@0.23240 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 04:06 | SUI-USDT-SWAP | 0.55360 | 0.55390/0.54890 | 0.54870 | — | 0.00502 | 0.0031% | B/compra@0.55570 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 04:06 | UNI-USDT-SWAP | 4.8290 | 4.8440/4.7980 | 4.7920 | res 4.8440 (ha 3 candles) | 0.04843 | 0.0053% | — | sem_zona |
| 2027-01-01 04:06 | LINK-USDT-SWAP | 7.4390 | 7.4520/7.3790 | 7.3800 | — | 0.06150 | 0.0055% | B/compra@7.4740 (0t/4c) | zona_mapeada_setup_B |
| 2027-01-01 05:06 | BTC-USDT-SWAP | 49384.4 | 49434.7/49286.1 | 49384.4 | res 49702.8 (ha 9 candles) | 245.96 | 0.0031% | — | sem_zona |
| 2027-01-01 05:06 | ETH-USDT-SWAP | 1599.6 | 1602.3/1595.7 | 1599.6 | res 1611.2 (ha 9 candles) | 9.9664 | -0.0001% | — | sem_zona |
| 2027-01-01 05:06 | SOL-USDT-SWAP | 60.14 | 60.23/60.01 | 60.14 | res 60.47 (ha 9 candles) | 0.41357 | 0.0072% | — | sem_zona |
| 2027-01-01 05:06 | XRP-USDT-SWAP | 0.74220 | 0.74350/0.74080 | 0.74220 | — | 0.00371 | -0.0024% | — | zona_expirada_setup_B |
| 2027-01-01 05:06 | DOGE-USDT-SWAP | 0.04640 | 0.04653/0.04634 | 0.04640 | — | 0.00032 | 0.0100% | — | sem_zona |
| 2027-01-01 05:06 | ARB-USDT-SWAP | 0.09437 | 0.09464/0.09405 | 0.09437 | — | 0.00083 | 0.0100% | — | sem_zona |
| 2027-01-01 05:06 | WLD-USDT-SWAP | 0.23700 | 0.24220/0.23420 | 0.23700 | — | 0.00404 | -0.0654% | B/compra@0.23240 (0t/1c) | zona_mapeada_setup_B |
| 2027-01-01 05:06 | SUI-USDT-SWAP | 0.55360 | 0.55410/0.55130 | 0.55360 | res 0.55680 (ha 9 candles) | 0.00485 | 0.0065% | B/compra@0.55570 (0t/1c) | zona_mapeada_setup_B |
| 2027-01-01 05:06 | UNI-USDT-SWAP | 4.7940 | 4.8320/4.7890 | 4.7940 | res 4.8440 (ha 4 candles) | 0.04593 | 0.0037% | — | sem_zona |
| 2027-01-01 05:06 | LINK-USDT-SWAP | 7.4270 | 7.4410/7.4130 | 7.4270 | res 7.5000 (ha 9 candles) | 0.05779 | 0.0060% | B/compra@7.4740 (0t/5c) | zona_mapeada_setup_B |
| 2027-01-01 06:06 | BTC-USDT-SWAP | 49365.8 | 49436.0/49346.0 | 49384.4 | res 49702.8 (ha 10 candles) | 239.12 | 0.0018% | — | sem_zona |
| 2027-01-01 06:06 | ETH-USDT-SWAP | 1600.5 | 1604.0/1599.5 | 1599.6 | res 1611.2 (ha 10 candles) | 9.8550 | 0.0001% | — | sem_zona |
| 2027-01-01 06:06 | SOL-USDT-SWAP | 60.24 | 60.35/60.07 | 60.14 | res 60.47 (ha 10 candles) | 0.40286 | 0.0074% | — | sem_zona |
| 2027-01-01 06:06 | XRP-USDT-SWAP | 0.74320 | 0.74410/0.74220 | 0.74220 | — | 0.00356 | -0.0029% | B/compra@0.74370 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 06:06 | DOGE-USDT-SWAP | 0.04630 | 0.04649/0.04626 | 0.04640 | — | 0.00031 | 0.0100% | — | sem_zona |
| 2027-01-01 06:06 | ARB-USDT-SWAP | 0.09406 | 0.09463/0.09401 | 0.09437 | — | 0.00081 | 0.0086% | — | sem_zona |
| 2027-01-01 06:06 | WLD-USDT-SWAP | 0.23430 | 0.23750/0.23340 | 0.23700 | — | 0.00406 | -0.0485% | B/compra@0.23240 (0t/2c) | zona_mapeada_setup_B |
| 2027-01-01 06:06 | SUI-USDT-SWAP | 0.55300 | 0.55530/0.55290 | 0.55360 | res 0.55680 (ha 10 candles) | 0.00476 | 0.0096% | — | invalidado_setup_B |
| 2027-01-01 06:06 | UNI-USDT-SWAP | 4.8050 | 4.8220/4.7920 | 4.7940 | res 4.8440 (ha 5 candles) | 0.04457 | 0.0032% | — | sem_zona |
| 2027-01-01 06:06 | LINK-USDT-SWAP | 7.4390 | 7.4510/7.4270 | 7.4270 | res 7.5000 (ha 10 candles) | 0.05586 | 0.0087% | B/compra@7.4740 (0t/6c) | zona_mapeada_setup_B |
| 2027-01-01 07:06 | BTC-USDT-SWAP | 49480.0 | 49591.0/49365.6 | 49384.4 | res 49702.8 (ha 11 candles) | 233.61 | 0.0009% | — | sem_zona |
| 2027-01-01 07:06 | ETH-USDT-SWAP | 1611.1 | 1618.0/1600.4 | 1599.6 | res 1611.2 (ha 11 candles) | 10.23 | -0.0002% | — | sem_zona |
| 2027-01-01 07:06 | SOL-USDT-SWAP | 60.63 | 60.86/60.22 | 60.14 | res 60.47 (ha 11 candles) | 0.42000 | 0.0061% | A/compra@60.47 (0t/0c) | zona_mapeada_setup_A |
| 2027-01-01 07:06 | XRP-USDT-SWAP | 0.74720 | 0.74880/0.74320 | 0.74220 | — | 0.00350 | -0.0048% | — | descartado_rr_baixo_setup_B |
| 2027-01-01 07:06 | DOGE-USDT-SWAP | 0.04646 | 0.04663/0.04626 | 0.04640 | — | 0.00032 | 0.0068% | — | sem_zona |
| 2027-01-01 07:06 | ARB-USDT-SWAP | 0.09470 | 0.09505/0.09401 | 0.09437 | — | 0.00082 | 0.0100% | B/compra@0.09510 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 07:06 | WLD-USDT-SWAP | 0.23660 | 0.23780/0.23380 | 0.23700 | — | 0.00381 | -0.0398% | B/compra@0.23240 (0t/3c) | zona_mapeada_setup_B |
| 2027-01-01 07:06 | SUI-USDT-SWAP | 0.55550 | 0.55810/0.55270 | 0.55360 | res 0.55680 (ha 11 candles) | 0.00473 | 0.0100% | — | sem_zona |
| 2027-01-01 07:06 | UNI-USDT-SWAP | 4.8350 | 4.8580/4.8020 | 4.7940 | res 4.8440 (ha 6 candles) | 0.04650 | 0.0023% | — | sem_zona |
| 2027-01-01 07:06 | LINK-USDT-SWAP | 7.5030 | 7.5280/7.4350 | 7.4270 | res 7.5000 (ha 11 candles) | 0.05764 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2027-01-01 08:06 | BTC-USDT-SWAP | 49559.0 | 49562.5/49421.6 | 49384.4 | res 49702.8 (ha 12 candles) | 229.86 | 0.0009% | — | sem_zona |
| 2027-01-01 08:06 | ETH-USDT-SWAP | 1618.6 | 1619.0/1610.9 | 1599.6 | res 1611.2 (ha 12 candles) | 10.14 | -0.0013% | A/compra@1611.2 (0t/0c) | zona_mapeada_setup_A |
| 2027-01-01 08:06 | SOL-USDT-SWAP | 60.92 | 61.01/60.54 | 60.14 | res 60.47 (ha 12 candles) | 0.43143 | 0.0048% | — | descartado_rr_baixo_setup_A |
| 2027-01-01 08:06 | XRP-USDT-SWAP | 0.75040 | 0.75040/0.74690 | 0.74220 | — | 0.00350 | -0.0052% | — | sem_zona |
| 2027-01-01 08:06 | DOGE-USDT-SWAP | 0.04668 | 0.04669/0.04645 | 0.04640 | — | 0.00032 | 0.0051% | — | sem_zona |
| 2027-01-01 08:06 | ARB-USDT-SWAP | 0.09629 | 0.09634/0.09460 | 0.09437 | — | 0.00087 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2027-01-01 08:06 | WLD-USDT-SWAP | 0.23740 | 0.23750/0.23530 | 0.23700 | — | 0.00356 | -0.0340% | B/compra@0.23240 (0t/4c) | zona_mapeada_setup_B |
| 2027-01-01 08:06 | SUI-USDT-SWAP | 0.55870 | 0.56000/0.55540 | 0.55360 | res 0.55680 (ha 12 candles) | 0.00474 | 0.0100% | B/compra@0.56080 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 08:06 | UNI-USDT-SWAP | 4.8560 | 4.8630/4.8320 | 4.7940 | res 4.8440 (ha 7 candles) | 0.04636 | 0.0029% | A/compra@4.8440 (0t/0c) | zona_mapeada_setup_A |
| 2027-01-01 08:06 | LINK-USDT-SWAP | 7.5590 | 7.5610/7.5010 | 7.4270 | res 7.5000 (ha 12 candles) | 0.05764 | 0.0100% | A/compra@7.5000 (0t/0c) | zona_mapeada_setup_A |
| 2027-01-01 09:06 | BTC-USDT-SWAP | 49444.7 | 49643.5/49417.8 | 49444.7 | res 49702.8 (ha 13 candles) | 223.42 | 0.0007% | — | sem_zona |
| 2027-01-01 09:06 | ETH-USDT-SWAP | 1613.2 | 1621.7/1612.3 | 1613.2 | res 1611.2 (ha 13 candles) | 9.8243 | -0.0015% | A/compra@1611.2 (1t/0c) | zona_mapeada_setup_A |
| 2027-01-01 09:06 | SOL-USDT-SWAP | 60.66 | 61.04/60.61 | 60.66 | res 60.47 (ha 13 candles) | 0.41929 | 0.0033% | — | sem_zona |
| 2027-01-01 09:06 | XRP-USDT-SWAP | 0.74900 | 0.75190/0.74880 | 0.74900 | — | 0.00334 | -0.0053% | B/compra@0.74770 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 09:06 | DOGE-USDT-SWAP | 0.04651 | 0.04673/0.04650 | 0.04651 | res 0.04650 (ha 13 candles) | 0.00031 | 0.0010% | A/compra@0.04650 (0t/0c) | zona_mapeada_setup_A |
| 2027-01-01 09:06 | ARB-USDT-SWAP | 0.09628 | 0.09698/0.09617 | 0.09628 | — | 0.00083 | 0.0100% | B/compra@0.09591 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 09:06 | WLD-USDT-SWAP | 0.23410 | 0.23810/0.23320 | 0.23410 | — | 0.00346 | -0.0304% | B/compra@0.23240 (1t/0c) | zona_mapeada_setup_B |
| 2027-01-01 09:06 | SUI-USDT-SWAP | 0.55860 | 0.56230/0.55840 | 0.55860 | res 0.55680 (ha 13 candles) | 0.00441 | 0.0100% | — | invalidado_setup_B |
| 2027-01-01 09:06 | UNI-USDT-SWAP | 4.8380 | 4.8890/4.8340 | 4.8380 | res 4.8440 (ha 8 candles) | 0.04600 | 0.0036% | A/compra@4.8440 (1t/0c) | zona_mapeada_setup_A |
| 2027-01-01 09:06 | LINK-USDT-SWAP | 7.5310 | 7.5860/7.5260 | 7.5310 | res 7.5000 (ha 13 candles) | 0.05700 | 0.0100% | A/compra@7.5000 (0t/1c) | zona_mapeada_setup_A |
| 2027-01-01 10:06 | BTC-USDT-SWAP | 49363.9 | 49511.3/49237.5 | 49444.7 | res 49702.8 (ha 14 candles) | 219.62 | 0.0021% | — | sem_zona |
| 2027-01-01 10:06 | ETH-USDT-SWAP | 1614.8 | 1617.1/1609.1 | 1613.2 | res 1611.2 (ha 14 candles) | 9.2257 | -0.0006% | — | descartado_rr_baixo_setup_A |
| 2027-01-01 10:06 | SOL-USDT-SWAP | 60.68 | 60.82/60.45 | 60.66 | res 60.47 (ha 14 candles) | 0.40214 | 0.0038% | — | sem_zona |
| 2027-01-01 10:06 | XRP-USDT-SWAP | 0.74760 | 0.74980/0.74620 | 0.74900 | — | 0.00331 | -0.0034% | B/compra@0.74770 (1t/0c) | zona_mapeada_setup_B |
| 2027-01-01 10:06 | DOGE-USDT-SWAP | 0.04647 | 0.04656/0.04635 | 0.04651 | res 0.04650 (ha 14 candles) | 0.00029 | 0.0003% | A/compra@0.04650 (1t/0c) | zona_mapeada_setup_A |
| 2027-01-01 10:06 | ARB-USDT-SWAP | 0.09657 | 0.09705/0.09625 | 0.09628 | — | 0.00083 | 0.0100% | B/compra@0.09591 (0t/1c) | zona_mapeada_setup_B |
| 2027-01-01 10:06 | WLD-USDT-SWAP | 0.23580 | 0.23650/0.23360 | 0.23410 | — | 0.00350 | -0.0285% | B/compra@0.23240 (1t/1c) | zona_mapeada_setup_B |
| 2027-01-01 10:06 | SUI-USDT-SWAP | 0.55860 | 0.56060/0.55740 | 0.55860 | res 0.55680 (ha 14 candles) | 0.00424 | 0.0100% | A/compra@0.55680 (0t/0c) | zona_mapeada_setup_A |
| 2027-01-01 10:06 | UNI-USDT-SWAP | 4.8870 | 4.8960/4.8350 | 4.8380 | res 4.8440 (ha 9 candles) | 0.04714 | 0.0057% | — | confirmado_calibracao_setup_A |
| 2027-01-01 10:06 | LINK-USDT-SWAP | 7.5240 | 7.5490/7.5060 | 7.5310 | res 7.5000 (ha 14 candles) | 0.05486 | 0.0100% | A/compra@7.5000 (1t/0c) | zona_mapeada_setup_A |
| 2027-01-01 11:06 | BTC-USDT-SWAP | 49507.5 | 49580.0/49363.4 | 49444.7 | res 49702.8 (ha 15 candles) | 206.74 | 0.0024% | — | sem_zona |
| 2027-01-01 11:06 | ETH-USDT-SWAP | 1621.0 | 1626.5/1614.8 | 1613.2 | res 1611.2 (ha 15 candles) | 9.1129 | -0.0005% | — | sem_zona |
| 2027-01-01 11:06 | SOL-USDT-SWAP | 60.97 | 61.17/60.67 | 60.66 | res 60.47 (ha 15 candles) | 0.40143 | 0.0036% | — | sem_zona |
| 2027-01-01 11:06 | XRP-USDT-SWAP | 0.75040 | 0.75230/0.74750 | 0.74900 | — | 0.00335 | -0.0026% | — | descartado_rr_baixo_setup_B |
| 2027-01-01 11:06 | DOGE-USDT-SWAP | 0.04671 | 0.04685/0.04646 | 0.04651 | res 0.04650 (ha 15 candles) | 0.00029 | -0.0026% | — | descartado_rr_baixo_setup_A |
| 2027-01-01 11:06 | ARB-USDT-SWAP | 0.09701 | 0.09742/0.09653 | 0.09628 | — | 0.00083 | 0.0100% | B/compra@0.09591 (0t/2c) | zona_mapeada_setup_B |
| 2027-01-01 11:06 | WLD-USDT-SWAP | 0.23620 | 0.23930/0.23540 | 0.23410 | — | 0.00361 | -0.0272% | B/compra@0.23240 (1t/2c) | zona_mapeada_setup_B |
| 2027-01-01 11:06 | SUI-USDT-SWAP | 0.56450 | 0.56570/0.55860 | 0.55860 | res 0.55680 (ha 15 candles) | 0.00435 | 0.0100% | A/compra@0.55680 (0t/1c) | zona_mapeada_setup_A |
| 2027-01-01 11:06 | UNI-USDT-SWAP | 4.9020 | 4.9490/4.8870 | 4.8380 | res 4.8440 (ha 10 candles) | 0.04764 | 0.0060% | — | sem_zona |
| 2027-01-01 11:06 | LINK-USDT-SWAP | 7.5830 | 7.6060/7.5240 | 7.5310 | res 7.5000 (ha 15 candles) | 0.05557 | 0.0100% | A/compra@7.5000 (1t/1c) | zona_mapeada_setup_A |
| 2027-01-01 12:06 | BTC-USDT-SWAP | 48934.8 | 49554.8/48548.0 | 49444.7 | res 49643.5 (ha 3 candles) | 257.36 | 0.0020% | — | sem_zona |
| 2027-01-01 12:06 | ETH-USDT-SWAP | 1606.6 | 1622.5/1596.3 | 1613.2 | res 1611.2 (ha 16 candles) | 10.17 | -0.0006% | — | sem_zona |
| 2027-01-01 12:06 | SOL-USDT-SWAP | 60.38 | 61.04/59.92 | 60.66 | res 60.47 (ha 16 candles) | 0.45786 | 0.0015% | — | sem_zona |
| 2027-01-01 12:06 | XRP-USDT-SWAP | 0.74350 | 0.75140/0.73960 | 0.74900 | — | 0.00396 | -0.0018% | B/compra@0.74370 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 12:06 | DOGE-USDT-SWAP | 0.04621 | 0.04679/0.04587 | 0.04651 | res 0.04650 (ha 16 candles) | 0.00033 | -0.0040% | — | sem_zona |
| 2027-01-01 12:06 | ARB-USDT-SWAP | 0.09531 | 0.09711/0.09449 | 0.09628 | — | 0.00097 | 0.0100% | — | invalidado_setup_B |
| 2027-01-01 12:06 | WLD-USDT-SWAP | 0.23290 | 0.23630/0.23040 | 0.23410 | — | 0.00384 | -0.0293% | B/compra@0.23240 (2t/0c) | zona_mapeada_setup_B |
| 2027-01-01 12:06 | SUI-USDT-SWAP | 0.55810 | 0.56530/0.55250 | 0.55860 | res 0.55680 (ha 16 candles) | 0.00481 | 0.0100% | A/compra@0.55680 (1t/0c) | zona_mapeada_setup_A |
| 2027-01-01 12:06 | UNI-USDT-SWAP | 4.8530 | 4.9080/4.8210 | 4.8380 | res 4.8440 (ha 11 candles) | 0.05150 | 0.0045% | — | sem_zona |
| 2027-01-01 12:06 | LINK-USDT-SWAP | 7.4810 | 7.5930/7.4390 | 7.5310 | res 7.5000 (ha 16 candles) | 0.06243 | 0.0100% | — | invalidado_setup_A |
| 2027-01-01 13:06 | BTC-USDT-SWAP | 49077.0 | 49179.2/48854.8 | 49077.0 | res 49643.5 (ha 4 candles) | 260.68 | 0.0022% | — | sem_zona |
| 2027-01-01 13:06 | ETH-USDT-SWAP | 1616.3 | 1619.8/1606.5 | 1616.3 | res 1611.2 (ha 17 candles) | 10.39 | 0.0001% | — | sem_zona |
| 2027-01-01 13:06 | SOL-USDT-SWAP | 60.54 | 60.78/60.37 | 60.54 | res 60.47 (ha 17 candles) | 0.45143 | -0.0011% | — | sem_zona |
| 2027-01-01 13:06 | XRP-USDT-SWAP | 0.74750 | 0.74810/0.74340 | 0.74750 | — | 0.00405 | -0.0010% | — | descartado_rr_baixo_setup_B |
| 2027-01-01 13:06 | DOGE-USDT-SWAP | 0.04622 | 0.04648/0.04614 | 0.04622 | res 0.04650 (ha 17 candles) | 0.00033 | -0.0048% | — | sem_zona |
| 2027-01-01 13:06 | ARB-USDT-SWAP | 0.09528 | 0.09602/0.09515 | 0.09528 | — | 0.00096 | 0.0100% | B/compra@0.09510 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 13:06 | WLD-USDT-SWAP | 0.23290 | 0.23460/0.23210 | 0.23290 | — | 0.00374 | -0.0315% | — | zona_expirada_setup_B |
| 2027-01-01 13:06 | SUI-USDT-SWAP | 0.56120 | 0.56150/0.55760 | 0.56120 | res 0.55680 (ha 17 candles) | 0.00470 | 0.0076% | — | descartado_rr_baixo_setup_A |
| 2027-01-01 13:06 | UNI-USDT-SWAP | 4.8640 | 4.8940/4.8480 | 4.8640 | res 4.8440 (ha 12 candles) | 0.05100 | 0.0039% | — | sem_zona |
| 2027-01-01 13:06 | LINK-USDT-SWAP | 7.5190 | 7.5330/7.4810 | 7.5190 | res 7.5000 (ha 17 candles) | 0.06179 | 0.0100% | B/compra@7.5280 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 14:06 | BTC-USDT-SWAP | 49139.1 | 49248.2/49003.5 | 49077.0 | res 49643.5 (ha 5 candles) | 263.74 | 0.0020% | — | sem_zona |
| 2027-01-01 14:06 | ETH-USDT-SWAP | 1615.6 | 1623.0/1610.7 | 1616.3 | res 1626.5 (ha 3 candles) | 10.61 | -0.0002% | — | sem_zona |
| 2027-01-01 14:06 | SOL-USDT-SWAP | 60.72 | 61.06/60.48 | 60.54 | res 61.17 (ha 3 candles) | 0.44500 | -0.0019% | — | sem_zona |
| 2027-01-01 14:06 | XRP-USDT-SWAP | 0.75070 | 0.75150/0.74710 | 0.74750 | — | 0.00411 | -0.0001% | B/compra@0.75320 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 14:06 | DOGE-USDT-SWAP | 0.04626 | 0.04653/0.04612 | 0.04622 | res 0.04685 (ha 3 candles) | 0.00034 | -0.0043% | — | sem_zona |
| 2027-01-01 14:06 | ARB-USDT-SWAP | 0.09579 | 0.09681/0.09521 | 0.09528 | — | 0.00103 | 0.0099% | B/compra@0.09510 (1t/0c) | zona_mapeada_setup_B |
| 2027-01-01 14:06 | WLD-USDT-SWAP | 0.23090 | 0.23310/0.23010 | 0.23290 | — | 0.00375 | -0.0341% | B/compra@0.22810 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 14:06 | SUI-USDT-SWAP | 0.56050 | 0.56490/0.55950 | 0.56120 | res 0.56570 (ha 3 candles) | 0.00458 | 0.0070% | B/compra@0.56080 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 14:06 | UNI-USDT-SWAP | 4.8890 | 4.9310/4.8540 | 4.8640 | res 4.9490 (ha 3 candles) | 0.05057 | 0.0051% | — | sem_zona |
| 2027-01-01 14:06 | LINK-USDT-SWAP | 7.5480 | 7.5780/7.5100 | 7.5190 | res 7.6060 (ha 3 candles) | 0.06236 | 0.0100% | B/compra@7.5280 (1t/0c) | zona_mapeada_setup_B |
| 2027-01-01 15:06 | BTC-USDT-SWAP | 49182.5 | 49392.2/49104.9 | 49077.0 | res 49643.5 (ha 6 candles) | 269.97 | 0.0028% | — | sem_zona |
| 2027-01-01 15:06 | ETH-USDT-SWAP | 1619.5 | 1630.0/1614.5 | 1616.3 | res 1626.5 (ha 4 candles) | 11.26 | 0.0011% | — | sem_zona |
| 2027-01-01 15:06 | SOL-USDT-SWAP | 60.93 | 61.29/60.69 | 60.54 | res 61.17 (ha 4 candles) | 0.46786 | 0.0002% | — | sem_zona |
| 2027-01-01 15:06 | XRP-USDT-SWAP | 0.75190 | 0.75550/0.75030 | 0.74750 | — | 0.00428 | 0.0015% | — | invalidado_setup_B |
| 2027-01-01 15:06 | DOGE-USDT-SWAP | 0.04635 | 0.04668/0.04623 | 0.04622 | res 0.04685 (ha 4 candles) | 0.00035 | -0.0019% | — | sem_zona |
| 2027-01-01 15:06 | ARB-USDT-SWAP | 0.09534 | 0.09675/0.09523 | 0.09528 | — | 0.00110 | 0.0078% | B/compra@0.09510 (2t/0c) | zona_mapeada_setup_B |
| 2027-01-01 15:06 | WLD-USDT-SWAP | 0.22900 | 0.23230/0.22820 | 0.23290 | — | 0.00389 | -0.0328% | B/compra@0.22810 (1t/0c) | zona_mapeada_setup_B |
| 2027-01-01 15:06 | SUI-USDT-SWAP | 0.56350 | 0.56900/0.56040 | 0.56120 | res 0.56570 (ha 4 candles) | 0.00506 | 0.0074% | B/compra@0.56080 (1t/0c) | zona_mapeada_setup_B |
| 2027-01-01 15:06 | UNI-USDT-SWAP | 4.8610 | 4.9270/4.8470 | 4.8640 | res 4.9490 (ha 4 candles) | 0.05221 | 0.0006% | — | sem_zona |
| 2027-01-01 15:06 | LINK-USDT-SWAP | 7.5650 | 7.6340/7.5460 | 7.5190 | res 7.6060 (ha 4 candles) | 0.06514 | 0.0100% | B/compra@7.5280 (1t/1c) | zona_mapeada_setup_B |
| 2027-01-01 16:06 | BTC-USDT-SWAP | 48986.1 | 49188.5/48948.5 | 49077.0 | res 49643.5 (ha 7 candles) | 274.51 | 0.0038% | — | sem_zona |
| 2027-01-01 16:06 | ETH-USDT-SWAP | 1612.5 | 1620.0/1611.8 | 1616.3 | res 1626.5 (ha 5 candles) | 11.40 | 0.0019% | — | sem_zona |
| 2027-01-01 16:06 | SOL-USDT-SWAP | 60.63 | 60.95/60.60 | 60.54 | res 61.17 (ha 5 candles) | 0.46929 | 0.0005% | — | sem_zona |
| 2027-01-01 16:06 | XRP-USDT-SWAP | 0.75020 | 0.75260/0.74920 | 0.74750 | — | 0.00431 | 0.0019% | B/compra@0.74770 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 16:06 | DOGE-USDT-SWAP | 0.04603 | 0.04635/0.04601 | 0.04622 | res 0.04685 (ha 5 candles) | 0.00036 | -0.0004% | — | sem_zona |
| 2027-01-01 16:06 | ARB-USDT-SWAP | 0.09460 | 0.09545/0.09458 | 0.09528 | — | 0.00111 | 0.0081% | — | invalidado_setup_B |
| 2027-01-01 16:06 | WLD-USDT-SWAP | 0.22850 | 0.22940/0.22610 | 0.23290 | — | 0.00400 | -0.0311% | B/compra@0.22810 (2t/0c) | zona_mapeada_setup_B |
| 2027-01-01 16:06 | SUI-USDT-SWAP | 0.55970 | 0.56390/0.55960 | 0.56120 | res 0.56570 (ha 5 candles) | 0.00516 | 0.0068% | B/compra@0.56080 (2t/0c) | zona_mapeada_setup_B |
| 2027-01-01 16:06 | UNI-USDT-SWAP | 4.8280 | 4.8690/4.8220 | 4.8640 | res 4.9490 (ha 5 candles) | 0.05343 | -0.0017% | — | sem_zona |
| 2027-01-01 16:06 | LINK-USDT-SWAP | 7.5240 | 7.5720/7.5190 | 7.5190 | res 7.6060 (ha 5 candles) | 0.06557 | 0.0100% | B/compra@7.5280 (2t/0c) | zona_mapeada_setup_B |
| 2027-01-01 17:06 | BTC-USDT-SWAP | 49071.1 | 49148.1/48925.1 | 49071.1 | res 49643.5 (ha 8 candles) | 281.97 | 0.0040% | — | sem_zona |
| 2027-01-01 17:06 | ETH-USDT-SWAP | 1610.4 | 1614.7/1609.0 | 1610.4 | res 1626.5 (ha 6 candles) | 11.40 | 0.0018% | — | sem_zona |
| 2027-01-01 17:06 | SOL-USDT-SWAP | 60.74 | 60.92/60.49 | 60.74 | res 61.17 (ha 6 candles) | 0.48500 | -0.0005% | — | sem_zona |
| 2027-01-01 17:06 | XRP-USDT-SWAP | 0.75090 | 0.75290/0.74940 | 0.75090 | — | 0.00445 | 0.0027% | B/compra@0.74770 (0t/1c) | zona_mapeada_setup_B |
| 2027-01-01 17:06 | DOGE-USDT-SWAP | 0.04611 | 0.04618/0.04592 | 0.04611 | res 0.04685 (ha 6 candles) | 0.00036 | 0.0012% | — | sem_zona |
| 2027-01-01 17:06 | ARB-USDT-SWAP | 0.09499 | 0.09511/0.09436 | 0.09499 | — | 0.00113 | 0.0096% | — | sem_zona |
| 2027-01-01 17:06 | WLD-USDT-SWAP | 0.22960 | 0.22960/0.22820 | 0.22960 | sup 0.22130 (ha 22 candles) | 0.00391 | -0.0298% | — | invalidado_tendencia_virou_setup_B |
| 2027-01-01 17:06 | SUI-USDT-SWAP | 0.56030 | 0.56130/0.55750 | 0.56030 | res 0.56570 (ha 6 candles) | 0.00523 | 0.0070% | — | descartado_rr_baixo_setup_B |
| 2027-01-01 17:06 | UNI-USDT-SWAP | 4.8150 | 4.8290/4.8050 | 4.8150 | res 4.9490 (ha 6 candles) | 0.05321 | -0.0010% | — | sem_zona |
| 2027-01-01 17:06 | LINK-USDT-SWAP | 7.5250 | 7.5440/7.5010 | 7.5250 | res 7.6060 (ha 6 candles) | 0.06579 | 0.0100% | — | zona_expirada_setup_B |
| 2027-01-01 18:06 | BTC-USDT-SWAP | 48837.2 | 49122.9/48665.0 | 49071.1 | res 49643.5 (ha 9 candles) | 293.22 | 0.0043% | — | sem_zona |
| 2027-01-01 18:06 | ETH-USDT-SWAP | 1604.6 | 1612.7/1599.2 | 1610.4 | res 1630.0 (ha 3 candles) | 11.46 | 0.0006% | — | sem_zona |
| 2027-01-01 18:06 | SOL-USDT-SWAP | 60.47 | 60.81/60.22 | 60.74 | res 61.29 (ha 3 candles) | 0.49929 | -0.0013% | — | sem_zona |
| 2027-01-01 18:06 | XRP-USDT-SWAP | 0.74730 | 0.75160/0.74480 | 0.75090 | — | 0.00464 | 0.0039% | B/compra@0.74770 (1t/0c) | zona_mapeada_setup_B |
| 2027-01-01 18:06 | DOGE-USDT-SWAP | 0.04581 | 0.04617/0.04562 | 0.04611 | res 0.04685 (ha 7 candles) | 0.00037 | 0.0012% | — | sem_zona |
| 2027-01-01 18:06 | ARB-USDT-SWAP | 0.09399 | 0.09510/0.09336 | 0.09499 | — | 0.00118 | 0.0058% | B/compra@0.09325 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 18:06 | WLD-USDT-SWAP | 0.22840 | 0.22990/0.22650 | 0.22960 | sup 0.22130 (ha 23 candles) | 0.00383 | -0.0304% | — | sem_zona |
| 2027-01-01 18:06 | SUI-USDT-SWAP | 0.55760 | 0.56130/0.55460 | 0.56030 | res 0.56900 (ha 3 candles) | 0.00535 | 0.0061% | B/compra@0.55570 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 18:06 | UNI-USDT-SWAP | 4.7740 | 4.8230/4.7540 | 4.8150 | res 4.9490 (ha 7 candles) | 0.05486 | -0.0047% | — | sem_zona |
| 2027-01-01 18:06 | LINK-USDT-SWAP | 7.4820 | 7.5380/7.4490 | 7.5250 | res 7.6340 (ha 3 candles) | 0.06693 | 0.0100% | B/compra@7.4740 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 19:06 | BTC-USDT-SWAP | 47807.3 | 48837.2/47367.5 | 49071.1 | res 49643.5 (ha 10 candles) | 387.59 | -0.0005% | B/compra@47660.3 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 19:06 | ETH-USDT-SWAP | 1571.3 | 1604.7/1559.2 | 1610.4 | res 1630.0 (ha 4 candles) | 14.23 | -0.0001% | — | sem_zona |
| 2027-01-01 19:06 | SOL-USDT-SWAP | 59.44 | 60.48/58.91 | 60.74 | res 61.29 (ha 4 candles) | 0.59571 | -0.0029% | B/compra@59.38 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 19:06 | XRP-USDT-SWAP | 0.73870 | 0.74750/0.73370 | 0.75090 | — | 0.00544 | 0.0029% | — | invalidado_setup_B |
| 2027-01-01 19:06 | DOGE-USDT-SWAP | 0.04444 | 0.04582/0.04396 | 0.04611 | res 0.04685 (ha 8 candles) | 0.00049 | -0.0030% | — | sem_zona |
| 2027-01-01 19:06 | ARB-USDT-SWAP | 0.09177 | 0.09405/0.09021 | 0.09499 | — | 0.00141 | -0.0010% | — | invalidado_setup_B |
| 2027-01-01 19:06 | WLD-USDT-SWAP | 0.22110 | 0.22870/0.21520 | 0.22960 | sup 0.22130 (ha 24 candles) | 0.00422 | -0.0294% | A/venda@0.22130 (0t/0c) | zona_mapeada_setup_A |
| 2027-01-01 19:06 | SUI-USDT-SWAP | 0.54600 | 0.55760/0.53950 | 0.56030 | res 0.56900 (ha 4 candles) | 0.00644 | -0.0006% | — | invalidado_setup_B |
| 2027-01-01 19:06 | UNI-USDT-SWAP | 4.6770 | 4.7820/4.6350 | 4.8150 | res 4.9490 (ha 8 candles) | 0.06229 | -0.0053% | — | sem_zona |
| 2027-01-01 19:06 | LINK-USDT-SWAP | 7.3390 | 7.4840/7.2720 | 7.5250 | res 7.6340 (ha 4 candles) | 0.08007 | 0.0079% | — | invalidado_setup_B |
| 2027-01-01 20:06 | BTC-USDT-SWAP | 47552.2 | 47950.0/47093.4 | 49071.1 | res 49643.5 (ha 11 candles) | 442.34 | -0.0028% | — | invalidado_setup_B |
| 2027-01-01 20:06 | ETH-USDT-SWAP | 1562.2 | 1577.9/1549.3 | 1610.4 | res 1630.0 (ha 5 candles) | 15.95 | -0.0001% | — | sem_zona |
| 2027-01-01 20:06 | SOL-USDT-SWAP | 58.87 | 59.59/58.53 | 60.74 | res 61.29 (ha 5 candles) | 0.65143 | -0.0033% | — | invalidado_setup_B |
| 2027-01-01 20:06 | XRP-USDT-SWAP | 0.72980 | 0.73910/0.72270 | 0.75090 | — | 0.00647 | 0.0015% | — | sem_zona |
| 2027-01-01 20:06 | DOGE-USDT-SWAP | 0.04375 | 0.04450/0.04345 | 0.04611 | res 0.04685 (ha 9 candles) | 0.00054 | -0.0081% | — | sem_zona |
| 2027-01-01 20:06 | ARB-USDT-SWAP | 0.09040 | 0.09180/0.08937 | 0.09499 | — | 0.00154 | -0.0049% | — | sem_zona |
| 2027-01-01 20:06 | WLD-USDT-SWAP | 0.21550 | 0.22150/0.20940 | 0.22960 | sup 0.22130 (ha 25 candles) | 0.00479 | -0.0333% | A/venda@0.22130 (1t/0c) | zona_mapeada_setup_A |
| 2027-01-01 20:06 | SUI-USDT-SWAP | 0.53890 | 0.54760/0.53550 | 0.56030 | res 0.56900 (ha 5 candles) | 0.00714 | -0.0057% | B/compra@0.54300 (0t/0c) | zona_mapeada_setup_B |
| 2027-01-01 20:06 | UNI-USDT-SWAP | 4.6590 | 4.7010/4.6040 | 4.8150 | res 4.9490 (ha 9 candles) | 0.06707 | -0.0047% | — | sem_zona |
| 2027-01-01 20:06 | LINK-USDT-SWAP | 7.2290 | 7.3500/7.1860 | 7.5250 | res 7.6340 (ha 5 candles) | 0.09007 | 0.0042% | B/compra@7.2940 (0t/0c) | zona_mapeada_setup_B |
