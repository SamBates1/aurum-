# Scanner results

Close of 2026-12-11. Alpaca SIP daily prices, 3,139 instruments analysed. What the rules rank highest, not advice; nothing places an order.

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
| 5 | KOD | 99 | 99% |
| 6 | SLS | 98 | 98% |
| 7 | SNDK | 98 | 98% |
| 8 | ETON | 98 | 98% |
| 9 | CDNA | 97 | 97% |
| 10 | TWST | 97 | 97% |
| 11 | ATEX | 97 | 97% |
| 12 | TXG | 96 | 96% |
| 13 | ORKA | 96 | 96% |
| 14 | ABCL | 96 | 96% |
| 15 | SLN | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,961 | eligible in the universe snapshot |
| 2. filter: kind | 3,895 | kinds: stock, etf |
| 2. filter: price | 3,612 | price at least $10 |
| 2. filter: volume | 2,488 | at least $20M traded a day |
| 2. filter: volatility band | 1,977 | daily range 1% to 6% |
| 3. analyse | 1,953 | 200+ days of history, signals computed |
| 4. rank | 1,953 | equal weights (untested) |
| 5. risk check | 198 | 102 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | KOD | 100 | 100% |
| 2 | XERS | 100 | 100% |
| 3 | SGRY | 99 | 99% |
| 4 | UPBD | 98 | 98% |
| 5 | GDYN | 98 | 98% |
| 6 | VRDN | 97 | 97% |
| 7 | GMAB | 97 | 97% |
| 8 | RSKD | 96 | 96% |
| 9 | TGLS | 96 | 96% |
| 10 | VCEL | 96 | 96% |
| 11 | LIND | 95 | 95% |
| 12 | CDNA | 95 | 95% |
| 13 | XNCR | 94 | 94% |
| 14 | ARDT | 94 | 94% |
| 15 | ENOV | 93 | 93% |

## Cross-Asset scanner (months)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,961 | eligible in the universe snapshot |
| 2. filter: kind | 1,269 | kinds: etf, commodity etf |
| 2. filter: price | 1,269 | price at least $5 |
| 2. filter: volume | 1,269 | at least $5M traded a day |
| 3. analyse | 1,232 | 252+ days of history, signals computed |
| 4. rank | 1,232 | equal weights (untested) |
| 5. risk check | 1,232 | portfolio checks added in phase 5 |

**Not supported by evidence:** no signal has passed its test, so all count equally and the ranking is for information only.

| # | Symbol | Score | trend | momentum | low_volatility |
|---|---|---|---|---|---|
| 1 | JMMF | 93 | 88% | - | 98% |
| 2 | HDV | 87 | 96% | 94% | 71% |
| 3 | FELV | 86 | 93% | 93% | 70% |
| 4 | SCHD | 85 | 95% | 95% | 66% |
| 5 | LVHI | 85 | 92% | 91% | 73% |
| 6 | IWX | 85 | 93% | 93% | 68% |
| 7 | VONV | 85 | 93% | 92% | 69% |
| 8 | IWD | 85 | 93% | 92% | 69% |
| 9 | IUS | 84 | 92% | 91% | 70% |
| 10 | DIVB | 84 | 98% | 96% | 60% |
| 11 | IFLO | 84 | 94% | 94% | 62% |
| 12 | MGV | 83 | 90% | 90% | 69% |
| 13 | FDV | 83 | 92% | 90% | 66% |
| 14 | DGRO | 83 | 93% | 86% | 70% |
| 15 | TVAL | 82 | 85% | 93% | 70% |

Run time 270s.
