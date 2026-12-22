# Paper trading status (simulated money)

## A: 70/30 SPY/GLD, monthly rebalance (MAIN)

- Equity **$9,472.61** (-5.27% since 2026-10-29), cash $0.00
- Holdings: GLD 30%, SPY 70%
- Last processed close: 2026-12-21; next decision day: 2027-01-01
- Pending orders: none
- Orders so far: 4; fees $2.35

## B: 70/30 SPY/GLD with 20% risk cap (SHADOW, evidence only)

- Equity **$9,560.07** (-4.40% since 2026-10-29), cash $3,031.55
- Holdings: GLD 22%, SPY 46%
- Last processed close: 2026-12-21; next decision day: 2026-12-22
- Pending orders: SPY 48%, GLD 19% (decided 2026-12-21)
- Orders so far: 8; fees $3.24

## C: 70/30 SPY/GLD, rebalanced every day (SHADOW, evidence only)

- Equity **$9,478.97** (-5.21% since 2026-10-29), cash $0.00
- Holdings: GLD 30%, SPY 70%
- Last processed close: 2026-12-21; next decision day: 2026-12-22
- Pending orders: SPY 70%, GLD 30% (decided 2026-12-21)
- Orders so far: 64; fees $2.78

Decisions use completed daily prices and fill at the next official open, exactly as backtested.
