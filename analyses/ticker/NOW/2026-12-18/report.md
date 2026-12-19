```
NOW — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 910 · hot-chain 21/21 · ADV $1,637,020,203 · ATM spread +3.3% (tier 1)
B  Earnings 2027-01-26 post session 2027-01-27 [confirmed: finnhub 2027-01-26 = screener 2027-01-27 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium FAIR   iv30d 48.5 (own pct 5) · rv5_21 38.9 / c2c 42.7 · spread +9.6 / +5.8 · slope —
   prior prints: 2, median realized/implied 1.27 · S-C: fails F3; F6 passes at 0.485
D  Range  1σ box to 2026-12-31 ±$5.43 (straddle 5.43, daily_contract tier 1) · 1σ 30d ±$11.05 · ATR14 4.17 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-18) · SI — / DTC 1.5 (FINRA 2026-11-30, pub 2026-12-11) · beta 0.84
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -12.3% · ret63 -42.3% · 52w pos 0.06 · flow pct universe 100 / self 94
G  Structures (expiry 2027-01-15)
   IB              60P+ 80P- 80C- 100C+                     credit 8.06  max loss 1,194.38  BE 71.94–88.06  P(in) 0.37  cost 13.33  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              60P+ 70P- 90C- 100C+                     credit 1.69  max loss 831.35  BE 68.31–91.69  P(in) 0.52  cost 7.82  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              80P- 80C-                                credit 8.51  max loss —  BE 71.49–88.51  P(in) 0.39  cost 9.49  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'NOW': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'NOW': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'NOW': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
