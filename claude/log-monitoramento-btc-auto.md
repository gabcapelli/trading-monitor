# Log de Monitoramento Automatico -- Multi-Par (script gratuito, GitHub Actions)

> Gerado por script Python sem LLM (ver monitor/fetch_and_check.py). Fonte: OKX. Cobre os pares em PAIRS (configuracao no topo do script) -- BTC-USDT-SWAP e os demais adicionados na expansao de 07/09/2026. Leitura e MECANICA (regras objetivas da secao 4 do plano), sem a prosa qualitativa que o Claude gerava -- cole este log numa conversa do Claude se quiser a leitura interpretativa.

| Data/Hora (BRT) | Par | Close 1h | High/Low 1h | Close 4h | Swing 1h ref | ATR 1h | Funding | Zona ativa | Status checklist |
|---|---|---|---|---|---|---|---|---|---|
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
| 2026-12-03 00:06 | BTC-USDT-SWAP | 59292.2 | 59619.0/59260.6 | 58904.3 | sup 58750.0 (ha 3 candles) | 446.10 | 0.0040% | — | sem_zona |
| 2026-12-03 00:06 | ETH-USDT-SWAP | 1659.2 | 1670.7/1658.5 | 1646.3 | — | 14.80 | 0.0027% | — | invalidado_setup_B |
| 2026-12-03 00:06 | SOL-USDT-SWAP | 70.97 | 71.42/70.94 | 70.50 | res 72.86 (ha 6 candles) | 0.69214 | -0.0032% | — | sem_zona |
| 2026-12-03 00:06 | XRP-USDT-SWAP | 0.92830 | 0.93390/0.92770 | 0.92660 | res 0.94320 (ha 6 candles) | 0.00743 | -0.0095% | B/compra@0.94500 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-03 00:06 | DOGE-USDT-SWAP | 0.05788 | 0.05827/0.05787 | 0.05774 | — | 0.00054 | -0.0026% | — | sem_zona |
| 2026-12-03 00:06 | ARB-USDT-SWAP | 0.11768 | 0.11877/0.11766 | 0.11615 | res 0.11944 (ha 6 candles) | 0.00171 | 0.0091% | — | sem_zona |
| 2026-12-03 00:06 | WLD-USDT-SWAP | 0.24260 | 0.24390/0.24150 | 0.23930 | res 0.24620 (ha 6 candles) | 0.00371 | -0.0387% | B/compra@0.23680 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-03 00:06 | SUI-USDT-SWAP | 0.66300 | 0.66690/0.66290 | 0.65840 | res 0.67720 (ha 6 candles) | 0.00765 | 0.0029% | B/compra@0.65310 (0t/3c) | zona_mapeada_setup_B |
| 2026-12-03 00:06 | UNI-USDT-SWAP | 4.7840 | 4.8440/4.7840 | 4.7330 | res 4.9010 (ha 6 candles) | 0.06871 | 0.0018% | — | sem_zona |
| 2026-12-03 00:06 | LINK-USDT-SWAP | 8.8850 | 8.9380/8.8730 | 8.8460 | — | 0.08157 | 0.0068% | B/compra@8.9860 (0t/6c) | zona_mapeada_setup_B |
| 2026-12-03 01:06 | BTC-USDT-SWAP | 59357.4 | 59433.2/59235.9 | 59357.4 | sup 58750.0 (ha 4 candles) | 441.88 | 0.0054% | — | sem_zona |
| 2026-12-03 01:06 | ETH-USDT-SWAP | 1662.8 | 1665.1/1657.7 | 1662.8 | — | 14.62 | 0.0026% | — | sem_zona |
| 2026-12-03 01:06 | SOL-USDT-SWAP | 71.24 | 71.33/70.89 | 71.24 | res 72.86 (ha 7 candles) | 0.69000 | -0.0034% | — | sem_zona |
| 2026-12-03 01:06 | XRP-USDT-SWAP | 0.93020 | 0.93150/0.92630 | 0.93020 | res 0.94320 (ha 7 candles) | 0.00754 | -0.0110% | — | zona_expirada_setup_B |
| 2026-12-03 01:06 | DOGE-USDT-SWAP | 0.05797 | 0.05807/0.05783 | 0.05797 | — | 0.00052 | 0.0006% | — | sem_zona |
| 2026-12-03 01:06 | ARB-USDT-SWAP | 0.11925 | 0.11935/0.11757 | 0.11925 | res 0.11944 (ha 7 candles) | 0.00168 | 0.0100% | — | sem_zona |
| 2026-12-03 01:06 | WLD-USDT-SWAP | 0.24380 | 0.24470/0.24200 | 0.24380 | res 0.24620 (ha 7 candles) | 0.00369 | -0.0367% | B/compra@0.23680 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-03 01:06 | SUI-USDT-SWAP | 0.66620 | 0.66770/0.66290 | 0.66620 | res 0.67720 (ha 7 candles) | 0.00757 | 0.0071% | B/compra@0.65310 (0t/4c) | zona_mapeada_setup_B |
| 2026-12-03 01:06 | UNI-USDT-SWAP | 4.8150 | 4.8210/4.7750 | 4.8150 | — | 0.06771 | 0.0050% | B/venda@4.7880 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 01:06 | LINK-USDT-SWAP | 8.9020 | 8.9050/8.8650 | 8.9020 | — | 0.07936 | 0.0100% | B/compra@8.9860 (0t/7c) | zona_mapeada_setup_B |
| 2026-12-03 02:06 | BTC-USDT-SWAP | 58667.7 | 59426.4/58623.0 | 59357.4 | sup 58750.0 (ha 5 candles) | 449.67 | 0.0050% | A/venda@58750.0 (0t/0c) | zona_mapeada_setup_A |
| 2026-12-03 02:06 | ETH-USDT-SWAP | 1646.8 | 1665.8/1645.3 | 1662.8 | — | 14.43 | 0.0039% | B/compra@1647.1 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 02:06 | SOL-USDT-SWAP | 70.58 | 71.38/70.51 | 71.24 | res 72.86 (ha 8 candles) | 0.69786 | -0.0034% | B/compra@70.08 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 02:06 | XRP-USDT-SWAP | 0.92300 | 0.93190/0.92170 | 0.93020 | res 0.94320 (ha 8 candles) | 0.00754 | -0.0108% | B/compra@0.92150 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 02:06 | DOGE-USDT-SWAP | 0.05753 | 0.05805/0.05745 | 0.05797 | — | 0.00051 | 0.0032% | B/compra@0.05738 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 02:06 | ARB-USDT-SWAP | 0.11800 | 0.11978/0.11780 | 0.11925 | res 0.11944 (ha 8 candles) | 0.00167 | 0.0076% | — | sem_zona |
| 2026-12-03 02:06 | WLD-USDT-SWAP | 0.24160 | 0.24560/0.24130 | 0.24380 | res 0.24620 (ha 8 candles) | 0.00365 | -0.0324% | B/compra@0.23680 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-03 02:06 | SUI-USDT-SWAP | 0.65880 | 0.66770/0.65780 | 0.66620 | res 0.67720 (ha 8 candles) | 0.00751 | 0.0088% | B/compra@0.65310 (0t/5c) | zona_mapeada_setup_B |
| 2026-12-03 02:06 | UNI-USDT-SWAP | 4.7410 | 4.8360/4.7340 | 4.8150 | — | 0.06921 | 0.0068% | — | descartado_rr_baixo_setup_B |
| 2026-12-03 02:06 | LINK-USDT-SWAP | 8.8440 | 8.9180/8.8220 | 8.9020 | — | 0.07836 | 0.0100% | — | zona_expirada_setup_B |
| 2026-12-03 03:06 | BTC-USDT-SWAP | 56791.2 | 58754.6/56765.9 | 59357.4 | sup 58750.0 (ha 6 candles) | 552.94 | 0.0043% | — | descartado_rr_baixo_setup_A |
| 2026-12-03 03:06 | ETH-USDT-SWAP | 1582.6 | 1649.0/1581.4 | 1662.8 | — | 18.25 | 0.0036% | — | invalidado_setup_B |
| 2026-12-03 03:06 | SOL-USDT-SWAP | 67.81 | 70.66/67.74 | 71.24 | res 72.86 (ha 9 candles) | 0.86143 | -0.0039% | — | invalidado_setup_B |
| 2026-12-03 03:06 | XRP-USDT-SWAP | 0.90170 | 0.92300/0.89960 | 0.93020 | res 0.94320 (ha 9 candles) | 0.00864 | -0.0105% | — | invalidado_setup_B |
| 2026-12-03 03:06 | DOGE-USDT-SWAP | 0.05593 | 0.05764/0.05588 | 0.05797 | — | 0.00058 | 0.0032% | — | invalidado_setup_B |
| 2026-12-03 03:06 | ARB-USDT-SWAP | 0.11414 | 0.11817/0.11386 | 0.11925 | res 0.11944 (ha 9 candles) | 0.00184 | 0.0066% | — | sem_zona |
| 2026-12-03 03:06 | WLD-USDT-SWAP | 0.23250 | 0.24170/0.23220 | 0.24380 | res 0.24620 (ha 9 candles) | 0.00396 | -0.0304% | — | invalidado_setup_B |
| 2026-12-03 03:06 | SUI-USDT-SWAP | 0.63160 | 0.65940/0.63060 | 0.66620 | res 0.67720 (ha 9 candles) | 0.00882 | 0.0050% | — | invalidado_setup_B |
| 2026-12-03 03:06 | UNI-USDT-SWAP | 4.5370 | 4.7470/4.5310 | 4.8150 | — | 0.07721 | 0.0065% | B/compra@4.5380 (0t/0c) | zona_mapeada_setup_B |
| 2026-12-03 03:06 | LINK-USDT-SWAP | 8.6300 | 8.8670/8.6210 | 8.9020 | — | 0.08993 | 0.0100% | — | sem_zona |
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
