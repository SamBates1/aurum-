# Scanner results

Close of 2026-12-03. Alpaca SIP daily prices, 3,190 instruments analysed. What the rules rank highest, not advice; nothing places an order.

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
| 5 | AGL | 99 | 99% |
| 6 | CDNA | 98 | 98% |
| 7 | ERAS | 98 | 98% |
| 8 | TWST | 98 | 98% |
| 9 | KOD | 97 | 97% |
| 10 | AXTI | 97 | 97% |
| 11 | ATEX | 97 | 97% |
| 12 | PLSE | 96 | 96% |
| 13 | MXL | 96 | 96% |
| 14 | TXG | 96 | 96% |
| 15 | ORKA | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,981 | eligible in the universe snapshot |
| 2. filter: kind | 3,914 | kinds: stock, etf |
| 2. filter: price | 3,627 | price at least $10 |
| 2. filter: volume | 2,540 | at least $20M traded a day |
| 2. filter: volatility band | 2,056 | daily range 1% to 6% |
| 3. analyse | 2,032 | 200+ days of history, signals computed |
| 4. rank | 2,032 | equal weights (untested) |
| 5. risk check | 255 | 45 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | XERS | 100 | 100% |
| 2 | SGRY | 100 | 100% |
| 3 | GDYN | 100 | 100% |
| 4 | GMAB | 99 | 99% |
| 5 | VIA | 99 | 99% |
| 6 | CDNA | 99 | 99% |
| 7 | VRDN | 98 | 98% |
| 8 | REPL | 98 | 98% |
| 9 | UPBD | 98 | 98% |
| 10 | AZTA | 98 | 98% |
| 11 | IBTA | 97 | 97% |
| 12 | XNCR | 97 | 97% |
| 13 | HLF | 97 | 97% |
| 14 | VCEL | 97 | 97% |
| 15 | ARDT | 96 | 96% |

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
| 2 | FELV | 86 | 94% | 92% | 71% |
| 3 | SCHD | 86 | 96% | 94% | 66% |
| 4 | VONV | 85 | 94% | 91% | 70% |
| 5 | IWD | 85 | 93% | 90% | 71% |
| 6 | IWX | 85 | 94% | 91% | 69% |
| 7 | TVAL | 85 | 91% | 90% | 72% |
| 8 | IUS | 84 | 92% | 90% | 70% |
| 9 | DFLV | 84 | 90% | 91% | 72% |
| 10 | DIVB | 84 | 98% | 95% | 59% |
| 11 | IFLO | 84 | 94% | 93% | 63% |
| 12 | QVAL | 83 | 96% | 94% | 59% |
| 13 | FDL | 83 | 93% | 91% | 65% |
| 14 | VTV | 83 | 91% | 88% | 70% |
| 15 | LVHI | 83 | 88% | 87% | 73% |

Run time 185s.
