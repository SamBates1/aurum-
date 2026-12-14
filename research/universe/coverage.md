# Universe coverage

Snapshot 2026-12-14 10:59 UTC from Alpaca asset list + SIP daily bars. Only instruments in this list are covered.

| | Count |
|---|---|
| Listed by Alpaca (US equities and ETFs) | 14,480 |
| Eligible for analysis | 3,975 |
| of which stocks | 2,690 |
| of which ETFs | 1,285 |
| of which commodity ETFs | 68 |

## Why instruments were excluded

| Reason | Count |
|---|---|
| trades N a day (needs N) | 5,656 |
| price $N.N below $N | 2,315 |
| not tradable at Alpaca | 938 |
| leveraged or inverse ETF (decays over time) | 891 |
| only N days of history | 351 |
| exchange OTC (OTC or other) | 312 |
| exchange TXSE (OTC or other) | 23 |
| no price data | 12 |
| no trade for N business days | 6 |
| trades $-N.NM a day (needs N) | 1 |

## Changes since the last snapshot

New: 83 · removed: 49 · likely ticker changes: 8

- AFJK -> AFJKF
- AHT.PRD -> AHTDP
- AHT.PRG -> AHTGP
- AHT.PRI -> AHTIP
- INV -> INVVQ
- JBDI -> ZYMX
- LVWRW -> LVWWQ
- TGL -> TSGB

Rules: price at least $5; average daily trading at least $5M over 20 days; a trade within 5 business days; at least 60 days of history; no leveraged or inverse ETFs; listed on a main exchange.

Built in 42s; 13,195 symbols returned bars.
