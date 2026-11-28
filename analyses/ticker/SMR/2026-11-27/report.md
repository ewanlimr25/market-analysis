```
SMR — 2026-11-27 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 228 · hot-chain 21/21 · ADV $141,119,778 · ATM spread — (tier —)
B  Earnings 2027-02-24 post session 2027-02-25 [confirmed: finnhub 2027-02-24 = screener 2027-02-25 = yfinance ?] · ex-div — · expiries 2026-12-04, 2026-12-11 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 93.9 (own pct 59) · rv5_21 82.2 / c2c 109.7 · spread +11.7 / -15.8 · slope —
   prior prints: 2, median realized/implied 0.07 · S-C: fails F2; F6 fails at 0.939
D  Range  1σ box to ? ±$— (straddle —, —) · 1σ 30d ±$0.94 · ATR14 0.44 · GEX —, ZGL — (none 2026-11-27)
E  Flags  borrow +1.3% (decile 0.5, IBKR 2026-11-27) · SI — / DTC 2.9 (FINRA 2026-11-13, pub 2026-11-27) · beta 3.45
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.8 contango, PULLBACK/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -38.6% · ret63 -62.5% · 52w pos 0.03 · flow pct universe 92 / self 60
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'SMR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 3.475 at 2026-12-24 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.straddle_front (no ATM call/put pair at 2026-12-04 carries a quote or a tier <= 2 print (the stored chain is absent )), range.box_1s_front (no front straddle to measure), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SMR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SMR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
