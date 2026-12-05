```
NVDA — 2026-12-04 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 3,326 · hot-chain 21/21 · ADV $59,834,879,824 · ATM spread +1.2% (tier 1)
B  Earnings 2027-02-23 post session 2027-02-24 [confirmed: finnhub 2027-02-23 = screener 2027-02-24 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-14 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 60.7 (own pct 94) · rv5_21 53.9 / c2c 123.7 · spread +6.8 / -63.0 · slope —
   prior prints: 3, median realized/implied 0.35 · S-C: fails F3; F6 passes at 0.607
D  Range  1σ box to 2026-12-11 ±$12.05 (straddle 12.05, daily_contract tier 1) · 1σ 30d ±$24.12 · ATR14 11.56 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-04) · SI — / DTC 1.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 2.39
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 12 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -30.6% · ret63 -39.7% · 52w pos 0.12 · flow pct universe 0 / self 17
G  Structures (expiry 2026-12-31)
   IB              95P+ 140P- 140C- 185C+                   credit 17.81  max loss 2,718.67  BE 122.19–157.81  P(in) 0.46  cost 11.86  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              95P+ 115P- 160C- 185C+                   credit 3.56  max loss 2,144.34  BE 111.44–163.56  P(in) 0.64  cost 8.67  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              140P- 140C-                              credit 19.01  max loss —  BE 120.99–159.01  P(in) 0.48  cost 7.98  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'NVDA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'NVDA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'NVDA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
