```
RDDT — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 699 · hot-chain 20/21 · ADV $471,440,110 · ATM spread — (tier —)
B  Earnings 2027-02-03 post session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium RICH   iv30d 59.8 (own pct 40) · rv5_21 43.9 / c2c 40.2 · spread +15.9 / +19.6 · slope —
   prior prints: 3, median realized/implied 1.84 · S-C: fails F8; F6 passes at 0.598
D  Range  1σ box to 2027-01-08 ±$6.86 (straddle 6.86, daily_contract tier 2) · 1σ 30d ±$17.98 · ATR14 5.03 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.3% (decile 0.2, IBKR 2026-12-31) · SI — / DTC 6.7 (FINRA 2026-12-15, pub 2026-12-29) · beta 1.87
          analyst: — changes last 10 sessions · Form 4: 0 buys / 13 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +6.1% · ret63 -29.9% · 52w pos 0.11 · flow pct universe 1 / self 17
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for RDDT 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 104.9 at 2027-01-29 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for RDDT 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for RDDT 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
