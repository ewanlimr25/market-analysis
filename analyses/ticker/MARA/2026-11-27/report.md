```
MARA — 2026-11-27 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 376 · hot-chain 21/21 · ADV $261,511,868 · ATM spread — (tier —)
B  Earnings 2027-02-24 pre session 2027-02-24 [NOT CONFIRMED (X1 for 45d): finnhub 2027-02-24 = screener 2027-02-25 = yfinance ?] · ex-div — · expiries 2026-12-04, 2026-12-11 · FOMC 2026-12-09
C  Premium CHEAP   iv30d 108.2 (own pct 93) · rv5_21 88.9 / c2c 122.0 · spread +19.3 / -13.8 · slope —
   prior prints: 4, median realized/implied 0.52 · S-C: fails F2; F6 fails at 1.082 · X1: no premium structure on this sheet
D  Range  1σ box to ? ±$— (straddle —, —) · 1σ 30d ±$1.74 · ATR14 0.70 · GEX —, ZGL — (none 2026-11-27)
E  Flags  borrow +0.5% (decile 0.4, IBKR 2026-11-27) · SI — / DTC 2.5 (FINRA 2026-11-13, pub 2026-11-27) · beta 3.21
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 1 sells 30d · VIX 23.8 contango, PULLBACK/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -23.9% · ret63 -47.6% · 52w pos 0.06 · flow pct universe 6 / self 37
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MARA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 5.595 at 2026-12-24 with 5+ lots on both legs), events.earnings.confirmed (the earnings sources disagree on the session: finnhub 2027-02-24 bmo, screener 2027-02-25 unknown), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.straddle_front (no ATM call/put pair at 2026-12-04 carries a quote or a tier <= 2 print (the stored chain is absent )), range.box_1s_front (no front straddle to measure), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MARA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MARA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
