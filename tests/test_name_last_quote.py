"""A leg with no late print takes the quote of its last print that day, as a tier of its own (findings D45, O25).

Since 2026-11-20 the sheet has no live chain, and the rule it fell back on (a print in the last hour) left 15 of 53
names that could be priced without a ledger row. The new tier starts with the sheets of 2026-12-24: priced under it,
an older date would add rows after the fact.
"""
from __future__ import annotations

from datetime import date, timedelta

import pandas as pd
import pytest

from engine import config
from engine.config import NAME_PARAMS, NAME_SIZING
from engine.name import ledger_rows as LR
from engine.name import pricing as P
from engine.name import structures as S
from engine.name.data import NameInputs

pytestmark = pytest.mark.unit

D = date(2026, 12, 24)
EXPIRY = date(2027, 1, 15)
LAST_QUOTE = "daily_contract last quote"


def row(strike: float, kind: str, bid: float, ask: float, *, late: bool, expiry: date = EXPIRY) -> dict:
    mid = (bid + ask) / 2
    base = {"option_type": kind, "strike": strike, "expiry": expiry, "last_nbbo_bid": bid, "last_nbbo_ask": ask,
            "vwap_late": None, "size_late": 0, "late_rel_spread": None, "late_last_bid": None, "late_last_ask": None}
    return base if not late else {**base, "vwap_late": mid + 0.01, "size_late": 50, "late_rel_spread": (ask - bid) / mid,
                                  "late_last_bid": bid, "late_last_ask": ask}


def inputs(rows: list[dict], d: date = D) -> NameInputs:
    return NameInputs(ticker="SYN", date=d, screener={"close": 100.0, "iv30d": 0.40}, contracts_today=pd.DataFrame(rows))


def leg(rows: list[dict], d: date = D, strike: float = 80.0, right: str = "P") -> dict | None:
    return P.leg_mark(inputs(rows, d), EXPIRY, strike, right, live_source=None)


# ---- one leg ------------------------------------------------------------------------------------


def test_a_leg_with_no_late_print_takes_the_quote_at_its_last_print():
    assert leg([row(80.0, "put", 0.90, 1.10, late=False)]) == {
        "mark": pytest.approx(1.00), "half_spread": pytest.approx(0.10), "mark_source": LAST_QUOTE}


def test_a_late_print_still_comes_first():
    got = leg([row(80.0, "put", 0.90, 1.10, late=True)])

    assert got["mark"] == pytest.approx(1.01) and got["mark_source"] == "daily_contract tier 1"


@pytest.mark.parametrize("bid, ask", [(0.0, 0.0), (1.10, 0.90), (float("nan"), 1.0), (None, None)])
def test_a_quote_that_is_not_one_leaves_the_leg_unpriced(bid, ask):
    unquoted = {**row(80.0, "put", 1.0, 1.0, late=False), "last_nbbo_bid": bid, "last_nbbo_ask": ask}

    assert leg([unquoted]) is None


def test_a_quote_without_a_bid_is_still_a_quote():
    """As it was on Cboe's chain: half of what the seller asks, and the other half is the cost of dealing."""
    assert leg([row(80.0, "put", 0.0, 0.10, late=False)]) == {
        "mark": pytest.approx(0.05), "half_spread": pytest.approx(0.05), "mark_source": LAST_QUOTE}


def test_a_contract_that_did_not_trade_is_still_unpriced():
    assert leg([row(85.0, "put", 0.90, 1.10, late=False)]) is None


def test_the_tier_starts_with_the_sheets_of_24_december():
    assert config.LAST_QUOTE_FROM == D
    older = [row(80.0, "put", 0.90, 1.10, late=False)]

    assert leg(older, d=D - timedelta(days=1)) is None and leg(older) is not None


# ---- the ledger says which tier priced a row ----------------------------------------------------


def _structures(wing_is_late: bool) -> list[dict]:
    quotes = {(100.0, "call"): (8.9, 9.1), (100.0, "put"): (8.9, 9.1), (80.0, "put"): (0.9, 1.1), (120.0, "call"): (0.9, 1.1)}
    rows = [row(k, kind, *quotes.get((k, kind), (0.4, 0.6)), late=wing_is_late or k not in (80.0, 120.0))
            for k in range(50, 155, 5) for kind in ("call", "put")]
    sc = {"pass": True, "failing": None, "expiry": EXPIRY.isoformat(), "sigma_hold": 10.0}
    return S.build(inputs([{**r, "strike": float(r["strike"])} for r in rows]), NAME_PARAMS, NAME_SIZING,
                   liquidity={"can_price": True}, events={"earnings": {}, "x1_window_end": "2027-03-01"},
                   premium={"iv30d": 0.40, "x1": False, "sc": sc}, range_={}, flags={}, direction=None)


@pytest.mark.parametrize("wing_is_late, source", [
    (True, "daily_contract tier 1"), (False, f"{LAST_QUOTE} + daily_contract tier 1")])
def test_a_ledger_row_names_every_tier_behind_its_price(wing_is_late, source):
    structures = _structures(wing_is_late)
    ledger = LR.sheet_row("SYN", D, {"can_price": True}, {"x1": False, "sc": {"pass": True}}, structures)

    assert ledger is not None and ledger["structure"] == "IB" and ledger["mark_source"] == source
    assert [x["mark_source"] for x in structures[0]["legs"]].count(LAST_QUOTE) == (0 if wing_is_late else 2)
