```
NBIS — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 1,124 · hot-chain 21/21 · ADV $2,089,154,917 · ATM spread — (tier —)
B  Earnings 2027-02-10 unknown session 2027-02-11 [confirmed: finnhub 2027-02-10 = screener 2027-02-11 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 83.7 (own pct 25) · rv5_21 78.8 / c2c 108.3 · spread +4.9 / -24.6 · slope —
   prior prints: 3, median realized/implied 1.65 · S-C: fails F3; F6 fails at 0.837
D  Range  1σ box to 2026-12-31 ±$7.48 (straddle 7.48, daily_contract tier 1) · 1σ 30d ±$22.82 · ATR14 10.04 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.6% (decile 0.4, IBKR 2026-12-24) · SI — / DTC 1.7 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.96
          analyst: — changes last 10 sessions · Form 4: 0 buys / 2 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +9.0% · ret63 -59.9% · 52w pos 0.10 · flow pct universe 0 / self 36
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for NBIS 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 95.11 at 2027-01-22 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for NBIS 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for NBIS 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
