# Paper trading status (simulated money)

## A: 70/30 SPY/GLD, monthly rebalance (MAIN)

- Equity **$9,561.78** (-4.38% since 2026-10-29), cash $0.00
- Holdings: GLD 30%, SPY 70%
- Last processed close: 2026-12-24; next decision day: 2027-01-01
- Pending orders: none
- Orders so far: 4; fees $2.35

## B: 70/30 SPY/GLD with 20% risk cap (SHADOW, evidence only)

- Equity **$9,637.59** (-3.62% since 2026-10-29), cash $1,009.85
- Holdings: GLD 22%, SPY 68%
- Last processed close: 2026-12-24; next decision day: 2026-12-25
- Pending orders: SPY 68%, GLD 25% (decided 2026-12-24)
- Orders so far: 10; fees $3.64

## C: 70/30 SPY/GLD, rebalanced every day (SHADOW, evidence only)

- Equity **$9,568.25** (-4.32% since 2026-10-29), cash $0.00
- Holdings: GLD 30%, SPY 70%
- Last processed close: 2026-12-24; next decision day: 2026-12-25
- Pending orders: SPY 70%, GLD 30% (decided 2026-12-24)
- Orders so far: 70; fees $2.79

Decisions use completed daily prices and fill at the next official open, exactly as backtested.
