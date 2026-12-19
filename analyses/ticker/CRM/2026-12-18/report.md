```
CRM — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 771 · hot-chain 21/21 · ADV $1,813,097,056 · ATM spread +2.9% (tier 1)
B  Earnings 2027-02-23 post session 2027-02-24 [confirmed: finnhub 2027-02-23 = screener 2027-02-24 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium FAIR   iv30d 37.4 (own pct 5) · rv5_21 34.9 / c2c 38.3 · spread +2.5 / -0.9 · slope —
   prior prints: 3, median realized/implied 0.47 · S-C: fails F3; F6 passes at 0.374
D  Range  1σ box to 2026-12-31 ±$8.19 (straddle 8.19, daily_contract tier 2) · 1σ 30d ±$16.91 · ATR14 7.64 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-18) · SI — / DTC 2.8 (FINRA 2026-11-30, pub 2026-12-11) · beta 0.45
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 7 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -17.2% · ret63 -33.3% · 52w pos 0.09 · flow pct universe 1 / self 21
G  Structures (expiry 2027-01-15)
   IB              125P+ 160P- 160C- 190C+                   —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-15 125P)
   IC              125P+ 140P- 175C- 190C+                   —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-15 125P)
   SS              160P- 160C-                              credit 13.46  max loss —  BE 146.54–173.46  P(in) 0.56  cost 12.61  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'CRM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'CRM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'CRM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
