```
NVO — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 338 · hot-chain 21/21 · ADV $403,500,813 · ATM spread — (tier —)
B  Earnings 2027-02-01 post session 2027-02-02 [NOT CONFIRMED (X1 for 45d): finnhub 2027-02-01 = screener 2027-02-03 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium FAIR   iv30d 31.5 (own pct 21) · rv5_21 18.1 / c2c 26.0 · spread +13.4 / +5.5 · slope —
   prior prints: 3, median realized/implied 0.33 · S-C: fails F3; F6 passes at 0.315 · X1: no premium structure on this sheet
D  Range  1σ box to 2027-01-08 ±$1.27 (straddle 1.27, daily_contract tier 1) · 1σ 30d ±$3.59 · ATR14 0.89 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-31) · SI — / DTC 3.8 (FINRA 2026-12-15, pub 2026-12-29) · beta 0.78
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -2.6% · ret63 +6.1% · 52w pos 0.16 · flow pct universe 4 / self 34
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for NVO 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 39.72 at 2027-01-29 with 5+ lots on both legs), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-02-01 amc, screener 2027-02-03 unknown), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for NVO 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for NVO 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
