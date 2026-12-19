```
OKLO — 2026-12-18 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 504 · hot-chain 21/21 · ADV $179,110,064 · ATM spread — (tier —)
B  Earnings 2027-03-15 unknown session 2027-03-16 [confirmed: finnhub 2027-03-15 = screener 2027-03-16 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 81.0 (own pct 40) · rv5_21 76.8 / c2c 90.1 · spread +4.2 / -9.1 · slope —
   prior prints: 4, median realized/implied 0.94 · S-C: fails F6
D  Range  1σ box to 2026-12-31 ±$2.31 (straddle 2.31, daily_contract tier 2) · 1σ 30d ±$5.08 · ATR14 1.76 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.6% (decile 0.4, IBKR 2026-12-18) · SI — / DTC 4.3 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.29
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 20 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +0.4% · ret63 -45.5% · 52w pos 0.05 · flow pct universe 96 / self 82
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'OKLO': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 21.875 at 2027-01-15 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'OKLO': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'OKLO': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
