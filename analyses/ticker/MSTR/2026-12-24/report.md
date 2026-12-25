```
MSTR — 2026-12-24 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,334 · hot-chain 21/21 · ADV $2,534,358,757 · ATM spread +2.2% (tier 1)
B  Earnings 2027-02-03 post session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 86.6 (own pct 72) · rv5_21 68.5 / c2c 101.3 · spread +18.1 / -14.7 · slope —
   prior prints: 3, median realized/implied 0.59 · S-C: fails F3; F6 fails at 0.866
D  Range  1σ box to 2026-12-31 ±$5.78 (straddle 5.78, daily_contract tier 1) · 1σ 30d ±$16.33 · ATR14 5.86 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.5% (decile 0.4, IBKR 2026-12-24) · SI — / DTC 1.1 (FINRA 2026-11-30, pub 2026-12-11) · beta 2.88
          analyst: — changes last 10 sessions · Form 4: 0 buys / 6 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -15.0% · ret63 -58.5% · 52w pos 0.10 · flow pct universe 0 / self 17
G  Structures (expiry 2027-01-22)
   IB              35P+ 65P- 65C- 100C+                     credit 11.88  max loss 2,311.61  BE 53.12–76.88  P(in) 0.55  cost 13.48  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              35P+ 50P- 80C- 100C+                     credit 2.65  max loss 1,735.04  BE 47.35–82.65  P(in) 0.75  cost 9.13  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              65P- 65C-                                credit 12.69  max loss —  BE 52.31–77.69  P(in) 0.58  cost 9.35  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (no stored cboe_chain partition for MSTR 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for MSTR 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for MSTR 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
