# Experiment: long-term vs swing (PAPER TRADING)

Prepared from the close of 2026-12-11. Mode: auto; paper orders ON.

Purpose (owner decision D-048, 11 Nov 2026): a test of ORDER HANDLING, and a labelled live test of two ranking signals that failed their backtest (EXP-051a). It is not evidence that either pot makes money, and no money is moved between the pots on its results.

- long-term: value $47,947, cash $37,747, 12 positions, 0 proposals (live-test)
- swing: value $47,263, cash $14,178, 64 positions, 36 proposals (live-test)
- Trade journal: 56 closed swing trades of the 400 needed (learning.md)

| Pot | Side | Symbol | Shares | Limit | Stop | Target | Status | Why |
|---|---|---|---|---|---|---|---|---|
| swing | buy | IPAR | 2 | 138.29 | 129.47 | 153.0 | submitted | MONITOR (live-test): Score 66/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | SARO | 13 | 29.29 | 28.42 | 30.39 | submitted | MONITOR (live-test): Score 65/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | CHKP | 2 | 172.09 | 156.11 | 198.71 | submitted | MONITOR (live-test): Score 65/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | RYTM | 3 | 126.76 | 116.92 | 143.17 | submitted | MONITOR (live-test): Score 63/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking sign |
| swing | buy | FLUT | 5 | 68.73 | 65.46 | 73.08 | submitted | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | LIVN | 3 | 99.27 | 93.32 | 109.18 | submitted | MONITOR (live-test): Score 62/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | ALRM | 5 | 67.96 | 64.02 | 74.51 | submitted | MONITOR (live-test): Score 60/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | SHO | 28 | 13.24 | 12.61 | 14.28 | submitted | MONITOR (live-test): Score 57/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | GXO | 6 | 57.0 | 55.4 | 58.93 | submitted | MONITOR (live-test): Score 57/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | IEFA | 4 | 92.09 | 91.16 | 93.05 | submitted | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | BOBS | 19 | 19.7 | 17.57 | 23.25 | submitted | MONITOR (live-test): Score 56/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | SHOP | 2 | 163.55 | 153.39 | 177.06 | submitted | MONITOR (live-test): Score 56/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking sign |
| swing | buy | PRG | 8 | 45.16 | 41.57 | 51.13 | submitted | MONITOR (live-test): Score 54/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | MAS | 4 | 83.65 | 81.58 | 86.1 | submitted | MONITOR (live-test): Score 54/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | ESI | 12 | 30.91 | 30.1 | 31.47 | submitted | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | ALLE | 2 | 187.19 | 182.86 | 192.73 | submitted | MONITOR (live-test): Score 54/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | LH | 1 | 379.77 | 363.32 | 407.17 | submitted | MONITOR (live-test): Score 53/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | TSN | 6 | 63.11 | 60.99 | 66.23 | submitted | MONITOR (live-test): Score 52/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | USFD | 3 | 113.44 | 107.8 | 122.83 | submitted | MONITOR (live-test): Score 51/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | HLT | 1 | 366.91 | 352.42 | 390.7 | submitted | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | MIDD | 2 | 131.43 | 128.84 | 133.63 | held back: 20 new buys already sent tonight | MONITOR (live-test): Score 50/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | FWONK | 3 | 113.1 | 106.91 | 123.42 | held back: 20 new buys already sent tonight | MONITOR (live-test): Score 48/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | CALY | 21 | 18.08 | 17.58 | 18.6 | held back: 20 new buys already sent tonight | MONITOR (live-test): Score 46/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | ULS | 4 | 82.11 | 80.05 | 84.25 | held back: 20 new buys already sent tonight | MONITOR (live-test): Score 46/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | EGO | 12 | 30.65 | 29.82 | 31.08 | held back: 20 new buys already sent tonight | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | VIK | 3 | 102.11 | 95.82 | 112.27 | held back: 20 new buys already sent tonight | MONITOR (live-test): Score 45/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | RELX | 9 | 42.01 | 40.01 | 45.35 | held back: 20 new buys already sent tonight | MONITOR (live-test): Score 45/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | AHR | 6 | 62.34 | 59.28 | 67.44 | held back: 20 new buys already sent tonight | MONITOR (live-test): Score 44/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | ALKS | 7 | 53.99 | 49.94 | 60.46 | held back: 20 new buys already sent tonight | MONITOR (live-test): Score 44/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking sign |
| swing | buy | CGGR | 8 | 44.95 | 44.16 | 45.76 | held back: 20 new buys already sent tonight | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | LOW | 1 | 230.06 | 222.67 | 240.56 | held back: 20 new buys already sent tonight | MONITOR (live-test): Score 42/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | CAR | 2 | 139.69 | 131.54 | 149.92 | held back: 20 new buys already sent tonight | MONITOR (live-test): Score 41/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | R | 1 | 280.53 | 271.2 | 292.66 | held back: 20 new buys already sent tonight | MONITOR (live-test): Score 40/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | FTDR | 4 | 93.36 | 87.75 | 102.47 | held back: 20 new buys already sent tonight | MONITOR (live-test): Score 40/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | IHE | 3 | 106.8 | 103.54 | 111.8 | held back: 20 new buys already sent tonight | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | LLYVK | 3 | 114.96 | 109.31 | 124.36 | held back: 20 new buys already sent tonight | MONITOR (live-test): Score 39/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking sign |
