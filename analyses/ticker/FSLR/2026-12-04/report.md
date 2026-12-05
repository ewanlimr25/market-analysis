```
FSLR — 2026-12-04 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 444 · hot-chain 21/21 · ADV $495,273,234 · ATM spread — (tier —)
B  Earnings 2027-02-22 post session 2027-02-23 [confirmed: finnhub 2027-02-22 = screener 2027-02-23 = yfinance ?] · ex-div — · expiries 2026-12-11, 2026-12-18 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 53.7 (own pct 34) · rv5_21 49.7 / c2c 59.2 · spread +4.0 / -5.5 · slope —
   prior prints: 3, median realized/implied 0.38 · S-C: fails F8; F6 passes at 0.537
D  Range  1σ box to 2026-12-11 ±$9.11 (straddle 9.11, daily_contract tier 1) · 1σ 30d ±$23.04 · ATR14 8.50 · GEX —, ZGL — (none 2026-12-04)
E  Flags  borrow +0.4% (decile 0.3, IBKR 2026-12-04) · SI — / DTC 2.6 (FINRA 2026-11-13, pub 2026-11-27) · beta 1.53
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 21.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -23.1% · ret63 -26.8% · 52w pos 0.07 · flow pct universe 2 / self 37
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'FSLR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 149.67 at 2026-12-31 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'FSLR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'FSLR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
