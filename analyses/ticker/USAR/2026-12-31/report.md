```
USAR — 2026-12-31 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L2)   contracts 342 · hot-chain 21/21 · ADV $315,214,989 · ATM spread — (tier —)
B  Earnings ?  session 2027-03-29 [NOT CONFIRMED (X1 for 45d): finnhub ? = screener 2027-03-29 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 106.5 (own pct 86) · rv5_21 116.1 / c2c 132.5 · spread -9.6 / -26.0 · slope —
   prior prints: 5, median realized/implied 1.12 · S-C: fails F2; F6 fails at 1.065 · X1: no premium structure on this sheet
D  Range  1σ box to 2027-01-08 ±$0.86 (straddle 0.86, daily_contract tier 1) · 1σ 30d ±$1.96 · ATR14 0.80 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +5.0% (decile 0.7, IBKR 2026-12-31) · SI — / DTC 4.4 (FINRA 2026-12-15, pub 2026-12-29) · beta 3.45
          analyst: — changes last 10 sessions · Form 4: 2 buys / 1 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -11.5% · ret63 -53.3% · 52w pos 0.07 · flow pct universe 1 / self 6
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for USAR 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.finnhub (finnhub /calendar/earnings: no print scheduled on or after 2026-12-31), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 6.435 at 2027-01-29 with 5+ lots on both legs), events.earnings.date (finnhub /calendar/earnings: no print scheduled on or after 2026-12-31), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for USAR 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for USAR 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
