```
FSLR — 2026-12-18 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 439 · hot-chain 20/21 · ADV $378,507,461 · ATM spread — (tier —)
B  Earnings 2027-02-22 post session 2027-02-23 [confirmed: finnhub 2027-02-22 = screener 2027-02-23 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 46.4 (own pct 4) · rv5_21 44.0 / c2c 55.3 · spread +2.4 / -8.9 · slope —
   prior prints: 3, median realized/implied 0.38 · S-C: fails F8; F6 passes at 0.464
D  Range  1σ box to 2026-12-31 ±$10.16 (straddle 10.16, daily_contract tier 2) · 1σ 30d ±$19.88 · ATR14 7.57 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-18) · SI — / DTC 4.0 (FINRA 2026-11-30, pub 2026-12-11) · beta 1.47
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -1.0% · ret63 -25.2% · 52w pos 0.08 · flow pct universe 4 / self 44
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'FSLR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 149.48 at 2027-01-15 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'FSLR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'FSLR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
