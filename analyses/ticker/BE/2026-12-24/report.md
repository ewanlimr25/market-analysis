```
BE — 2026-12-24 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 948 · hot-chain 21/21 · ADV $2,762,057,953 · ATM spread +2.2% (tier 1)
B  Earnings 2027-02-03 post session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 70.0 (own pct 1) · rv5_21 72.0 / c2c 106.5 · spread -2.0 / -36.5 · slope —
   prior prints: 3, median realized/implied 0.65 · S-C: fails F3; F6 passes at 0.700
D  Range  1σ box to 2026-12-31 ±$14.13 (straddle 14.13, daily_contract tier 1) · 1σ 30d ±$42.62 · ATR14 16.25 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-24) · SI — / DTC 1.4 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.93
          analyst: — changes last 10 sessions · Form 4: 0 buys / 4 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +35.8% · ret63 -26.4% · 52w pos 0.48 · flow pct universe 0 / self 29
G  Structures (expiry 2027-01-22)
   IB              130P+ 210P- 210C- 295C+                  credit 32.15  max loss 5,285.50  BE 177.85–242.15  P(in) 0.36  cost 38.54  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              130P+ 170P- 255C- 295C+                  credit 5.53  max loss 3,447.00  BE 164.47–260.53  P(in) 0.51  cost 19.15  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              210P- 210C-                              credit 33.45  max loss —  BE 176.55–243.45  P(in) 0.37  cost 30.50  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (no stored cboe_chain partition for BE 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for BE 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for BE 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
