```
MSTR — 2026-12-11 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,511 · hot-chain 21/21 · ADV $2,630,274,151 · ATM spread +2.3% (tier 1)
B  Earnings 2027-02-03 post session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium FAIR   iv30d 99.7 (own pct 94) · rv5_21 71.0 / c2c 102.1 · spread +28.7 / -2.4 · slope —
   prior prints: 3, median realized/implied 0.59 · S-C: fails F3; F6 fails at 0.997
D  Range  1σ box to 2026-12-18 ±$7.11 (straddle 7.11, daily_contract tier 1) · 1σ 30d ±$17.19 · ATR14 7.52 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-11) · SI — / DTC 1.7 (FINRA 2026-11-13, pub 2026-11-27) · beta 2.92
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 2 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -50.8% · ret63 -56.1% · 52w pos 0.00 · flow pct universe 100 / self 83
G  Structures (expiry 2027-01-08)
   IB              25P+ 60P- 60C- 95C+                       —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-08 25P)
   IC              25P+ 45P- 75C- 95C+                       —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-08 25P)
   SS              60P- 60C-                                credit 13.46  max loss —  BE 46.54–73.46  P(in) 0.64  cost 10.54  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MSTR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MSTR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MSTR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
