# S-B backtest report (generated)


## Inputs

- refreshed: {'index_vol_through': '2026-12-18', 'prices_through': '2026-12-18'}
- proxy: {'index_vol': ['1990-01-02', '2026-12-18'], 'sessions': ['2023-12-19', '2026-12-18'], 'n_sessions': 753}
- marked: {'panel': ['2026-03-13', '2026-12-18'], 'n_entry_sessions': 41}


## Gate ON share of entry sessions (proxy, by year)

| underlying | year | entry_sessions | gate_on | on_share |
|---|---|---|---|---|
| QQQ | 2024 | 49 | 24 | +48.98% |
| QQQ | 2025 | 52 | 15 | +28.85% |
| QQQ | 2026 | 48 | 23 | +47.92% |
| QQQ | all | 149 | 62 | +41.61% |
| SPY | 2024 | 49 | 23 | +46.94% |
| SPY | 2025 | 52 | 16 | +30.77% |
| SPY | 2026 | 48 | 23 | +47.92% |
| SPY | all | 149 | 62 | +41.61% |


## Proxy: mean net return on risk per position; NW(lag 2) t and expiry-clustered t

| sleeve | window | n | expiries | mean_ror | median_ror | hit | nw_t | nw_p | cl_t | cl_p | net_usd_total | mean_credit_over_width | mean_cost_over_credit | mean_x | mean_risk_usd |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | P1 | 16 | 16 | +1.33% | +5.47% | +93.75% | 0.3534 | 0.7287 | 0.3176 | 0.7551 | 620.25 | +5.38% | +3.57% | 15.72 | 1,844 |
| SPY-IC | P1 | 16 | 16 | +0.89% | +7.50% | +81.25% | 0.2407 | 0.8130 | 0.2033 | 0.8416 | -264.46 | +7.50% | +4.92% | 15.72 | 2,191 |
| QQQ-PS | P1 | 17 | 17 | -0.31% | +6.10% | +94.12% | -0.0549 | 0.9569 | -0.0501 | 0.9607 | 0.5633 | +5.90% | +3.13% | 19.90 | 1,987 |
| QQQ-IC | P1 | 17 | 17 | -1.90% | +10.18% | +82.35% | -0.2623 | 0.7964 | -0.2658 | 0.7938 | -454.13 | +9.73% | +3.46% | 19.90 | 1,922 |
| SPY-PS | P2 | 14 | 14 | +5.14% | +5.68% | +92.86% | 10.81 | 0.0000 | 9.41 | 0.0000 | 1,739 | +5.52% | +2.80% | 18.13 | 2,436 |
| SPY-IC | P2 | 14 | 14 | +6.80% | +7.96% | +92.86% | 9.55 | 0.0000 | 8.25 | 0.0000 | 2,229 | +7.70% | +3.88% | 18.13 | 2,387 |
| QQQ-PS | P2 | 14 | 14 | +6.19% | +6.22% | +100.00% | 188.56 | 0.0000 | 139.83 | 0.0000 | 2,118 | +6.02% | +2.63% | 21.16 | 2,443 |
| QQQ-IC | P2 | 14 | 14 | +7.55% | +10.51% | +92.86% | 2.58 | 0.0227 | 2.48 | 0.0276 | 2,417 | +9.87% | +2.90% | 21.16 | 2,356 |
| SPY-PS | P3 | 32 | 32 | +2.38% | +5.70% | +93.75% | 0.8489 | 0.4025 | 0.8260 | 0.4151 | 1,739 | +5.54% | +2.54% | 18.05 | 2,886 |
| SPY-IC | P3 | 32 | 32 | +4.18% | +8.00% | +90.62% | 1.46 | 0.1554 | 1.41 | 0.1697 | 3,287 | +7.68% | +3.51% | 18.05 | 2,827 |
| QQQ-PS | P3 | 30 | 30 | +0.23% | +6.30% | +86.67% | 0.0587 | 0.9536 | 0.0658 | 0.9480 | -528.73 | +6.05% | +2.12% | 24.01 | 3,548 |
| QQQ-IC | P3 | 30 | 30 | +3.95% | +10.60% | +83.33% | 0.9974 | 0.3268 | 1.11 | 0.2782 | 3,348 | +9.88% | +2.31% | 24.01 | 3,421 |
| SPY-PS | pooled | 62 | 62 | +2.73% | +5.65% | +93.55% | 1.54 | 0.1283 | 1.50 | 0.1400 | 4,098 | +5.49% | +2.86% | 17.47 | 2,516 |
| SPY-IC | pooled | 62 | 62 | +3.92% | +7.92% | +88.71% | 2.14 | 0.0367 | 2.05 | 0.0442 | 5,252 | +7.64% | +3.96% | 17.47 | 2,563 |
| QQQ-PS | pooled | 62 | 62 | +1.53% | +6.20% | +91.94% | 0.6179 | 0.5390 | 0.6427 | 0.5228 | 1,881 | +6.00% | +2.51% | 22.33 | 2,886 |
| QQQ-IC | pooled | 62 | 62 | +3.27% | +10.51% | +85.48% | 1.12 | 0.2674 | 1.21 | 0.2297 | 5,781 | +9.84% | +2.75% | 22.33 | 2,784 |


## BH(0.10) across the four sleeves (proxy, pooled, on the NW p)

| sleeve | n | mean_ror | nw_t | nw_p | bh_pass |
|---|---|---|---|---|---|
| SPY-PS | 62 | +2.73% | 1.54 | 0.1283 | no |
| SPY-IC | 62 | +3.92% | 2.14 | 0.0367 | no |
| QQQ-PS | 62 | +1.53% | 0.6179 | 0.5390 | no |
| QQQ-IC | 62 | +3.27% | 1.12 | 0.2674 | no |


## Deflated Sharpe (6 trials) — proxy pooled

| sleeve | n | sr | sr_star | deflated_sr | dsr_prob | sr_star_null | deflated_sr_null | dsr_prob_null | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | 62 | 0.1899 | 0.0970 | 0.0929 | 0.6828 | 0.1651 | 0.0248 | 0.5505 | -5.47 | 33.09 |
| SPY-IC | 62 | 0.2609 | 0.0970 | 0.1639 | 0.7788 | 0.1651 | 0.0958 | 0.6733 | -4.97 | 29.03 |
| QQQ-PS | 62 | 0.0816 | 0.0970 | -0.0154 | 0.4594 | 0.1651 | -0.0835 | 0.2905 | -4.41 | 22.39 |
| QQQ-IC | 62 | 0.1541 | 0.0970 | 0.0570 | 0.6382 | 0.1651 | -0.0110 | 0.4727 | -3.32 | 13.73 |


## Deflated Sharpe (6 trials) — proxy P1

| sleeve | n | sr | sr_star | deflated_sr | dsr_prob | sr_star_null | deflated_sr_null | dsr_prob_null | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | 16 | 0.0794 | 0.0838 | -0.0044 | 0.4941 | 0.3250 | -0.2456 | 0.2061 | -4.00 | 18.99 |
| SPY-IC | 16 | 0.0508 | 0.0838 | -0.0330 | 0.4530 | 0.3250 | -0.2742 | 0.1636 | -3.27 | 14.37 |
| QQQ-PS | 17 | -0.0121 | 0.0838 | -0.0960 | 0.3469 | 0.3250 | -0.3372 | 0.0833 | -4.12 | 19.98 |
| QQQ-IC | 17 | -0.0645 | 0.0838 | -0.1483 | 0.2582 | 0.3250 | -0.3895 | 0.0442 | -2.68 | 9.72 |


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

- pbo: 0.49595959595959593
- mean_logit: 0.06264447236514255
- n_combinations: 12870
- n_configs: 4
- n_blocks: 16
- n_entries: 68


## Month rule (proxy; worst expiry-month vs median month, $ at frozen sizing)

| sleeve | n_months | median_month_usd | worst_month | worst_month_usd | worst_over_median | months_negative | month_rule_pass |
|---|---|---|---|---|---|---|---|
| SPY-PS | 28 | 240.10 | 2026-11 | -2,507 | 10.44 | 3 | no |
| SPY-IC | 28 | 295.09 | 2026-11 | -2,289 | 7.76 | 4 | no |
| QQQ-PS | 29 | 258.31 | 2026-11 | -3,384 | 13.10 | 3 | no |
| QQQ-IC | 29 | 397.25 | 2026-11 | -2,851 | 7.18 | 5 | no |


## Tail report (proxy, pooled)

| sleeve | n | mean_ror | worst_ror | worst_entry | best_ror | mean_win_ror | worst_decile_share_of_loss | full_width_losses | mean_without_worst_1pct | mean_without_best_1pct | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | 62 | +2.73% | -85.96% | 2026-10-30 | +6.12% | +5.65% | 1.00 | 0 | +4.19% | +2.68% | -5.47 | 30.09 |
| SPY-IC | 62 | +3.92% | -85.76% | 2026-10-30 | +8.42% | +7.74% | 0.9939 | 0 | +5.39% | +3.85% | -4.97 | 26.03 |
| QQQ-PS | 62 | +1.53% | -100.20% | 2024-07-12 | +6.60% | +6.17% | 1.00 | 1 | +3.19% | +1.44% | -4.41 | 19.39 |
| QQQ-IC | 62 | +3.27% | -95.11% | 2024-07-12 | +11.07% | +10.39% | 0.9477 | 0 | +4.88% | +3.14% | -3.32 | 10.73 |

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
| 2024-01-26 | 2024-02-16 | 17.03 | +5.66% | 90.87 |
| 2024-02-02 | 2024-02-23 | 17.22 | +5.80% | 93.02 |
| 2024-03-08 | 2024-03-28 | 19.04 | +5.83% | 104.43 |
| 2025-02-28 | 2025-03-21 | 22.66 | +5.85% | 153.54 |


## Gate modes and sensitivities (proxy, pooled; descriptive)

| sensitivity | sleeve | n | mean_ror | nw_t | cl_t | net_usd_total | mean_cost_over_credit |
|---|---|---|---|---|---|---|---|
| base | SPY-PS | 62 | +2.73% | 1.54 | 1.50 | 4,098 | +2.86% |
| base | SPY-IC | 62 | +3.92% | 2.14 | 2.05 | 5,252 | +3.96% |
| base | QQQ-PS | 62 | +1.53% | 0.6179 | 0.6427 | 1,881 | +2.51% |
| base | QQQ-IC | 62 | +3.27% | 1.12 | 1.21 | 5,781 | +2.75% |
| gate_off | SPY-PS | 149 | +2.62% | 2.11 | 2.25 | 10,654 | +2.88% |
| gate_off | SPY-IC | 149 | +3.03% | 2.10 | 2.30 | 10,065 | +3.98% |
| gate_off | QQQ-PS | 149 | +1.53% | 0.8525 | 0.9959 | 7,598 | +2.54% |
| gate_off | QQQ-IC | 149 | +0.36% | 0.1406 | 0.1763 | 1,111 | +2.79% |
| g1_only | SPY-PS | 135 | +3.02% | 2.67 | 2.87 | 10,193 | +2.97% |
| g1_only | SPY-IC | 135 | +4.02% | 3.22 | 3.46 | 12,591 | +4.10% |
| g1_only | QQQ-PS | 135 | +1.74% | 0.9271 | 1.12 | 6,865 | +2.60% |
| g1_only | QQQ-IC | 135 | +1.66% | 0.6536 | 0.8260 | 6,028 | +2.85% |
| g2_only | SPY-PS | 75 | +1.95% | 1.02 | 0.9712 | 4,372 | +2.72% |
| g2_only | SPY-IC | 75 | +2.42% | 1.20 | 1.10 | 3,591 | +3.77% |
| g2_only | QQQ-PS | 75 | +1.09% | 0.4657 | 0.4669 | 2,427 | +2.41% |
| g2_only | QQQ-IC | 75 | +1.06% | 0.3581 | 0.3664 | 2,210 | +2.65% |
| costs_x2 | SPY-PS | 62 | +2.57% | 1.45 | 1.40 | 3,850 | +5.73% |
| costs_x2 | SPY-IC | 62 | +3.59% | 1.96 | 1.88 | 4,745 | +7.92% |
| costs_x2 | QQQ-PS | 62 | +1.37% | 0.5535 | 0.5756 | 1,611 | +5.01% |
| costs_x2 | QQQ-IC | 62 | +2.97% | 1.02 | 1.10 | 5,295 | +5.50% |
| wing_1.5 | SPY-PS | 62 | -2.17% | -0.9557 | -0.9204 | -2,404 | +19.01% |
| wing_1.5 | SPY-IC | 62 | -1.72% | -0.7025 | -0.6718 | -1,565 | +16.62% |
| wing_1.5 | QQQ-PS | 62 | -3.23% | -0.9878 | -1.11 | -4,352 | +11.43% |
| wing_1.5 | QQQ-IC | 62 | -1.77% | -0.4356 | -0.4861 | -1,622 | +7.04% |


## Other structures on the proxy (descriptive; not sleeves, never a verdict input)

Single legs, naked shorts and the call spread re-priced on the same entry rows with the frozen smile and costs. Risk: debit = premium; credit spread = width - credit; naked = the 2-sigma stress loss (the matching spread's max loss), Reg-T proxy margin beside. `PS` here is the champion recomputed as a check. Drafts: `ledger/challengers/drafts/sb-c-callspread.json`, `sb-c-nakedput-margin.json`.

| set | structure | underlying | n | mean_ror | nw_t | hit | mean_pnl_usd | worst_ror | mean_premium_usd | mean_margin_usd | total_pnl_usd |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gate ON | long_c1 | QQQ | 62 | -46.99% | -1.51 | +6.45% | -76.69 | -102.42% | 127.67 | — | -4,755 |
| gate ON | long_p1 | QQQ | 62 | -45.78% | -1.54 | +8.06% | -115.80 | -101.33% | 272.30 | — | -7,180 |
| gate ON | long_c2 | QQQ | 62 | -119.21% | -102.58 | +0.00% | -9.64 | -131.46% | 8.21 | — | -597.72 |
| gate ON | long_p2 | QQQ | 62 | -88.60% | -6.66 | +1.61% | -80.53 | -103.23% | 87.12 | — | -4,993 |
| gate ON | short_p1_naked | QQQ | 62 | +4.20% | 1.52 | +91.94% | 110.86 | -124.66% | -272.30 | 7,975 | 6,873 |
| gate ON | short_c1_naked | QQQ | 62 | +1.89% | 1.41 | +93.55% | 72.55 | -60.45% | -127.67 | 8,119 | 4,498 |
| gate ON | CS | QQQ | 62 | +1.56% | 1.16 | +91.94% | 62.91 | -60.78% | -119.46 | — | 3,900 |
| gate ON | PS | QQQ | 62 | +1.53% | 0.6179 | +91.94% | 30.33 | -100.20% | -185.18 | — | 1,881 |
| gate ON | long_c1 | SPY | 62 | -61.85% | -2.87 | +8.06% | -38.13 | -104.68% | 61.68 | — | -2,364 |
| gate ON | long_p1 | SPY | 62 | -69.05% | -3.56 | +4.84% | -153.51 | -101.36% | 228.34 | — | -9,518 |
| gate ON | long_c2 | SPY | 62 | -146.20% | -79.84 | +0.00% | -5.69 | -169.35% | 3.95 | — | -352.92 |
| gate ON | long_p2 | SPY | 62 | -102.34% | -1,277 | +0.00% | -83.08 | -103.46% | 81.24 | — | -5,151 |
| gate ON | short_p1_naked | SPY | 62 | +6.06% | 3.42 | +95.16% | 149.17 | -82.80% | -228.34 | 9,770 | 9,249 |
| gate ON | short_c1_naked | SPY | 62 | +1.33% | 2.59 | +91.94% | 34.14 | -16.13% | -61.68 | 9,940 | 2,117 |
| gate ON | CS | SPY | 62 | +1.10% | 2.15 | +91.94% | 28.45 | -16.35% | -57.73 | — | 1,764 |
| gate ON | PS | SPY | 62 | +2.73% | 1.54 | +93.55% | 66.09 | -85.96% | -147.10 | — | 4,098 |
| every Friday | long_c1 | QQQ | 149 | +16.44% | 0.3620 | +12.75% | 29.86 | -102.50% | 125.93 | — | 4,450 |
| every Friday | long_p1 | QQQ | 149 | -49.23% | -2.43 | +8.05% | -139.40 | -101.33% | 267.36 | — | -20,771 |
| every Friday | long_c2 | QQQ | 149 | -119.61% | -150.91 | +0.00% | -9.55 | -131.66% | 8.12 | — | -1,423 |
| every Friday | long_p2 | QQQ | 149 | -96.41% | -17.16 | +0.67% | -83.51 | -103.30% | 85.31 | — | -12,443 |
| every Friday | short_p1_naked | QQQ | 149 | +4.45% | 2.34 | +91.95% | 134.51 | -124.66% | -267.36 | 7,944 | 20,041 |
| every Friday | short_c1_naked | QQQ | 149 | -0.85% | -0.4322 | +87.25% | -33.99 | -90.15% | -125.93 | 8,086 | -5,064 |
| every Friday | CS | QQQ | 149 | -1.18% | -0.6003 | +85.91% | -43.54 | -90.50% | -117.80 | — | -6,487 |
| every Friday | PS | QQQ | 149 | +1.53% | 0.8525 | +91.95% | 51.00 | -100.20% | -182.05 | — | 7,598 |
| every Friday | long_c1 | SPY | 149 | -30.15% | -0.8648 | +8.05% | -6.26 | -104.95% | 62.14 | — | -933.25 |
| every Friday | long_p1 | SPY | 149 | -67.59% | -4.92 | +5.37% | -157.59 | -101.44% | 229.82 | — | -23,481 |
| every Friday | long_c2 | SPY | 149 | -146.79% | -104.19 | +0.00% | -5.76 | -175.18% | 4.02 | — | -858.74 |
| every Friday | long_p2 | SPY | 149 | -102.36% | -1,767 | +0.00% | -83.19 | -103.46% | 81.36 | — | -12,396 |
| every Friday | short_p1_naked | SPY | 149 | +5.95% | 4.78 | +94.63% | 153.24 | -92.22% | -229.82 | 9,672 | 22,833 |
| every Friday | short_c1_naked | SPY | 149 | +0.58% | 0.7046 | +91.95% | 2.27 | -59.74% | -62.14 | 9,840 | 337.54 |
| every Friday | CS | SPY | 149 | +0.35% | 0.4331 | +91.95% | -3.50 | -59.95% | -58.12 | — | -521.20 |
| every Friday | PS | SPY | 149 | +2.62% | 2.11 | +93.96% | 70.05 | -95.48% | -148.46 | — | 10,437 |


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
| QQQ | IC | OFF:G2 | 20 |
| QQQ | IC | no_tier1_c2 | 5 |
| QQQ | PS | OFF:G1 | 5 |
| QQQ | PS | OFF:G2 | 20 |
| SPY | IC | OFF:G1 | 5 |
| SPY | IC | OFF:G2 | 21 |
| SPY | IC | no_tier1_c2 | 5 |
| SPY | PS | OFF:G1 | 5 |
| SPY | PS | OFF:G2 | 21 |


## Marked sensitivities (descriptive)

| sensitivity | sleeve | n | mean_ror | nw_t | net_usd_total |
|---|---|---|---|---|---|
| base | SPY-PS | 14 | -0.99% | -0.1578 | -615.82 |
| base | SPY-IC | 9 | -2.73% | -0.2837 | -947.71 |
| base | QQQ-PS | 15 | -5.57% | -0.8500 | -3,471 |
| base | QQQ-IC | 10 | -2.59% | -0.3816 | -1,130 |
| gate_off | SPY-PS | 32 | +2.74% | 0.9987 | 2,577 |
| gate_off | SPY-IC | 25 | +1.16% | 0.2869 | -4.37 |
| gate_off | QQQ-PS | 32 | +0.90% | 0.2558 | 1,057 |
| gate_off | QQQ-IC | 25 | -0.04% | -0.0070 | 210.90 |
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
| SPY-PS | 62 | +2.73% | 1.54 | no | +1.33% | +5.14% | +2.38% | 14 | -0.99% | +0.16% | 10.44 | 0.0929 | 0.0248 | 6 | no | no | no | yes | yes | no | NO-GO | fails c1_proxy, c2_marked, c3_month |
| SPY-IC | 62 | +3.92% | 2.14 | no | +0.89% | +6.80% | +4.18% | 9 | -2.73% | +0.32% | 7.76 | 0.1639 | 0.0958 | 3 | no | no | no | yes | yes | no | NO-GO | fails c1_proxy, c2_marked, c3_month |
| QQQ-PS | 62 | +1.53% | 0.6179 | no | -0.31% | +6.19% | +0.23% | 15 | -5.57% | -0.21% | 13.10 | -0.0154 | -0.0835 | 8 | no | no | no | no | no | no | NO-GO | fails c1_proxy, c2_marked, c3_month, c4_dsr |
| QQQ-IC | 62 | +3.27% | 1.12 | no | -1.90% | +7.55% | +3.95% | 10 | -2.59% | +1.41% | 7.18 | 0.0570 | -0.0110 | 7 | no | no | no | yes | no | no | NO-GO | fails c1_proxy, c2_marked, c3_month |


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
