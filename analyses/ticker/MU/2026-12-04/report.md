```
MU — 2026-12-04 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 4,636 · hot-chain 21/21 · ADV $25,654,650,277 · ATM spread +3.0% (tier 1)
B  Earnings 2026-12-15 post session 2026-12-16 [NOT CONFIRMED (X1 for 45d): finnhub 2026-12-15 = screener 2026-12-17 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-14 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 79.3 (own pct 62) · rv5_21 67.5 / c2c 134.2 · spread +11.8 / -54.9 · slope —
   prior prints: 3, median realized/implied 0.58 · S-C: fails F3; F6 passes at 0.793 · S-A A1: F3 (measurement only; S-A closed at execution) · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-11 ±$69.44 (straddle 69.44, daily_contract tier 1) · 1σ 30d ±$165.30 · ATR14 63.19 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-04) · SI — / DTC 1.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 3.48
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -8.6% · ret63 -28.5% · 52w pos 0.49 · flow pct universe 0 / self 13
G  Structures (expiry 2026-12-31)
   IB              400P+ 725P- 725C- 1050C+                  —  max loss —  BE —  P(touch) —  cost —  n=0  $—  [X1]  (unpriced: 2026-12-31 725P)
   IC              400P+ 570P- 885C- 1050C+                  —  max loss —  BE —  P(touch) —  cost —  n=0  $—  [X1]  (unpriced: 2026-12-31 885C)
   SS              725P- 725C-                               —  max loss —  BE —  P(touch) —  cost —  n=0  $—  [X1]  (unpriced: 2026-12-31 725P)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MU': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2026-12-15 amc, screener 2026-12-17 postmarket), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MU': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MU': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
