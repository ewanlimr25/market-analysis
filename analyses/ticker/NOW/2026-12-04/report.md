```
NOW — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 962 · hot-chain 21/21 · ADV $1,533,433,753 · ATM spread — (tier —)
B  Earnings 2027-01-26 post session 2027-01-27 [confirmed: finnhub 2027-01-26 = screener 2027-01-27 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium RICH   iv30d 52.2 (own pct 21) · rv5_21 39.6 / c2c 42.1 · spread +12.6 / +10.1 · slope —
   prior prints: 2, median realized/implied 1.27 · S-C: fails F3; F6 passes at 0.522
D  Range  1σ box to 2026-12-11 ±$4.94 (straddle 4.94, daily_contract tier 2) · 1σ 30d ±$12.64 · ATR14 5.10 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-04) · SI — / DTC 1.5 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.82
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 3 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -22.4% · ret63 -40.2% · 52w pos 0.03 · flow pct universe 0 / self 9
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'NOW': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 84.46 at 2026-12-31 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'NOW': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'NOW': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
