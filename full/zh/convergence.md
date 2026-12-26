## Convergence

One row per counted shard: the shards counted so far, in the order they finished. Per band N: **chg** = share of the top N not in the previous checkpoint's top N; **shift** = median |rank shift| of the lemmas in both; **f@N** = raw frequency at rank N; **split** = split-half disagreement (1 - overlap of the top N ranked from half A against half B, shards dealt alternately within each source; a source with an odd count leaves its newest shard out). Stopping rule: 3 consecutive full-mix checkpoints with split <= 5% at 20k and <= 10% at 50k.

| tokens | per source | mix | 5k chg | 5k shift | f@5k | 5k split | 10k chg | 10k shift | f@10k | 10k split | 20k chg | 20k shift | f@20k | 20k split | 50k chg | 50k shift | f@50k | 50k split | stop |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 310,841,205 | hplt-v2-zh 310,489,452, tatoeba-cmn 351,753 | full | - | - | 6,271 | 3.5% | - | - | 2,352 | 3.8% | - | - | 805 | 4.8% | - | - | 165 | 9.3% | 1/3 |
| 360,168,820 | hplt-v2-zh 359,817,067, tatoeba-cmn 351,753 | full | 1.4% | 50 | 7,329 | 3.2% | 1.4% | 93 | 2,751 | 3.5% | 1.4% | 181 | 936 | 4.4% | 2.2% | 453 | 191 | 8.7% | 2/3 |
| 409,616,073 | hplt-v2-zh 409,264,320, tatoeba-cmn 351,753 | full | 0.6% | 16 | 8,309 | 2.9% | 0.6% | 33 | 3,119 | 3.1% | 0.7% | 72 | 1,061 | 3.9% | 1.5% | 230 | 216 | 8.0% | 3/3 |
| 461,503,889 | hplt-v2-zh 461,152,136, tatoeba-cmn 351,753 | full | 0.8% | 31 | 9,313 | 2.6% | 0.7% | 57 | 3,497 | 2.9% | 0.9% | 107 | 1,196 | 3.7% | 1.5% | 285 | 243 | 7.6% | 4/3 |

Decision: **stop** at 409,616,073 tokens.
Final list: 461,503,889 tokens (full).

### Calibration

Each checkpoint's full-data top N against the final list's top N (**vs final**: share of the final top N not in the checkpoint's), next to its split-half disagreement. If split-half estimates the remaining change, split ~ 2 x vs final.

| tokens | 5k split | 5k vs final | 5k ratio | 10k split | 10k vs final | 10k ratio | 20k split | 20k vs final | 20k ratio | 50k split | 50k vs final | 50k ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 310,841,205 | 3.5% | 0.8% | 4.44 | 3.8% | 0.9% | 4.09 | 4.8% | 1.2% | 3.94 | 9.3% | 2.8% | 3.29 |
| 360,168,820 | 3.2% | 1.1% | 2.87 | 3.5% | 1.2% | 2.99 | 4.4% | 1.3% | 3.37 | 8.7% | 2.3% | 3.84 |
| 409,616,073 | 2.9% | 0.8% | 3.67 | 3.1% | 0.7% | 4.19 | 3.9% | 0.9% | 4.25 | 8.0% | 1.6% | 5.19 |
| 461,503,889 | 2.6% | 0.0% | - | 2.9% | 0.0% | 97.00 | 3.7% | 0.0% | 248.00 | 7.6% | 0.0% | 760.60 |

