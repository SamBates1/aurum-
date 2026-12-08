# Experiment: long-term vs swing (PAPER TRADING)

Prepared from the close of 2026-12-07. Mode: auto; paper orders ON.

Purpose (owner decision D-048, 11 Nov 2026): a test of ORDER HANDLING, and a labelled live test of two ranking signals that failed their backtest (EXP-051a). It is not evidence that either pot makes money, and no money is moved between the pots on its results.

- long-term: value $47,808, cash $37,747, 12 positions, 0 proposals (live-test)
- swing: value $48,637, cash $2,418, 61 positions, 9 proposals (live-test)
- Trade journal: 15 closed swing trades of the 400 needed (learning.md)

| Pot | Side | Symbol | Shares | Limit | Stop | Target | Status | Why |
|---|---|---|---|---|---|---|---|---|
| swing | sell | GMAB | 58 | - | - | - | blocked: price is 1119 minutes old (limit 30) | time stop: held 28 days without reaching the target |
| swing | sell | FIGS | 145 | - | - | - | blocked: price is 1119 minutes old (limit 30) | time stop: held 28 days without reaching the target |
| swing | buy | ATEN | 10 | 37.17 | 32.6 | 44.79 | blocked: price is 1119 minutes old (limit 30) | BUY (live-test): Score 95/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal f |
| swing | buy | VERX | 20 | 18.89 | 18.27 | 19.56 | blocked: price is 1119 minutes old (limit 30) | BUY (live-test): Score 93/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | ITOT | 2 | 158.61 | 156.54 | 160.32 | blocked: price is 1119 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | ACM | 4 | 87.11 | 81.1 | 96.68 | blocked: price is 1119 minutes old (limit 30) | WAIT (live-test): Score 84/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal  |
| swing | buy | SAIC | 2 | 168.64 | 153.86 | 193.28 | blocked: price is 1119 minutes old (limit 30) | BUY (live-test): Score 84/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | SHEL | 3 | 99.38 | 95.61 | 105.67 | blocked: price is 1119 minutes old (limit 30) | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | CBOE | 1 | 386.27 | 361.51 | 427.54 | blocked: price is 1119 minutes old (limit 30) | BUY (live-test): Score 83/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
