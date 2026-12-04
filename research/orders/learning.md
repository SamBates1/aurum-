# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-03: **10 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (2%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 10 | 40% | -3.54% | -1.7 | -2.27% | -0.40 | $-1,452 |
| signal (before D-051) | 10 | 40% | -3.54% | -1.7 | -2.27% | -0.40 | $-1,452 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** too early (0 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** too early (no signal trades with a recorded score)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: -6.26% a trade. too early (3 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 6 (60%), time stop or manual 3 (30%), target 1 (10%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
