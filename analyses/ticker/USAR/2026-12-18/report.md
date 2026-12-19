```
USAR — 2026-12-18 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 291 · hot-chain 21/21 · ADV $139,034,116 · ATM spread +4.6% (tier 1)
B  Earnings ?  session 2027-03-29 [NOT CONFIRMED (X1 for 45d): finnhub ? = screener 2027-03-29 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 103.5 (own pct 82) · rv5_21 93.5 / c2c 130.0 · spread +10.0 / -26.5 · slope —
   prior prints: 5, median realized/implied 1.12 · S-C: fails F2; F6 fails at 1.035 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-31 ±$0.68 (straddle 0.68, daily_contract tier 1) · 1σ 30d ±$1.51 · ATR14 0.74 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +6.9% (decile 0.8, IBKR 2026-12-18) · SI — / DTC 3.7 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.50
          analyst: 0 changes last 10 sessions · Form 4: 2 buys / 1 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -22.4% · ret63 -69.7% · 52w pos 0.03 · flow pct universe 82 / self 48
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'USAR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-18), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-18), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'USAR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'USAR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
