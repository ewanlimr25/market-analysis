```
RDDT — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 834 · hot-chain 20/21 · ADV $423,321,646 · ATM spread +2.7% (tier 1)
B  Earnings 2027-02-03 post session 2027-02-04 [confirmed: finnhub 2027-02-03 = screener 2027-02-04 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium FAIR   iv30d 55.7 (own pct 10) · rv5_21 51.1 / c2c 43.7 · spread +4.6 / +12.0 · slope —
   prior prints: 3, median realized/implied 1.84 · S-C: passes F1..F9
D  Range  1σ box to 2026-12-31 ±$8.60 (straddle 8.60, daily_contract tier 1) · 1σ 30d ±$17.22 · ATR14 5.63 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-18) · SI — / DTC 5.0 (FINRA 2026-11-30, pub 2026-12-11) · beta 1.85
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 6 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 +14.6% · ret63 -32.1% · 52w pos 0.13 · flow pct universe 99 / self 85
G  Structures (expiry 2027-01-15)
   IB              75P+ 110P- 110C- 140C+                   credit 12.82  max loss 2,217.75  BE 97.18–122.82  P(in) 0.37  cost 17.92  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              75P+ 90P- 125C- 140C+                    credit 2.14  max loss 1,285.57  BE 87.86–127.14  P(in) 0.56  cost 12.55  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              110P- 110C-                              credit 13.47  max loss —  BE 96.53–123.47  P(in) 0.39  cost 11.95  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 champion IB [PASS] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'RDDT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'RDDT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'RDDT': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
