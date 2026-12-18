# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-17: **94 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (24%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 94 | 9% | -4.83% | -10.4 | -3.53% | -1.14 | $-1,637 |
| control | 10 | 10% | -1.97% | -3.8 | -1.41% | -2.14 | $-70 |
| signal | 32 | 3% | -5.20% | -8.9 | -4.29% | -1.10 | $-563 |
| signal (before D-051) | 52 | 12% | -5.15% | -7.0 | -3.48% | +0.35 | $-1,004 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** Signal − comparison: -3.23% a trade. too early (10 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** Top half − bottom half: -1.93% a trade. too early (16 of the 30 trades needed in the smaller group)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: +2.42% a trade. too early (5 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 87 (93%), target 5 (5%), time stop or manual 2 (2%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
