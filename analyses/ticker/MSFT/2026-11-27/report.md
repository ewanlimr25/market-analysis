```
MSFT — 2026-11-27 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 1,750 · hot-chain 21/21 · ADV $15,150,248,986 · ATM spread — (tier —)
B  Earnings 2027-01-26 unknown session 2027-01-27 [confirmed: finnhub 2027-01-26 = screener 2027-01-27 = yfinance ?] · ex-div — · expiries 2026-12-04, 2026-12-07 · FOMC 2026-12-09
C  Premium FAIR   iv30d 33.0 (own pct 69) · rv5_21 28.0 / c2c 36.8 · spread +5.0 / -3.8 · slope —
   prior prints: 3, median realized/implied 0.71 · S-C: fails F3; F6 passes at 0.330
D  Range  1σ box to ? ±$— (straddle —, —) · 1σ 30d ±$46.68 · ATR14 16.51 · GEX —, ZGL — (none 2026-11-27)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-11-27) · SI — / DTC 2.2 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.92
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 3 sells 30d · VIX 23.8 contango, PULLBACK/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -7.2% · ret63 -4.0% · 52w pos 0.68 · flow pct universe 100 / self 82
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MSFT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 493.38 at 2026-12-24 with 5+ lots on both legs), premium.slope (no live chain to read ATM IV from), range.straddle_front (no ATM call/put pair at 2026-12-04 carries a quote or a tier <= 2 print (the stored chain is absent )), range.box_1s_front (no front straddle to measure), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MSFT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MSFT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
