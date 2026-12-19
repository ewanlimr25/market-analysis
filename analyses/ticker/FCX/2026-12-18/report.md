```
FCX — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 436 · hot-chain 21/21 · ADV $790,083,486 · ATM spread +4.1% (tier 1)
B  Earnings 2027-01-20 post session 2027-01-21 [NOT CONFIRMED (X1 for 45d): finnhub 2027-01-20 = screener 2027-01-28 = yfinance ?] · ex-div 2027-01-15 · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 43.5 (own pct 2) · rv5_21 34.3 / c2c 56.3 · spread +9.2 / -12.8 · slope —
   prior prints: 2, median realized/implied 0.32 · S-C: fails F3; F6 passes at 0.435 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-31 ±$3.13 (straddle 3.13, daily_contract tier 1) · 1σ 30d ±$6.35 · ATR14 2.30 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-18) · SI — / DTC 1.2 (FINRA 2026-11-30, pub 2026-12-11) · beta 2.07
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -1.1% · ret63 -29.5% · 52w pos 0.16 · flow pct universe 96 / self 58
G  Structures (expiry 2027-01-15)
   IB              40P+ 50P- 50C- 62.5C+                    credit 4.68  max loss 782.05  BE 45.32–54.68  P(in) 0.50  cost 11.50  n=0  $0  [X1]
   IC              40P+ 45P- 57.5C- 62.5C+                  credit 0.75  max loss 425.12  BE 44.25–58.25  P(in) 0.67  cost 7.80  n=0  $0  [X1]
   SS              50P- 50C-                                credit 4.94  max loss —  BE 45.06–54.94  P(in) 0.52  cost 7.54  n=0  $0  [X1]
H  Ledger: sheet-1.0 exploration IB [X1] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'FCX': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-01-20 amc, screener 2027-01-28 unknown), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'FCX': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'FCX': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
