```
NVDA — 2026-12-31 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 2,611 · hot-chain 21/21 · ADV $33,080,301,262 · ATM spread +1.7% (tier 1)
B  Earnings 2027-02-23 post session 2027-02-24 [confirmed: finnhub 2027-02-23 = screener 2027-02-24 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-11 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 50.9 (own pct 75) · rv5_21 38.2 / c2c 65.2 · spread +12.7 / -14.3 · slope —
   prior prints: 3, median realized/implied 0.35 · S-C: fails F3; F6 passes at 0.509
D  Range  1σ box to 2027-01-08 ±$8.20 (straddle 8.20, daily_contract tier 1) · 1σ 30d ±$19.67 · ATR14 7.43 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-31) · SI — / DTC 1.4 (FINRA 2026-12-15, pub 2026-12-29) · beta 2.44
          analyst: — changes last 10 sessions · Form 4: 0 buys / 7 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -13.9% · ret63 -41.6% · 52w pos 0.13 · flow pct universe 0 / self 23
G  Structures (expiry 2027-01-29)
   IB              95P+ 135P- 135C- 175C+                   credit 14.84  max loss 2,516.50  BE 120.16–149.84  P(in) 0.36  cost 11.02  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              95P+ 115P- 155C- 175C+                   credit 2.73  max loss 1,727.43  BE 112.27–157.73  P(in) 0.53  cost 6.89  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              135P- 135C-                              credit 15.47  max loss —  BE 119.53–150.47  P(in) 0.38  cost 8.99  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (no stored cboe_chain partition for NVDA 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for NVDA 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for NVDA 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
