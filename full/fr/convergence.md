## Convergence

One row per counted shard: the shards counted so far, in the order they finished. Per band N: **chg** = share of the top N not in the previous checkpoint's top N; **shift** = median |rank shift| of the lemmas in both; **f@N** = raw frequency at rank N; **split** = split-half disagreement (1 - overlap of the top N ranked from half A against half B, shards dealt alternately within each source; a source with an odd count leaves its newest shard out). Stopping rule: 3 consecutive full-mix checkpoints with split <= 5% at 20k and <= 10% at 50k.

| tokens | per source | mix | 5k chg | 5k shift | f@5k | 5k split | 10k chg | 10k shift | f@10k | 10k split | 20k chg | 20k shift | f@20k | 20k split | 50k chg | 50k shift | f@50k | 50k split | stop |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 12,174,119 | hplt-v2-fr 6,087,524, tatoeba-fra 6,086,595 | full | - | - | 145 | 11.4% | - | - | 46 | 15.6% | - | - | 14 | 22.5% | - | - | 3 | 39.6% | 0/3 |
| 42,367,770 | hplt-v2-fr 36,281,175, tatoeba-fra 6,086,595 | full | 10.4% | 357 | 584 | 5.2% | 10.7% | 614 | 195 | 7.8% | 13.2% | 1,130 | 60 | 11.8% | 20.9% | 3,135 | 11 | 22.8% | 0/3 |
| 67,592,500 | hplt-v2-fr 61,505,905, tatoeba-fra 6,086,595 | full | 2.0% | 66 | 952 | 3.8% | 2.6% | 133 | 318 | 5.9% | 3.6% | 295 | 97 | 9.2% | 7.7% | 1,059 | 18 | 19.0% | 0/3 |
| 99,011,912 | hplt-v2-fr 92,925,317, tatoeba-fra 6,086,595 | full | 1.3% | 34 | 1,407 | 3.0% | 1.6% | 74 | 472 | 4.6% | 2.5% | 184 | 143 | 7.4% | 5.2% | 759 | 26 | 15.5% | 0/3 |
| 125,762,619 | hplt-v2-fr 119,676,024, tatoeba-fra 6,086,595 | full | 0.8% | 19 | 1,796 | 2.8% | 1.1% | 44 | 602 | 4.2% | 1.7% | 118 | 183 | 6.6% | 3.4% | 514 | 34 | 13.4% | 0/3 |
| 158,925,089 | hplt-v2-fr 152,838,494, tatoeba-fra 6,086,595 | full | 0.6% | 16 | 2,277 | 2.5% | 0.9% | 37 | 759 | 3.6% | 1.4% | 104 | 232 | 5.8% | 3.0% | 438 | 43 | 11.7% | 0/3 |
| 190,246,164 | hplt-v2-fr 184,159,569, tatoeba-fra 6,086,595 | full | 0.6% | 13 | 2,723 | 2.3% | 0.7% | 30 | 916 | 3.4% | 1.1% | 81 | 280 | 5.4% | 2.3% | 355 | 52 | 10.8% | 0/3 |
| 223,297,806 | hplt-v2-fr 217,211,211, tatoeba-fra 6,086,595 | full | 0.4% | 10 | 3,208 | 2.2% | 0.6% | 24 | 1,074 | 3.2% | 1.0% | 67 | 329 | 4.7% | 2.0% | 300 | 61 | 10.0% | 0/3 |
| 248,749,712 | hplt-v2-fr 242,663,117, tatoeba-fra 6,086,595 | full | 0.3% | 8 | 3,578 | 2.2% | 0.5% | 19 | 1,199 | 2.8% | 0.8% | 51 | 367 | 4.5% | 1.4% | 233 | 68 | 9.4% | 1/3 |
| 278,781,767 | hplt-v2-fr 272,695,172, tatoeba-fra 6,086,595 | full | 0.4% | 8 | 4,015 | 1.9% | 0.5% | 18 | 1,348 | 2.6% | 0.6% | 51 | 412 | 4.2% | 1.4% | 227 | 76 | 8.9% | 2/3 |
| 309,092,294 | hplt-v2-fr 303,005,699, tatoeba-fra 6,086,595 | full | 0.4% | 9 | 4,458 | 2.0% | 0.5% | 19 | 1,494 | 2.5% | 0.6% | 51 | 455 | 4.0% | 1.2% | 212 | 84 | 8.3% | 3/3 |

Decision: **stop** at 309,092,294 tokens.
Final list: 315,185,065 tokens (full).

### Calibration

Each checkpoint's full-data top N against the final list's top N (**vs final**: share of the final top N not in the checkpoint's), next to its split-half disagreement. If split-half estimates the remaining change, split ~ 2 x vs final.

| tokens | 5k split | 5k vs final | 5k ratio | 10k split | 10k vs final | 10k ratio | 20k split | 20k vs final | 20k ratio | 50k split | 50k vs final | 50k ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 12,174,119 | 11.4% | 14.7% | 0.77 | 15.6% | 15.6% | 1.00 | 22.5% | 19.3% | 1.17 | 39.6% | 30.0% | 1.32 |
| 42,367,770 | 5.2% | 5.9% | 0.88 | 7.8% | 8.1% | 0.96 | 11.8% | 12.0% | 0.98 | 22.8% | 22.2% | 1.03 |
| 67,592,500 | 3.8% | 4.4% | 0.86 | 5.9% | 6.7% | 0.88 | 9.2% | 10.8% | 0.85 | 19.0% | 20.0% | 0.95 |
| 99,011,912 | 3.0% | 3.7% | 0.81 | 4.6% | 6.0% | 0.76 | 7.4% | 10.3% | 0.72 | 15.5% | 18.9% | 0.82 |
| 125,762,619 | 2.8% | 3.4% | 0.82 | 4.2% | 5.8% | 0.73 | 6.6% | 10.1% | 0.66 | 13.4% | 18.6% | 0.72 |
| 158,925,089 | 2.5% | 3.2% | 0.78 | 3.6% | 5.6% | 0.65 | 5.8% | 9.9% | 0.58 | 11.7% | 18.4% | 0.64 |
| 190,246,164 | 2.3% | 2.9% | 0.78 | 3.4% | 5.5% | 0.61 | 5.4% | 9.9% | 0.54 | 10.8% | 18.3% | 0.59 |
| 223,297,806 | 2.2% | 2.9% | 0.76 | 3.2% | 5.5% | 0.58 | 4.7% | 9.9% | 0.48 | 10.0% | 18.2% | 0.55 |
| 248,749,712 | 2.2% | 2.8% | 0.77 | 2.8% | 5.5% | 0.51 | 4.5% | 9.9% | 0.45 | 9.4% | 18.2% | 0.52 |
| 278,781,767 | 1.9% | 2.8% | 0.68 | 2.6% | 5.4% | 0.47 | 4.2% | 10.0% | 0.42 | 8.9% | 18.2% | 0.49 |
| 309,092,294 | 2.0% | 2.8% | 0.71 | 2.5% | 5.4% | 0.46 | 4.0% | 9.9% | 0.40 | 8.3% | 18.1% | 0.46 |

