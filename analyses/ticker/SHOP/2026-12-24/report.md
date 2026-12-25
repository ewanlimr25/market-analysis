```
SHOP — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 589 · hot-chain 21/21 · ADV $2,819,401,451 · ATM spread — (tier —)
B  Earnings 2027-02-09 post session 2027-02-10 [confirmed: finnhub 2027-02-09 = screener 2027-02-10 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 44.6 (own pct 13) · rv5_21 46.9 / c2c 49.3 · spread -2.3 / -4.7 · slope —
   prior prints: 3, median realized/implied 1.47 · S-C: fails F3; F6 passes at 0.446
D  Range  1σ box to 2026-12-31 ±$7.83 (straddle 7.83, daily_contract tier 1) · 1σ 30d ±$23.02 · ATR14 8.45 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-24) · SI — / DTC 2.2 (FINRA 2026-11-30, pub 2026-12-11) · beta 1.54
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +36.0% · ret63 +26.5% · 52w pos 0.95 · flow pct universe 99 / self 63
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for SHOP 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 180.07 at 2027-01-22 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for SHOP 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for SHOP 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
