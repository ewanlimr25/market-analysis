```
MSTR — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,410 · hot-chain 21/21 · ADV $2,586,477,686 · ATM spread +1.3% (tier 1)
B  Earnings 2027-02-03 post session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 93.2 (own pct 79) · rv5_21 71.1 / c2c 107.2 · spread +22.1 / -14.0 · slope —
   prior prints: 3, median realized/implied 0.59 · S-C: fails F3; F6 fails at 0.932
D  Range  1σ box to 2026-12-31 ±$7.88 (straddle 7.88, daily_contract tier 1) · 1σ 30d ±$15.79 · ATR14 6.52 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-18) · SI — / DTC 1.1 (FINRA 2026-11-30, pub 2026-12-11) · beta 2.88
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 6 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -34.5% · ret63 -64.9% · 52w pos 0.05 · flow pct universe 100 / self 85
G  Structures (expiry 2027-01-15)
   IB              30P+ 60P- 60C- 90C+                      credit 11.28  max loss 1,872.44  BE 48.72–71.28  P(in) 0.59  cost 9.33  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              30P+ 45P- 75C- 90C+                      credit 2.16  max loss 1,283.52  BE 42.84–77.16  P(in) 0.80  cost 6.74  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              60P- 60C-                                credit 12.12  max loss —  BE 47.88–72.12  P(in) 0.62  cost 6.01  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MSTR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MSTR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MSTR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
