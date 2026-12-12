```
ELF — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L3)   contracts 229 · hot-chain 0/21 · ADV $151,264,190 · ATM spread — (tier —)
B  Earnings 2027-02-02 unknown session 2027-02-03 [confirmed: finnhub 2027-02-02 = screener 2027-02-03 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium CHEAP   iv30d 49.3 (own pct 14) · rv5_21 43.3 / c2c 54.4 · spread +6.0 / -5.1 · slope —
   prior prints: 3, median realized/implied 0.40 · S-C: fails F8; F6 passes at 0.493
D  Range  1σ box to 2026-12-18 ±$10.89 (straddle 10.89, daily_contract tier 2) · 1σ 30d ±$16.25 · ATR14 5.95 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-11) · SI — / DTC 2.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 1.27
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 4 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -3.0% · ret63 +18.8% · 52w pos 0.83 · flow pct universe 94 / self 72
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'ELF': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 114.94 at 2027-01-08 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'ELF': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'ELF': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
