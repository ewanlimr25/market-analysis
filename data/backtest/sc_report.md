# S-C backtest report (generated)


## Inputs

- entries: ['2026-03-13', '2026-03-20', '2026-03-27', '2026-05-01', '2026-05-08', '2026-05-15', '2026-05-22', '2026-05-29', '2026-06-05', '2026-06-12', '2026-06-18', '2026-06-26', '2026-07-02', '2026-07-10', '2026-07-17', '2026-07-24', '2026-07-31', '2026-08-07', '2026-08-14', '2026-08-21', '2026-08-28', '2026-09-04', '2026-09-11', '2026-09-18', '2026-09-25', '2026-10-02', '2026-10-09', '2026-10-16', '2026-10-23', '2026-10-30', '2026-11-06', '2026-11-13', '2026-11-20', '2026-11-27', '2026-12-04']
- n_weeks: 35
- prices_through: 2026-12-04
- sb_open: data/backtest/sb_marked.parquet (48 positions)
- params: {'price_min': 10.0, 'mcap_min': 1000000000.0, 'mcap_max': 20000000000.0, 'adv_min': 50000000.0, 'iv30d_min': 0.3, 'iv30d_max': 0.8, 'dte_cal_min': 20, 'dte_cal_max': 40, 'target_dte_cal': 28, 'atm_band': 0.025, 'leg_size_min': 5, 'spread_max': 0.08, 'select_n': 10, 'c2_excluded_sectors': ['Technology'], 'wing_sigma': 2.0, 'stress_sigma': 3.0}


## Count trigger (read at 40 graded forward entry-weeks per pair)

| pair | forward_weeks | required | status | scale_required |
|---|---|---|---|---|
| C1-SS | 5 | 40 | NOT DUE | 80 |
| C1-IB | 5 | 40 | NOT DUE | 80 |
| C2-SS | 5 | 40 | NOT DUE | 80 |
| C2-IB | 5 | 40 | NOT DUE | 80 |


## Mean net return on risk, entry-week series; NW(lag 4) t

| pair | window | n | weeks | mean_ror | median_ror | hit | nw_t | nw_p | net_usd_total | mean_cost_ror |
|---|---|---|---|---|---|---|---|---|---|---|
| C1-SS | M | 98 | 25 | +3.13% | +4.85% | +64.00% | 0.7460 | 0.4629 | 7,878 | +0.83% |
| C1-IB | M | 98 | 25 | +2.83% | +4.83% | +56.00% | 0.4055 | 0.6887 | 4,343 | +2.05% |
| C2-SS | M | 91 | 24 | +2.27% | +4.76% | +66.67% | 0.5026 | 0.6201 | 5,787 | +0.89% |
| C2-IB | M | 91 | 24 | +0.79% | +5.07% | +58.33% | 0.1041 | 0.9180 | 2,133 | +2.13% |
| C1-SS | F-2026Q4 | 11 | 5 | -4.15% | -12.52% | +40.00% | -0.4822 | 0.6549 | -1,810 | +0.75% |
| C1-IB | F-2026Q4 | 11 | 5 | -10.07% | -25.67% | +40.00% | -0.6769 | 0.5356 | -2,112 | +1.85% |
| C2-SS | F-2026Q4 | 10 | 5 | -3.39% | -12.52% | +40.00% | -0.4148 | 0.6995 | -1,539 | +0.76% |
| C2-IB | F-2026Q4 | 10 | 5 | -8.84% | -25.67% | +40.00% | -0.6246 | 0.5661 | -1,829 | +1.87% |
| C1-SS | F | 11 | 5 | -4.15% | -12.52% | +40.00% | -0.4822 | 0.6549 | -1,810 | +0.75% |
| C1-IB | F | 11 | 5 | -10.07% | -25.67% | +40.00% | -0.6769 | 0.5356 | -2,112 | +1.85% |
| C2-SS | F | 10 | 5 | -3.39% | -12.52% | +40.00% | -0.4148 | 0.6995 | -1,539 | +0.76% |
| C2-IB | F | 10 | 5 | -8.84% | -25.67% | +40.00% | -0.6246 | 0.5661 | -1,829 | +1.87% |
| C1-SS | pooled | 109 | 25 | +3.13% | +4.85% | +64.00% | 0.7457 | 0.4631 | 6,068 | +0.83% |
| C1-IB | pooled | 109 | 25 | +2.83% | +4.83% | +56.00% | 0.4052 | 0.6889 | 2,230 | +2.03% |
| C2-SS | pooled | 101 | 24 | +2.27% | +4.76% | +66.67% | 0.5023 | 0.6202 | 4,248 | +0.88% |
| C2-IB | pooled | 101 | 24 | +0.79% | +5.07% | +58.33% | 0.1039 | 0.9181 | 303.63 | +2.10% |


## BH(0.10) across the four pairs (pooled; descriptive before the read)

| pair | weeks | mean_ror | nw_t | nw_p | bh_pass |
|---|---|---|---|---|---|
| C1-SS | 25 | +3.13% | 0.7457 | 0.4631 | no |
| C1-IB | 25 | +2.83% | 0.4052 | 0.6889 | no |
| C2-SS | 24 | +2.27% | 0.5023 | 0.6202 | no |
| C2-IB | 24 | +0.79% | 0.1039 | 0.9181 | no |


## Deflated Sharpe (6 trials, weekly series, pooled)

| pair | n | sr | sr_star | deflated_sr | dsr_prob | sr_star_null | deflated_sr_null | dsr_prob_null | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|
| C1-SS | 25 | 0.1639 | 0.0763 | 0.0876 | 0.6568 | 0.2654 | -0.1015 | 0.3199 | -0.7008 | 3.27 |
| C1-IB | 25 | 0.0869 | 0.0763 | 0.0106 | 0.5201 | 0.2654 | -0.1785 | 0.1985 | -0.7101 | 3.56 |
| C2-SS | 24 | 0.1109 | 0.0763 | 0.0346 | 0.5613 | 0.2654 | -0.1545 | 0.2453 | -1.28 | 5.45 |
| C2-IB | 24 | 0.0224 | 0.0763 | -0.0538 | 0.3995 | 0.2654 | -0.2429 | 0.1252 | -1.20 | 5.28 |


## PBO (CSCV over entry-week blocks; descriptive)

- pbo: 0.5142857142857142
- mean_logit: 0.11452190086984584
- n_combinations: 70
- n_configs: 4
- n_blocks: 8
- n_weeks: 25


## Month rule (net $ by expiry month at the frozen sizing, pooled)

| pair | n_months | median_month_usd | worst_month | worst_month_usd | worst_over_median | months_negative | month_rule_pass |
|---|---|---|---|---|---|---|---|
| C1-SS | 9 | 243.30 | 2026-11 | -2,258 | 9.28 | 3 | no |
| C1-IB | 9 | 216.54 | 2026-11 | -2,583 | 11.93 | 4 | no |
| C2-SS | 9 | 266.44 | 2026-09 | -2,976 | 11.17 | 3 | no |
| C2-IB | 9 | 216.54 | 2026-09 | -3,629 | 16.76 | 4 | no |


## Tail (pooled)

| pair | n | mean_ror | worst_ror | best_ror | worst_decile_share_of_loss | realized_stress | mean_without_worst_1pct | skew |
|---|---|---|---|---|---|---|---|---|
| C1-SS | 109 | -0.50% | -81.91% | +35.76% | +45.02% | 0 | +0.26% | -0.6958 |
| C1-IB | 109 | -3.69% | -102.63% | +60.59% | +41.90% | 0 | -2.78% | -0.5149 |
| C2-SS | 101 | -0.16% | -60.39% | +34.49% | +47.11% | 0 | +0.44% | -0.5840 |
| C2-IB | 101 | -3.63% | -102.04% | +60.23% | +44.75% | 0 | -2.65% | -0.5221 |

Worst 10 positions, C1-SS:

| ticker | entry | expiry | ror | net_usd |
|---|---|---|---|---|
| PATH | 2026-07-24 | 2026-08-21 | -81.91% | -766.11 |
| IREN | 2026-09-25 | 2026-10-23 | -60.39% | -1,204 |
| MARA | 2026-09-25 | 2026-10-23 | -55.73% | -336.80 |
| U | 2026-03-20 | 2026-04-17 | -52.04% | -488.31 |
| FOXA | 2026-06-26 | 2026-07-17 | -51.61% | -434.26 |
| ARWR | 2026-08-28 | 2026-09-18 | -50.88% | -1,073 |
| MARA | 2026-10-02 | 2026-10-30 | -50.61% | -282.66 |
| MARA | 2026-10-02 | 2026-10-30 | -50.53% | -282.16 |
| DINO | 2026-10-30 | 2026-11-20 | -45.47% | -1,545 |
| DINO | 2026-10-30 | 2026-11-20 | -45.47% | -1,545 |

Worst 10 positions, C1-IB:

| ticker | entry | expiry | ror | net_usd |
|---|---|---|---|---|
| PATH | 2026-07-24 | 2026-08-21 | -102.63% | -509.05 |
| IREN | 2026-09-25 | 2026-10-23 | -101.67% | -1,119 |
| MARA | 2026-09-25 | 2026-10-23 | -100.85% | -348.36 |
| U | 2026-03-20 | 2026-04-17 | -100.15% | -514.88 |
| MARA | 2026-10-02 | 2026-10-30 | -93.14% | -295.57 |
| MARA | 2026-10-02 | 2026-10-30 | -92.98% | -295.07 |
| ARWR | 2026-08-28 | 2026-09-18 | -90.21% | -1,100 |
| DINO | 2026-10-30 | 2026-11-20 | -89.07% | -1,606 |
| DINO | 2026-10-30 | 2026-11-20 | -89.07% | -1,606 |
| QBTS | 2026-10-02 | 2026-10-30 | -72.35% | -283.01 |

Worst 10 positions, C2-SS:

| ticker | entry | expiry | ror | net_usd |
|---|---|---|---|---|
| IREN | 2026-09-25 | 2026-10-23 | -60.39% | -1,204 |
| MARA | 2026-09-25 | 2026-10-23 | -55.73% | -336.80 |
| FOXA | 2026-06-26 | 2026-07-17 | -51.61% | -434.26 |
| ARWR | 2026-08-28 | 2026-09-18 | -50.88% | -1,073 |
| MARA | 2026-10-02 | 2026-10-30 | -50.61% | -282.66 |
| MARA | 2026-10-02 | 2026-10-30 | -50.53% | -282.16 |
| BROS | 2026-08-21 | 2026-09-18 | -50.52% | -584.48 |
| DINO | 2026-10-30 | 2026-11-20 | -45.47% | -1,545 |
| DINO | 2026-10-30 | 2026-11-20 | -45.47% | -1,545 |
| GIS | 2026-07-31 | 2026-08-21 | -39.98% | -274.06 |

Worst 10 positions, C2-IB:

| ticker | entry | expiry | ror | net_usd |
|---|---|---|---|---|
| BROS | 2026-08-21 | 2026-09-18 | -102.04% | -614.23 |
| IREN | 2026-09-25 | 2026-10-23 | -101.67% | -1,119 |
| MARA | 2026-09-25 | 2026-10-23 | -100.85% | -348.36 |
| MARA | 2026-10-02 | 2026-10-30 | -93.14% | -295.57 |
| MARA | 2026-10-02 | 2026-10-30 | -92.98% | -295.07 |
| ARWR | 2026-08-28 | 2026-09-18 | -90.21% | -1,100 |
| DINO | 2026-10-30 | 2026-11-20 | -89.07% | -1,606 |
| DINO | 2026-10-30 | 2026-11-20 | -89.07% | -1,606 |
| OKLO | 2026-10-09 | 2026-11-06 | -70.69% | -590.04 |
| OKLO | 2026-10-09 | 2026-11-06 | -70.69% | -590.04 |


## Stratum: cap_tercile (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | T1 | 36 | 17 | -8.16% |
| C1-SS | T2 | 35 | 17 | +7.41% |
| C1-SS | T3 | 38 | 15 | -0.52% |
| C1-IB | T1 | 36 | 17 | -16.61% |
| C1-IB | T2 | 35 | 17 | +10.26% |
| C1-IB | T3 | 38 | 15 | -4.31% |
| C2-SS | T1 | 34 | 16 | -5.46% |
| C2-SS | T2 | 35 | 17 | +5.82% |
| C2-SS | T3 | 32 | 14 | -1.08% |
| C2-IB | T1 | 34 | 16 | -13.33% |
| C2-IB | T2 | 35 | 17 | +7.42% |
| C2-IB | T3 | 32 | 14 | -5.42% |


## Stratum: iv_tercile (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | T1 | 34 | 16 | +6.02% |
| C1-SS | T2 | 35 | 14 | -4.14% |
| C1-SS | T3 | 40 | 14 | -2.85% |
| C1-IB | T1 | 34 | 16 | +8.34% |
| C1-IB | T2 | 35 | 14 | -10.54% |
| C1-IB | T3 | 40 | 14 | -7.93% |
| C2-SS | T1 | 36 | 16 | +5.31% |
| C2-SS | T2 | 35 | 15 | -2.86% |
| C2-SS | T3 | 30 | 12 | -3.58% |
| C2-IB | T1 | 36 | 16 | +6.26% |
| C2-IB | T2 | 35 | 15 | -8.43% |
| C2-IB | T3 | 30 | 12 | -9.91% |


## Stratum: sector (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | Basic Materials | 13 | 10 | +1.97% |
| C1-SS | Communication Services | 6 | 5 | -0.86% |
| C1-SS | Consumer Cyclical | 19 | 13 | +7.22% |
| C1-SS | Consumer Defensive | 6 | 6 | +6.65% |
| C1-SS | Energy | 5 | 4 | -17.01% |
| C1-SS | Financial Services | 14 | 6 | -13.81% |
| C1-SS | Healthcare | 2 | 2 | -12.95% |
| C1-SS | Industrials | 12 | 8 | +15.17% |
| C1-SS | Real Estate | 2 | 2 | +15.04% |
| C1-SS | Technology | 24 | 12 | -2.80% |
| C1-SS | Utilities | 6 | 4 | -15.43% |
| C1-IB | Basic Materials | 13 | 10 | +0.61% |
| C1-IB | Communication Services | 6 | 5 | -0.29% |
| C1-IB | Consumer Cyclical | 19 | 13 | +8.12% |
| C1-IB | Consumer Defensive | 6 | 6 | +12.43% |
| C1-IB | Energy | 5 | 4 | -36.47% |
| C1-IB | Financial Services | 14 | 6 | -27.43% |
| C1-IB | Healthcare | 2 | 2 | -26.34% |
| C1-IB | Industrials | 12 | 8 | +23.27% |
| C1-IB | Real Estate | 2 | 2 | +19.17% |
| C1-IB | Technology | 24 | 12 | -6.71% |
| C1-IB | Utilities | 6 | 4 | -29.16% |
| C2-SS | Basic Materials | 19 | 12 | +1.91% |
| C2-SS | Communication Services | 6 | 5 | -0.86% |
| C2-SS | Consumer Cyclical | 22 | 14 | +3.95% |
| C2-SS | Consumer Defensive | 6 | 6 | +6.65% |
| C2-SS | Energy | 6 | 4 | -11.84% |
| C2-SS | Financial Services | 16 | 7 | -13.08% |
| C2-SS | Healthcare | 3 | 3 | -0.54% |
| C2-SS | Industrials | 15 | 9 | +11.34% |
| C2-SS | Real Estate | 2 | 2 | +15.04% |
| C2-SS | Utilities | 6 | 4 | -15.43% |
| C2-IB | Basic Materials | 19 | 12 | +0.23% |
| C2-IB | Communication Services | 6 | 5 | -0.29% |
| C2-IB | Consumer Cyclical | 22 | 14 | +1.89% |
| C2-IB | Consumer Defensive | 6 | 6 | +12.43% |
| C2-IB | Energy | 6 | 4 | -26.91% |
| C2-IB | Financial Services | 16 | 7 | -26.35% |
| C2-IB | Healthcare | 3 | 3 | -4.81% |
| C2-IB | Industrials | 15 | 9 | +16.58% |
| C2-IB | Real Estate | 2 | 2 | +19.17% |
| C2-IB | Utilities | 6 | 4 | -29.16% |


## Stratum: regime (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | CHOP | 80 | 15 | -2.21% |
| C1-SS | PULLBACK | 23 | 7 | +3.80% |
| C1-SS | UPTREND | 6 | 3 | +5.83% |
| C1-IB | CHOP | 80 | 15 | -6.74% |
| C1-IB | PULLBACK | 23 | 7 | +4.45% |
| C1-IB | UPTREND | 6 | 3 | +5.80% |
| C2-SS | CHOP | 75 | 14 | -4.06% |
| C2-SS | PULLBACK | 21 | 7 | +13.13% |
| C2-SS | UPTREND | 5 | 3 | +2.45% |
| C2-IB | CHOP | 75 | 14 | -10.16% |
| C2-IB | PULLBACK | 21 | 7 | +18.94% |
| C2-IB | UPTREND | 5 | 3 | -0.50% |


## Stratum: sb_gate (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | OFF:G1 | 7 | 3 | +10.80% |
| C1-SS | OFF:G2 | 36 | 10 | +3.78% |
| C1-SS | ON | 66 | 12 | -4.03% |
| C1-IB | OFF:G1 | 7 | 3 | +15.05% |
| C1-IB | OFF:G2 | 36 | 10 | +3.14% |
| C1-IB | ON | 66 | 12 | -9.40% |
| C2-SS | OFF:G1 | 6 | 3 | +14.56% |
| C2-SS | OFF:G2 | 33 | 9 | +1.50% |
| C2-SS | ON | 62 | 12 | -2.47% |
| C2-IB | OFF:G1 | 6 | 3 | +20.89% |
| C2-IB | OFF:G2 | 33 | 9 | -0.64% |
| C2-IB | ON | 62 | 12 | -7.60% |


## Stratum: month (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | 2026-03 | 15 | 3 | -0.64% |
| C1-SS | 2026-05 | 16 | 4 | +9.43% |
| C1-SS | 2026-06 | 16 | 4 | +6.10% |
| C1-SS | 2026-07 | 6 | 2 | -11.72% |
| C1-SS | 2026-08 | 15 | 3 | +5.72% |
| C1-SS | 2026-09 | 19 | 4 | -0.47% |
| C1-SS | 2026-10 | 20 | 4 | -17.21% |
| C1-SS | 2026-11 | 2 | 1 | +22.30% |
| C1-IB | 2026-03 | 15 | 3 | -5.67% |
| C1-IB | 2026-05 | 16 | 4 | +12.80% |
| C1-IB | 2026-06 | 16 | 4 | +7.96% |
| C1-IB | 2026-07 | 6 | 2 | -13.64% |
| C1-IB | 2026-08 | 15 | 3 | +5.37% |
| C1-IB | 2026-09 | 19 | 4 | -3.27% |
| C1-IB | 2026-10 | 20 | 4 | -32.67% |
| C1-IB | 2026-11 | 2 | 1 | +33.68% |
| C2-SS | 2026-03 | 14 | 3 | +6.92% |
| C2-SS | 2026-05 | 15 | 4 | +8.06% |
| C2-SS | 2026-06 | 15 | 3 | +5.26% |
| C2-SS | 2026-07 | 5 | 2 | +2.32% |
| C2-SS | 2026-08 | 15 | 3 | -4.62% |
| C2-SS | 2026-09 | 17 | 4 | -2.26% |
| C2-SS | 2026-10 | 18 | 4 | -14.53% |
| C2-SS | 2026-11 | 2 | 1 | +22.30% |
| C2-IB | 2026-03 | 14 | 3 | +7.70% |
| C2-IB | 2026-05 | 15 | 4 | +10.44% |
| C2-IB | 2026-06 | 15 | 3 | +6.80% |
| C2-IB | 2026-07 | 5 | 2 | +4.16% |
| C2-IB | 2026-08 | 15 | 3 | -13.95% |
| C2-IB | 2026-09 | 17 | 4 | -6.07% |
| C2-IB | 2026-10 | 18 | 4 | -28.27% |
| C2-IB | 2026-11 | 2 | 1 | +33.68% |


## Funnel: suppressed names by first failing filter (all weeks)

| variant | reason | n |
|---|---|---|
| C1 | F10 | 44 |
| C2 | C2_sector | 37 |
| C2 | F10 | 18 |
| all | F1 | 87242 |
| all | F2 | 37593 |
| all | F3 | 35503 |
| all | F4 | 26352 |
| all | F5 | 5125 |
| all | F6 | 4028 |
| all | F7 | 9114 |
| all | F8 | 11009 |
| all | F9 | 309 |


## Go / no-go (DESIGN/90 §6; forward t >= 2.0; criterion 4 on the null benchmark)

| pair | variant | structure | forward_weeks | required | status | scale_required | verdict | note |
|---|---|---|---|---|---|---|---|---|
| C1-SS | C1 | SS | 5 | 40 | NOT DUE | 80 | NOT DUE | 5 of 40 graded forward entry-weeks |
| C1-IB | C1 | IB | 5 | 40 | NOT DUE | 80 | NOT DUE | 5 of 40 graded forward entry-weeks |
| C2-SS | C2 | SS | 5 | 40 | NOT DUE | 80 | NOT DUE | 5 of 40 graded forward entry-weeks |
| C2-IB | C2 | IB | 5 | 40 | NOT DUE | 80 | NOT DUE | 5 of 40 graded forward entry-weeks |
