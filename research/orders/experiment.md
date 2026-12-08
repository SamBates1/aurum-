# Experiment: long-term vs swing (PAPER TRADING)

Prepared from the close of 2026-12-07. Mode: auto; paper orders ON.

Purpose (owner decision D-048, 11 Nov 2026): a test of ORDER HANDLING, and a labelled live test of two ranking signals that failed their backtest (EXP-051a). It is not evidence that either pot makes money, and no money is moved between the pots on its results.

- long-term: value $48,253, cash $37,457, 12 positions, 2 proposals (live-test)
- swing: value $48,853, cash $8,144, 45 positions, 25 proposals (live-test)
- Trade journal: 12 closed swing trades of the 400 needed (learning.md)

| Pot | Side | Symbol | Shares | Limit | Stop | Target | Status | Why |
|---|---|---|---|---|---|---|---|---|
| long-term | sell | LITE | 1.7402 | - | - | - | submitted | fell out of the scanner's top 150 |
| long-term | buy | AGL | 6.4298 | 105.66 | - | - | submitted | BUY (live-test): Score 99/100; 2 points for, 0 against; LIVE TEST: the ranking signal failed its test (EXP-051a) and is  |
| swing | sell | GMAB | 58 | - | - | - | blocked: the sale of GMAB failed (HTTP 403 POST /v2/orders: {"available":"0","code":40310000,"existing_qty":"58","held_for_orders":"58","message":"insufficient qty available for order (requested: 58, available: 0)","related_orders":["337ca3df-6945-408f-9b3a-2742af4047f8"],"symbol":"GMAB"}); its stop and target were put back | time stop: held 28 days without reaching the target |
| swing | sell | FIGS | 145 | - | - | - | blocked: the sale of FIGS failed (HTTP 403 POST /v2/orders: {"available":"0","code":40310000,"existing_qty":"145","held_for_orders":"145","message":"insufficient qty available for order (requested: 145, available: 0)","related_orders":["eb84e985-ed89-4ed0-8751-e6a5b5791105"],"symbol":"FIGS"}); its stop and target were put back | time stop: held 28 days without reaching the target |
| swing | buy | ATEN | 10 | 37.17 | 32.6 | 44.79 | blocked: an open buy order for ATEN already exists | BUY (live-test): Score 95/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal f |
| swing | buy | VERX | 20 | 18.89 | 18.27 | 19.56 | submitted | BUY (live-test): Score 93/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | VNT | 8 | 46.27 | 43.41 | 51.04 | submitted | BUY (live-test): Score 91/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | BIIB | 1 | 297.93 | 271.43 | 342.1 | submitted | BUY (live-test): Score 90/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | XENE | 9 | 42.15 | 40.68 | 43.98 | submitted | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | ADMA | 29 | 13.29 | 12.0 | 15.45 | submitted | BUY (live-test): Score 89/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | INSM | 2 | 171.98 | 159.55 | 192.42 | submitted | WAIT (live-test): Score 87/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sig |
| swing | buy | KD | 22 | 17.6 | 15.61 | 20.92 | submitted | BUY (live-test): Score 87/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | AXGN | 6 | 63.56 | 58.82 | 71.45 | submitted | BUY (live-test): Score 87/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | VGK | 4 | 87.16 | 86.41 | 87.75 | submitted | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | ACHC | 10 | 37.4 | 33.99 | 43.07 | submitted | BUY (live-test): Score 87/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | PVH | 4 | 96.71 | 88.32 | 109.89 | submitted | BUY (live-test): Score 86/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | APLE | 19 | 20.29 | 19.31 | 21.91 | submitted | BUY (live-test): Score 86/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | CHKP | 2 | 179.52 | 172.09 | 189.35 | submitted | BUY (live-test): Score 86/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | S | 12 | 32.69 | 28.5 | 39.66 | submitted | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | FLYW | 16 | 24.16 | 22.08 | 27.62 | submitted | BUY (live-test): Score 85/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | ICLR | 1 | 212.38 | 193.42 | 243.98 | submitted | BUY (live-test): Score 85/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | TBBB | 5 | 67.5 | 63.82 | 73.39 | submitted | BUY (live-test): Score 85/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | CON | 8 | 44.83 | 42.25 | 49.13 | submitted | BUY (live-test): Score 85/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal f |
| swing | buy | TWLO | 2 | 184.5 | 177.94 | 190.35 | submitted | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
| swing | buy | ACM | 4 | 87.11 | 81.1 | 96.68 | held back: 20 new buys already sent tonight | WAIT (live-test): Score 84/100; setup: breakout to a 20-day high on above-average volume; LIVE TEST: the ranking signal  |
| swing | buy | SAIC | 2 | 168.64 | 153.86 | 193.28 | held back: 20 new buys already sent tonight | BUY (live-test): Score 84/100; setup: strong trend (ADX above 25, above the 50-day average); LIVE TEST: the ranking sign |
| swing | buy | RSP | 1 | 218.65 | 213.88 | 225.57 | held back: 20 new buys already sent tonight | COMPARISON GROUP: picked at random from the eligible pool (D-051) |
