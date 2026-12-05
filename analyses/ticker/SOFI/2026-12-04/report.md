```
SOFI — 2026-12-04 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 647 · hot-chain 21/21 · ADV $673,834,573 · ATM spread +4.6% (tier 1)
B  Earnings 2027-01-28 post session 2027-01-29 [confirmed: finnhub 2027-01-28 = screener 2027-01-29 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium FAIR   iv30d 55.0 (own pct 57) · rv5_21 47.3 / c2c 53.2 · spread +7.7 / +1.8 · slope —
   prior prints: 3, median realized/implied 1.16 · S-C: passes F1..F9
D  Range  1σ box to 2026-12-11 ±$0.87 (straddle 0.87, daily_contract tier 1) · 1σ 30d ±$2.04 · ATR14 0.73 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-04) · SI — / DTC 4.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 2.11
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 1 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -25.5% · ret63 -29.0% · 52w pos 0.06 · flow pct universe 1 / self 26
G  Structures (expiry 2026-12-31)
   IB              10P+ 13P- 13C- 17C+                      credit 1.43  max loss 257.07  BE 11.57–14.43  P(in) 0.56  cost 7.04  n=1  $257
   IC              10P+ 11P- 15C- 17C+                      credit 0.18  max loss 181.87  BE 10.82–15.18  P(in) 0.76  cost 5.54  n=2  $364
   SS              13P- 13C-                                credit 1.55  max loss —  BE 11.45–14.55  P(in) 0.59  cost 3.34  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 champion IB [PASS] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'SOFI': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SOFI': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SOFI': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
