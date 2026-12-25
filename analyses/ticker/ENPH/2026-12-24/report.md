```
ENPH — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L3)   contracts 258 · hot-chain 16/21 · ADV $89,824,452 · ATM spread — (tier —)
B  Earnings 2027-02-01 post session 2027-02-02 [confirmed: finnhub 2027-02-01 = screener 2027-02-02 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium FAIR   iv30d 57.6 (own pct 6) · rv5_21 50.9 / c2c 42.8 · spread +6.7 / +14.8 · slope —
   prior prints: 3, median realized/implied 0.73 · S-C: fails F8; F6 passes at 0.576
D  Range  1σ box to 2026-12-31 ±$1.09 (straddle 1.09, daily_contract tier 1) · 1σ 30d ±$3.59 · ATR14 1.23 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-24) · SI — / DTC 4.6 (FINRA 2026-11-30, pub 2026-12-11) · beta 2.24
          analyst: — changes last 10 sessions · Form 4: 0 buys / 2 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +6.8% · ret63 -32.8% · 52w pos 0.05 · flow pct universe 89 / self 50
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for ENPH 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 21.765 at 2027-01-22 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for ENPH 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for ENPH 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
