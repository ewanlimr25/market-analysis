```
SMH — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 2,028 · hot-chain 21/21 · ADV $5,665,529,534 · ATM spread — (tier —)
B  Earnings ?  session ? [NOT CONFIRMED (X1 for 45d): finnhub ? = screener ? = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-14 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 51.5 (own pct 63) · rv5_21 45.9 / c2c 92.1 · spread +5.6 / -40.6 · slope —
   prior prints: 0, median realized/implied — · S-C: fails F1; F6 passes at 0.515
D  Range  1σ box to 2026-12-11 ±$28.40 (straddle 28.40, daily_contract tier 1) · 1σ 30d ±$65.08 · ATR14 26.94 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.7% (decile 0.4, IBKR 2026-12-04) · SI — / DTC 1.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 2.57
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -12.6% · ret63 -22.3% · 52w pos 0.31 · flow pct universe 100 / self 77
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: earnings_events (no earnings_events rows for SMH), earnings_history (no earnings_history rows for SMH), chain (cboe fetch failed: cboe_chain fetch failed for 'SMH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-04), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 440.79 at 2026-12-31 with 5+ lots on both legs), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-04), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SMH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SMH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
