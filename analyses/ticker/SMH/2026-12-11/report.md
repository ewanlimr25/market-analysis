```
SMH — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 2,158 · hot-chain 21/21 · ADV $4,979,509,551 · ATM spread — (tier —)
B  Earnings ?  session ? [NOT CONFIRMED (X1 for 45d): finnhub ? = screener ? = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-21 · no FOMC in 45d
C  Premium CHEAP   iv30d 51.2 (own pct 61) · rv5_21 44.9 / c2c 82.3 · spread +6.3 / -31.1 · slope —
   prior prints: 0, median realized/implied — · S-C: fails F1; F6 passes at 0.512
D  Range  1σ box to 2026-12-18 ±$28.13 (straddle 28.13, daily_contract tier 1) · 1σ 30d ±$62.68 · ATR14 24.56 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +1.0% (decile 0.5, IBKR 2026-12-11) · SI — / DTC 1.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 2.54
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -15.8% · ret63 -21.1% · 52w pos 0.27 · flow pct universe 0 / self 6
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: earnings_events (no earnings_events rows for SMH), earnings_history (no earnings_history rows for SMH), chain (cboe fetch failed: cboe_chain fetch failed for 'SMH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-11), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 426.99 at 2027-01-08 with 5+ lots on both legs), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-11), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SMH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SMH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
