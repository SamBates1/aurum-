# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-07: **15 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (4%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 15 | 27% | -3.66% | -2.4 | -2.66% | -0.60 | $-1,893 |
| control | 1 | 0% | -1.72% | nan | -1.72% | -1.08 | $-6 |
| signal | 1 | 0% | -2.78% | nan | -2.78% | -1.68 | $-10 |
| signal (before D-051) | 13 | 31% | -3.88% | -2.2 | -2.72% | -0.46 | $-1,877 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** too early (1 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** too early (no signal trades with a recorded score)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: -5.32% a trade. too early (3 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 11 (73%), time stop or manual 3 (20%), target 1 (7%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
