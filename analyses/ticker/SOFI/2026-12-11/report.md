```
SOFI — 2026-12-11 — sheet-1.0 — E $100,000
A  CAN_PRICE   contracts 614 · hot-chain 21/21 · ADV $707,471,854 · ATM spread +4.4% (tier 1)
B  Earnings 2027-01-28 post session 2027-01-29 [confirmed: finnhub 2027-01-28 = screener 2027-01-29 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium FAIR   iv30d 53.4 (own pct 49) · rv5_21 44.2 / c2c 50.3 · spread +9.2 / +3.1 · slope —
   prior prints: 3, median realized/implied 1.16 · S-C: passes F1..F9
D  Range  1σ box to 2026-12-18 ±$0.85 (straddle 0.85, daily_contract tier 1) · 1σ 30d ±$1.95 · ATR14 0.68 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-11) · SI — / DTC 4.0 (FINRA 2026-11-13, pub 2026-11-27) · beta 2.10
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 1 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -21.7% · ret63 -27.8% · 52w pos 0.04 · flow pct universe 97 / self 74
G  Structures (expiry 2027-01-08)
   IB              9P+ 12.5P- 12.5C- 16.5C+                  —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-08 9P)
   IC              9P+ 11P- 14.5C- 16.5C+                    —  max loss —  BE —  P(touch) —  cost —  n=0  $—  (unpriced: 2027-01-08 9P)
   SS              12.5P- 12.5C-                            credit 1.53  max loss —  BE 10.97–14.03  P(in) 0.59  cost 3.28  n=0  $0  (ALLOW_UNDEFINED=0: measurement only)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'SOFI': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'SOFI': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'SOFI': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
