```
AAPL — 2026-12-04 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,593 · hot-chain 21/21 · ADV $14,892,781,165 · ATM spread +2.9% (tier 1)
B  Earnings 2027-01-27 unknown session 2027-01-27 [NOT CONFIRMED (X1 for 45d): finnhub 2027-01-27 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-14 · FOMC 2026-12-09
C  Premium FAIR   iv30d 23.6 (own pct 25) · rv5_21 19.6 / c2c 18.6 · spread +4.0 / +5.0 · slope —
   prior prints: 3, median realized/implied 1.01 · S-C: fails F3; F6 fails at 0.236 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-11 ±$9.31 (straddle 9.31, daily_contract tier 1) · 1σ 30d ±$23.39 · ATR14 7.52 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-04) · SI — / DTC 2.8 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.56
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 8 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -1.0% · ret63 +8.1% · 52w pos 0.87 · flow pct universe 0 / self 48
G  Structures (expiry 2026-12-31)
   IB              300P+ 345P- 345C- 390C+                  credit 16.80  max loss 2,819.88  BE 328.20–361.80  P(in) 0.60  cost 20.16  n=0  $0  [X1]
   IC              300P+ 325P- 370C- 390C+                  credit 3.03  max loss 2,196.76  BE 321.97–373.03  P(in) 0.79  cost 14.58  n=0  $0  [X1]
   SS              345P- 345C-                              credit 17.56  max loss —  BE 327.44–362.56  P(in) 0.62  cost 15.83  n=0  $0  [X1]
H  Ledger: sheet-1.0 exploration IB [X1] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'AAPL': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-01-27 None, screener 2027-02-04 unknown), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'AAPL': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'AAPL': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
