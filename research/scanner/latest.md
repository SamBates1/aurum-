# Scanner results

Close of 2026-12-22. Alpaca SIP daily prices, 3,171 instruments analysed. What the rules rank highest, not advice; nothing places an order.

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
| 2 | SLS | 100 | 100% |
| 3 | MRNA | 99 | 99% |
| 4 | AGL | 99 | 99% |
| 5 | ERAS | 99 | 99% |
| 6 | KOD | 98 | 98% |
| 7 | ETON | 98 | 98% |
| 8 | KRSA | 98 | 98% |
| 9 | CDNA | 97 | 97% |
| 10 | TXG | 97 | 97% |
| 11 | TWST | 97 | 97% |
| 12 | SLN | 96 | 96% |
| 13 | ATEX | 96 | 96% |
| 14 | ORKA | 96 | 96% |
| 15 | ECO | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 4,027 | eligible in the universe snapshot |
| 2. filter: kind | 3,967 | kinds: stock, etf |
| 2. filter: price | 3,655 | price at least $10 |
| 2. filter: volume | 2,513 | at least $20M traded a day |
| 2. filter: volatility band | 2,092 | daily range 1% to 6% |
| 3. analyse | 2,060 | 200+ days of history, signals computed |
| 4. rank | 2,060 | equal weights (untested) |
| 5. risk check | 172 | 128 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | XERS | 100 | 100% |
| 2 | UPBD | 99 | 99% |
| 3 | GDYN | 98 | 98% |
| 4 | VRDN | 97 | 97% |
| 5 | SGRY | 96 | 96% |
| 6 | PRCT | 94 | 94% |
| 7 | CRTO | 93 | 93% |
| 8 | VCEL | 92 | 92% |
| 9 | CDNA | 92 | 92% |
| 10 | TGLS | 90 | 90% |
| 11 | BB | 90 | 90% |
| 12 | ALKS | 89 | 89% |
| 13 | FCN | 88 | 88% |
| 14 | RSKD | 87 | 87% |
| 15 | AXGN | 86 | 86% |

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
| 1 | HDV | 88 | 96% | 96% | 71% |
| 2 | UUP | 86 | 97% | 82% | 80% |
| 3 | USDU | 86 | 96% | 76% | 86% |
| 4 | LVHI | 86 | 92% | 92% | 73% |
| 5 | FELV | 85 | 94% | 94% | 69% |
| 6 | MKTN | 85 | 93% | 87% | 76% |
| 7 | IWD | 85 | 93% | 94% | 68% |
| 8 | CLOI | 85 | 86% | 70% | 98% |
| 9 | VONV | 85 | 93% | 94% | 68% |
| 10 | IWX | 85 | 94% | 94% | 66% |
| 11 | SCHD | 85 | 95% | 96% | 63% |
| 12 | DIVB | 84 | 98% | 96% | 59% |
| 13 | CLOA | 84 | 86% | 70% | 98% |
| 14 | JAAA | 84 | 85% | 69% | 99% |
| 15 | PAAA | 84 | 85% | 69% | 99% |

Run time 233s.
