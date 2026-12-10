# Experiment: long-term vs swing (PAPER TRADING)

Prepared from the close of 2026-12-09. Mode: auto; paper orders ON.

Purpose (owner decision D-048, 11 Nov 2026): a test of ORDER HANDLING, and a labelled live test of two ranking signals that failed their backtest (EXP-051a). It is not evidence that either pot makes money, and no money is moved between the pots on its results.

- long-term: value $47,961, cash $37,747, 12 positions, 0 proposals (live-test)
- swing: value $47,496, cash $12,726, 60 positions, 38 proposals (live-test)
- Trade journal: 43 closed swing trades of the 400 needed (learning.md)

| Pot | Side | Symbol | Shares | Limit | Stop | Target | Status | Why |
|---|---|---|---|---|---|---|---|---|
| swing | buy | VCEL | 6 | 62.75 | 58.34 | 70.1 | blocked: price is 1371 minutes old (limit 30) | BUY (live-test): Score 96/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | CERT | 34 | 11.0 | 10.22 | 12.17 | blocked: price is 1371 minutes old (limit 30) | BUY (live-test): Score 91/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | KNSA | 3 | 111.88 | 103.0 | 126.67 | blocked: price is 1371 minutes old (limit 30) | BUY (live-test): Score 90/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal f |
| swing | buy | KVYO | 16 | 23.67 | 22.66 | 24.68 | blocked: price is 1371 minutes old (limit 30) | BUY (live-test): Score 90/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | EUFN | 10 | 38.09 | 37.62 | 38.55 | blocked: price is 1371 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | CROX | 2 | 157.91 | 152.57 | 164.55 | blocked: price is 1371 minutes old (limit 30) | BUY (live-test): Score 89/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | AVPT | 20 | 18.47 | 16.91 | 21.07 | blocked: price is 1371 minutes old (limit 30) | BUY (live-test): Score 88/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | RARE | 19 | 19.84 | 19.39 | 20.11 | blocked: price is 1371 minutes old (limit 30) | BUY (live-test): Score 84/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | CHKP | 2 | 177.08 | 172.08 | 182.02 | blocked: price is 1371 minutes old (limit 30) | BUY (live-test): Score 84/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | ICUI | 2 | 169.26 | 165.77 | 171.78 | blocked: price is 1371 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | G | 8 | 45.49 | 44.22 | 47.07 | blocked: price is 1371 minutes old (limit 30) | BUY (live-test): Score 81/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | BOBS | 19 | 20.2 | 19.26 | 21.35 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 78/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | PSN | 6 | 60.58 | 59.49 | 61.23 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 77/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking sign |
| swing | buy | STN | 4 | 91.27 | 87.3 | 97.37 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 76/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | HEI.A | 1 | 261.29 | 248.24 | 280.93 | blocked: price is 1371 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | PLMR | 2 | 172.59 | 162.17 | 189.95 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 75/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | PRVA | 14 | 26.48 | 24.64 | 29.55 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 74/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | TBBB | 5 | 66.72 | 63.81 | 71.05 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 74/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | TNL | 4 | 83.9 | 78.71 | 92.53 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 73/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | SFD | 20 | 18.68 | 18.35 | 19.02 | blocked: price is 1371 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | GXO | 6 | 58.73 | 55.38 | 64.11 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 73/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | RELX | 8 | 43.46 | 41.5 | 46.72 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 73/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking sign |
| swing | buy | LIVN | 3 | 100.62 | 94.59 | 110.68 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 72/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | TFX | 2 | 169.04 | 158.76 | 186.19 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 72/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | ALC | 5 | 75.36 | 72.48 | 79.89 | blocked: price is 1371 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | MAS | 4 | 85.91 | 81.59 | 92.9 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 70/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | SAIC | 2 | 164.29 | 148.89 | 189.95 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 70/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | AER | 2 | 178.53 | 169.67 | 193.3 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 70/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | TW | 2 | 130.03 | 124.76 | 138.36 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 69/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | CNH | 31 | 12.19 | 11.75 | 12.68 | blocked: price is 1371 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | IPAR | 2 | 139.47 | 130.54 | 154.36 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 69/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | FWONA | 3 | 110.27 | 105.17 | 118.76 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 68/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking sign |
| swing | buy | MORN | 1 | 244.08 | 227.55 | 271.48 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 67/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | SITE | 3 | 120.01 | 117.23 | 122.9 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 67/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | AAXJ | 3 | 102.62 | 99.02 | 107.45 | blocked: price is 1371 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | SARO | 12 | 29.81 | 28.44 | 31.98 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 66/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | POOL | 1 | 219.82 | 205.89 | 243.02 | blocked: price is 1371 minutes old (limit 30) | MONITOR (live-test): Score 64/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking  |
| swing | buy | FIVE | 1 | 199.36 | 181.87 | 225.92 | blocked: price is 1371 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
