"""Paths and the pre-registered parameters (DESIGN/70 §2, §3; frozen 2026-09-05).

Everything a strategy or the marking engine reads as a threshold lives here so that a
change is a diff to one file. The S-A filters F1..F8 are pre-registered and MUST NOT be
edited before the Season 3 (2026-10-01 .. 2026-11-30) read; see `SA_FROZEN_ON`.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import date

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def public_path(path: str) -> str:
    """A path as a committed output may carry it: repo-relative, forward slashes, when it lies under the
    repo; unchanged otherwise. Nothing written to `analyses/` or `data/` names the machine (findings D32)."""
    root = REPO.rstrip(os.sep) + os.sep
    return path[len(root):].replace(os.sep, "/") if path.startswith(root) else path


SCRIPTS = os.path.join(REPO, "scripts")
DATA = os.path.join(REPO, "data")
MART = os.path.join(DATA, "mart")
ANALYSES_DAILY = os.path.join(REPO, "analyses", "daily")
LEDGER_DIR = os.path.join(REPO, "ledger")            # forward ledger: committed, never re-derived
PRICES = os.path.join(DATA, "prices.parquet")
STOCKS = os.path.expanduser(os.environ.get("UW_STOCKS_DIR", "~/Documents/Stocks"))

ALL_OPTIONS_FILE = "All Options/bot-eod-report-{d}.parquet"
HOT_CHAINS_FILE = "Hot Option Chains/hot-chains-{d}.parquet"
SCREENER_FILE = "Stock Screener/stock-screener-{d}.parquet"
SCREENER_GLOB = "Stock Screener/stock-screener-*.parquet"

ET_TZ = "America/New_York"
# Session window applied to every All Options print (RESEARCH/20 §1.6: the post-close tail is
# captured inconsistently across days, so a hard cut is required; the 16:00 minute is kept
# for the closing rotation).
SESSION_START = "09:30:00"
SESSION_END_EXCL = "16:01:00"
LATE_START = "15:00:00"      # `late` window: executed_at >= 15:00 ET
HALF_DAY_LATE_START, HALF_DAY_END_EXCL = "12:00:00", "13:01:00"  # both cuts when the close is 13:00 (findings D45, O27) ..
HALF_DAYS_FROM = date(2026, 12, 24)                              # .. from here on: 2026-11-27 stays as it was filed
EARLY_END = "10:30:00"       # `early` window: executed_at <= 10:30 ET

# Integer scaling for deterministic size-weighted sums (bit-for-bit across thread counts).
PRICE_SCALE = 10_000         # option prices to 1e-4
IV_SCALE = 1_000_000         # implied vol to 1e-6

# Marking engine (DESIGN/70 §2)
TIER1_MIN_SIZE = 5           # size_<when> >= 5 -> tier 1 VWAP mark
MODEL_SPREAD_FLOOR = 0.05    # tier 3 relative spread floor
MODEL_IV_LOOKBACK = 5        # sessions to look back for a contract iv_vwap
MODEL_SPREAD_LOOKBACK = 20   # sessions of the name's late_rel_spread for the tier-3 spread
RISK_FREE_RATE = 0.04
COMMISSION_PER_CONTRACT = 0.65
CONTRACT_MULTIPLIER = 100

ISSUE_TYPES = ("Common Stock", "ADR")


@dataclass(frozen=True)
class SAParams:
    """S-A pre-registered filters and structures (DESIGN/70 §3). Do not tune."""
    price_min: float = 10.0                      # F2
    mcap_min: float = 2e9                        # F3
    mcap_max: float = 50e9                       # F3
    adv_min: float = 50e6                        # F4 (20-day dollar ADV)
    atm_band: float = 0.025                      # F5 |K/S - 1| <= 2.5%
    leg_size_min: int = 10                       # F5 size_late >= 10 on both legs
    spread_max: float = 0.10                     # F6 late_rel_spread <= 10% on both legs
    implied_min: float = 0.04                    # F7
    implied_max: float = 0.15                    # F7
    wing_mult: float = 2.0                       # IC wings at S * (1 +/- 2 * implied)
    a2_excluded_sectors: tuple[str, ...] = ("Technology", "Communication Services")


@dataclass(frozen=True)
class SizingParams:
    """DESIGN/70 §3.3 with the owner's 2026-09-05 decisions: placeholders kept, E = $100,000."""
    equity: float = 100_000.0
    ic_max_loss_frac: float = 0.005              # IC max loss <= 0.5% of equity
    ss_stress_frac: float = 0.010                # SS stress loss <= 1.0% of equity
    ss_stress_move_mult: float = 3.0             # stress = P&L at a 3x implied move
    max_open_events: int = 8
    max_per_sector: int = 3
    night_budget_frac: float = 0.40              # <= 40% of the book's risk budget on one night


SA_PARAMS = SAParams()
SIZING = SizingParams()
SA_FROZEN_ON = date(2026, 9, 5)

# Season windows on `pre` (DESIGN/70 §4.1)
SEASONS = {
    "S1": (date(2026, 4, 1), date(2026, 6, 15)),
    "S2": (date(2026, 7, 1), date(2026, 9, 4)),
    "S3": (date(2026, 10, 1), date(2026, 11, 30)),
}
PRIMARY_TESTS = 4            # 2 variants x 2 structures
DSR_TRIALS = 6               # 4 primary + 2 pre-registered exit rules (DESIGN/70 §4.1)
BH_FDR = 0.10
GO_T_MIN = 2.5
GO_MIN_EVENTS = 60
GO_WORST_TO_MEAN_WIN_MAX = 4.0


# =============================================================================================
# S-B: index vol premium with a VIX gate (DESIGN/80; frozen 2026-09-05). Do not tune before the
# 2026-12-01 read. Nothing above this line changed when S-B was added.
# =============================================================================================
LEDGER_SB_DIR = os.path.join(LEDGER_DIR, "sb")
INDEX_VOL_DIR = os.path.join(MART, "index_vol")
INDEX_VOL_FILE = os.path.join(INDEX_VOL_DIR, "index_vol.parquet")
INDEX_VOL_FALLBACK = os.path.expanduser(
    "~/Development/findings/market-analysis/artifacts/sb-backtest/index_vol_cboe_2026-09-05.parquet")
PROXY_PRICES_FALLBACK = os.path.expanduser(
    "~/Development/findings/market-analysis/artifacts/sb-backtest/spy_qqq_yahoo_2026-09-05.parquet")
CBOE_HISTORY_URL = "https://cdn.cboe.com/api/global/us_indices/daily_prices/{index}_History.csv"
CBOE_INDICES = ("VIX", "VIX3M", "VXN", "VIX9D")


@dataclass(frozen=True)
class SBParams:
    """S-B pre-registered gate, expiry, strike and structure parameters (DESIGN/80 §2-§3)."""
    target_dte_cal: int = 21                     # §3.2 expiry nearest entry + 21 calendar days
    dte_cal_min: int = 7                         # §3.2
    dte_cal_max: int = 30                        # §3.2
    short_sigma: float = 1.0                     # §3.4 short legs at S(1 -/+ m)
    wing_sigma: float = 2.0                      # §3.4 wings at S(1 -/+ 2m)
    strike_band_sigma: float = 0.25              # §3.4 nearest tier-1 strike within +/- 0.25m
    leg_size_min: int = 5                        # §3.4 tier-1 late print on every leg
    short_spread_max: float = 0.10               # §3.6 (the S-A F6 value, reused)
    median_window: int = 20                      # §2 G2: sessions t-21 .. t-2
    take_profit_frac: float = 0.50               # §8 Alt-2 only


@dataclass(frozen=True)
class SBSizing:
    """DESIGN/80 §4."""
    equity: float = 100_000.0
    max_loss_frac: float = 0.03                  # max loss <= 3% of equity per position
    max_open_per_sleeve: int = 3                 # one per week of a three-week hold


SB_PARAMS = SBParams()
SB_SIZING = SBSizing()
SB_FROZEN_ON = date(2026, 9, 5)
SB_LEDGER_OPENS = date(2026, 9, 11)              # §5.3
SB_UNDERLYINGS = ("SPY", "QQQ")
SB_VOL_INDEX = {"SPY": "vix", "QQQ": "vxn"}      # §2 G2 / §3.3 the X series per underlying
SB_STRUCTURES = ("PS", "IC")
# Windows on the entry session (§6.4)
SB_WINDOWS = {
    "P1": (date(2023, 9, 8), date(2024, 8, 30)),
    "P2": (date(2024, 9, 6), date(2025, 8, 29)),
    "P3": (date(2025, 9, 5), date(2026, 11, 6)),
}
SB_MARKED_WINDOW = (date(2026, 3, 13), date(2026, 11, 6))
# Proxy smile: median IV / index per (underlying, leg), measured 2026-09-05 (§1.3, §5.1)
SB_PROXY_IV_MULT = {
    ("SPY", "p1"): 1.07, ("SPY", "p2"): 1.35, ("SPY", "c1"): 0.65, ("SPY", "c2"): 0.74,
    ("QQQ", "p1"): 1.08, ("QQQ", "p2"): 1.34, ("QQQ", "c1"): 0.76, ("QQQ", "c2"): 0.79,
}
# Proxy cost: median late relative NBBO spread per (underlying, leg), measured 2026-09-05 (§1.3)
SB_PROXY_SPREAD = {
    ("SPY", "p1"): 0.0076, ("SPY", "p2"): 0.0132, ("SPY", "c1"): 0.0225, ("SPY", "c2"): 0.222,
    ("QQQ", "p1"): 0.0086, ("QQQ", "p2"): 0.0132, ("QQQ", "c1"): 0.0121, ("QQQ", "c2"): 0.0314,
}
SB_PROXY_STRIKE_STEP = 1.0                       # SPY and QQQ strikes on the $1 grid
# Bar (§6.7)
SB_PRIMARY_TESTS = 4                             # 2 underlyings x 2 structures
SB_DSR_TRIALS = 6                                # 4 primary + Alt-1 + Alt-2 (§8)
SB_NW_LAG = 2                                    # three-deep overlap of weekly entries
SB_GO_T_MIN = 2.0
SB_GO_MONTH_LOSS_MULT = 3.0                      # worst month >= -3 x median month
SB_SCALE_MIN_POSITIONS = 40                      # forward ledger count trigger for scaling up
SB_PBO_BLOCKS = 16


# =============================================================================================
# S-G: pre-earnings ramp, backtest-only research pre-registration (findings/market-analysis
# DESIGN/91; written 2026-09-07). Not a champion: no frozen-params test, no forward ledger, no
# `make daily` step. F1..F4, F7, F8 are reused unchanged from SA_PARAMS via sa_filters.cheap_filters;
# only F5/F6 (contract availability, spread) are re-evaluated at the entry day instead of `pre`.
# =============================================================================================
@dataclass(frozen=True)
class SGParams:
    """S-G pre-registered entry offsets and sizing risk fraction (DESIGN/91 §1-§3)."""
    entry_offsets: tuple[int, ...] = (3, 5)       # G3a (day -3), G3b (day -5); trading sessions before E
    leg_size_min: int = 10                        # F5 reused: size_late >= 10 on both legs at entry_day
    risk_frac: float = 0.010                      # n = floor(risk_frac * equity / premium_paid_per_contract)


SG_PARAMS = SGParams()
SG_EQUITY = 100_000.0
SG_PRIMARY_TESTS = 4                              # 2 entry offsets x 2 structures (LS, LG), DESIGN/91 §4
SG_DSR_TRIALS = DSR_TRIALS + SG_PRIMARY_TESTS     # S-A's 6 + S-G's 4 = 10 (DESIGN/91 §4)
SG_BH_FDR = BH_FDR                                # reuse S-A's 0.10
SG_GO_T_MIN = 2.0                                 # DESIGN/91 §4 bar
SG_PBO_BLOCKS = 16


# =============================================================================================
# Improvement process (findings/market-analysis DESIGN/100, D22; adopted 2026-09-06). The champion
# policy id bumps only when an adjudication promotes a challenger, together with the frozen test.
# =============================================================================================
SA_POLICY_ID = "sa-1.0"
SB_POLICY_ID = "sb-1.0"


# =============================================================================================
# G10: S-B challengers from the CBOE vol-index family (findings/market-analysis
# RESEARCH/47-edge-gaps.md §2; DESIGN/80 §8 idea ledger). Read-only additions: nothing above this
# line moved. `index_vol_ext` never writes into `INDEX_VOL_DIR`; it is its own mart table.
# =============================================================================================
INDEX_VOL_EXT_DIR = os.path.join(MART, "index_vol_ext")
INDEX_VOL_EXT_FILE = os.path.join(INDEX_VOL_EXT_DIR, "index_vol_ext.parquet")
INDEX_VOL_EXT_FALLBACK = os.path.expanduser(
    "~/Development/findings/market-analysis/artifacts/edge-gaps/g10/index_vol_ext_2026-09-07.parquet")
CBOE_EXT_INDICES = ("VVIX", "SKEW")              # single-value CSVs: DATE,<INDEX> (not OHLC/CLOSE)
CBOE_EXT_VALUE_COLUMN = {"VVIX": "VVIX", "SKEW": "SKEW"}
CBOE_EXT_INDEX_COLUMN = {"VVIX": "vvix", "SKEW": "skew"}


# =============================================================================================
# Watch basket (findings/market-analysis DESIGN/110-watch-basket.md; R1 2026-09-07, R2 nightly,
# C-DIV-D and C-POC-A/C-POC-A-LOSS added 2026-09-07 evening). Exploration-only, paper rows,
# `policy_id = "wb-1.0"`: nothing above this line moved, and the 20 conditions/thresholds stay in
# `engine/watch/conditions.py`, not here.
# =============================================================================================
# =============================================================================================
# S-C: single-name variance premium (DESIGN/90; pre-registered 2026-09-05, D19; RV5 note 2026-09-07,
# D23/O2). Built from 2026-09-12 (R1). The freeze test (R6, tests/test_sc_frozen_params.py) pins
# every value below when the ledger opens; nothing here is tuned on the panel. Nothing above this
# line changed when S-C was added.
# =============================================================================================
LEDGER_SC_DIR = os.path.join(LEDGER_DIR, "sc")


@dataclass(frozen=True)
class SCParams:
    """DESIGN/90 §2 filters, §3 entry / structure geometry."""
    price_min: float = 10.0                      # F2 close >= $10
    mcap_min: float = 1e9                        # F3 $1B ..
    mcap_max: float = 20e9                       # F3 .. $20B (E2 terciles; the most in-sample choice, §2)
    adv_min: float = 50e6                        # F4 20-day dollar ADV >= $50M (the C12 floor)
    iv30d_min: float = 0.30                      # F6 iv30d in [0.30, 0.80]
    iv30d_max: float = 0.80                      # F6
    dte_cal_min: int = 20                        # F7 calendar DTE in [20, 40] .. (D26 option 1, 2026-09-25; was [21, 35])
    dte_cal_max: int = 40                        # F7
    target_dte_cal: int = 28                     # F7 .. nearest t + 28, any listed expiry that printed on t (D26: Friday-type clause dropped)
    atm_band: float = 0.025                      # F8 |K/S - 1| <= 2.5%
    leg_size_min: int = 5                        # F8 size_late >= 5 on the call and the put (tier-1 minimum; D26, was 20)
    spread_max: float = 0.08                     # F9 late_rel_spread <= 8% on both ATM legs
    select_n: int = 10                           # F10 ten lowest mean ATM spread per variant
    c2_excluded_sectors: tuple[str, ...] = ("Technology",)   # C2 = C1 minus Technology (E2: no premium)
    wing_sigma: float = 2.0                      # §3 IB wings at S -/+ 2 sigma_hold
    stress_sigma: float = 3.0                    # §3 SS stress loss at a 3 sigma_hold move


@dataclass(frozen=True)
class SCSizing:
    """DESIGN/90 §4."""
    equity: float = 100_000.0
    ib_max_loss_frac: float = 0.005              # IB max loss <= 0.5% of equity
    ss_stress_frac: float = 0.010                # SS 3-sigma stress loss <= 1% of equity
    max_new_per_week: int = 10                   # per variant (= F10)
    max_open_per_variant: int = 20
    max_open_per_sector: int = 4
    book_budget_frac: float = 0.40               # S-C open risk <= 40% of the book when S-B is open


SC_PARAMS = SCParams()
SC_SIZING = SCSizing()
SC_VARIANTS = ("C1", "C2")
SC_STRUCTURES = ("SS", "IB")
SC_POLICY_ID = "sc-1.0"
SC_FROZEN_ON = date(2026, 9, 26)                 # §10 R6: every S-C value pinned by tests/test_sc_frozen_params.py
SC_LEDGER_OPENS = date(2026, 10, 2)              # §10 R6: the first entry Friday after acceptance (DECISIONS)
SC_RV_TABLE = "intraday_rv"                      # §0 note: realized vol is RV5 from this mart, quality rows only
# §6 the bar (R4). The unit is the entry week; NW lag 4 for up to five overlapping four-week holds.
SC_NW_LAG = 4
SC_DSR_TRIALS = 6                                # 4 primary pairs + the two §8 alternates
SC_GO_T_MIN = 2.0
SC_GO_MONTH_LOSS_MULT = 3.0                      # worst calendar month >= -3 x median month
SC_READ_MIN_WEEKS = 40                           # count trigger: graded forward entry-weeks per pair
SC_SCALE_MIN_WEEKS = 80                          # scale above one contract
SC_PBO_BLOCKS = 8                                # descriptive only (not a §6 criterion); ~3 weeks a block in-sample

LEDGER_WB_DIR = os.path.join(LEDGER_DIR, "wb")
LEDGER_WB_OPEN = date(2026, 9, 8)                # DESIGN/110 §7 R2; before this, nothing is written
                                                  # to ledger/wb/ unless --force-ledger



# =============================================================================================
# Name sheet, `make ticker` (findings/stock-deep-dive DESIGN/70; pre-registered 2026-09-20, D14).
# Every threshold in DESIGN/70 §2 to §6 lives here and is pinned by tests/test_name_frozen_params.py
# (R6). Changes go through the idea ledger (DESIGN/70 §11) and wait for the read after the one they
# are proposed at. Nothing above this line moved when the sheet was added; the sheet imports S-C's
# `SC_PARAMS` and S-A's `SA_PARAMS` and never edits them.
# =============================================================================================
ANALYSES_TICKER = os.path.join(REPO, "analyses", "ticker")
LEDGER_NAME_DIR = os.path.join(LEDGER_DIR, "name")
WATCH_NAMES_FILE = os.path.join(DATA, "watch_names.txt")
NAME_ISSUE_TYPES = ISSUE_TYPES + ("ETF",)         # L1: S-C F1 extended to ETFs for the sheet


@dataclass(frozen=True)
class NameParams:
    """DESIGN/70 §2 to §6. Do not tune; a guess that is written down and frozen is a pre-registration."""
    # §2 liquidity floor L1..L6
    price_min: float = 10.0                      # L2 close >= $10 (S-C F2)
    contracts_min: int = 300                     # L3 distinct contracts printed on DATE
    hot_chain_min_contracts: int = 10            # L4 hot-chain contracts per session ..
    hot_chain_min_days: int = 15                 # L4 .. on >= 15 of ..
    hot_chain_window: int = 21                   # L4 .. the trailing 21 sessions (DATE inclusive)
    adv_min: float = 50e6                        # L5 20-day dollar ADV (S-C F4)
    atm_band: float = 0.025                      # L6 |K/S - 1| <= 2.5% (S-C F8)
    atm_tier_max: int = 2                        # L6 both ATM legs mark at tier <= 2
    atm_spread_max: float = 0.08                 # L6 late_rel_spread <= 8% on both legs (S-C F9)
    atm_leg_size_min: int = 5                    # L6 the marking engine's tier-1 minimum (D26 option 1)
    # §3 premium
    iv_pct_window: int = 126                     # iv_pct_own over the name's trailing 126 sessions ..
    iv_pct_min_sessions: int = 63                # .. needs >= 63, else null
    rv_window: int = 21                          # rv5_21 / rv_c2c_21 over the trailing 21 sessions ..
    rv_min_sessions: int = 15                    # .. needs >= 15 quality sessions, else CANNOT_MEASURE
    rich_spread_rv5: float = 10.0                # RICH: spread_rv5 >= +10 vol points and ..
    rich_spread_c2c: float = 2.0                 # .. spread_c2c >= +2 and no X1
    cheap_spread_rv5: float = 2.0                # CHEAP: spread_rv5 <= +2 or ..
    cheap_spread_c2c: float = -5.0               # .. spread_c2c <= -5
    slope_min_dte_cal: int = 7                   # slope: both expiries >= 7 calendar DTE
    earnings_history_n: int = 8                  # median realized/implied ratio over the last 8 prints
    sa_window_days: int = 30                     # S-A A1 measurement line when a print is inside 30 days
    # §4 exclusions
    x1_unknown_earnings_days: int = 45           # X1: a null/disagreeing earnings date = a print tomorrow for 45 days
    x2_borrow_decile: float = 0.9                # X2: borrow fee in the top decile of the day's universe ..
    x2_available_min: float = 100_000            # .. or available_shares < 100,000 -> no short-share line
    x4_atr_mult: float = 2.0                     # X4: share stop = entry -/+ 2 x ATR(14)
    x5_short_float_min: float = 0.25             # X5: short float >= 25% -> `defined-risk preferred`
    x6_wing_sigma: float = 2.0                   # X6: IB wings at S -/+ 2 sigma_hold (S-C §3)
    x6_condor_sigma: float = 1.0                 # X6: IC short strikes at -/+ 1 sigma_hold
    # §5 structures and the cost model
    dir_target_dte_cal: int = 28                 # directional expiry: nearest listed on/after t + 28
    cost_spread_mult: float = 0.584              # effective/quoted half-spread (Muravyev-Pearson, RESEARCH/30 §12)
    commission_per_contract: float = 0.65
    share_cost_bp: float = 5.0                   # per side
    sigma_c2c_window: int = 63                   # P(inside)/P(touch) sigma = trailing 63-session close-to-close
    risk_frac: float = 0.005                     # n = floor(0.005 x E / max_loss)
    undefined_risk_frac: float = 0.010           # straddle: n = floor(0.010 x E / stress_loss_3s)
    stress_sigma: float = 3.0
    disc_target_mult: float = 2.0                # disc-1.0 share target = entry + 2 x stop distance
    # §6 reads and kill rules
    sheet_read_n: int = 40                       # sheet-1.0: >= 40 graded rows per stratum
    disc_read_n: int = 70                        # disc-1.0: >= 70 graded rows ..
    disc_read_not_before: date = date(2027, 3, 1)  # .. and no earlier than this
    context_stratum_min: int = 35                # context_read strata: NOT_DUE below 35 rows
    sheet_retire_min_sessions: int = 20          # kill rule 3: < 20 distinct sessions with a sheet by 2027-03-01


@dataclass(frozen=True)
class NameSizing:
    """D11 defaults: E is a reporting parameter; undefined-risk lines are measurement-only unless allowed."""
    equity: float = 100_000.0
    allow_undefined: bool = False


NAME_PARAMS = NameParams()
NAME_SIZING = NameSizing()
NAME_POLICY_ID = "sheet-1.0"                     # one row per sheet: champion (CAN_PRICE, no X1) or exploration
DISC_POLICY_ID = "disc-1.0"                      # one row per owner call (DIRECTION=), always exploration
SEED_POLICY_ID = "sdd-llm-1.0"                   # the 62-decision corpus, graded, seeded once (D8)
NAME_SCHEMA_VERSION = "n1.0"
NAME_FROZEN_ON = date(2026, 9, 20)
LAST_QUOTE_FROM = date(2026, 12, 24)             # a leg with no late print takes its last quote from this sheet on (D45, O25)
CONTEXT_READ_VALUES = ("none", "sheet_only", "narrate")   # D13: set by the writer from file mtimes
