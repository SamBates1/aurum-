# Experiment: long-term vs swing (PAPER TRADING)

Prepared from the close of 2026-12-03. Mode: auto; paper orders ON.

Purpose (owner decision D-048, 11 Nov 2026): a test of ORDER HANDLING, and a labelled live test of two ranking signals that failed their backtest (EXP-051a). It is not evidence that either pot makes money, and no money is moved between the pots on its results.

- long-term: value $48,764, cash $37,457, 12 positions, 0 proposals (live-test)
- swing: value $49,701, cash $18,736, 8 positions, 52 proposals (live-test)
- Trade journal: 10 closed swing trades of the 400 needed (learning.md)

| Pot | Side | Symbol | Shares | Limit | Stop | Target | Status | Why |
|---|---|---|---|---|---|---|---|---|
| swing | buy | XERS | 21 | 18.64 | 17.21 | 21.02 | blocked: price is 1196 minutes old (limit 30) | WAIT (live-test): Score 100/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking si |
| swing | buy | VRDN | 10 | 39.08 | 34.68 | 46.41 | blocked: price is 1196 minutes old (limit 30) | WAIT (live-test): Score 98/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sig |
| swing | buy | AZTA | 8 | 49.99 | 43.92 | 60.12 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 98/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | IBTA | 6 | 59.04 | 53.73 | 67.88 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 97/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | EQH | 7 | 54.42 | 50.53 | 60.91 | blocked: price is 1196 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | XNCR | 9 | 41.44 | 36.92 | 48.97 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 97/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | HLF | 21 | 18.86 | 17.05 | 21.88 | blocked: price is 1196 minutes old (limit 30) | WAIT (live-test): Score 97/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal  |
| swing | buy | VCEL | 6 | 62.15 | 57.91 | 69.22 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 97/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | ARDT | 24 | 16.49 | 14.42 | 19.95 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 96/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | CUZ | 13 | 29.4 | 28.39 | 30.94 | blocked: price is 1196 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | RXO | 13 | 29.73 | 28.65 | 31.52 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 96/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | OSPN | 16 | 24.92 | 22.52 | 28.9 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 95/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal f |
| swing | buy | SN | 1 | 260.57 | 237.32 | 299.33 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 95/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal f |
| swing | buy | RSKD | 38 | 10.33 | 9.18 | 12.25 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 95/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | NEO | 22 | 17.92 | 16.64 | 19.79 | blocked: price is 1196 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | OSW | 12 | 32.81 | 30.55 | 36.58 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 94/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | GKOS | 1 | 266.26 | 244.07 | 303.23 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 94/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | TGLS | 7 | 56.74 | 50.87 | 66.52 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 94/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | AMPL | 20 | 19.65 | 17.5 | 23.24 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 94/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | SPSM | 7 | 54.23 | 52.8 | 56.34 | blocked: price is 1196 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | CROX | 2 | 166.01 | 153.45 | 186.94 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 93/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | KSS | 14 | 27.52 | 24.08 | 33.27 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 93/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | ENOV | 14 | 27.51 | 25.94 | 29.75 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 93/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | VNT | 8 | 46.43 | 43.69 | 51.01 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 92/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | ETR | 3 | 110.7 | 108.97 | 112.46 | blocked: price is 1196 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | ATEN | 11 | 34.8 | 30.71 | 41.63 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 92/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal f |
| swing | buy | SIBN | 15 | 26.17 | 24.08 | 29.66 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 92/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | EPAM | 2 | 168.0 | 155.1 | 189.52 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 92/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | PGNY | 10 | 37.04 | 34.7 | 40.93 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 91/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | EVR | 1 | 305.71 | 299.01 | 311.36 | blocked: price is 1196 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | APPN | 7 | 57.14 | 49.67 | 69.58 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 91/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | AVPT | 21 | 18.82 | 17.39 | 21.19 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 90/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | BIIB | 1 | 310.98 | 286.37 | 352.01 | blocked: price is 1196 minutes old (limit 30) | WAIT (live-test): Score 90/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal  |
| swing | buy | ADMA | 30 | 13.29 | 11.91 | 15.6 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 90/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | CORO | 11 | 34.6 | 33.95 | 35.39 | blocked: price is 1196 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | ROIV | 8 | 47.57 | 44.18 | 53.21 | blocked: price is 1196 minutes old (limit 30) | WAIT (live-test): Score 90/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal  |
| swing | buy | FCN | 1 | 211.54 | 199.88 | 230.69 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 89/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | CERT | 35 | 11.26 | 10.22 | 12.96 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 89/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | ENR | 14 | 28.11 | 25.16 | 33.02 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 89/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | ARLO | 28 | 14.22 | 13.61 | 14.93 | blocked: price is 1196 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | TBBB | 5 | 68.02 | 63.8 | 74.93 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 89/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | CRAI | 1 | 235.36 | 219.1 | 262.45 | blocked: price is 1196 minutes old (limit 30) | WAIT (live-test): Score 88/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sig |
| swing | buy | PRCT | 13 | 29.3 | 26.27 | 34.22 | blocked: price is 1196 minutes old (limit 30) | WAIT (live-test): Score 88/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal  |
| swing | buy | VERX | 21 | 18.81 | 18.28 | 19.3 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 88/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | AXSM | 2 | 149.21 | 140.05 | 162.61 | blocked: price is 1196 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | INSM | 2 | 172.11 | 159.41 | 192.67 | blocked: price is 1196 minutes old (limit 30) | WAIT (live-test): Score 88/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sig |
| swing | buy | PCOR | 4 | 82.07 | 75.22 | 93.48 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 87/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal f |
| swing | buy | AXGN | 6 | 63.62 | 58.66 | 71.89 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 86/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | BOX | 8 | 48.47 | 44.3 | 55.43 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 86/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | SPYD | 8 | 49.6 | 48.75 | 50.75 | blocked: price is 1196 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | EXPO | 4 | 92.81 | 88.4 | 100.16 | blocked: price is 1196 minutes old (limit 30) | BUY (live-test): Score 86/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | MGC | 1 | 271.12 | 266.47 | 275.95 | blocked: price is 1196 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
