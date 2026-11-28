```
MU — 2026-11-27 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 4,745 · hot-chain 21/21 · ADV $26,534,683,377 · ATM spread — (tier —)
B  Earnings 2026-12-15 post session 2026-12-16 [NOT CONFIRMED (X1 for 45d): finnhub 2026-12-15 = screener 2026-12-17 = yfinance ?] · ex-div — · expiries 2026-12-04, 2026-12-07 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 83.3 (own pct 60) · rv5_21 66.4 / c2c 131.5 · spread +16.9 / -48.2 · slope —
   prior prints: 3, median realized/implied 0.58 · S-C: fails F3; F6 fails at 0.833 · S-A A1: F3 (measurement only; S-A closed at execution) · X1: no premium structure on this sheet
D  Range  1σ box to ? ±$— (straddle —, —) · 1σ 30d ±$154.22 · ATR14 67.67 · GEX —, ZGL — (none 2026-11-27)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-11-27) · SI — / DTC 1.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 3.45
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.8 contango, PULLBACK/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -34.2% · ret63 -30.6% · 52w pos 0.41 · flow pct universe 0 / self 55
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MU': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 645.76 at 2026-12-24 with 5+ lots on both legs), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2026-12-15 amc, screener 2026-12-17 postmarket), premium.slope (no live chain to read ATM IV from), range.straddle_front (no ATM call/put pair at 2026-12-04 carries a quote or a tier <= 2 print (the stored chain is absent )), range.box_1s_front (no front straddle to measure), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MU': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MU': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
