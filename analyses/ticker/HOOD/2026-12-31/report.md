```
HOOD — 2026-12-31 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 915 · hot-chain 21/21 · ADV $1,247,996,426 · ATM spread +5.5% (tier 1)
B  Earnings 2027-02-08 post session 2027-02-09 [confirmed: finnhub 2027-02-08 = screener 2027-02-09 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium FAIR   iv30d 60.9 (own pct 24) · rv5_21 44.1 / c2c 64.2 · spread +16.8 / -3.3 · slope —
   prior prints: 3, median realized/implied 0.44 · S-C: fails F3; F6 passes at 0.609
D  Range  1σ box to 2027-01-08 ±$4.85 (straddle 4.85, daily_contract tier 1) · 1σ 30d ±$12.21 · ATR14 3.80 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-31) · SI — / DTC 2.2 (FINRA 2026-12-15, pub 2026-12-29) · beta 2.67
          analyst: — changes last 10 sessions · Form 4: 1 buys / 8 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -5.2% · ret63 -37.1% · 52w pos 0.13 · flow pct universe 99 / self 55
G  Structures (expiry 2027-01-29)
   IB              45P+ 70P- 70C- 95C+                      credit 9.48  max loss 1,551.91  BE 60.52–79.48  P(in) 0.53  cost 21.90  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              45P+ 58P- 82C- 95C+                      credit 1.87  max loss 1,112.57  BE 56.13–83.87  P(in) 0.72  cost 10.46  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              70P- 70C-                                credit 9.78  max loss —  BE 60.22–79.78  P(in) 0.55  cost 17.10  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (no stored cboe_chain partition for HOOD 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for HOOD 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for HOOD 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
