```
PATH — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 214 · hot-chain 21/21 · ADV $333,598,636 · ATM spread — (tier —)
B  Earnings 2027-03-09 post session 2027-03-10 [confirmed: finnhub 2027-03-09 = screener 2027-03-10 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 44.0 (own pct 1) · rv5_21 48.6 / c2c 48.3 · spread -4.6 / -4.3 · slope —
   prior prints: 3, median realized/implied 0.55 · S-C: fails F2; F6 passes at 0.440
D  Range  1σ box to 2026-12-31 ±$0.56 (straddle 0.56, daily_contract tier 2) · 1σ 30d ±$1.17 · ATR14 0.45 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.3% (decile 0.2, IBKR 2026-12-24) · SI — / DTC 3.4 (FINRA 2026-11-30, pub 2026-12-11) · beta 1.01
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -22.5% · ret63 -25.5% · 52w pos 0.04 · flow pct universe 97 / self 91
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for PATH 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 9.275 at 2027-01-22 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for PATH 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for PATH 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
