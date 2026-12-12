```
NBIS — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 1,660 · hot-chain 21/21 · ADV $3,009,765,729 · ATM spread — (tier —)
B  Earnings 2027-02-10 unknown session 2027-02-11 [confirmed: finnhub 2027-02-10 = screener 2027-02-11 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium CHEAP   iv30d 111.8 (own pct 61) · rv5_21 98.1 / c2c 152.0 · spread +13.7 / -40.2 · slope —
   prior prints: 3, median realized/implied 1.65 · S-C: fails F6
D  Range  1σ box to 2026-12-18 ±$11.94 (straddle 11.94, daily_contract tier 1) · 1σ 30d ±$27.01 · ATR14 12.90 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-11) · SI — / DTC 1.7 (FINRA 2026-11-13, pub 2026-11-27) · beta 4.11
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 10 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -45.5% · ret63 -60.3% · 52w pos 0.05 · flow pct universe 98 / self 52
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'NBIS': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 84.28 at 2027-01-08 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'NBIS': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'NBIS': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
