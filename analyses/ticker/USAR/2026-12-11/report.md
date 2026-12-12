```
USAR — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 283 · hot-chain 21/21 · ADV $133,069,478 · ATM spread — (tier —)
B  Earnings ?  session 2027-03-29 [NOT CONFIRMED (X1 for 45d): finnhub ? = screener 2027-03-29 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium CHEAP   iv30d 104.6 (own pct 87) · rv5_21 97.7 / c2c 111.2 · spread +6.9 / -6.6 · slope —
   prior prints: 5, median realized/implied 1.12 · S-C: fails F2; F6 fails at 1.046 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-18 ±$0.79 (straddle 0.79, daily_contract tier 1) · 1σ 30d ±$1.92 · ATR14 0.77 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +10.0% (decile 0.8, IBKR 2026-12-11) · SI — / DTC 3.4 (FINRA 2026-11-13, pub 2026-11-27) · beta 3.46
          analyst: 0 changes last 10 sessions · Form 4: 3 buys / 1 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -22.8% · ret63 -59.4% · 52w pos 0.01 · flow pct universe 99 / self 96
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'USAR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-11), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 6.39 at 2027-01-08 with 5+ lots on both legs), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-11), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'USAR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'USAR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
