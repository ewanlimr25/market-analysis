```
MSFT — 2026-12-04 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 2,540 · hot-chain 21/21 · ADV $13,719,470,493 · ATM spread +5.1% (tier 1)
B  Earnings 2027-01-26 unknown session 2027-01-27 [confirmed: finnhub 2027-01-26 = screener 2027-01-27 = yfinance ?] · ex-div 2027-02-18 · expiries 2026-12-11, 2026-12-14 · FOMC 2026-12-09
C  Premium FAIR   iv30d 34.1 (own pct 76) · rv5_21 26.7 / c2c 26.7 · spread +7.4 / +7.4 · slope —
   prior prints: 3, median realized/implied 0.71 · S-C: fails F3; F6 passes at 0.341
D  Range  1σ box to 2026-12-11 ±$18.60 (straddle 18.60, daily_contract tier 1) · 1σ 30d ±$43.99 · ATR14 15.66 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-04) · SI — / DTC 2.2 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.93
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 3 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -19.0% · ret63 -9.9% · 52w pos 0.48 · flow pct universe 100 / self 61
G  Structures (expiry 2026-12-31)
   IB              370P+ 450P- 450C- 535C+                  credit 31.59  max loss 5,340.90  BE 418.41–481.59  P(in) 0.63  cost 62.76  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              370P+ 410P- 490C- 535C+                  credit 6.76  max loss 3,823.54  BE 403.24–496.76  P(in) 0.82  cost 51.30  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              450P- 450C-                              credit 32.89  max loss —  BE 417.11–482.89  P(in) 0.65  cost 50.09  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MSFT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MSFT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MSFT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
