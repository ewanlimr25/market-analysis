# S-C backtest report (generated)


## Inputs

- entries: ['2026-03-13', '2026-03-20', '2026-03-27', '2026-05-01', '2026-05-08', '2026-05-15', '2026-05-22', '2026-05-29', '2026-06-05', '2026-06-12', '2026-06-18', '2026-06-26', '2026-07-02', '2026-07-10', '2026-07-17', '2026-07-24', '2026-07-31', '2026-08-07', '2026-08-14', '2026-08-21', '2026-08-28', '2026-09-04', '2026-09-11', '2026-09-18', '2026-09-25', '2026-10-02', '2026-10-09', '2026-10-16', '2026-10-23', '2026-10-30', '2026-11-06', '2026-11-13', '2026-11-20', '2026-11-27', '2026-12-04', '2026-12-11', '2026-12-18', '2026-12-24']
- n_weeks: 38
- prices_through: 2026-12-24
- sb_open: data/backtest/sb_marked.parquet (48 positions)
- params: {'price_min': 10.0, 'mcap_min': 1000000000.0, 'mcap_max': 20000000000.0, 'adv_min': 50000000.0, 'iv30d_min': 0.3, 'iv30d_max': 0.8, 'dte_cal_min': 20, 'dte_cal_max': 40, 'target_dte_cal': 28, 'atm_band': 0.025, 'leg_size_min': 5, 'spread_max': 0.08, 'select_n': 10, 'c2_excluded_sectors': ['Technology'], 'wing_sigma': 2.0, 'stress_sigma': 3.0}


## Count trigger (read at 40 graded forward entry-weeks per pair)

| pair | forward_weeks | required | status | scale_required |
|---|---|---|---|---|
| C1-SS | 7 | 40 | NOT DUE | 80 |
| C1-IB | 7 | 40 | NOT DUE | 80 |
| C2-SS | 7 | 40 | NOT DUE | 80 |
| C2-IB | 7 | 40 | NOT DUE | 80 |


## Mean net return on risk, entry-week series; NW(lag 4) t

| pair | window | n | weeks | mean_ror | median_ror | hit | nw_t | nw_p | net_usd_total | mean_cost_ror |
|---|---|---|---|---|---|---|---|---|---|---|
| C1-SS | M | 106 | 27 | +3.09% | +4.85% | +62.96% | 0.7945 | 0.4341 | 5,525 | +0.85% |
| C1-IB | M | 106 | 27 | +2.68% | +4.83% | +55.56% | 0.4155 | 0.6812 | 1,775 | +2.10% |
| C2-SS | M | 95 | 26 | +2.81% | +4.76% | +69.23% | 0.6598 | 0.5154 | 5,468 | +0.90% |
| C2-IB | M | 95 | 26 | +1.57% | +5.07% | +57.69% | 0.2187 | 0.8287 | 1,437 | +2.15% |
| C1-SS | F-2026Q4 | 19 | 7 | -2.22% | -12.52% | +42.86% | -0.3085 | 0.7681 | -4,163 | +0.89% |
| C1-IB | F-2026Q4 | 19 | 7 | -6.94% | -24.03% | +42.86% | -0.5658 | 0.5920 | -4,681 | +2.19% |
| C2-SS | F-2026Q4 | 14 | 7 | +0.25% | +0.50% | +57.14% | 0.0339 | 0.9741 | -1,857 | +0.84% |
| C2-IB | F-2026Q4 | 14 | 7 | -3.21% | -4.01% | +42.86% | -0.2536 | 0.8083 | -2,525 | +2.07% |
| C1-SS | F | 19 | 7 | -2.22% | -12.52% | +42.86% | -0.3085 | 0.7681 | -4,163 | +0.89% |
| C1-IB | F | 19 | 7 | -6.94% | -24.03% | +42.86% | -0.5658 | 0.5920 | -4,681 | +2.19% |
| C2-SS | F | 14 | 7 | +0.25% | +0.50% | +57.14% | 0.0339 | 0.9741 | -1,857 | +0.84% |
| C2-IB | F | 14 | 7 | -3.21% | -4.01% | +42.86% | -0.2536 | 0.8083 | -2,525 | +2.07% |
| C1-SS | pooled | 125 | 27 | +3.09% | +4.85% | +62.96% | 0.7942 | 0.4343 | 1,362 | +0.86% |
| C1-IB | pooled | 125 | 27 | +2.68% | +4.83% | +55.56% | 0.4152 | 0.6814 | -2,906 | +2.11% |
| C2-SS | pooled | 109 | 26 | +2.81% | +4.76% | +69.23% | 0.6596 | 0.5156 | 3,611 | +0.89% |
| C2-IB | pooled | 109 | 26 | +1.57% | +5.07% | +57.69% | 0.2185 | 0.8288 | -1,088 | +2.14% |


## BH(0.10) across the four pairs (pooled; descriptive before the read)

| pair | weeks | mean_ror | nw_t | nw_p | bh_pass |
|---|---|---|---|---|---|
| C1-SS | 27 | +3.09% | 0.7942 | 0.4343 | no |
| C1-IB | 27 | +2.68% | 0.4152 | 0.6814 | no |
| C2-SS | 26 | +2.81% | 0.6596 | 0.5156 | no |
| C2-IB | 26 | +1.57% | 0.2185 | 0.8288 | no |


## Deflated Sharpe (6 trials, weekly series, pooled)

| pair | n | sr | sr_star | deflated_sr | dsr_prob | sr_star_null | deflated_sr_null | dsr_prob_null | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|
| C1-SS | 27 | 0.1640 | 0.0701 | 0.0939 | 0.6742 | 0.2550 | -0.0910 | 0.3308 | -0.6663 | 3.17 |
| C1-IB | 27 | 0.0837 | 0.0701 | 0.0137 | 0.5270 | 0.2550 | -0.1712 | 0.1983 | -0.6780 | 3.48 |
| C2-SS | 26 | 0.1415 | 0.0701 | 0.0715 | 0.6272 | 0.2550 | -0.1134 | 0.3033 | -1.34 | 5.74 |
| C2-IB | 26 | 0.0458 | 0.0701 | -0.0243 | 0.4531 | 0.2550 | -0.2092 | 0.1548 | -1.26 | 5.58 |


## PBO (CSCV over entry-week blocks; descriptive)

- pbo: 0.4714285714285714
- mean_logit: 0.13526420652180668
- n_combinations: 70
- n_configs: 4
- n_blocks: 8
- n_weeks: 27


## Month rule (net $ by expiry month at the frozen sizing, pooled)

| pair | n_months | median_month_usd | worst_month | worst_month_usd | worst_over_median | months_negative | month_rule_pass |
|---|---|---|---|---|---|---|---|
| C1-SS | 9 | 95.34 | 2026-12 | -4,463 | 46.81 | 4 | no |
| C1-IB | 9 | -481.14 | 2026-12 | -4,920 | — | 5 | no |
| C2-SS | 9 | 266.44 | 2026-09 | -2,976 | 11.17 | 4 | no |
| C2-IB | 9 | -12.38 | 2026-09 | -3,629 | — | 5 | no |


## Tail (pooled)

| pair | n | mean_ror | worst_ror | best_ror | worst_decile_share_of_loss | realized_stress | mean_without_worst_1pct | skew |
|---|---|---|---|---|---|---|---|---|
| C1-SS | 125 | -1.10% | -81.91% | +35.76% | +46.64% | 0 | -0.45% | -0.7078 |
| C1-IB | 125 | -4.70% | -102.94% | +60.59% | +43.11% | 0 | -3.91% | -0.5338 |
| C2-SS | 109 | +0.54% | -60.39% | +34.49% | +45.04% | 0 | +1.10% | -0.5802 |
| C2-IB | 109 | -2.57% | -102.04% | +60.23% | +42.80% | 0 | -1.65% | -0.5353 |

Worst 10 positions, C1-SS:

| ticker | entry | expiry | ror | net_usd |
|---|---|---|---|---|
| PATH | 2026-07-24 | 2026-08-21 | -81.91% | -766.11 |
| AKAM | 2026-11-20 | 2026-12-18 | -65.55% | -2,241 |
| AKAM | 2026-11-20 | 2026-12-18 | -65.55% | -2,241 |
| IREN | 2026-09-25 | 2026-10-23 | -60.39% | -1,204 |
| MARA | 2026-09-25 | 2026-10-23 | -55.73% | -336.80 |
| U | 2026-03-20 | 2026-04-17 | -52.04% | -488.31 |
| FOXA | 2026-06-26 | 2026-07-17 | -51.61% | -434.26 |
| ARWR | 2026-08-28 | 2026-09-18 | -50.88% | -1,073 |
| MARA | 2026-10-02 | 2026-10-30 | -50.61% | -282.66 |
| MARA | 2026-10-02 | 2026-10-30 | -50.53% | -282.16 |

Worst 10 positions, C1-IB:

| ticker | entry | expiry | ror | net_usd |
|---|---|---|---|---|
| AKAM | 2026-11-20 | 2026-12-18 | -102.94% | -1,918 |
| AKAM | 2026-11-20 | 2026-12-18 | -102.94% | -1,918 |
| PATH | 2026-07-24 | 2026-08-21 | -102.63% | -509.05 |
| IREN | 2026-09-25 | 2026-10-23 | -101.67% | -1,119 |
| MARA | 2026-09-25 | 2026-10-23 | -100.85% | -348.36 |
| U | 2026-03-20 | 2026-04-17 | -100.15% | -514.88 |
| MARA | 2026-10-02 | 2026-10-30 | -93.14% | -295.57 |
| MARA | 2026-10-02 | 2026-10-30 | -92.98% | -295.07 |
| ARWR | 2026-08-28 | 2026-09-18 | -90.21% | -1,100 |
| DINO | 2026-10-30 | 2026-11-20 | -89.07% | -1,606 |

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
| C1-SS | T1 | 41 | 18 | -7.72% |
| C1-SS | T2 | 40 | 18 | +2.49% |
| C1-SS | T3 | 44 | 17 | +1.81% |
| C1-IB | T1 | 41 | 18 | -16.16% |
| C1-IB | T2 | 40 | 18 | +2.25% |
| C1-IB | T3 | 44 | 17 | -0.34% |
| C2-SS | T1 | 37 | 16 | -5.16% |
| C2-SS | T2 | 38 | 18 | +5.71% |
| C2-SS | T3 | 34 | 15 | +0.96% |
| C2-IB | T1 | 37 | 16 | -12.75% |
| C2-IB | T2 | 38 | 18 | +7.05% |
| C2-IB | T3 | 34 | 15 | -2.23% |


## Stratum: iv_tercile (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | T1 | 37 | 17 | +7.01% |
| C1-SS | T2 | 42 | 13 | -3.13% |
| C1-SS | T3 | 46 | 16 | -5.76% |
| C1-IB | T1 | 37 | 17 | +9.84% |
| C1-IB | T2 | 42 | 13 | -8.57% |
| C1-IB | T3 | 46 | 16 | -12.87% |
| C2-SS | T1 | 41 | 17 | +5.72% |
| C2-SS | T2 | 36 | 15 | -0.55% |
| C2-SS | T3 | 32 | 13 | -4.88% |
| C2-IB | T1 | 41 | 17 | +7.08% |
| C2-IB | T2 | 36 | 15 | -5.03% |
| C2-IB | T3 | 32 | 13 | -12.16% |


## Stratum: sector (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | Basic Materials | 13 | 10 | +1.97% |
| C1-SS | Communication Services | 8 | 6 | -6.75% |
| C1-SS | Consumer Cyclical | 21 | 14 | +9.73% |
| C1-SS | Consumer Defensive | 6 | 6 | +6.65% |
| C1-SS | Energy | 7 | 5 | -11.32% |
| C1-SS | Financial Services | 14 | 6 | -13.81% |
| C1-SS | Healthcare | 2 | 2 | -12.95% |
| C1-SS | Industrials | 14 | 9 | +16.64% |
| C1-SS | Real Estate | 2 | 2 | +15.04% |
| C1-SS | Technology | 32 | 13 | -7.04% |
| C1-SS | Utilities | 6 | 4 | -15.43% |
| C1-IB | Basic Materials | 13 | 10 | +0.61% |
| C1-IB | Communication Services | 8 | 6 | -11.68% |
| C1-IB | Consumer Cyclical | 21 | 14 | +11.99% |
| C1-IB | Consumer Defensive | 6 | 6 | +12.43% |
| C1-IB | Energy | 7 | 5 | -25.27% |
| C1-IB | Financial Services | 14 | 6 | -27.43% |
| C1-IB | Healthcare | 2 | 2 | -26.34% |
| C1-IB | Industrials | 14 | 9 | +25.36% |
| C1-IB | Real Estate | 2 | 2 | +19.17% |
| C1-IB | Technology | 32 | 13 | -13.54% |
| C1-IB | Utilities | 6 | 4 | -29.16% |
| C2-SS | Basic Materials | 19 | 12 | +1.91% |
| C2-SS | Communication Services | 8 | 6 | -6.75% |
| C2-SS | Consumer Cyclical | 24 | 15 | +6.41% |
| C2-SS | Consumer Defensive | 6 | 6 | +6.65% |
| C2-SS | Energy | 8 | 5 | -8.16% |
| C2-SS | Financial Services | 16 | 7 | -13.08% |
| C2-SS | Healthcare | 3 | 3 | -0.54% |
| C2-SS | Industrials | 17 | 10 | +13.00% |
| C2-SS | Real Estate | 2 | 2 | +15.04% |
| C2-SS | Utilities | 6 | 4 | -15.43% |
| C2-IB | Basic Materials | 19 | 12 | +0.23% |
| C2-IB | Communication Services | 8 | 6 | -11.68% |
| C2-IB | Consumer Cyclical | 24 | 15 | +5.80% |
| C2-IB | Consumer Defensive | 6 | 6 | +12.43% |
| C2-IB | Energy | 8 | 5 | -19.49% |
| C2-IB | Financial Services | 16 | 7 | -26.35% |
| C2-IB | Healthcare | 3 | 3 | -4.81% |
| C2-IB | Industrials | 17 | 10 | +19.08% |
| C2-IB | Real Estate | 2 | 2 | +19.17% |
| C2-IB | Utilities | 6 | 4 | -29.16% |


## Stratum: regime (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | CHOP | 84 | 16 | -1.24% |
| C1-SS | PULLBACK | 35 | 8 | -1.96% |
| C1-SS | UPTREND | 6 | 3 | +5.83% |
| C1-IB | CHOP | 84 | 16 | -5.20% |
| C1-IB | PULLBACK | 35 | 8 | -5.31% |
| C1-IB | UPTREND | 6 | 3 | +5.80% |
| C2-SS | CHOP | 79 | 15 | -2.93% |
| C2-SS | PULLBACK | 25 | 8 | +11.11% |
| C2-SS | UPTREND | 5 | 3 | +2.45% |
| C2-IB | CHOP | 79 | 15 | -8.34% |
| C2-IB | PULLBACK | 25 | 8 | +15.27% |
| C2-IB | UPTREND | 5 | 3 | -0.50% |


## Stratum: sb_gate (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | OFF:G1 | 19 | 4 | -4.23% |
| C1-SS | OFF:G2 | 40 | 11 | +5.23% |
| C1-SS | ON | 66 | 12 | -4.03% |
| C1-IB | OFF:G1 | 19 | 4 | -9.63% |
| C1-IB | OFF:G2 | 40 | 11 | +5.40% |
| C1-IB | ON | 66 | 12 | -9.40% |
| C2-SS | OFF:G1 | 10 | 4 | +8.94% |
| C2-SS | OFF:G2 | 37 | 10 | +3.30% |
| C2-SS | ON | 62 | 12 | -2.47% |
| C2-IB | OFF:G1 | 10 | 4 | +10.93% |
| C2-IB | OFF:G2 | 37 | 10 | +2.22% |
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
| C1-SS | 2026-11 | 18 | 3 | -2.14% |
| C1-IB | 2026-03 | 15 | 3 | -5.67% |
| C1-IB | 2026-05 | 16 | 4 | +12.80% |
| C1-IB | 2026-06 | 16 | 4 | +7.96% |
| C1-IB | 2026-07 | 6 | 2 | -13.64% |
| C1-IB | 2026-08 | 15 | 3 | +5.37% |
| C1-IB | 2026-09 | 19 | 4 | -3.27% |
| C1-IB | 2026-10 | 20 | 4 | -32.67% |
| C1-IB | 2026-11 | 18 | 3 | -6.55% |
| C2-SS | 2026-03 | 14 | 3 | +6.92% |
| C2-SS | 2026-05 | 15 | 4 | +8.06% |
| C2-SS | 2026-06 | 15 | 3 | +5.26% |
| C2-SS | 2026-07 | 5 | 2 | +2.32% |
| C2-SS | 2026-08 | 15 | 3 | -4.62% |
| C2-SS | 2026-09 | 17 | 4 | -2.26% |
| C2-SS | 2026-10 | 18 | 4 | -14.53% |
| C2-SS | 2026-11 | 10 | 3 | +11.95% |
| C2-IB | 2026-03 | 14 | 3 | +7.70% |
| C2-IB | 2026-05 | 15 | 4 | +10.44% |
| C2-IB | 2026-06 | 15 | 3 | +6.80% |
| C2-IB | 2026-07 | 5 | 2 | +4.16% |
| C2-IB | 2026-08 | 15 | 3 | -13.95% |
| C2-IB | 2026-09 | 17 | 4 | -6.07% |
| C2-IB | 2026-10 | 18 | 4 | -28.27% |
| C2-IB | 2026-11 | 10 | 3 | +15.44% |


## Funnel: suppressed names by first failing filter (all weeks)

| variant | reason | n |
|---|---|---|
| C1 | F10 | 45 |
| C2 | C2_sector | 46 |
| C2 | F10 | 18 |
| all | F1 | 93979 |
| all | F2 | 41113 |
| all | F3 | 38411 |
| all | F4 | 28643 |
| all | F5 | 5193 |
| all | F6 | 4583 |
| all | F7 | 9370 |
| all | F8 | 12461 |
| all | F9 | 352 |


## Go / no-go (DESIGN/90 §6; forward t >= 2.0; criterion 4 on the null benchmark)

| pair | variant | structure | forward_weeks | required | status | scale_required | verdict | note |
|---|---|---|---|---|---|---|---|---|
| C1-SS | C1 | SS | 7 | 40 | NOT DUE | 80 | NOT DUE | 7 of 40 graded forward entry-weeks |
| C1-IB | C1 | IB | 7 | 40 | NOT DUE | 80 | NOT DUE | 7 of 40 graded forward entry-weeks |
| C2-SS | C2 | SS | 7 | 40 | NOT DUE | 80 | NOT DUE | 7 of 40 graded forward entry-weeks |
| C2-IB | C2 | IB | 7 | 40 | NOT DUE | 80 | NOT DUE | 7 of 40 graded forward entry-weeks |
