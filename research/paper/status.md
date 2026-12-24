# Paper trading status (simulated money)

## A: 70/30 SPY/GLD, monthly rebalance (MAIN)

- Equity **$9,499.61** (-5.00% since 2026-10-29), cash $0.00
- Holdings: GLD 30%, SPY 70%
- Last processed close: 2026-12-23; next decision day: 2027-01-01
- Pending orders: none
- Orders so far: 4; fees $2.35

## B: 70/30 SPY/GLD with 20% risk cap (SHADOW, evidence only)

- Equity **$9,583.61** (-4.16% since 2026-10-29), cash $2,340.64
- Holdings: GLD 22%, SPY 54%
- Last processed close: 2026-12-23; next decision day: 2026-12-24
- Pending orders: SPY 68%, GLD 23% (decided 2026-12-23)
- Orders so far: 9; fees $3.38

## C: 70/30 SPY/GLD, rebalanced every day (SHADOW, evidence only)

- Equity **$9,506.02** (-4.94% since 2026-10-29), cash $0.00
- Holdings: GLD 30%, SPY 70%
- Last processed close: 2026-12-23; next decision day: 2026-12-24
- Pending orders: SPY 70%, GLD 30% (decided 2026-12-23)
- Orders so far: 68; fees $2.79

Decisions use completed daily prices and fill at the next official open, exactly as backtested.
