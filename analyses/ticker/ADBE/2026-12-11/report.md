```
ADBE — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 806 · hot-chain 20/21 · ADV $1,141,708,017 · ATM spread — (tier —)
B  Earnings ?  session 2027-03-11 [NOT CONFIRMED (X1 for 45d): finnhub ? = screener 2027-03-11 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium FAIR   iv30d 38.1 (own pct 2) · rv5_21 32.7 / c2c 39.9 · spread +5.4 / -1.8 · slope —
   prior prints: 3, median realized/implied 0.19 · S-C: fails F3; F6 passes at 0.381 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-18 ±$9.99 (straddle 9.99, daily_contract tier 1) · 1σ 30d ±$22.69 · ATR14 9.07 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.3% (decile 0.2, IBKR 2026-12-11) · SI — / DTC 5.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.25
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -12.5% · ret63 -21.7% · 52w pos 0.10 · flow pct universe 100 / self 98
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'ADBE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-11), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 207.77 at 2027-01-08 with 5+ lots on both legs), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-11), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'ADBE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'ADBE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
