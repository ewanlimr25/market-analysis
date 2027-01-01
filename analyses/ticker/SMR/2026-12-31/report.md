```
SMR — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 159 · hot-chain 20/21 · ADV $100,367,627 · ATM spread — (tier —)
B  Earnings 2027-02-24 post session 2027-02-25 [confirmed: finnhub 2027-02-24 = screener 2027-02-25 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium RICH   iv30d 103.2 (own pct 84) · rv5_21 82.5 / c2c 90.1 · spread +20.7 / +13.1 · slope —
   prior prints: 2, median realized/implied 0.07 · S-C: fails F2; F6 fails at 1.032
D  Range  1σ box to 2027-01-08 ±$0.37 (straddle 0.37, daily_contract tier 1) · 1σ 30d ±$0.84 · ATR14 0.32 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.5% (decile 0.4, IBKR 2026-12-31) · SI — / DTC 3.0 (FINRA 2026-12-15, pub 2026-12-29) · beta 3.28
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -25.7% · ret63 -63.3% · 52w pos 0.02 · flow pct universe 92 / self 64
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for SMR 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 2.855 at 2027-01-29 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for SMR 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for SMR 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
