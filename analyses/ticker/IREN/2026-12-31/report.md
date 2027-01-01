```
IREN — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 959 · hot-chain 21/21 · ADV $948,181,038 · ATM spread — (tier —)
B  Earnings 2027-02-03 unknown session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium RICH   iv30d 108.6 (own pct 48) · rv5_21 79.9 / c2c 100.0 · spread +28.7 / +8.6 · slope —
   prior prints: 3, median realized/implied 0.71 · S-C: fails F6
D  Range  1σ box to 2027-01-08 ±$1.50 (straddle 1.50, daily_contract tier 1) · 1σ 30d ±$3.94 · ATR14 1.55 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.5% (decile 0.4, IBKR 2026-12-31) · SI — / DTC 1.9 (FINRA 2026-12-15, pub 2026-12-29) · beta 3.90
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -20.0% · ret63 -68.9% · 52w pos 0.03 · flow pct universe 1 / self 52
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for IREN 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 12.66 at 2027-01-29 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for IREN 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for IREN 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
