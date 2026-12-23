"""The stored ticker-sheet inputs are made up, say so, and are exactly what their builder writes.

This repository is public, and the export's User Agreement forbids redistributing its rows. Until
2026-12-22 `tests/fixtures/name/` held some: one session of the screener for 6,310 tickers and three
names' contracts (findings/trading-platforms RESEARCH/60, DECISIONS O17). Three things keep them out:

  * every ticker in a fixture has the form of `MADE_UP_TICKER`: letters, digits, then a final X. No
    ticker in the export has it (an adjusted root ends in its digit, `MSTU2`), so a pasted row fails
    here without the panel being present;
  * every stored file equals what `build_name_fixtures` writes from its seed, and that module cannot
    open a file while it builds;
  * every other file under `tests/fixtures/` is listed by name in `OTHER_FIXTURES`.

Of those others, `name/seed/real/` holds the owner's own graded picks. Three columns of one file are
left out: `iv_rank` repeated the export's for every pick, `spot` its close and `exp_move_pct` its implied
move for most (findings market-analysis D47).
"""
from __future__ import annotations

import json
import os
import re

import pandas as pd
import pytest

import build_name_fixtures
import made_up_names
import name_fixtures
from engine.mart import cboe_chain, daily_contract, earnings_events, earnings_history, intraday_rv
from engine.name import data as D

pytestmark = pytest.mark.unit

MADE_UP_TICKER = re.compile(r"^[A-Z]+[0-9]+X$")
OPTION_CODE = re.compile(r"^(?P<root>[A-Z0-9]+X)\d{6}[CP]\d{8}$")
FIXTURES = os.path.dirname(name_fixtures.FIXTURE_ROOT)
SEED_FILES = ("B_path_rows", "CD_structure_rows", "E_calibration_rows", "G_plans_options", "G_plans_stock")
OTHER_FIXTURES = {                       # before adding a file, check that none of its rows is the export's
    "name/plans_bars.parquet",           # Yahoo's daily bars
    # the synthetic and the graded-corpus CSVs of test_name_seed.py
    *(f"name/seed/{f}.csv" for f in SEED_FILES), *(f"name/seed/real/{f}.csv" for f in SEED_FILES),
}
GRADED_PICKS = "name/seed/real/E_calibration_rows.csv"
LEFT_OUT = ("spot", "iv_rank", "exp_move_pct")   # the export's, see above; nothing reads them
INPUT_FILES = (*(f"{f}.parquet" for f in D.FRAME_FIELDS), D.VALUES_FILE, D.META_FILE)
FINDER_FILE = ".DS_Store"
READERS = ("builtins.open", "pandas.read_parquet", "pandas.read_csv", "pandas.read_json", "duckdb.connect")


def _roots(codes: pd.Series) -> set[str]:
    return {OPTION_CODE.match(code)["root"] if OPTION_CODE.match(code) else code for code in codes}


def _meta(ticker: str) -> dict:
    with open(os.path.join(name_fixtures.fixture_dir(ticker), D.META_FILE), encoding="utf-8") as fh:
        return json.load(fh)


def test_every_stored_file_is_a_made_up_input_or_listed_by_name():
    stored = {os.path.relpath(os.path.join(folder, name), FIXTURES)
              for folder, _, names in os.walk(FIXTURES) for name in names if name != FINDER_FILE}
    made_up = {f"name/{ticker}/{name_fixtures.FIXTURE_DATE}/{name}"
               for ticker in name_fixtures.FIXTURE_TICKERS for name in INPUT_FILES}

    assert stored == OTHER_FIXTURES | made_up


def test_the_graded_picks_leave_out_the_three_columns():
    """The original in `findings` still has them, so a fresh copy of it would bring them back."""
    columns = pd.read_csv(os.path.join(FIXTURES, GRADED_PICKS), nrows=0).columns

    assert [name for name in LEFT_OUT if name in columns] == []


def test_the_builder_cannot_open_a_file(monkeypatch):
    """What it returns is arithmetic on the seed, so it holds no row of anything."""
    def refuse(*args, **kwargs):
        raise AssertionError(f"the builder tried to read {args[:1]}")

    with monkeypatch.context() as patched:
        for reader in READERS:
            patched.setattr(reader, refuse)
        built = [build_name_fixtures.build(name) for name in made_up_names.NAMES]

    assert [inputs.ticker for inputs in built] == list(name_fixtures.FIXTURE_TICKERS)


@pytest.mark.parametrize("ticker", name_fixtures.FIXTURE_TICKERS)
def test_every_fixture_says_it_is_made_up(ticker):
    meta = _meta(ticker)

    assert meta["made_up"] is True
    assert all("made up" in source for source in meta["sources"].values())


@pytest.mark.parametrize("ticker", name_fixtures.FIXTURE_TICKERS)
def test_no_ticker_in_a_fixture_can_come_from_an_export(ticker):
    inputs = name_fixtures.load_fixture(ticker)

    found = {inputs.ticker, inputs.screener["ticker"], *inputs.universe_today["ticker"],
             *inputs.contracts_today["underlying_symbol"], *inputs.chain["symbol"],
             *inputs.rv["underlying_symbol"], *inputs.earnings_events["ticker"],
             *inputs.earnings_history["ticker"], *_roots(inputs.contracts_today["option_chain_id"]),
             *_roots(inputs.chain["option_code"])}

    assert [t for t in sorted(found) if not MADE_UP_TICKER.match(t)] == []


@pytest.mark.parametrize("ticker", name_fixtures.FIXTURE_TICKERS)
def test_every_fixture_carries_the_marts_own_columns(ticker):
    inputs = name_fixtures.load_fixture(ticker)

    assert list(inputs.contracts_today.columns) == list(daily_contract.COLUMNS)
    assert list(inputs.contract_sessions.columns) == list(D.CONTRACT_SESSION_COLUMNS)
    assert list(inputs.screener_history.columns) == list(D.SCREENER_HISTORY_COLUMNS)
    assert list(inputs.universe_today.columns) == list(D.UNIVERSE_COLUMNS)
    assert list(inputs.rv.columns) == list(intraday_rv.COLUMNS)
    assert list(inputs.chain.columns) == list(cboe_chain.CHAIN_COLUMNS)
    assert list(inputs.earnings_history.columns) == list(earnings_history.EVENTS_COLUMNS)
    assert list(inputs.earnings_events.columns) == list(earnings_events.COLUMNS)


@pytest.mark.parametrize("ticker", name_fixtures.FIXTURE_TICKERS)
def test_the_stored_files_are_what_the_builder_writes(ticker, tmp_path):
    built = build_name_fixtures.write(ticker, str(tmp_path))
    stored = name_fixtures.fixture_dir(ticker)

    assert sorted(os.listdir(built)) == sorted(os.listdir(stored))
    for name in sorted(os.listdir(stored)):
        ours, theirs = os.path.join(built, name), os.path.join(stored, name)
        if name.endswith(".parquet"):
            pd.testing.assert_frame_equal(pd.read_parquet(ours), pd.read_parquet(theirs))
        else:
            assert json.load(open(ours, encoding="utf-8")) == json.load(open(theirs, encoding="utf-8"))
