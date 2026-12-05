```
CRM — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 821 · hot-chain 21/21 · ADV $1,715,050,746 · ATM spread — (tier —)
B  Earnings 2027-02-23 post session 2027-02-24 [confirmed: finnhub 2027-02-23 = screener 2027-02-24 = yfinance ?] · ex-div 2026-12-17 · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium FAIR   iv30d 42.3 (own pct 37) · rv5_21 35.4 / c2c 47.1 · spread +6.9 / -4.8 · slope —
   prior prints: 3, median realized/implied 0.47 · S-C: fails F3; F6 passes at 0.423
D  Range  1σ box to 2026-12-11 ±$9.94 (straddle 9.94, daily_contract tier 1) · 1σ 30d ±$21.83 · ATR14 9.36 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-04) · SI — / DTC 3.5 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.44
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -20.6% · ret63 -30.5% · 52w pos 0.28 · flow pct universe 1 / self 6
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'CRM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 180.03 at 2026-12-31 with 5+ lots on both legs), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'CRM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'CRM': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
