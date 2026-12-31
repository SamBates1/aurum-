# Scanner results

Close of 2026-12-30. Alpaca SIP daily prices, 3,128 instruments analysed. What the rules rank highest, not advice; nothing places an order.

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
| 3 | KRSA | 99 | 99% |
| 4 | ERAS | 99 | 99% |
| 5 | AGL | 99 | 99% |
| 6 | ATEX | 98 | 98% |
| 7 | SLGL | 98 | 98% |
| 8 | SLS | 98 | 98% |
| 9 | CDNA | 97 | 97% |
| 10 | KOD | 97 | 97% |
| 11 | ETON | 97 | 97% |
| 12 | TXG | 96 | 96% |
| 13 | TWST | 96 | 96% |
| 14 | ORKA | 96 | 96% |
| 15 | ELVN | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,983 | eligible in the universe snapshot |
| 2. filter: kind | 3,923 | kinds: stock, etf |
| 2. filter: price | 3,627 | price at least $10 |
| 2. filter: volume | 2,488 | at least $20M traded a day |
| 2. filter: volatility band | 2,151 | daily range 1% to 6% |
| 3. analyse | 2,120 | 200+ days of history, signals computed |
| 4. rank | 2,120 | equal weights (untested) |
| 5. risk check | 108 | 192 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | NTSK | 100 | 100% |
| 2 | XERS | 99 | 99% |
| 3 | LQDA | 98 | 98% |
| 4 | GDYN | 97 | 97% |
| 5 | SGRY | 96 | 96% |
| 6 | VRDN | 95 | 95% |
| 7 | S | 91 | 91% |
| 8 | CARS | 90 | 90% |
| 9 | PRCT | 89 | 89% |
| 10 | BB | 86 | 86% |
| 11 | AVPT | 84 | 84% |
| 12 | VCEL | 84 | 84% |
| 13 | PGNY | 83 | 83% |
| 14 | ZS | 82 | 82% |
| 15 | FCN | 81 | 81% |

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
| 1 | HDV | 87 | 97% | 95% | 70% |
| 2 | LVHI | 86 | 94% | 92% | 73% |
| 3 | FELV | 86 | 95% | 93% | 69% |
| 4 | SCHD | 85 | 96% | 96% | 64% |
| 5 | IWX | 85 | 95% | 93% | 66% |
| 6 | IWD | 85 | 94% | 92% | 68% |
| 7 | VONV | 85 | 94% | 93% | 67% |
| 8 | DIVB | 84 | 98% | 96% | 59% |
| 9 | IUS | 84 | 94% | 92% | 66% |
| 10 | SDY | 83 | 94% | 90% | 67% |
| 11 | IMCV | 83 | 93% | 91% | 66% |
| 12 | FDV | 83 | 91% | 92% | 66% |
| 13 | UUP | 83 | 97% | 73% | 79% |
| 14 | TVAL | 83 | 89% | 92% | 68% |
| 15 | DGRO | 83 | 93% | 86% | 70% |

Run time 174s.
