```
MSFT — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 2,434 · hot-chain 21/21 · ADV $13,913,169,008 · ATM spread +2.1% (tier 1)
B  Earnings 2027-01-26 unknown session 2027-01-27 [confirmed: finnhub 2027-01-26 = screener 2027-01-27 = yfinance ?] · ex-div 2027-02-18 · expiries 2026-12-28, 2026-12-30 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 31.0 (own pct 44) · rv5_21 24.8 / c2c 37.5 · spread +6.2 / -6.5 · slope —
   prior prints: 3, median realized/implied 0.71 · S-C: fails F3; F6 passes at 0.310
D  Range  1σ box to 2026-12-28 ±$14.93 (straddle 14.93, daily_contract tier 2) · 1σ 30d ±$40.24 · ATR14 15.47 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-18) · SI — / DTC 2.8 (FINRA 2026-11-30, pub 2026-12-11) · beta 0.97
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -11.0% · ret63 -9.9% · 52w pos 0.49 · flow pct universe 100 / self 72
G  Structures (expiry 2027-01-15)
   IB              375P+ 455P- 455C- 530C+                  credit 30.22  max loss 4,978.07  BE 424.78–485.22  P(in) 0.53  cost 26.60  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              375P+ 415P- 490C- 530C+                  credit 5.99  max loss 3,401.43  BE 409.01–495.99  P(in) 0.71  cost 16.08  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              455P- 455C-                              credit 31.41  max loss —  BE 423.59–486.41  P(in) 0.55  cost 20.25  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'MSFT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'MSFT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'MSFT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
