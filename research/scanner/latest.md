# Scanner results

Close of 2026-12-24. Alpaca SIP daily prices, 3,171 instruments analysed. What the rules rank highest, not advice; nothing places an order.

## Long-Term scanner (months to years)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 4,027 | eligible in the universe snapshot |
| 2. filter: kind | 4,027 | kinds: stock, etf, commodity etf |
| 2. filter: price | 3,715 | price at least $10 |
| 2. filter: volume | 2,551 | at least $20M traded a day |
| 3. analyse | 2,443 | 252+ days of history, signals computed |
| 3b. company accounts | 0 | SEC unavailable today |
| 4. rank | 300 | equal weights (untested) |
| 5. risk check | 300 | portfolio checks added in phase 5 |

**Live test (owner decision D-045):** ranked by momentum alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | momentum |
|---|---|---|---|
| 1 | BWET | 100 | 100% |
| 2 | MRNA | 100 | 100% |
| 3 | AGL | 99 | 99% |
| 4 | BNAI | 99 | 99% |
| 5 | SLS | 99 | 99% |
| 6 | ERAS | 98 | 98% |
| 7 | KOD | 98 | 98% |
| 8 | ETON | 98 | 98% |
| 9 | KRSA | 97 | 97% |
| 10 | CDNA | 97 | 97% |
| 11 | TXG | 97 | 97% |
| 12 | ATEX | 96 | 96% |
| 13 | ORKA | 96 | 96% |
| 14 | TWST | 96 | 96% |
| 15 | SLN | 95 | 95% |

## Swing scanner (1 to 8 weeks)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 4,027 | eligible in the universe snapshot |
| 2. filter: kind | 3,967 | kinds: stock, etf |
| 2. filter: price | 3,655 | price at least $10 |
| 2. filter: volume | 2,513 | at least $20M traded a day |
| 2. filter: volatility band | 2,162 | daily range 1% to 6% |
| 3. analyse | 2,130 | 200+ days of history, signals computed |
| 4. rank | 2,130 | equal weights (untested) |
| 5. risk check | 160 | 140 dropped: earnings within 8 weeks |

**Live test (owner decision D-045):** ranked by trend_strength alone. This signal did NOT pass its test (EXP-051a); it is being tried with paper money to learn, not because it is proven.

| # | Symbol | Score | trend_strength |
|---|---|---|---|
| 1 | XERS | 100 | 100% |
| 2 | VRDN | 98 | 98% |
| 3 | GDYN | 98 | 98% |
| 4 | SGRY | 97 | 97% |
| 5 | PRCT | 96 | 96% |
| 6 | ALKS | 94 | 94% |
| 7 | VCEL | 92 | 92% |
| 8 | BB | 91 | 91% |
| 9 | TGLS | 90 | 90% |
| 10 | AXGN | 90 | 90% |
| 11 | S | 89 | 89% |
| 12 | FCN | 89 | 89% |
| 13 | PGNY | 87 | 87% |
| 14 | RLAY | 84 | 84% |
| 15 | GPGI | 84 | 84% |

## Cross-Asset scanner (months)

| Stage | Kept | Note |
|---|---|---|
| 1. validate | 4,027 | eligible in the universe snapshot |
| 2. filter: kind | 1,290 | kinds: etf, commodity etf |
| 2. filter: price | 1,290 | price at least $5 |
| 2. filter: volume | 1,290 | at least $5M traded a day |
| 3. analyse | 1,257 | 252+ days of history, signals computed |
| 4. rank | 1,257 | equal weights (untested) |
| 5. risk check | 1,257 | portfolio checks added in phase 5 |

**Not supported by evidence:** no signal has passed its test, so all count equally and the ranking is for information only.

| # | Symbol | Score | trend | momentum | low_volatility |
|---|---|---|---|---|---|
| 1 | HDV | 88 | 96% | 96% | 71% |
| 2 | FELV | 86 | 94% | 94% | 69% |
| 3 | LVHI | 86 | 92% | 91% | 73% |
| 4 | IWX | 85 | 95% | 94% | 66% |
| 5 | VONV | 85 | 94% | 94% | 68% |
| 6 | IWD | 85 | 93% | 94% | 68% |
| 7 | SCHD | 85 | 95% | 96% | 63% |
| 8 | UUP | 85 | 96% | 78% | 80% |
| 9 | DIVB | 84 | 97% | 96% | 59% |
| 10 | IUS | 84 | 93% | 93% | 67% |
| 11 | SDY | 84 | 93% | 91% | 67% |
| 12 | KNG | 84 | 93% | 87% | 71% |
| 13 | FDV | 84 | 90% | 93% | 67% |
| 14 | USDU | 83 | 94% | 72% | 85% |
| 15 | TVAL | 83 | 89% | 93% | 68% |

Run time 240s.
