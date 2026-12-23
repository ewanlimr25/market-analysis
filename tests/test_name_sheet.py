"""DESIGN/70 §7-§9: the sheet end to end on the stored fixtures -- schema-valid, re-derivable offline,
ledger rows write-once, `context_read` from what existed before the call."""
from __future__ import annotations

import json
import os
import shutil
import time
from datetime import date

import pytest

import name_fixtures
from engine import ledger as L
from engine.name import sheet as SH

pytestmark = pytest.mark.unit

D = date(2026, 9, 18)


def _public(doc: dict) -> dict:
    return {k: v for k, v in doc.items() if not k.startswith("_")}


def _stage(tmp_path, ticker: str) -> str:
    """Copy the fixture's inputs to where `run` looks for them; returns the out_root."""
    root = tmp_path / "analyses"
    dst = root / ticker / D.isoformat() / SH.INPUTS_DIR
    shutil.copytree(name_fixtures.fixture_dir(ticker), dst)
    return str(root)


@pytest.mark.parametrize("ticker", name_fixtures.FIXTURE_TICKERS)
def test_every_fixture_builds_a_schema_valid_sheet(ticker):
    doc = SH.build(name_fixtures.load_fixture(ticker), direction=None)
    assert SH.validate(doc) == []
    assert doc["schema"] == "n1.0" and doc["ticker"] == ticker and doc["date"] == D.isoformat()


def test_the_liquid_name_writes_a_sheet_row_and_the_thin_one_none():
    liquid = SH.build(name_fixtures.load_fixture(name_fixtures.LIQUID), direction=None)
    assert [r["gate_verdict"] for r in liquid["ledger_rows"]] == ["F3"] and liquid["liquidity"]["can_price"]
    thin = SH.build(name_fixtures.load_fixture(name_fixtures.THIN), direction=None)
    assert thin["ledger_rows"] == [] and thin["structures"] == [] and thin["liquidity"]["failing"] == "L3"


def test_a_direction_adds_the_two_disc_rows_and_the_context_tag():
    doc = SH.build(name_fixtures.load_fixture(name_fixtures.LIQUID), direction="long", context_read="narrate")
    kinds = [(r["policy_id"], r["structure"]) for r in doc["ledger_rows"]]
    assert kinds == [("sheet-1.0", "IB"), ("disc-1.0", "SHARES"), ("disc-1.0", "DEBIT_VERTICAL")]
    assert doc["context_read"] == "narrate" and all(r["context_read"] == "narrate" for r in doc["_rows"][1:])
    assert SH.validate(doc) == []


def test_run_is_offline_reproducible_and_write_once(tmp_path):
    root = _stage(tmp_path, name_fixtures.LIQUID)
    ledger = str(tmp_path / "ledger")
    first = SH.run(name_fixtures.LIQUID, D, offline=True, out_root=root, ledger_dir=ledger)
    out_dir = os.path.join(root, name_fixtures.LIQUID, D.isoformat())
    assert set(os.listdir(out_dir)) >= {"ticker.json", "report.md", "inputs"}
    on_disk = json.load(open(os.path.join(out_dir, "ticker.json")))
    assert on_disk == _public(first)
    assert len(L.read_signals(ledger)) == 1 and first["ledger_rows"][0]["written"] is True
    second = SH.run(name_fixtures.LIQUID, D, offline=True, out_root=root, ledger_dir=ledger)
    a, b = _public(first), _public(second)
    for k in ("generated", "ledger_rows", "context_read"):           # the tag sees the first sheet, by design
        a.pop(k), b.pop(k)
    assert a == b                                                    # same inputs -> same sheet
    assert len(L.read_signals(ledger)) == 1 and second["ledger_rows"][0]["written"] is False


def test_context_read_is_decided_before_the_run_writes(tmp_path):
    root = _stage(tmp_path, name_fixtures.LIQUID)
    ledger = str(tmp_path / "ledger")
    no_sheet = SH.run(name_fixtures.LIQUID, D, direction="long", offline=True, out_root=root, ledger_dir=ledger)
    assert no_sheet["context_read"] == "none"
    time.sleep(0.01)
    after = SH.run(name_fixtures.LIQUID, D, direction="short", offline=True, out_root=root, ledger_dir=ledger)
    assert after["context_read"] == "sheet_only"
    rows = L.read_signals(ledger)
    assert sorted(rows[rows.policy_id == "disc-1.0"]["context_read"].unique()) == ["none", "sheet_only"]


def test_an_invalid_document_is_a_hard_error(tmp_path):
    doc = SH.build(name_fixtures.load_fixture(name_fixtures.THIN), direction=None)
    with pytest.raises(SH.SheetValidationError):
        SH.write({**doc, "premium": {**doc["premium"], "verdict": "MAYBE"}}, str(tmp_path))
    assert not os.path.exists(tmp_path / "ticker.json")


def test_the_sheet_records_inputs_dir_relative_to_the_repo(tmp_path, monkeypatch):
    """findings D32: a committed sheet names no machine; `inputs_dir` is relative to the repo root."""
    from engine import config
    root = _stage(tmp_path, name_fixtures.LIQUID)
    monkeypatch.setattr(config, "REPO", str(tmp_path))
    doc = SH.run(name_fixtures.LIQUID, D, offline=True, out_root=root, ledger_dir=None)
    assert doc["inputs_dir"] == f"analyses/{name_fixtures.LIQUID}/{D.isoformat()}/inputs"
    assert "/Users/" not in json.dumps(_public(doc))


@pytest.mark.parametrize("day, last_session", [
    ("2026-11-07", "2026-11-06"),   # a Saturday: the batch of 2026-11-09 (findings D40, O16)
    ("2026-11-08", "2026-11-06"),   # a Sunday
    ("2026-11-26", "2026-11-25"),   # Thanksgiving
])
def test_a_date_that_is_not_a_session_writes_nothing_and_names_the_last_session(tmp_path, monkeypatch, capsys, day, last_session):
    called = []
    monkeypatch.setattr(SH, "run", lambda *a, **k: called.append(a))
    monkeypatch.setattr("sys.argv", ["sheet", "--ticker", "NVDA", "--date", day, "--out-root", str(tmp_path)])
    assert SH.main() == 1
    assert called == []
    assert os.listdir(tmp_path) == []
    err = capsys.readouterr().err
    assert f"{day} is not a trading day" in err and f"DATE={last_session}" in err


def test_a_session_still_writes_its_sheet(tmp_path, monkeypatch):
    root = _stage(tmp_path, name_fixtures.LIQUID)
    monkeypatch.setattr("sys.argv", ["sheet", "--ticker", name_fixtures.LIQUID, "--date", D.isoformat(), "--offline", "--no-ledger",
                                     "--out-root", root])
    assert SH.main() == 0
    assert os.path.exists(os.path.join(root, name_fixtures.LIQUID, D.isoformat(), "report.md"))


def test_a_line_that_cannot_be_printed_does_not_stop_the_batch(tmp_path, monkeypatch, capsys):
    """One bad name never stops a batch; what the terminal says of it can fail as well as its sheet."""
    root = _stage(tmp_path, name_fixtures.LIQUID)
    _stage(tmp_path, name_fixtures.THIN)
    names = tmp_path / "names.txt"
    names.write_text(f"{name_fixtures.LIQUID}\n{name_fixtures.THIN}\n")
    describe = SH.GM.describe
    monkeypatch.setattr(SH.GM, "describe", lambda g: 1 / 0 if g["ticker"] == name_fixtures.LIQUID else describe(g))
    monkeypatch.setattr("sys.argv", ["sheet", "--symbols-file", str(names), "--date", D.isoformat(), "--offline", "--no-ledger",
                                     "--out-root", root])
    assert SH.main() == 1
    printed = capsys.readouterr()
    assert f"{name_fixtures.LIQUID}: FAILED ZeroDivisionError" in printed.err and f"{name_fixtures.THIN}: CANNOT_PRICE" in printed.out
