```
NVDA — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 3,072 · hot-chain 21/21 · ADV $46,855,284,896 · ATM spread +0.8% (tier 1)
B  Earnings 2027-02-23 post session 2027-02-24 [confirmed: finnhub 2027-02-23 = screener 2027-02-24 = yfinance ?] · ex-div — · expiries 2026-12-28, 2026-12-30 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 51.0 (own pct 77) · rv5_21 50.8 / c2c 127.9 · spread +0.2 / -76.9 · slope —
   prior prints: 3, median realized/implied 0.35 · S-C: fails F3; F6 passes at 0.510
D  Range  1σ box to 2026-12-28 ±$8.47 (straddle 8.47, daily_contract tier 1) · 1σ 30d ±$20.65 · ATR14 9.45 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-18) · SI — / DTC 1.0 (FINRA 2026-11-30, pub 2026-12-11) · beta 2.43
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 19 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -6.5% · ret63 -37.9% · 52w pos 0.18 · flow pct universe 0 / self 7
G  Structures (expiry 2027-01-15)
   IB              100P+ 140P- 140C- 180C+                  credit 14.81  max loss 2,518.81  BE 125.19–154.81  P(in) 0.36  cost 7.15  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              100P+ 120P- 160C- 180C+                  credit 2.77  max loss 1,722.72  BE 117.23–162.77  P(in) 0.53  cost 4.29  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              140P- 140C-                              credit 15.83  max loss —  BE 124.17–155.83  P(in) 0.38  cost 5.15  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'NVDA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'NVDA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'NVDA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
