# Scanner results

Close of 2026-12-04. Alpaca SIP daily prices, 3,190 instruments analysed. What the rules rank highest, not advice; nothing places an order.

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
| 4 | AGL | 99 | 99% |
| 5 | SNDK | 99 | 99% |
| 6 | TWST | 98 | 98% |
| 7 | CDNA | 98 | 98% |
| 8 | ERAS | 98 | 98% |
| 9 | KOD | 97 | 97% |
| 10 | PLSE | 97 | 97% |
| 11 | AXTI | 97 | 97% |
| 12 | ATEX | 96 | 96% |
| 13 | TXG | 96 | 96% |
| 14 | ABCL | 96 | 96% |
| 15 | ORKA | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,981 | eligible in the universe snapshot |
| 2. filter: kind | 3,914 | kinds: stock, etf |
| 2. filter: price | 3,627 | price at least $10 |
| 2. filter: volume | 2,540 | at least $20M traded a day |
| 2. filter: volatility band | 2,037 | daily range 1% to 6% |
| 3. analyse | 2,015 | 200+ days of history, signals computed |
| 4. rank | 2,015 | equal weights (untested) |
| 5. risk check | 261 | 39 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | KOD | 100 | 100% |
| 2 | XERS | 100 | 100% |
| 3 | SGRY | 100 | 100% |
| 4 | GDYN | 99 | 99% |
| 5 | REPL | 99 | 99% |
| 6 | GMAB | 99 | 99% |
| 7 | VRDN | 98 | 98% |
| 8 | UPBD | 98 | 98% |
| 9 | CDNA | 98 | 98% |
| 10 | RSKD | 98 | 98% |
| 11 | VIA | 97 | 97% |
| 12 | AZTA | 97 | 97% |
| 13 | VCEL | 97 | 97% |
| 14 | FIGS | 97 | 97% |
| 15 | OSPN | 96 | 96% |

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
| 1 | HDV | 87 | 96% | 93% | 72% |
| 2 | FELV | 86 | 94% | 93% | 72% |
| 3 | SCHD | 86 | 96% | 95% | 67% |
| 4 | IWD | 85 | 93% | 92% | 71% |
| 5 | IWX | 85 | 93% | 93% | 70% |
| 6 | VONV | 85 | 93% | 92% | 70% |
| 7 | TVAL | 85 | 91% | 92% | 72% |
| 8 | IUS | 85 | 92% | 91% | 71% |
| 9 | DIVB | 84 | 98% | 96% | 59% |
| 10 | DFLV | 84 | 90% | 92% | 72% |
| 11 | LVHI | 84 | 89% | 90% | 74% |
| 12 | IFLO | 84 | 94% | 94% | 64% |
| 13 | FDL | 84 | 94% | 92% | 65% |
| 14 | QVAL | 84 | 96% | 95% | 59% |
| 15 | VTV | 83 | 91% | 89% | 70% |

Run time 243s.
