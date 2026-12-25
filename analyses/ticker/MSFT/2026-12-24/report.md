```
MSFT — 2026-12-24 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,725 · hot-chain 21/21 · ADV $12,325,755,016 · ATM spread +3.7% (tier 1)
B  Earnings 2027-01-26 unknown session 2027-01-27 [confirmed: finnhub 2027-01-26 = screener 2027-01-27 = yfinance ?] · ex-div 2027-02-18 · expiries 2026-12-31, 2027-01-04 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 28.3 (own pct 36) · rv5_21 21.9 / c2c 36.5 · spread +6.4 / -8.2 · slope —
   prior prints: 3, median realized/implied 0.71 · S-C: fails F3; F6 fails at 0.283
D  Range  1σ box to 2026-12-31 ±$10.55 (straddle 10.55, daily_contract tier 1) · 1σ 30d ±$37.87 · ATR14 13.58 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-24) · SI — / DTC 2.8 (FINRA 2026-11-30, pub 2026-12-11) · beta 0.97
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -5.9% · ret63 -9.6% · 52w pos 0.56 · flow pct universe 100 / self 61
G  Structures (expiry 2027-01-22)
   IB              390P+ 465P- 465C- 540C+                  credit 27.23  max loss 4,777.39  BE 437.77–492.23  P(in) 0.48  cost 38.34  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              390P+ 430P- 505C- 540C+                  credit 4.46  max loss 3,553.71  BE 425.54–509.46  P(in) 0.68  cost 18.18  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              465P- 465C-                              credit 28.02  max loss —  BE 436.98–493.02  P(in) 0.49  cost 31.78  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (no stored cboe_chain partition for MSFT 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for MSFT 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for MSFT 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
