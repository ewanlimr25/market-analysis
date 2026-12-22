"""Invented option quotes and prints for the names in `made_up_names`: a chain and a day of contracts.

Prices are Black-Scholes on an invented smile, so the chain, the prints and the close agree with one
another. Columns and dtypes are the marts' own. Nothing is read from a file.
"""
from __future__ import annotations

import math
import random
from datetime import date, datetime, time, timedelta
from statistics import NormalDist

import pandas as pd

from engine import bs
from engine import calendar as cal
from engine.mart import cboe_chain, daily_contract
from made_up_names import CALL, DATE, PUT, Name

RATE = 0.04
SMILE_SKEW, SMILE_CURVE, IV_FLOOR = -0.25, 0.90, 0.05     # per unit of log(strike / at-the-money strike)
DAYS_PER_YEAR, DAYS_MIN = 365.0, 0.25                      # an option that expires today has some life left
HALF_SPREAD, HALF_SPREAD_MIN = 0.01, 0.01                  # of the mid, and in dollars
ACTIVE_BAND = 0.25                                         # strikes this near the close print early and late
ACTIVE_LOTS_MIN, ACTIVE_LOTS = 5, 200                      # 5 lots is the marking engine's tier 1
QUIET_LOTS = 4
HOT_EVERY = 3                                              # one contract in three is on the hot-chain list
UNTRADED = 200                                             # of 600: a third of the chain has not traded today
CROWD_CALLS, CROWD_PUTS, CROWD_WIDTH = 1.04, 0.96, 0.10    # where open interest peaks, over the price
CALL_CROWD = 1.3                                           # calls outweigh puts, so total gamma is positive
LATE_FROM, EARLY_FROM = time(15, 31), time(9, 35)
FETCHED_AT = pd.Timestamp("2026-09-18 21:00:00", tz="UTC")
CHAIN_FEED = "cboe_delayed"                                # the spelling `cboe_chain` stores
NAN = float("nan")

_normal = NormalDist()


def _nth(stream: random.Random, n: int) -> int:
    """An integer in [0, n) from `random()`, the one draw Python keeps identical across versions."""
    return int(stream.random() * n)


def _years(expiry: date) -> float:
    return max((expiry - DATE).days, DAYS_MIN) / DAYS_PER_YEAR


def smile(name: Name, expiry: date, strike: float) -> float:
    """The IV at one strike. At the strike nearest the quoted price it is the expiry's own ATM level
    exactly, so a test can read the level it was given back out of the chain."""
    at_the_money = min(name.strikes, key=lambda k: abs(k - name.quoted))
    level = dict(name.chain_ivs).get(expiry, name.iv30d)
    x = math.log(strike / at_the_money)
    return round(max(level + SMILE_SKEW * x + SMILE_CURVE * x * x, IV_FLOOR), 4)


def greeks(spot: float, strike: float, years: float, iv: float, option_type: str) -> dict:
    sign = 1.0 if option_type == CALL else -1.0
    root = iv * math.sqrt(years)
    d1 = (math.log(spot / strike) + (RATE + iv * iv / 2) * years) / root
    held = strike * math.exp(-RATE * years) * _normal.cdf(sign * (d1 - root))
    density = _normal.pdf(d1)
    return {"delta": sign * _normal.cdf(sign * d1), "gamma": density / (spot * root),
            "vega": spot * density * math.sqrt(years) / 100,
            "theta": (-spot * density * iv / (2 * math.sqrt(years)) - sign * RATE * held) / DAYS_PER_YEAR,
            "rho": sign * held * years / 100}


def quote(value: float) -> tuple[float, float]:
    half = max(HALF_SPREAD_MIN, HALF_SPREAD * value)
    return round(max(value - half, 0.0), 2), round(value + half, 2)


def option_code(name: Name, expiry: date, strike: float, option_type: str) -> str:
    return f"{name.ticker}{expiry:%y%m%d}{option_type[0].upper()}{round(strike * 1000):08d}"


def _open_interest(name: Name, strike: float, option_type: str, draw: float) -> int:
    """Calls crowd above the price and puts below it, so cumulative gamma changes sign once."""
    centre, size = (CROWD_CALLS, CALL_CROWD) if option_type == CALL else (CROWD_PUTS, 1.0)
    crowd = math.exp(-(((strike / name.quoted) - centre) / CROWD_WIDTH) ** 2)
    return round(name.open_interest * size * crowd * (0.8 + 0.4 * draw))


# ---- the chain -----------------------------------------------------------------------------------

def _chain_row(name: Name, expiry: date, strike: float, option_type: str, stream: random.Random) -> dict:
    iv, years = smile(name, expiry, strike), _years(expiry)
    value = bs.price(name.quoted, strike, years, RATE, iv, option_type)
    bid, ask = (0.0, 0.0) if (expiry, strike) == name.pulled else quote(value)
    volume = max(_nth(stream, 600) - UNTRADED, 0)
    traded = datetime.combine(DATE, LATE_FROM) + timedelta(seconds=_nth(stream, 1500))
    return {"symbol": name.ticker, "expiry": expiry, "strike": strike, "right": option_type[0].upper(),
            "option_code": option_code(name, expiry, strike, option_type), "bid": bid, "ask": ask,
            "bid_size": float(1 + _nth(stream, 90)), "ask_size": float(1 + _nth(stream, 90)), "iv": iv,
            **{k: round(v, 4) for k, v in greeks(name.quoted, strike, years, iv, option_type).items()},
            "theo": round(value, 4), "volume": float(volume),
            "open_interest": float(_open_interest(name, strike, option_type, stream.random())),
            "last_trade_price": bid if volume else 0.0, "prev_day_close": round(value * 0.97, 3),
            "mid": round((bid + ask) / 2, 4), "last_trade_time": traded.isoformat() if volume else None,
            "underlying_price": name.quoted, "fetched_at": FETCHED_AT, "source": CHAIN_FEED}


def chain(name: Name, stream: random.Random) -> pd.DataFrame:
    rows = [_chain_row(name, expiry, strike, option_type, stream)
            for expiry, _ in name.chain_ivs for strike in name.strikes for option_type in (CALL, PUT)]
    frame = pd.DataFrame(rows)[list(cboe_chain.CHAIN_COLUMNS)]
    return frame.astype({"fetched_at": "datetime64[us, UTC]"})


# ---- the day's prints -----------------------------------------------------------------------------

def _lots_late(name: Name, key: tuple[date, float, str], drawn: int) -> int:
    """The lots a near strike prints in the late window, unless this is the leg held under 5."""
    if name.short_leg is not None and name.short_leg[:3] == key:
        return name.short_leg[3]
    return drawn


def _window(name: str, lots: int, bid: float, ask: float) -> dict:
    """The six fields `daily_contract` carries for its early or late window; null without a print."""
    mid = (bid + ask) / 2
    printed = lots > 0
    return {f"vwap_{name}": mid if printed else NAN, f"size_{name}": lots,
            f"{name}_nbbo_mid": mid if printed else NAN,
            f"{name}_rel_spread": (ask - bid) / mid if printed else NAN,
            f"{name}_last_bid": bid if printed else NAN, f"{name}_last_ask": ask if printed else NAN}


def _contract_row(name: Name, index: int, key: tuple[date, float, str], stream: random.Random) -> dict:
    expiry, strike, option_type = key
    iv, years = smile(name, expiry, strike), _years(expiry)
    bid, ask = quote(bs.price(name.close, strike, years, RATE, iv, option_type))
    price = (bid + ask) / 2
    draws = [_nth(stream, ACTIVE_LOTS) + ACTIVE_LOTS_MIN for _ in range(2)]
    quiet, minute = 1 + _nth(stream, QUIET_LOTS), _nth(stream, 1500)
    active = name.prints_late and abs(strike / name.close - 1) <= ACTIVE_BAND
    late = _lots_late(name, key, draws[0]) if active else 0
    early = draws[1] if active else 0
    lots = late + early + quiet
    hot = name.prints_late and index % HOT_EVERY == 0
    sensitivity = greeks(name.close, strike, years, iv, option_type)
    return {"option_chain_id": option_code(name, expiry, strike, option_type), "underlying_symbol": name.ticker,
            "option_type": option_type, "strike": strike, "expiry": expiry, "date": DATE,
            "dte": cal.trading_days_between(DATE, expiry), "dte_cal": (expiry - DATE).days,
            "n_prints": 1 + lots // 8, "size_total": lots, "premium_total": round(lots * price * 100, 2),
            "vwap_all": price, **_window("late", late, bid, ask), **_window("early", early, bid, ask),
            "last_price": price, "last_nbbo_bid": bid, "last_nbbo_ask": ask,
            "last_ts": datetime.combine(DATE, LATE_FROM if active else EARLY_FROM) + timedelta(seconds=minute),
            "iv_vwap": iv, **{f"{k}_last": round(sensitivity[k], 8) for k in ("delta", "gamma", "vega")},
            "open_interest": _open_interest(name, strike, option_type, stream.random()),
            "underlying_last": name.close, "hc_close": price if hot else NAN, "hc_iv": iv if hot else NAN,
            "hc_volume": lots if hot else None}


def contracts(name: Name, stream: random.Random) -> pd.DataFrame:
    keys = [(expiry, strike, option_type) for expiry in name.printed for strike in name.strikes
            for option_type in (CALL, PUT) if (expiry, strike) != name.pulled][:name.contracts_max]
    frame = pd.DataFrame([_contract_row(name, i, key, stream) for i, key in enumerate(keys)])
    return frame[list(daily_contract.COLUMNS)].astype(
        {"dte": "int32", "dte_cal": "int32", "hc_volume": "Int64", "last_ts": "datetime64[us]"})
