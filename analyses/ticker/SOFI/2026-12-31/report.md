```
SOFI — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 605 · hot-chain 21/21 · ADV $692,684,398 · ATM spread — (tier —)
B  Earnings 2027-01-28 post session 2027-01-29 [confirmed: finnhub 2027-01-28 = screener 2027-01-29 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium FAIR   iv30d 59.0 (own pct 83) · rv5_21 35.7 / c2c 41.0 · spread +23.3 / +18.0 · slope —
   prior prints: 3, median realized/implied 1.16 · S-C: fails F5; F6 passes at 0.590 · S-A A1: passes (measurement only; S-A closed at execution) · X1: no premium structure on this sheet
D  Range  1σ box to 2027-01-08 ±$0.68 (straddle 0.68, daily_contract tier 1) · 1σ 30d ±$2.14 · ATR14 0.53 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.3% (decile 0.2, IBKR 2026-12-31) · SI — / DTC 3.2 (FINRA 2026-12-15, pub 2026-12-29) · beta 2.04
          analyst: — changes last 10 sessions · Form 4: 0 buys / 1 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -8.7% · ret63 -20.1% · 52w pos 0.05 · flow pct universe 2 / self 37
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for SOFI 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 12.645 at 2027-01-29 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for SOFI 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for SOFI 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
