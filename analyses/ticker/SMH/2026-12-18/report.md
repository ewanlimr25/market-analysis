```
SMH — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 2,124 · hot-chain 21/21 · ADV $4,975,276,193 · ATM spread +1.5% (tier 1)
B  Earnings ?  session ? [NOT CONFIRMED (X1 for 45d): finnhub ? = screener ? = yfinance ?] · ex-div — · expiries 2026-12-28, 2026-12-30 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 41.3 (own pct 46) · rv5_21 42.5 / c2c 87.8 · spread -1.2 / -46.5 · slope —
   prior prints: 0, median realized/implied — · S-C: fails F1; F6 passes at 0.413
D  Range  1σ box to 2026-12-28 ±$22.41 (straddle 22.41, daily_contract tier 2) · 1σ 30d ±$55.69 · ATR14 24.11 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.8% (decile 0.4, IBKR 2026-12-18) · SI — / DTC 1.2 (FINRA 2026-11-30, pub 2026-12-11) · beta 2.52
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +2.4% · ret63 -21.0% · 52w pos 0.38 · flow pct universe 100 / self 98
G  Structures (expiry 2027-01-15)
   IB              365P+ 470P- 470C- 580C+                  credit 40.76  max loss 6,923.93  BE 429.24–510.76  P(in) 0.37  cost 38.16  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              365P+ 415P- 525C- 580C+                  credit 7.40  max loss 4,759.54  BE 407.60–532.40  P(in) 0.54  cost 49.27  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              470P- 470C-                              credit 42.72  max loss —  BE 427.28–512.72  P(in) 0.38  cost 19.63  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F1] written
nulls: earnings_events (no earnings_events rows for SMH), earnings_history (no earnings_history rows for SMH), chain (cboe fetch failed: cboe_chain fetch failed for 'SMH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-18), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-18), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SMH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SMH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
