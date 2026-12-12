```
AAPL — 2026-12-11 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,770 · hot-chain 21/21 · ADV $14,720,672,279 · ATM spread +3.1% (tier 1)
B  Earnings 2027-01-27 unknown session 2027-01-27 [NOT CONFIRMED (X1 for 45d): finnhub 2027-01-27 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-21 · no FOMC in 45d
C  Premium FAIR   iv30d 24.5 (own pct 40) · rv5_21 18.4 / c2c 18.4 · spread +6.1 / +6.1 · slope —
   prior prints: 3, median realized/implied 1.01 · S-C: fails F3; F6 fails at 0.245 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-18 ±$10.47 (straddle 10.47, daily_contract tier 1) · 1σ 30d ±$23.77 · ATR14 7.35 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-11) · SI — / DTC 2.8 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.58
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 8 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -4.8% · ret63 +1.7% · 52w pos 0.81 · flow pct universe 0 / self 52
G  Structures (expiry 2027-01-08)
   IB              295P+ 340P- 340C- 385C+                  credit 17.61  max loss 2,739.32  BE 322.39–357.61  P(in) 0.62  cost 26.37  n=0  $0  [X1]
   IC              295P+ 315P- 360C- 385C+                  credit 3.49  max loss 2,150.88  BE 311.51–363.49  P(in) 0.81  cost 25.54  n=0  $0  [X1]
   SS              340P- 340C-                              credit 18.67  max loss —  BE 321.33–358.67  P(in) 0.65  cost 18.09  n=0  $0  [X1]
H  Ledger: sheet-1.0 exploration IB [X1] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'AAPL': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-01-27 None, screener 2027-02-04 unknown), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'AAPL': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'AAPL': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
