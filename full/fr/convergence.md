## Convergence

One row per counted shard: the shards counted so far, in the order they finished. Per band N: **chg** = share of the top N not in the previous checkpoint's top N; **shift** = median |rank shift| of the lemmas in both; **f@N** = raw frequency at rank N; **split** = split-half disagreement (1 - overlap of the top N ranked from half A against half B, shards dealt alternately within each source; a source with an odd count leaves its newest shard out). Stopping rule: 3 consecutive full-mix checkpoints with split <= 5% at 20k and <= 10% at 50k.

| tokens | per source | mix | 5k chg | 5k shift | f@5k | 5k split | 10k chg | 10k shift | f@10k | 10k split | 20k chg | 20k shift | f@20k | 20k split | 50k chg | 50k shift | f@50k | 50k split | stop |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4,075,196 | tatoeba-fra 4,075,196 | partial (lacks tatoeba-fra, hplt-v2-fr) | - | - | 30 | 13.6% | - | - | 9 | 19.3% | - | - | 2 | 26.7% | - | - | - | - | 0/3 |
| 30,104,498 | hplt-v2-fr 24,001,220, tatoeba-fra 6,103,278 | full | 26.2% | 758 | 386 | 5.6% | 25.6% | 1,338 | 117 | 7.5% | 24.0% | 2,558 | 28 | 10.8% | - | 4,585 | 3 | 31.1% | 0/3 |
| 41,999,318 | hplt-v2-fr 35,896,040, tatoeba-fra 6,103,278 | full | 2.0% | 66 | 548 | 4.8% | 2.4% | 125 | 165 | 6.4% | 3.2% | 276 | 40 | 9.6% | 9.8% | 1,000 | 4 | 28.1% | 0/3 |
| 69,365,967 | hplt-v2-fr 63,262,689, tatoeba-fra 6,103,278 | full | 2.2% | 59 | 921 | 3.4% | 2.4% | 118 | 278 | 5.2% | 3.2% | 263 | 67 | 7.5% | 10.8% | 905 | 7 | 24.2% | 0/3 |
| 100,145,967 | hplt-v2-fr 94,042,689, tatoeba-fra 6,103,278 | full | 1.9% | 52 | 1,336 | 4.3% | 2.1% | 94 | 403 | 4.9% | 2.4% | 197 | 96 | 6.8% | 7.9% | 655 | 9 | 22.2% | 0/3 |
| 140,388,846 | hplt-v2-fr 134,285,568, tatoeba-fra 6,103,278 | full | 1.3% | 28 | 1,886 | 3.4% | 1.1% | 59 | 570 | 4.1% | 1.9% | 137 | 135 | 5.8% | 6.7% | 525 | 13 | 20.1% | 0/3 |
| 174,807,284 | hplt-v2-fr 168,704,006, tatoeba-fra 6,103,278 | full | 0.8% | 17 | 2,354 | 2.9% | 1.0% | 37 | 713 | 3.8% | 1.2% | 92 | 169 | 5.2% | 4.8% | 354 | 15 | 18.7% | 0/3 |
| 221,538,548 | hplt-v2-fr 215,435,270, tatoeba-fra 6,103,278 | full | 0.8% | 16 | 2,992 | 2.8% | 0.9% | 37 | 902 | 3.4% | 1.1% | 89 | 215 | 4.7% | 4.8% | 345 | 19 | 17.0% | 0/3 |
| 275,406,040 | hplt-v2-fr 269,302,762, tatoeba-fra 6,103,278 | full | 0.4% | 12 | 3,717 | 2.5% | 0.6% | 26 | 1,128 | 3.0% | 1.0% | 70 | 268 | 4.3% | 4.2% | 285 | 23 | 15.8% | 0/3 |
| 339,899,439 | hplt-v2-fr 333,796,161, tatoeba-fra 6,103,278 | full | 0.3% | 11 | 4,612 | 2.1% | 0.6% | 24 | 1,396 | 2.7% | 0.8% | 61 | 331 | 3.8% | 3.6% | 257 | 28 | 14.5% | 0/3 |
| 401,954,403 | hplt-v2-fr 395,851,125, tatoeba-fra 6,103,278 | full | 0.3% | 9 | 5,470 | 1.9% | 0.4% | 21 | 1,658 | 2.4% | 0.8% | 52 | 394 | 3.6% | 3.2% | 214 | 33 | 13.5% | 0/3 |
| 448,395,063 | hplt-v2-fr 442,291,785, tatoeba-fra 6,103,278 | full | 0.2% | 6 | 6,103 | 1.7% | 0.4% | 15 | 1,848 | 2.3% | 0.5% | 37 | 439 | 3.3% | 2.3% | 156 | 37 | 12.7% | 0/3 |
| 481,323,599 | hplt-v2-fr 475,220,321, tatoeba-fra 6,103,278 | full | 0.2% | 5 | 6,557 | 1.6% | 0.3% | 12 | 1,983 | 2.1% | 0.4% | 30 | 471 | 3.1% | 1.8% | 125 | 40 | 12.4% | 0/3 |
| 485,681,582 | hplt-v2-fr 479,578,304, tatoeba-fra 6,103,278 | full | 0.1% | 2 | 6,615 | 1.6% | 0.1% | 4 | 2,000 | 2.1% | 0.1% | 11 | 475 | 3.1% | 0.4% | 45 | 41 | 12.3% | 0/3 |

Decision: **continue**.

