# Paper trading status (simulated money)

## A: 70/30 SPY/GLD, monthly rebalance (MAIN)

- Equity **$9,641.35** (-3.59% since 2026-10-29), cash $0.00
- Holdings: GLD 31%, SPY 69%
- Last processed close: 2026-12-03; next decision day: 2027-01-01
- Pending orders: none
- Orders so far: 4; fees $2.35

## B: 70/30 SPY/GLD with 20% risk cap (SHADOW, evidence only)

- Equity **$9,671.25** (-3.29% since 2026-10-29), cash $3,122.76
- Holdings: GLD 22%, SPY 45%
- Last processed close: 2026-12-03; next decision day: 2026-12-04
- Pending orders: SPY 45%, GLD 18% (decided 2026-12-03)
- Orders so far: 6; fees $3.00

## C: 70/30 SPY/GLD, rebalanced every day (SHADOW, evidence only)

- Equity **$9,645.02** (-3.55% since 2026-10-29), cash $0.00
- Holdings: GLD 30%, SPY 70%
- Last processed close: 2026-12-03; next decision day: 2026-12-04
- Pending orders: SPY 70%, GLD 30% (decided 2026-12-03)
- Orders so far: 44; fees $2.64

Decisions use completed daily prices and fill at the next official open, exactly as backtested.
