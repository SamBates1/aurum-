"""Evening run of the 50/50 experiment on the Alpaca PAPER account (GitHub, after the scanners).

Reads the paper account (orders, fills, positions), rebuilds the two pots, then proposes tomorrow's orders from the
latest scans. Also copies Alpaca's order history to research/orders/orders-log.csv (the lasting record).
Manual mode (default): proposals wait for the owner's approval on the Portfolio page. Auto mode: they are submitted
through every independent check. Writes research/orders/ (proposals, state, experiment.md, orders-log.csv).
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import json  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from aurum import assessment as AS  # noqa: E402
from aurum import broker as BR  # noqa: E402
from aurum import events as EV  # noqa: E402
from aurum import experiment as EX  # noqa: E402
from aurum import fx  # noqa: E402
from aurum import scanner as SC  # noqa: E402
from aurum import universe as U  # noqa: E402
from aurum.providers import alpaca_keys, get_provider  # noqa: E402


def rankings() -> dict[str, tuple[pd.DataFrame | None, str]]:
    out = {}
    for pot in ("long-term", "swing"):
        f, m = SC.FOLDER / f"{pot}-latest.csv", SC.FOLDER / f"{pot}-latest.json"
        t = pd.read_csv(f, index_col="symbol") if f.is_file() else None
        status = json.loads(m.read_text()).get("evidence", "untested") if m.is_file() else "untested"
        out[pot] = (t, status)
    return out


def daily_frames(symbols: list[str]) -> dict[str, pd.DataFrame]:
    bars = get_provider().daily_many(symbols, days=420)
    out = {}
    now = pd.Timestamp.now(tz="America/New_York")
    for s, b in bars.items():
        d = b.copy()
        d.index = pd.DatetimeIndex(d.index.tz_convert("America/New_York").date)
        if len(d) and d.index[-1].date() >= now.date() and now.hour < 16:
            d = d.iloc[:-1]  # completed days only
        out[s] = d
    return out


def control_pool(today: pd.Timestamp, exclude: set[str], n: int = 80) -> list[str]:
    """The comparison group's candidates (D-051): a random draw, fixed by the date so a re-run gives the same draw,
    from the swing scanner's eligible pool (liquidity, price, daily range 1-6%), with the same exclusion as the ranked
    list: no earnings in the next 8 weeks. Never stops the run: an empty list just means no comparison trades today."""
    f = SC.FOLDER / "swing-pool.csv"
    if not f.is_file():
        return []
    syms = [s for s in pd.read_csv(f)["symbol"].astype(str) if s not in exclude]
    rng = np.random.default_rng(int(today.strftime("%Y%m%d")))
    out = []
    for s in rng.permutation(syms):
        if len(out) >= n:
            break
        try:
            ev = EV.company_events(s)
        except Exception:
            continue  # unknown earnings date: treated like the ranked list, which drops what it cannot check
        soon = [e for e in ev if today <= pd.Timestamp(e.date) <= today + pd.Timedelta(days=56)]
        if not soon:
            out.append(str(s))
    return out


def fetch_splits(orders: list[dict]) -> tuple[list[dict], str | None]:
    """Stock splits for every symbol Aurum has traded, since its first order. Never stops the run: on failure the pots
    are built without splits and the note says so (auto mode then holds back any symbol whose counts disagree)."""
    syms = sorted({o.get("symbol") for o in orders if BR.pot_of(o.get("client_order_id")) and o.get("symbol")})
    times = [o.get("submitted_at") for o in orders if o.get("submitted_at")]
    if not syms or not times:
        return [], None
    try:
        return get_provider().splits(syms, start=min(times)), None
    except Exception as e:
        return [], f"Stock splits could not be read from Alpaca ({type(e).__name__}); pots built without them"


def main(broker: BR.PaperBroker | None = None, frames=None, splits: list[dict] | None = None) -> dict:
    if broker is None and not alpaca_keys():
        print("No Alpaca keys: experiment not run")
        return {}
    b = broker or BR.PaperBroker()
    cfg = EX.settings()
    today = pd.Timestamp.now(tz="America/New_York").normalize().tz_localize(None)
    orders = b.orders_all()  # every page: the pots are rebuilt from the whole history (audit F6)
    open_orders = b.orders("open", 500)
    protected = {o.get("symbol") for o in open_orders if o.get("side") == "sell"}
    # unfilled swing entries sent before the latest close: the plan was for that one session (the tested rule), so
    # cancel them the same evening (risk-reducing, only Aurum's own entry orders; positions are never touched here)
    now_ny = pd.Timestamp.now(tz="America/New_York")
    last_close = now_ny.normalize() + pd.Timedelta(hours=16)
    if now_ny < last_close:
        last_close -= pd.Timedelta(days=1)
    cancelled = set()
    for o in open_orders:
        cid = o.get("client_order_id") or ""
        sub = pd.Timestamp(o.get("submitted_at") or pd.Timestamp.now(tz="UTC")).tz_convert("America/New_York")
        if (
            cid.startswith("AUR-SW-")
            and o.get("side") == "buy"
            and float(o.get("filled_qty") or 0) == 0
            and sub < last_close
        ):
            b.cancel(o["id"])
            cancelled.add(o.get("id"))
    open_buys = {"long-term": set(), "swing": set()}
    for o in open_orders:
        pot = BR.pot_of(o.get("client_order_id"))
        if pot in open_buys and o.get("side") == "buy" and o.get("id") not in cancelled:
            open_buys[pot].add(o.get("symbol"))
    split_note = None
    if splits is None:
        splits, split_note = fetch_splits(orders)
    known_levels = EX.levels_from_orders(orders, splits)
    pots = BR.ledgers_from_orders(orders, cfg.get("pots", {"long-term": 50_000, "swing": 50_000}), splits)
    positions = b.positions()
    prices = {p["symbol"]: float(p.get("current_price") or 0) for p in positions}
    diff = BR.reconcile(pots, positions)
    # which of yesterday's proposals actually went to Alpaca
    prev = EX.load()
    sent_ids = {o.get("client_order_id") for o in orders}
    done = [
        p
        for p in prev.get("proposals", [])
        if EX.Proposal(**{k: p[k] for k in EX.Proposal.__dataclass_fields__})
        .request(EX.plan_id(prev["asof"], p))
        .client_id()
        in sent_ids
    ]
    state = EX.load_state()
    split_notes = EX.adjust_plans_for_splits(state, splits)  # before new plans are added (those are already converted)
    state = EX.update_state(state, pots, done, today, known_levels)
    ranks = rankings()
    held_all = {s for led in pots.values() for s in led["positions"]}
    cands = set(held_all) | {"SPY"}
    for pot, (t, _) in ranks.items():
        if t is not None:
            cands |= set(t.index if EX.learning(pot) else t.index[: EX.LIMITS[pot]["candidates"]])
    pool = control_pool(today, held_all | cands) if EX.learning("swing").get("control_share") else []
    daily = frames if frames is not None else daily_frames(sorted(cands | set(pool)))
    regime = AS.market_regime(daily["SPY"]) if "SPY" in daily else None
    try:
        rate = fx.rate()
    except Exception:
        rate = fx.Rate(fx.SYNTHETIC_RATE, "-", "assumed")
    snap = U.load()
    fractionable = (
        set(snap.assets.index[snap.assets["fractionable"].astype(str).str.lower() == "true"]) if snap else set()
    )
    proposals, notes = [], []
    for pot, led in pots.items():
        mv = sum(q["qty"] * prices.get(s, q["cost"] / max(q["qty"], 1e-9)) for s, q in led["positions"].items())
        t, status = ranks.get(pot, (None, "untested"))
        if t is None:
            notes.append(f"{pot}: no scan available")
            continue
        last = {s: daily[s]["Close"].iloc[-1] for s in daily if len(daily[s])}
        held = {s: q for s, q in led["positions"].items()}
        ps = EX.propose(
            pot,
            led["cash"] + mv,
            led["cash"],
            held,
            t,
            status,
            daily,
            rate.usd_per_gbp,
            state.get(pot, {}),
            today,
            regime,
            fractionable,
            protected,
            open_buys.get(pot),
            known_levels,
            notes,
            control_pool=pool if pot == "swing" else None,
        )
        for p in ps:
            p.plan["reference_price"] = float(last.get(p.symbol, 0) or 0)
        proposals += ps
        notes.append(
            f"{pot}: value ${led['cash'] + mv:,.0f}, cash ${led['cash']:,.0f}, "
            f"{len(led['positions'])} positions, {len(ps)} proposals ({status})"
        )
    asof = str((max(d.index[-1] for d in daily.values() if len(d))).date()) if daily else str(today.date())
    notes += split_notes + ([split_note] if split_note else [])
    if diff:
        notes.append("Reconciliation differences: " + "; ".join(diff))
    st = BR.settings()
    if st["enabled"] and st["mode"] == "auto":
        try:
            equity = float(b.account().get("equity") or 0)
        except Exception:
            equity = 0.0  # unknown: auto_review then holds back every buy
        mismatched = {d.split(":")[0] for d in diff}
        buys_sent = 0
        for p in proposals:
            held_back = EX.auto_review(
                p, mismatched=mismatched, equity=equity, start_cash=float(cfg.get("start_cash_usd") or 100_000),
                buys_sent=buys_sent,
            )  # fmt: skip
            if held_back:
                p.status = held_back
                continue
            ref = p.plan.get("reference_price")
            if not ref:  # never check an order against a made-up price (audit G2)
                p.status = "blocked: no reference price to check the order against"
                continue
            try:
                (b.submit_exit if (p.side == "sell" and p.type == "market") else b.submit)(
                    p.request(EX.plan_id(asof, {"pot": p.pot, "symbol": p.symbol, "side": p.side})),
                    float(ref),
                    pd.Timestamp(f"{asof} 21:00", tz="UTC"),  # the price really is that close's: say so
                    approved=True,
                )
                p.status = "submitted"
                buys_sent += p.side == "buy"
            except BR.BrokerError as e:
                p.status = f"blocked: {e}"
    EX.save(proposals, asof, notes)
    (EX.FOLDER / "state.json").write_text(json.dumps(state, indent=1, default=str))
    EX.write_orders_log(orders)
    try:  # the learning record (D-051): never stops the evening run
        from aurum import journal as J

        spy = daily["SPY"]["Close"] if "SPY" in daily and len(daily["SPY"]) else None
        j = J.write(orders, spy, asof, EX.FOLDER)
        notes.append(f"Trade journal: {len(j)} closed swing trades of the {J.TARGET_TRADES} needed (learning.md)")
    except Exception as e:
        notes.append(f"Trade journal not updated ({type(e).__name__}: {e})")
    lines = [
        "# Experiment: long-term vs swing (PAPER TRADING)",
        "",
        f"Prepared from the close of {asof}. Mode: {st['mode']}; paper orders {'ON' if st['enabled'] else 'OFF'}.",
        "",
        "Purpose (owner decision D-048, 11 Nov 2026): a test of ORDER HANDLING, and a labelled live test of two "
        "ranking signals that failed their backtest (EXP-051a). It is not evidence that either pot makes money, and "
        "no money is moved between the pots on its results.",
        "",
    ]
    lines += [f"- {n}" for n in notes]
    lines += [
        "",
        "| Pot | Side | Symbol | Shares | Limit | Stop | Target | Status | Why |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for p in proposals:
        lines.append(
            f"| {p.pot} | {p.side} | {p.symbol} | {p.qty:g} | {p.limit_price or '-'} | {p.stop_loss or '-'} | "
            f"{p.take_profit or '-'} | {p.status} | {p.reason[:120].replace('|', '/')} |"
        )
    (EX.FOLDER / "experiment.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    write_today(b, proposals, notes, orders, spy=None if frames is None else frames.get("SPY"))
    return {"proposals": proposals, "notes": notes}


def write_today(b, proposals, notes, orders, spy=None) -> None:
    """research/orders/today.md: the one-page answer to "how is it doing and what needs me?" (daily_summary).
    Never stops the evening run: a failure here is reported in the file instead."""
    from aurum import daily_summary as DS

    path = EX.FOLDER / "today.md"
    try:
        eq_file = EX.FOLDER / "equity.csv"
        if not eq_file.is_file():
            return
        eq = pd.read_csv(eq_file, index_col=0, parse_dates=True)
        if spy is None:
            spy = get_provider().daily_many(["SPY"], start=DS.START).get("SPY")
        s = DS.build(
            eq,
            spy,
            orders,
            b.positions(),
            b.orders("open", 500),
            waiting=sum(1 for p in proposals if p.status == "proposed"),
            notes=notes,
            start_cash=EX.settings().get("pots") or None,
        )
        path.write_text(DS.to_markdown(s))
    except Exception as e:  # the summary is a convenience; the proposals above are what matter
        path.write_text(f"# Today\n\nThe summary could not be built tonight: {type(e).__name__}: {e}\n")


if __name__ == "__main__":
    main()
