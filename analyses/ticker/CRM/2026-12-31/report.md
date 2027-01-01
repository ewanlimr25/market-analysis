```
CRM — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 742 · hot-chain 21/21 · ADV $1,598,583,640 · ATM spread — (tier —)
B  Earnings 2027-02-23 post session 2027-02-24 [confirmed: finnhub 2027-02-23 = screener 2027-02-24 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium FAIR   iv30d 39.7 (own pct 27) · rv5_21 30.5 / c2c 29.3 · spread +9.2 / +10.4 · slope —
   prior prints: 3, median realized/implied 0.47 · S-C: fails F3; F6 passes at 0.397
D  Range  1σ box to 2027-01-08 ±$6.78 (straddle 6.78, daily_contract tier 1) · 1σ 30d ±$17.37 · ATR14 5.88 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.3% (decile 0.2, IBKR 2026-12-31) · SI — / DTC 1.9 (FINRA 2026-12-15, pub 2026-12-29) · beta 0.46
          analyst: — changes last 10 sessions · Form 4: 0 buys / 8 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -21.6% · ret63 -35.6% · 52w pos 0.05 · flow pct universe 0 / self 9
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for CRM 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 152.59 at 2027-01-29 with 5+ lots on both legs), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for CRM 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for CRM 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
