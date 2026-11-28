```
PDD — 2026-11-27 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 327 · hot-chain 21/21 · ADV $701,274,213 · ATM spread — (tier —)
B  Earnings ?  session 2027-03-24 [NOT CONFIRMED (X1 for 45d): finnhub ? = screener 2027-03-24 = yfinance ?] · ex-div — · expiries 2026-12-04, 2026-12-11 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 33.9 (own pct 35) · rv5_21 26.1 / c2c 46.9 · spread +7.8 / -13.0 · slope —
   prior prints: 5, median realized/implied 1.82 · S-C: fails F3; F6 passes at 0.339 · X1: no premium structure on this sheet
D  Range  1σ box to ? ±$— (straddle —, —) · 1σ 30d ±$8.59 · ATR14 3.06 · GEX —, ZGL — (none 2026-11-27)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-11-27) · SI — / DTC 4.4 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.49
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.8 contango, PULLBACK/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +14.1% · ret63 +3.2% · 52w pos 0.31 · flow pct universe 99 / self 77
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'PDD': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-11-27), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 88.43 at 2026-12-24 with 5+ lots on both legs), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-11-27), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.straddle_front (no ATM call/put pair at 2026-12-04 carries a quote or a tier <= 2 print (the stored chain is absent )), range.box_1s_front (no front straddle to measure), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'PDD': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'PDD': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
