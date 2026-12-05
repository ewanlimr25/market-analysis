```
HOOD — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 1,023 · hot-chain 21/21 · ADV $1,404,551,698 · ATM spread +7.4% (tier 1)
B  Earnings 2027-02-08 post session 2027-02-09 [confirmed: finnhub 2027-02-08 = screener 2027-02-09 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 70.4 (own pct 78) · rv5_21 55.3 / c2c 78.6 · spread +15.1 / -8.2 · slope —
   prior prints: 3, median realized/implied 0.44 · S-C: fails F3; F6 passes at 0.704
D  Range  1σ box to 2026-12-11 ±$6.07 (straddle 6.07, daily_contract tier 1) · 1σ 30d ±$13.94 · ATR14 4.96 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.4% (decile 0.4, IBKR 2026-12-04) · SI — / DTC 2.1 (FINRA 2026-11-13, pub 2026-11-27) · beta 2.69
          analyst: 0 changes last 10 sessions · Form 4: 2 buys / 5 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -21.0% · ret63 -43.4% · 52w pos 0.10 · flow pct universe 1 / self 53
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'HOOD': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'HOOD': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'HOOD': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
