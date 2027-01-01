# Paper trading status (simulated money)

## A: 70/30 SPY/GLD, monthly rebalance (MAIN)

- Equity **$9,361.62** (-6.38% since 2026-10-29), cash $0.00
- Holdings: GLD 30%, SPY 70%
- Last processed close: 2026-12-31; next decision day: 2027-01-01
- Pending orders: none
- Orders so far: 4; fees $2.35

## B: 70/30 SPY/GLD with 20% risk cap (SHADOW, evidence only)

- Equity **$9,454.17** (-5.46% since 2026-10-29), cash $1,009.85
- Holdings: GLD 22%, SPY 67%
- Last processed close: 2026-12-31; next decision day: 2027-01-01
- Pending orders: SPY 69%, GLD 24% (decided 2026-12-31)
- Orders so far: 10; fees $3.64

## C: 70/30 SPY/GLD, rebalanced every day (SHADOW, evidence only)

- Equity **$9,368.75** (-6.31% since 2026-10-29), cash $0.00
- Holdings: GLD 30%, SPY 70%
- Last processed close: 2026-12-31; next decision day: 2027-01-01
- Pending orders: SPY 70%, GLD 30% (decided 2026-12-31)
- Orders so far: 76; fees $2.84

Decisions use completed daily prices and fill at the next official open, exactly as backtested.
