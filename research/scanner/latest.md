# Scanner results

Close of 2026-12-28. Alpaca SIP daily prices, 3,128 instruments analysed. What the rules rank highest, not advice; nothing places an order.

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
| 3 | AGL | 99 | 99% |
| 4 | ERAS | 99 | 99% |
| 5 | SLS | 99 | 99% |
| 6 | KRSA | 98 | 98% |
| 7 | CDNA | 98 | 98% |
| 8 | ETON | 98 | 98% |
| 9 | KOD | 97 | 97% |
| 10 | ATEX | 97 | 97% |
| 11 | TXG | 97 | 97% |
| 12 | ORKA | 96 | 96% |
| 13 | TWST | 96 | 96% |
| 14 | ECO | 96 | 96% |
| 15 | SYRE | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,983 | eligible in the universe snapshot |
| 2. filter: kind | 3,923 | kinds: stock, etf |
| 2. filter: price | 3,627 | price at least $10 |
| 2. filter: volume | 2,488 | at least $20M traded a day |
| 2. filter: volatility band | 2,154 | daily range 1% to 6% |
| 3. analyse | 2,124 | 200+ days of history, signals computed |
| 4. rank | 2,124 | equal weights (untested) |
| 5. risk check | 130 | 170 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | XERS | 99 | 99% |
| 2 | GDYN | 98 | 98% |
| 3 | VRDN | 97 | 97% |
| 4 | SGRY | 96 | 96% |
| 5 | PRCT | 94 | 94% |
| 6 | ALKS | 92 | 92% |
| 7 | CARS | 90 | 90% |
| 8 | TGLS | 89 | 89% |
| 9 | FCN | 87 | 87% |
| 10 | AXGN | 86 | 86% |
| 11 | VCEL | 85 | 85% |
| 12 | S | 84 | 84% |
| 13 | PGNY | 82 | 82% |
| 14 | BB | 80 | 80% |
| 15 | PRG | 77 | 77% |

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
| 1 | HDV | 88 | 97% | 96% | 70% |
| 2 | LVHI | 86 | 92% | 92% | 73% |
| 3 | FELV | 86 | 94% | 94% | 69% |
| 4 | SCHD | 85 | 96% | 96% | 63% |
| 5 | IWX | 85 | 95% | 94% | 66% |
| 6 | VONV | 85 | 94% | 94% | 67% |
| 7 | IWD | 85 | 93% | 94% | 68% |
| 8 | DIVB | 84 | 98% | 97% | 59% |
| 9 | IUS | 84 | 93% | 93% | 66% |
| 10 | UUP | 84 | 96% | 77% | 79% |
| 11 | SDY | 84 | 94% | 92% | 67% |
| 12 | FDV | 84 | 91% | 94% | 66% |
| 13 | KNG | 84 | 94% | 86% | 71% |
| 14 | IMCV | 84 | 93% | 92% | 66% |
| 15 | TVAL | 83 | 89% | 93% | 68% |

Run time 232s.
