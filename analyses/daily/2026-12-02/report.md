# S-A daily — 2026-12-02 (off)

Preflight: WARN — prices.parquet ends 2026-11-27, BEFORE the 2026-12-02 trade date -- any lane reading it gets a stale regime/factor read. Rebuild: python3 scripts/truthset/build_prices.py; returns.parquet ends 2026-11-27, BEFORE the 2026-12-02 trade date -- any lane reading it gets a stale regime/factor read. Rebuild: python3 scripts/truthset/build_returns.py; features.parquet ends 2026-11-27, BEFORE the 2026-12-02 trade date -- any lane reading it gets a stale regime/factor read. Rebuild: python3 scripts/truthset/build_features.py

## Tonight's candidates (4)
| ticker | variant | structure | expiry | k | k_up | k_dn | credit_entry | credit_net_pct | risk_usd | contracts | entry_tier_max | cap_pass |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VSXY | A1 | IC | 2026-12-18T00:00:00.000 | 95.00 | 125.00 | 70.00 | 13.77 | +13.38% | 1,622.93 | 1 | 1 | no |
| VSXY | A1 | SS | 2026-12-18T00:00:00.000 | 95.00 | — | — | 15.17 | +15.06% | 2,600.75 | 1 | 1 | yes |
| VSXY | A2 | IC | 2026-12-18T00:00:00.000 | 95.00 | 125.00 | 70.00 | 13.77 | +13.38% | 1,622.93 | 1 | 1 | no |
| VSXY | A2 | SS | 2026-12-18T00:00:00.000 | 95.00 | — | — | 15.17 | +15.06% | 2,600.75 | 1 | 1 | yes |

## Suppressed (48)
| ticker | variant | first_fail |
|---|---|---|
| AEO | A1 | F6 |
| AEO | A2 | F6 |
| AOUT | A1 | F3 |
| AOUT | A2 | F3 |
| BBW | A1 | F3 |
| BBW | A2 | F3 |
| BLBD | A1 | F3 |
| BLBD | A2 | F3 |
| CAL | A1 | F3 |
| CAL | A2 | F3 |
| CM | A1 | F3 |
| CM | A2 | F3 |
| CRM | A1 | F3 |
| CRM | A2 | F3 |
| CSIQ | A1 | F2 |
| CSIQ | A2 | F2 |
| DG | A1 | F6 |
| DG | A2 | F6 |
| DOO | A1 | F4 |
| DOO | A2 | F4 |
| DSGX | A1 | F4 |
| DSGX | A2 | F4 |
| FIVE | A1 | F6 |
| FIVE | A2 | F6 |
| GCO | A1 | F3 |
| GCO | A2 | F3 |
| HRL | A1 | F6 |
| HRL | A2 | F6 |
| KR | A1 | F6 |
| KR | A2 | F6 |
| LE | A1 | F2 |
| LE | A2 | F2 |
| NTSK | A1 | F6 |
| NTSK | A2 | F6 |
| PHR | A1 | F3 |
| PHR | A2 | F3 |
| PVH | A1 | F6 |
| PVH | A2 | F6 |
| REX | A1 | F3 |
| REX | A2 | F3 |
| RY | A1 | F3 |
| RY | A2 | F3 |
| SAIC | A1 | F5 |
| SAIC | A2 | F5 |
| SNOW | A1 | F3 |
| SNOW | A2 | F3 |
| TD | A1 | F3 |
| TD | A2 | F3 |

## Exploration book tonight (12; one contract per structure for every priceable event, filters ignored, first failing filter recorded)
| ticker | structure | expiry | k | credit_entry | credit_net_pct | risk_usd | gate_verdict |
|---|---|---|---|---|---|---|---|
| AEO | SS | 2026-12-04T00:00:00.000 | 21.00 | 2.78 | +12.58% | 648.99 | F6 |
| AEO | IC | 2026-12-04T00:00:00.000 | 21.00 | 2.65 | +11.82% | 335.49 | F6 |
| DG | SS | 2026-12-04T00:00:00.000 | 133.00 | 10.58 | +7.04% | 2,464.64 | F6 |
| FIVE | SS | 2026-12-18T00:00:00.000 | 210.00 | 23.13 | +10.59% | 4,479.70 | F6 |
| HRL | SS | 2026-12-04T00:00:00.000 | 22.00 | 1.24 | +5.14% | 306.31 | F6 |
| KR | SS | 2026-12-04T00:00:00.000 | 67.00 | 3.17 | +4.47% | 1,028.50 | F6 |
| KR | IC | 2026-12-04T00:00:00.000 | 67.00 | 3.10 | +4.29% | 590.29 | F6 |
| NTSK | SS | 2026-12-18T00:00:00.000 | 28.00 | 5.64 | +18.63% | 1,107.45 | F6 |
| PVH | SS | 2026-12-18T00:00:00.000 | 95.00 | 11.15 | +10.21% | 2,225.90 | F6 |
| PVH | IC | 2026-12-18T00:00:00.000 | 95.00 | 10.26 | +9.10% | 1,473.84 | F6 |
| VSXY | SS | 2026-12-18T00:00:00.000 | 95.00 | 15.17 | +15.06% | 2,600.75 | PASS |
| VSXY | IC | 2026-12-18T00:00:00.000 | 95.00 | 13.77 | +13.38% | 1,622.93 | PASS |

## Graded today (20)
| ticker | variant | structure | role | net_pct | net_usd | exit_tier_max | model_exit |
|---|---|---|---|---|---|---|---|
| BOX | A1 | IC | champion | -1.74% | -79.62 | 1 | no |
| M | A1 | IC | champion | -3.58% | -88.67 | 2 | no |
| NTAP | A1 | SS | champion | +1.70% | 306.40 | 1 | no |
| BOX | A1 | SS | champion | -0.55% | -24.98 | 1 | no |
| M | A1 | SS | champion | -2.76% | -68.47 | 1 | no |
| M | A2 | IC | champion | -3.58% | -88.67 | 2 | no |
| M | A2 | SS | champion | -2.76% | -68.47 | 1 | no |
| BOX | A1 | SS | exploration | -0.55% | -24.98 | 1 | no |
| BOX | A1 | IC | exploration | -1.74% | -79.62 | 1 | no |
| CBRL | A1 | SS | exploration | -0.39% | -29.99 | 1 | no |
| CBRL | A1 | IC | exploration | -1.72% | -132.34 | 2 | no |
| CRDO | A1 | SS | exploration | +3.97% | 464.60 | 1 | no |
| GTLB | A1 | SS | exploration | -3.01% | -143.28 | 1 | no |
| M | A1 | SS | exploration | -2.76% | -68.47 | 1 | no |
| M | A1 | IC | exploration | -3.58% | -88.67 | 2 | no |
| MDB | A1 | SS | exploration | -3.92% | -1,319.59 | 1 | no |
| NCNO | A1 | SS | exploration | -0.62% | -12.44 | 1 | no |
| NTAP | A1 | SS | exploration | +1.70% | 306.40 | 1 | no |
| OKTA | A1 | SS | exploration | +6.91% | 1,426.99 | 1 | no |
| OKTA | A1 | IC | exploration | +6.54% | 1,351.68 | 1 | no |

## Season to date (forward ledger)
| policy_id | role | variant | structure | n | dates | mean_net_pct | t | net_usd_total |
|---|---|---|---|---|---|---|---|---|
| sa-1.0 | champion | A1 | IC | 2 | 1 | -2.66% | -15,329,156,141,404,348.00 | -168.29 |
| sa-1.0 | champion | A1 | SS | 3 | 1 | -0.53% | — | 212.94 |
| sa-1.0 | champion | A2 | IC | 1 | 1 | -3.58% | — | -88.67 |
| sa-1.0 | champion | A2 | SS | 1 | 1 | -2.76% | — | -68.47 |
| sa-1.0 | exploration | A1 | IC | 4 | 1 | -0.12% | — | 1,051.05 |
| sa-1.0 | exploration | A1 | SS | 9 | 1 | +0.15% | — | 599.23 |

Ledger: emitted 4 (skipped 0), exploration 12 (skipped 0), graded 20; ledger open.

## S-B state
Gate (2026-12-02, from 2026-12-01 closes): SPY OFF:G2 (VIX 19.26, VIX3M 20.78, X 19.26 vs median 23.36) · QQQ OFF:G2 (VIX 19.26, VIX3M 20.78, X 27.26 vs median 33.01)

Next session (2026-12-03, from 2026-12-02 closes): SPY UNKNOWN:null input at 2026-12-02 · QQQ UNKNOWN:null input at 2026-12-02

CBOE refresh: ok through 2026-12-02; index-vol through 2026-12-02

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
Universe: 1988 names.
Borrow snapshot: 2026-12-02 (the session's own); fee known for 1980 names.
Bull counts: 0:764, 1:684, 2:422, 3:111, 4:7, 5:0, 6:0, 7:0, 8:0
Bear counts: 0:793, 1:731, 2:345, 3:99, 4:17, 5:3, 6:0, 7:0, 8:0

### LONG (65)
| ticker | bull | bear | episode | C-HIGH | C-IVUP | C-DIV | C-DIV-D | C-AVWAP | C-POC | C-POC-A | C-SWING | C-LOW | C-SHORT | C-OIBUILD | C-CROWD | C-AVWAP-LOSS | C-POC-LOSS | C-POC-A-LOSS | C-SWING-LOSS | C-VOL | C-RSI | C-LEAP | C-DP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADP | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| AEIS | 3 | 0 | no |  |  | x |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| AERO | 3 | 0 | no |  | x |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| ALH | 3 | 0 | no |  | x |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| AMRZ | 3 | 0 | no |  | x |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| ARMK | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| ASND | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| AWR | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| BEN | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| CB | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| CBLL | 3 | 0 | no | x | x |  |  |  |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| CCK | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| CIGI | 3 | 0 | no |  |  | x |  | x |  | ? | x |  |  |  |  |  |  |  |  |  |  |  |  |
| CR | 3 | 0 | yes | x |  |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  |  | x |
| CTRI | 3 | 0 | no |  |  |  |  | x | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| DD | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  | x | x |
| DEO | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| DXPE | 3 | 0 | yes |  | x |  |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| ECG | 3 | 0 | no |  |  | x |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| EE | 3 | 0 | no |  |  |  |  | x | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| ELAN | 3 | 0 | yes | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| EME | 3 | 0 | no |  |  | x |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| EXPD | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  |  |  |  |  |  | x |
| EXR | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| FELE | 4 | 0 | no |  | x |  |  | x | x | ? | x |  |  |  |  |  |  |  |  |  |  |  |  |
| FOUR | 3 | 0 | no |  |  | x |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| FSV | 3 | 0 | no | x |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  |  |
| FWONK | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| GRDN | 3 | 0 | yes | x | x |  |  |  |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| GSAT | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| HCSG | 3 | 0 | no | x | x |  |  |  |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| HLT | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| ICE | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| ITT | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| KYN | 4 | 0 | no |  | x | x | x | x |  | ? |  |  |  |  |  |  |  | ? |  |  |  |  |  |
| LASR | 3 | 0 | no |  |  | x |  | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| LNG | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| LNTH | 3 | 0 | no |  |  |  |  |  | x | x | x |  |  |  |  |  |  |  |  |  |  |  |  |
| MDGL | 3 | 0 | no |  |  | x | x |  |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| MLM | 3 | 0 | no |  |  | x |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| MMM | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| MSCI | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| MSI | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| NATL | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| ONC | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| OSW | 3 | 0 | no | x | x |  |  |  |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| PG | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  | x | x |
| PLUS | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| RPRX | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| RXO | 3 | 0 | no | x |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  | x |
| SOLS | 3 | 0 | no |  |  |  |  | x | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| SUNB | 3 | 0 | no | x |  |  |  | x | x | ? |  |  |  |  |  |  |  | ? |  |  |  |  | x |
| TALO | 3 | 0 | no |  |  |  | x | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| TDG | 3 | 0 | no |  |  |  |  | x | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| TDY | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| THRM | 4 | 0 | no |  |  | x | x | x |  | ? | x |  |  |  |  |  |  |  |  |  |  |  |  |
| TRGP | 3 | 0 | yes | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| VCTR | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| VLTO | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| VRNS | 3 | 0 | no | x |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  | x |
| VRSN | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| WM | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| WTRG | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |
| WTTR | 3 | 0 | yes |  |  |  | x | x |  | ? | x |  |  |  |  |  |  | ? |  |  |  |  |  |
| YUM | 3 | 0 | no | x |  |  |  |  | x | ? | x |  |  |  |  |  |  | ? |  |  |  |  | x |

### SHORT (77)
| ticker | bull | bear | episode | C-HIGH | C-IVUP | C-DIV | C-DIV-D | C-AVWAP | C-POC | C-POC-A | C-SWING | C-LOW | C-SHORT | C-OIBUILD | C-CROWD | C-AVWAP-LOSS | C-POC-LOSS | C-POC-A-LOSS | C-SWING-LOSS | C-VOL | C-RSI | C-LEAP | C-DP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AAOI | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  |  | x |
| ABG | 0 | 3 | yes |  |  |  |  |  |  |  |  |  | x |  |  | x |  | ? | x |  |  |  |  |
| ACI | 0 | 4 | no |  |  |  |  |  |  | ? |  | x | x |  | x |  |  | ? | x |  |  |  | x |
| ADBE | 0 | 5 | no |  |  |  |  |  |  | ? |  |  | x | x | x |  | x | ? | x |  |  | x | x |
| AG | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  | x |
| AGCO | 0 | 3 | yes |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  |  |
| AMBA | 0 | 4 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? | x |  |  |  |  |
| APLD | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  | x |
| ASO | 0 | 3 | yes |  |  |  |  |  |  |  |  |  | x |  | x | x |  | ? |  |  |  |  |  |
| ASST | 0 | 3 | no |  |  |  |  |  |  |  |  |  |  | x | x |  |  |  | x |  |  |  | x |
| ASTS | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  | x |
| AUPH | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x |  | x |  |  |  | x |
| BMNR | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  |  | x |
| BOKF | 0 | 3 | yes |  |  |  |  |  |  |  |  |  | x |  |  |  | x | x |  |  |  |  |  |
| BSP | 0 | 4 | no |  |  |  |  |  |  | ? |  |  | x | x |  | x |  | ? | x |  |  |  | x |
| BXSL | 0 | 3 | no |  |  |  |  |  |  |  |  | x |  |  |  |  | x | ? | x |  |  |  |  |
| CFR | 0 | 4 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x | x | x |  |  |  |  |
| CHEF | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x | ? | x |  |  |  |  |
| CNA | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  |  |
| COIN | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  | x | x |
| CRCL | 0 | 4 | no |  |  |  |  |  |  |  |  | x |  | x | x |  |  |  | x |  |  | x | x |
| DEA | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  |  |  |  | x | ? | x |  |  |  |  |
| ENPH | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  |  |  |
| FBP | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x | x |  |  |  |  |  |
| FLG | 0 | 4 | no |  |  |  |  |  |  | ? |  | x | x |  | x |  |  | ? | x |  |  |  | x |
| FND | 0 | 3 | yes |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  | x |
| FSLR | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  | x | x |
| GL | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  |  | x | ? | x |  |  |  | x |
| GLXY | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  |  | x |  |  | ? | x |  |  |  | x |
| GME | 0 | 5 | no |  |  |  |  |  |  |  |  |  | x | x | x | x |  | ? | x |  |  |  |  |
| HIMS | 0 | 4 | no |  |  |  |  |  |  |  |  | x |  | x | x |  |  |  | x |  |  |  | x |
| HL | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  | x |
| IIPR | 0 | 3 | no |  |  |  |  |  |  |  |  | x | x |  |  |  | x | ? |  |  |  |  |  |
| IMAX | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  | x |  |  |  | x |  |  |  |  |
| IMKTA | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  | x |  |  |
| IP | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  | x |
| IREN | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  | x | x |
| KLAR | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x | x |  |  |  | ? |  |  |  |  | x |
| KR | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x | x |  |  |  | ? | x |  |  |  | x |
| L | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  |  |
| LEN | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  | x |
| LMAT | 0 | 4 | no |  |  |  |  |  |  |  |  | x | x |  |  |  | x | x |  |  |  |  |  |
| LMND | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x | x |  |  |  | ? |  |  |  |  |  |
| LOGI | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  | x |  | ? | x |  |  |  |  |
| LQDA | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x | x | x |  |  |  |  |  |  |  | x |
| LUNR | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  |  |
| M | 0 | 4 | no |  |  |  |  |  |  | ? |  |  | x |  | x | x |  | ? | x |  |  |  | x |
| MAT | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  |  |
| MCHB | 0 | 4 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  | x | ? | x |  |  |  |  |
| MMSI | 0 | 3 | no |  |  |  |  |  |  |  |  |  | x |  |  |  | x | ? | x |  |  |  | x |
| MSTR | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  | x | x |
| MTB | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  |  | x | ? | x |  |  |  | x |
| NBIS | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  | x | x |
| NHI | 0 | 4 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  | x | ? | x |  |  |  |  |
| NOW | 0 | 3 | no |  |  |  |  |  |  |  |  | x |  | x | x |  |  |  |  |  |  | x | x |
| OKLO | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  | x |
| OMCL | 0 | 3 | yes |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  |  |
| ORCL | 0 | 4 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? | x |  |  | x | x |
| OSCR | 0 | 3 | no |  |  |  |  |  |  | ? |  |  |  | x | x |  |  | ? | x |  |  |  | x |
| OTTR | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  | x |  |  |  |  |  |  |
| PB | 0 | 3 | yes |  |  |  |  |  |  |  |  |  | x |  |  | x |  | x |  |  |  |  |  |
| PRDO | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  |  | ? | x |  |  |  |  |
| RACE | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| RDDT | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  |  | x |
| RDNT | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  |  | x | ? | x |  |  |  |  |
| RGTI | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  | ? |  |  |  |  | x |
| RIVN | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x | x | x |  |  | ? |  |  |  |  | x |
| SIG | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| SOFI | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  | x | x |
| TBBK | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  |  |  | x | ? |  |  |  |  |  |
| UGI | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  |  | x | ? | x |  |  |  | x |
| UPST | 0 | 3 | no |  |  |  |  |  |  | ? |  | x |  | x | x |  |  |  |  |  |  |  | x |
| VLY | 0 | 3 | yes |  |  |  |  |  |  | ? |  |  | x |  |  | x |  | ? | x |  |  |  | x |
| WAL | 0 | 3 | no |  |  |  |  |  |  |  |  | x | x |  |  |  | x |  |  |  |  |  |  |
| WDAY | 0 | 3 | no |  |  |  |  |  |  | ? |  |  | x |  |  |  | x | ? | x |  |  |  | x |
| WHR | 0 | 4 | no |  |  |  |  |  |  | ? |  | x | x | x | x |  |  | ? |  |  |  |  | x |
| WOLF | 0 | 3 | no |  |  |  |  |  |  | ? |  | x | x |  | x |  |  | ? |  |  |  |  | x |

### VOL (0)
_none_

CONFLICT (logged only, never a basket, DESIGN/110 §3): 66.

Ledger: emitted 142 (skipped 0), graded 504; ledger open.

Paper rows; read on the later of 2026-12-01 and 100 LONG episodes (DESIGN/110 §6); nothing here is a trade.
