```
BABA — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 588 · hot-chain 21/21 · ADV $714,732,499 · ATM spread — (tier —)
B  Earnings 2027-03-17 unknown session 2027-03-18 [confirmed: finnhub 2027-03-17 = screener 2027-03-18 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium RICH   iv30d 38.2 (own pct 11) · rv5_21 20.0 / c2c 26.3 · spread +18.2 / +11.9 · slope —
   prior prints: 4, median realized/implied 0.89 · S-C: fails F3; F6 passes at 0.382
D  Range  1σ box to 2026-12-31 ±$2.90 (straddle 2.90, daily_contract tier 1) · 1σ 30d ±$9.34 · ATR14 2.43 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.4% (decile 0.4, IBKR 2026-12-24) · SI — / DTC 2.7 (FINRA 2026-11-30, pub 2026-12-11) · beta 0.95
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +0.5% · ret63 -22.3% · 52w pos 0.04 · flow pct universe 99 / self 69
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for BABA 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 85.275 at 2027-01-22 with 5+ lots on both legs), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for BABA 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for BABA 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
