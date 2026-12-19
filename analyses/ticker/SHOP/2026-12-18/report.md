```
SHOP — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 593 · hot-chain 20/21 · ADV $2,521,088,254 · ATM spread +5.3% (tier 1)
B  Earnings 2027-02-09 post session 2027-02-10 [confirmed: finnhub 2027-02-09 = screener 2027-02-10 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 50.5 (own pct 28) · rv5_21 49.1 / c2c 64.7 · spread +1.4 / -14.2 · slope —
   prior prints: 3, median realized/implied 1.47 · S-C: fails F3; F6 passes at 0.505
D  Range  1σ box to 2026-12-31 ±$11.60 (straddle 11.60, daily_contract tier 2) · 1σ 30d ±$24.01 · ATR14 8.95 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.4% (decile 0.4, IBKR 2026-12-18) · SI — / DTC 2.2 (FINRA 2026-11-30, pub 2026-12-11) · beta 1.54
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +18.9% · ret63 +20.1% · 52w pos 0.83 · flow pct universe 3 / self 44
G  Structures (expiry 2027-01-15)
   IB              120P+ 165P- 165C- 210C+                   —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-15 120P)
   IC              120P+ 145P- 190C- 210C+                   —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-15 120P)
   SS              165P- 165C-                              credit 19.44  max loss —  BE 145.56–184.44  P(in) 0.54  cost 30.46  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'SHOP': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SHOP': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SHOP': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
