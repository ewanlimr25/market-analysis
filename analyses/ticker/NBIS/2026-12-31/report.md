```
NBIS — 2026-12-31 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,376 · hot-chain 21/21 · ADV $1,812,633,038 · ATM spread +3.6% (tier 1)
B  Earnings 2027-02-10 unknown session 2027-02-11 [confirmed: finnhub 2027-02-10 = screener 2027-02-11 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 92.2 (own pct 40) · rv5_21 69.6 / c2c 100.9 · spread +22.6 / -8.7 · slope —
   prior prints: 3, median realized/implied 1.65 · S-C: fails F6
D  Range  1σ box to 2027-01-08 ±$8.60 (straddle 8.60, daily_contract tier 1) · 1σ 30d ±$22.71 · ATR14 8.79 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-31) · SI — / DTC 2.5 (FINRA 2026-12-15, pub 2026-12-29) · beta 3.96
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -17.1% · ret63 -63.0% · 52w pos 0.05 · flow pct universe 0 / self 26
G  Structures (expiry 2027-01-29)
   IB              50P+ 85P- 85C- 130C+                     credit 16.87  max loss 2,812.87  BE 68.13–101.87  P(in) 0.43  cost 22.20  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              50P+ 65P- 110C- 130C+                    credit 2.94  max loss 1,705.58  BE 62.06–112.94  P(in) 0.60  cost 9.98  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              85P- 85C-                                credit 17.81  max loss —  BE 67.19–102.81  P(in) 0.45  cost 20.03  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F6] written
nulls: chain (no stored cboe_chain partition for NBIS 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for NBIS 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for NBIS 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
