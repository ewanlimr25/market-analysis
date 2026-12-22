"""The three invented names behind `tests/fixtures/name/`, and every number chosen for them by hand.

None of them is a company and nothing here was read from a data source. A ticker of the form letters,
digits, X is not one the export carries, and the numbers were chosen away from the real ones they stand in
for. Where a test asserts a number, it follows from a value on this page by a closed form that the
test writes out.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date

DATE = date(2026, 9, 18)                 # the sheet date; expiries and sessions follow `engine.calendar`
MONTHLY = date(2026, 10, 16)             # S-C's expiry from DATE: 28 calendar days out
CALL, PUT = "call", "put"


@dataclass(frozen=True)
class Earnings:
    """One past print. `gap` is signed; the sheet's ratio is `abs(gap) / implied`."""
    day: date
    timing: str
    spot_pre: float
    gap: float
    implied: float


@dataclass(frozen=True)
class Name:
    """One made-up name. Everything random about it is drawn around these numbers."""
    ticker: str
    company: str
    sector: str
    close: float
    quoted: float                                     # the chain's underlying, fetched after the close
    iv30d: float
    shares: float                                     # market value = shares x price
    adv_usd: float                                    # 20-day dollar volume
    flow: tuple[float, float]                         # the day's bullish and bearish premium
    volume: tuple[float, float]                       # shares traded on the day, and the 30-day average
    beta: float
    move: float                                       # the last 21 closes: ten +move, ten -move, one flat
    rv_vol: float                                     # rv5_21 = 100 x rv_vol
    rv_quality: bool
    strikes: tuple[float, ...]
    chain_ivs: tuple[tuple[date, float], ...]         # the expiries the chain lists, each with its ATM IV
    printed: tuple[date, ...]                         # the expiries that printed on DATE
    contracts_max: int | None                         # keep only the first so many contracts
    prints_late: bool                                 # do near strikes print early and late, and make the hot list
    short_leg: tuple[date, float, str, int] | None    # one contract that prints this few lots late
    pulled: tuple[date, float] | None                 # a listed strike whose quotes are 0/0, with no print
    open_interest: float                              # at the busiest strike
    earnings: tuple[Earnings, ...]
    earnings_dates: tuple[tuple[str, str | None], ...]  # finnhub, screener, yfinance: (date, hour)
    dividend: tuple[date, float] | None               # the ex-date, and the size as a share of the price
    borrow: tuple[float, float, float]                # shares available, fee decile, fee
    short_float: float
    analyst: tuple[tuple[str, str, str, str, str], ...]  # action, date, firm, from, to
    insider_sales: tuple[tuple[str, float, float], ...]  # date, price, shares


def _grid(first: float, last: float, step: float) -> tuple[float, ...]:
    return tuple(first + i * step for i in range(int(round((last - first) / step)) + 1))


LIQUID = Name(
    ticker="LIQ0X", company="MADE-UP LIQUID CO", sector="Technology",
    close=151.30, quoted=151.40, iv30d=0.44, shares=2.0e9, adv_usd=2.5e9,
    flow=(120_000_000.0, 95_000_000.0), volume=(48_000_000, 40_000_000.0),
    beta=1.4, move=0.035, rv_vol=0.39, rv_quality=True,
    strikes=_grid(110.0, 195.0, 2.5),
    chain_ivs=((date(2026, 9, 21), 0.450), (date(2026, 9, 23), 0.440), (date(2026, 9, 25), 0.430),
               (date(2026, 9, 28), 0.445), (date(2026, 9, 30), 0.446), (date(2026, 10, 2), 0.447)),
    printed=(DATE, date(2026, 9, 21), date(2026, 9, 25), date(2026, 10, 2), MONTHLY,
             date(2026, 11, 20), date(2026, 12, 18), date(2027, 1, 15)),
    contracts_max=None, prints_late=True,
    short_leg=(MONTHLY, 152.5, PUT, 3),               # nearest the close, but one leg is under 5 lots
    pulled=None, open_interest=9_000.0,
    earnings=(Earnings(date(2026, 4, 22), "postmarket", 118.0, -0.036, 0.072),    # ratio 0.50
              Earnings(date(2026, 7, 22), "postmarket", 139.0, 0.099, 0.090)),    # ratio 1.10
    earnings_dates=(("2026-10-29", "amc"), ("2026-10-30", "unknown"), ("2026-10-29", None)),
    dividend=(date(2026, 9, 8), 0.005),               # inside the last 21 returns, so `adj` is not `close` there
    borrow=(6_400_000.0, 0.22, 0.34), short_float=0.031,
    analyst=(("down", "2026-09-11", "Firm A", "Buy", "Hold"), ("main", "2026-09-15", "Firm B", "Neutral", "Neutral")),
    insider_sales=())

THIN = Name(
    ticker="THIN0X", company="MADE-UP THIN CO", sector="Technology",
    close=63.20, quoted=63.30, iv30d=0.47, shares=52.0e6, adv_usd=14.0e6,
    flow=(9_000.0, 4_000.0), volume=(610_000, 800_000.0),
    beta=1.1, move=0.016, rv_vol=0.35, rv_quality=False,
    strikes=_grid(45.0, 85.0, 10.0),
    chain_ivs=((MONTHLY, 0.47), (date(2026, 11, 20), 0.52), (date(2026, 12, 18), 0.50),
               (date(2027, 1, 15), 0.49), (date(2027, 2, 19), 0.48), (date(2027, 3, 19), 0.47)),
    printed=(MONTHLY, date(2026, 12, 18)), contracts_max=15, prints_late=False, short_leg=None, pulled=None,
    open_interest=150.0,
    earnings=(Earnings(date(2026, 4, 29), "premarket", 58.0, 0.020, 0.065),
              Earnings(date(2026, 7, 29), "premarket", 51.0, -0.045, 0.075)),
    earnings_dates=(("2026-11-23", "bmo"), ("2026-11-24", "unknown"), ("2026-11-20", None)),
    dividend=None, borrow=(250_000.0, 0.58, 0.74), short_float=0.046, analyst=(),
    insider_sales=(("2026-09-02", 61.50, -2_400.0),))

BAND = Name(
    ticker="BAND0X", company="MADE-UP BAND CO", sector="Utilities",
    close=48.60, quoted=48.55, iv30d=0.56, shares=240.0e6, adv_usd=140.0e6,
    flow=(6_500_000.0, 5_200_000.0), volume=(6_600_000, 6_000_000.0),
    beta=1.8, move=0.045, rv_vol=0.66, rv_quality=True,
    strikes=_grid(25.0, 75.0, 2.5),
    chain_ivs=((date(2026, 9, 25), 0.585), (date(2026, 10, 2), 0.575), (date(2026, 10, 9), 0.570),
               (MONTHLY, 0.565), (date(2026, 10, 23), 0.560), (date(2026, 10, 30), 0.555)),
    printed=(DATE, date(2026, 9, 25), date(2026, 10, 2), date(2026, 10, 9), MONTHLY,
             date(2026, 10, 23), date(2026, 10, 30), date(2026, 11, 20)),
    contracts_max=None, prints_late=True,
    short_leg=(MONTHLY, 47.5, PUT, 2),                # the only strike within 2.5% of the close
    pulled=(date(2026, 10, 2), 37.5),                 # the strike nearest two sigma under the close
    open_interest=1_200.0,
    earnings=(Earnings(date(2026, 2, 24), "postmarket", 33.0, 0.061, 0.122),
              Earnings(date(2026, 5, 27), "postmarket", 37.0, -0.075, 0.050),
              Earnings(date(2026, 8, 25), "postmarket", 44.0, 0.052, 0.065)),
    earnings_dates=(("2026-11-19", None), ("2026-11-20", "unknown"), ("2026-11-19", None)),
    dividend=None, borrow=(900_000.0, 0.66, 0.91), short_float=0.155,
    analyst=(("up", "2026-09-03", "Firm C", "Sell", "Hold"),),
    insider_sales=(("2026-09-10", 47.10, -6_000.0),))

NAMES = (LIQUID, THIN, BAND)
