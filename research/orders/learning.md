# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-09: **43 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (11%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 43 | 19% | -3.59% | -5.2 | -3.21% | -0.79 | $-2,146 |
| control | 4 | 25% | -0.89% | -1.2 | -1.14% | -0.51 | $-11 |
| signal | 12 | 0% | -5.16% | -4.8 | -5.41% | -1.38 | $-231 |
| signal (before D-051) | 27 | 26% | -3.30% | -3.5 | -2.54% | -0.34 | $-1,904 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** Signal − comparison: -4.27% a trade. too early (4 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** Top half − bottom half: -3.98% a trade. too early (6 of the 30 trades needed in the smaller group)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: -0.32% a trade. too early (6 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 36 (84%), time stop or manual 5 (12%), target 2 (5%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
