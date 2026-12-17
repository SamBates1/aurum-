# Scanner results

Close of 2026-12-16. Alpaca SIP daily prices, 3,131 instruments analysed. What the rules rank highest, not advice; nothing places an order.

## Long-Term scanner (months to years)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,975 | eligible in the universe snapshot |
| 2. filter: kind | 3,975 | kinds: stock, etf, commodity etf |
| 2. filter: price | 3,673 | price at least $10 |
| 2. filter: volume | 2,513 | at least $20M traded a day |
| 3. analyse | 2,406 | 252+ days of history, signals computed |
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
| 6 | SNDK | 98 | 98% |
| 7 | ETON | 98 | 98% |
| 8 | CDNA | 98 | 98% |
| 9 | SLS | 97 | 97% |
| 10 | ATEX | 97 | 97% |
| 11 | TXG | 97 | 97% |
| 12 | TWST | 96 | 96% |
| 13 | ORKA | 96 | 96% |
| 14 | ABCL | 96 | 96% |
| 15 | MU | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,975 | eligible in the universe snapshot |
| 2. filter: kind | 3,907 | kinds: stock, etf |
| 2. filter: price | 3,605 | price at least $10 |
| 2. filter: volume | 2,475 | at least $20M traded a day |
| 2. filter: volatility band | 2,047 | daily range 1% to 6% |
| 3. analyse | 2,018 | 200+ days of history, signals computed |
| 4. rank | 2,018 | equal weights (untested) |
| 5. risk check | 179 | 121 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | KOD | 100 | 100% |
| 2 | XERS | 99 | 99% |
| 3 | SGRY | 98 | 98% |
| 4 | VRDN | 98 | 98% |
| 5 | UPBD | 97 | 97% |
| 6 | GDYN | 96 | 96% |
| 7 | GKOS | 95 | 95% |
| 8 | ARDT | 95 | 95% |
| 9 | RSKD | 94 | 94% |
| 10 | CDNA | 94 | 94% |
| 11 | TGLS | 93 | 93% |
| 12 | XNCR | 92 | 92% |
| 13 | VCEL | 92 | 92% |
| 14 | HLF | 91 | 91% |
| 15 | FCN | 90 | 90% |

## Cross-Asset scanner (months)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,975 | eligible in the universe snapshot |
| 2. filter: kind | 1,285 | kinds: etf, commodity etf |
| 2. filter: price | 1,285 | price at least $5 |
| 2. filter: volume | 1,285 | at least $5M traded a day |
| 3. analyse | 1,250 | 252+ days of history, signals computed |
| 4. rank | 1,250 | equal weights (untested) |
| 5. risk check | 1,250 | portfolio checks added in phase 5 |

**Not supported by evidence:** no signal has passed its test, so all count equally and the ranking is for information only.

| # | Symbol | Score | trend | momentum | low_volatility |
|---|---|---|---|---|---|
| 1 | HDV | 87 | 95% | 95% | 70% |
| 2 | SCHD | 84 | 93% | 96% | 64% |
| 3 | DIVB | 84 | 96% | 96% | 59% |
| 4 | DBMF | 84 | 93% | 86% | 73% |
| 5 | LVHI | 84 | 87% | 92% | 73% |
| 6 | FFUT | 84 | 95% | 84% | 72% |
| 7 | FELV | 83 | 86% | 94% | 69% |
| 8 | IWX | 82 | 86% | 94% | 68% |
| 9 | IYK | 82 | 95% | 91% | 60% |
| 10 | MKTN | 82 | 96% | 73% | 76% |
| 11 | VONV | 82 | 83% | 93% | 68% |
| 12 | IWD | 82 | 83% | 93% | 69% |
| 13 | KNG | 82 | 94% | 80% | 70% |
| 14 | SDY | 81 | 92% | 87% | 65% |
| 15 | DJD | 81 | 94% | 90% | 59% |

Run time 222s.
