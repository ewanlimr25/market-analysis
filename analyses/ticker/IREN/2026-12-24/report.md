```
IREN — 2026-12-24 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 983 · hot-chain 21/21 · ADV $1,019,300,667 · ATM spread +3.2% (tier 1)
B  Earnings 2027-02-03 unknown session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 96.8 (own pct 31) · rv5_21 87.2 / c2c 105.4 · spread +9.6 / -8.6 · slope —
   prior prints: 3, median realized/implied 0.71 · S-C: fails F6
D  Range  1σ box to 2026-12-31 ±$1.26 (straddle 1.26, daily_contract tier 1) · 1σ 30d ±$3.81 · ATR14 1.66 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.4% (decile 0.4, IBKR 2026-12-24) · SI — / DTC 1.4 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.93
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +6.1% · ret63 -68.9% · 52w pos 0.04 · flow pct universe 100 / self 85
G  Structures (expiry 2027-01-22)
   IB              6P+ 14P- 14C- 21C+                       credit 2.77  max loss 523.44  BE 11.23–16.77  P(in) 0.42  cost 12.29  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              6P+ 10P- 17C- 21C+                       credit 0.52  max loss 348.31  BE 9.48–17.52  P(in) 0.61  cost 10.64  n=1  $348
   SS              14P- 14C-                                credit 3.04  max loss —  BE 10.96–17.04  P(in) 0.46  cost 4.13  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F6] written
nulls: chain (no stored cboe_chain partition for IREN 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for IREN 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for IREN 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
