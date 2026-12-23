"""The stored CBOE option chains (RESEARCH/47 §2 G8), 2026-09-04 to 11-19: the parser on a made-up payload, the
write-once store, the watch list, and that nothing asks Cboe for quotes any more (findings D45, O23). No network."""
from __future__ import annotations

import glob
import os
from datetime import date, datetime, timezone

import pytest

from engine import config
from engine.mart import cboe_chain as C

pytestmark = pytest.mark.unit

FETCHED_AT = datetime(2026, 9, 7, 15, 30, tzinfo=timezone.utc)
SESSION = date(2026, 9, 4)
EXPIRIES, STRIKES = ("260918", "261016"), (90, 95, 100, 105)


def _option(code: str, bid: float = 1.00, ask: float = 1.20) -> dict:
    """One made-up contract under the payload's own field names."""
    return {"option": code, "bid": bid, "bid_size": 10.0, "ask": ask, "ask_size": 20.0, "iv": 0.30, "open_interest": 100.0,
            "volume": 5.0, "delta": 0.5, "gamma": 0.02, "vega": 0.1, "theta": -0.05, "rho": 0.01, "theo": 1.10,
            "last_trade_price": 1.15, "last_trade_time": "2026-09-04T15:59:00", "prev_day_close": 1.05}


def _payload() -> dict:
    """The shape of Cboe's answer with made-up numbers: 16 contracts and two codes that do not parse."""
    codes = [f"SYN{expiry}{right}{strike * 1000:08d}" for expiry in EXPIRIES for strike in STRIKES for right in "CP"]
    return {"timestamp": "2026-09-07 15:28:55", "symbol": "SYN",
            "data": {"symbol": "SYN", "current_price": 97.0, "close": 97.0, "last_trade_time": "2026-09-04T15:59:59",
                     "options": [_option(code) for code in (*codes, "BADCODE", "SYN26090XC00100000")]}}


# ---- the parser ---------------------------------------------------------------------------------


def test_parse_occ_code_reads_expiry_right_and_strike():
    assert C.parse_occ_code("SPY260908C00500000") == (date(2026, 9, 8), "C", 500.0)
    assert C.parse_occ_code("SPY260908P00505500") == (date(2026, 9, 8), "P", 505.5)


def test_parse_occ_code_rejects_garbage():
    assert C.parse_occ_code("BADCODE") is None
    assert C.parse_occ_code("SPY26090XC00500000") is None
    assert C.parse_occ_code("") is None


def test_parse_chain_keeps_the_contracts_and_counts_what_does_not_parse(caplog):
    with caplog.at_level("WARNING"):
        df = C.parse_chain(_payload(), FETCHED_AT)

    assert len(df) == 16 and list(df.columns) == C.CHAIN_COLUMNS
    assert set(df.right) == {"C", "P"} and (df.symbol == "SYN").all()
    assert (df.fetched_at == FETCHED_AT).all() and (df.source == "cboe_delayed").all()
    assert (df.underlying_price == 97.0).all()
    assert any("rejected 2/18" in r.message for r in caplog.records)


def test_parse_chain_mid_is_the_bid_ask_average():
    df = C.parse_chain(_payload(), FETCHED_AT)

    assert df[df.option_code == "SYN260918C00100000"].iloc[0].mid == pytest.approx(1.10)


@pytest.mark.parametrize("payload", [{"symbol": "SYN", "data": {"symbol": "SYN", "options": [], "current_price": 100.0}}, {"symbol": "SYN"}])
def test_parse_chain_with_no_options_is_an_empty_frame_of_the_same_shape(payload):
    df = C.parse_chain(payload, FETCHED_AT)

    assert df.empty and list(df.columns) == C.CHAIN_COLUMNS


def test_normalize_symbol_strips_index_prefixes():
    assert C._normalize_symbol("_SPX") == "SPX"
    assert C._normalize_symbol("^VIX") == "VIX"
    assert C._normalize_symbol("spy") == "SPY"


# ---- the store ----------------------------------------------------------------------------------


def test_store_and_load_chain_round_trip(tmp_path, monkeypatch):
    monkeypatch.setattr(C, "CBOE_CHAIN_DIR", str(tmp_path))
    df = C.parse_chain(_payload(), FETCHED_AT)
    path = C.store_chain(df, "SYN", SESSION)

    assert path == os.path.join(str(tmp_path), "symbol=SYN", "date=2026-09-04", "part.parquet")
    assert os.path.exists(path) and not os.path.exists(path + ".tmp")
    assert len(C.load_chain("SYN", SESSION)) == len(df)
    assert C.has_chain("SYN", SESSION) and not C.has_chain("SYN", date(2026, 9, 5))


def test_store_chain_is_write_once_unless_forced(tmp_path, monkeypatch):
    monkeypatch.setattr(C, "CBOE_CHAIN_DIR", str(tmp_path))
    df = C.parse_chain(_payload(), FETCHED_AT)
    C.store_chain(df, "SYN", SESSION)
    with pytest.raises(FileExistsError):
        C.store_chain(df, "SYN", SESSION)

    C.store_chain(df.iloc[:3], "SYN", SESSION, force=True)
    assert len(C.load_chain("SYN", SESSION)) == 3


def test_load_chain_raises_a_clear_error_when_never_stored(tmp_path, monkeypatch):
    monkeypatch.setattr(C, "CBOE_CHAIN_DIR", str(tmp_path))
    with pytest.raises(FileNotFoundError):
        C.load_chain("SYN", SESSION)


# ---- nothing downloads an option chain (findings D45, O23) ------------------------------------------


def test_nothing_downloads_an_option_chain():
    """Cboe's quotes page: "It is strictly prohibited to download delayed quote table data from this web site by using
    auto-extraction programs/queries and/or software." The VIX family's daily files are another address. Yahoo's chain
    (`Ticker.option_chain`) is the chain of the moment it is asked for, whatever day the sheet is for."""
    code = [p for folder in ("engine", "scripts", "ops") for p in glob.glob(os.path.join(config.REPO, folder, "**", "*"), recursive=True)
            if p.endswith((".py", ".sh", ".plist", ".template"))]
    texts = {os.path.relpath(p, config.REPO): open(p, encoding="utf-8").read() for p in [*code, os.path.join(config.REPO, "Makefile")]}

    assert len(texts) > 100
    assert [p for p, text in texts.items() if "delayed_quotes" in text or ".option_chain(" in text] == []
    assert "cboe_chain" not in texts["Makefile"]


# ---- watch list (findings/stock-deep-dive DECISIONS D6; DESIGN/70 R1) ------------------------------


def test_read_symbols_file_skips_comments_blanks_and_duplicates(tmp_path):
    path = tmp_path / "watch_names.txt"
    path.write_text("# dived names\nNVDA\n\n  mu  \nNVDA\nBL # thin, kept for the fixture\n")
    assert C.read_symbols_file(str(path)) == ["NVDA", "MU", "BL"]


def test_read_symbols_file_is_empty_when_the_file_is_absent(tmp_path):
    assert C.read_symbols_file(str(tmp_path / "missing.txt")) == []


def test_merge_symbols_keeps_order_and_drops_repeats():
    assert C.merge_symbols(["SPY", "QQQ"], ["NVDA", "SPY", "MU"]) == ["SPY", "QQQ", "NVDA", "MU"]
