```
SMR — 2026-12-18 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 223 · hot-chain 21/21 · ADV $103,033,314 · ATM spread — (tier —)
B  Earnings 2027-02-24 post session 2027-02-25 [confirmed: finnhub 2027-02-24 = screener 2027-02-25 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium FAIR   iv30d 98.1 (own pct 67) · rv5_21 86.1 / c2c 100.7 · spread +12.0 / -2.6 · slope —
   prior prints: 2, median realized/implied 0.07 · S-C: fails F2; F6 fails at 0.981
D  Range  1σ box to 2026-12-31 ±$0.43 (straddle 0.43, daily_contract tier 2) · 1σ 30d ±$0.87 · ATR14 0.35 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.5% (decile 0.4, IBKR 2026-12-18) · SI — / DTC 3.4 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.30
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -20.7% · ret63 -64.7% · 52w pos 0.03 · flow pct universe 94 / self 83
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'SMR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 3.105 at 2027-01-15 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SMR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SMR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
