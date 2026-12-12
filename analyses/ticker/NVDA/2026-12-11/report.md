```
NVDA — 2026-12-11 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 3,261 · hot-chain 21/21 · ADV $50,179,796,390 · ATM spread +2.0% (tier 1)
B  Earnings 2027-02-23 post session 2027-02-24 [confirmed: finnhub 2027-02-23 = screener 2027-02-24 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-21 · no FOMC in 45d
C  Premium CHEAP   iv30d 59.5 (own pct 89) · rv5_21 53.6 / c2c 120.3 · spread +5.9 / -60.8 · slope —
   prior prints: 3, median realized/implied 0.35 · S-C: fails F3; F6 passes at 0.595
D  Range  1σ box to 2026-12-18 ±$9.70 (straddle 9.70, daily_contract tier 1) · 1σ 30d ±$21.73 · ATR14 10.09 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.3% (decile 0.2, IBKR 2026-12-11) · SI — / DTC 1.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 2.39
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 13 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -26.6% · ret63 -39.5% · 52w pos 0.03 · flow pct universe 0 / self 44
G  Structures (expiry 2027-01-08)
   IB              85P+ 125P- 125C- 170C+                    —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-08 85P)
   IC              85P+ 105P- 150C- 170C+                    —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-08 85P)
   SS              125P- 125C-                              credit 17.31  max loss —  BE 107.69–142.31  P(in) 0.48  cost 11.15  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'NVDA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'NVDA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'NVDA': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
