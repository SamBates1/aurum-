# Experiment: long-term vs swing (PAPER TRADING)

Prepared from the close of 2026-12-03. Mode: manual; paper orders ON.

Purpose (owner decision D-048, 11 Nov 2026): a test of ORDER HANDLING, and a labelled live test of two ranking signals that failed their backtest (EXP-051a). It is not evidence that either pot makes money, and no money is moved between the pots on its results.

- long-term: value $47,763, cash $37,457, 12 positions, 0 proposals (live-test)
- swing: value $49,333, cash $27,218, 6 positions, 2 proposals (live-test)
- Reconciliation differences: SNDK: Aurum's pots hold 1.2669, Alpaca shows 10.1352

| Pot | Side | Symbol | Shares | Limit | Stop | Target | Status | Why |
|---|---|---|---|---|---|---|---|---|
| swing | buy | SGRY | 186 | 26.54 | 25.73 | 27.89 | proposed | BUY (live-test): Score 100/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sig |
| swing | buy | REPL | 139 | 26.02 | 23.05 | 30.98 | proposed | BUY (live-test): Score 98/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
