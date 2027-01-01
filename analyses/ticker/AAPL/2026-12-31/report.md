```
AAPL — 2026-12-31 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,654 · hot-chain 21/21 · ADV $13,686,844,242 · ATM spread +3.0% (tier 1)
B  Earnings 2027-01-27 unknown session 2027-01-27 [NOT CONFIRMED (X1 for 45d): finnhub 2027-01-27 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-11 · FOMC 2027-01-27
C  Premium FAIR   iv30d 26.8 (own pct 73) · rv5_21 15.4 / c2c 19.6 · spread +11.4 / +7.2 · slope —
   prior prints: 3, median realized/implied 1.01 · S-C: fails F3; F6 fails at 0.268 · S-A A1: F3 (measurement only; S-A closed at execution) · X1: no premium structure on this sheet
D  Range  1σ box to 2027-01-08 ±$8.84 (straddle 8.84, daily_contract tier 1) · 1σ 30d ±$25.88 · ATR14 6.17 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-31) · SI — / DTC 4.1 (FINRA 2026-12-15, pub 2026-12-29) · beta 0.59
          analyst: — changes last 10 sessions · Form 4: 0 buys / 5 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -3.9% · ret63 +2.1% · 52w pos 0.80 · flow pct universe 0 / self 25
G  Structures (expiry 2027-01-29)
   IB              285P+ 335P- 335C- 390C+                  credit 19.15  max loss 3,585.46  BE 315.85–354.15  P(in) 0.66  cost 38.54  n=0  $0  [X1]
   IC              285P+ 310P- 360C- 390C+                  credit 3.56  max loss 2,643.68  BE 306.44–363.56  P(in) 0.84  cost 13.40  n=0  $0  [X1]
   SS              335P- 335C-                              credit 19.75  max loss —  BE 315.25–354.75  P(in) 0.67  cost 34.66  n=0  $0  [X1]
H  Ledger: sheet-1.0 exploration IB [X1] written
nulls: chain (no stored cboe_chain partition for AAPL 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-01-27 None, screener 2027-02-04 unknown), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for AAPL 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for AAPL 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
