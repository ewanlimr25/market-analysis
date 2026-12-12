```
XOM — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 558 · hot-chain 21/21 · ADV $2,224,339,510 · ATM spread — (tier —)
B  Earnings 2027-01-28 unknown session 2027-01-29 [confirmed: finnhub 2027-01-28 = screener 2027-01-29 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium FAIR   iv30d 26.7 (own pct 8) · rv5_21 18.3 / c2c 27.5 · spread +8.4 / -0.8 · slope —
   prior prints: 3, median realized/implied 0.46 · S-C: fails F3; F6 fails at 0.267
D  Range  1σ box to 2026-12-18 ±$5.07 (straddle 5.07, daily_contract tier 1) · 1σ 30d ±$11.67 · ATR14 3.77 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-11) · SI — / DTC 2.8 (FINRA 2026-11-13, pub 2026-11-27) · beta -0.46
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -8.5% · ret63 -7.6% · 52w pos 0.51 · flow pct universe 0 / self 1
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'XOM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 152.49 at 2027-01-08 with 5+ lots on both legs), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'XOM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'XOM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
