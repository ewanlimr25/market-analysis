```
PYPL — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 399 · hot-chain 21/21 · ADV $473,209,663 · ATM spread — (tier —)
B  Earnings 2027-02-01 post session 2027-02-02 [confirmed: finnhub 2027-02-01 = screener 2027-02-02 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium FAIR   iv30d 29.7 (own pct 24) · rv5_21 21.0 / c2c 24.8 · spread +8.7 / +4.9 · slope —
   prior prints: 3, median realized/implied 0.56 · S-C: fails F3; F6 fails at 0.297
D  Range  1σ box to 2027-01-08 ±$1.86 (straddle 1.86, daily_contract tier 2) · 1σ 30d ±$4.64 · ATR14 1.39 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.3% (decile 0.2, IBKR 2026-12-31) · SI — / DTC 3.5 (FINRA 2026-12-15, pub 2026-12-29) · beta 0.90
          analyst: — changes last 10 sessions · Form 4: 0 buys / 3 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -8.7% · ret63 +2.7% · 52w pos 0.66 · flow pct universe 94 / self 48
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for PYPL 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 54.47 at 2027-01-29 with 5+ lots on both legs), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for PYPL 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for PYPL 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
