```
GOOG — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,256 · hot-chain 21/21 · ADV $7,148,805,550 · ATM spread +2.7% (tier 1)
B  Earnings 2027-02-02 post session 2027-02-03 [confirmed: finnhub 2027-02-02 = screener 2027-02-03 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 31.6 (own pct 37) · rv5_21 29.0 / c2c 44.5 · spread +2.6 / -12.9 · slope —
   prior prints: 3, median realized/implied 1.66 · S-C: fails F3; F6 passes at 0.316
D  Range  1σ box to 2026-12-31 ±$12.83 (straddle 12.83, daily_contract tier 2) · 1σ 30d ±$25.25 · ATR14 9.73 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.3% (decile 0.2, IBKR 2026-12-18) · SI — / DTC 2.3 (FINRA 2026-11-30, pub 2026-12-11) · beta 1.21
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -0.2% · ret63 -20.6% · 52w pos 0.15 · flow pct universe 100 / self 85
G  Structures (expiry 2027-01-15)
   IB              230P+ 280P- 280C- 330C+                  credit 18.96  max loss 3,104.13  BE 261.04–298.96  P(in) 0.44  cost 22.25  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              230P+ 255P- 305C- 330C+                  credit 3.59  max loss 2,141.43  BE 251.41–308.59  P(in) 0.63  cost 10.57  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              280P- 280C-                              credit 19.89  max loss —  BE 260.11–299.89  P(in) 0.46  cost 17.30  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'GOOG': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'GOOG': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'GOOG': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
