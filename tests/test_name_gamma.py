"""The sheet's gamma figures from the day's own contracts (findings market-analysis RESEARCH/53, D45: O23, O24).

Hand-checkable contracts on a $100 name: every figure below is `gamma x open interest x 100 shares x 100 dollars`, so
one lot of 0.01 gamma and 100 open contracts is $10,000. The file they go to is never published.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
from datetime import date, datetime, timedelta

import pandas as pd
import pytest

import name_fixtures
from engine import config
from engine.name import gamma as G
from engine.name import sheet as SH
from engine.name.data import META_FILE, VALUES_FILE, NameInputs

pytestmark = pytest.mark.unit

D = date(2026, 12, 24)
LATER = D + timedelta(days=22)
UNIT = 10_000.0                     # 0.01 gamma x 100 open x 100 shares x $100


def contract(kind: str, strike: float, oi: float = 100.0, *, gamma: float | None = 0.01, expiry: date = LATER,
             price: float = 100.0, at: str = "12:30") -> dict:
    return {"option_type": kind, "strike": strike, "expiry": pd.Timestamp(expiry), "gamma_last": gamma,
            "open_interest": oi, "underlying_last": price, "last_ts": datetime.fromisoformat(f"{D} {at}:00")}


def gamma_of(*rows: dict) -> dict:
    return G.evaluate(NameInputs(ticker="SYN", date=D, contracts_today=pd.DataFrame(list(rows))))


# ---- the total and its sign ---------------------------------------------------------------------


def test_the_total_is_calls_less_puts():
    out = gamma_of(contract("call", 105, 300), contract("put", 95, 100))

    assert out["total"] == pytest.approx(2 * UNIT) and out["gross"] == pytest.approx(4 * UNIT)
    assert out["net_share"] == pytest.approx(0.5) and out["sign"] == "+" and out["contracts"] == 2


def test_more_put_gamma_is_negative():
    assert gamma_of(contract("call", 105, 100), contract("put", 95, 300))["sign"] == "-"


@pytest.mark.parametrize("calls, puts, sign", [(104, 96, "near zero"), (96, 104, "near zero"), (105, 95, "+"), (95, 105, "-")])
def test_a_net_under_five_percent_of_the_gross_has_no_sign(calls, puts, sign):
    """Under 5% the sign agreed with Cboe's on 76% of days, against 99.9% from 10% up (RESEARCH/53 §4)."""
    out = gamma_of(contract("call", 105, calls), contract("put", 95, puts))

    assert out["sign"] == sign and out["net_share"] == pytest.approx(abs(calls - puts) / 200)


def test_what_expires_that_day_is_left_out():
    """The old figure counted it, with the stale gamma of a contract that had just expired (RESEARCH/53 §5)."""
    out = gamma_of(contract("call", 105, 100), contract("put", 100, 9_000, expiry=D))

    assert out["total"] == pytest.approx(UNIT) and out["sign"] == "+" and out["contracts"] == 1


def test_contracts_without_a_gamma_or_open_interest_do_not_count():
    out = gamma_of(contract("call", 105, 100), contract("put", 95, 100, gamma=None), contract("put", 90, 0.0),
                   contract("put", 85, 100, gamma=0.0))

    assert out["total"] == pytest.approx(UNIT) and out["contracts"] == 1


@pytest.mark.parametrize("broken", [{"gamma": float("inf")}, {"oi": float("inf")}])
def test_an_infinite_figure_does_not_count(broken):
    """The stored days hold none; one would have made every total null and left a sign standing."""
    out = gamma_of(contract("call", 105, 100), contract("put", 95, **broken))

    assert out["total"] == pytest.approx(UNIT) and out["contracts"] == 1
    assert G.describe(out) == "gamma + (net 100% of gross), zero-gamma —"


def test_an_infinite_price_is_not_the_days_last():
    out = gamma_of(contract("call", 105, 100), contract("put", 95, 300, price=float("inf"), at="12:59"))

    assert out["spot"] == 100.0 and out["total"] == pytest.approx(-2 * UNIT)


def test_the_price_is_the_days_last_print():
    out = gamma_of(contract("call", 105, 100, price=90.0, at="10:00"), contract("put", 95, 100, price=110.0, at="12:59"),
                   contract("call", 120, 100, price=100.0, at="11:00"))

    assert out["spot"] == 110.0 and out["total"] == pytest.approx(0.01 * 100 * 100 * 110.0)


# ---- the zero-gamma level -----------------------------------------------------------------------


def test_the_level_is_the_crossing_nearest_the_price():
    out = gamma_of(contract("put", 60, 100), contract("call", 70, 200), contract("put", 98, 300), contract("call", 99, 400))

    assert out["zero_gamma_all_crossings"] == [70.0, 98.0, 99.0] and out["zero_gamma"] == 99.0


def test_a_level_far_from_the_price_is_not_printed():
    """Within 5% of the price it matched Cboe's to 2% on 84% of days, further away on about a third (RESEARCH/53 §4)."""
    out = gamma_of(contract("put", 60, 100), contract("call", 94, 200))

    assert out["zero_gamma"] is None and out["zero_gamma_all_crossings"] == [94.0]
    assert any(n["field"] == "zero_gamma" and "5%" in n["reason"] for n in out["nulls"])


def test_the_level_prints_at_the_edge_of_the_band():
    assert gamma_of(contract("put", 60, 100), contract("call", 95, 200))["zero_gamma"] == 95.0


# ---- what is missing says so --------------------------------------------------------------------


@pytest.mark.parametrize("rows", [(), (contract("call", 100, 100, expiry=D),), (contract("call", 105, 0.0),),
                                  (contract("call", 105, 100, gamma=None),), (contract("call", 105, 100, price=0.0),)])
def test_a_day_with_nothing_to_count_is_null_with_a_reason(rows):
    out = gamma_of(*rows)

    assert out["total"] is None and out["sign"] is None and out["zero_gamma"] is None and out["contracts"] == 0
    assert [n["field"] for n in out["nulls"]] == ["total", "zero_gamma"]
    assert all("carries a gamma, an open interest and a price" in n["reason"] for n in out["nulls"])


def test_the_figures_name_their_source_and_are_strict_json():
    out = gamma_of(contract("call", 105, 300), contract("put", 95, 100))

    assert out["ticker"] == "SYN" and out["date"] == D.isoformat()
    assert out["source"].startswith(f"daily_contract {D}") and "expiring that day left out" in out["source"]
    assert json.loads(json.dumps(out, allow_nan=False)) == out


def test_evaluate_reads_the_contracts_without_changing_them():
    rows = pd.DataFrame([contract("call", 105, 300), contract("put", 95, 100)])
    before = rows.copy(deep=True)

    G.evaluate(NameInputs(ticker="SYN", date=D, contracts_today=rows))

    pd.testing.assert_frame_equal(rows, before)


def test_one_line_for_the_terminal():
    assert G.describe(gamma_of(contract("call", 95, 300), contract("put", 90, 100))) == "gamma + (net 50% of gross), zero-gamma 95"
    assert G.describe(gamma_of(contract("call", 120, 104), contract("put", 60, 96))) == "gamma near zero (net 4% of gross), zero-gamma —"
    assert G.describe(gamma_of()).startswith("gamma — (")


# ---- O24: the figures stay on this Mac ----------------------------------------------------------


def _stage_without_a_chain(tmp_path) -> tuple[str, str]:
    """The liquid made-up name as every sheet since 2026-11-20 is: no stored chain. Returns (out_root, sheet folder)."""
    ticker, day = name_fixtures.LIQUID, name_fixtures.FIXTURE_DATE
    folder = tmp_path / "analyses" / ticker / str(day)
    shutil.copytree(name_fixtures.fixture_dir(ticker), folder / SH.INPUTS_DIR)
    (folder / SH.INPUTS_DIR / "chain.parquet").unlink()
    values = json.loads((folder / SH.INPUTS_DIR / VALUES_FILE).read_text())
    none = {"source": None, "date": None, "reason": "no stored chain", "rows": 0}
    (folder / SH.INPUTS_DIR / VALUES_FILE).write_text(json.dumps({**values, "chain_meta": none}))
    assert (folder / SH.INPUTS_DIR / META_FILE).exists()
    return str(tmp_path / "analyses"), str(folder)


def _run(out_root: str) -> tuple[dict, str]:
    """`(the document, the text of the two files that are published)`. The time it was made is taken out of the text and
    the two files are removed, so that a second run starts where the first did."""
    day = date.fromisoformat(name_fixtures.FIXTURE_DATE)
    doc = SH.run(name_fixtures.LIQUID, day, offline=True, out_root=out_root, ledger_dir=None)
    public = "".join(open(p, encoding="utf-8").read() for p in doc["_paths"]).replace(doc["generated"], "")
    for path in doc["_paths"]:
        os.unlink(path)
    return doc, public


def test_a_run_writes_the_figures_beside_the_sheet_and_not_on_it(tmp_path):
    root, folder = _stage_without_a_chain(tmp_path)
    doc, public = _run(root)
    local = json.loads(open(os.path.join(folder, G.GAMMA_FILE)).read())

    assert local["total"] and local["sign"] == "+" and local["contracts"] > 0
    assert doc["range"]["gex_total"] is None and doc["range"]["gex_sign"] is None and doc["range"]["zero_gamma"] is None
    assert any(n["field"] == "range.gex_total" and n["reason"] for n in doc["nulls"])
    assert "GEX —, ZGL —" in public


def test_the_public_files_are_the_same_whatever_the_figures_say(tmp_path, monkeypatch):
    """Whoever prints the figures in the report, or a word drawn from them, in whatever form, breaks this."""
    root, folder = _stage_without_a_chain(tmp_path)
    _, public = _run(root)
    own = json.loads(open(os.path.join(folder, G.GAMMA_FILE)).read())
    other = {**own, "total": -7e8, "gross": 2e9, "net_share": 0.35, "sign": "-", "zero_gamma": 149.0, "spot": 148.0,
             "zero_gamma_all_crossings": [149.0], "contracts": 9, "nulls": [{"field": "zero_gamma", "reason": "another"}]}
    monkeypatch.setattr(SH.GM, "evaluate", lambda inputs: other)

    doc, again = _run(root)

    assert doc["_gamma"] == other != own and again == public


def test_git_ignores_the_file():
    path = f"analyses/ticker/NVDA/{D}/{G.GAMMA_FILE}"
    rules = open(os.path.join(config.REPO, ".gitignore"), encoding="utf-8").read().splitlines()
    assert f"analyses/ticker/*/*/{G.GAMMA_FILE}" in rules
    ignored = subprocess.run(["git", "check-ignore", "-q", path], cwd=config.REPO, check=False)
    assert ignored.returncode == 0
    tracked = subprocess.run(["git", "ls-files", "--", f"analyses/ticker/**/{G.GAMMA_FILE}"], cwd=config.REPO,
                             capture_output=True, text=True, check=True)
    assert tracked.stdout == ""
