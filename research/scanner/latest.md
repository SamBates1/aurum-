# Scanner results

Close of 2026-12-01. Alpaca SIP daily prices, 3,190 instruments analysed. What the rules rank highest, not advice; nothing places an order.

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
| 6 | AXTI | 98 | 98% |
| 7 | CDNA | 98 | 98% |
| 8 | TWST | 98 | 98% |
| 9 | ERAS | 97 | 97% |
| 10 | ATEX | 97 | 97% |
| 11 | MXL | 97 | 97% |
| 12 | KOD | 96 | 96% |
| 13 | PLSE | 96 | 96% |
| 14 | MU | 96 | 96% |
| 15 | TXG | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,981 | eligible in the universe snapshot |
| 2. filter: kind | 3,914 | kinds: stock, etf |
| 2. filter: price | 3,627 | price at least $10 |
| 2. filter: volume | 2,540 | at least $20M traded a day |
| 2. filter: volatility band | 2,047 | daily range 1% to 6% |
| 3. analyse | 2,025 | 200+ days of history, signals computed |
| 4. rank | 2,025 | equal weights (untested) |
| 5. risk check | 93 | 7 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | XERS | 100 | 100% |
| 2 | SG | 100 | 100% |
| 3 | SGRY | 100 | 100% |
| 4 | GDYN | 99 | 99% |
| 5 | GMAB | 99 | 99% |
| 6 | VIA | 99 | 99% |
| 7 | VRDN | 98 | 98% |
| 8 | REPL | 98 | 98% |
| 9 | CDNA | 98 | 98% |
| 10 | VFC | 98 | 98% |
| 11 | HLF | 97 | 97% |
| 12 | UPBD | 97 | 97% |
| 13 | IBTA | 97 | 97% |
| 14 | KSS | 97 | 97% |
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
| 1 | HDV | 87 | 96% | 92% | 72% |
| 2 | SCHD | 85 | 96% | 94% | 67% |
| 3 | FELV | 85 | 94% | 91% | 71% |
| 4 | IWX | 85 | 94% | 91% | 69% |
| 5 | IWD | 85 | 94% | 90% | 70% |
| 6 | TVAL | 84 | 91% | 90% | 72% |
| 7 | VONV | 84 | 94% | 90% | 70% |
| 8 | LVHI | 84 | 91% | 88% | 74% |
| 9 | DIVB | 84 | 98% | 95% | 60% |
| 10 | DFLV | 84 | 90% | 90% | 71% |
| 11 | IUS | 84 | 93% | 89% | 69% |
| 12 | QVAL | 84 | 97% | 94% | 60% |
| 13 | IFLO | 83 | 93% | 93% | 63% |
| 14 | FDL | 83 | 91% | 91% | 66% |
| 15 | FNDX | 82 | 89% | 87% | 71% |

Run time 131s.
