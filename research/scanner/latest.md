# Scanner results

Close of 2026-12-07. Alpaca SIP daily prices, 3,139 instruments analysed. What the rules rank highest, not advice; nothing places an order.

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
| 7 | SNDK | 98 | 98% |
| 8 | KOD | 98 | 98% |
| 9 | TWST | 97 | 97% |
| 10 | ATEX | 97 | 97% |
| 11 | TXG | 97 | 97% |
| 12 | ORKA | 96 | 96% |
| 13 | ABCL | 96 | 96% |
| 14 | AXTI | 96 | 96% |
| 15 | MU | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,961 | eligible in the universe snapshot |
| 2. filter: kind | 3,895 | kinds: stock, etf |
| 2. filter: price | 3,612 | price at least $10 |
| 2. filter: volume | 2,488 | at least $20M traded a day |
| 2. filter: volatility band | 1,964 | daily range 1% to 6% |
| 3. analyse | 1,941 | 200+ days of history, signals computed |
| 4. rank | 1,941 | equal weights (untested) |
| 5. risk check | 251 | 49 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | KOD | 100 | 100% |
| 2 | XERS | 100 | 100% |
| 3 | GDYN | 99 | 99% |
| 4 | SGRY | 99 | 99% |
| 5 | REPL | 99 | 99% |
| 6 | CDNA | 99 | 99% |
| 7 | RSKD | 98 | 98% |
| 8 | UPBD | 98 | 98% |
| 9 | VRDN | 98 | 98% |
| 10 | GMAB | 97 | 97% |
| 11 | FIGS | 97 | 97% |
| 12 | VCEL | 97 | 97% |
| 13 | AZTA | 97 | 97% |
| 14 | ARDT | 96 | 96% |
| 15 | AMPL | 96 | 96% |

## Cross-Asset scanner (months)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,961 | eligible in the universe snapshot |
| 2. filter: kind | 1,269 | kinds: etf, commodity etf |
| 2. filter: price | 1,269 | price at least $5 |
| 2. filter: volume | 1,269 | at least $5M traded a day |
| 3. analyse | 1,229 | 252+ days of history, signals computed |
| 4. rank | 1,229 | equal weights (untested) |
| 5. risk check | 1,229 | portfolio checks added in phase 5 |

**Not supported by evidence:** no signal has passed its test, so all count equally and the ranking is for information only.

| # | Symbol | Score | trend | momentum | low_volatility |
|---|---|---|---|---|---|
| 1 | HDV | 88 | 97% | 95% | 72% |
| 2 | FELV | 86 | 94% | 94% | 71% |
| 3 | SCHD | 86 | 96% | 96% | 66% |
| 4 | IWX | 86 | 94% | 94% | 70% |
| 5 | LVHI | 86 | 92% | 92% | 73% |
| 6 | IWD | 86 | 93% | 94% | 70% |
| 7 | VONV | 86 | 93% | 94% | 70% |
| 8 | TVAL | 85 | 91% | 93% | 72% |
| 9 | IUS | 85 | 92% | 93% | 71% |
| 10 | DIVB | 85 | 98% | 97% | 60% |
| 11 | IFLO | 84 | 94% | 95% | 64% |
| 12 | DFLV | 84 | 90% | 93% | 71% |
| 13 | FDV | 84 | 94% | 93% | 66% |
| 14 | GCOW | 84 | 91% | 91% | 70% |
| 15 | FDL | 84 | 94% | 94% | 64% |

Run time 249s.
