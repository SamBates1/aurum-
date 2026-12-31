# Paper trading status (simulated money)

## A: 70/30 SPY/GLD, monthly rebalance (MAIN)

- Equity **$9,377.90** (-6.22% since 2026-10-29), cash $0.00
- Holdings: GLD 29%, SPY 71%
- Last processed close: 2026-12-30; next decision day: 2027-01-01
- Pending orders: none
- Orders so far: 4; fees $2.35

## B: 70/30 SPY/GLD with 20% risk cap (SHADOW, evidence only)

- Equity **$9,479.36** (-5.21% since 2026-10-29), cash $1,009.85
- Holdings: GLD 22%, SPY 68%
- Last processed close: 2026-12-30; next decision day: 2026-12-31
- Pending orders: SPY 69%, GLD 25% (decided 2026-12-30)
- Orders so far: 10; fees $3.64

## C: 70/30 SPY/GLD, rebalanced every day (SHADOW, evidence only)

- Equity **$9,383.99** (-6.16% since 2026-10-29), cash $-0.00
- Holdings: GLD 30%, SPY 70%
- Last processed close: 2026-12-30; next decision day: 2026-12-31
- Pending orders: SPY 70%, GLD 30% (decided 2026-12-30)
- Orders so far: 74; fees $2.82

Decisions use completed daily prices and fill at the next official open, exactly as backtested.
