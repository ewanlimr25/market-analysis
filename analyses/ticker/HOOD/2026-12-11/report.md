```
HOOD — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 1,032 · hot-chain 21/21 · ADV $1,442,785,358 · ATM spread — (tier —)
B  Earnings 2027-02-08 post session 2027-02-09 [confirmed: finnhub 2027-02-08 = screener 2027-02-09 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium CHEAP   iv30d 69.3 (own pct 71) · rv5_21 53.3 / c2c 74.8 · spread +16.0 / -5.5 · slope —
   prior prints: 3, median realized/implied 0.44 · S-C: fails F3; F6 passes at 0.693
D  Range  1σ box to 2026-12-18 ±$5.43 (straddle 5.43, daily_contract tier 1) · 1σ 30d ±$13.33 · ATR14 4.69 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-11) · SI — / DTC 2.1 (FINRA 2026-11-13, pub 2026-11-27) · beta 2.67
          analyst: 0 changes last 10 sessions · Form 4: 2 buys / 9 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -20.6% · ret63 -41.3% · 52w pos 0.08 · flow pct universe 0 / self 37
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'HOOD': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 67.08 at 2027-01-08 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'HOOD': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'HOOD': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
