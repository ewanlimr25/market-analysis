```
BE — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 978 · hot-chain 21/21 · ADV $2,024,191,319 · ATM spread — (tier —)
B  Earnings 2027-02-03 post session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium RICH   iv30d 79.4 (own pct 22) · rv5_21 56.6 / c2c 69.4 · spread +22.8 / +10.0 · slope —
   prior prints: 3, median realized/implied 0.65 · S-C: fails F3; F6 passes at 0.794
D  Range  1σ box to 2027-01-08 ±$18.04 (straddle 18.04, daily_contract tier 1) · 1σ 30d ±$46.80 · ATR14 14.71 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-31) · SI — / DTC 1.6 (FINRA 2026-12-15, pub 2026-12-29) · beta 3.91
          analyst: — changes last 10 sessions · Form 4: 0 buys / 4 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -9.5% · ret63 -26.0% · 52w pos 0.45 · flow pct universe 1 / self 31
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for BE 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 205.6 at 2027-01-29 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for BE 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for BE 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
