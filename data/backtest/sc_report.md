# S-C backtest report (generated)


## Inputs

- entries: ['2026-03-13', '2026-03-20', '2026-03-27', '2026-05-01', '2026-05-08', '2026-05-15', '2026-05-22', '2026-05-29', '2026-06-05', '2026-06-12', '2026-06-18', '2026-06-26', '2026-07-02', '2026-07-10', '2026-07-17', '2026-07-24', '2026-07-31', '2026-08-07', '2026-08-14', '2026-08-21', '2026-08-28', '2026-09-04', '2026-09-11', '2026-09-18', '2026-09-25', '2026-10-02', '2026-10-09', '2026-10-16', '2026-10-23', '2026-10-30', '2026-11-06', '2026-11-13', '2026-11-20', '2026-11-27', '2026-12-04', '2026-12-11']
- n_weeks: 36
- prices_through: 2026-12-11
- sb_open: data/backtest/sb_marked.parquet (48 positions)
- params: {'price_min': 10.0, 'mcap_min': 1000000000.0, 'mcap_max': 20000000000.0, 'adv_min': 50000000.0, 'iv30d_min': 0.3, 'iv30d_max': 0.8, 'dte_cal_min': 20, 'dte_cal_max': 40, 'target_dte_cal': 28, 'atm_band': 0.025, 'leg_size_min': 5, 'spread_max': 0.08, 'select_n': 10, 'c2_excluded_sectors': ['Technology'], 'wing_sigma': 2.0, 'stress_sigma': 3.0}


## Count trigger (read at 40 graded forward entry-weeks per pair)

| pair | forward_weeks | required | status | scale_required |
|---|---|---|---|---|
| C1-SS | 6 | 40 | NOT DUE | 80 |
| C1-IB | 6 | 40 | NOT DUE | 80 |
| C2-SS | 6 | 40 | NOT DUE | 80 |
| C2-IB | 6 | 40 | NOT DUE | 80 |


## Mean net return on risk, entry-week series; NW(lag 4) t

| pair | window | n | weeks | mean_ror | median_ror | hit | nw_t | nw_p | net_usd_total | mean_cost_ror |
|---|---|---|---|---|---|---|---|---|---|---|
| C1-SS | M | 99 | 26 | +4.30% | +4.95% | +65.38% | 0.9981 | 0.3278 | 8,192 | +0.84% |
| C1-IB | M | 99 | 26 | +4.60% | +5.36% | +57.69% | 0.6482 | 0.5227 | 4,487 | +2.06% |
| C2-SS | M | 92 | 25 | +3.52% | +5.36% | +68.00% | 0.7566 | 0.4567 | 6,100 | +0.89% |
| C2-IB | M | 92 | 25 | +2.71% | +5.17% | +60.00% | 0.3483 | 0.7307 | 2,277 | +2.13% |
| C1-SS | F-2026Q4 | 12 | 6 | +2.13% | +4.89% | +50.00% | 0.1969 | 0.8516 | -1,496 | +0.78% |
| C1-IB | F-2026Q4 | 12 | 6 | -0.26% | +4.00% | +50.00% | -0.0143 | 0.9891 | -1,968 | +1.93% |
| C2-SS | F-2026Q4 | 11 | 6 | +2.76% | +4.89% | +50.00% | 0.2667 | 0.8004 | -1,225 | +0.79% |
| C2-IB | F-2026Q4 | 11 | 6 | +0.76% | +4.00% | +50.00% | 0.0443 | 0.9663 | -1,685 | +1.96% |
| C1-SS | F | 12 | 6 | +2.13% | +4.89% | +50.00% | 0.1969 | 0.8516 | -1,496 | +0.78% |
| C1-IB | F | 12 | 6 | -0.26% | +4.00% | +50.00% | -0.0143 | 0.9891 | -1,968 | +1.93% |
| C2-SS | F | 11 | 6 | +2.76% | +4.89% | +50.00% | 0.2667 | 0.8004 | -1,225 | +0.79% |
| C2-IB | F | 11 | 6 | +0.76% | +4.00% | +50.00% | 0.0443 | 0.9663 | -1,685 | +1.96% |
| C1-SS | pooled | 111 | 26 | +4.30% | +4.95% | +65.38% | 0.9978 | 0.3280 | 6,695 | +0.83% |
| C1-IB | pooled | 111 | 26 | +4.59% | +5.36% | +57.69% | 0.6480 | 0.5229 | 2,519 | +2.05% |
| C2-SS | pooled | 103 | 25 | +3.52% | +5.36% | +68.00% | 0.7564 | 0.4568 | 4,875 | +0.88% |
| C2-IB | pooled | 103 | 25 | +2.71% | +5.17% | +60.00% | 0.3481 | 0.7308 | 592.03 | +2.12% |


## BH(0.10) across the four pairs (pooled; descriptive before the read)

| pair | weeks | mean_ror | nw_t | nw_p | bh_pass |
|---|---|---|---|---|---|
| C1-SS | 26 | +4.30% | 0.9978 | 0.3280 | no |
| C1-IB | 26 | +4.59% | 0.6480 | 0.5229 | no |
| C2-SS | 25 | +3.52% | 0.7564 | 0.4568 | no |
| C2-IB | 25 | +2.71% | 0.3481 | 0.7308 | no |


## Deflated Sharpe (6 trials, weekly series, pooled)

| pair | n | sr | sr_star | deflated_sr | dsr_prob | sr_star_null | deflated_sr_null | dsr_prob_null | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|
| C1-SS | 26 | 0.2189 | 0.0777 | 0.1411 | 0.7431 | 0.2600 | -0.0412 | 0.4245 | -0.6501 | 3.18 |
| C1-IB | 26 | 0.1387 | 0.0777 | 0.0610 | 0.6139 | 0.2600 | -0.1213 | 0.2823 | -0.7014 | 3.46 |
| C2-SS | 25 | 0.1677 | 0.0777 | 0.0900 | 0.6546 | 0.2600 | -0.0923 | 0.3415 | -1.18 | 5.19 |
| C2-IB | 25 | 0.0756 | 0.0777 | -0.0022 | 0.4960 | 0.2600 | -0.1845 | 0.1937 | -1.16 | 5.12 |


## PBO (CSCV over entry-week blocks; descriptive)

- pbo: 0.4714285714285714
- mean_logit: 0.24735897829457545
- n_combinations: 70
- n_configs: 4
- n_blocks: 8
- n_weeks: 26


## Month rule (net $ by expiry month at the frozen sizing, pooled)

| pair | n_months | median_month_usd | worst_month | worst_month_usd | worst_over_median | months_negative | month_rule_pass |
|---|---|---|---|---|---|---|---|
| C1-SS | 9 | 861.02 | 2026-11 | -2,258 | 2.62 | 3 | yes |
| C1-IB | 9 | 504.93 | 2026-11 | -2,583 | 5.12 | 4 | no |
| C2-SS | 9 | 861.02 | 2026-09 | -2,976 | 3.46 | 3 | no |
| C2-IB | 9 | 504.93 | 2026-09 | -3,629 | 7.19 | 4 | no |


## Tail (pooled)

| pair | n | mean_ror | worst_ror | best_ror | worst_decile_share_of_loss | realized_stress | mean_without_worst_1pct | skew |
|---|---|---|---|---|---|---|---|---|
| C1-SS | 111 | +0.12% | -81.91% | +35.76% | +48.43% | 0 | +0.86% | -0.7034 |
| C1-IB | 111 | -2.75% | -102.63% | +60.59% | +45.15% | 0 | -1.84% | -0.5356 |
| C2-SS | 103 | +0.49% | -60.39% | +34.49% | +47.11% | 0 | +1.09% | -0.5916 |
| C2-IB | 103 | -2.61% | -102.04% | +60.23% | +44.75% | 0 | -1.64% | -0.5424 |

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
| C1-SS | T2 | 36 | 18 | +6.64% |
| C1-SS | T3 | 39 | 16 | +1.73% |
| C1-IB | T1 | 37 | 17 | -17.07% |
| C1-IB | T2 | 36 | 18 | +10.36% |
| C1-IB | T3 | 38 | 15 | -1.22% |
| C2-SS | T1 | 35 | 16 | -5.77% |
| C2-SS | T2 | 35 | 17 | +5.71% |
| C2-SS | T3 | 33 | 15 | +1.60% |
| C2-IB | T1 | 35 | 16 | -13.91% |
| C2-IB | T2 | 35 | 17 | +7.23% |
| C2-IB | T3 | 33 | 15 | -1.07% |


## Stratum: iv_tercile (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | T1 | 34 | 16 | +6.02% |
| C1-SS | T2 | 36 | 15 | -2.79% |
| C1-SS | T3 | 41 | 15 | -2.23% |
| C1-IB | T1 | 34 | 16 | +8.34% |
| C1-IB | T2 | 36 | 15 | -8.57% |
| C1-IB | T3 | 41 | 15 | -6.83% |
| C2-SS | T1 | 37 | 16 | +4.79% |
| C2-SS | T2 | 35 | 16 | +0.55% |
| C2-SS | T3 | 31 | 13 | -4.70% |
| C2-IB | T1 | 38 | 16 | +5.14% |
| C2-IB | T2 | 35 | 16 | -4.77% |
| C2-IB | T3 | 30 | 12 | -9.91% |


## Stratum: sector (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | Basic Materials | 13 | 10 | +1.97% |
| C1-SS | Communication Services | 6 | 5 | -0.86% |
| C1-SS | Consumer Cyclical | 21 | 14 | +9.73% |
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
| C1-IB | Consumer Cyclical | 21 | 14 | +11.99% |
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
| C2-SS | Consumer Cyclical | 24 | 15 | +6.41% |
| C2-SS | Consumer Defensive | 6 | 6 | +6.65% |
| C2-SS | Energy | 6 | 4 | -11.84% |
| C2-SS | Financial Services | 16 | 7 | -13.08% |
| C2-SS | Healthcare | 3 | 3 | -0.54% |
| C2-SS | Industrials | 15 | 9 | +11.34% |
| C2-SS | Real Estate | 2 | 2 | +15.04% |
| C2-SS | Utilities | 6 | 4 | -15.43% |
| C2-IB | Basic Materials | 19 | 12 | +0.23% |
| C2-IB | Communication Services | 6 | 5 | -0.29% |
| C2-IB | Consumer Cyclical | 24 | 15 | +5.80% |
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
| C1-SS | CHOP | 82 | 16 | -1.34% |
| C1-SS | PULLBACK | 23 | 7 | +3.80% |
| C1-SS | UPTREND | 6 | 3 | +5.83% |
| C1-IB | CHOP | 82 | 16 | -5.39% |
| C1-IB | PULLBACK | 23 | 7 | +4.45% |
| C1-IB | UPTREND | 6 | 3 | +5.80% |
| C2-SS | CHOP | 77 | 15 | -3.08% |
| C2-SS | PULLBACK | 21 | 7 | +13.13% |
| C2-SS | UPTREND | 5 | 3 | +2.45% |
| C2-IB | CHOP | 77 | 15 | -8.63% |
| C2-IB | PULLBACK | 21 | 7 | +18.94% |
| C2-IB | UPTREND | 5 | 3 | -0.50% |


## Stratum: sb_gate (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | OFF:G1 | 7 | 3 | +10.80% |
| C1-SS | OFF:G2 | 38 | 11 | +5.35% |
| C1-SS | ON | 66 | 12 | -4.03% |
| C1-IB | OFF:G1 | 7 | 3 | +15.05% |
| C1-IB | OFF:G2 | 38 | 11 | +5.54% |
| C1-IB | ON | 66 | 12 | -9.40% |
| C2-SS | OFF:G1 | 6 | 3 | +14.56% |
| C2-SS | OFF:G2 | 35 | 10 | +3.33% |
| C2-SS | ON | 62 | 12 | -2.47% |
| C2-IB | OFF:G1 | 6 | 3 | +20.89% |
| C2-IB | OFF:G2 | 35 | 10 | +2.19% |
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
| C1-SS | 2026-11 | 4 | 2 | +27.91% |
| C1-IB | 2026-03 | 15 | 3 | -5.67% |
| C1-IB | 2026-05 | 16 | 4 | +12.80% |
| C1-IB | 2026-06 | 16 | 4 | +7.96% |
| C1-IB | 2026-07 | 6 | 2 | -13.64% |
| C1-IB | 2026-08 | 15 | 3 | +5.37% |
| C1-IB | 2026-09 | 19 | 4 | -3.27% |
| C1-IB | 2026-10 | 20 | 4 | -32.67% |
| C1-IB | 2026-11 | 4 | 2 | +41.24% |
| C2-SS | 2026-03 | 14 | 3 | +6.92% |
| C2-SS | 2026-05 | 15 | 4 | +8.06% |
| C2-SS | 2026-06 | 15 | 3 | +5.26% |
| C2-SS | 2026-07 | 5 | 2 | +2.32% |
| C2-SS | 2026-08 | 15 | 3 | -4.62% |
| C2-SS | 2026-09 | 17 | 4 | -2.26% |
| C2-SS | 2026-10 | 18 | 4 | -14.53% |
| C2-SS | 2026-11 | 4 | 2 | +27.91% |
| C2-IB | 2026-03 | 14 | 3 | +7.70% |
| C2-IB | 2026-05 | 15 | 4 | +10.44% |
| C2-IB | 2026-06 | 15 | 3 | +6.80% |
| C2-IB | 2026-07 | 5 | 2 | +4.16% |
| C2-IB | 2026-08 | 15 | 3 | -13.95% |
| C2-IB | 2026-09 | 17 | 4 | -6.07% |
| C2-IB | 2026-10 | 18 | 4 | -28.27% |
| C2-IB | 2026-11 | 4 | 2 | +41.24% |


## Funnel: suppressed names by first failing filter (all weeks)

| variant | reason | n |
|---|---|---|
| C1 | F10 | 44 |
| C2 | C2_sector | 38 |
| C2 | F10 | 18 |
| all | F1 | 89499 |
| all | F2 | 38782 |
| all | F3 | 36466 |
| all | F4 | 27121 |
| all | F5 | 5151 |
| all | F6 | 4198 |
| all | F7 | 9205 |
| all | F8 | 11502 |
| all | F9 | 314 |


## Go / no-go (DESIGN/90 §6; forward t >= 2.0; criterion 4 on the null benchmark)

| pair | variant | structure | forward_weeks | required | status | scale_required | verdict | note |
|---|---|---|---|---|---|---|---|---|
| C1-SS | C1 | SS | 6 | 40 | NOT DUE | 80 | NOT DUE | 6 of 40 graded forward entry-weeks |
| C1-IB | C1 | IB | 6 | 40 | NOT DUE | 80 | NOT DUE | 6 of 40 graded forward entry-weeks |
| C2-SS | C2 | SS | 6 | 40 | NOT DUE | 80 | NOT DUE | 6 of 40 graded forward entry-weeks |
| C2-IB | C2 | IB | 6 | 40 | NOT DUE | 80 | NOT DUE | 6 of 40 graded forward entry-weeks |
