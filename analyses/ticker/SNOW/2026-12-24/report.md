```
SNOW — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 487 · hot-chain 20/21 · ADV $2,001,396,660 · ATM spread — (tier —)
B  Earnings 2027-02-23 post session 2027-02-24 [confirmed: finnhub 2027-02-23 = screener 2027-02-24 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 43.1 (own pct 2) · rv5_21 48.3 / c2c 51.5 · spread -5.2 / -8.4 · slope —
   prior prints: 3, median realized/implied 1.44 · S-C: fails F3; F6 passes at 0.431
D  Range  1σ box to 2026-12-31 ±$12.37 (straddle 12.37, daily_contract tier 1) · 1σ 30d ±$36.90 · ATR14 14.38 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-24) · SI — / DTC 3.6 (FINRA 2026-11-30, pub 2026-12-11) · beta 1.37
          analyst: — changes last 10 sessions · Form 4: 0 buys / 56 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +10.1% · ret63 -11.2% · 52w pos 0.68 · flow pct universe 99 / self 67
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for SNOW 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 298.61 at 2027-01-22 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for SNOW 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for SNOW 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
