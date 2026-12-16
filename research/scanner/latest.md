# Scanner results

Close of 2026-12-15. Alpaca SIP daily prices, 3,131 instruments analysed. What the rules rank highest, not advice; nothing places an order.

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
| 4 | KOD | 99 | 99% |
| 5 | ERAS | 99 | 99% |
| 6 | SNDK | 98 | 98% |
| 7 | SLS | 98 | 98% |
| 8 | ETON | 98 | 98% |
| 9 | CDNA | 97 | 97% |
| 10 | TXG | 97 | 97% |
| 11 | TWST | 97 | 97% |
| 12 | ORKA | 96 | 96% |
| 13 | ATEX | 96 | 96% |
| 14 | MU | 96 | 96% |
| 15 | MXL | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,975 | eligible in the universe snapshot |
| 2. filter: kind | 3,907 | kinds: stock, etf |
| 2. filter: price | 3,605 | price at least $10 |
| 2. filter: volume | 2,475 | at least $20M traded a day |
| 2. filter: volatility band | 2,009 | daily range 1% to 6% |
| 3. analyse | 1,985 | 200+ days of history, signals computed |
| 4. rank | 1,985 | equal weights (untested) |
| 5. risk check | 194 | 106 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | KOD | 100 | 100% |
| 2 | XERS | 100 | 100% |
| 3 | SGRY | 98 | 98% |
| 4 | GDYN | 97 | 97% |
| 5 | VRDN | 97 | 97% |
| 6 | UPBD | 96 | 96% |
| 7 | XNCR | 96 | 96% |
| 8 | RSKD | 95 | 95% |
| 9 | ARDT | 95 | 95% |
| 10 | GKOS | 94 | 94% |
| 11 | GMAB | 94 | 94% |
| 12 | VCEL | 93 | 93% |
| 13 | CDNA | 92 | 92% |
| 14 | PRCT | 92 | 92% |
| 15 | HLF | 91 | 91% |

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
| 1 | HDV | 87 | 95% | 94% | 70% |
| 2 | SCHD | 84 | 92% | 95% | 64% |
| 3 | DIVB | 84 | 97% | 96% | 59% |
| 4 | LVHI | 84 | 87% | 92% | 72% |
| 5 | FFUT | 83 | 93% | 83% | 73% |
| 6 | IYK | 82 | 96% | 89% | 60% |
| 7 | DBMF | 82 | 88% | 84% | 73% |
| 8 | FELV | 81 | 81% | 93% | 69% |
| 9 | SDY | 81 | 93% | 86% | 65% |
| 10 | RSPH | 81 | 99% | 94% | 50% |
| 11 | DJD | 81 | 95% | 89% | 59% |
| 12 | IWX | 80 | 80% | 93% | 67% |
| 13 | KNG | 80 | 94% | 76% | 70% |
| 14 | NOBL | 80 | 94% | 83% | 63% |
| 15 | ICF | 80 | 92% | 81% | 65% |

Run time 226s.
