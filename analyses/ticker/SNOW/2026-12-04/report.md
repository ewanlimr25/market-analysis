```
SNOW — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 875 · hot-chain 21/21 · ADV $1,611,611,351 · ATM spread — (tier —)
B  Earnings 2027-02-23 post session 2027-02-24 [confirmed: finnhub 2027-02-23 = screener 2027-02-24 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 53.2 (own pct 27) · rv5_21 47.3 / c2c 60.0 · spread +5.9 / -6.8 · slope —
   prior prints: 3, median realized/implied 1.44 · S-C: fails F3; F6 passes at 0.532
D  Range  1σ box to 2026-12-11 ±$21.54 (straddle 21.54, daily_contract tier 2) · 1σ 30d ±$44.69 · ATR14 17.20 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-04) · SI — / DTC 3.7 (FINRA 2026-11-13, pub 2026-11-27) · beta 1.44
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 58 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +0.9% · ret63 -13.0% · 52w pos 0.66 · flow pct universe 100 / self 98
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'SNOW': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 293.04 at 2026-12-31 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SNOW': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SNOW': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
