```
MSTR — 2026-12-04 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,727 · hot-chain 21/21 · ADV $2,475,308,998 · ATM spread +5.7% (tier 1)
B  Earnings 2027-02-03 post session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium RICH   iv30d 126.1 (own pct 100) · rv5_21 71.1 / c2c 93.8 · spread +55.0 / +32.3 · slope —
   prior prints: 3, median realized/implied 0.59 · S-C: fails F3; F6 fails at 1.261
D  Range  1σ box to 2026-12-11 ±$10.82 (straddle 10.82, daily_contract tier 1) · 1σ 30d ±$23.32 · ATR14 8.51 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-04) · SI — / DTC 1.7 (FINRA 2026-11-13, pub 2026-11-27) · beta 2.95
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -54.8% · ret63 -54.9% · 52w pos 0.01 · flow pct universe 0 / self 45
G  Structures (expiry 2026-12-31)
   IB              40P+ 65P- 65C- 110C+                     credit 14.94  max loss 3,005.62  BE 50.06–79.94  P(in) 0.68  cost 38.45  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC                                                        —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (the strike grid is too coarse for the sigma_hold wings)
   SS              65P- 65C-                                credit 17.46  max loss —  BE 47.54–82.46  P(in) 0.75  cost 30.58  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MSTR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MSTR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MSTR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
