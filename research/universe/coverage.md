# Universe coverage

Snapshot 2026-12-28 03:17 UTC from Alpaca asset list + SIP daily bars. Only instruments in this list are covered.

| | Count |
|---|---|
| Listed by Alpaca (US equities and ETFs) | 14,467 |
| Eligible for analysis | 3,983 |
| of which stocks | 2,710 |
| of which ETFs | 1,273 |
| of which commodity ETFs | 60 |

## Why instruments were excluded

| Reason | Count |
|---|---|
| trades N a day (needs N) | 5,694 |
| price $N.N below $N | 2,276 |
| not tradable at Alpaca | 941 |
| leveraged or inverse ETF (decays over time) | 887 |
| only N days of history | 344 |
| exchange OTC (OTC or other) | 307 |
| exchange TXSE (OTC or other) | 28 |
| no trade for N business days | 5 |
| no price data | 2 |

## Changes since the last snapshot

New: 23 · removed: 30 · likely ticker changes: 3

- BEP.PRA -> BEPF.PRA
- CSTE -> CSTEQ
- XPON -> ENGY

Rules: price at least $5; average daily trading at least $5M over 20 days; a trade within 5 business days; at least 60 days of history; no leveraged or inverse ETFs; listed on a main exchange.

Built in 33s; 13,189 symbols returned bars.
