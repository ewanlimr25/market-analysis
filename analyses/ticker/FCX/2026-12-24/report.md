```
FCX — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 339 · hot-chain 21/21 · ADV $665,735,805 · ATM spread — (tier —)
B  Earnings 2027-01-20 post session 2027-01-21 [NOT CONFIRMED (X1 for 45d): finnhub 2027-01-20 = screener 2027-01-28 = yfinance ?] · ex-div 2027-01-15 · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium FAIR   iv30d 41.7 (own pct 1) · rv5_21 29.4 / c2c 39.0 · spread +12.3 / +2.7 · slope —
   prior prints: 2, median realized/implied 0.32 · S-C: fails F3; F6 passes at 0.417 · S-A A1: F3 (measurement only; S-A closed at execution) · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-31 ±$1.91 (straddle 1.91, daily_contract tier 1) · 1σ 30d ±$6.12 · ATR14 2.01 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-24) · SI — / DTC 1.2 (FINRA 2026-11-30, pub 2026-12-11) · beta 2.06
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +7.2% · ret63 -29.2% · 52w pos 0.17 · flow pct universe 2 / self 34
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for FCX 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 51.19 at 2027-01-22 with 5+ lots on both legs), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-01-20 amc, screener 2027-01-28 unknown), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for FCX 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for FCX 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
