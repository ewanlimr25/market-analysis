# S-B backtest report (generated)


## Inputs

- refreshed: {'index_vol_through': '2026-11-27', 'prices_through': '2026-11-27'}
- proxy: {'index_vol': ['1990-01-02', '2026-11-27'], 'sessions': ['2023-11-28', '2026-11-27'], 'n_sessions': 753}
- marked: {'panel': ['2026-03-13', '2026-11-27'], 'n_entry_sessions': 38}


## Gate ON share of entry sessions (proxy, by year)

| underlying | year | entry_sessions | gate_on | on_share |
|---|---|---|---|---|
| QQQ | 2023 | 1 | 0 | +0.00% |
| QQQ | 2024 | 52 | 26 | +50.00% |
| QQQ | 2025 | 52 | 15 | +28.85% |
| QQQ | 2026 | 45 | 22 | +48.89% |
| QQQ | all | 150 | 63 | +42.00% |
| SPY | 2023 | 1 | 0 | +0.00% |
| SPY | 2024 | 52 | 25 | +48.08% |
| SPY | 2025 | 52 | 16 | +30.77% |
| SPY | 2026 | 45 | 23 | +51.11% |
| SPY | all | 150 | 64 | +42.67% |


## Proxy: mean net return on risk per position; NW(lag 2) t and expiry-clustered t

| sleeve | window | n | expiries | mean_ror | median_ror | hit | nw_t | nw_p | cl_t | cl_p | net_usd_total | mean_credit_over_width | mean_cost_over_credit | mean_x | mean_risk_usd |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | P1 | 18 | 18 | +1.78% | +5.45% | +94.44% | 0.5257 | 0.6059 | 0.4789 | 0.6381 | 926.53 | +5.38% | +3.65% | 15.46 | 1,955 |
| SPY-IC | P1 | 18 | 18 | -1.40% | +7.48% | +72.22% | -0.3757 | 0.7118 | -0.3328 | 0.7433 | -1,360 | +7.51% | +5.03% | 15.46 | 2,255 |
| QQQ-PS | P1 | 19 | 19 | +0.35% | +6.10% | +94.74% | 0.0677 | 0.9468 | 0.0626 | 0.9508 | 192.54 | +5.89% | +3.18% | 19.62 | 1,946 |
| QQQ-IC | P1 | 19 | 19 | -4.55% | +10.18% | +78.95% | -0.6475 | 0.5255 | -0.6296 | 0.5368 | -2,152 | +9.72% | +3.53% | 19.62 | 1,957 |
| SPY-PS | P2 | 14 | 14 | +5.14% | +5.68% | +92.86% | 10.81 | 0.0000 | 9.41 | 0.0000 | 1,739 | +5.52% | +2.80% | 18.13 | 2,436 |
| SPY-IC | P2 | 14 | 14 | +6.80% | +7.96% | +92.86% | 9.55 | 0.0000 | 8.25 | 0.0000 | 2,229 | +7.70% | +3.88% | 18.13 | 2,387 |
| QQQ-PS | P2 | 14 | 14 | +6.19% | +6.22% | +100.00% | 188.56 | 0.0000 | 139.83 | 0.0000 | 2,118 | +6.02% | +2.63% | 21.16 | 2,443 |
| QQQ-IC | P2 | 14 | 14 | +7.55% | +10.51% | +92.86% | 2.58 | 0.0227 | 2.48 | 0.0276 | 2,417 | +9.87% | +2.90% | 21.16 | 2,356 |
| SPY-PS | P3 | 32 | 32 | +2.38% | +5.70% | +93.75% | 0.8489 | 0.4025 | 0.8260 | 0.4151 | 1,739 | +5.54% | +2.54% | 18.05 | 2,886 |
| SPY-IC | P3 | 32 | 32 | +4.18% | +8.00% | +90.62% | 1.46 | 0.1554 | 1.41 | 0.1697 | 3,287 | +7.68% | +3.51% | 18.05 | 2,827 |
| QQQ-PS | P3 | 30 | 30 | +0.23% | +6.30% | +86.67% | 0.0587 | 0.9536 | 0.0658 | 0.9480 | -528.73 | +6.05% | +2.12% | 24.01 | 3,548 |
| QQQ-IC | P3 | 30 | 30 | +3.95% | +10.60% | +83.33% | 0.9974 | 0.3268 | 1.11 | 0.2782 | 3,348 | +9.88% | +2.31% | 24.01 | 3,421 |
| SPY-PS | pooled | 64 | 64 | +2.82% | +5.64% | +93.75% | 1.64 | 0.1064 | 1.59 | 0.1168 | 4,404 | +5.49% | +2.91% | 17.34 | 2,526 |
| SPY-IC | pooled | 64 | 64 | +3.18% | +7.89% | +85.94% | 1.68 | 0.0980 | 1.65 | 0.1030 | 4,156 | +7.63% | +4.02% | 17.34 | 2,570 |
| QQQ-PS | pooled | 63 | 63 | +1.59% | +6.19% | +92.06% | 0.6463 | 0.5205 | 0.6800 | 0.4990 | 1,782 | +5.99% | +2.55% | 22.05 | 2,819 |
| QQQ-IC | pooled | 63 | 63 | +2.19% | +10.48% | +84.13% | 0.7132 | 0.4784 | 0.7641 | 0.4477 | 3,613 | +9.83% | +2.81% | 22.05 | 2,743 |


## BH(0.10) across the four sleeves (proxy, pooled, on the NW p)

| sleeve | n | mean_ror | nw_t | nw_p | bh_pass |
|---|---|---|---|---|---|
| SPY-PS | 64 | +2.82% | 1.64 | 0.1064 | no |
| SPY-IC | 64 | +3.18% | 1.68 | 0.0980 | no |
| QQQ-PS | 63 | +1.59% | 0.6463 | 0.5205 | no |
| QQQ-IC | 63 | +2.19% | 0.7132 | 0.4784 | no |


## Deflated Sharpe (6 trials) — proxy pooled

| sleeve | n | sr | sr_star | deflated_sr | dsr_prob | sr_star_null | deflated_sr_null | dsr_prob_null | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | 64 | 0.1988 | 0.0842 | 0.1145 | 0.7200 | 0.1638 | 0.0350 | 0.5706 | -5.56 | 34.14 |
| SPY-IC | 64 | 0.2068 | 0.0842 | 0.1226 | 0.7451 | 0.1638 | 0.0430 | 0.5915 | -4.47 | 24.84 |
| QQQ-PS | 63 | 0.0857 | 0.0842 | 0.0014 | 0.5038 | 0.1638 | -0.0781 | 0.3029 | -4.44 | 22.76 |
| QQQ-IC | 63 | 0.0963 | 0.0842 | 0.0120 | 0.5330 | 0.1638 | -0.0675 | 0.3210 | -2.96 | 11.03 |


## Deflated Sharpe (6 trials) — proxy P1

| sleeve | n | sr | sr_star | deflated_sr | dsr_prob | sr_star_null | deflated_sr_null | dsr_prob_null | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | 18 | 0.1129 | 0.1457 | -0.0328 | 0.4566 | 0.3064 | -0.1936 | 0.2603 | -4.24 | 20.99 |
| SPY-IC | 18 | -0.0784 | 0.1457 | -0.2242 | 0.1534 | 0.3064 | -0.3849 | 0.0397 | -2.49 | 9.87 |
| QQQ-PS | 19 | 0.0144 | 0.1457 | -0.1314 | 0.2945 | 0.3064 | -0.2921 | 0.1148 | -4.36 | 21.98 |
| QQQ-IC | 19 | -0.1444 | 0.1457 | -0.2902 | 0.0735 | 0.3064 | -0.4509 | 0.0121 | -2.13 | 6.48 |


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

- pbo: 0.39658119658119656
- mean_logit: 0.09247722015340003
- n_combinations: 12870
- n_configs: 4
- n_blocks: 16
- n_entries: 69


## Month rule (proxy; worst expiry-month vs median month, $ at frozen sizing)

| sleeve | n_months | median_month_usd | worst_month | worst_month_usd | worst_over_median | months_negative | month_rule_pass |
|---|---|---|---|---|---|---|---|
| SPY-PS | 29 | 241.22 | 2026-11 | -2,507 | 10.39 | 3 | no |
| SPY-IC | 29 | 262.88 | 2026-11 | -2,289 | 8.71 | 5 | no |
| QQQ-PS | 29 | 258.31 | 2026-11 | -3,384 | 13.10 | 3 | no |
| QQQ-IC | 29 | 397.25 | 2026-11 | -2,851 | 7.18 | 6 | no |


## Tail report (proxy, pooled)

| sleeve | n | mean_ror | worst_ror | worst_entry | best_ror | mean_win_ror | worst_decile_share_of_loss | full_width_losses | mean_without_worst_1pct | mean_without_best_1pct | skew | kurt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | 64 | +2.82% | -85.96% | 2026-10-30 | +6.12% | +5.64% | 1.00 | 0 | +4.23% | +2.76% | -5.56 | 31.14 |
| SPY-IC | 64 | +3.18% | -85.76% | 2026-10-30 | +8.42% | +7.74% | 0.9354 | 0 | +4.59% | +3.10% | -4.47 | 21.84 |
| QQQ-PS | 63 | +1.59% | -100.20% | 2024-07-12 | +6.60% | +6.16% | 1.00 | 1 | +3.23% | +1.51% | -4.44 | 19.76 |
| QQQ-IC | 63 | +2.19% | -95.11% | 2024-07-12 | +11.07% | +10.38% | 0.9231 | 0 | +3.76% | +2.04% | -2.96 | 8.03 |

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
| 2024-01-19 | 2024-02-09 | 13.30 | +5.34% | 151.77 |
| 2024-05-31 | 2024-06-21 | 12.92 | +5.34% | 80.95 |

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
| 2024-01-05 | 2024-01-26 | 17.13 | +5.67% | 85.64 |
| 2024-02-02 | 2024-02-23 | 17.22 | +5.80% | 93.02 |
| 2024-03-08 | 2024-03-28 | 19.04 | +5.83% | 104.43 |


## Gate modes and sensitivities (proxy, pooled; descriptive)

| sensitivity | sleeve | n | mean_ror | nw_t | cl_t | net_usd_total | mean_cost_over_credit |
|---|---|---|---|---|---|---|---|
| base | SPY-PS | 64 | +2.82% | 1.64 | 1.59 | 4,404 | +2.91% |
| base | SPY-IC | 64 | +3.18% | 1.68 | 1.65 | 4,156 | +4.02% |
| base | QQQ-PS | 63 | +1.59% | 0.6463 | 0.6800 | 1,782 | +2.55% |
| base | QQQ-IC | 63 | +2.19% | 0.7132 | 0.7641 | 3,613 | +2.81% |
| gate_off | SPY-PS | 150 | +2.63% | 2.13 | 2.27 | 10,480 | +2.94% |
| gate_off | SPY-IC | 150 | +2.52% | 1.71 | 1.89 | 7,656 | +4.06% |
| gate_off | QQQ-PS | 150 | +1.55% | 0.8675 | 1.02 | 6,958 | +2.59% |
| gate_off | QQQ-IC | 150 | -0.22% | -0.0834 | -0.1035 | -2,229 | +2.84% |
| g1_only | SPY-PS | 138 | +3.07% | 2.75 | 2.98 | 10,595 | +3.01% |
| g1_only | SPY-IC | 138 | +3.52% | 2.73 | 3.01 | 10,962 | +4.16% |
| g1_only | QQQ-PS | 138 | +1.83% | 0.9913 | 1.21 | 6,947 | +2.64% |
| g1_only | QQQ-IC | 138 | +1.16% | 0.4553 | 0.5703 | 3,867 | +2.90% |
| g2_only | SPY-PS | 75 | +1.93% | 1.01 | 0.9627 | 4,102 | +2.79% |
| g2_only | SPY-IC | 75 | +1.67% | 0.8045 | 0.7484 | 1,715 | +3.86% |
| g2_only | QQQ-PS | 74 | +1.00% | 0.4215 | 0.4240 | 1,606 | +2.48% |
| g2_only | QQQ-IC | 74 | -0.10% | -0.0336 | -0.0340 | -1,138 | +2.72% |
| costs_x2 | SPY-PS | 64 | +2.65% | 1.54 | 1.50 | 4,142 | +5.82% |
| costs_x2 | SPY-IC | 64 | +2.85% | 1.50 | 1.48 | 3,623 | +8.04% |
| costs_x2 | QQQ-PS | 63 | +1.43% | 0.5805 | 0.6107 | 1,511 | +5.11% |
| costs_x2 | QQQ-IC | 63 | +1.88% | 0.6132 | 0.6572 | 3,116 | +5.61% |
| wing_1.5 | SPY-PS | 64 | -2.03% | -0.9250 | -0.8920 | -2,309 | +19.02% |
| wing_1.5 | SPY-IC | 64 | -3.10% | -1.16 | -1.16 | -3,647 | +16.72% |
| wing_1.5 | QQQ-PS | 63 | -3.15% | -0.9673 | -1.10 | -4,300 | +11.63% |
| wing_1.5 | QQQ-IC | 63 | -3.36% | -0.7817 | -0.8567 | -4,562 | +7.16% |


## Other structures on the proxy (descriptive; not sleeves, never a verdict input)

Single legs, naked shorts and the call spread re-priced on the same entry rows with the frozen smile and costs. Risk: debit = premium; credit spread = width - credit; naked = the 2-sigma stress loss (the matching spread's max loss), Reg-T proxy margin beside. `PS` here is the champion recomputed as a check. Drafts: `ledger/challengers/drafts/sb-c-callspread.json`, `sb-c-nakedput-margin.json`.

| set | structure | underlying | n | mean_ror | nw_t | hit | mean_pnl_usd | worst_ror | mean_premium_usd | mean_margin_usd | total_pnl_usd |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gate ON | long_c1 | QQQ | 63 | -23.07% | -0.6035 | +7.94% | -57.44 | -102.43% | 124.75 | — | -3,618 |
| gate ON | long_p1 | QQQ | 63 | -46.67% | -1.58 | +7.94% | -112.01 | -101.38% | 266.01 | — | -7,057 |
| gate ON | long_c2 | QQQ | 63 | -119.68% | -100.41 | +0.00% | -9.44 | -131.46% | 8.01 | — | -594.66 |
| gate ON | long_p2 | QQQ | 63 | -88.86% | -6.78 | +1.59% | -78.83 | -103.38% | 85.30 | — | -4,967 |
| gate ON | short_p1_naked | QQQ | 63 | +4.28% | 1.55 | +92.06% | 107.12 | -124.66% | -266.01 | 7,917 | 6,749 |
| gate ON | short_c1_naked | QQQ | 63 | +0.81% | 0.4856 | +92.06% | 53.33 | -66.02% | -124.75 | 8,057 | 3,360 |
| gate ON | CS | QQQ | 63 | +0.48% | 0.2882 | +90.48% | 43.89 | -66.40% | -116.73 | — | 2,765 |
| gate ON | PS | QQQ | 63 | +1.59% | 0.6463 | +92.06% | 28.29 | -100.20% | -180.71 | — | 1,782 |
| gate ON | long_c1 | SPY | 64 | -29.54% | -0.8329 | +10.94% | -26.21 | -104.68% | 60.86 | — | -1,677 |
| gate ON | long_p1 | SPY | 64 | -70.06% | -3.72 | +4.69% | -152.80 | -101.40% | 225.24 | — | -9,779 |
| gate ON | long_c2 | SPY | 64 | -146.96% | -74.64 | +0.00% | -5.63 | -173.85% | 3.90 | — | -360.39 |
| gate ON | long_p2 | SPY | 64 | -102.37% | -1,191 | +0.00% | -82.06 | -103.46% | 80.24 | — | -5,252 |
| gate ON | short_p1_naked | SPY | 64 | +6.15% | 3.58 | +95.31% | 148.49 | -82.80% | -225.24 | 9,710 | 9,503 |
| gate ON | short_c1_naked | SPY | 64 | +0.54% | 0.6398 | +89.06% | 22.24 | -27.78% | -60.86 | 9,878 | 1,423 |
| gate ON | CS | SPY | 64 | +0.32% | 0.3768 | +89.06% | 16.60 | -28.03% | -56.96 | — | 1,063 |
| gate ON | PS | SPY | 64 | +2.82% | 1.64 | +93.75% | 66.42 | -85.96% | -145.00 | — | 4,251 |
| every Friday | long_c1 | QQQ | 150 | +29.06% | 0.6290 | +14.00% | 41.70 | -102.50% | 122.27 | — | 6,256 |
| every Friday | long_p1 | QQQ | 150 | -49.59% | -2.45 | +8.00% | -132.82 | -101.38% | 259.94 | — | -19,923 |
| every Friday | long_c2 | QQQ | 150 | -120.12% | -149.56 | +0.00% | -9.26 | -133.27% | 7.84 | — | -1,389 |
| every Friday | long_p2 | QQQ | 150 | -96.49% | -17.29 | +0.67% | -81.60 | -103.38% | 83.39 | — | -12,240 |
| every Friday | short_p1_naked | QQQ | 150 | +4.49% | 2.37 | +92.00% | 127.99 | -124.66% | -259.94 | 7,919 | 19,198 |
| every Friday | short_c1_naked | QQQ | 150 | -1.41% | -0.7061 | +86.00% | -45.78 | -90.15% | -122.27 | 8,058 | -6,868 |
| every Friday | CS | QQQ | 150 | -1.74% | -0.8711 | +84.67% | -55.05 | -90.50% | -114.43 | — | -8,257 |
| every Friday | PS | QQQ | 150 | +1.55% | 0.8675 | +92.00% | 46.38 | -100.20% | -176.55 | — | 6,958 |
| every Friday | long_c1 | SPY | 150 | -10.27% | -0.2719 | +10.00% | 2.25 | -105.35% | 60.56 | — | 338.14 |
| every Friday | long_p1 | SPY | 150 | -67.83% | -4.96 | +5.33% | -152.15 | -101.48% | 223.91 | — | -22,823 |
| every Friday | long_c2 | SPY | 150 | -147.88% | -99.32 | +0.00% | -5.63 | -180.85% | 3.90 | — | -844.22 |
| every Friday | long_p2 | SPY | 150 | -102.40% | -1,693 | +0.00% | -81.38 | -103.54% | 79.55 | — | -12,206 |
| every Friday | short_p1_naked | SPY | 150 | +5.96% | 4.81 | +94.67% | 147.85 | -92.22% | -223.91 | 9,627 | 22,178 |
| every Friday | short_c1_naked | SPY | 150 | +0.09% | 0.1008 | +90.00% | -6.22 | -59.74% | -60.56 | 9,790 | -932.52 |
| every Friday | CS | SPY | 150 | -0.13% | -0.1490 | +90.00% | -11.84 | -59.95% | -56.66 | — | -1,777 |
| every Friday | PS | SPY | 150 | +2.63% | 2.13 | +94.00% | 66.48 | -95.48% | -144.36 | — | 9,971 |


## Marked (panel): sleeve table

| sleeve | window | n | expiries | mean_ror | median_ror | hit | nw_t | nw_p | cl_t | cl_p | net_usd_total | mean_credit_over_width | mean_cost_over_credit | mean_x | mean_risk_usd |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | P3 | 14 | 14 | -0.99% | +5.33% | +92.86% | -0.1578 | 0.8770 | -0.1518 | 0.8817 | -615.82 | +5.55% | +2.86% | 18.04 | 3,095 |
| SPY-IC | P3 | 9 | 9 | -2.73% | +7.57% | +88.89% | -0.2837 | 0.7839 | -0.2633 | 0.7990 | -947.71 | +7.58% | +3.57% | 18.04 | 3,017 |
| QQQ-PS | P3 | 14 | 14 | -6.37% | +6.66% | +71.43% | -0.8717 | 0.3992 | -0.9178 | 0.3754 | -3,762 | +6.44% | +2.46% | 25.62 | 4,108 |
| QQQ-IC | P3 | 9 | 9 | -3.81% | +8.77% | +66.67% | -0.4648 | 0.6545 | -0.4297 | 0.6788 | -1,555 | +9.10% | +2.89% | 25.82 | 4,260 |
| SPY-PS | pooled | 14 | 14 | -0.99% | +5.33% | +92.86% | -0.1578 | 0.8770 | -0.1518 | 0.8817 | -615.82 | +5.55% | +2.86% | 18.04 | 3,095 |
| SPY-IC | pooled | 9 | 9 | -2.73% | +7.57% | +88.89% | -0.2837 | 0.7839 | -0.2633 | 0.7990 | -947.71 | +7.58% | +3.57% | 18.04 | 3,017 |
| QQQ-PS | pooled | 14 | 14 | -6.37% | +6.66% | +71.43% | -0.8717 | 0.3992 | -0.9178 | 0.3754 | -3,762 | +6.44% | +2.46% | 25.62 | 4,108 |
| QQQ-IC | pooled | 9 | 9 | -3.81% | +8.77% | +66.67% | -0.4648 | 0.6545 | -0.4297 | 0.6788 | -1,555 | +9.10% | +2.89% | 25.82 | 4,260 |


## Marked vs proxy on the same positions (§6.7 criterion 2)

| sleeve | n_marked | n_overlap | marked_mean_ror | proxy_mean_ror | gap_ror | marked_cost_ror | overlap_pass |
|---|---|---|---|---|---|---|---|
| SPY-PS | 14 | 14 | -0.99% | -0.83% | +0.16% | +0.16% | no |
| SPY-IC | 9 | 9 | -2.73% | -2.40% | +0.32% | +0.29% | no |
| QQQ-PS | 14 | 14 | -6.37% | -6.66% | -0.29% | +0.17% | no |
| QQQ-IC | 9 | 9 | -3.81% | -2.52% | +1.29% | +0.29% | no |


## Marked: tiers, credit, width, cost

| underlying | structure | n | graded | entry_tier_max | mean_credit | mean_width | mean_cost_over_credit |
|---|---|---|---|---|---|---|---|
| QQQ | IC | 10 | 9 | 1 | 4.30 | 47.70 | +2.89% |
| QQQ | PS | 15 | 14 | 1 | 2.86 | 44.67 | +2.46% |
| SPY | IC | 9 | 9 | 1 | 2.50 | 32.67 | +3.57% |
| SPY | PS | 14 | 14 | 1 | 1.84 | 32.79 | +2.86% |


## Marked: skipped entries by reason

| underlying | structure | reason | n |
|---|---|---|---|
| QQQ | IC | OFF:G1 | 4 |
| QQQ | IC | OFF:G2 | 18 |
| QQQ | IC | no_tier1_c2 | 5 |
| QQQ | PS | OFF:G1 | 4 |
| QQQ | PS | OFF:G2 | 18 |
| SPY | IC | OFF:G1 | 4 |
| SPY | IC | OFF:G2 | 19 |
| SPY | IC | no_tier1_c2 | 5 |
| SPY | PS | OFF:G1 | 4 |
| SPY | PS | OFF:G2 | 19 |


## Marked sensitivities (descriptive)

| sensitivity | sleeve | n | mean_ror | nw_t | net_usd_total |
|---|---|---|---|---|---|
| base | SPY-PS | 14 | -0.99% | -0.1578 | -615.82 |
| base | SPY-IC | 9 | -2.73% | -0.2837 | -947.71 |
| base | QQQ-PS | 14 | -6.37% | -0.8717 | -3,762 |
| base | QQQ-IC | 9 | -3.81% | -0.4648 | -1,555 |
| gate_off | SPY-PS | 30 | +2.45% | 0.8336 | 1,904 |
| gate_off | SPY-IC | 23 | +0.55% | 0.1194 | -804.11 |
| gate_off | QQQ-PS | 30 | +0.47% | 0.1264 | 231.71 |
| gate_off | QQQ-IC | 23 | -0.85% | -0.1551 | -956.50 |
| band_0.15 | SPY-PS | 14 | -0.99% | -0.1578 | -615.82 |
| band_0.15 | SPY-IC | 9 | -2.73% | -0.2837 | -947.71 |
| band_0.15 | QQQ-PS | 12 | -8.42% | -1.03 | -4,202 |
| band_0.15 | QQQ-IC | 6 | -9.99% | -0.9924 | -2,658 |
| wing_1.5 | SPY-PS | 14 | -0.37% | -0.0501 | 627.50 |
| wing_1.5 | SPY-IC | 14 | -0.42% | -0.0559 | 615.82 |
| wing_1.5 | QQQ-PS | 14 | -11.90% | -1.01 | -3,504 |
| wing_1.5 | QQQ-IC | 14 | -6.88% | -0.5376 | -1,873 |


## Go / no-go (DESIGN/80 §6.7; t >= 2.0; read 2026-12-01)

| sleeve | n_proxy | mean_proxy | nw_t_proxy | bh_pass | mean_p1 | mean_p2 | mean_p3 | n_marked | mean_marked | gap_ror | worst_over_median | deflated_sr | deflated_sr_null | forward_n | c1_proxy | c2_marked | c3_month | c4_dsr | c4_dsr_null | c5_scale | verdict | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SPY-PS | 64 | +2.82% | 1.64 | no | +1.78% | +5.14% | +2.38% | 14 | -0.99% | +0.16% | 10.39 | 0.1145 | 0.0350 | 6 | no | no | no | yes | yes | no | NO-GO | fails c1_proxy, c2_marked, c3_month |
| SPY-IC | 64 | +3.18% | 1.68 | no | -1.40% | +6.80% | +4.18% | 9 | -2.73% | +0.32% | 8.71 | 0.1226 | 0.0430 | 3 | no | no | no | yes | yes | no | NO-GO | fails c1_proxy, c2_marked, c3_month |
| QQQ-PS | 63 | +1.59% | 0.6463 | no | +0.35% | +6.19% | +0.23% | 14 | -6.37% | -0.29% | 13.10 | 0.0014 | -0.0781 | 7 | no | no | no | yes | no | no | NO-GO | fails c1_proxy, c2_marked, c3_month |
| QQQ-IC | 63 | +2.19% | 0.7132 | no | -4.55% | +7.55% | +3.95% | 9 | -3.81% | +1.29% | 7.18 | 0.0120 | -0.0675 | 6 | no | no | no | yes | no | no | NO-GO | fails c1_proxy, c2_marked, c3_month |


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
