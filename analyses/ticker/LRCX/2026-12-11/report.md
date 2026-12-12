```
LRCX — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 856 · hot-chain 21/21 · ADV $2,584,697,520 · ATM spread — (tier —)
B  Earnings 2027-01-26 unknown session 2027-01-27 [confirmed: finnhub 2027-01-26 = screener 2027-01-27 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium CHEAP   iv30d 70.8 (own pct 60) · rv5_21 57.5 / c2c 87.2 · spread +13.3 / -16.4 · slope —
   prior prints: 2, median realized/implied 1.65 · S-C: fails F3; F6 passes at 0.708
D  Range  1σ box to 2026-12-18 ±$16.56 (straddle 16.56, daily_contract tier 1) · 1σ 30d ±$36.94 · ATR14 14.48 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-11) · SI — / DTC 2.1 (FINRA 2026-11-13, pub 2026-11-27) · beta 3.25
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -22.8% · ret63 -33.4% · 52w pos 0.10 · flow pct universe 5 / self 58
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'LRCX': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 181.98 at 2027-01-08 with 5+ lots on both legs), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'LRCX': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'LRCX': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
