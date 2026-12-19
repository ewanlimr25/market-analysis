```
MARA — 2026-12-18 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 375 · hot-chain 21/21 · ADV $200,522,700 · ATM spread +2.1% (tier 1)
B  Earnings 2027-02-24 pre session 2027-02-24 [NOT CONFIRMED (X1 for 45d): finnhub 2027-02-24 = screener 2027-02-25 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 104.4 (own pct 83) · rv5_21 91.3 / c2c 130.9 · spread +13.1 / -26.5 · slope —
   prior prints: 4, median realized/implied 0.52 · S-C: fails F2; F6 fails at 1.044 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-31 ±$0.73 (straddle 0.73, daily_contract tier 1) · 1σ 30d ±$1.51 · ATR14 0.60 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.4% (decile 0.4, IBKR 2026-12-18) · SI — / DTC 3.2 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.25
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 1 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -23.2% · ret63 -62.0% · 52w pos 0.08 · flow pct universe 2 / self 20
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MARA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-02-24 bmo, screener 2027-02-25 unknown), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MARA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MARA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
