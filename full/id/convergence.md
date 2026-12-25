## Convergence

One row per counted shard: the shards counted so far, in the order they finished. Per band N: **chg** = share of the top N not in the previous checkpoint's top N; **shift** = median |rank shift| of the lemmas in both; **f@N** = raw frequency at rank N; **split** = split-half disagreement (1 - overlap of the top N ranked from half A against half B, shards dealt alternately within each source; a source with an odd count leaves its newest shard out). Stopping rule: 3 consecutive full-mix checkpoints with split <= 5% at 20k and <= 10% at 50k.

| tokens | per source | mix | 5k chg | 5k shift | f@5k | 5k split | 10k chg | 10k shift | f@10k | 10k split | 20k chg | 20k shift | f@20k | 20k split | 50k chg | 50k shift | f@50k | 50k split | stop |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 153,994 | tatoeba-ind 153,994 | partial (lacks hplt-v2-id) | - | - | 1 | - | - | - | - | - | - | - | - | - | - | - | - | - | 0/3 |
| 1,486,544 | hplt-v2-id 1,332,550, tatoeba-ind 153,994 | full | 40.7% | 832 | 28 | - | - | 1,543 | 10 | - | - | 2,254 | 3 | - | - | 3,422 | 1 | - | 0/3 |
| 5,578,971 | hplt-v2-id 5,424,977, tatoeba-ind 153,994 | full | 11.8% | 246 | 103 | 12.4% | 15.2% | 537 | 36 | 18.3% | 21.6% | 1,254 | 12 | 25.5% | 34.2% | 4,006 | 3 | 38.9% | 0/3 |
| 112,335,892 | hplt-v2-id 112,181,898, tatoeba-ind 153,994 | full | 10.5% | 255 | 2,064 | 2.9% | 13.6% | 511 | 727 | 4.1% | 16.9% | 1,157 | 245 | 6.6% | 25.8% | 3,472 | 50 | 11.7% | 0/3 |
| 127,301,609 | hplt-v2-id 127,147,615, tatoeba-ind 153,994 | full | 0.4% | 10 | 2,344 | 2.7% | 0.8% | 26 | 824 | 4.0% | 1.1% | 75 | 277 | 6.2% | 2.0% | 321 | 56 | 11.1% | 0/3 |
| 151,457,150 | hplt-v2-id 151,303,156, tatoeba-ind 153,994 | full | 0.7% | 17 | 2,787 | 2.6% | 0.8% | 39 | 980 | 3.4% | 1.2% | 100 | 329 | 5.6% | 2.3% | 385 | 67 | 10.2% | 0/3 |
| 171,150,062 | hplt-v2-id 170,996,068, tatoeba-ind 153,994 | full | 0.6% | 10 | 3,152 | 2.5% | 0.7% | 25 | 1,108 | 3.3% | 0.9% | 67 | 372 | 5.4% | 1.7% | 278 | 76 | 9.6% | 0/3 |
| 229,384,701 | hplt-v2-id 229,230,707, tatoeba-ind 153,994 | full | 0.8% | 18 | 4,229 | 2.0% | 1.0% | 40 | 1,487 | 2.9% | 1.5% | 104 | 497 | 4.5% | 2.6% | 421 | 101 | 8.3% | 1/3 |
| 293,833,371 | hplt-v2-id 293,679,377, tatoeba-ind 153,994 | full | 0.8% | 19 | 5,429 | 1.6% | 1.0% | 41 | 1,917 | 2.6% | 1.3% | 99 | 638 | 4.0% | 2.2% | 371 | 130 | 7.3% | 2/3 |
| 310,607,992 | hplt-v2-id 310,453,998, tatoeba-ind 153,994 | full | 0.6% | 14 | 5,754 | 1.6% | 0.6% | 28 | 2,017 | 2.5% | 0.7% | 62 | 676 | 4.1% | 1.0% | 211 | 137 | 7.1% | 3/3 |

Decision: **stop** at 310,607,992 tokens.
Final list: 315,572,189 tokens (full).

### Calibration

Each checkpoint's full-data top N against the final list's top N (**vs final**: share of the final top N not in the checkpoint's), next to its split-half disagreement. If split-half estimates the remaining change, split ~ 2 x vs final.

| tokens | 5k split | 5k vs final | 5k ratio | 10k split | 10k vs final | 10k ratio | 20k split | 20k vs final | 20k ratio | 50k split | 50k vs final | 50k ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 153,994 | - | 41.4% | - | - | - | - | - | - | - | - | - | - |
| 1,486,544 | - | 16.7% | - | - | 24.2% | - | - | 37.0% | - | - | - | - |
| 5,578,971 | 12.4% | 13.6% | 0.91 | 18.3% | 20.5% | 0.89 | 25.5% | 31.9% | 0.80 | 38.9% | - | - |
| 112,335,892 | 2.9% | 7.6% | 0.38 | 4.1% | 17.0% | 0.24 | 6.6% | 30.9% | 0.21 | 11.7% | - | - |
| 127,301,609 | 2.7% | 7.6% | 0.35 | 4.0% | 17.0% | 0.23 | 6.2% | 30.9% | 0.20 | 11.1% | - | - |
| 151,457,150 | 2.6% | 7.6% | 0.34 | 3.4% | 17.1% | 0.20 | 5.6% | 31.0% | 0.18 | 10.2% | - | - |
| 171,150,062 | 2.5% | 7.6% | 0.33 | 3.3% | 17.1% | 0.19 | 5.4% | 31.1% | 0.17 | 9.6% | - | - |
| 229,384,701 | 2.0% | 7.5% | 0.26 | 2.9% | 17.3% | 0.17 | 4.5% | 31.1% | 0.15 | 8.3% | - | - |
| 293,833,371 | 1.6% | 7.5% | 0.22 | 2.6% | 17.3% | 0.15 | 4.0% | 31.3% | 0.13 | 7.3% | - | - |
| 310,607,992 | 1.6% | 7.5% | 0.22 | 2.5% | 17.3% | 0.15 | 4.1% | 31.2% | 0.13 | 7.1% | - | - |

