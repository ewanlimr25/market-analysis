```
MU — 2026-12-31 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 4,219 · hot-chain 21/21 · ADV $27,228,975,042 · ATM spread +2.7% (tier 1)
B  Earnings 2027-03-16 unknown session 2027-03-17 [confirmed: finnhub 2027-03-16 = screener 2027-03-17 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-11 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 59.3 (own pct 30) · rv5_21 50.2 / c2c 75.6 · spread +9.1 / -16.3 · slope —
   prior prints: 4, median realized/implied 0.53 · S-C: fails F3; F6 passes at 0.593
D  Range  1σ box to 2027-01-08 ±$48.50 (straddle 48.50, daily_contract tier 1) · 1σ 30d ±$115.64 · ATR14 49.91 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-31) · SI — / DTC 1.0 (FINRA 2026-12-15, pub 2026-12-29) · beta 3.24
          analyst: — changes last 10 sessions · Form 4: 0 buys / 3 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -7.0% · ret63 -38.0% · 52w pos 0.41 · flow pct universe 0 / self 48
G  Structures (expiry 2027-01-29)
   IB              450P+ 680P- 680C- 910C+                  credit 89.06  max loss 14,094.32  BE 590.94–769.06  P(in) 0.37  cost 94.51  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              450P+ 565P- 795C- 910C+                  credit 17.20  max loss 9,780.48  BE 547.80–812.20  P(in) 0.53  cost 56.90  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              680P- 680C-                              credit 92.24  max loss —  BE 587.76–772.24  P(in) 0.38  cost 73.91  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (no stored cboe_chain partition for MU 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for MU 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for MU 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
