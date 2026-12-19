```
BABA — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 737 · hot-chain 21/21 · ADV $838,567,716 · ATM spread +2.4% (tier 1)
B  Earnings 2027-03-17 unknown session 2027-03-18 [confirmed: finnhub 2027-03-17 = screener 2027-03-18 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium RICH   iv30d 38.6 (own pct 10) · rv5_21 24.4 / c2c 35.0 · spread +14.2 / +3.6 · slope —
   prior prints: 4, median realized/implied 0.89 · S-C: fails F3; F6 passes at 0.386
D  Range  1σ box to 2026-12-31 ±$4.46 (straddle 4.46, daily_contract tier 2) · 1σ 30d ±$9.25 · ATR14 2.71 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-18) · SI — / DTC 2.7 (FINRA 2026-11-30, pub 2026-12-11) · beta 0.95
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -0.9% · ret63 -27.7% · 52w pos 0.03 · flow pct universe 100 / self 96
G  Structures (expiry 2027-01-15)
   IB              65P+ 85P- 85C- 100C+                     credit 6.90  max loss 1,310.50  BE 78.10–91.90  P(in) 0.54  cost 8.38  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              65P+ 75P- 95C- 100C+                     credit 0.93  max loss 906.72  BE 74.07–95.93  P(in) 0.77  cost 6.13  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              85P- 85C-                                credit 7.33  max loss —  BE 77.67–92.33  P(in) 0.57  cost 6.12  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'BABA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'BABA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'BABA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
