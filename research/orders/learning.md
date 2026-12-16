# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-15: **79 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (20%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 79 | 9% | -4.76% | -10.7 | -3.35% | -1.23 | $-2,070 |
| control | 10 | 10% | -1.97% | -3.8 | -1.41% | -2.14 | $-70 |
| signal | 26 | 4% | -4.98% | -7.4 | -3.80% | -1.11 | $-458 |
| signal (before D-051) | 43 | 12% | -5.27% | -7.9 | -3.52% | -0.01 | $-1,542 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** Signal − comparison: -3.00% a trade. too early (10 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** Top half − bottom half: -4.14% a trade. too early (13 of the 30 trades needed in the smaller group)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: +2.37% a trade. too early (5 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 73 (92%), target 4 (5%), time stop or manual 2 (3%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
