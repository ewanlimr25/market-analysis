```
MU — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 5,141 · hot-chain 21/21 · ADV $30,871,763,539 · ATM spread +0.4% (tier 1)
B  Earnings 2027-03-16 unknown session 2027-03-16 [NOT CONFIRMED (X1 for 45d): finnhub 2027-03-16 = screener 2026-12-17 = yfinance ?] · ex-div 2026-12-28 · expiries 2026-12-28, 2026-12-30 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 58.2 (own pct 19) · rv5_21 63.9 / c2c 122.0 · spread -5.7 / -63.8 · slope —
   prior prints: 3, median realized/implied 0.58 · S-C: fails F3; F6 passes at 0.582 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-28 ±$54.53 (straddle 54.53, daily_contract tier 1) · 1σ 30d ±$134.56 · ATR14 64.90 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-18) · SI — / DTC 1.0 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.25
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +14.3% · ret63 -22.8% · 52w pos 0.56 · flow pct universe 0 / self 20
G  Structures (expiry 2027-01-15)
   IB              550P+ 810P- 810C- 1070C+                 credit 99.16  max loss 16,083.69  BE 710.84–909.16  P(in) 0.35  cost 22.05  n=0  $0  [X1]
   IC              550P+ 680P- 940C- 1070C+                 credit 18.72  max loss 11,128.20  BE 661.28–958.72  P(in) 0.51  cost 16.01  n=0  $0  [X1]
   SS              810P- 810C-                              credit 103.77  max loss —  BE 706.23–913.77  P(in) 0.37  cost 14.41  n=0  $0  [X1]
H  Ledger: sheet-1.0 exploration IB [X1] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MU': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-03-16 None, screener 2026-12-17 postmarket), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MU': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MU': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
