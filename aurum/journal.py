"""Trade journal and learning report for the Alpaca swing pot (D-051).

One row per closed swing trade, rebuilt every evening from Alpaca's own order history (the lasting record) and the
saved proposal files (what was known when each entry was planned). Nothing here places or changes an order.

    research/orders/trade-journal.csv   every closed trade: entry, exit, return, R, days, exit type, the market's
                                        return over the same days, and the features recorded at entry
    research/orders/learning.md         what the trades so far say, with sample sizes and how sure each answer is

The report answers a fixed set of questions written down before the data exist (so it cannot be tuned to the
results): do the signal trades beat the random comparison group; does a higher score do better; do entries that
filled after a drop below the planned zone do worse; which exit is most common. A difference is only called a finding
when both groups have at least 30 trades and |t| >= 2; before that the report says "too early".
"""

from __future__ import annotations

import glob
import json
from pathlib import Path

import numpy as np
import pandas as pd

from . import broker as BR

FOLDER = Path(__file__).resolve().parent.parent / "research" / "orders"
TARGET_TRADES = 400  # enough to tell a 1%-a-trade edge from luck at the swing pot's spread (D-048)
MIN_GROUP = 30


def proposal_index(folder: Path = FOLDER) -> dict[str, dict]:
    """{client_order_id: proposal} for every saved proposal (client ids are deterministic, so they can be recomputed
    from the proposal and its date)."""
    from . import experiment as EX

    out = {}
    for f in sorted(glob.glob(str(folder / "proposals-20*.json"))):
        try:
            d = json.loads(Path(f).read_text())
        except Exception:
            continue
        for p in d.get("proposals", []):
            try:
                prop = EX.Proposal(**{k: p[k] for k in EX.Proposal.__dataclass_fields__ if k in p})
                out[prop.request(EX.plan_id(d["asof"], p)).client_id()] = p | {"asof": d["asof"]}
            except Exception:
                continue
    return out


def _fills(orders: list[dict]) -> list[dict]:
    flat = []
    for o in orders:
        flat.append(o)
        for leg in o.get("legs") or []:
            flat.append(dict(leg, client_order_id=o.get("client_order_id"), _leg=True))
    out = []
    for o in flat:
        q = float(o.get("filled_qty") or 0)
        if q > 0 and o.get("filled_at") and BR.pot_of(o.get("client_order_id")) == "swing":
            out.append(o)
    return sorted(out, key=lambda o: o["filled_at"])


def _exit_kind(o: dict) -> str:
    t = o.get("type") or o.get("order_type")
    if t in ("stop", "stop_limit"):
        return "stop"
    if t == "limit":
        return "target"
    return "time stop or manual"


def build(orders: list[dict], props: dict[str, dict], spy: pd.Series | None = None) -> pd.DataFrame:
    """Pair each swing entry with its exit (first in, first out per symbol) and attach the entry's features."""
    open_lots: dict[str, list[dict]] = {}
    rows = []
    for o in _fills(orders):
        sym, q, px = o["symbol"], float(o["filled_qty"]), float(o["filled_avg_price"])
        if o.get("side") == "buy":
            p = props.get(o.get("client_order_id") or "", {})
            plan = p.get("plan") or {}
            open_lots.setdefault(sym, []).append(
                {
                    "qty": q,
                    "px": px,
                    "at": o["filled_at"],
                    "plan": plan,
                    "limit": o.get("limit_price"),
                    "asof": p.get("asof"),
                }  # fmt: skip
            )
            continue
        lots = open_lots.get(sym) or []
        while q > 1e-9 and lots:
            lot = lots[0]
            take = min(q, lot["qty"])
            plan = lot["plan"]
            f = plan.get("features") or {}
            ref = float(plan.get("reference_price") or 0) or None
            stop = float(plan.get("stop") or 0) or None
            lo = (plan.get("entry_zone") or [None])[0]
            ent, ext = pd.Timestamp(lot["at"]), pd.Timestamp(o["filled_at"])
            mkt = None
            if spy is not None and len(spy):
                s = spy.copy()
                s.index = pd.DatetimeIndex(s.index).tz_localize(None)
                a, b = s.asof(ent.tz_localize(None).normalize()), s.asof(ext.tz_localize(None).normalize())
                mkt = float(b / a - 1) if a and b and np.isfinite(a) and np.isfinite(b) else None
            o_px = float(o["filled_avg_price"])
            ret = o_px / lot["px"] - 1
            rows.append(
                {
                    "symbol": sym,
                    "group": f.get("group") or "signal (before D-051)",
                    "planned_from": lot.get("asof"),
                    "entry_at": lot["at"],
                    "exit_at": o["filled_at"],
                    "days": round((ext - ent).total_seconds() / 86400, 2),
                    "qty": take,
                    "entry": lot["px"],
                    "exit": o_px,
                    "return": ret,
                    "pnl_usd": take * (o_px - lot["px"]),
                    "r_multiple": (o_px - lot["px"]) / (lot["px"] - stop) if stop and lot["px"] > stop else None,
                    "exit_kind": _exit_kind(o),
                    "market_return": mkt,
                    "excess_return": ret - mkt if mkt is not None else None,
                    "entry_gap": lot["px"] / ref - 1 if ref else None,
                    "filled_below_zone": bool(lo and lot["px"] < float(lo)),
                    "stop_distance": (lot["px"] - stop) / lot["px"] if stop else None,
                    **{
                        k: f.get(k)
                        for k in (
                            "score",
                            "rank",
                            "setup",
                            "rsi14",
                            "adx",
                            "atr_pct",
                            "vs_sma50",
                            "drawdown_1y",
                            "regime",
                        )
                    },  # fmt: skip
                }
            )
            lot["qty"] -= take
            q -= take
            if lot["qty"] <= 1e-9:
                lots.pop(0)
    return pd.DataFrame(rows)


def _mean_t(x: pd.Series) -> tuple[int, float, float]:
    x = pd.to_numeric(x, errors="coerce").dropna()
    n = len(x)
    if n < 2:
        return n, float(x.mean()) if n else float("nan"), float("nan")
    sd = float(x.std(ddof=1))
    return n, float(x.mean()), float(x.mean() / (sd / np.sqrt(n))) if sd > 0 else float("nan")


def _diff_t(a: pd.Series, b: pd.Series) -> tuple[float, float]:
    a, b = pd.to_numeric(a, errors="coerce").dropna(), pd.to_numeric(b, errors="coerce").dropna()
    if len(a) < 2 or len(b) < 2:
        return float("nan"), float("nan")
    d = a.mean() - b.mean()
    se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    return float(d), float(d / se) if se > 0 else float("nan")


def _verdict(na: int, nb: int, t: float, yes: str, no: str) -> str:
    if min(na, nb) < MIN_GROUP:
        return f"too early ({min(na, nb)} of the {MIN_GROUP} trades needed in the smaller group)"
    if not np.isfinite(t):
        return "no answer (no spread in the data)"
    return yes if t >= 2 else no if t <= -2 else f"no clear difference yet (t {t:.1f}; |t| of 2 or more is needed)"


def report(j: pd.DataFrame, asof: str) -> str:
    L = ["# What the swing trades say so far (PAPER TRADING, D-051)", ""]
    if j.empty:
        return "\n".join(L + ["No closed swing trades yet."]) + "\n"
    n, m, t = _mean_t(j["return"])
    L += [
        f"{asof}: **{len(j)} closed trades** of the {TARGET_TRADES} needed to tell a 1%-a-trade edge from luck "
        f"({len(j) / TARGET_TRADES:.0%}). Results are per trade, after Alpaca's fills; costs are not modelled.",
        "",
        "| | Trades | Win rate | Average return | t | Average excess over the S&P | Average R | P&L |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for name, g in [("All", j)] + list(j.groupby("group")):
        n, m, t = _mean_t(g["return"])
        _, mx, _ = _mean_t(g["excess_return"])
        _, mr, _ = _mean_t(g["r_multiple"])
        L.append(
            f"| {name} | {n} | {(g['return'] > 0).mean():.0%} | {m:+.2%} | {t:.1f} | "
            + (f"{mx:+.2%}" if np.isfinite(mx) else "–")
            + f" | {mr:+.2f} | ${g['pnl_usd'].sum():+,.0f} |"
        )
    L += ["", "## The questions (fixed in advance)", ""]
    sig, ctl = j[j["group"] == "signal"], j[j["group"] == "control"]
    d, t = _diff_t(sig["return"], ctl["return"])
    L.append(
        "1. **Do the signal's picks beat random picks with the same exits?** "
        + (f"Signal − comparison: {d:+.2%} a trade. " if np.isfinite(d) else "")
        + _verdict(len(sig), len(ctl), t, "Yes: the ranking and setup add value", "No: random picks did better")
    )
    s = sig.dropna(subset=["score"])
    if len(s) >= 2:
        hi, lo = s[s["score"] >= s["score"].median()], s[s["score"] < s["score"].median()]
        d, t = _diff_t(hi["return"], lo["return"])
        L.append(
            f"2. **Does a higher score do better?** Top half − bottom half: {d:+.2%} a trade. "
            + _verdict(len(hi), len(lo), t, "Yes: rank by score", "No: the score points the wrong way")
        )
    else:
        L.append("2. **Does a higher score do better?** too early (no signal trades with a recorded score)")
    gb, ok = j[j["filled_below_zone"]], j[~j["filled_below_zone"]]
    d, t = _diff_t(gb["return"], ok["return"])
    L.append(
        "3. **Do entries filled after a drop below the planned zone do worse?** "
        + (f"Below the zone − inside it: {d:+.2%} a trade. " if np.isfinite(d) else "")
        + _verdict(len(gb), len(ok), -t if np.isfinite(t) else t, "Yes: skip such fills", "No: they did better")
    )
    ex = j["exit_kind"].value_counts()
    L.append("4. **How do trades end?** " + ", ".join(f"{k} {v} ({v / len(j):.0%})" for k, v in ex.items()))
    L += [
        "",
        "Rules: a difference counts only with at least 30 trades in each group and |t| of 2 or more. Every trade "
        "is in `trade-journal.csv`. Recorded features (RSI, ADX, daily range, distance from the 50-day average, "
        "market state) are there to test later ideas on new data, not to pick filters from this table.",
    ]
    return "\n".join(L) + "\n"


def write(orders: list[dict], spy: pd.Series | None, asof: str, folder: Path = FOLDER) -> pd.DataFrame:
    j = build(orders, proposal_index(folder), spy)
    folder.mkdir(parents=True, exist_ok=True)
    j.to_csv(folder / "trade-journal.csv", index=False)
    (folder / "learning.md").write_text(report(j, asof))
    return j
