```
MU — 2026-12-24 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 3,454 · hot-chain 21/21 · ADV $28,358,075,822 · ATM spread +4.8% (tier 1)
B  Earnings 2027-03-16 unknown session 2027-03-17 [confirmed: finnhub 2027-03-16 = screener 2027-03-17 = yfinance ?] · ex-div 2026-12-28 · expiries 2026-12-31, 2027-01-04 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 52.2 (own pct 14) · rv5_21 55.5 / c2c 83.2 · spread -3.3 / -31.0 · slope —
   prior prints: 4, median realized/implied 0.53 · S-C: fails F3; F6 passes at 0.522
D  Range  1σ box to 2026-12-31 ±$37.24 (straddle 37.24, daily_contract tier 1) · 1σ 30d ±$113.86 · ATR14 56.50 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-24) · SI — / DTC 1.0 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.23
          analyst: — changes last 10 sessions · Form 4: 0 buys / 3 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +20.7% · ret63 -29.8% · 52w pos 0.49 · flow pct universe 0 / self 21
G  Structures (expiry 2027-01-22)
   IB              535P+ 760P- 760C- 980C+                  credit 80.44  max loss 14,455.64  BE 679.56–840.44  P(in) 0.30  cost 249.33  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              535P+ 650P- 875C- 980C+                  credit 17.77  max loss 9,723.22  BE 632.23–892.77  P(in) 0.47  cost 72.12  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              760P- 760C-                              credit 84.29  max loss —  BE 675.71–844.29  P(in) 0.32  cost 226.52  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (no stored cboe_chain partition for MU 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for MU 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for MU 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
