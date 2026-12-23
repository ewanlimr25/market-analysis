"""Half days (findings DECISIONS D45, O27): on an early close, `late` is the last hour before it.

`daily_contract` called a print late from 15:00. On Friday 2026-11-27 trading stopped at 13:00 (13:15 for some
options), so no contract had a late print and neither S-B, S-C nor the ticker sheets could price an entry. From
2026-12-24 on, such a day is read from 09:30 to 13:01, its last hour from 12:00: the full day's windows, three hours
earlier. The 11-27 partition keeps the windows it was filed under: a rebuild reproduces it, and no past row moves
(findings DESIGN/100 §7).
"""
from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import duckdb
import pandas as pd
import pytest

from engine import calendar as cal
from engine import config, marking
from engine.mart import daily_contract as dc
from test_daily_contract import CALL, make_print, row_of, write_all_options

pytestmark = pytest.mark.unit

NY = ZoneInfo("America/New_York")
HALF_DAY, NEXT_HALF_DAY = date(2026, 12, 24), date(2027, 11, 26)
FILED_AT_1500 = date(2026, 11, 27)
FULL_DAY = date(2026, 12, 23)
TAPE = (("10:00", 1.00, 5), ("11:59", 2.00, 7), ("12:00", 3.00, 10), ("13:00", 4.00, 20), ("13:10", 5.00, 30))
FULL, HALF = ("15:00:00", "16:01:00"), ("12:00:00", "13:01:00")


def _tape(d: date, prints=TAPE) -> list[dict]:
    """One contract's prints at New York clock times on session `d`."""
    def at(clock: str) -> datetime:
        hour, minute = (int(x) for x in clock.split(":"))
        return datetime(d.year, d.month, d.day, hour, minute, tzinfo=NY).astimezone(timezone.utc)
    return [make_print(at(clock), price, size, expiry=date(2027, 12, 17)) for clock, price, size in prints]


def _row(d: date, tmp_path, prints=TAPE) -> pd.Series:
    path = write_all_options(str(tmp_path / f"ao-{d}.parquet"), _tape(d, prints))
    return row_of(dc.aggregate_day(duckdb.connect(), path, None, d), CALL)


# ---- the calendar -------------------------------------------------------------------------------


def test_the_early_closes_are_the_exchanges_own_list():
    """nyse.com/markets/hours-calendars, read 2026-12-22. 2026-07-02 was on the list by mistake: it traded to 16:00."""
    assert cal.EARLY_CLOSES == (date(2026, 11, 27), date(2026, 12, 24), date(2027, 11, 26))
    assert all(cal.is_trading_day(d) for d in cal.EARLY_CLOSES)


def test_a_year_added_to_the_calendar_brings_its_half_days():
    """The day after Thanksgiving is one every year. A forgotten list says nothing: that entry day just prices nothing."""
    thanksgivings = [d for d in cal.NYSE_HOLIDAYS if d.month == 11]

    assert thanksgivings and {d + timedelta(days=1) for d in thanksgivings} <= set(cal.EARLY_CLOSES)


# ---- the window ---------------------------------------------------------------------------------


@pytest.mark.parametrize("d, windows", [
    (FULL_DAY, FULL), (HALF_DAY, HALF), (NEXT_HALF_DAY, HALF), (FILED_AT_1500, FULL), (date(2026, 7, 2), FULL)])
def test_late_is_the_last_hour_before_the_close(d, windows):
    assert dc.late_window(d) == windows


def test_the_frozen_windows_are_untouched():
    assert (config.LATE_START, config.SESSION_END_EXCL) == FULL
    assert (config.HALF_DAY_LATE_START, config.HALF_DAY_END_EXCL) == HALF
    assert config.HALF_DAYS_FROM == HALF_DAY


# ---- the mart -----------------------------------------------------------------------------------


def test_a_half_day_has_late_prints_from_noon(tmp_path):
    row = _row(HALF_DAY, tmp_path)

    assert row["size_late"] == 30                                              # 12:00 and 13:00; not 11:59
    assert row["vwap_late"] == pytest.approx((3.0 * 10 + 4.0 * 20) / 30)
    assert (row["late_last_bid"], row["late_last_ask"]) == (pytest.approx(3.95), pytest.approx(4.05))
    assert row["size_early"] == 5 and row["vwap_early"] == pytest.approx(1.0)  # `early` does not move


def test_a_half_day_leaves_out_what_trades_after_the_close(tmp_path):
    """Options on some funds trade to 13:15, against after-hours prices. A full day leaves out their 16:01 to 16:15 too:
    on 2026-11-27 it was 8% of SPY's last-hour volume and 11% of QQQ's."""
    row = _row(HALF_DAY, tmp_path)

    assert row["n_prints"] == 4 and row["last_ts"] == pd.Timestamp(f"{HALF_DAY} 13:00:00")
    assert (row["last_nbbo_bid"], row["last_nbbo_ask"]) == (pytest.approx(3.95), pytest.approx(4.05))


def test_a_half_days_late_prints_are_a_tier_1_mark(tmp_path):
    mark = marking.print_mark(_row(HALF_DAY, tmp_path).to_dict(), marking.WHEN_LATE)

    assert mark is not None and mark.tier == 1 and mark.source == marking.SOURCE_PRINT_VWAP


def test_the_half_day_filed_before_the_rule_rebuilds_as_it_was_filed(tmp_path):
    row = _row(FILED_AT_1500, tmp_path)

    assert row["size_late"] == 0 and pd.isna(row["vwap_late"]) and pd.isna(row["late_last_bid"])
    assert row["n_prints"] == 5 and row["last_nbbo_bid"] == pytest.approx(4.95)          # its 13:10 print stays in


def test_a_full_day_still_starts_late_at_1500(tmp_path):
    row = _row(FULL_DAY, tmp_path, prints=(*TAPE, ("15:00", 6.00, 40)))

    assert row["size_late"] == 40 and row["vwap_late"] == pytest.approx(6.0)
