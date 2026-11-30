# Universe coverage

Snapshot 2026-11-30 00:28 UTC from Alpaca asset list + SIP daily bars. Only instruments in this list are covered.

| | Count |
|---|---|
| Listed by Alpaca (US equities and ETFs) | 14,439 |
| Eligible for analysis | 3,981 |
| of which stocks | 2,691 |
| of which ETFs | 1,290 |
| of which commodity ETFs | 67 |

## Why instruments were excluded

| Reason | Count |
|---|---|
| trades N a day (needs N) | 5,662 |
| price $N.N below $N | 2,303 |
| not tradable at Alpaca | 919 |
| leveraged or inverse ETF (decays over time) | 881 |
| only N days of history | 364 |
| exchange OTC (OTC or other) | 308 |
| exchange TXSE (OTC or other) | 14 |
| no trade for N business days | 6 |
| no price data | 1 |

## Changes since the last snapshot

New: 44 · removed: 30 · likely ticker changes: 4

- AMZE -> AMZED
- BIP.PRA -> BIPF.PRA
- BIP.PRB -> BIPF.PRB
- LIPO -> LIPOQ

Rules: price at least $5; average daily trading at least $5M over 20 days; a trade within 5 business days; at least 60 days of history; no leveraged or inverse ETFs; listed on a main exchange.

Built in 68s; 13,197 symbols returned bars.
