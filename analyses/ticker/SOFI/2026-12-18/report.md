```
SOFI — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 616 · hot-chain 21/21 · ADV $721,025,695 · ATM spread +2.9% (tier 1)
B  Earnings 2027-01-28 post session 2027-01-29 [confirmed: finnhub 2027-01-28 = screener 2027-01-29 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 48.6 (own pct 29) · rv5_21 44.1 / c2c 54.5 · spread +4.5 / -5.9 · slope —
   prior prints: 3, median realized/implied 1.16 · S-C: passes F1..F9
D  Range  1σ box to 2026-12-31 ±$0.88 (straddle 0.88, daily_contract tier 1) · 1σ 30d ±$1.83 · ATR14 0.67 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-18) · SI — / DTC 4.1 (FINRA 2026-11-30, pub 2026-12-11) · beta 2.07
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 1 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -6.9% · ret63 -22.6% · 52w pos 0.08 · flow pct universe 98 / self 79
G  Structures (expiry 2027-01-15)
   IB              10P+ 13P- 13C- 17C+                      credit 1.36  max loss 264.24  BE 11.64–14.36  P(in) 0.50  cost 4.45  n=1  $264
   IC              10P+ 11P- 15C- 17C+                      credit 0.19  max loss 181.17  BE 10.81–15.19  P(in) 0.73  cost 3.79  n=2  $362
   SS              13P- 13C-                                credit 1.43  max loss —  BE 11.57–14.43  P(in) 0.53  cost 2.53  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 champion IB [PASS] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'SOFI': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SOFI': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SOFI': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
