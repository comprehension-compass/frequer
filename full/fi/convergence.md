## Convergence

One row per counted shard: the shards counted so far, in the order they finished. Per band N: **chg** = share of the top N not in the previous checkpoint's top N; **shift** = median |rank shift| of the lemmas in both; **f@N** = raw frequency at rank N; **split** = split-half disagreement (1 - overlap of the top N ranked from half A against half B, shards dealt alternately within each source; a source with an odd count leaves its newest shard out). Stopping rule: 3 consecutive full-mix checkpoints with split <= 5% at 20k and <= 10% at 50k.

| tokens | per source | mix | 5k chg | 5k shift | f@5k | 5k split | 10k chg | 10k shift | f@10k | 10k split | 20k chg | 20k shift | f@20k | 20k split | 50k chg | 50k shift | f@50k | 50k split | stop |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 803,564 | tatoeba-fin 803,564 | partial (lacks paracrawl-en-fi, hplt-v2-fi-2, hplt-v2-fi-1) | - | - | 9 | 26.8% | - | - | 3 | 38.2% | - | - | 1 | 51.1% | - | - | - | - | 0/3 |
| 1,596,303 | paracrawl-en-fi 792,739, tatoeba-fin 803,564 | partial (lacks hplt-v2-fi-2, hplt-v2-fi-1) | 26.7% | 653 | 23 | 14.5% | 29.7% | 1,270 | 8 | 21.8% | 36.5% | 2,536 | 3 | 35.7% | - | 5,048 | 1 | 59.6% | 0/3 |
| 4,777,249 | paracrawl-en-fi 3,973,685, tatoeba-fin 803,564 | partial (lacks hplt-v2-fi-2, hplt-v2-fi-1) | 12.8% | 417 | 77 | 7.2% | 14.2% | 728 | 27 | 11.5% | 19.2% | 1,402 | 9 | 19.3% | 35.4% | 3,667 | 3 | 38.3% | 0/3 |
| 9,267,807 | hplt-v2-fi-2 1,324,550, paracrawl-en-fi 7,139,693, tatoeba-fin 803,564 | partial (lacks hplt-v2-fi-1) | 4.7% | 110 | 152 | 5.3% | 6.2% | 240 | 54 | 8.6% | 9.1% | 595 | 18 | 14.9% | 16.9% | 2,197 | 5 | 30.0% | 0/3 |
| 34,127,196 | hplt-v2-fi-2 13,525,272, paracrawl-en-fi 19,798,360, tatoeba-fin 803,564 | partial (lacks hplt-v2-fi-1) | 6.6% | 181 | 567 | 3.8% | 7.4% | 379 | 207 | 5.4% | 9.7% | 812 | 70 | 8.6% | 16.5% | 2,472 | 19 | 17.8% | 0/3 |
| 51,663,657 | hplt-v2-fi-2 31,061,733, paracrawl-en-fi 19,798,360, tatoeba-fin 803,564 | partial (lacks hplt-v2-fi-1) | 5.5% | 146 | 864 | 3.4% | 5.5% | 303 | 315 | 5.2% | 5.9% | 642 | 110 | 7.3% | 9.8% | 1,880 | 28 | 16.0% | 0/3 |
| 76,298,866 | hplt-v2-fi-2 55,696,942, paracrawl-en-fi 19,798,360, tatoeba-fin 803,564 | partial (lacks hplt-v2-fi-1) | 3.6% | 94 | 1,273 | 2.8% | 4.0% | 207 | 467 | 4.5% | 4.0% | 465 | 166 | 6.2% | 7.2% | 1,330 | 42 | 13.4% | 0/3 |
| 103,472,270 | hplt-v2-fi-2 82,870,346, paracrawl-en-fi 19,798,360, tatoeba-fin 803,564 | partial (lacks hplt-v2-fi-1) | 3.2% | 71 | 1,714 | 2.7% | 3.4% | 160 | 637 | 4.0% | 3.5% | 359 | 230 | 5.4% | 6.0% | 1,087 | 57 | 11.7% | 0/3 |
| 124,976,729 | hplt-v2-fi-1 6,611,502, hplt-v2-fi-2 97,763,303, paracrawl-en-fi 19,798,360, tatoeba-fin 803,564 | full | 2.3% | 57 | 2,055 | 2.3% | 2.3% | 126 | 768 | 3.4% | 2.6% | 283 | 278 | 5.1% | 4.0% | 830 | 69 | 10.7% | 0/3 |
| 157,844,540 | hplt-v2-fi-1 35,418,519, hplt-v2-fi-2 101,824,097, paracrawl-en-fi 19,798,360, tatoeba-fin 803,564 | full | 3.0% | 84 | 2,540 | 2.3% | 3.4% | 175 | 957 | 3.3% | 3.5% | 377 | 348 | 4.7% | 4.9% | 1,056 | 86 | 9.7% | 1/3 |
| 185,185,789 | hplt-v2-fi-1 62,759,768, hplt-v2-fi-2 101,824,097, paracrawl-en-fi 19,798,360, tatoeba-fin 803,564 | full | 1.8% | 41 | 2,990 | 2.3% | 2.0% | 92 | 1,129 | 3.4% | 2.0% | 205 | 411 | 4.3% | 3.2% | 601 | 102 | 9.2% | 2/3 |
| 211,256,387 | hplt-v2-fi-1 88,830,366, hplt-v2-fi-2 101,824,097, paracrawl-en-fi 19,798,360, tatoeba-fin 803,564 | full | 2.7% | 66 | 3,457 | 2.0% | 3.0% | 144 | 1,304 | 3.0% | 3.0% | 316 | 478 | 4.1% | 4.4% | 896 | 119 | 8.6% | 3/3 |

Decision: **stop** at 211,256,387 tokens.
Final list: 241,629,746 tokens (full).

### Calibration

Each checkpoint's full-data top N against the final list's top N (**vs final**: share of the final top N not in the checkpoint's), next to its split-half disagreement. If split-half estimates the remaining change, split ~ 2 x vs final.

| tokens | 5k split | 5k vs final | 5k ratio | 10k split | 10k vs final | 10k ratio | 20k split | 20k vs final | 20k ratio | 50k split | 50k vs final | 50k ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 803,564 | 26.8% | 38.5% | 0.69 | 38.2% | 41.5% | 0.92 | 51.1% | 49.3% | 1.04 | - | - | - |
| 1,596,303 | 14.5% | 23.5% | 0.62 | 21.8% | 26.7% | 0.82 | 35.7% | 33.1% | 1.08 | 59.6% | 53.1% | 1.12 |
| 4,777,249 | 7.2% | 21.6% | 0.33 | 11.5% | 24.5% | 0.47 | 19.3% | 28.6% | 0.67 | 38.3% | 41.2% | 0.93 |
| 9,267,807 | 5.3% | 19.2% | 0.28 | 8.6% | 21.8% | 0.39 | 14.9% | 24.6% | 0.61 | 30.0% | 35.5% | 0.85 |
| 34,127,196 | 3.8% | 15.9% | 0.24 | 5.4% | 18.3% | 0.29 | 8.6% | 19.8% | 0.43 | 17.8% | 27.9% | 0.64 |
| 51,663,657 | 3.4% | 12.6% | 0.27 | 5.2% | 14.7% | 0.35 | 7.3% | 16.4% | 0.44 | 16.0% | 23.0% | 0.69 |
| 76,298,866 | 2.8% | 10.9% | 0.26 | 4.5% | 12.6% | 0.36 | 6.2% | 14.7% | 0.42 | 13.4% | 20.1% | 0.67 |
| 103,472,270 | 2.7% | 8.8% | 0.31 | 4.0% | 10.3% | 0.38 | 5.4% | 12.6% | 0.43 | 11.7% | 17.0% | 0.69 |
| 124,976,729 | 2.3% | 7.5% | 0.31 | 3.4% | 9.1% | 0.37 | 5.1% | 11.3% | 0.45 | 10.7% | 15.3% | 0.70 |
| 157,844,540 | 2.3% | 6.6% | 0.34 | 3.3% | 8.1% | 0.41 | 4.7% | 10.1% | 0.46 | 9.7% | 13.4% | 0.72 |
| 185,185,789 | 2.3% | 5.3% | 0.43 | 3.4% | 6.8% | 0.50 | 4.3% | 8.9% | 0.48 | 9.2% | 11.4% | 0.81 |
| 211,256,387 | 2.0% | 2.9% | 0.67 | 3.0% | 4.5% | 0.67 | 4.1% | 7.5% | 0.55 | 8.6% | 9.6% | 0.89 |

