```
IREN — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,019 · hot-chain 21/21 · ADV $1,121,527,708 · ATM spread +3.0% (tier 1)
B  Earnings 2027-02-03 unknown session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 104.4 (own pct 40) · rv5_21 95.8 / c2c 146.1 · spread +8.6 / -41.7 · slope —
   prior prints: 3, median realized/implied 0.71 · S-C: fails F6
D  Range  1σ box to 2026-12-31 ±$2.02 (straddle 2.02, daily_contract tier 1) · 1σ 30d ±$4.24 · ATR14 1.78 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.5% (decile 0.4, IBKR 2026-12-18) · SI — / DTC 1.4 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.91
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -7.0% · ret63 -70.0% · 52w pos 0.05 · flow pct universe 100 / self 94
G  Structures (expiry 2027-01-15)
   IB              6P+ 14P- 14C- 22C+                       credit 3.15  max loss 485.10  BE 10.85–17.15  P(in) 0.49  cost 7.38  n=1  $485
   IC              6P+ 10P- 18C- 22C+                       credit 0.61  max loss 339.44  BE 9.39–18.61  P(in) 0.68  cost 5.78  n=1  $339
   SS              14P- 14C-                                credit 3.35  max loss —  BE 10.65–17.35  P(in) 0.52  cost 4.29  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F6] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'IREN': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'IREN': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'IREN': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
