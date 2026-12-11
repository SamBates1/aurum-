# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-10: **44 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (11%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 44 | 18% | -3.72% | -5.4 | -2.62% | -0.79 | $-2,179 |
| control | 4 | 25% | -0.89% | -1.2 | -0.41% | -0.51 | $-11 |
| signal | 12 | 0% | -5.16% | -4.8 | -4.43% | -1.38 | $-231 |
| signal (before D-051) | 28 | 25% | -3.50% | -3.7 | -2.15% | -0.34 | $-1,937 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** Signal − comparison: -4.27% a trade. too early (4 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** Top half − bottom half: -3.98% a trade. too early (6 of the 30 trades needed in the smaller group)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: -0.18% a trade. too early (6 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 37 (84%), time stop or manual 5 (11%), target 2 (5%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
