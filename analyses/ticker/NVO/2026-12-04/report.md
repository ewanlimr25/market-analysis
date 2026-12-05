```
NVO — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 326 · hot-chain 21/21 · ADV $467,768,116 · ATM spread — (tier —)
B  Earnings 2027-02-01 post session 2027-02-02 [NOT CONFIRMED (X1 for 45d): finnhub 2027-02-01 = screener 2027-02-03 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium FAIR   iv30d 33.5 (own pct 33) · rv5_21 20.3 / c2c 32.7 · spread +13.2 / +0.8 · slope —
   prior prints: 3, median realized/implied 0.33 · S-C: fails F3; F6 passes at 0.335 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-11 ±$1.66 (straddle 1.66, daily_contract tier 1) · 1σ 30d ±$3.96 · ATR14 1.07 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-04) · SI — / DTC 3.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.89
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -2.3% · ret63 -11.5% · 52w pos 0.21 · flow pct universe 1 / self 13
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'NVO': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 41.23 at 2026-12-31 with 5+ lots on both legs), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-02-01 amc, screener 2027-02-03 unknown), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'NVO': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'NVO': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
