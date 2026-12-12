```
BABA — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 755 · hot-chain 21/21 · ADV $994,315,467 · ATM spread — (tier —)
B  Earnings 2027-03-17 unknown session 2027-03-18 [confirmed: finnhub 2027-03-17 = screener 2027-03-18 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium FAIR   iv30d 43.0 (own pct 45) · rv5_21 25.2 / c2c 45.7 · spread +17.8 / -2.7 · slope —
   prior prints: 4, median realized/implied 0.89 · S-C: fails F3; F6 passes at 0.430
D  Range  1σ box to 2026-12-18 ±$4.08 (straddle 4.08, daily_contract tier 1) · 1σ 30d ±$10.75 · ATR14 3.05 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-11) · SI — / DTC 3.1 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.98
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -14.1% · ret63 -20.2% · 52w pos 0.06 · flow pct universe 1 / self 42
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'BABA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 87.23 at 2027-01-08 with 5+ lots on both legs), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'BABA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'BABA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
