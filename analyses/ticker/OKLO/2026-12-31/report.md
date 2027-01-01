```
OKLO — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 458 · hot-chain 21/21 · ADV $176,772,795 · ATM spread — (tier —)
B  Earnings 2027-03-15 unknown session 2027-03-16 [confirmed: finnhub 2027-03-15 = screener 2027-03-16 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium RICH   iv30d 86.0 (own pct 61) · rv5_21 67.2 / c2c 77.7 · spread +18.8 / +8.3 · slope —
   prior prints: 4, median realized/implied 0.94 · S-C: fails F6
D  Range  1σ box to 2027-01-08 ±$1.73 (straddle 1.73, daily_contract tier 2) · 1σ 30d ±$4.74 · ATR14 1.62 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.7% (decile 0.4, IBKR 2026-12-31) · SI — / DTC 4.5 (FINRA 2026-12-15, pub 2026-12-29) · beta 3.26
          analyst: — changes last 10 sessions · Form 4: 0 buys / 7 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -16.6% · ret63 -46.8% · 52w pos 0.02 · flow pct universe 93 / self 64
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for OKLO 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 19.22 at 2027-01-29 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for OKLO 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for OKLO 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
