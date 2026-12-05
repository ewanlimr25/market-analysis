```
PDD — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L3)   contracts 299 · hot-chain 21/21 · ADV $736,292,813 · ATM spread — (tier —)
B  Earnings ?  session 2027-03-24 [NOT CONFIRMED (X1 for 45d): finnhub ? = screener 2027-03-24 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 31.1 (own pct 24) · rv5_21 26.9 / c2c 45.4 · spread +4.2 / -14.3 · slope —
   prior prints: 5, median realized/implied 1.82 · S-C: fails F3; F6 passes at 0.311 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-11 ±$3.17 (straddle 3.17, daily_contract tier 2) · 1σ 30d ±$7.48 · ATR14 2.75 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-04) · SI — / DTC 4.4 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.49
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +2.2% · ret63 +2.1% · 52w pos 0.22 · flow pct universe 100 / self 83
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'PDD': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-04), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 83.91 at 2026-12-31 with 5+ lots on both legs), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-04), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'PDD': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'PDD': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
