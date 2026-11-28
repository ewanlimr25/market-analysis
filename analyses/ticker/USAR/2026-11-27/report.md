```
USAR — 2026-11-27 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 287 · hot-chain 21/21 · ADV $140,342,566 · ATM spread — (tier —)
B  Earnings ?  session 2027-03-29 [NOT CONFIRMED (X1 for 45d): finnhub ? = screener 2027-03-29 = yfinance ?] · ex-div — · expiries 2026-12-04, 2026-12-11 · FOMC 2026-12-09
C  Premium FAIR   iv30d 107.9 (own pct 95) · rv5_21 92.2 / c2c 107.5 · spread +15.7 / +0.4 · slope —
   prior prints: 5, median realized/implied 1.12 · S-C: fails F2; F6 fails at 1.079 · X1: no premium structure on this sheet
D  Range  1σ box to ? ±$— (straddle —, —) · 1σ 30d ±$2.07 · ATR14 0.81 · GEX —, ZGL — (none 2026-11-27)
E  Flags  borrow +5.3% (decile 0.7, IBKR 2026-11-27) · SI — / DTC 3.4 (FINRA 2026-11-13, pub 2026-11-27) · beta 3.49
          analyst: 0 changes last 10 sessions · Form 4: 3 buys / 0 sells 30d · VIX 23.8 contango, PULLBACK/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -36.0% · ret63 -62.7% · 52w pos 0.03 · flow pct universe 92 / self 53
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'USAR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-11-27), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 6.7004 at 2026-12-24 with 5+ lots on both legs), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-11-27), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.straddle_front (no ATM call/put pair at 2026-12-04 carries a quote or a tier <= 2 print (the stored chain is absent )), range.box_1s_front (no front straddle to measure), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'USAR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'USAR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
