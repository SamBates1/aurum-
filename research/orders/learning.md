# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-11: **56 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (14%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 56 | 16% | -4.27% | -6.8 | -3.16% | -1.15 | $-2,813 |
| control | 6 | 17% | -1.48% | -2.2 | -1.16% | -2.89 | $-30 |
| signal | 16 | 6% | -4.91% | -4.9 | -4.09% | -1.15 | $-289 |
| signal (before D-051) | 34 | 21% | -4.46% | -5.0 | -3.07% | -0.34 | $-2,494 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** Signal − comparison: -3.43% a trade. too early (6 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** Top half − bottom half: -5.19% a trade. too early (8 of the 30 trades needed in the smaller group)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: +0.47% a trade. too early (7 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 48 (86%), time stop or manual 5 (9%), target 3 (5%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
