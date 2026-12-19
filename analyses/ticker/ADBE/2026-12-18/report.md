```
ADBE — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 683 · hot-chain 20/21 · ADV $1,257,288,332 · ATM spread +5.4% (tier 1)
B  Earnings ?  session 2027-03-11 [NOT CONFIRMED (X1 for 45d): finnhub ? = screener 2027-03-11 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 32.9 (own pct 1) · rv5_21 32.9 / c2c 37.0 · spread -0.0 / -4.1 · slope —
   prior prints: 3, median realized/implied 0.19 · S-C: fails F3; F6 passes at 0.329 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-31 ±$10.56 (straddle 10.56, daily_contract tier 2) · 1σ 30d ±$19.35 · ATR14 8.24 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-18) · SI — / DTC 4.4 (FINRA 2026-11-30, pub 2026-12-11) · beta 0.29
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 10 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -9.3% · ret63 -17.8% · 52w pos 0.09 · flow pct universe 99 / self 93
G  Structures (expiry 2027-01-15)
   IB              170P+ 205P- 205C- 240C+                  credit 15.02  max loss 1,997.55  BE 189.98–220.02  P(in) 0.52  cost 37.97  n=0  $0  [X1]
   IC              170P+ 185P- 225C- 240C+                  credit 2.56  max loss 1,243.53  BE 182.44–227.56  P(in) 0.72  cost 22.53  n=0  $0  [X1]
   SS              205P- 205C-                              credit 15.85  max loss —  BE 189.15–220.85  P(in) 0.55  cost 26.64  n=0  $0  [X1]
H  Ledger: sheet-1.0 exploration IB [X1] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'ADBE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-18), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-18), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'ADBE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'ADBE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
