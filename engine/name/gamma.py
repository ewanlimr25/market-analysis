"""The sheet's gamma figures from the day's own contracts, kept on this Mac (findings market-analysis RESEARCH/53,
D45: O23, O24).

Until 2026-11-13 the sheet read them off Cboe's option chain. Cboe forbids programs to download it and has refused every
request since 2026-11-20. The owner's nightly export carries the last gamma and the open interest of every contract that
traded, and gives the same sign as Cboe on 95.3% of 1,601 name-days. Every miss is Cboe negative, export positive: what
did not trade that day holds 8% of the puts' gamma and 5% of the calls'. So this is a series of its own, and three rules
keep it to what was measured:

  * a contract that expires on the session does not count: its gamma is stale by the close (the old figure counted it);
  * a net under `NEAR_ZERO_SHARE` of the gross has no sign: there the two sources agreed on only 76% of days;
  * the zero-gamma level prints only within `LEVEL_BAND` of the price: there it matched Cboe's to 2% on 84% of days.

Convention, as the old figure (`engine.mart.cboe_chain_derived`): gamma x open interest x 100 x the price, calls
positive, puts negative; the price is the underlying's at the day's last print.

These are per-name figures from the export, and `trading-platforms` O19 keeps new ones out of public places. `write` puts
them in `gamma.json` beside the sheet, which git ignores; `ticker.json` and `report.md` carry a null with the reason.
Pure apart from `write`: the contracts are read, never changed, and a missing input is a null with its reason.
"""
from __future__ import annotations

import os

import pandas as pd

from engine import schema as SCH
from engine.mart import cboe_chain_derived as derived
from engine.name.data import NameInputs
from engine.name.range import gex_sign, zero_gamma
from engine.strategies.sa_filters import to_date

GAMMA_FILE = "gamma.json"
NEAR_ZERO_SHARE = 0.05          # |net| under 5% of the gross: no sign
LEVEL_BAND = 0.05               # the zero-gamma level prints within 5% of the price
ROUNDING = 1e-12                # both edges are inside: exactly 5% has a sign, and prints a level
NEAR_ZERO = "near zero"
RIGHTS = {"call": "C", "put": "P"}
COLUMNS = ("option_type", "strike", "expiry", "gamma_last", "open_interest", "underlying_last", "last_ts")
NO_CONTRACTS = "no contract that traded that day and expires later carries a gamma, an open interest and a price"


def _positive(values: pd.Series) -> pd.Series:
    """Where a value is a number above zero. A missing or infinite one is not."""
    return pd.to_numeric(values, errors="coerce").between(0, float("inf"), inclusive="neither")


def _open_contracts(inputs: NameInputs) -> tuple[pd.DataFrame, float | None]:
    """`(the day's contracts that outlive it, in the chain's column names, the price at the day's last print)`."""
    rows = inputs.contracts_today
    if rows is None or rows.empty or not set(COLUMNS) <= set(rows.columns):
        return pd.DataFrame(), None
    prices = rows[_positive(rows["underlying_last"])].dropna(subset=["last_ts"])
    if prices.empty:
        return pd.DataFrame(), None
    spot = float(prices.sort_values("last_ts")["underlying_last"].iloc[-1])
    held = rows[_positive(rows["gamma_last"]) & _positive(rows["open_interest"])].dropna(subset=["strike", "expiry"])
    alive = held[held["expiry"].map(lambda e: to_date(e) > inputs.date).astype(bool)]
    return alive.rename(columns={"gamma_last": "gamma"}).assign(right=alive["option_type"].map(RIGHTS), underlying_price=spot), spot


def _level(per_strike: pd.DataFrame, spot: float) -> tuple[float | None, list[float], str | None]:
    """`(the level when it is near enough to print, every crossing, why it is missing)`."""
    nearest, crossings = zero_gamma(per_strike, spot)
    if nearest is None:
        return None, crossings, "the running total never changes sign over the strikes that traded"
    if abs(nearest / spot - 1) > LEVEL_BAND + ROUNDING:
        return None, crossings, f"the nearest crossing, {nearest:g}, is more than {LEVEL_BAND:.0%} from the price"
    return nearest, crossings, None


def evaluate(inputs: NameInputs) -> dict:
    """The day's gamma total, its size against the gross, its sign and the zero-gamma level, as strict JSON."""
    d = inputs.date.isoformat()
    base = {"ticker": inputs.ticker, "date": d,
            "source": f"daily_contract {d}: last gamma x open interest of the contracts that traded, those expiring that day left out"}
    chain, spot = _open_contracts(inputs)
    if chain.empty:
        nulls = [{"field": field, "reason": NO_CONTRACTS} for field in ("total", "zero_gamma")]
        return SCH.clean({**base, "total": None, "gross": None, "net_share": None, "sign": None, "zero_gamma": None,
                          "zero_gamma_all_crossings": [], "spot": spot, "contracts": 0, "nulls": nulls})
    total, gross = derived.total_gex(chain), derived.total_gex(chain.assign(right=RIGHTS["call"]))  # gross: every one positive
    share = abs(total) / gross
    level, crossings, reason = _level(derived.gex_per_strike(chain), spot)
    return SCH.clean({**base, "total": total, "gross": gross, "net_share": share,
                      "sign": NEAR_ZERO if share < NEAR_ZERO_SHARE - ROUNDING else gex_sign(total),
                      "zero_gamma": level, "zero_gamma_all_crossings": crossings, "spot": spot, "contracts": int(len(chain)),
                      "nulls": [] if reason is None else [{"field": "zero_gamma", "reason": reason}]})


def describe(g: dict) -> str:
    """One line for the terminal: this output stays on the machine, as the file does."""
    if g["sign"] is None:
        return f"gamma — ({g['nulls'][0]['reason']})"
    level = "—" if g["zero_gamma"] is None else f"{g['zero_gamma']:g}"
    return f"gamma {g['sign']} (net {g['net_share']:.0%} of gross), zero-gamma {level}"


def write(g: dict, out_dir: str) -> str:
    """`gamma.json` beside the sheet. Never published: `.gitignore` names it, and a test holds the two together."""
    path = os.path.join(out_dir, GAMMA_FILE)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(SCH.dumps(g))
    return path
