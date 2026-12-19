```
XOM — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 436 · hot-chain 21/21 · ADV $2,409,116,388 · ATM spread +3.4% (tier 1)
B  Earnings 2027-01-28 unknown session 2027-01-29 [confirmed: finnhub 2027-01-28 = screener 2027-01-29 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium FAIR   iv30d 24.6 (own pct 1) · rv5_21 17.3 / c2c 27.6 · spread +7.3 / -3.0 · slope —
   prior prints: 3, median realized/implied 0.46 · S-C: fails F3; F6 fails at 0.246
D  Range  1σ box to ? ±$— (straddle —, —) · 1σ 30d ±$10.88 · ATR14 3.70 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-18) · SI — / DTC 2.7 (FINRA 2026-11-30, pub 2026-12-11) · beta -0.37
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -3.9% · ret63 -2.5% · 52w pos 0.53 · flow pct universe 98 / self 72
G  Structures (expiry 2027-01-15)
   IB              135P+ 155P- 155C- 175C+                  credit 7.89  max loss 1,211.04  BE 147.11–162.89  P(in) 0.49  cost 13.82  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              135P+ 145P- 165C- 175C+                  credit 1.66  max loss 833.99  BE 143.34–166.66  P(in) 0.67  cost 8.17  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              155P- 155C-                              credit 8.35  max loss —  BE 146.65–163.35  P(in) 0.52  cost 9.84  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'XOM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no live chain to read ATM IV from), range.straddle_front (no ATM call/put pair at 2026-12-31 carries a quote or a tier <= 2 print (the stored chain is absent )), range.box_1s_front (no front straddle to measure), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'XOM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'XOM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
