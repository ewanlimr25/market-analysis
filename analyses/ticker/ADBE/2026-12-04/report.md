```
ADBE — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 704 · hot-chain 20/21 · ADV $871,957,835 · ATM spread — (tier —)
B  Earnings 2026-12-08 post session 2026-12-09 [NOT CONFIRMED (X1 for 45d): finnhub 2026-12-08 = screener 2026-12-09 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium FAIR   iv30d 57.7 (own pct 98) · rv5_21 30.4 / c2c 33.3 · spread +27.3 / +24.4 · slope —
   prior prints: 2, median realized/implied 0.53 · S-C: fails F3; F6 passes at 0.577 · S-A A1: F3 (measurement only; S-A closed at execution) · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-11 ±$22.28 (straddle 22.28, daily_contract tier 1) · 1σ 30d ±$36.16 · ATR14 8.26 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-04) · SI — / DTC 5.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.22
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -12.0% · ret63 -18.0% · 52w pos 0.17 · flow pct universe 5 / self 44
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'ADBE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 218.57 at 2026-12-31 with 5+ lots on both legs), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2026-12-08 amc, screener 2026-12-09 postmarket), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'ADBE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'ADBE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
