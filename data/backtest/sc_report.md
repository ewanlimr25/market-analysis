# S-C backtest report (generated)


## Inputs

- entries: ['2026-03-13', '2026-03-20', '2026-03-27', '2026-05-01', '2026-05-08', '2026-05-15', '2026-05-22', '2026-05-29', '2026-06-05', '2026-06-12', '2026-06-18', '2026-06-26', '2026-07-02', '2026-07-10', '2026-07-17', '2026-07-24', '2026-07-31', '2026-08-07', '2026-08-14', '2026-08-21', '2026-08-28', '2026-09-04', '2026-09-11', '2026-09-18', '2026-09-25', '2026-10-02', '2026-10-09', '2026-10-16', '2026-10-23', '2026-10-30', '2026-11-06', '2026-11-13', '2026-11-20', '2026-11-27', '2026-12-04', '2026-12-11', '2026-12-18', '2026-12-24', '2026-12-31']
- n_weeks: 39
- prices_through: 2026-12-31
- sb_open: data/backtest/sb_marked.parquet (48 positions)
- params: {'price_min': 10.0, 'mcap_min': 1000000000.0, 'mcap_max': 20000000000.0, 'adv_min': 50000000.0, 'iv30d_min': 0.3, 'iv30d_max': 0.8, 'dte_cal_min': 20, 'dte_cal_max': 40, 'target_dte_cal': 28, 'atm_band': 0.025, 'leg_size_min': 5, 'spread_max': 0.08, 'select_n': 10, 'c2_excluded_sectors': ['Technology'], 'wing_sigma': 2.0, 'stress_sigma': 3.0}


## Count trigger (read at 40 graded forward entry-weeks per pair)

| pair | forward_weeks | required | status | scale_required |
|---|---|---|---|---|
| C1-SS | 8 | 40 | NOT DUE | 80 |
| C1-IB | 8 | 40 | NOT DUE | 80 |
| C2-SS | 8 | 40 | NOT DUE | 80 |
| C2-IB | 8 | 40 | NOT DUE | 80 |


## Mean net return on risk, entry-week series; NW(lag 4) t

| pair | window | n | weeks | mean_ror | median_ror | hit | nw_t | nw_p | net_usd_total | mean_cost_ror |
|---|---|---|---|---|---|---|---|---|---|---|
| C1-SS | M | 107 | 28 | +3.93% | +4.95% | +64.29% | 1.02 | 0.3161 | 5,754 | +0.85% |
| C1-IB | M | 107 | 28 | +4.10% | +5.36% | +57.14% | 0.6439 | 0.5251 | 1,881 | +2.11% |
| C2-SS | M | 96 | 27 | +3.69% | +5.36% | +70.37% | 0.8587 | 0.3983 | 5,698 | +0.90% |
| C2-IB | M | 96 | 27 | +3.08% | +5.17% | +59.26% | 0.4267 | 0.6731 | 1,544 | +2.15% |
| C1-SS | F-2026Q4 | 20 | 8 | +1.37% | +2.84% | +50.00% | 0.1899 | 0.8548 | -3,933 | +0.90% |
| C1-IB | F-2026Q4 | 20 | 8 | -0.78% | +0.87% | +50.00% | -0.0633 | 0.9513 | -4,574 | +2.22% |
| C2-SS | F-2026Q4 | 15 | 8 | +3.54% | +9.36% | +62.50% | 0.4584 | 0.6606 | -1,628 | +0.85% |
| C2-IB | F-2026Q4 | 15 | 8 | +2.49% | +10.88% | +50.00% | 0.1925 | 0.8528 | -2,418 | +2.11% |
| C1-SS | F | 20 | 8 | +1.37% | +2.84% | +50.00% | 0.1899 | 0.8548 | -3,933 | +0.90% |
| C1-IB | F | 20 | 8 | -0.78% | +0.87% | +50.00% | -0.0633 | 0.9513 | -4,574 | +2.22% |
| C2-SS | F | 15 | 8 | +3.54% | +9.36% | +62.50% | 0.4584 | 0.6606 | -1,628 | +0.85% |
| C2-IB | F | 15 | 8 | +2.49% | +10.88% | +50.00% | 0.1925 | 0.8528 | -2,418 | +2.11% |
| C1-SS | pooled | 127 | 28 | +3.93% | +4.95% | +64.29% | 1.02 | 0.3163 | 1,821 | +0.86% |
| C1-IB | pooled | 127 | 28 | +4.10% | +5.36% | +57.14% | 0.6436 | 0.5253 | -2,693 | +2.12% |
| C2-SS | pooled | 111 | 27 | +3.69% | +5.36% | +70.37% | 0.8585 | 0.3985 | 4,070 | +0.89% |
| C2-IB | pooled | 111 | 27 | +3.08% | +5.17% | +59.26% | 0.4265 | 0.6733 | -874.27 | +2.15% |


## BH(0.10) across the four pairs (pooled; descriptive before the read)

| pair | weeks | mean_ror | nw_t | nw_p | bh_pass |
|---|---|---|---|---|---|
| C1-SS | 28 | +3.93% | 1.02 | 0.3163 | no |
| C1-IB | 28 | +4.10% | 0.6436 | 0.5253 | no |
| C2-SS | 27 | +3.69% | 0.8585 | 0.3985 | no |
| C2-IB | 27 | +3.08% | 0.4265 | 0.6733 | no |


## Deflated Sharpe (6 trials, weekly series, pooled)

| pair | n | sr | sr_star | deflated_sr | dsr_prob | sr_star_null | deflated_sr_null | dsr_prob_null | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|
| C1-SS | 28 | 0.2064 | 0.0695 | 0.1369 | 0.7451 | 0.2502 | -0.0438 | 0.4165 | -0.6907 | 3.14 |
| C1-IB | 28 | 0.1269 | 0.0695 | 0.0574 | 0.6120 | 0.2502 | -0.1233 | 0.2705 | -0.7018 | 3.42 |
| C2-SS | 27 | 0.1844 | 0.0695 | 0.1149 | 0.6973 | 0.2502 | -0.0658 | 0.3836 | -1.33 | 5.66 |
| C2-IB | 27 | 0.0893 | 0.0695 | 0.0198 | 0.5379 | 0.2502 | -0.1609 | 0.2191 | -1.25 | 5.49 |


## PBO (CSCV over entry-week blocks; descriptive)

- pbo: 0.45714285714285713
- mean_logit: 0.06277784506674908
- n_combinations: 70
- n_configs: 4
- n_blocks: 8
- n_weeks: 28


## Month rule (net $ by expiry month at the frozen sizing, pooled)

| pair | n_months | median_month_usd | worst_month | worst_month_usd | worst_over_median | months_negative | month_rule_pass |
|---|---|---|---|---|---|---|---|
| C1-SS | 9 | 95.34 | 2026-12 | -4,004 | 42.00 | 4 | no |
| C1-IB | 9 | -481.14 | 2026-12 | -4,706 | — | 5 | no |
| C2-SS | 9 | 266.44 | 2026-09 | -2,976 | 11.17 | 3 | no |
| C2-IB | 9 | -12.38 | 2026-09 | -3,629 | — | 5 | no |


## Tail (pooled)

| pair | n | mean_ror | worst_ror | best_ror | worst_decile_share_of_loss | realized_stress | mean_without_worst_1pct | skew |
|---|---|---|---|---|---|---|---|---|
| C1-SS | 127 | -0.66% | -81.91% | +35.76% | +46.64% | 0 | -0.02% | -0.7279 |
| C1-IB | 127 | -3.96% | -102.94% | +60.59% | +43.11% | 0 | -3.17% | -0.5564 |
| C2-SS | 111 | +1.00% | -60.39% | +34.49% | +48.48% | 0 | +1.56% | -0.6050 |
| C2-IB | 111 | -1.76% | -102.04% | +60.23% | +45.96% | 0 | -0.84% | -0.5610 |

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
| C1-SS | T2 | 41 | 19 | +1.93% |
| C1-SS | T3 | 45 | 18 | +3.40% |
| C1-IB | T1 | 42 | 18 | -14.88% |
| C1-IB | T2 | 41 | 20 | +0.79% |
| C1-IB | T3 | 44 | 17 | +2.04% |
| C2-SS | T1 | 38 | 17 | -4.36% |
| C2-SS | T2 | 38 | 18 | +4.51% |
| C2-SS | T3 | 35 | 16 | +3.02% |
| C2-IB | T1 | 38 | 17 | -11.42% |
| C2-IB | T2 | 38 | 18 | +4.99% |
| C2-IB | T3 | 35 | 16 | +1.41% |


## Stratum: iv_tercile (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | T1 | 37 | 17 | +7.01% |
| C1-SS | T2 | 43 | 14 | -0.30% |
| C1-SS | T3 | 47 | 16 | -7.03% |
| C1-IB | T1 | 38 | 18 | +9.19% |
| C1-IB | T2 | 42 | 14 | -3.74% |
| C1-IB | T3 | 47 | 16 | -14.79% |
| C2-SS | T1 | 42 | 17 | +6.00% |
| C2-SS | T2 | 36 | 15 | +1.50% |
| C2-SS | T3 | 33 | 14 | -5.89% |
| C2-IB | T1 | 42 | 17 | +7.39% |
| C2-IB | T2 | 37 | 15 | -3.14% |
| C2-IB | T3 | 32 | 13 | -12.16% |


## Stratum: sector (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | Basic Materials | 13 | 10 | +1.97% |
| C1-SS | Communication Services | 8 | 6 | -6.75% |
| C1-SS | Consumer Cyclical | 21 | 14 | +9.73% |
| C1-SS | Consumer Defensive | 6 | 6 | +6.65% |
| C1-SS | Energy | 7 | 5 | -11.32% |
| C1-SS | Financial Services | 16 | 7 | -8.77% |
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
| C1-IB | Financial Services | 16 | 7 | -18.70% |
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
| C2-SS | Financial Services | 18 | 8 | -8.68% |
| C2-SS | Healthcare | 3 | 3 | -0.54% |
| C2-SS | Industrials | 17 | 10 | +13.00% |
| C2-SS | Real Estate | 2 | 2 | +15.04% |
| C2-SS | Utilities | 6 | 4 | -15.43% |
| C2-IB | Basic Materials | 19 | 12 | +0.23% |
| C2-IB | Communication Services | 8 | 6 | -11.68% |
| C2-IB | Consumer Cyclical | 24 | 15 | +5.80% |
| C2-IB | Consumer Defensive | 6 | 6 | +12.43% |
| C2-IB | Energy | 8 | 5 | -19.49% |
| C2-IB | Financial Services | 18 | 8 | -18.72% |
| C2-IB | Healthcare | 3 | 3 | -4.81% |
| C2-IB | Industrials | 17 | 10 | +19.08% |
| C2-IB | Real Estate | 2 | 2 | +19.17% |
| C2-IB | Utilities | 6 | 4 | -29.16% |


## Stratum: regime (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | CHOP | 84 | 16 | -1.24% |
| C1-SS | PULLBACK | 35 | 8 | -1.96% |
| C1-SS | UPTREND | 8 | 4 | +11.00% |
| C1-IB | CHOP | 84 | 16 | -5.20% |
| C1-IB | PULLBACK | 35 | 8 | -5.31% |
| C1-IB | UPTREND | 8 | 4 | +14.95% |
| C2-SS | CHOP | 79 | 15 | -2.93% |
| C2-SS | PULLBACK | 25 | 8 | +11.11% |
| C2-SS | UPTREND | 7 | 4 | +9.32% |
| C2-IB | CHOP | 79 | 15 | -8.34% |
| C2-IB | PULLBACK | 25 | 8 | +15.27% |
| C2-IB | UPTREND | 7 | 4 | +11.75% |


## Stratum: sb_gate (descriptive; cannot promote)

| pair | stratum | n | weeks | mean_ror |
|---|---|---|---|---|
| C1-SS | OFF:G1 | 19 | 4 | -4.23% |
| C1-SS | OFF:G2 | 42 | 12 | +6.24% |
| C1-SS | ON | 66 | 12 | -4.03% |
| C1-IB | OFF:G1 | 19 | 4 | -9.63% |
| C1-IB | OFF:G2 | 42 | 12 | +7.16% |
| C1-IB | ON | 66 | 12 | -9.40% |
| C2-SS | OFF:G1 | 10 | 4 | +8.94% |
| C2-SS | OFF:G2 | 39 | 11 | +4.49% |
| C2-SS | ON | 62 | 12 | -2.47% |
| C2-IB | OFF:G1 | 10 | 4 | +10.93% |
| C2-IB | OFF:G2 | 39 | 11 | +4.28% |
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
| C1-SS | 2026-12 | 2 | 1 | +26.51% |
| C1-IB | 2026-03 | 15 | 3 | -5.67% |
| C1-IB | 2026-05 | 16 | 4 | +12.80% |
| C1-IB | 2026-06 | 16 | 4 | +7.96% |
| C1-IB | 2026-07 | 6 | 2 | -13.64% |
| C1-IB | 2026-08 | 15 | 3 | +5.37% |
| C1-IB | 2026-09 | 19 | 4 | -3.27% |
| C1-IB | 2026-10 | 20 | 4 | -32.67% |
| C1-IB | 2026-11 | 18 | 3 | -6.55% |
| C1-IB | 2026-12 | 2 | 1 | +42.39% |
| C2-SS | 2026-03 | 14 | 3 | +6.92% |
| C2-SS | 2026-05 | 15 | 4 | +8.06% |
| C2-SS | 2026-06 | 15 | 3 | +5.26% |
| C2-SS | 2026-07 | 5 | 2 | +2.32% |
| C2-SS | 2026-08 | 15 | 3 | -4.62% |
| C2-SS | 2026-09 | 17 | 4 | -2.26% |
| C2-SS | 2026-10 | 18 | 4 | -14.53% |
| C2-SS | 2026-11 | 10 | 3 | +11.95% |
| C2-SS | 2026-12 | 2 | 1 | +26.51% |
| C2-IB | 2026-03 | 14 | 3 | +7.70% |
| C2-IB | 2026-05 | 15 | 4 | +10.44% |
| C2-IB | 2026-06 | 15 | 3 | +6.80% |
| C2-IB | 2026-07 | 5 | 2 | +4.16% |
| C2-IB | 2026-08 | 15 | 3 | -13.95% |
| C2-IB | 2026-09 | 17 | 4 | -6.07% |
| C2-IB | 2026-10 | 18 | 4 | -28.27% |
| C2-IB | 2026-11 | 10 | 3 | +15.44% |
| C2-IB | 2026-12 | 2 | 1 | +42.39% |


## Funnel: suppressed names by first failing filter (all weeks)

| variant | reason | n |
|---|---|---|
| C1 | F10 | 45 |
| C2 | C2_sector | 46 |
| C2 | F10 | 18 |
| all | F1 | 96217 |
| all | F2 | 42285 |
| all | F3 | 39369 |
| all | F4 | 29441 |
| all | F5 | 5206 |
| all | F6 | 4609 |
| all | F7 | 9987 |
| all | F8 | 12567 |
| all | F9 | 354 |


## Go / no-go (DESIGN/90 §6; forward t >= 2.0; criterion 4 on the null benchmark)

| pair | variant | structure | forward_weeks | required | status | scale_required | verdict | note |
|---|---|---|---|---|---|---|---|---|
| C1-SS | C1 | SS | 8 | 40 | NOT DUE | 80 | NOT DUE | 8 of 40 graded forward entry-weeks |
| C1-IB | C1 | IB | 8 | 40 | NOT DUE | 80 | NOT DUE | 8 of 40 graded forward entry-weeks |
| C2-SS | C2 | SS | 8 | 40 | NOT DUE | 80 | NOT DUE | 8 of 40 graded forward entry-weeks |
| C2-IB | C2 | IB | 8 | 40 | NOT DUE | 80 | NOT DUE | 8 of 40 graded forward entry-weeks |
