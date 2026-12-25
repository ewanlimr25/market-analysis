```
PDD — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L3)   contracts 232 · hot-chain 21/21 · ADV $654,109,605 · ATM spread — (tier —)
B  Earnings ?  session 2027-03-24 [NOT CONFIRMED (X1 for 45d): finnhub ? = screener 2027-03-24 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 28.9 (own pct 6) · rv5_21 24.0 / c2c 34.8 · spread +4.9 / -5.9 · slope —
   prior prints: 5, median realized/implied 1.82 · S-C: fails F3; F6 fails at 0.289 · X1: no premium structure on this sheet
D  Range  1σ box to 2026-12-31 ±$2.35 (straddle 2.35, daily_contract tier 1) · 1σ 30d ±$7.47 · ATR14 2.58 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-24) · SI — / DTC 2.5 (FINRA 2026-11-30, pub 2026-12-11) · beta 0.45
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +3.3% · ret63 +16.2% · 52w pos 0.34 · flow pct universe 6 / self 40
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for PDD 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-24), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 90.13 at 2027-01-22 with 5+ lots on both legs), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-24), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for PDD 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for PDD 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
