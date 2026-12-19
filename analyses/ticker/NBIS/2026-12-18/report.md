```
NBIS — 2026-12-18 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 1,376 · hot-chain 21/21 · ADV $2,592,352,652 · ATM spread +2.8% (tier 1)
B  Earnings 2027-02-10 unknown session 2027-02-11 [confirmed: finnhub 2027-02-10 = screener 2027-02-11 = yfinance ?] · ex-div — · expiries 2026-12-31, 2027-01-08 · FOMC 2027-01-27
C  Premium CHEAP   iv30d 92.2 (own pct 33) · rv5_21 91.4 / c2c 145.4 · spread +0.8 / -53.2 · slope —
   prior prints: 3, median realized/implied 1.65 · S-C: fails F3; F6 fails at 0.922
D  Range  1σ box to 2026-12-31 ±$13.88 (straddle 13.88, daily_contract tier 1) · 1σ 30d ±$28.07 · ATR14 11.50 · GEX —, ZGL — (none 2026-12-18)
E  Flags  borrow +0.5% (decile 0.4, IBKR 2026-12-18) · SI — / DTC 1.7 (FINRA 2026-11-30, pub 2026-12-11) · beta 3.98
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 2 sells 30d · VIX 17.4 contango, CHOP/REBOUND-THRUST
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -0.7% · ret63 -54.4% · 52w pos 0.14 · flow pct universe 100 / self 72
G  Structures (expiry 2027-01-15)
   IB              50P+ 105P- 105C- 160C+                   credit 20.39  max loss 3,460.85  BE 84.61–125.39  P(in) 0.42  cost 26.06  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   IC              50P+ 80P- 135C- 160C+                    credit 3.63  max loss 2,636.81  BE 76.37–138.63  P(in) 0.60  cost 15.11  n=0  $0  (max loss exceeds 0.5% of E at one contract)
   SS              105P- 105C-                              credit 21.45  max loss —  BE 83.55–126.45  P(in) 0.44  cost 19.12  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: sheet-1.0 exploration IB [F3] written
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'NBIS': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'NBIS': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'NBIS': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
