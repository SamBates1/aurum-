# Scanner results

Close of 2026-12-10. Alpaca SIP daily prices, 3,139 instruments analysed. What the rules rank highest, not advice; nothing places an order.

## Long-Term scanner (months to years)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,961 | eligible in the universe snapshot |
| 2. filter: kind | 3,961 | kinds: stock, etf, commodity etf |
| 2. filter: price | 3,678 | price at least $10 |
| 2. filter: volume | 2,526 | at least $20M traded a day |
| 3. analyse | 2,423 | 252+ days of history, signals computed |
| 3b. company accounts | 0 | SEC unavailable today |
| 4. rank | 300 | equal weights (untested) |
| 5. risk check | 300 | portfolio checks added in phase 5 |

**Live test (owner decision D-045):** ranked by momentum alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | momentum |
|---|---|---|---|
| 1 | BWET | 100 | 100% |
| 2 | MRNA | 100 | 100% |
| 3 | AGL | 99 | 99% |
| 4 | ERAS | 99 | 99% |
| 5 | SLS | 99 | 99% |
| 6 | KOD | 98 | 98% |
| 7 | CDNA | 98 | 98% |
| 8 | TWST | 98 | 98% |
| 9 | ETON | 97 | 97% |
| 10 | SNDK | 97 | 97% |
| 11 | ORKA | 97 | 97% |
| 12 | TXG | 96 | 96% |
| 13 | ATEX | 96 | 96% |
| 14 | ABCL | 96 | 96% |
| 15 | SLN | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,961 | eligible in the universe snapshot |
| 2. filter: kind | 3,895 | kinds: stock, etf |
| 2. filter: price | 3,612 | price at least $10 |
| 2. filter: volume | 2,488 | at least $20M traded a day |
| 2. filter: volatility band | 1,948 | daily range 1% to 6% |
| 3. analyse | 1,925 | 200+ days of history, signals computed |
| 4. rank | 1,925 | equal weights (untested) |
| 5. risk check | 206 | 94 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | KOD | 100 | 100% |
| 2 | XERS | 100 | 100% |
| 3 | GDYN | 99 | 99% |
| 4 | VRDN | 98 | 98% |
| 5 | SGRY | 98 | 98% |
| 6 | GMAB | 97 | 97% |
| 7 | UPBD | 97 | 97% |
| 8 | XNCR | 97 | 97% |
| 9 | RSKD | 96 | 96% |
| 10 | APPN | 96 | 96% |
| 11 | LIND | 96 | 96% |
| 12 | VCEL | 95 | 95% |
| 13 | ARDT | 95 | 95% |
| 14 | SN | 94 | 94% |
| 15 | GKOS | 94 | 94% |

## Cross-Asset scanner (months)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,961 | eligible in the universe snapshot |
| 2. filter: kind | 1,269 | kinds: etf, commodity etf |
| 2. filter: price | 1,269 | price at least $5 |
| 2. filter: volume | 1,269 | at least $5M traded a day |
| 3. analyse | 1,231 | 252+ days of history, signals computed |
| 4. rank | 1,231 | equal weights (untested) |
| 5. risk check | 1,231 | portfolio checks added in phase 5 |

**Not supported by evidence:** no signal has passed its test, so all count equally and the ranking is for information only.

| # | Symbol | Score | trend | momentum | low_volatility |
|---|---|---|---|---|---|
| 1 | HDV | 88 | 97% | 94% | 72% |
| 2 | FELV | 86 | 94% | 93% | 70% |
| 3 | SCHD | 86 | 95% | 96% | 66% |
| 4 | LVHI | 85 | 92% | 91% | 73% |
| 5 | IWX | 85 | 93% | 94% | 68% |
| 6 | DIVB | 85 | 98% | 96% | 61% |
| 7 | IWD | 85 | 93% | 93% | 69% |
| 8 | VONV | 85 | 93% | 93% | 69% |
| 9 | IUS | 84 | 92% | 91% | 70% |
| 10 | TVAL | 84 | 89% | 93% | 70% |
| 11 | FDV | 83 | 93% | 91% | 66% |
| 12 | IFLO | 83 | 94% | 95% | 62% |
| 13 | QVAL | 83 | 96% | 96% | 58% |
| 14 | MGV | 83 | 91% | 90% | 69% |
| 15 | FDL | 83 | 93% | 92% | 64% |

Run time 164s.
