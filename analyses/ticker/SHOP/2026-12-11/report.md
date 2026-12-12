```
SHOP — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 679 · hot-chain 20/21 · ADV $1,751,110,049 · ATM spread — (tier —)
B  Earnings 2027-02-09 post session 2027-02-10 [confirmed: finnhub 2027-02-09 = screener 2027-02-10 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium CHEAP   iv30d 55.3 (own pct 44) · rv5_21 46.7 / c2c 66.8 · spread +8.6 / -11.5 · slope —
   prior prints: 3, median realized/implied 1.47 · S-C: fails F3; F6 passes at 0.553
D  Range  1σ box to 2026-12-18 ±$10.15 (straddle 10.15, daily_contract tier 2) · 1σ 30d ±$25.60 · ATR14 8.97 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.3% (decile 0.2, IBKR 2026-12-11) · SI — / DTC 1.8 (FINRA 2026-11-13, pub 2026-11-27) · beta 1.68
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +8.1% · ret63 +20.5% · 52w pos 0.77 · flow pct universe 99 / self 94
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'SHOP': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 161.45 at 2027-01-08 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SHOP': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SHOP': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
