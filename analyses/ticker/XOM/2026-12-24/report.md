```
XOM — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 331 · hot-chain 21/21 · ADV $2,205,355,066 · ATM spread — (tier —)
B  Earnings 2027-01-28 unknown session 2027-01-29 [confirmed: finnhub 2027-01-28 = screener 2027-01-29 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium FAIR   iv30d 23.0 (own pct 1) · rv5_21 15.7 / c2c 27.5 · spread +7.3 / -4.5 · slope —
   prior prints: 3, median realized/implied 0.46 · S-C: fails F3; F6 fails at 0.230
D  Range  1σ box to 2026-12-31 ±$3.34 (straddle 3.34, daily_contract tier 1) · 1σ 30d ±$10.56 · ATR14 3.34 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-24) · SI — / DTC 2.7 (FINRA 2026-11-30, pub 2026-12-11) · beta -0.36
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +1.2% · ret63 -0.3% · 52w pos 0.60 · flow pct universe 99 / self 64
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for XOM 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 160.1899 at 2027-01-22 with 5+ lots on both legs), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for XOM 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for XOM 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
