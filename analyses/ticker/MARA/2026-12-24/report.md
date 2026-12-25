```
MARA — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 324 · hot-chain 21/21 · ADV $179,761,737 · ATM spread — (tier —)
B  Earnings 2027-02-24 pre session 2027-02-24 [NOT CONFIRMED (X1 for 45d): finnhub 2027-02-24 = screener 2027-02-25 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 93.0 (own pct 44) · rv5_21 85.4 / c2c 111.9 · spread +7.6 / -18.9 · slope —
   prior prints: 4, median realized/implied 0.52 · S-C: fails F2; F6 fails at 0.930 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-31 ±$0.47 (straddle 0.47, daily_contract tier 1) · 1σ 30d ±$1.31 · ATR14 0.53 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.5% (decile 0.4, IBKR 2026-12-24) · SI — / DTC 3.2 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.24
          analyst: — changes last 10 sessions · Form 4: 0 buys / 1 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -9.4% · ret63 -61.0% · 52w pos 0.07 · flow pct universe 1 / self 25
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for MARA 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 4.9 at 2027-01-22 with 5+ lots on both legs), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-02-24 bmo, screener 2027-02-25 unknown), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for MARA 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for MARA 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
