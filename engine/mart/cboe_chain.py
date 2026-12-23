"""The option chains stored from CBOE, 2026-09-04 to 2026-11-19 (RESEARCH/47 G8), and the readers over them.

**Nothing downloads a chain any more** (findings market-analysis RESEARCH/53, D45: O23). CBOE's quotes page forbids it ("It
is strictly prohibited to download delayed quote table data from this web site by using auto-extraction programs/queries
and/or software"), and its server has refused every request since 2026-11-20. The stored partitions stay: a sheet of those
weeks re-derives from them. The VIX family's daily files are published for download, at another address
(`engine/mart/index_vol.py`).

`parse_chain(payload, fetched_at)` turns a payload into one row per contract: strike, expiry and
right come from the OCC option code (`<ROOT><YYMMDD><C|P><STRIKE*1000, 8 digits>`); a code that does
not match is a malformed row, dropped and counted, never silent (a `logging.warning` line reports
`n_rejected / n_total`). It stays as the definition of the stored columns, and for a chain from a source that allows it.

`store_chain` / `load_chain` follow the mart write-once convention (`engine/mart/store.py`), with a
two-level partition (`symbol=<SYM>/date=<YYYY-MM-DD>`) because a chain is looked up by (symbol, date).

`read_symbols_file` / `merge_symbols` read the watch list for `make ticker-batch` and the weekend block.
"""
from __future__ import annotations

import logging
import os
import re
from datetime import date, datetime
from typing import Iterable

import pandas as pd

from engine import config

log = logging.getLogger(__name__)

CBOE_CHAIN_DIR = os.path.join(config.MART, "cboe_chain")
SOURCE = "cboe_delayed"

# OCC option code: root (1-6 letters), YYMMDD, C or P, strike * 1000 (8 digits, no decimal point).
OCC_RE = re.compile(r"^(?P<root>[A-Z]{1,6})(?P<yy>\d{2})(?P<mm>\d{2})(?P<dd>\d{2})(?P<right>[CP])(?P<strike>\d{8})$")

CONTRACT_COLUMNS = ["bid", "ask", "bid_size", "ask_size", "iv", "delta", "gamma", "theta", "vega", "rho",
                     "theo", "open_interest", "volume", "last_trade_price", "prev_day_close"]
CHAIN_COLUMNS = ["symbol", "expiry", "strike", "right", "option_code"] + CONTRACT_COLUMNS + \
    ["mid", "last_trade_time", "underlying_price", "fetched_at", "source"]


def _normalize_symbol(symbol: str) -> str:
    """`_SPX` -> `SPX`, `spy` -> `SPY`: the partition / column value, not the request string."""
    return symbol.upper().lstrip("_").lstrip("^")


def parse_occ_code(code: str) -> tuple[date, str, float] | None:
    """`SPY260908C00500000` -> `(date(2026, 9, 8), "C", 500.0)`, or `None` if it does not parse."""
    m = OCC_RE.match(code)
    if not m:
        return None
    try:
        expiry = date(2000 + int(m["yy"]), int(m["mm"]), int(m["dd"]))
    except ValueError:
        return None
    return expiry, m["right"], int(m["strike"]) / 1000.0


def _underlying_price(data: dict) -> float | None:
    for key in ("current_price", "close", "prev_day_close"):
        v = data.get(key)
        if v is not None:
            return float(v)
    return None


def _num(row: dict, key: str) -> float | None:
    v = row.get(key)
    return None if v is None else float(v)


def _row_from_option(o: dict, symbol: str, underlying_price: float | None, fetched_at: datetime) -> dict | None:
    code = o.get("option")
    if not isinstance(code, str):
        return None
    parsed = parse_occ_code(code)
    if parsed is None:
        return None
    expiry, right, strike = parsed
    bid, ask = _num(o, "bid"), _num(o, "ask")
    mid = None if bid is None or ask is None else (bid + ask) / 2.0
    return {"symbol": symbol, "expiry": expiry, "strike": strike, "right": right, "option_code": code,
            "bid": bid, "ask": ask, "bid_size": _num(o, "bid_size"), "ask_size": _num(o, "ask_size"),
            "iv": _num(o, "iv"), "delta": _num(o, "delta"), "gamma": _num(o, "gamma"), "theta": _num(o, "theta"),
            "vega": _num(o, "vega"), "rho": _num(o, "rho"), "theo": _num(o, "theo"),
            "open_interest": _num(o, "open_interest"), "volume": _num(o, "volume"),
            "last_trade_price": _num(o, "last_trade_price"), "prev_day_close": _num(o, "prev_day_close"),
            "mid": mid, "last_trade_time": o.get("last_trade_time"), "underlying_price": underlying_price,
            "fetched_at": fetched_at, "source": SOURCE}


def parse_chain(payload: dict, fetched_at: datetime) -> pd.DataFrame:
    """One row per contract (`CHAIN_COLUMNS`). Malformed rows (an unparseable OCC code, or a
    missing `option` key) are dropped and counted; the count is never silent — a
    `logging.warning` line names `n_rejected` out of the total when it is nonzero.

    `fetched_at` should be a UTC-aware `datetime`; it is stamped on every row as-is.
    """
    data = payload.get("data") or {}
    options = data.get("options") or []
    symbol = _normalize_symbol(str(data.get("symbol") or payload.get("symbol") or ""))
    underlying_price = _underlying_price(data)
    rows, rejected = [], 0
    for o in options:
        row = _row_from_option(o, symbol, underlying_price, fetched_at)
        if row is None:
            rejected += 1
        else:
            rows.append(row)
    if rejected:
        log.warning("cboe_chain: rejected %d/%d malformed option rows for %s", rejected, len(options), symbol)
    if not rows:
        return pd.DataFrame(columns=CHAIN_COLUMNS)
    return pd.DataFrame(rows, columns=CHAIN_COLUMNS)


def _partition_path(symbol: str, d: date | str) -> str:
    sym = _normalize_symbol(symbol)
    d = d if isinstance(d, str) else d.isoformat()
    return os.path.join(CBOE_CHAIN_DIR, f"symbol={sym}", f"date={d}", "part.parquet")


def store_chain(df: pd.DataFrame, symbol: str, d: date | str, force: bool = False) -> str:
    """Write `data/mart/cboe_chain/symbol=<SYM>/date=<YYYY-MM-DD>/part.parquet`.

    Write-once: refuses to overwrite an existing date unless `force=True`.
    """
    path = _partition_path(symbol, d)
    if os.path.exists(path) and not force:
        raise FileExistsError(f"cboe_chain partition already exists: {path} (pass force=True to overwrite)")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    df.to_parquet(tmp, index=False)
    os.replace(tmp, path)
    return path


def load_chain(symbol: str, d: date | str) -> pd.DataFrame:
    """Read a stored partition. Raises `FileNotFoundError` when there is none."""
    path = _partition_path(symbol, d)
    if not os.path.exists(path):
        raise FileNotFoundError(f"no cboe_chain partition for {symbol!r} on {d}: {path}")
    return pd.read_parquet(path)


def has_chain(symbol: str, d: date | str) -> bool:
    return os.path.exists(_partition_path(symbol, d))


def read_symbols_file(path: str) -> list[str]:
    """The watch list (`data/watch_names.txt`; findings/stock-deep-dive DECISIONS D6): one symbol
    per line, `#` comments and blank lines ignored, upper-cased, first occurrence kept. An absent
    file is an empty list, never an error."""
    if not os.path.exists(path):
        return []
    with open(path) as fh:
        raw = [line.split("#", 1)[0].strip().upper() for line in fh]
    return merge_symbols([], [s for s in raw if s])


def merge_symbols(first: Iterable[str], second: Iterable[str]) -> list[str]:
    """`first + second` in order, each symbol once."""
    out: list[str] = []
    for s in (*first, *second):
        if s not in out:
            out.append(s)
    return out
