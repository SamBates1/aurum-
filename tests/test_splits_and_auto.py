"""Stock splits in the pot ledgers and saved plans (SNDK 8-for-1, Dec 2026) and auto mode's own review (D-050)."""

import numpy as np
import pandas as pd
from test_broker import FakeAlpaca
from test_experiment import _daily, _ranking

from aurum import broker as BR
from aurum import experiment as EX

SPLIT = [{"symbol": "SNDK", "ex_date": "2026-11-28", "ratio": 8.0}]
BUY = {
    "client_order_id": "AUR-LT-b1", "symbol": "SNDK", "side": "buy", "filled_qty": "1.2669",
    "filled_avg_price": "1138.89", "filled_at": "2026-11-02T14:32:15Z", "submitted_at": "2026-11-02T09:01:14Z",
}  # fmt: skip
ALPACA_NOW = [{"symbol": "SNDK", "qty": "10.1352"}]


def test_split_is_applied_to_the_pot_so_it_matches_alpaca():
    without = BR.ledgers_from_orders([BUY], {"long-term": 50_000})
    assert BR.reconcile(without, ALPACA_NOW), "the old behaviour: 1.2669 against Alpaca's 10.1352"
    pots = BR.ledgers_from_orders([BUY], {"long-term": 50_000}, SPLIT)
    pos = pots["long-term"]["positions"]["SNDK"]
    assert pos["qty"] == 10.1352 and abs(pos["cost"] - 1.2669 * 1138.89) < 1e-6  # same money paid, 8× the shares
    assert BR.reconcile(pots, ALPACA_NOW) == []


def test_split_before_the_buy_changes_nothing_and_a_later_sale_closes_the_position():
    early = [{"symbol": "SNDK", "ex_date": "2026-10-01", "ratio": 8.0}]
    pots = BR.ledgers_from_orders([BUY], {"long-term": 50_000}, early)
    assert pots["long-term"]["positions"]["SNDK"]["qty"] == 1.2669
    sell = {
        "client_order_id": "AUR-LT-s1", "symbol": "SNDK", "side": "sell", "filled_qty": "10.1352",
        "filled_avg_price": "150", "filled_at": "2026-12-10T15:00:00Z",
    }  # fmt: skip
    led = BR.ledgers_from_orders([BUY, sell], {"long-term": 50_000}, SPLIT)["long-term"]
    assert "SNDK" not in led["positions"]
    assert abs(led["cash"] - (50_000 - 1.2669 * 1138.89 + 10.1352 * 150)) < 1e-6
    assert abs(led["realised"] - (10.1352 * 150 - 1.2669 * 1138.89)) < 1e-6


def test_saved_plan_is_converted_once_including_staged_buys():
    state = {
        "long-term": {
            "SNDK": {
                "opened": "2026-11-03", "stop": 953.56, "targets": [["2R", 1545.54, 2.0]],
                "tranches_left": [["on a pullback to the zone's low", 1052.23, 1.2669]],
            }
        },
        "swing": {},
    }  # fmt: skip
    notes = EX.adjust_plans_for_splits(state, SPLIT)
    p = state["long-term"]["SNDK"]
    assert notes and p["stop"] == round(953.56 / 8, 4) and p["targets"][0][1] == round(1545.54 / 8, 4)
    # the pullback buy is at the new price for 8x the shares: at ~$140 it must not trigger as if $1,052 were the level
    assert p["tranches_left"][0][1:] == [round(1052.23 / 8, 4), round(1.2669 * 8, 6)]
    assert EX.adjust_plans_for_splits(state, SPLIT) == [] and p["stop"] == round(953.56 / 8, 4)  # idempotent


def test_new_plan_built_from_converted_levels_is_not_converted_again():
    bracket = {
        "client_order_id": "AUR-SW-x", "symbol": "ABC", "side": "buy", "submitted_at": "2026-11-20T10:00:00Z",
        "legs": [{"type": "limit", "limit_price": "120"}, {"type": "stop", "stop_price": "90"}],
    }  # fmt: skip
    split = [{"symbol": "ABC", "ex_date": "2026-11-25", "ratio": 2.0}]
    lv = EX.levels_from_orders([bracket], split)
    assert lv["ABC"] == {"stop": 45.0, "target": 60.0}
    held = {"qty": 20, "cost": 2000, "opened": "2026-11-20", "splits": ["2026-11-25"]}
    pots = {"swing": {"positions": {"ABC": held}}}
    state = EX.update_state({"swing": {}}, pots, [], pd.Timestamp("2026-12-04"), lv)
    assert EX.adjust_plans_for_splits(state, split) == [] and state["swing"]["ABC"]["stop"] == 45.0


def test_provider_reads_forward_and_reverse_splits(monkeypatch):
    from aurum.providers import alpaca as A

    def fake_get(url, params=None, timeout=30):
        assert url.endswith("/v1/corporate-actions") and "forward_split" in params["types"]
        return {
            "corporate_actions": {
                "forward_splits": [{"symbol": "SNDK", "ex_date": "2026-11-28", "new_rate": 8, "old_rate": 1}],
                "reverse_splits": [{"symbol": "XYZ", "ex_date": "2026-11-20", "new_rate": 1, "old_rate": 10}],
            },
            "next_page_token": None,
        }

    monkeypatch.setattr(A, "_get", fake_get)
    out = A.AlpacaProvider().splits(["SNDK", "XYZ"], start="2026-11-01", end="2026-12-04")
    assert out == [
        {"symbol": "XYZ", "ex_date": "2026-11-20", "ratio": 0.1},
        {"symbol": "SNDK", "ex_date": "2026-11-28", "ratio": 8.0},
    ]


# ---- auto mode -------------------------------------------------------------------------------------------------
def _buy(sym="ABC", limit=100.5, stop=95.0, target=110.0, ref=100.0):
    return EX.Proposal("swing", sym, "buy", 10, "limit", limit, target, stop, "test", {"reference_price": ref})


def _review(p, **kw):
    args = {"mismatched": set(), "equity": 98_000, "start_cash": 100_000, "buys_sent": 0, "cfg": {}} | kw
    return EX.auto_review(p, **args)


def test_auto_review_sends_a_sound_buy_and_holds_back_the_rest():
    assert _review(_buy()) is None
    assert "disagrees with Alpaca" in _review(_buy("SNDK"), mismatched={"SNDK"})
    assert "below 85%" in _review(_buy(), equity=84_000)
    assert "below 85%" in _review(_buy(), equity=0)  # account unreadable: no new risk
    assert "already sent tonight" in _review(_buy(), buys_sent=20)
    assert "above the close" in _review(_buy(limit=104.0))
    assert "stop is not below" in _review(_buy(stop=101.0))
    assert "target is not above" in _review(_buy(target=100.0))
    sell = EX.Proposal("swing", "ABC", "sell", 10, "market", None, None, None, "time stop", {"reference_price": 100})
    assert _review(sell, equity=50_000, buys_sent=9) is None  # sales are never braked
    assert "disagrees" in _review(sell, mismatched={"ABC"})


def test_full_evening_run_in_auto_mode_sends_orders_itself(tmp_path, monkeypatch):
    import run_experiment as RE

    monkeypatch.setattr(EX, "FOLDER", tmp_path)
    syms = [f"S{i}" for i in range(10)]
    daily = {s: _daily(0.002, i) for i, s in enumerate(syms)} | {"SPY": _daily(0.001, 99)}
    last = pd.Timestamp.now(tz="UTC").normalize().tz_localize(None) - pd.Timedelta(days=1)
    for d in daily.values():  # the latest close is yesterday's, as on a real evening
        d.index = d.index + (last - d.index[-1])
    monkeypatch.setattr(
        RE, "rankings", lambda: {"long-term": (_ranking(syms), "live-test"), "swing": (_ranking(syms), "live-test")}
    )
    auto = {**BR.DEFAULTS, "enabled": True, "mode": "auto"}
    fake = FakeAlpaca()
    fake_clock = fake.__call__

    def transport(method, path, body):  # the market is closed during the evening run
        return {"is_open": False} if path == "/v2/clock" else fake_clock(method, path, body)

    b = BR.PaperBroker(transport, cfg={"paper_orders": auto}, folder=tmp_path)
    monkeypatch.setattr(RE.BR, "settings", lambda cfg=None: auto)
    monkeypatch.setattr(RE.EX.BR, "settings", lambda cfg=None: auto)
    out = RE.main(broker=b, frames=daily, splits=[])
    statuses = [p.status for p in out["proposals"]]
    sent = [c for c in fake.calls if c == ("POST", "/v2/orders")]
    assert sent and statuses.count("submitted") == len(sent)
    assert sum(1 for p in out["proposals"] if p.side == "buy" and p.status == "submitted") <= 20
    assert all(s == "submitted" or s.startswith(("held back", "blocked")) for s in statuses)
    assert EX.load(tmp_path)["proposals"]  # every decision is saved with its reason


# ---- D-051: many small trades, a comparison group and the trade journal ------------------------------------------
LEARN = {"max_positions": 120, "risk_per_trade": 0.001, "max_position": 0.008, "control_share": 0.2}


def test_learning_setup_makes_many_small_trades_with_a_comparison_group(monkeypatch):
    from test_experiment import TODAY

    monkeypatch.setattr(EX, "learning", lambda pot, cfg=None: LEARN if pot == "swing" else {})
    syms = [f"T{i}" for i in range(60)]
    ctl = [f"C{i}" for i in range(30)]
    daily = {s: _daily(0.003, 10 + i) for i, s in enumerate(syms)} | {
        s: _daily(0.0, 200 + i) for i, s in enumerate(ctl)
    }
    ps = EX.propose(
        "swing", 50_000, 50_000, {}, _ranking(syms), "live-test", daily, 1.3, {}, TODAY, control_pool=ctl
    )  # fmt: skip
    sig = [p for p in ps if p.plan["features"]["group"] == "signal"]
    com = [p for p in ps if p.plan["features"]["group"] == "control"]
    assert len(sig) > 8 and com, "far more than the old 8 positions, and some comparison trades"
    assert all(p.symbol.startswith("C") and "COMPARISON" in p.reason for p in com)
    for p in ps:  # small: at most $400 a stock and about $50 lost at the stop
        assert p.qty * p.limit_price <= 0.008 * 50_000 * 1.01
        assert p.qty * (p.limit_price - p.stop_loss) <= 0.001 * 50_000 * 1.6
        assert p.stop_loss < p.limit_price < p.take_profit and p.qty == int(p.qty)
    assert sum(p.qty * p.limit_price for p in ps) <= 50_000
    first20 = ps[:20]  # a nightly cap of 20 keeps both groups in proportion
    assert any(p.plan["features"]["group"] == "control" for p in first20)
    assert all(p.plan["features"]["score"] is not None for p in sig)
    # little free cash (old positions still held): the comparison group still gets its share
    few = EX.propose(
        "swing", 50_000, 4_000, {}, _ranking(syms), "live-test", daily, 1.3, {}, TODAY, control_pool=ctl
    )  # fmt: skip
    assert any(p.plan["features"]["group"] == "control" for p in few)
    assert sum(p.qty * p.limit_price for p in few) <= 4_000


def _o(cid, sym, side, qty, px, at, typ="limit", limit=None, legs=None):
    return {"client_order_id": cid, "symbol": sym, "side": side, "filled_qty": str(qty), "filled_avg_price": str(px),
            "filled_at": at, "type": typ, "limit_price": limit, "legs": legs}  # fmt: skip


def test_journal_pairs_entries_and_exits_and_answers_too_early():
    from aurum import journal as J

    buy = _o("AUR-SW-1", "ABC", "buy", 10, 19.0, "2026-12-07T14:31:00Z", limit="20.5")
    stop_leg = {"symbol": "ABC", "side": "sell", "filled_qty": "10", "filled_avg_price": "18.5",
                "filled_at": "2026-12-09T15:00:00Z", "type": "stop"}  # fmt: skip
    buy["legs"] = [stop_leg]
    win = _o("AUR-SW-2", "XYZ", "buy", 5, 40.0, "2026-12-07T14:32:00Z")
    win_exit = _o("AUR-SW-3", "XYZ", "sell", 5, 44.0, "2026-12-10T15:00:00Z", typ="limit")
    props = {
        "AUR-SW-1": {"asof": "2026-12-04", "plan": {"stop": 18.6, "reference_price": 20.0, "entry_zone": [19.75, 20.25],
                     "features": {"group": "signal", "score": 90.0, "setup": "strong trend"}}},
        "AUR-SW-2": {"asof": "2026-12-04", "plan": {"stop": 38.0, "reference_price": 40.0, "entry_zone": [39.5, 40.5],
                     "features": {"group": "control"}}},
    }  # fmt: skip
    spy = pd.Series([100.0, 101.0, 102.0, 103.0], index=pd.bdate_range("2026-12-07", periods=4))
    j = J.build([buy, win, win_exit], props, spy)
    a, x = j.set_index("symbol").loc["ABC"], j.set_index("symbol").loc["XYZ"]
    assert a["group"] == "signal" and a["exit_kind"] == "stop" and a["filled_below_zone"]
    assert abs(a["return"] - (18.5 / 19 - 1)) < 1e-12 and abs(a["market_return"] - 0.02) < 1e-12
    assert abs(a["r_multiple"] - (18.5 - 19) / (19 - 18.6)) < 1e-9
    assert x["group"] == "control" and x["exit_kind"] == "target" and abs(x["return"] - 0.1) < 1e-12
    md = J.report(j, "2026-12-10")
    assert "2 closed trades" in md and "too early" in md and "| control | 1 |" in md


def test_journal_report_needs_30_a_side_and_t_of_2():
    from aurum import journal as J

    rng = np.random.default_rng(0)
    rows = [{"group": "signal", "return": r, "excess_return": r, "r_multiple": r * 10, "pnl_usd": r * 100,
             "filled_below_zone": False, "exit_kind": "stop", "score": 50 + i % 50}
            for i, r in enumerate(rng.normal(0.03, 0.02, 40))]  # fmt: skip
    rows += [{"group": "control", "return": r, "excess_return": r, "r_multiple": r * 10, "pnl_usd": r * 100,
              "filled_below_zone": True, "exit_kind": "target", "score": None}
             for r in rng.normal(0.0, 0.02, 40)]  # fmt: skip
    md = J.report(pd.DataFrame(rows), "2027-03-01")
    assert "Yes: the ranking and setup add value" in md
