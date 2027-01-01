```
PATH — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 218 · hot-chain 21/21 · ADV $282,614,598 · ATM spread — (tier —)
B  Earnings 2027-03-09 post session 2027-03-10 [confirmed: finnhub 2027-03-09 = screener 2027-03-10 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium FAIR   iv30d 48.6 (own pct 6) · rv5_21 46.1 / c2c 41.8 · spread +2.5 / +6.8 · slope —
   prior prints: 3, median realized/implied 0.55 · S-C: fails F2; F6 passes at 0.486
D  Range  1σ box to 2027-01-08 ±$0.46 (straddle 0.46, daily_contract tier 1) · 1σ 30d ±$1.26 · ATR14 0.39 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-31) · SI — / DTC 1.9 (FINRA 2026-12-15, pub 2026-12-29) · beta 1.00
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -26.2% · ret63 -32.1% · 52w pos 0.02 · flow pct universe 95 / self 75
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for PATH 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 9.05 at 2027-01-29 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for PATH 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for PATH 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
