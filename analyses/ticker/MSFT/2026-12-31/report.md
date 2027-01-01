```
MSFT — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 1,827 · hot-chain 21/21 · ADV $10,887,837,684 · ATM spread — (tier —)
B  Earnings 2027-01-26 unknown session 2027-01-27 [confirmed: finnhub 2027-01-26 = screener 2027-01-27 = yfinance ?] · ex-div 2027-02-18 · expiries 2027-01-08, 2027-01-11 · FOMC 2027-01-27
C  Premium FAIR   iv30d 42.2 (own pct 86) · rv5_21 19.6 / c2c 35.5 · spread +22.6 / +6.7 · slope —
   prior prints: 3, median realized/implied 0.71 · S-C: fails F3; F6 passes at 0.422 · S-A A1: F3 (measurement only; S-A closed at execution) · X1: no premium structure on this sheet
D  Range  1σ box to 2027-01-08 ±$16.37 (straddle 16.37, daily_contract tier 1) · 1σ 30d ±$55.29 · ATR14 12.09 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.4% (decile 0.4, IBKR 2026-12-31) · SI — / DTC 2.8 (FINRA 2026-12-15, pub 2026-12-29) · beta 0.97
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -3.8% · ret63 -10.8% · 52w pos 0.51 · flow pct universe 100 / self 53
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for MSFT 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 456.99 at 2027-01-29 with 5+ lots on both legs), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for MSFT 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for MSFT 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
