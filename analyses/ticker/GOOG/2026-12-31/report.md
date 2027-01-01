```
GOOG — 2026-12-31 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,151 · hot-chain 21/21 · ADV $5,506,106,412 · ATM spread +3.9% (tier 1)
B  Earnings 2027-02-02 post session 2027-02-03 [confirmed: finnhub 2027-02-02 = screener 2027-02-03 = yfinance ?] · ex-div — · expiries 2027-01-08, 2027-01-15 · FOMC 2027-01-27
C  Premium RICH   iv30d 35.0 (own pct 56) · rv5_21 21.5 / c2c 29.5 · spread +13.5 / +5.5 · slope —
   prior prints: 3, median realized/implied 1.66 · S-C: fails F3; F6 passes at 0.350
D  Range  1σ box to 2027-01-08 ±$10.65 (straddle 10.65, daily_contract tier 1) · 1σ 30d ±$27.85 · ATR14 7.85 · GEX —, ZGL — (none 2026-12-31)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-31) · SI — / DTC 2.7 (FINRA 2026-12-15, pub 2026-12-29) · beta 1.21
          analyst: — changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.7 contango, UPTREND
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -6.4% · ret63 -17.1% · 52w pos 0.15 · flow pct universe 100 / self 60
G  Structures (expiry 2027-01-29)
   IB              220P+ 280P- 280C- 330C+                  credit 20.68  max loss 3,932.05  BE 259.32–300.68  P(in) 0.47  cost 36.08  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              220P+ 250P- 305C- 330C+                  credit 3.71  max loss 2,628.74  BE 246.29–308.71  P(in) 0.67  cost 19.33  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              280P- 280C-                              credit 21.34  max loss —  BE 258.66–301.34  P(in) 0.48  cost 26.31  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (no stored cboe_chain partition for GOOG 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no option chain of that day to read ATM IV from), range.gex_total (no stored cboe_chain partition for GOOG 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), range.zero_gamma (no stored cboe_chain partition for GOOG 2026-12-31; the day's own gamma is in gamma.json, which stays off GitHub (findings market-analysis D45)), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
