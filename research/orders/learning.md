# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-29: **107 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (27%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 107 | 16% | -3.80% | -6.9 | -3.05% | -0.83 | $-1,200 |
| control | 13 | 31% | +0.89% | 0.5 | +0.58% | -1.28 | $+44 |
| signal | 36 | 8% | -4.41% | -6.1 | -4.05% | -0.93 | $-537 |
| signal (before D-051) | 58 | 17% | -4.47% | -5.8 | -3.24% | +0.36 | $-706 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** Signal − comparison: -5.30% a trade. too early (13 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** Top half − bottom half: -1.89% a trade. too early (18 of the 30 trades needed in the smaller group)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: +1.32% a trade. too early (5 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 91 (85%), target 12 (11%), time stop or manual 4 (4%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
