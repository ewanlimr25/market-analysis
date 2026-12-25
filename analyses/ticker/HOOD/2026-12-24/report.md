```
HOOD — 2026-12-24 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 837 · hot-chain 21/21 · ADV $1,323,279,457 · ATM spread +3.7% (tier 1)
B  Earnings 2027-02-08 post session 2027-02-09 [confirmed: finnhub 2027-02-08 = screener 2027-02-09 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 56.7 (own pct 6) · rv5_21 47.9 / c2c 65.9 · spread +8.8 / -9.2 · slope —
   prior prints: 3, median realized/implied 0.44 · S-C: fails F3; F6 passes at 0.567
D  Range  1σ box to 2026-12-31 ±$4.27 (straddle 4.27, daily_contract tier 1) · 1σ 30d ±$12.46 · ATR14 4.02 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-24) · SI — / DTC 2.0 (FINRA 2026-11-30, pub 2026-12-11) · beta 2.69
          analyst: — changes last 10 sessions · Form 4: 3 buys / 8 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +16.7% · ret63 -35.8% · 52w pos 0.23 · flow pct universe 100 / self 67
G  Structures (expiry 2027-01-22)
   IB              53P+ 77P- 77C- 100C+                      —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-22 53P)
   IC              53P+ 64P- 88C- 100C+                      —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-22 53P)
   SS              77P- 77C-                                credit 9.25  max loss —  BE 67.75–86.25  P(in) 0.48  cost 27.58  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for HOOD 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for HOOD 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for HOOD 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
