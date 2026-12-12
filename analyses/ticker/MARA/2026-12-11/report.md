```
MARA — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 410 · hot-chain 21/21 · ADV $220,748,367 · ATM spread — (tier —)
B  Earnings 2027-02-24 pre session 2027-02-24 [NOT CONFIRMED (X1 for 45d): finnhub 2027-02-24 = screener 2027-02-25 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium CHEAP   iv30d 103.1 (own pct 86) · rv5_21 91.3 / c2c 124.2 · spread +11.8 / -21.1 · slope —
   prior prints: 4, median realized/implied 0.52 · S-C: fails F2; F6 fails at 1.031 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-18 ±$0.64 (straddle 0.64, daily_contract tier 1) · 1σ 30d ±$1.37 · ATR14 0.65 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.5% (decile 0.4, IBKR 2026-12-11) · SI — / DTC 2.5 (FINRA 2026-11-13, pub 2026-11-27) · beta 3.28
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 1 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -39.4% · ret63 -59.7% · 52w pos 0.02 · flow pct universe 2 / self 20
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MARA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 4.645 at 2027-01-08 with 5+ lots on both legs), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-02-24 bmo, screener 2027-02-25 unknown), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MARA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MARA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
