```
USAR — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 314 · hot-chain 21/21 · ADV $147,865,147 · ATM spread — (tier —)
B  Earnings ?  session 2027-03-29 [NOT CONFIRMED (X1 for 45d): finnhub ? = screener 2027-03-29 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 100.7 (own pct 82) · rv5_21 99.5 / c2c 114.4 · spread +1.2 / -13.7 · slope —
   prior prints: 5, median realized/implied 1.12 · S-C: fails F2; F6 fails at 1.007 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-11 ±$0.87 (straddle 0.87, daily_contract tier 1) · 1σ 30d ±$2.17 · ATR14 0.81 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +12.2% (decile 0.8, IBKR 2026-12-04) · SI — / DTC 3.4 (FINRA 2026-11-13, pub 2026-11-27) · beta 3.49
          analyst: 0 changes last 10 sessions · Form 4: 3 buys / 1 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -8.4% · ret63 -57.4% · 52w pos 0.06 · flow pct universe 96 / self 61
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'USAR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-04), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 7.505 at 2026-12-31 with 5+ lots on both legs), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-04), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'USAR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'USAR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
