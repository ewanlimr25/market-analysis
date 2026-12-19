```
INTC — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,139 · hot-chain 21/21 · ADV $6,257,916,543 · ATM spread +1.9% (tier 1)
B  Earnings 2027-01-20 post session 2027-01-21 [NOT CONFIRMED (X1 for 45d): finnhub 2027-01-20 = screener 2027-01-28 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 62.4 (own pct 18) · rv5_21 58.4 / c2c 95.2 · spread +4.0 / -32.8 · slope —
   prior prints: 2, median realized/implied 1.58 · S-C: fails F3; F6 passes at 0.624 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-31 ±$5.37 (straddle 5.37, daily_contract tier 1) · 1σ 30d ±$10.53 · ATR14 4.10 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-18) · SI — / DTC 1.4 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.12
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +7.6% · ret63 -51.7% · 52w pos 0.22 · flow pct universe 1 / self 45
G  Structures (expiry 2027-01-15)
   IB              40P+ 60P- 60C- 80C+                      credit 7.80  max loss 1,220.07  BE 52.20–67.80  P(in) 0.35  cost 8.11  n=0  $0  [X1]
   IC              40P+ 50P- 70C- 80C+                      credit 1.54  max loss 846.37  BE 48.46–71.54  P(in) 0.50  cost 5.03  n=0  $0  [X1]
   SS              60P- 60C-                                credit 8.19  max loss —  BE 51.81–68.19  P(in) 0.37  cost 6.04  n=0  $0  [X1]
H  Ledger: sheet-1.0 exploration IB [X1] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'INTC': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-01-20 amc, screener 2027-01-28 unknown), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'INTC': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'INTC': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
