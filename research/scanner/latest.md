# Scanner results

Close of 2026-12-08. Alpaca SIP daily prices, 3,139 instruments analysed. What the rules rank highest, not advice; nothing places an order.

## Long-Term scanner (months to years)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,961 | eligible in the universe snapshot |
| 2. filter: kind | 3,961 | kinds: stock, etf, commodity etf |
| 2. filter: price | 3,678 | price at least $10 |
| 2. filter: volume | 2,526 | at least $20M traded a day |
| 3. analyse | 2,422 | 252+ days of history, signals computed |
| 3b. company accounts | 0 | SEC unavailable today |
| 4. rank | 300 | equal weights (untested) |
| 5. risk check | 300 | portfolio checks added in phase 5 |

**Live test (owner decision D-045):** ranked by momentum alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | momentum |
|---|---|---|---|
| 1 | BWET | 100 | 100% |
| 2 | MRNA | 100 | 100% |
| 3 | AGL | 99 | 99% |
| 4 | SLS | 99 | 99% |
| 5 | ERAS | 99 | 99% |
| 6 | CDNA | 98 | 98% |
| 7 | KOD | 98 | 98% |
| 8 | TWST | 98 | 98% |
| 9 | SNDK | 97 | 97% |
| 10 | ATEX | 97 | 97% |
| 11 | ETON | 97 | 97% |
| 12 | AXTI | 96 | 96% |
| 13 | ABCL | 96 | 96% |
| 14 | TXG | 96 | 96% |
| 15 | ORKA | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,961 | eligible in the universe snapshot |
| 2. filter: kind | 3,895 | kinds: stock, etf |
| 2. filter: price | 3,612 | price at least $10 |
| 2. filter: volume | 2,488 | at least $20M traded a day |
| 2. filter: volatility band | 1,961 | daily range 1% to 6% |
| 3. analyse | 1,936 | 200+ days of history, signals computed |
| 4. rank | 1,936 | equal weights (untested) |
| 5. risk check | 240 | 60 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | KOD | 100 | 100% |
| 2 | XERS | 100 | 100% |
| 3 | GDYN | 99 | 99% |
| 4 | RSKD | 99 | 99% |
| 5 | SGRY | 99 | 99% |
| 6 | REPL | 98 | 98% |
| 7 | GMAB | 98 | 98% |
| 8 | VRDN | 98 | 98% |
| 9 | CDNA | 98 | 98% |
| 10 | UPBD | 97 | 97% |
| 11 | APPN | 97 | 97% |
| 12 | AZTA | 97 | 97% |
| 13 | AMPL | 96 | 96% |
| 14 | ATEN | 96 | 96% |
| 15 | VCEL | 96 | 96% |

## Cross-Asset scanner (months)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,961 | eligible in the universe snapshot |
| 2. filter: kind | 1,269 | kinds: etf, commodity etf |
| 2. filter: price | 1,269 | price at least $5 |
| 2. filter: volume | 1,269 | at least $5M traded a day |
| 3. analyse | 1,230 | 252+ days of history, signals computed |
| 4. rank | 1,230 | equal weights (untested) |
| 5. risk check | 1,230 | portfolio checks added in phase 5 |

**Not supported by evidence:** no signal has passed its test, so all count equally and the ranking is for information only.

| # | Symbol | Score | trend | momentum | low_volatility |
|---|---|---|---|---|---|
| 1 | HDV | 88 | 96% | 95% | 72% |
| 2 | FELV | 86 | 94% | 93% | 71% |
| 3 | SCHD | 86 | 96% | 96% | 67% |
| 4 | IWX | 86 | 94% | 94% | 69% |
| 5 | VONV | 86 | 94% | 93% | 70% |
| 6 | IWD | 86 | 94% | 93% | 70% |
| 7 | TVAL | 85 | 92% | 93% | 72% |
| 8 | LVHI | 85 | 92% | 92% | 73% |
| 9 | IUS | 85 | 92% | 92% | 71% |
| 10 | DIVB | 85 | 98% | 97% | 59% |
| 11 | IFLO | 84 | 94% | 95% | 64% |
| 12 | DFLV | 84 | 90% | 92% | 70% |
| 13 | FDL | 84 | 93% | 94% | 65% |
| 14 | PVAL | 84 | 90% | 91% | 70% |
| 15 | FDV | 84 | 93% | 92% | 66% |

Run time 223s.
