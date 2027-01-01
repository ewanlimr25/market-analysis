```
NOW — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 773 · hot-chain 21/21 · ADV $1,511,125,647 · ATM spread — (tier —)
B  Earnings 2027-01-26 post session 2027-01-27 [confirmed: finnhub 2027-01-26 = screener 2027-01-27 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium FAIR   iv30d 67.9 (own pct 89) · rv5_21 32.7 / c2c 40.3 · spread +35.2 / +27.6 · slope —
   prior prints: 2, median realized/implied 1.27 · S-C: fails F3; F6 passes at 0.679 · S-A A1: F3 (measurement only; S-A closed at execution) · X1: no premium structure on this sheet
D  Range  1σ box to 2027-01-08 ±$4.22 (straddle 4.22, daily_contract tier 2) · 1σ 30d ±$15.89 · ATR14 3.20 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-31) · SI — / DTC 1.2 (FINRA 2026-12-15, pub 2026-12-29) · beta 0.83
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -9.9% · ret63 -40.7% · 52w pos 0.09 · flow pct universe 2 / self 36
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for NOW 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 81.635 at 2027-01-29 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for NOW 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for NOW 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
