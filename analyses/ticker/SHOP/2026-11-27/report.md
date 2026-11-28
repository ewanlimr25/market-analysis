```
SHOP — 2026-11-27 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 519 · hot-chain 20/21 · ADV $1,252,689,486 · ATM spread — (tier —)
B  Earnings 2027-02-09 post session 2027-02-10 [confirmed: finnhub 2027-02-09 = screener 2027-02-10 = yfinance ?] · ex-div — · expiries 2026-12-04, 2026-12-11 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 59.2 (own pct 52) · rv5_21 44.8 / c2c 71.8 · spread +14.4 / -12.6 · slope —
   prior prints: 3, median realized/implied 1.47 · S-C: fails F3; F6 passes at 0.592
D  Range  1σ box to ? ±$— (straddle —, —) · 1σ 30d ±$24.08 · ATR14 8.78 · GEX —, ZGL — (none 2026-11-27)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-11-27) · SI — / DTC 1.8 (FINRA 2026-11-13, pub 2026-11-27) · beta 1.73
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.8 contango, PULLBACK/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -15.7% · ret63 -7.3% · 52w pos 0.55 · flow pct universe 1 / self 34
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'SHOP': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 141.88 at 2026-12-24 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.straddle_front (no ATM call/put pair at 2026-12-04 carries a quote or a tier <= 2 print (the stored chain is absent )), range.box_1s_front (no front straddle to measure), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SHOP': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SHOP': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
