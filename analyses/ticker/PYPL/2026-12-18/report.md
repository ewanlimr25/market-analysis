```
PYPL — 2026-12-18 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 366 · hot-chain 21/21 · ADV $582,286,245 · ATM spread +7.8% (tier 1)
B  Earnings 2027-02-01 post session 2027-02-02 [confirmed: finnhub 2027-02-01 = screener 2027-02-02 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 28.4 (own pct 9) · rv5_21 25.4 / c2c 36.4 · spread +3.0 / -8.0 · slope —
   prior prints: 3, median realized/implied 0.56 · S-C: fails F3; F6 fails at 0.284
D  Range  1σ box to 2026-12-31 ±$2.09 (straddle 2.09, daily_contract tier 2) · 1σ 30d ±$4.51 · ATR14 1.67 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.3% (decile 0.2, IBKR 2026-12-18) · SI — / DTC 2.9 (FINRA 2026-11-30, pub 2026-12-11) · beta 0.89
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 4 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -4.4% · ret63 +5.2% · 52w pos 0.70 · flow pct universe 9 / self 42
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'PYPL': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'PYPL': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'PYPL': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
