# Universe coverage

Snapshot 2026-12-21 02:40 UTC from Alpaca asset list + SIP daily bars. Only instruments in this list are covered.

| | Count |
|---|---|
| Listed by Alpaca (US equities and ETFs) | 14,474 |
| Eligible for analysis | 4,027 |
| of which stocks | 2,737 |
| of which ETFs | 1,290 |
| of which commodity ETFs | 60 |

## Why instruments were excluded

| Reason | Count |
|---|---|
| trades N a day (needs N) | 5,627 |
| price $N.N below $N | 2,292 |
| not tradable at Alpaca | 939 |
| leveraged or inverse ETF (decays over time) | 892 |
| only N days of history | 352 |
| exchange OTC (OTC or other) | 308 |
| exchange TXSE (OTC or other) | 28 |
| no trade for N business days | 6 |
| no price data | 2 |
| trades $-N.NM a day (needs N) | 1 |

## Changes since the last snapshot

New: 42 · removed: 48 · likely ticker changes: 4

- EVFMD -> EVFM
- KRAQ -> NTAQ
- KRAQU -> NTAQU
- KRAQW -> NTAQW

Rules: price at least $5; average daily trading at least $5M over 20 days; a trade within 5 business days; at least 60 days of history; no leveraged or inverse ETFs; listed on a main exchange.

Built in 70s; 13,197 symbols returned bars.
