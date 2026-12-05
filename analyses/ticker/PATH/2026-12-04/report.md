```
PATH — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 355 · hot-chain 19/21 · ADV $369,927,498 · ATM spread — (tier —)
B  Earnings 2027-03-09 post session 2027-03-10 [confirmed: finnhub 2027-03-09 = screener 2027-03-10 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 52.0 (own pct 6) · rv5_21 50.2 / c2c 58.8 · spread +1.8 / -6.8 · slope —
   prior prints: 2, median realized/implied 0.69 · S-C: fails F8; F6 passes at 0.520
D  Range  1σ box to 2026-12-11 ±$0.81 (straddle 0.81, daily_contract tier 1) · 1σ 30d ±$1.56 · ATR14 0.67 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-04) · SI — / DTC 4.9 (FINRA 2026-11-13, pub 2026-11-27) · beta 1.05
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 1 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -22.7% · ret63 -31.3% · 52w pos 0.12 · flow pct universe 3 / self 13
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'PATH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 10.4399 at 2026-12-31 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'PATH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'PATH': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
