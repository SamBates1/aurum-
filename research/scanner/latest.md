# Scanner results

Close of 2026-12-14. Alpaca SIP daily prices, 3,131 instruments analysed. What the rules rank highest, not advice; nothing places an order.

## Long-Term scanner (months to years)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,975 | eligible in the universe snapshot |
| 2. filter: kind | 3,975 | kinds: stock, etf, commodity etf |
| 2. filter: price | 3,673 | price at least $10 |
| 2. filter: volume | 2,513 | at least $20M traded a day |
| 3. analyse | 2,405 | 252+ days of history, signals computed |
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
| 6 | CDNA | 98 | 98% |
| 7 | SLS | 98 | 98% |
| 8 | SNDK | 98 | 98% |
| 9 | ATEX | 97 | 97% |
| 10 | ETON | 97 | 97% |
| 11 | TXG | 97 | 97% |
| 12 | TWST | 96 | 96% |
| 13 | ORKA | 96 | 96% |
| 14 | MXL | 96 | 96% |
| 15 | ABCL | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,975 | eligible in the universe snapshot |
| 2. filter: kind | 3,907 | kinds: stock, etf |
| 2. filter: price | 3,605 | price at least $10 |
| 2. filter: volume | 2,475 | at least $20M traded a day |
| 2. filter: volatility band | 1,989 | daily range 1% to 6% |
| 3. analyse | 1,965 | 200+ days of history, signals computed |
| 4. rank | 1,965 | equal weights (untested) |
| 5. risk check | 204 | 96 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | KOD | 100 | 100% |
| 2 | XERS | 100 | 100% |
| 3 | SGRY | 99 | 99% |
| 4 | VRDN | 98 | 98% |
| 5 | GDYN | 97 | 97% |
| 6 | UPBD | 97 | 97% |
| 7 | RSKD | 96 | 96% |
| 8 | ARDT | 96 | 96% |
| 9 | XNCR | 96 | 96% |
| 10 | CDNA | 95 | 95% |
| 11 | GMAB | 95 | 95% |
| 12 | LIND | 94 | 94% |
| 13 | VCEL | 94 | 94% |
| 14 | ENOV | 93 | 93% |
| 15 | GKOS | 92 | 92% |

## Cross-Asset scanner (months)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,975 | eligible in the universe snapshot |
| 2. filter: kind | 1,285 | kinds: etf, commodity etf |
| 2. filter: price | 1,285 | price at least $5 |
| 2. filter: volume | 1,285 | at least $5M traded a day |
| 3. analyse | 1,249 | 252+ days of history, signals computed |
| 4. rank | 1,249 | equal weights (untested) |
| 5. risk check | 1,249 | portfolio checks added in phase 5 |

**Not supported by evidence:** no signal has passed its test, so all count equally and the ranking is for information only.

| # | Symbol | Score | trend | momentum | low_volatility |
|---|---|---|---|---|---|
| 1 | HDV | 87 | 96% | 94% | 71% |
| 2 | LVHI | 85 | 92% | 92% | 72% |
| 3 | FELV | 85 | 92% | 93% | 70% |
| 4 | SCHD | 85 | 94% | 95% | 64% |
| 5 | IWX | 84 | 92% | 94% | 68% |
| 6 | DIVB | 84 | 97% | 95% | 59% |
| 7 | VONV | 84 | 90% | 93% | 68% |
| 8 | IWD | 84 | 90% | 93% | 69% |
| 9 | FFUT | 83 | 92% | 86% | 73% |
| 10 | IUS | 83 | 87% | 92% | 69% |
| 11 | DGRO | 82 | 91% | 86% | 70% |
| 12 | SDY | 82 | 94% | 87% | 66% |
| 13 | DBMF | 82 | 88% | 85% | 73% |
| 14 | FDV | 82 | 90% | 91% | 65% |
| 15 | IYK | 82 | 96% | 90% | 60% |

Run time 182s.
