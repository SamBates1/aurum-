# Scanner results

Close of 2026-12-09. Alpaca SIP daily prices, 3,139 instruments analysed. What the rules rank highest, not advice; nothing places an order.

## Long-Term scanner (months to years)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,961 | eligible in the universe snapshot |
| 2. filter: kind | 3,961 | kinds: stock, etf, commodity etf |
| 2. filter: price | 3,678 | price at least $10 |
| 2. filter: volume | 2,526 | at least $20M traded a day |
| 3. analyse | 2,422 | 252+ days of history, signals computed |
| 3b. company accounts | 0 | SEC unavailable today |
| 4. rank | 300 | equal weights (untested) |
| 5. risk check | 300 | portfolio checks added in phase 5 |

**Live test (owner decision D-045):** ranked by momentum alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | momentum |
|---|---|---|---|
| 1 | BWET | 100 | 100% |
| 2 | MRNA | 100 | 100% |
| 3 | AGL | 99 | 99% |
| 4 | SLS | 99 | 99% |
| 5 | ERAS | 99 | 99% |
| 6 | CDNA | 98 | 98% |
| 7 | TWST | 98 | 98% |
| 8 | KOD | 98 | 98% |
| 9 | ATEX | 97 | 97% |
| 10 | ETON | 97 | 97% |
| 11 | SNDK | 97 | 97% |
| 12 | TXG | 96 | 96% |
| 13 | ABCL | 96 | 96% |
| 14 | AXTI | 96 | 96% |
| 15 | ORKA | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,961 | eligible in the universe snapshot |
| 2. filter: kind | 3,895 | kinds: stock, etf |
| 2. filter: price | 3,612 | price at least $10 |
| 2. filter: volume | 2,488 | at least $20M traded a day |
| 2. filter: volatility band | 1,982 | daily range 1% to 6% |
| 3. analyse | 1,959 | 200+ days of history, signals computed |
| 4. rank | 1,959 | equal weights (untested) |
| 5. risk check | 217 | 83 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | KOD | 100 | 100% |
| 2 | XERS | 100 | 100% |
| 3 | GDYN | 99 | 99% |
| 4 | SGRY | 99 | 99% |
| 5 | GMAB | 98 | 98% |
| 6 | VRDN | 98 | 98% |
| 7 | UPBD | 98 | 98% |
| 8 | RSKD | 97 | 97% |
| 9 | CDNA | 97 | 97% |
| 10 | XNCR | 96 | 96% |
| 11 | VCEL | 96 | 96% |
| 12 | VIA | 96 | 96% |
| 13 | APPN | 96 | 96% |
| 14 | LIND | 95 | 95% |
| 15 | RBLX | 95 | 95% |

## Cross-Asset scanner (months)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,961 | eligible in the universe snapshot |
| 2. filter: kind | 1,269 | kinds: etf, commodity etf |
| 2. filter: price | 1,269 | price at least $5 |
| 2. filter: volume | 1,269 | at least $5M traded a day |
| 3. analyse | 1,230 | 252+ days of history, signals computed |
| 4. rank | 1,230 | equal weights (untested) |
| 5. risk check | 1,230 | portfolio checks added in phase 5 |

**Not supported by evidence:** no signal has passed its test, so all count equally and the ranking is for information only.

| # | Symbol | Score | trend | momentum | low_volatility |
|---|---|---|---|---|---|
| 1 | HDV | 87 | 96% | 94% | 72% |
| 2 | FELV | 86 | 94% | 93% | 71% |
| 3 | SCHD | 86 | 96% | 95% | 66% |
| 4 | IWD | 86 | 93% | 93% | 70% |
| 5 | IWX | 86 | 94% | 94% | 69% |
| 6 | VONV | 86 | 94% | 93% | 70% |
| 7 | LVHI | 85 | 92% | 90% | 73% |
| 8 | TVAL | 85 | 91% | 93% | 71% |
| 9 | IUS | 85 | 92% | 92% | 71% |
| 10 | IFLO | 85 | 95% | 95% | 64% |
| 11 | DIVB | 84 | 98% | 96% | 59% |
| 12 | DFLV | 84 | 89% | 92% | 71% |
| 13 | PVAL | 83 | 89% | 91% | 70% |
| 14 | FDL | 83 | 93% | 92% | 64% |
| 15 | MGV | 83 | 91% | 89% | 68% |

Run time 199s.
