```
INTC — 2026-12-31 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,054 · hot-chain 21/21 · ADV $4,794,344,321 · ATM spread +3.0% (tier 1)
B  Earnings 2027-01-20 post session 2027-01-21 [NOT CONFIRMED (X1 for 45d): finnhub 2027-01-20 = screener 2027-01-28 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium FAIR   iv30d 80.4 (own pct 80) · rv5_21 45.0 / c2c 64.6 · spread +35.4 / +15.8 · slope —
   prior prints: 2, median realized/implied 1.58 · S-C: fails F3; F6 fails at 0.804 · S-A A1: F3 (measurement only; S-A closed at execution) · X1: no premium structure on this sheet
D  Range  1σ box to 2027-01-08 ±$4.24 (straddle 4.24, daily_contract tier 1) · 1σ 30d ±$12.80 · ATR14 3.31 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-31) · SI — / DTC 2.1 (FINRA 2026-12-15, pub 2026-12-29) · beta 3.11
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -11.2% · ret63 -53.7% · 52w pos 0.18 · flow pct universe 1 / self 55
G  Structures (expiry 2027-01-29)
   IB              30P+ 56P- 56C- 80C+                      credit 9.45  max loss 1,654.93  BE 46.55–65.45  P(in) 0.45  cost 19.52  n=0  $0  [X1]
   IC              30P+ 43P- 68C- 80C+                      credit 1.69  max loss 1,130.89  BE 41.31–69.69  P(in) 0.64  cost 9.36  n=0  $0  [X1]
   SS              56P- 56C-                                credit 9.82  max loss —  BE 46.18–65.82  P(in) 0.46  cost 16.47  n=0  $0  [X1]
H  Ledger: sheet-1.0 exploration IB [X1] written
nulls: chain (no stored cboe_chain partition for INTC 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-01-20 amc, screener 2027-01-28 unknown), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for INTC 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for INTC 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
