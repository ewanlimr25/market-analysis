```
SMH — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 1,312 · hot-chain 21/21 · ADV $4,114,594,715 · ATM spread — (tier —)
B  Earnings ?  session ? [NOT CONFIRMED (X1 for 45d): finnhub ? = screener ? = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-04 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 38.7 (own pct 44) · rv5_21 36.1 / c2c 58.5 · spread +2.6 / -19.8 · slope —
   prior prints: 0, median realized/implied — · S-C: fails F1; F6 passes at 0.387
D  Range  1σ box to 2026-12-31 ±$17.81 (straddle 17.81, daily_contract tier 2) · 1σ 30d ±$49.78 · ATR14 22.10 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.7% (decile 0.4, IBKR 2026-12-24) · SI — / DTC 1.2 (FINRA 2026-11-30, pub 2026-12-11) · beta 2.52
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +5.1% · ret63 -26.0% · 52w pos 0.28 · flow pct universe 100 / self 85
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: earnings_events (no earnings_events rows for SMH), earnings_history (no earnings_history rows for SMH), chain (no stored cboe_chain partition for SMH 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-24), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 448.705 at 2027-01-22 with 5+ lots on both legs), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-24), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for SMH 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for SMH 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
