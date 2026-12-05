# Paper trading status (simulated money)

## A: 70/30 SPY/GLD, monthly rebalance (MAIN)

- Equity **$9,575.86** (-4.24% since 2026-10-29), cash $0.00
- Holdings: GLD 31%, SPY 69%
- Last processed close: 2026-12-04; next decision day: 2027-01-01
- Pending orders: none
- Orders so far: 4; fees $2.35

## B: 70/30 SPY/GLD with 20% risk cap (SHADOW, evidence only)

- Equity **$9,631.40** (-3.69% since 2026-10-29), cash $3,122.76
- Holdings: GLD 23%, SPY 45%
- Last processed close: 2026-12-04; next decision day: 2026-12-07
- Pending orders: SPY 45%, GLD 19% (decided 2026-12-04)
- Orders so far: 6; fees $3.00

## C: 70/30 SPY/GLD, rebalanced every day (SHADOW, evidence only)

- Equity **$9,578.15** (-4.22% since 2026-10-29), cash $-0.00
- Holdings: GLD 31%, SPY 69%
- Last processed close: 2026-12-04; next decision day: 2026-12-07
- Pending orders: SPY 70%, GLD 30% (decided 2026-12-04)
- Orders so far: 46; fees $2.65

Decisions use completed daily prices and fill at the next official open, exactly as backtested.
