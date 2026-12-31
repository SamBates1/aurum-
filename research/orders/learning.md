# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-30: **110 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (28%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 110 | 18% | -3.03% | -4.3 | -2.35% | -0.77 | $-937 |
| control | 13 | 31% | +0.89% | 0.5 | +0.58% | -1.28 | $+44 |
| signal | 37 | 11% | -3.77% | -4.0 | -3.52% | -0.83 | $-468 |
| signal (before D-051) | 60 | 20% | -3.42% | -3.2 | -2.27% | +0.36 | $-513 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** Signal − comparison: -4.67% a trade. too early (13 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** Top half − bottom half: -0.60% a trade. too early (18 of the 30 trades needed in the smaller group)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: +0.51% a trade. too early (5 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 91 (83%), target 15 (14%), time stop or manual 4 (4%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
