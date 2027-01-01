```
FCX — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 660 · hot-chain 21/21 · ADV $694,018,881 · ATM spread — (tier —)
B  Earnings 2027-01-20 post session 2027-01-21 [NOT CONFIRMED (X1 for 45d): finnhub 2027-01-20 = screener 2027-01-28 = yfinance ?] · ex-div 2027-01-15 · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 45.0 (own pct 12) · rv5_21 27.7 / c2c 53.2 · spread +17.3 / -8.2 · slope —
   prior prints: 2, median realized/implied 0.32 · S-C: fails F3; F6 passes at 0.450 · S-A A1: F3 (measurement only; S-A closed at execution) · X1: no premium structure on this sheet
D  Range  1σ box to 2027-01-08 ±$2.89 (straddle 2.89, daily_contract tier 1) · 1σ 30d ±$7.26 · ATR14 2.24 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-31) · SI — / DTC 1.8 (FINRA 2026-12-15, pub 2026-12-29) · beta 2.00
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +7.4% · ret63 -18.7% · 52w pos 0.31 · flow pct universe 98 / self 69
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for FCX 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 56.28 at 2027-01-29 with 5+ lots on both legs), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-01-20 amc, screener 2027-01-28 unknown), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for FCX 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for FCX 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
