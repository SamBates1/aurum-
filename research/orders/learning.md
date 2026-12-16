# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-15: **89 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (22%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 89 | 8% | -5.07% | -12.2 | -3.52% | -1.21 | $-2,314 |
| control | 10 | 10% | -1.97% | -3.8 | -1.41% | -2.14 | $-70 |
| signal | 30 | 3% | -5.24% | -8.6 | -3.91% | -1.10 | $-530 |
| signal (before D-051) | 49 | 10% | -5.59% | -9.1 | -3.70% | -0.01 | $-1,713 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** Signal − comparison: -3.27% a trade. too early (10 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** Top half − bottom half: -2.41% a trade. too early (15 of the 30 trades needed in the smaller group)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: +2.68% a trade. too early (5 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 83 (93%), target 4 (4%), time stop or manual 2 (2%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
