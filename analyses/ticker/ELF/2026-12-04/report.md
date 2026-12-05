```
ELF — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L3)   contracts 260 · hot-chain 0/21 · ADV $170,148,875 · ATM spread — (tier —)
B  Earnings 2027-02-02 unknown session 2027-02-03 [confirmed: finnhub 2027-02-02 = screener 2027-02-03 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 45.1 (own pct 2) · rv5_21 53.6 / c2c 51.3 · spread -8.5 / -6.2 · slope —
   prior prints: 3, median realized/implied 0.40 · S-C: fails F8; F6 passes at 0.451
D  Range  1σ box to 2026-12-11 ±$6.03 (straddle 6.03, daily_contract tier 2) · 1σ 30d ±$15.99 · ATR14 5.87 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.4% (decile 0.4, IBKR 2026-12-04) · SI — / DTC 2.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 1.21
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 4 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +8.8% · ret63 +12.7% · 52w pos 0.94 · flow pct universe 97 / self 82
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'ELF': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 123.655 at 2026-12-31 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'ELF': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'ELF': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
