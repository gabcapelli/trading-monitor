# Log de Monitoramento Automatico -- Multi-Par (script gratuito, GitHub Actions)

> Gerado por script Python sem LLM (ver monitor/fetch_and_check.py). Fonte: OKX. Cobre os pares em PAIRS (configuracao no topo do script) -- BTC-USDT-SWAP e os demais adicionados na expansao de 07/09/2026. Leitura e MECANICA (regras objetivas da secao 4 do plano), sem a prosa qualitativa que o Claude gerava -- cole este log numa conversa do Claude se quiser a leitura interpretativa.

| Data/Hora (BRT) | Par | Close 1h | High/Low 1h | Close 4h | Swing 1h ref | ATR 1h | Funding | Zona ativa | Status checklist |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-28 00:06 | BTC-USDT-SWAP | 59939.3 | 60244.9/59902.0 | 59893.9 | res 62199.2 (ha 18 candles) | 552.07 | 0.0063% | — | invalidado_setup_B |
| 2026-11-28 00:06 | ETH-USDT-SWAP | 1663.7 | 1672.2/1661.5 | 1661.7 | res 1755.0 (ha 21 candles) | 17.77 | -0.0000% | — | sem_zona |
| 2026-11-28 00:06 | SOL-USDT-SWAP | 71.68 | 72.24/71.55 | 71.62 | res 73.89 (ha 17 candles) | 0.81429 | 0.0100% | — | invalidado_setup_B |
| 2026-11-28 00:06 | XRP-USDT-SWAP | 0.94950 | 0.95530/0.94880 | 0.94850 | res 0.95390 (ha 7 candles) | 0.00919 | 0.0100% | B/compra@0.94500 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 00:06 | DOGE-USDT-SWAP | 0.05763 | 0.05808/0.05761 | 0.05770 | res 0.05805 (ha 7 candles) | 0.00065 | 0.0033% | B/compra@0.05738 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 00:06 | ARB-USDT-SWAP | 0.11373 | 0.11523/0.11360 | 0.11516 | res 0.11552 (ha 7 candles) | 0.00159 | 0.0030% | — | sem_zona |
| 2026-11-28 00:06 | WLD-USDT-SWAP | 0.24470 | 0.24720/0.24460 | 0.24700 | — | 0.00346 | -0.0123% | B/compra@0.24230 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 00:06 | SUI-USDT-SWAP | 0.67280 | 0.67660/0.67190 | 0.67290 | res 0.67720 (ha 7 candles) | 0.00780 | 0.0074% | — | sem_zona |
| 2026-11-28 00:06 | UNI-USDT-SWAP | 4.7810 | 4.8600/4.7790 | 4.8250 | res 4.8570 (ha 7 candles) | 0.07043 | 0.0100% | — | sem_zona |
| 2026-11-28 00:06 | LINK-USDT-SWAP | 9.3180 | 9.3860/9.2990 | 9.3690 | res 9.4260 (ha 7 candles) | 0.10421 | 0.0100% | — | sem_zona |
| 2026-11-28 01:06 | BTC-USDT-SWAP | 59998.8 | 60042.7/59866.0 | 59998.8 | — | 540.39 | 0.0070% | — | sem_zona |
| 2026-11-28 01:06 | ETH-USDT-SWAP | 1665.1 | 1666.2/1661.1 | 1665.1 | — | 17.11 | 0.0006% | — | sem_zona |
| 2026-11-28 01:06 | SOL-USDT-SWAP | 71.69 | 71.82/71.47 | 71.69 | res 73.89 (ha 18 candles) | 0.80357 | 0.0100% | — | sem_zona |
| 2026-11-28 01:06 | XRP-USDT-SWAP | 0.94980 | 0.95060/0.94610 | 0.94980 | — | 0.00909 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-11-28 01:06 | DOGE-USDT-SWAP | 0.05768 | 0.05771/0.05734 | 0.05768 | — | 0.00063 | 0.0056% | — | descartado_rr_baixo_setup_B |
| 2026-11-28 01:06 | ARB-USDT-SWAP | 0.11349 | 0.11382/0.11294 | 0.11349 | res 0.11539 (ha 3 candles) | 0.00159 | 0.0041% | — | sem_zona |
| 2026-11-28 01:06 | WLD-USDT-SWAP | 0.24410 | 0.24540/0.24330 | 0.24410 | sup 0.24360 (ha 5 candles) | 0.00346 | -0.0165% | B/compra@0.24230 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-28 01:06 | SUI-USDT-SWAP | 0.67120 | 0.67410/0.66880 | 0.67120 | res 0.67720 (ha 8 candles) | 0.00784 | 0.0070% | — | sem_zona |
| 2026-11-28 01:06 | UNI-USDT-SWAP | 4.7640 | 4.7860/4.7370 | 4.7640 | res 4.8570 (ha 8 candles) | 0.06979 | 0.0100% | — | sem_zona |
| 2026-11-28 01:06 | LINK-USDT-SWAP | 9.2340 | 9.3230/9.2140 | 9.2340 | res 9.4260 (ha 8 candles) | 0.10800 | 0.0100% | — | sem_zona |
| 2026-11-28 02:06 | BTC-USDT-SWAP | 59967.0 | 60058.8/59903.4 | 59998.8 | — | 374.66 | 0.0060% | — | sem_zona |
| 2026-11-28 02:06 | ETH-USDT-SWAP | 1662.3 | 1667.1/1660.4 | 1665.1 | — | 12.24 | 0.0006% | — | sem_zona |
| 2026-11-28 02:06 | SOL-USDT-SWAP | 71.58 | 71.77/71.42 | 71.69 | res 72.25 (ha 3 candles) | 0.62786 | 0.0100% | — | sem_zona |
| 2026-11-28 02:06 | XRP-USDT-SWAP | 0.94880 | 0.95220/0.94580 | 0.94980 | — | 0.00724 | 0.0100% | B/compra@0.95390 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 02:06 | DOGE-USDT-SWAP | 0.05730 | 0.05777/0.05724 | 0.05768 | — | 0.00050 | 0.0059% | B/compra@0.05764 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 02:06 | ARB-USDT-SWAP | 0.11269 | 0.11388/0.11265 | 0.11349 | res 0.11539 (ha 3 candles) | 0.00128 | 0.0031% | — | sem_zona |
| 2026-11-28 02:06 | WLD-USDT-SWAP | 0.24320 | 0.24530/0.24300 | 0.24410 | sup 0.24360 (ha 6 candles) | 0.00281 | -0.0202% | B/compra@0.24230 (1t/0c) | zona_mapeada_setup_B |
| 2026-11-28 02:06 | SUI-USDT-SWAP | 0.66850 | 0.67330/0.66760 | 0.67120 | res 0.67730 (ha 3 candles) | 0.00615 | 0.0047% | — | sem_zona |
| 2026-11-28 02:06 | UNI-USDT-SWAP | 4.7180 | 4.7730/4.7150 | 4.7640 | res 4.9020 (ha 3 candles) | 0.05821 | 0.0100% | — | sem_zona |
| 2026-11-28 02:06 | LINK-USDT-SWAP | 9.2160 | 9.2530/9.1980 | 9.2340 | res 9.4170 (ha 3 candles) | 0.08736 | 0.0100% | — | sem_zona |
| 2026-11-28 03:06 | BTC-USDT-SWAP | 59710.2 | 59966.9/59581.1 | 59998.8 | — | 295.56 | 0.0054% | — | sem_zona |
| 2026-11-28 03:06 | ETH-USDT-SWAP | 1655.4 | 1662.3/1645.5 | 1665.1 | — | 10.15 | 0.0010% | — | sem_zona |
| 2026-11-28 03:06 | SOL-USDT-SWAP | 71.17 | 71.58/70.93 | 71.69 | res 72.25 (ha 4 candles) | 0.51786 | 0.0100% | B/compra@71.00 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 03:06 | XRP-USDT-SWAP | 0.94590 | 0.94890/0.94060 | 0.94980 | — | 0.00621 | 0.0100% | B/compra@0.95390 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-28 03:06 | DOGE-USDT-SWAP | 0.05682 | 0.05730/0.05650 | 0.05768 | — | 0.00044 | 0.0073% | B/compra@0.05764 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-28 03:06 | ARB-USDT-SWAP | 0.11156 | 0.11269/0.11094 | 0.11349 | res 0.11539 (ha 4 candles) | 0.00116 | 0.0009% | — | sem_zona |
| 2026-11-28 03:06 | WLD-USDT-SWAP | 0.23970 | 0.24320/0.23780 | 0.24410 | sup 0.24360 (ha 7 candles) | 0.00266 | -0.0175% | — | invalidado_setup_B |
| 2026-11-28 03:06 | SUI-USDT-SWAP | 0.66370 | 0.66850/0.65960 | 0.67120 | res 0.67730 (ha 4 candles) | 0.00538 | 0.0015% | — | sem_zona |
| 2026-11-28 03:06 | UNI-USDT-SWAP | 4.6500 | 4.7180/4.6190 | 4.7640 | res 4.9020 (ha 4 candles) | 0.05493 | 0.0100% | B/compra@4.6280 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 03:06 | LINK-USDT-SWAP | 9.1590 | 9.2160/9.1180 | 9.2340 | res 9.4170 (ha 4 candles) | 0.07429 | 0.0100% | — | sem_zona |
| 2026-11-28 04:06 | BTC-USDT-SWAP | 59717.4 | 59888.0/59630.0 | 59998.8 | — | 260.41 | 0.0050% | — | sem_zona |
| 2026-11-28 04:06 | ETH-USDT-SWAP | 1656.6 | 1661.0/1652.3 | 1665.1 | — | 9.1907 | 0.0009% | — | sem_zona |
| 2026-11-28 04:06 | SOL-USDT-SWAP | 71.39 | 71.51/71.12 | 71.69 | res 72.25 (ha 5 candles) | 0.48929 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-11-28 04:06 | XRP-USDT-SWAP | 0.94550 | 0.94870/0.94460 | 0.94980 | — | 0.00600 | 0.0093% | B/compra@0.95390 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-28 04:06 | DOGE-USDT-SWAP | 0.05695 | 0.05706/0.05674 | 0.05768 | — | 0.00043 | 0.0066% | B/compra@0.05764 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-28 04:06 | ARB-USDT-SWAP | 0.11287 | 0.11298/0.11136 | 0.11349 | res 0.11539 (ha 5 candles) | 0.00117 | 0.0008% | — | sem_zona |
| 2026-11-28 04:06 | WLD-USDT-SWAP | 0.24100 | 0.24180/0.23910 | 0.24410 | sup 0.24360 (ha 8 candles) | 0.00264 | -0.0156% | A/venda@0.24360 (0t/0c) | zona_mapeada_setup_A |
| 2026-11-28 04:06 | SUI-USDT-SWAP | 0.66780 | 0.66870/0.66330 | 0.67120 | res 0.67730 (ha 5 candles) | 0.00526 | -0.0003% | — | sem_zona |
| 2026-11-28 04:06 | UNI-USDT-SWAP | 4.6850 | 4.6910/4.6340 | 4.7640 | res 4.9020 (ha 5 candles) | 0.05436 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-11-28 04:06 | LINK-USDT-SWAP | 9.1470 | 9.1780/9.1300 | 9.2340 | res 9.4170 (ha 5 candles) | 0.07121 | 0.0100% | — | sem_zona |
| 2026-11-28 05:06 | BTC-USDT-SWAP | 59800.3 | 59845.0/59156.2 | 59800.3 | — | 269.37 | 0.0035% | B/compra@59886.8 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 05:06 | ETH-USDT-SWAP | 1657.1 | 1659.0/1638.2 | 1657.1 | — | 9.3929 | -0.0006% | — | sem_zona |
| 2026-11-28 05:06 | SOL-USDT-SWAP | 71.22 | 71.46/70.71 | 71.22 | res 72.25 (ha 6 candles) | 0.47786 | 0.0095% | — | sem_zona |
| 2026-11-28 05:06 | XRP-USDT-SWAP | 0.94460 | 0.94640/0.93840 | 0.94460 | — | 0.00569 | 0.0081% | B/compra@0.95390 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-28 05:06 | DOGE-USDT-SWAP | 0.05693 | 0.05699/0.05646 | 0.05693 | — | 0.00041 | 0.0067% | B/compra@0.05764 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-28 05:06 | ARB-USDT-SWAP | 0.11289 | 0.11328/0.11219 | 0.11289 | res 0.11539 (ha 6 candles) | 0.00113 | -0.0003% | — | sem_zona |
| 2026-11-28 05:06 | WLD-USDT-SWAP | 0.24030 | 0.24210/0.23930 | 0.24030 | sup 0.24360 (ha 9 candles) | 0.00252 | -0.0125% | A/venda@0.24360 (0t/1c) | zona_mapeada_setup_A |
| 2026-11-28 05:06 | SUI-USDT-SWAP | 0.66950 | 0.67060/0.66400 | 0.66950 | res 0.67730 (ha 6 candles) | 0.00506 | -0.0006% | — | sem_zona |
| 2026-11-28 05:06 | UNI-USDT-SWAP | 4.7000 | 4.7040/4.6510 | 4.7000 | res 4.9020 (ha 6 candles) | 0.05229 | 0.0100% | — | sem_zona |
| 2026-11-28 05:06 | LINK-USDT-SWAP | 9.1780 | 9.1830/9.0710 | 9.1780 | res 9.4170 (ha 6 candles) | 0.07107 | 0.0100% | — | sem_zona |
| 2026-11-28 06:05 | BTC-USDT-SWAP | 59549.3 | 59831.7/59474.9 | 59800.3 | — | 280.05 | 0.0040% | — | invalidado_setup_B |
| 2026-11-28 06:06 | ETH-USDT-SWAP | 1651.8 | 1658.2/1649.3 | 1657.1 | — | 9.5243 | -0.0026% | B/compra@1647.1 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 06:06 | SOL-USDT-SWAP | 70.96 | 71.26/70.90 | 71.22 | res 72.25 (ha 7 candles) | 0.47357 | 0.0091% | — | sem_zona |
| 2026-11-28 06:06 | XRP-USDT-SWAP | 0.93950 | 0.94510/0.93840 | 0.94460 | — | 0.00576 | 0.0080% | B/compra@0.95390 (0t/4c) | zona_mapeada_setup_B |
| 2026-11-28 06:06 | DOGE-USDT-SWAP | 0.05681 | 0.05697/0.05662 | 0.05693 | — | 0.00040 | 0.0075% | B/compra@0.05764 (0t/4c) | zona_mapeada_setup_B |
| 2026-11-28 06:06 | ARB-USDT-SWAP | 0.11302 | 0.11317/0.11234 | 0.11289 | res 0.11539 (ha 7 candles) | 0.00110 | 0.0033% | — | sem_zona |
| 2026-11-28 06:06 | WLD-USDT-SWAP | 0.23980 | 0.24050/0.23900 | 0.24030 | sup 0.23780 (ha 3 candles) | 0.00246 | -0.0091% | A/venda@0.24360 (0t/2c) | zona_mapeada_setup_A |
| 2026-11-28 06:06 | SUI-USDT-SWAP | 0.66800 | 0.67030/0.66620 | 0.66950 | res 0.67730 (ha 7 candles) | 0.00499 | 0.0030% | — | sem_zona |
| 2026-11-28 06:06 | UNI-USDT-SWAP | 4.6950 | 4.7050/4.6720 | 4.7000 | res 4.9020 (ha 7 candles) | 0.05179 | 0.0100% | — | sem_zona |
| 2026-11-28 06:06 | LINK-USDT-SWAP | 9.1770 | 9.1860/9.1460 | 9.1780 | res 9.4170 (ha 7 candles) | 0.07007 | 0.0100% | — | sem_zona |
| 2026-11-28 07:06 | BTC-USDT-SWAP | 59564.3 | 59635.9/59489.6 | 59800.3 | — | 274.79 | 0.0047% | — | sem_zona |
| 2026-11-28 07:06 | ETH-USDT-SWAP | 1652.3 | 1652.9/1647.5 | 1657.1 | — | 9.4657 | -0.0032% | — | confirmado_calibracao_setup_B |
| 2026-11-28 07:06 | SOL-USDT-SWAP | 71.04 | 71.10/70.80 | 71.22 | res 72.25 (ha 8 candles) | 0.45357 | 0.0097% | — | sem_zona |
| 2026-11-28 07:06 | XRP-USDT-SWAP | 0.94070 | 0.94220/0.93930 | 0.94460 | — | 0.00558 | 0.0072% | B/compra@0.95390 (0t/5c) | zona_mapeada_setup_B |
| 2026-11-28 07:06 | DOGE-USDT-SWAP | 0.05674 | 0.05689/0.05668 | 0.05693 | — | 0.00039 | 0.0086% | B/compra@0.05764 (0t/5c) | zona_mapeada_setup_B |
| 2026-11-28 07:06 | ARB-USDT-SWAP | 0.11228 | 0.11309/0.11206 | 0.11289 | res 0.11539 (ha 8 candles) | 0.00111 | 0.0047% | — | sem_zona |
| 2026-11-28 07:06 | WLD-USDT-SWAP | 0.23860 | 0.24030/0.23790 | 0.24030 | sup 0.23780 (ha 4 candles) | 0.00246 | -0.0077% | A/venda@0.24360 (0t/3c) | zona_mapeada_setup_A |
| 2026-11-28 07:06 | SUI-USDT-SWAP | 0.66670 | 0.66920/0.66560 | 0.66950 | res 0.67730 (ha 8 candles) | 0.00496 | 0.0070% | — | sem_zona |
| 2026-11-28 07:06 | UNI-USDT-SWAP | 4.6860 | 4.7040/4.6670 | 4.7000 | res 4.9020 (ha 8 candles) | 0.05107 | 0.0100% | — | sem_zona |
| 2026-11-28 07:06 | LINK-USDT-SWAP | 9.1700 | 9.2010/9.1490 | 9.1780 | res 9.4170 (ha 8 candles) | 0.06907 | 0.0100% | — | sem_zona |
| 2026-11-28 08:05 | BTC-USDT-SWAP | 59226.2 | 59564.3/59017.2 | 59800.3 | — | 299.06 | 0.0062% | — | sem_zona |
| 2026-11-28 08:06 | ETH-USDT-SWAP | 1645.8 | 1653.8/1641.2 | 1657.1 | — | 9.8250 | -0.0028% | — | sem_zona |
| 2026-11-28 08:06 | SOL-USDT-SWAP | 70.71 | 71.13/70.43 | 71.22 | res 72.25 (ha 9 candles) | 0.48500 | 0.0096% | — | sem_zona |
| 2026-11-28 08:06 | XRP-USDT-SWAP | 0.93780 | 0.94190/0.93560 | 0.94460 | — | 0.00571 | 0.0065% | B/compra@0.95390 (0t/6c) | zona_mapeada_setup_B |
| 2026-11-28 08:06 | DOGE-USDT-SWAP | 0.05666 | 0.05675/0.05627 | 0.05693 | — | 0.00041 | 0.0091% | B/compra@0.05764 (0t/6c) | zona_mapeada_setup_B |
| 2026-11-28 08:06 | ARB-USDT-SWAP | 0.11171 | 0.11227/0.11131 | 0.11289 | res 0.11539 (ha 9 candles) | 0.00114 | 0.0052% | — | sem_zona |
| 2026-11-28 08:06 | WLD-USDT-SWAP | 0.23780 | 0.23850/0.23700 | 0.24030 | sup 0.23780 (ha 5 candles) | 0.00245 | -0.0065% | A/venda@0.24360 (0t/4c) | zona_mapeada_setup_A |
| 2026-11-28 08:06 | SUI-USDT-SWAP | 0.66280 | 0.66660/0.66050 | 0.66950 | res 0.67730 (ha 9 candles) | 0.00519 | 0.0100% | — | sem_zona |
| 2026-11-28 08:06 | UNI-USDT-SWAP | 4.6940 | 4.7070/4.6760 | 4.7000 | res 4.9020 (ha 9 candles) | 0.05093 | 0.0100% | — | sem_zona |
| 2026-11-28 08:06 | LINK-USDT-SWAP | 9.1540 | 9.1810/9.1350 | 9.1780 | res 9.4170 (ha 9 candles) | 0.06900 | 0.0100% | — | sem_zona |
| 2026-11-28 09:06 | BTC-USDT-SWAP | 59209.8 | 59272.5/59052.7 | 59209.8 | — | 306.93 | 0.0065% | — | sem_zona |
| 2026-11-28 09:06 | ETH-USDT-SWAP | 1647.5 | 1648.0/1639.8 | 1647.5 | — | 9.9514 | -0.0019% | — | sem_zona |
| 2026-11-28 09:06 | SOL-USDT-SWAP | 70.93 | 70.93/70.56 | 70.93 | res 72.25 (ha 10 candles) | 0.49286 | 0.0100% | — | sem_zona |
| 2026-11-28 09:06 | XRP-USDT-SWAP | 0.93940 | 0.93960/0.93530 | 0.93940 | — | 0.00574 | 0.0069% | B/compra@0.95390 (0t/7c) | zona_mapeada_setup_B |
| 2026-11-28 09:06 | DOGE-USDT-SWAP | 0.05670 | 0.05681/0.05657 | 0.05670 | — | 0.00041 | 0.0071% | B/compra@0.05764 (0t/7c) | zona_mapeada_setup_B |
| 2026-11-28 09:06 | ARB-USDT-SWAP | 0.11217 | 0.11226/0.11150 | 0.11217 | res 0.11539 (ha 10 candles) | 0.00113 | 0.0041% | — | sem_zona |
| 2026-11-28 09:06 | WLD-USDT-SWAP | 0.23840 | 0.23870/0.23690 | 0.23840 | sup 0.23780 (ha 6 candles) | 0.00250 | -0.0050% | A/venda@0.24360 (0t/5c) | zona_mapeada_setup_A |
| 2026-11-28 09:06 | SUI-USDT-SWAP | 0.66340 | 0.66430/0.66160 | 0.66340 | res 0.67730 (ha 10 candles) | 0.00519 | 0.0100% | — | sem_zona |
| 2026-11-28 09:06 | UNI-USDT-SWAP | 4.7090 | 4.7160/4.6840 | 4.7090 | res 4.9020 (ha 10 candles) | 0.05114 | 0.0100% | — | sem_zona |
| 2026-11-28 09:06 | LINK-USDT-SWAP | 9.1410 | 9.1570/9.1220 | 9.1410 | res 9.4170 (ha 10 candles) | 0.06629 | 0.0100% | — | sem_zona |
| 2026-11-28 10:06 | BTC-USDT-SWAP | 59180.4 | 59388.4/59165.7 | 59209.8 | — | 301.73 | 0.0063% | — | sem_zona |
| 2026-11-28 10:06 | ETH-USDT-SWAP | 1646.2 | 1653.7/1645.8 | 1647.5 | — | 9.6807 | -0.0014% | — | sem_zona |
| 2026-11-28 10:06 | SOL-USDT-SWAP | 70.84 | 71.16/70.76 | 70.93 | res 72.25 (ha 11 candles) | 0.48214 | 0.0086% | — | sem_zona |
| 2026-11-28 10:06 | XRP-USDT-SWAP | 0.94000 | 0.94290/0.93910 | 0.93940 | — | 0.00549 | 0.0070% | — | zona_expirada_setup_B |
| 2026-11-28 10:06 | DOGE-USDT-SWAP | 0.05657 | 0.05688/0.05652 | 0.05670 | — | 0.00040 | 0.0047% | — | zona_expirada_setup_B |
| 2026-11-28 10:06 | ARB-USDT-SWAP | 0.11248 | 0.11290/0.11214 | 0.11217 | res 0.11539 (ha 11 candles) | 0.00112 | 0.0059% | — | sem_zona |
| 2026-11-28 10:06 | WLD-USDT-SWAP | 0.23870 | 0.24000/0.23830 | 0.23840 | sup 0.23780 (ha 7 candles) | 0.00240 | -0.0090% | A/venda@0.24360 (0t/6c) | zona_mapeada_setup_A |
| 2026-11-28 10:06 | SUI-USDT-SWAP | 0.66200 | 0.66580/0.66200 | 0.66340 | res 0.67730 (ha 11 candles) | 0.00505 | 0.0100% | — | sem_zona |
| 2026-11-28 10:06 | UNI-USDT-SWAP | 4.6920 | 4.7450/4.6900 | 4.7090 | res 4.9020 (ha 11 candles) | 0.05129 | 0.0100% | — | sem_zona |
| 2026-11-28 10:06 | LINK-USDT-SWAP | 9.1560 | 9.1800/9.1370 | 9.1410 | res 9.2010 (ha 3 candles) | 0.06271 | 0.0100% | — | sem_zona |
| 2026-11-28 11:06 | BTC-USDT-SWAP | 59075.9 | 59345.7/58903.8 | 59209.8 | — | 319.26 | 0.0061% | — | sem_zona |
| 2026-11-28 11:06 | ETH-USDT-SWAP | 1640.6 | 1649.3/1633.2 | 1647.5 | — | 10.35 | -0.0002% | — | sem_zona |
| 2026-11-28 11:06 | SOL-USDT-SWAP | 70.24 | 70.95/70.04 | 70.93 | res 72.25 (ha 12 candles) | 0.51143 | 0.0072% | B/compra@69.87 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 11:06 | XRP-USDT-SWAP | 0.93430 | 0.94070/0.93230 | 0.93940 | — | 0.00576 | 0.0055% | B/venda@0.93840 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 11:06 | DOGE-USDT-SWAP | 0.05625 | 0.05665/0.05615 | 0.05670 | — | 0.00041 | 0.0032% | B/venda@0.05597 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 11:06 | ARB-USDT-SWAP | 0.11139 | 0.11252/0.11112 | 0.11217 | res 0.11539 (ha 12 candles) | 0.00114 | 0.0069% | — | sem_zona |
| 2026-11-28 11:06 | WLD-USDT-SWAP | 0.23730 | 0.23900/0.23620 | 0.23840 | sup 0.23780 (ha 8 candles) | 0.00246 | -0.0131% | A/venda@0.24360 (0t/7c) | zona_mapeada_setup_A |
| 2026-11-28 11:06 | SUI-USDT-SWAP | 0.65820 | 0.66320/0.65560 | 0.66340 | res 0.67730 (ha 12 candles) | 0.00526 | 0.0100% | — | sem_zona |
| 2026-11-28 11:06 | UNI-USDT-SWAP | 4.6580 | 4.7000/4.6300 | 4.7090 | res 4.9020 (ha 12 candles) | 0.05364 | 0.0100% | — | sem_zona |
| 2026-11-28 11:06 | LINK-USDT-SWAP | 9.1100 | 9.1670/9.0890 | 9.1410 | res 9.2010 (ha 4 candles) | 0.06400 | 0.0100% | — | sem_zona |
| 2026-11-28 12:06 | BTC-USDT-SWAP | 59287.6 | 59434.6/59064.3 | 59209.8 | — | 336.96 | 0.0053% | — | sem_zona |
| 2026-11-28 12:06 | ETH-USDT-SWAP | 1646.9 | 1652.7/1639.6 | 1647.5 | — | 10.90 | 0.0004% | — | sem_zona |
| 2026-11-28 12:06 | SOL-USDT-SWAP | 70.53 | 70.81/70.20 | 70.93 | res 72.25 (ha 13 candles) | 0.53786 | 0.0050% | B/compra@69.87 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-28 12:06 | XRP-USDT-SWAP | 0.93980 | 0.94240/0.93380 | 0.93940 | — | 0.00611 | 0.0048% | B/venda@0.93840 (1t/0c) | zona_mapeada_setup_B |
| 2026-11-28 12:06 | DOGE-USDT-SWAP | 0.05656 | 0.05675/0.05624 | 0.05670 | — | 0.00043 | 0.0036% | B/venda@0.05597 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-28 12:06 | ARB-USDT-SWAP | 0.11177 | 0.11216/0.11125 | 0.11217 | res 0.11539 (ha 13 candles) | 0.00114 | 0.0063% | — | sem_zona |
| 2026-11-28 12:06 | WLD-USDT-SWAP | 0.23770 | 0.23870/0.23710 | 0.23840 | sup 0.23780 (ha 9 candles) | 0.00241 | -0.0158% | — | zona_expirada_setup_A |
| 2026-11-28 12:06 | SUI-USDT-SWAP | 0.66190 | 0.66360/0.65750 | 0.66340 | res 0.67730 (ha 13 candles) | 0.00552 | 0.0100% | — | sem_zona |
| 2026-11-28 12:06 | UNI-USDT-SWAP | 4.6910 | 4.6970/4.6520 | 4.7090 | res 4.9020 (ha 13 candles) | 0.05407 | 0.0100% | — | sem_zona |
| 2026-11-28 12:06 | LINK-USDT-SWAP | 9.1610 | 9.1680/9.1060 | 9.1410 | res 9.2010 (ha 5 candles) | 0.06593 | 0.0100% | — | sem_zona |
| 2026-11-28 13:06 | BTC-USDT-SWAP | 59464.4 | 59549.9/59185.4 | 59464.4 | — | 334.08 | 0.0042% | — | sem_zona |
| 2026-11-28 13:06 | ETH-USDT-SWAP | 1650.1 | 1652.7/1642.4 | 1650.1 | — | 10.80 | 0.0011% | — | sem_zona |
| 2026-11-28 13:06 | SOL-USDT-SWAP | 70.64 | 70.75/70.35 | 70.64 | res 71.16 (ha 3 candles) | 0.51643 | 0.0027% | B/compra@69.87 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-28 13:06 | XRP-USDT-SWAP | 0.94150 | 0.94330/0.93750 | 0.94150 | — | 0.00604 | 0.0047% | — | invalidado_setup_B |
| 2026-11-28 13:06 | DOGE-USDT-SWAP | 0.05642 | 0.05660/0.05630 | 0.05642 | — | 0.00043 | 0.0036% | B/venda@0.05597 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-28 13:06 | ARB-USDT-SWAP | 0.11158 | 0.11208/0.11148 | 0.11158 | res 0.11539 (ha 14 candles) | 0.00110 | 0.0048% | — | sem_zona |
| 2026-11-28 13:06 | WLD-USDT-SWAP | 0.23660 | 0.23780/0.23620 | 0.23660 | sup 0.23780 (ha 10 candles) | 0.00235 | -0.0151% | A/venda@0.23780 (0t/0c) | zona_mapeada_setup_A |
| 2026-11-28 13:06 | SUI-USDT-SWAP | 0.66040 | 0.66260/0.65900 | 0.66040 | res 0.67730 (ha 14 candles) | 0.00531 | 0.0100% | — | sem_zona |
| 2026-11-28 13:06 | UNI-USDT-SWAP | 4.6840 | 4.6940/4.6620 | 4.6840 | res 4.7450 (ha 3 candles) | 0.05229 | 0.0100% | — | sem_zona |
| 2026-11-28 13:06 | LINK-USDT-SWAP | 9.1440 | 9.1640/9.1120 | 9.1440 | res 9.2010 (ha 6 candles) | 0.06550 | 0.0100% | — | sem_zona |
| 2026-11-28 14:06 | BTC-USDT-SWAP | 59562.5 | 59678.2/59360.1 | 59464.4 | — | 332.31 | 0.0045% | — | sem_zona |
| 2026-11-28 14:06 | ETH-USDT-SWAP | 1653.0 | 1656.9/1644.6 | 1650.1 | — | 10.92 | 0.0025% | — | sem_zona |
| 2026-11-28 14:06 | SOL-USDT-SWAP | 70.73 | 70.78/70.30 | 70.64 | res 71.16 (ha 4 candles) | 0.50143 | 0.0002% | B/compra@69.87 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-28 14:06 | XRP-USDT-SWAP | 0.94060 | 0.94200/0.93680 | 0.94150 | — | 0.00595 | 0.0041% | B/compra@0.94500 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 14:06 | DOGE-USDT-SWAP | 0.05642 | 0.05652/0.05616 | 0.05642 | — | 0.00042 | 0.0055% | B/venda@0.05597 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-28 14:06 | ARB-USDT-SWAP | 0.11096 | 0.11170/0.11055 | 0.11158 | res 0.11539 (ha 15 candles) | 0.00107 | 0.0072% | B/compra@0.11022 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 14:06 | WLD-USDT-SWAP | 0.23650 | 0.23700/0.23530 | 0.23660 | sup 0.23780 (ha 11 candles) | 0.00229 | -0.0202% | A/venda@0.23780 (0t/1c) | zona_mapeada_setup_A |
| 2026-11-28 14:06 | SUI-USDT-SWAP | 0.65890 | 0.66160/0.65620 | 0.66040 | res 0.67730 (ha 15 candles) | 0.00536 | 0.0100% | — | sem_zona |
| 2026-11-28 14:06 | UNI-USDT-SWAP | 4.6730 | 4.6850/4.6550 | 4.6840 | res 4.7450 (ha 4 candles) | 0.04864 | 0.0100% | — | sem_zona |
| 2026-11-28 14:06 | LINK-USDT-SWAP | 9.1270 | 9.1440/9.0960 | 9.1440 | res 9.2010 (ha 7 candles) | 0.06271 | 0.0100% | — | sem_zona |
| 2026-11-28 15:06 | BTC-USDT-SWAP | 59377.0 | 59687.5/59281.8 | 59464.4 | — | 348.66 | 0.0045% | — | sem_zona |
| 2026-11-28 15:06 | ETH-USDT-SWAP | 1644.6 | 1656.8/1641.6 | 1650.1 | — | 11.64 | 0.0038% | B/compra@1647.1 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 15:06 | SOL-USDT-SWAP | 70.25 | 70.77/70.02 | 70.64 | res 71.16 (ha 5 candles) | 0.53000 | -0.0012% | B/compra@69.87 (0t/4c) | zona_mapeada_setup_B |
| 2026-11-28 15:06 | XRP-USDT-SWAP | 0.93610 | 0.94170/0.93420 | 0.94150 | — | 0.00616 | 0.0022% | B/compra@0.94500 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-28 15:06 | DOGE-USDT-SWAP | 0.05630 | 0.05656/0.05620 | 0.05642 | — | 0.00042 | 0.0047% | B/venda@0.05597 (0t/4c) | zona_mapeada_setup_B |
| 2026-11-28 15:06 | ARB-USDT-SWAP | 0.11056 | 0.11116/0.11035 | 0.11158 | res 0.11539 (ha 16 candles) | 0.00106 | 0.0100% | B/compra@0.11022 (1t/0c) | zona_mapeada_setup_B |
| 2026-11-28 15:06 | WLD-USDT-SWAP | 0.23580 | 0.23720/0.23490 | 0.23660 | sup 0.23780 (ha 12 candles) | 0.00230 | -0.0220% | A/venda@0.23780 (0t/2c) | zona_mapeada_setup_A |
| 2026-11-28 15:06 | SUI-USDT-SWAP | 0.65670 | 0.66010/0.65500 | 0.66040 | res 0.67730 (ha 16 candles) | 0.00534 | 0.0100% | — | sem_zona |
| 2026-11-28 15:06 | UNI-USDT-SWAP | 4.6570 | 4.6920/4.6430 | 4.6840 | res 4.7450 (ha 5 candles) | 0.04864 | 0.0100% | B/compra@4.6280 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 15:06 | LINK-USDT-SWAP | 9.1180 | 9.1490/9.1060 | 9.1440 | res 9.2010 (ha 8 candles) | 0.05800 | 0.0100% | — | sem_zona |
| 2026-11-28 16:06 | BTC-USDT-SWAP | 59453.8 | 59487.0/59324.8 | 59464.4 | — | 349.15 | 0.0051% | — | sem_zona |
| 2026-11-28 16:06 | ETH-USDT-SWAP | 1648.0 | 1649.1/1642.3 | 1650.1 | — | 11.64 | 0.0053% | — | confirmado_calibracao_setup_B |
| 2026-11-28 16:06 | SOL-USDT-SWAP | 70.45 | 70.58/70.18 | 70.64 | res 71.16 (ha 6 candles) | 0.53357 | -0.0011% | B/compra@69.87 (0t/5c) | zona_mapeada_setup_B |
| 2026-11-28 16:06 | XRP-USDT-SWAP | 0.93800 | 0.93980/0.93470 | 0.94150 | — | 0.00607 | 0.0019% | B/compra@0.94500 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-28 16:06 | DOGE-USDT-SWAP | 0.05638 | 0.05649/0.05618 | 0.05642 | — | 0.00040 | 0.0042% | B/venda@0.05597 (0t/5c) | zona_mapeada_setup_B |
| 2026-11-28 16:06 | ARB-USDT-SWAP | 0.11078 | 0.11126/0.11033 | 0.11158 | res 0.11539 (ha 17 candles) | 0.00104 | 0.0100% | B/compra@0.11022 (2t/0c) | zona_mapeada_setup_B |
| 2026-11-28 16:06 | WLD-USDT-SWAP | 0.23670 | 0.23750/0.23520 | 0.23660 | sup 0.23780 (ha 13 candles) | 0.00230 | -0.0260% | A/venda@0.23780 (1t/0c) | zona_mapeada_setup_A |
| 2026-11-28 16:06 | SUI-USDT-SWAP | 0.65650 | 0.65870/0.65460 | 0.66040 | res 0.67730 (ha 17 candles) | 0.00523 | 0.0100% | — | sem_zona |
| 2026-11-28 16:06 | UNI-USDT-SWAP | 4.6600 | 4.6720/4.6390 | 4.6840 | res 4.7450 (ha 6 candles) | 0.04686 | 0.0086% | — | confirmado_calibracao_setup_B |
| 2026-11-28 16:06 | LINK-USDT-SWAP | 9.0790 | 9.1200/9.0690 | 9.1440 | res 9.2010 (ha 9 candles) | 0.05771 | 0.0082% | — | sem_zona |
| 2026-11-28 17:05 | BTC-USDT-SWAP | 59318.9 | 59483.5/59203.4 | 59318.9 | — | 341.59 | 0.0059% | — | sem_zona |
| 2026-11-28 17:06 | ETH-USDT-SWAP | 1646.4 | 1649.3/1642.5 | 1646.4 | — | 10.93 | 0.0061% | — | sem_zona |
| 2026-11-28 17:06 | SOL-USDT-SWAP | 70.52 | 70.55/70.29 | 70.52 | res 71.16 (ha 7 candles) | 0.50571 | -0.0003% | B/compra@69.87 (0t/6c) | zona_mapeada_setup_B |
| 2026-11-28 17:06 | XRP-USDT-SWAP | 0.93760 | 0.93920/0.93590 | 0.93760 | — | 0.00571 | 0.0031% | B/compra@0.94500 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-28 17:06 | DOGE-USDT-SWAP | 0.05634 | 0.05650/0.05622 | 0.05634 | — | 0.00036 | 0.0040% | B/venda@0.05597 (0t/6c) | zona_mapeada_setup_B |
| 2026-11-28 17:06 | ARB-USDT-SWAP | 0.11083 | 0.11105/0.11056 | 0.11083 | res 0.11539 (ha 18 candles) | 0.00095 | 0.0100% | B/compra@0.11022 (2t/1c) | zona_mapeada_setup_B |
| 2026-11-28 17:06 | WLD-USDT-SWAP | 0.23690 | 0.23740/0.23610 | 0.23690 | sup 0.23780 (ha 14 candles) | 0.00201 | -0.0251% | A/venda@0.23780 (2t/0c) | zona_mapeada_setup_A |
| 2026-11-28 17:06 | SUI-USDT-SWAP | 0.65490 | 0.65780/0.65280 | 0.65490 | res 0.67730 (ha 18 candles) | 0.00495 | 0.0100% | — | sem_zona |
| 2026-11-28 17:06 | UNI-USDT-SWAP | 4.6610 | 4.6720/4.6460 | 4.6610 | res 4.7450 (ha 7 candles) | 0.04164 | 0.0068% | — | sem_zona |
| 2026-11-28 17:06 | LINK-USDT-SWAP | 9.0330 | 9.0860/9.0050 | 9.0330 | res 9.2010 (ha 10 candles) | 0.05650 | 0.0061% | B/compra@9.0340 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 18:06 | BTC-USDT-SWAP | 59289.0 | 59363.9/59212.0 | 59318.9 | — | 334.01 | 0.0074% | — | sem_zona |
| 2026-11-28 18:06 | ETH-USDT-SWAP | 1645.9 | 1648.0/1642.6 | 1646.4 | — | 10.68 | 0.0070% | — | sem_zona |
| 2026-11-28 18:06 | SOL-USDT-SWAP | 70.45 | 70.61/70.36 | 70.52 | res 71.16 (ha 8 candles) | 0.49571 | 0.0022% | B/compra@69.87 (0t/7c) | zona_mapeada_setup_B |
| 2026-11-28 18:06 | XRP-USDT-SWAP | 0.93710 | 0.93930/0.93520 | 0.93760 | — | 0.00571 | 0.0043% | B/compra@0.94500 (0t/4c) | zona_mapeada_setup_B |
| 2026-11-28 18:06 | DOGE-USDT-SWAP | 0.05649 | 0.05650/0.05629 | 0.05634 | — | 0.00036 | 0.0035% | B/venda@0.05597 (0t/7c) | zona_mapeada_setup_B |
| 2026-11-28 18:06 | ARB-USDT-SWAP | 0.11042 | 0.11094/0.11027 | 0.11083 | res 0.11539 (ha 19 candles) | 0.00089 | 0.0100% | — | zona_expirada_setup_B |
| 2026-11-28 18:06 | WLD-USDT-SWAP | 0.23720 | 0.23740/0.23630 | 0.23690 | sup 0.23490 (ha 3 candles) | 0.00189 | -0.0247% | — | zona_expirada_setup_A |
| 2026-11-28 18:06 | SUI-USDT-SWAP | 0.65340 | 0.65610/0.65180 | 0.65490 | res 0.67730 (ha 19 candles) | 0.00487 | 0.0100% | — | sem_zona |
| 2026-11-28 18:06 | UNI-USDT-SWAP | 4.6630 | 4.6690/4.6480 | 4.6610 | res 4.7450 (ha 8 candles) | 0.03907 | 0.0034% | — | sem_zona |
| 2026-11-28 18:06 | LINK-USDT-SWAP | 9.0390 | 9.0690/9.0190 | 9.0330 | res 9.2010 (ha 11 candles) | 0.05664 | 0.0039% | B/compra@9.0340 (1t/0c) | zona_mapeada_setup_B |
| 2026-11-28 19:05 | BTC-USDT-SWAP | 59270.2 | 59312.0/59125.4 | 59318.9 | — | 298.14 | 0.0079% | — | sem_zona |
| 2026-11-28 19:06 | ETH-USDT-SWAP | 1643.3 | 1646.2/1636.9 | 1646.4 | — | 9.8629 | 0.0067% | — | sem_zona |
| 2026-11-28 19:06 | SOL-USDT-SWAP | 70.27 | 70.45/70.03 | 70.52 | res 71.16 (ha 9 candles) | 0.47214 | 0.0048% | — | zona_expirada_setup_B |
| 2026-11-28 19:06 | XRP-USDT-SWAP | 0.93740 | 0.93740/0.93260 | 0.93760 | — | 0.00549 | 0.0041% | B/compra@0.94500 (0t/5c) | zona_mapeada_setup_B |
| 2026-11-28 19:06 | DOGE-USDT-SWAP | 0.05648 | 0.05650/0.05621 | 0.05634 | — | 0.00034 | 0.0033% | — | zona_expirada_setup_B |
| 2026-11-28 19:06 | ARB-USDT-SWAP | 0.11037 | 0.11047/0.10973 | 0.11083 | res 0.11539 (ha 20 candles) | 0.00086 | 0.0100% | B/compra@0.10986 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 19:06 | WLD-USDT-SWAP | 0.23810 | 0.23810/0.23590 | 0.23690 | sup 0.23490 (ha 4 candles) | 0.00185 | -0.0237% | — | sem_zona |
| 2026-11-28 19:06 | SUI-USDT-SWAP | 0.65280 | 0.65390/0.64840 | 0.65490 | res 0.67730 (ha 20 candles) | 0.00479 | 0.0097% | B/compra@0.64930 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 19:06 | UNI-USDT-SWAP | 4.6650 | 4.6670/4.6310 | 4.6610 | res 4.7450 (ha 9 candles) | 0.03786 | 0.0031% | — | sem_zona |
| 2026-11-28 19:06 | LINK-USDT-SWAP | 9.0410 | 9.0450/8.9910 | 9.0330 | res 9.2010 (ha 12 candles) | 0.05250 | 0.0039% | — | descartado_rr_baixo_setup_B |
| 2026-11-28 20:06 | BTC-USDT-SWAP | 59389.7 | 59419.4/59225.0 | 59318.9 | — | 286.54 | 0.0069% | — | sem_zona |
| 2026-11-28 20:06 | ETH-USDT-SWAP | 1646.6 | 1648.8/1640.6 | 1646.4 | — | 9.8114 | 0.0057% | — | sem_zona |
| 2026-11-28 20:06 | SOL-USDT-SWAP | 70.57 | 70.63/70.19 | 70.52 | res 71.16 (ha 10 candles) | 0.47786 | 0.0068% | — | sem_zona |
| 2026-11-28 20:06 | XRP-USDT-SWAP | 0.93980 | 0.94340/0.93730 | 0.93760 | — | 0.00544 | 0.0030% | B/compra@0.94500 (0t/6c) | zona_mapeada_setup_B |
| 2026-11-28 20:06 | DOGE-USDT-SWAP | 0.05676 | 0.05686/0.05649 | 0.05634 | — | 0.00034 | 0.0019% | — | sem_zona |
| 2026-11-28 20:06 | ARB-USDT-SWAP | 0.11084 | 0.11122/0.11038 | 0.11083 | res 0.11539 (ha 21 candles) | 0.00086 | 0.0081% | B/compra@0.10986 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-28 20:06 | WLD-USDT-SWAP | 0.24000 | 0.24080/0.23770 | 0.23690 | sup 0.23490 (ha 5 candles) | 0.00196 | -0.0220% | B/venda@0.24120 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 20:06 | SUI-USDT-SWAP | 0.65330 | 0.65540/0.65080 | 0.65490 | res 0.67730 (ha 21 candles) | 0.00483 | 0.0097% | B/compra@0.64930 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-28 20:06 | UNI-USDT-SWAP | 4.6670 | 4.6870/4.6480 | 4.6610 | res 4.7450 (ha 10 candles) | 0.03829 | 0.0025% | — | sem_zona |
| 2026-11-28 20:06 | LINK-USDT-SWAP | 9.0520 | 9.0690/9.0230 | 9.0330 | res 9.2010 (ha 13 candles) | 0.05293 | 0.0023% | — | sem_zona |
| 2026-11-28 21:06 | BTC-USDT-SWAP | 59344.1 | 59432.1/59314.1 | 59344.1 | — | 284.52 | 0.0053% | — | sem_zona |
| 2026-11-28 21:06 | ETH-USDT-SWAP | 1646.7 | 1649.2/1645.2 | 1646.7 | — | 9.7221 | 0.0054% | — | sem_zona |
| 2026-11-28 21:06 | SOL-USDT-SWAP | 70.49 | 70.71/70.41 | 70.49 | res 71.16 (ha 11 candles) | 0.47786 | 0.0071% | — | sem_zona |
| 2026-11-28 21:06 | XRP-USDT-SWAP | 0.93940 | 0.94030/0.93790 | 0.93940 | — | 0.00541 | 0.0024% | B/compra@0.94500 (0t/7c) | zona_mapeada_setup_B |
| 2026-11-28 21:06 | DOGE-USDT-SWAP | 0.05673 | 0.05684/0.05667 | 0.05673 | — | 0.00034 | 0.0019% | — | sem_zona |
| 2026-11-28 21:06 | ARB-USDT-SWAP | 0.11138 | 0.11166/0.11075 | 0.11138 | res 0.11539 (ha 22 candles) | 0.00085 | 0.0056% | B/compra@0.10986 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-28 21:06 | WLD-USDT-SWAP | 0.24000 | 0.24060/0.23900 | 0.24000 | sup 0.23490 (ha 6 candles) | 0.00191 | -0.0232% | B/venda@0.24120 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-28 21:06 | SUI-USDT-SWAP | 0.65520 | 0.65530/0.65220 | 0.65520 | res 0.67730 (ha 22 candles) | 0.00479 | 0.0100% | B/compra@0.64930 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-28 21:06 | UNI-USDT-SWAP | 4.6840 | 4.6860/4.6590 | 4.6840 | res 4.7450 (ha 11 candles) | 0.03757 | 0.0032% | — | sem_zona |
| 2026-11-28 21:06 | LINK-USDT-SWAP | 9.0400 | 9.0670/9.0320 | 9.0400 | res 9.2010 (ha 14 candles) | 0.05171 | 0.0011% | B/compra@9.0030 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 22:06 | BTC-USDT-SWAP | 59207.9 | 59344.2/59145.7 | 59344.1 | — | 259.62 | 0.0046% | — | sem_zona |
| 2026-11-28 22:06 | ETH-USDT-SWAP | 1641.6 | 1646.7/1638.5 | 1646.7 | — | 9.4057 | 0.0058% | — | sem_zona |
| 2026-11-28 22:06 | SOL-USDT-SWAP | 70.23 | 70.49/70.08 | 70.49 | res 71.16 (ha 12 candles) | 0.45714 | 0.0077% | — | sem_zona |
| 2026-11-28 22:06 | XRP-USDT-SWAP | 0.93750 | 0.94040/0.93530 | 0.93940 | — | 0.00532 | 0.0027% | — | zona_expirada_setup_B |
| 2026-11-28 22:06 | DOGE-USDT-SWAP | 0.05635 | 0.05674/0.05626 | 0.05673 | — | 0.00034 | 0.0018% | — | sem_zona |
| 2026-11-28 22:06 | ARB-USDT-SWAP | 0.11139 | 0.11153/0.11079 | 0.11138 | res 0.11539 (ha 23 candles) | 0.00084 | 0.0046% | B/compra@0.10986 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-28 22:06 | WLD-USDT-SWAP | 0.23920 | 0.24050/0.23830 | 0.24000 | sup 0.23490 (ha 7 candles) | 0.00195 | -0.0279% | B/venda@0.24120 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-28 22:06 | SUI-USDT-SWAP | 0.65410 | 0.65530/0.65200 | 0.65520 | res 0.67730 (ha 23 candles) | 0.00459 | 0.0100% | B/compra@0.64930 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-28 22:06 | UNI-USDT-SWAP | 4.6710 | 4.6870/4.6590 | 4.6840 | res 4.7450 (ha 12 candles) | 0.03736 | 0.0025% | — | sem_zona |
| 2026-11-28 22:06 | LINK-USDT-SWAP | 9.0070 | 9.0410/8.9860 | 9.0400 | res 9.2010 (ha 15 candles) | 0.05236 | -0.0002% | B/compra@9.0030 (1t/0c) | zona_mapeada_setup_B |
| 2026-11-28 23:06 | BTC-USDT-SWAP | 59211.7 | 59253.0/59102.7 | 59344.1 | — | 254.66 | 0.0044% | — | sem_zona |
| 2026-11-28 23:06 | ETH-USDT-SWAP | 1641.6 | 1642.7/1637.1 | 1646.7 | — | 9.2257 | 0.0067% | — | sem_zona |
| 2026-11-28 23:06 | SOL-USDT-SWAP | 70.43 | 70.46/70.12 | 70.49 | res 71.16 (ha 13 candles) | 0.45500 | 0.0079% | — | sem_zona |
| 2026-11-28 23:06 | XRP-USDT-SWAP | 0.93780 | 0.93820/0.93530 | 0.93940 | — | 0.00522 | 0.0041% | B/venda@0.93840 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-28 23:06 | DOGE-USDT-SWAP | 0.05646 | 0.05651/0.05630 | 0.05673 | — | 0.00034 | 0.0041% | — | sem_zona |
| 2026-11-28 23:06 | ARB-USDT-SWAP | 0.11157 | 0.11169/0.11086 | 0.11138 | res 0.11539 (ha 24 candles) | 0.00084 | 0.0059% | B/compra@0.10986 (0t/4c) | zona_mapeada_setup_B |
| 2026-11-28 23:06 | WLD-USDT-SWAP | 0.23850 | 0.23940/0.23780 | 0.24000 | sup 0.23490 (ha 8 candles) | 0.00194 | -0.0306% | B/venda@0.24120 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-28 23:06 | SUI-USDT-SWAP | 0.65350 | 0.65440/0.65100 | 0.65520 | res 0.67730 (ha 24 candles) | 0.00464 | 0.0100% | B/compra@0.64930 (0t/4c) | zona_mapeada_setup_B |
| 2026-11-28 23:06 | UNI-USDT-SWAP | 4.6910 | 4.6930/4.6600 | 4.6840 | res 4.7450 (ha 13 candles) | 0.03743 | 0.0044% | — | sem_zona |
| 2026-11-28 23:06 | LINK-USDT-SWAP | 9.0330 | 9.0390/8.9910 | 9.0400 | res 9.2010 (ha 16 candles) | 0.05329 | 0.0012% | — | confirmado_calibracao_setup_B |
| 2026-11-29 00:06 | BTC-USDT-SWAP | 59316.2 | 59375.7/59198.7 | 59344.1 | — | 251.39 | 0.0030% | — | sem_zona |
| 2026-11-29 00:06 | ETH-USDT-SWAP | 1645.1 | 1647.3/1640.6 | 1646.7 | — | 9.1443 | 0.0061% | B/compra@1647.1 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 00:06 | SOL-USDT-SWAP | 70.43 | 70.68/70.25 | 70.49 | res 70.71 (ha 3 candles) | 0.45714 | 0.0055% | — | sem_zona |
| 2026-11-29 00:06 | XRP-USDT-SWAP | 0.93720 | 0.94080/0.93580 | 0.93940 | — | 0.00531 | 0.0036% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 00:06 | DOGE-USDT-SWAP | 0.05643 | 0.05667/0.05634 | 0.05673 | — | 0.00033 | 0.0043% | — | sem_zona |
| 2026-11-29 00:06 | ARB-USDT-SWAP | 0.11075 | 0.11199/0.11061 | 0.11138 | res 0.11539 (ha 25 candles) | 0.00089 | 0.0052% | B/compra@0.10986 (0t/5c) | zona_mapeada_setup_B |
| 2026-11-29 00:06 | WLD-USDT-SWAP | 0.23810 | 0.23980/0.23780 | 0.24000 | sup 0.23490 (ha 9 candles) | 0.00196 | -0.0337% | B/venda@0.24120 (0t/4c) | zona_mapeada_setup_B |
| 2026-11-29 00:06 | SUI-USDT-SWAP | 0.65030 | 0.65570/0.65030 | 0.65520 | res 0.67730 (ha 25 candles) | 0.00475 | 0.0098% | B/compra@0.64930 (1t/0c) | zona_mapeada_setup_B |
| 2026-11-29 00:06 | UNI-USDT-SWAP | 4.6900 | 4.7090/4.6680 | 4.6840 | res 4.7450 (ha 14 candles) | 0.03643 | 0.0051% | — | sem_zona |
| 2026-11-29 00:06 | LINK-USDT-SWAP | 9.0530 | 9.0730/9.0190 | 9.0400 | res 9.2010 (ha 17 candles) | 0.05407 | -0.0017% | B/compra@9.0340 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 01:06 | BTC-USDT-SWAP | 59262.1 | 59401.5/59215.6 | 59262.1 | res 59432.1 (ha 4 candles) | 233.11 | 0.0019% | — | sem_zona |
| 2026-11-29 01:06 | ETH-USDT-SWAP | 1642.8 | 1647.9/1641.1 | 1642.8 | res 1649.2 (ha 4 candles) | 8.4793 | 0.0055% | — | invalidado_setup_B |
| 2026-11-29 01:06 | SOL-USDT-SWAP | 70.31 | 70.70/70.28 | 70.31 | res 70.71 (ha 4 candles) | 0.42214 | 0.0017% | — | sem_zona |
| 2026-11-29 01:06 | XRP-USDT-SWAP | 0.93470 | 0.93870/0.93400 | 0.93470 | res 0.94340 (ha 5 candles) | 0.00504 | 0.0038% | B/compra@0.93310 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 01:06 | DOGE-USDT-SWAP | 0.05630 | 0.05656/0.05618 | 0.05630 | sup 0.05615 (ha 14 candles) | 0.00033 | 0.0053% | — | sem_zona |
| 2026-11-29 01:06 | ARB-USDT-SWAP | 0.11135 | 0.11170/0.11072 | 0.11135 | res 0.11539 (ha 26 candles) | 0.00086 | 0.0084% | B/compra@0.10986 (0t/6c) | zona_mapeada_setup_B |
| 2026-11-29 01:06 | WLD-USDT-SWAP | 0.23910 | 0.23990/0.23790 | 0.23910 | sup 0.23490 (ha 10 candles) | 0.00190 | -0.0356% | B/venda@0.24120 (0t/5c) | zona_mapeada_setup_B |
| 2026-11-29 01:06 | SUI-USDT-SWAP | 0.65030 | 0.65250/0.64920 | 0.65030 | res 0.67730 (ha 26 candles) | 0.00444 | 0.0100% | B/compra@0.64930 (2t/0c) | zona_mapeada_setup_B |
| 2026-11-29 01:06 | UNI-USDT-SWAP | 4.6640 | 4.7090/4.6580 | 4.6640 | res 4.7450 (ha 15 candles) | 0.03507 | 0.0056% | — | sem_zona |
| 2026-11-29 01:06 | LINK-USDT-SWAP | 9.1280 | 9.1290/9.0520 | 9.1280 | res 9.2010 (ha 18 candles) | 0.05400 | -0.0057% | B/compra@9.0340 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-29 02:06 | BTC-USDT-SWAP | 59295.9 | 59328.1/59232.0 | 59262.1 | res 59432.1 (ha 5 candles) | 213.52 | 0.0013% | — | sem_zona |
| 2026-11-29 02:06 | ETH-USDT-SWAP | 1642.5 | 1644.8/1640.8 | 1642.8 | res 1649.2 (ha 5 candles) | 7.8293 | 0.0053% | — | sem_zona |
| 2026-11-29 02:06 | SOL-USDT-SWAP | 70.33 | 70.40/70.19 | 70.31 | res 70.71 (ha 5 candles) | 0.39357 | -0.0016% | — | sem_zona |
| 2026-11-29 02:06 | XRP-USDT-SWAP | 0.93290 | 0.93520/0.93160 | 0.93470 | res 0.94340 (ha 6 candles) | 0.00469 | 0.0040% | B/compra@0.93310 (1t/0c) | zona_mapeada_setup_B |
| 2026-11-29 02:06 | DOGE-USDT-SWAP | 0.05627 | 0.05638/0.05622 | 0.05630 | sup 0.05615 (ha 15 candles) | 0.00030 | 0.0059% | — | sem_zona |
| 2026-11-29 02:06 | ARB-USDT-SWAP | 0.11096 | 0.11153/0.11072 | 0.11135 | res 0.11539 (ha 27 candles) | 0.00085 | 0.0100% | B/compra@0.10986 (0t/7c) | zona_mapeada_setup_B |
| 2026-11-29 02:06 | WLD-USDT-SWAP | 0.24020 | 0.24030/0.23900 | 0.23910 | sup 0.23490 (ha 11 candles) | 0.00188 | -0.0364% | B/venda@0.24120 (0t/6c) | zona_mapeada_setup_B |
| 2026-11-29 02:06 | SUI-USDT-SWAP | 0.65070 | 0.65120/0.64870 | 0.65030 | res 0.67730 (ha 27 candles) | 0.00419 | 0.0100% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 02:06 | UNI-USDT-SWAP | 4.6470 | 4.6680/4.6460 | 4.6640 | res 4.7450 (ha 16 candles) | 0.03343 | 0.0076% | B/compra@4.6280 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 02:06 | LINK-USDT-SWAP | 9.1300 | 9.1720/9.1040 | 9.1280 | res 9.2010 (ha 19 candles) | 0.05443 | -0.0067% | B/compra@9.0340 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-29 03:06 | BTC-USDT-SWAP | 59544.7 | 59598.4/59279.1 | 59262.1 | res 59432.1 (ha 6 candles) | 210.29 | 0.0008% | A/compra@59432.1 (0t/0c) | zona_mapeada_setup_A |
| 2026-11-29 03:06 | ETH-USDT-SWAP | 1651.2 | 1653.5/1642.2 | 1642.8 | res 1649.2 (ha 6 candles) | 7.8957 | 0.0050% | A/compra@1649.2 (0t/0c) | zona_mapeada_setup_A |
| 2026-11-29 03:06 | SOL-USDT-SWAP | 70.86 | 70.95/70.30 | 70.31 | res 70.71 (ha 6 candles) | 0.41143 | -0.0040% | A/compra@70.71 (0t/0c) | zona_mapeada_setup_A |
| 2026-11-29 03:06 | XRP-USDT-SWAP | 0.93530 | 0.93620/0.93090 | 0.93470 | res 0.94080 (ha 3 candles) | 0.00465 | 0.0031% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 03:06 | DOGE-USDT-SWAP | 0.05663 | 0.05667/0.05625 | 0.05630 | sup 0.05615 (ha 16 candles) | 0.00031 | 0.0048% | — | sem_zona |
| 2026-11-29 03:06 | ARB-USDT-SWAP | 0.11143 | 0.11172/0.11078 | 0.11135 | res 0.11199 (ha 3 candles) | 0.00087 | 0.0100% | — | zona_expirada_setup_B |
| 2026-11-29 03:06 | WLD-USDT-SWAP | 0.24140 | 0.24210/0.23940 | 0.23910 | sup 0.23780 (ha 3 candles) | 0.00196 | -0.0363% | B/venda@0.24120 (1t/0c) | zona_mapeada_setup_B |
| 2026-11-29 03:06 | SUI-USDT-SWAP | 0.65410 | 0.65620/0.65030 | 0.65030 | res 0.67730 (ha 28 candles) | 0.00435 | 0.0085% | — | sem_zona |
| 2026-11-29 03:06 | UNI-USDT-SWAP | 4.6840 | 4.6920/4.6390 | 4.6640 | res 4.7090 (ha 3 candles) | 0.03493 | 0.0089% | B/compra@4.6280 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-29 03:06 | LINK-USDT-SWAP | 9.2800 | 9.2830/9.1230 | 9.1280 | res 9.2010 (ha 20 candles) | 0.06214 | -0.0062% | B/compra@9.0340 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-29 04:06 | BTC-USDT-SWAP | 59440.0 | 59590.0/59422.4 | 59262.1 | res 59432.1 (ha 7 candles) | 199.54 | 0.0007% | A/compra@59432.1 (1t/0c) | zona_mapeada_setup_A |
| 2026-11-29 04:06 | ETH-USDT-SWAP | 1649.3 | 1652.6/1648.7 | 1642.8 | res 1649.2 (ha 7 candles) | 7.2986 | 0.0049% | A/compra@1649.2 (1t/0c) | zona_mapeada_setup_A |
| 2026-11-29 04:06 | SOL-USDT-SWAP | 70.72 | 70.99/70.69 | 70.31 | res 70.71 (ha 7 candles) | 0.39857 | -0.0058% | A/compra@70.71 (1t/0c) | zona_mapeada_setup_A |
| 2026-11-29 04:06 | XRP-USDT-SWAP | 0.93240 | 0.93610/0.93230 | 0.93470 | res 0.94080 (ha 4 candles) | 0.00455 | 0.0014% | — | sem_zona |
| 2026-11-29 04:06 | DOGE-USDT-SWAP | 0.05649 | 0.05674/0.05643 | 0.05630 | sup 0.05618 (ha 3 candles) | 0.00031 | 0.0024% | — | sem_zona |
| 2026-11-29 04:06 | ARB-USDT-SWAP | 0.11137 | 0.11201/0.11113 | 0.11135 | res 0.11199 (ha 4 candles) | 0.00085 | 0.0082% | — | sem_zona |
| 2026-11-29 04:06 | WLD-USDT-SWAP | 0.24060 | 0.24290/0.24050 | 0.23910 | sup 0.23780 (ha 4 candles) | 0.00201 | -0.0369% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 04:06 | SUI-USDT-SWAP | 0.65210 | 0.65620/0.65180 | 0.65030 | res 0.67730 (ha 29 candles) | 0.00428 | 0.0072% | — | sem_zona |
| 2026-11-29 04:06 | UNI-USDT-SWAP | 4.6700 | 4.6950/4.6580 | 4.6640 | res 4.7090 (ha 3 candles) | 0.03543 | 0.0073% | B/compra@4.6280 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-29 04:06 | LINK-USDT-SWAP | 9.2370 | 9.3110/9.2110 | 9.1280 | res 9.2010 (ha 21 candles) | 0.06586 | -0.0059% | B/compra@9.0340 (0t/4c) | zona_mapeada_setup_B |
| 2026-11-29 05:06 | BTC-USDT-SWAP | 59350.2 | 59630.5/59302.7 | 59350.2 | res 59432.1 (ha 8 candles) | 193.98 | 0.0008% | — | invalidado_setup_A |
| 2026-11-29 05:06 | ETH-USDT-SWAP | 1648.0 | 1655.5/1646.1 | 1648.0 | res 1649.2 (ha 8 candles) | 6.8871 | 0.0049% | A/compra@1649.2 (2t/0c) | zona_mapeada_setup_A |
| 2026-11-29 05:06 | SOL-USDT-SWAP | 70.68 | 71.20/70.56 | 70.68 | — | 0.39071 | -0.0061% | A/compra@70.71 (2t/0c) | zona_mapeada_setup_A |
| 2026-11-29 05:06 | XRP-USDT-SWAP | 0.93100 | 0.93520/0.92970 | 0.93100 | res 0.94080 (ha 5 candles) | 0.00441 | -0.0012% | B/compra@0.93060 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 05:06 | DOGE-USDT-SWAP | 0.05646 | 0.05678/0.05634 | 0.05646 | sup 0.05618 (ha 4 candles) | 0.00031 | 0.0003% | — | sem_zona |
| 2026-11-29 05:06 | ARB-USDT-SWAP | 0.11110 | 0.11146/0.11088 | 0.11110 | res 0.11199 (ha 5 candles) | 0.00084 | 0.0064% | — | sem_zona |
| 2026-11-29 05:06 | WLD-USDT-SWAP | 0.23910 | 0.24070/0.23870 | 0.23910 | sup 0.23780 (ha 5 candles) | 0.00199 | -0.0360% | — | sem_zona |
| 2026-11-29 05:06 | SUI-USDT-SWAP | 0.65080 | 0.65540/0.65010 | 0.65080 | res 0.67730 (ha 30 candles) | 0.00429 | 0.0072% | B/compra@0.65310 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 05:06 | UNI-USDT-SWAP | 4.6630 | 4.6900/4.6560 | 4.6630 | res 4.7090 (ha 4 candles) | 0.03436 | 0.0039% | B/compra@4.6280 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-29 05:06 | LINK-USDT-SWAP | 9.2560 | 9.3020/9.2090 | 9.2560 | res 9.2010 (ha 22 candles) | 0.06943 | -0.0038% | B/compra@9.0340 (0t/5c) | zona_mapeada_setup_B |
| 2026-11-29 06:06 | BTC-USDT-SWAP | 58690.9 | 59350.1/58350.6 | 59350.2 | res 59432.1 (ha 9 candles) | 253.79 | -0.0001% | B/compra@58729.6 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 06:06 | ETH-USDT-SWAP | 1624.9 | 1648.0/1609.0 | 1648.0 | res 1649.2 (ha 9 candles) | 9.1886 | 0.0026% | — | invalidado_setup_A |
| 2026-11-29 06:06 | SOL-USDT-SWAP | 69.75 | 70.86/69.26 | 70.68 | — | 0.47643 | -0.0049% | — | invalidado_setup_A |
| 2026-11-29 06:06 | XRP-USDT-SWAP | 0.92040 | 0.93100/0.91430 | 0.93100 | res 0.94080 (ha 6 candles) | 0.00524 | -0.0019% | — | invalidado_setup_B |
| 2026-11-29 06:06 | DOGE-USDT-SWAP | 0.05591 | 0.05649/0.05528 | 0.05646 | sup 0.05618 (ha 5 candles) | 0.00038 | -0.0018% | A/venda@0.05618 (0t/0c) | zona_mapeada_setup_A |
| 2026-11-29 06:06 | ARB-USDT-SWAP | 0.11001 | 0.11111/0.10826 | 0.11110 | res 0.11199 (ha 6 candles) | 0.00097 | 0.0050% | B/compra@0.11022 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 06:06 | WLD-USDT-SWAP | 0.23660 | 0.23960/0.23330 | 0.23910 | sup 0.23780 (ha 6 candles) | 0.00227 | -0.0381% | A/venda@0.23780 (0t/0c) | zona_mapeada_setup_A |
| 2026-11-29 06:06 | SUI-USDT-SWAP | 0.64410 | 0.65140/0.63670 | 0.65080 | res 0.65620 (ha 3 candles) | 0.00505 | 0.0064% | B/compra@0.65310 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-29 06:06 | UNI-USDT-SWAP | 4.5930 | 4.6650/4.5380 | 4.6630 | res 4.7090 (ha 5 candles) | 0.04107 | 0.0042% | — | invalidado_setup_B |
| 2026-11-29 06:06 | LINK-USDT-SWAP | 9.1810 | 9.2760/9.0860 | 9.2560 | res 9.2010 (ha 23 candles) | 0.07936 | -0.0005% | B/compra@9.0340 (0t/6c) | zona_mapeada_setup_B |
| 2026-11-29 07:06 | BTC-USDT-SWAP | 58613.6 | 58877.0/58412.3 | 59350.2 | res 59432.1 (ha 10 candles) | 266.98 | -0.0012% | — | invalidado_setup_B |
| 2026-11-29 07:06 | ETH-USDT-SWAP | 1620.7 | 1629.0/1615.0 | 1648.0 | res 1649.2 (ha 10 candles) | 9.7050 | -0.0002% | — | sem_zona |
| 2026-11-29 07:06 | SOL-USDT-SWAP | 69.57 | 70.03/69.33 | 70.68 | — | 0.50786 | -0.0048% | B/compra@69.74 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 07:06 | XRP-USDT-SWAP | 0.91960 | 0.92210/0.91720 | 0.93100 | res 0.94080 (ha 7 candles) | 0.00535 | -0.0028% | — | sem_zona |
| 2026-11-29 07:06 | DOGE-USDT-SWAP | 0.05576 | 0.05598/0.05555 | 0.05646 | sup 0.05618 (ha 6 candles) | 0.00039 | -0.0030% | A/venda@0.05618 (0t/1c) | zona_mapeada_setup_A |
| 2026-11-29 07:06 | ARB-USDT-SWAP | 0.10991 | 0.11045/0.10959 | 0.11110 | res 0.11201 (ha 3 candles) | 0.00100 | 0.0054% | — | invalidado_setup_B |
| 2026-11-29 07:06 | WLD-USDT-SWAP | 0.23520 | 0.23710/0.23440 | 0.23910 | sup 0.23780 (ha 7 candles) | 0.00237 | -0.0380% | A/venda@0.23780 (0t/1c) | zona_mapeada_setup_A |
| 2026-11-29 07:06 | SUI-USDT-SWAP | 0.64230 | 0.64600/0.64030 | 0.65080 | res 0.65620 (ha 3 candles) | 0.00510 | 0.0073% | B/compra@0.65310 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-29 07:06 | UNI-USDT-SWAP | 4.5650 | 4.6070/4.5560 | 4.6630 | res 4.7090 (ha 6 candles) | 0.04286 | 0.0056% | B/compra@4.5360 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 07:06 | LINK-USDT-SWAP | 9.1260 | 9.1970/9.0710 | 9.2560 | res 9.3110 (ha 3 candles) | 0.08257 | 0.0034% | B/compra@9.0340 (0t/7c) | zona_mapeada_setup_B |
| 2026-11-29 08:06 | BTC-USDT-SWAP | 58484.8 | 58621.5/58188.7 | 59350.2 | res 59630.5 (ha 3 candles) | 287.04 | -0.0009% | — | sem_zona |
| 2026-11-29 08:06 | ETH-USDT-SWAP | 1614.9 | 1621.3/1601.3 | 1648.0 | res 1655.5 (ha 3 candles) | 10.75 | -0.0026% | B/compra@1607.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 08:06 | SOL-USDT-SWAP | 69.39 | 69.61/69.07 | 70.68 | — | 0.52857 | -0.0040% | B/compra@69.74 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-29 08:06 | XRP-USDT-SWAP | 0.91610 | 0.92010/0.91350 | 0.93100 | res 0.94080 (ha 8 candles) | 0.00553 | -0.0036% | B/compra@0.91250 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 08:06 | DOGE-USDT-SWAP | 0.05559 | 0.05578/0.05529 | 0.05646 | sup 0.05618 (ha 7 candles) | 0.00041 | -0.0041% | A/venda@0.05618 (0t/2c) | zona_mapeada_setup_A |
| 2026-11-29 08:06 | ARB-USDT-SWAP | 0.10905 | 0.10992/0.10862 | 0.11110 | res 0.11201 (ha 4 candles) | 0.00105 | 0.0038% | — | sem_zona |
| 2026-11-29 08:06 | WLD-USDT-SWAP | 0.23410 | 0.23530/0.23260 | 0.23910 | sup 0.23780 (ha 8 candles) | 0.00249 | -0.0344% | A/venda@0.23780 (0t/2c) | zona_mapeada_setup_A |
| 2026-11-29 08:06 | SUI-USDT-SWAP | 0.63900 | 0.64250/0.63530 | 0.65080 | res 0.65620 (ha 4 candles) | 0.00531 | 0.0074% | B/compra@0.65310 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-29 08:06 | UNI-USDT-SWAP | 4.5350 | 4.5680/4.5050 | 4.6630 | res 4.7090 (ha 7 candles) | 0.04586 | 0.0053% | B/compra@4.5360 (1t/0c) | zona_mapeada_setup_B |
| 2026-11-29 08:06 | LINK-USDT-SWAP | 9.0640 | 9.1260/9.0110 | 9.2560 | res 9.3110 (ha 4 candles) | 0.08721 | 0.0048% | B/compra@9.0340 (1t/0c) | zona_mapeada_setup_B |
| 2026-11-29 09:06 | BTC-USDT-SWAP | 59061.0 | 59173.2/58455.8 | 59061.0 | res 59630.5 (ha 4 candles) | 324.96 | -0.0012% | — | sem_zona |
| 2026-11-29 09:06 | ETH-USDT-SWAP | 1637.3 | 1640.5/1613.8 | 1637.3 | res 1655.5 (ha 4 candles) | 11.99 | -0.0042% | B/compra@1607.7 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-29 09:06 | SOL-USDT-SWAP | 70.45 | 70.65/69.37 | 70.45 | — | 0.59000 | -0.0035% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 09:06 | XRP-USDT-SWAP | 0.92630 | 0.92750/0.91600 | 0.92630 | res 0.94080 (ha 9 candles) | 0.00601 | -0.0044% | B/compra@0.91250 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-29 09:06 | DOGE-USDT-SWAP | 0.05611 | 0.05622/0.05558 | 0.05611 | sup 0.05528 (ha 3 candles) | 0.00043 | -0.0047% | A/venda@0.05618 (1t/0c) | zona_mapeada_setup_A |
| 2026-11-29 09:06 | ARB-USDT-SWAP | 0.11035 | 0.11059/0.10883 | 0.11035 | res 0.11201 (ha 5 candles) | 0.00112 | 0.0028% | B/compra@0.10986 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 09:06 | WLD-USDT-SWAP | 0.23720 | 0.23780/0.23360 | 0.23720 | sup 0.23780 (ha 9 candles) | 0.00263 | -0.0353% | A/venda@0.23780 (1t/0c) | zona_mapeada_setup_A |
| 2026-11-29 09:06 | SUI-USDT-SWAP | 0.64630 | 0.64750/0.63880 | 0.64630 | res 0.65620 (ha 5 candles) | 0.00554 | 0.0058% | B/compra@0.65310 (0t/4c) | zona_mapeada_setup_B |
| 2026-11-29 09:06 | UNI-USDT-SWAP | 4.6170 | 4.6260/4.5320 | 4.6170 | res 4.7090 (ha 8 candles) | 0.05000 | 0.0035% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 09:06 | LINK-USDT-SWAP | 9.1470 | 9.2100/9.0600 | 9.1470 | res 9.3110 (ha 5 candles) | 0.09407 | 0.0053% | B/compra@9.0340 (1t/1c) | zona_mapeada_setup_B |
| 2026-11-29 10:06 | BTC-USDT-SWAP | 58928.3 | 59144.5/58668.0 | 59061.0 | res 59630.5 (ha 5 candles) | 345.11 | -0.0001% | — | sem_zona |
| 2026-11-29 10:06 | ETH-USDT-SWAP | 1633.7 | 1640.7/1622.6 | 1637.3 | res 1655.5 (ha 5 candles) | 12.70 | -0.0040% | B/compra@1607.7 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-29 10:06 | SOL-USDT-SWAP | 70.58 | 70.69/70.12 | 70.45 | — | 0.59929 | -0.0031% | B/compra@71.00 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 10:06 | XRP-USDT-SWAP | 0.92540 | 0.92650/0.92050 | 0.92630 | res 0.94080 (ha 10 candles) | 0.00600 | -0.0048% | B/compra@0.91250 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-29 10:06 | DOGE-USDT-SWAP | 0.05622 | 0.05633/0.05586 | 0.05611 | sup 0.05528 (ha 4 candles) | 0.00044 | -0.0040% | A/venda@0.05618 (2t/0c) | zona_mapeada_setup_A |
| 2026-11-29 10:06 | ARB-USDT-SWAP | 0.11085 | 0.11136/0.11018 | 0.11035 | res 0.11201 (ha 6 candles) | 0.00114 | 0.0033% | B/compra@0.10986 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-29 10:06 | WLD-USDT-SWAP | 0.23760 | 0.23840/0.23640 | 0.23720 | sup 0.23780 (ha 10 candles) | 0.00255 | -0.0378% | A/venda@0.23780 (2t/0c) | zona_mapeada_setup_A |
| 2026-11-29 10:06 | SUI-USDT-SWAP | 0.64800 | 0.64960/0.64530 | 0.64630 | res 0.65620 (ha 6 candles) | 0.00551 | 0.0051% | B/compra@0.65310 (0t/5c) | zona_mapeada_setup_B |
| 2026-11-29 10:06 | UNI-USDT-SWAP | 4.6180 | 4.6320/4.5990 | 4.6170 | res 4.7090 (ha 9 candles) | 0.04957 | 0.0055% | B/compra@4.6280 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 10:06 | LINK-USDT-SWAP | 9.1470 | 9.1860/9.1080 | 9.1470 | res 9.3110 (ha 6 candles) | 0.09636 | 0.0043% | B/compra@9.0340 (1t/2c) | zona_mapeada_setup_B |
| 2026-11-29 11:06 | BTC-USDT-SWAP | 59651.3 | 60086.0/58834.2 | 59061.0 | res 59630.5 (ha 6 candles) | 426.09 | 0.0027% | A/compra@59630.5 (0t/0c) | zona_mapeada_setup_A |
| 2026-11-29 11:06 | ETH-USDT-SWAP | 1653.5 | 1668.2/1631.2 | 1637.3 | res 1655.5 (ha 6 candles) | 15.04 | -0.0005% | B/compra@1607.7 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-29 11:06 | SOL-USDT-SWAP | 71.60 | 72.07/70.46 | 70.45 | — | 0.69286 | -0.0010% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 11:06 | XRP-USDT-SWAP | 0.94120 | 0.94820/0.92500 | 0.92630 | res 0.94080 (ha 11 candles) | 0.00749 | -0.0032% | B/compra@0.91250 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-29 11:06 | DOGE-USDT-SWAP | 0.05736 | 0.05774/0.05622 | 0.05611 | sup 0.05528 (ha 5 candles) | 0.00053 | -0.0024% | — | invalidado_setup_A |
| 2026-11-29 11:06 | ARB-USDT-SWAP | 0.11256 | 0.11325/0.11076 | 0.11035 | res 0.11201 (ha 7 candles) | 0.00126 | 0.0046% | B/compra@0.10986 (0t/2c) | zona_mapeada_setup_B |
| 2026-11-29 11:06 | WLD-USDT-SWAP | 0.24130 | 0.24360/0.23760 | 0.23720 | sup 0.23260 (ha 3 candles) | 0.00286 | -0.0378% | — | invalidado_setup_A |
| 2026-11-29 11:06 | SUI-USDT-SWAP | 0.65870 | 0.66330/0.64810 | 0.64630 | res 0.65620 (ha 7 candles) | 0.00639 | 0.0047% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 11:06 | UNI-USDT-SWAP | 4.7020 | 4.7290/4.6040 | 4.6170 | res 4.7090 (ha 10 candles) | 0.05657 | 0.0093% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 11:06 | LINK-USDT-SWAP | 9.2640 | 9.3680/9.1460 | 9.1470 | res 9.3110 (ha 7 candles) | 0.10971 | 0.0035% | B/compra@9.0340 (1t/3c) | zona_mapeada_setup_B |
| 2026-11-29 12:06 | BTC-USDT-SWAP | 59901.0 | 60186.0/59536.2 | 59061.0 | res 59630.5 (ha 7 candles) | 458.33 | 0.0049% | A/compra@59630.5 (1t/0c) | zona_mapeada_setup_A |
| 2026-11-29 12:06 | ETH-USDT-SWAP | 1657.3 | 1664.8/1650.0 | 1637.3 | res 1655.5 (ha 7 candles) | 15.52 | 0.0023% | B/compra@1607.7 (0t/4c) | zona_mapeada_setup_B |
| 2026-11-29 12:06 | SOL-USDT-SWAP | 71.90 | 72.29/71.46 | 70.45 | — | 0.72286 | 0.0001% | B/venda@71.90 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 12:06 | XRP-USDT-SWAP | 0.94400 | 0.94850/0.93850 | 0.92630 | res 0.94080 (ha 12 candles) | 0.00784 | -0.0026% | B/compra@0.91250 (0t/4c) | zona_mapeada_setup_B |
| 2026-11-29 12:06 | DOGE-USDT-SWAP | 0.05779 | 0.05795/0.05716 | 0.05611 | sup 0.05528 (ha 6 candles) | 0.00056 | -0.0002% | — | sem_zona |
| 2026-11-29 12:06 | ARB-USDT-SWAP | 0.11310 | 0.11344/0.11200 | 0.11035 | res 0.11201 (ha 8 candles) | 0.00131 | 0.0057% | B/compra@0.10986 (0t/3c) | zona_mapeada_setup_B |
| 2026-11-29 12:06 | WLD-USDT-SWAP | 0.24220 | 0.24310/0.24030 | 0.23720 | sup 0.23260 (ha 4 candles) | 0.00291 | -0.0360% | B/venda@0.24120 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 12:06 | SUI-USDT-SWAP | 0.66030 | 0.66330/0.65620 | 0.64630 | res 0.65620 (ha 8 candles) | 0.00666 | 0.0043% | A/compra@0.65620 (0t/0c) | zona_mapeada_setup_A |
| 2026-11-29 12:06 | UNI-USDT-SWAP | 4.7030 | 4.7370/4.6780 | 4.6170 | res 4.7090 (ha 11 candles) | 0.05879 | 0.0090% | — | sem_zona |
| 2026-11-29 12:06 | LINK-USDT-SWAP | 9.2620 | 9.3370/9.2510 | 9.1470 | res 9.3110 (ha 8 candles) | 0.11193 | -0.0005% | B/compra@9.0340 (1t/4c) | zona_mapeada_setup_B |
| 2026-11-29 13:06 | BTC-USDT-SWAP | 59948.2 | 60040.0/59788.0 | 59948.2 | res 59630.5 (ha 8 candles) | 465.59 | 0.0049% | A/compra@59630.5 (1t/1c) | zona_mapeada_setup_A |
| 2026-11-29 13:06 | ETH-USDT-SWAP | 1659.3 | 1663.0/1655.1 | 1659.3 | res 1655.5 (ha 8 candles) | 15.67 | 0.0045% | B/compra@1607.7 (0t/5c) | zona_mapeada_setup_B |
| 2026-11-29 13:06 | SOL-USDT-SWAP | 72.03 | 72.22/71.81 | 72.03 | — | 0.72786 | 0.0016% | B/venda@71.90 (1t/0c) | zona_mapeada_setup_B |
| 2026-11-29 13:06 | XRP-USDT-SWAP | 0.94500 | 0.94710/0.94330 | 0.94500 | res 0.94080 (ha 13 candles) | 0.00790 | -0.0002% | B/compra@0.91250 (0t/5c) | zona_mapeada_setup_B |
| 2026-11-29 13:06 | DOGE-USDT-SWAP | 0.05789 | 0.05810/0.05771 | 0.05789 | sup 0.05528 (ha 7 candles) | 0.00057 | 0.0032% | — | sem_zona |
| 2026-11-29 13:06 | ARB-USDT-SWAP | 0.11279 | 0.11339/0.11263 | 0.11279 | res 0.11201 (ha 9 candles) | 0.00130 | 0.0075% | B/compra@0.10986 (0t/4c) | zona_mapeada_setup_B |
| 2026-11-29 13:06 | WLD-USDT-SWAP | 0.24220 | 0.24380/0.24160 | 0.24220 | sup 0.23260 (ha 5 candles) | 0.00295 | -0.0323% | — | invalidado_setup_B |
| 2026-11-29 13:06 | SUI-USDT-SWAP | 0.66280 | 0.66550/0.65940 | 0.66280 | res 0.65620 (ha 9 candles) | 0.00685 | 0.0035% | A/compra@0.65620 (0t/1c) | zona_mapeada_setup_A |
| 2026-11-29 13:06 | UNI-USDT-SWAP | 4.7060 | 4.7280/4.6900 | 4.7060 | res 4.7090 (ha 12 candles) | 0.05914 | 0.0092% | — | sem_zona |
| 2026-11-29 13:06 | LINK-USDT-SWAP | 9.2440 | 9.2820/9.2390 | 9.2440 | — | 0.11157 | -0.0030% | B/compra@9.0340 (1t/5c) | zona_mapeada_setup_B |
| 2026-11-29 14:06 | BTC-USDT-SWAP | 60084.0 | 60117.9/59849.7 | 59948.2 | res 59630.5 (ha 9 candles) | 472.11 | 0.0048% | A/compra@59630.5 (1t/2c) | zona_mapeada_setup_A |
| 2026-11-29 14:06 | ETH-USDT-SWAP | 1664.3 | 1667.0/1655.5 | 1659.3 | res 1668.2 (ha 3 candles) | 16.01 | 0.0056% | B/compra@1607.7 (0t/6c) | zona_mapeada_setup_B |
| 2026-11-29 14:06 | SOL-USDT-SWAP | 72.16 | 72.25/71.87 | 72.03 | — | 0.72429 | 0.0037% | — | invalidado_setup_B |
| 2026-11-29 14:06 | XRP-USDT-SWAP | 0.94730 | 0.94950/0.94420 | 0.94500 | res 0.94080 (ha 14 candles) | 0.00792 | 0.0010% | B/compra@0.91250 (0t/6c) | zona_mapeada_setup_B |
| 2026-11-29 14:06 | DOGE-USDT-SWAP | 0.05803 | 0.05815/0.05769 | 0.05789 | sup 0.05528 (ha 8 candles) | 0.00058 | 0.0055% | — | sem_zona |
| 2026-11-29 14:06 | ARB-USDT-SWAP | 0.11261 | 0.11320/0.11251 | 0.11279 | res 0.11201 (ha 10 candles) | 0.00125 | 0.0061% | B/compra@0.10986 (0t/5c) | zona_mapeada_setup_B |
| 2026-11-29 14:06 | WLD-USDT-SWAP | 0.24310 | 0.24330/0.24160 | 0.24220 | sup 0.23260 (ha 6 candles) | 0.00293 | -0.0337% | — | sem_zona |
| 2026-11-29 14:06 | SUI-USDT-SWAP | 0.66460 | 0.66520/0.66150 | 0.66280 | res 0.65620 (ha 10 candles) | 0.00673 | 0.0020% | A/compra@0.65620 (0t/2c) | zona_mapeada_setup_A |
| 2026-11-29 14:06 | UNI-USDT-SWAP | 4.6980 | 4.7140/4.6760 | 4.7060 | res 4.7090 (ha 13 candles) | 0.05893 | 0.0100% | — | sem_zona |
| 2026-11-29 14:06 | LINK-USDT-SWAP | 9.2250 | 9.2880/9.2190 | 9.2440 | — | 0.11264 | -0.0038% | B/compra@9.0340 (1t/6c) | zona_mapeada_setup_B |
| 2026-11-29 15:06 | BTC-USDT-SWAP | 60036.8 | 60244.9/59781.8 | 59948.2 | res 59630.5 (ha 10 candles) | 491.91 | 0.0049% | A/compra@59630.5 (1t/3c) | zona_mapeada_setup_A |
| 2026-11-29 15:06 | ETH-USDT-SWAP | 1657.1 | 1665.6/1651.1 | 1659.3 | res 1668.2 (ha 4 candles) | 16.56 | 0.0059% | B/compra@1607.7 (0t/7c) | zona_mapeada_setup_B |
| 2026-11-29 15:06 | SOL-USDT-SWAP | 72.00 | 72.25/71.63 | 72.03 | — | 0.73857 | 0.0051% | B/compra@72.16 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 15:06 | XRP-USDT-SWAP | 0.94470 | 0.94970/0.94160 | 0.94500 | res 0.94080 (ha 15 candles) | 0.00816 | 0.0021% | B/compra@0.91250 (0t/7c) | zona_mapeada_setup_B |
| 2026-11-29 15:06 | DOGE-USDT-SWAP | 0.05780 | 0.05824/0.05754 | 0.05789 | sup 0.05528 (ha 9 candles) | 0.00060 | 0.0075% | — | sem_zona |
| 2026-11-29 15:06 | ARB-USDT-SWAP | 0.11208 | 0.11298/0.11178 | 0.11279 | res 0.11344 (ha 3 candles) | 0.00127 | 0.0063% | B/compra@0.10986 (0t/6c) | zona_mapeada_setup_B |
| 2026-11-29 15:06 | WLD-USDT-SWAP | 0.24340 | 0.24420/0.24230 | 0.24220 | sup 0.23260 (ha 7 candles) | 0.00292 | -0.0322% | — | sem_zona |
| 2026-11-29 15:06 | SUI-USDT-SWAP | 0.66370 | 0.66730/0.66050 | 0.66280 | res 0.65620 (ha 11 candles) | 0.00698 | 0.0032% | A/compra@0.65620 (0t/3c) | zona_mapeada_setup_A |
| 2026-11-29 15:06 | UNI-USDT-SWAP | 4.7110 | 4.7190/4.6880 | 4.7060 | res 4.7370 (ha 3 candles) | 0.05750 | 0.0100% | — | sem_zona |
| 2026-11-29 15:06 | LINK-USDT-SWAP | 9.2440 | 9.2520/9.1960 | 9.2440 | — | 0.11114 | -0.0049% | B/compra@9.0340 (1t/7c) | zona_mapeada_setup_B |
| 2026-11-29 16:06 | BTC-USDT-SWAP | 60610.6 | 60987.2/59970.8 | 59948.2 | res 59630.5 (ha 11 candles) | 557.64 | 0.0062% | A/compra@59630.5 (1t/4c) | zona_mapeada_setup_A |
| 2026-11-29 16:06 | ETH-USDT-SWAP | 1671.2 | 1680.0/1655.0 | 1659.3 | res 1668.2 (ha 5 candles) | 18.06 | 0.0067% | — | zona_expirada_setup_B |
| 2026-11-29 16:06 | SOL-USDT-SWAP | 72.54 | 72.85/71.80 | 72.03 | — | 0.79857 | 0.0063% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 16:06 | XRP-USDT-SWAP | 0.94960 | 0.95520/0.94270 | 0.94500 | res 0.94080 (ha 16 candles) | 0.00880 | 0.0031% | — | zona_expirada_setup_B |
| 2026-11-29 16:06 | DOGE-USDT-SWAP | 0.05824 | 0.05869/0.05770 | 0.05789 | sup 0.05528 (ha 10 candles) | 0.00066 | 0.0096% | — | sem_zona |
| 2026-11-29 16:06 | ARB-USDT-SWAP | 0.11237 | 0.11335/0.11190 | 0.11279 | res 0.11344 (ha 4 candles) | 0.00131 | 0.0012% | B/compra@0.10986 (0t/7c) | zona_mapeada_setup_B |
| 2026-11-29 16:06 | WLD-USDT-SWAP | 0.24480 | 0.24670/0.24310 | 0.24220 | sup 0.23260 (ha 8 candles) | 0.00309 | -0.0314% | — | sem_zona |
| 2026-11-29 16:06 | SUI-USDT-SWAP | 0.66480 | 0.67170/0.66240 | 0.66280 | res 0.65620 (ha 12 candles) | 0.00746 | 0.0049% | A/compra@0.65620 (0t/4c) | zona_mapeada_setup_A |
| 2026-11-29 16:06 | UNI-USDT-SWAP | 4.7520 | 4.7880/4.7060 | 4.7060 | res 4.7370 (ha 4 candles) | 0.06179 | 0.0100% | A/compra@4.7370 (0t/0c) | zona_mapeada_setup_A |
| 2026-11-29 16:06 | LINK-USDT-SWAP | 9.2970 | 9.3640/9.2310 | 9.2440 | — | 0.11579 | -0.0048% | — | zona_expirada_setup_B |
| 2026-11-29 17:06 | BTC-USDT-SWAP | 60435.3 | 60702.1/60317.1 | 60435.3 | res 59630.5 (ha 12 candles) | 562.34 | 0.0066% | A/compra@59630.5 (1t/5c) | zona_mapeada_setup_A |
| 2026-11-29 17:06 | ETH-USDT-SWAP | 1668.2 | 1673.7/1665.4 | 1668.2 | res 1668.2 (ha 6 candles) | 17.85 | 0.0070% | A/compra@1668.2 (0t/0c) | zona_mapeada_setup_A |
| 2026-11-29 17:06 | SOL-USDT-SWAP | 72.24 | 72.64/72.09 | 72.24 | — | 0.79143 | 0.0064% | — | sem_zona |
| 2026-11-29 17:06 | XRP-USDT-SWAP | 0.94810 | 0.95060/0.94510 | 0.94810 | res 0.94080 (ha 17 candles) | 0.00881 | 0.0036% | A/compra@0.94080 (0t/0c) | zona_mapeada_setup_A |
| 2026-11-29 17:06 | DOGE-USDT-SWAP | 0.05803 | 0.05831/0.05794 | 0.05803 | sup 0.05528 (ha 11 candles) | 0.00066 | 0.0094% | — | sem_zona |
| 2026-11-29 17:06 | ARB-USDT-SWAP | 0.11165 | 0.11261/0.11137 | 0.11165 | res 0.11344 (ha 5 candles) | 0.00133 | 0.0012% | — | zona_expirada_setup_B |
| 2026-11-29 17:06 | WLD-USDT-SWAP | 0.24330 | 0.24520/0.24290 | 0.24330 | sup 0.23260 (ha 9 candles) | 0.00306 | -0.0333% | — | sem_zona |
| 2026-11-29 17:06 | SUI-USDT-SWAP | 0.66190 | 0.66570/0.66070 | 0.66190 | res 0.65620 (ha 13 candles) | 0.00740 | 0.0045% | A/compra@0.65620 (0t/5c) | zona_mapeada_setup_A |
| 2026-11-29 17:06 | UNI-USDT-SWAP | 4.7160 | 4.7640/4.7090 | 4.7160 | res 4.7370 (ha 5 candles) | 0.06193 | 0.0100% | — | invalidado_setup_A |
| 2026-11-29 17:06 | LINK-USDT-SWAP | 9.2740 | 9.3120/9.2570 | 9.2740 | — | 0.10829 | -0.0022% | B/venda@9.2750 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 18:06 | BTC-USDT-SWAP | 60211.3 | 60522.0/60153.0 | 60435.3 | res 59630.5 (ha 13 candles) | 576.72 | 0.0067% | A/compra@59630.5 (1t/6c) | zona_mapeada_setup_A |
| 2026-11-29 18:06 | ETH-USDT-SWAP | 1665.0 | 1670.5/1661.0 | 1668.2 | res 1668.2 (ha 7 candles) | 18.24 | 0.0072% | A/compra@1668.2 (1t/0c) | zona_mapeada_setup_A |
| 2026-11-29 18:06 | SOL-USDT-SWAP | 71.92 | 72.34/71.80 | 72.24 | — | 0.80857 | 0.0077% | — | sem_zona |
| 2026-11-29 18:06 | XRP-USDT-SWAP | 0.94440 | 0.94900/0.94210 | 0.94810 | res 0.94080 (ha 18 candles) | 0.00904 | 0.0054% | A/compra@0.94080 (1t/0c) | zona_mapeada_setup_A |
| 2026-11-29 18:06 | DOGE-USDT-SWAP | 0.05779 | 0.05813/0.05770 | 0.05803 | sup 0.05528 (ha 12 candles) | 0.00067 | 0.0100% | — | sem_zona |
| 2026-11-29 18:06 | ARB-USDT-SWAP | 0.11090 | 0.11180/0.11026 | 0.11165 | res 0.11344 (ha 6 candles) | 0.00138 | 0.0037% | B/compra@0.11022 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 18:06 | WLD-USDT-SWAP | 0.24260 | 0.24380/0.24180 | 0.24330 | sup 0.23260 (ha 10 candles) | 0.00303 | -0.0311% | — | sem_zona |
| 2026-11-29 18:06 | SUI-USDT-SWAP | 0.66080 | 0.66350/0.65840 | 0.66190 | res 0.65620 (ha 14 candles) | 0.00745 | 0.0055% | A/compra@0.65620 (0t/6c) | zona_mapeada_setup_A |
| 2026-11-29 18:06 | UNI-USDT-SWAP | 4.6910 | 4.7240/4.6720 | 4.7160 | res 4.7370 (ha 6 candles) | 0.06300 | 0.0100% | — | sem_zona |
| 2026-11-29 18:06 | LINK-USDT-SWAP | 9.2550 | 9.2850/9.2250 | 9.2740 | — | 0.10543 | 0.0035% | B/venda@9.2750 (1t/0c) | zona_mapeada_setup_B |
| 2026-11-29 19:05 | BTC-USDT-SWAP | 59479.4 | 60211.3/59200.0 | 60435.3 | res 60987.2 (ha 3 candles) | 625.54 | 0.0078% | — | invalidado_setup_A |
| 2026-11-29 19:06 | ETH-USDT-SWAP | 1642.0 | 1665.0/1634.1 | 1668.2 | res 1680.0 (ha 3 candles) | 19.77 | 0.0062% | — | invalidado_setup_A |
| 2026-11-29 19:06 | SOL-USDT-SWAP | 70.72 | 71.92/70.37 | 72.24 | — | 0.87357 | 0.0072% | B/venda@71.07 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 19:06 | XRP-USDT-SWAP | 0.93220 | 0.94450/0.92860 | 0.94810 | res 0.95520 (ha 3 candles) | 0.00978 | 0.0056% | — | invalidado_setup_A |
| 2026-11-29 19:06 | DOGE-USDT-SWAP | 0.05690 | 0.05780/0.05661 | 0.05803 | sup 0.05528 (ha 13 candles) | 0.00072 | 0.0100% | — | sem_zona |
| 2026-11-29 19:06 | ARB-USDT-SWAP | 0.10870 | 0.11089/0.10820 | 0.11165 | res 0.11344 (ha 7 candles) | 0.00153 | 0.0027% | — | invalidado_setup_B |
| 2026-11-29 19:06 | WLD-USDT-SWAP | 0.23760 | 0.24270/0.23620 | 0.24330 | sup 0.23260 (ha 11 candles) | 0.00335 | -0.0296% | — | sem_zona |
| 2026-11-29 19:06 | SUI-USDT-SWAP | 0.64960 | 0.66070/0.64630 | 0.66190 | res 0.67170 (ha 3 candles) | 0.00811 | 0.0081% | — | invalidado_setup_A |
| 2026-11-29 19:06 | UNI-USDT-SWAP | 4.6010 | 4.6900/4.5780 | 4.7160 | res 4.7880 (ha 3 candles) | 0.06864 | 0.0100% | B/compra@4.6280 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 19:06 | LINK-USDT-SWAP | 9.1090 | 9.2550/9.0580 | 9.2740 | — | 0.11286 | 0.0070% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 20:06 | BTC-USDT-SWAP | 59375.0 | 59550.0/59157.4 | 60435.3 | res 60987.2 (ha 4 candles) | 582.19 | 0.0081% | — | sem_zona |
| 2026-11-29 20:06 | ETH-USDT-SWAP | 1638.6 | 1644.2/1630.0 | 1668.2 | res 1680.0 (ha 4 candles) | 18.00 | 0.0037% | B/compra@1632.1 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 20:06 | SOL-USDT-SWAP | 70.48 | 70.82/70.06 | 72.24 | — | 0.81357 | 0.0053% | B/venda@71.07 (0t/1c) | zona_mapeada_setup_B |
| 2026-11-29 20:06 | XRP-USDT-SWAP | 0.92900 | 0.93360/0.92560 | 0.94810 | res 0.95520 (ha 4 candles) | 0.00916 | 0.0042% | B/compra@0.93060 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 20:06 | DOGE-USDT-SWAP | 0.05661 | 0.05699/0.05639 | 0.05803 | sup 0.05528 (ha 14 candles) | 0.00068 | 0.0100% | — | sem_zona |
| 2026-11-29 20:06 | ARB-USDT-SWAP | 0.10821 | 0.10896/0.10745 | 0.11165 | res 0.11344 (ha 8 candles) | 0.00144 | 0.0027% | — | sem_zona |
| 2026-11-29 20:06 | WLD-USDT-SWAP | 0.23700 | 0.23830/0.23570 | 0.24330 | sup 0.23260 (ha 12 candles) | 0.00309 | -0.0302% | — | sem_zona |
| 2026-11-29 20:06 | SUI-USDT-SWAP | 0.64740 | 0.65110/0.64340 | 0.66190 | res 0.67170 (ha 4 candles) | 0.00761 | 0.0094% | B/compra@0.65310 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 20:06 | UNI-USDT-SWAP | 4.5700 | 4.6140/4.5440 | 4.7160 | res 4.7880 (ha 4 candles) | 0.06457 | 0.0100% | — | invalidado_setup_B |
| 2026-11-29 20:06 | LINK-USDT-SWAP | 9.0490 | 9.1240/8.9620 | 9.2740 | — | 0.11086 | 0.0083% | B/compra@9.0920 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 21:06 | BTC-USDT-SWAP | 59973.2 | 60038.9/58727.0 | 59973.2 | — | 642.70 | 0.0048% | B/compra@59886.8 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 21:06 | ETH-USDT-SWAP | 1655.4 | 1657.0/1618.1 | 1655.4 | — | 19.78 | 0.0012% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 21:06 | SOL-USDT-SWAP | 71.34 | 71.44/69.70 | 71.34 | — | 0.88786 | 0.0041% | — | invalidado_setup_B |
| 2026-11-29 21:06 | XRP-USDT-SWAP | 0.93890 | 0.94020/0.92070 | 0.93890 | — | 0.01020 | 0.0018% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 21:06 | DOGE-USDT-SWAP | 0.05746 | 0.05751/0.05612 | 0.05746 | sup 0.05528 (ha 15 candles) | 0.00074 | 0.0080% | — | sem_zona |
| 2026-11-29 21:06 | ARB-USDT-SWAP | 0.11003 | 0.11011/0.10746 | 0.11003 | res 0.11344 (ha 9 candles) | 0.00157 | -0.0002% | — | sem_zona |
| 2026-11-29 21:06 | WLD-USDT-SWAP | 0.24130 | 0.24160/0.23420 | 0.24130 | sup 0.23260 (ha 13 candles) | 0.00342 | -0.0312% | B/venda@0.24120 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 21:06 | SUI-USDT-SWAP | 0.65590 | 0.65670/0.64050 | 0.65590 | — | 0.00836 | 0.0095% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 21:06 | UNI-USDT-SWAP | 4.6490 | 4.6570/4.5110 | 4.6490 | — | 0.07136 | 0.0100% | B/compra@4.6100 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 21:06 | LINK-USDT-SWAP | 9.1470 | 9.1600/8.9550 | 9.1470 | — | 0.11650 | 0.0061% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 22:06 | BTC-USDT-SWAP | 60166.1 | 60218.5/59809.2 | 59973.2 | — | 641.02 | 0.0040% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 22:06 | ETH-USDT-SWAP | 1661.3 | 1664.1/1650.9 | 1655.4 | — | 19.30 | 0.0007% | B/compra@1666.7 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 22:06 | SOL-USDT-SWAP | 71.45 | 71.58/71.13 | 71.34 | — | 0.88143 | 0.0029% | B/venda@71.90 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 22:06 | XRP-USDT-SWAP | 0.94060 | 0.94130/0.93530 | 0.93890 | — | 0.01016 | 0.0002% | B/venda@0.93840 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 22:06 | DOGE-USDT-SWAP | 0.05744 | 0.05757/0.05721 | 0.05746 | sup 0.05528 (ha 16 candles) | 0.00074 | 0.0054% | — | sem_zona |
| 2026-11-29 22:06 | ARB-USDT-SWAP | 0.10971 | 0.11024/0.10933 | 0.11003 | res 0.11344 (ha 10 candles) | 0.00154 | -0.0027% | — | sem_zona |
| 2026-11-29 22:06 | WLD-USDT-SWAP | 0.24240 | 0.24320/0.24010 | 0.24130 | sup 0.23260 (ha 14 candles) | 0.00345 | -0.0375% | — | invalidado_setup_B |
| 2026-11-29 22:06 | SUI-USDT-SWAP | 0.65600 | 0.65810/0.65360 | 0.65590 | — | 0.00816 | 0.0075% | B/venda@0.65460 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 22:06 | UNI-USDT-SWAP | 4.6530 | 4.6680/4.6140 | 4.6490 | — | 0.07071 | 0.0076% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 22:06 | LINK-USDT-SWAP | 9.1180 | 9.1630/9.0940 | 9.1470 | — | 0.11321 | 0.0047% | B/compra@9.0340 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 23:06 | BTC-USDT-SWAP | 59903.5 | 60432.6/59608.6 | 59973.2 | — | 648.64 | 0.0041% | B/compra@60339.6 (0t/0c) | zona_mapeada_setup_B |
| 2026-11-29 23:06 | ETH-USDT-SWAP | 1653.5 | 1669.7/1642.3 | 1655.4 | — | 19.34 | 0.0010% | — | invalidado_setup_B |
| 2026-11-29 23:06 | SOL-USDT-SWAP | 71.25 | 71.98/70.71 | 71.34 | — | 0.88071 | 0.0023% | B/venda@71.90 (1t/0c) | zona_mapeada_setup_B |
| 2026-11-29 23:06 | XRP-USDT-SWAP | 0.93510 | 0.94600/0.92960 | 0.93890 | — | 0.01051 | -0.0002% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 23:06 | DOGE-USDT-SWAP | 0.05723 | 0.05779/0.05694 | 0.05746 | sup 0.05528 (ha 17 candles) | 0.00075 | 0.0037% | — | sem_zona |
| 2026-11-29 23:06 | ARB-USDT-SWAP | 0.10994 | 0.11063/0.10920 | 0.11003 | res 0.11344 (ha 11 candles) | 0.00151 | 0.0007% | — | sem_zona |
| 2026-11-29 23:06 | WLD-USDT-SWAP | 0.24140 | 0.24490/0.23990 | 0.24130 | sup 0.23260 (ha 15 candles) | 0.00351 | -0.0374% | — | sem_zona |
| 2026-11-29 23:06 | SUI-USDT-SWAP | 0.65420 | 0.66160/0.64990 | 0.65590 | — | 0.00838 | 0.0068% | — | descartado_rr_baixo_setup_B |
| 2026-11-29 23:06 | UNI-USDT-SWAP | 4.6240 | 4.6990/4.5760 | 4.6490 | — | 0.07279 | 0.0062% | — | sem_zona |
| 2026-11-29 23:06 | LINK-USDT-SWAP | 9.1060 | 9.1850/9.0430 | 9.1470 | — | 0.11264 | 0.0025% | B/compra@9.0340 (1t/0c) | zona_mapeada_setup_B |
