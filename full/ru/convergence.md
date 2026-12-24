## Convergence

One row per counted shard: the shards counted so far, in the order they finished. Per band N: **chg** = share of the top N not in the previous checkpoint's top N; **shift** = median |rank shift| of the lemmas in both; **f@N** = raw frequency at rank N; **split** = split-half disagreement (1 - overlap of the top N ranked from half A against half B, shards dealt alternately within each source; a source with an odd count leaves its newest shard out). Stopping rule: 3 consecutive full-mix checkpoints with split <= 5% at 20k and <= 10% at 50k.

| tokens | per source | mix | 5k chg | 5k shift | f@5k | 5k split | 10k chg | 10k shift | f@10k | 10k split | 20k chg | 20k shift | f@20k | 20k split | 50k chg | 50k shift | f@50k | 50k split | stop |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1,705,437 | tatoeba-rus 1,705,437 | partial (lacks tatoeba-rus, hplt-v2-ru) | - | - | 20 | 17.4% | - | - | 6 | 23.2% | - | - | 2 | 33.9% | - | - | - | - | 0/3 |
| 3,450,220 | tatoeba-rus 3,450,220 | partial (lacks tatoeba-rus, hplt-v2-ru) | 5.6% | 132 | 38 | 14.0% | 7.7% | 311 | 12 | 17.8% | 11.3% | 807 | 3 | 25.5% | - | 2,917 | - | - | 0/3 |
| 6,938,367 | tatoeba-rus 6,938,367 | partial (lacks tatoeba-rus, hplt-v2-ru) | 6.2% | 143 | 74 | 9.7% | 7.7% | 329 | 24 | 13.5% | 10.6% | 795 | 6 | 20.1% | - | 3,254 | 1 | - | 0/3 |
| 7,241,548 | tatoeba-rus 7,241,548 | partial (lacks hplt-v2-ru) | 0.9% | 20 | 77 | 9.7% | 1.2% | 58 | 24 | 13.5% | 1.7% | 226 | 7 | 20.1% | 1.5% | 489 | 1 | - | 0/3 |
| 13,221,475 | hplt-v2-ru 5,979,927, tatoeba-rus 7,241,548 | full | 21.5% | 584 | 229 | 10.8% | 22.0% | 1,158 | 78 | 13.7% | 21.7% | 2,240 | 24 | 16.6% | 28.1% | 5,260 | 4 | 28.3% | 0/3 |
| 19,014,454 | hplt-v2-ru 11,772,906, tatoeba-rus 7,241,548 | full | 6.2% | 236 | 364 | 8.6% | 6.5% | 393 | 127 | 11.0% | 6.8% | 741 | 40 | 13.4% | 10.0% | 1,983 | 6 | 24.3% | 0/3 |
| 20,358,433 | hplt-v2-ru 13,116,885, tatoeba-rus 7,241,548 | full | 1.1% | 37 | 395 | 8.6% | 1.4% | 73 | 139 | 11.0% | 1.6% | 165 | 43 | 13.4% | 3.1% | 544 | 7 | 24.3% | 0/3 |
| 23,843,141 | hplt-v2-ru 16,601,593, tatoeba-rus 7,241,548 | full | 3.4% | 93 | 476 | 8.5% | 3.1% | 180 | 165 | 10.2% | 3.2% | 361 | 51 | 12.7% | 4.1% | 978 | 8 | 22.1% | 0/3 |
| 46,038,480 | hplt-v2-ru 38,796,932, tatoeba-rus 7,241,548 | full | 6.2% | 215 | 979 | 6.7% | 6.3% | 383 | 350 | 7.8% | 6.7% | 722 | 108 | 9.4% | 9.2% | 1,843 | 16 | 16.5% | 0/3 |
| 69,862,555 | hplt-v2-ru 62,621,007, tatoeba-rus 7,241,548 | full | 2.6% | 74 | 1,531 | 5.3% | 2.6% | 140 | 545 | 6.4% | 3.1% | 299 | 170 | 7.5% | 5.2% | 900 | 24 | 13.7% | 0/3 |
| 112,186,905 | hplt-v2-ru 104,945,357, tatoeba-rus 7,241,548 | full | 2.3% | 56 | 2,498 | 3.7% | 2.2% | 112 | 886 | 4.9% | 2.5% | 240 | 273 | 5.8% | 4.1% | 730 | 38 | 10.5% | 0/3 |
| 149,391,909 | hplt-v2-ru 142,150,361, tatoeba-rus 7,241,548 | full | 1.0% | 33 | 3,345 | 3.2% | 1.2% | 67 | 1,182 | 4.2% | 1.6% | 144 | 367 | 5.0% | 2.8% | 447 | 51 | 9.3% | 0/3 |
| 199,652,424 | hplt-v2-ru 192,410,876, tatoeba-rus 7,241,548 | full | 1.0% | 21 | 4,496 | 3.0% | 1.0% | 46 | 1,584 | 3.6% | 1.4% | 110 | 494 | 4.4% | 2.4% | 379 | 69 | 8.0% | 1/3 |
| 255,701,559 | hplt-v2-ru 248,460,011, tatoeba-rus 7,241,548 | full | 0.7% | 15 | 5,780 | 2.6% | 0.8% | 36 | 2,042 | 3.1% | 1.1% | 88 | 635 | 4.0% | 1.9% | 302 | 89 | 7.2% | 2/3 |
| 331,801,394 | hplt-v2-ru 324,559,846, tatoeba-rus 7,241,548 | full | 0.9% | 15 | 7,511 | 2.3% | 0.6% | 33 | 2,655 | 2.5% | 0.9% | 78 | 825 | 3.3% | 1.8% | 268 | 115 | 6.4% | 3/3 |

Decision: **stop** at 331,801,394 tokens.

