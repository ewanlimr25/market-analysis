```
LRCX — 2026-12-18 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 792 · hot-chain 21/21 · ADV $2,710,251,342 · ATM spread — (tier —)
B  Earnings 2027-01-26 unknown session 2027-01-27 [confirmed: finnhub 2027-01-26 = screener 2027-01-27 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 58.1 (own pct 21) · rv5_21 55.4 / c2c 94.5 · spread +2.7 / -36.4 · slope —
   prior prints: 2, median realized/implied 1.65 · S-C: fails F3; F6 passes at 0.581
D  Range  1σ box to 2026-12-31 ±$15.93 (straddle 15.93, daily_contract tier 2) · 1σ 30d ±$32.84 · ATR14 13.82 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-18) · SI — / DTC 2.2 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.18
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -6.8% · ret63 -34.8% · 52w pos 0.13 · flow pct universe 0 / self 23
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'LRCX': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 197.18 at 2027-01-15 with 5+ lots on both legs), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'LRCX': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'LRCX': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
