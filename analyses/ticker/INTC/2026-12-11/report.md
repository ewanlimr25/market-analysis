```
INTC — 2026-12-11 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,149 · hot-chain 21/21 · ADV $6,197,902,041 · ATM spread +4.4% (tier 1)
B  Earnings 2027-01-20 post session 2027-01-21 [NOT CONFIRMED (X1 for 45d): finnhub 2027-01-20 = screener 2027-01-28 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium CHEAP   iv30d 71.4 (own pct 51) · rv5_21 60.4 / c2c 90.9 · spread +11.0 / -19.5 · slope —
   prior prints: 2, median realized/implied 1.58 · S-C: fails F3; F6 passes at 0.714 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-18 ±$4.92 (straddle 4.92, daily_contract tier 1) · 1σ 30d ±$11.18 · ATR14 4.39 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-11) · SI — / DTC 1.1 (FINRA 2026-11-13, pub 2026-11-27) · beta 3.14
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -12.6% · ret63 -43.8% · 52w pos 0.18 · flow pct universe 99 / self 52
G  Structures (expiry 2027-01-08)
   IB              35P+ 55P- 55C- 75C+                       —  max loss —  BE —  P(touch) —  cost —  n=0  $—  [X1]  (unpriced: 2027-01-08 35P)
   IC              35P+ 44P- 65C- 75C+                       —  max loss —  BE —  P(touch) —  cost —  n=0  $—  [X1]  (unpriced: 2027-01-08 35P)
   SS              55P- 55C-                                credit 8.63  max loss —  BE 46.37–63.63  P(in) 0.41  cost 12.31  n=0  $0  [X1]
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'INTC': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-01-20 amc, screener 2027-01-28 unknown), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'INTC': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'INTC': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
