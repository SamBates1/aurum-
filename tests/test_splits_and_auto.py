"""Stock splits in the pot ledgers and saved plans (SNDK 8-for-1, Dec 2026) and auto mode's own review (D-050)."""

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
    assert "already sent tonight" in _review(_buy(), buys_sent=4)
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
    assert sum(1 for p in out["proposals"] if p.side == "buy" and p.status == "submitted") <= 4
    assert all(s == "submitted" or s.startswith(("held back", "blocked")) for s in statuses)
    assert EX.load(tmp_path)["proposals"]  # every decision is saved with its reason
