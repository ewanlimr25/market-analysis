```
AAPL — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,743 · hot-chain 21/21 · ADV $16,977,556,705 · ATM spread +2.8% (tier 1)
B  Earnings 2027-01-27 unknown session 2027-01-27 [NOT CONFIRMED (X1 for 45d): finnhub 2027-01-27 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-28, 2026-12-30 · FOMC 2027-01-27
C  Premium FAIR   iv30d 22.1 (own pct 7) · rv5_21 19.4 / c2c 22.1 · spread +2.7 / +0.0 · slope —
   prior prints: 3, median realized/implied 1.01 · S-C: fails F3; F6 fails at 0.221 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-28 ±$8.57 (straddle 8.57, daily_contract tier 1) · 1σ 30d ±$21.42 · ATR14 7.43 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-18) · SI — / DTC 3.5 (FINRA 2026-11-30, pub 2026-12-11) · beta 0.58
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 7 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -4.2% · ret63 -0.4% · 52w pos 0.80 · flow pct universe 100 / self 94
G  Structures (expiry 2027-01-15)
   IB              295P+ 340P- 340C- 380C+                  credit 15.63  max loss 2,936.88  BE 324.37–355.63  P(in) 0.55  cost 18.28  n=0  $0  [X1]
   IC              295P+ 315P- 360C- 380C+                  credit 2.42  max loss 1,757.65  BE 312.58–362.42  P(in) 0.77  cost 9.63  n=0  $0  [X1]
   SS              340P- 340C-                              credit 16.32  max loss —  BE 323.68–356.32  P(in) 0.57  cost 14.63  n=0  $0  [X1]
H  Ledger: sheet-1.0 exploration IB [X1] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'AAPL': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-01-27 None, screener 2027-02-04 unknown), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'AAPL': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'AAPL': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
