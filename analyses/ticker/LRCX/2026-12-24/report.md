```
LRCX — 2026-12-24 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 697 · hot-chain 21/21 · ADV $2,309,498,103 · ATM spread — (tier —)
B  Earnings 2027-01-26 unknown session 2027-01-27 [confirmed: finnhub 2027-01-26 = screener 2027-01-27 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 57.3 (own pct 17) · rv5_21 48.2 / c2c 72.4 · spread +9.1 / -15.1 · slope —
   prior prints: 2, median realized/implied 1.65 · S-C: fails F3; F6 passes at 0.573
D  Range  1σ box to 2026-12-31 ±$9.48 (straddle 9.48, daily_contract tier 1) · 1σ 30d ±$29.43 · ATR14 12.61 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-24) · SI — / DTC 2.2 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.16
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -8.7% · ret63 -43.2% · 52w pos 0.03 · flow pct universe 1 / self 56
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (no stored cboe_chain partition for LRCX 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 179.15 at 2027-01-22 with 5+ lots on both legs), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for LRCX 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for LRCX 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
