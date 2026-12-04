# Decision log

Every design decision, why it was made, and what would change it. Newest last.
Format: **ID — decision** (date) · context · reasons · revisit if.

**D-001 — Focus on gold, silver and gold miners** (2026-10-27)
Context: owner is a maths student applying for finance internships, with prior gold-investing experience.
Reasons: builds on existing knowledge; macro drivers (real yields, dollar, VIX) make a strong interview story;
mixes ETFs (ML + technicals) and miners (fundamentals too); free data from Yahoo and FRED.
Revisit if: the owner targets a different desk or sector (tickers live in `config.yaml`).

**D-002 — Python + Streamlit dashboard, paper trading before any real money** (2026-10-27)
Owner chose signals + paper trading, all four analysis types, web dashboard.

**D-003 — Run in GitHub Codespaces, personal GitHub account** (2026-10-27)
Claude's workspace has no market-data access; Codespaces needs no installs and has internet. Personal
(not university) account so the repository survives graduation and serves as a portfolio.

**D-004 — ML vote weighted by out-of-sample skill** (2026-10-27)
Context: first real-data run showed GLD with P(up) 79% while out-of-sample AUC was 0.50, and the ML vote
dominated the decision. Reason: a model with no proven skill must not drive trades. Weight 0 at AUC 0.50, full
at 0.56, measured point-in-time (D-009).

**D-005 — One strategy definition (`strategy.py`) for backtest, dashboard, bot and paper trading** (v0.2)
Context: audit found the backtest tested ML probabilities alone while live decisions used a composite.

**D-006 — Fills at the next open; per-ticker costs; T-bill on cash** (v0.2)
Same-close fills were optimistic; costs and cash interest were missing.

**D-007 — Signals from completed daily bars only** (v0.2)
Live decisions previously used today's partial bar, which the backtest never saw.

**D-008 — News sentiment and fundamentals: live context only, weight 0** (v0.2)
No free point-in-time history, so they cannot be backtested. Revisit if point-in-time data is obtained.

**D-009 — Point-in-time ML skill** (v0.2)
Using full-sample AUC to weight the model would be look-ahead. Only labels revealed by each date count.

**D-010 — FRED lagged two business days; untouched holdout from 2024-01-01** (v0.2)

**D-011 — Paper trading: no averaging in, stops never loosened, costs charged** (v0.2)
Audit found a top-up BUY could lower the stop.

**D-012 — Stops fill intrabar (stop price, or open after a gap)** (2026-10-27, v0.3)
Context: framework review: LEAN, Backtrader, VectorBT and Freqtrade all model stops this way; Aurum v0.2
checked the close and exited next morning, which also disagreed with its own paper trader (which reacts to
the live price). Reason: parity and realism, so adopted before testing; EXP-001 measures the effect.
Revisit if: EXP-001 shows the old convention passing the KEEP rules (would suggest stops are too tight).

**D-013 — Keep Aurum's own engine; don't adopt an external framework** (2026-10-27)
Reasons: the frameworks solve problems Aurum doesn't have (thousands of symbols, intraday data, many brokers);
heavy setup; Freqtrade and Backtrader are GPL, VectorBT has a Commons Clause; Aurum's engine is small, tested
and auditable. Revisit if: Aurum moves to live broker execution (LEAN is the strongest candidate).

**D-014 — Experiments are pre-registered; verdicts need DSR ≥ 0.5 and must hold on the holdout** (2026-10-27)
See `experiments/README.md`. Prevents the project drifting into data-mined complexity.

**D-015 — Trade-plan feature waits for EXP-007** (2026-10-27)
Owner's idea: tell me when to buy/sell, at what price, the stop, and how long to hold. Deferred at the
owner's request; EXP-007 (triple-barrier labels and exits) tests the stop/target/holding-period rules such a
plan would be built on.

**D-016 — Real-data runs happen on GitHub Actions** (2026-10-29)
Context: Claude's workspace cannot download market data, and Codespaces stops after 30 idle minutes, which most
likely cut short the first experiment run. Reasons: GitHub's runners have internet, cost nothing for a public repository,
and commit results back, so Claude can start a run (by pushing `research/experiments/RUN`) and read the
results without the owner typing commands. Revisit if: Yahoo Finance blocks GitHub's machines persistently.

**D-017 — After the first experiment run, no strategy change is adopted** (2026-10-29)
Context: 25 pre-registered variants vs the baseline on real data (`experiments/results/2026-10-29-real/`).
None met all acceptance rules; PBO across variants was 77%, i.e. the best-looking variant in one half of the
history is usually below median in the other half. Reasons: adopting the best-looking variant now would be
exactly the selection bias the rules exist to prevent. Kept: intrabar stops (D-012, confirmed by EXP-001).
Candidate: chandelier trailing stop (EXP-005) passed every rule except the deflated Sharpe (0.39 < 0.50).
Revisit if: the chandelier stop is confirmed on data not used here (EXP-009).

**D-018 — Keep next-open fills as default; check headline results with close fills** (2026-10-29)
EXP-010: rerunning the whole registry with next-close fills changed the baseline's development Sharpe by only
0.06 and changed no conclusion. Open fills were mildly flattering. Every future headline result is also run
with `--fill close` before being trusted.

**D-019 — Invested-by-default timing not adopted; volatility-sized holding becomes the candidate baseline** (2026-10-29)
EXP-013: being invested more raised returns but, when fully invested, drawdowns matched buy & hold, so the
signal's exits do not protect capital. Buy & hold had the best Sharpe of everything tested (0.30 development).
The protection comes from volatility-targeted sizing. Proposal: make "always invested, volatility-targeted"
(`vol_sized_hold`: development Sharpe 0.22, max DD −25.8%; holdout CAGR 28.3%) the baseline that every new
prediction idea must beat, so ideas are judged on whether they add anything to simply holding with sensible
sizing. To be confirmed by the owner before changing the traded strategy.

**D-019 correction** (2026-10-29, 12:45)
The `vol_sized_hold` reference used in D-019 sized each position once, at its first entry, and never resized it.
Its lower drawdowns therefore came mostly from holding part of each sleeve in cash, not from adjusting to
volatility over time. The baseline switch is **not** made on that evidence. Instead a properly rebalancing version
(`vol_hold`, EXP-014) is pre-registered with explicit adoption criteria and tested before any change.

**D-020 — Switch the traded strategy to "always invested, sized by volatility" (vol_hold)** (2026-10-29)
EXP-014 met every pre-registered adoption criterion in both periods with both fill conventions: versus the
v0.2 timing strategy, development CAGR 2.0% vs 0.8% and Sharpe 0.12 vs −0.02; holdout CAGR 24.6% vs 20.8% and
Sharpe above buy & hold's; max drawdowns 35% (development) and 64% (holdout) smaller than buy & hold.
`config.yaml: strategy.mode = vol_hold`. The ML score and reasons remain on the dashboard as context only.
The timing strategy is kept as `timing_v02` for comparison. The owner asked for the switch; it was made only
after the properly rebalancing version passed.

**D-021 — Size positions with gold implied volatility (GVZ)** (2026-10-29)
EXP-017's `vol_hold_gvz` passed all acceptance rules with both fills (DSR 0.66 / 0.63, PBO across the run 18% / 9%)
and reduced development drawdown from −27.8% to −20.8%. `strategy.vol_estimator = gvz`: 21-day volatility × (GVZ /
GLD 21-day volatility), clipped 0.5–2. If GVZ cannot be loaded or is stale, sizing falls back to plain 21-day
volatility with a visible warning. Revisit if: GVZ data becomes unreliable, or paper trading shows realised risk
far from target.

**D-022 — Place orders once a week, after Friday's close** (2026-10-29)
EXP-022: deciding orders every 5th trading day instead of daily kept the Sharpe ratio (pre-2013 +0.02, development
+0.02; other assets +0.04 / +0.01) with half the orders (20 instead of 39 per asset per year), meeting the rule fixed in
advance. Implemented as the last trading day of each week (`strategy.rebalance: weekly`); confirmed with that exact
rule as the baseline (Sharpe vs daily −0.03 / +0.01 / −0.02 open fills, +0.02 / +0.02 / +0.02 close fills). The dashboard
still shows the target every day; the bot and paper trader only act on rebalance days. Revisit if: paper trading shows
weekly drift from target causing materially larger losses than the backtest.

**D-023 — The Alpaca connection may trade whole shares at the opening auction** (2026-10-29)
EXP-022: whole-share positions changed Sharpe by at most ±0.03 for $10k and $100k accounts. Alpaca accepts fractional
quantities only as day orders [S25]; whole shares allow opening-auction (OPG) orders, the closest match to the
backtest's next-open fills.

**D-024 — Review of D-021 (GVZ sizing): kept, with a recorded weakness** (2026-10-29)
EXP-020's pre-registered check failed: in 2008-06 → 2013-10 (data no earlier test used) GVZ sizing did worse than plain
21-day sizing (ΔSharpe −0.09 open fills, −0.11 close fills). Against that: development +0.11, holdout +0.08, whole
2006–2026 period 0.38 vs 0.35, and on eight new assets 0.26 vs 0.19 over 2010–2026 (EXP-021). Kept because it was better
in 2 of 3 periods and on both asset sets over the full history; recorded as not robust across every period.
Revisit if: paper trading or a future period shows GVZ sizing behind plain sizing for a year or more.

**D-025 — Stages 5–7 add nothing; the traded strategy stays as is** (2026-10-29)
Gold fair value (EXP-024), CFTC positioning (EXP-025), and news-based risk indices (EXP-026) were all INCONCLUSIVE or
REJECTED; the chandelier stop was rejected and the miner tilt again fell short (EXP-023). Stage 8 (EXP-027) was therefore
not run, per its pre-registered rule. Candidates to watch in paper trading, not traded: miner-vs-GDX tilt (dev +0.08,
better in 100% of resamples, but not before 2013 or on other miners) and the EPU tilt (+0.02 to +0.06 in every period).
GDELT-based news scoring was rejected as infeasible to backtest point-in-time without paid data.

**D-026 — The risk level is the owner's choice; it does not change return per unit of risk** (2026-10-29)
EXP-028: over 2006–2026, volatility targets from 10% to 30% all have Sharpe 0.36–0.38 (buy & hold 0.39). Higher targets
earn more and fall further (15%: 5.7% a year, worst fall −39.7%; 25%: 7.2%, −54.2%). `target_vol` stays 0.15 until
the owner chooses.

**D-027 — Back to daily decisions, at the owner's request** (2026-10-29)
The owner prefers the bot to be able to act on any day. EXP-022 found daily and Friday-only decisions equivalent
(Sharpe differences within ±0.03 either way); daily reacts sooner after a sudden fall, at about twice the orders
(39 vs 21 per asset per year, roughly 0.1% a year more in costs). `strategy.rebalance: daily`. An order is still only
placed when an asset is more than 5 points (of its sleeve) away from target. Weekly stays available as a setting.

**D-028 — The one-account simulator is the standard backtest** (2026-10-29)
Audit finding: the backtest kept each asset in its own pot of money, while the paper trader sizes every asset against
the whole account. `aurum/portfolio.py` simulates one account exactly like the paper trader (and a broker). EXP-035:
the difference is small (≤ 0.04 Sharpe in every core period), so earlier conclusions stand; new work uses the
one-account engine.

**D-029 — Owner's strategy brief (EXP-032…036): no rule change adopted** (2026-10-29)
Twenty pre-registered variants on entries and scaling, stops and exits, circuit breakers and sizing, tested from 2006,
on eight other assets and with both fill conventions: none met the rules. Recorded findings: investing at once vs
spreading in is close to a coin-flip (lump sum ahead 54% of the time); averaging down deepens the worst fall; every stop
and exit gives up more return than it saves; fixed weights beat volatility sizing on Sharpe before 2024 but failed in
2024–2026, so volatility sizing is kept for what it does reliably, smaller falls, not for higher return per unit of
risk. The current settings sit in a flat region of the parameter grid. Near-misses to watch, not traded: 15% drawdown
breaker (fragile under close fills), fixed weights.

**D-030 — Master brief, cross-asset lab (EXP-037…044): the adopted strategy stays unchanged** (2026-10-29)
Eight pre-registered experiments on ten assets from 2006: no trend, momentum, mean-reversion, pairs, candlestick, ML
or macro signal met the rules; better volatility forecasts and covariance-based risk parity were inconclusive; the
adopted strategy is robust to one to five days' execution delay and to 2× costs. Nothing beat the S&P 500's return in
every period without a deeper worst fall, with or without leverage (EXP-037).

**D-031 — Data-audit actions** (2026-10-29)
CPER (copper ETF) excluded: paired ±30–50% bad prints in 2014–15 and 8.8% zero-volume days. FRED's high-yield spread
(BAMLH0A0HYM2) now returns only 3 years of history, so credit is measured with HYG / IEF. Futures OHLC from Yahoo
(GC=F, SI=F, HG=F) has many open/close values outside the day's range, so only futures closes are used (as before).
The price cache now refetches if the cached history starts later than requested; every result records code and data
fingerprints.

**D-032 — GVZ sizing (D-021, D-024) gains independent support** (2026-10-29)
EXP-040: GVZ-adjusted volatility was the most accurate forecast of the next 21 days' variance (QLIKE 0.209 vs 0.339
for plain 21-day) and the best-calibrated 99% VaR (0.89% breaches vs 2.32%) for gold assets. Kept.

**Owner decision pending — S&P 500 + gold** (2026-10-29)
EXP-037 found that 70% SPY + 30% GLD, rebalanced monthly, matched the S&P 500's return (11.3% a year) with a higher
Sharpe (0.69 vs 0.56) and a shallower worst fall (−38% vs −55%) over 2006–2026. It is a simple allocation, not a trading
signal, and lies outside Aurum's precious-metals mandate; adopting it is the owner's choice and is not implemented.

**D-033 — Owner's goal: profit close to the S&P 500 with protection in downturns; S&P + gold confirmed** (2026-10-29)
The owner chose both goals. EXP-045 confirmed that a 70/30 SPY/GLD mix (monthly) keeps the S&P 500's return (11.3% a
year, 2006–2026) with a Sharpe of 0.69 vs 0.56 and a worst fall of −38% vs −55%, robust to the mix (80/20–60/40),
rebalancing frequency and fill convention. Downturn overlays failed the strict pre-registered test; the 20%-volatility
risk cap was a near miss (Sharpe 0.81, worst fall −26%, but a larger loss in the fast 2020 crash). Not yet implemented
as the traded strategy: the owner is asked which allocation to paper-trade. (Resolved by D-034.)

**D-034 — Owner chose Option 3: paper-trade 70/30 SPY/GLD (main) with the risk-capped version as a shadow** (2026-10-29)
The owner's instruction ("Do option 3 for now") is implemented as two strategy definitions shared by the backtest, the
Strategy Designer and the paper trader: `strategies/spy-gld-70-30-monthly.yaml` (main: 70% SPY / 30% GLD, rebalanced on
the first trading day of each month) and `strategies/spy-gld-70-30-risk-cap.yaml` (shadow: each asset × min(1, 20% /
21-day volatility), checked daily, 5-point band). Both reproduce EXP-045's account values exactly (difference 0). They
run in separate paper ledgers (`paper.engine: spec`); the gold vol_hold bot remains available as `paper.engine:
legacy`. The owner's approvals are recorded per exact definition (spec hash) in `research/approvals.yaml`: main on the
evidence of EXP-045, shadow for evidence only (it narrowly failed EXP-045's downturn test). Editing either strategy
changes its hash and needs a new approval. Paper trading only; no real-money connection exists.

**D-035 — Strategy Designer, Fair Test, registry, risk engine and gates (master build prompt)** (2026-10-29)
New strategies are built from parts (assets, indicators, AND/OR/k-of-n rules, sizing, exits) and judged by the Fair
Test, which applies the same pre-registered rules as the labs (signal or risk path, 2× costs, DSR, holdout AND
pre-2013) plus look-ahead, accounting, execution-delay and ±20% sensitivity checks. The DSR counts every version tried
in the registry plus 100 earlier portfolio variants, so a new "winner" needs a large effect. The designer shows the
development period by default; each look at the 2024+ holdout is counted. An independent risk engine (config `risk:`)
can only cut risk. A Fair Test pass is evidence, not permission: paper trading needs every gate and the owner's
approval.

**D-036 — Owner's end goal for the platform** (2026-10-30)
The owner wants Aurum to tell him clearly **what to buy, how much, when, where (which fund / platform) and when to
sell**: live charts with indicators across every ticker, checked against a tested strategy, ending in one plain
"buy / hold / sell, amount, exit rule, reason" decision per ticker (planned: the Decision Board). Every decision will
carry its evidence status (Fair Test verdict) and states what the strategy says, not personal financial advice; the
owner makes the final call and places any real-money order himself. Aurum never trades real money.

**D-037 — 70/30 holds up for a UK investor and over 1972-2026, with one clear weakness** (2026-10-30)
EXP-046 (all tests pass): in pounds through UK funds (VUSA/SGLN) after fund fees, dividend withholding and a 0.25%
platform fee, 70/30 returned 12.7% a year over 2006-2026 with a worst month-end fall of −10% (S&P fund: 12.5%, −31%);
the modelled funds match the real ones within 0.3 pt a year. EXP-047: over 1972-2026 70/30 kept a higher Sharpe and a
far better worst decade, but **fell more than the S&P in 1980-82**, when gold crashed; it beat the S&P in only 31% of
10-year periods. EXP-048: for £1,000 + £100 a month, the cautious (1972-2026) view gives a 21% chance of being below
what was paid in after 1 year, 6% after 5 years. No change to the strategies; the owner's decision to invest is his.
Daily paper trading now runs on GitHub (first orders fill at the 2026-10-30 open).

**D-038 — A third paper account that trades every day** (2026-10-30)
The owner wanted the paper trading to show daily activity and chose to add a third account rather than change the
main strategy: `strategies/spy-gld-70-30-daily.yaml`, the same 70/30 rebalanced back to target after every close (no
band), approved as a shadow (evidence only). Orders down to $5 are allowed for this paper account only (the $25 risk
minimum would skip most daily drift); all other limits are unchanged. EXP-045 found rebalancing frequency made little
difference, so it is expected to track the main account closely with more, smaller trades and slightly higher costs.

**D-039 — Live charts and trade plans (live-charts stages 1-3)** (2026-10-30)
The owner approved the live-charts build plan. Prices come from Alpaca's free plan (IEX real-time, always labelled
as one exchange; consolidated history older than 15 minutes); charts use TradingView Lightweight Charts inside Aurum
(Live Analysis page). Strategy indicators on intraday charts use the previous close's value, and the strategy and
trade plan only use completed daily closes (today's unfinished bar is never treated as a close). The trade plan shows
a stop (the strategy's own, or 2 x ATR by default), 2R/3R targets, size in pounds (1% of a £10,000 paper account at
risk, never above the strategy's weight or the risk engine's 85% cap; tickers outside the risk engine's allowed list
get no size) and a rule-based confidence assessment (not a probability). A new engine exit, `stop_target`, is being
tested in EXP-049 before any strategy may use it. Engine fix: exits (trailing stop and the new stop/target) are now
acted on at the close that triggers them instead of waiting for the next scheduled rebalance; no saved strategy used a
trailing stop, so no approved strategy or paper account changes.

**D-040 — Recommendations are recorded every day and can't be quietly rewritten** (2026-10-30)
After each US close the paper-trading workflow records what the main strategy says about every watchlist ticker in
`research/recommendations/` (append-only, each record chained to the one before by a hash, with the strategy hash,
code version and a fingerprint of the prices used, so any record can be reproduced). Small weight moves (< 2 points)
are not reported as changes. Tickers outside the main strategy are recorded as NOT COVERED (no size): applying the
70/30 rules to a single ticker is not a recommendation. `outcomes.md` tracks how past recommendations did after
costs vs SPY; small samples are noise.

**D-041 — Stops and profit targets stay out of the strategy (EXP-049)** (2026-10-30)
Three stop-loss / take-profit versions of the 70/30 strategy were tested as pre-registered: two failed (profit
targets sell the winners; a 3-ATR stop whipsawed in 2008 and made the worst fall larger) and the 10% stop was
inconclusive (it only ever triggered in 2008). Strategy A is unchanged. The trade plan still shows a stop and
targets so the owner can see the risk of a position, labelled as not part of the tested strategy. The Live Analysis
page now also has a plain-English summary with a rule-based devil's advocate, Alpaca news, dashboard alerts (the
owner's own price alerts are kept locally in alerts.yaml) and links from the Decision Board.

**D-042 — Market platform build approved (full version)** (2026-10-30)
The owner approved the "Aurum Market Platform Build Plan": US stocks and ETFs first (UK later, prices and technicals
only), three scanners, separate long-term and swing ratings, portfolio-aware allocation, full plans in pounds, and
Alpaca paper orders built but switched off until the owner has reviewed everything. The experiment will split the
Alpaca paper account's $100,000 into a $50,000 long-term pot and a $50,000 swing pot, with pre-registered rules for
moving money between them (review every 3 months; 10 points at a time; never beyond 70/30; owner approval).
Phase 1 (data foundation): universe from Alpaca's asset list with liquidity rules, SEC point-in-time accounts,
pound/dollar rate, Fed meeting dates (from the Federal Reserve's calendar) and expected earnings dates.

**D-043 — Market platform phases 1-10 built; paper orders still off** (2026-10-30)
Built and tested: universe manager (Alpaca asset list, liquidity rules), SEC point-in-time accounts, pound/dollar
rate, Fed and earnings calendar; the factor lab and EXP-051 (pre-registered; EXP-050 not re-run because EXP-034/037/038
already answered it); long-term, swing and cross-asset scanners in five recorded stages; long-term and swing
assessments (an untested signal can never produce a BUY); portfolio view, candidate checks and four allocation
methods; complete plans in dollars and pounds with UK costs and tax notes; the Alpaca paper broker (paper address
only, off, approval per order, independent checks, duplicate prevention, emergency stop, pot ledgers,
reconciliation); Market Overview and Portfolio pages; Fundamental Analyst and Portfolio Manager on the AI desk with a
synthesis that cannot change the rule verdict; position alerts, 1/5/20/60-day grading and paper-vs-backtest drift
alarms. Paper orders stay off until the owner has reviewed everything (config `paper_orders.enabled: false`).

**D-044 — No stock signal has earned a weight yet (EXP-051a)** (2026-10-30)
All 7 price-based signals failed the pre-registered test on 1,000 US stocks, 2017-2026. Momentum (+6.4% a year,
t = 1.98) and trend strength (+10.6%, t = 1.63) were positive in every period but below the bar; buying pullbacks in
uptrends lost money reliably (-9.6% a year, t = -2.4) and is now shown as a warning. Scanner weights stay empty, all
rankings are labelled "not supported by evidence", and no assessment can say BUY. Company-account signals (EXP-051b)
wait for SEC access (the SEC refuses requests from GitHub's machines). The owner must decide what the experiment pots
do while no signal is supported (see the open question in the build plan).

**D-045 — Owner decisions after EXP-051a: SEC contact and a labelled live test** (2026-10-30)
1. The owner allowed his email as the contact address the SEC requires. It is kept in a private repository secret
   (SEC_USER_AGENT), never in the public code or reports.
2. While no signal has passed its test, the experiment ranks by the two closest signals as a clearly labelled LIVE
   TEST with paper money: momentum for the long-term pot (+6.4% a year, t 1.98) and trend strength for the swing pot
   (+10.6%, t 1.63), both of which FAILED EXP-051a. Every ranking and verdict says so; confidence is never "High";
   evidence-backed weights replace the live test as soon as a signal passes. Paper orders stay off until the owner
   says OK. Remove `experiment.live_test_signals` from config.yaml to stop the test.

**D-046 — Paper trading switched on, with the owner approving each order** (2026-10-30)
The owner gave Aurum access to place trades in the Alpaca PAPER account (simulated money). Paper orders are now on
(`paper_orders.enabled: true`) in manual mode: each weekday evening the experiment runner proposes orders for the two
$50,000 pots from the scans (exits first, then entries; long-term buys a third of each planned position; swing buys
carry a stop and target at Alpaca), and nothing is sent until the owner taps Approve on the Portfolio page. Every
independent check still applies, an emergency stop cancels all open orders, and only Alpaca's paper address exists in
the code. Rankings are the labelled live test of D-045. First orders can fill at the Monday 2 November 2026 open.

**D-047 — Fix: swing stops and targets now stay working (good till cancelled)** (2026-11-03)
The owner noticed positions sitting and sells not filling. Cause found: swing buys were sent as "day" bracket orders,
so Alpaca cancelled each position's stop and target at the close of the day it was bought; and the evening run could
not read the account because GitHub still had the old Alpaca keys. Fixes: swing brackets are now good till cancelled;
the evening run re-attaches a stop and target (one-cancels-other) to any swing position without them; unfilled swing
entries from an earlier day are cancelled (risk-reducing, Aurum's own entry orders only); exits cancel a position's
working stop/target before selling. Target levels (2R) are unchanged: one day is far too little evidence to judge them.

**D-048 — Independent audit: order-code fixes, corrected conclusions, and the Alpaca account is a plumbing test** (2026-11-11)
The owner commissioned an independent reconstruction and audit (reports: project documents `aurum-audit-phase1` to
`phase4`). Findings: the 70/30 accounts, their simulator and their books are sound; the Alpaca order code had eight
defects (F1–F8), two serious (an exit could strip a position's stop; the emergency stop cancelled every protective
stop); no past negative result was caused by a coding error. Owner approved: (1) fixes A1–A10 with a regression test
each; (2) corrections to the record, added beside the originals: EXP-045 "same return as the S&P" holds for
2006–2026 only (EXP-047: the S&P alone earned more in 69% of ten-year periods since 1972); EXP-051a's universe
favours momentum and trend and they still failed; EXP-052's "ladder is worse" comes from high-volatility trades the
scanner excludes; (3) the Alpaca account is run as a test of order handling and a labelled live test of two failed
signals. No money moves between pots on its results, and the never-implemented review settings were removed;
(4) the long-term exit rank stays at 150 as written in D-042 (the code had in effect used 100); (5) corrected
re-runs of EXP-052 and EXP-053 with the live scanner's filters, under their original pass rules. No new strategy is
adopted. Manual approval stays until the fixes have run cleanly for at least two weeks.

**D-049 — Audit follow-up: corrected re-runs and the long-term loss-limit test change nothing in the rules** (2026-11-12)
Fixes A1–A10 are live and were checked against the paper account (9 swing positions, each with a working stop and
target; plans and the order log written; no unintended proposals). Corrected re-runs of EXP-052 and EXP-053 on
live-like trades (scanner filters, live entry order; original pass rules): the plain ladder is not better (−0.20% a
trade, t −1.7), the breakeven ladder and adding to winners are worse; the swing pot keeps one 2R target and does not
add. Those trades averaged +0.58% each against +1.92% for holding every stock for the same 28 days (rough comparison,
survivors only), which does not support the swing rules beating the market. EXP-054: a loss limit on long-term
holdings (plan level, or fixed 20%) failed its test; the pot's worst fall was about −61% with or without one, because
the twelve momentum stocks fall together. No loss limit is adopted. The Alpaca account continues as a plumbing test
(D-048); nothing new is planned until the paper accounts have several months of results.

**D-050 — Automatic approval of Alpaca paper orders; stock splits in the pot ledgers** (2026-12-04)
Owner decision: the evening run decides and sends the paper account's buys and sells itself (`paper_orders.mode:
auto`); the owner no longer approves each order. The manual-approval condition in D-048 was met (fixes live since
12 Nov, more than two weeks without an order-handling fault). Every order still passes every broker check (pause,
price age, order and position size, buying power, no shorting, no duplicates), and auto mode adds its own review
(`experiment.auto_review`): no order for a symbol whose share count disagrees with Alpaca's; no new buys while the
account is below 85% of its $100,000 start (sales continue); at most 4 new buys a night; a buy's limit no more than
3% above its close, its stop below and target above the entry. Orders prepared from an old close are refused by the
price-age check if the run happens while the market is open. Every decision and reason is saved with the proposals
and in the committed order log. Setting `mode: manual` restores the Approve button. Same day: SNDK's 8-for-1 split
showed that pots were rebuilt from orders only, so a split left Aurum with 1/8 of the shares Alpaca held and plans in
pre-split prices (its staged "pullback to $1,052" buy would have triggered at once). Splits are now read from
Alpaca's corporate-actions data and applied to the pots, the saved stops, targets and staged buys, once each.

**D-051 — About 20x more swing trades, for learning; a random comparison group; a trade journal** (2026-12-04)
Owner decision: the Alpaca account's purpose is to learn, and learning needs many more data points. After a month the
swing pot had closed 10 trades (about 0.4 a trading day); telling a 1%-a-trade edge from luck needs about 400, which
at that pace takes about four years. Changes (`experiment.learning.swing`): up to 120 positions (was 8), at most $400
a stock (was $5,000) and about $50 lost at a stop (was $375), so the pot's total risk is similar but spread over 15x
as many names; a broad entry rule (any ranked name with a breakout or strong-trend setup; pullbacks stay out, EXP-051a)
whose old filters (score >= 80, RSI, market state) are recorded with each order instead of applied; and one new entry
in five drawn at random, by date, from the scanner's eligible pool (same liquidity, price, daily-range and earnings
exclusions) with the same plan, stop, target and 28-day time stop. Up to 20 new buys a night while the positions fill.
Expected pace: about 9 closed trades a day, roughly 20x before, so ~400 trades in about two months. Every closed trade
goes to `research/orders/trade-journal.csv`; `learning.md` answers four questions fixed now, before the data: do the
signal's picks beat the random ones; does a higher score do better; do entries that filled below the planned zone do
worse (bracket orders cannot skip a gap-down open, so this is measured instead); how trades end. A difference counts
only with 30+ trades a group and |t| >= 2. A second overnight run (04:17 UTC) covers delayed or failed evening runs;
repeats are refused as duplicates. The long-term pot is unchanged: its holdings close over months and add few data
points. Not a profit decision: smaller positions earn and lose less per trade.

