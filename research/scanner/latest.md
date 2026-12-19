# Scanner results

Close of 2026-12-18. Alpaca SIP daily prices, 3,131 instruments analysed. What the rules rank highest, not advice; nothing places an order.

## Long-Term scanner (months to years)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,975 | eligible in the universe snapshot |
| 2. filter: kind | 3,975 | kinds: stock, etf, commodity etf |
| 2. filter: price | 3,673 | price at least $10 |
| 2. filter: volume | 2,513 | at least $20M traded a day |
| 3. analyse | 2,408 | 252+ days of history, signals computed |
| 3b. company accounts | 0 | SEC unavailable today |
| 4. rank | 300 | equal weights (untested) |
| 5. risk check | 300 | portfolio checks added in phase 5 |

**Live test (owner decision D-045):** ranked by momentum alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | momentum |
|---|---|---|---|
| 1 | BWET | 100 | 100% |
| 2 | SLS | 100 | 100% |
| 3 | MRNA | 99 | 99% |
| 4 | AGL | 99 | 99% |
| 5 | ETON | 99 | 99% |
| 6 | CDNA | 98 | 98% |
| 7 | ERAS | 98 | 98% |
| 8 | SNDK | 98 | 98% |
| 9 | ATEX | 97 | 97% |
| 10 | KOD | 97 | 97% |
| 11 | TXG | 97 | 97% |
| 12 | TWST | 96 | 96% |
| 13 | ORKA | 96 | 96% |
| 14 | ABCL | 96 | 96% |
| 15 | SLN | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,975 | eligible in the universe snapshot |
| 2. filter: kind | 3,907 | kinds: stock, etf |
| 2. filter: price | 3,605 | price at least $10 |
| 2. filter: volume | 2,475 | at least $20M traded a day |
| 2. filter: volatility band | 2,077 | daily range 1% to 6% |
| 3. analyse | 2,045 | 200+ days of history, signals computed |
| 4. rank | 2,045 | equal weights (untested) |
| 5. risk check | 176 | 124 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | XERS | 100 | 100% |
| 2 | GDYN | 99 | 99% |
| 3 | SGRY | 99 | 99% |
| 4 | UPBD | 98 | 98% |
| 5 | VRDN | 97 | 97% |
| 6 | RSKD | 96 | 96% |
| 7 | ARDT | 95 | 95% |
| 8 | GKOS | 95 | 95% |
| 9 | CDNA | 94 | 94% |
| 10 | VCEL | 93 | 93% |
| 11 | PRCT | 92 | 92% |
| 12 | ALKS | 92 | 92% |
| 13 | CRTO | 91 | 91% |
| 14 | XNCR | 90 | 90% |
| 15 | TGLS | 90 | 90% |

## Cross-Asset scanner (months)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,975 | eligible in the universe snapshot |
| 2. filter: kind | 1,285 | kinds: etf, commodity etf |
| 2. filter: price | 1,285 | price at least $5 |
| 2. filter: volume | 1,285 | at least $5M traded a day |
| 3. analyse | 1,251 | 252+ days of history, signals computed |
| 4. rank | 1,251 | equal weights (untested) |
| 5. risk check | 1,251 | portfolio checks added in phase 5 |

**Not supported by evidence:** no signal has passed its test, so all count equally and the ranking is for information only.

| # | Symbol | Score | trend | momentum | low_volatility |
|---|---|---|---|---|---|
| 1 | HDV | 87 | 96% | 94% | 70% |
| 2 | FELV | 85 | 93% | 93% | 69% |
| 3 | IWD | 84 | 92% | 93% | 68% |
| 4 | VONV | 84 | 93% | 93% | 68% |
| 5 | IWX | 84 | 94% | 93% | 66% |
| 6 | LVHI | 84 | 88% | 91% | 73% |
| 7 | SCHD | 84 | 95% | 95% | 63% |
| 8 | IUS | 84 | 92% | 92% | 67% |
| 9 | DIVB | 84 | 97% | 95% | 59% |
| 10 | TVAL | 83 | 89% | 93% | 68% |
| 11 | DBMF | 83 | 91% | 85% | 73% |
| 12 | DGRO | 82 | 92% | 86% | 70% |
| 13 | IMCV | 82 | 90% | 90% | 66% |
| 14 | MKTN | 82 | 93% | 76% | 76% |
| 15 | MGV | 82 | 90% | 89% | 67% |

Run time 221s.
