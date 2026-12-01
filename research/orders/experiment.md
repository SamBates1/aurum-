# Experiment: long-term vs swing (PAPER TRADING)

Prepared from the close of 2026-11-30. Mode: manual; paper orders ON.

Purpose (owner decision D-048, 11 Nov 2026): a test of ORDER HANDLING, and a labelled live test of two ranking signals that failed their backtest (EXP-051a). It is not evidence that either pot makes money, and no money is moved between the pots on its results.

- long-term: value $47,484, cash $37,457, 12 positions, 0 proposals (live-test)
- swing: value $48,826, cash $26,871, 5 positions, 9 proposals (live-test)
- Reconciliation differences: SNDK: Aurum's pots hold 1.2669, Alpaca shows 10.1352

| Pot | Side | Symbol | Shares | Limit | Stop | Target | Status | Why |
|---|---|---|---|---|---|---|---|---|
| swing | sell | GILD | 29 | - | - | - | proposed | time stop: held 28 days without reaching the target |
| swing | sell | RXO | 181 | - | - | - | proposed | time stop: held 28 days without reaching the target |
| swing | sell | MANH | 20 | - | - | - | proposed | time stop: held 28 days without reaching the target |
| swing | buy | SGRY | 184 | 26.49 | 25.65 | 27.9 | proposed | BUY (live-test): Score 100/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sig |
| swing | buy | GDYN | 268 | 14.64 | 13.11 | 17.19 | proposed | BUY (live-test): Score 100/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sig |
| swing | buy | VIA | 76 | 46.86 | 41.5 | 55.79 | proposed | BUY (live-test): Score 99/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | UPBD | 150 | 28.84 | 26.1 | 33.42 | proposed | BUY (live-test): Score 98/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | REPL | 126 | 24.68 | 21.44 | 30.09 | proposed | BUY (live-test): Score 98/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal f |
| swing | buy | CDNA | 42 | 79.91 | 70.18 | 96.13 | proposed | BUY (live-test): Score 98/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
