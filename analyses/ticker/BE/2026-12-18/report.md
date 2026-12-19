```
BE — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,184 · hot-chain 21/21 · ADV $3,070,117,619 · ATM spread +0.7% (tier 1)
B  Earnings 2027-02-03 post session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 73.4 (own pct 1) · rv5_21 81.4 / c2c 135.9 · spread -8.0 / -62.5 · slope —
   prior prints: 3, median realized/implied 0.65 · S-C: fails F3; F6 passes at 0.734
D  Range  1σ box to 2026-12-31 ±$21.44 (straddle 21.44, daily_contract tier 1) · 1σ 30d ±$44.79 · ATR14 17.48 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-18) · SI — / DTC 1.4 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.95
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 4 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +24.5% · ret63 -22.0% · 52w pos 0.49 · flow pct universe 2 / self 36
G  Structures (expiry 2027-01-15)
   IB              125P+ 210P- 210C- 300C+                  credit 33.44  max loss 5,656.21  BE 176.56–243.44  P(in) 0.38  cost 11.70  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              125P+ 170P- 260C- 300C+                  credit 5.77  max loss 3,922.95  BE 164.23–265.77  P(in) 0.54  cost 8.75  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              210P- 210C-                              credit 34.70  max loss —  BE 175.30–244.70  P(in) 0.39  cost 8.31  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'BE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'BE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'BE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
