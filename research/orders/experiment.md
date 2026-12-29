# Experiment: long-term vs swing (PAPER TRADING)

Prepared from the close of 2026-12-28. Mode: auto; paper orders ON.

Purpose (owner decision D-048, 11 Nov 2026): a test of ORDER HANDLING, and a labelled live test of two ranking signals that failed their backtest (EXP-051a). It is not evidence that either pot makes money, and no money is moved between the pots on its results.

- long-term: value $1,680,704,353,051, cash $49,694, 2 positions, 1 proposals (live-test)
- ACTION NEEDED: PSX has no working stop at Alpaca and its original stop is not on record. Set a stop for it by hand in Alpaca.
- ACTION NEEDED: GDDY has no working stop at Alpaca and its original stop is not on record. Set a stop for it by hand in Alpaca.
- ACTION NEEDED: GILD has no working stop at Alpaca and its original stop is not on record. Set a stop for it by hand in Alpaca.
- ACTION NEEDED: MANH has no working stop at Alpaca and its original stop is not on record. Set a stop for it by hand in Alpaca.
- swing: value $491,429,919,845,232, cash $53,045, 50 positions, 2 proposals (live-test)
- Reconciliation differences: AEHR: Aurum's pots hold 0, Alpaca shows 19.6771; ATEX: Aurum's pots hold 0, Alpaca shows 8.1092; AXTI: Aurum's pots hold 0, Alpaca shows 19.5721; BAND: Aurum's pots hold 0, Alpaca shows 22.2657; ERAS: Aurum's pots hold 0, Alpaca shows 116.144; GDDY: Aurum's pots hold -40, Alpaca shows 0; GILD: Aurum's pots hold -29, Alpaca shows 0; ICLR: Aurum's pots hold -17, Alpaca shows 1; LITE: Aurum's pots hold -1.7402, Alpaca shows 0; MANH: Aurum's pots hold -20, Alpaca shows 0; MU: Aurum's pots hold 0, Alpaca shows 1.322; MXL: Aurum's pots hold 0, Alpaca shows 16.2036; PSX: Aurum's pots hold -17, Alpaca shows 0; RXO: Aurum's pots hold -168, Alpaca shows 13; SNDK: Aurum's pots hold 0, Alpaca shows 10.1352; SYRE: Aurum's pots hold 0, Alpaca shows 9.009; TWST: Aurum's pots hold 0, Alpaca shows 3.1981; TXG: Aurum's pots hold 0, Alpaca shows 6.9465
- Trade journal: 105 closed swing trades of the 400 needed (learning.md)

| Pot | Side | Symbol | Shares | Limit | Stop | Target | Status | Why |
|---|---|---|---|---|---|---|---|---|
| long-term | sell | LITE | -1.7402 | - | - | - | held back: Aurum's share count for LITE disagrees with Alpaca's (see reconciliation) | fell out of the scanner's top 150 |
| swing | sell | GDYN | 268 | - | - | - | submitted | time stop: held 28 days without reaching the target |
| swing | sell | CDNA | 42 | - | - | - | submitted | time stop: held 28 days without reaching the target |
