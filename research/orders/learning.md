# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-14: **71 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (18%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 71 | 10% | -4.55% | -9.5 | -3.35% | -1.25 | $-1,890 |
| control | 9 | 11% | -1.77% | -3.3 | -1.43% | -2.26 | $-56 |
| signal | 23 | 4% | -4.79% | -6.5 | -3.88% | -1.12 | $-400 |
| signal (before D-051) | 39 | 13% | -5.05% | -7.1 | -3.48% | -0.01 | $-1,433 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** Signal − comparison: -3.02% a trade. too early (9 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** Top half − bottom half: -5.05% a trade. too early (11 of the 30 trades needed in the smaller group)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: +2.16% a trade. too early (5 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 65 (92%), target 4 (6%), time stop or manual 2 (3%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
