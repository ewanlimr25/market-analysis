```
FSLR — 2026-12-11 — sheet-1.0 — E $100,000
A  CANNOT_PRICE (L6)   contracts 447 · hot-chain 20/21 · ADV $398,157,541 · ATM spread — (tier —)
B  Earnings 2027-02-22 post session 2027-02-23 [confirmed: finnhub 2027-02-22 = screener 2027-02-23 = yfinance ?] · ex-div — · expiries 2026-12-18, 2026-12-24 · no FOMC in 45d
C  Premium CHEAP   iv30d 51.4 (own pct 28) · rv5_21 44.2 / c2c 56.5 · spread +7.2 / -5.1 · slope —
   prior prints: 3, median realized/implied 0.38 · S-C: fails F8; F6 passes at 0.514
D  Range  1σ box to 2026-12-18 ±$9.71 (straddle 9.71, daily_contract tier 2) · 1σ 30d ±$21.30 · ATR14 7.91 · GEX —, ZGL — (none 2026-12-11)
E  Flags  borrow +0.3% (decile 0.3, IBKR 2026-12-11) · SI — / DTC 2.6 (FINRA 2026-11-13, pub 2026-11-27) · beta 1.48
          analyst: 0 changes last 10 sessions · Form 4: 0 buys / 0 sells 30d · VIX 23.2 contango, PULLBACK
F  Direction: no input on this sheet has a measured directional edge at 1–4 weeks; the engine emits none.
   context: ret21 -18.8% · ret63 -30.2% · 52w pos 0.04 · flow pct universe 95 / self 45
G  Structures: none (CANNOT_PRICE)
H  Ledger: no row (CANNOT_PRICE or unpriced)
nulls: chain (cboe fetch failed: cboe_chain fetch failed for 'FSLR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), short_interest.short_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), earnings_dates.yfinance (yfinance calendar: Too Many Requests. Rate limited. Try after a while.), analyst (yfinance upgrades_downgrades: Too Many Requests. Rate limited. Try after a while.), liquidity.atm_spread (no ATM pair within 2.5% of 144.535 at 2027-01-08 with 5+ lots on both legs), events.ex_div (screener next_dividend_date is not a date: 'NaT'), premium.slope (no live chain to read ATM IV from), range.gex_total (cboe fetch failed: cboe_chain fetch failed for 'FSLR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), range.zero_gamma (cboe fetch failed: cboe_chain fetch failed for 'FSLR': HTTP Error 403: Forbidden; yfinance option_chain: Too Many Requests. Rate limited. Try after a while.), flags.si.pct_float (fz is not on PATH; yfinance info shortPercentOfFloat: Too Many Requests. Rate limited. Try after a while.), flags.x5 (X5 cannot fire on a missing short float: it is unevaluated, not passed)
```
