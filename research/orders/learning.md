# What the swing trades say so far (PAPER TRADING, D-051)

2026-12-31: **113 closed trades** of the 400 needed to tell a 1%-a-trade edge from luck (28%). Results are per trade, after Alpaca's fills; costs are not modelled.

| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |
|---|---|---|---|---|---|---|---|
| All | 113 | 18% | -3.13% | -4.6 | -2.55% | -0.78 | $-1,000 |
| control | 13 | 31% | +0.89% | 0.5 | +0.58% | -1.28 | $+44 |
| signal | 38 | 11% | -3.86% | -4.2 | -3.63% | -0.84 | $-483 |
| signal (before D-051) | 62 | 19% | -3.52% | -3.4 | -2.54% | +0.36 | $-561 |

## The questions (fixed in advance)

1. **Do the signal's picks beat random picks with the same exits?** Signal − comparison: -4.75% a trade. too early (13 of the 30 trades needed in the smaller group)
2. **Does a higher score do better?** Top half − bottom half: -0.75% a trade. too early (19 of the 30 trades needed in the smaller group)
3. **Do entries filled after a drop below the planned zone do worse?** Below the zone − inside it: +0.61% a trade. too early (5 of the 30 trades needed in the smaller group)
4. **How do trades end?** stop 94 (83%), target 15 (13%), time stop or manual 4 (4%)

Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, market state) are there to test later ideas on new data, not to pick filters from this table.
