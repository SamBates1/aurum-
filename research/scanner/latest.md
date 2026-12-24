# Scanner results

Close of 2026-12-23. Alpaca SIP daily prices, 3,171 instruments analysed. What the rules rank highest, not advice; nothing places an order.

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
| 4 | BNAI | 99 | 99% |
| 5 | AGL | 99 | 99% |
| 6 | KRSA | 98 | 98% |
| 7 | ETON | 98 | 98% |
| 8 | ERAS | 98 | 98% |
| 9 | CDNA | 97 | 97% |
| 10 | KOD | 97 | 97% |
| 11 | TXG | 97 | 97% |
| 12 | ATEX | 96 | 96% |
| 13 | TWST | 96 | 96% |
| 14 | ORKA | 96 | 96% |
| 15 | SLN | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 4,027 | eligible in the universe snapshot |
| 2. filter: kind | 3,967 | kinds: stock, etf |
| 2. filter: price | 3,655 | price at least $10 |
| 2. filter: volume | 2,513 | at least $20M traded a day |
| 2. filter: volatility band | 2,130 | daily range 1% to 6% |
| 3. analyse | 2,096 | 200+ days of history, signals computed |
| 4. rank | 2,096 | equal weights (untested) |
| 5. risk check | 148 | 152 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | XERS | 100 | 100% |
| 2 | VRDN | 99 | 99% |
| 3 | UPBD | 98 | 98% |
| 4 | GDYN | 97 | 97% |
| 5 | SGRY | 97 | 97% |
| 6 | PRCT | 94 | 94% |
| 7 | ALKS | 93 | 93% |
| 8 | VCEL | 92 | 92% |
| 9 | TGLS | 91 | 91% |
| 10 | FCN | 89 | 89% |
| 11 | AXGN | 88 | 88% |
| 12 | BB | 86 | 86% |
| 13 | RLAY | 83 | 83% |
| 14 | PGNY | 83 | 83% |
| 15 | GPGI | 82 | 82% |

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
| 1 | HDV | 87 | 96% | 95% | 70% |
| 2 | LVHI | 86 | 93% | 92% | 73% |
| 3 | FELV | 85 | 94% | 94% | 69% |
| 4 | IWD | 85 | 93% | 93% | 68% |
| 5 | IWX | 85 | 94% | 94% | 66% |
| 6 | VONV | 85 | 93% | 93% | 68% |
| 7 | UUP | 85 | 96% | 77% | 80% |
| 8 | SCHD | 85 | 95% | 95% | 63% |
| 9 | IUS | 84 | 93% | 93% | 67% |
| 10 | DIVB | 84 | 97% | 96% | 60% |
| 11 | USDU | 84 | 96% | 70% | 86% |
| 12 | SDY | 84 | 93% | 90% | 68% |
| 13 | MKTN | 84 | 93% | 82% | 76% |
| 14 | TVAL | 83 | 89% | 93% | 68% |
| 15 | KNG | 83 | 93% | 85% | 71% |

Run time 166s.
