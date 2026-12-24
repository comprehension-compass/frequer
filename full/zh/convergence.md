## Convergence

One row per counted shard: the shards counted so far, in the order they finished. Per band N: **chg** = share of the top N not in the previous checkpoint's top N; **shift** = median |rank shift| of the lemmas in both; **f@N** = raw frequency at rank N; **split** = split-half disagreement (1 - overlap of the top N ranked from half A against half B, shards dealt alternately within each source; a source with an odd count leaves its newest shard out). Stopping rule: 3 consecutive full-mix checkpoints with split <= 5% at 20k and <= 10% at 50k.

| tokens | per source | mix | 5k chg | 5k shift | f@5k | 5k split | 10k chg | 10k shift | f@10k | 10k split | 20k chg | 20k shift | f@20k | 20k split | 50k chg | 50k shift | f@50k | 50k split | stop |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 351,591 | tatoeba-cmn 351,591 | partial (lacks hplt-v2-zh) | - | - | 4 | - | - | - | 1 | - | - | - | - | - | - | - | - | - | 0/3 |
| 114,154,023 | hplt-v2-zh 113,802,432, tatoeba-cmn 351,591 | full | 37.6% | 830 | 2,299 | 4.5% | 40.8% | 1,500 | 846 | 5.6% | - | 2,812 | 288 | 8.1% | - | 4,642 | 64 | 14.8% | 0/3 |
| 120,488,866 | hplt-v2-zh 120,137,275, tatoeba-cmn 351,591 | full | 0.9% | 25 | 2,454 | 4.5% | 0.9% | 52 | 902 | 5.6% | 1.2% | 112 | 306 | 8.1% | 1.6% | 330 | 67 | 14.8% | 0/3 |
| 140,280,745 | hplt-v2-zh 139,929,154, tatoeba-cmn 351,591 | full | 1.3% | 35 | 2,882 | 4.9% | 1.6% | 74 | 1,063 | 5.8% | 1.8% | 162 | 361 | 8.0% | 2.9% | 501 | 79 | 14.0% | 0/3 |
| 204,507,890 | hplt-v2-zh 204,156,299, tatoeba-cmn 351,591 | full | 1.7% | 46 | 4,196 | 4.1% | 1.9% | 93 | 1,560 | 4.9% | 2.7% | 206 | 528 | 6.8% | 4.6% | 666 | 116 | 12.3% | 0/3 |
| 233,532,966 | hplt-v2-zh 233,181,375, tatoeba-cmn 351,591 | full | 0.5% | 16 | 4,776 | 2.8% | 0.7% | 36 | 1,771 | 4.0% | 1.0% | 82 | 602 | 5.7% | 1.9% | 304 | 131 | 11.3% | 0/3 |
| 248,315,268 | hplt-v2-zh 247,963,677, tatoeba-cmn 351,591 | full | 0.4% | 12 | 5,077 | 2.8% | 0.4% | 26 | 1,882 | 3.8% | 0.6% | 56 | 638 | 5.5% | 1.2% | 192 | 139 | 11.0% | 0/3 |
| 262,754,402 | hplt-v2-zh 262,402,811, tatoeba-cmn 351,591 | full | 0.3% | 11 | 5,357 | 2.8% | 0.5% | 23 | 1,987 | 3.7% | 0.6% | 53 | 674 | 5.4% | 1.1% | 181 | 147 | 10.8% | 0/3 |
| 383,067,227 | hplt-v2-zh 382,715,636, tatoeba-cmn 351,591 | full | 0.8% | 21 | 7,791 | 2.1% | 1.1% | 47 | 2,881 | 3.0% | 1.6% | 113 | 980 | 4.3% | 3.1% | 414 | 213 | 8.9% | 1/3 |
| 396,044,904 | hplt-v2-zh 395,693,313, tatoeba-cmn 351,591 | full | 0.3% | 12 | 8,082 | 2.0% | 0.5% | 25 | 2,993 | 3.1% | 0.5% | 54 | 1,017 | 4.3% | 0.8% | 153 | 220 | 8.9% | 2/3 |
| 451,693,757 | hplt-v2-zh 451,342,166, tatoeba-cmn 351,591 | full | 0.6% | 15 | 9,255 | 2.1% | 0.8% | 35 | 3,436 | 2.8% | 1.0% | 82 | 1,166 | 4.2% | 1.7% | 258 | 253 | 8.3% | 3/3 |

Decision: **stop** at 451,693,757 tokens.
Final list: 518,527,050 tokens (full).

### Calibration

Each checkpoint's full-data top N against the final list's top N (**vs final**: share of the final top N not in the checkpoint's), next to its split-half disagreement. If split-half estimates the remaining change, split ~ 2 x vs final.

| tokens | 5k split | 5k vs final | 5k ratio | 10k split | 10k vs final | 10k ratio | 20k split | 20k vs final | 20k ratio | 50k split | 50k vs final | 50k ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 351,591 | - | 37.3% | - | - | 40.7% | - | - | - | - | - | - | - |
| 114,154,023 | 4.5% | 2.8% | 1.62 | 5.6% | 3.7% | 1.54 | 8.1% | 4.9% | 1.65 | 14.8% | 9.4% | 1.57 |
| 120,488,866 | 4.5% | 2.4% | 1.87 | 5.6% | 3.5% | 1.63 | 8.1% | 4.5% | 1.78 | 14.8% | 9.1% | 1.63 |
| 140,280,745 | 4.9% | 2.3% | 2.13 | 5.8% | 2.9% | 1.96 | 8.0% | 4.1% | 1.98 | 14.0% | 8.3% | 1.69 |
| 204,507,890 | 4.1% | 1.3% | 3.17 | 4.9% | 2.0% | 2.40 | 6.8% | 3.0% | 2.25 | 12.3% | 6.7% | 1.84 |
| 233,532,966 | 2.8% | 1.2% | 2.35 | 4.0% | 1.8% | 2.26 | 5.7% | 2.6% | 2.17 | 11.3% | 6.2% | 1.82 |
| 248,315,268 | 2.8% | 1.1% | 2.59 | 3.8% | 1.7% | 2.32 | 5.5% | 2.5% | 2.20 | 11.0% | 5.9% | 1.86 |
| 262,754,402 | 2.8% | 1.0% | 2.82 | 3.7% | 1.6% | 2.30 | 5.4% | 2.4% | 2.23 | 10.8% | 5.8% | 1.86 |
| 383,067,227 | 2.1% | 1.1% | 2.00 | 3.0% | 1.5% | 2.05 | 4.3% | 2.0% | 2.20 | 8.9% | 4.7% | 1.90 |
| 396,044,904 | 2.0% | 1.0% | 2.02 | 3.1% | 1.4% | 2.17 | 4.3% | 1.9% | 2.28 | 8.9% | 4.5% | 1.95 |
| 451,693,757 | 2.1% | 0.9% | 2.26 | 2.8% | 1.2% | 2.27 | 4.2% | 1.6% | 2.59 | 8.3% | 3.9% | 2.16 |

