```
GOOG — 2026-12-24 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,037 · hot-chain 21/21 · ADV $6,305,499,348 · ATM spread +4.6% (tier 1)
B  Earnings 2027-02-02 post session 2027-02-03 [confirmed: finnhub 2027-02-02 = screener 2027-02-03 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 29.7 (own pct 25) · rv5_21 24.0 / c2c 38.4 · spread +5.7 / -8.7 · slope —
   prior prints: 3, median realized/implied 1.66 · S-C: fails F3; F6 fails at 0.297
D  Range  1σ box to 2026-12-31 ±$7.84 (straddle 7.84, daily_contract tier 1) · 1σ 30d ±$24.62 · ATR14 8.77 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.4% (decile 0.4, IBKR 2026-12-24) · SI — / DTC 2.3 (FINRA 2026-11-30, pub 2026-12-11) · beta 1.21
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +4.6% · ret63 -15.2% · 52w pos 0.22 · flow pct universe 0 / self 52
G  Structures (expiry 2027-01-22)
   IB              240P+ 290P- 290C- 340C+                  credit 18.41  max loss 3,158.53  BE 271.59–308.41  P(in) 0.41  cost 30.86  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              240P+ 265P- 315C- 340C+                  credit 3.30  max loss 2,169.90  BE 261.70–318.30  P(in) 0.60  cost 13.31  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              290P- 290C-                              credit 19.12  max loss —  BE 270.88–309.12  P(in) 0.43  cost 26.87  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (no stored cboe_chain partition for GOOG 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for GOOG 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for GOOG 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
