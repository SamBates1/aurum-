# Scanner results

Close of 2026-12-29. Alpaca SIP daily prices, 3,128 instruments analysed. What the rules rank highest, not advice; nothing places an order.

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
| 3 | ERAS | 99 | 99% |
| 4 | SLS | 99 | 99% |
| 5 | AGL | 99 | 99% |
| 6 | KRSA | 98 | 98% |
| 7 | ETON | 98 | 98% |
| 8 | CDNA | 98 | 98% |
| 9 | ATEX | 97 | 97% |
| 10 | KOD | 97 | 97% |
| 11 | ORKA | 97 | 97% |
| 12 | TXG | 96 | 96% |
| 13 | TWST | 96 | 96% |
| 14 | SYRE | 96 | 96% |
| 15 | ELVN | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 3,983 | eligible in the universe snapshot |
| 2. filter: kind | 3,923 | kinds: stock, etf |
| 2. filter: price | 3,627 | price at least $10 |
| 2. filter: volume | 2,488 | at least $20M traded a day |
| 2. filter: volatility band | 2,154 | daily range 1% to 6% |
| 3. analyse | 2,123 | 200+ days of history, signals computed |
| 4. rank | 2,123 | equal weights (untested) |
| 5. risk check | 123 | 177 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | SLGL | 100 | 100% |
| 2 | NTSK | 99 | 99% |
| 3 | XERS | 98 | 98% |
| 4 | GDYN | 97 | 97% |
| 5 | VRDN | 96 | 96% |
| 6 | SGRY | 96 | 96% |
| 7 | PRCT | 90 | 90% |
| 8 | ALKS | 89 | 89% |
| 9 | CARS | 88 | 88% |
| 10 | TGLS | 86 | 86% |
| 11 | S | 85 | 85% |
| 12 | PGNY | 84 | 84% |
| 13 | FCN | 83 | 83% |
| 14 | VCEL | 82 | 82% |
| 15 | PRG | 79 | 79% |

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
| 2 | LVHI | 86 | 93% | 92% | 73% |
| 3 | FELV | 86 | 94% | 94% | 69% |
| 4 | SCHD | 85 | 96% | 96% | 63% |
| 5 | IWD | 85 | 94% | 94% | 68% |
| 6 | VONV | 85 | 94% | 94% | 68% |
| 7 | IWX | 85 | 95% | 94% | 66% |
| 8 | DIVB | 84 | 98% | 97% | 59% |
| 9 | IUS | 84 | 93% | 93% | 67% |
| 10 | FDV | 84 | 92% | 94% | 66% |
| 11 | SDY | 84 | 94% | 91% | 67% |
| 12 | KNG | 83 | 94% | 86% | 70% |
| 13 | TVAL | 83 | 89% | 93% | 68% |
| 14 | IMCV | 83 | 93% | 91% | 66% |
| 15 | UUP | 83 | 97% | 74% | 79% |

Run time 268s.
