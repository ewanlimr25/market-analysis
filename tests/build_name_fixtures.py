"""Writes the three made-up ticker-sheet inputs under `tests/fixtures/name/`.

    PYTHONPATH=. python3 tests/build_name_fixtures.py

Every value is invented: chosen by hand in `made_up_names` where a test has a closed form for the
answer, drawn from a fixed seed elsewhere. This module reads no data file, no mart and no network, and
`tests/test_name_fixtures.py` checks that the stored files are exactly what it writes. Run it again
after changing a number here, or after a mart's columns change.
"""
from __future__ import annotations

import json
import math
import os
import random
from datetime import date
from itertools import accumulate

import pandas as pd

import made_up_options as options
from engine import calendar as cal
from engine.mart import earnings_events, earnings_history, intraday_rv
from engine.name import data as D
from made_up_names import DATE, NAMES, Earnings, Name

SEED = 20261222
FIXTURE_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "name")
PANEL_LAST = date(2026, 9, 4)            # the realized-vol panel lags the sheet date, as the real one does
BAR_SESSIONS, HISTORY_SESSIONS, WINDOW = 300, 90, 21
TRADING_DAYS = 252
MARKET_CLOSE, MARKET_MOVE = 560.0, 0.008
FULL_DAY = {"n_obs": 5000, "n_buckets": 78, "max_gap_minutes": 5.0}
THIN_DAY = {"n_obs": 90, "n_buckets": 21, "max_gap_minutes": 95.0}
UNIVERSE = (("Common Stock", False, 327), ("ETF", False, 190), ("ETF", True, 10), ("ADR", False, 30),
            (None, None, 30), ("Unit", False, 6), ("Index", True, 4))     # with NAMES: 600 rows, 550 names
NO_VOLUME_EVERY, NO_AVERAGE_EVERY = 12, 20     # the export leaves both blank on some rows, names included
REBATE_LESS_FEE = 5.0
MADE_UP = "(made up)"


def _stream(*parts: str) -> random.Random:
    """One independent stream per frame, so a change to one frame leaves the others as they were."""
    return random.Random(":".join((str(SEED), *parts)))


def _noise(stream: random.Random) -> float:
    """About a standard normal, from `random()` alone (the only draw Python keeps across versions)."""
    return sum(stream.random() for _ in range(12)) - 6.0


def _around(stream: random.Random, value: float) -> float:
    return value * (0.6 + 0.8 * stream.random())


# ---- prices ---------------------------------------------------------------------------------------

def _market_returns() -> list[float]:
    stream = _stream("market")
    return [MARKET_MOVE * _noise(stream) for _ in range(BAR_SESSIONS - 1)]


def _name_returns(name: Name) -> list[float]:
    """Beta times the market plus noise, then 21 sessions set by hand: ten moves up, ten down and one
    flat day, so their mean is zero and their standard deviation is `move x sqrt(20 / 21)`."""
    stream = _stream(name.ticker, "returns")
    drawn = [name.beta * m + name.move / 2 * _noise(stream) for m in _market_returns()[:-WINDOW]]
    pair = [name.move, -name.move]
    return [*drawn, *pair * 5, 0.0, *pair * 5]


def _bars(last: float, returns: list[float], volume: float, stream: random.Random,
          dividend: tuple[date, float] | None = None) -> pd.DataFrame:
    """Daily bars that end at `last` on DATE; `adj` is lower than `close` before an ex-dividend date."""
    ex_date, size = dividend or (date.min, 0.0)
    days = cal.trading_days(cal.prev_session(DATE, BAR_SESSIONS - 1), DATE)
    path = list(accumulate(returns, initial=0.0))
    closes = [round(last * math.exp(step - path[-1]), 6) for step in path]
    opens = [closes[0], *(round(c * (1 + 0.002 * _noise(stream)), 6) for c in closes[:-1])]
    return pd.DataFrame({
        "date": days, "open": opens,
        "high": [round(max(o, c) * (1 + 0.01 * stream.random()), 6) for o, c in zip(opens, closes)],
        "low": [round(min(o, c) * (1 - 0.01 * stream.random()), 6) for o, c in zip(opens, closes)],
        "close": closes, "adj": [round(c * (1 - size), 6) if d < ex_date else c for d, c in zip(days, closes)],
        "volume": [int(_around(stream, volume)) for _ in closes]})


def _rv(name: Name, bars: pd.DataFrame) -> pd.DataFrame:
    """21 sessions to PANEL_LAST. The daily variances average `rv_vol ** 2 / 252` exactly: ten pairs
    at half and one and a half times that level, and one at it."""
    level = name.rv_vol ** 2 / TRADING_DAYS
    days = bars.assign(before=bars["close"].shift(1))
    days = days[days["date"] <= PANEL_LAST].tail(WINDOW)
    rows = [{"underlying_symbol": name.ticker, "date": b.date, **(FULL_DAY if name.rv_quality else THIN_DAY),
             "open_px": b.open, "close_px": b.close, "high_px": b.high, "low_px": b.low, "rv5": level * factor,
             "parkinson": level * factor, "gk": level * factor, "open_to_close_ret": b.close / b.open - 1,
             "close_to_close_ret": b.close / b.before - 1, "prices_close": b.close, "prices_close_prev": b.before,
             "quality": name.rv_quality}
            for b, factor in zip(days.itertuples(), [*[0.5, 1.5] * 10, 1.0])]
    return pd.DataFrame(rows)[list(intraday_rv.COLUMNS)]


# ---- the screener ---------------------------------------------------------------------------------

def _history(name: Name, bars: pd.DataFrame) -> pd.DataFrame:
    """The name's own trailing sessions; the last row is the day itself."""
    stream = _stream(name.ticker, "history")
    days = bars.tail(HISTORY_SESSIONS)
    past = [{"date": b.date, "close": b.close, "iv30d": round(name.iv30d * (1 + 0.15 * math.sin(i / 9)), 6),
             "iv_rank": round(100 * stream.random(), 4), "bullish_premium": round(_around(stream, name.flow[0])),
             "bearish_premium": round(_around(stream, name.flow[1])), "total_volume": int(_around(stream, name.volume[0])),
             "avg30_volume": name.volume[1], "marketcap": name.shares * b.close}
            for i, b in enumerate(days.iloc[:-1].itertuples())]
    today = {"date": DATE, "close": name.close, "iv30d": name.iv30d, "iv_rank": 40.0,
             "bullish_premium": name.flow[0], "bearish_premium": name.flow[1], "total_volume": name.volume[0],
             "avg30_volume": name.volume[1], "marketcap": name.shares * name.close}
    frame = pd.DataFrame([*past, today])[list(D.SCREENER_HISTORY_COLUMNS)]
    return frame.astype({"bullish_premium": "float64", "bearish_premium": "float64"})


def _universe() -> pd.DataFrame:
    """600 rows for the whole market of the day, the three names among them. The same for each name."""
    stream = _stream("universe")
    kinds = [(issue_type, is_index) for issue_type, is_index, n in UNIVERSE for _ in range(n)]
    filler = [{"ticker": f"FILL{i:04d}X", "bullish_premium": float(round(10 ** (3 + 5 * stream.random()))),
               "bearish_premium": float(round(10 ** (3 + 5 * stream.random()))),
               "total_volume": None if i % NO_VOLUME_EVERY == 0 else int(10 ** (3 + 4 * stream.random())),
               "avg30_volume": None if i % NO_AVERAGE_EVERY == 0 else float(round(10 ** (3 + 4 * stream.random()))),
               "issue_type": issue_type, "is_index": is_index}
              for i, (issue_type, is_index) in enumerate(kinds, start=1)]
    names = [{"ticker": n.ticker, "bullish_premium": n.flow[0], "bearish_premium": n.flow[1],
              "total_volume": n.volume[0], "avg30_volume": n.volume[1], "issue_type": "Common Stock",
              "is_index": False} for n in NAMES]
    frame = pd.DataFrame(sorted([*filler, *names], key=lambda row: row["ticker"]))[list(D.UNIVERSE_COLUMNS)]
    return frame.astype({"total_volume": "Int64", "is_index": "boolean"})


def _side(contracts: pd.DataFrame, option_type: str) -> dict:
    """The screener's own fields for the calls or the puts, summed from the day's made-up contracts."""
    rows = contracts[contracts["option_type"] == option_type]
    volume, held, premium = (int(rows["size_total"].sum()), int(rows["open_interest"].sum()),
                             float(rows["premium_total"].sum()))
    return {f"{option_type}_volume": volume, f"{option_type}_open_interest": held, f"{option_type}_premium": premium,
            f"{option_type}_volume_ask_side": volume * 11 // 20, f"{option_type}_volume_bid_side": volume * 9 // 20,
            f"net_{option_type}_premium": round(premium * 0.1, 2), f"prev_{option_type}_oi": held * 24 // 25,
            f"avg_30_day_{option_type}_oi": held * 0.92, f"avg_30_day_{option_type}_volume": volume * 0.90,
            f"avg_7_day_{option_type}_volume": volume * 0.95, f"avg_3_day_{option_type}_volume": volume * 1.05}


def _screener(name: Name, bars: pd.DataFrame, contracts: pd.DataFrame) -> dict:
    calls, puts = _side(contracts, "call"), _side(contracts, "put")
    today, before, year = bars.iloc[-1], bars.iloc[-2], bars.tail(TRADING_DAYS)
    implied = name.iv30d * math.sqrt(1 / TRADING_DAYS)
    return {**calls, **puts, "ticker": name.ticker, "full_name": name.company, "sector": name.sector,
            "issue_type": "Common Stock", "is_index": False, "date": f"{DATE.isoformat()}T00:00:00",
            "close": name.close, "prev_close": before["close"], "high": today["high"], "low": today["low"],
            "week_52_high": float(year["high"].max()), "week_52_low": float(year["low"].min()),
            "marketcap": name.shares * name.close, "iv30d": name.iv30d, "iv30d_1d": name.iv30d * 1.01,
            "iv30d_1w": name.iv30d * 1.03, "iv30d_1m": name.iv30d * 0.96, "iv_rank": 40.0, "volatility": name.iv30d,
            "implied_move": round(name.close * implied, 4), "implied_move_perc": round(implied, 6),
            "bullish_premium": name.flow[0], "bearish_premium": name.flow[1], "total_volume": name.volume[0],
            "avg30_volume": name.volume[1], "put_call_ratio": puts["put_volume"] / calls["call_volume"],
            "total_open_interest": calls["call_open_interest"] + puts["put_open_interest"],
            "next_earnings_date": f"{name.earnings_dates[1][0]}T00:00:00", "er_time": name.earnings_dates[1][1],
            "next_dividend_date": f"{name.dividend[0].isoformat()}T00:00:00" if name.dividend else "NaT"}


def _sessions(name: Name, contracts: pd.DataFrame) -> pd.DataFrame:
    """21 sessions of counts; the last is the day's own contracts, counted."""
    stream = _stream(name.ticker, "sessions")
    today = {"n_contracts": len(contracts), "n_hot": int(contracts["hc_volume"].notna().sum()),
             "n_prints": int(contracts["n_prints"].sum()), "premium_total": float(contracts["premium_total"].sum())}
    days = cal.trading_days(cal.prev_session(DATE, WINDOW - 1), DATE)
    past = [{"date": d, **{k: type(v)(_around(stream, v)) for k, v in today.items()}} for d in days[:-1]]
    return pd.DataFrame([*past, {"date": DATE, **today}])[list(D.CONTRACT_SESSION_COLUMNS)]


# ---- earnings -------------------------------------------------------------------------------------

def _print_days(event: Earnings) -> dict:
    """The session before the print and the first one that reflects it, as the marts label them."""
    after = event.timing == "postmarket"
    return {"E": event.day, "er_time": event.timing, "timing": event.timing, "how": "labelled",
            "pre": event.day if after else cal.prev_session(event.day),
            "post": cal.next_session(event.day) if after else event.day}


def _events(name: Name) -> pd.DataFrame:
    rows = [{"ticker": name.ticker, **days, "date": days["pre"], "spot_pre": e.spot_pre,
             "close_post": e.spot_pre * (1 + e.gap), "realized_move": abs(e.gap), "gap_signed": e.gap,
             "implied_move_perc": e.implied, "proxy_pnl": e.implied - abs(e.gap), "iv30d_pre": name.iv30d * 1.25,
             "iv30d_post": name.iv30d, "iv_rank_pre": 55.0, "imp_5d_ago": e.implied / 2, "iv30d_5d_ago": name.iv30d * 1.2,
             "marketcap": name.shares * e.spot_pre, "sector": name.sector, "issue_type": "Common Stock",
             "adv_usd_30d": name.adv_usd, "adv_usd_20d": name.adv_usd, "regime_pre": "CHOP", "vix_pre": 17.0,
             "month": cal.month_of(days["pre"]), "season": earnings_events.season_of(days["pre"])}
            for e, days in ((e, _print_days(e)) for e in name.earnings)]
    return pd.DataFrame(rows)[list(earnings_events.COLUMNS)]


def _past_prints(name: Name) -> pd.DataFrame:
    rows = [{"ticker": name.ticker, **_print_days(e), "yahoo_close_pre": e.spot_pre,
             "yahoo_close_post": e.spot_pre * (1 + e.gap), "realized_move_yahoo": e.gap, "abs_move_yahoo": abs(e.gap),
             "panel_realized_move": abs(e.gap), "abs_diff_vs_panel": 0.0, "matches_panel": True,
             "timing_unknown": False, "available": True} for e in name.earnings]
    return pd.DataFrame(rows)[list(earnings_history.EVENTS_COLUMNS)]


def _earnings_dates(name: Name) -> dict:
    sources = {"finnhub": "finnhub /calendar/earnings", "screener": f"screener {DATE.isoformat()}",
               "yfinance": "yfinance calendar"}
    return {feed: {"date": day, "hour": hour, "reason": None, "source": source}
            for (feed, source), (day, hour) in zip(sources.items(), name.earnings_dates)}


# ---- the folder -----------------------------------------------------------------------------------

def _values(name: Name, chain_rows: int) -> dict:
    """Every dict, list and scalar of `NameInputs` except the screener row."""
    asof = DATE.isoformat()
    available, decile, fee = name.borrow
    return {
        "adv_usd_20d": name.adv_usd, "earnings_dates": _earnings_dates(name), "fomc": D.fomc_window(DATE),
        "chain_meta": {"date": asof, "reason": "made up: six expiries", "rows": chain_rows, "source": "cboe_chain"},
        "borrow": {"asof": asof, "available_shares": available, "decile": decile, "fee_rate": fee,
                   "rebate_rate": round(REBATE_LESS_FEE - fee, 4), "stale_days": 0},
        "short_interest": {"current_short_position": name.short_float * name.shares, "days_to_cover": 8.2,
                           "publication_date": "2026-09-14", "settlement_date": "2026-08-31",
                           "short_float": name.short_float, "short_float_source": "finviz fz quote"},
        "analyst": [dict(zip(("action", "date", "firm", "from", "to"), row)) for row in name.analyst],
        "form4": [{"code": "S", "date": day, "name": "Insider A", "price": price, "shares": shares}
                  for day, price, shares in name.insider_sales],
        "index_vol": {"date": asof, "vix": 22.0, "vix3m": 24.5, "vix9d": 20.5, "vxn": 28.0},
        "regime": {"asof": PANEL_LAST.isoformat(), "drawdown15": -0.012, "label": "UPTREND", "ret10": 0.011,
                   "ret5": 0.004, "s1_standdown": False, "stale": True}}


def build(name: Name) -> D.NameInputs:
    """The whole `NameInputs` for one made-up name. Pure: the same name always gives the same inputs."""
    bars = _bars(name.close, _name_returns(name), name.volume[1], _stream(name.ticker, "bars"), name.dividend)
    contracts = options.contracts(name, _stream(name.ticker, "contracts"))
    chain = options.chain(name, _stream(name.ticker, "chain"))
    fields = (*D.FRAME_FIELDS, *(f for f in D.VALUE_FIELDS if f != "chain_meta"))
    return D.NameInputs(
        ticker=name.ticker, date=DATE, screener=_screener(name, bars, contracts), contracts_today=contracts,
        contract_sessions=_sessions(name, contracts), rv=_rv(name, bars), bars=bars,
        spy_bars=_bars(MARKET_CLOSE, _market_returns(), 60_000_000, _stream("market bars")),
        screener_history=_history(name, bars), universe_today=_universe(), earnings_events=_events(name),
        earnings_history=_past_prints(name), chain=chain, **_values(name, len(chain)), nulls=[],
        sources={f: f"{f} {DATE.isoformat()} {MADE_UP}" for f in fields})


def write(ticker: str, root: str = FIXTURE_ROOT) -> str:
    """Write one name's inputs under `root` and mark them as made up; returns the folder."""
    name = next(n for n in NAMES if n.ticker == ticker)
    folder = os.path.join(root, name.ticker, DATE.isoformat())
    D.write_inputs(build(name), folder)
    path = os.path.join(folder, D.META_FILE)
    with open(path, encoding="utf-8") as fh:
        meta = json.load(fh)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump({"made_up": True, "built_by": "tests/build_name_fixtures.py", "seed": SEED, **meta}, fh, indent=1)
    return folder


def main() -> None:
    for name in NAMES:
        print(write(name.ticker))


if __name__ == "__main__":
    main()
