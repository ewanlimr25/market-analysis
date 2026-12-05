```
GOOG — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 1,227 · hot-chain 21/21 · ADV $6,802,574,978 · ATM spread — (tier —)
B  Earnings 2027-02-02 post session 2027-02-03 [confirmed: finnhub 2027-02-02 = screener 2027-02-03 = yfinance ?] · ex-div 2026-12-07 · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 35.6 (own pct 63) · rv5_21 29.8 / c2c 41.8 · spread +5.8 / -6.2 · slope —
   prior prints: 3, median realized/implied 1.66 · S-C: fails F3; F6 passes at 0.356
D  Range  1σ box to 2026-12-11 ±$12.33 (straddle 12.33, daily_contract tier 1) · 1σ 30d ±$28.74 · ATR14 10.82 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-04) · SI — / DTC 2.3 (FINRA 2026-11-13, pub 2026-11-27) · beta 1.22
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -1.9% · ret63 -16.0% · 52w pos 0.15 · flow pct universe 100 / self 90
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'GOOG': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 281.6 at 2026-12-31 with 5+ lots on both legs), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'GOOG': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'GOOG': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
