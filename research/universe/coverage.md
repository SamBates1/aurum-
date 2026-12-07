# Universe coverage

Snapshot 2026-12-07 04:37 UTC from Alpaca asset list + SIP daily bars. Only instruments in this list are covered.

| | Count |
|---|---|
| Listed by Alpaca (US equities and ETFs) | 14,446 |
| Eligible for analysis | 3,961 |
| of which stocks | 2,692 |
| of which ETFs | 1,269 |
| of which commodity ETFs | 66 |

## Why instruments were excluded

| Reason | Count |
|---|---|
| trades N a day (needs N) | 5,682 |
| price $N.N below $N | 2,294 |
| not tradable at Alpaca | 923 |
| leveraged or inverse ETF (decays over time) | 888 |
| only N days of history | 360 |
| exchange OTC (OTC or other) | 308 |
| exchange TXSE (OTC or other) | 23 |
| no trade for N business days | 5 |
| no price data | 2 |

## Changes since the last snapshot

New: 57 · removed: 50 · likely ticker changes: 4

- CRMT -> CRMTQ
- GPMT.PRA -> GPMTP
- SST -> SSTO
- VAXX -> VAXXD

Rules: price at least $5; average daily trading at least $5M over 20 days; a trade within 5 business days; at least 60 days of history; no leveraged or inverse ETFs; listed on a main exchange.

Built in 60s; 13,190 symbols returned bars.
