# Paper trading status (simulated money)

## A: 70/30 SPY/GLD, monthly rebalance (MAIN)

- Equity **$9,277.82** (-7.22% since 2026-10-29), cash $0.00
- Holdings: GLD 31%, SPY 69%
- Last processed close: 2026-12-10; next decision day: 2027-01-01
- Pending orders: none
- Orders so far: 4; fees $2.35

## B: 70/30 SPY/GLD with 20% risk cap (SHADOW, evidence only)

- Equity **$9,412.89** (-5.87% since 2026-10-29), cash $2,475.45
- Holdings: GLD 23%, SPY 51%
- Last processed close: 2026-12-10; next decision day: 2026-12-11
- Pending orders: SPY 51%, GLD 18% (decided 2026-12-10)
- Orders so far: 7; fees $3.13

## C: 70/30 SPY/GLD, rebalanced every day (SHADOW, evidence only)

- Equity **$9,279.08** (-7.21% since 2026-10-29), cash $0.00
- Holdings: GLD 30%, SPY 70%
- Last processed close: 2026-12-10; next decision day: 2026-12-11
- Pending orders: SPY 70%, GLD 30% (decided 2026-12-10)
- Orders so far: 52; fees $2.69

Decisions use completed daily prices and fill at the next official open, exactly as backtested.
