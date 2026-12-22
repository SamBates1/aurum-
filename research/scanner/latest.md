# Scanner results

Close of 2026-12-21. Alpaca SIP daily prices, 3,171 instruments analysed. What the rules rank highest, not advice; nothing places an order.

## Long-Term scanner (months to years)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 4,027 | eligible in the universe snapshot |
| 2. filter: kind | 4,027 | kinds: stock, etf, commodity etf |
| 2. filter: price | 3,715 | price at least $10 |
| 2. filter: volume | 2,551 | at least $20M traded a day |
| 3. analyse | 2,443 | 252+ days of history, signals computed |
| 3b. company accounts | 0 | SEC unavailable today |
| 4. rank | 300 | equal weights (untested) |
| 5. risk check | 300 | portfolio checks added in phase 5 |

**Live test (owner decision D-045):** ranked by momentum alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | momentum |
|---|---|---|---|
| 1 | BWET | 100 | 100% |
| 2 | MRNA | 100 | 100% |
| 3 | SLS | 99 | 99% |
| 4 | AGL | 99 | 99% |
| 5 | ERAS | 99 | 99% |
| 6 | ETON | 98 | 98% |
| 7 | CDNA | 98 | 98% |
| 8 | KOD | 98 | 98% |
| 9 | TXG | 97 | 97% |
| 10 | ATEX | 97 | 97% |
| 11 | TWST | 97 | 97% |
| 12 | ORKA | 96 | 96% |
| 13 | KRSA | 96 | 96% |
| 14 | SNDK | 96 | 96% |
| 15 | SLN | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 4,027 | eligible in the universe snapshot |
| 2. filter: kind | 3,967 | kinds: stock, etf |
| 2. filter: price | 3,655 | price at least $10 |
| 2. filter: volume | 2,513 | at least $20M traded a day |
| 2. filter: volatility band | 2,107 | daily range 1% to 6% |
| 3. analyse | 2,075 | 200+ days of history, signals computed |
| 4. rank | 2,075 | equal weights (untested) |
| 5. risk check | 175 | 125 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | XERS | 100 | 100% |
| 2 | GDYN | 99 | 99% |
| 3 | UPBD | 98 | 98% |
| 4 | VRDN | 98 | 98% |
| 5 | SGRY | 96 | 96% |
| 6 | GKOS | 96 | 96% |
| 7 | CDNA | 94 | 94% |
| 8 | PRCT | 94 | 94% |
| 9 | CRTO | 92 | 92% |
| 10 | BB | 91 | 91% |
| 11 | ALKS | 91 | 91% |
| 12 | FCN | 90 | 90% |
| 13 | VCEL | 89 | 89% |
| 14 | TGLS | 89 | 89% |
| 15 | RSKD | 88 | 88% |

## Cross-Asset scanner (months)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 4,027 | eligible in the universe snapshot |
| 2. filter: kind | 1,290 | kinds: etf, commodity etf |
| 2. filter: price | 1,290 | price at least $5 |
| 2. filter: volume | 1,290 | at least $5M traded a day |
| 3. analyse | 1,257 | 252+ days of history, signals computed |
| 4. rank | 1,257 | equal weights (untested) |
| 5. risk check | 1,257 | portfolio checks added in phase 5 |

**Not supported by evidence:** no signal has passed its test, so all count equally and the ranking is for information only.

| # | Symbol | Score | trend | momentum | low_volatility |
|---|---|---|---|---|---|
| 1 | HDV | 87 | 96% | 95% | 71% |
| 2 | FELV | 85 | 94% | 93% | 69% |
| 3 | LVHI | 85 | 90% | 91% | 73% |
| 4 | IWD | 85 | 93% | 92% | 69% |
| 5 | IWX | 85 | 94% | 94% | 66% |
| 6 | VONV | 84 | 93% | 93% | 68% |
| 7 | SCHD | 84 | 94% | 95% | 63% |
| 8 | DIVB | 84 | 97% | 96% | 60% |
| 9 | IUS | 84 | 93% | 91% | 68% |
| 10 | UUP | 84 | 96% | 74% | 81% |
| 11 | MKTN | 84 | 92% | 82% | 76% |
| 12 | DBMF | 84 | 89% | 88% | 73% |
| 13 | TVAL | 83 | 88% | 92% | 68% |
| 14 | DGRO | 82 | 92% | 86% | 70% |
| 15 | IMCV | 82 | 91% | 90% | 66% |

Run time 224s.
