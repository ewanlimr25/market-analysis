# S-A daily — 2026-12-01 (off)

Preflight: WARN — prices.parquet ends 2026-11-27, BEFORE the 2026-12-01 trade date -- any lane reading it gets a stale regime/factor read. Rebuild: python3 scripts/truthset/build_prices.py; returns.parquet ends 2026-11-27, BEFORE the 2026-12-01 trade date -- any lane reading it gets a stale regime/factor read. Rebuild: python3 scripts/truthset/build_returns.py; features.parquet ends 2026-11-27, BEFORE the 2026-12-01 trade date -- any lane reading it gets a stale regime/factor read. Rebuild: python3 scripts/truthset/build_features.py

## Tonight's candidates (7)
| ticker | variant | structure | expiry | k | k_up | k_dn | credit_entry | credit_net_pct | risk_usd | contracts | entry_tier_max | cap_pass |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOX | A1 | IC | 2026-12-18T00:00:00.000 | 45.00 | 55.00 | 36.00 | 4.49 | +9.13% | 551.35 | 1 | 1 | yes |
| M | A1 | IC | 2026-12-04T00:00:00.000 | 25.00 | 30.00 | 19.50 | 2.17 | +8.16% | 333.10 | 1 | 1 | yes |
| NTAP | A1 | SS | 2026-12-18T00:00:00.000 | 180.00 | — | — | 23.00 | +12.26% | 4,226.76 | 1 | 1 | no |
| BOX | A1 | SS | 2026-12-18T00:00:00.000 | 45.00 | — | — | 4.97 | +10.44% | 942.40 | 1 | 1 | yes |
| M | A1 | SS | 2026-12-04T00:00:00.000 | 25.00 | — | — | 2.31 | +8.98% | 564.86 | 1 | 1 | yes |
| M | A2 | IC | 2026-12-04T00:00:00.000 | 25.00 | 30.00 | 19.50 | 2.17 | +8.16% | 333.10 | 1 | 1 | yes |
| M | A2 | SS | 2026-12-04T00:00:00.000 | 25.00 | — | — | 2.31 | +8.98% | 564.86 | 1 | 1 | yes |

## Suppressed (38)
| ticker | variant | first_fail |
|---|---|---|
| ASAN | A1 | F2 |
| ASAN | A2 | F2 |
| BMO | A1 | F3 |
| BMO | A2 | F3 |
| BNS | A1 | F3 |
| BNS | A2 | F3 |
| BOX | A2 | A2_sector |
| CBRL | A1 | F3 |
| CBRL | A2 | F3 |
| CRDO | A1 | F7 |
| CRDO | A2 | F7 |
| CRNC | A1 | F2 |
| CRNC | A2 | F2 |
| CXM | A1 | F2 |
| CXM | A2 | F2 |
| DCI | A1 | F5 |
| DCI | A2 | F5 |
| GTLB | A1 | F6 |
| GTLB | A2 | F6 |
| HQY | A1 | F5 |
| HQY | A2 | F5 |
| MDB | A1 | F7 |
| MDB | A2 | F7 |
| MRVL | A1 | F3 |
| MRVL | A2 | F3 |
| NCNO | A1 | F4 |
| NCNO | A2 | F4 |
| NTAP | A2 | A2_sector |
| OKTA | A1 | F7 |
| OKTA | A2 | F7 |
| OOMA | A1 | F3 |
| OOMA | A2 | F3 |
| RGCO | A1 | F3 |
| RGCO | A2 | F3 |
| SIG | A1 | F5 |
| SIG | A2 | F5 |
| TCOM | A1 | F5 |
| TCOM | A2 | F5 |

## Exploration book tonight (14; one contract per structure for every priceable event, filters ignored, first failing filter recorded)
| ticker | structure | expiry | k | credit_entry | credit_net_pct | risk_usd | gate_verdict |
|---|---|---|---|---|---|---|---|
| BOX | SS | 2026-12-18T00:00:00.000 | 45.00 | 4.97 | +10.44% | 942.40 | PASS |
| BOX | IC | 2026-12-18T00:00:00.000 | 45.00 | 4.49 | +9.13% | 551.35 | PASS |
| CBRL | SS | 2026-12-18T00:00:00.000 | 77.50 | 9.97 | +12.06% | 1,880.80 | F3 |
| CBRL | IC | 2026-12-18T00:00:00.000 | 77.50 | 9.05 | +10.41% | 1,095.17 | F3 |
| CRDO | SS | 2026-12-04T00:00:00.000 | 117.00 | 17.05 | +14.10% | 5,287.90 | F7 |
| GTLB | SS | 2026-12-04T00:00:00.000 | 47.50 | 6.34 | +12.16% | 1,520.47 | F6 |
| M | SS | 2026-12-04T00:00:00.000 | 25.00 | 2.31 | +8.98% | 564.86 | PASS |
| M | IC | 2026-12-04T00:00:00.000 | 25.00 | 2.17 | +8.16% | 333.10 | PASS |
| MDB | SS | 2026-12-04T00:00:00.000 | 337.50 | 47.71 | +14.08% | 11,074.81 | F7 |
| NCNO | SS | 2026-12-18T00:00:00.000 | 20.00 | 2.86 | +12.77% | 530.91 | F4 |
| NCNO | IC | 2026-12-18T00:00:00.000 | 20.00 | 2.41 | +9.62% | 259.24 | F4 |
| NTAP | SS | 2026-12-18T00:00:00.000 | 180.00 | 23.00 | +12.26% | 4,226.76 | PASS |
| OKTA | SS | 2026-12-04T00:00:00.000 | 207.50 | 29.28 | +13.92% | 7,297.00 | F7 |
| OKTA | IC | 2026-12-04T00:00:00.000 | 207.50 | 28.70 | +13.56% | 4,079.83 | F7 |

## Graded today (4)
| ticker | variant | structure | role | net_pct | net_usd | exit_tier_max | model_exit |
|---|---|---|---|---|---|---|---|
| CPRT | A1 | SS | exploration | -0.04% | -1.26 | 1 | no |
| CPRT | A1 | IC | exploration | -0.61% | -19.48 | 1 | no |
| RBRK | A1 | SS | exploration | -2.12% | -247.66 | 1 | no |
| RBRK | A1 | IC | exploration | -2.40% | -280.97 | 1 | no |

## Season to date (forward ledger)
_ledger empty_

Ledger: emitted 7 (skipped 0), exploration 14 (skipped 0), graded 4; ledger open.

## S-B state
Gate (2026-12-01, from 2026-11-30 closes): SPY OFF:G2 (VIX 21.96, VIX3M 22.63, X 21.96 vs median 23.36) · QQQ OFF:G2 (VIX 21.96, VIX3M 22.63, X 30.46 vs median 33.01)

Next session (2026-12-02, from 2026-12-01 closes): SPY UNKNOWN:null input at 2026-12-01 · QQQ UNKNOWN:null input at 2026-12-01

CBOE refresh: ok through 2026-12-01; index-vol through 2026-12-01

Entry day: no.

### S-B positions tonight (0)
_none_

### S-B graded at expiry today (0)
_none due_

Open positions: QQQ-IC 1, QQQ-PS 1

### S-B forward ledger to date
| policy_id | role | sleeve | n | mean_ror | nw_t | net_usd_total |
|---|---|---|---|---|---|---|
| sb-1.0 | champion | QQQ-IC | 6 | -10.73% | -1.11 | -2,892.74 |
| sb-1.0 | champion | QQQ-PS | 7 | -19.70% | -2.35 | -5,790.26 |
| sb-1.0 | champion | SPY-IC | 3 | -23.56% | -1.24 | -2,411.03 |
| sb-1.0 | champion | SPY-PS | 6 | -10.15% | -0.77 | -2,087.28 |
| sb-1.0 | exploration | QQQ-IC | 7 | -7.61% | -1.09 | -2,395.53 |
| sb-1.0 | exploration | QQQ-PS | 9 | -13.69% | -1.87 | -5,217.10 |
| sb-1.0 | exploration | SPY-IC | 5 | -11.58% | -0.75 | -2,059.26 |
| sb-1.0 | exploration | SPY-PS | 9 | -5.07% | -0.60 | -1,661.57 |

S-B ledger: emitted 0 (skipped 0), exploration 0 (skipped 0), graded 0; ledger open.


## S-C state
Entry day: no; ledger open.

### S-C graded at expiry (0)
_none due_

### S-C open book (S-B open: yes; the 40% budget binds only then)
| pair | positions | open_risk_usd | budget_usd | max_sector_positions |
|---|---|---|---|---|
| C1-SS | 5 | 7,539.38 | 8,000.00 | 2 |
| C1-IB | 5 | 3,846.94 | 4,000.00 | 2 |
| C2-SS | 4 | 6,172.04 | 8,000.00 | 2 |
| C2-IB | 4 | 3,034.11 | 4,000.00 | 2 |

### S-C forward ledger to date (entry-week series)
| policy_id | role | pair | n | weeks | mean_ror | nw_t | net_usd_total |
|---|---|---|---|---|---|---|---|
| sc-1.0 | champion | C1-SS | 10 | 4 | -10.77% | -1.50 | -1,931.46 |
| sc-1.0 | champion | C1-IB | 10 | 4 | -21.00% | -1.63 | -2,220.63 |
| sc-1.0 | champion | C2-SS | 9 | 4 | -9.81% | -1.45 | -1,660.41 |
| sc-1.0 | champion | C2-IB | 9 | 4 | -19.47% | -1.60 | -1,937.62 |
| sc-1.0 | exploration | C1-SS | 554 | 5 | -17.55% | -19.94 | -673,244.53 |
| sc-1.0 | exploration | C1-IB | 549 | 5 | -27.80% | -16.32 | -559,101.61 |

Progress to the read: graded entry-weeks 4 of 40 (C1-SS), 4 of 40 (C1-IB), 4 of 40 (C2-SS), 4 of 40 (C2-IB)

S-C ledger: emitted 0 (skipped 0), exploration 0 (skipped 0), graded 0.


## Watch basket (wb-1.0, exploration, paper only)
Universe: 2001 names.
Borrow snapshot: 2026-12-01 (the session's own); fee known for 1994 names.
Bull counts: 0:765, 1:700, 2:426, 3:98, 4:12, 5:0, 6:0, 7:0, 8:0
Bear counts: 0:763, 1:769, 2:356, 3:99, 4:12, 5:2, 6:0, 7:0, 8:0

### LONG (56)
| ticker | bull | bear | episode | C-HIGH | C-IVUP | C-DIV | C-DIV-D | C-AVWAP | C-POC | C-POC-A | C-SWING | C-LOW | C-SHORT | C-OIBUILD | C-CROWD | C-AVWAP-LOSS | C-POC-LOSS | C-POC-A-LOSS | C-SWING-LOSS | C-VOL | C-RSI | C-LEAP | C-DP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ABM | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| AEIS | 3 | 0 | no |  |  | x |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| AIZ | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| ALK | 3 | 0 | yes |  |  | x |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| ASND | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| ASR | 3 | 0 | no |  | x |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| ATR | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| AWR | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| BEN | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| CB | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| CCK | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| CIGI | 3 | 0 | yes |  |  | x |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| CTRI | 4 | 0 | no |  | x |  |  | x | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| DD | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| DEO | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| DRH | 3 | 0 | no | x | x |  |  |  |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| ECG | 3 | 0 | yes |  |  | x |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| EME | 3 | 0 | yes |  |  | x |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| EQT | 3 | 0 | yes |  |  | x | x | x |  | ? |  |  |  |  |  |  |  | ? |  |  |  |  | x |
| FELE | 4 | 0 | no |  | x |  |  | x | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| FOUR | 3 | 0 | no |  |  | x |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| FWONA | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| FWONK | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| GFF | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| HLT | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| HONA | 3 | 0 | no |  |  | x |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| ICE | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| ITT | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| KYN | 4 | 0 | no |  | x | x | x | x |  | ? |  |  |  |  |  |  |  | ? |  |  |  |  |  |
| LASR | 3 | 0 | no |  |  | x |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| LNG | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| MDGL | 4 | 0 | no |  |  | x | x | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| MLM | 3 | 0 | no |  |  | x |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| MMM | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  | x | x |
| MSI | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| MWH | 3 | 0 | yes |  | x |  |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| MYE | 3 | 0 | yes |  | x |  | x | x |  | ? |  |  |  |  |  |  |  |  |  |  |  |  |  |
| MZTI | 3 | 0 | no |  |  |  |  | x | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| NATL | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| OSW | 3 | 0 | yes | x | x |  |  |  |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| PG | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| PLUS | 4 | 0 | no | x | x |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| PPC | 3 | 0 | no |  | x | x |  |  |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| RXO | 3 | 0 | no | x |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  | x |
| SOLS | 3 | 0 | yes |  |  |  |  | x | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| TALO | 3 | 0 | yes |  |  |  | x | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| TDG | 3 | 0 | no |  |  |  |  | x | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| TECH | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| THRM | 4 | 0 | no |  |  | x | x | x |  | ? | x |  |  |  |  |  |  |  |  |  |  |  |  |
| TPC | 3 | 0 | yes | x | x |  |  |  |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| VCTR | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| VLTO | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| VNT | 3 | 0 | yes | x | x |  |  |  |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| VRNS | 4 | 0 | no | x |  |  |  |  | x | x | x |  |  |  |  |  |  |  |  |  |  |  | x |
| VRSN | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| WDFC | 3 | 0 | no |  | x |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |

### SHORT (78)
| ticker | bull | bear | episode | C-HIGH | C-IVUP | C-DIV | C-DIV-D | C-AVWAP | C-POC | C-POC-A | C-SWING | C-LOW | C-SHORT | C-OIBUILD | C-CROWD | C-AVWAP-LOSS | C-POC-LOSS | C-POC-A-LOSS | C-SWING-LOSS | C-VOL | C-RSI | C-LEAP | C-DP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AAOI | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  |  | x |
| ACAD | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x |  |  |  | ? | x |  |  |  |  |
| ACI | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  | x |  |  | ? | x |  |  |  | x |
| ADBE | 0 | 4 | no |  |  |  |  |  |  | ? |  |  | x | x | x |  | x | ? |  |  |  | x | x |
| AG | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  | x |
| AMBA | 0 | 4 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? | x |  |  |  |  |
| APLD | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  | x |
| ASST | 0 | 3 | no |  |  |  |  |  |  |  |  |  |  | x | x |  |  |  | x |  |  |  | x |
| ASTS | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  | x | x |
| BABA | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  | x | x |
| BBWI | 0 | 3 | no |  |  |  |  |  |  | ? |  |  |  |  | x | x |  | ? | x |  |  |  | x |
| BIDU | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  | x |
| BMNR | 0 | 4 | no |  |  |  |  |  |  |  |  | x |  | x | x |  |  |  | x |  |  |  | x |
| BSP | 0 | 4 | yes |  |  |  |  |  |  | ? |  |  | x | x | x |  |  | ? | x |  |  | x | x |
| BURL | 0 | 3 | yes |  |  |  |  |  |  | ? |  | x |  |  | x |  |  | ? | x |  |  |  | x |
| BXSL | 0 | 3 | no |  |  |  |  |  |  |  |  | x |  |  |  |  | x | ? | x |  |  |  | x |
| CDP | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  |  | x | ? | x |  |  |  | x |
| CFR | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x | ? | x |  |  |  |  |
| CHEF | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x | ? | x |  |  |  |  |
| CNA | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| COIN | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  | x | x |
| CORT | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  | x |  |  |  | x |  |  |  | x |
| CRCL | 0 | 4 | no |  |  |  |  |  |  |  |  | x |  | x | x |  |  |  | x |  |  | x | x |
| CTBI | 0 | 3 | yes |  |  |  |  |  |  |  |  |  |  | ? |  |  | x | x | x |  |  |  |  |
| DEA | 0 | 3 | yes |  |  |  |  |  |  | ? |  | x |  |  |  |  | x | ? | x |  |  |  |  |
| DOCU | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  | x | x |  | ? |  |  |  |  | x |
| FIG | 0 | 3 | no |  |  |  |  |  |  |  |  | x |  | x |  |  |  |  | x |  |  |  | x |
| FLG | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  | x |
| FLNG | 0 | 3 | no |  |  |  |  |  |  |  |  | x | x |  |  |  |  |  | x |  | x |  |  |
| FLUT | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  |  | x |  |  | ? | x |  |  |  | x |
| FRHC | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  |  |
| FSLR | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  | x | x |
| GLXY | 0 | 4 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? | x |  |  |  | x |
| GME | 0 | 5 | no |  |  |  |  |  |  |  |  |  | x | x | x | x |  | ? | x |  |  |  | x |
| GRBK | 0 | 3 | yes |  |  |  |  |  |  |  |  | x | x |  |  |  | x | ? |  |  |  |  |  |
| HIMS | 0 | 4 | no |  |  |  |  |  |  |  |  | x |  | x | x |  |  |  | x |  |  |  | x |
| HL | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  | x |
| HOPE | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x | x |  |  |  |  |  |
| HYMC | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  | x |  |  | ? |  |  |  |  |  |
| IMKTA | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  | x |  |  |
| IONQ | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  | x | x |
| IREN | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  | x | x |
| KR | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x | x |  |  |  | ? | x |  |  |  | x |
| L | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| LEN | 0 | 3 | yes |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  | x |
| LMAT | 0 | 3 | no |  |  |  |  |  |  |  |  | x | x |  |  |  | x | ? |  |  |  |  |  |
| LOGI | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  | x |  | ? | x |  |  |  |  |
| LUNR | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  | x |
| MAT | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  |  |
| MBIN | 0 | 3 | yes |  |  |  |  |  |  |  |  |  | x |  |  |  | x | ? | x |  |  |  |  |
| MCHB | 0 | 4 | yes |  |  |  |  |  |  | ? |  | x | x |  |  |  | x | ? | x |  |  |  |  |
| MESO | 0 | 3 | yes |  |  |  |  |  |  |  |  | x | x |  | x |  |  |  |  |  |  |  |  |
| MSTR | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  | x | x |
| NBIS | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  | x | x |
| NHI | 0 | 4 | yes |  |  |  |  |  |  | ? |  | x | x |  |  |  | x | ? | x |  |  |  |  |
| NOW | 0 | 3 | no |  |  |  |  |  |  |  |  | x |  | x | x |  |  |  |  |  |  | x | x |
| NVCR | 0 | 3 | no |  |  |  |  |  |  |  |  | x | x |  |  |  |  | ? | x |  |  |  |  |
| OKLO | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  | x |
| ORCL | 0 | 4 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? | x |  |  | x | x |
| PAAS | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  | x |
| PCVX | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  | x |  |  | ? | x |  |  |  | x |
| PRDO | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  | x |
| RACE | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| RBRK | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  |  |  | x | x |  | ? | x |  |  |  | x |
| RDDT | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  |  | x |
| SA | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x | x | x |  |  | ? |  |  |  |  |  |
| SEZL | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  | x |  |  | ? | x |  |  |  | x |
| SIG | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  | x | x |  | ? |  |  |  |  | x |
| SKHY | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x | x | x |  |  | ? |  |  |  | x | x |
| SMMT | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x | x | x |  |  | ? |  |  |  |  | x |
| SOFI | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  | x | x |
| UGI | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  |  | x | ? | x |  |  |  | x |
| UPST | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  |  |
| UVSP | 0 | 3 | yes |  |  |  |  |  |  |  |  |  | x |  |  |  | x | ? | x |  |  |  |  |
| WAL | 0 | 3 | no |  |  |  |  |  |  |  |  | x | x |  |  |  | x | ? |  |  |  |  |  |
| WDAY | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  |  | x | ? | x |  |  | x | x |
| WHR | 0 | 4 | no |  |  |  |  |  |  | ? |  | x | x | x | x |  |  | ? |  |  |  |  | x |
| WOLF | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  | x |  |  | ? |  |  |  |  | x |

### VOL (1)
| ticker | bull | bear | episode | C-HIGH | C-IVUP | C-DIV | C-DIV-D | C-AVWAP | C-POC | C-POC-A | C-SWING | C-LOW | C-SHORT | C-OIBUILD | C-CROWD | C-AVWAP-LOSS | C-POC-LOSS | C-POC-A-LOSS | C-SWING-LOSS | C-VOL | C-RSI | C-LEAP | C-DP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AAL | 0 | 2 | no |  |  |  |  |  |  |  |  |  |  | x | x |  |  | ? |  | x |  |  | x |

CONFLICT (logged only, never a basket, DESIGN/110 §3): 84.

Ledger: emitted 135 (skipped 0), graded 464; ledger open.

Paper rows; read on the later of 2026-12-01 and 100 LONG episodes (DESIGN/110 §6); nothing here is a trade.
