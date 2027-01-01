```
SMH — 2026-12-31 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,732 · hot-chain 21/21 · ADV $3,808,813,235 · ATM spread +6.8% (tier 1)
B  Earnings ?  session ? [NOT CONFIRMED (X1 for 45d): finnhub ? = screener ? = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-11 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 44.4 (own pct 56) · rv5_21 32.3 / c2c 55.2 · spread +12.1 / -10.8 · slope —
   prior prints: 0, median realized/implied — · S-C: fails F1; F6 passes at 0.444
D  Range  1σ box to 2027-01-08 ±$22.47 (straddle 22.47, daily_contract tier 1) · 1σ 30d ±$54.89 · ATR14 19.41 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.7% (decile 0.4, IBKR 2026-12-31) · SI — / DTC 1.8 (FINRA 2026-12-15, pub 2026-12-29) · beta 2.51
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -7.7% · ret63 -30.2% · 52w pos 0.23 · flow pct universe 100 / self 98
G  Structures (expiry 2027-01-29)
   IB              330P+ 430P- 430C- 540C+                  credit 40.38  max loss 6,961.65  BE 389.62–470.38  P(in) 0.38  cost 99.15  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              330P+ 375P- 485C- 540C+                  credit 7.45  max loss 4,755.00  BE 367.55–492.45  P(in) 0.57  cost 68.01  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              430P- 430C-                              credit 42.46  max loss —  BE 387.54–472.46  P(in) 0.40  cost 86.46  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F1] written
nulls: earnings_events (no earnings_events rows for SMH), earnings_history (no earnings_history rows for SMH), chain (no stored cboe_chain partition for SMH 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-31), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-31), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for SMH 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for SMH 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
