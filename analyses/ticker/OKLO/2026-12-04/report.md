```
OKLO — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 456 · hot-chain 21/21 · ADV $220,129,390 · ATM spread +10.0% (tier 1)
B  Earnings 2027-03-15 unknown session 2027-03-16 [confirmed: finnhub 2027-03-15 = screener 2027-03-16 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 87.9 (own pct 59) · rv5_21 82.6 / c2c 126.3 · spread +5.3 / -38.4 · slope —
   prior prints: 4, median realized/implied 0.94 · S-C: fails F6
D  Range  1σ box to 2026-12-11 ±$2.07 (straddle 2.07, daily_contract tier 1) · 1σ 30d ±$4.98 · ATR14 2.04 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.6% (decile 0.4, IBKR 2026-12-04) · SI — / DTC 3.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 3.47
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 23 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -10.7% · ret63 -52.1% · 52w pos 0.03 · flow pct universe 10 / self 64
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'OKLO': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'OKLO': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'OKLO': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
