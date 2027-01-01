# Scanner results

Close of 2026-12-31. Alpaca SIP daily prices, 3,128 instruments analysed. What the rules rank highest, not advice; nothing places an order.

## Long-Term scanner (months to years)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,983 | eligible in the universe snapshot |
| 2. filter: kind | 3,983 | kinds: stock, etf, commodity etf |
| 2. filter: price | 3,687 | price at least $10 |
| 2. filter: volume | 2,524 | at least $20M traded a day |
| 3. analyse | 2,413 | 252+ days of history, signals computed |
| 3b. company accounts | 0 | SEC unavailable today |
| 4. rank | 300 | equal weights (untested) |
| 5. risk check | 300 | portfolio checks added in phase 5 |

**Live test (owner decision D-045):** ranked by momentum alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | momentum |
|---|---|---|---|
| 1 | BWET | 100 | 100% |
| 2 | MRNA | 100 | 100% |
| 3 | SLGL | 99 | 99% |
| 4 | KRSA | 99 | 99% |
| 5 | SLS | 99 | 99% |
| 6 | ERAS | 98 | 98% |
| 7 | ATEX | 98 | 98% |
| 8 | AGL | 98 | 98% |
| 9 | KOD | 97 | 97% |
| 10 | CDNA | 97 | 97% |
| 11 | ETON | 97 | 97% |
| 12 | ORKA | 96 | 96% |
| 13 | TWST | 96 | 96% |
| 14 | TXG | 96 | 96% |
| 15 | ABCL | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,983 | eligible in the universe snapshot |
| 2. filter: kind | 3,923 | kinds: stock, etf |
| 2. filter: price | 3,627 | price at least $10 |
| 2. filter: volume | 2,488 | at least $20M traded a day |
| 2. filter: volatility band | 2,138 | daily range 1% to 6% |
| 3. analyse | 2,105 | 200+ days of history, signals computed |
| 4. rank | 2,105 | equal weights (untested) |
| 5. risk check | 72 | 228 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | SLGL | 100 | 100% |
| 2 | NTSK | 99 | 99% |
| 3 | XERS | 98 | 98% |
| 4 | SGRY | 97 | 97% |
| 5 | GDYN | 95 | 95% |
| 6 | S | 87 | 87% |
| 7 | BB | 83 | 83% |
| 8 | RHLD | 78 | 78% |
| 9 | CHWY | 77 | 77% |
| 10 | BUG | 73 | 73% |
| 11 | LIFE | 71 | 71% |
| 12 | RSKD | 68 | 68% |
| 13 | ANF | 67 | 67% |
| 14 | VSNT | 64 | 64% |
| 15 | GPGI | 61 | 61% |

## Cross-Asset scanner (months)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,983 | eligible in the universe snapshot |
| 2. filter: kind | 1,273 | kinds: etf, commodity etf |
| 2. filter: price | 1,273 | price at least $5 |
| 2. filter: volume | 1,273 | at least $5M traded a day |
| 3. analyse | 1,238 | 252+ days of history, signals computed |
| 4. rank | 1,238 | equal weights (untested) |
| 5. risk check | 1,238 | portfolio checks added in phase 5 |

**Not supported by evidence:** no signal has passed its test, so all count equally and the ranking is for information only.

| # | Symbol | Score | trend | momentum | low_volatility |
|---|---|---|---|---|---|
| 1 | HDV | 87 | 97% | 94% | 70% |
| 2 | LVHI | 86 | 95% | 91% | 73% |
| 3 | FELV | 85 | 94% | 93% | 69% |
| 4 | SCHD | 85 | 96% | 95% | 64% |
| 5 | IWD | 85 | 94% | 92% | 68% |
| 6 | VONV | 85 | 94% | 92% | 68% |
| 7 | IWX | 84 | 95% | 93% | 66% |
| 8 | DIVB | 84 | 98% | 96% | 59% |
| 9 | IUS | 84 | 93% | 92% | 67% |
| 10 | SDY | 83 | 94% | 89% | 67% |
| 11 | TVAL | 83 | 88% | 92% | 68% |
| 12 | FDV | 83 | 92% | 91% | 66% |
| 13 | FTA | 82 | 89% | 91% | 68% |
| 14 | DGRO | 82 | 93% | 85% | 70% |
| 15 | IMCV | 82 | 91% | 90% | 65% |

Run time 180s.
