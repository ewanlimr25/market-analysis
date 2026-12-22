"""The ticker-sheet input fixtures: three made-up names on 2026-09-18, loaded offline.

`tests/fixtures/name/<TICKER>/<DATE>/` is what `engine.name.data.write_inputs` writes, filled with
invented values by `tests/build_name_fixtures.py`. None of it comes from the export, a mart or a
market: the repository is public and the export's rows may not be redistributed. Until 2026-12-22 the
folders held a live run's inputs for three real names; `tests/test_name_fixtures.py` keeps such rows
out. The numbers themselves are chosen in `tests/made_up_names.py`.

Each name stands for a case of `findings/stock-deep-dive RESEARCH/20 §1.2` and DESIGN/70 §2:

| ticker | why |
|---|---|
| `LIQ0X`  | the liquid one: clears every L1..L6 floor; too large for S-C, so it fails F3 and passes F6 |
| `THIN0X` | the thin one: 15 contracts on the day, fails L3 (< 300) -- a `CANNOT_PRICE` sheet |
| `BAND0X` | $11.7B and `iv30d` 0.56: inside S-C's F3 and F6 bands, but no 5-lot ATM pair at the monthly (S-C F8, sheet L6 under B1) |

No test that uses these touches the network or `~/Documents/Stocks`.
"""
from __future__ import annotations

import os

import made_up_names
from engine.name.data import NameInputs, read_inputs

LIQUID, THIN, BAND = (name.ticker for name in made_up_names.NAMES)
FIXTURE_TICKERS = (LIQUID, THIN, BAND)
FIXTURE_DATE = made_up_names.DATE.isoformat()
FIXTURE_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "name")


def fixture_dir(ticker: str, d: str = FIXTURE_DATE) -> str:
    return os.path.join(FIXTURE_ROOT, ticker.upper(), d)


def load_fixture(ticker: str, d: str = FIXTURE_DATE) -> NameInputs:
    """The stored `NameInputs` for one fixture name. Raises `FileNotFoundError` when it is absent
    (a missing fixture is a broken checkout, not a null the sheet should paper over)."""
    path = fixture_dir(ticker, d)
    if not os.path.isdir(path):
        raise FileNotFoundError(f"no name fixture at {path}")
    return read_inputs(path)
