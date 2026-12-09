# Experiment: long-term vs swing (PAPER TRADING)

Prepared from the close of 2026-12-08. Mode: auto; paper orders ON.

Purpose (owner decision D-048, 11 Nov 2026): a test of ORDER HANDLING, and a labelled live test of two ranking signals that failed their backtest (EXP-051a). It is not evidence that either pot makes money, and no money is moved between the pots on its results.

- long-term: value $47,773, cash $37,747, 12 positions, 0 proposals (live-test)
- swing: value $48,416, cash $2,722, 60 positions, 9 proposals (live-test)
- Trade journal: 16 closed swing trades of the 400 needed (learning.md)

| Pot | Side | Symbol | Shares | Limit | Stop | Target | Status | Why |
|---|---|---|---|---|---|---|---|---|
| swing | sell | GMAB | 58 | - | - | - | submitted | time stop: held 29 days without reaching the target |
| swing | sell | FIGS | 145 | - | - | - | submitted | time stop: held 29 days without reaching the target |
| swing | buy | APPN | 6 | 57.76 | 50.51 | 69.84 | submitted | BUY (live-test): Score 97/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | ATEN | 9 | 40.78 | 35.72 | 49.23 | submitted | WAIT (live-test): Score 96/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal  |
| swing | buy | LIND | 9 | 40.83 | 37.16 | 46.94 | submitted | BUY (live-test): Score 95/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | RBLX | 5 | 69.42 | 60.54 | 84.2 | submitted | WAIT (live-test): Score 95/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal  |
| swing | buy | VERX | 21 | 18.62 | 16.92 | 21.46 | submitted | BUY (live-test): Score 94/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | KVYO | 16 | 24.14 | 22.66 | 26.09 | submitted | BUY (live-test): Score 91/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | MLPX | 5 | 74.62 | 72.46 | 77.92 | submitted | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
