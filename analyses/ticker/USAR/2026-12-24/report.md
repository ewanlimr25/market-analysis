```
USAR — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 320 · hot-chain 21/21 · ADV $200,810,089 · ATM spread +8.6% (tier 1)
B  Earnings ?  session 2027-03-29 [NOT CONFIRMED (X1 for 45d): finnhub ? = screener 2027-03-29 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 93.6 (own pct 54) · rv5_21 109.7 / c2c 123.5 · spread -16.1 / -29.9 · slope —
   prior prints: 5, median realized/implied 1.12 · S-C: fails F2; F6 fails at 0.936 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-31 ±$0.77 (straddle 0.77, daily_contract tier 1) · 1σ 30d ±$1.64 · ATR14 0.78 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +5.5% (decile 0.7, IBKR 2026-12-24) · SI — / DTC 3.7 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.49
          analyst: — changes last 10 sessions · Form 4: 2 buys / 1 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -8.8% · ret63 -59.8% · 52w pos 0.06 · flow pct universe 6 / self 40
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for USAR 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-24), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-24), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for USAR 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for USAR 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
