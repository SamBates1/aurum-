# Scanner results

Close of 2026-12-17. Alpaca SIP daily prices, 3,131 instruments analysed. What the rules rank highest, not advice; nothing places an order.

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
| 5 | KOD | 99 | 99% |
| 6 | ETON | 98 | 98% |
| 7 | ERAS | 98 | 98% |
| 8 | CDNA | 98 | 98% |
| 9 | SNDK | 97 | 97% |
| 10 | ATEX | 97 | 97% |
| 11 | TWST | 97 | 97% |
| 12 | TXG | 96 | 96% |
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
| 2. filter: volatility band | 2,075 | daily range 1% to 6% |
| 3. analyse | 2,041 | 200+ days of history, signals computed |
| 4. rank | 2,041 | equal weights (untested) |
| 5. risk check | 162 | 138 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | XERS | 100 | 100% |
| 2 | UPBD | 99 | 99% |
| 3 | SGRY | 99 | 99% |
| 4 | GDYN | 98 | 98% |
| 5 | VRDN | 97 | 97% |
| 6 | ARDT | 96 | 96% |
| 7 | RSKD | 95 | 95% |
| 8 | CDNA | 95 | 95% |
| 9 | XNCR | 94 | 94% |
| 10 | GKOS | 94 | 94% |
| 11 | ALKS | 93 | 93% |
| 12 | CRTO | 92 | 92% |
| 13 | VCEL | 92 | 92% |
| 14 | TGLS | 91 | 91% |
| 15 | PRCT | 88 | 88% |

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
| 1 | HDV | 87 | 95% | 95% | 71% |
| 2 | FELV | 85 | 92% | 93% | 69% |
| 3 | LVHI | 85 | 88% | 92% | 73% |
| 4 | SCHD | 84 | 94% | 96% | 64% |
| 5 | IWD | 84 | 91% | 93% | 69% |
| 6 | IWX | 84 | 92% | 93% | 67% |
| 7 | VONV | 84 | 92% | 93% | 68% |
| 8 | DIVB | 84 | 96% | 96% | 60% |
| 9 | FFUT | 84 | 92% | 87% | 73% |
| 10 | DBMF | 84 | 92% | 86% | 73% |
| 11 | IUS | 84 | 90% | 92% | 68% |
| 12 | MKTN | 83 | 95% | 78% | 76% |
| 13 | DGRO | 82 | 91% | 87% | 70% |
| 14 | IMCV | 82 | 90% | 90% | 66% |
| 15 | MGV | 82 | 89% | 90% | 67% |

Run time 241s.
