```
OKLO — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 465 · hot-chain 21/21 · ADV $165,694,368 · ATM spread — (tier —)
B  Earnings 2027-03-15 unknown session 2027-03-16 [confirmed: finnhub 2027-03-15 = screener 2027-03-16 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium RICH   iv30d 91.5 (own pct 80) · rv5_21 77.5 / c2c 80.7 · spread +14.0 / +10.8 · slope —
   prior prints: 4, median realized/implied 0.94 · S-C: fails F6
D  Range  1σ box to 2026-12-18 ±$1.94 (straddle 1.94, daily_contract tier 1) · 1σ 30d ±$4.76 · ATR14 1.82 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.7% (decile 0.4, IBKR 2026-12-11) · SI — / DTC 3.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 3.38
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 25 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -29.9% · ret63 -49.9% · 52w pos 0.01 · flow pct universe 5 / self 56
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'OKLO': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 18.135 at 2027-01-08 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'OKLO': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'OKLO': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
