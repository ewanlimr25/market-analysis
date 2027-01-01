```
ADBE — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 625 · hot-chain 21/21 · ADV $1,174,000,469 · ATM spread — (tier —)
B  Earnings ?  session 2027-03-11 [NOT CONFIRMED (X1 for 45d): finnhub ? = screener 2027-03-11 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium FAIR   iv30d 37.7 (own pct 9) · rv5_21 28.1 / c2c 31.5 · spread +9.6 / +6.2 · slope —
   prior prints: 3, median realized/implied 0.19 · S-C: fails F3; F6 passes at 0.377 · X1: no premium structure on this sheet
D  Range  1σ box to 2027-01-08 ±$8.45 (straddle 8.45, daily_contract tier 1) · 1σ 30d ±$21.86 · ATR14 6.54 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-31) · SI — / DTC 3.0 (FINRA 2026-12-15, pub 2026-12-29) · beta 0.30
          analyst: — changes last 10 sessions · Form 4: 0 buys / 10 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -9.4% · ret63 -16.2% · 52w pos 0.07 · flow pct universe 100 / self 90
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for ADBE 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-31), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 202.239 at 2027-01-29 with 5+ lots on both legs), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-31), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for ADBE 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for ADBE 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
