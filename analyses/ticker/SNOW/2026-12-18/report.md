```
SNOW — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 700 · hot-chain 21/21 · ADV $2,064,590,476 · ATM spread +0.6% (tier 1)
B  Earnings 2027-02-23 post session 2027-02-24 [confirmed: finnhub 2027-02-23 = screener 2027-02-24 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 48.9 (own pct 21) · rv5_21 52.2 / c2c 60.2 · spread -3.3 / -11.3 · slope —
   prior prints: 3, median realized/implied 1.44 · S-C: fails F3; F6 passes at 0.489
D  Range  1σ box to 2026-12-31 ±$21.78 (straddle 21.78, daily_contract tier 2) · 1σ 30d ±$41.35 · ATR14 17.18 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-18) · SI — / DTC 3.6 (FINRA 2026-11-30, pub 2026-12-11) · beta 1.37
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 62 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +5.5% · ret63 -13.1% · 52w pos 0.66 · flow pct universe 0 / self 13
G  Structures (expiry 2027-01-15)
   IB              220P+ 290P- 290C- 370C+                   —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-15 220P)
   IC              220P+ 250P- 330C- 370C+                   —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-15 220P)
   SS              290P- 290C-                              credit 32.51  max loss —  BE 257.49–322.51  P(in) 0.53  cost 6.98  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'SNOW': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SNOW': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SNOW': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
