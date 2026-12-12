# S-A daily — 2026-12-09 (off)

Preflight: WARN — prices.parquet ends 2026-12-04, BEFORE the 2026-12-09 trade date -- any lane reading it gets a stale regime/factor read. Rebuild: python3 scripts/truthset/build_prices.py; returns.parquet ends 2026-12-04, BEFORE the 2026-12-09 trade date -- any lane reading it gets a stale regime/factor read. Rebuild: python3 scripts/truthset/build_returns.py; features.parquet ends 2026-12-04, BEFORE the 2026-12-09 trade date -- any lane reading it gets a stale regime/factor read. Rebuild: python3 scripts/truthset/build_features.py

## Tonight's candidates (0)
_no event tonight clears the filters._

## Suppressed (28)
| ticker | variant | first_fail |
|---|---|---|
| ADBE | A1 | F3 |
| ADBE | A2 | F3 |
| ASYS | A1 | F3 |
| ASYS | A2 | F3 |
| AVGO | A1 | F3 |
| AVGO | A2 | F3 |
| BIRK | A1 | F6 |
| BIRK | A2 | F6 |
| CIEN | A1 | F6 |
| CIEN | A2 | F6 |
| DAKT | A1 | F3 |
| DAKT | A2 | F3 |
| FEIM | A1 | F3 |
| FEIM | A2 | F3 |
| HOFT | A1 | F3 |
| HOFT | A2 | F3 |
| JACK | A1 | F3 |
| JACK | A2 | F3 |
| LOVE | A1 | F3 |
| LOVE | A2 | F3 |
| MTN | A1 | F6 |
| MTN | A2 | F6 |
| OXM | A1 | F3 |
| OXM | A2 | F3 |
| UEC | A1 | F2 |
| UEC | A2 | F2 |
| VRA | A1 | F2 |
| VRA | A2 | F2 |

## Exploration book tonight (8; one contract per structure for every priceable event, filters ignored, first failing filter recorded)
| ticker | structure | expiry | k | credit_entry | credit_net_pct | risk_usd | gate_verdict |
|---|---|---|---|---|---|---|---|
| ADBE | SS | 2026-12-11T00:00:00.000 | 207.50 | 19.95 | +9.30% | 4,940.52 | F3 |
| BIRK | SS | 2026-12-18T00:00:00.000 | 32.50 | 3.46 | +9.35% | 785.29 | F6 |
| BIRK | IC | 2026-12-18T00:00:00.000 | 32.50 | 3.25 | +8.48% | 425.34 | F6 |
| CIEN | SS | 2026-12-11T00:00:00.000 | 262.50 | 33.66 | +11.30% | 11,026.25 | F6 |
| CIEN | IC | 2026-12-11T00:00:00.000 | 262.50 | 33.29 | +11.10% | 6,421.19 | F6 |
| MTN | SS | 2026-12-18T00:00:00.000 | 135.00 | 10.07 | +6.95% | 2,488.22 | F6 |
| MTN | IC | 2026-12-18T00:00:00.000 | 135.00 | 9.43 | +6.35% | 1,557.42 | F6 |
| UEC | SS | 2026-12-11T00:00:00.000 | 6.00 | 0.44 | +6.09% | 244.73 | F2 |

## Graded today (12)
| ticker | variant | structure | role | net_pct | net_usd | exit_tier_max | model_exit |
|---|---|---|---|---|---|---|---|
| LULU | A1 | SS | champion | +5.05% | 484.90 | 1 | no |
| CHWY | A1 | SS | champion | -17.19% | -353.70 | 1 | no |
| LULU | A2 | SS | champion | +5.05% | 484.90 | 1 | no |
| CHWY | A2 | SS | champion | -17.19% | -353.70 | 1 | no |
| AVAV | A1 | SS | exploration | -13.54% | -1,417.33 | 1 | no |
| CASY | A1 | SS | exploration | -0.01% | -5.05 | 1 | no |
| CHWY | A1 | SS | exploration | -17.19% | -353.70 | 1 | no |
| CPB | A1 | SS | exploration | -1.41% | -32.20 | 1 | no |
| LULU | A1 | SS | exploration | +5.05% | 484.90 | 1 | no |
| PLAB | A1 | SS | exploration | -4.56% | -115.52 | 1 | no |
| SNPS | A1 | SS | exploration | -0.37% | -154.14 | 1 | no |
| SNPS | A1 | IC | exploration | -0.59% | -248.76 | 2 | no |

## Season to date (forward ledger)
| policy_id | role | variant | structure | n | dates | mean_net_pct | t | net_usd_total |
|---|---|---|---|---|---|---|---|---|
| sa-1.0 | champion | A1 | IC | 4 | 3 | -2.95% | -2.29 | -807.83 |
| sa-1.0 | champion | A1 | SS | 7 | 4 | -2.82% | -1.65 | -238.95 |
| sa-1.0 | champion | A2 | IC | 3 | 3 | -3.35% | -1.98 | -728.21 |
| sa-1.0 | champion | A2 | SS | 5 | 4 | -4.18% | -2.99 | -520.37 |
| sa-1.0 | exploration | A1 | IC | 12 | 5 | -1.41% | -2.13 | -181.50 |
| sa-1.0 | exploration | A1 | SS | 37 | 5 | -1.82% | -2.29 | -1,084.80 |

Ledger: emitted 0 (skipped 0), exploration 8 (skipped 0), graded 12; ledger open.

## S-B state
Gate (2026-12-09, from 2026-12-08 closes): SPY OFF:G2 (VIX 21.83, VIX3M 22.82, X 21.83 vs median 22.380000000000003) · QQQ OFF:G2 (VIX 21.83, VIX3M 22.82, X 30.5 vs median 31.4)

Next session (2026-12-10, from 2026-12-09 closes): SPY OFF:G2 (VIX 20.73, VIX3M 22.08, X 20.73 vs median 22.380000000000003) · QQQ OFF:G2 (VIX 20.73, VIX3M 22.08, X 28.87 vs median 31.47)

CBOE refresh: ok through 2026-12-11; index-vol through 2026-12-11

Entry day: no.

### S-B positions tonight (0)
_none_

### S-B graded at expiry today (0)
_none due_

Open positions: none

### S-B forward ledger to date
| policy_id | role | sleeve | n | mean_ror | nw_t | net_usd_total |
|---|---|---|---|---|---|---|
| sb-1.0 | champion | QQQ-IC | 7 | -8.00% | -1.12 | -2,468.50 |
| sb-1.0 | champion | QQQ-PS | 8 | -16.53% | -2.51 | -5,498.75 |
| sb-1.0 | champion | SPY-IC | 3 | -23.56% | -1.24 | -2,411.03 |
| sb-1.0 | champion | SPY-PS | 6 | -10.15% | -0.77 | -2,087.28 |
| sb-1.0 | exploration | QQQ-IC | 8 | -5.61% | -0.91 | -1,971.28 |
| sb-1.0 | exploration | QQQ-PS | 10 | -11.76% | -1.74 | -4,925.59 |
| sb-1.0 | exploration | SPY-IC | 6 | -8.79% | -0.77 | -1,863.28 |
| sb-1.0 | exploration | SPY-PS | 10 | -4.07% | -0.55 | -1,494.86 |

S-B ledger: emitted 0 (skipped 0), exploration 0 (skipped 0), graded 0; ledger open.


## S-C state
Entry day: no; ledger open.

### S-C graded at expiry (0)
_none due_

### S-C open book (S-B open: no; the 40% budget binds only then)
| pair | positions | open_risk_usd | budget_usd | max_sector_positions |
|---|---|---|---|---|
| C1-SS | 5 | 7,859.78 | — | 1 |
| C1-IB | 5 | 3,777.08 | — | 1 |
| C2-SS | 4 | 6,492.44 | — | 1 |
| C2-IB | 4 | 2,964.25 | — | 1 |

### S-C forward ledger to date (entry-week series)
| policy_id | role | pair | n | weeks | mean_ror | nw_t | net_usd_total |
|---|---|---|---|---|---|---|---|
| sc-1.0 | champion | C1-SS | 11 | 5 | -4.15% | -0.48 | -1,809.80 |
| sc-1.0 | champion | C1-IB | 11 | 5 | -10.07% | -0.68 | -2,112.36 |
| sc-1.0 | champion | C2-SS | 10 | 5 | -3.39% | -0.41 | -1,538.76 |
| sc-1.0 | champion | C2-IB | 10 | 5 | -8.84% | -0.62 | -1,829.35 |
| sc-1.0 | exploration | C1-SS | 585 | 6 | -12.60% | -2.92 | -643,611.30 |
| sc-1.0 | exploration | C1-IB | 580 | 6 | -20.16% | -2.93 | -531,807.38 |

Progress to the read: graded entry-weeks 5 of 40 (C1-SS), 5 of 40 (C1-IB), 5 of 40 (C2-SS), 5 of 40 (C2-IB)

S-C ledger: emitted 0 (skipped 0), exploration 0 (skipped 0), graded 0.


## Watch basket (wb-1.0, exploration, paper only)
Universe: 1967 names.
Borrow snapshot: 2026-12-09 (the session's own); fee known for 1960 names.
Bull counts: 0:694, 1:760, 2:389, 3:103, 4:20, 5:1, 6:0, 7:0, 8:0
Bear counts: 0:603, 1:709, 2:411, 3:177, 4:59, 5:8, 6:0, 7:0, 8:0

### LONG (53)
| ticker | bull | bear | episode | C-HIGH | C-IVUP | C-DIV | C-DIV-D | C-AVWAP | C-POC | C-POC-A | C-SWING | C-LOW | C-SHORT | C-OIBUILD | C-CROWD | C-AVWAP-LOSS | C-POC-LOSS | C-POC-A-LOSS | C-SWING-LOSS | C-VOL | C-RSI | C-LEAP | C-DP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADP | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| AER | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| AMG | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| AMRZ | 3 | 0 | no |  |  | x |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| ARMK | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| ASND | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| AWR | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  |  |
| CACI | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| CCK | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| CDW | 3 | 0 | no | x |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  | x |
| CON | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| CPA | 3 | 0 | yes | x |  |  |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  |  |
| CR | 3 | 0 | no | x |  |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |
| CSQR | 3 | 0 | no |  | x |  |  | x |  | ? | x |  |  |  |  |  |  |  |  |  |  |  |  |
| DD | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| DIS | 3 | 0 | no | x |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  | x |
| DXPE | 3 | 0 | no |  |  |  | x | x |  | ? | x |  |  |  |  |  |  |  |  |  |  |  |  |
| EXR | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| FSV | 3 | 0 | no | x | x |  |  |  |  |  | x |  |  | ? |  |  |  |  |  |  |  |  |  |
| FWONK | 4 | 0 | no | x | x |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| HURN | 3 | 0 | yes | x |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  |  |
| IBN | 3 | 0 | no | x | x |  |  |  |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| ICE | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| IR | 3 | 0 | no |  | x |  |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| ITT | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| JOYY | 3 | 0 | no | x | x |  |  |  |  | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| LH | 3 | 0 | no | x |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  | x |
| LNG | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| MGNI | 3 | 0 | no | x | x |  |  |  |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| MMM | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| MSCI | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| MSGE | 4 | 0 | no | x | x |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| MSGR | 3 | 0 | yes | x | x | ? |  |  | ? | x | ? |  |  |  |  |  | ? | ? | ? |  | ? |  |  |
| NATL | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| NSIT | 4 | 0 | yes | x | x |  | x |  | x | ? |  |  |  |  |  |  |  | ? |  |  |  |  | x |
| NVT | 3 | 0 | no |  | x | x |  |  |  | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| OC | 4 | 0 | yes |  | x |  |  | x | x | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| ONC | 3 | 0 | no | x | x |  |  |  |  | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| OUT | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| PAY | 3 | 0 | no |  | x |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| RHP | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| RSKD | 3 | 0 | no | x | x |  |  |  |  | ? | x |  |  |  |  |  |  |  |  |  |  |  |  |
| RXO | 3 | 0 | no | x |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  | x |
| SHG | 3 | 0 | no |  | x | x |  | x |  | ? |  |  |  |  |  |  |  | ? |  |  |  |  |  |
| TRGP | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| USPH | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| VZ | 5 | 0 | no | x | x |  |  |  | x | x | x |  |  |  |  |  |  |  |  |  |  |  | x |
| WDFC | 3 | 0 | no |  | x |  |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  |  |
| WMG | 3 | 0 | no | x |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  | x |
| WTRG | 4 | 0 | no | x | x |  |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| XHR | 3 | 0 | no | x | x |  |  |  |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| YUM | 4 | 0 | no | x |  |  |  |  | x | x | x |  |  |  |  |  |  |  |  |  |  |  | x |
| ZBH | 3 | 0 | no |  | x |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |

### SHORT (83)
| ticker | bull | bear | episode | C-HIGH | C-IVUP | C-DIV | C-DIV-D | C-AVWAP | C-POC | C-POC-A | C-SWING | C-LOW | C-SHORT | C-OIBUILD | C-CROWD | C-AVWAP-LOSS | C-POC-LOSS | C-POC-A-LOSS | C-SWING-LOSS | C-VOL | C-RSI | C-LEAP | C-DP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ABVX | 0 | 4 | no |  |  |  |  |  |  | ? |  | x | x |  | x |  |  | ? | x |  |  |  | x |
| ACT | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x | ? |  |  | x | ? | x |  |  |  |  |
| AG | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  |  | x |
| ALLY | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  |  |  |  | x | ? | x |  |  |  | x |
| AMBA | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  |  | x |  |  | ? | x |  |  |  |  |
| ARCC | 0 | 4 | yes |  |  |  |  |  |  | ? |  |  | x |  |  | x | x | ? | x |  |  |  | x |
| ASTS | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  |  | x |
| BFB | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| BOH | 0 | 5 | no |  |  |  |  |  |  |  |  | x | x |  |  |  | x | x | x |  |  |  |  |
| CAR | 0 | 3 | no |  |  |  |  |  |  |  |  | x | x |  | x |  |  | ? |  |  |  |  |  |
| CBRL | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  | x | x |  | ? |  |  |  |  | x |
| CBU | 0 | 3 | yes |  |  |  |  |  |  |  |  |  | x |  |  |  | x | x |  |  |  |  |  |
| CCS | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  |  |
| CDP | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x |  | x |  |  |  |  |
| CERT | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  |  |
| CLMT | 0 | 3 | no |  |  |  |  |  |  | ? |  |  |  | x | x |  |  | ? | x |  |  |  |  |
| CPT | 0 | 3 | yes |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  | x |
| CRK | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  |  |
| CYTK | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  | x |
| DCOM | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  |  | x | ? | x |  |  |  |  |
| EMN | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  |  |  |  | x | ? | x |  |  |  | x |
| ENPH | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  |  | x |
| EVRG | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| FAF | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  |  | x | ? | x |  |  |  |  |
| FBK | 0 | 4 | no |  |  |  |  |  |  |  |  | x | x | ? |  |  | x | x |  |  |  |  |  |
| FHN | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  |  |  |  | x | ? | x |  |  |  | x |
| FIBK | 0 | 4 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x | x | x |  |  |  |  |
| FRT | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| FSLR | 0 | 4 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? | x |  |  |  | x |
| GME | 0 | 4 | no |  |  |  |  |  |  |  |  |  | x | x | x |  |  | ? | x |  |  | x | x |
| IDYA | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  |  |
| IMKTA | 0 | 3 | no |  |  |  |  |  |  |  |  | x | x |  |  |  |  | ? | x |  | x |  |  |
| IREN | 0 | 4 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? | x |  |  | x | x |
| KHC | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| LEN | 0 | 5 | no |  |  |  |  |  |  | ? |  | x | x | x | x |  |  | ? | x |  |  |  | x |
| LINE | 0 | 3 | no |  |  |  |  |  |  |  |  | x | x |  |  |  |  |  | x |  |  |  | x |
| LMND | 0 | 4 | no |  |  |  |  |  |  | ? |  | x | x |  | x |  |  | ? | x |  |  |  |  |
| LQDA | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x | x | x |  |  |  |  |  |  |  | x |
| LULU | 0 | 5 | no |  |  |  |  |  |  |  |  | x | x |  | x |  |  | x | x |  |  | x | x |
| LUNR | 0 | 4 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? | x |  |  |  | x |
| LYFT | 0 | 4 | no |  |  |  |  |  |  | ? |  |  | x | x | x |  |  | ? | x |  |  |  | x |
| M | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x | x |  |  |  | ? | x | x |  |  | x |
| MDB | 0 | 3 | no |  |  |  |  |  |  | ? |  |  |  | x | x |  |  | ? | x |  |  | x | x |
| MHK | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| MXL | 0 | 3 | no |  |  |  |  |  |  | ? |  |  |  | x | x |  |  | ? | x |  |  |  | x |
| NBTB | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x | x |  |  |  |  |  |
| NEE | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  |  | x |  | x |  | ? | x |  |  |  | x |
| NKE | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x |  |  |  | ? | x |  |  | x | x |
| OFG | 0 | 4 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x | x | x |  |  |  |  |
| OMCL | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x | x |  |  |  | ? |  |  |  |  |  |
| ONB | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x | x |  |  |  |  | x |
| OSBC | 0 | 3 | yes |  |  |  |  |  |  |  |  |  | x | ? |  |  | x | ? | x |  |  |  |  |
| OTTR | 0 | 4 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  | x | ? | x |  |  |  |  |
| OXY | 0 | 3 | no |  |  |  |  |  |  | ? |  |  |  | x | x |  |  | ? | x |  |  |  | x |
| PCVX | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  | x |
| PEGA | 0 | 3 | yes |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  |  |
| PFS | 0 | 4 | yes |  |  |  |  |  |  |  |  | x | x | ? |  |  | x | x |  |  |  |  |  |
| PFSI | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  |  |
| PNFP | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  |  | x | ? | x |  |  |  | x |
| PRDO | 0 | 3 | no |  |  |  |  |  |  |  |  | x | x |  |  |  |  | ? | x |  |  |  |  |
| PRGO | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  |  |
| PRK | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x |  | x |  |  |  |  |
| PVLA | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  |  |
| QURE | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  |  | x | x |  |  | ? | x |  |  |  |  |
| RDDT | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  |  | x |
| RF | 0 | 4 | yes |  |  |  |  |  |  | ? |  | x | x |  |  |  | x | ? | x |  |  |  | x |
| RIVN | 0 | 5 | no |  |  |  |  |  |  | ? |  | x | x | x | x |  |  | ? | x |  |  | x | x |
| SAH | 0 | 4 | no |  |  |  |  |  |  |  |  | x | x |  |  |  |  | x | x |  |  |  |  |
| SBCF | 0 | 4 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  | x | ? | x |  |  |  |  |
| SEDG | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  |  | x |  |  | ? | x |  |  |  |  |
| SIG | 0 | 4 | no |  |  |  |  |  |  | ? |  |  | x | x | x |  |  | ? | x |  |  |  | x |
| SLGN | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| SNA | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  |  | x | ? | x |  |  |  | x |
| SUI | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| SYM | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  | x |  |  | ? |  |  |  |  |  |
| TAP | 0 | 3 | yes |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  | x |
| TNET | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| UBSI | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x | x |  |  |  |  |  |
| UNP | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| WABC | 0 | 4 | no |  |  |  |  |  |  |  |  |  | x | ? |  |  | x | x | x |  |  |  |  |
| WLY | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  |  |
| WOLF | 0 | 4 | no |  |  |  |  |  |  | ? |  | x | x |  | x |  |  | ? | x |  |  |  |  |
| WSFS | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  |  | x | ? | x |  |  |  |  |

### VOL (0)
_none_

CONFLICT (logged only, never a basket, DESIGN/110 §3): 131.

Ledger: emitted 136 (skipped 0), graded 416; ledger open.

Paper rows; read on the later of 2026-12-01 and 100 LONG episodes (DESIGN/110 §6); nothing here is a trade.
