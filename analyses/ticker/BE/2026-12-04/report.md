```
BE — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 1,297 · hot-chain 21/21 · ADV $3,426,271,473 · ATM spread +6.6% (tier 1)
B  Earnings 2027-02-03 post session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 90.0 (own pct 49) · rv5_21 92.6 / c2c 153.7 · spread -2.6 / -63.7 · slope —
   prior prints: 3, median realized/implied 0.65 · S-C: fails F3; F6 fails at 0.900
D  Range  1σ box to 2026-12-11 ±$23.69 (straddle 23.69, daily_contract tier 1) · 1σ 30d ±$55.62 · ATR14 21.19 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-04) · SI — / DTC 1.1 (FINRA 2026-11-13, pub 2026-11-27) · beta 4.20
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 3 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +7.5% · ret63 -14.8% · 52w pos 0.51 · flow pct universe 94 / self 45
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'BE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'BE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'BE': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
