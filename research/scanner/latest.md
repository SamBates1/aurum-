# Scanner results

Close of 2026-11-30. Alpaca SIP daily prices, 3,190 instruments analysed. What the rules rank highest, not advice; nothing places an order.

## Long-Term scanner (months to years)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,981 | eligible in the universe snapshot |
| 2. filter: kind | 3,981 | kinds: stock, etf, commodity etf |
| 2. filter: price | 3,693 | price at least $10 |
| 2. filter: volume | 2,579 | at least $20M traded a day |
| 3. analyse | 2,475 | 252+ days of history, signals computed |
| 3b. company accounts | 0 | SEC unavailable today |
| 4. rank | 300 | equal weights (untested) |
| 5. risk check | 300 | portfolio checks added in phase 5 |

**Live test (owner decision D-045):** ranked by momentum alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | momentum |
|---|---|---|---|
| 1 | BWET | 100 | 100% |
| 2 | MRNA | 100 | 100% |
| 3 | SLS | 99 | 99% |
| 4 | SNDK | 99 | 99% |
| 5 | AXTI | 99 | 99% |
| 6 | TWST | 98 | 98% |
| 7 | AGL | 98 | 98% |
| 8 | ERAS | 98 | 98% |
| 9 | MXL | 97 | 97% |
| 10 | ATEX | 97 | 97% |
| 11 | KOD | 97 | 97% |
| 12 | TXG | 96 | 96% |
| 13 | MU | 96 | 96% |
| 14 | PLSE | 96 | 96% |
| 15 | CDNA | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,981 | eligible in the universe snapshot |
| 2. filter: kind | 3,914 | kinds: stock, etf |
| 2. filter: price | 3,627 | price at least $10 |
| 2. filter: volume | 2,540 | at least $20M traded a day |
| 2. filter: volatility band | 2,023 | daily range 1% to 6% |
| 3. analyse | 2,001 | 200+ days of history, signals computed |
| 4. rank | 2,001 | equal weights (untested) |
| 5. risk check | 89 | 11 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | XERS | 100 | 100% |
| 2 | SGRY | 100 | 100% |
| 3 | GDYN | 100 | 100% |
| 4 | GMAB | 99 | 99% |
| 5 | VIA | 99 | 99% |
| 6 | VRDN | 99 | 99% |
| 7 | UPBD | 98 | 98% |
| 8 | REPL | 98 | 98% |
| 9 | CDNA | 98 | 98% |
| 10 | KSS | 98 | 98% |
| 11 | IBTA | 97 | 97% |
| 12 | VFC | 97 | 97% |
| 13 | VCEL | 97 | 97% |
| 14 | ARDT | 97 | 97% |
| 15 | ARHS | 96 | 96% |

## Cross-Asset scanner (months)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,981 | eligible in the universe snapshot |
| 2. filter: kind | 1,290 | kinds: etf, commodity etf |
| 2. filter: price | 1,290 | price at least $5 |
| 2. filter: volume | 1,290 | at least $5M traded a day |
| 3. analyse | 1,244 | 252+ days of history, signals computed |
| 4. rank | 1,244 | equal weights (untested) |
| 5. risk check | 1,244 | portfolio checks added in phase 5 |

**Not supported by evidence:** no signal has passed its test, so all count equally and the ranking is for information only.

| # | Symbol | Score | trend | momentum | low_volatility |
|---|---|---|---|---|---|
| 1 | HDV | 86 | 96% | 90% | 72% |
| 2 | FELV | 85 | 94% | 90% | 71% |
| 3 | SCHD | 85 | 96% | 92% | 67% |
| 4 | IWX | 84 | 94% | 90% | 69% |
| 5 | TVAL | 84 | 92% | 90% | 71% |
| 6 | IWD | 84 | 94% | 89% | 70% |
| 7 | VONV | 84 | 94% | 89% | 69% |
| 8 | DIVB | 84 | 98% | 94% | 60% |
| 9 | IUS | 83 | 93% | 88% | 69% |
| 10 | DFLV | 83 | 89% | 89% | 71% |
| 11 | QVAL | 83 | 97% | 92% | 60% |
| 12 | LVHI | 83 | 90% | 84% | 74% |
| 13 | IFLO | 82 | 92% | 92% | 63% |
| 14 | FDL | 82 | 93% | 88% | 66% |
| 15 | FNDX | 82 | 89% | 86% | 71% |

Run time 141s.
