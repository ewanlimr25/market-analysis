```
NOW — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 754 · hot-chain 21/21 · ADV $1,569,519,145 · ATM spread — (tier —)
B  Earnings 2027-01-26 post session 2027-01-27 [confirmed: finnhub 2027-01-26 = screener 2027-01-27 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium RICH   iv30d 48.3 (own pct 6) · rv5_21 35.3 / c2c 40.3 · spread +13.0 / +8.0 · slope —
   prior prints: 2, median realized/implied 1.27 · S-C: fails F3; F6 passes at 0.483
D  Range  1σ box to 2026-12-31 ±$3.20 (straddle 3.20, daily_contract tier 1) · 1σ 30d ±$11.11 · ATR14 3.63 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-24) · SI — / DTC 1.5 (FINRA 2026-11-30, pub 2026-12-11) · beta 0.85
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -12.5% · ret63 -40.8% · 52w pos 0.07 · flow pct universe 98 / self 52
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for NOW 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 80.21 at 2027-01-22 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for NOW 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for NOW 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
