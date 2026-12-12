```
MU — 2026-12-11 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 4,615 · hot-chain 21/21 · ADV $26,365,744,715 · ATM spread +4.9% (tier 1)
B  Earnings 2026-12-15 post session 2026-12-16 [NOT CONFIRMED (X1 for 45d): finnhub 2026-12-15 = screener 2026-12-17 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-21 · no FOMC in 45d
C  Premium CHEAP   iv30d 78.2 (own pct 61) · rv5_21 64.8 / c2c 118.3 · spread +13.4 / -40.1 · slope —
   prior prints: 3, median realized/implied 0.58 · S-C: fails F3; F6 passes at 0.782 · S-A A1: F3 (measurement only; S-A closed at execution) · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-18 ±$87.30 (straddle 87.30, daily_contract tier 1) · 1σ 30d ±$169.59 · ATR14 62.56 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-11) · SI — / DTC 1.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 3.41
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -6.7% · ret63 -18.1% · 52w pos 0.52 · flow pct universe 100 / self 63
G  Structures (expiry 2027-01-08)
   IB              440P+ 755P- 755C- 1080C+                  —  max loss —  BE —  P(touch) —  cost —  n=0  $—  [X1]  (unpriced: 2027-01-08 440P)
   IC              440P+ 595P- 920C- 1080C+                  —  max loss —  BE —  P(touch) —  cost —  n=0  $—  [X1]  (unpriced: 2027-01-08 440P)
   SS              755P- 755C-                              credit 133.31  max loss —  BE 621.69–888.31  P(in) 0.50  cost 264.18  n=0  $0  [X1]
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MU': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2026-12-15 amc, screener 2026-12-17 postmarket), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MU': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MU': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
