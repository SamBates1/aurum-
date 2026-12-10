# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-09: **25 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (6%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 25 | 28% | -3.56% | -3.2 | -2.77% | -0.44 | $-1,904 |
| control | 2 | 50% | -0.19% | -0.1 | -0.44% | +0.07 | $-0 |
| signal | 3 | 0% | -8.07% | -3.0 | -8.41% | -1.24 | $-91 |
| signal (before D-051) | 20 | 30% | -3.22% | -2.6 | -2.16% | -0.34 | $-1,813 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** Signal − comparison: -7.89% a trade. too early (2 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** Top half − bottom half: +nan% a trade. too early (1 of the 30 trades needed in the smaller group)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: -1.62% a trade. too early (4 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 18 (72%), time stop or manual 5 (20%), target 2 (8%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
