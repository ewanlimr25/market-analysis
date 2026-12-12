```
CRM — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 760 · hot-chain 21/21 · ADV $1,743,801,605 · ATM spread — (tier —)
B  Earnings 2027-02-23 post session 2027-02-24 [confirmed: finnhub 2027-02-23 = screener 2027-02-24 = yfinance ?] · ex-div 2026-12-17 · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium CHEAP   iv30d 40.9 (own pct 29) · rv5_21 35.8 / c2c 47.9 · spread +5.1 / -7.0 · slope —
   prior prints: 3, median realized/implied 0.47 · S-C: fails F3; F6 passes at 0.409
D  Range  1σ box to 2026-12-18 ±$8.05 (straddle 8.05, daily_contract tier 1) · 1σ 30d ±$19.30 · ATR14 8.74 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-11) · SI — / DTC 3.5 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.46
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 6 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -24.5% · ret63 -36.6% · 52w pos 0.15 · flow pct universe 0 / self 6
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'CRM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 164.595 at 2027-01-08 with 5+ lots on both legs), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'CRM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'CRM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
