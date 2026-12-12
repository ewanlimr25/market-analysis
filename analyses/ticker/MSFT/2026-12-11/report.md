```
MSFT — 2026-12-11 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 2,269 · hot-chain 21/21 · ADV $13,287,021,723 · ATM spread +4.7% (tier 1)
B  Earnings 2027-01-26 unknown session 2027-01-27 [confirmed: finnhub 2027-01-26 = screener 2027-01-27 = yfinance ?] · ex-div 2027-02-18 · expiries 2026-12-18, 2026-12-21 · no FOMC in 45d
C  Premium RICH   iv30d 35.9 (own pct 79) · rv5_21 25.2 / c2c 31.8 · spread +10.7 / +4.1 · slope —
   prior prints: 3, median realized/implied 0.71 · S-C: fails F3; F6 passes at 0.359
D  Range  1σ box to 2026-12-18 ±$18.95 (straddle 18.95, daily_contract tier 1) · 1σ 30d ±$45.27 · ATR14 15.93 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.2% (decile 0.1, IBKR 2026-12-11) · SI — / DTC 2.2 (FINRA 2026-11-13, pub 2026-11-27) · beta 0.94
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -15.6% · ret63 -13.0% · 52w pos 0.43 · flow pct universe 100 / self 90
G  Structures (expiry 2027-01-08)
   IB              350P+ 440P- 440C- 525C+                  credit 33.54  max loss 5,646.47  BE 406.46–473.54  P(in) 0.62  cost 61.92  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              350P+ 395P- 485C- 525C+                   —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-08 395P)
   SS              440P- 440C-                              credit 34.66  max loss —  BE 405.34–474.66  P(in) 0.64  cost 48.88  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MSFT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MSFT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MSFT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
