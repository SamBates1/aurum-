# Experiment: long-term vs swing (PAPER TRADING)

Prepared from the close of 2026-12-08. Mode: auto; paper orders ON.

Purpose (owner decision D-048, 11 Nov 2026): a test of ORDER HANDLING, and a labelled live test of two ranking signals that failed their backtest (EXP-051a). It is not evidence that either pot makes money, and no money is moved between the pots on its results.

- long-term: value $48,056, cash $37,747, 12 positions, 0 proposals (live-test)
- swing: value $48,198, cash $8,098, 61 positions, 24 proposals (live-test)
- Trade journal: 22 closed swing trades of the 400 needed (learning.md)

| Pot | Side | Symbol | Shares | Limit | Stop | Target | Status | Why |
|---|---|---|---|---|---|---|---|---|
| swing | buy | GMAB | 6 | 57.3 | 51.6 | 66.81 | blocked: price is 1263 minutes old (limit 30) | BUY (live-test): Score 98/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | CROX | 2 | 158.76 | 152.49 | 167.04 | blocked: price is 1263 minutes old (limit 30) | BUY (live-test): Score 88/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | ACM | 4 | 85.91 | 81.25 | 93.21 | blocked: price is 1263 minutes old (limit 30) | BUY (live-test): Score 84/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | G | 8 | 46.61 | 44.41 | 50.05 | blocked: price is 1263 minutes old (limit 30) | BUY (live-test): Score 84/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | FNDA | 10 | 35.23 | 34.85 | 35.54 | blocked: price is 1263 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | SAIC | 2 | 168.73 | 153.65 | 193.85 | blocked: price is 1263 minutes old (limit 30) | BUY (live-test): Score 82/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | NXST | 1 | 218.86 | 213.28 | 223.65 | blocked: price is 1263 minutes old (limit 30) | BUY (live-test): Score 82/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | HAS | 3 | 117.91 | 115.61 | 120.02 | blocked: price is 1263 minutes old (limit 30) | BUY (live-test): Score 81/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | EXLS | 8 | 46.22 | 43.32 | 51.06 | blocked: price is 1263 minutes old (limit 30) | BUY (live-test): Score 80/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | BIDU | 6 | 63.33 | 59.46 | 69.08 | blocked: price is 1263 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | RARE | 20 | 18.83 | 18.2 | 19.47 | blocked: price is 1263 minutes old (limit 30) | MONITOR (live-test): Score 79/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | TNL | 4 | 83.5 | 78.29 | 92.19 | blocked: price is 1263 minutes old (limit 30) | MONITOR (live-test): Score 78/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | BILL | 6 | 62.2 | 60.3 | 65.36 | blocked: price is 1263 minutes old (limit 30) | MONITOR (live-test): Score 78/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | PRVA | 14 | 26.62 | 24.67 | 29.87 | blocked: price is 1263 minutes old (limit 30) | MONITOR (live-test): Score 78/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | RIO | 4 | 80.53 | 76.39 | 87.37 | blocked: price is 1263 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | STN | 4 | 90.8 | 87.33 | 95.99 | blocked: price is 1263 minutes old (limit 30) | MONITOR (live-test): Score 76/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | PLMR | 2 | 171.3 | 160.75 | 188.88 | blocked: price is 1263 minutes old (limit 30) | MONITOR (live-test): Score 76/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | VVV | 9 | 39.22 | 37.6 | 41.28 | blocked: price is 1263 minutes old (limit 30) | MONITOR (live-test): Score 76/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | IPAR | 2 | 142.22 | 133.24 | 157.19 | blocked: price is 1263 minutes old (limit 30) | MONITOR (live-test): Score 74/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | STRA | 7 | 51.41 | 49.62 | 53.44 | blocked: price is 1263 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | PSN | 6 | 59.49 | 54.68 | 67.51 | blocked: price is 1263 minutes old (limit 30) | MONITOR (live-test): Score 74/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | A | 2 | 185.36 | 173.52 | 205.09 | blocked: price is 1263 minutes old (limit 30) | MONITOR (live-test): Score 74/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | GEHC | 4 | 83.25 | 81.27 | 85.68 | blocked: price is 1263 minutes old (limit 30) | MONITOR (live-test): Score 73/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | IYW | 1 | 219.4 | 201.01 | 250.06 | blocked: price is 1263 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
