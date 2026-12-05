```
NBIS — 2026-12-04 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,425 · hot-chain 21/21 · ADV $3,707,401,420 · ATM spread +5.1% (tier 1)
B  Earnings 2027-02-10 unknown session 2027-02-11 [confirmed: finnhub 2027-02-10 = screener 2027-02-11 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 110.6 (own pct 60) · rv5_21 101.9 / c2c 169.4 · spread +8.7 / -58.8 · slope —
   prior prints: 3, median realized/implied 1.65 · S-C: fails F3; F6 fails at 1.106
D  Range  1σ box to 2026-12-11 ±$13.99 (straddle 13.99, daily_contract tier 1) · 1σ 30d ±$32.25 · ATR14 14.95 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.5% (decile 0.4, IBKR 2026-12-04) · SI — / DTC 1.7 (FINRA 2026-11-13, pub 2026-11-27) · beta 4.14
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 11 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -28.2% · ret63 -55.1% · 52w pos 0.12 · flow pct universe 0 / self 17
G  Structures (expiry 2026-12-31)
   IB              45P+ 100P- 100C- 165C+                    —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2026-12-31 165C)
   IC              45P+ 70P- 130C- 165C+                     —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2026-12-31 70P)
   SS              100P- 100C-                              credit 24.06  max loss —  BE 75.94–124.06  P(in) 0.54  cost 37.55  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'NBIS': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'NBIS': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'NBIS': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
