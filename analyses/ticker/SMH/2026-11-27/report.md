```
SMH — 2026-11-27 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 1,811 · hot-chain 21/21 · ADV $6,465,700,403 · ATM spread — (tier —)
B  Earnings ?  session ? [NOT CONFIRMED (X1 for 45d): finnhub ? = screener ? = yfinance ?] · ex-div — · expiries 2026-12-04, 2026-12-07 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 57.8 (own pct 94) · rv5_21 46.1 / c2c 90.6 · spread +11.7 / -32.8 · slope —
   prior prints: 0, median realized/implied — · S-C: fails F1; F6 passes at 0.578
D  Range  1σ box to ? ±$— (straddle —, —) · 1σ 30d ±$72.86 · ATR14 29.46 · GEX —, ZGL — (none 2026-11-27)
E  Flags  borrow +0.4% (decile 0.4, IBKR 2026-11-27) · SI — / DTC 1.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 2.55
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.8 contango, PULLBACK/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -22.5% · ret63 -20.4% · 52w pos 0.31 · flow pct universe 0 / self 9
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: earnings_events (no earnings_events rows for SMH), earnings_history (no earnings_history rows for SMH), chain (cboe fetch failed: cboe_chain fetch failed for 'SMH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-11-27), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 439.67 at 2026-12-24 with 5+ lots on both legs), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-11-27), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.straddle_front (no ATM call/put pair at 2026-12-04 carries a quote or a tier <= 2 print (the stored chain is absent )), range.box_1s_front (no front straddle to measure), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SMH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SMH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
