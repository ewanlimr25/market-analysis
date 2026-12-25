```
OKLO — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 405 · hot-chain 21/21 · ADV $173,973,208 · ATM spread — (tier —)
B  Earnings 2027-03-15 unknown session 2027-03-16 [confirmed: finnhub 2027-03-15 = screener 2027-03-16 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 75.3 (own pct 25) · rv5_21 72.3 / c2c 84.8 · spread +3.0 / -9.5 · slope —
   prior prints: 4, median realized/implied 0.94 · S-C: fails F8; F6 passes at 0.753
D  Range  1σ box to 2026-12-31 ±$1.56 (straddle 1.56, daily_contract tier 1) · 1σ 30d ±$4.47 · ATR14 1.73 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.9% (decile 0.5, IBKR 2026-12-24) · SI — / DTC 4.3 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.29
          analyst: — changes last 10 sessions · Form 4: 0 buys / 21 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +7.9% · ret63 -45.5% · 52w pos 0.03 · flow pct universe 97 / self 72
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for OKLO 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 20.725 at 2027-01-22 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for OKLO 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for OKLO 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
