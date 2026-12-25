```
NVDA — 2026-12-24 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 2,540 · hot-chain 21/21 · ADV $36,038,678,091 · ATM spread +2.1% (tier 1)
B  Earnings 2027-02-23 post session 2027-02-24 [confirmed: finnhub 2027-02-23 = screener 2027-02-24 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-04 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 45.9 (own pct 68) · rv5_21 42.0 / c2c 67.3 · spread +3.9 / -21.4 · slope —
   prior prints: 3, median realized/implied 0.35 · S-C: fails F3; F6 passes at 0.459
D  Range  1σ box to 2026-12-31 ±$6.05 (straddle 6.05, daily_contract tier 1) · 1σ 30d ±$18.66 · ATR14 8.59 · GEX —, ZGL — (none 2026-12-24)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-24) · SI — / DTC 1.0 (FINRA 2026-11-30, pub 2026-12-11) · beta 2.43
          analyst: — changes last 10 sessions · Form 4: 0 buys / 7 sells 30d · VIX 14.8 contango, UPTREND/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -8.7% · ret63 -37.0% · 52w pos 0.19 · flow pct universe 0 / self 50
G  Structures (expiry 2027-01-22)
   IB              105P+ 140P- 140C- 180C+                  credit 13.84  max loss 2,616.32  BE 126.16–153.84  P(in) 0.33  cost 13.46  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              105P+ 125P- 160C- 180C+                  credit 2.84  max loss 1,716.35  BE 122.16–162.84  P(in) 0.46  cost 8.14  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              140P- 140C-                              credit 14.53  max loss —  BE 125.47–154.53  P(in) 0.34  cost 9.80  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (no stored cboe_chain partition for NVDA 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for NVDA 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for NVDA 2026-12-24; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
