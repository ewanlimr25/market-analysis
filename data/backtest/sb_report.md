# S-B backtest report (generated)


## Inputs

- refreshed: {'index_vol_through': '2026-12-31', 'prices_through': '2026-12-31'}
- proxy: {'index_vol': ['1990-01-02', '2026-12-31'], 'sessions': ['2024-01-02', '2026-12-31'], 'n_sessions': 753}
- marked: {'panel': ['2026-03-13', '2026-12-31'], 'n_entry_sessions': 43}


## Gate ON share of entry sessions (proxy, by year)

| underlying | year | entry_sessions | gate_on | on_share |
|---|---|---|---|---|
| QQQ | 2024 | 48 | 23 | +47.92% |
| QQQ | 2025 | 52 | 15 | +28.85% |
| QQQ | 2026 | 49 | 23 | +46.94% |
| QQQ | all | 149 | 61 | +40.94% |
| SPY | 2024 | 48 | 22 | +45.83% |
| SPY | 2025 | 52 | 16 | +30.77% |
| SPY | 2026 | 49 | 23 | +46.94% |
| SPY | all | 149 | 61 | +40.94% |


## Proxy: mean net return on risk per position; NW(lag 2) t and expiry-clustered t

| sleeve | window | n | expiries | mean_ror | median_ror | hit | nw_t | nw_p | cl_t | cl_p | net_usd_total | mean_credit_over_width | mean_cost_over_credit | mean_x | mean_risk_usd |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | P1 | 15 | 15 | +1.05% | +5.47% | +93.33% | 0.2644 | 0.7953 | 0.2356 | 0.8171 | 537.26 | +5.38% | +3.54% | 15.89 | 1,867 |
| SPY-IC | P1 | 15 | 15 | +0.44% | +7.49% | +80.00% | 0.1135 | 0.9112 | 0.0941 | 0.9263 | -492.07 | +7.50% | +4.88% | 15.89 | 2,139 |
| QQQ-PS | P1 | 16 | 16 | -0.69% | +6.10% | +93.75% | -0.1140 | 0.9107 | -0.1034 | 0.9190 | -90.31 | +5.92% | +3.09% | 20.07 | 2,011 |
| QQQ-IC | P1 | 16 | 16 | -2.66% | +10.13% | +81.25% | -0.3515 | 0.7301 | -0.3514 | 0.7302 | -611.36 | +9.73% | +3.43% | 20.07 | 1,946 |
| SPY-PS | P2 | 14 | 14 | +5.14% | +5.68% | +92.86% | 10.81 | 0.0000 | 9.41 | 0.0000 | 1,739 | +5.52% | +2.80% | 18.13 | 2,436 |
| SPY-IC | P2 | 14 | 14 | +6.80% | +7.96% | +92.86% | 9.55 | 0.0000 | 8.25 | 0.0000 | 2,229 | +7.70% | +3.88% | 18.13 | 2,387 |
| QQQ-PS | P2 | 14 | 14 | +6.19% | +6.22% | +100.00% | 188.56 | 0.0000 | 139.83 | 0.0000 | 2,118 | +6.02% | +2.63% | 21.16 | 2,443 |
| QQQ-IC | P2 | 14 | 14 | +7.55% | +10.51% | +92.86% | 2.58 | 0.0227 | 2.48 | 0.0276 | 2,417 | +9.87% | +2.90% | 21.16 | 2,356 |
| SPY-PS | P3 | 32 | 32 | +2.38% | +5.70% | +93.75% | 0.8489 | 0.4025 | 0.8260 | 0.4151 | 1,739 | +5.54% | +2.54% | 18.05 | 2,886 |
| SPY-IC | P3 | 32 | 32 | +4.18% | +8.00% | +90.62% | 1.46 | 0.1554 | 1.41 | 0.1697 | 3,287 | +7.68% | +3.51% | 18.05 | 2,827 |
| QQQ-PS | P3 | 30 | 30 | +0.23% | +6.30% | +86.67% | 0.0587 | 0.9536 | 0.0658 | 0.9480 | -528.73 | +6.05% | +2.12% | 24.01 | 3,548 |
| QQQ-IC | P3 | 30 | 30 | +3.95% | +10.60% | +83.33% | 0.9974 | 0.3268 | 1.11 | 0.2782 | 3,348 | +9.88% | +2.31% | 24.01 | 3,421 |
| SPY-PS | pooled | 61 | 61 | +2.69% | +5.65% | +93.44% | 1.49 | 0.1408 | 1.45 | 0.1530 | 4,015 | +5.50% | +2.85% | 17.54 | 2,532 |
| SPY-IC | pooled | 61 | 61 | +3.86% | +7.93% | +88.52% | 2.07 | 0.0427 | 1.99 | 0.0511 | 5,024 | +7.64% | +3.93% | 17.54 | 2,557 |
| QQQ-PS | pooled | 61 | 61 | +1.46% | +6.20% | +91.80% | 0.5815 | 0.5631 | 0.6044 | 0.5478 | 1,790 | +6.01% | +2.49% | 22.41 | 2,907 |
| QQQ-IC | pooled | 61 | 61 | +3.16% | +10.51% | +85.25% | 1.07 | 0.2910 | 1.15 | 0.2535 | 5,624 | +9.84% | +2.73% | 22.41 | 2,805 |


## BH(0.10) across the four sleeves (proxy, pooled, on the NW p)

| sleeve | n | mean_ror | nw_t | nw_p | bh_pass |
|---|---|---|---|---|---|
| SPY-PS | 61 | +2.69% | 1.49 | 0.1408 | no |
| SPY-IC | 61 | +3.86% | 2.07 | 0.0427 | no |
| QQQ-PS | 61 | +1.46% | 0.5815 | 0.5631 | no |
| QQQ-IC | 61 | +3.16% | 1.07 | 0.2910 | no |


## Deflated Sharpe (6 trials) — proxy pooled

| sleeve | n | sr | sr_star | deflated_sr | dsr_prob | sr_star_null | deflated_sr_null | dsr_prob_null | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | 61 | 0.1853 | 0.0963 | 0.0890 | 0.6762 | 0.1665 | 0.0188 | 0.5385 | -5.42 | 32.56 |
| SPY-IC | 61 | 0.2548 | 0.0963 | 0.1585 | 0.7724 | 0.1665 | 0.0884 | 0.6614 | -4.93 | 28.57 |
| QQQ-PS | 61 | 0.0774 | 0.0963 | -0.0189 | 0.4502 | 0.1665 | -0.0891 | 0.2777 | -4.37 | 22.02 |
| QQQ-IC | 61 | 0.1476 | 0.0963 | 0.0513 | 0.6251 | 0.1665 | -0.0189 | 0.4534 | -3.29 | 13.50 |


## Deflated Sharpe (6 trials) — proxy P1

| sleeve | n | sr | sr_star | deflated_sr | dsr_prob | sr_star_null | deflated_sr_null | dsr_prob_null | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | 15 | 0.0608 | 0.0838 | -0.0230 | 0.4693 | 0.3357 | -0.2749 | 0.1790 | -3.87 | 17.99 |
| SPY-IC | 15 | 0.0243 | 0.0838 | -0.0595 | 0.4151 | 0.3357 | -0.3114 | 0.1310 | -3.16 | 13.60 |
| QQQ-PS | 16 | -0.0258 | 0.0838 | -0.1097 | 0.3271 | 0.3357 | -0.3615 | 0.0699 | -4.00 | 18.98 |
| QQQ-IC | 16 | -0.0878 | 0.0838 | -0.1717 | 0.2270 | 0.3357 | -0.4235 | 0.0324 | -2.58 | 9.15 |


## Deflated Sharpe (6 trials) — proxy P2

| sleeve | n | sr | sr_star | deflated_sr | dsr_prob | sr_star_null | deflated_sr_null | dsr_prob_null | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | 14 | 2.52 | 23.15 | -20.64 | 0.0000 | 0.3475 | 2.17 | 0.9058 | -3.71 | 16.80 |
| SPY-IC | 14 | 2.20 | 23.15 | -20.95 | 0.0000 | 0.3475 | 1.86 | 0.9662 | -2.32 | 7.03 |
| QQQ-PS | 14 | 37.37 | 23.15 | 14.22 | 0.9737 | 0.3475 | 37.02 | 1.0000 | -0.8537 | 2.91 |
| QQQ-IC | 14 | 0.6626 | 23.15 | -22.49 | 0.0000 | 0.3475 | 0.3151 | 0.6903 | -3.74 | 16.98 |


## Deflated Sharpe (6 trials) — proxy P3

| sleeve | n | sr | sr_star | deflated_sr | dsr_prob | sr_star_null | deflated_sr_null | dsr_prob_null | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | 32 | 0.1460 | 0.1331 | 0.0129 | 0.5205 | 0.2374 | -0.0914 | 0.3584 | -5.45 | 33.24 |
| SPY-IC | 32 | 0.2485 | 0.1331 | 0.1155 | 0.6498 | 0.2374 | 0.0112 | 0.5148 | -5.28 | 31.85 |
| QQQ-PS | 30 | 0.0120 | 0.1331 | -0.1211 | 0.2614 | 0.2374 | -0.2254 | 0.1171 | -3.37 | 13.77 |
| QQQ-IC | 30 | 0.2018 | 0.1331 | 0.0687 | 0.6088 | 0.2374 | -0.0356 | 0.4431 | -3.31 | 13.47 |


## PBO (CSCV over 16 entry blocks, proxy pooled)

- pbo: 0.5104118104118104
- mean_logit: 0.04025526369087066
- n_combinations: 12870
- n_configs: 4
- n_blocks: 16
- n_entries: 67


## Month rule (proxy; worst expiry-month vs median month, $ at frozen sizing)

| sleeve | n_months | median_month_usd | worst_month | worst_month_usd | worst_over_median | months_negative | month_rule_pass |
|---|---|---|---|---|---|---|---|
| SPY-PS | 28 | 240.10 | 2026-11 | -2,507 | 10.44 | 3 | no |
| SPY-IC | 28 | 264.47 | 2026-11 | -2,289 | 8.65 | 4 | no |
| QQQ-PS | 29 | 258.31 | 2026-11 | -3,384 | 13.10 | 3 | no |
| QQQ-IC | 29 | 397.25 | 2026-11 | -2,851 | 7.18 | 5 | no |


## Tail report (proxy, pooled)

| sleeve | n | mean_ror | worst_ror | worst_entry | best_ror | mean_win_ror | worst_decile_share_of_loss | full_width_losses | mean_without_worst_1pct | mean_without_best_1pct | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | 61 | +2.69% | -85.96% | 2026-10-30 | +6.12% | +5.65% | 1.00 | 0 | +4.17% | +2.63% | -5.42 | 29.56 |
| SPY-IC | 61 | +3.86% | -85.76% | 2026-10-30 | +8.42% | +7.74% | 0.9939 | 0 | +5.35% | +3.78% | -4.93 | 25.57 |
| QQQ-PS | 61 | +1.46% | -100.20% | 2024-07-12 | +6.60% | +6.18% | 1.00 | 1 | +3.15% | +1.37% | -4.37 | 19.02 |
| QQQ-IC | 61 | +3.16% | -95.11% | 2024-07-12 | +11.07% | +10.39% | 0.9477 | 0 | +4.79% | +3.02% | -3.29 | 10.50 |

Worst 10 positions, SPY-PS (pooled):

| entry | expiry | x | ror | net_usd |
|---|---|---|---|---|
| 2026-10-30 | 2026-11-20 | 19.42 | -85.96% | -2,917 |
| 2024-07-12 | 2024-08-02 | 12.46 | -61.38% | -932.00 |
| 2026-02-27 | 2026-03-20 | 19.86 | -8.97% | -271.21 |
| 2025-02-28 | 2025-03-21 | 19.63 | -1.94% | -51.25 |
| 2024-02-16 | 2024-03-08 | 14.24 | +5.19% | 83.63 |
| 2024-06-21 | 2024-07-12 | 13.20 | +5.23% | 84.26 |
| 2024-04-05 | 2024-04-26 | 16.03 | +5.27% | 94.91 |
| 2024-03-15 | 2024-04-05 | 14.41 | +5.32% | 85.71 |
| 2024-05-31 | 2024-06-21 | 12.92 | +5.34% | 80.95 |
| 2025-08-22 | 2025-09-12 | 14.22 | +5.36% | 111.71 |

Worst 10 positions, QQQ-PS (pooled):

| entry | expiry | x | ror | net_usd |
|---|---|---|---|---|
| 2024-07-12 | 2024-08-02 | 17.26 | -100.20% | -1,890 |
| 2026-10-30 | 2026-11-20 | 28.50 | -71.91% | -3,175 |
| 2026-10-09 | 2026-10-30 | 20.55 | -61.39% | -2,137 |
| 2026-10-02 | 2026-10-23 | 21.20 | -12.36% | -442.05 |
| 2026-10-16 | 2026-11-06 | 27.13 | -11.42% | -503.48 |
| 2024-07-19 | 2024-08-09 | 21.51 | +3.83% | 89.96 |
| 2024-02-02 | 2024-02-23 | 17.22 | +5.80% | 93.02 |
| 2024-03-08 | 2024-03-28 | 19.04 | +5.83% | 104.43 |
| 2025-02-28 | 2025-03-21 | 22.66 | +5.85% | 153.54 |
| 2024-02-16 | 2024-03-08 | 18.60 | +5.86% | 104.89 |


## Gate modes and sensitivities (proxy, pooled; descriptive)

| sensitivity | sleeve | n | mean_ror | nw_t | cl_t | net_usd_total | mean_cost_over_credit |
|---|---|---|---|---|---|---|---|
| base | SPY-PS | 61 | +2.69% | 1.49 | 1.45 | 4,015 | +2.85% |
| base | SPY-IC | 61 | +3.86% | 2.07 | 1.99 | 5,024 | +3.93% |
| base | QQQ-PS | 61 | +1.46% | 0.5815 | 0.6044 | 1,790 | +2.49% |
| base | QQQ-IC | 61 | +3.16% | 1.07 | 1.15 | 5,624 | +2.73% |
| gate_off | SPY-PS | 149 | +2.63% | 2.11 | 2.26 | 10,775 | +2.87% |
| gate_off | SPY-IC | 149 | +3.04% | 2.10 | 2.30 | 10,115 | +3.97% |
| gate_off | QQQ-PS | 149 | +1.54% | 0.8554 | 0.9994 | 7,793 | +2.53% |
| gate_off | QQQ-IC | 149 | +0.37% | 0.1422 | 0.1782 | 1,413 | +2.78% |
| g1_only | SPY-PS | 135 | +3.03% | 2.68 | 2.87 | 10,314 | +2.95% |
| g1_only | SPY-IC | 135 | +4.02% | 3.24 | 3.47 | 12,641 | +4.08% |
| g1_only | QQQ-PS | 135 | +1.75% | 0.9319 | 1.13 | 7,059 | +2.58% |
| g1_only | QQQ-IC | 135 | +1.67% | 0.6567 | 0.8282 | 6,330 | +2.84% |
| g2_only | SPY-PS | 74 | +1.90% | 0.9829 | 0.9350 | 4,289 | +2.70% |
| g2_only | SPY-IC | 74 | +2.35% | 1.15 | 1.06 | 3,363 | +3.75% |
| g2_only | QQQ-PS | 74 | +1.03% | 0.4338 | 0.4346 | 2,336 | +2.39% |
| g2_only | QQQ-IC | 74 | +0.93% | 0.3128 | 0.3195 | 2,052 | +2.63% |
| costs_x2 | SPY-PS | 61 | +2.52% | 1.40 | 1.36 | 3,770 | +5.69% |
| costs_x2 | SPY-IC | 61 | +3.53% | 1.90 | 1.82 | 4,531 | +7.87% |
| costs_x2 | QQQ-PS | 61 | +1.30% | 0.5185 | 0.5388 | 1,524 | +4.97% |
| costs_x2 | QQQ-IC | 61 | +2.86% | 0.9646 | 1.04 | 5,144 | +5.46% |
| wing_1.5 | SPY-PS | 61 | -2.23% | -0.9697 | -0.9334 | -2,448 | +18.98% |
| wing_1.5 | SPY-IC | 61 | -1.83% | -0.7334 | -0.7005 | -1,668 | +16.57% |
| wing_1.5 | QQQ-PS | 61 | -3.31% | -0.9965 | -1.12 | -4,389 | +11.21% |
| wing_1.5 | QQQ-IC | 61 | -1.93% | -0.4664 | -0.5198 | -1,809 | +6.98% |


## Other structures on the proxy (descriptive; not sleeves, never a verdict input)

Single legs, naked shorts and the call spread re-priced on the same entry rows with the frozen smile and costs. Risk: debit = premium; credit spread = width - credit; naked = the 2-sigma stress loss (the matching spread's max loss), Reg-T proxy margin beside. `PS` here is the champion recomputed as a check. Drafts: `ledger/challengers/drafts/sb-c-callspread.json`, `sb-c-nakedput-margin.json`.

| set | structure | underlying | n | mean_ror | nw_t | hit | mean_pnl_usd | worst_ror | mean_premium_usd | mean_margin_usd | total_pnl_usd |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gate ON | long_c1 | QQQ | 61 | -46.08% | -1.46 | +6.56% | -76.71 | -102.42% | 128.55 | — | -4,679 |
| gate ON | long_p1 | QQQ | 61 | -44.87% | -1.49 | +8.20% | -115.29 | -101.29% | 274.38 | — | -7,033 |
| gate ON | long_c2 | QQQ | 61 | -119.05% | -103.68 | +0.00% | -9.70 | -131.46% | 8.27 | — | -591.62 |
| gate ON | long_p2 | QQQ | 61 | -88.36% | -6.54 | +1.64% | -80.99 | -103.01% | 87.72 | — | -4,940 |
| gate ON | short_p1_naked | QQQ | 61 | +4.12% | 1.47 | +91.80% | 110.33 | -124.66% | -274.38 | 7,999 | 6,730 |
| gate ON | short_c1_naked | QQQ | 61 | +1.85% | 1.35 | +93.44% | 72.55 | -60.45% | -128.55 | 8,143 | 4,426 |
| gate ON | CS | QQQ | 61 | +1.52% | 1.11 | +91.80% | 62.85 | -60.78% | -120.28 | — | 3,834 |
| gate ON | PS | QQQ | 61 | +1.46% | 0.5815 | +91.80% | 29.34 | -100.20% | -186.67 | — | 1,790 |
| gate ON | long_c1 | SPY | 61 | -61.14% | -2.79 | +8.20% | -38.13 | -104.64% | 62.10 | — | -2,326 |
| gate ON | long_p1 | SPY | 61 | -68.52% | -3.48 | +4.92% | -153.82 | -101.32% | 229.91 | — | -9,383 |
| gate ON | long_c2 | SPY | 61 | -145.90% | -81.79 | +0.00% | -5.72 | -169.35% | 3.98 | — | -348.89 |
| gate ON | long_p2 | SPY | 61 | -102.32% | -1,340 | +0.00% | -83.65 | -103.23% | 81.81 | — | -5,103 |
| gate ON | short_p1_naked | SPY | 61 | +6.02% | 3.34 | +95.08% | 149.47 | -82.80% | -229.91 | 9,798 | 9,118 |
| gate ON | short_c1_naked | SPY | 61 | +1.31% | 2.52 | +91.80% | 34.13 | -16.13% | -62.10 | 9,970 | 2,082 |
| gate ON | CS | SPY | 61 | +1.09% | 2.09 | +91.80% | 28.41 | -16.35% | -58.12 | — | 1,733 |
| gate ON | PS | SPY | 61 | +2.69% | 1.49 | +93.44% | 65.82 | -85.96% | -148.09 | — | 4,015 |
| every Friday | long_c1 | QQQ | 149 | +16.45% | 0.3622 | +12.75% | 29.08 | -102.50% | 126.71 | — | 4,332 |
| every Friday | long_p1 | QQQ | 149 | -49.22% | -2.43 | +8.05% | -141.20 | -101.30% | 269.15 | — | -21,039 |
| every Friday | long_c2 | QQQ | 149 | -119.49% | -150.86 | +0.00% | -9.61 | -131.66% | 8.18 | — | -1,432 |
| every Friday | long_p2 | QQQ | 149 | -96.40% | -17.16 | +0.67% | -83.98 | -103.30% | 85.78 | — | -12,514 |
| every Friday | short_p1_naked | QQQ | 149 | +4.45% | 2.34 | +91.95% | 136.29 | -124.66% | -269.15 | 7,954 | 20,307 |
| every Friday | short_c1_naked | QQQ | 149 | -0.85% | -0.4329 | +87.25% | -33.21 | -90.15% | -126.71 | 8,096 | -4,948 |
| every Friday | CS | QQQ | 149 | -1.18% | -0.6008 | +85.91% | -42.82 | -90.50% | -118.53 | — | -6,380 |
| every Friday | PS | QQQ | 149 | +1.54% | 0.8554 | +91.95% | 52.30 | -100.20% | -183.36 | — | 7,793 |
| every Friday | long_c1 | SPY | 149 | -30.14% | -0.8645 | +8.05% | -6.58 | -104.95% | 62.45 | — | -980.87 |
| every Friday | long_p1 | SPY | 149 | -67.58% | -4.92 | +5.37% | -158.84 | -101.44% | 231.06 | — | -23,667 |
| every Friday | long_c2 | SPY | 149 | -146.59% | -104.49 | +0.00% | -5.79 | -175.18% | 4.04 | — | -862.05 |
| every Friday | long_p2 | SPY | 149 | -102.35% | -1,792 | +0.00% | -83.62 | -103.45% | 81.78 | — | -12,460 |
| every Friday | short_p1_naked | SPY | 149 | +5.95% | 4.78 | +94.63% | 154.48 | -92.22% | -231.06 | 9,689 | 23,018 |
| every Friday | short_c1_naked | SPY | 149 | +0.58% | 0.7036 | +91.95% | 2.58 | -59.74% | -62.45 | 9,858 | 384.09 |
| every Friday | CS | SPY | 149 | +0.35% | 0.4326 | +91.95% | -3.21 | -59.95% | -58.42 | — | -477.96 |
| every Friday | PS | SPY | 149 | +2.63% | 2.11 | +93.96% | 70.86 | -95.48% | -149.28 | — | 10,558 |


## Marked (panel): sleeve table

| sleeve | window | n | expiries | mean_ror | median_ror | hit | nw_t | nw_p | cl_t | cl_p | net_usd_total | mean_credit_over_width | mean_cost_over_credit | mean_x | mean_risk_usd |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | P3 | 14 | 14 | -0.99% | +5.33% | +92.86% | -0.1578 | 0.8770 | -0.1518 | 0.8817 | -615.82 | +5.55% | +2.86% | 18.04 | 3,095 |
| SPY-IC | P3 | 9 | 9 | -2.73% | +7.57% | +88.89% | -0.2837 | 0.7839 | -0.2633 | 0.7990 | -947.71 | +7.58% | +3.57% | 18.04 | 3,017 |
| QQQ-PS | P3 | 14 | 14 | -6.37% | +6.66% | +71.43% | -0.8717 | 0.3992 | -0.9178 | 0.3754 | -3,762 | +6.44% | +2.46% | 25.62 | 4,108 |
| QQQ-IC | P3 | 9 | 9 | -3.81% | +8.77% | +66.67% | -0.4648 | 0.6545 | -0.4297 | 0.6788 | -1,555 | +9.10% | +2.89% | 25.82 | 4,260 |
| SPY-PS | pooled | 14 | 14 | -0.99% | +5.33% | +92.86% | -0.1578 | 0.8770 | -0.1518 | 0.8817 | -615.82 | +5.55% | +2.86% | 18.04 | 3,095 |
| SPY-IC | pooled | 9 | 9 | -2.73% | +7.57% | +88.89% | -0.2837 | 0.7839 | -0.2633 | 0.7990 | -947.71 | +7.58% | +3.57% | 18.04 | 3,017 |
| QQQ-PS | pooled | 15 | 15 | -5.57% | +6.56% | +73.33% | -0.8500 | 0.4096 | -0.8559 | 0.4065 | -3,471 | +6.37% | +2.40% | 25.87 | 4,181 |
| QQQ-IC | pooled | 10 | 10 | -2.59% | +8.57% | +70.00% | -0.3816 | 0.7116 | -0.3229 | 0.7541 | -1,130 | +8.98% | +2.82% | 26.18 | 4,340 |


## Marked vs proxy on the same positions (§6.7 criterion 2)

| sleeve | n_marked | n_overlap | marked_mean_ror | proxy_mean_ror | gap_ror | marked_cost_ror | overlap_pass |
|---|---|---|---|---|---|---|---|
| SPY-PS | 14 | 14 | -0.99% | -0.83% | +0.16% | +0.16% | no |
| SPY-IC | 9 | 9 | -2.73% | -2.40% | +0.32% | +0.29% | no |
| QQQ-PS | 15 | 15 | -5.57% | -5.79% | -0.21% | +0.17% | no |
| QQQ-IC | 10 | 10 | -2.59% | -1.18% | +1.41% | +0.28% | no |


## Marked: tiers, credit, width, cost

| underlying | structure | n | graded | entry_tier_max | mean_credit | mean_width | mean_cost_over_credit |
|---|---|---|---|---|---|---|---|
| QQQ | IC | 10 | 10 | 1 | 4.30 | 47.70 | +2.82% |
| QQQ | PS | 15 | 15 | 1 | 2.86 | 44.67 | +2.40% |
| SPY | IC | 9 | 9 | 1 | 2.50 | 32.67 | +3.57% |
| SPY | PS | 14 | 14 | 1 | 1.84 | 32.79 | +2.86% |


## Marked: skipped entries by reason

| underlying | structure | reason | n |
|---|---|---|---|
| QQQ | IC | OFF:G1 | 5 |
| QQQ | IC | OFF:G2 | 22 |
| QQQ | IC | no_tier1_c2 | 5 |
| QQQ | PS | OFF:G1 | 5 |
| QQQ | PS | OFF:G2 | 22 |
| SPY | IC | OFF:G1 | 5 |
| SPY | IC | OFF:G2 | 23 |
| SPY | IC | no_tier1_c2 | 5 |
| SPY | PS | OFF:G1 | 5 |
| SPY | PS | OFF:G2 | 23 |


## Marked sensitivities (descriptive)

| sensitivity | sleeve | n | mean_ror | nw_t | net_usd_total |
|---|---|---|---|---|---|
| base | SPY-PS | 14 | -0.99% | -0.1578 | -615.82 |
| base | SPY-IC | 9 | -2.73% | -0.2837 | -947.71 |
| base | QQQ-PS | 15 | -5.57% | -0.8500 | -3,471 |
| base | QQQ-IC | 10 | -2.59% | -0.3816 | -1,130 |
| gate_off | SPY-PS | 34 | +2.98% | 1.15 | 3,030 |
| gate_off | SPY-IC | 27 | +1.72% | 0.4520 | 571.61 |
| gate_off | QQQ-PS | 34 | +1.27% | 0.3804 | 1,698 |
| gate_off | QQQ-IC | 27 | +0.76% | 0.1600 | 1,132 |
| band_0.15 | SPY-PS | 14 | -0.99% | -0.1578 | -615.82 |
| band_0.15 | SPY-IC | 9 | -2.73% | -0.2837 | -947.71 |
| band_0.15 | QQQ-PS | 12 | -8.42% | -1.03 | -4,202 |
| band_0.15 | QQQ-IC | 6 | -9.99% | -0.9924 | -2,658 |
| wing_1.5 | SPY-PS | 14 | -0.37% | -0.0501 | 627.50 |
| wing_1.5 | SPY-IC | 14 | -0.42% | -0.0559 | 615.82 |
| wing_1.5 | QQQ-PS | 15 | -10.59% | -0.9909 | -3,322 |
| wing_1.5 | QQQ-IC | 15 | -5.53% | -0.4774 | -1,580 |


## Go / no-go (DESIGN/80 §6.7; t >= 2.0; read 2026-12-01)

| sleeve | n_proxy | mean_proxy | nw_t_proxy | bh_pass | mean_p1 | mean_p2 | mean_p3 | n_marked | mean_marked | gap_ror | worst_over_median | deflated_sr | deflated_sr_null | forward_n | c1_proxy | c2_marked | c3_month | c4_dsr | c4_dsr_null | c5_scale | verdict | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | 61 | +2.69% | 1.49 | no | +1.05% | +5.14% | +2.38% | 14 | -0.99% | +0.16% | 10.44 | 0.0890 | 0.0188 | 6 | no | no | no | yes | yes | no | NO-GO | fails c1_proxy, c2_marked, c3_month |
| SPY-IC | 61 | +3.86% | 2.07 | no | +0.44% | +6.80% | +4.18% | 9 | -2.73% | +0.32% | 8.65 | 0.1585 | 0.0884 | 3 | no | no | no | yes | yes | no | NO-GO | fails c1_proxy, c2_marked, c3_month |
| QQQ-PS | 61 | +1.46% | 0.5815 | no | -0.69% | +6.19% | +0.23% | 15 | -5.57% | -0.21% | 13.10 | -0.0189 | -0.0891 | 8 | no | no | no | no | no | no | NO-GO | fails c1_proxy, c2_marked, c3_month, c4_dsr |
| QQQ-IC | 61 | +3.16% | 1.07 | no | -2.66% | +7.55% | +3.95% | 10 | -2.59% | +1.41% | 7.18 | 0.0513 | -0.0189 | 7 | no | no | no | yes | no | no | NO-GO | fails c1_proxy, c2_marked, c3_month |


## Appendix: columns and symbols

Layers, gate and position columns (DESIGN/80 §2 to §5):

| term | meaning |
|---|---|
| `sleeve` | one (underlying, structure): `SPY-PS`, `SPY-IC`, `QQQ-PS`, `QQQ-IC`. Never pooled across sleeves. |
| `PS / IC` | put spread (short `p1`, long `p2`) / iron condor (the put spread plus short `c1`, long `c2`). §3.5 |
| `p1, p2, c1, c2` | the four legs; targets `S(1-m)`, `S(1-2m)`, `S(1+m)`, `S(1+2m)` with wings at 2σ. §3.4 |
| `proxy` | layer 1: three years of positions priced from CBOE closes with a fixed smile and spread (§5.1). Every leg is tier 3. |
| `marked` | layer 2: positions priced from the panel's late prints (§5.2), each leg a tier-1 print. Pooled = the `P3` window only. |
| `forward` | layer 3: `ledger/sb/`, the paper positions the nightly emits from 2026-09-11. §5.3 |
| `window` | a proxy sub-period (`P1` 2023-09-08 to 2024-08-30; `P2` 2024-09-06 to 2025-08-29; `P3` 2025-09-05 to 2026-11-06); `pooled` = all three. |
| `gate, ON / OFF:G1 / OFF:G2 / UNKNOWN` | G1 = `VIX3M > VIX` (contango); G2 = `X > median(X, prior 20 sessions)`. ON needs both; `OFF:G1` failed G1 first, `OFF:G2` failed G2; UNKNOWN = an input missing, fail closed. Read on the prior session's closes. §2 |
| `X, x, mean_x` | the vol index for the underlying: VIX for SPY, VXN for QQQ. `x` on a row is the entry session's close; `mean_x` its average over the rows. §3.3 |
| `m` | the σ unit `X/100 × sqrt(DTE_cal/365)`; strikes sit at 1m and 2m from spot. §3.3 |
| `tier` | mark quality of a leg: 1 = late print with size ≥ 5 (marked entries); 3 = proxy model price; 4 = intrinsic at expiry (every exit). `entry_tier_max` is the worst leg on the row. |
| `credit` | net premium received per share at entry; `width` the distance `p1 − p2` (or the wider wing for an IC). |
| `max_loss_usd / risk_usd / contracts` | max loss per contract `(width − credit) × 100`; `contracts` is the largest count with max loss ≤ 3% of $100,000; `risk_usd` = max loss × contracts. §4 |
| `net_usd, net_usd_total` | P&L of the position at the frozen sizing after costs (half-spread per leg touch plus $0.65 a contract), and its sum over the cell. §3.8 |
| `ror, mean_ror, median_ror` | return on risk = `net_usd / risk_usd`; the primary unit. A full-width loss is −100%. |
| `hit` | share of positions with `ror > 0`. |
| `mean_risk_usd` | average `risk_usd` over the rows of the cell. |
| `credit_over_width, mean_credit_over_width` | credit as a share of width: how much of the max loss is collected up front. |
| `cost_over_credit, mean_cost_over_credit` | round-trip cost as a share of the credit collected. |

Statistics (§6.1 to §6.5):

| term | meaning |
|---|---|
| `n / expiries` | positions in the cell / distinct expiry sessions (the clusters). |
| `nw_t, nw_p` | Newey-West (Bartlett, lag 2) t of the mean `ror` on the entry-ordered series, and its p (Student t, n − 1 df). The primary t: weekly entries overlap three-deep. §6.1 |
| `cl_t, cl_p` | the same mean with the SE clustered by expiry session; the companion t, G − 1 df. |
| `bh_pass` | Benjamini-Hochberg at FDR 0.1 across the four sleeves on `nw_p`: true if the sleeve is rejected (its p survives the multiplicity charge). §6.3 |
| `sr` | per-position Sharpe, `mean(ror) / sd(ror)`, not annualised. |
| `sr_star` | the expected best Sharpe among 6 null trials (4 sleeves + 2 alternates), charging the observed cross-sleeve variance of the Sharpe. §6.3 |
| `deflated_sr` | `sr − sr_star`; > 0 is criterion 4. The pre-registered estimator. |
| `dsr_prob` | probabilistic Sharpe: P(true SR > `sr_star`) given the sample's skew and kurtosis. |
| `sr_star_null, deflated_sr_null, dsr_prob_null` | the same three charging the null sampling variance `1 / min(n)` instead of the observed cross-sleeve variance (D16). Reported beside the pre-registered version; when the two disagree the read records both and the null benchmark governs. |
| `skew, kurt` | sample skew and non-excess kurtosis of `ror` (a normal has kurt 3). Hold-to-expiry spreads are bimodal, so these are large. |
| `pbo` | probability of backtest overfitting (CSCV over 16 entry blocks): the share of in-sample / out-of-sample splits in which the best sleeve in-sample ranks below the median out-of-sample. 0.5 is coin-flip; the four sleeves are the configurations. |
| `mean_logit, n_combinations` | mean logit of the out-of-sample rank across splits (negative = worse than median); number of splits (half of the blocks in-sample). |
| `n_months, median_month_usd, worst_month, worst_month_usd` | net $ per expiry month at the frozen sizing; the median month, and the worst month and its $. |
| `worst_over_median` | `−worst_month_usd / median_month_usd`; the month rule needs a positive median and this ratio ≤ 3. §6.7(3) |
| `months_negative / month_rule_pass` | count of losing months / the rule's verdict. |
| `worst_ror, worst_entry, best_ror, mean_win_ror` | the single worst and best positions (and the worst one's entry date); mean `ror` over winning positions. |
| `worst_decile_share_of_loss` | share of all losses (in `ror`) sitting in the worst tenth of positions: tail concentration. |
| `full_width_losses` | positions that lost at least 98% of risk (the spread finished fully in the money). |
| `mean_without_worst_1pct / mean_without_best_1pct` | mean `ror` with the worst / best 1% of positions removed: how much of the mean is one tail. |

Sensitivities and skip reasons (§6.6; descriptive, cannot promote a configuration):

| term | meaning |
|---|---|
| `base` | the frozen rule: gate ON, frozen costs, wings at 2σ, strike band ±0.25σ. |
| `gate_off` | a position every entry Friday regardless of the gate (the gate's marginal value is base vs this). |
| `g1_only / g2_only` | gate = contango only / level-above-median only. |
| `costs_x2` | every cost doubled (proxy only). |
| `wing_1.5` | wings at 1.5σ instead of 2σ. |
| `band_0.15` | marked only: nearest tier-1 strike within ±0.15σ instead of ±0.25σ. |
| `skipped reason `OFF:G1`, `OFF:G2`` | no entry because the gate was off (which condition failed first). |
| `skipped reason `no_tier1_<leg>`` | no strike with a tier-1 print inside the band for that leg (marked layer only). |
| `skipped reason `degenerate_strikes`` | the order `p2 < p1 < S < c1 < c2` did not hold. |

Other structures on the proxy (descriptive; never a verdict input):

| term | meaning |
|---|---|
| `long_c1, long_p1, long_c2, long_p2` | one long leg at the 1σ or 2σ strike; risk = the premium paid, so −100% is the premium gone. |
| `short_p1_naked, short_c1_naked` | one short leg at 1σ with no wing; risk = the 2σ stress loss (the matching spread's max loss at the same strikes); `mean_margin_usd` is the Reg-T proxy margin per contract, reported for buying power only. |
| `CS` | call credit spread, short `c1` long `c2`; risk = width − credit. Not a sleeve; a challenger draft. |
| `PS (in this table)` | the champion put spread recomputed by the same code, as a check against the sleeve table. |
| `set` | `gate ON` = the champion's entry nights; `every Friday` = every entry session, gate ignored. |
| `mean_pnl_usd / total_pnl_usd / mean_premium_usd` | per one contract: mean and total net $, and the mean premium (positive = paid, negative = received). |

Go / no-go columns (§6.7; read 2026-12-01):

| term | meaning |
|---|---|
| `n_proxy, mean_proxy, nw_t_proxy` | pooled proxy count, mean `ror` and NW t. |
| `mean_p1, mean_p2, mean_p3` | mean `ror` in each proxy window; criterion 1 needs all three > 0. |
| `n_marked, mean_marked` | marked positions and their mean `ror` (the `P3` panel window). |
| `gap_ror` | on the (entry, sleeve) pairs both layers hold, `proxy mean − marked mean`; criterion 2 allows a gap up to the marked round-trip cost. |
| `forward_n` | graded champion positions in `ledger/sb/`; criterion 5 needs ≥ 40 with a positive mean. |
| `c1_proxy` | mean > 0, `nw_t ≥ 2`, `bh_pass`, and a positive mean in every window. |
| `c2_marked` | marked mean > 0 and the overlap check passes. |
| `c3_month` | the month rule (`worst_over_median`). |
| `c4_dsr` | `deflated_sr > 0`, the pre-registered estimator. |
| `c4_dsr_null` | `deflated_sr_null > 0`, the D16 companion; reported, does not enter the verdict. |
| `c5_scale` | the forward count trigger for sizing above one contract. |
| `verdict` | `GO-MIN`: clears 1 to 4, one contract at the read. `GO-SCALE`: also 5. `NO-GO`: fails one of 1 to 4 (the note names which). `NOT YET`: the proxy holds no positions for the sleeve. |

Percentages are `ror` unless the column says `usd`. Every threshold above is read from `engine/config.py`; none moves before the read.
