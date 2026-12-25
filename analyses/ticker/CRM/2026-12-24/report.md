```
CRM — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 672 · hot-chain 21/21 · ADV $1,752,291,550 · ATM spread — (tier —)
B  Earnings 2027-02-23 post session 2027-02-24 [confirmed: finnhub 2027-02-23 = screener 2027-02-24 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium FAIR   iv30d 35.9 (own pct 2) · rv5_21 32.6 / c2c 31.7 · spread +3.3 / +4.2 · slope —
   prior prints: 3, median realized/implied 0.47 · S-C: fails F3; F6 passes at 0.359
D  Range  1σ box to 2026-12-31 ±$5.09 (straddle 5.09, daily_contract tier 1) · 1σ 30d ±$16.12 · ATR14 6.61 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.4% (decile 0.4, IBKR 2026-12-24) · SI — / DTC 2.8 (FINRA 2026-11-30, pub 2026-12-11) · beta 0.45
          analyst: — changes last 10 sessions · Form 4: 0 buys / 8 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -18.9% · ret63 -33.1% · 52w pos 0.08 · flow pct universe 0 / self 25
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for CRM 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 156.65 at 2027-01-22 with 5+ lots on both legs), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for CRM 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for CRM 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
