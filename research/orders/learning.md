# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-21: **99 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (25%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 99 | 11% | -4.47% | -9.3 | -3.43% | -1.02 | $-1,598 |
| control | 11 | 18% | -1.19% | -1.3 | -1.00% | -1.82 | $-50 |
| signal | 35 | 6% | -4.80% | -7.7 | -4.29% | -1.00 | $-567 |
| signal (before D-051) | 53 | 13% | -4.94% | -6.6 | -3.38% | +0.35 | $-981 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** Signal − comparison: -3.60% a trade. too early (11 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** Top half − bottom half: -1.15% a trade. too early (17 of the 30 trades needed in the smaller group)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: +2.03% a trade. too early (5 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 89 (90%), target 8 (8%), time stop or manual 2 (2%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
