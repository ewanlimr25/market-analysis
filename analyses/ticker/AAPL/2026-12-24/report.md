```
AAPL — 2026-12-24 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,386 · hot-chain 21/21 · ADV $14,744,790,110 · ATM spread +2.2% (tier 1)
B  Earnings 2027-01-27 unknown session 2027-01-27 [NOT CONFIRMED (X1 for 45d): finnhub 2027-01-27 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-04 · FOMC 2027-01-27
C  Premium FAIR   iv30d 20.3 (own pct 1) · rv5_21 16.7 / c2c 20.1 · spread +3.6 / +0.2 · slope —
   prior prints: 3, median realized/implied 1.01 · S-C: fails F3; F6 fails at 0.203 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-31 ±$5.98 (straddle 5.98, daily_contract tier 1) · 1σ 30d ±$20.13 · ATR14 6.63 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-24) · SI — / DTC 3.5 (FINRA 2026-11-30, pub 2026-12-11) · beta 0.58
          analyst: — changes last 10 sessions · Form 4: 0 buys / 7 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -2.4% · ret63 +1.3% · 52w pos 0.87 · flow pct universe 100 / self 91
G  Structures (expiry 2027-01-22)
   IB              305P+ 345P- 345C- 385C+                  credit 14.39  max loss 2,560.77  BE 330.61–359.39  P(in) 0.50  cost 16.02  n=0  $0  [X1]
   IC              305P+ 325P- 365C- 385C+                  credit 2.44  max loss 1,755.90  BE 322.56–367.44  P(in) 0.71  cost 10.97  n=0  $0  [X1]
   SS              345P- 345C-                              credit 14.99  max loss —  BE 330.01–359.99  P(in) 0.52  cost 10.64  n=0  $0  [X1]
H  Ledger: sheet-1.0 exploration IB [X1] written
nulls: chain (no stored cboe_chain partition for AAPL 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-01-27 None, screener 2027-02-04 unknown), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for AAPL 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for AAPL 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
