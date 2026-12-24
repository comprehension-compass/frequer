## Convergence

One row per counted shard: the shards counted so far, in the order they finished. Per band N: **chg** = share of the top N not in the previous checkpoint's top N; **shift** = median |rank shift| of the lemmas in both; **f@N** = raw frequency at rank N; **split** = split-half disagreement (1 - overlap of the top N ranked from half A against half B, shards dealt alternately within each source; a source with an odd count leaves its newest shard out). Stopping rule: 3 consecutive full-mix checkpoints with split <= 5% at 20k and <= 10% at 50k.

| tokens | per source | mix | 5k chg | 5k shift | f@5k | 5k split | 10k chg | 10k shift | f@10k | 10k split | 20k chg | 20k shift | f@20k | 20k split | 50k chg | 50k shift | f@50k | 50k split | stop |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 120,107,375 | paracrawl-en-es 116,780,289, tatoeba-spa 3,327,086 | full | - | - | 1,519 | 1.2% | - | - | 398 | 1.9% | - | - | 76 | 4.1% | - | - | 6 | 20.4% | 0/3 |
| 128,869,229 | paracrawl-en-es 125,542,143, tatoeba-spa 3,327,086 | full | 0.2% | 4 | 1,630 | 1.2% | 0.3% | 11 | 426 | 1.9% | 0.5% | 33 | 81 | 3.9% | 2.9% | 192 | 6 | 20.0% | 0/3 |
| 163,917,467 | paracrawl-en-es 160,590,381, tatoeba-spa 3,327,086 | full | 0.3% | 9 | 2,074 | 1.0% | 0.4% | 21 | 542 | 1.7% | 0.9% | 59 | 103 | 3.4% | 5.4% | 290 | 8 | 18.5% | 0/3 |
| 190,198,184 | paracrawl-en-es 186,871,098, tatoeba-spa 3,327,086 | full | 0.2% | 5 | 2,409 | 1.1% | 0.3% | 14 | 629 | 1.6% | 0.7% | 40 | 119 | 3.1% | 3.8% | 215 | 9 | 17.5% | 0/3 |
| 233,996,630 | paracrawl-en-es 230,669,544, tatoeba-spa 3,327,086 | full | 0.3% | 6 | 2,967 | 1.0% | 0.4% | 15 | 771 | 1.4% | 0.7% | 44 | 146 | 2.7% | 4.5% | 223 | 11 | 17.1% | 0/3 |
| 274,879,615 | paracrawl-en-es 271,552,529, tatoeba-spa 3,327,086 | full | 0.6% | 6 | 3,473 | 0.8% | 1.1% | 15 | 893 | 1.3% | 2.8% | 63 | 160 | 2.6% | 4.2% | 346 | 12 | 16.3% | 0/3 |
| 307,001,373 | paracrawl-en-es 303,674,287, tatoeba-spa 3,327,086 | full | 0.1% | 4 | 3,879 | 0.9% | 0.2% | 9 | 997 | 1.2% | 0.4% | 27 | 178 | 2.5% | 2.9% | 150 | 13 | 15.4% | 0/3 |
| 353,712,852 | paracrawl-en-es 350,385,766, tatoeba-spa 3,327,086 | full | 0.2% | 4 | 4,468 | 0.8% | 0.2% | 9 | 1,147 | 1.1% | 0.4% | 28 | 206 | 2.3% | 3.2% | 155 | 15 | 14.7% | 0/3 |
| 409,177,661 | paracrawl-en-es 405,850,575, tatoeba-spa 3,327,086 | full | 0.1% | 3 | 5,167 | 0.7% | 0.2% | 9 | 1,331 | 1.0% | 0.4% | 27 | 237 | 2.0% | 3.1% | 151 | 17 | 14.0% | 0/3 |
| 473,440,638 | paracrawl-en-es 470,113,552, tatoeba-spa 3,327,086 | full | 0.2% | 3 | 5,985 | 0.7% | 0.2% | 8 | 1,541 | 0.9% | 0.4% | 25 | 274 | 1.8% | 3.0% | 138 | 20 | 14.7% | 0/3 |
| 540,590,885 | paracrawl-en-es 537,263,799, tatoeba-spa 3,327,086 | full | 0.0% | 3 | 6,846 | 0.6% | 0.2% | 8 | 1,754 | 0.9% | 0.6% | 23 | 312 | 1.6% | 6.2% | 207 | 21 | 14.2% | 0/3 |
| 601,916,538 | paracrawl-en-es 598,589,452, tatoeba-spa 3,327,086 | full | 0.1% | 2 | 7,617 | 0.6% | 0.2% | 6 | 1,953 | 0.8% | 0.3% | 19 | 347 | 1.6% | 3.6% | 103 | 22 | 13.7% | 0/3 |

Decision: **continue**.

