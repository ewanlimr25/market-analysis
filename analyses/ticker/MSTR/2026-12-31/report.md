```
MSTR — 2026-12-31 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,213 · hot-chain 21/21 · ADV $2,473,638,510 · ATM spread +2.7% (tier 1)
B  Earnings 2027-02-03 post session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 91.4 (own pct 81) · rv5_21 62.3 / c2c 96.8 · spread +29.1 / -5.4 · slope —
   prior prints: 3, median realized/implied 0.59 · S-C: fails F3; F6 fails at 0.914
D  Range  1σ box to 2027-01-08 ±$6.90 (straddle 6.90, daily_contract tier 1) · 1σ 30d ±$16.78 · ATR14 5.45 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-31) · SI — / DTC 1.0 (FINRA 2026-12-15, pub 2026-12-29) · beta 2.84
          analyst: — changes last 10 sessions · Form 4: 0 buys / 6 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -24.9% · ret63 -60.1% · 52w pos 0.09 · flow pct universe 3 / self 63
G  Structures (expiry 2027-01-29)
   IB              30P+ 65P- 65C- 95C+                      credit 12.42  max loss 2,258.11  BE 52.58–77.42  P(in) 0.57  cost 20.79  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              30P+ 50P- 80C- 95C+                      credit 2.94  max loss 1,706.14  BE 47.06–82.94  P(in) 0.76  cost 16.59  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              65P- 65C-                                credit 13.17  max loss —  BE 51.83–78.17  P(in) 0.60  cost 11.60  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (no stored cboe_chain partition for MSTR 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for MSTR 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for MSTR 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
