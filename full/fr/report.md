# Review report: fr (full)

- Ranking score: `frequency`; 75,838 candidate lemmas ranked.
- Tokens counted: 485,681,582 in 1,427,774 documents, 326 shards, 100 dispersion parts.
- Lemma release: `honeyeater_lemma_fr` 1.17.0 (sha256 `14a4e43c1cdde86b`); fallback `spacy-list`, units on; honeyeater `3c8e43bbf6b8`.

## Corpus and hygiene

| source | shards | documents | lines kept | tokens | dropped by hygiene |
|---|---|---|---|---|---|
| hplt-v2-fr | 319 | 1,413,098 | 18,582,902 | 479,578,304 | alpha 644,945, exact_dup 1,310,592, gap 4,943,912, langid 1,258,688, length 4,084,925, near_dup 243,431 |
| tatoeba-fra | 7 | 14,676 | 726,063 | 6,103,278 | alpha 97, exact_dup 299, gap 4,304, length 898, near_dup 2,106 |

Japanese-style host tokens (an ending that took its host's lemma): 0. Occurrences not counted (punctuation, a lemma failing the language pattern): 7,007,624. Sentences: 29,782,137.

## Units

Counted occurrences by kind: compound 4,016,856 (0.83%), compound1 4,154,489 (0.86%), construction 14,397,862 (2.96%), phrase 10,698,914 (2.20%), word 452,413,461 (93.15%). A compound replaces its member words (a compound is a word); a phrase or construction counts next to its member words.

| unit type | distinct headwords found | occurrences found |
|---|---|---|
| compound | 13,927 | 8,514,292 |
| construction | 46 | 14,432,724 |
| phrase | 3,200 | 10,707,090 |

### Top compound units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `également` | 347,720 | 225,840 | 101 |
| `vraiment` | 150,307 | 94,707 | 303 |
| `s'agir` | 124,055 | 92,137 | 722 |
| `seulement` | 114,788 | 89,929 | 392 |
| `se trouver` | 82,745 | 60,700 | 626 |
| `rapidement` | 80,440 | 65,136 | 635 |
| `simplement` | 76,453 | 61,381 | 679 |
| `directement` | 74,075 | 60,336 | 716 |
| `États-Unis` | 64,641 | 39,845 | 661 |
| `facilement` | 61,782 | 50,164 | 881 |
| `particulièrement` | 61,193 | 52,011 | 882 |
| `se rendre` | 57,503 | 46,695 | 1187 |
| `actuellement` | 56,012 | 47,250 | 977 |
| `uniquement` | 55,856 | 45,922 | 981 |
| `quelque chose` | 53,292 | 39,007 | 1021 |
| `se passer` | 46,982 | 37,376 | 1226 |
| `se retrouver` | 45,402 | 38,893 | 1201 |
| `généralement` | 44,257 | 34,500 | 1229 |
| `parfaitement` | 43,520 | 36,797 | 1254 |
| `se sentir` | 42,247 | 31,735 | 1291 |
| `finalement` | 41,765 | 35,176 | 1303 |
| `s'inscrire` | 41,517 | 34,597 | 1374 |
| `régulièrement` | 40,101 | 35,130 | 1330 |
| `gratuitement` | 39,961 | 30,972 | 1346 |
| `tellement` | 39,183 | 30,717 | 1372 |

### Top construction units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `avoir + participe passé` | 4,025,452 | 804,497 | 15 |
| `ne … pas` | 2,041,160 | 617,484 | 30 |
| `être + participe passé (temps composé)` | 1,927,650 | 709,356 | 33 |
| `pouvoir + infinitif` | 1,688,769 | 603,006 | 36 |
| `être + participe passé (passif)` | 1,576,072 | 591,106 | 37 |
| `en + participe présent` | 674,112 | 373,670 | 56 |
| `faire + infinitif` | 400,592 | 246,342 | 90 |
| `aller + infinitif` | 383,154 | 203,415 | 94 |
| `il faut + infinitif` | 232,453 | 144,558 | 173 |
| `ne … que` | 182,718 | 129,688 | 236 |
| `ne … plus` | 164,443 | 116,182 | 267 |
| `ne … aucun` | 127,041 | 93,980 | 368 |
| `ne … rien` | 122,648 | 86,100 | 387 |
| `ne … jamais` | 118,047 | 84,545 | 413 |
| `plus/moins … que` | 116,610 | 89,583 | 427 |
| `laisser + infinitif` | 96,661 | 70,607 | 518 |
| `depuis + durée` | 95,143 | 78,724 | 526 |
| `venir de + infinitif` | 75,616 | 59,510 | 691 |
| `commencer à + infinitif` | 56,604 | 44,737 | 969 |
| `il y a + durée` | 53,076 | 41,307 | 1062 |
| `continuer à + infinitif` | 36,881 | 31,226 | 1429 |
| `ne … personne` | 35,145 | 27,671 | 1493 |
| `continuer de + infinitif` | 23,940 | 20,601 | 2066 |
| `aussi … que` | 21,160 | 19,111 | 2282 |
| `cesser de + infinitif` | 19,626 | 16,973 | 2451 |

### Top phrase units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `il y a` | 343,642 | 192,687 | 107 |
| `lors de` | 206,087 | 147,203 | 203 |
| `afin de` | 200,804 | 144,018 | 212 |
| `ainsi que` | 178,123 | 134,397 | 241 |
| `un peu` | 174,277 | 114,825 | 247 |
| `jusqu'à` | 170,448 | 123,995 | 252 |
| `grâce à` | 163,519 | 122,516 | 268 |
| `en détail` | 161,090 | 8,535 | 273 |
| `parce que` | 127,987 | 77,569 | 141 |
| `à partir de` | 125,771 | 91,565 | 372 |
| `avant de` | 118,904 | 92,475 | 406 |
| `alors que` | 112,563 | 86,236 | 437 |
| `en effet` | 110,595 | 84,944 | 441 |
| `par exemple` | 108,125 | 76,805 | 450 |
| `pour que` | 91,497 | 72,842 | 546 |
| `près de` | 90,110 | 71,051 | 555 |
| `autour de` | 89,613 | 71,868 | 557 |
| `avoir besoin de quelque chose` | 78,886 | 60,741 | 650 |
| `en ligne` | 78,877 | 51,106 | 649 |
| `auprès de` | 77,605 | 60,126 | 666 |
| `profiter de quelque chose` | 76,146 | 60,608 | 682 |
| `en cas de` | 75,941 | 46,889 | 686 |
| `dans le cadre de` | 75,716 | 57,149 | 688 |
| `tel que` | 70,537 | 55,392 | 756 |
| `à travers` | 69,173 | 56,671 | 769 |

## Co-occurrence (association) table

69,695,572 tokens, 4,664,130 sentences. After merging and dropping items seen fewer than 5 times: 3,079,526 items (unigrams, UPOS votes, n-grams, pairs); 2,802,392 n-grams and pairs scored (n2 699,820, n3 1,266,511, n4 833,542, p2 2,519). Shipped: 400,000 rows, 8.2 MB gzipped (`fr.cooc.tsv.gz`). Measures and the selection are in README §Co-occurrence.

### Labelling queue: top associated combinations not on the unit list

`fr.cooc-queue.tsv` holds 2,000; the first 50 here.

| # | kind | keys | head | f | docs | PMI min | NPMI min | G2 min | extends listed |
|---|---|---|---|---|---|---|---|---|---|
| 1 | n | `ne avoir pas` |  | 50,061 | 31,414 | 6.42 | 0.61 | 386,664 | ne … pas |
| 2 | n | `je ne` |  | 75,624 | 28,647 | 4.13 | 0.42 | 309,592 |  |
| 3 | n | `vous pouvoir` |  | 58,353 | 25,514 | 4.67 | 0.46 | 283,097 |  |
| 4 | n | `ne pouvoir pas` |  | 16,607 | 12,012 | 6.14 | 0.51 | 118,017 |  |
| 5 | n | `lire la suite` |  | 9,176 | 3,293 | 9.94 | 0.77 | 116,515 |  |
| 6 | n | `en france` |  | 18,328 | 11,676 | 4.74 | 0.40 | 93,215 |  |
| 7 | n | `site de rencontre` |  | 7,311 | 381 | 9.45 | 0.71 | 89,433 |  |
| 8 | n | `penser que` |  | 15,087 | 9,957 | 4.95 | 0.41 | 80,903 |  |
| 9 | n | `de nombreux` |  | 23,029 | 17,330 | 3.14 | 0.27 | 80,198 |  |
| 10 | n | `je penser` |  | 12,671 | 7,890 | 5.41 | 0.44 | 74,971 |  |
| 11 | n | `je aimer` |  | 12,717 | 8,092 | 5.32 | 0.43 | 73,435 |  |
| 12 | n | `je ne avoir` |  | 18,566 | 11,917 | 4.00 | 0.34 | 72,758 |  |
| 13 | n | `modifier le code` |  | 5,190 | 624 | 10.80 | 0.79 | 72,384 |  |
| 14 | n | `être très` |  | 23,272 | 16,583 | 3.32 | 0.29 | 70,717 |  |
| 15 | n | `vous souhaiter` |  | 10,806 | 7,975 | 5.75 | 0.45 | 69,853 |  |
| 16 | n | `sur le site` |  | 9,565 | 6,800 | 6.31 | 0.49 | 68,595 |  |
| 17 | n | `tenir compte pour améliorer` |  | 4,287 | 1,936 | 11.13 | 0.80 | 66,751 |  |
| 18 | n | `twitter en tenir compte` |  | 4,287 | 1,936 | 10.95 | 0.78 | 65,596 |  |
| 19 | n | `vous devoir` |  | 15,695 | 9,357 | 4.21 | 0.35 | 64,399 |  |
| 20 | n | `plus grand` |  | 12,349 | 10,045 | 5.01 | 0.40 | 64,202 |  |
| 21 | n | `je penser que` |  | 8,939 | 5,617 | 5.84 | 0.45 | 63,380 |  |
| 22 | n | `ne y avoir pas` |  | 8,475 | 6,911 | 6.33 | 0.49 | 63,117 | il y a |
| 23 | n | `lier à` |  | 10,943 | 8,278 | 4.76 | 0.38 | 62,374 |  |
| 24 | n | `ne avoir jamais` |  | 7,559 | 6,169 | 6.51 | 0.49 | 61,466 |  |
| 25 | n | `on ne` |  | 18,729 | 13,290 | 3.57 | 0.30 | 60,508 |  |
| 26 | n | `ne vouloir pas` |  | 6,981 | 5,267 | 6.75 | 0.51 | 59,731 |  |
| 27 | n | `il exister` |  | 8,312 | 6,403 | 5.86 | 0.45 | 55,628 |  |
| 28 | n | `répondre à` |  | 11,394 | 9,316 | 4.36 | 0.35 | 54,964 |  |
| 29 | n | `je ne avoir pas` |  | 10,704 | 7,681 | 4.82 | 0.38 | 53,460 | ne … pas |
| 30 | n | `considérer comme` |  | 5,556 | 4,474 | 7.84 | 0.58 | 52,519 |  |
| 31 | n | `avoir déjà` |  | 11,472 | 9,556 | 4.34 | 0.35 | 51,004 |  |
| 32 | n | `savoir que` |  | 14,062 | 10,308 | 3.78 | 0.31 | 50,033 |  |
| 33 | n | `million de` |  | 12,737 | 7,810 | 3.31 | 0.27 | 49,842 |  |
| 34 | n | `boîte de dialogue` |  | 2,889 | 1,159 | 12.42 | 0.85 | 48,329 |  |
| 35 | n | `pouvoir également` |  | 8,745 | 6,402 | 5.10 | 0.39 | 46,407 |  |
| 36 | n | `je aller` |  | 12,876 | 8,814 | 3.85 | 0.31 | 46,298 |  |
| 37 | n | `avoir jamais` |  | 10,040 | 7,869 | 4.39 | 0.34 | 45,438 |  |
| 38 | n | `ne devoir pas` |  | 5,392 | 4,370 | 6.76 | 0.50 | 45,097 |  |
| 39 | n | `creative cloud` |  | 2,393 | 744 | 13.47 | 0.91 | 44,344 |  |
| 40 | n | `accéder à` |  | 7,160 | 5,189 | 4.87 | 0.37 | 43,093 |  |
| 41 | n | `vous permettre de` |  | 10,197 | 7,147 | 3.40 | 0.27 | 42,752 | permettre de + infinitif |
| 42 | n | `je ne savoir` |  | 6,326 | 4,780 | 5.90 | 0.44 | 42,364 |  |
| 43 | n | `vous aider` |  | 7,550 | 5,685 | 5.22 | 0.40 | 42,153 |  |
| 44 | n | `par défaut` |  | 5,055 | 2,529 | 6.73 | 0.49 | 40,653 |  |
| 45 | n | `dans le monde` |  | 7,471 | 6,179 | 5.08 | 0.39 | 40,352 | Le Monde |
| 46 | n | `lettre de motivation` |  | 2,469 | 757 | 12.04 | 0.81 | 40,092 |  |
| 47 | n | `que il ne` |  | 10,659 | 8,546 | 3.91 | 0.31 | 39,849 |  |
| 48 | n | `destiner à` |  | 6,096 | 5,020 | 4.99 | 0.37 | 38,906 |  |
| 49 | n | `lutter contre` |  | 2,926 | 2,452 | 10.18 | 0.70 | 38,542 |  |
| 50 | n | `il être possible` |  | 5,205 | 4,365 | 6.24 | 0.45 | 38,496 |  |

### Verb pairs in the queue

| keys | head | f | docs | PMI | NPMI | G2 |
|---|---|---|---|---|---|---|
| `composer se` | `` | 1,298 | 1,115 | 6.08 | 0.39 | 8,550 |
| `inviter se` | `` | 929 | 848 | 5.51 | 0.34 | 5,352 |
| `décliner se` | `` | 504 | 461 | 7.44 | 0.44 | 4,378 |
| `fixer se` | `` | 638 | 569 | 5.53 | 0.33 | 3,699 |
| `risquer se` | `` | 576 | 545 | 5.90 | 0.35 | 3,646 |

## Rank shifts against the live snapshot (`reference/lemmas/fr.json`)

Live list 40,120 lemmas, this build 75,838; 37,870 shared. Spearman rank correlation on the shared lemmas 0.977; median rank ratio 1.04x.
Overlap of this build's top-k with the live top-k: top 1,000 98.2%, top 5,000 95.9%, top 20,000 92.0%.

### Biggest risers (rank improves)

| lemma | live rank | new rank | change |
|---|---|---|---|
| `france` | 40001 | 109 | -39,892 |
| `paris` | 40002 | 258 | -39,744 |
| `europe` | 40003 | 588 | -39,415 |
| `états-unis` | 40004 | 661 | -39,343 |
| `canada` | 40005 | 1063 | -38,942 |
| `bruxelles` | 40006 | 2324 | -37,682 |
| `intégré` | 37141 | 3559 | -33,582 |
| `épargner` | 30547 | 4498 | -26,049 |
| `sécurisé` | 26385 | 2589 | -23,796 |
| `détaillé` | 25679 | 2845 | -22,834 |
| `limité` | 24125 | 2440 | -21,685 |
| `chat` | 24092 | 4843 | -19,249 |
| `protégé` | 22352 | 3882 | -18,470 |
| `verni` | 20542 | 4986 | -15,556 |
| `existant` | 15462 | 2165 | -13,297 |

### Biggest fallers (rank worsens)

| lemma | live rank | new rank | change |
|---|---|---|---|
| `rennes` | 3922 | 63009 | +59,087 |
| `assistante` | 4720 | 45081 | +40,361 |
| `grand public` | 4044 | 28983 | +24,939 |
| `la plupart de` | 2564 | 26971 | +24,407 |
| `correspondre à quelque chose` | 3884 | 24462 | +20,578 |
| `teint` | 4317 | 22433 | +18,116 |
| `à venir` | 3756 | 18760 | +15,004 |
| `dans tous les cas` | 4940 | 19625 | +14,685 |
| `contribuer à quelque chose` | 4432 | 19075 | +14,643 |
| `vie privée` | 4039 | 18568 | +14,529 |
| `participer à quelque chose` | 3806 | 18221 | +14,415 |
| `voler` | 3198 | 16516 | +13,318 |
| `réduit` | 4626 | 16033 | +11,407 |
| `livre` | 2756 | 11873 | +9,117 |
| `à la demande de` | 4900 | 12325 | +7,425 |

### Newly in the top 5,000

| lemma | live rank | new rank | change |
|---|---|---|---|
| `france` | 40001 | 109 | -39,892 |
| `jusqu'à` | - | 252 | - |
| `paris` | 40002 | 258 | -39,744 |
| `europe` | 40003 | 588 | -39,415 |
| `états-unis` | 40004 | 661 | -39,343 |
| `s'agir` | - | 722 | - |
| `certains` | - | 837 | - |
| `canada` | 40005 | 1063 | -38,942 |
| `millimètre` | 9634 | 1145 | -8,489 |
| `mettre en place` | - | 1194 | - |
| `même si` | 8895 | 1327 | -7,568 |
| `s'inscrire` | - | 1374 | - |
| `au niveau de` | - | 1399 | - |
| `etc` | - | 1405 | - |
| `pc` | - | 1504 | - |

### Dropped out of the live top 5,000

| lemma | live rank | new rank | change |
|---|---|---|---|
| `en savoir plus` | 1844 | - | - |
| `email` | 1963 | - | - |
| `amuser` | 2318 | 5353 | +3,035 |
| `amie` | 2366 | - | - |
| `tant … que` | 2473 | 7377 | +4,904 |
| `avérer` | 2498 | 9397 | +6,899 |
| `la plupart de` | 2564 | 26971 | +24,407 |
| `console` | 2707 | 6091 | +3,384 |
| `en ce qui concerne` | 2723 | 5466 | +2,743 |
| `compliquer` | 2742 | 8770 | +6,028 |
| `livre` | 2756 | 11873 | +9,117 |
| `mettre à jour quelque chose` | 2902 | - | - |
| `inquiéter` | 2906 | 5859 | +2,953 |
| `à compter de` | 2907 | 8982 | +6,075 |
| `directrice` | 2968 | - | - |

## Ported frequer checks

### Form-ratio outliers (1,256)

A surface form far more frequent than the lemma's median form.

| rank | lemma | freq | detail |
|---|---|---|---|
| 1 | `de` | 39,700,391 | median form 275; `de` 23,835,339 (86674x), `du` 4,361,148 (15859x), `des` 4,144,343 (15070x), `d’` 3,544,134 (12888x) |
| 2 | `la` | 16,580,503 | median form 2253; `la` 11,004,643 (4884x) |
| 3 | `le` | 14,255,997 | median form 32; `le` 8,363,404 (261356x), `l’` 2,005,555 (62674x), `l'` 1,704,839 (53276x), `Le` 1,581,734 (49429x) |
| 4 | `à` | 13,261,773 | median form 6853; `à` 8,914,174 (1301x) |
| 5 | `et` | 10,862,022 | median form 20.5; `et` 10,421,960 (508388x), `Et` 382,048 (18636x), `ET` 56,530 (2758x) |
| 6 | `être` | 10,758,116 | median form 55; `est` 5,348,973 (97254x), `sont` 1,454,682 (26449x), `être` 847,917 (15417x), `été` 641,644 (11666x) |
| 7 | `les` | 8,677,938 | median form 1039.5; `les` 7,357,889 (7078x), `Les` 1,259,112 (1211x) |
| 8 | `en` | 7,011,402 | median form 103.5; `en` 6,335,155 (61209x), `En` 634,128 (6127x) |
| 9 | `un` | 6,714,774 | median form 26.5; `un` 5,711,617 (215533x), `Un` 435,913 (16450x), `1` 417,204 (15744x), `une` 103,653 (3911x) |
| 10 | `avoir` | 6,324,278 | median form 23; `a` 2,767,224 (120314x), `ont` 794,611 (34548x), `ai` 724,089 (31482x), `avoir` 400,117 (17396x) |
| 11 | `ce` | 5,724,257 | median form 34; `ce` 1,837,589 (54047x), `cette` 874,739 (25728x), `ces` 531,360 (15628x), `c'` 423,593 (12459x) |
| 12 | `pour` | 5,334,202 | median form 17; `pour` 4,748,028 (279296x), `Pour` 562,739 (33102x), `POUR` 22,451 (1321x) |
| 13 | `que` | 5,273,213 | median form 59; `que` 3,621,666 (61384x), `qu’` 777,718 (13182x), `qu'` 688,667 (11672x), `Que` 91,727 (1555x) |
| 14 | `une` | 4,840,708 | median form 17; `une` 4,429,277 (260546x), `Une` 397,866 (23404x) |
| 16 | `dans` | 3,712,206 | median form 4; `dans` 3,399,189 (849797x), `Dans` 303,042 (75760x), `DANS` 9,169 (2292x) |
| 17 | `ne` | 3,222,390 | median form 251; `ne` 1,657,113 (6602x), `n’` 700,168 (2790x), `n'` 682,766 (2720x) |
| 18 | `sur` | 3,209,285 | median form 7; `sur` 3,102,839 (443263x), `Sur` 90,441 (12920x), `SUR` 14,779 (2111x) |
| 19 | `il` | 3,102,552 | median form 18; `il` 1,931,680 (107316x), `Il` 989,030 (54946x), `-il` 99,874 (5549x), `-t-il` 77,080 (4282x) |
| 20 | `vous` | 2,991,298 | median form 11; `vous` 2,333,843 (212168x), `Vous` 481,014 (43729x), `-vous` 167,909 (15264x) |
| 21 | `qui` | 2,959,246 | median form 8; `qui` 2,907,151 (363394x), `Qui` 47,504 (5938x) |
| 23 | `des` | 2,909,633 | median form 299; `des` 2,679,582 (8962x) |
| 24 | `son` | 2,743,660 | median form 25; `son` 1,171,907 (46876x), `sa` 719,671 (28787x), `ses` 699,332 (27973x), `Son` 65,695 (2628x) |
| 25 | `pas` | 2,565,095 | median form 2.5; `pas` 2,492,794 (997118x), `Pas` 64,380 (25752x), `PAS` 7,792 (3117x) |
| 26 | `par` | 2,484,957 | median form 24; `par` 2,353,596 (98066x), `Par` 123,965 (5165x) |
| 27 | `tout` | 2,271,028 | median form 2; `tout` 900,305 (450152x), `tous` 537,013 (268506x), `toutes` 293,655 (146828x), `toute` 283,359 (141680x) |

_1,231 more not shown._

### Singular/plural mismatch (84)

Lemma looks like a plural whose stripped form maps to another listed lemma.

| rank | lemma | freq | detail |
|---|---|---|---|
| 7 | `les` | 8,677,938 | `le` lemmatises to `le` (rank 3) |
| 23 | `des` | 2,909,633 | `de` lemmatises to `de` (rank 1) |
| 29 | `plus` | 2,237,211 | `plu` lemmatises to `pleuvoir` (rank 3,613) |
| 39 | `mais` | 1,227,653 | `mai` lemmatises to `mai` (rank 492) |
| 62 | `ils` | 587,069 | `il` lemmatises to `il` (rank 19) |
| 102 | `fois` | 349,080 | `foi` lemmatises to `foi` (rank 2,321) |
| 116 | `sous` | 321,634 | `sou` lemmatises to `sou` (rank 12,951) |
| 148 | `mois` | 251,182 | `moi` lemmatises to `moi` (rank 146) |
| 191 | `vers` | 217,693 | `ver` lemmatises to `ver` (rank 7,686) |
| 192 | `six` | 216,401 | `si` lemmatises to `si` (rank 41) |
| 198 | `nombreux` | 209,618 | `nombreu` lemmatises to `nombreu` (rank 44,241) |
| 202 | `elles` | 206,166 | `elle` lemmatises to `elle` (rank 49) |
| 209 | `cours` | 201,300 | `cour` lemmatises to `cour` (rank 1,539) |
| 258 | `paris` | 167,557 | `pari` lemmatises to `pari` (rank 1,859) |
| 390 | `accès` | 121,974 | `accè` lemmatises to `accè` (rank 71,274) |
| 408 | `près` | 118,646 | `prè` lemmatises to `prè` (rank 54,483) |
| 502 | `eux` | 97,209 | `eu` lemmatises to `avoir` (rank 10) |
| 640 | `anglais` | 80,035 | `anglai` lemmatises to `anglai` (rank 45,706) |
| 837 | `certains` | 64,182 | `certain` lemmatises to `certain` (rank 142) |
| 856 | `taux` | 63,012 | `tau` lemmatises to `tau` (rank 25,155) |
| 1061 | `fonds` | 51,399 | `fond` lemmatises to `fondre` (rank 2,426) |
| 1167 | `fils` | 46,850 | `fil` lemmatises to `fil` (rank 763) |
| 1225 | `dos` | 44,685 | `do` lemmatises to `do` (rank 5,885) |
| 1280 | `sérieux` | 42,513 | `sérieu` lemmatises to `sérieu` (rank 57,158) |
| 1464 | `chinois` | 35,754 | `chinoi` lemmatises to `chinoi` (rank 74,018) |

_59 more not shown._

### Lemma consistency (435)

Lemma that, met alone, lemmatises to another listed lemma (single words, so a hint, not a verdict).

| rank | lemma | freq | detail |
|---|---|---|---|
| 23 | `des` | 2,909,633 | alone, `des` lemmatises to `de` (rank 1) |
| 108 | `produit` | 340,059 | alone, `produit` lemmatises to `produire` (rank 701) |
| 150 | `du` | 249,967 | alone, `du` lemmatises to `de` (rank 1) |
| 213 | `fait` | 200,782 | alone, `fait` lemmatises to `faire` (rank 32) |
| 217 | `compte` | 198,155 | alone, `compte` lemmatises to `compter` (rank 458) |
| 232 | `recherche` | 184,737 | alone, `recherche` lemmatises to `rechercher` (rank 728) |
| 251 | `rencontre` | 172,863 | alone, `rencontre` lemmatises to `rencontrer` (rank 607) |
| 258 | `paris` | 167,557 | alone, `paris` lemmatises to `pari` (rank 1,859) |
| 289 | `donnée` | 155,382 | alone, `donnée` lemmatises to `donner` (rank 98) |
| 325 | `marché` | 143,037 | alone, `marché` lemmatises to `marcher` (rank 1,250) |
| 326 | `aide` | 142,680 | alone, `aide` lemmatises to `aider` (rank 257) |
| 373 | `marque` | 125,665 | alone, `marque` lemmatises to `marquer` (rank 1,041) |
| 379 | `demande` | 123,779 | alone, `demande` lemmatises to `demander` (rank 233) |
| 410 | `offre` | 118,506 | alone, `offre` lemmatises to `offrir` (rank 172) |
| 459 | `risque` | 106,621 | alone, `risque` lemmatises to `risquer` (rank 1,550) |
| 539 | `porte` | 92,038 | alone, `porte` lemmatises to `porter` (rank 261) |
| 543 | `contenu` | 91,734 | alone, `contenu` lemmatises to `contenir` (rank 613) |
| 568 | `mort` | 88,565 | alone, `mort` lemmatises to `mourir` (rank 1,234) |
| 636 | `privé` | 80,496 | alone, `privé` lemmatises to `priver` (rank 3,645) |
| 685 | `sortie` | 75,998 | alone, `sortie` lemmatises to `sortir` (rank 359) |
| 707 | `véhicule` | 74,729 | alone, `véhicule` lemmatises to `véhiculer` (rank 6,535) |
| 730 | `mise` | 72,608 | alone, `mise` lemmatises to `mettre` (rank 71) |
| 733 | `règle` | 72,376 | alone, `règle` lemmatises to `régler` (rank 1,782) |
| 745 | `été` | 71,257 | alone, `été` lemmatises to `être` (rank 6) |
| 790 | `entrée` | 67,412 | alone, `entrée` lemmatises to `entrer` (rank 743) |

_410 more not shown._

### Short lemmas (76)

Check these are real words.

| rank | lemma | freq | detail |
|---|---|---|---|
| 1 | `de` | 39,700,391 | `de` -> `de`, `d'` -> `?`, `du` -> `de`, `des` -> `de`, `d` -> `de` |
| 2 | `la` | 16,580,503 | `la` -> `la`, `l'` -> `?`, `La` -> `la`, `l` -> `la`, `l’` -> `?` |
| 3 | `le` | 14,255,997 | `Le` -> `le`, `l'` -> `?`, `le` -> `le`, `LE` -> `le`, `l’` -> `?` |
| 4 | `à` | 13,261,773 | `au` -> `à`, `à` -> `à`, `aux` -> `à`, `Au` -> `à`, `Aux` -> `à` |
| 5 | `et` | 10,862,022 | `et` -> `et`, `Et` -> `et`, `ET` -> `et`, `-et` -> `et`, `ets` -> `et` |
| 8 | `en` | 7,011,402 | `en` -> `en`, `En` -> `en`, `EN` -> `en`, `-en` -> `en`, `eN` -> `en` |
| 9 | `un` | 6,714,774 | `un` -> `un`, `1` -> `un`, `Un` -> `un`, `une` -> `une`, `uns` -> `un` |
| 11 | `ce` | 5,724,257 | `ce` -> `ce`, `c'` -> `?`, `C'` -> `?`, `cette` -> `ce`, `cet` -> `ce` |
| 17 | `ne` | 3,222,390 | `ne` -> `ne`, `n'` -> `?`, `Ne` -> `ne`, `n’` -> `?`, `N’` -> `?` |
| 19 | `il` | 3,102,552 | `Il` -> `il`, `il` -> `il`, `IL` -> `il`, `-il` -> `il`, `-t-il` -> `?` |
| 22 | `je` | 2,953,348 | `je` -> `je`, `j'` -> `?`, `Je` -> `je`, `J'` -> `?`, `JE` -> `je` |
| 31 | `ou` | 1,970,869 | `ou` -> `ou`, `Ou` -> `ou`, `OU` -> `ou`, `-ou` -> `ou`, `ouais` -> `ouais` |
| 40 | `on` | 1,217,123 | `on` -> `on`, `On` -> `on`, `-on` -> `on`, `-t-on` -> `?`, `-On` -> `?` |
| 41 | `si` | 1,122,558 | `si` -> `si`, `s'` -> `?`, `Si` -> `si`, `s’` -> `?`, `S'` -> `?` |
| 42 | `se` | 1,086,707 | `m'` -> `?`, `s'` -> `?`, `se` -> `se`, `s’` -> `?`, `te` -> `te` |
| 50 | `y` | 807,482 | `y` -> `y`, `-y` -> `y`, `Y` -> `y`, `y'en` -> `y`, `Y'en` -> `y` |
| 73 | `an` | 486,115 | `an` -> `an`, `ans` -> `an`, `An` -> `an`, `annes` -> `an`, `Ans` -> `an` |
| 75 | `me` | 483,200 | `m'` -> `?`, `ME` -> `me`, `me` -> `me`, `m’` -> `?`, `Me` -> `me` |
| 79 | `ça` | 435,859 | `ça` -> `ça`, `Ca` -> `ça`, `ÇA` -> `ça`, `Ça` -> `ça`, `-ça` -> `ça` |
| 84 | `tu` | 413,574 | `Tu` -> `tu`, `tu` -> `tu`, `-tu` -> `tu`, `TU` -> `tu`, `T'` -> `?` |
| 87 | `où` | 396,114 | `où` -> `où`, `Où` -> `où`, `OÙ` -> `où`, `OÚ` -> `où`, `oú` -> `où` |
| 150 | `du` | 249,967 | `du` -> `de`, `Du` -> `de`, `DU` -> `du`, `-du` -> `du`, `dU` -> `du` |
| 229 | `là` | 186,773 | `là` -> `là`, `Là` -> `là`, `LÀ` -> `là`, `-là` -> `là`, `-Là` -> `là` |
| 264 | `te` | 165,928 | `te` -> `te`, `t'` -> `?`, `t’` -> `?`, `Te` -> `te`, `TE` -> `te` |
| 277 | `cv` | 160,034 | `CV` -> `cv`, `cv` -> `cv`, `Cv` -> `cv`, `CVs` -> `cvs`, `cV` -> `cv` |

_51 more not shown._

### Case merges (0)

Non-lowercase lemmas, with the lowercase twin where one is listed.

_none_

### wordfreq comparison

Top 1000 lemmas shared with wordfreq's (its forms lemmatised through the runtime): 739 (73.9%).

Ours only: `avoir + participe passé`, `des`, `ne … pas`, `être + participe passé (temps composé)`, `pouvoir + infinitif`, `être + participe passé (passif)`, `en + participe présent`, `faire + infinitif`, `aller + infinitif`, `également`, `il y a`, `parce que`, `jusque`, `du`, `il faut + infinitif`, `lors de`, `afin de`, `fait`, `compte`, `souhaiter`, `recherche`, `ne … que`, `ainsi que`, `un peu`, `gratuit`

wordfreq only: `c`, `j`, `s`, `t`, `mourir`, `parce`, `pari`, `ca`, `marcher`, `jean`, `ci`, `quelqu'un`, `truc`, `dessus`, `p`, `the`, `i`, `frère`, `courir`, `mec`, `ah`, `nord`, `e`, `etc`, `sud`

## Foreign-word candidates

| rank | lemma | freq | signal |
|---|---|---|---|
| 73 | `an` | 486,115 | wordfreq zipf en 6.5 vs fr 5.4 |
| 622 | `but` | 82,593 | wordfreq zipf en 6.6 vs fr 5.3 |
| 705 | `or` | 75,070 | wordfreq zipf en 6.5 vs fr 5.3 |
| 1003 | `support` | 54,586 | wordfreq zipf en 5.5 vs fr 4.3 |
| 1477 | `four` | 35,458 | wordfreq zipf en 5.5 vs fr 4.3 |
| 1775 | `lot` | 28,714 | wordfreq zipf en 5.6 vs fr 4.4 |
| 1837 | `multiple` | 27,578 | wordfreq zipf en 4.9 vs fr 3.6 |
| 2101 | `vol#theft` | 23,493 | wordfreq zipf en 4.0 vs fr 2.8 |
| 2372 | `business` | 20,345 | wordfreq zipf en 5.6 vs fr 4.4 |
| 2395 | `look` | 20,173 | wordfreq zipf en 5.8 vs fr 4.1 |
| 2427 | `led` | 19,832 | wordfreq zipf en 5.1 vs fr 3.8 |
| 2564 | `vol#flight` | 18,593 | wordfreq zipf en 4.3 vs fr 3.0 |
| 2842 | `live` | 15,947 | wordfreq zipf en 5.5 vs fr 4.5 |
| 2990 | `case` | 14,900 | wordfreq zipf en 5.5 vs fr 4.2 |
| 3280 | `senior` | 13,039 | wordfreq zipf en 4.9 vs fr 3.8 |
| 3291 | `open` | 12,940 | wordfreq zipf en 5.5 vs fr 4.3 |
| 3383 | `stand` | 12,459 | wordfreq zipf en 5.1 vs fr 4.0 |
| 3555 | `store` | 11,561 | wordfreq zipf en 5.0 vs fr 3.8 |
| 3699 | `job` | 10,770 | wordfreq zipf en 5.5 vs fr 4.4 |
| 3716 | `team` | 10,688 | wordfreq zipf en 5.7 vs fr 4.4 |
| 3721 | `start-up` | 10,659 | wordfreq zipf en 5.5 vs fr 3.9 |
| 3909 | `data` | 9,813 | wordfreq zipf en 5.3 vs fr 4.0 |
| 3939 | `show` | 9,712 | wordfreq zipf en 5.7 vs fr 4.5 |
| 4022 | `set` | 9,365 | wordfreq zipf en 5.6 vs fr 4.0 |
| 4055 | `app` | 9,270 | wordfreq zipf en 4.9 vs fr 3.9 |

## Proper-noun candidates

| rank | lemma | freq | signal |
|---|---|---|---|
| 109 | `france` | 340,009 | PROPN 97%, capitalised forms 97% |
| 258 | `paris` | 167,557 | PROPN 100%, capitalised forms 100% |
| 283 | `monsieur` | 157,309 | PROPN 2%, capitalised forms 90% |
| 588 | `europe` | 86,109 | PROPN 98%, capitalised forms 97% |
| 661 | `états-unis` | 77,844 | PROPN 98%, capitalised forms 99% |
| 978 | `québec` | 56,003 | PROPN 96%, capitalised forms 98% |
| 1038 | `jean` | 52,423 | PROPN 83%, capitalised forms 83% |
| 1063 | `canada` | 51,284 | PROPN 96%, capitalised forms 96% |
| 1102 | `suisse` | 49,705 | PROPN 60%, capitalised forms 63% |
| 1313 | `de plus` | 41,391 | PROPN 0%, capitalised forms 98% |
| 1332 | `chine` | 40,520 | PROPN 98%, capitalised forms 93% |
| 1485 | `pro` | 35,360 | PROPN 63%, capitalised forms 63% |
| 1597 | `allemagne` | 32,632 | PROPN 97%, capitalised forms 97% |
| 1607 | `lyon` | 32,270 | PROPN 94%, capitalised forms 94% |
| 1628 | `afrique` | 31,852 | PROPN 99%, capitalised forms 95% |
| 1704 | `montréal` | 30,196 | PROPN 97%, capitalised forms 98% |
| 1783 | `belgique` | 28,669 | PROPN 93%, capitalised forms 93% |
| 1991 | `russie` | 24,937 | PROPN 98%, capitalised forms 98% |
| 2017 | `israël` | 24,548 | PROPN 99%, capitalised forms 99% |
| 2050 | `espagne` | 24,165 | PROPN 96%, capitalised forms 96% |
| 2052 | `celsius` | 24,156 | PROPN 4%, capitalised forms 100% |
| 2054 | `maroc` | 24,127 | PROPN 90%, capitalised forms 90% |
| 2059 | `italie` | 24,029 | PROPN 98%, capitalised forms 98% |
| 2090 | `marseille` | 23,654 | PROPN 95%, capitalised forms 95% |
| 2102 | `japon` | 23,492 | PROPN 95%, capitalised forms 95% |

## Alternative ranking scores

How each score reorders the default's top 5,000. Dispersion is over hash buckets of documents; see README for the definitions. Rows are the biggest risers and fallers.

| score | top-5k overlap | Spearman |
|---|---|---|
| document_frequency | 94.1% | 0.962 |
| juilland_u | 99.8% | 1.000 |
| juilland_u_corrected | 99.8% | 1.000 |
| dp_adjusted | 99.3% | 0.999 |
| cd_blend | 97.2% | 0.990 |

### `document_frequency`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `en attendant` | 5671 | 4649 | -1,022 | 5,904 | 5,679 | 0.985 | 0.061 |
| `se contenter` | 5920 | 4917 | -1,003 | 5,541 | 5,235 | 0.985 | 0.059 |
| `petit à petit` | 5932 | 4933 | -999 | 5,521 | 5,215 | 0.987 | 0.052 |
| `à plusieurs reprises` | 5837 | 4840 | -997 | 5,653 | 5,330 | 0.985 | 0.056 |
| `tout juste` | 5542 | 4553 | -989 | 6,116 | 5,872 | 0.986 | 0.053 |
| `suitele` | 4920 | 26217 | +21,297 | 7,247 | 308 | 0.915 | 0.362 |
| `cbd` | 4707 | 15857 | +11,150 | 7,864 | 794 | 0.935 | 0.245 |
| `calque` | 3634 | 10125 | +6,491 | 11,645 | 1,708 | 0.944 | 0.225 |
| `concasseur` | 1032 | 6260 | +5,228 | 53,078 | 3,674 | 0.976 | 0.093 |
| `concassage` | 2809 | 7364 | +4,555 | 16,624 | 2,861 | 0.975 | 0.095 |

### `juilland_u`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `à ce jour` | 4957 | 4919 | -38 | 7,168 | 6,757 | 0.988 | 0.049 |
| `aussi bien … que` | 5007 | 4971 | -36 | 7,081 | 6,653 | 0.989 | 0.046 |
| `soigneusement` | 4979 | 4943 | -36 | 7,125 | 6,490 | 0.988 | 0.047 |
| `passionnant` | 4303 | 4268 | -35 | 8,955 | 8,016 | 0.989 | 0.044 |
| `avoir tendance à + infinitif` | 4248 | 4213 | -35 | 9,084 | 8,184 | 0.990 | 0.041 |
| `suitele` | 4920 | 5172 | +252 | 7,247 | 308 | 0.915 | 0.362 |
| `excel` | 4145 | 4353 | +208 | 9,364 | 3,236 | 0.920 | 0.270 |
| `décret` | 2045 | 2182 | +137 | 24,565 | 10,559 | 0.919 | 0.122 |
| `foncier` | 4269 | 4397 | +128 | 9,036 | 4,789 | 0.941 | 0.116 |
| `amendement` | 3127 | 3253 | +126 | 14,428 | 3,286 | 0.932 | 0.273 |

### `juilland_u_corrected`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `à ce jour` | 4957 | 4919 | -38 | 7,168 | 6,757 | 0.988 | 0.049 |
| `soigneusement` | 4979 | 4943 | -36 | 7,125 | 6,490 | 0.988 | 0.047 |
| `passionnant` | 4303 | 4268 | -35 | 8,955 | 8,016 | 0.989 | 0.044 |
| `aussi bien … que` | 5007 | 4972 | -35 | 7,081 | 6,653 | 0.989 | 0.046 |
| `aisé` | 5012 | 4977 | -35 | 7,072 | 6,562 | 0.987 | 0.053 |
| `suitele` | 4920 | 5172 | +252 | 7,247 | 308 | 0.915 | 0.362 |
| `excel` | 4145 | 4353 | +208 | 9,364 | 3,236 | 0.920 | 0.270 |
| `décret` | 2045 | 2183 | +138 | 24,565 | 10,559 | 0.919 | 0.122 |
| `foncier` | 4269 | 4397 | +128 | 9,036 | 4,789 | 0.941 | 0.116 |
| `amendement` | 3127 | 3253 | +126 | 14,428 | 3,286 | 0.932 | 0.273 |

### `dp_adjusted`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `s'intéresser` | 5085 | 4959 | -126 | 6,908 | 6,515 | 0.989 | 0.045 |
| `aussi bien … que` | 5007 | 4891 | -116 | 7,081 | 6,653 | 0.989 | 0.046 |
| `librement` | 4409 | 4301 | -108 | 8,632 | 7,774 | 0.990 | 0.039 |
| `strictement` | 4531 | 4425 | -106 | 8,336 | 7,231 | 0.988 | 0.046 |
| `soigneusement` | 4979 | 4873 | -106 | 7,125 | 6,490 | 0.988 | 0.047 |
| `suitele` | 4920 | 6249 | +1,329 | 7,247 | 308 | 0.915 | 0.362 |
| `excel` | 4145 | 4849 | +704 | 9,364 | 3,236 | 0.920 | 0.270 |
| `cbd` | 4707 | 5339 | +632 | 7,864 | 794 | 0.935 | 0.245 |
| `amendement` | 3127 | 3711 | +584 | 14,428 | 3,286 | 0.932 | 0.273 |
| `interprétation` | 2178 | 2690 | +512 | 22,871 | 10,921 | 0.924 | 0.267 |

### `cd_blend`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `propice` | 5411 | 4911 | -500 | 6,363 | 6,000 | 0.986 | 0.060 |
| `faire part de quelque chose` | 5454 | 4958 | -496 | 6,286 | 5,912 | 0.984 | 0.061 |
| `spécifiquement` | 5451 | 4955 | -496 | 6,292 | 5,910 | 0.988 | 0.048 |
| `concrètement` | 5427 | 4932 | -495 | 6,338 | 5,972 | 0.988 | 0.050 |
| `se vouloir` | 5368 | 4878 | -490 | 6,424 | 6,095 | 0.986 | 0.058 |
| `suitele` | 4920 | 12029 | +7,109 | 7,247 | 308 | 0.915 | 0.362 |
| `cbd` | 4707 | 8874 | +4,167 | 7,864 | 794 | 0.935 | 0.245 |
| `calque` | 3634 | 6119 | +2,485 | 11,645 | 1,708 | 0.944 | 0.225 |
| `concasseur` | 1032 | 2806 | +1,774 | 53,078 | 3,674 | 0.976 | 0.093 |
| `concassage` | 2809 | 4556 | +1,747 | 16,624 | 2,861 | 0.975 | 0.095 |



## Junk-filter heuristics

Rules on: diversity, citation, foreign, shape, propn_band; accent merges at ratio 5.0. Window: the 74,684 ranked lemmas (after the exclusion list) that fill the top 40,000. Actions: keep 25,301, place-drop 1,713, propn-drop 17,000, review-drop 15,971, review-keep 14,699.

### Hits and overlap (window)

Diagonal: lemmas the rule flags; off-diagonal: lemmas both rules flag.

| | diversity | citation | foreign | shape | propn_band | propn_usage | respelled |
|---|---:|---:|---:|---:|---:|---:|---:|
| diversity | 1,757 | 15 | 32 | 96 | 433 | 0 | 0 |
| citation | 15 | 114 | 1 | 36 | 0 | 0 | 0 |
| foreign | 32 | 1 | 4,832 | 169 | 2,949 | 0 | 0 |
| shape | 96 | 36 | 169 | 3,996 | 437 | 0 | 0 |
| propn_band | 433 | 0 | 2,949 | 437 | 13,647 | 0 | 0 |
| propn_usage | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| respelled | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Proper nouns dropped alone (capitalised in >= 90% of running text): 17,000.

### Low diversity

Documents reached / documents expected at random, below 0.3 (frequency >= 20): 1,757 in the window. For comparison, each log2-frequency band's 2nd percentile: 16-31: 0.08, 32-63: 0.1, 64-127: 0.18, 128-255: 0.29, 256-511: 0.35, 512-1023: 0.39, 1024-2047: 0.42, 2048-4095: 0.41, 4096-8191: 0.42, 8192-16383: 0.41, 16384-32767: 0.43, 32768-65535: 0.41, 65536-131071: 0.44, 131072-262143: 0.37.

Examples: `je` (22), `tu` (84), `détail` (165), `en détail` (273), `cv` (277), `concasseur` (1032), `tom` (1088), `broyeur` (1769), `casino` (1935), `répondresupprimer` (2239), `adobe` (2605), `concassage` (2809), `amendement` (3127), `more` (3211), `salope` (3369), `mg` (3426), `porno` (3606), `calque` (3634), `serrure` (4100), `rapporteur` (4330), `read` (4535), `cbd` (4707), `suitele` (4920), `voyance` (5169), `allah` (5176), `pokémon` (5178), `bitcoin` (5332), `escort` (5769), `vpn` (6015), `serrurier` (6309), `reblogué` (6970), `serbe` (6980), `requérant` (7479), `cialis` (7602), `couvreur` (7847), `psoriasis` (8148), `viagra` (8190), `e-liquide` (8213), `acrobat` (8682), `naruto` (9153)

### Accent merges (12,170)

| from | into | frequency moved | evidence |
|---|---|---:|---|
| `jubiler` | `jubilé` | 681 | review: split (JUBILÉ, Jubilé, jubilé) |
| `voiler` | `voilà` | 11,648 | review: split (VOILA, Voila, voila) |
| `saute` | `sauter` | 1,690 | review: split (SAUTE, Saute, sautais, saute) |
| `teinter` | `teinte` | 5,644 | review: split (Teinte, teinte) |
| `model` | `modèle` | 4,311 | review: merge |
| `eden` | `éden` | 2,149 | review: merge |
| `court-métrage` | `court métrage` | 1,974 | review: merge |
| `ma` | `mon` | 2,311 | review: merge |
| `microorganisme` | `micro-organisme` | 1,368 | review: merge |
| `rent` | `rente` | 1,033 | review: merge |
| `moyen-âge` | `moyen âge` | 1,453 | review: merge |
| `hifi` | `hi-fi` | 1,224 | review: merge |
| `main-d’œuvre` | `main-d'œuvre` | 1,489 | review: merge |
| `basketball` | `basket-ball` | 1,166 | review: merge |
| `qc` | `québec` | 1,183 | review: merge |
| `amenagement` | `aménagement` | 981 | review: merge |
| `tonu` | `tonus` | 972 | review: merge |
| `difference` | `différence` | 1,126 | review: merge |
| `scene` | `scène` | 803 | review: merge |
| `multimedia` | `multimédia` | 746 | review: merge |
| `bds` | `bd` | 616 | review: merge |
| `casquett` | `casquette` | 533 | review: merge |
| `recouvr` | `recouvrir` | 28 | review: merge |
| `vinyl` | `vinyle` | 917 | review: merge |
| `gal` | `gale` | 948 | review: merge |
| `e-book` | `ebook` | 628 | review: merge |
| `bisounour` | `bisounours` | 340 | review: merge |
| `genie` | `génie` | 506 | review: merge |
| `rocail` | `rocaille` | 331 | review: merge |
| `docs` | `doc` | 825 | review: merge |
| `figurin` | `figurine` | 32 | review: merge |
| `polyuréthan` | `polyuréthane` | 801 | review: merge |
| `soup` | `souple` | 1,519 | review: merge |
| `tune` | `thune` | 437 | review: merge |
| `disparat` | `disparate` | 428 | review: merge |
| `drs` | `docteur` | 396 | review: merge |
| `sincere` | `sincère` | 332 | review: merge |
| `integration` | `intégration` | 412 | review: merge |
| `guru` | `gourou` | 370 | review: merge |
| `electrotechnique` | `électrotechnique` | 267 | review: merge |
| `porte-avion` | `porte-avions` | 265 | review: merge |
| `macro-économique` | `macroéconomique` | 244 | review: merge |
| `sneakers` | `sneaker` | 308 | review: merge |
| `bloc-note` | `bloc-notes` | 523 | review: merge |
| `pare-choc` | `pare-chocs` | 311 | review: merge |
| `energetique` | `énergétique` | 321 | review: merge |
| `nantaise` | `nantais` | 293 | review: merge |
| `étoit` | `être` | 286 | review: merge |
| `bouche-à-oreille` | `bouche à oreille` | 331 | review: merge |
| `bati` | `bâti` | 302 | review: merge |
| `dcoration` | `décoration` | 224 | review: merge |
| `antibactérienn` | `antibactérien` | 226 | review: merge |
| `à-coups` | `à-coup` | 115 | review: merge |
| `auto-immune` | `auto-immun` | 239 | review: merge |
| `nai` | `nain` | 495 | review: merge |
| `ayants-droit` | `ayant droit` | 163 | review: merge |
| `yeti` | `yéti` | 238 | review: merge |
| `thoren` | `thorens` | 249 | review: merge |
| `pas-à-pas` | `pas à pas` | 272 | review: merge |
| `mains-libre` | `mains-libres` | 124 | review: merge |
| `coulissante` | `coulissant` | 247 | review: merge |
| `jeux-concour` | `jeu-concours` | 241 | review: merge |
| `e-liquides` | `e-liquide` | 36 | review: merge |
| `syphili` | `syphilis` | 233 | review: merge |
| `écoresponsabl` | `éco-responsable` | 43 | review: merge |
| `nettoyante` | `nettoyant` | 124 | review: merge |
| `vendee` | `vendée` | 206 | review: merge |
| `maitris` | `maîtriser` | 105 | review: merge |
| `bobin` | `bobine` | 171 | review: merge |
| `privilege` | `privilège` | 198 | review: merge |
| `st-valentin` | `saint-valentin` | 200 | review: merge |
| `whiskey` | `whisky` | 194 | review: merge |
| `memento` | `mémento` | 193 | review: merge |
| `tami` | `tamis` | 905 | review: merge |
| `déjà-vu` | `déjà vu` | 207 | review: merge |
| `maîtres-mot` | `maître-mot` | 186 | review: merge |
| `surnaturell` | `surnaturel` | 251 | review: merge |
| `perceux` | `perceuse` | 970 | review: merge |
| `louverture` | `ouverture` | 156 | review: merge |
| `surmatela` | `surmatelas` | 41 | review: merge |
| `mineurs` | `mineur` | 141 | review: merge |
| `thora` | `torah` | 165 | review: merge |
| `anti-choc` | `antichoc` | 141 | review: merge |
| `boutons-pression` | `bouton-pression` | 179 | review: merge |
| `feed-back` | `feedback` | 162 | review: merge |
| `webmasters` | `webmaster` | 132 | review: merge |
| `damour` | `amour` | 153 | review: merge |
| `co-working` | `coworking` | 152 | review: merge |
| `lieux-dit` | `lieu-dit` | 154 | review: merge |
| `cliquabl` | `cliquable` | 26 | review: merge |
| `greve` | `grève` | 161 | review: merge |
| `hauts-parleur` | `haut-parleur` | 98 | review: merge |
| `iman` | `imam` | 158 | review: merge |
| `purifiante` | `purifiant` | 283 | review: merge |
| `cabal` | `cabale` | 490 | review: merge |
| `w-e` | `week-end` | 136 | review: merge |
| `resin` | `résine` | 66 | review: merge |
| `millionaire` | `millionnaire` | 133 | review: merge |
| `auto-dérision` | `autodérision` | 117 | review: merge |
| `hotel` | `hôtel` | 17,282 | review: merge |
| `competence` | `compétence` | 7,788 | review: merge |
| `ore` | `ores` | 254 | review: merge |
| `active` | `actif` | 2,986 | review: merge |
| `maj` | `mise à jour` | 2,457 | review: merge |
| `dentel` | `dentelle` | 4,830 | review: merge |
| `poireal` | `poireau` | 2,294 | review: merge |
| `poivr` | `poivrer` | 48 | review: merge |
| `oval` | `ovale` | 2,312 | review: merge |
| `securite` | `sécurité` | 1,865 | review: merge |
| `francaise` | `français` | 2,389 | review: merge |
| `qq` | `quelque` | 1,619 | review: merge |
| `ste` | `saint` | 1,465 | review: merge |
| `dr` | `docteur` | 1,448 | review: merge |
| `cardio-vasculaire` | `cardiovasculaire` | 1,235 | review: merge |
| `omega` | `oméga` | 1,224 | review: merge |
| `demoisel` | `demoiselle` | 1,430 | review: merge |
| `ciali` | `cialis` | 270 | review: merge |
| `risques` | `risque` | 1,468 | review: merge |
| `element` | `élément` | 1,599 | review: merge |
| `pratiques` | `pratique` | 1,649 | review: merge |
| `palett` | `palette` | 1,221 | review: merge |
| `procedure` | `procédure` | 944 | review: merge |
| `élasthan` | `élasthanne` | 803 | review: merge |
| `election` | `élection` | 737 | review: merge |
| `sans-fil` | `sans fil` | 701 | review: merge |
| `pruneal` | `pruneau` | 123 | review: merge |
| `chart` | `charts` | 642 | review: merge |
| `amand` | `amande` | 1,029 | review: merge |
| `synopsi` | `synopsis` | 172 | review: merge |
| `clitori` | `clitoris` | 60 | review: merge |
| `particulieres` | `particulier` | 421 | review: merge |
| `gallo-romaine` | `gallo-romain` | 160 | review: merge |
| `flashér` | `flasher` | 421 | review: merge |
| `elephant` | `éléphant` | 443 | review: merge |
| `main-d'oeuvre` | `main-d'œuvre` | 378 | review: merge |
| `base-ball` | `baseball` | 318 | review: merge |
| `frs` | `franc` | 327 | review: merge |
| `bourgeoi` | `bourgeois` | 236 | review: merge |
| `pliabl` | `pliable` | 195 | review: merge |
| `éco-responsables` | `éco-responsable` | 314 | review: merge |
| `e-sport` | `esport` | 293 | review: merge |
| `hommes-femme` | `hommes-femmes` | 199 | review: merge |
| `rooibo` | `rooibos` | 243 | review: merge |
| `biel` | `bielle` | 204 | review: merge |
| `demandes` | `demande` | 306 | review: merge |
| `unies` | `uni` | 251 | review: merge |
| `rugueu` | `rugueux` | 71 | review: merge |
| `microphon` | `microphone` | 35 | review: merge |
| `porcelain` | `porcelaine` | 35 | review: merge |
| `tent` | `tente` | 366 | review: merge |
| `hors-ligne` | `hors ligne` | 248 | review: merge |
| `buddha` | `bouddha` | 248 | review: merge |
| `grece` | `grèce` | 236 | review: merge |
| `metropole` | `métropole` | 254 | review: merge |
| `supérett` | `supérette` | 104 | review: merge |
| `ramadhan` | `ramadan` | 245 | review: merge |
| `jantes` | `jante` | 331 | review: merge |
| `reduc` | `réduc` | 221 | review: merge |
| `anti-douleur` | `antidouleur` | 57 | review: merge |
| `revenus` | `revenu` | 417 | review: merge |
| `anti-adhésif` | `antiadhésif` | 213 | review: merge |
| `traîneal` | `traîneau` | 163 | review: merge |
| `check-point` | `checkpoint` | 181 | review: merge |
| `appareil-photo` | `appareil photo` | 199 | review: merge |
| `est-ce-pas` | `n'est-ce pas` | 192 | review: merge |
| `bruxelloise` | `bruxellois` | 171 | review: merge |
| `il-vous-plaît` | `s'il vous plaît` | 132 | review: merge |
| `sequence` | `séquence` | 222 | review: merge |
| `mentalist` | `mentaliste` | 169 | review: merge |
| `haute-couture` | `haute couture` | 160 | review: merge |
| `clubhouse` | `club-house` | 148 | review: merge |
| `kilometre` | `kilomètre` | 150 | review: merge |
| `mobilisabl` | `mobilisable` | 230 | review: merge |
| `portes-fenêtre` | `porte-fenêtre` | 123 | review: merge |
| `anti-calcaire` | `anticalcaire` | 184 | review: merge |
| `chromatiqu` | `chromatique` | 62 | review: merge |
| `patineux` | `patineur` | 217 | review: merge |
| `ether` | `éther` | 222 | review: merge |
| `complète` | `complet` | 165 | review: merge |
| `porte-clefs` | `porte-clés` | 104 | review: merge |
| `immanquabl` | `immanquable` | 154 | review: merge |
| `temps-réel` | `temps réel` | 155 | review: merge |
| `comeback` | `come-back` | 151 | review: merge |
| `rides` | `ride` | 3,715 | review: merge |
| `marihuana` | `marijuana` | 111 | review: merge |
| `fusions-acquisition` | `fusion-acquisition` | 113 | review: merge |
| `choux-fleur` | `chou-fleur` | 148 | review: merge |
| `grand-maître` | `grand maître` | 131 | review: merge |
| `ultra-violet` | `ultraviolet` | 152 | review: merge |
| `éngagée` | `engager` | 170 | review: merge |
| `orageus` | `orageux` | 239 | review: merge |
| `teflon` | `téflon` | 175 | review: merge |
| `hiphop` | `hip-hop` | 143 | review: merge |
| `frangipan` | `frangipane` | 154 | review: merge |
| `services-conseils` | `service-conseil` | 53 | review: merge |
| `anti-démocratique` | `antidémocratique` | 168 | review: merge |
| `co-entreprise` | `coentreprise` | 116 | review: merge |
| `multifonctions` | `multifonction` | 159 | review: merge |
| `sheriff` | `shérif` | 147 | review: merge |
| `co-signé` | `cosigner` | 98 | review: merge |
| `aids` | `sida` | 135 | review: merge |
| `wi-fi` | `wifi` | 1,006 | review: merge |
| `éxtrait` | `extrait` | 43 | review: merge |
| `cie` | `compagnie` | 3,630 | review: merge |
| `creation` | `création` | 2,283 | review: merge |
| `reglement` | `règlement` | 2,019 | review: merge |
| `pb` | `problème` | 1,937 | review: merge |
| `laugmentation` | `augmentation` | 1,917 | review: merge |
| `jobs` | `job` | 607 | review: merge |
| `rca` | `centrafrique` | 1,596 | review: merge |
| `eté` | `été` | 1,428 | review: merge |
| `theme` | `thème` | 1,196 | review: merge |
| `après-vent` | `après-vente` | 1,969 | review: merge |
| `equipé` | `équiper` | 837 | review: merge |
| `idf` | `île-de-france` | 812 | review: merge |
| `presqu’île` | `presqu'île` | 586 | review: merge |
| `fé` | `fée` | 287 | review: merge |
| `cds` | `cd` | 783 | review: merge |
| `modifiabl` | `modifiable` | 351 | review: merge |
| `detox` | `détox` | 648 | review: merge |
| `acces` | `accès` | 636 | review: merge |
| `étien` | `étienne` | 144 | review: merge |
| `elagage` | `élagage` | 699 | review: merge |
| `anti-oxydant` | `antioxydant` | 566 | review: merge |
| `cowboys` | `cow-boy` | 583 | review: merge |
| `hétéroclit` | `hétéroclite` | 642 | review: merge |
| `ets` | `établissement` | 676 | review: merge |
| `sàrl` | `sarl` | 482 | review: merge |
| `parcel` | `parcelle` | 746 | review: merge |
| `lhuile` | `huile` | 502 | review: merge |
| `màj` | `mise à jour` | 526 | review: merge |
| `sommes` | `être` | 21 | review: merge |
| `dalaï` | `dalaï-lama` | 404 | review: merge |
| `emeraude` | `émeraude` | 417 | review: merge |
| `inert` | `inerte` | 563 | review: merge |
| `systemes` | `système` | 421 | review: merge |
| `chefs-d’œuvre` | `chef-d'œuvre` | 459 | review: merge |
| `trois-quart` | `trois-quarts` | 427 | review: merge |
| `cdt` | `cordialement` | 426 | review: merge |
| `hygiene` | `hygiène` | 402 | review: merge |
| `écail` | `écaille` | 122 | review: merge |
| `mirabel` | `mirabelle` | 390 | review: merge |
| `haut-de-gamme` | `haut de gamme` | 369 | review: merge |
| `entre-eux` | `entre` | 337 | review: merge |
| `usuell` | `usuel` | 357 | review: merge |
| `rév` | `révérend` | 301 | review: merge |
| `elégante` | `élégant` | 323 | review: merge |
| `vantal` | `vantail` | 56 | review: merge |
| `est-ce-que` | `est-ce que` | 320 | review: merge |
| `faits` | `fait` | 280 | review: merge |
| `non-sen` | `non-sens` | 285 | review: merge |
| `cairns` | `cairn` | 276 | review: merge |
| `rétro-éclairage` | `rétroéclairage` | 303 | review: merge |
| `toulousaine` | `toulousain` | 666 | review: merge |
| `hiv` | `vih` | 306 | review: merge |
| `pontuel` | `ponctuel` | 258 | review: merge |
| `lotto` | `loto` | 250 | review: merge |
| `contextuell` | `contextuel` | 302 | review: merge |
| `clerm` | `clermont` | 60 | review: merge |
| `béquil` | `béquille` | 30 | review: merge |
| `etagère` | `étagère` | 225 | review: merge |
| `mimosas` | `mimosa` | 109 | review: merge |
| `dpt` | `département` | 223 | review: merge |
| `conflictuell` | `conflictuel` | 302 | review: merge |
| `arceal` | `arceau` | 48 | review: merge |
| `debit` | `débit` | 264 | review: merge |
| `éco-quartier` | `écoquartier` | 229 | review: merge |
| `elegance` | `élégance` | 229 | review: merge |
| `items` | `item` | 292 | review: merge |
| `precise` | `préciser` | 260 | review: merge |
| `chau` | `chaux` | 1,598 | review: merge |
| `strip-tease` | `striptease` | 215 | review: merge |
| `coup-franc` | `coup franc` | 234 | review: merge |
| `anti-adhésive` | `antiadhésif` | 193 | review: merge |
| `unhcr` | `hcr` | 206 | review: merge |
| `pastill` | `pastille` | 99 | review: merge |
| `generalites` | `généralité` | 243 | review: merge |
| `libre-arbitre` | `libre arbitre` | 239 | review: merge |
| `saint-jacque` | `saint-jacques` | 289 | review: merge |
| `elimine` | `éliminer` | 210 | review: merge |
| `tasseal` | `tasseau` | 83 | review: merge |
| `yankees` | `yankee` | 220 | review: merge |
| `infux` | `infuser` | 203 | review: merge |
| `en-deçà` | `en deçà` | 232 | review: merge |
| `oyé` | `oyez` | 177 | review: merge |
| `ultra-fin` | `ultrafin` | 241 | review: merge |
| `chef-d’oeuvre` | `chef-d'œuvre` | 208 | review: merge |
| `shaman` | `chaman` | 203 | review: merge |
| `evénementiel` | `événementiel` | 134 | review: merge |
| `vingt-et-un` | `vingt et un` | 195 | review: merge |
| `géneral` | `général` | 19 | review: merge |
| `pellets` | `pellet` | 77 | review: merge |
| `doit-être` | `devoir` | 182 | review: merge |
| `cannel` | `cannelle` | 350 | review: merge |
| `vehicules` | `véhicule` | 169 | review: merge |
| `méta-donnée` | `métadonnée` | 200 | review: merge |
| `trompe-l’œil` | `trompe-l'œil` | 176 | review: merge |
| `compte-titre` | `compte-titres` | 141 | review: merge |
| `fourreal` | `fourreau` | 161 | review: merge |
| `électro-acoustique` | `électroacoustique` | 143 | review: merge |
| `divoire` | `côte d'ivoire` | 131 | review: merge |
| `laquee` | `laqué` | 105 | review: merge |
| `pullover` | `pull-over` | 137 | review: merge |
| `ultra-moderne` | `ultramoderne` | 143 | review: merge |
| `camellia` | `camélia` | 168 | review: merge |
| `aupres` | `auprès` | 123 | review: merge |
| `dorigin` | `origine` | 131 | review: merge |
| `canoe` | `canoë` | 161 | review: merge |
| `elearning` | `e-learning` | 164 | review: merge |
| `alcohol` | `alcool` | 113 | review: merge |
| `quinquie` | `quinquies` | 161 | review: merge |
| `colloqu` | `colloque` | 24 | review: merge |
| `hasardeus` | `hasardeux` | 71 | review: merge |
| `repérab` | `repérable` | 32 | review: merge |
| `eléphant` | `éléphant` | 121 | review: merge |
| `post-moderne` | `postmoderne` | 117 | review: merge |
| `vues` | `vue` | 542 | review: merge |
| `débour` | `débours` | 162 | review: merge |
| `c’est-à-dire` | `c'est-à-dire` | 15,256 | review: merge |
| `rdv` | `rendez-vous` | 7,019 | review: merge |
| `ile-de-france` | `île-de-france` | 5,141 | review: merge |
| `vitamin` | `vitamine` | 114 | review: merge |
| `turquois` | `turquoise` | 2,363 | review: merge |
| `réglabl` | `réglable` | 2,690 | review: merge |
| `sur-mesur` | `sur-mesure` | 3,782 | review: merge |
| `selection` | `sélection` | 1,611 | review: merge |
| `robust` | `robuste` | 35 | review: merge |
| `donnees` | `donnée` | 1,256 | review: merge |
| `mr` | `monsieur` | 1,336 | review: merge |
| `electro` | `électro` | 1,128 | review: merge |
| `stories` | `story` | 745 | review: merge |
| `tutorial` | `tutoriel` | 1,077 | review: merge |
| `chef-d’œuvre` | `chef-d'œuvre` | 756 | review: merge |
| `bergère` | `berger` | 649 | review: merge |
| `aid` | `aïd` | 660 | review: merge |
| `actus` | `actu` | 1,057 | review: merge |
| `médicamenteus` | `médicamenteux` | 456 | review: merge |
| `vénu` | `vénus` | 59 | review: merge |
| `etudiante` | `étudiant` | 675 | review: merge |
| `execution` | `exécution` | 445 | review: merge |
| `pathologiqu` | `pathologique` | 81 | review: merge |
| `energétique` | `énergétique` | 517 | review: merge |
| `code-barre` | `code-barres` | 204 | review: merge |
| `etanche` | `étanche` | 355 | review: merge |
| `mousselin` | `mousseline` | 981 | review: merge |
| `arrivé` | `arrivée` | 2,356 | review: merge |
| `ylang` | `ylang-ylang` | 374 | review: merge |
| `kal` | `kale` | 319 | review: merge |
| `elève` | `élève` | 368 | review: merge |
| `hors-norme` | `hors norme` | 288 | review: merge |
| `sixtie` | `sixties` | 84 | review: merge |
| `piedr` | `pied` | 343 | review: merge |
| `double-cliquez` | `double-cliquer` | 386 | review: merge |
| `néo-nazi` | `néonazi` | 133 | review: merge |
| `coline` | `colline` | 351 | review: merge |
| `samurai` | `samouraï` | 313 | review: merge |
| `quantitative` | `quantitatif` | 682 | review: merge |
| `sphere` | `sphère` | 297 | review: merge |
| `grossist` | `grossiste` | 361 | review: merge |
| `imâm` | `imam` | 228 | review: merge |
| `farnient` | `farniente` | 553 | review: merge |
| `couett` | `couette` | 36 | review: merge |
| `vergers` | `verger` | 342 | review: merge |
| `seventie` | `seventies` | 275 | review: merge |
| `centres-ville` | `centre-ville` | 350 | review: merge |
| `fait-maison` | `fait maison` | 264 | review: merge |
| `intgre` | `intègre` | 179 | review: merge |
| `écrémér` | `écrémé` | 218 | review: merge |
| `morill` | `morille` | 129 | review: merge |
| `univ` | `université` | 239 | review: merge |
| `mutualist` | `mutualiste` | 327 | review: merge |
| `pickup` | `pick-up` | 270 | review: merge |
| `unis` | `uni` | 213 | review: merge |
| `flatteux` | `flatteur` | 625 | review: merge |
| `precedent` | `précédent` | 289 | review: merge |
| `petit-ami` | `petit ami` | 132 | review: merge |
| `breaks` | `break` | 202 | review: merge |
| `elles-même` | `elles-mêmes` | 173 | review: merge |
| `actualites` | `actualité` | 169 | review: merge |
| `documentalist` | `documentaliste` | 137 | review: merge |
| `noeuds` | `nœud` | 141 | review: merge |
| `acquire` | `acquit` | 298 | review: merge |
| `constructibl` | `constructible` | 63 | review: merge |
| `bouillante` | `bouillant` | 177 | review: merge |
| `châssi` | `châssis` | 34 | review: merge |
| `ayant-droit` | `ayant droit` | 178 | review: merge |
| `elaboré` | `élaborer` | 189 | review: merge |
| `capital-action` | `capital-actions` | 69 | review: merge |
| `elections` | `élection` | 186 | review: merge |
| `hydro-alcoolique` | `hydroalcoolique` | 199 | review: merge |
| `masseux` | `masseur` | 269 | review: merge |
| `longs-métrage` | `long métrage` | 200 | review: merge |
| `païenn` | `païen` | 203 | review: merge |
| `adrénalin` | `adrénaline` | 44 | review: merge |
| `prévisionnell` | `prévisionnel` | 164 | review: merge |
| `oû` | `où` | 151 | review: merge |
| `contre-productive` | `contre-productif` | 151 | review: merge |
| `anti-reflet` | `antireflet` | 188 | review: merge |
| `mtallique` | `métallique` | 112 | review: merge |
| `morbid` | `morbide` | 169 | review: merge |
| `camomil` | `camomille` | 204 | review: merge |
| `co-produit` | `coproduit` | 157 | review: merge |
| `galante` | `galant` | 83 | review: merge |
| `technopôle` | `technopole` | 153 | review: merge |
| `anti-aérien` | `antiaérien` | 168 | review: merge |
| `ratatouil` | `ratatouille` | 79 | review: merge |
| `depeche` | `dépêche` | 175 | review: merge |
| `câline` | `câlin` | 136 | review: merge |
| `mrd` | `milliard` | 124 | review: merge |
| `poussett` | `poussette` | 278 | review: merge |
| `multi-site` | `multisite` | 63 | review: merge |
| `pixels` | `pixel` | 90 | review: merge |
| `telescope` | `télescope` | 127 | review: merge |
| `terminu` | `terminus` | 593 | review: merge |
| `usa` | `états-unis` | 13,454 | review: merge |
| `petit-déjeuner` | `petit déjeuner` | 8,287 | review: merge |
| `equipe` | `équipe` | 5,099 | review: merge |
| `préchauffez` | `préchauffer` | 56 | review: merge |
| `pilot` | `pilote` | 772 | review: merge |
| `crypto-monnaie` | `cryptomonnaie` | 1,553 | review: merge |
| `urin` | `urine` | 31 | review: merge |
| `copeal` | `copeau` | 282 | review: merge |
| `reference` | `référence` | 1,163 | review: merge |
| `reserve` | `réserve` | 1,029 | review: merge |
| `avr` | `avril` | 996 | review: merge |
| `personnalisab` | `personnalisable` | 619 | review: merge |
| `généralist` | `généraliste` | 1,828 | review: merge |
| `nouvelles` | `nouvelle` | 1,002 | review: merge |
| `nounour` | `nounours` | 603 | review: merge |
| `ren` | `renne` | 862 | review: merge |
| `coiffeux` | `coiffeur` | 243 | review: merge |
| `minimalist` | `minimaliste` | 597 | review: merge |
| `favorite` | `favori` | 550 | review: merge |
| `experts-comptable` | `expert-comptable` | 580 | review: merge |
| `clientele` | `clientèle` | 517 | review: merge |
| `e-mailing` | `emailing` | 591 | review: merge |
| `activites` | `activité` | 452 | review: merge |
| `hk` | `hong kong` | 524 | review: merge |
| `cakes` | `cake` | 581 | review: merge |
| `responsabilite` | `responsabilité` | 512 | review: merge |
| `normande` | `normand` | 661 | review: merge |
| `lambeal` | `lambeau` | 223 | review: merge |
| `analog` | `analogue` | 137 | review: merge |
| `cancérigè` | `cancérigène` | 396 | review: merge |
| `anti-terroriste` | `antiterroriste` | 22 | review: merge |
| `synthese` | `synthèse` | 443 | review: merge |
| `gourmandis` | `gourmandise` | 142 | review: merge |
| `deporte` | `déporter` | 350 | review: merge |
| `caracteristiques` | `caractéristique` | 400 | review: merge |
| `morts-vivant` | `mort-vivant` | 422 | review: merge |
| `succursal` | `succursale` | 529 | review: merge |
| `poteal` | `poteau` | 243 | review: merge |
| `postr` | `post` | 172 | review: merge |
| `ovnis` | `ovni` | 213 | review: merge |
| `equipes` | `équipe` | 218 | review: merge |
| `socio-culturel` | `socioculturel` | 270 | review: merge |
| `racail` | `racaille` | 188 | review: merge |
| `decret` | `décret` | 376 | review: merge |
| `jeux-vidéo` | `jeu vidéo` | 226 | review: merge |
| `bordelaise` | `bordelais` | 823 | review: merge |
| `complement` | `complément` | 341 | review: merge |
| `bienheureuse` | `bienheureux` | 218 | review: merge |
| `sensoriell` | `sensoriel` | 617 | review: merge |
| `okay` | `ok` | 341 | review: merge |
| `sté` | `société` | 277 | review: merge |
| `ayurvéda` | `ayurveda` | 282 | review: merge |
| `pû` | `pouvoir` | 260 | review: merge |
| `e-books` | `ebook` | 271 | review: merge |
| `cris` | `cri` | 301 | review: merge |
| `volumineus` | `volumineux` | 434 | review: merge |
| `cartes-cadeaux` | `carte-cadeau` | 250 | review: merge |
| `chirurgiens-dentiste` | `chirurgien-dentiste` | 193 | review: merge |
| `mi-longue` | `mi-long` | 213 | review: merge |
| `noêl` | `noël` | 215 | review: merge |
| `multi-joueur` | `multijoueur` | 204 | review: merge |
| `colibris` | `colibri` | 262 | review: merge |
| `sauteux` | `sauteuse` | 290 | review: merge |
| `lave-main` | `lave-mains` | 194 | review: merge |
| `extrieur` | `extérieur` | 166 | review: merge |
| `evenements` | `événement` | 185 | review: merge |
| `main-d’oeuvre` | `main-d'œuvre` | 226 | review: merge |
| `porte-document` | `porte-documents` | 143 | review: merge |
| `caddy` | `caddie` | 240 | review: merge |
| `chèques-cadeaux` | `chèque-cadeau` | 31 | review: merge |
| `micro-blogging` | `microblogging` | 122 | review: merge |
| `hold’em` | `hold'em` | 200 | review: merge |
| `chefs-d'oeuvre` | `chef-d'œuvre` | 211 | review: merge |
| `co-voiturage` | `covoiturage` | 226 | review: merge |
| `mi-longs` | `mi-long` | 240 | review: merge |
| `pondeux` | `pondeuse` | 152 | review: merge |
| `réduite` | `réduit` | 169 | review: merge |
| `simili-cuir` | `similicuir` | 190 | review: merge |
| `eponge` | `éponge` | 183 | review: merge |
| `cdrom` | `cd-rom` | 207 | review: merge |
| `anti-corrosion` | `anticorrosion` | 179 | review: merge |
| `contre-partie` | `contrepartie` | 158 | review: merge |
| `zest` | `zeste` | 378 | review: merge |
| `chitosan` | `chitosane` | 136 | review: merge |
| `approx` | `approximativement` | 166 | review: merge |
| `oeufs` | `œuf` | 24 | review: merge |
| `zig-zag` | `zigzag` | 164 | review: merge |
| `journees` | `journée` | 169 | review: merge |
| `non-exhaustive` | `non-exhaustif` | 63 | review: merge |
| `rock’n` | `rock'n'roll` | 167 | review: merge |
| `carabiner` | `carabiné` | 109 | review: merge |
| `incrusté` | `incruster` | 63 | review: merge |
| `lian` | `liane` | 217 | review: merge |
| `mailles` | `maille` | 62 | review: merge |
| `salarié-e-s` | `salarié` | 175 | review: merge |
| `tle` | `terminale` | 144 | review: merge |
| `audio-visuel` | `audiovisuel` | 137 | review: merge |
| `time-lapse` | `timelapse` | 138 | review: merge |
| `sultane` | `sultan` | 143 | review: merge |
| `en-cour` | `en-cours` | 89 | review: merge |
| `acquiesçar` | `acquiescer` | 104 | review: merge |
| `plufieur` | `plusieurs` | 85 | review: merge |
| `guet-apen` | `guet-apens` | 147 | review: merge |
| `actualités` | `actualité` | 4,699 | review: merge |
| `rdc` | `république démocratique du congo` | 5,374 | review: merge |
| `vosge` | `vosges` | 3,219 | review: merge |
| `etoile` | `étoile` | 778 | review: merge |
| `beta` | `bêta` | 2,333 | review: merge |
| `explicit` | `explicite` | 42 | review: merge |
| `jr` | `junior` | 2,078 | review: merge |
| `fig` | `figure` | 2,029 | review: merge |
| `plug-in` | `plugin` | 1,887 | review: merge |
| `saint valentin` | `saint-valentin` | 1,652 | review: merge |
| `beaux-art` | `beaux-arts` | 1,535 | review: merge |
| `followers` | `follower` | 744 | review: merge |
| `long-métrage` | `long métrage` | 1,484 | review: merge |
| `extrême-droite` | `extrême droite` | 1,289 | review: merge |
| `generation` | `génération` | 1,071 | review: merge |
| `theatre` | `théâtre` | 972 | review: merge |
| `tail` | `taille` | 3,249 | review: merge |
| `contre-indications` | `contre-indication` | 214 | review: merge |
| `ministere` | `ministère` | 839 | review: merge |
| `bbq` | `barbecue` | 973 | review: merge |
| `blogs` | `blog` | 140 | review: merge |
| `coteal` | `coteau` | 282 | review: merge |
| `cass` | `cassation` | 830 | review: merge |
| `lavand` | `lavande` | 354 | review: merge |
| `mezzanin` | `mezzanine` | 614 | review: merge |
| `edito` | `édito` | 363 | review: merge |
| `cod` | `code` | 1,172 | review: merge |
| `popcorn` | `pop-corn` | 509 | review: merge |
| `pré-commande` | `précommande` | 318 | review: merge |
| `éntretien` | `entretien` | 649 | review: merge |
| `mamy` | `mamie` | 402 | review: merge |
| `incas` | `inca` | 477 | review: merge |
| `émérit` | `émérite` | 1,512 | review: merge |
| `pochett` | `pochette` | 224 | review: merge |
| `addictive` | `addictif` | 43 | review: merge |
| `electroménager` | `électroménager` | 423 | review: merge |
| `matieres` | `matière` | 414 | review: merge |
| `offlin` | `offline` | 423 | review: merge |
| `sacrée` | `sacré` | 479 | review: merge |
| `anti-rides` | `antirides` | 103 | review: merge |
| `soit-disant` | `soi-disant` | 355 | review: merge |
| `competences` | `compétence` | 2,157 | review: merge |
| `belle-soeur` | `belle-sœur` | 306 | review: merge |
| `docks` | `dock` | 314 | review: merge |
| `lybie` | `libye` | 31 | review: merge |
| `cer` | `cerne` | 1,385 | review: merge |
| `ane` | `âne` | 322 | review: merge |
| `liege` | `liège` | 309 | review: merge |
| `lyric` | `lyrics` | 264 | review: merge |
| `xenon` | `xénon` | 318 | review: merge |
| `démontabl` | `démontable` | 45 | review: merge |
| `electriques` | `électrique` | 276 | review: merge |
| `cà` | `ça` | 391 | review: merge |
| `gauloi` | `gaulois` | 44 | review: merge |
| `pays-de-la-loire` | `pays de la loire` | 237 | review: merge |
| `license` | `licence` | 568 | review: merge |
| `tourtereal` | `tourtereau` | 161 | review: merge |
| `curist` | `curiste` | 128 | review: merge |
| `alena` | `aléna` | 242 | review: merge |
| `crap` | `craps` | 249 | review: merge |
| `machines-outil` | `machine-outil` | 278 | review: merge |
| `néo-classique` | `néoclassique` | 208 | review: merge |
| `gitane` | `gitan` | 219 | review: merge |
| `ouvron` | `ouvrir` | 136 | review: merge |
| `electroniques` | `électronique` | 254 | review: merge |
| `resine` | `résine` | 237 | review: merge |
| `feutrin` | `feutrine` | 40 | review: merge |
| `glue` | `glu` | 114 | review: merge |
| `evoque` | `évoquer` | 224 | review: merge |
| `hypothécaires` | `hypothécaire` | 199 | review: merge |
| `extra-conjugal` | `extraconjugal` | 172 | review: merge |
| `cozy` | `cosy` | 204 | review: merge |
| `deception` | `déception` | 220 | review: merge |
| `laveux` | `laveuse` | 474 | review: merge |
| `anti-bruit` | `antibruit` | 221 | review: merge |
| `sociabl` | `sociable` | 45 | review: merge |
| `modeles` | `modèle` | 178 | review: merge |
| `c-à-d` | `c'est-à-dire` | 136 | review: merge |
| `socio-professionnel` | `socioprofessionnel` | 219 | review: merge |
| `néo-libéral` | `néolibéral` | 242 | review: merge |
| `codes-barre` | `code-barres` | 217 | review: merge |
| `representation` | `représentation` | 179 | review: merge |
| `specialite` | `spécialité` | 148 | review: merge |
| `interpretation` | `interprétation` | 204 | review: merge |
| `represent` | `représenter` | 224 | review: merge |
| `anti-oxydante` | `antioxydant` | 93 | review: merge |
| `cyber-attaque` | `cyberattaque` | 122 | review: merge |
| `nato` | `otan` | 168 | review: merge |
| `savoirs-faire` | `savoir-faire` | 158 | review: merge |
| `co-producteur` | `coproducteur` | 135 | review: merge |
| `châtelaine` | `châtelain` | 134 | review: merge |
| `financieres` | `financier` | 132 | review: merge |
| `martingal` | `martingale` | 291 | review: merge |
| `éco-système` | `écosystème` | 117 | review: merge |
| `radeal` | `radeau` | 45 | review: merge |
| `phytothérapi` | `phytothérapie` | 126 | review: merge |
| `timbres-poste` | `timbre-poste` | 117 | review: merge |
| `tiers-lieux` | `tiers-lieu` | 171 | review: merge |
| `anti-raciste` | `antiraciste` | 62 | review: merge |
| `piece` | `pièce` | 4,991 | review: merge |
| `tres` | `très` | 3,169 | review: merge |
| `watts` | `watt` | 1,452 | review: merge |
| `produits` | `produit` | 2,571 | review: merge |
| `medium` | `médium` | 2,064 | review: merge |
| `different` | `différent` | 2,501 | review: merge |
| `mt` | `mont` | 1,756 | review: merge |
| `co-fondateur` | `cofondateur` | 1,607 | review: merge |
| `en-dessous` | `en dessous` | 1,559 | review: merge |
| `israel` | `israël` | 1,529 | review: merge |
| `present` | `présent` | 1,271 | review: merge |
| `nov` | `novembre` | 1,478 | review: merge |
| `cabin` | `cabine` | 133 | review: merge |
| `extreme` | `extrême` | 1,264 | review: merge |
| `agro-alimentaire` | `agroalimentaire` | 1,008 | review: merge |
| `ny` | `new york` | 1,178 | review: merge |
| `allo` | `allô` | 1,081 | review: merge |
| `dre` | `docteur` | 1,166 | review: merge |
| `vitral` | `vitrail` | 1,125 | review: merge |
| `eclipse` | `éclipse` | 987 | review: merge |
| `traffic` | `trafic` | 287 | review: merge |
| `extra-terrestre` | `extraterrestre` | 414 | review: merge |
| `toxic` | `toxique` | 129 | review: merge |
| `exclusive` | `exclusif` | 2,118 | review: merge |
| `cafe` | `café` | 837 | review: merge |
| `grumeal` | `grumeau` | 504 | review: merge |
| `rapporteure` | `rapporteur` | 753 | review: merge |
| `stylér` | `stylé` | 537 | review: merge |
| `compte-tenu` | `compte tenu de` | 580 | review: merge |
| `cellulit` | `cellulite` | 2,548 | review: merge |
| `immond` | `immonde` | 655 | review: merge |
| `parce-que` | `parce que` | 562 | review: merge |
| `scandinaf` | `scandinave` | 680 | review: merge |
| `mini-bar` | `minibar` | 444 | review: merge |
| `desdit` | `dudit` | 910 | review: merge |
| `chip` | `chips` | 1,587 | review: merge |
| `limpuissance` | `impuissance` | 562 | review: merge |
| `elus` | `élu` | 385 | review: merge |
| `pieces` | `pièce` | 374 | review: merge |
| `bande-dessinée` | `bande dessinée` | 483 | review: merge |
| `laye` | `saint-germain-en-laye` | 297 | review: merge |
| `su` | `savoir` | 1,484 | review: merge |
| `loups-garous` | `loup-garou` | 320 | review: merge |
| `moquett` | `moquette` | 394 | review: merge |
| `regles` | `règle` | 338 | review: merge |
| `lentil` | `lentille` | 1,271 | review: merge |
| `bluray` | `blu-ray` | 392 | review: merge |
| `vectoriell` | `vectoriel` | 306 | review: merge |
| `tout-à-fait` | `tout à fait` | 331 | review: merge |
| `dvds` | `dvd` | 306 | review: merge |
| `gaillarde` | `gaillard` | 291 | review: merge |
| `anti-bactérien` | `antibactérien` | 242 | review: merge |
| `maison-mère` | `maison mère` | 281 | review: merge |
| `intimist` | `intimiste` | 277 | review: merge |
| `en-dehors` | `en dehors` | 172 | review: merge |
| `etancheite` | `étanchéité` | 192 | review: merge |
| `différentiell` | `différentiel` | 247 | review: merge |
| `migrain` | `migraine` | 424 | review: merge |
| `ltée` | `limité` | 270 | review: merge |
| `etagere` | `étagère` | 246 | review: merge |
| `aubergin` | `aubergine` | 580 | review: merge |
| `p-dg` | `pdg` | 242 | review: merge |
| `strips` | `strip` | 225 | review: merge |
| `blindée` | `blindé` | 184 | review: merge |
| `hi-tech` | `high-tech` | 224 | review: merge |
| `co-directeur` | `codirecteur` | 196 | review: merge |
| `co-production` | `coproduction` | 187 | review: merge |
| `discrete` | `discret` | 248 | review: merge |
| `apparaitr` | `apparaître` | 187 | review: merge |
| `immuabl` | `immuable` | 163 | review: merge |
| `aikido` | `aïkido` | 184 | review: merge |
| `flash-back` | `flashback` | 163 | review: merge |
| `lazuli` | `lapis-lazuli` | 238 | review: merge |
| `sécheux` | `sécheuse` | 119 | review: merge |
| `eleves` | `élève` | 219 | review: merge |
| `insect` | `insecte` | 73 | review: merge |
| `posséd` | `posséder` | 132 | review: merge |
| `jusquici` | `jusque` | 167 | review: merge |
| `colorimétriqu` | `colorimétrique` | 175 | review: merge |
| `vice-championne` | `vice-champion` | 124 | review: merge |
| `anti-pollution` | `antipollution` | 137 | review: merge |
| `bestseller` | `best-seller` | 179 | review: merge |
| `persienn` | `persienne` | 28 | review: merge |
| `saynèt` | `saynète` | 76 | review: merge |
| `enchain` | `enchaîner` | 67 | review: merge |
| `pivoin` | `pivoine` | 222 | review: merge |
| `filiere` | `filière` | 187 | review: merge |
| `multi-plateforme` | `multiplateforme` | 133 | review: merge |
| `new-yorkaise` | `new-yorkais` | 156 | review: merge |
| `lisbon` | `lisbonne` | 193 | review: merge |
| `bordereal` | `bordereau` | 212 | review: merge |
| `elue` | `élu` | 165 | review: merge |
| `titres-restaurant` | `titre-restaurant` | 143 | review: merge |
| `morts` | `mort` | 196 | review: merge |
| `incult` | `inculte` | 209 | review: merge |
| `pré-sélection` | `présélection` | 166 | review: merge |
| `au-revoir` | `au revoir` | 139 | review: merge |
| `chèques-vacance` | `chèque-vacances` | 117 | review: merge |
| `entre-autre` | `entre autres` | 129 | review: merge |
| `procedures` | `procédure` | 145 | review: merge |
| `trottinett` | `trottinette` | 418 | review: merge |
| `électoralist` | `électoraliste` | 144 | review: merge |
| `co-équipier` | `coéquipier` | 124 | review: merge |
| `bui` | `buis` | 216 | review: merge |
| `jeu-vidéo` | `jeu vidéo` | 141 | review: merge |
| `léglise` | `église` | 101 | review: merge |
| `poissonnière` | `poissonnier` | 101 | review: merge |
| `anxiogèn` | `anxiogène` | 68 | review: merge |
| `l` | `le` | 125,291 | review: merge |
| `st` | `saint` | 14,557 | review: merge |
| `experience` | `expérience` | 2,521 | review: merge |
| `deco` | `déco` | 3,287 | review: merge |
| `epargne` | `épargne` | 2,132 | review: merge |
| `couv` | `couverture` | 2,088 | review: merge |
| `education` | `éducation` | 2,137 | review: merge |
| `oct` | `octobre` | 1,986 | review: merge |
| `alternatives` | `alternative` | 1,190 | review: merge |
| `qd` | `quand` | 1,014 | review: merge |
| `déc` | `décembre` | 1,352 | review: merge |
| `fourneal` | `fourneau` | 110 | review: merge |
| `reception` | `réception` | 851 | review: merge |
| `generale` | `général` | 747 | review: merge |
| `occult` | `occulte` | 891 | review: merge |
| `gens-là` | `gens` | 35 | review: merge |
| `urls` | `url` | 669 | review: merge |
| `jeu-concour` | `jeu-concours` | 278 | review: merge |
| `enseignants-chercheur` | `enseignant-chercheur` | 677 | review: merge |
| `mini-jeux` | `mini-jeu` | 619 | review: merge |
| `mercede` | `mercedes` | 292 | review: merge |
| `chapiteal` | `chapiteau` | 586 | review: merge |
| `correze` | `corrèze` | 408 | review: merge |
| `makeup` | `make-up` | 545 | review: merge |
| `cuilleré` | `cuillerée` | 58 | review: merge |
| `pectorau` | `pectoral` | 126 | review: merge |
| `realisation` | `réalisation` | 466 | review: merge |
| `financiere` | `financier` | 339 | review: merge |
| `idoin` | `idoine` | 506 | review: merge |
| `elixir` | `élixir` | 430 | review: merge |
| `orleans` | `orléans` | 606 | review: merge |
| `remboursabl` | `remboursable` | 27 | review: merge |
| `rock’n’roll` | `rock'n'roll` | 388 | review: merge |
| `francs-maçon` | `franc-maçon` | 359 | review: merge |
| `put` | `pute` | 722 | review: merge |
| `preference` | `préférence` | 341 | review: merge |
| `années-lumière` | `année-lumière` | 378 | review: merge |
| `beaux-parent` | `beaux-parents` | 350 | review: merge |
| `sirene` | `sirène` | 313 | review: merge |
| `anti-dérapant` | `antidérapant` | 438 | review: merge |
| `émal` | `émail` | 355 | review: merge |
| `equipee` | `équiper` | 263 | review: merge |
| `propoli` | `propolis` | 468 | review: merge |
| `antagonist` | `antagoniste` | 194 | review: merge |
| `lingett` | `lingette` | 177 | review: merge |
| `prefecture` | `préfecture` | 255 | review: merge |
| `eye-liner` | `eyeliner` | 297 | review: merge |
| `aoû` | `août` | 227 | review: merge |
| `électrovan` | `électrovanne` | 231 | review: merge |
| `table-ronde` | `table ronde` | 286 | review: merge |
| `mi-parcour` | `mi-parcours` | 99 | review: merge |
| `show-room` | `showroom` | 185 | review: merge |
| `plates-bande` | `plate-bande` | 218 | review: merge |
| `dinosaur` | `dinosaure` | 140 | review: merge |
| `porte-feuille` | `portefeuille` | 164 | review: merge |
| `paramétrabl` | `paramétrable` | 126 | review: merge |
| `cow-boys` | `cow-boy` | 250 | review: merge |
| `médico-sociale` | `médico-social` | 109 | review: merge |
| `khalife` | `calife` | 219 | review: merge |
| `extra-scolaire` | `extrascolaire` | 201 | review: merge |
| `epée` | `épée` | 109 | review: merge |
| `porte-jarretelle` | `porte-jarretelles` | 52 | review: merge |
| `checklist` | `check-list` | 240 | review: merge |
| `matriel` | `matériel` | 210 | review: merge |
| `ultra-légère` | `ultra-léger` | 172 | review: merge |
| `cerceal` | `cerceau` | 160 | review: merge |
| `multi-fonction` | `multifonction` | 201 | review: merge |
| `alp` | `alpe` | 161 | review: merge |
| `belles-lettre` | `belles-lettres` | 156 | review: merge |
| `pint` | `pinte` | 324 | review: merge |
| `ageratum` | `agératum` | 112 | review: merge |
| `néo-conservateur` | `néoconservateur` | 153 | review: merge |
| `commissaires-priseur` | `commissaire-priseur` | 180 | review: merge |
| `pré-enregistré` | `préenregistré` | 134 | review: merge |
| `supportabl` | `supportable` | 121 | review: merge |
| `libert` | `liberté` | 146 | review: merge |
| `crypto-monnaies` | `cryptomonnaie` | 683 | review: merge |
| `batiments` | `bâtiment` | 125 | review: merge |
| `demi-soeur` | `demi-sœur` | 131 | review: merge |
| `frigorigèn` | `frigorigène` | 100 | review: merge |
| `yo-yo` | `yoyo` | 165 | review: merge |
| `collie` | `colley` | 200 | review: merge |
| `éntreprises` | `entreprise` | 66 | review: merge |
| `by-pass` | `bypass` | 157 | review: merge |
| `pom-pom` | `pompom` | 128 | review: merge |
| `antirouil` | `antirouille` | 181 | review: merge |
| `anti-ride` | `antirides` | 75 | review: merge |
| `deliberation` | `délibération` | 136 | review: merge |
| `hauts-de-sein` | `hauts-de-seine` | 126 | review: merge |
| `acceleration` | `accélération` | 109 | review: merge |
| `en-haut` | `en haut` | 136 | review: merge |
| `non-seulement` | `non seulement` | 173 | review: merge |
| `comfortable` | `confortable` | 123 | review: merge |
| `orthophonist` | `orthophoniste` | 283 | review: merge |
| `sous-terrain` | `souterrain` | 119 | review: merge |
| `aidants` | `aidant` | 64 | review: merge |
| `chacun-e` | `chacun` | 135 | review: merge |
| `main-d` | `main-d'œuvre` | 126 | review: merge |
| `maquettes` | `maquette` | 70 | review: merge |
| `mouai` | `mouais` | 107 | review: merge |
| `violin` | `violine` | 60 | review: merge |
| `fourné` | `fournée` | 76 | review: merge |
| `métallos` | `métallo` | 137 | review: merge |
| `merciii` | `merci` | 128 | review: merge |
| `non-recour` | `non-recours` | 123 | review: merge |
| `cocasx` | `cocasse` | 87 | review: merge |
| `post-natal` | `postnatal` | 113 | review: merge |
| `thailand` | `thaïlande` | 133 | review: merge |
| `supplementaires` | `supplémentaire` | 125 | review: merge |
| `dessin-animé` | `dessin animé` | 108 | review: merge |
| `vingt-et-unième` | `vingt et unième` | 102 | review: merge |
| `géo-localisation` | `géolocalisation` | 98 | review: merge |
| `tourangelle` | `tourangeau` | 101 | review: merge |
| `antennes-relais` | `antenne-relais` | 117 | review: merge |
| `ouiiii` | `oui` | 107 | review: merge |
| `tarifaires` | `tarifaire` | 133 | review: merge |
| `congres` | `congrès` | 192 | review: merge |
| `fetes` | `fête` | 132 | review: merge |
| `grenobloise` | `grenoblois` | 93 | review: merge |
| `mercii` | `merci` | 109 | review: merge |
| `preavis` | `préavis` | 126 | review: merge |
| `dividend` | `dividende` | 257 | review: merge |
| `stations-service` | `station-service` | 127 | review: merge |
| `etoffe` | `étoffe` | 91 | review: merge |
| `long-courriers` | `long-courrier` | 108 | review: merge |
| `pré-vent` | `prévente` | 80 | review: merge |
| `terre-à-terre` | `terre à terre` | 119 | review: merge |
| `bxl` | `bruxelles` | 114 | review: merge |
| `pitta` | `pita` | 102 | review: merge |
| `sunnah` | `sunna` | 91 | review: merge |
| `tirail` | `tirailler` | 131 | review: merge |
| `inter-entreprises` | `interentreprises` | 49 | review: merge |
| `posologi` | `posologie` | 23 | review: merge |
| `pâtisseri` | `pâtisserie` | 242 | review: merge |
| `saxopho` | `saxophone` | 81 | review: merge |
| `souverainist` | `souverainiste` | 104 | review: merge |
| `ayurvédiqu` | `ayurvédique` | 79 | review: merge |
| `entre-aide` | `entraide` | 113 | review: merge |
| `gde` | `grand` | 109 | review: merge |
| `juke-box` | `jukebox` | 104 | review: merge |
| `tréteal` | `tréteau` | 49 | review: merge |
| `anti-démarrage` | `antidémarrage` | 83 | review: merge |
| `céphalé` | `céphalée` | 33 | review: merge |
| `décour` | `décours` | 90 | review: merge |
| `inter-universitaire` | `interuniversitaire` | 90 | review: merge |
| `obès` | `obèse` | 64 | review: merge |
| `americaine` | `américain` | 215 | review: merge |
| `consommabl` | `consommable` | 68 | review: merge |
| `côte-d'ivoire` | `côte d'ivoire` | 108 | review: merge |
| `néo-libéralisme` | `néolibéralisme` | 112 | review: merge |
| `assurances-vie` | `assurance-vie` | 103 | review: merge |
| `contre-plaqué` | `contreplaqué` | 110 | review: merge |
| `employés` | `employé` | 97 | review: merge |
| `grosso-modo` | `grosso modo` | 107 | review: merge |
| `inapt` | `inapte` | 69 | review: merge |
| `pumas` | `puma` | 76 | review: merge |
| `rectilign` | `rectiligne` | 155 | review: merge |
| `tartelettes` | `tartelette` | 78 | review: merge |
| `canadienne-français` | `canadien-français` | 86 | review: merge |
| `departementales` | `départemental` | 77 | review: merge |
| `méconnaîtr` | `méconnaître` | 19 | review: merge |
| `anti-allergique` | `antiallergique` | 84 | review: merge |
| `chaudass` | `chaudasse` | 194 | review: merge |
| `co-propriétaire` | `copropriétaire` | 94 | review: merge |
| `disparaitr` | `disparaître` | 102 | review: merge |
| `inter-entrepris` | `inter-entreprise` | 226 | review: merge |
| `sucrées` | `sucré` | 106 | review: merge |
| `ebene` | `ébène` | 86 | review: merge |
| `cheese-cake` | `cheesecake` | 84 | review: merge |
| `in-situ` | `in situ` | 98 | review: merge |
| `lourdingu` | `lourdingue` | 22 | review: merge |
| `clé-en-main` | `clé en main` | 101 | review: merge |
| `freres` | `frère` | 98 | review: merge |
| `stalactit` | `stalactite` | 119 | review: merge |
| `altermondialist` | `altermondialiste` | 80 | review: merge |
| `cashmere` | `cachemire` | 79 | review: merge |
| `matérialist` | `matérialiste` | 93 | review: merge |
| `angelus` | `angélus` | 119 | review: merge |
| `cache-coeur` | `cache-cœur` | 127 | review: merge |
| `coquett` | `coquet` | 105 | review: merge |
| `peuvent-être` | `peut-être` | 126 | review: merge |
| `issy-les-moulineau` | `issy-les-moulineaux` | 61 | review: merge |
| `moules` | `moule` | 239 | review: merge |
| `hamaméli` | `hamamélis` | 140 | review: merge |
| `nordist` | `nordiste` | 109 | review: merge |
| `intra-entrepris` | `intra-entreprise` | 110 | review: merge |
| `milk-shake` | `milkshake` | 139 | review: merge |
| `pré-production` | `préproduction` | 122 | review: merge |
| `états-uni` | `états-unis` | 31 | review: merge |
| `brownies` | `brownie` | 49 | review: merge |
| `dj’s` | `dj` | 110 | review: merge |
| `equations` | `équation` | 106 | review: merge |
| `angevine` | `angevin` | 98 | review: merge |
| `brrr` | `brr` | 110 | review: merge |
| `fèce` | `fèces` | 109 | review: merge |
| `trompe-l'oeil` | `trompe-l'œil` | 109 | review: merge |
| `dragees` | `dragée` | 91 | review: merge |
| `hermite` | `ermite` | 130 | review: merge |
| `murail` | `muraille` | 171 | review: merge |
| `garde-à-vue` | `garde à vue` | 122 | review: merge |
| `lhôtel` | `hôtel` | 82 | review: merge |
| `salle-de-bain` | `salle de bains` | 70 | review: merge |
| `auto-construction` | `autoconstruction` | 110 | review: merge |
| `larrivée` | `arrivée` | 92 | review: merge |
| `r'n'b` | `rnb` | 110 | review: merge |
| `fou-rire` | `fou rire` | 107 | review: merge |
| `mediterranee` | `méditerranée` | 112 | review: merge |
| `off-shore` | `offshore` | 69 | review: merge |
| `problemes` | `problème` | 108 | review: merge |
| `quanta` | `quantum` | 116 | review: merge |
| `brodeux` | `brodeur` | 139 | review: merge |
| `plastifiez` | `plastifier` | 77 | review: merge |
| `v'là` | `voilà` | 134 | review: merge |
| `allumeux` | `allumeuse` | 21 | review: merge |
| `noisett` | `noisette` | 512 | review: merge |
| `çi` | `ci` | 117 | review: merge |
| `invariabl` | `invariable` | 111 | review: merge |
| `parametrage` | `paramétrage` | 101 | review: merge |
| `poste-frontière` | `poste frontière` | 99 | review: merge |
| `tensio-actif` | `tensioactif` | 112 | review: merge |
| `fablabs` | `fablab` | 63 | review: merge |
| `titres-service` | `titre-service` | 83 | review: merge |
| `anti-dopage` | `antidopage` | 108 | review: merge |
| `camping-caristes` | `camping-cariste` | 86 | review: merge |
| `individualist` | `individualiste` | 90 | review: merge |
| `pylô` | `pylône` | 109 | review: merge |
| `verriere` | `verrière` | 86 | review: merge |
| `adrenaline` | `adrénaline` | 104 | review: merge |
| `méloman` | `mélomane` | 75 | review: merge |
| `oripeal` | `oripeau` | 44 | review: merge |
| `accords-cadre` | `accord-cadre` | 92 | review: merge |
| `oeillets` | `œillet` | 40 | review: merge |
| `cabré` | `cabrer` | 128 | review: merge |
| `offreà` | `offre` | 111 | review: merge |
| `inclassabl` | `inclassable` | 86 | review: merge |
| `livrabl` | `livrable` | 160 | review: merge |
| `peplum` | `péplum` | 95 | review: merge |
| `vis-i` | `vis-à-vis` | 125 | review: merge |
| `brestoi` | `brestois` | 52 | review: merge |
| `demie-heure` | `demi-heure` | 92 | review: merge |
| `carrieres` | `carrière` | 137 | review: merge |
| `artistes-interprète` | `artiste-interprète` | 97 | review: merge |
| `bidouill` | `bidouille` | 70 | review: merge |
| `netiquette` | `nétiquette` | 81 | review: merge |
| `evaluations` | `évaluation` | 325 | review: merge |
| `luxembourgeoise` | `luxembourgeois` | 92 | review: merge |
| `nombr` | `nombre` | 95 | review: merge |
| `ormeal` | `ormeau` | 131 | review: merge |
| `ami-e-s` | `ami` | 131 | review: merge |
| `complementaires` | `complémentaire` | 125 | review: merge |
| `societes` | `société` | 113 | review: merge |
| `mise-à-jour` | `mise à jour` | 133 | review: merge |
| `re-découvrir` | `redécouvrir` | 134 | review: merge |
| `co-pilote` | `copilote` | 113 | review: merge |
| `dept` | `département` | 108 | review: merge |
| `efpèce` | `espèce` | 82 | review: merge |
| `fourrier` | `fourrière` | 269 | review: merge |
| `écheveal` | `écheveau` | 60 | review: merge |
| `super-aliment` | `superaliment` | 136 | review: merge |
| `court-terme` | `court terme` | 125 | review: merge |
| `uqàm` | `uqam` | 113 | review: merge |
| `ad-hoc` | `ad hoc` | 134 | review: merge |
| `anti-infectieuse` | `anti-infectieux` | 30 | review: merge |
| `gardes-frontière` | `garde-frontière` | 126 | review: merge |
| `psychothérapeut` | `psychothérapeute` | 150 | review: merge |
| `bi-turbo` | `biturbo` | 90 | review: merge |
| `exqui` | `exquis` | 93 | review: merge |
| `polypes` | `polype` | 57 | review: merge |
| `auto-formation` | `autoformation` | 105 | review: merge |
| `hertzienn` | `hertzien` | 144 | review: merge |
| `rez-de` | `rez-de-chaussée` | 110 | review: merge |
| `intemporell` | `intemporel` | 411 | review: merge |
| `pic-nic` | `pique-nique` | 109 | review: merge |
| `pré-command` | `précommande` | 242 | review: merge |
| `électro-ménager` | `électroménager` | 106 | review: merge |
| `appuis-tête` | `appuie-tête` | 111 | review: merge |
| `chefs-d’oeuvre` | `chef-d'œuvre` | 111 | review: merge |
| `eliminé` | `éliminer` | 85 | review: merge |
| `modernist` | `moderniste` | 124 | review: merge |
| `méteo` | `météo` | 127 | review: merge |
| `sous-titrés` | `sous-titrer` | 115 | review: merge |
| `story-board` | `storyboard` | 100 | review: merge |
| `coronarienn` | `coronarien` | 85 | review: merge |
| `anti-inflammatoires` | `anti-inflammatoire` | 150 | review: merge |
| `caratéristique` | `caractéristique` | 107 | review: merge |
| `diaphan` | `diaphane` | 169 | review: merge |
| `millisecond` | `milliseconde` | 97 | review: merge |
| `back-up` | `backup` | 98 | review: merge |
| `hightech` | `high-tech` | 108 | review: merge |
| `pyrénéenne` | `pyrénéen` | 91 | review: merge |
| `agro-écologique` | `agroécologique` | 108 | review: merge |
| `arabo-musulmane` | `arabo-musulman` | 36 | review: merge |
| `autistiqu` | `autistique` | 106 | review: merge |
| `complaisr` | `complaisant` | 171 | review: merge |
| `gémeal` | `gémeaux` | 82 | review: merge |
| `auto-diagnostic` | `autodiagnostic` | 104 | review: merge |
| `chauffe-eaux` | `chauffe-eau` | 88 | review: merge |
| `diurn` | `diurne` | 56 | review: merge |
| `gvt` | `gouvernement` | 95 | review: merge |
| `décochez` | `décocher` | 55 | review: merge |
| `hyper-centre` | `hypercentre` | 94 | review: merge |
| `aprés-midi` | `après-midi` | 97 | review: merge |
| `gita` | `gitan` | 77 | review: merge |
| `hautes-pyrenees` | `hautes-pyrénées` | 70 | review: merge |
| `psychosocia` | `psychosocial` | 35 | review: merge |
| `beaux-frère` | `beau-frère` | 97 | review: merge |
| `cupid` | `cupide` | 169 | review: merge |
| `déhoussabl` | `déhoussable` | 111 | review: merge |
| `multi-support` | `multisupport` | 116 | review: merge |
| `ludic` | `ludique` | 72 | review: merge |
| `arene` | `arène` | 94 | review: merge |
| `perdue` | `perdu` | 214 | review: merge |
| `pré-inscrire` | `préinscrire` | 90 | review: merge |
| `cdlt` | `cordialement` | 82 | review: merge |
| `polaroïd` | `polaroid` | 159 | review: merge |
| `aguicheux` | `aguicheur` | 113 | review: merge |
| `anti-brouillard` | `antibrouillard` | 119 | review: merge |
| `jy` | `y` | 152 | review: merge |
| `fastidieus` | `fastidieux` | 127 | review: merge |
| `est-à-dire` | `c'est-à-dire` | 130 | review: merge |
| `cross-over` | `crossover` | 123 | review: merge |
| `narbon` | `narbonne` | 273 | review: merge |
| `rez-de-chaussé` | `rez-de-chaussée` | 81 | review: merge |
| `fédéralist` | `fédéraliste` | 187 | review: merge |
| `interval` | `intervalle` | 111 | review: merge |
| `parapent` | `parapente` | 877 | review: merge |
| `auto-proclamé` | `autoproclamé` | 135 | review: merge |
| `connur` | `connaître` | 97 | review: merge |
| `ebauche` | `ébauche` | 98 | review: merge |
| `turn-over` | `turnover` | 131 | review: merge |
| `ballerin` | `ballerine` | 147 | review: merge |
| `differents` | `différent` | 110 | review: merge |
| `pieds-noir` | `pied-noir` | 123 | review: merge |
| `cooperative` | `coopérative` | 107 | review: merge |
| `parion` | `parier` | 193 | review: merge |
| `porte-manteaux` | `porte-manteau` | 117 | review: merge |
| `socioprofessionnell` | `socioprofessionnel` | 107 | review: merge |
| `categories` | `catégorie` | 180 | review: merge |
| `hors-pair` | `hors pair` | 130 | review: merge |
| `think-tank` | `think tank` | 137 | review: merge |
| `inter-régional` | `interrégional` | 142 | review: merge |
| `palatine` | `palatin` | 101 | review: merge |
| `quatre-quart` | `quatre-quarts` | 75 | review: merge |
| `taiji` | `tai-chi` | 115 | review: merge |
| `avant-vent` | `avant-vente` | 184 | review: merge |
| `chauffagist` | `chauffagiste` | 107 | review: merge |
| `double-cliquant` | `double-cliquer` | 121 | review: merge |
| `tressé` | `tresser` | 222 | review: merge |
| `vidéo-ludique` | `vidéoludique` | 103 | review: merge |
| `étudiant-e-s` | `étudiant` | 252 | review: merge |
| `au-dela` | `au-delà` | 110 | review: merge |
| `extra-ordinaire` | `extraordinaire` | 110 | review: merge |
| `friabl` | `friable` | 91 | review: merge |
| `pour-cent` | `pour cent` | 107 | review: merge |
| `chasseurs-cueilleur` | `chasseur-cueilleur` | 76 | review: merge |
| `crocu` | `crocus` | 27 | review: merge |
| `mitoyenn` | `mitoyen` | 42 | review: merge |
| `emergent` | `émergent` | 126 | review: merge |
| `couen` | `couenne` | 125 | review: merge |
| `haj` | `hadj` | 100 | review: merge |
| `mini-guides` | `mini-guide` | 93 | review: merge |
| `egalite` | `égalité` | 243 | review: merge |
| `papillot` | `papillote` | 95 | review: merge |
| `vidéo-projecteur` | `vidéoprojecteur` | 100 | review: merge |
| `caveal` | `caveau` | 49 | review: merge |
| `saint-dié-des-vosge` | `saint-dié-des-vosges` | 142 | review: merge |
| `élu-e-s` | `élu` | 128 | review: merge |
| `bla-bla` | `blabla` | 108 | review: merge |
| `condamnabl` | `condamnable` | 66 | review: merge |
| `fâcheus` | `fâcheux` | 75 | review: merge |
| `ouiii` | `oui` | 97 | review: merge |
| `siii` | `si` | 88 | review: merge |
| `asnieres` | `asnières` | 95 | review: merge |
| `château-fort` | `château fort` | 104 | review: merge |
| `microbienn` | `microbien` | 55 | review: merge |
| `péri-urbain` | `périurbain` | 166 | review: merge |
| `volontarist` | `volontariste` | 97 | review: merge |
| `étoient` | `être` | 112 | review: merge |
| `contre-temps` | `contretemps` | 106 | review: merge |
| `domotiqu` | `domotique` | 300 | review: merge |
| `démaquillante` | `démaquillant` | 118 | review: merge |
| `roulet` | `roulette` | 56 | review: merge |
| `val-d'ois` | `val-d'oise` | 42 | review: merge |
| `addictions` | `addiction` | 176 | review: merge |
| `indés` | `indé` | 92 | review: merge |
| `tzigan` | `tzigane` | 179 | review: merge |
| `copiez-collez` | `copier-coller` | 218 | review: merge |
| `merino` | `mérinos` | 116 | review: merge |
| `micro-circulation` | `microcirculation` | 100 | review: merge |
| `pelot` | `pelote` | 46 | review: merge |
| `taichi` | `tai-chi` | 75 | review: merge |
| `villeurban` | `villeurbanne` | 45 | review: merge |
| `bouc-émissaire` | `bouc émissaire` | 93 | review: merge |
| `conformist` | `conformiste` | 79 | review: merge |
| `myosoti` | `myosotis` | 80 | review: merge |
| `proprietes` | `propriété` | 84 | review: merge |
| `démaquil` | `démaquiller` | 138 | review: merge |
| `exogèn` | `exogène` | 139 | review: merge |
| `florentine` | `florentin` | 99 | review: merge |
| `mamelouks` | `mamelouk` | 83 | review: merge |
| `meublee` | `meublé` | 79 | review: merge |
| `personnes-ressource` | `personne-ressource` | 95 | review: merge |
| `prefer` | `préférer` | 40 | review: merge |
| `argentée` | `argenté` | 136 | review: merge |
| `tamil` | `tamoul` | 126 | review: merge |
| `alter-ego` | `alter ego` | 91 | review: merge |
| `anti-chrétien` | `antichrétien` | 63 | review: merge |
| `chaussee` | `chaussée` | 75 | review: merge |
| `citadi` | `citadin` | 178 | review: merge |
| `co-construit` | `co-construire` | 84 | review: merge |
| `contre-bas` | `contrebas` | 96 | review: merge |
| `benchmarks` | `benchmark` | 87 | review: merge |
| `friandis` | `friandise` | 68 | review: merge |
| `masseurs-kinésithérapeute` | `masseur-kinésithérapeute` | 77 | review: merge |
| `reclux` | `reclus` | 44 | review: merge |
| `acadienn` | `acadien` | 96 | review: merge |
| `aphp` | `ap-hp` | 80 | review: merge |
| `ceci-dit` | `ceci dit` | 86 | review: merge |
| `fétichist` | `fétichiste` | 94 | review: merge |
| `napolitaine` | `napolitain` | 57 | review: merge |
| `rhinit` | `rhinite` | 84 | review: merge |
| `succes` | `succès` | 81 | review: merge |
| `coree` | `corée` | 87 | review: merge |
| `livres-jeux` | `livre-jeu` | 123 | review: merge |
| `prestataires` | `prestataire` | 97 | review: merge |
| `visionneux` | `visionneuse` | 162 | review: merge |
| `yorkaise` | `new-yorkais` | 55 | review: merge |
| `anti-dépresseur` | `antidépresseur` | 75 | review: merge |
| `auroit` | `avoir` | 109 | review: merge |
| `choru` | `chorus` | 126 | review: merge |
| `guinee` | `guinée` | 93 | review: merge |
| `interets` | `intérêt` | 101 | review: merge |
| `boheme` | `bohème` | 129 | review: merge |
| `anti-vol` | `antivol` | 106 | review: merge |
| `guillotin` | `guillotine` | 83 | review: merge |
| `references` | `référence` | 120 | review: merge |
| `web-marketing` | `webmarketing` | 81 | review: merge |
| `arrière-petit-fil` | `arrière-petit-fils` | 53 | review: merge |
| `biomatérial` | `biomatériau` | 62 | review: merge |
| `frontist` | `frontiste` | 126 | review: merge |
| `impérissabl` | `impérissable` | 31 | review: merge |
| `pancréatit` | `pancréatite` | 111 | review: merge |
| `pré-commander` | `précommander` | 113 | review: merge |
| `rocking` | `rocking chair` | 125 | review: merge |
| `sû` | `savoir` | 87 | review: merge |
| `carcasson` | `carcassonne` | 103 | review: merge |
| `co-présidente` | `coprésident` | 87 | review: merge |
| `niçoi` | `niçois` | 25 | review: merge |
| `notebooks` | `notebook` | 92 | review: merge |
| `pré-opératoire` | `préopératoire` | 91 | review: merge |
| `révisabl` | `révisable` | 105 | review: merge |
| `cedre` | `cèdre` | 87 | review: merge |
| `goûteus` | `goûteux` | 106 | review: merge |
| `lafrique` | `afrique` | 70 | review: merge |
| `proces` | `procès` | 145 | review: merge |
| `sac-à-dos` | `sac à dos` | 84 | review: merge |
| `show-biz` | `showbiz` | 83 | review: merge |
| `anti-buée` | `antibuée` | 65 | review: merge |
| `departementale` | `départemental` | 106 | review: merge |
| `mouil` | `mouiller` | 238 | review: merge |
| `post-colonial` | `postcolonial` | 112 | review: merge |
| `appart-hôtel` | `apparthôtel` | 73 | review: merge |
| `neuron` | `neurone` | 79 | review: merge |
| `officinale` | `officinal` | 52 | review: merge |
| `oxygene` | `oxygène` | 90 | review: merge |
| `placoplatre` | `placoplâtre` | 86 | review: merge |
| `entre-tuer` | `entretuer` | 89 | review: merge |
| `fanzin` | `fanzine` | 75 | review: merge |
| `gastro-intestinale` | `gastro-intestinal` | 104 | review: merge |
| `pré-remplie` | `pré-rempli` | 64 | review: merge |
| `retrospective` | `rétrospective` | 79 | review: merge |
| `socio-démographique` | `sociodémographique` | 94 | review: merge |
| `dalmat` | `dalmate` | 88 | review: merge |
| `eveque` | `évêque` | 104 | review: merge |
| `franco-espagnole` | `franco-espagnol` | 80 | review: merge |
| `priorit` | `priorité` | 70 | review: merge |
| `salarié-es` | `salarié` | 88 | review: merge |
| `mobil-homes` | `mobil-home` | 138 | review: merge |
| `participant-e-s` | `participant` | 103 | review: merge |
| `rpdc` | `corée du nord` | 103 | review: merge |
| `sado-maso` | `sadomaso` | 66 | review: merge |
| `avold` | `saint-avold` | 74 | review: merge |
| `bfm-tv` | `bfmtv` | 75 | review: merge |
| `finland` | `finlande` | 81 | review: merge |
| `gastro-oesophagien` | `gastro-œsophagien` | 83 | review: merge |
| `grossistes` | `grossiste` | 41 | review: merge |
| `pois-chiche` | `pois chiche` | 90 | review: merge |
| `apres-midi` | `après-midi` | 85 | review: merge |
| `bort` | `bord` | 89 | review: merge |
| `etat-providence` | `état-providence` | 30 | review: merge |
| `grenobloi` | `grenoblois` | 332 | review: merge |
| `off-lin` | `off-line` | 65 | review: merge |
| `suédin` | `suédine` | 199 | review: merge |
| `bi-composant` | `bicomposant` | 73 | review: merge |
| `cerneal` | `cerneau` | 376 | review: merge |
| `cisail` | `cisaille` | 34 | review: merge |
| `ephad` | `ehpad` | 107 | review: merge |
| `nids-de-poule` | `nid-de-poule` | 98 | review: merge |
| `pro-actif` | `proactif` | 78 | review: merge |
| `dj's` | `dj` | 102 | review: merge |
| `executif` | `exécutif` | 104 | review: merge |
| `socio-professionnelles` | `socioprofessionnel` | 27 | review: merge |
| `coussinets` | `coussinet` | 51 | review: merge |
| `spatio-temporelle` | `spatio-temporel` | 64 | review: merge |
| `contre-sen` | `contresens` | 107 | review: merge |
| `lymphatiqu` | `lymphatique` | 685 | review: merge |
| `a-t'il` | `avoir` | 74 | review: merge |
| `crânienn` | `crânien` | 44 | review: merge |
| `pyrénéenn` | `pyrénéen` | 33 | review: merge |
| `druzes` | `druze` | 51 | review: merge |
| `maron` | `marron` | 82 | review: merge |
| `quoy` | `quoi` | 115 | review: merge |
| `vidéo-protection` | `vidéoprotection` | 81 | review: merge |
| `anti-terrorisme` | `antiterrorisme` | 77 | review: merge |
| `cessibl` | `cessible` | 74 | review: merge |
| `crete` | `crête` | 76 | review: merge |
| `doct` | `docte` | 55 | review: merge |
| `fongiqu` | `fongique` | 255 | review: merge |
| `géomètres-expert` | `géomètre-expert` | 61 | review: merge |
| `mini-bus` | `minibus` | 89 | review: merge |
| `socio-culturell` | `socioculturel` | 85 | review: merge |
| `compagny` | `compagnie` | 73 | review: merge |
| `maîtresx` | `maîtresse` | 49 | review: merge |
| `orchi` | `orchis` | 80 | review: merge |
| `testosterone` | `testostérone` | 77 | review: merge |
| `beluga` | `béluga` | 75 | review: merge |
| `frou-frou` | `froufrou` | 83 | review: merge |
| `masai` | `massaï` | 98 | review: merge |
| `tout-le-monde` | `tout le monde` | 95 | review: merge |
| `à-dire` | `dire` | 88 | review: merge |
| `hébraïqu` | `hébraïque` | 27 | review: merge |
| `lécithin` | `lécithine` | 55 | review: merge |
| `responsabilites` | `responsabilité` | 110 | review: merge |
| `sharia` | `charia` | 76 | review: merge |
| `aquacol` | `aquacole` | 27 | review: merge |
| `boudeux` | `boudeur` | 89 | review: merge |
| `cash-back` | `cashback` | 64 | review: merge |
| `emprunteurs` | `emprunteur` | 88 | review: merge |
| `inter-religieux` | `interreligieux` | 69 | review: merge |
| `lance-missile` | `lance-missiles` | 51 | review: merge |
| `mâchicouli` | `mâchicoulis` | 73 | review: merge |
| `successorale` | `successoral` | 77 | review: merge |
| `actuariell` | `actuariel` | 80 | review: merge |
| `aéro-club` | `aéroclub` | 110 | review: merge |
| `manipulabl` | `manipulable` | 95 | review: merge |
| `odieus` | `odieux` | 88 | review: merge |
| `periscolaires` | `périscolaire` | 82 | review: merge |
| `étamin` | `étamine` | 88 | review: merge |
| `grand-public` | `grand public` | 77 | review: merge |
| `p-e` | `peut-être` | 74 | review: merge |
| `tourangel` | `tourangeau` | 103 | review: merge |
| `vidéo-conférence` | `vidéoconférence` | 100 | review: merge |
| `auto-produit` | `autoproduire` | 62 | review: merge |
| `qte` | `quantité` | 95 | review: merge |
| `vips` | `vip` | 57 | review: merge |
| `âme-sœur` | `âme sœur` | 69 | review: merge |
| `phœnix` | `phénix` | 88 | review: merge |
| `décubitu` | `décubitus` | 21 | review: merge |
| `recommendons` | `recommander` | 87 | review: merge |
| `hygiénist` | `hygiéniste` | 86 | review: merge |
| `imperceptibl` | `imperceptible` | 108 | review: merge |
| `incomprise` | `incompris` | 48 | review: merge |
| `illustrative` | `illustratif` | 22 | review: merge |
| `pedal` | `pédale` | 82 | review: merge |
| `armées` | `armée` | 52 | review: merge |
| `mines` | `mine` | 437 | review: merge |
| `lords` | `lord` | 336 | review: merge |
| `départementales` | `départemental` | 127 | review: merge |
| `epidémiologie` | `épidémiologie` | 180 | review: merge |
| `al-jazeera` | `al jazeera` | 157 | review: merge |
| `mémoires` | `mémoire` | 1,843 | review: merge |
| `postes` | `poste` | 181 | review: merge |
| `halles` | `halle` | 770 | review: merge |
| `médiapart` | `mediapart` | 329 | review: merge |
| `charlie-hebdo` | `charlie hebdo` | 78 | review: merge |
| `maison-blanche` | `maison blanche` | 801 | review: merge |
| `unedic` | `unédic` | 197 | review: merge |
| `echos` | `écho` | 1,713 | review: merge |
| `aides` | `aide` | 746 | review: merge |
| `nations-unies` | `nations unies` | 498 | review: merge |
| `ursulines` | `ursuline` | 104 | review: merge |
| `francs-maçons` | `franc-maçon` | 111 | review: merge |
| `ecomusée` | `écomusée` | 80 | review: merge |
| `comptes` | `compte` | 945 | review: merge |
| `cédéao` | `cedeao` | 365 | review: merge |
| `fécafoot` | `fecafoot` | 94 | review: merge |
| `experts-comptables` | `expert-comptable` | 205 | review: merge |
| `tics` | `tic` | 94 | review: merge |
| `parce` | `parce que` | 130,138 | review: merge |
| `deja` | `déjà` | 3,806 | review: merge |
| `jai` | `avoir` | 3,288 | review: merge |
| `serie` | `série` | 2,981 | review: merge |
| `carrer` | `carré` | 2,446 | review: merge |
| `pages` | `page` | 2,486 | review: merge |
| `systeme` | `système` | 238 | review: merge |
| `folle` | `fou` | 2,267 | review: merge |
| `focal` | `focale` | 2,293 | review: merge |
| `cuil` | `cuillère` | 1,943 | review: merge |
| `echange` | `échange` | 1,722 | review: merge |
| `tiré` | `tirer` | 1,383 | review: merge |
| `materiel` | `matériel` | 1,783 | review: merge |
| `apré` | `après` | 1,526 | review: merge |
| `juil` | `juillet` | 1,493 | review: merge |
| `jihadiste` | `djihadiste` | 1,891 | review: merge |
| `lamelles` | `lamelle` | 89 | review: merge |
| `choeur` | `chœur` | 376 | review: merge |
| `mises` | `mise` | 1,796 | review: merge |
| `félicitation` | `félicitations` | 1,084 | review: merge |
| `cadena` | `cadenas` | 88 | review: merge |
| `gouter` | `goûter` | 1,371 | review: merge |
| `evangile` | `évangile` | 1,467 | review: merge |
| `vetement` | `vêtement` | 1,350 | review: merge |
| `modul` | `module` | 51 | review: merge |
| `voyante` | `voyant` | 680 | review: merge |
| `arrondis` | `arrondi` | 213 | review: merge |
| `cochez` | `cocher` | 240 | review: merge |
| `sent` | `sentir` | 41 | review: merge |
| `logicielle` | `logiciel` | 449 | review: merge |
| `beig` | `beige` | 100 | review: merge |
| `oup` | `oups` | 1,376 | review: merge |
| `agé` | `âgé` | 973 | review: merge |
| `relai` | `relais` | 914 | review: merge |
| `assidre` | `assidu` | 391 | review: merge |
| `loué` | `louer` | 952 | review: merge |
| `hebergement` | `hébergement` | 684 | review: merge |
| `hydratante` | `hydratant` | 546 | review: merge |
| `velouter` | `velouté` | 1,166 | review: merge |
| `caractere` | `caractère` | 691 | review: merge |
| `plombiers` | `plombier` | 55 | review: merge |
| `carriere` | `carrière` | 763 | review: merge |
| `armoirie` | `armoiries` | 21 | review: merge |
| `evénement` | `événement` | 610 | review: merge |
| `agées` | `âgé` | 543 | review: merge |
| `complèter` | `compléter` | 561 | review: merge |
| `révèler` | `révéler` | 521 | review: merge |
| `aprem` | `aprèm` | 515 | review: merge |
| `sympatique` | `sympathique` | 427 | review: merge |
| `economisez` | `économiser` | 535 | review: merge |
| `destockage` | `déstockage` | 493 | review: merge |
| `bleuter` | `bleuté` | 614 | review: merge |
| `mourer` | `mourir` | 201 | review: merge |
| `maîtris` | `maîtrise` | 267 | review: merge |
| `agée` | `âgé` | 341 | review: merge |
| `baissière` | `baissier` | 474 | review: merge |
| `chui` | `être` | 432 | review: merge |
| `étre` | `être` | 420 | review: merge |
| `dêtre` | `être` | 355 | review: merge |
| `séniors` | `senior` | 239 | review: merge |
| `piloti` | `pilotis` | 547 | review: merge |
| `y'avait` | `avoir` | 433 | review: merge |
| `avere` | `avéré` | 614 | review: merge |
| `envoutant` | `envoûtant` | 419 | review: merge |
| `quelquechose` | `quelque chose` | 399 | review: merge |
| `sagit` | `agir` | 414 | review: merge |
| `haussière` | `haussier` | 87 | review: merge |
| `nud` | `nu` | 68 | review: merge |
| `ahhh` | `ah` | 353 | review: merge |
| `savoyarde` | `savoyard` | 289 | review: merge |
| `securité` | `sécurité` | 366 | review: merge |
| `émietté` | `émietter` | 193 | review: merge |
| `compensatrice` | `compensateur` | 113 | review: merge |
| `melange` | `mélange` | 361 | review: merge |
| `empeche` | `empêcher` | 368 | review: merge |
| `membrer` | `membré` | 290 | review: merge |
| `brulé` | `brûler` | 600 | review: merge |
| `assiser` | `assis` | 136 | review: merge |
| `débité` | `débiter` | 74 | review: merge |
| `polyvalente` | `polyvalent` | 1,040 | review: merge |
| `désordonner` | `désordonné` | 344 | review: merge |
| `fachos` | `facho` | 354 | review: merge |
| `granuler` | `granulé` | 277 | review: merge |
| `exterieure` | `extérieur` | 313 | review: merge |
| `développementplus` | `développement` | 326 | review: merge |
| `abime` | `abîmer` | 334 | review: merge |
| `veu` | `vouloir` | 314 | review: merge |
| `sertie` | `sertir` | 116 | review: merge |
| `extremement` | `extrêmement` | 310 | review: merge |
| `voi` | `voie` | 230 | review: merge |
| `superflue` | `superflu` | 301 | review: merge |
| `transexuel` | `transsexuel` | 159 | review: merge |
| `platre` | `plâtre` | 266 | review: merge |
| `quipement` | `équipement` | 343 | review: merge |
| `grimpante` | `grimpant` | 97 | review: merge |
| `arrivee` | `arrivée` | 280 | review: merge |
| `dailleur` | `d'ailleurs` | 255 | review: merge |
| `adoucisser` | `adoucir` | 155 | review: merge |
| `minu` | `minus` | 158 | review: merge |
| `londre` | `londres` | 435 | review: merge |
| `fragments` | `fragment` | 283 | review: merge |
| `francilienne` | `francilien` | 125 | review: merge |
| `ecu` | `écu` | 258 | review: merge |
| `miniere` | `minier` | 262 | review: merge |
| `apelle` | `appeler` | 292 | review: merge |
| `mandir` | `mandant` | 114 | review: merge |
| `abimés` | `abîmer` | 133 | review: merge |
| `allège` | `alléger` | 119 | review: merge |
| `vraiement` | `vraiment` | 251 | review: merge |
| `gentillement` | `gentiment` | 254 | review: merge |
| `boréale` | `boréal` | 107 | review: merge |
| `smileys` | `smiley` | 464 | review: merge |
| `intrusive` | `intrusif` | 113 | review: merge |
| `systme` | `système` | 232 | review: merge |
| `consoeur` | `consœur` | 266 | review: merge |
| `ç` | `ça` | 273 | review: merge |
| `alizés` | `alizé` | 224 | review: merge |
| `epouse` | `époux` | 204 | review: merge |
| `nikel` | `nickel` | 246 | review: merge |
| `kitch` | `kitsch` | 255 | review: merge |
| `quenel` | `quenelle` | 98 | review: merge |
| `nems` | `nem` | 356 | review: merge |
| `inhabiter` | `inhabité` | 226 | review: merge |
| `y'aura` | `avoir` | 238 | review: merge |
| `dedie` | `dédié` | 221 | review: merge |
| `talu` | `talus` | 88 | review: merge |
| `féta` | `feta` | 223 | review: merge |
| `conjoncturelle` | `conjoncturel` | 216 | review: merge |
| `discution` | `discussion` | 226 | review: merge |
| `occas` | `occase` | 221 | review: merge |
| `inoccuper` | `inoccupé` | 199 | review: merge |
| `delire` | `délire` | 216 | review: merge |
| `précisement` | `précisément` | 201 | review: merge |
| `lespace` | `espace` | 199 | review: merge |
| `sisi` | `si` | 224 | review: merge |
| `domage` | `dommage` | 199 | review: merge |
| `maitrisant` | `maîtriser` | 224 | review: merge |
| `frontiere` | `frontière` | 135 | review: merge |
| `solennelle` | `solennel` | 398 | review: merge |
| `génant` | `gênant` | 198 | review: merge |
| `malts` | `malt` | 29 | review: merge |
| `rappeller` | `rappeler` | 220 | review: merge |
| `gags` | `gag` | 29 | review: merge |
| `recentre` | `recentrer` | 199 | review: merge |
| `égrainer` | `égrener` | 171 | review: merge |
| `pence` | `penny` | 211 | review: merge |
| `crémeuse` | `crémeux` | 79 | review: merge |
| `rugbymen` | `rugbyman` | 195 | review: merge |
| `quelquun` | `quelqu'un` | 192 | review: merge |
| `demie` | `demi` | 318 | review: merge |
| `usiter` | `usité` | 168 | review: merge |
| `electromenager` | `électroménager` | 168 | review: merge |
| `lalimentation` | `alimentation` | 187 | review: merge |
| `estrogène` | `œstrogène` | 161 | review: merge |
| `bordée` | `border` | 215 | review: merge |
| `boueuse` | `boueux` | 53 | review: merge |
| `quelqun` | `quelqu'un` | 189 | review: merge |
| `peti` | `petit` | 180 | review: merge |
| `syndrôme` | `syndrome` | 181 | review: merge |
| `coment` | `comment` | 190 | review: merge |
| `otez` | `ôter` | 176 | review: merge |
| `arrondisser` | `arrondir` | 86 | review: merge |
| `mayen` | `mayenne` | 164 | review: merge |
| `personellement` | `personnellement` | 195 | review: merge |
| `scéance` | `séance` | 153 | review: merge |
| `oléagineuse` | `oléagineux` | 204 | review: merge |
| `acquiesce` | `acquiescer` | 151 | review: merge |
| `foetal` | `fœtal` | 167 | review: merge |
| `pin’s` | `pin's` | 149 | review: merge |
| `avèrer` | `avérer` | 200 | review: merge |
| `enculeuse` | `enculeur` | 132 | review: merge |
| `bips` | `bip` | 79 | review: merge |
| `poesie` | `poésie` | 170 | review: merge |
| `annonciatrice` | `annonciateur` | 176 | review: merge |
| `entrepreneuriale` | `entrepreneurial` | 267 | review: merge |
| `denfant` | `enfant` | 206 | review: merge |
| `socit` | `société` | 152 | review: merge |
| `évènementielle` | `événementiel` | 168 | review: merge |
| `beacoup` | `beaucoup` | 169 | review: merge |
| `rhumatismale` | `rhumatismal` | 110 | review: merge |
| `fécondé` | `féconder` | 48 | review: merge |
| `irréelle` | `irréel` | 31 | review: merge |
| `défenseure` | `défenseur` | 44 | review: merge |
| `lment` | `élément` | 129 | review: merge |
| `articleplus` | `article` | 174 | review: merge |
| `considere` | `considérer` | 186 | review: merge |
| `legende` | `légende` | 169 | review: merge |
| `postériori` | `posteriori` | 145 | review: merge |
| `configure` | `configurer` | 316 | review: merge |
| `fôret` | `forêt` | 157 | review: merge |
| `dégout` | `dégoût` | 139 | review: merge |
| `maroille` | `maroilles` | 164 | review: merge |
| `rivier` | `riviera` | 166 | review: merge |
| `éperdre` | `éperdu` | 136 | review: merge |
| `trè` | `très` | 150 | review: merge |
| `eliminez` | `éliminer` | 146 | review: merge |
| `mirroir` | `miroir` | 154 | review: merge |
| `gnral` | `général` | 127 | review: merge |
| `modle` | `modèle` | 128 | review: merge |
| `vagabonde` | `vagabond` | 161 | review: merge |
| `dénivelée` | `dénivelé` | 141 | review: merge |
| `lorganisation` | `organisation` | 137 | review: merge |
| `reproductrice` | `reproducteur` | 45 | review: merge |
| `vivrière` | `vivrier` | 154 | review: merge |
| `disparaitra` | `disparaître` | 153 | review: merge |
| `tul` | `tulle` | 98 | review: merge |
| `hawaiien` | `hawaïen` | 107 | review: merge |
| `doccasion` | `occasion` | 134 | review: merge |
| `lénergie` | `énergie` | 103 | review: merge |
| `comprometter` | `compromettre` | 126 | review: merge |
| `environnementplus` | `environnement` | 154 | review: merge |
| `reforme` | `réforme` | 127 | review: merge |
| `agés` | `âgé` | 191 | review: merge |
| `fairplay` | `fair-play` | 124 | review: merge |
| `lachez` | `lâcher` | 125 | review: merge |
| `projetplus` | `projet` | 130 | review: merge |
| `elasthanne` | `élasthanne` | 19 | review: merge |
| `lisboa` | `lisbonne` | 180 | review: merge |
| `assuranceplus` | `assurance` | 151 | review: merge |
| `depose` | `déposer` | 159 | review: merge |
| `fonctionnementplus` | `fonctionnement` | 148 | review: merge |
| `cruditer` | `crudité` | 52 | review: merge |
| `héroine` | `héroïne` | 118 | review: merge |
| `ufs` | `œuf` | 130 | review: merge |
| `conu` | `connu` | 125 | review: merge |
| `ier` | `premier` | 154 | review: merge |
| `dece` | `décès` | 125 | review: merge |
| `facilitant` | `faciliter` | 32 | review: merge |
| `suprise` | `surprise` | 143 | review: merge |
| `dépraver` | `dépravé` | 102 | review: merge |
| `pivote` | `pivoter` | 113 | review: merge |
| `saugrenue` | `saugrenu` | 118 | review: merge |
| `anné` | `année` | 137 | review: merge |
| `ceremonie` | `cérémonie` | 155 | review: merge |
| `méconnaisser` | `méconnaître` | 155 | review: merge |
| `résoud` | `résoudre` | 121 | review: merge |
| `exprience` | `expérience` | 114 | review: merge |
| `merciiii` | `merci` | 119 | review: merge |
| `programmeplus` | `programme` | 123 | review: merge |
| `autoroutière` | `autoroutier` | 65 | review: merge |
| `consenter` | `consentant` | 59 | review: merge |
| `gémisser` | `gémir` | 121 | review: merge |
| `diplômante` | `diplômant` | 96 | review: merge |
| `gazouilli` | `gazouillis` | 208 | review: merge |
| `réver` | `rêver` | 124 | review: merge |
| `tlphone` | `téléphone` | 111 | review: merge |
| `dexploitation` | `exploitation` | 115 | review: merge |
| `jusquau` | `jusque` | 136 | review: merge |
| `quadricep` | `quadriceps` | 218 | review: merge |
| `surpiqué` | `surpiquer` | 83 | review: merge |
| `cannelée` | `cannelé` | 130 | review: merge |
| `eclaire` | `éclairer` | 95 | review: merge |
| `nacel` | `nacelle` | 210 | review: merge |
| `baobabs` | `baobab` | 22 | review: merge |
| `houche` | `les houches` | 115 | review: merge |
| `proce` | `procès` | 127 | review: merge |
| `thematique` | `thématique` | 127 | review: merge |
| `despace` | `espace` | 64 | review: merge |
| `lir` | `lire` | 82 | review: merge |
| `tablissement` | `établissement` | 114 | review: merge |
| `lectronique` | `électronique` | 101 | review: merge |
| `recadre` | `recadrer` | 82 | review: merge |
| `vomettre` | `vomir` | 131 | review: merge |
| `entrainant` | `entraînant` | 116 | review: merge |
| `parodontale` | `parodontal` | 115 | review: merge |
| `sculptant` | `sculpter` | 63 | review: merge |
| `ultrabooks` | `ultrabook` | 99 | review: merge |
| `mentaire` | `commentaire` | 125 | review: merge |
| `pkoi` | `pourquoi` | 98 | review: merge |
| `controlé` | `contrôler` | 172 | review: merge |
| `nuer` | `nuée` | 30 | review: merge |
| `remerci` | `remercier` | 90 | review: merge |
| `silos` | `silo` | 108 | review: merge |
| `dcouvrez` | `découvrir` | 98 | review: merge |
| `backlinks` | `backlink` | 84 | review: merge |
| `dentre` | `entre` | 116 | review: merge |
| `idal` | `idéal` | 131 | review: merge |
| `médians` | `médian` | 106 | review: merge |
| `préformé` | `préformer` | 150 | review: merge |
| `larver` | `larvé` | 100 | review: merge |
| `artisant` | `artisan` | 105 | review: merge |
| `ceinturé` | `ceinturer` | 50 | review: merge |
| `gauloise` | `gaulois` | 50 | review: merge |
| `lauteur` | `auteur` | 77 | review: merge |
| `muri` | `mûrir` | 99 | review: merge |
| `particuliérement` | `particulièrement` | 84 | review: merge |
| `zombir` | `zombie` | 87 | review: merge |
| `considerer` | `considérer` | 113 | review: merge |
| `diné` | `dîner` | 83 | review: merge |
| `l'alchimiste` | `alchimiste` | 66 | review: merge |
| `plombée` | `plombé` | 205 | review: merge |
| `vibrante` | `vibrant` | 31 | review: merge |
| `doutil` | `outil` | 57 | review: merge |
| `minimun` | `minimum` | 97 | review: merge |
| `libataire` | `célibataire` | 88 | review: merge |
| `professionnalisé` | `professionnaliser` | 30 | review: merge |
| `revitalisante` | `revitalisant` | 47 | review: merge |
| `habi` | `habile` | 38 | review: merge |
| `bigoudis` | `bigoudi` | 78 | review: merge |
| `croi` | `croire` | 114 | review: merge |
| `fatwas` | `fatwa` | 29 | review: merge |
| `matriaux` | `matériau` | 102 | review: merge |
| `peripherique` | `périphérique` | 94 | review: merge |
| `trouv` | `trouver` | 93 | review: merge |
| `étiré` | `étirer` | 36 | review: merge |
| `breve` | `brève` | 105 | review: merge |
| `lombalgies` | `lombalgie` | 82 | review: merge |
| `touffus` | `touffu` | 87 | review: merge |
| `accomoder` | `accommoder` | 89 | review: merge |
| `occassion` | `occasion` | 87 | review: merge |
| `prélevé` | `prélever` | 52 | review: merge |
| `râté` | `raté` | 100 | review: merge |
| `surtt` | `surtout` | 82 | review: merge |
| `avce` | `avec` | 86 | review: merge |
| `chevauché` | `chevauchée` | 22 | review: merge |
| `déclancher` | `déclencher` | 82 | review: merge |
| `journéerépondresupprimer` | `journée` | 88 | review: merge |
| `légereté` | `légèreté` | 83 | review: merge |
| `oeillère` | `œillère` | 81 | review: merge |
| `princière` | `princier` | 36 | review: merge |
| `tartin` | `tartine` | 115 | review: merge |
| `voutée` | `voûté` | 57 | review: merge |
| `combinée` | `combiner` | 86 | review: merge |
| `dexpérience` | `expérience` | 67 | review: merge |
| `généraleplus` | `général` | 95 | review: merge |
| `personelle` | `personnel` | 94 | review: merge |
| `asphyxié` | `asphyxier` | 45 | review: merge |
| `lequelle` | `lequel` | 67 | review: merge |
| `otit` | `otite` | 286 | review: merge |
| `refrigerateur` | `réfrigérateur` | 81 | review: merge |
| `texturée` | `texturé` | 98 | review: merge |
| `annéeplus` | `année` | 94 | review: merge |
| `couil` | `couille` | 87 | review: merge |
| `enchainant` | `enchaîner` | 84 | review: merge |
| `lévriers` | `lévrier` | 66 | review: merge |
| `passepoilée` | `passepoilé` | 34 | review: merge |
| `pétrissir` | `pétrir` | 29 | review: merge |
| `vertébrale` | `vertébral` | 120 | review: merge |
| `aidante` | `aidant` | 76 | review: merge |
| `drône` | `drone` | 88 | review: merge |
| `lorganisme` | `organisme` | 110 | review: merge |
| `multiver` | `multivers` | 19 | review: merge |
| `précuite` | `précuit` | 145 | review: merge |
| `zommée` | `zoomer` | 40 | review: merge |
| `ancetre` | `ancêtre` | 75 | review: merge |
| `bross` | `brosse` | 35 | review: merge |
| `légerement` | `légèrement` | 84 | review: merge |
| `médicamenteuse` | `médicamenteux` | 75 | review: merge |
| `bancale` | `bancal` | 43 | review: merge |
| `oeuil` | `œil` | 76 | review: merge |
| `vostre` | `votre` | 135 | review: merge |
| `alligators` | `alligator` | 129 | review: merge |
| `capitaler` | `capitale` | 31 | review: merge |
| `commme` | `comme` | 78 | review: merge |
| `dénergie` | `énergie` | 92 | review: merge |
| `lheure` | `heure` | 131 | review: merge |
| `môssieur` | `monsieur` | 68 | review: merge |
| `selectionne` | `sélectionner` | 37 | review: merge |
| `téléscope` | `télescope` | 21 | review: merge |
| `cloitre` | `cloître` | 95 | review: merge |
| `dactivités` | `activité` | 70 | review: merge |
| `faiblarde` | `faiblard` | 84 | review: merge |
| `meme` | `même` | 13,657 | review: merge |
| `surement` | `sûrement` | 6,640 | review: merge |
| `colori` | `coloris` | 834 | review: merge |
| `grace` | `grâce` | 6,218 | review: merge |
| `svp` | `s'il vous plaît` | 3,049 | review: merge |
| `env` | `environ` | 4,243 | review: merge |
| `épicer` | `épicé` | 3,227 | review: merge |
| `vitrer` | `vitré` | 2,169 | review: merge |
| `inscriver` | `inscrire` | 3,012 | review: merge |
| `bisous` | `bisou` | 4,619 | review: merge |
| `forte` | `fort` | 2,375 | review: merge |
| `espere` | `espérer` | 2,048 | review: merge |
| `cochonne` | `cochon` | 1,413 | review: merge |
| `habilité` | `habiliter` | 892 | review: merge |
| `celà` | `cela` | 1,548 | review: merge |
| `tactil` | `tactile` | 1,953 | review: merge |
| `pcs` | `pièce` | 1,916 | review: merge |
| `alinéas` | `alinéa` | 1,207 | review: merge |
| `patronne` | `patron` | 22 | review: merge |
| `facto` | `de facto` | 1,328 | review: merge |
| `electricien` | `électricien` | 1,331 | review: merge |
| `motrice` | `moteur` | 1,241 | review: merge |
| `spas` | `spa` | 336 | review: merge |
| `medecin` | `médecin` | 1,038 | review: merge |
| `fete` | `fête` | 1,082 | review: merge |
| `cousue` | `cousu` | 530 | review: merge |
| `patchs` | `patch` | 144 | review: merge |
| `arreter` | `arrêter` | 974 | review: merge |
| `agreable` | `agréable` | 957 | review: merge |
| `dates` | `date` | 1,003 | review: merge |
| `ouverte` | `ouvert` | 1,352 | review: merge |
| `attenante` | `attenant` | 47 | review: merge |
| `apaisante` | `apaisant` | 653 | review: merge |
| `uvre` | `œuvre` | 874 | review: merge |
| `réglement` | `règlement` | 925 | review: merge |
| `composit` | `composite` | 1,171 | review: merge |
| `annees` | `année` | 878 | review: merge |
| `ind` | `inde` | 423 | review: merge |
| `vendu` | `vendre` | 26 | review: merge |
| `copi` | `copie` | 431 | review: merge |
| `maniere` | `manière` | 877 | review: merge |
| `bling` | `bling-bling` | 755 | review: merge |
| `lècher` | `lécher` | 647 | review: merge |
| `superieur` | `supérieur` | 706 | review: merge |
| `patisserie` | `pâtisserie` | 744 | review: merge |
| `chromer` | `chromé` | 308 | review: merge |
| `intemporelle` | `intemporel` | 495 | review: merge |
| `inflammatoir` | `inflammatoire` | 96 | review: merge |
| `théatre` | `théâtre` | 691 | review: merge |
| `aupre` | `auprès` | 283 | review: merge |
| `dejeuner` | `déjeuner` | 563 | review: merge |
| `étuis` | `étui` | 552 | review: merge |
| `ailleur` | `ailleurs` | 641 | review: merge |
| `payement` | `paiement` | 627 | review: merge |
| `macros` | `macro` | 226 | review: merge |
| `lhomme` | `homme` | 638 | review: merge |
| `reussi` | `réussi` | 592 | review: merge |
| `sensorielle` | `sensoriel` | 63 | review: merge |
| `sapien` | `sapiens` | 603 | review: merge |
| `crocs` | `croc` | 298 | review: merge |
| `dépot` | `dépôt` | 539 | review: merge |
| `apéros` | `apéro` | 129 | review: merge |
| `impayer` | `impayé` | 362 | review: merge |
| `biter` | `bite` | 384 | review: merge |
| `probléme` | `problème` | 510 | review: merge |
| `yveline` | `yvelines` | 2,169 | review: merge |
| `intéret` | `intérêt` | 498 | review: merge |
| `koi` | `quoi` | 525 | review: merge |
| `ohms` | `ohm` | 156 | review: merge |
| `employe` | `employé` | 678 | review: merge |
| `contraintes` | `contrainte` | 257 | review: merge |
| `egouttez` | `égoutter` | 468 | review: merge |
| `conviviale` | `convivial` | 145 | review: merge |
| `activit` | `activité` | 494 | review: merge |
| `defoncer` | `défoncer` | 404 | review: merge |
| `abrupte` | `abrupt` | 379 | review: merge |
| `toujour` | `toujours` | 430 | review: merge |
| `mugs` | `mug` | 93 | review: merge |
| `bete` | `bête` | 370 | review: merge |
| `abattuer` | `abattre` | 460 | review: merge |
| `vaginale` | `vaginal` | 455 | review: merge |
| `lutilisation` | `utilisation` | 371 | review: merge |
| `aloé` | `aloès` | 386 | review: merge |
| `diminuant` | `diminuer` | 54 | review: merge |
| `achete` | `acheter` | 276 | review: merge |
| `anale` | `anal` | 63 | review: merge |
| `evite` | `éviter` | 377 | review: merge |
| `humm` | `hum` | 354 | review: merge |
| `extrème` | `extrême` | 352 | review: merge |
| `fes` | `fès` | 327 | review: merge |
| `naine` | `nain` | 445 | review: merge |
| `médailler` | `médaillé` | 294 | review: merge |
| `reper` | `repère` | 192 | review: merge |
| `denter` | `denté` | 177 | review: merge |
| `cheque` | `chèque` | 304 | review: merge |
| `empecher` | `empêcher` | 375 | review: merge |
| `flamande` | `flamand` | 277 | review: merge |
| `isolante` | `isolant` | 23 | review: merge |
| `procèder` | `procéder` | 78 | review: merge |
| `goute` | `goutte` | 308 | review: merge |
| `interessé` | `intéressé` | 388 | review: merge |
| `élement` | `élément` | 334 | review: merge |
| `avoit` | `avoir` | 587 | review: merge |
| `réflex` | `reflex` | 322 | review: merge |
| `enormement` | `énormément` | 309 | review: merge |
| `dinformation` | `information` | 334 | review: merge |
| `évenement` | `événement` | 273 | review: merge |
| `formationplus` | `formation` | 341 | review: merge |
| `elastique` | `élastique` | 435 | review: merge |
| `traineau` | `traîneau` | 402 | review: merge |
| `rapé` | `râpé` | 290 | review: merge |
| `succèder` | `succéder` | 312 | review: merge |
| `voui` | `oui` | 272 | review: merge |
| `epaule` | `épaule` | 281 | review: merge |
| `ptet` | `peut-être` | 252 | review: merge |
| `salarier` | `salarié` | 1,794 | review: merge |
| `givrer` | `givré` | 348 | review: merge |
| `deteste` | `détester` | 253 | review: merge |
| `modu` | `modus` | 240 | review: merge |
| `dabord` | `d'abord` | 262 | review: merge |
| `défraîchie` | `défraîchi` | 271 | review: merge |
| `malter` | `malté` | 249 | review: merge |
| `extern` | `externe` | 19 | review: merge |
| `accrir` | `accroître` | 24 | review: merge |
| `malgrès` | `malgré` | 256 | review: merge |
| `telephone` | `téléphone` | 191 | review: merge |
| `cosi` | `cosy` | 211 | review: merge |
| `éspère` | `espérer` | 236 | review: merge |
| `opal` | `opale` | 331 | review: merge |
| `acceuillir` | `accueillir` | 232 | review: merge |
| `millésimer` | `millésime` | 188 | review: merge |
| `chimpanzés` | `chimpanzé` | 54 | review: merge |
| `longeur` | `longueur` | 234 | review: merge |
| `meubl` | `meuble` | 30 | review: merge |
| `poeme` | `poème` | 234 | review: merge |
| `chercheure` | `chercheur` | 247 | review: merge |
| `coécrit` | `co-écrire` | 156 | review: merge |
| `extensibl` | `extensible` | 334 | review: merge |
| `hajj` | `hadj` | 232 | review: merge |
| `requete` | `requête` | 223 | review: merge |
| `trève` | `trêve` | 240 | review: merge |
| `récuperer` | `récupérer` | 215 | review: merge |
| `migratrice` | `migrateur` | 134 | review: merge |
| `palpitante` | `palpitant` | 33 | review: merge |
| `aguerris` | `aguerri` | 753 | review: merge |
| `crême` | `crème` | 195 | review: merge |
| `éculer` | `éculé` | 215 | review: merge |
| `derniére` | `dernier` | 183 | review: merge |
| `étatsunien` | `états-unien` | 656 | review: merge |
| `redondante` | `redondant` | 41 | review: merge |
| `ambigüité` | `ambiguïté` | 36 | review: merge |
| `inquiete` | `inquiéter` | 181 | review: merge |
| `perchée` | `percher` | 108 | review: merge |
| `déroulante` | `déroulant` | 52 | review: merge |
| `intermediaire` | `intermédiaire` | 219 | review: merge |
| `viticol` | `viticole` | 106 | review: merge |
| `antispam` | `anti-spam` | 218 | review: merge |
| `remixe` | `remix` | 181 | review: merge |
| `dosé` | `doser` | 400 | review: merge |
| `vitrée` | `vitré` | 76 | review: merge |
| `cailleboti` | `caillebotis` | 159 | review: merge |
| `lannée` | `année` | 192 | review: merge |
| `extrêment` | `extrêmement` | 142 | review: merge |
| `ovine` | `ovin` | 57 | review: merge |
| `traitance` | `sous-traitance` | 178 | review: merge |
| `selectionnez` | `sélectionner` | 203 | review: merge |
| `premire` | `premier` | 214 | review: merge |
| `veineuse` | `veineux` | 41 | review: merge |
| `possibilit` | `possibilité` | 247 | review: merge |
| `moulte` | `moult` | 241 | review: merge |
| `emincez` | `émincer` | 183 | review: merge |
| `désélectionnez` | `désélectionner` | 25 | review: merge |
| `lassemblée` | `assemblée` | 161 | review: merge |
| `castors` | `castor` | 43 | review: merge |
| `adouci` | `adoucir` | 147 | review: merge |
| `sucrée` | `sucré` | 147 | review: merge |
| `abimée` | `abîmer` | 118 | review: merge |
| `churros` | `churro` | 99 | review: merge |
| `franger` | `frangé` | 115 | review: merge |
| `nime` | `nîmes` | 175 | review: merge |
| `recuperation` | `récupération` | 167 | review: merge |
| `fourre` | `fourrer` | 148 | review: merge |
| `trainait` | `traîner` | 160 | review: merge |
| `coeliaque` | `céliaque` | 136 | review: merge |
| `sounnah` | `sunna` | 134 | review: merge |
| `votr` | `votre` | 163 | review: merge |
| `lindustrie` | `industrie` | 158 | review: merge |
| `attendrisser` | `attendrissant` | 42 | review: merge |
| `existance` | `existence` | 166 | review: merge |
| `cuillere` | `cuillère` | 146 | review: merge |
| `psychomotrice` | `psychomoteur` | 122 | review: merge |
| `lové` | `lover` | 167 | review: merge |
| `posséde` | `posséder` | 93 | review: merge |
| `niçoise` | `niçois` | 216 | review: merge |
| `rsultat` | `résultat` | 112 | review: merge |
| `appelation` | `appellation` | 158 | review: merge |
| `norvégienne` | `norvégien` | 70 | review: merge |
| `arréter` | `arrêter` | 141 | review: merge |
| `echangisme` | `échangisme` | 188 | review: merge |
| `mansarder` | `mansardé` | 115 | review: merge |
| `etai` | `être` | 127 | review: merge |
| `ouil` | `ouille` | 163 | review: merge |
| `apné` | `apnée` | 223 | review: merge |
| `entrepriser` | `entreprise` | 146 | review: merge |
| `arraché` | `arracher` | 969 | review: merge |
| `bloggueur` | `blogueur` | 131 | review: merge |
| `qqchose` | `quelque chose` | 132 | review: merge |
| `beneficier` | `bénéficier` | 138 | review: merge |
| `céphaler` | `céphalée` | 137 | review: merge |
| `repere` | `repère` | 121 | review: merge |
| `kpis` | `kpi` | 148 | review: merge |
| `responsabilitéplus` | `responsabilité` | 146 | review: merge |
| `debarras` | `débarras` | 149 | review: merge |
| `allee` | `allée` | 143 | review: merge |
| `lancien` | `ancien` | 140 | review: merge |
| `reconnaitr` | `reconnaître` | 184 | review: merge |
| `z'avez` | `avoir` | 122 | review: merge |
| `informatiqueplus` | `informatique` | 115 | review: merge |
| `polyinsaturés` | `polyinsaturé` | 154 | review: merge |
| `égorie` | `catégorie` | 190 | review: merge |
| `férue` | `féru` | 107 | review: merge |
| `ohh` | `oh` | 138 | review: merge |
| `reglementaire` | `réglementaire` | 130 | review: merge |
| `médaillée` | `médaillé` | 171 | review: merge |
| `crépis` | `crépi` | 109 | review: merge |
| `létude` | `étude` | 130 | review: merge |
| `amplificateurs` | `amplificateur` | 31 | review: merge |
| `frére` | `frère` | 133 | review: merge |
| `losanger` | `losange` | 38 | review: merge |
| `neuronale` | `neuronal` | 77 | review: merge |
| `régulierement` | `régulièrement` | 131 | review: merge |
| `systèmeplus` | `système` | 134 | review: merge |
| `britanique` | `britannique` | 117 | review: merge |
| `enerve` | `énerver` | 122 | review: merge |
| `herbeuse` | `herbeux` | 101 | review: merge |
| `atteintes` | `atteinte` | 33 | review: merge |
| `médiums` | `médium` | 43 | review: merge |
| `secher` | `sécher` | 109 | review: merge |
| `cèder` | `céder` | 123 | review: merge |
| `rétréci` | `rétrécir` | 100 | review: merge |
| `minima` | `minimum` | 144 | review: merge |
| `proceder` | `procéder` | 122 | review: merge |
| `serpente` | `serpenter` | 70 | review: merge |
| `bloggueuse` | `blogueur` | 102 | review: merge |
| `chevre` | `chèvre` | 120 | review: merge |
| `distante` | `distant` | 91 | review: merge |
| `gerant` | `gérant` | 109 | review: merge |
| `préchauffe` | `préchauffer` | 23 | review: merge |
| `lapparition` | `apparition` | 120 | review: merge |
| `reflèter` | `refléter` | 106 | review: merge |
| `éblouisser` | `éblouir` | 105 | review: merge |
| `com's` | `com` | 116 | review: merge |
| `environement` | `environnement` | 114 | review: merge |
| `integré` | `intégrer` | 107 | review: merge |
| `parrait` | `paraître` | 120 | review: merge |
| `intergénérationnelle` | `intergénérationnel` | 166 | review: merge |
| `refugié` | `réfugié` | 102 | review: merge |
| `discontinue` | `discontinu` | 107 | review: merge |
| `lordre` | `ordre` | 108 | review: merge |
| `parcour` | `parcours` | 6,042 | review: merge |
| `prémium` | `premium` | 124 | review: merge |
| `thode` | `méthode` | 106 | review: merge |
| `chlorophyl` | `chlorophylle` | 175 | review: merge |
| `europen` | `européen` | 128 | review: merge |
| `ligneuse` | `ligneux` | 121 | review: merge |
| `envié` | `envier` | 162 | review: merge |
| `particuliere` | `particulier` | 80 | review: merge |
| `separe` | `séparé` | 111 | review: merge |
| `esperons` | `espérer` | 111 | review: merge |
| `lappareil` | `appareil` | 107 | review: merge |
| `mentholer` | `mentholé` | 59 | review: merge |
| `preferer` | `préférer` | 87 | review: merge |
| `vigilent` | `vigilant` | 113 | review: merge |
| `cosplays` | `cosplay` | 97 | review: merge |
| `ladresse` | `adresse` | 107 | review: merge |
| `socioprofessionnelle` | `socioprofessionnel` | 53 | review: merge |
| `févier` | `février` | 103 | review: merge |
| `ladolescence` | `adolescence` | 83 | review: merge |
| `meche` | `mèche` | 82 | review: merge |
| `personnelement` | `personnellement` | 114 | review: merge |
| `ruch` | `ruche` | 35 | review: merge |
| `surtaxés` | `surtaxé` | 143 | review: merge |
| `boutton` | `bouton` | 91 | review: merge |
| `deuros` | `euro` | 93 | review: merge |
| `jvais` | `aller` | 113 | review: merge |
| `parachuté` | `parachuter` | 49 | review: merge |
| `dbut` | `début` | 90 | review: merge |
| `fusionnelle` | `fusionnel` | 58 | review: merge |
| `lexpérience` | `expérience` | 83 | review: merge |
| `puérile` | `puéril` | 115 | review: merge |
| `scrappeuse` | `scrappeur` | 87 | review: merge |
| `texturés` | `texturé` | 66 | review: merge |
| `éta` | `êta` | 87 | review: merge |
| `lautorisation` | `autorisation` | 101 | review: merge |
| `texturées` | `texturé` | 101 | review: merge |
| `émécher` | `éméché` | 57 | review: merge |
| `considèrer` | `considérer` | 102 | review: merge |
| `iconoclast` | `iconoclaste` | 103 | review: merge |
| `nomina` | `nominal` | 19 | review: merge |
| `pluspart` | `plupart` | 102 | review: merge |
| `frileuse` | `frileux` | 75 | review: merge |
| `concurent` | `concurrent` | 92 | review: merge |
| `différement` | `différemment` | 81 | review: merge |
| `impi` | `impie` | 61 | review: merge |
| `paiment` | `paiement` | 105 | review: merge |
| `proximit` | `proximité` | 67 | review: merge |
| `lage` | `âge` | 105 | review: merge |
| `proxys` | `proxy` | 109 | review: merge |
| `afférant` | `afférent` | 96 | review: merge |
| `blindee` | `blindé` | 92 | review: merge |
| `dcouvrir` | `découvrir` | 95 | review: merge |
| `floralie` | `floralies` | 64 | review: merge |
| `introvertie` | `introverti` | 70 | review: merge |
| `personalité` | `personnalité` | 88 | review: merge |
| `reguliere` | `régulier` | 61 | review: merge |
| `éxécution` | `exécution` | 97 | review: merge |
| `dèj` | `déj` | 91 | review: merge |
| `lubrifié` | `lubrifier` | 80 | review: merge |
| `orginal` | `original` | 75 | review: merge |
| `séche` | `sec` | 90 | review: merge |
| `toutous` | `toutou` | 107 | review: merge |
| `adjugeer` | `adjuger` | 87 | review: merge |
| `broier` | `broyer` | 81 | review: merge |
| `coupante` | `coupant` | 76 | review: merge |
| `drainante` | `drainant` | 86 | review: merge |
| `fluorés` | `fluoré` | 66 | review: merge |
| `manire` | `manière` | 83 | review: merge |
| `réflechir` | `réfléchir` | 100 | review: merge |
| `épicéas` | `épicéa` | 78 | review: merge |
| `fourmillent` | `fourmiller` | 41 | review: merge |
| `maitenant` | `maintenant` | 88 | review: merge |
| `tiédie` | `tiédir` | 62 | review: merge |
| `yack` | `yak` | 95 | review: merge |
| `bananière` | `bananier` | 20 | review: merge |
| `compteje` | `compte` | 82 | review: merge |
| `dhomme` | `homme` | 81 | review: merge |
| `hachi` | `hachis` | 40 | review: merge |
| `integralite` | `intégralité` | 120 | review: merge |
| `viendez` | `venir` | 75 | review: merge |
| `aubépin` | `aubépine` | 143 | review: merge |
| `daccueil` | `accueil` | 87 | review: merge |
| `lhôpital` | `hôpital` | 70 | review: merge |
| `paginé` | `paginer` | 94 | review: merge |
| `reperer` | `repérer` | 100 | review: merge |
| `uré` | `urée` | 68 | review: merge |
| `apposé` | `apposer` | 27 | review: merge |
| `blogeur` | `blogueur` | 68 | review: merge |
| `coupine` | `copine` | 24 | review: merge |
| `gratuiteou` | `gratuit` | 98 | review: merge |
| `ladministrateur` | `administrateur` | 72 | review: merge |
| `mam'zelle` | `mademoiselle` | 60 | review: merge |
| `nutilisez` | `utiliser` | 77 | review: merge |
| `ramollie` | `ramollir` | 39 | review: merge |
| `fidelité` | `fidélité` | 98 | review: merge |
| `hermaphrodit` | `hermaphrodite` | 67 | review: merge |
| `rapées` | `râper` | 66 | review: merge |
| `sard` | `sarde` | 132 | review: merge |
| `excercice` | `exercice` | 73 | review: merge |
| `généralplus` | `général` | 84 | review: merge |
| `palmare` | `palmarès` | 71 | review: merge |
| `picardi` | `picardie` | 21 | review: merge |
| `affairesplus` | `affaire` | 85 | review: merge |
| `beaut` | `beauté` | 136 | review: merge |
| `créationplus` | `création` | 114 | review: merge |
| `découvir` | `découvrir` | 83 | review: merge |
| `faireplus` | `faire` | 75 | review: merge |
| `hélàs` | `hélas` | 69 | review: merge |
| `largile` | `argile` | 92 | review: merge |
| `moisje` | `mois` | 76 | review: merge |
| `oseil` | `oseille` | 64 | review: merge |
| `poême` | `poème` | 78 | review: merge |
| `recolte` | `récolte` | 82 | review: merge |
| `écerveler` | `écervelé` | 49 | review: merge |
| `applicationsplus` | `application` | 69 | review: merge |
| `liberti` | `libertin` | 143 | review: merge |
| `lélève` | `élève` | 65 | review: merge |
| `nationaleplus` | `national` | 90 | review: merge |
| `portuguais` | `portugais` | 68 | review: merge |
| `comission` | `commission` | 79 | review: merge |
| `dérogeer` | `déroger` | 29 | review: merge |
| `faict` | `faire` | 93 | review: merge |
| `malgr` | `malgré` | 77 | review: merge |
| `priser` | `prisé` | 3,742 | review: merge |
| `etait` | `être` | 5,624 | review: merge |
| `entreprises` | `entreprise` | 2,075 | review: merge |
| `noeud` | `nœud` | 4,628 | review: merge |
| `plutot` | `plutôt` | 3,574 | review: merge |
| `départementale` | `départemental` | 1,721 | review: merge |
| `bos` | `boss` | 370 | review: merge |
| `ténèbre` | `ténèbres` | 55 | review: merge |
| `qualite` | `qualité` | 1,921 | review: merge |
| `jusqu` | `jusque` | 2,669 | review: merge |
| `tete` | `tête` | 2,543 | review: merge |
| `évidement` | `évidemment` | 1,999 | review: merge |
| `ptit` | `petit` | 2,141 | review: merge |
| `forcement` | `forcément` | 2,041 | review: merge |
| `libertine` | `libertin` | 1,926 | review: merge |
| `alcooliser` | `alcoolisé` | 1,996 | review: merge |
| `noel` | `noël` | 1,636 | review: merge |
| `digitale` | `digital` | 647 | review: merge |
| `math` | `maths` | 1,407 | review: merge |
| `evitez` | `éviter` | 1,475 | review: merge |
| `inégaler` | `inégalé` | 1,167 | review: merge |
| `ani` | `anis` | 1,355 | review: merge |
| `satiner` | `satiné` | 956 | review: merge |
| `sandal` | `sandale` | 52 | review: merge |
| `etais` | `être` | 1,161 | review: merge |
| `entraille` | `entrailles` | 1,092 | review: merge |
| `electronique` | `électronique` | 1,050 | review: merge |
| `mixez` | `mixer` | 1,430 | review: merge |
| `creme` | `crème` | 1,077 | review: merge |
| `roser` | `rosé` | 1,967 | review: merge |
| `pancakes` | `pancake` | 656 | review: merge |
| `deuxieme` | `deuxième` | 658 | review: merge |
| `dautre` | `autre` | 771 | review: merge |
| `recu` | `recevoir` | 801 | review: merge |
| `mods` | `mod` | 259 | review: merge |
| `metre` | `mètre` | 866 | review: merge |
| `montres` | `montre` | 841 | review: merge |
| `moin` | `moins` | 786 | review: merge |
| `ouai` | `ouais` | 747 | review: merge |
| `nante` | `nantes` | 717 | review: merge |
| `biz` | `bise` | 906 | review: merge |
| `tjs` | `toujours` | 697 | review: merge |
| `elysées` | `champs-élysées` | 605 | review: merge |
| `cree` | `créer` | 685 | review: merge |
| `antioxydante` | `antioxydant` | 66 | review: merge |
| `quipe` | `équipe` | 570 | review: merge |
| `dor` | `or` | 626 | review: merge |
| `perverse` | `pervers` | 693 | review: merge |
| `poilus` | `poilu` | 580 | review: merge |
| `quelqu` | `quelqu'un` | 518 | review: merge |
| `chronos` | `chrono` | 556 | review: merge |
| `differente` | `différent` | 211 | review: merge |
| `égale` | `égal` | 480 | review: merge |
| `magasine` | `magazine` | 378 | review: merge |
| `lopération` | `opération` | 539 | review: merge |
| `descriptive` | `descriptif` | 254 | review: merge |
| `accèder` | `accéder` | 516 | review: merge |
| `biensur` | `bien sûr` | 455 | review: merge |
| `aïeux` | `aïeul` | 527 | review: merge |
| `esson` | `essonne` | 2,015 | review: merge |
| `chocolater` | `chocolaté` | 380 | review: merge |
| `cervicale` | `cervical` | 657 | review: merge |
| `deplace` | `déplacer` | 489 | review: merge |
| `liseux` | `liseuse` | 170 | review: merge |
| `viagère` | `viager` | 479 | review: merge |
| `oedème` | `œdème` | 424 | review: merge |
| `bourgeoiser` | `bourgeois` | 94 | review: merge |
| `préfèrer` | `préférer` | 435 | review: merge |
| `enquete` | `enquête` | 427 | review: merge |
| `puit` | `puits` | 421 | review: merge |
| `davoir` | `avoir` | 385 | review: merge |
| `paramétré` | `paramétrer` | 26 | review: merge |
| `herbacée` | `herbacé` | 298 | review: merge |
| `proteger` | `protéger` | 24 | review: merge |
| `recuperer` | `récupérer` | 401 | review: merge |
| `viabilisé` | `viabiliser` | 55 | review: merge |
| `bouillanter` | `bouillant` | 2,469 | review: merge |
| `equilibre` | `équilibre` | 628 | review: merge |
| `y’en` | `en` | 386 | review: merge |
| `bil` | `bille` | 654 | review: merge |
| `intègrer` | `intégrer` | 373 | review: merge |
| `abimé` | `abîmer` | 628 | review: merge |
| `poitier` | `poitiers` | 327 | review: merge |
| `privee` | `privé` | 335 | review: merge |
| `buche` | `bûche` | 404 | review: merge |
| `gémettre` | `gémir` | 338 | review: merge |
| `capacit` | `capacité` | 328 | review: merge |
| `seche` | `sec` | 329 | review: merge |
| `infirmiere` | `infirmier` | 265 | review: merge |
| `tole` | `tôle` | 316 | review: merge |
| `textuelle` | `textuel` | 33 | review: merge |
| `insoumise` | `insoumis` | 483 | review: merge |
| `arrivées` | `arrivée` | 87 | review: merge |
| `esseuler` | `esseulé` | 252 | review: merge |
| `eliquide` | `e-liquide` | 389 | review: merge |
| `accus` | `accu` | 628 | review: merge |
| `analys` | `analyse` | 47 | review: merge |
| `vêpre` | `vêpres` | 278 | review: merge |
| `supplementaire` | `supplémentaire` | 333 | review: merge |
| `accraître` | `accroître` | 279 | review: merge |
| `dûe` | `dû` | 295 | review: merge |
| `voyer` | `voir` | 244 | review: merge |
| `lissant` | `lisser` | 90 | review: merge |
| `cace` | `caces` | 233 | review: merge |
| `carriére` | `carrière` | 339 | review: merge |
| `appele` | `appeler` | 267 | review: merge |
| `sytème` | `système` | 250 | review: merge |
| `interieure` | `intérieur` | 219 | review: merge |
| `labellisé` | `labelliser` | 227 | review: merge |
| `directionnelle` | `directionnel` | 259 | review: merge |
| `bétise` | `bêtise` | 244 | review: merge |
| `léloignement` | `éloignement` | 310 | review: merge |
| `netbooks` | `netbook` | 180 | review: merge |
| `feuillus` | `feuillu` | 103 | review: merge |
| `homologuée` | `homologuer` | 76 | review: merge |
| `charnue` | `charnu` | 247 | review: merge |
| `cougars` | `cougar` | 441 | review: merge |
| `nuité` | `nuitée` | 367 | review: merge |
| `majeure` | `majeur` | 81 | review: merge |
| `cylindrer` | `cylindrée` | 101 | review: merge |
| `sacree` | `sacré` | 194 | review: merge |
| `couet` | `couette` | 71 | review: merge |
| `clicker` | `cliquer` | 259 | review: merge |
| `franais` | `français` | 257 | review: merge |
| `oecuménique` | `œcuménique` | 201 | review: merge |
| `externalisé` | `externaliser` | 39 | review: merge |
| `elevé` | `élevé` | 197 | review: merge |
| `lofts` | `loft` | 239 | review: merge |
| `paëlla` | `paella` | 200 | review: merge |
| `superieure` | `supérieur` | 289 | review: merge |
| `connaitra` | `connaître` | 228 | review: merge |
| `pronos` | `prono` | 199 | review: merge |
| `armee` | `armée` | 254 | review: merge |
| `lexploitation` | `exploitation` | 215 | review: merge |
| `decidé` | `décider` | 180 | review: merge |
| `consol` | `console` | 699 | review: merge |
| `oenologie` | `œnologie` | 194 | review: merge |
| `egée` | `égée` | 249 | review: merge |
| `maiplus` | `mai` | 165 | review: merge |
| `charcuterir` | `charcuterie` | 27 | review: merge |
| `touffue` | `touffu` | 226 | review: merge |
| `entrelac` | `entrelacs` | 217 | review: merge |
| `rennaise` | `rennais` | 260 | review: merge |
| `procede` | `procédé` | 235 | review: merge |
| `ahhhh` | `ah` | 196 | review: merge |
| `maraîchère` | `maraîcher` | 369 | review: merge |
| `réunionnaise` | `réunionnais` | 158 | review: merge |
| `basculante` | `basculant` | 130 | review: merge |
| `délurer` | `déluré` | 19 | review: merge |
| `épaissi` | `épaissir` | 166 | review: merge |
| `calmante` | `calmant` | 197 | review: merge |
| `mousquetaires` | `mousquetaire` | 30 | review: merge |
| `vertueuse` | `vertueux` | 48 | review: merge |
| `filé` | `filer` | 164 | review: merge |
| `tangent` | `tangente` | 393 | review: merge |
| `hallucinante` | `hallucinant` | 23 | review: merge |
| `neutrinos` | `neutrino` | 66 | review: merge |
| `bezier` | `béziers` | 182 | review: merge |
| `pergolas` | `pergola` | 377 | review: merge |
| `commentairesaucun` | `commentaire` | 186 | review: merge |
| `exos` | `exo` | 190 | review: merge |
| `switche` | `switch` | 160 | review: merge |
| `punais` | `punaise` | 286 | review: merge |
| `pretexte` | `prétexte` | 190 | review: merge |
| `défait` | `défaire` | 97 | review: merge |
| `brulée` | `brûlé` | 25 | review: merge |
| `mutualisée` | `mutualiser` | 37 | review: merge |
| `carner` | `carné` | 178 | review: merge |
| `autoévaluation` | `auto-évaluation` | 178 | review: merge |
| `communicationplus` | `communication` | 178 | review: merge |
| `lacter` | `lacté` | 100 | review: merge |
| `quete` | `quête` | 192 | review: merge |
| `commetter` | `commettre` | 21 | review: merge |
| `kenyan` | `kényan` | 171 | review: merge |
| `deobtenir` | `obtenir` | 205 | review: merge |
| `metisse` | `métis` | 191 | review: merge |
| `persiller` | `persillé` | 197 | review: merge |
| `accrre` | `accroître` | 42 | review: merge |
| `diapos` | `diapo` | 162 | review: merge |
| `reformation` | `réformation` | 167 | review: merge |
| `affairer` | `affairé` | 134 | review: merge |
| `depasse` | `dépasser` | 160 | review: merge |
| `generalement` | `généralement` | 170 | review: merge |
| `régénérante` | `régénérant` | 41 | review: merge |
| `éléctricité` | `électricité` | 148 | review: merge |
| `indi` | `indie` | 85 | review: merge |
| `oesophage` | `œsophage` | 173 | review: merge |
| `soyeuse` | `soyeux` | 46 | review: merge |
| `stabilisatrice` | `stabilisateur` | 147 | review: merge |
| `webs` | `web` | 140 | review: merge |
| `coutant` | `coûtant` | 161 | review: merge |
| `buggé` | `bugger` | 102 | review: merge |
| `bâteau` | `bateau` | 174 | review: merge |
| `dodue` | `dodu` | 94 | review: merge |
| `fabriquant` | `fabricant` | 151 | review: merge |
| `leve` | `lever` | 166 | review: merge |
| `turbin` | `turbine` | 121 | review: merge |
| `pétal` | `pétale` | 118 | review: merge |
| `antiride` | `antirides` | 145 | review: merge |
| `entretiens` | `entretien` | 50 | review: merge |
| `oenologue` | `œnologue` | 143 | review: merge |
| `scenarii` | `scénario` | 153 | review: merge |
| `booste` | `booster` | 233 | review: merge |
| `imprécise` | `imprécis` | 125 | review: merge |
| `oenotourisme` | `œnotourisme` | 172 | review: merge |
| `nergie` | `énergie` | 150 | review: merge |
| `irréfléchie` | `irréfléchi` | 45 | review: merge |
| `pensee` | `pensée` | 130 | review: merge |
| `restylée` | `restyler` | 27 | review: merge |
| `entrouvrer` | `entrouvrir` | 157 | review: merge |
| `magazin` | `magasin` | 134 | review: merge |
| `dégoutée` | `dégoûté` | 130 | review: merge |
| `malgrés` | `malgré` | 117 | review: merge |
| `veloppement` | `développement` | 144 | review: merge |
| `cagne` | `cagnes-sur-mer` | 135 | review: merge |
| `joignabl` | `joignable` | 99 | review: merge |
| `lenseignement` | `enseignement` | 135 | review: merge |
| `backoffice` | `back-office` | 160 | review: merge |
| `iraquien` | `irakien` | 25 | review: merge |
| `nois` | `noise` | 64 | review: merge |
| `specialisee` | `spécialisé` | 122 | review: merge |
| `arle` | `arles` | 448 | review: merge |
| `gache` | `gâcher` | 130 | review: merge |
| `interpelé` | `interpeller` | 148 | review: merge |
| `multicolor` | `multicolore` | 125 | review: merge |
| `régénèrer` | `régénérer` | 133 | review: merge |
| `égos` | `ego` | 33 | review: merge |
| `biosourcés` | `biosourcé` | 70 | review: merge |
| `enfan` | `enfant` | 188 | review: merge |
| `revele` | `révéler` | 126 | review: merge |
| `fiere` | `fier` | 102 | review: merge |
| `indû` | `indu` | 111 | review: merge |
| `naz` | `naze` | 47 | review: merge |
| `côteaux` | `coteau` | 103 | review: merge |
| `interpeler` | `interpeller` | 142 | review: merge |
| `viter` | `éviter` | 148 | review: merge |
| `magistra` | `magistral` | 136 | review: merge |
| `résiduell` | `résiduel` | 496 | review: merge |
| `entiérement` | `entièrement` | 129 | review: merge |
| `honoré` | `honorer` | 1,323 | review: merge |
| `sect` | `secte` | 124 | review: merge |
| `consensuelle` | `consensuel` | 266 | review: merge |
| `diminuir` | `diminuer` | 372 | review: merge |
| `journe` | `journée` | 114 | review: merge |
| `securisé` | `sécurisé` | 109 | review: merge |
| `bire` | `bit` | 29 | review: merge |
| `entrainée` | `entraîner` | 122 | review: merge |
| `inexpérimenter` | `inexpérimenté` | 243 | review: merge |
| `modificative` | `modificatif` | 39 | review: merge |
| `satanée` | `satané` | 124 | review: merge |
| `caféin` | `caféine` | 250 | review: merge |
| `humidifié` | `humidifier` | 110 | review: merge |
| `notemment` | `notamment` | 132 | review: merge |
| `renvoit` | `renvoyer` | 101 | review: merge |
| `contiguës` | `contigu` | 112 | review: merge |
| `intéraction` | `interaction` | 116 | review: merge |
| `secréter` | `sécréter` | 119 | review: merge |
| `intéractif` | `interactif` | 113 | review: merge |
| `paillett` | `paillette` | 194 | review: merge |
| `regie` | `régie` | 117 | review: merge |
| `tryptique` | `triptyque` | 107 | review: merge |
| `affaiblisser` | `affaiblir` | 103 | review: merge |
| `drafté` | `drafter` | 102 | review: merge |
| `medaille` | `médaille` | 99 | review: merge |
| `tranger` | `étranger` | 88 | review: merge |
| `fonctionalité` | `fonctionnalité` | 157 | review: merge |
| `linstallation` | `installation` | 112 | review: merge |
| `rieuse` | `rieur` | 80 | review: merge |
| `épaissie` | `épaissir` | 79 | review: merge |
| `envoit` | `envoyer` | 117 | review: merge |
| `pencer` | `penny` | 119 | review: merge |
| `quatrieme` | `quatrième` | 125 | review: merge |
| `vectorielle` | `vectoriel` | 443 | review: merge |
| `buccale` | `buccal` | 171 | review: merge |
| `detent` | `détente` | 121 | review: merge |
| `prophete` | `prophète` | 108 | review: merge |
| `carrée` | `carré` | 284 | review: merge |
| `daccès` | `accès` | 93 | review: merge |
| `gachette` | `gâchette` | 96 | review: merge |
| `lévolution` | `évolution` | 102 | review: merge |
| `poreuse` | `poreux` | 121 | review: merge |
| `rgion` | `région` | 108 | review: merge |
| `endocrin` | `endocrine` | 25 | review: merge |
| `lavenir` | `avenir` | 102 | review: merge |
| `millieu` | `milieu` | 98 | review: merge |
| `phenomene` | `phénomène` | 110 | review: merge |
| `régéner` | `régénérer` | 248 | review: merge |
| `séparement` | `séparément` | 94 | review: merge |
| `édenter` | `édenté` | 77 | review: merge |
| `briocher` | `brioché` | 109 | review: merge |
| `dictat` | `diktat` | 106 | review: merge |
| `fourchue` | `fourchu` | 36 | review: merge |
| `redirigeant` | `rediriger` | 110 | review: merge |
| `adaptateurs` | `adaptateur` | 24 | review: merge |
| `cloturé` | `clôturer` | 89 | review: merge |
| `depui` | `depuis` | 98 | review: merge |
| `ramollisser` | `ramollir` | 152 | review: merge |
| `traversé` | `traverser` | 123 | review: merge |
| `accs` | `accès` | 98 | review: merge |
| `fastidieuse` | `fastidieux` | 52 | review: merge |
| `loffre` | `offre` | 91 | review: merge |
| `nervurer` | `nervuré` | 93 | review: merge |
| `possibilitée` | `possibilité` | 85 | review: merge |
| `recupere` | `récupérer` | 101 | review: merge |
| `batisse` | `bâtisse` | 111 | review: merge |
| `corol` | `corolle` | 35 | review: merge |
| `eteint` | `éteint` | 113 | review: merge |
| `lextérieur` | `extérieur` | 90 | review: merge |
| `nourricière` | `nourricier` | 108 | review: merge |
| `profe` | `prof` | 95 | review: merge |
| `tournee` | `tournée` | 98 | review: merge |
| `configs` | `config` | 95 | review: merge |
| `imprimant` | `imprimante` | 2,572 | review: merge |
| `prudentielle` | `prudentiel` | 104 | review: merge |
| `santéplus` | `santé` | 105 | review: merge |
| `zèbres` | `zèbre` | 77 | review: merge |
| `chromée` | `chromé` | 50 | review: merge |
| `lateraux` | `latéral` | 76 | review: merge |
| `observant` | `observer` | 126 | review: merge |
| `ressourir` | `ressortir` | 34 | review: merge |
| `velue` | `velu` | 89 | review: merge |
| `deuxplus` | `deux` | 94 | review: merge |
| `jaimer` | `aimer` | 36 | review: merge |
| `alyah` | `aliyah` | 83 | review: merge |
| `carosserie` | `carrosserie` | 80 | review: merge |
| `ecrits` | `écrit` | 118 | review: merge |
| `maill` | `maille` | 21 | review: merge |
| `brulées` | `brûlé` | 46 | review: merge |
| `matche` | `matcher` | 64 | review: merge |
| `parallele` | `parallèle` | 143 | review: merge |
| `pédigrée` | `pedigree` | 41 | review: merge |
| `ultralégère` | `ultra-léger` | 34 | review: merge |
| `renovee` | `rénover` | 70 | review: merge |
| `banlieu` | `banlieue` | 84 | review: merge |
| `conduit` | `conduire` | 236 | review: merge |
| `difformer` | `difforme` | 21 | review: merge |
| `relèver` | `relever` | 87 | review: merge |
| `condensateurs` | `condensateur` | 119 | review: merge |
| `debile` | `débile` | 89 | review: merge |
| `excelent` | `excellent` | 82 | review: merge |
| `pecheur` | `pêcheur` | 88 | review: merge |
| `shaders` | `shader` | 21 | review: merge |
| `aras` | `ara` | 31 | review: merge |
| `créér` | `créer` | 87 | review: merge |
| `lambri` | `lambris` | 107 | review: merge |
| `poteaux` | `poteau` | 97 | review: merge |
| `yahourt` | `yaourt` | 85 | review: merge |
| `aujoud'hui` | `aujourd'hui` | 76 | review: merge |
| `fêle` | `fêler` | 55 | review: merge |
| `lâme` | `âme` | 69 | review: merge |
| `normandi` | `normandie` | 66 | review: merge |
| `preferé` | `préféré` | 79 | review: merge |
| `vynil` | `vinyle` | 72 | review: merge |
| `exiguë` | `exigu` | 51 | review: merge |
| `merki` | `merci` | 62 | review: merge |
| `traver` | `travée` | 37 | review: merge |
| `véner` | `vénérer` | 79 | review: merge |
| `beure` | `beurre` | 65 | review: merge |
| `crêche` | `crèche` | 73 | review: merge |
| `galèrer` | `galérer` | 63 | review: merge |
| `éclairante` | `éclairant` | 60 | review: merge |
| `arrète` | `arrêter` | 76 | review: merge |
| `catgorie` | `catégorie` | 73 | review: merge |
| `heuresement` | `heureusement` | 87 | review: merge |
| `lieder` | `lied` | 78 | review: merge |
| `magistrale` | `magistral` | 97 | review: merge |
| `nexiste` | `exister` | 69 | review: merge |
| `pouquoi` | `pourquoi` | 85 | review: merge |
| `designe` | `désigner` | 86 | review: merge |
| `détude` | `étude` | 93 | review: merge |
| `faît` | `faire` | 358 | review: merge |
| `lancéolée` | `lancéolé` | 50 | review: merge |
| `modele` | `modèle` | 10,161 | review: merge |
| `gout` | `goût` | 4,738 | review: merge |
| `startup` | `start-up` | 1,971 | review: merge |
| `ete` | `être` | 4,737 | review: merge |
| `telecharger` | `télécharger` | 4,369 | review: merge |
| `sophistiquer` | `sophistiqué` | 1,576 | review: merge |
| `remuant` | `remuer` | 3,090 | review: merge |
| `cable` | `câble` | 3,114 | review: merge |
| `compacte` | `compact` | 3,201 | review: merge |
| `tél` | `téléphone` | 2,503 | review: merge |
| `réf` | `référence` | 2,323 | review: merge |
| `nest` | `être` | 2,225 | review: merge |
| `interet` | `intérêt` | 2,765 | review: merge |
| `annee` | `année` | 2,331 | review: merge |
| `shirt` | `t-shirt` | 2,252 | review: merge |
| `rez` | `rez-de-chaussée` | 977 | review: merge |
| `aciduler` | `acidulé` | 1,525 | review: merge |
| `controle` | `contrôle` | 1,816 | review: merge |
| `dim` | `dimanche` | 1,714 | review: merge |
| `interessant` | `intéressant` | 1,746 | review: merge |
| `ame` | `âme` | 1,385 | review: merge |
| `devi` | `devis` | 160 | review: merge |
| `préchauffé` | `préchauffer` | 972 | review: merge |
| `parceque` | `parce que` | 1,202 | review: merge |
| `hypertext` | `hypertexte` | 1,117 | review: merge |
| `cosmo` | `cosmos` | 1,068 | review: merge |
| `semel` | `semelle` | 3,107 | review: merge |
| `liens` | `lien` | 690 | review: merge |
| `déchetterie` | `déchèterie` | 1,083 | review: merge |
| `trs` | `très` | 991 | review: merge |
| `egalité` | `égalité` | 927 | review: merge |
| `equateur` | `équateur` | 31 | review: merge |
| `chakras` | `chakra` | 53 | review: merge |
| `loulous` | `loulou` | 303 | review: merge |
| `arret` | `arrêt` | 862 | review: merge |
| `consoles` | `console` | 905 | review: merge |
| `regle` | `règle` | 824 | review: merge |
| `periode` | `période` | 881 | review: merge |
| `géni` | `génie` | 25 | review: merge |
| `completement` | `complètement` | 763 | review: merge |
| `cur` | `cœur` | 770 | review: merge |
| `memoire` | `mémoire` | 890 | review: merge |
| `slt` | `salut` | 671 | review: merge |
| `wallonne` | `wallon` | 286 | review: merge |
| `bordeau` | `bordeaux` | 924 | review: merge |
| `interagissent` | `interagir` | 813 | review: merge |
| `inserer` | `insérer` | 864 | review: merge |
| `ardre` | `ardu` | 269 | review: merge |
| `bruxelle` | `bruxelles` | 573 | review: merge |
| `résiner` | `résine` | 329 | review: merge |
| `etalez` | `étaler` | 586 | review: merge |
| `ciotat` | `la ciotat` | 585 | review: merge |
| `entête` | `en-tête` | 584 | review: merge |
| `tarbe` | `tarbes` | 403 | review: merge |
| `violett` | `violet` | 273 | review: merge |
| `mouvementer` | `mouvementé` | 60 | review: merge |
| `désaffecter` | `désaffecté` | 445 | review: merge |
| `susmentionner` | `susmentionné` | 596 | review: merge |
| `electricite` | `électricité` | 452 | review: merge |
| `complementaire` | `complémentaire` | 577 | review: merge |
| `performante` | `performant` | 3,463 | review: merge |
| `escarper` | `escarpé` | 321 | review: merge |
| `eventuellement` | `éventuellement` | 347 | review: merge |
| `drager` | `dragée` | 255 | review: merge |
| `riviere` | `rivière` | 78 | review: merge |
| `lautre` | `autre` | 458 | review: merge |
| `gerer` | `gérer` | 445 | review: merge |
| `abeil` | `abeille` | 24 | review: merge |
| `protéiner` | `protéiné` | 269 | review: merge |
| `evènement` | `événement` | 496 | review: merge |
| `pointre` | `pointu` | 355 | review: merge |
| `cen` | `cens` | 460 | review: merge |
| `liberte` | `liberté` | 424 | review: merge |
| `béta` | `bêta` | 381 | review: merge |
| `reglage` | `réglage` | 365 | review: merge |
| `rabatter` | `rabattre` | 306 | review: merge |
| `gouté` | `goûter` | 386 | review: merge |
| `elément` | `élément` | 893 | review: merge |
| `boostez` | `booster` | 396 | review: merge |
| `croute` | `croûte` | 505 | review: merge |
| `couder` | `coudé` | 365 | review: merge |
| `nanoparticules` | `nanoparticule` | 301 | review: merge |
| `thermale` | `thermal` | 120 | review: merge |
| `insoupçonner` | `insoupçonné` | 368 | review: merge |
| `lensemble` | `ensemble` | 352 | review: merge |
| `mixe` | `mixer` | 317 | review: merge |
| `propriete` | `propriété` | 315 | review: merge |
| `éléctrique` | `électrique` | 344 | review: merge |
| `charent` | `charente` | 646 | review: merge |
| `défendue` | `défendre` | 392 | review: merge |
| `compos` | `compo` | 292 | review: merge |
| `honnete` | `honnête` | 297 | review: merge |
| `résonnance` | `résonance` | 387 | review: merge |
| `intercommunale` | `intercommunal` | 397 | review: merge |
| `marginale` | `marginal` | 93 | review: merge |
| `voute` | `voûte` | 333 | review: merge |
| `amincisser` | `amincir` | 242 | review: merge |
| `régle` | `règle` | 354 | review: merge |
| `batiment` | `bâtiment` | 317 | review: merge |
| `niker` | `niquer` | 274 | review: merge |
| `esperant` | `espérer` | 287 | review: merge |
| `impressionant` | `impressionnant` | 305 | review: merge |
| `qqun` | `quelqu'un` | 289 | review: merge |
| `millefeuille` | `mille-feuille` | 327 | review: merge |
| `jsuis` | `être` | 368 | review: merge |
| `garnissez` | `garnir` | 319 | review: merge |
| `typer` | `typé` | 266 | review: merge |
| `ménopauser` | `ménopausé` | 122 | review: merge |
| `qqs` | `quelque` | 320 | review: merge |
| `audité` | `auditer` | 161 | review: merge |
| `cranberrie` | `cranberry` | 302 | review: merge |
| `extrèmement` | `extrêmement` | 288 | review: merge |
| `fidele` | `fidèle` | 298 | review: merge |
| `completer` | `compléter` | 320 | review: merge |
| `louvière` | `la louvière` | 283 | review: merge |
| `premiére` | `premier` | 282 | review: merge |
| `majoré` | `majorer` | 87 | review: merge |
| `cingler` | `cinglé` | 50 | review: merge |
| `biensûr` | `bien sûr` | 284 | review: merge |
| `westerns` | `western` | 216 | review: merge |
| `etrangere` | `étranger` | 188 | review: merge |
| `caracteristique` | `caractéristique` | 267 | review: merge |
| `astreint` | `astreinte` | 821 | review: merge |
| `finie` | `fini` | 230 | review: merge |
| `camps` | `camp` | 267 | review: merge |
| `condos` | `condo` | 444 | review: merge |
| `ètre` | `être` | 260 | review: merge |
| `stéréotyper` | `stéréotypé` | 174 | review: merge |
| `japonnais` | `japonais` | 246 | review: merge |
| `collegue` | `collègue` | 252 | review: merge |
| `israelien` | `israélien` | 236 | review: merge |
| `proteine` | `protéine` | 206 | review: merge |
| `blotti` | `blottir` | 225 | review: merge |
| `pep's` | `peps` | 233 | review: merge |
| `etendue` | `étendue` | 210 | review: merge |
| `poilue` | `poilu` | 324 | review: merge |
| `permi` | `permis` | 212 | review: merge |
| `paque` | `pâques` | 154 | review: merge |
| `diametre` | `diamètre` | 272 | review: merge |
| `embouts` | `embout` | 97 | review: merge |
| `fleche` | `flèche` | 237 | review: merge |
| `préposer` | `préposé` | 269 | review: merge |
| `perturbateurs` | `perturbateur` | 33 | review: merge |
| `aaaah` | `ah` | 242 | review: merge |
| `moder` | `mode` | 624 | review: merge |
| `virile` | `viril` | 244 | review: merge |
| `reduit` | `réduire` | 368 | review: merge |
| `baptème` | `baptême` | 203 | review: merge |
| `evaluez` | `évaluer` | 199 | review: merge |
| `légérement` | `légèrement` | 201 | review: merge |
| `arreté` | `arrêter` | 219 | review: merge |
| `séléction` | `sélection` | 213 | review: merge |
| `inconsidérer` | `inconsidéré` | 83 | review: merge |
| `biomédicale` | `biomédical` | 230 | review: merge |
| `pélerinage` | `pèlerinage` | 195 | review: merge |
| `differentes` | `différent` | 112 | review: merge |
| `inopiner` | `inopiné` | 328 | review: merge |
| `souks` | `souk` | 277 | review: merge |
| `doseuse` | `doseur` | 161 | review: merge |
| `epice` | `épice` | 167 | review: merge |
| `passée` | `passé` | 381 | review: merge |
| `clignote` | `clignoter` | 179 | review: merge |
| `mollahs` | `mollah` | 238 | review: merge |
| `srie` | `série` | 237 | review: merge |
| `fesait` | `faire` | 175 | review: merge |
| `réhaussé` | `rehausser` | 213 | review: merge |
| `malagasy` | `malgache` | 180 | review: merge |
| `pére` | `père` | 203 | review: merge |
| `pasti` | `pastis` | 252 | review: merge |
| `telecharge` | `télécharger` | 218 | review: merge |
| `référente` | `référent` | 147 | review: merge |
| `abimées` | `abîmer` | 188 | review: merge |
| `bouillier` | `bouillir` | 21 | review: merge |
| `tiercer` | `tiercé` | 60 | review: merge |
| `platforme` | `plateforme` | 161 | review: merge |
| `pointiller` | `pointillé` | 81 | review: merge |
| `frelater` | `frelaté` | 158 | review: merge |
| `ingéré` | `ingérer` | 275 | review: merge |
| `realite` | `réalité` | 202 | review: merge |
| `agees` | `âgé` | 214 | review: merge |
| `ambiguité` | `ambiguïté` | 182 | review: merge |
| `fetichiste` | `fétichiste` | 169 | review: merge |
| `méditerrané` | `méditerranée` | 104 | review: merge |
| `succé` | `succès` | 346 | review: merge |
| `mystere` | `mystère` | 201 | review: merge |
| `steack` | `steak` | 178 | review: merge |
| `bétisier` | `bêtisier` | 143 | review: merge |
| `conomique` | `économique` | 170 | review: merge |
| `levre` | `lèvre` | 160 | review: merge |
| `vertue` | `vertu` | 160 | review: merge |
| `lusine` | `usine` | 226 | review: merge |
| `adjugé` | `adjuger` | 59 | review: merge |
| `dégoutant` | `dégoûtant` | 146 | review: merge |
| `rééquilibre` | `rééquilibrer` | 150 | review: merge |
| `niquel` | `nickel` | 162 | review: merge |
| `plexiglass` | `plexiglas` | 171 | review: merge |
| `appart'hôtel` | `apparthôtel` | 118 | review: merge |
| `congre` | `congrès` | 122 | review: merge |
| `dodre` | `dodu` | 64 | review: merge |
| `régier` | `régie` | 32 | review: merge |
| `tude` | `étude` | 262 | review: merge |
| `devs` | `dev` | 57 | review: merge |
| `crepe` | `crêpe` | 159 | review: merge |
| `lectrique` | `électrique` | 133 | review: merge |
| `stresse` | `stresser` | 154 | review: merge |
| `y’avait` | `avoir` | 195 | review: merge |
| `cuisante` | `cuisant` | 22 | review: merge |
| `pourait` | `pouvoir` | 25 | review: merge |
| `switchs` | `switch` | 69 | review: merge |
| `fouilli` | `fouillis` | 303 | review: merge |
| `oblongue` | `oblong` | 163 | review: merge |
| `caline` | `câlin` | 157 | review: merge |
| `trèèèès` | `très` | 150 | review: merge |
| `developpé` | `développer` | 159 | review: merge |
| `lecher` | `lécher` | 170 | review: merge |
| `satisfaite` | `satisfait` | 170 | review: merge |
| `invaincue` | `invaincu` | 64 | review: merge |
| `spiraler` | `spiralé` | 62 | review: merge |
| `passionant` | `passionnant` | 148 | review: merge |
| `impressionnist` | `impressionniste` | 134 | review: merge |
| `possèder` | `posséder` | 152 | review: merge |
| `volaier` | `voler` | 182 | review: merge |
| `futer` | `futé` | 50 | review: merge |
| `parcequ'il` | `parce que` | 139 | review: merge |
| `reservez` | `réserver` | 141 | review: merge |
| `jav` | `avoir` | 38 | review: merge |
| `aurevoir` | `au revoir` | 152 | review: merge |
| `rétrécit` | `rétrécir` | 131 | review: merge |
| `ballader` | `balader` | 135 | review: merge |
| `maures` | `maure` | 69 | review: merge |
| `dinos` | `dino` | 56 | review: merge |
| `voyanter` | `voyant` | 22 | review: merge |
| `règlementé` | `réglementé` | 136 | review: merge |
| `broie` | `broyer` | 89 | review: merge |
| `chataigne` | `châtaigne` | 147 | review: merge |
| `exeptionnel` | `exceptionnel` | 142 | review: merge |
| `surpriser` | `surprise` | 190 | review: merge |
| `vinyls` | `vinyle` | 115 | review: merge |
| `bux` | `buse` | 141 | review: merge |
| `durgence` | `urgence` | 83 | review: merge |
| `javais` | `avoir` | 242 | review: merge |
| `bienêtre` | `bien-être` | 130 | review: merge |
| `satinée` | `satiné` | 40 | review: merge |
| `bodys` | `body` | 135 | review: merge |
| `deroulent` | `dérouler` | 163 | review: merge |
| `insoumi` | `insoumis` | 360 | review: merge |
| `sincerement` | `sincèrement` | 119 | review: merge |
| `dangeureux` | `dangereux` | 129 | review: merge |
| `intrieur` | `intérieur` | 107 | review: merge |
| `bidirectionnelle` | `bidirectionnel` | 127 | review: merge |
| `met` | `mets` | 1,409 | review: merge |
| `problme` | `problème` | 131 | review: merge |
| `bermudas` | `bermuda` | 57 | review: merge |
| `constitutive` | `constitutif` | 277 | review: merge |
| `nième` | `énième` | 143 | review: merge |
| `semiconducteur` | `semi-conducteur` | 125 | review: merge |
| `dâge` | `âge` | 134 | review: merge |
| `invendre` | `invendu` | 72 | review: merge |
| `mitaines` | `mitaine` | 19 | review: merge |
| `convivia` | `convivial` | 403 | review: merge |
| `enjambee` | `enjambée` | 170 | review: merge |
| `métalique` | `métallique` | 120 | review: merge |
| `scanners` | `scanner` | 40 | review: merge |
| `abscon` | `abscons` | 140 | review: merge |
| `colere` | `colère` | 123 | review: merge |
| `lesprit` | `esprit` | 114 | review: merge |
| `terasse` | `terrasse` | 116 | review: merge |
| `dassurance` | `assurance` | 148 | review: merge |
| `esotérisme` | `ésotérisme` | 97 | review: merge |
| `jaimerais` | `aimer` | 120 | review: merge |
| `arriére` | `arrière` | 112 | review: merge |
| `chane` | `chaîne` | 97 | review: merge |
| `méditerrannée` | `méditerranée` | 124 | review: merge |
| `patché` | `patcher` | 48 | review: merge |
| `transvers` | `transverse` | 170 | review: merge |
| `banniere` | `bannière` | 101 | review: merge |
| `surteintées` | `surteinté` | 24 | review: merge |
| `étourdisser` | `étourdir` | 52 | review: merge |
| `conomie` | `économie` | 110 | review: merge |
| `estheticien` | `esthéticien` | 148 | review: merge |
| `glycérin` | `glycérine` | 49 | review: merge |
| `certifiante` | `certifiant` | 165 | review: merge |
| `grimaçer` | `grimacer` | 57 | review: merge |
| `écrite` | `écrit` | 120 | review: merge |
| `estompe` | `estomper` | 44 | review: merge |
| `géné` | `gêné` | 124 | review: merge |
| `minoré` | `minorer` | 106 | review: merge |
| `réinventé` | `réinventer` | 39 | review: merge |
| `caissiere` | `caissier` | 150 | review: merge |
| `férus` | `féru` | 19 | review: merge |
| `lassurance` | `assurance` | 118 | review: merge |
| `irland` | `irlande` | 64 | review: merge |
| `sexie` | `sexy` | 110 | review: merge |
| `accélerer` | `accélérer` | 105 | review: merge |
| `bonsaïs` | `bonsaï` | 50 | review: merge |
| `comprime` | `comprimé` | 134 | review: merge |
| `hortensias` | `hortensia` | 237 | review: merge |
| `maitrisés` | `maîtriser` | 99 | review: merge |
| `poussiere` | `poussière` | 108 | review: merge |
| `impéccable` | `impeccable` | 41 | review: merge |
| `specialis` | `spécialisé` | 181 | review: merge |
| `venimeuse` | `venimeux` | 63 | review: merge |
| `bradé` | `brader` | 53 | review: merge |
| `invaincus` | `invaincu` | 154 | review: merge |
| `q'un` | `qu'un` | 100 | review: merge |
| `adooooore` | `adorer` | 106 | review: merge |
| `châtaigner` | `châtaignier` | 73 | review: merge |
| `lunion` | `union` | 92 | review: merge |
| `préremplie` | `préremplir` | 99 | review: merge |
| `genevoiser` | `genevois` | 24 | review: merge |
| `reveler` | `révéler` | 104 | review: merge |
| `tempos` | `tempo` | 90 | review: merge |
| `entrees` | `entrée` | 90 | review: merge |
| `persone` | `personne` | 117 | review: merge |
| `raviolir` | `ravioli` | 67 | review: merge |
| `tempete` | `tempête` | 87 | review: merge |
| `béate` | `béat` | 77 | review: merge |
| `dactif` | `actif` | 86 | review: merge |
| `linfluence` | `influence` | 97 | review: merge |
| `partieplus` | `partie` | 102 | review: merge |
| `sardin` | `sardine` | 1,012 | review: merge |
| `abyssale` | `abyssal` | 70 | review: merge |
| `d'autant` | `autant` | 154 | review: merge |
| `eloigne` | `éloigner` | 100 | review: merge |
| `linternational` | `international` | 65 | review: merge |
| `masterclasse` | `masterclass` | 104 | review: merge |
| `reçevoir` | `recevoir` | 91 | review: merge |
| `éléction` | `élection` | 106 | review: merge |
| `consentante` | `consentant` | 33 | review: merge |
| `flotille` | `flottille` | 67 | review: merge |
| `prelevement` | `prélèvement` | 82 | review: merge |
| `zelande` | `nouvelle-zélande` | 119 | review: merge |
| `beug` | `bug` | 89 | review: merge |
| `connaisance` | `connaissance` | 86 | review: merge |
| `interprete` | `interprète` | 87 | review: merge |
| `loedème` | `œdème` | 110 | review: merge |
| `milleraie` | `milleraies` | 132 | review: merge |
| `charlott` | `charlotte` | 87 | review: merge |
| `evadez` | `évader` | 85 | review: merge |
| `fluos` | `fluo` | 120 | review: merge |
| `lamélioration` | `amélioration` | 85 | review: merge |
| `meileur` | `meilleur` | 89 | review: merge |
| `resumé` | `résumé` | 80 | review: merge |
| `éblouie` | `éblouir` | 38 | review: merge |
| `conjure` | `conjurer` | 20 | review: merge |
| `impecable` | `impeccable` | 80 | review: merge |
| `obsidien` | `obsidienne` | 80 | review: merge |
| `prennez` | `prendre` | 93 | review: merge |
| `véridic` | `véridique` | 102 | review: merge |
| `ête` | `être` | 78 | review: merge |
| `fet` | `fête` | 132 | review: merge |
| `renaisser` | `renaître` | 57 | review: merge |
| `sociéte` | `société` | 84 | review: merge |
| `antitabac` | `anti-tabac` | 91 | review: merge |
| `clémenti` | `clémentine` | 93 | review: merge |
| `daide` | `aide` | 77 | review: merge |
| `dégoutter` | `dégoûter` | 71 | review: merge |
| `gloup` | `gloups` | 72 | review: merge |
| `procés` | `procès` | 23 | review: merge |
| `cathédral` | `cathédrale` | 74 | review: merge |
| `degivrant` | `dégivrant` | 60 | review: merge |
| `etendez` | `étendre` | 75 | review: merge |
| `ligner` | `ligné` | 77 | review: merge |
| `maniére` | `manière` | 95 | review: merge |
| `siglée` | `siglé` | 57 | review: merge |
| `ceder` | `céder` | 87 | review: merge |
| `consistante` | `consistant` | 66 | review: merge |
| `fluette` | `fluet` | 47 | review: merge |
| `lartiste` | `artiste` | 68 | review: merge |
| `ficher` | `fiche` | 17,606 | review: merge |
| `y'a` | `il y a` | 7,190 | review: merge |
| `dun` | `un` | 3,486 | review: merge |
| `tags` | `tag` | 4,077 | review: merge |
| `exter` | `externe` | 32 | review: merge |
| `çà` | `ça` | 4,486 | review: merge |
| `boeuf` | `bœuf` | 3,897 | review: merge |
| `etes` | `être` | 1,680 | review: merge |
| `livres` | `livre` | 379 | review: merge |
| `interieur` | `intérieur` | 3,612 | review: merge |
| `climatiser` | `climatisé` | 3,268 | review: merge |
| `éd` | `édition` | 3,549 | review: merge |
| `bcp` | `beaucoup` | 2,903 | review: merge |
| `laquer` | `laqué` | 1,143 | review: merge |
| `inconnue` | `inconnu` | 91 | review: merge |
| `téléviser` | `télévisé` | 73 | review: merge |
| `règlementation` | `réglementation` | 504 | review: merge |
| `retrouvaille` | `retrouvailles` | 91 | review: merge |
| `bebe` | `bébé` | 1,706 | review: merge |
| `ref` | `référence` | 1,663 | review: merge |
| `ecoutez` | `écouter` | 1,474 | review: merge |
| `ayant` | `avoir` | 1,400 | review: merge |
| `ecoles` | `école` | 231 | review: merge |
| `dure` | `durer` | 171 | review: merge |
| `pâtissière` | `pâtissier` | 1,473 | review: merge |
| `gamers` | `gamer` | 1,165 | review: merge |
| `ainé` | `aîné` | 547 | review: merge |
| `bla` | `blabla` | 1,010 | review: merge |
| `médicaliser` | `médicalisé` | 998 | review: merge |
| `arriere` | `arrière` | 869 | review: merge |
| `mme` | `madame` | 979 | review: merge |
| `préciter` | `précité` | 1,328 | review: merge |
| `lun` | `lundi` | 940 | review: merge |
| `ajourer` | `ajouré` | 612 | review: merge |
| `réfléchisser` | `réfléchir` | 33 | review: merge |
| `etant` | `être` | 1,449 | review: merge |
| `prédéfinis` | `prédéfini` | 32 | review: merge |
| `imparti` | `impartir` | 817 | review: merge |
| `activite` | `activité` | 1,084 | review: merge |
| `mure` | `mûre` | 466 | review: merge |
| `sinu` | `sinus` | 939 | review: merge |
| `chin` | `chine` | 170 | review: merge |
| `vole` | `voler` | 30 | review: merge |
| `menage` | `ménage` | 907 | review: merge |
| `ilot` | `îlot` | 774 | review: merge |
| `calin` | `câlin` | 670 | review: merge |
| `frere` | `frère` | 926 | review: merge |
| `téléchargeant` | `télécharger` | 823 | review: merge |
| `referencement` | `référencement` | 658 | review: merge |
| `croît` | `croître` | 239 | review: merge |
| `iri` | `iris` | 260 | review: merge |
| `tro` | `trop` | 597 | review: merge |
| `prépayer` | `prépayé` | 751 | review: merge |
| `entreprenariat` | `entrepreneuriat` | 754 | review: merge |
| `chere` | `cher` | 593 | review: merge |
| `inutiliser` | `inutilisé` | 540 | review: merge |
| `ptite` | `petit` | 660 | review: merge |
| `bix` | `bise` | 29 | review: merge |
| `mds` | `milliard` | 725 | review: merge |
| `aigue` | `aigu` | 608 | review: merge |
| `ta` | `te` | 88 | review: merge |
| `etage` | `étage` | 601 | review: merge |
| `immobiliere` | `immobilier` | 391 | review: merge |
| `réédité` | `rééditer` | 201 | review: merge |
| `aboutie` | `abouti` | 512 | review: merge |
| `farcis` | `farci` | 357 | review: merge |
| `vou` | `vous` | 590 | review: merge |
| `tjrs` | `toujours` | 626 | review: merge |
| `etrange` | `étrange` | 494 | review: merge |
| `plusieur` | `plusieurs` | 514 | review: merge |
| `remonté` | `remontée` | 3,366 | review: merge |
| `associative` | `associatif` | 272 | review: merge |
| `garnis` | `garni` | 222 | review: merge |
| `airbags` | `airbag` | 465 | review: merge |
| `feutrer` | `feutré` | 769 | review: merge |
| `eleve` | `élève` | 646 | review: merge |
| `optionnelle` | `optionnel` | 65 | review: merge |
| `chene` | `chêne` | 385 | review: merge |
| `héro` | `héros` | 533 | review: merge |
| `popup` | `pop-up` | 499 | review: merge |
| `planete` | `planète` | 451 | review: merge |
| `integrer` | `intégrer` | 557 | review: merge |
| `susviser` | `susvisé` | 332 | review: merge |
| `arrondie` | `arrondi` | 758 | review: merge |
| `esthetique` | `esthétique` | 486 | review: merge |
| `viel` | `vieux` | 226 | review: merge |
| `maitrisez` | `maîtriser` | 469 | review: merge |
| `privée` | `privé` | 344 | review: merge |
| `proprietaire` | `propriétaire` | 401 | review: merge |
| `hachez` | `hacher` | 445 | review: merge |
| `tonde` | `tondre` | 44 | review: merge |
| `crustacer` | `crustacé` | 462 | review: merge |
| `nitrates` | `nitrate` | 39 | review: merge |
| `interressant` | `intéressant` | 397 | review: merge |
| `apparaitra` | `apparaître` | 390 | review: merge |
| `sureté` | `sûreté` | 439 | review: merge |
| `chais` | `chai` | 446 | review: merge |
| `loges` | `loge` | 428 | review: merge |
| `transistors` | `transistor` | 392 | review: merge |
| `intuitive` | `intuitif` | 672 | review: merge |
| `genevoise` | `genevois` | 138 | review: merge |
| `débil` | `débile` | 571 | review: merge |
| `couli` | `coulis` | 933 | review: merge |
| `particulierement` | `particulièrement` | 384 | review: merge |
| `maitrisé` | `maîtriser` | 58 | review: merge |
| `salvatrice` | `salvateur` | 325 | review: merge |
| `prud’hommes` | `prud'homme` | 269 | review: merge |
| `ouvr` | `ouvrir` | 393 | review: merge |
| `fol` | `fou` | 382 | review: merge |
| `pétillante` | `pétillant` | 244 | review: merge |
| `quun` | `que` | 381 | review: merge |
| `implémenté` | `implémenter` | 56 | review: merge |
| `scénarisé` | `scénariser` | 99 | review: merge |
| `mobilhome` | `mobil-home` | 395 | review: merge |
| `merite` | `mériter` | 336 | review: merge |
| `atteinter` | `atteinte` | 215 | review: merge |
| `applicative` | `applicatif` | 88 | review: merge |
| `musquer` | `musqué` | 415 | review: merge |
| `bayon` | `bayonne` | 295 | review: merge |
| `bisousrépondresupprimer` | `bisou` | 289 | review: merge |
| `arrangeer` | `arrangeant` | 180 | review: merge |
| `règler` | `régler` | 182 | review: merge |
| `farcier` | `farcir` | 262 | review: merge |
| `luminaires` | `luminaire` | 362 | review: merge |
| `vile` | `vil` | 281 | review: merge |
| `mariee` | `marié` | 301 | review: merge |
| `méme` | `même` | 295 | review: merge |
| `vaniller` | `vanillé` | 213 | review: merge |
| `badigeonnez` | `badigeonner` | 327 | review: merge |
| `câest` | `être` | 372 | review: merge |
| `votes` | `vote` | 256 | review: merge |
| `garon` | `garonne` | 324 | review: merge |
| `circonstancier` | `circonstancié` | 203 | review: merge |
| `dejà` | `déjà` | 312 | review: merge |
| `rigolote` | `rigolo` | 348 | review: merge |
| `clibataire` | `célibataire` | 314 | review: merge |
| `espece` | `espèce` | 309 | review: merge |
| `alor` | `alors` | 251 | review: merge |
| `azoter` | `azoté` | 289 | review: merge |
| `gere` | `gérer` | 278 | review: merge |
| `creche` | `crèche` | 290 | review: merge |
| `executer` | `exécuter` | 279 | review: merge |
| `rancoeur` | `rancœur` | 278 | review: merge |
| `crai` | `craie` | 87 | review: merge |
| `parametre` | `paramètre` | 256 | review: merge |
| `luy` | `lui` | 329 | review: merge |
| `piétonner` | `piéton` | 44 | review: merge |
| `lart` | `art` | 240 | review: merge |
| `merçi` | `merci` | 227 | review: merge |
| `échalotte` | `échalote` | 215 | review: merge |
| `invétérer` | `invétéré` | 60 | review: merge |
| `fuschia` | `fuchsia` | 246 | review: merge |
| `possiblité` | `possibilité` | 250 | review: merge |
| `verite` | `vérité` | 249 | review: merge |
| `dépiter` | `dépité` | 166 | review: merge |
| `dutilisation` | `utilisation` | 209 | review: merge |
| `içi` | `ici` | 226 | review: merge |
| `flute` | `flûte` | 303 | review: merge |
| `résidre` | `résidu` | 133 | review: merge |
| `toros` | `toro` | 45 | review: merge |
| `mchoire` | `mâchoire` | 265 | review: merge |
| `reellement` | `réellement` | 225 | review: merge |
| `assoc` | `association` | 207 | review: merge |
| `interresse` | `intéresser` | 202 | review: merge |
| `immatriculée` | `immatriculer` | 39 | review: merge |
| `grce` | `grâce` | 235 | review: merge |
| `ascenceur` | `ascenseur` | 189 | review: merge |
| `enchanteresse` | `enchanteur` | 153 | review: merge |
| `portee` | `portée` | 193 | review: merge |
| `biere` | `bière` | 233 | review: merge |
| `fortes` | `fort` | 247 | review: merge |
| `siége` | `siège` | 199 | review: merge |
| `connaitr` | `connaître` | 199 | review: merge |
| `reservé` | `réservé` | 201 | review: merge |
| `entiere` | `entier` | 246 | review: merge |
| `utilis` | `utiliser` | 260 | review: merge |
| `temporelle` | `temporel` | 594 | review: merge |
| `célébre` | `célèbre` | 49 | review: merge |
| `régulatrice` | `régulateur` | 114 | review: merge |
| `patche` | `patch` | 225 | review: merge |
| `rectrice` | `recteur` | 75 | review: merge |
| `galer` | `galère` | 966 | review: merge |
| `legerement` | `légèrement` | 190 | review: merge |
| `célèbrer` | `célébrer` | 197 | review: merge |
| `bodie` | `body` | 216 | review: merge |
| `maitrisent` | `maîtriser` | 215 | review: merge |
| `nuoc` | `nuoc-mâm` | 188 | review: merge |
| `sommé` | `sommer` | 156 | review: merge |
| `môman` | `maman` | 159 | review: merge |
| `reglable` | `réglable` | 148 | review: merge |
| `ensaché` | `ensacher` | 188 | review: merge |
| `personas` | `persona` | 64 | review: merge |
| `coration` | `décoration` | 136 | review: merge |
| `énormement` | `énormément` | 158 | review: merge |
| `dro` | `drôle` | 73 | review: merge |
| `sucé` | `sucer` | 26 | review: merge |
| `estre` | `être` | 232 | review: merge |
| `vadrouil` | `vadrouille` | 191 | review: merge |
| `pulpeuse` | `pulpeux` | 39 | review: merge |
| `volanter` | `volanté` | 163 | review: merge |
| `auprés` | `auprès` | 189 | review: merge |
| `congénitale` | `congénital` | 308 | review: merge |
| `doffice` | `office` | 158 | review: merge |
| `likez` | `liker` | 194 | review: merge |
| `dition` | `édition` | 202 | review: merge |
| `imbibez` | `imbiber` | 159 | review: merge |
| `acacias` | `acacia` | 38 | review: merge |
| `donn` | `donner` | 162 | review: merge |
| `palpitanter` | `palpitant` | 46 | review: merge |
| `calorir` | `calorie` | 78 | review: merge |
| `fâcheuse` | `fâcheux` | 40 | review: merge |
| `rafraichissante` | `rafraîchissant` | 31 | review: merge |
| `déplait` | `déplaire` | 155 | review: merge |
| `letat` | `état` | 142 | review: merge |
| `dien` | `dien bien phu` | 190 | review: merge |
| `famillial` | `familial` | 133 | review: merge |
| `paraitra` | `paraître` | 138 | review: merge |
| `compet` | `compète` | 148 | review: merge |
| `interressé` | `intéressé` | 138 | review: merge |
| `releve` | `relever` | 143 | review: merge |
| `écoeurant` | `écœurant` | 227 | review: merge |
| `créneler` | `crénelé` | 99 | review: merge |
| `régalienne` | `régalien` | 127 | review: merge |
| `transferer` | `transférer` | 161 | review: merge |
| `dutiliser` | `utiliser` | 151 | review: merge |
| `végétalienne` | `végétalien` | 25 | review: merge |
| `courrir` | `courir` | 165 | review: merge |
| `feuilletter` | `feuilleter` | 92 | review: merge |
| `nhésitez` | `hésiter` | 122 | review: merge |
| `miniére` | `minier` | 162 | review: merge |
| `achet` | `acheter` | 152 | review: merge |
| `elementaire` | `élémentaire` | 131 | review: merge |
| `cauchemard` | `cauchemar` | 139 | review: merge |
| `feignant` | `fainéant` | 295 | review: merge |
| `cheri` | `chéri` | 170 | review: merge |
| `legos` | `lego` | 67 | review: merge |
| `juridictionnelle` | `juridictionnel` | 189 | review: merge |
| `puericulture` | `puériculture` | 194 | review: merge |
| `monial` | `moniale` | 136 | review: merge |
| `ouvrée` | `ouvré` | 145 | review: merge |
| `alcaline` | `alcalin` | 70 | review: merge |
| `cadastrale` | `cadastral` | 128 | review: merge |
| `jetter` | `jeter` | 134 | review: merge |
| `apprecié` | `apprécier` | 118 | review: merge |
| `desolé` | `désolé` | 143 | review: merge |
| `éblouis` | `éblouir` | 180 | review: merge |
| `biser` | `bise` | 149 | review: merge |
| `problèmatique` | `problématique` | 108 | review: merge |
| `émincez` | `émincer` | 118 | review: merge |
| `consomation` | `consommation` | 118 | review: merge |
| `fiancaille` | `fiançailles` | 87 | review: merge |
| `élévé` | `élevé` | 129 | review: merge |
| `bisoux` | `bisou` | 128 | review: merge |
| `contrecoeur` | `contrecœur` | 48 | review: merge |
| `dûes` | `dû` | 121 | review: merge |
| `reconnaitra` | `reconnaître` | 134 | review: merge |
| `açai` | `açaï` | 104 | review: merge |
| `dveloppement` | `développement` | 112 | review: merge |
| `crackers` | `cracker` | 34 | review: merge |
| `ibi` | `ibis` | 44 | review: merge |
| `corresponder` | `correspondant` | 36 | review: merge |
| `satanist` | `sataniste` | 53 | review: merge |
| `antifas` | `antifa` | 150 | review: merge |
| `defonce` | `défonce` | 107 | review: merge |
| `realisé` | `réaliser` | 106 | review: merge |
| `lagence` | `agence` | 115 | review: merge |
| `rève` | `rêve` | 105 | review: merge |
| `téléporté` | `téléporter` | 27 | review: merge |
| `echecs` | `échecs` | 53 | review: merge |
| `inavouer` | `inavoué` | 30 | review: merge |
| `vermeille` | `vermeil` | 121 | review: merge |
| `discussionmerci` | `discussion` | 170 | review: merge |
| `interrégionale` | `interrégional` | 29 | review: merge |
| `millard` | `milliard` | 112 | review: merge |
| `avoier` | `avoir` | 210 | review: merge |
| `grogna` | `grogner` | 26 | review: merge |
| `moitier` | `moitié` | 89 | review: merge |
| `peutêtre` | `peut-être` | 85 | review: merge |
| `élus` | `élu` | 160 | review: merge |
| `gèrer` | `gérer` | 111 | review: merge |
| `compensé` | `compenser` | 183 | review: merge |
| `démonté` | `démonter` | 74 | review: merge |
| `progre` | `progrès` | 102 | review: merge |
| `réhausser` | `rehausser` | 116 | review: merge |
| `luiser` | `luire` | 152 | review: merge |
| `preter` | `prêter` | 111 | review: merge |
| `thermolaqué` | `thermolaquer` | 37 | review: merge |
| `amandin` | `amandine` | 93 | review: merge |
| `désintègrer` | `désintégrer` | 36 | review: merge |
| `lorigine` | `origine` | 88 | review: merge |
| `pivotante` | `pivotant` | 108 | review: merge |
| `commision` | `commission` | 86 | review: merge |
| `dimensionnelle` | `dimensionnel` | 298 | review: merge |
| `rigolore` | `rigolo` | 69 | review: merge |
| `addresse` | `adresse` | 122 | review: merge |
| `debrief` | `débrief` | 119 | review: merge |
| `nymphéas` | `nymphéa` | 56 | review: merge |
| `pouver` | `pouvoir` | 107 | review: merge |
| `bte` | `boîte` | 91 | review: merge |
| `glière` | `glières` | 122 | review: merge |
| `ordis` | `ordi` | 34 | review: merge |
| `sopranos` | `soprano` | 61 | review: merge |
| `humidifiez` | `humidifier` | 200 | review: merge |
| `navez` | `avoir` | 84 | review: merge |
| `ç’a` | `ça` | 93 | review: merge |
| `cardamone` | `cardamome` | 96 | review: merge |
| `créee` | `créer` | 95 | review: merge |
| `islandaise` | `islandais` | 98 | review: merge |
| `collegien` | `collégien` | 120 | review: merge |
| `espèrant` | `espérer` | 87 | review: merge |
| `lusage` | `usage` | 86 | review: merge |
| `poile` | `poil` | 102 | review: merge |
| `résulat` | `résultat` | 89 | review: merge |
| `déchiffré` | `déchiffrer` | 83 | review: merge |
| `grossisser` | `grossir` | 27 | review: merge |
| `jsui` | `être` | 103 | review: merge |
| `opposée` | `opposé` | 103 | review: merge |
| `possedez` | `posséder` | 81 | review: merge |
| `essuier` | `essuyer` | 330 | review: merge |
| `recompense` | `récompense` | 102 | review: merge |
| `tendue` | `tendu` | 33 | review: merge |
| `emboitement` | `emboîtement` | 96 | review: merge |
| `performe` | `performer` | 57 | review: merge |
| `dapplication` | `application` | 84 | review: merge |
| `enormément` | `énormément` | 63 | review: merge |
| `moman` | `maman` | 84 | review: merge |
| `personalisé` | `personnalisé` | 142 | review: merge |
| `réfléxion` | `réflexion` | 80 | review: merge |
| `traitementplus` | `traitement` | 71 | review: merge |
| `contrediser` | `contredire` | 53 | review: merge |
| `dégoute` | `dégoûter` | 103 | review: merge |
| `flêche` | `flèche` | 90 | review: merge |
| `éclaircier` | `éclaircir` | 25 | review: merge |
| `contrefer` | `contrefaire` | 110 | review: merge |
| `discontinir` | `discontinu` | 64 | review: merge |
| `feter` | `fêter` | 87 | review: merge |
| `intèrieur` | `intérieur` | 90 | review: merge |
| `prsident` | `président` | 79 | review: merge |
| `spacial` | `spatial` | 74 | review: merge |
| `assainissante` | `assainissant` | 72 | review: merge |
| `choissisez` | `choisir` | 78 | review: merge |
| `dobtenir` | `obtenir` | 104 | review: merge |
| `moch` | `moche` | 49 | review: merge |
| `oscarisée` | `oscarisé` | 44 | review: merge |
| `prud` | `prude` | 89 | review: merge |
| `enregister` | `enregistrer` | 87 | review: merge |
| `managé` | `manager` | 128 | review: merge |
| `ouatiner` | `ouatiné` | 22 | review: merge |
| `ténir` | `ténu` | 199 | review: merge |
| `fléchi` | `fléchir` | 98 | review: merge |
| `jalonnée` | `jalonner` | 50 | review: merge |
| `miradors` | `mirador` | 99 | review: merge |
| `présentielle` | `présentiel` | 97 | review: merge |
| `trooop` | `trop` | 74 | review: merge |
| `éfficacité` | `efficacité` | 86 | review: merge |
| `apartement` | `appartement` | 73 | review: merge |
| `dappel` | `appel` | 68 | review: merge |
| `inhibe` | `inhiber` | 43 | review: merge |
| `plsu` | `plus` | 74 | review: merge |
| `préfere` | `préférer` | 92 | review: merge |
| `repositionne` | `repositionner` | 69 | review: merge |
| `succint` | `succinct` | 100 | review: merge |
| `abbayes` | `abbaye` | 109 | review: merge |
| `bidul` | `bidule` | 36 | review: merge |
| `ferié` | `férié` | 71 | review: merge |
| `interdépartementale` | `interdépartemental` | 35 | review: merge |
| `likée` | `liker` | 84 | review: merge |
| `mant` | `mante` | 138 | review: merge |
| `pâli` | `pâlir` | 74 | review: merge |
| `franciscaine` | `franciscain` | 22 | review: merge |
| `etre` | `être` | 167 | review: merge |
| `apres` | `après` | 6,990 | review: merge |
| `velour` | `velours` | 149 | review: merge |
| `etudiant` | `étudiant` | 5,078 | review: merge |
| `amis` | `ami` | 67 | review: merge |
| `p'tit` | `petit` | 2,904 | review: merge |
| `electrique` | `électrique` | 3,367 | review: merge |
| `romancer` | `romance` | 3,331 | review: merge |
| `gite` | `gîte` | 2,852 | review: merge |
| `bais` | `bai` | 102 | review: merge |
| `boot` | `boots` | 2,925 | review: merge |
| `cout` | `coût` | 451 | review: merge |
| `pret` | `prêt` | 2,004 | review: merge |
| `interdite` | `interdit` | 319 | review: merge |
| `societe` | `société` | 1,937 | review: merge |
| `coute` | `coûter` | 2,055 | review: merge |
| `pointue` | `pointu` | 1,394 | review: merge |
| `idee` | `idée` | 1,624 | review: merge |
| `derniere` | `dernier` | 1,842 | review: merge |
| `surgeler` | `surgelé` | 1,338 | review: merge |
| `perver` | `pervers` | 2,561 | review: merge |
| `icone` | `icône` | 1,516 | review: merge |
| `mere` | `mère` | 1,721 | review: merge |
| `ect` | `etc` | 1,387 | review: merge |
| `electricité` | `électricité` | 1,458 | review: merge |
| `employée` | `employé` | 25 | review: merge |
| `abîmé` | `abîmer` | 251 | review: merge |
| `hoc` | `ad hoc` | 1,243 | review: merge |
| `vols` | `vol` | 725 | review: merge |
| `vehicule` | `véhicule` | 986 | review: merge |
| `reve` | `rêve` | 1,129 | review: merge |
| `ecommerce` | `e-commerce` | 948 | review: merge |
| `balais` | `balai` | 1,053 | review: merge |
| `journee` | `journée` | 946 | review: merge |
| `encor` | `encore` | 960 | review: merge |
| `confite` | `confit` | 972 | review: merge |
| `peche` | `pêche` | 860 | review: merge |
| `metier` | `métier` | 978 | review: merge |
| `secretaire` | `secrétaire` | 1,034 | review: merge |
| `pailleter` | `pailleté` | 735 | review: merge |
| `aujourdhui` | `aujourd'hui` | 846 | review: merge |
| `prefere` | `préférer` | 809 | review: merge |
| `evenement` | `événement` | 782 | review: merge |
| `idees` | `idée` | 749 | review: merge |
| `avenu` | `avenue` | 209 | review: merge |
| `grosso` | `grosso modo` | 823 | review: merge |
| `marseil` | `marseille` | 598 | review: merge |
| `tricolor` | `tricolore` | 31 | review: merge |
| `styler` | `stylé` | 518 | review: merge |
| `faîter` | `faire` | 676 | review: merge |
| `brèves` | `bref` | 753 | review: merge |
| `contente` | `content` | 395 | review: merge |
| `matiere` | `matière` | 692 | review: merge |
| `lenfant` | `enfant` | 627 | review: merge |
| `poele` | `poêle` | 659 | review: merge |
| `sodas` | `soda` | 499 | review: merge |
| `dégat` | `dégât` | 68 | review: merge |
| `reflexion` | `réflexion` | 548 | review: merge |
| `lorsqu` | `lorsque` | 508 | review: merge |
| `acceder` | `accéder` | 597 | review: merge |
| `leger` | `léger` | 505 | review: merge |
| `troisieme` | `troisième` | 630 | review: merge |
| `prete` | `prêter` | 506 | review: merge |
| `tshirt` | `t-shirt` | 489 | review: merge |
| `fent` | `fente` | 599 | review: merge |
| `sest` | `être` | 501 | review: merge |
| `vien` | `venir` | 514 | review: merge |
| `doctorale` | `doctoral` | 452 | review: merge |
| `kiwis` | `kiwi` | 227 | review: merge |
| `pourcent` | `pour cent` | 159 | review: merge |
| `crêt` | `crête` | 1,047 | review: merge |
| `djs` | `dj` | 356 | review: merge |
| `graisseuse` | `graisseux` | 242 | review: merge |
| `socioéconomique` | `socio-économique` | 511 | review: merge |
| `entrainent` | `entraîner` | 492 | review: merge |
| `enchaine` | `enchaîner` | 536 | review: merge |
| `rever` | `rêver` | 412 | review: merge |
| `moments` | `moment` | 478 | review: merge |
| `mieu` | `mieux` | 421 | review: merge |
| `cloture` | `clôture` | 365 | review: merge |
| `dinatoire` | `dînatoire` | 367 | review: merge |
| `garnie` | `garni` | 115 | review: merge |
| `incontrôler` | `incontrôlé` | 243 | review: merge |
| `janter` | `jante` | 132 | review: merge |
| `equipée` | `équiper` | 93 | review: merge |
| `meteo` | `météo` | 358 | review: merge |
| `ultras` | `ultra` | 351 | review: merge |
| `replique` | `réplique` | 292 | review: merge |
| `evenementiel` | `événementiel` | 347 | review: merge |
| `réouvrir` | `rouvrir` | 350 | review: merge |
| `apprecie` | `apprécier` | 333 | review: merge |
| `demarche` | `démarche` | 345 | review: merge |
| `cendrer` | `cendré` | 145 | review: merge |
| `superflus` | `superflu` | 280 | review: merge |
| `résiduelle` | `résiduel` | 103 | review: merge |
| `langagière` | `langagier` | 236 | review: merge |
| `conceptuelle` | `conceptuel` | 332 | review: merge |
| `saloir` | `saut` | 32 | review: merge |
| `pon` | `pons` | 286 | review: merge |
| `yorkais` | `new-yorkais` | 349 | review: merge |
| `maitrisée` | `maîtriser` | 277 | review: merge |
| `brule` | `brûler` | 336 | review: merge |
| `diplomé` | `diplômé` | 364 | review: merge |
| `évocatrice` | `évocateur` | 240 | review: merge |
| `technos` | `techno` | 29 | review: merge |
| `sond` | `sonde` | 193 | review: merge |
| `priere` | `prière` | 274 | review: merge |
| `létat` | `état` | 247 | review: merge |
| `bienvenuer` | `bienvenue` | 331 | review: merge |
| `vido` | `vidéo` | 322 | review: merge |
| `reglementation` | `réglementation` | 286 | review: merge |
| `savour` | `savourer` | 21 | review: merge |
| `gaité` | `gaieté` | 286 | review: merge |
| `rapelle` | `rappeler` | 255 | review: merge |
| `myrtil` | `myrtille` | 31 | review: merge |
| `protege` | `protéger` | 244 | review: merge |
| `durit` | `durite` | 435 | review: merge |
| `vecu` | `vivre` | 243 | review: merge |
| `apre` | `après` | 1,309 | review: merge |
| `manoeuvrer` | `manœuvrer` | 260 | review: merge |
| `dormer` | `dormir` | 24 | review: merge |
| `mesur` | `mesure` | 27 | review: merge |
| `degre` | `degré` | 550 | review: merge |
| `montréalaise` | `montréalais` | 369 | review: merge |
| `réapparaisser` | `réapparaître` | 68 | review: merge |
| `configuré` | `configurer` | 231 | review: merge |
| `lintérieur` | `intérieur` | 206 | review: merge |
| `lassociation` | `association` | 232 | review: merge |
| `strat` | `strate` | 503 | review: merge |
| `punaiser` | `punaise` | 225 | review: merge |
| `aaah` | `ah` | 245 | review: merge |
| `régénératrice` | `régénérateur` | 100 | review: merge |
| `etrangère` | `étranger` | 59 | review: merge |
| `looser` | `loser` | 230 | review: merge |
| `atteller` | `atteler` | 198 | review: merge |
| `specialise` | `spécialisé` | 135 | review: merge |
| `cétait` | `être` | 162 | review: merge |
| `jadore` | `adorer` | 208 | review: merge |
| `bluffée` | `bluffer` | 86 | review: merge |
| `paramédicale` | `paramédical` | 263 | review: merge |
| `chti` | `ch'ti` | 180 | review: merge |
| `dadministration` | `administration` | 218 | review: merge |
| `mantras` | `mantra` | 106 | review: merge |
| `moucheter` | `moucheté` | 224 | review: merge |
| `legere` | `léger` | 209 | review: merge |
| `vinifié` | `vinifier` | 37 | review: merge |
| `torticoli` | `torticolis` | 138 | review: merge |
| `celt` | `celte` | 226 | review: merge |
| `rieure` | `rieur` | 177 | review: merge |
| `canelle` | `cannelle` | 222 | review: merge |
| `perce` | `percer` | 163 | review: merge |
| `epices` | `épice` | 85 | review: merge |
| `nimporte` | `n'importe` | 270 | review: merge |
| `fédératrice` | `fédérateur` | 54 | review: merge |
| `cannibal` | `cannibale` | 313 | review: merge |
| `profesionnel` | `professionnel` | 166 | review: merge |
| `daffaire` | `affaire` | 175 | review: merge |
| `roadtrip` | `road-trip` | 234 | review: merge |
| `tease` | `teaser` | 48 | review: merge |
| `intérargir` | `interagir` | 203 | review: merge |
| `toiler` | `toilé` | 171 | review: merge |
| `desole` | `désolé` | 203 | review: merge |
| `herbacées` | `herbacé` | 159 | review: merge |
| `guette` | `guetter` | 228 | review: merge |
| `plusieure` | `plusieurs` | 202 | review: merge |
| `confonder` | `confondre` | 185 | review: merge |
| `macérât` | `macérat` | 194 | review: merge |
| `regulierement` | `régulièrement` | 205 | review: merge |
| `diamanter` | `diamanté` | 197 | review: merge |
| `hexagona` | `hexagonal` | 167 | review: merge |
| `pélerin` | `pèlerin` | 163 | review: merge |
| `acceuillant` | `accueillant` | 168 | review: merge |
| `transexuelle` | `transsexuel` | 265 | review: merge |
| `bordelaiser` | `bordelais` | 249 | review: merge |
| `malette` | `mallette` | 222 | review: merge |
| `râpez` | `râper` | 147 | review: merge |
| `renouveller` | `renouveler` | 184 | review: merge |
| `inferieur` | `inférieur` | 267 | review: merge |
| `rependre` | `répandre` | 151 | review: merge |
| `ainée` | `aîné` | 192 | review: merge |
| `foraine` | `forain` | 47 | review: merge |
| `théme` | `thème` | 186 | review: merge |
| `envoutement` | `envoûtement` | 157 | review: merge |
| `lés` | `lé` | 74 | review: merge |
| `adoooore` | `adorer` | 176 | review: merge |
| `déménageurs` | `déménageur` | 281 | review: merge |
| `mourrir` | `mourir` | 200 | review: merge |
| `recopie` | `recopier` | 166 | review: merge |
| `chewing` | `chewing-gum` | 169 | review: merge |
| `culturale` | `cultural` | 135 | review: merge |
| `perigueux` | `périgueux` | 153 | review: merge |
| `éblouire` | `éblouir` | 231 | review: merge |
| `décu` | `déçu` | 151 | review: merge |
| `renter` | `rente` | 108 | review: merge |
| `entrainez` | `entraîner` | 170 | review: merge |
| `representant` | `représentant` | 179 | review: merge |
| `poële` | `poêle` | 167 | review: merge |
| `yogis` | `yogi` | 165 | review: merge |
| `communaut` | `communauté` | 166 | review: merge |
| `pèle` | `peler` | 148 | review: merge |
| `zhom` | `homme` | 169 | review: merge |
| `detaille` | `détaillé` | 120 | review: merge |
| `hypertendre` | `hypertendu` | 50 | review: merge |
| `recèlent` | `receler` | 23 | review: merge |
| `désuète` | `désuet` | 144 | review: merge |
| `standart` | `standard` | 154 | review: merge |
| `equipez` | `équiper` | 172 | review: merge |
| `frémisser` | `frémir` | 71 | review: merge |
| `tonitruer` | `tonitruant` | 99 | review: merge |
| `deçu` | `déçu` | 154 | review: merge |
| `intéréssant` | `intéressant` | 119 | review: merge |
| `remue` | `remuer` | 102 | review: merge |
| `crèmerie` | `crémerie` | 156 | review: merge |
| `leffet` | `effet` | 147 | review: merge |
| `perturbatrice` | `perturbateur` | 98 | review: merge |
| `sableuse` | `sableux` | 89 | review: merge |
| `ergonomi` | `ergonomie` | 874 | review: merge |
| `malaxez` | `malaxer` | 150 | review: merge |
| `poivrez` | `poivrer` | 1,902 | review: merge |
| `waw` | `waouh` | 142 | review: merge |
| `degat` | `dégât` | 172 | review: merge |
| `stevia` | `stévia` | 138 | review: merge |
| `grinçer` | `grincer` | 42 | review: merge |
| `empèche` | `empêcher` | 134 | review: merge |
| `compléte` | `complet` | 136 | review: merge |
| `fermant` | `fermer` | 69 | review: merge |
| `froufrous` | `froufrou` | 21 | review: merge |
| `paraitrait` | `paraître` | 126 | review: merge |
| `aguerrie` | `aguerri` | 114 | review: merge |
| `cancal` | `cancale` | 158 | review: merge |
| `landaise` | `landais` | 188 | review: merge |
| `haletre` | `haletant` | 53 | review: merge |
| `scannir` | `scanner` | 173 | review: merge |
| `chacune` | `chacun` | 86 | review: merge |
| `souhaitée` | `souhaiter` | 145 | review: merge |
| `prunu` | `prunus` | 36 | review: merge |
| `siécle` | `siècle` | 122 | review: merge |
| `concluer` | `conclure` | 38 | review: merge |
| `déchainé` | `déchaîné` | 54 | review: merge |
| `gouteuse` | `goûteux` | 116 | review: merge |
| `laction` | `action` | 134 | review: merge |
| `partier` | `partie` | 66 | review: merge |
| `jauni` | `jaunir` | 121 | review: merge |
| `boomers` | `boomer` | 50 | review: merge |
| `interprèter` | `interpréter` | 126 | review: merge |
| `trainant` | `traîner` | 127 | review: merge |
| `accesoire` | `accessoire` | 103 | review: merge |
| `flamenca` | `flamenco` | 119 | review: merge |
| `lemballage` | `emballage` | 110 | review: merge |
| `blinis` | `blini` | 45 | review: merge |
| `ecrasez` | `écraser` | 136 | review: merge |
| `lidée` | `idée` | 108 | review: merge |
| `suplémentaire` | `supplémentaire` | 103 | review: merge |
| `babas` | `baba` | 159 | review: merge |
| `plumeti` | `plumetis` | 72 | review: merge |
| `recencées` | `recenser` | 127 | review: merge |
| `lorque` | `lorsque` | 114 | review: merge |
| `carier` | `carié` | 103 | review: merge |
| `cration` | `création` | 123 | review: merge |
| `frotte` | `frotter` | 123 | review: merge |
| `lissante` | `lisser` | 146 | review: merge |
| `niçoiser` | `niçois` | 28 | review: merge |
| `solist` | `soliste` | 38 | review: merge |
| `létranger` | `étranger` | 94 | review: merge |
| `pein` | `peine` | 162 | review: merge |
| `shônen` | `shonen` | 167 | review: merge |
| `vandal` | `vandale` | 95 | review: merge |
| `dentreprise` | `entreprise` | 78 | review: merge |
| `fléchisser` | `fléchir` | 94 | review: merge |
| `lamer` | `lamé` | 80 | review: merge |
| `sièger` | `siéger` | 93 | review: merge |
| `amoxicillin` | `amoxicilline` | 65 | review: merge |
| `ch’ti` | `ch'ti` | 108 | review: merge |
| `encastrabl` | `encastrable` | 240 | review: merge |
| `rémunératrice` | `rémunérateur` | 27 | review: merge |
| `bair` | `baie` | 58 | review: merge |
| `ecouteurs` | `écouteur` | 21 | review: merge |
| `intéréssé` | `intéressé` | 114 | review: merge |
| `nâest` | `être` | 133 | review: merge |
| `pionner` | `pionnier` | 111 | review: merge |
| `piétonne` | `piéton` | 40 | review: merge |
| `aérosols` | `aérosol` | 103 | review: merge |
| `ferrail` | `ferraille` | 287 | review: merge |
| `pourais` | `pouvoir` | 115 | review: merge |
| `soufrir` | `soufre` | 37 | review: merge |
| `matifie` | `matifier` | 28 | review: merge |
| `concasss` | `concasser` | 108 | review: merge |
| `gôche` | `gauche` | 84 | review: merge |
| `mécanos` | `mécano` | 24 | review: merge |
| `scéne` | `scène` | 130 | review: merge |
| `timbal` | `timbale` | 43 | review: merge |
| `echappée` | `échappée` | 142 | review: merge |
| `hexagonale` | `hexagonal` | 93 | review: merge |
| `massant` | `masser` | 156 | review: merge |
| `atteind` | `atteindre` | 112 | review: merge |
| `jpense` | `penser` | 106 | review: merge |
| `prsent` | `présent` | 140 | review: merge |
| `shojo` | `shôjo` | 107 | review: merge |
| `voplaît` | `s'il vous plaît` | 70 | review: merge |
| `boutonnée` | `boutonner` | 134 | review: merge |
| `interessée` | `intéressé` | 89 | review: merge |
| `ringarde` | `ringard` | 44 | review: merge |
| `tahin` | `tahini` | 100 | review: merge |
| `violettes` | `violette` | 51 | review: merge |
| `céréal` | `céréale` | 123 | review: merge |
| `intégre` | `intègre` | 97 | review: merge |
| `maraichère` | `maraîcher` | 99 | review: merge |
| `cessaire` | `nécessaire` | 126 | review: merge |
| `deça` | `deçà` | 106 | review: merge |
| `écus` | `écu` | 440 | review: merge |
| `davance` | `avance` | 86 | review: merge |
| `exfoliante` | `exfoliant` | 76 | review: merge |
| `jusqua` | `jusque` | 100 | review: merge |
| `obscurcisser` | `obscurcir` | 96 | review: merge |
| `rechercheplus` | `recherche` | 113 | review: merge |
| `alvéoler` | `alvéolé` | 152 | review: merge |
| `camaïeux` | `camaïeu` | 92 | review: merge |
| `comnune` | `commune` | 88 | review: merge |
| `déchaine` | `déchaîner` | 96 | review: merge |
| `poteler` | `potelé` | 111 | review: merge |
| `déployant` | `déployer` | 117 | review: merge |
| `guppys` | `guppy` | 86 | review: merge |
| `y’aura` | `avoir` | 110 | review: merge |
| `comptence` | `compétence` | 98 | review: merge |
| `exce` | `excès` | 89 | review: merge |
| `poigner` | `poignée` | 35 | review: merge |
| `extrémement` | `extrêmement` | 86 | review: merge |
| `lorsquil` | `lorsque` | 86 | review: merge |
| `repete` | `répéter` | 85 | review: merge |
| `senteurs` | `senteur` | 21 | review: merge |
| `cagouler` | `cagoulé` | 148 | review: merge |
| `dnas` | `dans` | 94 | review: merge |
| `enveloppante` | `enveloppant` | 99 | review: merge |
| `israëlien` | `israélien` | 71 | review: merge |
| `souvant` | `souvent` | 84 | review: merge |
| `tubas` | `tuba` | 88 | review: merge |
| `coucous` | `coucou` | 153 | review: merge |
| `huskie` | `husky` | 49 | review: merge |
| `mele` | `mêler` | 78 | review: merge |
| `revigoré` | `revigorer` | 56 | review: merge |
| `éleve` | `élève` | 38 | review: merge |
| `contruction` | `construction` | 92 | review: merge |
| `rédemptrice` | `rédempteur` | 47 | review: merge |
| `élèment` | `élément` | 73 | review: merge |
| `fourmille` | `fourmiller` | 102 | review: merge |
| `moisis` | `moisi` | 91 | review: merge |
| `dedié` | `dédié` | 86 | review: merge |
| `envouté` | `envoûter` | 73 | review: merge |
| `gastroentérite` | `gastro-entérite` | 61 | review: merge |
| `lacide` | `acide` | 93 | review: merge |
| `progré` | `progrès` | 82 | review: merge |
| `dyptique` | `diptyque` | 74 | review: merge |
| `franç` | `français` | 57 | review: merge |
| `moldus` | `moldu` | 95 | review: merge |
| `requète` | `requête` | 77 | review: merge |
| `surle` | `sur` | 99 | review: merge |
| `appellez` | `appeler` | 86 | review: merge |
| `blottie` | `blottir` | 78 | review: merge |
| `compétion` | `compétition` | 82 | review: merge |
| `dentraînement` | `entraînement` | 64 | review: merge |
| `maffia` | `mafia` | 76 | review: merge |
| `mèle` | `mêler` | 90 | review: merge |
| `suffir` | `suffire` | 96 | review: merge |
| `billeterie` | `billetterie` | 100 | review: merge |
| `formate` | `formater` | 22 | review: merge |
| `juteuser` | `juteux` | 32 | review: merge |
| `moisie` | `moisi` | 73 | review: merge |
| `raport` | `rapport` | 73 | review: merge |
| `tofs` | `tof` | 72 | review: merge |
| `agrable` | `agréable` | 78 | review: merge |
| `européene` | `européen` | 61 | review: merge |
| `n` | `ne` | 27,179 | review: merge |
| `tv` | `télévision` | 28,456 | review: merge |
| `tre` | `très` | 16,304 | review: merge |
| `francais` | `français` | 7,497 | review: merge |
| `boitier` | `boîtier` | 5,338 | review: merge |
| `tierce` | `tiers` | 1,580 | review: merge |
| `étoiler` | `étoilé` | 3,166 | review: merge |
| `boiser` | `boisé` | 2,409 | review: merge |
| `orléan` | `orléans` | 141 | review: merge |
| `exterieur` | `extérieur` | 2,023 | review: merge |
| `pate` | `pâte` | 1,874 | review: merge |
| `incluse` | `inclus` | 19 | review: merge |
| `diplome` | `diplôme` | 1,876 | review: merge |
| `hab` | `habitant` | 1,600 | review: merge |
| `ecrit` | `écrit` | 1,801 | review: merge |
| `radi` | `radis` | 93 | review: merge |
| `quizz` | `quiz` | 1,348 | review: merge |
| `définisser` | `définir` | 887 | review: merge |
| `ebooks` | `ebook` | 1,295 | review: merge |
| `boi` | `bois` | 332 | review: merge |
| `pere` | `père` | 1,270 | review: merge |
| `aprés` | `après` | 599 | review: merge |
| `évènementiel` | `événementiel` | 1,012 | review: merge |
| `épis` | `épi` | 735 | review: merge |
| `derriere` | `derrière` | 857 | review: merge |
| `arrete` | `arrêter` | 1,015 | review: merge |
| `entree` | `entrée` | 937 | review: merge |
| `interesse` | `intéresser` | 970 | review: merge |
| `pep` | `peps` | 978 | review: merge |
| `acce` | `accès` | 974 | review: merge |
| `acceuil` | `accueil` | 837 | review: merge |
| `oeuvrer` | `œuvrer` | 852 | review: merge |
| `oeillet` | `œillet` | 946 | review: merge |
| `dsl` | `désolé` | 750 | review: merge |
| `extras` | `extra` | 353 | review: merge |
| `trainée` | `traînée` | 583 | review: merge |
| `senter` | `sentir` | 85 | review: merge |
| `tenu` | `tenir` | 47 | review: merge |
| `numéroté` | `numéroter` | 719 | review: merge |
| `ecoute` | `écoute` | 711 | review: merge |
| `presente` | `présenter` | 673 | review: merge |
| `rafraichissant` | `rafraîchissant` | 420 | review: merge |
| `galement` | `également` | 725 | review: merge |
| `playoffs` | `play-off` | 623 | review: merge |
| `endiabler` | `endiablé` | 498 | review: merge |
| `nait` | `naître` | 654 | review: merge |
| `entierement` | `entièrement` | 669 | review: merge |
| `temp` | `temps` | 622 | review: merge |
| `malgre` | `malgré` | 771 | review: merge |
| `intru` | `intrus` | 26 | review: merge |
| `règlementaire` | `réglementaire` | 627 | review: merge |
| `affre` | `affres` | 42 | review: merge |
| `ailer` | `ailé` | 461 | review: merge |
| `venu` | `venir` | 588 | review: merge |
| `élastiquée` | `élastiqué` | 446 | review: merge |
| `inadapter` | `inadapté` | 546 | review: merge |
| `méconnue` | `méconnu` | 539 | review: merge |
| `lamour` | `amour` | 508 | review: merge |
| `stimuli` | `stimulus` | 512 | review: merge |
| `reserver` | `réserver` | 464 | review: merge |
| `chauffante` | `chauffant` | 70 | review: merge |
| `exhibe` | `exhiber` | 418 | review: merge |
| `dissolver` | `dissolvant` | 28 | review: merge |
| `sextoys` | `sextoy` | 420 | review: merge |
| `bapteme` | `baptême` | 417 | review: merge |
| `p’tite` | `petit` | 224 | review: merge |
| `siecle` | `siècle` | 437 | review: merge |
| `possede` | `posséder` | 427 | review: merge |
| `fushia` | `fuchsia` | 405 | review: merge |
| `articulent` | `articuler` | 147 | review: merge |
| `rouil` | `rouille` | 157 | review: merge |
| `applis` | `appli` | 124 | review: merge |
| `modéle` | `modèle` | 469 | review: merge |
| `enchainé` | `enchaîner` | 427 | review: merge |
| `horlogère` | `horloger` | 643 | review: merge |
| `actualiter` | `actualité` | 83 | review: merge |
| `perché` | `percher` | 169 | review: merge |
| `prépas` | `prépa` | 349 | review: merge |
| `impériale` | `impérial` | 366 | review: merge |
| `randos` | `rando` | 333 | review: merge |
| `nécéssaire` | `nécessaire` | 381 | review: merge |
| `romai` | `romain` | 42 | review: merge |
| `coiffé` | `coiffer` | 103 | review: merge |
| `certe` | `certes` | 206 | review: merge |
| `épar` | `épars` | 331 | review: merge |
| `précitée` | `précité` | 233 | review: merge |
| `notament` | `notamment` | 331 | review: merge |
| `cantonale` | `cantonal` | 312 | review: merge |
| `rigoloter` | `rigolo` | 148 | review: merge |
| `selectionner` | `sélectionner` | 324 | review: merge |
| `revetement` | `revêtement` | 339 | review: merge |
| `longuent` | `onguent` | 327 | review: merge |
| `totems` | `totem` | 387 | review: merge |
| `québecois` | `québécois` | 119 | review: merge |
| `deau` | `eau` | 353 | review: merge |
| `sinistrer` | `sinistré` | 225 | review: merge |
| `clairsemer` | `clairsemé` | 191 | review: merge |
| `vaudoise` | `vaudois` | 298 | review: merge |
| `dimensionné` | `dimensionner` | 61 | review: merge |
| `regler` | `régler` | 319 | review: merge |
| `stylée` | `stylé` | 33 | review: merge |
| `accroit` | `accroître` | 215 | review: merge |
| `bache` | `bâche` | 286 | review: merge |
| `pffff` | `pff` | 297 | review: merge |
| `cuiser` | `cuisant` | 159 | review: merge |
| `côteler` | `côtelé` | 175 | review: merge |
| `violacer` | `violacé` | 201 | review: merge |
| `ingenierie` | `ingénierie` | 291 | review: merge |
| `recouvrant` | `recouvrir` | 431 | review: merge |
| `lécole` | `école` | 235 | review: merge |
| `qque` | `quelque` | 321 | review: merge |
| `adultere` | `adultère` | 266 | review: merge |
| `intégrative` | `intégratif` | 56 | review: merge |
| `spécialisée` | `spécialisé` | 326 | review: merge |
| `capricieuse` | `capricieux` | 191 | review: merge |
| `telechargez` | `télécharger` | 223 | review: merge |
| `gygy` | `gynéco` | 257 | review: merge |
| `lavante` | `lavant` | 93 | review: merge |
| `verrin` | `verrine` | 181 | review: merge |
| `recoit` | `recevoir` | 236 | review: merge |
| `résin` | `résine` | 504 | review: merge |
| `royaltie` | `royalties` | 312 | review: merge |
| `oper` | `opéra` | 35 | review: merge |
| `lapplication` | `application` | 278 | review: merge |
| `autoentrepreneur` | `auto-entrepreneur` | 804 | review: merge |
| `unifamiliale` | `unifamilial` | 246 | review: merge |
| `prun` | `prune` | 470 | review: merge |
| `rétroéclairé` | `rétro-éclairé` | 269 | review: merge |
| `critere` | `critère` | 239 | review: merge |
| `métadonnées` | `métadonnée` | 120 | review: merge |
| `soussigner` | `soussigné` | 59 | review: merge |
| `mosel` | `moselle` | 33 | review: merge |
| `fluvia` | `fluvial` | 253 | review: merge |
| `represente` | `représenter` | 312 | review: merge |
| `kdo` | `cadeau` | 222 | review: merge |
| `fendue` | `fendu` | 40 | review: merge |
| `arretez` | `arrêter` | 229 | review: merge |
| `hallal` | `halal` | 240 | review: merge |
| `lhistoire` | `histoire` | 220 | review: merge |
| `moitie` | `moitié` | 252 | review: merge |
| `grainer` | `grainé` | 266 | review: merge |
| `oestrogène` | `œstrogène` | 215 | review: merge |
| `linformation` | `information` | 191 | review: merge |
| `mignone` | `mignon` | 166 | review: merge |
| `juilletplus` | `juillet` | 228 | review: merge |
| `laché` | `lâcher` | 260 | review: merge |
| `branchée` | `branché` | 47 | review: merge |
| `ixelle` | `ixelles` | 414 | review: merge |
| `youtuber` | `youtubeur` | 168 | review: merge |
| `utilisationplus` | `utilisation` | 207 | review: merge |
| `paysagère` | `paysager` | 238 | review: merge |
| `nappez` | `napper` | 149 | review: merge |
| `necessite` | `nécessiter` | 218 | review: merge |
| `ch'tis` | `ch'ti` | 137 | review: merge |
| `flashé` | `flasher` | 168 | review: merge |
| `reflechir` | `réfléchir` | 201 | review: merge |
| `gallerie` | `galerie` | 195 | review: merge |
| `p'tite` | `petit` | 857 | review: merge |
| `éte` | `été` | 95 | review: merge |
| `concour` | `concours` | 202 | review: merge |
| `crer` | `créer` | 202 | review: merge |
| `succés` | `succès` | 36 | review: merge |
| `fuseler` | `fuselé` | 130 | review: merge |
| `précedent` | `précédent` | 194 | review: merge |
| `copin` | `copain` | 85 | review: merge |
| `malheuresement` | `malheureusement` | 184 | review: merge |
| `rouli` | `roulis` | 185 | review: merge |
| `distil` | `distiller` | 215 | review: merge |
| `impaire` | `impair` | 230 | review: merge |
| `sexys` | `sexy` | 155 | review: merge |
| `adooore` | `adorer` | 169 | review: merge |
| `passioné` | `passionné` | 172 | review: merge |
| `tresor` | `trésor` | 193 | review: merge |
| `canoës` | `canoë` | 123 | review: merge |
| `mére` | `mère` | 189 | review: merge |
| `societé` | `société` | 196 | review: merge |
| `mascaras` | `mascara` | 20 | review: merge |
| `posseder` | `posséder` | 211 | review: merge |
| `linscription` | `inscription` | 171 | review: merge |
| `numérisé` | `numériser` | 35 | review: merge |
| `verité` | `vérité` | 185 | review: merge |
| `envoûtante` | `envoûtant` | 95 | review: merge |
| `developpe` | `développer` | 183 | review: merge |
| `modératrice` | `modérateur` | 105 | review: merge |
| `apparament` | `apparemment` | 160 | review: merge |
| `insoumiser` | `insoumis` | 71 | review: merge |
| `doub` | `doubs` | 602 | review: merge |
| `épaississer` | `épaissir` | 131 | review: merge |
| `impromptue` | `impromptu` | 109 | review: merge |
| `betise` | `bêtise` | 133 | review: merge |
| `daccord` | `d'accord` | 148 | review: merge |
| `léquipe` | `équipe` | 155 | review: merge |
| `professionalisme` | `professionnalisme` | 175 | review: merge |
| `avier` | `avion` | 67 | review: merge |
| `indiscipliner` | `indiscipliné` | 159 | review: merge |
| `proposant` | `proposer` | 121 | review: merge |
| `ecrite` | `écrit` | 181 | review: merge |
| `loeil` | `œil` | 190 | review: merge |
| `tipis` | `tipi` | 132 | review: merge |
| `galere` | `galère` | 112 | review: merge |
| `volontier` | `volontiers` | 146 | review: merge |
| `diffrent` | `différent` | 190 | review: merge |
| `ilet` | `îlet` | 162 | review: merge |
| `éléctronique` | `électronique` | 148 | review: merge |
| `gràce` | `grâce` | 152 | review: merge |
| `diplomée` | `diplômé` | 73 | review: merge |
| `parcontre` | `par contre` | 162 | review: merge |
| `coktail` | `cocktail` | 137 | review: merge |
| `efficacite` | `efficacité` | 173 | review: merge |
| `graviers` | `gravier` | 70 | review: merge |
| `chevelus` | `chevelu` | 170 | review: merge |
| `lavi` | `avis` | 155 | review: merge |
| `pliante` | `pliant` | 52 | review: merge |
| `elu` | `élu` | 143 | review: merge |
| `metaverse` | `métavers` | 190 | review: merge |
| `loccasion` | `occasion` | 156 | review: merge |
| `sablée` | `sablé` | 83 | review: merge |
| `détonnant` | `détonant` | 290 | review: merge |
| `promue` | `promu` | 165 | review: merge |
| `sahraouie` | `sahraoui` | 162 | review: merge |
| `estoit` | `être` | 173 | review: merge |
| `manivel` | `manivelle` | 266 | review: merge |
| `y'est` | `être` | 154 | review: merge |
| `qualitée` | `qualité` | 161 | review: merge |
| `dimage` | `image` | 125 | review: merge |
| `internationnal` | `international` | 154 | review: merge |
| `paske` | `parce que` | 121 | review: merge |
| `vibratoir` | `vibratoire` | 21 | review: merge |
| `expedié` | `expédier` | 119 | review: merge |
| `zippée` | `zippé` | 277 | review: merge |
| `compétant` | `compétent` | 172 | review: merge |
| `filleuls` | `filleul` | 22 | review: merge |
| `morter` | `mort` | 57 | review: merge |
| `diligenté` | `diligenter` | 46 | review: merge |
| `ukrain` | `ukraine` | 100 | review: merge |
| `apriori` | `a priori` | 111 | review: merge |
| `caprine` | `caprin` | 65 | review: merge |
| `déver` | `dévers` | 160 | review: merge |
| `rafraichit` | `rafraîchir` | 126 | review: merge |
| `ç'a` | `ça` | 128 | review: merge |
| `dalimentation` | `alimentation` | 160 | review: merge |
| `nanomatériaux` | `nanomatériau` | 73 | review: merge |
| `soeurette` | `sœurette` | 128 | review: merge |
| `helas` | `hélas` | 150 | review: merge |
| `pillier` | `pilier` | 56 | review: merge |
| `céréalière` | `céréalier` | 155 | review: merge |
| `estampes` | `estampe` | 64 | review: merge |
| `lété` | `été` | 95 | review: merge |
| `précisemment` | `précisément` | 122 | review: merge |
| `sportwear` | `sportswear` | 132 | review: merge |
| `libertiner` | `libertin` | 287 | review: merge |
| `paté` | `pâté` | 135 | review: merge |
| `chouilla` | `chouïa` | 124 | review: merge |
| `ephémère` | `éphémère` | 181 | review: merge |
| `lactivité` | `activité` | 114 | review: merge |
| `activitée` | `activité` | 122 | review: merge |
| `intêret` | `intérêt` | 147 | review: merge |
| `publicit` | `publicité` | 133 | review: merge |
| `ambigüe` | `ambigu` | 112 | review: merge |
| `dessu` | `dessus` | 102 | review: merge |
| `lenseigne` | `enseigne` | 111 | review: merge |
| `redresse` | `redresser` | 39 | review: merge |
| `affr` | `affront` | 35 | review: merge |
| `bourguignonne` | `bourguignon` | 89 | review: merge |
| `criarde` | `criard` | 165 | review: merge |
| `papys` | `papy` | 122 | review: merge |
| `rseau` | `réseau` | 119 | review: merge |
| `informationnelle` | `informationnel` | 197 | review: merge |
| `turbi` | `turbine` | 48 | review: merge |
| `artérielle` | `artériel` | 48 | review: merge |
| `lumens` | `lumen` | 158 | review: merge |
| `patissière` | `pâtissier` | 119 | review: merge |
| `transmedia` | `transmédia` | 128 | review: merge |
| `manageur` | `manager` | 128 | review: merge |
| `rale` | `râle` | 154 | review: merge |
| `decoupe` | `découpe` | 131 | review: merge |
| `lévaluation` | `évaluation` | 125 | review: merge |
| `piege` | `piège` | 130 | review: merge |
| `variete` | `variété` | 105 | review: merge |
| `drol` | `drôle` | 295 | review: merge |
| `génèse` | `genèse` | 119 | review: merge |
| `louez` | `louer` | 396 | review: merge |
| `sécurisir` | `sécurisant` | 203 | review: merge |
| `auditive` | `auditif` | 118 | review: merge |
| `entrainerait` | `entraîner` | 111 | review: merge |
| `mthode` | `méthode` | 97 | review: merge |
| `répèter` | `répéter` | 144 | review: merge |
| `volatils` | `volatil` | 26 | review: merge |
| `bizou` | `bisou` | 118 | review: merge |
| `efféminer` | `efféminé` | 72 | review: merge |
| `ombrel` | `ombrelle` | 94 | review: merge |
| `décuple` | `décupler` | 150 | review: merge |
| `tricep` | `triceps` | 126 | review: merge |
| `chauf` | `chauve` | 136 | review: merge |
| `inexploiter` | `inexploité` | 111 | review: merge |
| `mêm` | `même` | 110 | review: merge |
| `procèderons` | `procéder` | 105 | review: merge |
| `surchauffée` | `surchauffer` | 24 | review: merge |
| `elever` | `élever` | 126 | review: merge |
| `incongrue` | `incongru` | 281 | review: merge |
| `matiére` | `matière` | 127 | review: merge |
| `partys` | `party` | 125 | review: merge |
| `congré` | `congrès` | 113 | review: merge |
| `enseignementplus` | `enseignement` | 72 | review: merge |
| `neuchâteloise` | `neuchâtelois` | 107 | review: merge |
| `rapportplus` | `rapport` | 96 | review: merge |
| `salisser` | `salir` | 48 | review: merge |
| `util` | `utile` | 129 | review: merge |
| `afficionado` | `aficionado` | 95 | review: merge |
| `fidelite` | `fidélité` | 108 | review: merge |
| `sourcé` | `sourcer` | 46 | review: merge |
| `anonymisé` | `anonymiser` | 111 | review: merge |
| `compteplus` | `compte` | 115 | review: merge |
| `mileu` | `milieu` | 98 | review: merge |
| `règlementplus` | `règlement` | 101 | review: merge |
| `cadrans` | `cadran` | 311 | review: merge |
| `fentre` | `fenêtre` | 115 | review: merge |
| `ameliore` | `améliorer` | 91 | review: merge |
| `cani` | `canin` | 64 | review: merge |
| `misere` | `misère` | 80 | review: merge |
| `problême` | `problème` | 101 | review: merge |
| `degrès` | `degré` | 93 | review: merge |
| `gribouilli` | `gribouillis` | 60 | review: merge |
| `sourir` | `sourire` | 162 | review: merge |
| `diamétre` | `diamètre` | 88 | review: merge |
| `lîle` | `île` | 73 | review: merge |
| `surment` | `sûrement` | 103 | review: merge |
| `degage` | `dégager` | 94 | review: merge |
| `fleure` | `fleur` | 135 | review: merge |
| `oeuvrir` | `œuvrer` | 383 | review: merge |
| `possibilté` | `possibilité` | 102 | review: merge |
| `compri` | `compris` | 41 | review: merge |
| `dégouter` | `dégoûter` | 90 | review: merge |
| `glané` | `glaner` | 182 | review: merge |
| `étiqueté` | `étiqueter` | 21 | review: merge |
| `barbeler` | `barbelé` | 42 | review: merge |
| `commen` | `commencer` | 91 | review: merge |
| `etendu` | `étendu` | 117 | review: merge |
| `realité` | `réalité` | 98 | review: merge |
| `rétrécisser` | `rétrécir` | 95 | review: merge |
| `bicep` | `biceps` | 71 | review: merge |
| `jonchée` | `joncher` | 75 | review: merge |
| `poireaux` | `poireau` | 87 | review: merge |
| `scénarisée` | `scénariser` | 29 | review: merge |
| `terreal` | `terreau` | 48 | review: merge |
| `confédérer` | `confédéré` | 55 | review: merge |
| `denviron` | `environ` | 84 | review: merge |
| `empécher` | `empêcher` | 99 | review: merge |
| `farcisser` | `farcir` | 94 | review: merge |
| `lépoque` | `époque` | 89 | review: merge |
| `nuiter` | `nuitée` | 46 | review: merge |
| `repulpé` | `repulper` | 51 | review: merge |
| `assujettier` | `assujettir` | 88 | review: merge |
| `exper` | `expert` | 118 | review: merge |
| `cévenole` | `cévenol` | 95 | review: merge |
| `genant` | `gênant` | 82 | review: merge |
| `incongrus` | `incongru` | 108 | review: merge |
| `lentraînement` | `entraînement` | 106 | review: merge |
| `vendéenne` | `vendéen` | 22 | review: merge |
| `nenette` | `nénette` | 96 | review: merge |
| `résiliente` | `résilient` | 70 | review: merge |
| `gaté` | `gâté` | 100 | review: merge |
| `incha` | `inchallah` | 82 | review: merge |
| `prégnante` | `prégnant` | 104 | review: merge |
| `réapparaitre` | `réapparaître` | 77 | review: merge |
| `generer` | `générer` | 93 | review: merge |
| `spcialiste` | `spécialiste` | 67 | review: merge |
| `alluviale` | `alluvial` | 20 | review: merge |
| `beaucoups` | `beaucoup` | 32 | review: merge |
| `dèjà` | `déjà` | 81 | review: merge |
| `liberer` | `libérer` | 84 | review: merge |
| `moults` | `moult` | 97 | review: merge |
| `pentre` | `pentu` | 74 | review: merge |
| `accelere` | `accélérer` | 72 | review: merge |
| `chater` | `chatter` | 85 | review: merge |
| `enrobe` | `enrober` | 58 | review: merge |
| `formationsplus` | `formation` | 129 | review: merge |
| `hadîth` | `hadith` | 81 | review: merge |
| `mene` | `mener` | 131 | review: merge |
| `politiqueplus` | `politique` | 89 | review: merge |
| `scurit` | `sécurité` | 94 | review: merge |
| `systematiquement` | `systématiquement` | 76 | review: merge |
| `adoooooore` | `adorer` | 69 | review: merge |
| `dtail` | `détail` | 83 | review: merge |
| `gauffre` | `gaufre` | 73 | review: merge |
| `larrêt` | `arrêt` | 55 | review: merge |
| `oscillo` | `oscillo-battant` | 92 | review: merge |
| `transparait` | `transparaître` | 85 | review: merge |
| `couvrante` | `couvrant` | 22 | review: merge |
| `déchainer` | `déchaîner` | 67 | review: merge |
| `elevée` | `élever` | 63 | review: merge |
| `lefficacité` | `efficacité` | 76 | review: merge |
| `ouvrer` | `ouvrir` | 5,553 | review: merge |
| `week` | `week-end` | 7,659 | review: merge |
| `brune` | `brun` | 2,286 | review: merge |
| `weekend` | `week-end` | 1,093 | review: merge |
| `maitre` | `maître` | 869 | review: merge |
| `premiere` | `première` | 5,557 | review: merge |
| `probleme` | `problème` | 4,258 | review: merge |
| `boite` | `boîte` | 2,282 | review: merge |
| `fraiche` | `frais` | 3,187 | review: merge |
| `blogue` | `blog` | 2,760 | review: merge |
| `etablissement` | `établissement` | 3,189 | review: merge |
| `hui` | `aujourd'hui` | 2,330 | review: merge |
| `fenetre` | `fenêtre` | 2,165 | review: merge |
| `creer` | `créer` | 2,706 | review: merge |
| `len` | `lens` | 341 | review: merge |
| `aloe` | `aloès` | 2,217 | review: merge |
| `developpement` | `développement` | 1,885 | review: merge |
| `aujourd` | `aujourd'hui` | 1,943 | review: merge |
| `apr` | `après` | 1,343 | review: merge |
| `p’tit` | `petit` | 1,929 | review: merge |
| `lys` | `lis` | 1,741 | review: merge |
| `mato` | `matos` | 1,830 | review: merge |
| `hachée` | `haché` | 380 | review: merge |
| `energie` | `énergie` | 1,525 | review: merge |
| `resultat` | `résultat` | 1,432 | review: merge |
| `argenter` | `argenté` | 980 | review: merge |
| `conventionner` | `conventionné` | 1,103 | review: merge |
| `remord` | `remords` | 190 | review: merge |
| `elevage` | `élevage` | 880 | review: merge |
| `siege` | `siège` | 1,042 | review: merge |
| `muette` | `muet` | 483 | review: merge |
| `entrepreneurs` | `entrepreneur` | 934 | review: merge |
| `doudous` | `doudou` | 484 | review: merge |
| `necessaire` | `nécessaire` | 1,026 | review: merge |
| `fév` | `février` | 891 | review: merge |
| `professionel` | `professionnel` | 920 | review: merge |
| `etaient` | `être` | 926 | review: merge |
| `citronner` | `citronné` | 570 | review: merge |
| `cultures` | `culture` | 848 | review: merge |
| `va` | `aller` | 851 | review: merge |
| `abat` | `abats` | 443 | review: merge |
| `immersive` | `immersif` | 712 | review: merge |
| `lumiere` | `lumière` | 784 | review: merge |
| `chinoise` | `chinois` | 123 | review: merge |
| `categorie` | `catégorie` | 746 | review: merge |
| `admises` | `admettre` | 41 | review: merge |
| `kiffe` | `kiffer` | 140 | review: merge |
| `epluchez` | `éplucher` | 671 | review: merge |
| `apparement` | `apparemment` | 668 | review: merge |
| `qualit` | `qualité` | 1,612 | review: merge |
| `dej` | `déj` | 658 | review: merge |
| `ninjas` | `ninja` | 645 | review: merge |
| `saone` | `saône` | 546 | review: merge |
| `accés` | `accès` | 447 | review: merge |
| `plir` | `plier` | 1,077 | review: merge |
| `veilleux` | `veilleuse` | 991 | review: merge |
| `huitre` | `huître` | 524 | review: merge |
| `décos` | `déco` | 534 | review: merge |
| `protèger` | `protéger` | 548 | review: merge |
| `chaudiere` | `chaudière` | 490 | review: merge |
| `bouiller` | `bouillant` | 446 | review: merge |
| `trié` | `trier` | 36 | review: merge |
| `rigolos` | `rigolo` | 503 | review: merge |
| `chouet` | `chouette` | 36 | review: merge |
| `épanouisser` | `épanouir` | 85 | review: merge |
| `assujettie` | `assujetti` | 36 | review: merge |
| `serti` | `sertir` | 322 | review: merge |
| `assermenter` | `assermenté` | 366 | review: merge |
| `farcie` | `farci` | 667 | review: merge |
| `tué` | `tuer` | 563 | review: merge |
| `lache` | `lâcher` | 509 | review: merge |
| `muté` | `muter` | 76 | review: merge |
| `débarasser` | `débarrasser` | 545 | review: merge |
| `hummm` | `hum` | 415 | review: merge |
| `essieux` | `essieu` | 459 | review: merge |
| `suffisament` | `suffisamment` | 433 | review: merge |
| `acérer` | `acéré` | 119 | review: merge |
| `piéce` | `pièce` | 429 | review: merge |
| `pyrenees` | `pyrénées` | 366 | review: merge |
| `grato` | `gratos` | 413 | review: merge |
| `enlève` | `enlever` | 129 | review: merge |
| `echangiste` | `échangiste` | 511 | review: merge |
| `renn` | `rennes` | 25 | review: merge |
| `poid` | `poids` | 420 | review: merge |
| `moulineaux` | `issy-les-moulineaux` | 239 | review: merge |
| `fileter` | `fileté` | 298 | review: merge |
| `prête` | `prêt` | 102 | review: merge |
| `aigüe` | `aigu` | 361 | review: merge |
| `leau` | `eau` | 424 | review: merge |
| `adoptée` | `adopter` | 64 | review: merge |
| `pornos` | `porno` | 248 | review: merge |
| `volail` | `volaille` | 1,118 | review: merge |
| `celtes` | `celte` | 53 | review: merge |
| `elégant` | `élégant` | 368 | review: merge |
| `edité` | `éditer` | 363 | review: merge |
| `enjouer` | `enjoué` | 105 | review: merge |
| `sérigraphié` | `sérigraphier` | 207 | review: merge |
| `trainent` | `traîner` | 364 | review: merge |
| `écoeurer` | `écœurer` | 303 | review: merge |
| `enchainent` | `enchaîner` | 361 | review: merge |
| `douil` | `douille` | 414 | review: merge |
| `entour` | `entourer` | 275 | review: merge |
| `debat` | `débat` | 351 | review: merge |
| `cuill` | `cuillère` | 294 | review: merge |
| `systéme` | `système` | 378 | review: merge |
| `fourragère` | `fourrager` | 280 | review: merge |
| `rétros` | `rétro` | 167 | review: merge |
| `popper` | `poppers` | 353 | review: merge |
| `pétrisser` | `pétrir` | 455 | review: merge |
| `vicier` | `vicié` | 288 | review: merge |
| `succe` | `succès` | 310 | review: merge |
| `interesser` | `intéresser` | 314 | review: merge |
| `intestinale` | `intestinal` | 541 | review: merge |
| `rondel` | `rondelle` | 31 | review: merge |
| `platin` | `platine` | 79 | review: merge |
| `appeller` | `appeler` | 280 | review: merge |
| `lamas` | `lama` | 101 | review: merge |
| `repeint` | `repeindre` | 298 | review: merge |
| `chainette` | `chaînette` | 238 | review: merge |
| `storie` | `story` | 356 | review: merge |
| `interprofessionnelle` | `interprofessionnel` | 100 | review: merge |
| `épaississe` | `épaissir` | 256 | review: merge |
| `selectionné` | `sélectionner` | 228 | review: merge |
| `trainé` | `traîner` | 258 | review: merge |
| `sectionnelle` | `sectionnel` | 265 | review: merge |
| `hesite` | `hésiter` | 228 | review: merge |
| `bibliotheque` | `bibliothèque` | 268 | review: merge |
| `cablage` | `câblage` | 231 | review: merge |
| `lenvironnement` | `environnement` | 255 | review: merge |
| `saccader` | `saccadé` | 273 | review: merge |
| `integre` | `intègre` | 257 | review: merge |
| `exellent` | `excellent` | 235 | review: merge |
| `youtubeuse` | `youtubeur` | 180 | review: merge |
| `abattue` | `abattu` | 366 | review: merge |
| `telephonique` | `téléphonique` | 230 | review: merge |
| `dévié` | `dévier` | 414 | review: merge |
| `ébloui` | `éblouir` | 257 | review: merge |
| `etanchéité` | `étanchéité` | 228 | review: merge |
| `fortifir` | `fortifiant` | 31 | review: merge |
| `protégée` | `protégé` | 207 | review: merge |
| `affin` | `affiner` | 47 | review: merge |
| `usurpé` | `usurper` | 120 | review: merge |
| `decu` | `déçu` | 226 | review: merge |
| `envoye` | `envoyer` | 132 | review: merge |
| `terrin` | `terrine` | 134 | review: merge |
| `denteler` | `dentelé` | 170 | review: merge |
| `cuivrer` | `cuivré` | 219 | review: merge |
| `oligoélément` | `oligo-élément` | 273 | review: merge |
| `sniff` | `snif` | 196 | review: merge |
| `ontarienne` | `ontarien` | 47 | review: merge |
| `avarier` | `avarie` | 532 | review: merge |
| `largent` | `argent` | 214 | review: merge |
| `distrayer` | `distrayant` | 23 | review: merge |
| `lexercice` | `exercice` | 220 | review: merge |
| `rugueuse` | `rugueux` | 160 | review: merge |
| `celebre` | `célèbre` | 237 | review: merge |
| `picturale` | `pictural` | 42 | review: merge |
| `barette` | `barrette` | 232 | review: merge |
| `crèpe` | `crêpe` | 186 | review: merge |
| `emojis` | `emoji` | 298 | review: merge |
| `croquante` | `croquant` | 168 | review: merge |
| `lâge` | `âge` | 176 | review: merge |
| `telecommande` | `télécommande` | 193 | review: merge |
| `associée` | `associer` | 315 | review: merge |
| `taffeta` | `taffetas` | 22 | review: merge |
| `créme` | `crème` | 186 | review: merge |
| `spéculo` | `spéculoos` | 40 | review: merge |
| `apercu` | `aperçu` | 170 | review: merge |
| `causses` | `causse` | 180 | review: merge |
| `srieuse` | `sérieux` | 203 | review: merge |
| `claudin` | `claudine` | 151 | review: merge |
| `janv` | `janvier` | 225 | review: merge |
| `bolchévique` | `bolchevique` | 186 | review: merge |
| `lobjet` | `objet` | 163 | review: merge |
| `arrété` | `arrêter` | 181 | review: merge |
| `disfonctionnement` | `dysfonctionnement` | 174 | review: merge |
| `oeuvrent` | `œuvrer` | 65 | review: merge |
| `etiez` | `être` | 169 | review: merge |
| `personnesplus` | `personne` | 185 | review: merge |
| `applicationplus` | `application` | 199 | review: merge |
| `pep’s` | `peps` | 182 | review: merge |
| `appt` | `appartement` | 141 | review: merge |
| `instrumentalisé` | `instrumentaliser` | 23 | review: merge |
| `libraires` | `libraire` | 185 | review: merge |
| `émancipatrice` | `émancipateur` | 191 | review: merge |
| `exigus` | `exigu` | 150 | review: merge |
| `remede` | `remède` | 160 | review: merge |
| `affuté` | `affûté` | 200 | review: merge |
| `dargent` | `argent` | 172 | review: merge |
| `enfaite` | `en fait` | 155 | review: merge |
| `rock'n` | `rock'n'roll` | 162 | review: merge |
| `saisonniere` | `saisonnier` | 139 | review: merge |
| `tiédi` | `tiédir` | 151 | review: merge |
| `appetit` | `appétit` | 148 | review: merge |
| `ladministration` | `administration` | 135 | review: merge |
| `simpa` | `sympa` | 168 | review: merge |
| `anticorruption` | `anti-corruption` | 207 | review: merge |
| `enligne` | `en ligne` | 143 | review: merge |
| `indéfinir` | `indéfini` | 120 | review: merge |
| `pings` | `ping` | 168 | review: merge |
| `concurence` | `concurrence` | 145 | review: merge |
| `matire` | `matière` | 129 | review: merge |
| `jespere` | `espérer` | 142 | review: merge |
| `léducation` | `éducation` | 134 | review: merge |
| `téléscopique` | `télescopique` | 129 | review: merge |
| `demploi` | `emploi` | 179 | review: merge |
| `mafieuse` | `mafieux` | 109 | review: merge |
| `bordé` | `border` | 25 | review: merge |
| `précise` | `précis` | 103 | review: merge |
| `figures` | `figure` | 300 | review: merge |
| `pétrendre` | `pétrir` | 115 | review: merge |
| `débitrice` | `débiteur` | 129 | review: merge |
| `jouxtant` | `jouxter` | 301 | review: merge |
| `quebecois` | `québécois` | 93 | review: merge |
| `diodes` | `diode` | 37 | review: merge |
| `picarde` | `picard` | 71 | review: merge |
| `aniser` | `anisé` | 194 | review: merge |
| `pocatière` | `la pocatière` | 123 | review: merge |
| `traversière` | `traversier` | 239 | review: merge |
| `azulejos` | `azulejo` | 127 | review: merge |
| `choississez` | `choisir` | 126 | review: merge |
| `dernire` | `dernier` | 144 | review: merge |
| `fourmil` | `fourmiller` | 197 | review: merge |
| `référençant` | `référencer` | 134 | review: merge |
| `génèrer` | `générer` | 48 | review: merge |
| `maizena` | `maïzena` | 155 | review: merge |
| `rajeunisser` | `rajeunir` | 88 | review: merge |
| `esperer` | `espérer` | 143 | review: merge |
| `pressionné` | `pressionner` | 96 | review: merge |
| `dédal` | `dédale` | 95 | review: merge |
| `hélicos` | `hélico` | 84 | review: merge |
| `apperçu` | `aperçu` | 114 | review: merge |
| `dasn` | `dans` | 135 | review: merge |
| `exceptionel` | `exceptionnel` | 110 | review: merge |
| `quads` | `quad` | 237 | review: merge |
| `enchant` | `enchanter` | 31 | review: merge |
| `problematique` | `problématique` | 124 | review: merge |
| `extention` | `extension` | 127 | review: merge |
| `plaids` | `plaid` | 317 | review: merge |
| `superette` | `supérette` | 132 | review: merge |
| `lemploi` | `emploi` | 331 | review: merge |
| `métre` | `mètre` | 127 | review: merge |
| `subtropicale` | `subtropical` | 139 | review: merge |
| `tue` | `tuer` | 627 | review: merge |
| `ampères` | `ampère` | 56 | review: merge |
| `lentreprise` | `entreprise` | 231 | review: merge |
| `reveille` | `réveiller` | 147 | review: merge |
| `sécrètent` | `sécréter` | 48 | review: merge |
| `malgrè` | `malgré` | 124 | review: merge |
| `pizzéria` | `pizzeria` | 115 | review: merge |
| `réapparait` | `réapparaître` | 120 | review: merge |
| `tudiant` | `étudiant` | 133 | review: merge |
| `courrant` | `courant` | 138 | review: merge |
| `instalation` | `installation` | 116 | review: merge |
| `maximun` | `maximum` | 128 | review: merge |
| `assainisser` | `assainir` | 33 | review: merge |
| `electorale` | `électoral` | 37 | review: merge |
| `magasinez` | `magasiner` | 46 | review: merge |
| `personel` | `personnel` | 133 | review: merge |
| `dactivité` | `activité` | 131 | review: merge |
| `gauchos` | `gaucho` | 159 | review: merge |
| `redondanter` | `redondant` | 144 | review: merge |
| `sécur` | `sécure` | 67 | review: merge |
| `deuxiéme` | `deuxième` | 124 | review: merge |
| `pizzerias` | `pizzeria` | 39 | review: merge |
| `soyer` | `être` | 127 | review: merge |
| `vincenne` | `vincennes` | 148 | review: merge |
| `camélias` | `camélia` | 129 | review: merge |
| `ilôt` | `îlot` | 21 | review: merge |
| `entreprisesplus` | `entreprise` | 47 | review: merge |
| `octobreplus` | `octobre` | 125 | review: merge |
| `shéma` | `schéma` | 109 | review: merge |
| `éléve` | `élève` | 124 | review: merge |
| `bizzare` | `bizarre` | 111 | review: merge |
| `fromagère` | `fromager` | 88 | review: merge |
| `outrancière` | `outrancier` | 54 | review: merge |
| `sultat` | `résultat` | 146 | review: merge |
| `bretonneux` | `montigny-le-bretonneux` | 133 | review: merge |
| `raidire` | `raidir` | 100 | review: merge |
| `senseï` | `sensei` | 144 | review: merge |
| `chlorella` | `chlorelle` | 96 | review: merge |
| `lanalyse` | `analyse` | 117 | review: merge |
| `nosocomiale` | `nosocomial` | 278 | review: merge |
| `tatoo` | `tatouage` | 123 | review: merge |
| `enserre` | `enserrer` | 42 | review: merge |
| `savoyarder` | `savoyard` | 207 | review: merge |
| `twitt` | `tweet` | 107 | review: merge |
| `conquistadors` | `conquistador` | 59 | review: merge |
| `eternité` | `éternité` | 129 | review: merge |
| `vallons` | `vallon` | 46 | review: merge |
| `barême` | `barème` | 98 | review: merge |
| `ritable` | `véritable` | 91 | review: merge |
| `verifie` | `vérifier` | 113 | review: merge |
| `expansée` | `expansé` | 90 | review: merge |
| `règner` | `régner` | 121 | review: merge |
| `tuni` | `tunis` | 100 | review: merge |
| `décidement` | `décidément` | 103 | review: merge |
| `novembreplus` | `novembre` | 110 | review: merge |
| `prévisionnelle` | `prévisionnel` | 140 | review: merge |
| `saigné` | `saignée` | 22 | review: merge |
| `succs` | `succès` | 92 | review: merge |
| `ébulition` | `ébullition` | 90 | review: merge |
| `labélisé` | `labelliser` | 137 | review: merge |
| `parfais` | `parfait` | 113 | review: merge |
| `produitsplus` | `produit` | 100 | review: merge |
| `rponse` | `réponse` | 94 | review: merge |
| `companie` | `compagnie` | 99 | review: merge |
| `différentesplus` | `différent` | 68 | review: merge |
| `kpop` | `k-pop` | 102 | review: merge |
| `récupèrer` | `récupérer` | 121 | review: merge |
| `ardennaise` | `ardennais` | 51 | review: merge |
| `cloturer` | `clôturer` | 92 | review: merge |
| `fourrur` | `fourrure` | 213 | review: merge |
| `terreuse` | `terreux` | 59 | review: merge |
| `antibe` | `antibes` | 67 | review: merge |
| `depense` | `dépense` | 96 | review: merge |
| `coordonateur` | `coordinateur` | 84 | review: merge |
| `jurisprudentielle` | `jurisprudentiel` | 135 | review: merge |
| `qq'un` | `quelqu'un` | 88 | review: merge |
| `tapper` | `taper` | 95 | review: merge |
| `accouple` | `accoupler` | 84 | review: merge |
| `etudie` | `étudier` | 106 | review: merge |
| `incombant` | `incomber` | 264 | review: merge |
| `passee` | `passé` | 92 | review: merge |
| `rechargeables` | `rechargeable` | 37 | review: merge |
| `bloquage` | `blocage` | 82 | review: merge |
| `craquante` | `craquant` | 162 | review: merge |
| `favorisant` | `favoriser` | 95 | review: merge |
| `lalcool` | `alcool` | 133 | review: merge |
| `ncasseur` | `casseur` | 116 | review: merge |
| `polos` | `polo` | 154 | review: merge |
| `thailande` | `thaïlande` | 75 | review: merge |
| `boxs` | `box` | 111 | review: merge |
| `convainquant` | `convaincant` | 96 | review: merge |
| `enfoirés` | `enfoiré` | 238 | review: merge |
| `respirante` | `respirant` | 45 | review: merge |
| `solub` | `soluble` | 27 | review: merge |
| `caractére` | `caractère` | 86 | review: merge |
| `lutilisateur` | `utilisateur` | 82 | review: merge |
| `ncessaire` | `nécessaire` | 87 | review: merge |
| `suaf` | `suave` | 119 | review: merge |
| `colloc` | `coloc` | 87 | review: merge |
| `decors` | `décor` | 82 | review: merge |
| `elaborée` | `élaborer` | 89 | review: merge |
| `luniversité` | `université` | 77 | review: merge |
| `rapidos` | `rapido` | 89 | review: merge |
| `hasardeuse` | `hasardeux` | 49 | review: merge |
| `jase` | `jaser` | 33 | review: merge |
| `lumiére` | `lumière` | 80 | review: merge |
| `recheche` | `recherche` | 83 | review: merge |
| `savan` | `savane` | 254 | review: merge |
| `abscence` | `absence` | 99 | review: merge |
| `désirant` | `désirer` | 51 | review: merge |
| `gobe` | `gober` | 74 | review: merge |
| `infernale` | `infernal` | 62 | review: merge |
| `léconomie` | `économie` | 85 | review: merge |
| `newletter` | `newsletter` | 77 | review: merge |
| `donnee` | `donnée` | 126 | review: merge |
| `genous` | `genou` | 61 | review: merge |
| `motivante` | `motivant` | 131 | review: merge |
| `zips` | `zip` | 42 | review: merge |
| `amenage` | `aménagé` | 83 | review: merge |
| `bobi` | `bobine` | 43 | review: merge |
| `daprès` | `d'après` | 75 | review: merge |
| `entré` | `entrée` | 178 | review: merge |
| `percutaner` | `percutané` | 32 | review: merge |
| `sécret` | `sécréter` | 117 | review: merge |
| `epidémie` | `épidémie` | 131 | review: merge |
| `laccès` | `accès` | 93 | review: merge |
| `qualifiante` | `qualifiant` | 208 | review: merge |
| `gazs` | `gaz` | 52 | review: merge |
| `lgant` | `élégant` | 61 | review: merge |
| `ouverter` | `ouvert` | 118 | review: merge |
| `sapplique` | `appliquer` | 72 | review: merge |
| `truit` | `truite` | 1,444 | review: merge |
| `extèrieur` | `extérieur` | 73 | review: merge |
| `locos` | `loco` | 21 | review: merge |
| `addis-abeba` | `addis abeba` | 305 | review: merge |
| `materiels` | `matériel` | 90 | review: merge |
| `points-clé` | `point-clé` | 90 | review: merge |
| `socio-culturelle` | `socioculturel` | 43 | review: merge |
| `auteurs-compositeur` | `auteur-compositeur` | 86 | review: merge |
| `collectors` | `collector` | 65 | review: merge |
| `electoral` | `électoral` | 152 | review: merge |
| `flash-ball` | `flashball` | 86 | review: merge |
| `r’n’b` | `rnb` | 74 | review: merge |
| `tables-ronde` | `table ronde` | 87 | review: merge |
| `états-nation` | `état-nation` | 76 | review: merge |
| `belles-sœur` | `belle-sœur` | 56 | review: merge |
| `courses-poursuite` | `course-poursuite` | 51 | review: merge |
| `delphin` | `delphine` | 63 | review: merge |
| `multi-services` | `multiservice` | 69 | review: merge |
| `soutenabl` | `soutenable` | 78 | review: merge |
| `cyber-harcèlement` | `cyberharcèlement` | 75 | review: merge |
| `demi-dieux` | `demi-dieu` | 81 | review: merge |
| `est-a-dire` | `c'est-à-dire` | 87 | review: merge |
| `piou-piou` | `pioupiou` | 62 | review: merge |
| `ré-ouvert` | `rouvrir` | 66 | review: merge |
| `ex-libri` | `ex-libris` | 26 | review: merge |
| `laptops` | `laptop` | 73 | review: merge |
| `namaste` | `namasté` | 72 | review: merge |
| `relic` | `relique` | 67 | review: merge |
| `souples` | `souple` | 81 | review: merge |
| `wallonn` | `wallon` | 154 | review: merge |
| `canadiens-français` | `canadien-français` | 69 | review: merge |
| `extra-conjugale` | `extraconjugal` | 95 | review: merge |
| `quatre-épice` | `quatre-épices` | 64 | review: merge |
| `tailli` | `taillis` | 104 | review: merge |
| `ultra-libéralisme` | `ultralibéralisme` | 64 | review: merge |
| `agrégats` | `agrégat` | 28 | review: merge |
| `athenes` | `athènes` | 56 | review: merge |
| `mah-jong` | `mahjong` | 56 | review: merge |
| `ouat` | `ouate` | 46 | review: merge |
| `secrétaire-général` | `secrétaire général` | 73 | review: merge |
| `tresigny` | `fontenay-trésigny` | 53 | review: merge |
| `criteres` | `critère` | 74 | review: merge |
| `cégeps` | `cégep` | 36 | review: merge |
| `femblable` | `semblable` | 51 | review: merge |
| `groseil` | `groseille` | 44 | review: merge |
| `provence-alpes-cote-dazur` | `provence-alpes-côte d'azur` | 46 | review: merge |
| `sélective` | `sélectif` | 120 | review: merge |
| `fait-divers` | `fait divers` | 61 | review: merge |
| `maquilleux` | `maquilleur` | 90 | review: merge |
| `play-back` | `playback` | 66 | review: merge |
| `porte-encen` | `porte-encens` | 69 | review: merge |
| `pré-assemblé` | `préassembler` | 60 | review: merge |
| `sauterel` | `sauterelle` | 25 | review: merge |
| `valdôtaine` | `valdôtain` | 42 | review: merge |
| `waow` | `waouh` | 67 | review: merge |
| `zeta` | `zêta` | 67 | review: merge |
| `électro-magnétique` | `électromagnétique` | 41 | review: merge |
| `accords-cadres` | `accord-cadre` | 45 | review: merge |
| `arabo-andalouse` | `arabo-andalou` | 50 | review: merge |
| `décisionnelle` | `décisionnel` | 208 | review: merge |
| `laposte` | `poste` | 67 | review: merge |
| `multi-sport` | `multisport` | 82 | review: merge |
| `semi-finis` | `semi-fini` | 88 | review: merge |
| `shoa` | `shoah` | 57 | review: merge |
| `test-achat` | `test-achats` | 25 | review: merge |
| `ambrée` | `ambré` | 64 | review: merge |
| `chenau` | `chenal` | 104 | review: merge |
| `evènementiel` | `événementiel` | 60 | review: merge |
| `francs-tireur` | `franc-tireur` | 74 | review: merge |
| `goyim` | `goy` | 69 | review: merge |
| `longues-vue` | `longue-vue` | 53 | review: merge |
| `meneal` | `meneau` | 54 | review: merge |
| `hong-kong` | `hong kong` | 621 | review: merge |
| `viêt-nam` | `vietnam` | 197 | review: merge |
| `côte-d’ivoire` | `côte d'ivoire` | 167 | review: merge |
| `belarus` | `bélarus` | 96 | review: merge |
| `polynésienn` | `polynésien` | 103 | review: merge |
| `transactionnelle` | `transactionnel` | 135 | review: merge |
| `ultrapériphériqu` | `ultrapériphérique` | 23 | review: merge |
| `antien` | `antienne` | 162 | review: merge |
| `cils` | `cil` | 101 | review: merge |
| `mouliné` | `mouliner` | 61 | review: merge |
| `ores-et-déjà` | `d'ores et déjà` | 71 | review: merge |
| `privés` | `privé` | 76 | review: merge |
| `aérobi` | `aérobie` | 38 | review: merge |
| `enseignant-e-s` | `enseignant` | 119 | review: merge |
| `gri-gri` | `grigri` | 120 | review: merge |
| `implantabl` | `implantable` | 42 | review: merge |
| `orangs-outan` | `orang-outan` | 73 | review: merge |
| `psychanalyst` | `psychanalyste` | 81 | review: merge |
| `sous-cutaner` | `sous-cutané` | 57 | review: merge |
| `auteure-compositrice-interprète` | `auteur-compositeur-interprète` | 78 | review: merge |
| `businessmen` | `businessman` | 66 | review: merge |
| `casse-brique` | `casse-briques` | 66 | review: merge |
| `cirru` | `cirrus` | 49 | review: merge |
| `fontenay-aux-rose` | `fontenay-aux-roses` | 26 | review: merge |
| `speed-dating` | `speed dating` | 84 | review: merge |
| `cycliqu` | `cyclique` | 189 | review: merge |
| `dégain` | `dégaine` | 67 | review: merge |
| `francaises` | `français` | 66 | review: merge |
| `multi-fonctions` | `multifonction` | 75 | review: merge |
| `dyspné` | `dyspnée` | 42 | review: merge |
| `pastil` | `pastille` | 313 | review: merge |
| `adaptabl` | `adaptable` | 128 | review: merge |
| `cest-à-dire` | `c'est-à-dire` | 59 | review: merge |
| `cornéenn` | `cornéen` | 34 | review: merge |
| `cyclos` | `cyclo` | 224 | review: merge |
| `endéan` | `endéans` | 106 | review: merge |
| `hypersensibl` | `hypersensible` | 100 | review: merge |
| `mi-raisin` | `mi-figue mi-raisin` | 74 | review: merge |
| `élèves-ingénieur` | `élève-ingénieur` | 72 | review: merge |
| `antimalware` | `anti-malware` | 63 | review: merge |
| `auto-contrôle` | `autocontrôle` | 79 | review: merge |
| `bio-informatique` | `bioinformatique` | 76 | review: merge |
| `co-propriété` | `copropriété` | 65 | review: merge |
| `coriac` | `coriace` | 37 | review: merge |
| `glos` | `gloss` | 157 | review: merge |
| `kseur` | `el kseur` | 46 | review: merge |
| `moissonneux` | `moissonneuse` | 50 | review: merge |
| `norvege` | `norvège` | 58 | review: merge |
| `serenite` | `sérénité` | 59 | review: merge |
| `alpaca` | `alpaga` | 66 | review: merge |
| `boutons-poussoir` | `bouton-poussoir` | 62 | review: merge |
| `charnell` | `charnel` | 51 | review: merge |
| `gaullist` | `gaulliste` | 195 | review: merge |
| `mardi-gras` | `mardi gras` | 62 | review: merge |
| `ré-ouverture` | `réouverture` | 62 | review: merge |
| `torie` | `tory` | 43 | review: merge |
| `wenge` | `wengé` | 57 | review: merge |
| `affairist` | `affairiste` | 38 | review: merge |
| `antimicrobienn` | `antimicrobien` | 70 | review: merge |
| `co-financement` | `cofinancement` | 69 | review: merge |
| `cristalline` | `cristallin` | 1,083 | review: merge |
| `désuèt` | `désuet` | 108 | review: merge |
| `griffes` | `griffe` | 512 | review: merge |
| `pré-défini` | `prédéfini` | 60 | review: merge |
| `sex-toys` | `sextoy` | 66 | review: merge |
| `brrrr` | `brr` | 63 | review: merge |
| `mont-blanc` | `mont blanc` | 1,301 | review: merge |
| `grand-est` | `grand est` | 246 | review: merge |
| `burkina-faso` | `burkina faso` | 115 | review: merge |
| `mycox` | `mycose` | 52 | review: merge |
| `post-doctoral` | `postdoctoral` | 123 | review: merge |
| `péri-scolaire` | `périscolaire` | 69 | review: merge |
| `reves` | `rêve` | 74 | review: merge |
| `auto-répondeur` | `autorépondeur` | 62 | review: merge |
| `bourbonnaise` | `bourbonnais` | 63 | review: merge |
| `candidat-e-s` | `candidat` | 91 | review: merge |
| `co-réalisé` | `coréaliser` | 69 | review: merge |
| `faramineus` | `faramineux` | 23 | review: merge |
| `palestin` | `palestine` | 21 | review: merge |
| `surprises` | `surprise` | 79 | review: merge |
| `terminée` | `terminer` | 101 | review: merge |
| `érogèn` | `érogène` | 21 | review: merge |
| `arbrisseal` | `arbrisseau` | 75 | review: merge |
| `cras` | `crasse` | 230 | review: merge |
| `distortion` | `distorsion` | 88 | review: merge |
| `etats-membres` | `état membre` | 52 | review: merge |
| `manceaux` | `manceau` | 57 | review: merge |
| `tridimensionnell` | `tridimensionnel` | 79 | review: merge |
| `auto-partage` | `autopartage` | 81 | review: merge |
| `bouil` | `bouille` | 21 | review: merge |
| `etrangeres` | `étranger` | 68 | review: merge |
| `ghaza` | `gaza` | 56 | review: merge |
| `hexagon` | `hexagone` | 127 | review: merge |
| `inconsolabl` | `inconsolable` | 21 | review: merge |
| `pré-établi` | `préétabli` | 73 | review: merge |
| `qubec` | `québec` | 75 | review: merge |
| `reglements` | `règlement` | 74 | review: merge |
| `securise` | `sécurisé` | 81 | review: merge |
| `mandalas` | `mandala` | 102 | review: merge |
| `porte-cart` | `porte-cartes` | 72 | review: merge |
| `transactionnell` | `transactionnel` | 85 | review: merge |
| `zadist` | `zadiste` | 129 | review: merge |
| `a-t’il` | `avoir` | 73 | review: merge |
| `anesthesie` | `anesthésie` | 55 | review: merge |
| `anti-statique` | `antistatique` | 73 | review: merge |
| `psychosociaux` | `psychosocial` | 70 | review: merge |
| `rassoul` | `rhassoul` | 70 | review: merge |
| `soulard` | `soûlard` | 70 | review: merge |
| `anglicane` | `anglican` | 225 | review: merge |
| `anti-social` | `antisocial` | 108 | review: merge |
| `etat-nation` | `état-nation` | 84 | review: merge |
| `hypochondre` | `hypocondre` | 60 | review: merge |
| `lampe-torche` | `lampe torche` | 56 | review: merge |
| `militant-e-s` | `militant` | 82 | review: merge |
| `physali` | `physalis` | 52 | review: merge |
| `porte-serviette` | `porte-serviettes` | 87 | review: merge |
| `pré-adolescent` | `préadolescent` | 69 | review: merge |
| `velizy` | `vélizy-villacoublay` | 76 | review: merge |
| `beirut` | `beyrouth` | 89 | review: merge |
| `combi-short` | `combishort` | 56 | review: merge |
| `econome` | `économe` | 64 | review: merge |
| `ingre` | `ingres` | 22 | review: merge |
| `leurope` | `europe` | 61 | review: merge |
| `niveleux` | `niveleuse` | 46 | review: merge |
| `vaisel` | `vaisselle` | 88 | review: merge |
| `wcs` | `wc` | 80 | review: merge |
| `altruist` | `altruiste` | 99 | review: merge |
| `anti-patinage` | `antipatinage` | 62 | review: merge |
| `boas` | `boa` | 99 | review: merge |
| `question-là` | `question` | 43 | review: merge |
| `réservabl` | `réservable` | 55 | review: merge |
| `co-financé` | `cofinancer` | 66 | review: merge |
| `cosinu` | `cosinus` | 94 | review: merge |
| `exhibér` | `exhiber` | 42 | review: merge |
| `inter-saison` | `intersaison` | 66 | review: merge |
| `isolants` | `isolant` | 61 | review: merge |
| `linstitut` | `institut` | 56 | review: merge |
| `octie` | `octies` | 70 | review: merge |
| `salle-à-manger` | `salle à manger` | 58 | review: merge |
| `skiab` | `skiable` | 68 | review: merge |
| `stimulu` | `stimulus` | 46 | review: merge |
| `hématit` | `hématite` | 87 | review: merge |
| `larbre` | `arbre` | 55 | review: merge |
| `tendinit` | `tendinite` | 85 | review: merge |
| `chéneal` | `chéneau` | 65 | review: merge |
| `frutti` | `tutti frutti` | 80 | review: merge |
| `inch'allah` | `inchallah` | 75 | review: merge |
| `interarme` | `interarmes` | 87 | review: merge |
| `menages` | `ménage` | 59 | review: merge |
| `parametrer` | `paramétrer` | 86 | review: merge |
| `plénitud` | `plénitude` | 26 | review: merge |
| `quant-à` | `quant à` | 76 | review: merge |
| `tamtam` | `tam-tam` | 69 | review: merge |
| `valorisabl` | `valorisable` | 85 | review: merge |
| `auxdit` | `ledit` | 121 | review: merge |
| `commandites` | `commandite` | 50 | review: merge |
| `criss` | `crisse` | 110 | review: merge |
| `dernieres` | `dernier` | 65 | review: merge |
| `etr` | `être` | 109 | review: merge |
| `lacé` | `lacer` | 114 | review: merge |
| `oubliez-pas` | `oublier` | 73 | review: merge |
| `psycho-social` | `psychosocial` | 248 | review: merge |
| `anti-microbien` | `antimicrobien` | 65 | review: merge |
| `copilot` | `copilote` | 76 | review: merge |
| `defensive` | `défensif` | 71 | review: merge |
| `diplomes` | `diplôme` | 89 | review: merge |
| `irréell` | `irréel` | 68 | review: merge |
| `automna` | `automnal` | 119 | review: merge |
| `bareme` | `barème` | 64 | review: merge |
| `browni` | `brownie` | 40 | review: merge |
| `evolutive` | `évolutif` | 75 | review: merge |
| `images-clé` | `image-clé` | 103 | review: merge |
| `mercie` | `merci` | 78 | review: merge |
| `translat` | `translater` | 53 | review: merge |
| `après-coup` | `après coup` | 85 | review: merge |
| `jean's` | `jean` | 69 | review: merge |
| `noooon` | `non` | 68 | review: merge |
| `trimbal` | `trimballer` | 50 | review: merge |
| `américan` | `américain` | 66 | review: merge |
| `co-directrice` | `codirecteur` | 75 | review: merge |
| `dautres` | `autre` | 119 | review: merge |
| `mi-figue` | `mi-figue mi-raisin` | 75 | review: merge |
| `millefeuil` | `mille-feuille` | 92 | review: merge |
| `pan-européen` | `paneuropéen` | 67 | review: merge |
| `préjudiciell` | `préjudiciel` | 70 | review: merge |
| `shoppez` | `shopper` | 58 | review: merge |
| `vals` | `valser` | 171 | review: merge |
| `centres-bourgs` | `centre-bourg` | 60 | review: merge |
| `eucaryot` | `eucaryote` | 118 | review: merge |
| `jur` | `jurer` | 63 | review: merge |
| `micro-climat` | `microclimat` | 69 | review: merge |
| `multisports` | `multisport` | 88 | review: merge |
| `deces` | `décès` | 66 | review: merge |
| `frileus` | `frileux` | 128 | review: merge |
| `k-bis` | `kbis` | 66 | review: merge |
| `lidentité` | `identité` | 52 | review: merge |
| `côte-des-neige` | `côte-des-neiges` | 92 | review: merge |
| `ile-rousse` | `île-rousse` | 50 | review: merge |
| `marche-pied` | `marchepied` | 75 | review: merge |
| `tsigan` | `tsigane` | 91 | review: merge |
| `consume` | `consumer` | 27 | review: merge |
| `hand-ball` | `handball` | 69 | review: merge |
| `hors-service` | `hors service` | 59 | review: merge |
| `long-temps` | `longtemps` | 32 | review: merge |
| `micro-brasserie` | `microbrasserie` | 66 | review: merge |
| `tees` | `tee` | 68 | review: merge |
| `apétit` | `appétit` | 52 | review: merge |
| `auto-promotion` | `autopromotion` | 63 | review: merge |
| `derive` | `dériver` | 62 | review: merge |
| `multi-tâche` | `multitâche` | 28 | review: merge |
| `obscurantist` | `obscurantiste` | 55 | review: merge |
| `reeducation` | `rééducation` | 71 | review: merge |
| `ardéchoise` | `ardéchois` | 80 | review: merge |
| `champion’s` | `champion` | 51 | review: merge |
| `inscrits` | `inscrit` | 54 | review: merge |
| `manila` | `manille` | 56 | review: merge |
| `muett` | `muet` | 235 | review: merge |
| `néo-colonialisme` | `néocolonialisme` | 57 | review: merge |
| `ré-ouvrir` | `rouvrir` | 65 | review: merge |
| `thesaurus` | `thésaurus` | 73 | review: merge |
| `béta-carotène` | `bêta-carotène` | 55 | review: merge |
| `cordelett` | `cordelette` | 39 | review: merge |
| `dépt` | `département` | 43 | review: merge |
| `oecd` | `ocde` | 57 | review: merge |
| `baillon` | `bâillon` | 56 | review: merge |
| `co-dirigé` | `codiriger` | 63 | review: merge |
| `dérail` | `dérailler` | 68 | review: merge |
| `enfants-soldat` | `enfant soldat` | 61 | review: merge |
| `famer` | `famé` | 62 | review: merge |
| `par-contre` | `par contre` | 61 | review: merge |
| `roan` | `roanne` | 90 | review: merge |
| `sournoix` | `sournois` | 20 | review: merge |
| `anti-chocs` | `antichoc` | 59 | review: merge |
| `blvd` | `boulevard` | 70 | review: merge |
| `caroussel` | `carrousel` | 56 | review: merge |
| `epilogue` | `épilogue` | 54 | review: merge |
| `fausse-couche` | `fausse couche` | 67 | review: merge |
| `physiopathologiqu` | `physiopathologique` | 53 | review: merge |
| `toulousai` | `toulousain` | 68 | review: merge |
| `aixoise` | `aixois` | 49 | review: merge |
| `arboricol` | `arboricole` | 45 | review: merge |
| `oprationnel` | `opérationnel` | 47 | review: merge |
| `rabattu` | `rabattre` | 94 | review: merge |
| `standby` | `stand-by` | 85 | review: merge |
| `waouw` | `waouh` | 68 | review: merge |
| `antisionist` | `antisioniste` | 56 | review: merge |
| `brayer` | `braire` | 52 | review: merge |
| `intgrer` | `intégrer` | 46 | review: merge |
| `louest` | `ouest` | 61 | review: merge |
| `pruniers` | `prunier` | 24 | review: merge |
| `recourbe-cil` | `recourbe-cils` | 81 | review: merge |
| `yogurt` | `yaourt` | 62 | review: merge |
| `artistes-auteur` | `artiste-auteur` | 60 | review: merge |
| `binationau` | `binational` | 108 | review: merge |
| `crispér` | `crisper` | 26 | review: merge |
| `elysees` | `élysée` | 56 | review: merge |
| `hubri` | `hubris` | 28 | review: merge |
| `ouff` | `ouf` | 52 | review: merge |
| `pré-commandé` | `précommander` | 58 | review: merge |
| `représentant-e-s` | `représentant` | 63 | review: merge |
| `socio-professionnelle` | `socioprofessionnel` | 149 | review: merge |
| `anti-musulmans` | `anti-musulman` | 69 | review: merge |
| `enoncé` | `énoncé` | 71 | review: merge |
| `genova` | `gênes` | 56 | review: merge |
| `poet` | `poète` | 37 | review: merge |
| `prospectu` | `prospectus` | 259 | review: merge |
| `reglementaires` | `réglementaire` | 69 | review: merge |
| `sous-préfète` | `sous-préfet` | 64 | review: merge |
| `ébola` | `ebola` | 61 | review: merge |
| `auto-proclamés` | `autoproclamé` | 64 | review: merge |
| `calif` | `calife` | 71 | review: merge |
| `nightclub` | `night-club` | 62 | review: merge |
| `tourangeal` | `tourangeau` | 96 | review: merge |
| `webradios` | `webradio` | 55 | review: merge |
| `dentrepris` | `entreprise` | 85 | review: merge |
| `emplois-jeune` | `emploi-jeune` | 39 | review: merge |
| `in-extremis` | `in extremis` | 30 | review: merge |
| `là-aussi` | `là aussi` | 57 | review: merge |
| `tactiles` | `tactile` | 32 | review: merge |
| `topaz` | `topaze` | 76 | review: merge |
| `y-compris` | `y compris` | 69 | review: merge |
| `adaptogèn` | `adaptogène` | 64 | review: merge |
| `batie` | `bâtir` | 50 | review: merge |
| `débroussailleux` | `débroussailleuse` | 93 | review: merge |
| `exposants` | `exposant` | 39 | review: merge |
| `ju-jitsu` | `jujitsu` | 61 | review: merge |
| `mal-voyant` | `malvoyant` | 63 | review: merge |
| `pré-payé` | `prépayé` | 44 | review: merge |
| `kebabs` | `kebab` | 63 | review: merge |
| `jerseys` | `jersey` | 60 | review: merge |
| `lalopécie` | `alopécie` | 45 | review: merge |
| `maniabl` | `maniable` | 39 | review: merge |
| `mère-fil` | `mère-fille` | 46 | review: merge |
| `pommes-de-terre` | `pomme de terre` | 53 | review: merge |
| `pré-pubère` | `prépubère` | 23 | review: merge |
| `queque` | `quelque` | 54 | review: merge |
| `temper` | `tempérer` | 193 | review: merge |
| `adhoc` | `ad hoc` | 64 | review: merge |
| `carolos` | `carolo` | 62 | review: merge |
| `colloques` | `colloque` | 28 | review: merge |
| `dinternet` | `internet` | 50 | review: merge |
| `mises-à-jour` | `mise à jour` | 63 | review: merge |
| `pré-traitement` | `prétraitement` | 81 | review: merge |
| `steroide` | `stéroïde` | 64 | review: merge |
| `tumeurs` | `tumeur` | 45 | review: merge |
| `évolutive` | `évolutif` | 421 | review: merge |
| `chimériqu` | `chimérique` | 69 | review: merge |
| `damoisel` | `damoiselle` | 20 | review: merge |
| `inscritpion` | `inscription` | 42 | review: merge |
| `legislative` | `législatif` | 51 | review: merge |
| `marins-pêcheur` | `marin-pêcheur` | 53 | review: merge |
| `prud'hommes` | `prud'homme` | 441 | review: merge |
| `sautil` | `sautiller` | 39 | review: merge |
| `anglo-normande` | `anglo-normand` | 87 | review: merge |
| `buildings` | `building` | 55 | review: merge |
| `catapult` | `catapulte` | 74 | review: merge |
| `conges` | `congé` | 44 | review: merge |
| `el-fitr` | `aïd` | 63 | review: merge |
| `etats-nations` | `état-nation` | 72 | review: merge |
| `laborer` | `labourer` | 45 | review: merge |
| `pit-bull` | `pitbull` | 68 | review: merge |
| `premieres` | `premier` | 53 | review: merge |
| `soit-même` | `soi-même` | 66 | review: merge |
| `sous-secteurs` | `sous-secteur` | 71 | review: merge |
| `spirulin` | `spiruline` | 54 | review: merge |
| `stratgique` | `stratégique` | 30 | review: merge |
| `thionvil` | `thionville` | 38 | review: merge |
| `merciiiii` | `merci` | 60 | review: merge |
| `paloise` | `palois` | 70 | review: merge |
| `sourds-muet` | `sourd-muet` | 58 | review: merge |
| `mitzvah` | `bar-mitzvah` | 64 | review: merge |
| `moments-clé` | `moment-clé` | 59 | review: merge |
| `moufl` | `moufle` | 61 | review: merge |
| `paraitr` | `paraître` | 45 | review: merge |
| `queue-de-cheval` | `queue de cheval` | 70 | review: merge |
| `re-création` | `recréation` | 63 | review: merge |
| `vedas` | `veda` | 48 | review: merge |
| `quotes-part` | `quote-part` | 63 | review: merge |
| `st-jacque` | `saint-jacques` | 19 | review: merge |
| `vademecum` | `vade-mecum` | 57 | review: merge |
| `érogè` | `érogène` | 105 | review: merge |
| `avisvou` | `avis` | 52 | review: merge |
| `auto-critique` | `autocritique` | 54 | review: merge |
| `éclux` | `écluse` | 551 | review: merge |
| `ande` | `andes` | 36 | review: merge |
| `bloc-not` | `bloc-notes` | 79 | review: merge |
| `bulbes` | `bulbe` | 57 | review: merge |
| `ce-dernier` | `dernier` | 61 | review: merge |
| `horizontale` | `horizontal` | 644 | review: merge |
| `vallonner` | `vallonné` | 370 | review: merge |
| `ioder` | `iodé` | 262 | review: merge |
| `coauteur` | `co-auteur` | 452 | review: merge |
| `pensé` | `pensée` | 439 | review: merge |
| `grisé` | `griser` | 102 | review: merge |
| `décortiqué` | `décortiquer` | 21 | review: merge |
| `réceptrice` | `récepteur` | 21 | review: merge |
| `chouchoute` | `chouchou` | 105 | review: merge |
| `menstrue` | `menstrues` | 115 | review: merge |
| `différenciant` | `différencier` | 88 | review: merge |
| `inactivé` | `inactiver` | 49 | review: merge |
| `protége` | `protégé` | 103 | review: merge |
| `relache` | `relâche` | 85 | review: merge |
| `tauri` | `taurin` | 30 | review: merge |
| `varoise` | `varois` | 166 | review: merge |
| `œuvr` | `œuvrer` | 268 | review: merge |
| `chapître` | `chapitre` | 80 | review: merge |
| `diabolos` | `diabolo` | 57 | review: merge |
| `désespérement` | `désespérément` | 69 | review: merge |
| `gachis` | `gâchis` | 23 | review: merge |
| `lamel` | `lamelle` | 33 | review: merge |
| `pointuer` | `pointu` | 146 | review: merge |
| `socièté` | `société` | 67 | review: merge |
| `controlée` | `contrôler` | 23 | review: merge |
| `entrepreunariat` | `entrepreneuriat` | 66 | review: merge |
| `maitrises` | `maîtriser` | 58 | review: merge |
| `pelerin` | `pèlerin` | 64 | review: merge |
| `rabattue` | `rabattre` | 26 | review: merge |
| `suceptible` | `susceptible` | 47 | review: merge |
| `ciliées` | `cilié` | 66 | review: merge |
| `difficultée` | `difficulté` | 66 | review: merge |
| `ecosystème` | `écosystème` | 106 | review: merge |
| `fictionnelle` | `fictionnel` | 102 | review: merge |
| `marn` | `marne` | 24 | review: merge |
| `programe` | `programme` | 79 | review: merge |
| `séquentielle` | `séquentiel` | 103 | review: merge |
| `azurer` | `azuré` | 76 | review: merge |
| `chihuahuas` | `chihuahua` | 52 | review: merge |
| `depôt` | `dépôt` | 70 | review: merge |
| `elargissez` | `élargir` | 65 | review: merge |
| `mesme` | `même` | 117 | review: merge |
| `objectifplus` | `objectif` | 90 | review: merge |
| `relativeplus` | `relatif` | 70 | review: merge |
| `traditionel` | `traditionnel` | 65 | review: merge |
| `bandante` | `bandant` | 148 | review: merge |
| `celeri` | `céleri` | 81 | review: merge |
| `différentielle` | `différentiel` | 84 | review: merge |
| `ephemere` | `éphémère` | 75 | review: merge |
| `labsence` | `absence` | 70 | review: merge |
| `prevenu` | `prévenu` | 68 | review: merge |
| `replongeer` | `replonger` | 95 | review: merge |
| `sagisse` | `agir` | 89 | review: merge |
| `tranquilement` | `tranquillement` | 59 | review: merge |
| `dandys` | `dandy` | 71 | review: merge |
| `effiloché` | `effilocher` | 144 | review: merge |
| `flans` | `flan` | 21 | review: merge |
| `libèrer` | `libérer` | 75 | review: merge |
| `repreneurs` | `repreneur` | 54 | review: merge |
| `tonder` | `tondre` | 89 | review: merge |
| `aquisition` | `acquisition` | 65 | review: merge |
| `charriot` | `chariot` | 73 | review: merge |
| `embeter` | `embêter` | 65 | review: merge |
| `moskve` | `moscou` | 88 | review: merge |
| `polyuréthanne` | `polyuréthane` | 23 | review: merge |
| `tonifiante` | `tonifiant` | 28 | review: merge |
| `baller` | `ballant` | 67 | review: merge |
| `bouillonnante` | `bouillonnant` | 46 | review: merge |
| `innondation` | `inondation` | 67 | review: merge |
| `mozarella` | `mozzarella` | 62 | review: merge |
| `piser` | `pisé` | 116 | review: merge |
| `renouvellé` | `renouveler` | 62 | review: merge |
| `télevision` | `télévision` | 50 | review: merge |
| `événément` | `événement` | 71 | review: merge |
| `ambience` | `ambiance` | 68 | review: merge |
| `aviner` | `aviné` | 58 | review: merge |
| `cablé` | `câbler` | 76 | review: merge |
| `discut` | `discuter` | 58 | review: merge |
| `mysterieuse` | `mystérieux` | 60 | review: merge |
| `rotules` | `rotule` | 29 | review: merge |
| `tonale` | `tonal` | 19 | review: merge |
| `baraquer` | `baraqué` | 33 | review: merge |
| `cail` | `caille` | 23 | review: merge |
| `côteau` | `coteau` | 80 | review: merge |
| `enrobez` | `enrober` | 63 | review: merge |
| `inchaallah` | `inchallah` | 66 | review: merge |
| `sitez` | `citer` | 79 | review: merge |
| `amricain` | `américain` | 57 | review: merge |
| `clignotante` | `clignotant` | 73 | review: merge |
| `dacco` | `d'accord` | 60 | review: merge |
| `ingéniérie` | `ingénierie` | 60 | review: merge |
| `limmobilier` | `immobilier` | 50 | review: merge |
| `mwa` | `moi` | 55 | review: merge |
| `nourisson` | `nourrisson` | 59 | review: merge |
| `pouv` | `pouvoir` | 55 | review: merge |
| `quadricycles` | `quadricycle` | 38 | review: merge |
| `règlementée` | `réglementer` | 52 | review: merge |
| `secteurplus` | `secteur` | 73 | review: merge |
| `suprieur` | `supérieur` | 73 | review: merge |
| `tèter` | `téter` | 43 | review: merge |
| `apprentissageplus` | `apprentissage` | 67 | review: merge |
| `baclé` | `bâcler` | 73 | review: merge |
| `constructionplus` | `construction` | 89 | review: merge |
| `customisé` | `customiser` | 79 | review: merge |
| `déconnection` | `déconnexion` | 70 | review: merge |
| `francele` | `france` | 51 | review: merge |
| `géner` | `gêner` | 87 | review: merge |
| `ladulte` | `adulte` | 53 | review: merge |
| `matine` | `matines` | 89 | review: merge |
| `pneux` | `pneu` | 27 | review: merge |
| `zombis` | `zombi` | 62 | review: merge |
| `alaise` | `alèse` | 71 | review: merge |
| `camionette` | `camionnette` | 60 | review: merge |
| `navait` | `avoir` | 69 | review: merge |
| `papillotte` | `papillote` | 66 | review: merge |
| `pétrodollars` | `pétrodollar` | 24 | review: merge |
| `shiitaké` | `shiitake` | 70 | review: merge |
| `thême` | `thème` | 56 | review: merge |
| `amincissante` | `amincissant` | 38 | review: merge |
| `ergonomiques` | `ergonomique` | 43 | review: merge |
| `fricassé` | `fricassée` | 37 | review: merge |
| `ognon` | `oignon` | 62 | review: merge |
| `stratgie` | `stratégie` | 55 | review: merge |
| `vigneronne` | `vigneron` | 55 | review: merge |
| `ére` | `ère` | 55 | review: merge |
| `auss` | `aussi` | 48 | review: merge |
| `chaqu` | `chaque` | 89 | review: merge |
| `curer` | `curé` | 1,247 | review: merge |
| `mondialiser` | `mondialisé` | 780 | review: merge |
| `encas` | `en-cas` | 373 | review: merge |
| `bonder` | `bondé` | 143 | review: merge |
| `contrepied` | `contre-pied` | 177 | review: merge |
| `babysitter` | `baby-sitter` | 161 | review: merge |
| `contrecollé` | `contrecoller` | 52 | review: merge |
| `virtualisé` | `virtualiser` | 68 | review: merge |
| `salop` | `salaud` | 129 | review: merge |
| `sexshop` | `sex-shop` | 67 | review: merge |
| `précancéreuse` | `précancéreux` | 25 | review: merge |
| `rencontr` | `rencontrer` | 81 | review: merge |
| `seroit` | `être` | 129 | review: merge |
| `ador` | `adorer` | 70 | review: merge |
| `chéque` | `chèque` | 64 | review: merge |
| `différen` | `différent` | 81 | review: merge |
| `perverx` | `pervers` | 24 | review: merge |
| `précédement` | `précédemment` | 77 | review: merge |
| `srieux` | `sérieux` | 93 | review: merge |
| `tropicalisé` | `tropicaliser` | 30 | review: merge |
| `agee` | `âgé` | 114 | review: merge |
| `competance` | `compétence` | 100 | review: merge |
| `délictuelle` | `délictuel` | 36 | review: merge |
| `etoiles` | `étoile` | 71 | review: merge |
| `malaxe` | `malaxer` | 66 | review: merge |
| `rafraichi` | `rafraîchir` | 80 | review: merge |
| `suir` | `suer` | 56 | review: merge |
| `aqueducs` | `aqueduc` | 129 | review: merge |
| `clashe` | `clasher` | 26 | review: merge |
| `diplomés` | `diplômé` | 63 | review: merge |
| `frisir` | `friser` | 28 | review: merge |
| `nonant` | `nonante` | 89 | review: merge |
| `prsente` | `présenter` | 47 | review: merge |
| `emiettez` | `émietter` | 70 | review: merge |
| `lifté` | `lifter` | 46 | review: merge |
| `metallier` | `métallier` | 61 | review: merge |
| `obscurci` | `obscurcir` | 61 | review: merge |
| `epître` | `épître` | 66 | review: merge |
| `lentretien` | `entretien` | 57 | review: merge |
| `membresplus` | `membre` | 59 | review: merge |
| `plusvoir` | `voir` | 62 | review: merge |
| `pénétre` | `pénétrer` | 61 | review: merge |
| `chalenge` | `challenge` | 70 | review: merge |
| `energi` | `énergie` | 58 | review: merge |
| `ilz` | `ils` | 90 | review: merge |
| `limpression` | `impression` | 81 | review: merge |
| `présidentplus` | `président` | 72 | review: merge |
| `ressurgisser` | `resurgir` | 105 | review: merge |
| `transcendantale` | `transcendantal` | 52 | review: merge |
| `zappe` | `zapper` | 63 | review: merge |
| `assocation` | `association` | 75 | review: merge |
| `brulés` | `brûler` | 55 | review: merge |
| `chiropractie` | `chiropraxie` | 76 | review: merge |
| `décongelé` | `décongeler` | 79 | review: merge |
| `posturale` | `postural` | 67 | review: merge |
| `requisnon` | `requis` | 55 | review: merge |
| `trilatérale` | `trilatéral` | 68 | review: merge |
| `dextraction` | `extraction` | 86 | review: merge |
| `déquipement` | `équipement` | 61 | review: merge |
| `entrainait` | `entraîner` | 71 | review: merge |
| `inoxidable` | `inoxydable` | 55 | review: merge |
| `loeuf` | `œuf` | 61 | review: merge |
| `noubliez` | `oublier` | 63 | review: merge |
| `plutt` | `plutôt` | 72 | review: merge |
| `rir` | `rire` | 66 | review: merge |
| `tés` | `té` | 36 | review: merge |
| `accedez` | `accéder` | 62 | review: merge |
| `amorto` | `amortisseur` | 67 | review: merge |
| `ayiez` | `avoir` | 48 | review: merge |
| `capuccino` | `cappuccino` | 75 | review: merge |
| `dérogatoir` | `dérogatoire` | 67 | review: merge |
| `nécéssite` | `nécessiter` | 65 | review: merge |
| `rassembleuse` | `rassembleur` | 79 | review: merge |
| `specialité` | `spécialité` | 61 | review: merge |
| `toît` | `toit` | 66 | review: merge |
| `basaner` | `basané` | 38 | review: merge |
| `composte` | `compost` | 54 | review: merge |
| `espèrons` | `espérer` | 68 | review: merge |
| `floppée` | `flopée` | 70 | review: merge |
| `grigris` | `gris-gris` | 33 | review: merge |
| `injustifée` | `injustifié` | 58 | review: merge |
| `mercière` | `mercier` | 55 | review: merge |
| `slection` | `sélection` | 67 | review: merge |
| `émacier` | `émacié` | 69 | review: merge |
| `anaérobies` | `anaérobie` | 77 | review: merge |
| `chemisé` | `chemiser` | 41 | review: merge |
| `dependant` | `dépendant` | 66 | review: merge |
| `emboite` | `emboîter` | 63 | review: merge |
| `grati` | `gratis` | 69 | review: merge |
| `kakémonos` | `kakémono` | 38 | review: merge |
| `smarphone` | `smartphone` | 57 | review: merge |
| `séléctionner` | `sélectionner` | 51 | review: merge |
| `étourdire` | `étourdir` | 30 | review: merge |
| `amarant` | `amarante` | 124 | review: merge |
| `contractualisé` | `contractualiser` | 40 | review: merge |
| `décran` | `écran` | 58 | review: merge |
| `fugueuse` | `fugueur` | 59 | review: merge |
| `prète` | `prêt` | 69 | review: merge |
| `suprimer` | `supprimer` | 56 | review: merge |
| `tiede` | `tiède` | 54 | review: merge |
| `carrire` | `carrière` | 79 | review: merge |
| `fatiguant` | `fatigant` | 63 | review: merge |
| `igloos` | `igloo` | 69 | review: merge |
| `lacheté` | `lâcheté` | 60 | review: merge |
| `moisplus` | `mois` | 48 | review: merge |
| `rgle` | `règle` | 54 | review: merge |
| `situationplus` | `situation` | 75 | review: merge |
| `tourni` | `tournis` | 245 | review: merge |
| `étéplus` | `été` | 61 | review: merge |
| `amiti` | `amitié` | 91 | review: merge |
| `communselon` | `commun` | 43 | review: merge |
| `detecté` | `détecter` | 46 | review: merge |
| `dévergondée` | `dévergondé` | 30 | review: merge |
| `euhh` | `euh` | 57 | review: merge |
| `gatif` | `négatif` | 61 | review: merge |
| `pratiquesplus` | `pratique` | 64 | review: merge |
| `stripteaseuse` | `stripteaseur` | 56 | review: merge |
| `camioneuse` | `camionneuse` | 37 | review: merge |
| `muni` | `munir` | 479 | review: merge |
| `excentrer` | `excentré` | 500 | review: merge |
| `canneler` | `cannelé` | 144 | review: merge |
| `artéfact` | `artefact` | 244 | review: merge |
| `chlorer` | `chloré` | 135 | review: merge |
| `materniser` | `maternisé` | 124 | review: merge |
| `pommer` | `pommé` | 140 | review: merge |
| `adjudicatrice` | `adjudicateur` | 49 | review: merge |
| `gameuse` | `gameur` | 71 | review: merge |
| `préconfiguré` | `préconfigurer` | 27 | review: merge |
| `équilibrant` | `équilibrer` | 152 | review: merge |
| `éberluer` | `éberlué` | 82 | review: merge |
| `offir` | `offrir` | 82 | review: merge |
| `discorder` | `discordant` | 25 | review: merge |
| `etonne` | `étonner` | 52 | review: merge |
| `grand'mère` | `grand-mère` | 68 | review: merge |
| `ponchos` | `poncho` | 107 | review: merge |
| `préparatrice` | `préparateur` | 104 | review: merge |
| `dépan` | `dépanner` | 98 | review: merge |
| `exigeance` | `exigence` | 80 | review: merge |
| `hâché` | `haché` | 103 | review: merge |
| `lactualité` | `actualité` | 58 | review: merge |
| `recupérer` | `récupérer` | 64 | review: merge |
| `voil` | `voilà` | 97 | review: merge |
| `ephèse` | `éphèse` | 64 | review: merge |
| `jetski` | `jet-ski` | 68 | review: merge |
| `metalleux` | `métalleux` | 63 | review: merge |
| `prédecesseur` | `prédécesseur` | 75 | review: merge |
| `réglab` | `réglable` | 63 | review: merge |
| `teambuilding` | `team-building` | 94 | review: merge |
| `composee` | `composé` | 74 | review: merge |
| `mobilisatrice` | `mobilisateur` | 52 | review: merge |
| `orchestrale` | `orchestral` | 24 | review: merge |
| `possèdant` | `posséder` | 70 | review: merge |
| `sormais` | `désormais` | 70 | review: merge |
| `durcisser` | `durcir` | 62 | review: merge |
| `lesté` | `lester` | 80 | review: merge |
| `procé` | `procès` | 144 | review: merge |
| `pétiolées` | `pétiolé` | 41 | review: merge |
| `scannez` | `scanner` | 75 | review: merge |
| `challengeant` | `challenger` | 65 | review: merge |
| `daugmenter` | `augmenter` | 61 | review: merge |
| `immunodéprimées` | `immunodéprimé` | 67 | review: merge |
| `lotu` | `lotus` | 382 | review: merge |
| `possèderait` | `posséder` | 77 | review: merge |
| `règlage` | `réglage` | 67 | review: merge |
| `carbonée` | `carboné` | 78 | review: merge |
| `chére` | `cher` | 78 | review: merge |
| `coresponsable` | `co-responsable` | 79 | review: merge |
| `exhorbitant` | `exorbitant` | 80 | review: merge |
| `lobjectif` | `objectif` | 72 | review: merge |
| `pourez` | `pouvoir` | 26 | review: merge |
| `sechage` | `séchage` | 64 | review: merge |
| `suffisement` | `suffisamment` | 59 | review: merge |
| `troisème` | `troisième` | 69 | review: merge |
| `assaisonnir` | `assaisonner` | 116 | review: merge |
| `entremettre` | `entremets` | 58 | review: merge |
| `halé` | `hâlé` | 53 | review: merge |
| `instantanné` | `instantané` | 72 | review: merge |
| `loffice` | `office` | 54 | review: merge |
| `numrique` | `numérique` | 60 | review: merge |
| `royaumeuni` | `royaume-uni` | 63 | review: merge |
| `uploadé` | `uploader` | 46 | review: merge |
| `accèdez` | `accéder` | 54 | review: merge |
| `doffre` | `offre` | 63 | review: merge |
| `faché` | `fâché` | 58 | review: merge |
| `maçonné` | `maçonner` | 101 | review: merge |
| `odre` | `ordre` | 65 | review: merge |
| `pitchs` | `pitch` | 22 | review: merge |
| `rattrapper` | `rattraper` | 71 | review: merge |
| `arbustive` | `arbustif` | 33 | review: merge |
| `bazard` | `bazar` | 72 | review: merge |
| `chapiteaux` | `chapiteau` | 45 | review: merge |
| `concessionaire` | `concessionnaire` | 56 | review: merge |
| `déducation` | `éducation` | 50 | review: merge |
| `nicotin` | `nicotine` | 54 | review: merge |
| `partirplus` | `partir` | 63 | review: merge |
| `pêter` | `péter` | 58 | review: merge |
| `sott` | `sot` | 31 | review: merge |
| `vigeur` | `vigueur` | 62 | review: merge |
| `anticancer` | `anti-cancer` | 69 | review: merge |
| `batîment` | `bâtiment` | 59 | review: merge |
| `deroulant` | `déroulant` | 49 | review: merge |
| `emoticone` | `émoticône` | 41 | review: merge |
| `fouin` | `fouine` | 54 | review: merge |
| `insaturés` | `insaturé` | 65 | review: merge |
| `kalanchoe` | `kalanchoé` | 51 | review: merge |
| `logicielplus` | `logiciel` | 66 | review: merge |
| `oeil` | `œil` | 63 | review: merge |
| `paramètrage` | `paramétrage` | 55 | review: merge |
| `priorisé` | `prioriser` | 24 | review: merge |
| `quattre` | `quatre` | 43 | review: merge |
| `réguliérement` | `régulièrement` | 72 | review: merge |
| `tabli` | `établi` | 55 | review: merge |
| `évenementiel` | `événementiel` | 65 | review: merge |
| `arômatique` | `aromatique` | 50 | review: merge |
| `banquaire` | `bancaire` | 71 | review: merge |
| `cafetiere` | `cafetière` | 61 | review: merge |
| `chouchous` | `chouchou` | 306 | review: merge |
| `edifié` | `édifier` | 59 | review: merge |
| `hamman` | `hammam` | 53 | review: merge |
| `invasive` | `invasif` | 71 | review: merge |
| `possedant` | `posséder` | 54 | review: merge |
| `préference` | `préférence` | 56 | review: merge |
| `remastérisé` | `remasteriser` | 39 | review: merge |
| `surbaisser` | `surbaissé` | 33 | review: merge |
| `tièdir` | `tiédir` | 50 | review: merge |
| `ébatter` | `ébattre` | 60 | review: merge |
| `appliquee` | `appliqué` | 76 | review: merge |
| `coprs` | `corps` | 61 | review: merge |
| `debugger` | `déboguer` | 70 | review: merge |
| `décroit` | `décroître` | 74 | review: merge |
| `faudrais` | `falloir` | 69 | review: merge |
| `fréquement` | `fréquemment` | 69 | review: merge |
| `jaccuzi` | `jacuzzi` | 58 | review: merge |
| `laicité` | `laïcité` | 67 | review: merge |
| `monos` | `mono` | 61 | review: merge |
| `névroser` | `névrosé` | 118 | review: merge |
| `œuvreplus` | `œuvre` | 58 | review: merge |
| `ammener` | `amener` | 58 | review: merge |
| `difficle` | `difficile` | 55 | review: merge |
| `exitant` | `excitant` | 54 | review: merge |
| `momentaner` | `momentané` | 123 | review: merge |
| `oneshot` | `one-shot` | 60 | review: merge |
| `sexuer` | `sexué` | 22 | review: merge |
| `terré` | `terrer` | 48 | review: merge |
| `visiteux` | `visiteur` | 65 | review: merge |
| `aere` | `aéré` | 56 | review: merge |
| `appareilplus` | `appareil` | 52 | review: merge |
| `automnale` | `automnal` | 66 | review: merge |
| `blottisser` | `blottir` | 52 | review: merge |
| `dénuer` | `dénué` | 691 | review: merge |
| `jihad` | `djihad` | 661 | review: merge |
| `vitaminer` | `vitaminé` | 236 | review: merge |
| `accidenter` | `accidenté` | 213 | review: merge |
| `impacté` | `impacter` | 163 | review: merge |
| `délabrer` | `délabré` | 117 | review: merge |
| `retenu` | `retenue` | 224 | review: merge |
| `responsabilit` | `responsabilité` | 76 | review: merge |
| `sècher` | `sécher` | 84 | review: merge |
| `voulai` | `vouloir` | 79 | review: merge |
| `etourisme` | `e-tourisme` | 61 | review: merge |
| `heuuu` | `heu` | 87 | review: merge |
| `mêtre` | `mètre` | 67 | review: merge |
| `pssst` | `psst` | 66 | review: merge |
| `aggressif` | `agressif` | 68 | review: merge |
| `dangeureuse` | `dangereux` | 77 | review: merge |
| `fairways` | `fairway` | 65 | review: merge |
| `opiacer` | `opiacé` | 64 | review: merge |
| `regne` | `règne` | 83 | review: merge |
| `sweats` | `sweat` | 59 | review: merge |
| `bicéphal` | `bicéphale` | 82 | review: merge |
| `geule` | `gueule` | 88 | review: merge |
| `mémos` | `mémo` | 67 | review: merge |
| `tois` | `toiser` | 46 | review: merge |
| `bénéf` | `bénef` | 77 | review: merge |
| `hévéas` | `hévéa` | 67 | review: merge |
| `parrallèle` | `parallèle` | 73 | review: merge |
| `postcoloniale` | `postcolonial` | 22 | review: merge |
| `réinvestisser` | `réinvestir` | 73 | review: merge |
| `supranationale` | `supranational` | 76 | review: merge |
| `autoportée` | `autoporté` | 22 | review: merge |
| `chauff` | `chauffer` | 213 | review: merge |
| `contraceptive` | `contraceptif` | 27 | review: merge |
| `déchange` | `échange` | 65 | review: merge |
| `ecarte` | `écarter` | 126 | review: merge |
| `lextension` | `extension` | 67 | review: merge |
| `meutre` | `meurtre` | 69 | review: merge |
| `rfrence` | `référence` | 68 | review: merge |
| `trone` | `trône` | 75 | review: merge |
| `decennie` | `décennie` | 70 | review: merge |
| `engouffré` | `engouffrer` | 68 | review: merge |
| `gaché` | `gâcher` | 72 | review: merge |
| `malodorante` | `malodorant` | 64 | review: merge |
| `obstinent` | `obstiner` | 87 | review: merge |
| `postbac` | `post-bac` | 101 | review: merge |
| `rapée` | `râpé` | 85 | review: merge |
| `régénère` | `régénérer` | 60 | review: merge |
| `ultramarine` | `ultramarin` | 35 | review: merge |
| `clientsje` | `client` | 73 | review: merge |
| `cémenté` | `cémenter` | 19 | review: merge |
| `décèder` | `décéder` | 59 | review: merge |
| `impir` | `impie` | 26 | review: merge |
| `masturbe` | `masturber` | 75 | review: merge |
| `ringarder` | `ringard` | 87 | review: merge |
| `allongée` | `allongé` | 24 | review: merge |
| `beret` | `béret` | 71 | review: merge |
| `contrle` | `contrôle` | 60 | review: merge |
| `dpart` | `départ` | 58 | review: merge |
| `equipées` | `équiper` | 67 | review: merge |
| `hicule` | `véhicule` | 73 | review: merge |
| `jamai` | `jamais` | 57 | review: merge |
| `modulab` | `modulable` | 26 | review: merge |
| `mérous` | `mérou` | 44 | review: merge |
| `occupée` | `occupé` | 71 | review: merge |
| `presqu’un` | `presque` | 102 | review: merge |
| `réouvre` | `rouvrir` | 50 | review: merge |
| `spartiat` | `spartiate` | 86 | review: merge |
| `adherent` | `adhérent` | 75 | review: merge |
| `angoissante` | `angoissant` | 92 | review: merge |
| `fidéle` | `fidèle` | 52 | review: merge |
| `maîtresses` | `maîtresse` | 67 | review: merge |
| `élastiquées` | `élastiqué` | 23 | review: merge |
| `chevauche` | `chevaucher` | 33 | review: merge |
| `européenneplus` | `européen` | 67 | review: merge |
| `fumeuse` | `fumeur` | 50 | review: merge |
| `heberge` | `héberger` | 61 | review: merge |
| `integree` | `intégré` | 75 | review: merge |
| `linflammation` | `inflammation` | 62 | review: merge |
| `passionnelle` | `passionnel` | 59 | review: merge |
| `reminéralisante` | `reminéralisant` | 35 | review: merge |
| `rrom` | `rom` | 138 | review: merge |
| `virtualisée` | `virtualiser` | 30 | review: merge |
| `bisannuelle` | `bisannuel` | 143 | review: merge |
| `contrefaite` | `contrefaire` | 94 | review: merge |
| `deroule` | `dérouler` | 68 | review: merge |
| `hostas` | `hosta` | 58 | review: merge |
| `interessés` | `intéressé` | 27 | review: merge |
| `lémission` | `émission` | 63 | review: merge |
| `naur` | `avoir` | 23 | review: merge |
| `parefeu` | `pare-feu` | 84 | review: merge |
| `racisées` | `racisé` | 37 | review: merge |
| `résil` | `résille` | 63 | review: merge |
| `œuvré` | `œuvrer` | 27 | review: merge |
| `caloducs` | `caloduc` | 35 | review: merge |
| `contrefaisant` | `contrefaire` | 61 | review: merge |
| `desolee` | `désolé` | 61 | review: merge |
| `dégriffer` | `dégriffé` | 118 | review: merge |
| `extremité` | `extrémité` | 63 | review: merge |
| `geigner` | `geindre` | 51 | review: merge |
| `harmonisant` | `harmoniser` | 88 | review: merge |
| `luit` | `luire` | 30 | review: merge |
| `nourir` | `nourrir` | 57 | review: merge |
| `pampilles` | `pampille` | 180 | review: merge |
| `pourkoi` | `pourquoi` | 61 | review: merge |
| `reservee` | `réservé` | 80 | review: merge |
| `sature` | `saturer` | 34 | review: merge |
| `torontoise` | `torontois` | 44 | review: merge |
| `élastiqués` | `élastiqué` | 20 | review: merge |
| `bossue` | `bossu` | 44 | review: merge |
| `cotoyé` | `côtoyer` | 57 | review: merge |
| `défault` | `défaut` | 76 | review: merge |
| `felicite` | `féliciter` | 57 | review: merge |
| `jaccuzzi` | `jacuzzi` | 53 | review: merge |
| `leffort` | `effort` | 54 | review: merge |
| `mensualisé` | `mensualiser` | 73 | review: merge |
| `montee` | `montée` | 66 | review: merge |
| `nîme` | `nîmes` | 74 | review: merge |
| `bocagère` | `bocager` | 45 | review: merge |
| `cereale` | `céréale` | 60 | review: merge |
| `documentje` | `document` | 53 | review: merge |
| `principesplus` | `principe` | 42 | review: merge |
| `recherch` | `recherché` | 62 | review: merge |
| `suedois` | `suédois` | 36 | review: merge |
| `cheminent` | `cheminer` | 37 | review: merge |
| `entremet` | `entremets` | 255 | review: merge |
| `stratifier` | `stratifié` | 895 | review: merge |
| `sectorielle` | `sectoriel` | 187 | review: merge |
| `ressurgir` | `resurgir` | 515 | review: merge |
| `juteuse` | `juteux` | 384 | review: merge |
| `goudronné` | `goudronner` | 105 | review: merge |
| `louloute` | `loulou` | 209 | review: merge |
| `rajeuni` | `rajeunir` | 74 | review: merge |
| `rondelette` | `rondelet` | 85 | review: merge |
| `subsistant` | `subsister` | 158 | review: merge |
| `transporteuse` | `transporteur` | 104 | review: merge |
| `amaigri` | `amaigrir` | 93 | review: merge |
| `floué` | `flouer` | 105 | review: merge |
| `autoproduit` | `autoproduire` | 68 | review: merge |
| `désargenter` | `désargenté` | 77 | review: merge |
| `restylé` | `restyler` | 80 | review: merge |
| `tuméfier` | `tuméfié` | 81 | review: merge |
| `bolchévik` | `bolchevik` | 92 | review: merge |
| `facilitatrice` | `facilitateur` | 68 | review: merge |
| `photocopir` | `photocopie` | 111 | review: merge |
| `quiproquos` | `quiproquo` | 98 | review: merge |
| `violement` | `violemment` | 82 | review: merge |
| `dinstallation` | `installation` | 60 | review: merge |
| `eclate` | `éclater` | 74 | review: merge |
| `impatien` | `impatiens` | 66 | review: merge |
| `lieudit` | `lieu-dit` | 87 | review: merge |
| `metter` | `mettre` | 75 | review: merge |
| `renové` | `rénover` | 67 | review: merge |
| `specialisé` | `spécialisé` | 75 | review: merge |
| `syndiquez` | `syndiquer` | 68 | review: merge |
| `vénitienne` | `vénitien` | 57 | review: merge |
| `bisousrépondre` | `bisou` | 85 | review: merge |
| `collégue` | `collègue` | 62 | review: merge |
| `expèrience` | `expérience` | 85 | review: merge |
| `hacké` | `hacker` | 52 | review: merge |
| `milion` | `million` | 75 | review: merge |
| `métalisée` | `métallisé` | 55 | review: merge |
| `controlleur` | `contrôleur` | 74 | review: merge |
| `lontemps` | `longtemps` | 71 | review: merge |
| `momen` | `moment` | 60 | review: merge |
| `poura` | `pouvoir` | 81 | review: merge |
| `énergetique` | `énergétique` | 67 | review: merge |
| `ecigarette` | `e-cigarette` | 77 | review: merge |
| `gnous` | `gnou` | 80 | review: merge |
| `microonde` | `micro-onde` | 78 | review: merge |
| `particulirement` | `particulièrement` | 59 | review: merge |
| `récement` | `récemment` | 90 | review: merge |
| `trèèèèès` | `très` | 76 | review: merge |
| `entete` | `en-tête` | 64 | review: merge |
| `mammouths` | `mammouth` | 39 | review: merge |
| `presidentielle` | `présidentielle` | 54 | review: merge |
| `suggere` | `suggérer` | 65 | review: merge |
| `v'la` | `voilà` | 92 | review: merge |
| `automnales` | `automnal` | 24 | review: merge |
| `dachat` | `achat` | 92 | review: merge |
| `dégraisse` | `dégraisser` | 91 | review: merge |
| `gratui` | `gratuit` | 94 | review: merge |
| `loutil` | `outil` | 59 | review: merge |
| `newyorkais` | `new-yorkais` | 71 | review: merge |
| `princep` | `princeps` | 65 | review: merge |
| `rationnaliser` | `rationaliser` | 65 | review: merge |
| `séparemment` | `séparément` | 59 | review: merge |
| `anglosaxon` | `anglo-saxon` | 100 | review: merge |
| `aujourdh'ui` | `aujourd'hui` | 61 | review: merge |
| `berçant` | `bercer` | 73 | review: merge |
| `coproduiter` | `coproduire` | 34 | review: merge |
| `dvelopper` | `développer` | 57 | review: merge |
| `ecig` | `e-cigarette` | 61 | review: merge |
| `exeption` | `exception` | 65 | review: merge |
| `héroique` | `héroïque` | 61 | review: merge |
| `lordinateur` | `ordinateur` | 55 | review: merge |
| `offrant` | `offrir` | 75 | review: merge |
| `réveler` | `révéler` | 57 | review: merge |
| `booké` | `booker` | 24 | review: merge |
| `ovu` | `ovule` | 58 | review: merge |
| `refrigérateur` | `réfrigérateur` | 102 | review: merge |
| `étonnament` | `étonnamment` | 57 | review: merge |
| `besion` | `besoin` | 56 | review: merge |
| `connaitraient` | `connaître` | 69 | review: merge |
| `evangéliste` | `évangéliste` | 35 | review: merge |
| `monoparentale` | `monoparental` | 261 | review: merge |
| `priorise` | `prioriser` | 28 | review: merge |
| `uberisation` | `ubérisation` | 58 | review: merge |
| `chronomètrer` | `chronométrer` | 121 | review: merge |
| `dingos` | `dingo` | 30 | review: merge |
| `estoient` | `être` | 65 | review: merge |
| `interresser` | `intéresser` | 66 | review: merge |
| `necessairement` | `nécessairement` | 64 | review: merge |
| `afrikaan` | `afrikaans` | 42 | review: merge |
| `amiénoise` | `amiénois` | 45 | review: merge |
| `autoporter` | `autoporté` | 132 | review: merge |
| `bierre` | `bière` | 52 | review: merge |
| `clien` | `client` | 60 | review: merge |
| `detat` | `état` | 56 | review: merge |
| `elémentaire` | `élémentaire` | 99 | review: merge |
| `juqu'à` | `jusque` | 67 | review: merge |
| `lunet` | `lunette` | 33 | review: merge |
| `nécessairesplus` | `nécessaire` | 57 | review: merge |
| `sidecar` | `side-car` | 62 | review: merge |
| `sérial` | `serial` | 59 | review: merge |
| `discour` | `discours` | 53 | review: merge |
| `dépravée` | `dépravé` | 45 | review: merge |
| `experimenté` | `expérimenté` | 70 | review: merge |
| `fenètre` | `fenêtre` | 63 | review: merge |
| `mettr` | `mettre` | 77 | review: merge |
| `répon` | `répons` | 72 | review: merge |
| `sorbon` | `sorbonne` | 2,216 | review: merge |
| `utilisateursplus` | `utilisateur` | 54 | review: merge |
| `accroupis` | `accroupi` | 33 | review: merge |
| `enrobée` | `enrobé` | 72 | review: merge |
| `faudr` | `falloir` | 91 | review: merge |
| `nappé` | `napper` | 130 | review: merge |
| `productionplus` | `production` | 57 | review: merge |
| `toire` | `toise` | 111 | review: merge |
| `universit` | `université` | 85 | review: merge |
| `voiçi` | `voici` | 61 | review: merge |
| `écoleplus` | `école` | 45 | review: merge |
| `broyez` | `broyer` | 53 | review: merge |
| `praliner` | `praliné` | 232 | review: merge |
| `omnisport` | `omnisports` | 396 | review: merge |
| `coaché` | `coacher` | 326 | review: merge |
| `mondaine` | `mondain` | 73 | review: merge |
| `babyfoot` | `baby-foot` | 261 | review: merge |
| `estampillé` | `estampiller` | 41 | review: merge |
| `trébuchant` | `trébucher` | 197 | review: merge |
| `fariné` | `fariner` | 114 | review: merge |
| `bloggeuse` | `blogueur` | 144 | review: merge |
| `souillé` | `souiller` | 370 | review: merge |
| `canoé` | `canoë` | 98 | review: merge |
| `assurée` | `assuré` | 74 | review: merge |
| `gélifié` | `gélifier` | 109 | review: merge |
| `choyé` | `choyer` | 83 | review: merge |
| `rainuré` | `rainurer` | 66 | review: merge |
| `harmonisé` | `harmoniser` | 175 | review: merge |
| `crotter` | `crotté` | 56 | review: merge |
| `cossue` | `cossu` | 45 | review: merge |
| `rappellons` | `rappeler` | 73 | review: merge |
| `finallement` | `finalement` | 68 | review: merge |
| `inhibitrice` | `inhibiteur` | 71 | review: merge |
| `récursive` | `récursif` | 34 | review: merge |
| `touarègue` | `touareg` | 68 | review: merge |
| `ç'aurait` | `avoir` | 73 | review: merge |
| `abiment` | `abîmer` | 73 | review: merge |
| `boit` | `boîte` | 2,614 | review: merge |
| `rable` | `râble` | 84 | review: merge |
| `tunisi` | `tunisie` | 276 | review: merge |
| `ç'est` | `ce` | 76 | review: merge |
| `actualit` | `actualité` | 128 | review: merge |
| `cotis` | `cotiser` | 44 | review: merge |
| `dévelopement` | `développement` | 68 | review: merge |
| `gastroentérologie` | `gastro-entérologie` | 75 | review: merge |
| `moëlle` | `moelle` | 72 | review: merge |
| `ralisation` | `réalisation` | 67 | review: merge |
| `scarabé` | `scarabée` | 73 | review: merge |
| `aboutier` | `aboutir` | 37 | review: merge |
| `avèrerait` | `avérer` | 65 | review: merge |
| `conver` | `convers` | 73 | review: merge |
| `jailbreakés` | `jailbreaker` | 20 | review: merge |
| `pecher` | `pêcher` | 65 | review: merge |
| `poëte` | `poète` | 92 | review: merge |
| `recommendé` | `recommander` | 60 | review: merge |
| `stipulant` | `stipuler` | 65 | review: merge |
| `vallait` | `valoir` | 62 | review: merge |
| `agrafé` | `agrafer` | 27 | review: merge |
| `diffrente` | `différent` | 41 | review: merge |
| `erreure` | `erreur` | 66 | review: merge |
| `gémit` | `gémir` | 34 | review: merge |
| `séléctionné` | `sélectionner` | 59 | review: merge |
| `autr` | `autre` | 66 | review: merge |
| `chal` | `châle` | 70 | review: merge |
| `compactes` | `compact` | 23 | review: merge |
| `dannonce` | `annonce` | 58 | review: merge |
| `déjeûner` | `déjeuner` | 62 | review: merge |
| `fleuristes` | `fleuriste` | 37 | review: merge |
| `intrafamiliale` | `intrafamilial` | 72 | review: merge |
| `lowcost` | `low-cost` | 83 | review: merge |
| `milier` | `millier` | 59 | review: merge |
| `réintroduiser` | `réintroduire` | 56 | review: merge |
| `anticancéreuse` | `anticancéreux` | 23 | review: merge |
| `avénement` | `avènement` | 65 | review: merge |
| `exhibé` | `exhiber` | 107 | review: merge |
| `monophasés` | `monophasé` | 87 | review: merge |
| `ondulent` | `onduler` | 23 | review: merge |
| `permetter` | `permettre` | 69 | review: merge |
| `zebre` | `zèbre` | 59 | review: merge |
| `aileur` | `ailleurs` | 54 | review: merge |
| `doù` | `où` | 61 | review: merge |
| `emboitent` | `emboîter` | 70 | review: merge |
| `incompriser` | `incompris` | 116 | review: merge |
| `linformatique` | `informatique` | 53 | review: merge |
| `mixée` | `mixer` | 93 | review: merge |
| `notariale` | `notarial` | 19 | review: merge |
| `poter` | `potée` | 44 | review: merge |
| `scrappé` | `scrapper` | 28 | review: merge |
| `circulatoir` | `circulatoire` | 114 | review: merge |
| `diésel` | `diesel` | 67 | review: merge |
| `dûr` | `dur` | 58 | review: merge |
| `hâler` | `hâlé` | 35 | review: merge |
| `permetplus` | `permettre` | 62 | review: merge |
| `quelq'un` | `quelqu'un` | 54 | review: merge |
| `renouvèle` | `renouveler` | 54 | review: merge |
| `suffisemment` | `suffisamment` | 67 | review: merge |
| `absout` | `absoudre` | 59 | review: merge |
| `bizare` | `bizarre` | 59 | review: merge |
| `critére` | `critère` | 55 | review: merge |
| `exploitationplus` | `exploitation` | 62 | review: merge |
| `féodale` | `féodal` | 81 | review: merge |
| `lanières` | `lanière` | 53 | review: merge |
| `opulente` | `opulent` | 20 | review: merge |
| `peuventplus` | `pouvoir` | 65 | review: merge |
| `précedemment` | `précédemment` | 68 | review: merge |
| `sappel` | `appeler` | 80 | review: merge |
| `structur` | `structurer` | 243 | review: merge |
| `techniqueplus` | `technique` | 71 | review: merge |
| `zoli` | `joli` | 47 | review: merge |
| `démobilisé` | `démobiliser` | 51 | review: merge |
| `emincé` | `émincé` | 64 | review: merge |
| `femm` | `femme` | 84 | review: merge |
| `katas` | `kata` | 51 | review: merge |
| `oesophagien` | `œsophagien` | 56 | review: merge |
| `parures` | `parure` | 26 | review: merge |
| `rpondre` | `répondre` | 54 | review: merge |
| `bton` | `béton` | 59 | review: merge |
| `crémière` | `crémier` | 67 | review: merge |
| `gazé` | `gazer` | 57 | review: merge |
| `migraineuse` | `migraineux` | 22 | review: merge |
| `mortir` | `mort` | 74 | review: merge |
| `offr` | `offrir` | 55 | review: merge |
| `rafia` | `raphia` | 49 | review: merge |
| `trophé` | `trophée` | 46 | review: merge |
| `vaser` | `vase` | 21 | review: merge |
| `avecque` | `avec` | 63 | review: merge |
| `découvez` | `découvrir` | 51 | review: merge |
| `jacquette` | `jaquette` | 50 | review: merge |
| `lérection` | `érection` | 60 | review: merge |
| `natt` | `natte` | 39 | review: merge |
| `repenter` | `repentant` | 34 | review: merge |
| `tranquile` | `tranquille` | 54 | review: merge |
| `vosgienn` | `vosgien` | 78 | review: merge |
| `égoiste` | `égoïste` | 57 | review: merge |
| `iriser` | `irisé` | 662 | review: merge |
| `lissé` | `lisser` | 104 | review: merge |
| `préinstallé` | `préinstaller` | 80 | review: merge |
| `adapteur` | `adaptateur` | 129 | review: merge |
| `broyé` | `broyer` | 389 | review: merge |
| `ambrer` | `ambré` | 426 | review: merge |
| `assaisonné` | `assaisonner` | 375 | review: merge |
| `oenologique` | `œnologique` | 125 | review: merge |
| `intramuros` | `intra-muros` | 59 | review: merge |
| `cocote` | `cocotte` | 85 | review: merge |
| `ceste` | `ce` | 100 | review: merge |
| `géolocalisé` | `géolocaliser` | 234 | review: merge |
| `déclenchant` | `déclencher` | 82 | review: merge |
| `taime` | `aimer` | 99 | review: merge |
| `pisode` | `épisode` | 83 | review: merge |
| `privilegie` | `privilégié` | 64 | review: merge |
| `tern` | `terne` | 600 | review: merge |
| `employes` | `employé` | 26 | review: merge |
| `interconnection` | `interconnexion` | 76 | review: merge |
| `postdoctorale` | `postdoctoral` | 49 | review: merge |
| `récéption` | `réception` | 62 | review: merge |
| `élevée` | `élevé` | 108 | review: merge |
| `adresseplus` | `adresse` | 68 | review: merge |
| `coré` | `corée` | 70 | review: merge |
| `longtemp` | `longtemps` | 66 | review: merge |
| `moyenâgeuse` | `moyenâgeux` | 32 | review: merge |
| `cartonnée` | `cartonné` | 88 | review: merge |
| `dévie` | `dévier` | 38 | review: merge |
| `mutualisant` | `mutualiser` | 86 | review: merge |
| `rapidemment` | `rapidement` | 76 | review: merge |
| `taggué` | `taguer` | 57 | review: merge |
| `accoustique` | `acoustique` | 71 | review: merge |
| `bachelière` | `bachelier` | 63 | review: merge |
| `collége` | `collège` | 25 | review: merge |
| `longitudinale` | `longitudinal` | 138 | review: merge |
| `pucé` | `pucer` | 19 | review: merge |
| `superviseure` | `superviseur` | 78 | review: merge |
| `tonifie` | `tonifier` | 41 | review: merge |
| `vegetaux` | `végétal` | 60 | review: merge |
| `budgété` | `budgéter` | 20 | review: merge |
| `cracké` | `cracker` | 39 | review: merge |
| `décue` | `déçu` | 64 | review: merge |
| `ouiiiii` | `oui` | 68 | review: merge |
| `sincérement` | `sincèrement` | 66 | review: merge |
| `tahitienne` | `tahitien` | 41 | review: merge |
| `absoluement` | `absolument` | 70 | review: merge |
| `auxilliaire` | `auxiliaire` | 65 | review: merge |
| `ecorce` | `écorce` | 68 | review: merge |
| `foutais` | `foutaise` | 83 | review: merge |
| `techique` | `technique` | 59 | review: merge |
| `facheuse` | `fâcheux` | 70 | review: merge |
| `implémentant` | `implémenter` | 25 | review: merge |
| `libere` | `libérer` | 66 | review: merge |
| `létablissement` | `établissement` | 73 | review: merge |
| `scampis` | `scampi` | 72 | review: merge |
| `tacit` | `tacite` | 289 | review: merge |
| `dilettant` | `dilettante` | 114 | review: merge |
| `esquivre` | `esquiver` | 76 | review: merge |
| `incrire` | `inscrire` | 58 | review: merge |
| `nottament` | `notamment` | 63 | review: merge |
| `resumer` | `résumer` | 60 | review: merge |
| `vérifiépar` | `vérifier` | 70 | review: merge |
| `broutent` | `brouter` | 58 | review: merge |
| `cotoient` | `côtoyer` | 68 | review: merge |
| `elévation` | `élévation` | 82 | review: merge |
| `jazzmen` | `jazzman` | 76 | review: merge |
| `malvaillance` | `malveillance` | 58 | review: merge |
| `personaliser` | `personnaliser` | 67 | review: merge |
| `questionsplus` | `question` | 44 | review: merge |
| `séchant` | `sécher` | 53 | review: merge |
| `accroupisser` | `accroupir` | 55 | review: merge |
| `bluffante` | `bluffant` | 85 | review: merge |
| `crowfunding` | `crowdfunding` | 60 | review: merge |
| `impécable` | `impeccable` | 59 | review: merge |
| `packagé` | `packager` | 61 | review: merge |
| `ptêt` | `peut-être` | 50 | review: merge |
| `rendezvous` | `rendez-vous` | 71 | review: merge |
| `suppliir` | `supplier` | 81 | review: merge |
| `telescopique` | `télescopique` | 59 | review: merge |
| `cheuveux` | `cheveu` | 54 | review: merge |
| `désoeuvrer` | `désœuvré` | 43 | review: merge |
| `fesant` | `faire` | 65 | review: merge |
| `gréve` | `grève` | 63 | review: merge |
| `mélaminés` | `mélaminé` | 38 | review: merge |
| `pdj` | `petit déjeuner` | 71 | review: merge |
| `piquenique` | `pique-nique` | 52 | review: merge |
| `precisement` | `précisément` | 63 | review: merge |
| `réapparu` | `réapparaître` | 91 | review: merge |
| `y'aurait` | `avoir` | 71 | review: merge |
| `backdoors` | `backdoor` | 27 | review: merge |
| `cuillière` | `cuillère` | 64 | review: merge |
| `hardis` | `hardi` | 134 | review: merge |
| `juchée` | `jucher` | 20 | review: merge |
| `lustrant` | `lustrer` | 70 | review: merge |
| `rduction` | `réduction` | 46 | review: merge |
| `trops` | `trop` | 92 | review: merge |
| `vieplus` | `vie` | 58 | review: merge |
| `économ` | `économe` | 22 | review: merge |
| `epis` | `épi` | 46 | review: merge |
| `parcque` | `parce que` | 57 | review: merge |
| `poour` | `pour` | 62 | review: merge |
| `prsentation` | `présentation` | 73 | review: merge |
| `resortir` | `ressortir` | 62 | review: merge |
| `rétrogaming` | `retrogaming` | 72 | review: merge |
| `vouté` | `voûté` | 124 | review: merge |
| `attent` | `attendre` | 46 | review: merge |
| `cassir` | `cassant` | 42 | review: merge |
| `cinma` | `cinéma` | 47 | review: merge |
| `coquine` | `coquin` | 3,467 | review: merge |
| `niché` | `nicher` | 1,123 | review: merge |
| `mutualisé` | `mutualiser` | 416 | review: merge |
| `burnout` | `burn-out` | 430 | review: merge |
| `voluptueuse` | `voluptueux` | 90 | review: merge |
| `réhausse` | `rehausse` | 136 | review: merge |
| `essoré` | `essorer` | 262 | review: merge |
| `circonscrit` | `circonscrire` | 127 | review: merge |
| `aquareller` | `aquarellé` | 92 | review: merge |
| `bigarrer` | `bigarré` | 46 | review: merge |
| `pèler` | `peler` | 22 | review: merge |
| `révolver` | `revolver` | 110 | review: merge |
| `metteure` | `metteur` | 97 | review: merge |
| `hypertrophier` | `hypertrophié` | 68 | review: merge |
| `globalisé` | `globaliser` | 111 | review: merge |
| `presqu'un` | `presque` | 83 | review: merge |
| `urgentist` | `urgentiste` | 127 | review: merge |
| `éthérer` | `éthéré` | 84 | review: merge |
| `articulée` | `articulé` | 39 | review: merge |
| `dhiver` | `hiver` | 89 | review: merge |
| `fut` | `fût` | 65 | review: merge |
| `reglé` | `régler` | 76 | review: merge |
| `égoût` | `égout` | 75 | review: merge |
| `aôut` | `août` | 43 | review: merge |
| `bobs` | `bob` | 32 | review: merge |
| `civilisatrice` | `civilisateur` | 30 | review: merge |
| `subsequemment` | `subséquemment` | 93 | review: merge |
| `detachees` | `détaché` | 74 | review: merge |
| `déterminée` | `déterminé` | 24 | review: merge |
| `hypermarcher` | `hypermarché` | 74 | review: merge |
| `necessité` | `nécessité` | 78 | review: merge |
| `sécurite` | `sécurité` | 73 | review: merge |
| `vegetale` | `végétal` | 24 | review: merge |
| `égrèner` | `égrener` | 134 | review: merge |
| `cathos` | `catho` | 200 | review: merge |
| `dapprentissage` | `apprentissage` | 68 | review: merge |
| `laccueil` | `accueil` | 81 | review: merge |
| `prévent` | `prévente` | 234 | review: merge |
| `recommender` | `recommander` | 65 | review: merge |
| `adaptatrice` | `adaptateur` | 38 | review: merge |
| `enviedemander` | `envie` | 62 | review: merge |
| `jétais` | `être` | 77 | review: merge |
| `léquipement` | `équipement` | 76 | review: merge |
| `pren` | `prendre` | 73 | review: merge |
| `relooke` | `relooker` | 49 | review: merge |
| `trainaient` | `traîner` | 72 | review: merge |
| `vignerons` | `vigneron` | 324 | review: merge |
| `antidérapante` | `antidérapant` | 142 | review: merge |
| `déviter` | `éviter` | 71 | review: merge |
| `hidjab` | `hijab` | 71 | review: merge |
| `lattention` | `attention` | 68 | review: merge |
| `moustachus` | `moustachu` | 63 | review: merge |
| `teeshirt` | `tee-shirt` | 87 | review: merge |
| `vraimen` | `vraiment` | 62 | review: merge |
| `charnuer` | `charnu` | 46 | review: merge |
| `decin` | `médecin` | 65 | review: merge |
| `electrotechnicien` | `électrotechnicien` | 47 | review: merge |
| `héroic` | `héroïque` | 56 | review: merge |
| `maider` | `aider` | 65 | review: merge |
| `montr` | `montrer` | 74 | review: merge |
| `tisan` | `tisane` | 24 | review: merge |
| `aprè` | `après` | 66 | review: merge |
| `châlet` | `chalet` | 62 | review: merge |
| `deffet` | `effet` | 57 | review: merge |
| `elegante` | `élégant` | 32 | review: merge |
| `fajitas` | `fajita` | 119 | review: merge |
| `indpendant` | `indépendant` | 58 | review: merge |
| `limportance` | `importance` | 55 | review: merge |
| `rebelotte` | `rebelote` | 52 | review: merge |
| `scorir` | `scorie` | 34 | review: merge |
| `épaulé` | `épauler` | 140 | review: merge |
| `constament` | `constamment` | 67 | review: merge |
| `dinvestissement` | `investissement` | 66 | review: merge |
| `evangélisation` | `évangélisation` | 53 | review: merge |
| `gazel` | `gazelle` | 19 | review: merge |
| `investissementplus` | `investissement` | 63 | review: merge |
| `lumire` | `lumière` | 80 | review: merge |
| `prolétarienne` | `prolétarien` | 46 | review: merge |
| `roide` | `raide` | 69 | review: merge |
| `timorer` | `timoré` | 40 | review: merge |
| `ainsiplus` | `ainsi` | 63 | review: merge |
| `balloté` | `ballotter` | 65 | review: merge |
| `doudoux` | `doudou` | 51 | review: merge |
| `engagée` | `engagé` | 128 | review: merge |
| `musé` | `musée` | 69 | review: merge |
| `personn` | `personne` | 68 | review: merge |
| `retouver` | `retrouver` | 52 | review: merge |
| `selectionnés` | `sélectionner` | 59 | review: merge |
| `tention` | `tension` | 55 | review: merge |
| `déchiffrir` | `déchiffrer` | 75 | review: merge |
| `incription` | `inscription` | 56 | review: merge |
| `jettez` | `jeter` | 61 | review: merge |
| `mimettre` | `mimi` | 46 | review: merge |
| `plûtot` | `plutôt` | 54 | review: merge |
| `replir` | `repli` | 21 | review: merge |
| `supression` | `suppression` | 66 | review: merge |
| `trippe` | `tripe` | 40 | review: merge |
| `zoomez` | `zoomer` | 53 | review: merge |
| `allergisante` | `allergisant` | 21 | review: merge |
| `aplication` | `application` | 60 | review: merge |
| `configur` | `configurer` | 118 | review: merge |
| `cusine` | `cuisine` | 58 | review: merge |
| `guinder` | `guindé` | 104 | review: merge |
| `impureter` | `impureté` | 123 | review: merge |
| `lactif` | `actif` | 51 | review: merge |
| `nantie` | `nanti` | 47 | review: merge |
| `omme` | `homme` | 56 | review: merge |
| `pedale` | `pédale` | 112 | review: merge |
| `presenté` | `présenter` | 74 | review: merge |
| `réelement` | `réellement` | 55 | review: merge |
| `agreg` | `agrég` | 68 | review: merge |
| `butan` | `butane` | 141 | review: merge |
| `epistémologie` | `épistémologie` | 34 | review: merge |
| `houss` | `housse` | 51 | review: merge |
| `jurassienne` | `jurassien` | 42 | review: merge |
| `légumière` | `légumier` | 49 | review: merge |
| `reduite` | `réduit` | 60 | review: merge |
| `servic` | `service` | 55 | review: merge |
| `thme` | `thème` | 49 | review: merge |
| `dcision` | `décision` | 62 | review: merge |
| `désenvoutement` | `désenvoûtement` | 73 | review: merge |
| `gôut` | `goût` | 70 | review: merge |
| `jespère` | `espérer` | 63 | review: merge |
| `minaudière` | `minaudier` | 55 | review: merge |
| `notammentplus` | `notamment` | 67 | review: merge |
| `pavillonnair` | `pavillonnaire` | 90 | review: merge |
| `potentialiter` | `potentialité` | 48 | review: merge |
| `pyroman` | `pyromane` | 46 | review: merge |
| `ressèmer` | `ressemer` | 64 | review: merge |
| `standar` | `standard` | 66 | review: merge |
| `équip` | `équipe` | 59 | review: merge |
| `bernoise` | `bernois` | 89 | review: merge |
| `ceusse` | `celui` | 56 | review: merge |
| `franco-américaine` | `franco-américain` | 32 | review: merge |
| `jour-j` | `jour j` | 58 | review: merge |
| `logs` | `log` | 734 | review: merge |
| `plateaux-repas` | `plateau-repas` | 57 | review: merge |
| `post-cris` | `post-crise` | 49 | review: merge |
| `affrique` | `afrique` | 56 | review: merge |
| `astronaut` | `astronaute` | 47 | review: merge |
| `bi-mensuel` | `bimensuel` | 66 | review: merge |
| `couches-culotte` | `couche-culotte` | 47 | review: merge |
| `ergothérapeut` | `ergothérapeute` | 63 | review: merge |
| `filtres` | `filtre` | 164 | review: merge |
| `gallo-romai` | `gallo-romain` | 31 | review: merge |
| `kilowatt-heure` | `kilowattheure` | 61 | review: merge |
| `main-mise` | `mainmise` | 56 | review: merge |
| `méthodologiques` | `méthodologique` | 763 | review: merge |
| `ré-écrire` | `réécrire` | 50 | review: merge |
| `sans-papier` | `sans-papiers` | 54 | review: merge |
| `tambouil` | `tambouille` | 22 | review: merge |
| `thun` | `thune` | 170 | review: merge |
| `anti-histaminique` | `antihistaminique` | 40 | review: merge |
| `lapopie` | `saint-cirq-lapopie` | 50 | review: merge |
| `cloisons` | `cloison` | 38 | review: merge |
| `conférences-débat` | `conférence-débat` | 87 | review: merge |
| `engouffrar` | `engouffrer` | 49 | review: merge |
| `ex-æquo` | `ex-aequo` | 60 | review: merge |
| `judéo-chrétienne` | `judéo-chrétien` | 23 | review: merge |
| `quesque` | `que` | 64 | review: merge |
| `sarcel` | `sarcelle` | 58 | review: merge |
| `anti-horaire` | `antihoraire` | 50 | review: merge |
| `carbur` | `carburer` | 50 | review: merge |
| `fraiseux` | `fraiseuse` | 44 | review: merge |
| `kashmir` | `cachemire` | 59 | review: merge |
| `maquet` | `maquette` | 42 | review: merge |
| `semeuse` | `semeur` | 59 | review: merge |
| `contre-coeur` | `contrecœur` | 57 | review: merge |
| `fierte` | `fierté` | 54 | review: merge |
| `fommet` | `sommet` | 38 | review: merge |
| `impersonnell` | `impersonnel` | 74 | review: merge |
| `millefeuilles` | `mille-feuille` | 62 | review: merge |
| `sécabl` | `sécable` | 61 | review: merge |
| `ultra-son` | `ultrason` | 94 | review: merge |
| `viennoi` | `viennois` | 191 | review: merge |
| `y-a-t'il` | `il y a` | 50 | review: merge |
| `extra-judiciaire` | `extrajudiciaire` | 54 | review: merge |
| `food-truck` | `foodtruck` | 66 | review: merge |
| `iil` | `il` | 53 | review: merge |
| `langoust` | `langouste` | 29 | review: merge |
| `sciencespo` | `sciences po` | 52 | review: merge |
| `cimes` | `cime` | 53 | review: merge |
| `containers` | `conteneur` | 36 | review: merge |
| `ecolodge` | `écolodge` | 78 | review: merge |
| `etats-membre` | `état membre` | 89 | review: merge |
| `havraise` | `havrais` | 63 | review: merge |
| `ingérabl` | `ingérable` | 67 | review: merge |
| `detaillee` | `détaillé` | 63 | review: merge |
| `france-info` | `franceinfo` | 56 | review: merge |
| `genere` | `générer` | 68 | review: merge |
| `lemonde` | `le monde` | 84 | review: merge |
| `presentes` | `présent` | 53 | review: merge |
| `sarthoise` | `sarthois` | 53 | review: merge |
| `vénérienn` | `vénérien` | 59 | review: merge |
| `auto-collant` | `autocollant` | 30 | review: merge |
| `charlevil` | `charleville` | 74 | review: merge |
| `contre-coup` | `contrecoup` | 57 | review: merge |
| `demi-finalist` | `demi-finaliste` | 37 | review: merge |
| `déton` | `détonner` | 76 | review: merge |
| `faillie` | `failli` | 36 | review: merge |
| `kanaks` | `kanak` | 51 | review: merge |
| `lucifériens` | `luciférien` | 55 | review: merge |
| `metres` | `mètre` | 46 | review: merge |
| `obese` | `obèse` | 65 | review: merge |
| `peigné` | `peigner` | 46 | review: merge |
| `polymer` | `polymère` | 111 | review: merge |
| `raton-laveur` | `raton laveur` | 59 | review: merge |
| `semi-ouverte` | `semi-ouvert` | 38 | review: merge |
| `umma` | `oumma` | 114 | review: merge |
| `euhhh` | `euh` | 58 | review: merge |
| `petit-à-petit` | `petit à petit` | 54 | review: merge |
| `batteux` | `batteuse` | 85 | review: merge |
| `chuuut` | `chut` | 50 | review: merge |
| `coupe-ongle` | `coupe-ongles` | 72 | review: merge |
| `ostensibl` | `ostensible` | 46 | review: merge |
| `paniers-repas` | `panier-repas` | 50 | review: merge |
| `vynile` | `vinyle` | 40 | review: merge |
| `auto-détermination` | `autodétermination` | 62 | review: merge |
| `bi-hebdomadaire` | `bihebdomadaire` | 46 | review: merge |
| `châteauneuf-les-martigue` | `châteauneuf-les-martigues` | 52 | review: merge |
| `co-animé` | `coanimer` | 59 | review: merge |
| `compte-tour` | `compte-tours` | 112 | review: merge |
| `doullen` | `doullens` | 59 | review: merge |
| `pavée` | `pavé` | 37 | review: merge |
| `pourrait-être` | `pouvoir` | 62 | review: merge |
| `retro-gaming` | `retrogaming` | 68 | review: merge |
| `à-peu-près` | `à peu près` | 57 | review: merge |
| `affective` | `affectif` | 426 | review: merge |
| `co-animée` | `animer` | 45 | review: merge |
| `colit` | `colite` | 39 | review: merge |
| `ee-lv` | `eelv` | 90 | review: merge |
| `preface` | `préface` | 50 | review: merge |
| `çe` | `ce` | 57 | review: merge |
| `blocs-note` | `bloc-notes` | 61 | review: merge |
| `drosera` | `droséra` | 50 | review: merge |
| `hébre` | `hébreu` | 35 | review: merge |
| `inventive` | `inventif` | 45 | review: merge |
| `mégas` | `méga` | 51 | review: merge |
| `multisit` | `multisite` | 59 | review: merge |
| `langoustines` | `langoustine` | 51 | review: merge |
| `moufles` | `moufle` | 33 | review: merge |
| `hors-d'oeuvre` | `hors-d'œuvre` | 46 | review: merge |
| `indigest` | `indigeste` | 100 | review: merge |
| `lapereal` | `lapereau` | 53 | review: merge |
| `repondr` | `répondre` | 41 | review: merge |
| `ponpon` | `pompon` | 48 | review: merge |
| `refonction` | `refonctionner` | 60 | review: merge |
| `sex-toy` | `sextoy` | 37 | review: merge |
| `couchet` | `couchette` | 69 | review: merge |
| `dedicace` | `dédicace` | 57 | review: merge |
| `edifiée` | `édifier` | 54 | review: merge |
| `extrêmiste` | `extrémiste` | 52 | review: merge |
| `fouette` | `fouetter` | 73 | review: merge |
| `interêt` | `intérêt` | 65 | review: merge |
| `lapprentissage` | `apprentissage` | 46 | review: merge |
| `magrets` | `magret` | 51 | review: merge |
| `nourissent` | `nourrir` | 50 | review: merge |
| `optant` | `opter` | 44 | review: merge |
| `passéer` | `passer` | 25 | review: merge |
| `precedemment` | `précédemment` | 66 | review: merge |
| `pâlit` | `pâlir` | 31 | review: merge |
| `repeter` | `répéter` | 65 | review: merge |
| `veus` | `vouloir` | 65 | review: merge |
| `flemmarde` | `flemmard` | 55 | review: merge |
| `gnan` | `gnangnan` | 43 | review: merge |
| `kiffent` | `kiffer` | 60 | review: merge |
| `louerer` | `louer` | 49 | review: merge |
| `neerlandais` | `néerlandais` | 49 | review: merge |
| `phosphorescente` | `phosphorescent` | 70 | review: merge |
| `redimensionne` | `redimensionner` | 20 | review: merge |
| `roule` | `roulette` | 193 | review: merge |
| `sexuée` | `sexué` | 102 | review: merge |
| `soustractive` | `soustractif` | 43 | review: merge |
| `supris` | `surpris` | 41 | review: merge |
| `decore` | `décorer` | 53 | review: merge |
| `dilemne` | `dilemme` | 53 | review: merge |
| `ecrase` | `écraser` | 67 | review: merge |
| `intervertie` | `intervertir` | 40 | review: merge |
| `laffaire` | `affaire` | 51 | review: merge |
| `lls` | `ils` | 67 | review: merge |
| `polemique` | `polémique` | 49 | review: merge |
| `revoilou` | `revoilà` | 43 | review: merge |
| `téléphoneplus` | `téléphone` | 49 | review: merge |
| `viennoise` | `viennois` | 69 | review: merge |
| `éxiste` | `exister` | 53 | review: merge |
| `artcile` | `article` | 41 | review: merge |
| `bohneur` | `bonheur` | 54 | review: merge |
| `cedexplus` | `cedex` | 56 | review: merge |
| `chosir` | `choisir` | 79 | review: merge |
| `consomateur` | `consommateur` | 51 | review: merge |
| `declaré` | `déclarer` | 54 | review: merge |
| `dtre` | `être` | 49 | review: merge |
| `déscription` | `description` | 65 | review: merge |
| `enchainés` | `enchaîner` | 43 | review: merge |
| `etirements` | `étirement` | 45 | review: merge |
| `fourchus` | `fourchu` | 55 | review: merge |
| `gelatine` | `gélatine` | 63 | review: merge |
| `jetté` | `jeter` | 63 | review: merge |
| `pleureux` | `pleureuse` | 50 | review: merge |
| `quâun` | `un` | 53 | review: merge |
| `entrefaite` | `entrefaites` | 68 | review: merge |
| `oenotouristique` | `œnotouristique` | 69 | review: merge |
| `desenvoutement` | `désenvoûtement` | 48 | review: merge |
| `espèrer` | `espérer` | 53 | review: merge |
| `fournais` | `fournaise` | 20 | review: merge |
| `hre` | `heure` | 73 | review: merge |
| `laventure` | `aventure` | 47 | review: merge |
| `mélant` | `mêler` | 61 | review: merge |
| `numro` | `numéro` | 54 | review: merge |
| `pedagogie` | `pédagogie` | 52 | review: merge |
| `premirement` | `premièrement` | 57 | review: merge |
| `resser` | `resserrer` | 38 | review: merge |
| `tappe` | `taper` | 70 | review: merge |
| `videmment` | `évidemment` | 55 | review: merge |
| `électrer` | `électron` | 29 | review: merge |
| `articule` | `articuler` | 73 | review: merge |
| `cuves` | `cuve` | 38 | review: merge |
| `ecoutant` | `écouter` | 55 | review: merge |
| `goulue` | `goulu` | 53 | review: merge |
| `humouristique` | `humoristique` | 47 | review: merge |
| `luthérienne` | `luthérien` | 23 | review: merge |
| `regleur` | `régleur` | 38 | review: merge |
| `réhaussée` | `rehausser` | 44 | review: merge |
| `chèr` | `cher` | 56 | review: merge |
| `defile` | `défiler` | 32 | review: merge |
| `illet` | `œillet` | 49 | review: merge |
| `intérressant` | `intéressant` | 55 | review: merge |
| `lagriculture` | `agriculture` | 50 | review: merge |
| `parcequ’il` | `parce que` | 58 | review: merge |
| `rgime` | `régime` | 39 | review: merge |
| `siglés` | `siglé` | 53 | review: merge |
| `absorbtion` | `absorption` | 50 | review: merge |
| `améliorationplus` | `amélioration` | 46 | review: merge |
| `assidue` | `assidu` | 52 | review: merge |
| `courroi` | `courroie` | 85 | review: merge |
| `désoeuvré` | `désœuvré` | 80 | review: merge |
| `endolorie` | `endolori` | 45 | review: merge |
| `frança` | `français` | 60 | review: merge |
| `généralistes` | `généraliste` | 71 | review: merge |
| `immériter` | `immérité` | 48 | review: merge |
| `ploucs` | `plouc` | 36 | review: merge |
| `rsistance` | `résistance` | 59 | review: merge |
| `shériff` | `shérif` | 51 | review: merge |
| `usiné` | `usiner` | 250 | review: merge |
| `multidirectionnelle` | `multidirectionnel` | 63 | review: merge |
| `panacotta` | `panna cotta` | 51 | review: merge |
| `salafi` | `salafiste` | 55 | review: merge |
| `médiat` | `média` | 60 | review: merge |
| `apprenante` | `apprenant` | 49 | review: merge |
| `courrent` | `courir` | 50 | review: merge |
| `déchainés` | `déchaîné` | 53 | review: merge |
| `effectuéessi` | `effectuer` | 62 | review: merge |
| `leggin` | `legging` | 52 | review: merge |
| `papayes` | `papaye` | 80 | review: merge |
| `prparation` | `préparation` | 46 | review: merge |
| `retravail` | `retravailler` | 70 | review: merge |
| `secondé` | `seconder` | 42 | review: merge |
| `travaill` | `travailler` | 60 | review: merge |
| `vodou` | `vaudou` | 60 | review: merge |
| `éthnique` | `ethnique` | 59 | review: merge |
| `assuree` | `assuré` | 56 | review: merge |
| `beucoup` | `beaucoup` | 53 | review: merge |
| `clée` | `clé` | 54 | review: merge |
| `duveteuse` | `duveteux` | 36 | review: merge |
| `exclus` | `exclu` | 54 | review: merge |
| `grandeplus` | `grand` | 48 | review: merge |
| `larynger` | `laryngé` | 48 | review: merge |
| `lèse` | `léser` | 24 | review: merge |
| `parechoc` | `pare-chocs` | 47 | review: merge |
| `polynésienne` | `polynésien` | 32 | review: merge |
| `révèlerait` | `révéler` | 53 | review: merge |
| `signife` | `signifier` | 53 | review: merge |
| `stap` | `staps` | 80 | review: merge |
| `apparaîssent` | `apparaître` | 39 | review: merge |
| `caractristique` | `caractéristique` | 47 | review: merge |
| `cidessous` | `ci-dessous` | 46 | review: merge |
| `diteur` | `éditeur` | 61 | review: merge |
| `fonçé` | `foncé` | 41 | review: merge |
| `muscs` | `musc` | 74 | review: merge |
| `nombreusesplus` | `nombreux` | 51 | review: merge |
| `pataugeer` | `patauger` | 55 | review: merge |
| `soufrer` | `soufré` | 100 | review: merge |
| `séparatrice` | `séparateur` | 47 | review: merge |
| `tition` | `partition` | 52 | review: merge |
| `goril` | `gorille` | 87 | review: merge |
| `joailler` | `joaillier` | 59 | review: merge |
| `kosovare` | `kosovar` | 61 | review: merge |
| `loignon` | `oignon` | 44 | review: merge |
| `marchant` | `marchand` | 53 | review: merge |
| `pariez` | `parier` | 55 | review: merge |
| `pochez` | `pocher` | 95 | review: merge |
| `redemarre` | `redémarrer` | 50 | review: merge |
| `ressaisisser` | `ressaisir` | 53 | review: merge |
| `diffèrent` | `différent` | 59 | review: merge |
| `etuis` | `étui` | 69 | review: merge |
| `lesquel` | `lequel` | 54 | review: merge |
| `marrier` | `marier` | 59 | review: merge |
| `nécéssité` | `nécessité` | 53 | review: merge |
| `peule` | `peul` | 20 | review: merge |
| `prèt` | `prêt` | 71 | review: merge |
| `seur` | `sûr` | 79 | review: merge |
| `succeptible` | `susceptible` | 48 | review: merge |
| `tatas` | `tata` | 57 | review: merge |
| `bizoux` | `bisou` | 52 | review: merge |
| `enlaçer` | `enlacer` | 56 | review: merge |
| `foux` | `fou` | 63 | review: merge |
| `lassocié` | `associé` | 56 | review: merge |
| `pastelle` | `pastel` | 47 | review: merge |
| `quatar` | `qatar` | 49 | review: merge |
| `retravaillé` | `retravailler` | 85 | review: merge |
| `sadresser` | `adresser` | 52 | review: merge |
| `tempsplus` | `temps` | 54 | review: merge |
| `actionplus` | `action` | 62 | review: merge |
| `astreigner` | `astreindre` | 42 | review: merge |
| `cuillérées` | `cuillerée` | 26 | review: merge |
| `débout` | `debout` | 62 | review: merge |
| `lautorité` | `autorité` | 53 | review: merge |
| `luminescente` | `luminescent` | 30 | review: merge |
| `poèle` | `poêle` | 61 | review: merge |
| `préfèreraient` | `préférer` | 72 | review: merge |
| `rallongé` | `rallonger` | 55 | review: merge |
| `tablir` | `établir` | 50 | review: merge |
| `tlcharger` | `télécharger` | 71 | review: merge |
| `adventist` | `adventiste` | 54 | review: merge |
| `brade` | `brader` | 40 | review: merge |
| `calori` | `calorie` | 26 | review: merge |
| `déchainement` | `déchaînement` | 62 | review: merge |
| `dévelloper` | `développer` | 38 | review: merge |
| `feuiller` | `feuillée` | 34 | review: merge |
| `goupe` | `groupe` | 51 | review: merge |
| `jsais` | `savoir` | 50 | review: merge |
| `opration` | `opération` | 42 | review: merge |
| `prsence` | `présence` | 43 | review: merge |
| `regulièrement` | `régulièrement` | 45 | review: merge |
| `sournoise` | `sournois` | 32 | review: merge |
| `agente` | `agent` | 104 | review: merge |
| `budjet` | `budget` | 47 | review: merge |
| `conduiter` | `conduite` | 143 | review: merge |
| `différentsplus` | `différent` | 38 | review: merge |
| `décés` | `décès` | 44 | review: merge |
| `evitons` | `éviter` | 66 | review: merge |
| `labradors` | `labrador` | 59 | review: merge |
| `piafs` | `piaf` | 63 | review: merge |
| `quelquepart` | `quelque part` | 49 | review: merge |
| `territoireplus` | `territoire` | 57 | review: merge |
| `tristounette` | `tristounet` | 40 | review: merge |
| `accèsdisent` | `accès` | 45 | review: merge |
| `attrapper` | `attraper` | 54 | review: merge |
| `cheminé` | `cheminée` | 56 | review: merge |
| `detecte` | `détecter` | 58 | review: merge |
| `décongestion` | `décongestionner` | 78 | review: merge |
| `epingle` | `épingle` | 77 | review: merge |
| `lirer` | `lire` | 65 | review: merge |
| `lépaule` | `épaule` | 52 | review: merge |
| `rafraichissez` | `rafraîchir` | 51 | review: merge |
| `sjour` | `séjour` | 60 | review: merge |
| `séléctionnez` | `sélectionner` | 48 | review: merge |
| `attèlent` | `atteler` | 57 | review: merge |
| `determiné` | `déterminé` | 48 | review: merge |
| `innatendu` | `inattendu` | 51 | review: merge |
| `jouxte` | `jouxter` | 91 | review: merge |
| `lenseignant` | `enseignant` | 44 | review: merge |
| `milkshakes` | `milkshake` | 25 | review: merge |
| `médieval` | `médiéval` | 54 | review: merge |
| `nouriture` | `nourriture` | 58 | review: merge |
| `premièr` | `premier` | 48 | review: merge |
| `raper` | `râper` | 60 | review: merge |
| `râter` | `rater` | 45 | review: merge |
| `scne` | `scène` | 68 | review: merge |
| `tabulair` | `tabulaire` | 50 | review: merge |
| `tont` | `tonte` | 822 | review: merge |
| `vaiselle` | `vaisselle` | 38 | review: merge |
| `voierie` | `voirie` | 44 | review: merge |
| `affutée` | `affûté` | 46 | review: merge |
| `annonc` | `annoncer` | 72 | review: merge |
| `brunchs` | `brunch` | 23 | review: merge |
| `colloquer` | `colloque` | 29 | review: merge |
| `critiquéepar` | `critiquer` | 40 | review: merge |
| `dispositionsplus` | `disposition` | 83 | review: merge |
| `exelent` | `excellent` | 51 | review: merge |
| `ftus` | `fœtus` | 52 | review: merge |
| `inquieter` | `inquiéter` | 49 | review: merge |
| `lotie` | `loti` | 46 | review: merge |
| `passées` | `passé` | 58 | review: merge |
| `préferez` | `préférer` | 28 | review: merge |
| `scoubidous` | `scoubidou` | 20 | review: merge |
| `thématisé` | `thématiser` | 31 | review: merge |
| `dissèquer` | `disséquer` | 68 | review: merge |
| `confettir` | `confetti` | 51 | review: merge |
| `flashe` | `flasher` | 45 | review: merge |
| `gangréné` | `gangrener` | 44 | review: merge |
| `grêve` | `grève` | 68 | review: merge |
| `lail` | `ail` | 68 | review: merge |
| `linstruction` | `instruction` | 55 | review: merge |
| `maïzéna` | `maïzena` | 60 | review: merge |
| `néozélandais` | `néo-zélandais` | 52 | review: merge |
| `partanter` | `partant` | 38 | review: merge |
| `raliser` | `réaliser` | 54 | review: merge |
| `bronzante` | `bronzant` | 58 | review: merge |
| `collègien` | `collégien` | 48 | review: merge |
| `devien` | `devenir` | 51 | review: merge |
| `epuisé` | `épuisé` | 61 | review: merge |
| `fastoch` | `fastoche` | 19 | review: merge |
| `hardie` | `hardi` | 84 | review: merge |
| `manege` | `manège` | 47 | review: merge |
| `odorante` | `odorant` | 92 | review: merge |
| `perfomance` | `performance` | 50 | review: merge |
| `priode` | `période` | 55 | review: merge |
| `rallongeer` | `rallonger` | 58 | review: merge |
| `riode` | `période` | 83 | review: merge |
| `thermoformée` | `thermoformer` | 24 | review: merge |
| `autoportées` | `autoporté` | 35 | review: merge |
| `instaler` | `installer` | 47 | review: merge |
| `lexistence` | `existence` | 45 | review: merge |
| `maintenan` | `maintenant` | 52 | review: merge |
| `momment` | `moment` | 59 | review: merge |
| `préssé` | `pressé` | 59 | review: merge |
| `règlementés` | `réglementer` | 56 | review: merge |
| `tourel` | `tourelle` | 122 | review: merge |
| `valeure` | `valeur` | 50 | review: merge |
| `aigü` | `aigu` | 149 | review: merge |
| `antigouvernemental` | `anti-gouvernemental` | 103 | review: merge |
| `efficacitéplus` | `efficacité` | 56 | review: merge |
| `entirement` | `entièrement` | 61 | review: merge |
| `insouciante` | `insouciant` | 296 | review: merge |
| `khol` | `khôl` | 46 | review: merge |
| `louaier` | `louer` | 45 | review: merge |
| `préfèré` | `préféré` | 41 | review: merge |
| `renseignementsplus` | `renseignement` | 55 | review: merge |
| `secrétion` | `sécrétion` | 46 | review: merge |
| `bizuth` | `bizut` | 46 | review: merge |
| `antihéros` | `anti-héros` | 64 | review: merge |
| `grand’place` | `grand-place` | 68 | review: merge |
| `colisé` | `colisée` | 20 | review: merge |
| `connai` | `connaître` | 60 | review: merge |
| `dique` | `digue` | 67 | review: merge |
| `enrouer` | `enroué` | 26 | review: merge |
| `historie` | `histoire` | 60 | review: merge |
| `occulaire` | `oculaire` | 52 | review: merge |
| `passepartout` | `passe-partout` | 65 | review: merge |
| `puericultrice` | `puéricultrice` | 56 | review: merge |
| `rappellez` | `rappeler` | 54 | review: merge |
| `règlementer` | `réglementer` | 55 | review: merge |
| `soiré` | `soirée` | 60 | review: merge |
| `sutout` | `surtout` | 61 | review: merge |
| `touver` | `trouver` | 60 | review: merge |
| `affectiver` | `affectif` | 20 | review: merge |
| `bléssé` | `blessé` | 58 | review: merge |
| `bulleuse` | `bulleux` | 25 | review: merge |
| `clapoti` | `clapotis` | 130 | review: merge |
| `dificile` | `difficile` | 59 | review: merge |
| `equité` | `équité` | 75 | review: merge |
| `gatée` | `gâter` | 28 | review: merge |
| `mtier` | `métier` | 49 | review: merge |
| `performent` | `performer` | 31 | review: merge |
| `randonné` | `randonnée` | 52 | review: merge |
| `tinctoriale` | `tinctorial` | 34 | review: merge |
| `télespectateur` | `téléspectateur` | 61 | review: merge |
| `aigües` | `aigu` | 40 | review: merge |
| `costé` | `côté` | 57 | review: merge |
| `diaph` | `diaphragme` | 65 | review: merge |
| `dérape` | `déraper` | 25 | review: merge |
| `galèrent` | `galérer` | 71 | review: merge |
| `maintenent` | `maintenant` | 52 | review: merge |
| `namoureux` | `amoureux` | 48 | review: merge |
| `psychosociale` | `psychosocial` | 114 | review: merge |
| `secrete` | `secret` | 101 | review: merge |
| `tendence` | `tendance` | 46 | review: merge |
| `apnées` | `apnée` | 28 | review: merge |
| `bâteaux` | `bateau` | 35 | review: merge |
| `chast` | `chaste` | 79 | review: merge |
| `céram` | `cérame` | 58 | review: merge |
| `dobjet` | `objet` | 48 | review: merge |
| `entrainées` | `entraîner` | 49 | review: merge |
| `forcèment` | `forcément` | 47 | review: merge |
| `gravitationnelle` | `gravitationnel` | 105 | review: merge |
| `hypothese` | `hypothèse` | 92 | review: merge |
| `kinés` | `kiné` | 60 | review: merge |
| `lexpression` | `expression` | 51 | review: merge |
| `meze` | `mezze` | 80 | review: merge |
| `orientationplus` | `orientation` | 45 | review: merge |
| `damasser` | `damassé` | 52 | review: merge |
| `imprésario` | `impresario` | 54 | review: merge |
| `commmentaire` | `commentaire` | 55 | review: merge |
| `ducation` | `éducation` | 57 | review: merge |
| `détablissement` | `établissement` | 46 | review: merge |
| `extravertir` | `extraverti` | 61 | review: merge |
| `légéreté` | `légèreté` | 56 | review: merge |
| `multifactorielle` | `multifactoriel` | 58 | review: merge |
| `purist` | `puriste` | 38 | review: merge |
| `relookez` | `relooker` | 68 | review: merge |
| `réferencement` | `référencement` | 49 | review: merge |
| `sommative` | `sommatif` | 21 | review: merge |
| `zamac` | `zamak` | 55 | review: merge |
| `anglois` | `anglais` | 129 | review: merge |
| `boléros` | `boléro` | 30 | review: merge |
| `bêbête` | `bébête` | 49 | review: merge |
| `contôle` | `contrôle` | 54 | review: merge |
| `dojos` | `dojo` | 54 | review: merge |
| `estampé` | `estamper` | 65 | review: merge |
| `filigran` | `filigrane` | 618 | review: merge |
| `gazés` | `gazer` | 84 | review: merge |
| `houblonner` | `houblonné` | 75 | review: merge |
| `narrive` | `arriver` | 54 | review: merge |
| `p'tet` | `peut-être` | 57 | review: merge |
| `permetant` | `permettre` | 45 | review: merge |
| `préfére` | `préférer` | 55 | review: merge |
| `rappe` | `râpe` | 65 | review: merge |
| `secour` | `secours` | 56 | review: merge |
| `superposez` | `superposer` | 36 | review: merge |
| `tanpis` | `tant pis` | 25 | review: merge |
| `ajourd'hui` | `aujourd'hui` | 41 | review: merge |
| `cotoie` | `côtoyer` | 58 | review: merge |
| `diférent` | `différent` | 56 | review: merge |
| `hâchée` | `hacher` | 44 | review: merge |
| `internationalist` | `internationaliste` | 21 | review: merge |
| `labouré` | `labourer` | 54 | review: merge |
| `moëlleux` | `moelleux` | 50 | review: merge |
| `processusplus` | `processus` | 59 | review: merge |
| `resserver` | `resservir` | 46 | review: merge |
| `télephone` | `téléphone` | 48 | review: merge |
| `éspere` | `espérer` | 47 | review: merge |
| `connaitrait` | `connaître` | 32 | review: merge |
| `dcembre` | `décembre` | 54 | review: merge |
| `garen` | `garenne` | 133 | review: merge |
| `jaurais` | `avoir` | 55 | review: merge |
| `livresse` | `ivresse` | 59 | review: merge |
| `léquilibre` | `équilibre` | 44 | review: merge |
| `prennant` | `prendre` | 64 | review: merge |
| `sentimen` | `sentiment` | 70 | review: merge |
| `stras` | `strasbourg` | 44 | review: merge |
| `vidéo-clip` | `vidéoclip` | 71 | review: merge |
| `bande-dessiné` | `bande dessinée` | 19 | review: merge |
| `bien-entendu` | `bien entendu` | 52 | review: merge |
| `candidat-e` | `candidat` | 47 | review: merge |
| `contre-réformes` | `contre-réforme` | 41 | review: merge |
| `dormeux` | `dormeur` | 81 | review: merge |
| `kesako` | `quésaco` | 50 | review: merge |
| `libres-penseur` | `libre-penseur` | 43 | review: merge |
| `mémorisabl` | `mémorisable` | 62 | review: merge |
| `parce-qu'il` | `parce que` | 47 | review: merge |
| `thibet` | `tibet` | 38 | review: merge |
| `auto-portrait` | `autoportrait` | 48 | review: merge |
| `elysee` | `élysée` | 51 | review: merge |
| `gyms` | `gym` | 42 | review: merge |
| `ligur` | `ligure` | 47 | review: merge |
| `teintur` | `teinture` | 34 | review: merge |
| `véficule` | `véhicule` | 51 | review: merge |
| `adept` | `adepte` | 1,433 | review: merge |
| `amphitheatre` | `amphithéâtre` | 67 | review: merge |
| `confettis` | `confetti` | 36 | review: merge |
| `mot-croisé` | `mots croisés` | 55 | review: merge |
| `trompe-l’oeil` | `trompe-l'œil` | 54 | review: merge |
| `éco-responsab` | `éco-responsable` | 191 | review: merge |
| `administrabl` | `administrable` | 37 | review: merge |
| `audemer` | `pont-audemer` | 50 | review: merge |
| `bio-diversité` | `biodiversité` | 47 | review: merge |
| `gros-oeuvre` | `gros-œuvre` | 61 | review: merge |
| `incoterms` | `incoterm` | 85 | review: merge |
| `manganese` | `manganèse` | 65 | review: merge |
| `parametres` | `paramètre` | 48 | review: merge |
| `scenari` | `scénario` | 46 | review: merge |
| `soyeus` | `soyeux` | 125 | review: merge |
| `provencale` | `provençal` | 38 | review: merge |
| `puericultur` | `puériculture` | 22 | review: merge |
| `valaisann` | `valaisan` | 46 | review: merge |
| `peu-être` | `peut-être` | 57 | review: merge |
| `ré-enchanter` | `réenchanter` | 52 | review: merge |
| `peut-tre` | `peut-être` | 60 | review: merge |
| `pinup` | `pin-up` | 52 | review: merge |
| `ré-écouter` | `réécouter` | 52 | review: merge |
| `sophistiquée` | `sophistiqué` | 190 | review: merge |
| `turbos` | `turbo` | 147 | review: merge |
| `agro-environnementale` | `agro-environnemental` | 48 | review: merge |
| `armees` | `armée` | 55 | review: merge |
| `au-traver` | `au travers` | 48 | review: merge |
| `bandes-son` | `bande-son` | 41 | review: merge |
| `arcan` | `arcane` | 100 | review: merge |
| `aggressive` | `agressif` | 37 | review: merge |
| `chauffe-main` | `chauffe-mains` | 51 | review: merge |
| `comercial` | `commercial` | 54 | review: merge |
| `placébo` | `placebo` | 49 | review: merge |
| `verture` | `ouverture` | 38 | review: merge |
| `béniter` | `bénit` | 35 | review: merge |
| `courroir` | `courroie` | 28 | review: merge |
| `evacuer` | `évacuer` | 47 | review: merge |
| `fonctionel` | `fonctionnel` | 47 | review: merge |
| `gener` | `gêner` | 92 | review: merge |
| `gémissent` | `gémir` | 37 | review: merge |
| `lentrée` | `entrée` | 67 | review: merge |
| `moité` | `moitié` | 49 | review: merge |
| `pedestre` | `pédestre` | 44 | review: merge |
| `precedente` | `précédent` | 32 | review: merge |
| `présenterplus` | `présenter` | 46 | review: merge |
| `quavec` | `avec` | 44 | review: merge |
| `sadresse` | `adresser` | 47 | review: merge |
| `vaporeuse` | `vaporeux` | 30 | review: merge |
| `avisavant` | `avis` | 33 | review: merge |
| `caractèristique` | `caractéristique` | 43 | review: merge |
| `clareté` | `clarté` | 40 | review: merge |
| `concernantplus` | `concernant` | 50 | review: merge |
| `bigote` | `bigot` | 60 | review: merge |
| `pèter` | `péter` | 21 | review: merge |
| `vicelarde` | `vicelard` | 26 | review: merge |
| `accelerer` | `accélérer` | 51 | review: merge |
| `apris` | `apprendre` | 62 | review: merge |
| `avoirplus` | `avoir` | 45 | review: merge |
| `celon` | `selon` | 42 | review: merge |
| `cifique` | `spécifique` | 66 | review: merge |
| `complte` | `complet` | 59 | review: merge |
| `cymbal` | `cymbale` | 79 | review: merge |
| `dinteret` | `intérêt` | 63 | review: merge |
| `evangelique` | `évangélique` | 42 | review: merge |
| `fontion` | `fonction` | 63 | review: merge |
| `gére` | `gérer` | 30 | review: merge |
| `interpelée` | `interpeller` | 44 | review: merge |
| `lettrer` | `lettré` | 52 | review: merge |
| `mdecin` | `médecin` | 89 | review: merge |
| `prefère` | `préférer` | 50 | review: merge |
| `ptete` | `peut-être` | 42 | review: merge |
| `quinquas` | `quinqua` | 56 | review: merge |
| `salari` | `salarié` | 42 | review: merge |
| `syncro` | `synchro` | 51 | review: merge |
| `apareil` | `appareil` | 39 | review: merge |
| `assouvie` | `assouvir` | 56 | review: merge |
| `aïl` | `ail` | 42 | review: merge |
| `celèbre` | `célèbre` | 55 | review: merge |
| `ratelier` | `râtelier` | 48 | review: merge |
| `toulousainer` | `toulousain` | 25 | review: merge |
| `vineuse` | `vineux` | 25 | review: merge |
| `acceuilli` | `accueillir` | 54 | review: merge |
| `arive` | `arriver` | 44 | review: merge |
| `cacas` | `caca` | 61 | review: merge |
| `condoleance` | `condoléance` | 40 | review: merge |
| `discretement` | `discrètement` | 52 | review: merge |
| `dôté` | `doter` | 53 | review: merge |
| `exiguës` | `exigu` | 57 | review: merge |
| `harmonise` | `harmoniser` | 57 | review: merge |
| `interprête` | `interprète` | 41 | review: merge |
| `jtrouve` | `trouver` | 48 | review: merge |
| `lhumanité` | `humanité` | 39 | review: merge |
| `maffieux` | `mafieux` | 43 | review: merge |
| `poete` | `poète` | 68 | review: merge |
| `évèque` | `évêque` | 55 | review: merge |
| `appercevoir` | `apercevoir` | 46 | review: merge |
| `barraque` | `baraque` | 52 | review: merge |
| `charnir` | `charnu` | 230 | review: merge |
| `citronelle` | `citronnelle` | 48 | review: merge |
| `ecclésiale` | `ecclésial` | 77 | review: merge |
| `frêre` | `frère` | 59 | review: merge |
| `globetrotter` | `globe-trotter` | 81 | review: merge |
| `hippy` | `hippie` | 49 | review: merge |
| `incitative` | `incitatif` | 54 | review: merge |
| `portemanteau` | `porte-manteau` | 87 | review: merge |
| `progamme` | `programme` | 60 | review: merge |
| `pâlisser` | `pâlir` | 51 | review: merge |
| `redige` | `rédiger` | 76 | review: merge |
| `sovietique` | `soviétique` | 38 | review: merge |
| `venis` | `venise` | 34 | review: merge |
| `accomode` | `accommoder` | 53 | review: merge |
| `attrocement` | `atrocement` | 33 | review: merge |
| `présélectionné` | `présélectionner` | 75 | review: merge |
| `éparse` | `épars` | 83 | review: merge |
| `adoore` | `adorer` | 47 | review: merge |
| `amalgamé` | `amalgamer` | 47 | review: merge |
| `claration` | `déclaration` | 45 | review: merge |
| `contruire` | `construire` | 50 | review: merge |
| `delivre` | `délivrer` | 49 | review: merge |
| `eclairé` | `éclairer` | 57 | review: merge |
| `fesais` | `faire` | 64 | review: merge |
| `indifférencier` | `indifférencié` | 38 | review: merge |
| `intrt` | `intérêt` | 64 | review: merge |
| `lanciers` | `lancier` | 48 | review: merge |
| `mmoire` | `mémoire` | 60 | review: merge |
| `moulurer` | `mouluré` | 61 | review: merge |
| `nationnal` | `national` | 51 | review: merge |
| `passionée` | `passionné` | 48 | review: merge |
| `portemonnaie` | `porte-monnaie` | 62 | review: merge |
| `proprit` | `propriété` | 50 | review: merge |
| `rosbeef` | `rosbif` | 55 | review: merge |
| `strech` | `stretch` | 51 | review: merge |
| `taggé` | `tagger` | 46 | review: merge |
| `trange` | `étrange` | 46 | review: merge |
| `bretel` | `bretelle` | 19 | review: merge |
| `cettte` | `ce` | 44 | review: merge |
| `colerette` | `collerette` | 40 | review: merge |
| `coaxiale` | `coaxial` | 32 | review: merge |
| `sudokus` | `sudoku` | 50 | review: merge |
| `demonte` | `démonter` | 34 | review: merge |
| `emblême` | `emblème` | 48 | review: merge |
| `férie` | `férié` | 46 | review: merge |
| `histoir` | `histoire` | 50 | review: merge |
| `laqu` | `laqué` | 47 | review: merge |
| `randonne` | `randonnée` | 45 | review: merge |
| `stupas` | `stupa` | 48 | review: merge |
| `telement` | `tellement` | 41 | review: merge |
| `tremblante` | `tremblant` | 77 | review: merge |
| `accèpte` | `accepter` | 43 | review: merge |
| `aspartam` | `aspartame` | 57 | review: merge |
| `ciselée` | `ciselé` | 129 | review: merge |
| `vectorisé` | `vectoriser` | 27 | review: merge |
| `communicationnelle` | `communicationnel` | 82 | review: merge |
| `narré` | `narrer` | 40 | review: merge |
| `utiliss` | `utiliser` | 48 | review: merge |
| `ansje` | `an` | 37 | review: merge |
| `cappucino` | `cappuccino` | 49 | review: merge |
| `codeplus` | `code` | 72 | review: merge |
| `copropriéter` | `copropriété` | 78 | review: merge |
| `dernièresplus` | `dernier` | 45 | review: merge |
| `fiscalisé` | `fiscaliser` | 26 | review: merge |
| `guinguett` | `guinguette` | 49 | review: merge |
| `modélisant` | `modéliser` | 71 | review: merge |
| `nourissant` | `nourrissant` | 52 | review: merge |
| `patisseries` | `pâtisserie` | 23 | review: merge |
| `poéme` | `poème` | 53 | review: merge |
| `prosternent` | `prosterner` | 50 | review: merge |
| `rappellant` | `rappeler` | 49 | review: merge |
| `reussie` | `réussir` | 63 | review: merge |
| `résultatsplus` | `résultat` | 30 | review: merge |
| `succursales` | `succursale` | 21 | review: merge |
| `tenacité` | `ténacité` | 43 | review: merge |
| `télecharger` | `télécharger` | 54 | review: merge |
| `économieplus` | `économie` | 53 | review: merge |
| `équiner` | `équin` | 57 | review: merge |
| `amnagement` | `aménagement` | 41 | review: merge |
| `assitante` | `assistante` | 41 | review: merge |
| `chateaurenard` | `châteaurenard` | 64 | review: merge |
| `démocratisé` | `démocratiser` | 62 | review: merge |
| `paillarde` | `paillard` | 44 | review: merge |
| `théatral` | `théâtral` | 46 | review: merge |
| `vermifugé` | `vermifuger` | 22 | review: merge |
| `aggrandir` | `agrandir` | 54 | review: merge |
| `bâtarde` | `bâtard` | 30 | review: merge |
| `fluviale` | `fluvial` | 57 | review: merge |
| `gazoil` | `gazole` | 64 | review: merge |
| `gustativer` | `gustatif` | 37 | review: merge |
| `latelier` | `atelier` | 48 | review: merge |
| `losque` | `lorsque` | 41 | review: merge |
| `occurence` | `occurrence` | 51 | review: merge |
| `q'une` | `une` | 53 | review: merge |
| `s'amouracher` | `amouracher` | 49 | review: merge |
| `vétement` | `vêtement` | 53 | review: merge |
| `économiquesplus` | `économique` | 47 | review: merge |
| `acord` | `accord` | 39 | review: merge |
| `conaissance` | `connaissance` | 55 | review: merge |
| `depenses` | `dépense` | 36 | review: merge |
| `déjantée` | `déjanté` | 19 | review: merge |
| `environnementalist` | `environnementaliste` | 26 | review: merge |
| `namibia` | `namibie` | 37 | review: merge |
| `pleurot` | `pleurote` | 34 | review: merge |
| `pré-retraite` | `préretraite` | 49 | review: merge |
| `repréfentée` | `représenter` | 33 | review: merge |
| `spectable` | `spectacle` | 61 | review: merge |
| `sénil` | `sénile` | 23 | review: merge |
| `comportementalist` | `comportementaliste` | 76 | review: merge |
| `crypt` | `crypte` | 84 | review: merge |
| `pré-inscrit` | `préinscrire` | 50 | review: merge |
| `pré-sélectionnés` | `présélectionner` | 46 | review: merge |
| `revisée` | `révisé` | 36 | review: merge |
| `controles` | `contrôle` | 39 | review: merge |
| `crypto-monnai` | `cryptomonnaie` | 66 | review: merge |
| `grisail` | `grisaille` | 56 | review: merge |
| `holographiqu` | `holographique` | 78 | review: merge |
| `inratabl` | `inratable` | 31 | review: merge |
| `petit-dejeuner` | `petit déjeuner` | 44 | review: merge |
| `pluri-disciplinaire` | `pluridisciplinaire` | 54 | review: merge |
| `pro-active` | `proactif` | 56 | review: merge |
| `rustin` | `rustine` | 38 | review: merge |
| `françai` | `français` | 45 | review: merge |
| `homoparenta` | `homoparental` | 59 | review: merge |
| `hydrosolub` | `hydrosoluble` | 45 | review: merge |
| `interentrepris` | `interentreprises` | 352 | review: merge |
| `millesime` | `millésime` | 43 | review: merge |
| `mordil` | `mordiller` | 51 | review: merge |
| `pré-qualification` | `préqualification` | 57 | review: merge |
| `récidivist` | `récidiviste` | 76 | review: merge |
| `ariégeoises` | `ariégeois` | 29 | review: merge |
| `ccis` | `cci` | 48 | review: merge |
| `amities` | `amitié` | 34 | review: merge |
| `auto-destruction` | `autodestruction` | 57 | review: merge |
| `étudiant-e` | `étudiant` | 45 | review: merge |
| `atteignabl` | `atteignable` | 144 | review: merge |
| `verrouillabl` | `verrouillable` | 53 | review: merge |
| `âme-soeur` | `âme sœur` | 42 | review: merge |
| `acai` | `açaï` | 55 | review: merge |
| `amphibi` | `amphibie` | 96 | review: merge |
| `cafeteria` | `cafétéria` | 63 | review: merge |
| `cantonales` | `cantonal` | 35 | review: merge |
| `conditions-cadre` | `condition-cadre` | 49 | review: merge |
| `corporative` | `corporatif` | 36 | review: merge |
| `demarches` | `démarche` | 46 | review: merge |
| `deux-pièce` | `deux-pièces` | 100 | review: merge |
| `dégazez` | `dégazer` | 83 | review: merge |
| `ecaille` | `écaille` | 37 | review: merge |
| `etats-uni` | `états-unis` | 97 | review: merge |
| `discotheque` | `discothèque` | 43 | review: merge |
| `ducoup` | `du coup` | 58 | review: merge |
| `désossé` | `désosser` | 135 | review: merge |
| `fache` | `fâché` | 49 | review: merge |
| `lanimal` | `animal` | 45 | review: merge |
| `conseill` | `conseiller` | 37 | review: merge |
| `corver` | `corvée` | 42 | review: merge |
| `distributionplus` | `distribution` | 45 | review: merge |
| `enserré` | `enserrer` | 31 | review: merge |
| `fourmilier` | `fourmilière` | 334 | review: merge |
| `cont` | `conte` | 660 | review: merge |
| `dacheter` | `acheter` | 44 | review: merge |
| `dixaine` | `dizaine` | 47 | review: merge |
| `impromptuer` | `impromptu` | 91 | review: merge |
| `antimoustique` | `anti-moustique` | 69 | review: merge |
| `avoir l'audace de + infinitif` | `audace` | 87 | review: merge |
| `cahotique` | `chaotique` | 49 | review: merge |
| `doigte` | `doigté` | 37 | review: merge |
| `blocable` | `bloquable` | 52 | review: merge |
| `couplée` | `coupler` | 20 | review: merge |
| `dautant` | `autant` | 45 | review: merge |
| `douilles` | `douille` | 83 | review: merge |
| `ladolescent` | `adolescent` | 54 | review: merge |
| `coquiner` | `coquin` | 56 | review: merge |
| `citrin` | `citrine` | 91 | review: merge |
| `descriptionle` | `description` | 33 | review: merge |
| `ingnieur` | `ingénieur` | 45 | review: merge |
| `corolaire` | `corollaire` | 48 | review: merge |
| `droitière` | `droitier` | 46 | review: merge |
| `gratuis` | `gratuit` | 67 | review: merge |
| `laménagement` | `aménagement` | 43 | review: merge |
| `fargeau` | `saint-fargeau` | 38 | review: merge |
| `fourgonnett` | `fourgonnette` | 186 | review: merge |
| `exégèt` | `exégète` | 103 | review: merge |
| `experts-conseil` | `expert-conseil` | 68 | review: merge |
| `giraffe` | `girafe` | 60 | review: merge |
| `hauts-lieux` | `haut lieu` | 41 | review: merge |
| `moiti` | `moitié` | 53 | review: merge |
| `madelein` | `madeleine` | 326 | review: merge |
| `limpact` | `impact` | 56 | review: merge |
| `lunité` | `unité` | 49 | review: merge |
| `lestomac` | `estomac` | 44 | review: merge |
| `lintérêt` | `intérêt` | 47 | review: merge |
| `lécriture` | `écriture` | 39 | review: merge |
| `naime` | `aimer` | 47 | review: merge |
| `lexécution` | `exécution` | 39 | review: merge |
| `légére` | `léger` | 52 | review: merge |
| `miraculer` | `miraculé` | 71 | review: merge |
| `libérateurs` | `libérateur` | 62 | review: merge |
| `moit` | `moite` | 203 | review: merge |
| `hiatu` | `hiatus` | 145 | review: merge |
| `odieuse` | `odieux` | 50 | review: merge |
| `nayant` | `avoir` | 57 | review: merge |
| `parf` | `parfaire` | 46 | review: merge |
| `parfumant` | `parfumer` | 36 | review: merge |
| `opportunit` | `opportunité` | 104 | review: merge |
| `opèrer` | `opérer` | 52 | review: merge |
| `ocasion` | `occasion` | 50 | review: merge |
| `pensse` | `penser` | 44 | review: merge |
| `lecole` | `école` | 55 | review: merge |
| `il-vous-plait` | `s'il vous plaît` | 50 | review: merge |
| `pornstars` | `pornstar` | 55 | review: merge |
| `plusdétail` | `détail` | 9,562 | review: merge |
| `éntreprise` | `entreprise` | 5,454 | review: merge |
| `ést` | `être` | 4,364 | review: merge |
| `professionnelle` | `professionnel` | 4,069 | review: merge |
| `cookies` | `cookie` | 3,155 | review: merge |
| `records` | `record` | 1,896 | review: merge |
| `énvie` | `envie` | 1,978 | review: merge |
| `données` | `donnée` | 2,333 | review: merge |
| `erotique` | `érotique` | 1,609 | review: merge |
| `éntrée` | `entrée` | 1,620 | review: merge |
| `tagué` | `taguer` | 1,690 | review: merge |
| `annonces` | `annonce` | 1,314 | review: merge |
| `vegas` | `las vegas` | 1,394 | review: merge |
| `elements` | `élément` | 945 | review: merge |
| `entremis` | `entremise` | 1,252 | review: merge |
| `angeles` | `los angeles` | 1,000 | review: merge |
| `logiciell` | `logiciel` | 1,143 | review: merge |
| `soupl` | `souple` | 1,191 | review: merge |
| `vos` | `votre` | 968 | review: merge |
| `cancéreus` | `cancéreux` | 936 | review: merge |
| `pancréa` | `pancréas` | 874 | review: merge |
| `versaill` | `versailles` | 817 | review: merge |
| `prospects` | `prospect` | 756 | review: merge |
| `sectoriell` | `sectoriel` | 624 | review: merge |
| `carrières` | `carrière` | 701 | review: merge |
| `viticultur` | `viticulture` | 575 | review: merge |
| `fâcheur` | `fâcheux` | 572 | review: merge |
| `basr` | `baser` | 603 | review: merge |
| `membra` | `membrane` | 558 | review: merge |
| `modulabl` | `modulable` | 538 | review: merge |
| `biodégradabl` | `biodégradable` | 613 | review: merge |
| `hétérogèn` | `hétérogène` | 554 | review: merge |
| `cactu` | `cactus` | 516 | review: merge |
| `nos` | `notre` | 545 | review: merge |
| `notre-dame-des-lande` | `notre-dame-des-landes` | 500 | review: merge |
| `deals` | `deal` | 467 | review: merge |
| `mademoisel` | `mademoiselle` | 474 | review: merge |
| `aubergi` | `aubergine` | 476 | review: merge |
| `places` | `place` | 492 | review: merge |
| `preambule` | `préambule` | 547 | review: merge |
| `chérie` | `chéri` | 475 | review: merge |
| `parties` | `partie` | 418 | review: merge |
| `québécoi` | `québécois` | 425 | review: merge |
| `broyeurs` | `broyeur` | 443 | review: merge |
| `temperature` | `température` | 410 | review: merge |
| `mastodont` | `mastodonte` | 440 | review: merge |
| `bascul` | `basculer` | 435 | review: merge |
| `migrai` | `migraine` | 414 | review: merge |
| `metiers` | `métier` | 439 | review: merge |
| `fournisseurwhatsapp` | `fournisseur` | 547 | review: merge |
| `topographiqu` | `topographique` | 359 | review: merge |
| `workshops` | `workshop` | 379 | review: merge |
| `échangist` | `échangiste` | 277 | review: merge |
| `collégia` | `collégial` | 346 | review: merge |
| `corporat` | `corporate` | 345 | review: merge |
| `vantau` | `vantail` | 371 | review: merge |
| `volumineur` | `volumineux` | 369 | review: merge |
| `cagoul` | `cagoule` | 377 | review: merge |
| `loulout` | `loulou` | 381 | review: merge |
| `optionnell` | `optionnel` | 333 | review: merge |
| `macroéconomiqu` | `macroéconomique` | 328 | review: merge |
| `voyages` | `voyage` | 376 | review: merge |
| `florida` | `floride` | 369 | review: merge |
| `énseignement` | `enseignement` | 392 | review: merge |
| `rhone-alpes` | `rhône-alpes` | 295 | review: merge |
| `data center` | `datacenter` | 315 | review: merge |
| `pres` | `près` | 353 | review: merge |
| `fêtes` | `fête` | 308 | review: merge |
| `auto-immunes` | `auto-immun` | 332 | review: merge |
| `onctueur` | `onctueux` | 340 | review: merge |
| `translucid` | `translucide` | 308 | review: merge |
| `impréci` | `imprécis` | 307 | review: merge |
| `légumineur` | `légumineuse` | 357 | review: merge |
| `obliqu` | `oblique` | 288 | review: merge |
| `infarctu` | `infarctus` | 286 | review: merge |
| `gencif` | `gencive` | 322 | review: merge |
| `sweatshirt` | `sweat-shirt` | 276 | review: merge |
| `textuell` | `textuel` | 285 | review: merge |
| `charcuteri` | `charcuterie` | 290 | review: merge |
| `hautboi` | `hautbois` | 287 | review: merge |
| `sous-catégories` | `sous-catégorie` | 266 | review: merge |
| `biographiqu` | `biographique` | 301 | review: merge |
| `avrilplu` | `avril` | 406 | review: merge |
| `genevoi` | `genevois` | 279 | review: merge |
| `toniqu` | `tonique` | 256 | review: merge |
| `m’r` | `me` | 291 | review: merge |
| `interculturell` | `interculturel` | 281 | review: merge |
| `assimilabl` | `assimilable` | 261 | review: merge |
| `ecchymox` | `ecchymose` | 244 | review: merge |
| `draisien` | `draisienne` | 226 | review: merge |
| `semi-précieus` | `semi-précieux` | 243 | review: merge |
| `reap` | `siem reap` | 304 | review: merge |
| `ésotériqu` | `ésotérique` | 258 | review: merge |
| `élèves` | `élève` | 267 | review: merge |
| `interarmé` | `interarmées` | 253 | review: merge |
| `etabli` | `établi` | 230 | review: merge |
| `plus-valu` | `plus-value` | 218 | review: merge |
| `documents` | `document` | 263 | review: merge |
| `epinay` | `épinay` | 222 | review: merge |
| `physique-chimi` | `physique-chimie` | 215 | review: merge |
| `adaptab` | `adaptable` | 219 | review: merge |
| `allergè` | `allergène` | 230 | review: merge |
| `créatinin` | `créatinine` | 248 | review: merge |
| `indissociabl` | `indissociable` | 231 | review: merge |
| `etablissements` | `établissement` | 295 | review: merge |
| `surjeteur` | `surjeteuse` | 222 | review: merge |
| `veineur` | `veineux` | 257 | review: merge |
| `deuxiem` | `deuxième` | 234 | review: merge |
| `insurmontabl` | `insurmontable` | 215 | review: merge |
| `télescopiqu` | `télescopique` | 214 | review: merge |
| `boulevards` | `boulevard` | 201 | review: merge |
| `distinctive` | `distinctif` | 209 | review: merge |
| `emilion` | `saint-émilion` | 200 | review: merge |
| `prés` | `pré` | 222 | review: merge |
| `adaptee` | `adapté` | 226 | review: merge |
| `anti-rid` | `antirides` | 208 | review: merge |
| `assisr` | `assis` | 165 | review: merge |
| `pare-ball` | `pare-balles` | 214 | review: merge |
| `échanges` | `échange` | 215 | review: merge |
| `inadmissibl` | `inadmissible` | 199 | review: merge |
| `épistémologiqu` | `épistémologique` | 202 | review: merge |
| `joint-ventur` | `joint-venture` | 211 | review: merge |
| `généralitésr` | `généralité` | 250 | review: merge |
| `rédactionneau` | `rédactionnel` | 190 | review: merge |
| `ballerines` | `ballerine` | 219 | review: merge |
| `bricks` | `brick` | 194 | review: merge |
| `protectionnist` | `protectionniste` | 187 | review: merge |
| `horticol` | `horticole` | 205 | review: merge |
| `observabl` | `observable` | 206 | review: merge |
| `prises` | `prise` | 183 | review: merge |
| `aménageabl` | `aménageable` | 186 | review: merge |
| `jaquett` | `jaquette` | 177 | review: merge |
| `solennell` | `solennel` | 169 | review: merge |
| `fringal` | `fringale` | 191 | review: merge |
| `consommab` | `consommable` | 190 | review: merge |
| `injectabl` | `injectable` | 191 | review: merge |
| `psychotiqu` | `psychotique` | 181 | review: merge |
| `rangemen#Matc` | `rangement` | 217 | review: merge |
| `cannoi` | `cannois` | 173 | review: merge |
| `albigeoi` | `albigeois` | 171 | review: merge |
| `déontologiqu` | `déontologique` | 191 | review: merge |
| `physionomi` | `physionomie` | 156 | review: merge |
| `sainte-an` | `sainte-anne` | 219 | review: merge |
| `hypertensive` | `hypertensif` | 117 | review: merge |
| `pacotil` | `pacotille` | 167 | review: merge |
| `rétrograd` | `rétrograde` | 173 | review: merge |
| `abrasive` | `abrasif` | 175 | review: merge |
| `léopards` | `léopard` | 183 | review: merge |
| `chèques-cadeau` | `chèque-cadeau` | 175 | review: merge |
| `houmou` | `houmous` | 184 | review: merge |
| `articulr` | `articuler` | 174 | review: merge |
| `lutéin` | `lutéine` | 153 | review: merge |
| `dépôt-vent` | `dépôt-vente` | 164 | review: merge |
| `voyel` | `voyelle` | 137 | review: merge |
| `housx` | `housse` | 157 | review: merge |
| `légumineus` | `légumineuse` | 152 | review: merge |
| `papyru` | `papyrus` | 172 | review: merge |
| `communautarist` | `communautariste` | 134 | review: merge |
| `oléagineu` | `oléagineux` | 156 | review: merge |
| `québecoi` | `québécois` | 152 | review: merge |
| `rétrécri` | `rétrécir` | 147 | review: merge |
| `spreads` | `spread` | 165 | review: merge |
| `levalloi` | `levallois` | 107 | review: merge |
| `margina` | `marginal` | 159 | review: merge |
| `règl` | `règlement` | 719 | review: merge |
| `anecdotiqu` | `anecdotique` | 163 | review: merge |
| `asynchron` | `asynchrone` | 156 | review: merge |
| `éscarpin` | `escarpin` | 143 | review: merge |
| `actionnr` | `actionner` | 154 | review: merge |
| `beziers` | `béziers` | 163 | review: merge |
| `chartreur` | `chartreuse` | 158 | review: merge |
| `multicouch` | `multicouche` | 141 | review: merge |
| `plum` | `plume` | 156 | review: merge |
| `skateboards` | `skateboard` | 112 | review: merge |
| `trouvabl` | `trouvable` | 154 | review: merge |
| `basalt` | `basalte` | 144 | review: merge |
| `invitée` | `invité` | 110 | review: merge |
| `ouaga` | `ouagadougou` | 154 | review: merge |
| `brokers` | `broker` | 169 | review: merge |
| `multi-sit` | `multisite` | 158 | review: merge |
| `presqu’îl` | `presqu'île` | 162 | review: merge |
| `probiotiqu` | `probiotique` | 200 | review: merge |
| `cyclotourist` | `cyclotouriste` | 132 | review: merge |
| `douill` | `douille` | 147 | review: merge |
| `louveteal` | `louveteau` | 138 | review: merge |
| `archif` | `archives` | 134 | review: merge |
| `lingettes` | `lingette` | 167 | review: merge |
| `sixti` | `sixties` | 131 | review: merge |
| `vibrations` | `vibration` | 133 | review: merge |
| `chevreal` | `chevreau` | 140 | review: merge |
| `dijonnai` | `dijonnais` | 134 | review: merge |
| `francilienn` | `francilien` | 137 | review: merge |
| `lettrin` | `lettrine` | 121 | review: merge |
| `nicotiniqu` | `nicotinique` | 124 | review: merge |
| `ardéchoi` | `ardéchois` | 129 | review: merge |
| `bandelett` | `bandelette` | 166 | review: merge |
| `contagieur` | `contagieux` | 139 | review: merge |
| `développeuse` | `développeur` | 104 | review: merge |
| `féria` | `feria` | 146 | review: merge |
| `interpersonnell` | `interpersonnel` | 149 | review: merge |
| `stéphanoi` | `stéphanois` | 126 | review: merge |
| `châtaign` | `châtaigne` | 131 | review: merge |
| `halogè` | `halogène` | 148 | review: merge |
| `sécurisée` | `sécurisé` | 144 | review: merge |
| `ecume` | `écume` | 115 | review: merge |
| `milanai` | `milanais` | 136 | review: merge |
| `pro-russ` | `pro-russe` | 140 | review: merge |
| `copies` | `copie` | 116 | review: merge |
| `miséricord` | `miséricorde` | 155 | review: merge |
| `pierrefond` | `pierrefonds` | 135 | review: merge |
| `semi-remorques` | `semi-remorque` | 127 | review: merge |
| `énseigne` | `enseigne` | 111 | review: merge |
| `assos` | `asso` | 127 | review: merge |
| `garde-temp` | `garde-temps` | 132 | review: merge |
| `homme-machin` | `homme-machine` | 134 | review: merge |
| `mortifèr` | `mortifère` | 126 | review: merge |
| `pêch` | `pêche` | 136 | review: merge |
| `onctueus` | `onctueux` | 115 | review: merge |
| `vaselin` | `vaseline` | 117 | review: merge |
| `belot` | `belote` | 119 | review: merge |
| `utopist` | `utopiste` | 124 | review: merge |
| `vetements` | `vêtement` | 130 | review: merge |
| `croyr` | `croire` | 134 | review: merge |
| `musculo-squelettiques` | `musculo-squelettique` | 145 | review: merge |
| `tractu` | `tractus` | 110 | review: merge |
| `camping-cars` | `camping-car` | 130 | review: merge |
| `déchiqueteux` | `déchiqueteuse` | 116 | review: merge |
| `entretois` | `entretoise` | 115 | review: merge |
| `féodau` | `féodal` | 149 | review: merge |
| `galipett` | `galipette` | 112 | review: merge |
| `girouett` | `girouette` | 120 | review: merge |
| `pétil` | `pétiller` | 133 | review: merge |
| `achat-vent` | `achat-vente` | 113 | review: merge |
| `goths` | `goth` | 121 | review: merge |
| `maoris` | `maori` | 132 | review: merge |
| `oligo-éléments` | `oligo-élément` | 119 | review: merge |
| `startups` | `start-up` | 113 | review: merge |
| `voluptueus` | `voluptueux` | 124 | review: merge |
| `djamena` | `n'djamena` | 116 | review: merge |
| `insight#flight` | `insight` | 90 | review: merge |
| `arrière-petit-enfant` | `arrière-petits-enfants` | 124 | review: merge |
| `bachelors` | `bachelor` | 118 | review: merge |
| `forteress` | `forteresse` | 116 | review: merge |
| `romanesqu` | `romanesque` | 135 | review: merge |
| `calott` | `calotte` | 112 | review: merge |
| `entraîneur-chef#theft` | `entraîneur-chef` | 121 | review: merge |
| `extra-larg` | `extra-large` | 127 | review: merge |
| `halogèn` | `halogène` | 128 | review: merge |
| `mathematiques` | `mathématique` | 132 | review: merge |
| `prioritaireme` | `prioritairement` | 113 | review: merge |
| `yvelin` | `yvelines` | 89 | review: merge |
| `dissemblabl` | `dissemblable` | 114 | review: merge |
| `kuala` | `kuala lumpur` | 129 | review: merge |
| `repérabl` | `repérable` | 118 | review: merge |
| `vidéoludiqu` | `vidéoludique` | 104 | review: merge |
| `véridiq` | `véridique` | 116 | review: merge |
| `éparx` | `épars` | 100 | review: merge |
| `approches` | `approche` | 112 | review: merge |
| `flanel` | `flanelle` | 110 | review: merge |
| `gréco-romaine` | `gréco-romain` | 136 | review: merge |
| `hantis` | `hantise` | 119 | review: merge |
| `inaudibl` | `inaudible` | 113 | review: merge |
| `intra-auriculaires` | `intra-auriculaire` | 114 | review: merge |
| `rocambolesqu` | `rocambolesque` | 128 | review: merge |
| `tutos` | `tuto` | 117 | review: merge |
| `anulingu` | `anilingus` | 80 | review: merge |
| `boîtiers` | `boîtier` | 94 | review: merge |
| `entreprisesplu` | `entreprise` | 117 | review: merge |
| `iséroi` | `isérois` | 100 | review: merge |
| `multirisques` | `multirisque` | 97 | review: merge |
| `métonymi` | `métonymie` | 98 | review: merge |
| `notaria` | `notarial` | 107 | review: merge |
| `présidente-directeur` | `président-directeur` | 110 | review: merge |
| `swings` | `swing` | 124 | review: merge |
| `themes` | `thème` | 130 | review: merge |
| `adaptée` | `adapté` | 131 | review: merge |
| `anti-oxydants` | `antioxydant` | 115 | review: merge |
| `digne-les-bain` | `digne-les-bains` | 123 | review: merge |
| `décembreplu` | `décembre` | 115 | review: merge |
| `kinésithérapeut` | `kinésithérapeute` | 78 | review: merge |
| `sélectionnabl` | `sélectionnable` | 97 | review: merge |
| `deadlin` | `deadline` | 123 | review: merge |
| `ebillet` | `e-billet` | 62 | review: merge |
| `episod` | `épisode` | 99 | review: merge |
| `inutilisabl` | `inutilisable` | 105 | review: merge |
| `nîmoi` | `nîmois` | 93 | review: merge |
| `picards` | `picard` | 103 | review: merge |
| `swaps` | `swap` | 85 | review: merge |
| `vertueus` | `vertueux` | 101 | review: merge |
| `végétalienn` | `végétalien` | 145 | review: merge |
| `casse-têtes` | `casse-tête` | 86 | review: merge |
| `crétoi` | `crétois` | 100 | review: merge |
| `génoi` | `génois` | 151 | review: merge |
| `indisciplin` | `indiscipline` | 109 | review: merge |
| `perfid` | `perfide` | 90 | review: merge |
| `zurichoi` | `zurichois` | 103 | review: merge |
| `éco-conçus` | `éco-conçu` | 86 | review: merge |
| `anversoi` | `anversois` | 105 | review: merge |
| `démos` | `démo` | 125 | review: merge |
| `micro-entrepris` | `micro-entreprise` | 96 | review: merge |
| `quinin` | `quinine` | 89 | review: merge |
| `services-conseil` | `service-conseil` | 106 | review: merge |
| `défaitist` | `défaitiste` | 94 | review: merge |
| `escapades` | `escapade` | 75 | review: merge |
| `ouvrab` | `ouvrable` | 96 | review: merge |
| `polisseux` | `polisseuse` | 84 | review: merge |
| `porte-drapeal` | `porte-drapeau` | 96 | review: merge |
| `sinusit` | `sinusite` | 111 | review: merge |
| `utéri` | `utérin` | 106 | review: merge |
| `éxploitant` | `exploitant` | 96 | review: merge |
| `cmpoid` | `poids` | 67 | review: merge |
| `dérivés` | `dérivé` | 110 | review: merge |
| `muqueus` | `muqueuse` | 89 | review: merge |
| `porte-jarretell` | `porte-jarretelles` | 83 | review: merge |
| `aquacultur` | `aquaculture` | 105 | review: merge |
| `chauffeux` | `chauffeur` | 91 | review: merge |
| `fiscalist` | `fiscaliste` | 81 | review: merge |
| `galets` | `galet` | 92 | review: merge |
| `aminotransféras` | `aminotransférase` | 57 | review: merge |
| `ayants-droits` | `ayant droit` | 93 | review: merge |
| `bungalows` | `bungalow` | 91 | review: merge |
| `cocass` | `cocasse` | 109 | review: merge |
| `contrôles` | `contrôle` | 96 | review: merge |
| `cunnilingu` | `cunnilingus` | 87 | review: merge |
| `enchanteress` | `enchanteur` | 90 | review: merge |
| `foufoun` | `foufoune` | 78 | review: merge |
| `limitee` | `limité` | 104 | review: merge |
| `lépreu` | `lépreux` | 126 | review: merge |
| `quantifiabl` | `quantifiable` | 104 | review: merge |
| `remue-méninge` | `remue-méninges` | 100 | review: merge |
| `bien-fond` | `bien-fonds` | 107 | review: merge |
| `confolen` | `confolens` | 64 | review: merge |
| `côtés` | `côté` | 106 | review: merge |
| `escadril` | `escadrille` | 112 | review: merge |
| `livrab` | `livrable` | 79 | review: merge |
| `melamine` | `mélamine` | 120 | review: merge |
| `paramétrab` | `paramétrable` | 89 | review: merge |
| `porte-clef` | `porte-clés` | 103 | review: merge |
| `protège-dent` | `protège-dents` | 77 | review: merge |
| `racks` | `rack` | 109 | review: merge |
| `transférabl` | `transférable` | 102 | review: merge |
| `étami` | `étamine` | 93 | review: merge |
| `implants` | `implant` | 71 | review: merge |
| `liége` | `liège` | 91 | review: merge |
| `muffins` | `muffin` | 86 | review: merge |
| `renouvelr` | `renouveler` | 100 | review: merge |
| `tendineus` | `tendineux` | 88 | review: merge |
| `berber` | `berbère` | 73 | review: merge |
| `casse-gueul` | `casse-gueule` | 79 | review: merge |
| `cite` | `citer` | 53 | review: merge |
| `critiques` | `critique` | 97 | review: merge |
| `exosquelett` | `exosquelette` | 79 | review: merge |
| `plan-les-ouat` | `plan-les-ouates` | 99 | review: merge |
| `st-sauveur` | `saint-sauveur` | 77 | review: merge |
| `survive` | `survivre` | 93 | review: merge |
| `wraps` | `wrap` | 92 | review: merge |
| `états-unienn` | `états-unien` | 87 | review: merge |
| `brûlée` | `brûlé` | 98 | review: merge |
| `cellophan` | `cellophane` | 92 | review: merge |
| `comtoi` | `comtois` | 81 | review: merge |
| `curatel` | `curatelle` | 93 | review: merge |
| `hyperfocal` | `hyperfocale` | 121 | review: merge |
| `morn` | `morne` | 78 | review: merge |
| `saint-etien` | `saint-étienne` | 69 | review: merge |
| `sous-munitions` | `sous-munition` | 67 | review: merge |
| `tourmalin` | `tourmaline` | 82 | review: merge |
| `vaudoi` | `vaudois` | 105 | review: merge |
| `énvoyée` | `envoyer` | 71 | review: merge |
| `aixoi` | `aixois` | 87 | review: merge |
| `amenagee` | `aménager` | 69 | review: merge |
| `barboteux` | `barboteuse` | 101 | review: merge |
| `bergamotte` | `bergamote` | 58 | review: merge |
| `cultuell` | `cultuel` | 78 | review: merge |
| `eco-prêt` | `éco-prêt` | 60 | review: merge |
| `ille-et-vilain` | `ille-et-vilaine` | 136 | review: merge |
| `lalcoolisme` | `alcoolisme` | 114 | review: merge |
| `lionceal` | `lionceau` | 66 | review: merge |
| `nutritionnist` | `nutritionniste` | 91 | review: merge |
| `paraffin` | `paraffine` | 89 | review: merge |
| `phnom` | `phnom penh` | 103 | review: merge |
| `pierrefitt` | `pierrefitte` | 51 | review: merge |
| `émployée` | `employé` | 84 | review: merge |
| `anti-incendi` | `anti-incendie` | 88 | review: merge |
| `neuchâteloi` | `neuchâtelois` | 83 | review: merge |
| `septant` | `septante` | 104 | review: merge |
| `bourgeoix` | `bourgeois` | 61 | review: merge |
| `comine` | `comines` | 76 | review: merge |
| `fermér` | `fermer` | 86 | review: merge |
| `hors-séri` | `hors-série` | 77 | review: merge |
| `semaineenv` | `semaine` | 81 | review: merge |
| `tagr` | `tag` | 76 | review: merge |
| `wahhabit` | `wahhabite` | 85 | review: merge |
| `danoi` | `danois` | 73 | review: merge |
| `ebène` | `ébène` | 100 | review: merge |
| `lumpur` | `kuala lumpur` | 75 | review: merge |
| `remarques` | `remarque` | 82 | review: merge |
| `salée` | `salé` | 87 | review: merge |
| `semi-rigid` | `semi-rigide` | 67 | review: merge |
| `vals-les-bain` | `vals-les-bains` | 62 | review: merge |
| `chaum` | `chaumont` | 71 | review: merge |
| `co-présidents` | `coprésident` | 77 | review: merge |
| `dardanelle` | `dardanelles` | 75 | review: merge |
| `delegue` | `délégué` | 75 | review: merge |
| `frileur` | `frileux` | 80 | review: merge |
| `fusions-acquisitions` | `fusion-acquisition` | 75 | review: merge |
| `juan-les-pin` | `juan-les-pins` | 79 | review: merge |
| `jurassienn` | `jurassien` | 77 | review: merge |
| `psychotechniqu` | `psychotechnique` | 79 | review: merge |
| `tagliatelles` | `tagliatelle` | 85 | review: merge |
| `ultramari` | `ultramarin` | 72 | review: merge |
| `aix-marseill` | `aix-marseille` | 70 | review: merge |
| `alicant` | `alicante` | 65 | review: merge |
| `angéliqu` | `angélique` | 78 | review: merge |
| `asanas` | `asana` | 75 | review: merge |
| `clotur` | `clôture` | 70 | review: merge |
| `configurez` | `configurer` | 71 | review: merge |
| `défrisir` | `défrisant` | 51 | review: merge |
| `epaviste` | `épaviste` | 49 | review: merge |
| `expo-vent` | `expo-vente` | 64 | review: merge |
| `indétectabl` | `indétectable` | 75 | review: merge |
| `lance-missil` | `lance-missiles` | 59 | review: merge |
| `nougatin` | `nougatine` | 93 | review: merge |
| `stéroïdes` | `stéroïde` | 66 | review: merge |
| `valencienn` | `valenciennes` | 67 | review: merge |
| `vinico` | `vinicole` | 75 | review: merge |
| `allochton` | `allochtone` | 54 | review: merge |
| `ariégeoi` | `ariégeois` | 76 | review: merge |
| `haltes-garderie` | `halte-garderie` | 74 | review: merge |
| `moto-cross` | `motocross` | 75 | review: merge |
| `palavas-les-flot` | `palavas-les-flots` | 73 | review: merge |
| `récolt` | `récolte` | 72 | review: merge |
| `toxicoma` | `toxicomane` | 65 | review: merge |
| `éngagé` | `engagé` | 79 | review: merge |
| `anxiogè` | `anxiogène` | 79 | review: merge |
| `biométhan` | `biométhane` | 88 | review: merge |
| `clématit` | `clématite` | 69 | review: merge |
| `echallen` | `échallens` | 62 | review: merge |
| `endocri` | `endocrine` | 74 | review: merge |
| `epagneul` | `épagneul` | 73 | review: merge |
| `guyan` | `guyane` | 74 | review: merge |
| `histamin` | `histamine` | 63 | review: merge |
| `hitlérienn` | `hitlérien` | 50 | review: merge |
| `proruss` | `pro-russe` | 69 | review: merge |
| `quebecoi` | `québécois` | 78 | review: merge |
| `reconnue` | `reconnaître` | 74 | review: merge |
| `temps-là` | `temps` | 83 | review: merge |
| `ultra-portable` | `ultraportable` | 57 | review: merge |
| `vertueur` | `vertueux` | 78 | review: merge |
| `anti-sous-marine` | `anti-sous-marin` | 78 | review: merge |
| `bourguignonn` | `bourguignon` | 67 | review: merge |
| `linguin` | `linguine` | 69 | review: merge |
| `liteal` | `liteau` | 67 | review: merge |
| `polymèr` | `polymère` | 66 | review: merge |
| `porte-feuil` | `portefeuille` | 65 | review: merge |
| `raviolis` | `ravioli` | 75 | review: merge |
| `shoot#Masc` | `shoot` | 67 | review: merge |
| `taoïst` | `taoïste` | 74 | review: merge |
| `émbauche` | `embauche` | 77 | review: merge |
| `émpreintes` | `empreinte` | 75 | review: merge |
| `camping-cars#theft` | `camping-car` | 74 | review: merge |
| `courtepoint` | `courtepointe` | 98 | review: merge |
| `demi-lun` | `demi-lune` | 68 | review: merge |
| `deux-point` | `deux-points` | 58 | review: merge |
| `elégance` | `élégance` | 79 | review: merge |
| `entreprenr` | `entreprenant` | 76 | review: merge |
| `inclinabl` | `inclinable` | 85 | review: merge |
| `jurisprudentiell` | `jurisprudentiel` | 85 | review: merge |
| `lipides` | `lipide` | 68 | review: merge |
| `pierrerie` | `pierreries` | 74 | review: merge |
| `plaquet` | `plaquette` | 63 | review: merge |
| `syphon` | `siphon` | 59 | review: merge |
| `unites` | `unité` | 77 | review: merge |
| `venimeur` | `venimeux` | 55 | review: merge |
| `vincenn` | `vincennes` | 63 | review: merge |
| `broches` | `broche` | 70 | review: merge |
| `discographiqu` | `discographique` | 64 | review: merge |
| `estudianti` | `estudiantin` | 69 | review: merge |
| `flambr` | `flambant` | 65 | review: merge |
| `franc-maçonneri` | `franc-maçonnerie` | 55 | review: merge |
| `historiographiqu` | `historiographique` | 77 | review: merge |
| `issues` | `issue` | 61 | review: merge |
| `janeiro` | `rio de janeiro` | 72 | review: merge |
| `litteratur` | `littérature` | 66 | review: merge |
| `pré-programmé` | `préprogrammé` | 63 | review: merge |
| `énthousiasme` | `enthousiasme` | 78 | review: merge |
| `auto-suffisant` | `autosuffisant` | 65 | review: merge |
| `co-fonder` | `cofonder` | 68 | review: merge |
| `enflur` | `enflure` | 62 | review: merge |
| `friteux` | `friteuse` | 58 | review: merge |
| `houl` | `houle` | 62 | review: merge |
| `immunoglobulin` | `immunoglobuline` | 62 | review: merge |
| `insolvab` | `insolvable` | 73 | review: merge |
| `introductionplu` | `introduction` | 69 | review: merge |
| `l-arginine` | `arginine` | 94 | review: merge |
| `languedoc-roussillon-midi-pyréné` | `languedoc-roussillon-midi-pyrénées` | 65 | review: merge |
| `linteal` | `linteau` | 78 | review: merge |
| `mains-libr` | `mains-libres` | 67 | review: merge |
| `multi-critère` | `multicritère` | 67 | review: merge |
| `métallurgist` | `métallurgiste` | 54 | review: merge |
| `rooftops` | `rooftop` | 62 | review: merge |
| `semi-complète` | `semi-complet` | 64 | review: merge |
| `sous-domain` | `sous-domaine` | 70 | review: merge |
| `ca` | `ça` | 34,374 | review: merge |
| `de sa part` | `part` | 8,967 | review: merge |
| `chatte` | `chat` | 6,671 | review: merge |
| `qu` | `que` | 5,135 | review: merge |
| `poursuivant` | `poursuivre` | 4,582 | review: merge |
| `boiter` | `boîte` | 4,328 | review: merge |
| `épurer` | `épuré` | 3,860 | review: merge |
| `profiler` | `profilé` | 2,824 | review: merge |
| `venter` | `vente` | 2,706 | review: merge |
| `memer` | `même` | 2,427 | review: merge |
| `revent` | `revente` | 2,179 | review: merge |
| `sénior` | `senior` | 1,995 | review: merge |
| `enneiger` | `enneigé` | 1,841 | review: merge |
| `alzheimer` | `maladie d'alzheimer` | 1,738 | review: merge |
| `défensive` | `défensif` | 1,574 | review: merge |
| `mariée` | `marié` | 1,281 | review: merge |
| `citatier` | `citation` | 1,707 | review: merge |
| `tuiler` | `tuile` | 1,434 | review: merge |
| `vins` | `vin` | 1,397 | review: merge |
| `beurette` | `beur` | 1,096 | review: merge |
| `étant` | `être` | 75 | review: merge |
| `déjanter` | `déjanté` | 1,221 | review: merge |
| `ombrager` | `ombragé` | 1,214 | review: merge |
| `civiliser` | `civilisé` | 1,104 | review: merge |
| `persos` | `perso` | 1,042 | review: merge |
| `fêt` | `fête` | 941 | review: merge |
| `privative` | `privatif` | 1,044 | review: merge |
| `oeuvre` | `œuvre` | 1,108 | review: merge |
| `prémice` | `prémices` | 961 | review: merge |
| `gît` | `gîte` | 1,010 | review: merge |
| `désintéresser` | `désintéressé` | 876 | review: merge |
| `étudiante` | `étudiant` | 134 | review: merge |
| `déniveler` | `dénivelé` | 808 | review: merge |
| `féérique` | `féerique` | 864 | review: merge |
| `chevronner` | `chevronné` | 784 | review: merge |
| `surdimensionner` | `surdimensionné` | 770 | review: merge |
| `intersyndical` | `intersyndicale` | 753 | review: merge |
| `desserver` | `desservir` | 724 | review: merge |
| `apr#minor` | `après` | 763 | review: merge |
| `lvoir` | `le` | 724 | review: merge |
| `gousses` | `gousse` | 734 | review: merge |
| `sèche` | `sec` | 732 | review: merge |
| `en-dessous de` | `en dessous de` | 717 | review: merge |
| `tronçonneur` | `tronçonneuse` | 755 | review: merge |
| `collective` | `collectif` | 701 | review: merge |
| `rentré` | `rentrée` | 680 | review: merge |
| `à grand pas` | `à grands pas` | 642 | review: merge |
| `fouettir` | `fouetter` | 705 | review: merge |
| `rillette` | `rillettes` | 714 | review: merge |
| `taup` | `taupe` | 779 | review: merge |
| `franchiser` | `franchisé` | 619 | review: merge |
| `raccourcis` | `raccourci` | 556 | review: merge |
| `girondins` | `girondin` | 639 | review: merge |
| `pompes` | `pompe` | 629 | review: merge |
| `gîtes` | `gîte` | 600 | review: merge |
| `modulair` | `modulaire` | 600 | review: merge |
| `finisre` | `finir` | 634 | review: merge |
| `caduque` | `caduc` | 609 | review: merge |
| `métisser` | `métissé` | 603 | review: merge |
| `pêches` | `pêche` | 559 | review: merge |
| `placé` | `placer` | 616 | review: merge |
| `caissière` | `caissier` | 457 | review: merge |
| `clafouti` | `clafoutis` | 611 | review: merge |
| `nouvelle zélande` | `nouvelle-zélande` | 588 | review: merge |
| `blondinette` | `blondinet` | 481 | review: merge |
| `apostropher` | `apostrophe` | 530 | review: merge |
| `decouverte` | `découverte` | 571 | review: merge |
| `enléver` | `enlever` | 591 | review: merge |
| `présidentielles` | `présidentielle` | 506 | review: merge |
| `cuisin` | `cuisine` | 538 | review: merge |
| `compacts` | `compact` | 513 | review: merge |
| `juive` | `juif` | 567 | review: merge |
| `esthéticienne` | `esthéticien` | 370 | review: merge |
| `airer` | `aire` | 469 | review: merge |
| `diminure` | `diminuer` | 511 | review: merge |
| `corné` | `cornée` | 487 | review: merge |
| `suitele#theft` | `suite` | 375 | review: merge |
| `brodeuse` | `brodeur` | 345 | review: merge |
| `mouch` | `mouche` | 452 | review: merge |
| `aupr` | `auprès` | 507 | review: merge |
| `pointus` | `pointu` | 407 | review: merge |
| `arrondier` | `arrondi` | 455 | review: merge |
| `écolos` | `écolo` | 463 | review: merge |
| `medecine` | `médecine` | 534 | review: merge |
| `masseuse` | `masseur` | 212 | review: merge |
| `maquett` | `maquette` | 474 | review: merge |
| `crié` | `criée` | 381 | review: merge |
| `définissre` | `définir` | 412 | review: merge |
| `bourgeoise` | `bourgeois` | 416 | review: merge |
| `graduer` | `gradué` | 422 | review: merge |
| `chienne` | `chien` | 442 | review: merge |
| `désemparer` | `désemparé` | 433 | review: merge |
| `reconnuer` | `reconnaître` | 384 | review: merge |
| `titans` | `titan` | 435 | review: merge |
| `pays bas` | `pays-bas` | 438 | review: merge |
| `saisi` | `saisir` | 408 | review: merge |
| `jant` | `jante` | 432 | review: merge |
| `ecouter` | `écouter` | 437 | review: merge |
| `tabloïde` | `tabloïd` | 38 | review: merge |
| `patrona` | `patronal` | 429 | review: merge |
| `admise` | `admettre` | 398 | review: merge |
| `croyer` | `croyant` | 388 | review: merge |
| `nacrer` | `nacré` | 423 | review: merge |
| `affiniter` | `affinité` | 394 | review: merge |
| `visons` | `viser` | 402 | review: merge |
| `maquilleuse` | `maquilleur` | 305 | review: merge |
| `chargée` | `chargé` | 375 | review: merge |
| `curative` | `curatif` | 368 | review: merge |
| `decouvert` | `découvrir` | 411 | review: merge |
| `dirhams` | `dirham` | 336 | review: merge |
| `garnisser` | `garnir` | 402 | review: merge |
| `fjords` | `fjord` | 333 | review: merge |
| `renoncer à + infinitif` | `renoncer` | 381 | review: merge |
| `tréfond` | `tréfonds` | 372 | review: merge |
| `crus` | `cru` | 349 | review: merge |
| `cette` | `ce` | 64 | review: merge |
| `docteure` | `docteur` | 336 | review: merge |
| `admis` | `admettre` | 361 | review: merge |
| `baissre` | `baisser` | 326 | review: merge |
| `evêque` | `évêque` | 359 | review: merge |
| `monitrice` | `moniteur` | 339 | review: merge |
| `popelin` | `popeline` | 293 | review: merge |
| `réfléchissre` | `réfléchir` | 364 | review: merge |
| `jetons` | `jeton` | 333 | review: merge |
| `inscrivant` | `inscrire` | 313 | review: merge |
| `gèner` | `gêner` | 297 | review: merge |
| `surpeupler` | `surpeuplé` | 329 | review: merge |
| `fleurire` | `fleurir` | 341 | review: merge |
| `balt` | `balte` | 334 | review: merge |
| `chatoyante` | `chatoyant` | 347 | review: merge |
| `creus` | `creux` | 316 | review: merge |
| `ourse` | `ours` | 322 | review: merge |
| `droire` | `droite` | 341 | review: merge |
| `vielle` | `vieux` | 316 | review: merge |
| `influenceuse` | `influenceur` | 300 | review: merge |
| `épouse` | `époux` | 131 | review: merge |
| `équipée` | `équiper` | 299 | review: merge |
| `brulant` | `brûlant` | 295 | review: merge |
| `décidemment` | `décidément` | 297 | review: merge |
| `règles` | `règle` | 411 | review: merge |
| `citations` | `citation` | 331 | review: merge |
| `gourmandises` | `gourmandise` | 292 | review: merge |
| `amazighe` | `amazigh` | 253 | review: merge |
| `cardiovasculair` | `cardiovasculaire` | 324 | review: merge |
| `découverter` | `découverte` | 303 | review: merge |
| `homologué` | `homologuer` | 220 | review: merge |
| `préfabriquer` | `préfabriqué` | 287 | review: merge |
| `améliorir` | `améliorer` | 293 | review: merge |
| `bailler` | `bâiller` | 292 | review: merge |
| `jeux-concours` | `jeu-concours` | 37 | review: merge |
| `en savoir plus` | `savoir` | 340 | review: merge |
| `gardes` | `garde` | 283 | review: merge |
| `normer` | `normé` | 265 | review: merge |
| `redrer` | `redresser` | 251 | review: merge |
| `levur` | `levure` | 312 | review: merge |
| `centrifugeur` | `centrifugeuse` | 262 | review: merge |
| `serpillère` | `serpillière` | 227 | review: merge |
| `hippi` | `hippie` | 299 | review: merge |
| `hormona` | `hormonal` | 251 | review: merge |
| `féérie` | `féerie` | 268 | review: merge |
| `crépin` | `crépine` | 244 | review: merge |
| `jetoir` | `jeter` | 282 | review: merge |
| `libératrice` | `libérateur` | 280 | review: merge |
| `écrémer` | `écrémé` | 266 | review: merge |
| `abaissir` | `abaisser` | 252 | review: merge |
| `laissez` | `laisser` | 262 | review: merge |
| `mitiger` | `mitigé` | 267 | review: merge |
| `sicilienne` | `sicilien` | 301 | review: merge |
| `filleule` | `filleul` | 241 | review: merge |
| `prédéfinie` | `prédéfini` | 214 | review: merge |
| `évènement` | `événement` | 265 | review: merge |
| `narbonn` | `narbonne` | 288 | review: merge |
| `chancelière` | `chancelier` | 290 | review: merge |
| `crédo` | `credo` | 246 | review: merge |
| `cuillérée` | `cuillerée` | 261 | review: merge |
| `frottir` | `frotter` | 268 | review: merge |
| `recèler` | `receler` | 255 | review: merge |
| `rouquine` | `rouquin` | 255 | review: merge |
| `réfléchissir` | `réfléchir` | 275 | review: merge |
| `crémeur` | `crémeux` | 239 | review: merge |
| `réversibl` | `réversible` | 240 | review: merge |
| `allégrement` | `allègrement` | 230 | review: merge |
| `dinette` | `dînette` | 206 | review: merge |
| `enfournez` | `enfourner` | 236 | review: merge |
| `etretat` | `étretat` | 262 | review: merge |
| `topos` | `topo` | 229 | review: merge |
| `gites` | `gîte` | 191 | review: merge |
| `lapine` | `lapin` | 255 | review: merge |
| `rentree` | `rentrée` | 241 | review: merge |
| `frisotti` | `frisottis` | 290 | review: merge |
| `ayurvédiques` | `ayurvédique` | 239 | review: merge |
| `soufflir` | `souffler` | 247 | review: merge |
| `superhéros` | `super-héros` | 209 | review: merge |
| `vervein` | `verveine` | 220 | review: merge |
| `bienvenir` | `bienvenue` | 229 | review: merge |
| `comparée` | `comparer` | 223 | review: merge |
| `concubine` | `concubin` | 234 | review: merge |
| `guettre` | `guetter` | 208 | review: merge |
| `hongkong` | `hong kong` | 217 | review: merge |
| `chicaner` | `chicane` | 225 | review: merge |
| `pillule` | `pilule` | 277 | review: merge |
| `gifs` | `gif` | 235 | review: merge |
| `tumorale` | `tumoral` | 241 | review: merge |
| `obligatair` | `obligataire` | 213 | review: merge |
| `paliers` | `palier` | 232 | review: merge |
| `connecteurs` | `connecteur` | 208 | review: merge |
| `croyre` | `croire` | 208 | review: merge |
| `goupiller` | `goupille` | 209 | review: merge |
| `orientabl` | `orientable` | 241 | review: merge |
| `torréfiée` | `torréfié` | 217 | review: merge |
| `magasinir` | `magasiner` | 191 | review: merge |
| `spacieu` | `spacieux` | 208 | review: merge |
| `echel` | `échelle` | 186 | review: merge |
| `piques` | `pique` | 202 | review: merge |
| `métabolit` | `métabolite` | 200 | review: merge |
| `tyrolien` | `tyrolienne` | 201 | review: merge |
| `accé` | `accès` | 221 | review: merge |
| `garantier` | `garantir` | 186 | review: merge |
| `patiente` | `patient` | 206 | review: merge |
| `ronder` | `ronde` | 200 | review: merge |
| `etes#career` | `être` | 236 | review: merge |
| `intrépid` | `intrépide` | 156 | review: merge |
| `routards` | `routard` | 183 | review: merge |
| `échancrer` | `échancré` | 177 | review: merge |
| `marqui` | `marquis` | 175 | review: merge |
| `pronostique` | `pronostic` | 190 | review: merge |
| `cuvé` | `cuvée` | 200 | review: merge |
| `pullulent` | `pulluler` | 209 | review: merge |
| `superhéro` | `super-héros` | 148 | review: merge |
| `caneva` | `canevas` | 195 | review: merge |
| `droiter` | `droite` | 190 | review: merge |
| `greffière` | `greffier` | 139 | review: merge |
| `nominative` | `nominatif` | 184 | review: merge |
| `animés` | `animé` | 202 | review: merge |
| `réapparaissent` | `réapparaître` | 198 | review: merge |
| `cadors` | `cador` | 170 | review: merge |
| `lactée` | `lacté` | 247 | review: merge |
| `baronne` | `baron` | 145 | review: merge |
| `dj#flight` | `dj` | 163 | review: merge |
| `mentonnier` | `mentonnière` | 151 | review: merge |
| `allé` | `allée` | 173 | review: merge |
| `enseignements` | `enseignement` | 169 | review: merge |
| `gustative` | `gustatif` | 168 | review: merge |
| `croyoir` | `croyant` | 192 | review: merge |
| `tireux` | `tireuse` | 166 | review: merge |
| `barioler` | `bariolé` | 195 | review: merge |
| `quarks` | `quark` | 157 | review: merge |
| `skiabl` | `skiable` | 193 | review: merge |
| `surexciter` | `surexcité` | 162 | review: merge |
| `rabattir` | `rabattre` | 168 | review: merge |
| `stéphanoise` | `stéphanois` | 169 | review: merge |
| `coquins` | `coquin` | 144 | review: merge |
| `frangine` | `frangin` | 159 | review: merge |
| `stipulre` | `stipuler` | 183 | review: merge |
| `vénère` | `vénérer` | 109 | review: merge |
| `danses` | `danse` | 152 | review: merge |
| `réhausseur` | `rehausseur` | 156 | review: merge |
| `souhaité` | `souhaiter` | 37 | review: merge |
| `zébrer` | `zébré` | 157 | review: merge |
| `basculre` | `basculer` | 158 | review: merge |
| `francai` | `français` | 137 | review: merge |
| `policer` | `policé` | 170 | review: merge |
| `pêche#flight` | `pêche` | 165 | review: merge |
| `vinaigret` | `vinaigrette` | 169 | review: merge |
| `années` | `année` | 155 | review: merge |
| `peni` | `pénis` | 145 | review: merge |
| `périscolair` | `périscolaire` | 158 | review: merge |
| `remblais` | `remblai` | 151 | review: merge |
| `chaudières` | `chaudière` | 180 | review: merge |
| `factur` | `facture` | 147 | review: merge |
| `moulloir` | `mouiller` | 160 | review: merge |
| `ouater` | `ouaté` | 164 | review: merge |
| `pelleteux` | `pelleteuse` | 131 | review: merge |
| `tentatrice` | `tentateur` | 132 | review: merge |
| `associativer` | `associatif` | 147 | review: merge |
| `bits` | `bit` | 147 | review: merge |
| `dessrir` | `desservir` | 149 | review: merge |
| `frima` | `frimas` | 171 | review: merge |
| `communicatier` | `communication` | 145 | review: merge |
| `frotti` | `frottis` | 248 | review: merge |
| `incisive` | `incisif` | 148 | review: merge |
| `rentréer` | `rentrée` | 156 | review: merge |
| `riads` | `riad` | 151 | review: merge |
| `chargee` | `chargé` | 141 | review: merge |
| `déblais` | `déblai` | 143 | review: merge |
| `débouchre` | `déboucher` | 155 | review: merge |
| `informationplus` | `information` | 171 | review: merge |
| `légumineuses` | `légumineuse` | 143 | review: merge |
| `roulir` | `rouler` | 174 | review: merge |
| `scans` | `scan` | 145 | review: merge |
| `étale` | `étal` | 144 | review: merge |
| `communicative` | `communicatif` | 137 | review: merge |
| `corogne` | `la corogne` | 152 | review: merge |
| `orlean` | `orléans` | 110 | review: merge |
| `portative` | `portatif` | 145 | review: merge |
| `pré-vente` | `prévente` | 86 | review: merge |
| `péridural` | `péridurale` | 157 | review: merge |
| `scannant` | `scanner` | 128 | review: merge |
| `surveillante` | `surveillant` | 147 | review: merge |
| `boulett` | `boulette` | 166 | review: merge |
| `educatrice` | `éducateur` | 147 | review: merge |
| `sorti` | `sortie` | 137 | review: merge |
| `subaltern` | `subalterne` | 158 | review: merge |
| `dépenses` | `dépense` | 160 | review: merge |
| `récurent` | `récurrent` | 152 | review: merge |
| `ultramoder` | `ultramoderne` | 136 | review: merge |
| `volont` | `volonté` | 144 | review: merge |
| `épargnir` | `épargner` | 141 | review: merge |
| `epervier` | `épervier` | 156 | review: merge |
| `echangez` | `échanger` | 126 | review: merge |
| `hott` | `hotte` | 151 | review: merge |
| `mémorielle` | `mémoriel` | 161 | review: merge |
| `personnes` | `personne` | 115 | review: merge |
| `synchron` | `synchrone` | 137 | review: merge |
| `exploratrice` | `explorateur` | 119 | review: merge |
| `trésorière` | `trésorier` | 163 | review: merge |
| `équine` | `équin` | 163 | review: merge |
| `attitrer` | `attitré` | 136 | review: merge |
| `avocate` | `avocat` | 142 | review: merge |
| `inoxydabl` | `inoxydable` | 161 | review: merge |
| `pelez` | `peler` | 147 | review: merge |
| `prérempli` | `préremplir` | 46 | review: merge |
| `amaigrissir` | `amaigrissant` | 137 | review: merge |
| `associatives` | `associatif` | 123 | review: merge |
| `moulineau` | `issy-les-moulineaux` | 139 | review: merge |
| `veiner` | `veiné` | 130 | review: merge |
| `adieux` | `adieu` | 155 | review: merge |
| `observir` | `observer` | 142 | review: merge |
| `pétrie` | `pétrir` | 151 | review: merge |
| `lour` | `louer` | 150 | review: merge |
| `rabattuer` | `rabattre` | 129 | review: merge |
| `contre-sens` | `contresens` | 31 | review: merge |
| `faqs` | `faq` | 124 | review: merge |
| `meme#Fem` | `même` | 118 | review: merge |
| `salsifi` | `salsifis` | 127 | review: merge |
| `trancheur` | `trancheuse` | 173 | review: merge |
| `vaporire` | `vaporiser` | 112 | review: merge |
| `faitr` | `faire` | 135 | review: merge |
| `galbée` | `galbé` | 153 | review: merge |
| `photographir` | `photographie` | 127 | review: merge |
| `professeure` | `professeur` | 140 | review: merge |
| `allégere` | `alléger` | 125 | review: merge |
| `bienfaitrice` | `bienfaiteur` | 137 | review: merge |
| `capuch` | `capuche` | 123 | review: merge |
| `derrier` | `derrière` | 157 | review: merge |
| `exorcist` | `exorciste` | 125 | review: merge |
| `maracas` | `maraca` | 129 | review: merge |
| `plusieursplus` | `plusieurs` | 117 | review: merge |
| `adaptés` | `adapté` | 107 | review: merge |
| `définissant` | `définir` | 116 | review: merge |
| `palettes` | `palette` | 127 | review: merge |
| `tarer` | `taré` | 133 | review: merge |
| `tatamis` | `tatami` | 137 | review: merge |
| `certaines` | `certains` | 131 | review: merge |
| `dérègler` | `dérégler` | 129 | review: merge |
| `huns` | `hun` | 130 | review: merge |
| `persien` | `persienne` | 124 | review: merge |
| `péler` | `peler` | 126 | review: merge |
| `aventureuse` | `aventureux` | 124 | review: merge |
| `diffu` | `diffus` | 120 | review: merge |
| `indéfinie` | `indéfini` | 113 | review: merge |
| `lévites` | `lévite` | 123 | review: merge |
| `marécageuse` | `marécageux` | 120 | review: merge |
| `tricoteuse` | `tricoteur` | 153 | review: merge |
| `valaisans` | `valaisan` | 142 | review: merge |
| `boursoufler` | `boursouflé` | 133 | review: merge |
| `déboiter` | `déboîter` | 105 | review: merge |
| `occupir` | `occupant` | 141 | review: merge |
| `placés` | `placer` | 124 | review: merge |
| `presqu’ile` | `presqu'île` | 109 | review: merge |
| `gourmandix` | `gourmandise` | 116 | review: merge |
| `migraines` | `migraine` | 116 | review: merge |
| `soupirir` | `soupirer` | 114 | review: merge |
| `velire` | `velu` | 99 | review: merge |
| `arbusre` | `arbuste` | 126 | review: merge |
| `aïeule` | `aïeul` | 133 | review: merge |
| `cheminir` | `cheminer` | 109 | review: merge |
| `dilure` | `diluer` | 141 | review: merge |
| `escorts` | `escort` | 101 | review: merge |
| `multifonctionnelle` | `multifonctionnel` | 121 | review: merge |
| `plati` | `platine` | 108 | review: merge |
| `polyphénols` | `polyphénol` | 120 | review: merge |
| `poussins` | `poussin` | 118 | review: merge |
| `aillant` | `avoir` | 124 | review: merge |
| `intéressée` | `intéressé` | 110 | review: merge |
| `égo` | `ego` | 122 | review: merge |
| `badian` | `badiane` | 96 | review: merge |
| `blablas` | `blabla` | 106 | review: merge |
| `dragé` | `dragée` | 125 | review: merge |
| `equipés` | `équiper` | 135 | review: merge |
| `liberticides` | `liberticide` | 111 | review: merge |
| `préfigurent` | `préfigurer` | 122 | review: merge |
| `émergeant` | `émergent` | 117 | review: merge |
| `couteus` | `coûteux` | 116 | review: merge |
| `crouton` | `croûton` | 125 | review: merge |
| `luminair` | `luminaire` | 138 | review: merge |
| `onctueu` | `onctueux` | 116 | review: merge |
| `relooké` | `relooker` | 106 | review: merge |
| `ripoux` | `ripou` | 102 | review: merge |
| `veinards` | `veinard` | 104 | review: merge |
| `viscérale` | `viscéral` | 116 | review: merge |
| `mamel` | `mamelle` | 112 | review: merge |
| `m’ir` | `me` | 118 | review: merge |
| `remastériser` | `remasteriser` | 73 | review: merge |
| `solenneller` | `solennel` | 127 | review: merge |
| `vergetures` | `vergeture` | 106 | review: merge |
| `burnou` | `burnous` | 77 | review: merge |
| `cherie` | `chéri` | 141 | review: merge |
| `comtoise` | `comtois` | 98 | review: merge |
| `enlevement` | `enlèvement` | 92 | review: merge |
| `matricielle` | `matriciel` | 119 | review: merge |
| `parais` | `paraître` | 98 | review: merge |
| `raies` | `raie` | 121 | review: merge |
| `rési` | `résine` | 103 | review: merge |
| `templat` | `template` | 115 | review: merge |
| `usuelle` | `usuel` | 118 | review: merge |
| `coordonnees` | `coordonnée` | 128 | review: merge |
| `devancière` | `devancier` | 125 | review: merge |
| `marbriers` | `marbrier` | 73 | review: merge |
| `matre` | `mater` | 98 | review: merge |
| `naturist` | `naturiste` | 95 | review: merge |
| `normander` | `normand` | 115 | review: merge |
| `saignir` | `saignant` | 111 | review: merge |
| `substituir` | `substituer` | 112 | review: merge |
| `torsades` | `torsade` | 103 | review: merge |
| `abrupts` | `abrupt` | 108 | review: merge |
| `gares` | `gare` | 109 | review: merge |
| `préjugent` | `préjuger` | 107 | review: merge |
| `rangements` | `rangement` | 104 | review: merge |
| `denré` | `denrée` | 102 | review: merge |
| `economi` | `économie` | 116 | review: merge |
| `ingénir` | `ingénu` | 114 | review: merge |
| `phénoliques` | `phénolique` | 105 | review: merge |
| `récollets` | `récollet` | 91 | review: merge |
| `superposir` | `superposer` | 118 | review: merge |
| `taillir` | `tailler` | 107 | review: merge |
| `trônre` | `trôner` | 107 | review: merge |
| `utilisee` | `utiliser` | 114 | review: merge |
| `congrue` | `congru` | 101 | review: merge |
| `dahlias` | `dahlia` | 129 | review: merge |
| `imbécilité` | `imbécillité` | 101 | review: merge |
| `millennials` | `millennial` | 99 | review: merge |
| `ressrir` | `resservir` | 92 | review: merge |
| `étourdis` | `étourdi` | 104 | review: merge |
| `automatisant` | `automatiser` | 95 | review: merge |
| `grimpanter` | `grimpant` | 85 | review: merge |
| `inger` | `ingérer` | 88 | review: merge |
| `invisibles` | `invisible` | 86 | review: merge |
| `juteur` | `juteux` | 97 | review: merge |
| `pluriannuelle` | `pluriannuel` | 122 | review: merge |
| `renait` | `renaître` | 102 | review: merge |
| `téléphon` | `téléphone` | 127 | review: merge |
| `éjacule` | `éjaculer` | 84 | review: merge |
| `absente` | `absent` | 106 | review: merge |
| `amenuire` | `amenuiser` | 107 | review: merge |
| `batail` | `bataille` | 104 | review: merge |
| `contiguë` | `contigu` | 88 | review: merge |
| `flânere` | `flâner` | 103 | review: merge |
| `fouil` | `fouille` | 107 | review: merge |
| `grenadiers` | `grenadier` | 163 | review: merge |
| `langoustin` | `langoustine` | 93 | review: merge |
| `perduer` | `perdre` | 111 | review: merge |
| `spa#Masc` | `spa` | 104 | review: merge |
| `vinyles` | `vinyle` | 100 | review: merge |
| `xanthan` | `xanthane` | 95 | review: merge |
| `écrivaine` | `écrivain` | 110 | review: merge |
| `allumir` | `allumer` | 91 | review: merge |
| `amene` | `amener` | 88 | review: merge |
| `anémo` | `anémone` | 105 | review: merge |
| `bobos` | `bobo` | 105 | review: merge |
| `congèler` | `congeler` | 102 | review: merge |
| `costumière` | `costumier` | 91 | review: merge |
| `côter` | `côté` | 94 | review: merge |
| `démonstratrice` | `démonstrateur` | 119 | review: merge |
| `gélatin` | `gélatine` | 122 | review: merge |
| `hydratir` | `hydratant` | 100 | review: merge |
| `institut national de la santé` | `inserm` | 114 | review: merge |
| `phantasme` | `fantasme` | 100 | review: merge |
| `succursa` | `succursale` | 118 | review: merge |
| `taill` | `taille` | 101 | review: merge |
| `pétrire` | `pétrir` | 88 | review: merge |
| `reconnaitrez` | `reconnaître` | 109 | review: merge |
| `rieuser` | `rieur` | 120 | review: merge |
| `surprire` | `surprendre` | 86 | review: merge |
| `vignerir` | `vigneron` | 97 | review: merge |
| `boosté` | `booster` | 107 | review: merge |
| `greffiers` | `greffier` | 92 | review: merge |
| `instinctive` | `instinctif` | 92 | review: merge |
| `introvertir` | `introverti` | 81 | review: merge |
| `p’tits` | `petit` | 109 | review: merge |
| `rayur` | `rayure` | 108 | review: merge |
| `égaier` | `égayer` | 96 | review: merge |
| `accruer` | `accru` | 93 | review: merge |
| `dynamire` | `dynamite` | 96 | review: merge |
| `dénoyautée` | `dénoyauter` | 97 | review: merge |
| `ficheses` | `fiche` | 87 | review: merge |
| `jacobine` | `jacobin` | 80 | review: merge |
| `lesbienner` | `lesbienne` | 75 | review: merge |
| `mard` | `marde` | 102 | review: merge |
| `replays` | `replay` | 73 | review: merge |
| `sociale` | `social` | 87 | review: merge |
| `absorbir` | `absorbant` | 93 | review: merge |
| `borme` | `bormes-les-mimosas` | 111 | review: merge |
| `cocus` | `cocu` | 116 | review: merge |
| `compulsions` | `compulsion` | 114 | review: merge |
| `dirigeir` | `dirigeant` | 94 | review: merge |
| `désintègre` | `désintégrer` | 86 | review: merge |
| `etudiez` | `étudier` | 97 | review: merge |
| `golems` | `golem` | 74 | review: merge |
| `impayés` | `impayé` | 101 | review: merge |
| `obtu` | `obtus` | 92 | review: merge |
| `pavoi` | `pavois` | 72 | review: merge |
| `procédurale` | `procédural` | 92 | review: merge |
| `retirir` | `retirer` | 89 | review: merge |
| `sauterne` | `sauternes` | 93 | review: merge |
| `serieus` | `sérieux` | 91 | review: merge |
| `verrues` | `verrue` | 116 | review: merge |
| `épicée` | `épicé` | 82 | review: merge |
| `éuro` | `euro` | 97 | review: merge |
| `apres#lawyer` | `après` | 91 | review: merge |
| `bouti` | `boutis` | 101 | review: merge |
| `désagrègeir` | `désagréger` | 95 | review: merge |
| `ermit` | `ermite` | 106 | review: merge |
| `gaillards` | `gaillard` | 90 | review: merge |
| `goulument` | `goulûment` | 86 | review: merge |
| `motivir` | `motivant` | 84 | review: merge |
| `performanter` | `performant` | 95 | review: merge |
| `réapparaire` | `réapparaître` | 103 | review: merge |
| `sympatiqu` | `sympathique` | 85 | review: merge |
| `commandé` | `commander` | 81 | review: merge |
| `commencant` | `commencer` | 85 | review: merge |
| `dilatre` | `dilater` | 88 | review: merge |
| `doctrina` | `doctrinal` | 96 | review: merge |
| `gaufres` | `gaufre` | 106 | review: merge |
| `habitan` | `habitant` | 76 | review: merge |
| `nigérienn` | `nigérien` | 90 | review: merge |
| `présidentdirecteur` | `président-directeur` | 94 | review: merge |
| `préétablie` | `préétabli` | 75 | review: merge |
| `pulpeur` | `pulpeux` | 80 | review: merge |
| `sixtie#Masc` | `sixties` | 87 | review: merge |
| `éxistant` | `existant` | 82 | review: merge |
| `amortier` | `amortir` | 79 | review: merge |
| `couplr` | `coupler` | 100 | review: merge |
| `graphismes` | `graphisme` | 86 | review: merge |
| `insoumire` | `insoumis` | 66 | review: merge |
| `métamorphoses` | `métamorphose` | 78 | review: merge |
| `sauc` | `sauce` | 95 | review: merge |
| `téléphones` | `téléphone` | 108 | review: merge |
| `vermicel` | `vermicelle` | 66 | review: merge |
| `abdique` | `abdiquer` | 92 | review: merge |
| `basculanter` | `basculant` | 76 | review: merge |
| `coursvoir` | `cours` | 85 | review: merge |
| `cuvett` | `cuvette` | 93 | review: merge |
| `enième` | `énième` | 83 | review: merge |
| `feutrée` | `feutré` | 96 | review: merge |
| `gachi` | `gâchis` | 72 | review: merge |
| `lotions` | `lotion` | 79 | review: merge |
| `masses` | `masse` | 72 | review: merge |
| `normative` | `normatif` | 66 | review: merge |
| `ouvrez` | `ouvrir` | 86 | review: merge |
| `paranormale` | `paranormal` | 85 | review: merge |
| `skinheads` | `skinhead` | 91 | review: merge |
| `tapissir` | `tapisser` | 75 | review: merge |
| `appenti` | `appentis` | 92 | review: merge |
| `chanoin` | `chanoine` | 86 | review: merge |
| `descender` | `descendre` | 87 | review: merge |
| `dupliqué` | `dupliquer` | 82 | review: merge |
| `neurologiques` | `neurologique` | 74 | review: merge |
| `pochés` | `poché` | 78 | review: merge |
| `rectifieuses` | `rectifieuse` | 99 | review: merge |
| `sardines` | `sardine` | 84 | review: merge |
| `sertier` | `sertir` | 83 | review: merge |
| `sécrèter` | `sécréter` | 81 | review: merge |
| `transverses` | `transverse` | 78 | review: merge |
| `alambiquer` | `alambiqué` | 81 | review: merge |
| `articulant` | `articuler` | 69 | review: merge |
| `cachee` | `caché` | 68 | review: merge |
| `discordante` | `discordant` | 85 | review: merge |
| `enculee` | `enculé` | 67 | review: merge |
| `estampil` | `estampille` | 88 | review: merge |
| `luciol` | `luciole` | 63 | review: merge |
| `légumineuse#Masc` | `légumineuse` | 82 | review: merge |
| `menagere` | `ménagère` | 81 | review: merge |
| `médicosocial` | `médico-social` | 80 | review: merge |
| `primitiv` | `primitif` | 89 | review: merge |
| `prêteux` | `prêteur` | 89 | review: merge |
| `revêtemendre` | `revêtement` | 121 | review: merge |
| `socs` | `soc` | 60 | review: merge |
| `unipersonnelle` | `unipersonnel` | 82 | review: merge |
| `visiteuse` | `visiteur` | 72 | review: merge |
| `accrue` | `accru` | 92 | review: merge |
| `arrondettre` | `arrondi` | 80 | review: merge |
| `arrondre` | `arrondir` | 64 | review: merge |
| `assortis` | `assorti` | 68 | review: merge |
| `autostop` | `auto-stop` | 78 | review: merge |
| `biocid` | `biocide` | 84 | review: merge |
| `calédonienne` | `calédonien` | 69 | review: merge |
| `clignotent` | `clignoter` | 77 | review: merge |
| `compoté` | `compotée` | 68 | review: merge |
| `débouchés` | `débouché` | 90 | review: merge |
| `dénie` | `dénier` | 71 | review: merge |
| `dépaysir` | `dépaysant` | 104 | review: merge |
| `finit` | `finir` | 73 | review: merge |
| `garous` | `loup-garou` | 89 | review: merge |
| `inconnir` | `inconnu` | 109 | review: merge |
| `mixant` | `mixer` | 80 | review: merge |
| `onctueuse` | `onctueux` | 98 | review: merge |
| `pailli` | `paillis` | 77 | review: merge |
| `pédigré` | `pedigree` | 64 | review: merge |
| `quesadillas` | `quesadilla` | 75 | review: merge |
| `spasmes` | `spasme` | 82 | review: merge |
| `stri` | `strie` | 76 | review: merge |
| `abandonnée` | `abandonné` | 73 | review: merge |
| `affinit` | `affinité` | 83 | review: merge |
| `bué` | `buée` | 69 | review: merge |
| `cagn` | `cagnes-sur-mer` | 64 | review: merge |
| `convention collective` | `convention` | 74 | review: merge |
| `enquêtrice` | `enquêteur` | 80 | review: merge |
| `gicle` | `gicler` | 73 | review: merge |
| `grapiller` | `grappiller` | 73 | review: merge |
| `génitrice` | `géniteur` | 86 | review: merge |
| `lascars` | `lascar` | 68 | review: merge |
| `liégeoise` | `liégeois` | 90 | review: merge |
| `pygmé` | `pygmée` | 84 | review: merge |
| `pêc` | `pêche` | 66 | review: merge |
| `rebus` | `rébus` | 82 | review: merge |
| `recoper` | `recopier` | 76 | review: merge |
| `revalorisé` | `revaloriser` | 74 | review: merge |
| `virtuos` | `virtuose` | 78 | review: merge |
| `échevine` | `échevin` | 75 | review: merge |
| `éro` | `éros` | 59 | review: merge |
| `établissementsplus` | `établissement` | 81 | review: merge |
| `étincelanter` | `étincelant` | 71 | review: merge |
| `anémones` | `anémone` | 79 | review: merge |
| `blottre` | `blottir` | 70 | review: merge |
| `crispe` | `crisper` | 79 | review: merge |
| `desdits` | `ledit` | 69 | review: merge |
| `dâautre` | `autre` | 81 | review: merge |
| `entrepris` | `entreprise` | 72 | review: merge |
| `immunodéprimés` | `immunodéprimé` | 70 | review: merge |
| `jacuzzis` | `jacuzzi` | 93 | review: merge |
| `jaimerai` | `aimer` | 71 | review: merge |
| `renconte` | `rencontre` | 63 | review: merge |
| `repus` | `repu` | 74 | review: merge |
| `vitico` | `viticole` | 87 | review: merge |
| `ahurissante` | `ahurissant` | 64 | review: merge |
| `arrier` | `arrière` | 81 | review: merge |
| `ballotins` | `ballotin` | 74 | review: merge |
| `cd#flight` | `cd` | 68 | review: merge |
| `fiduciair` | `fiduciaire` | 64 | review: merge |
| `grassouillette` | `grassouillet` | 57 | review: merge |
| `loggias` | `loggia` | 79 | review: merge |
| `louons` | `louer` | 68 | review: merge |
| `marjolain` | `marjolaine` | 74 | review: merge |
| `nachos` | `nacho` | 86 | review: merge |
| `ondulir` | `onduler` | 72 | review: merge |
| `orgas` | `orga` | 74 | review: merge |
| `paléontologues` | `paléontologue` | 82 | review: merge |
| `prébudgétair` | `prébudgétaire` | 79 | review: merge |
| `stori` | `story` | 71 | review: merge |
| `éclaireuse` | `éclaireur` | 73 | review: merge |
| `écrue` | `écru` | 81 | review: merge |
| `étes` | `être` | 71 | review: merge |
| `crocheteuse` | `crocheteur` | 76 | review: merge |
| `définissir` | `définir` | 66 | review: merge |
| `fleurisser` | `fleurir` | 70 | review: merge |
| `huissière` | `huissier` | 48 | review: merge |
| `prer` | `pré` | 65 | review: merge |
| `règ` | `règle` | 72 | review: merge |
| `sodomisee` | `sodomiser` | 80 | review: merge |
| `testeuse` | `testeur` | 75 | review: merge |
| `trotinette` | `trottinette` | 103 | review: merge |
| `viennoiserir` | `viennoiserie` | 87 | review: merge |
| `admirir` | `admirer` | 77 | review: merge |
| `ambigü` | `ambigu` | 85 | review: merge |
| `aristocrat` | `aristocrate` | 67 | review: merge |
| `atlant` | `atlante` | 87 | review: merge |
| `automotrice` | `automoteur` | 67 | review: merge |
| `bolognaiser` | `bolognais` | 57 | review: merge |
| `claustre` | `claustra` | 75 | review: merge |
| `condamnés` | `condamné` | 71 | review: merge |
| `cylindré` | `cylindrée` | 77 | review: merge |
| `diseux` | `diseur` | 79 | review: merge |
| `fréquente` | `fréquent` | 63 | review: merge |
| `lolos` | `lolo` | 74 | review: merge |
| `ondule` | `onduler` | 77 | review: merge |
| `patatra` | `patatras` | 71 | review: merge |
| `pentues` | `pentu` | 79 | review: merge |
| `personnalit` | `personnalité` | 64 | review: merge |
| `replis` | `repli` | 68 | review: merge |
| `repétition` | `répétition` | 69 | review: merge |
| `réparties` | `répartir` | 86 | review: merge |
| `sponsorisant` | `sponsoriser` | 55 | review: merge |
| `accroupier` | `accroupir` | 62 | review: merge |
| `caducs` | `caduc` | 68 | review: merge |
| `cannoise` | `cannois` | 70 | review: merge |
| `dhuile` | `huile` | 70 | review: merge |
| `donzel` | `donzelle` | 96 | review: merge |
| `giroll` | `girolle` | 60 | review: merge |
| `installateurs` | `installateur` | 90 | review: merge |
| `interstitielle` | `interstitiel` | 102 | review: merge |
| `libertain` | `libertin` | 54 | review: merge |
| `lionceaux` | `lionceau` | 74 | review: merge |
| `moribonde` | `moribond` | 63 | review: merge |
| `muset` | `musette` | 72 | review: merge |
| `osmosée` | `osmosé` | 82 | review: merge |
| `préparatif` | `préparatifs` | 81 | review: merge |
| `réintroduir` | `réintroduire` | 82 | review: merge |
| `socialos` | `socialo` | 83 | review: merge |
| `animée` | `animé` | 77 | review: merge |
| `caracole` | `caracoler` | 67 | review: merge |
| `carrelée` | `carreler` | 62 | review: merge |
| `charmeux` | `charmeur` | 78 | review: merge |
| `clop` | `clope` | 68 | review: merge |
| `deauvil` | `deauville` | 48 | review: merge |
| `enculée` | `enculé` | 51 | review: merge |
| `enrobés` | `enrobé` | 63 | review: merge |
| `faitière` | `faîtière` | 63 | review: merge |
| `grondant` | `gronder` | 72 | review: merge |
| `gueter` | `guetter` | 83 | review: merge |
| `irriguent` | `irriguer` | 64 | review: merge |
| `jouxtent` | `jouxter` | 68 | review: merge |
| `joysticks` | `joystick` | 80 | review: merge |
| `mariale` | `marial` | 61 | review: merge |
| `niqu` | `niquer` | 80 | review: merge |
| `nont` | `avoir` | 59 | review: merge |
| `poigné` | `poignée` | 64 | review: merge |
| `reclame` | `réclamer` | 69 | review: merge |
| `revolte` | `révolte` | 64 | review: merge |
| `serpentir` | `serpenter` | 84 | review: merge |
| `sulfat` | `sulfate` | 67 | review: merge |
| `écossaise` | `écossais` | 59 | review: merge |
| `anesse` | `ânesse` | 66 | review: merge |
| `attendrendre` | `attendrir` | 72 | review: merge |
| `automa` | `automate` | 70 | review: merge |
| `bann` | `banne` | 61 | review: merge |
| `brassards` | `brassard` | 67 | review: merge |
| `calamin` | `calamine` | 67 | review: merge |
| `caus` | `cause` | 63 | review: merge |
| `cheffe` | `chef` | 69 | review: merge |
| `chôse` | `chose` | 51 | review: merge |
| `convaincus` | `convaincu` | 80 | review: merge |
| `danalyse` | `analyse` | 59 | review: merge |
| `decharge` | `décharge` | 74 | review: merge |
| `digitales` | `digital` | 64 | review: merge |
| `décaféiner` | `décaféiné` | 98 | review: merge |
| `décoratrice` | `décorateur` | 61 | review: merge |
| `fourchir` | `fourchu` | 90 | review: merge |
| `harmonis` | `harmoniser` | 67 | review: merge |
| `hauturière` | `hauturier` | 54 | review: merge |
| `liminair` | `liminaire` | 82 | review: merge |
| `moé` | `moi` | 163 | review: merge |
| `nervur` | `nervure` | 65 | review: merge |
| `océa` | `océane` | 80 | review: merge |
| `pousset` | `poussette` | 61 | review: merge |
| `psaumes` | `psaume` | 80 | review: merge |
| `soudeuse` | `soudeur` | 56 | review: merge |
| `juvénil` | `juvénile` | 179 | review: merge |
| `barcelona` | `barcelone` | 659 | review: merge |
| `etoit` | `être` | 591 | review: merge |
| `flyers` | `flyer` | 278 | review: merge |
| `polynome` | `polynôme` | 233 | review: merge |
| `aviv` | `tel-aviv` | 196 | review: merge |
| `suppr` | `supprimer` | 196 | review: merge |
| `aiant` | `avoir` | 185 | review: merge |
| `vaison` | `vaison-la-romaine` | 169 | review: merge |
| `etoient` | `être` | 160 | review: merge |
| `dechets` | `déchet` | 145 | review: merge |
| `eurprix` | `prix` | 133 | review: merge |
| `nha` | `nha trang` | 122 | review: merge |
| `hevea` | `hévéa` | 121 | review: merge |
| `tems` | `temps` | 118 | review: merge |
| `parallelogramme` | `parallélogramme` | 113 | review: merge |
| `brevin` | `saint-brevin-les-pins` | 102 | review: merge |
| `faisoit` | `faire` | 102 | review: merge |
| `megastore` | `mégastore` | 102 | review: merge |
| `tzar` | `tsar` | 89 | review: merge |
| `contes` | `conte` | 86 | review: merge |
| `estiméelivraison` | `livraison` | 85 | review: merge |
| `demoiseller` | `demoiselle` | 84 | review: merge |
| `cinémale` | `cinéma` | 83 | review: merge |
| `forets` | `forêt` | 82 | review: merge |
| `hères` | `saint-martin-d'hères` | 81 | review: merge |
| `rheu` | `le rheu` | 81 | review: merge |
| `fransaskoi` | `fransaskois` | 80 | review: merge |
| `rollers` | `roller` | 80 | review: merge |
| `partages` | `partage` | 78 | review: merge |
| `saharienn` | `saharien` | 77 | review: merge |
| `valmer` | `la croix-valmer` | 77 | review: merge |
| `cumulu` | `cumulus` | 76 | review: merge |
| `aprez` | `après` | 75 | review: merge |
| `autonomist` | `autonomiste` | 73 | review: merge |
| `généralisr` | `généraliser` | 73 | review: merge |
| `rivets` | `rivet` | 73 | review: merge |
| `diffur` | `diffuser` | 72 | review: merge |
| `entêt` | `en-tête` | 72 | review: merge |
| `programmatiqu` | `programmatique` | 72 | review: merge |
| `consider` | `considérer` | 71 | review: merge |
| `seigneuri` | `seigneurie` | 71 | review: merge |
| `asphyxiér` | `asphyxier` | 70 | review: merge |
| `escamotabl` | `escamotable` | 70 | review: merge |
| `pyral` | `pyrale` | 70 | review: merge |
| `traçabl` | `traçable` | 70 | review: merge |
| `catégoriell` | `catégoriel` | 69 | review: merge |
| `croqueux` | `croqueur` | 69 | review: merge |
| `fantomatiqu` | `fantomatique` | 69 | review: merge |
| `fauniqu` | `faunique` | 69 | review: merge |
| `févrierplu` | `février` | 69 | review: merge |
| `photovoltaiqu` | `photovoltaïque` | 69 | review: merge |
| `pré-existant` | `préexistant` | 69 | review: merge |
| `rougissr` | `rougir` | 69 | review: merge |
| `ci-joints` | `ci-joint` | 68 | review: merge |
| `coeur` | `cœur` | 68 | review: merge |
| `exécutabl` | `exécutable` | 68 | review: merge |
| `pré-ados` | `pré-ado` | 68 | review: merge |
| `trépa` | `trépas` | 68 | review: merge |
| `comdie` | `comédie` | 67 | review: merge |
| `démordr` | `démordre` | 67 | review: merge |
| `nosocomia` | `nosocomial` | 67 | review: merge |
| `ornithologiqu` | `ornithologique` | 67 | review: merge |
| `orthoptist` | `orthoptiste` | 67 | review: merge |
| `épidémiologist` | `épidémiologiste` | 67 | review: merge |
| `agit-là` | `agir` | 66 | review: merge |
| `anticycloniqu` | `anticyclonique` | 66 | review: merge |
| `entrecroisentr` | `entrecroiser` | 66 | review: merge |
| `lagu` | `lagune` | 66 | review: merge |
| `martienn` | `martien` | 66 | review: merge |
| `romeu` | `font-romeu` | 66 | review: merge |
| `tonnell` | `tonnelle` | 66 | review: merge |
| `banyan` | `banian` | 65 | review: merge |
| `freudienn` | `freudien` | 65 | review: merge |
| `mi-longues` | `mi-long` | 65 | review: merge |
| `ogms` | `ogm` | 65 | review: merge |
| `périgé` | `périgée` | 65 | review: merge |
| `tonnein` | `tonneins` | 65 | review: merge |
| `collég` | `collège` | 64 | review: merge |
| `herbicid` | `herbicide` | 64 | review: merge |
| `indo-européenne` | `indo-européen` | 64 | review: merge |
| `officinau` | `officinal` | 64 | review: merge |
| `polyglot` | `polyglotte` | 64 | review: merge |
| `rillett` | `rillettes` | 64 | review: merge |
| `smartwatche` | `smartwatch` | 64 | review: merge |
| `bouclett` | `bouclette` | 63 | review: merge |
| `endémi` | `endémie` | 63 | review: merge |
| `expertstout` | `expert` | 63 | review: merge |
| `exposition-vent` | `exposition-vente` | 63 | review: merge |
| `longilign` | `longiligne` | 63 | review: merge |
| `magouil` | `magouille` | 63 | review: merge |
| `vuesil` | `vue` | 63 | review: merge |
| `œnologu` | `œnologue` | 63 | review: merge |
| `gustativ` | `gustatif` | 62 | review: merge |
| `intramuro` | `intra-muros` | 62 | review: merge |
| `merinos` | `mérinos` | 62 | review: merge |
| `mesurabl` | `mesurable` | 62 | review: merge |
| `obscurcitr` | `obscurcir` | 62 | review: merge |
| `patrouil` | `patrouille` | 62 | review: merge |
| `villégiatur` | `villégiature` | 62 | review: merge |
| `bowls` | `bowl` | 61 | review: merge |
| `marques-page` | `marque-page` | 61 | review: merge |
| `plusouvrir` | `ouvrir` | 61 | review: merge |
| `receveux` | `receveur` | 61 | review: merge |
| `électromécaniqu` | `électromécanique` | 61 | review: merge |
| `camions-citerne` | `camion-citerne` | 60 | review: merge |
| `chélidoin` | `chélidoine` | 60 | review: merge |
| `clayes-sous-boi` | `clayes-sous-bois` | 60 | review: merge |
| `cotons-tige` | `coton-tige` | 60 | review: merge |
| `exécutab` | `exécutable` | 60 | review: merge |
| `incommensurabl` | `incommensurable` | 60 | review: merge |
| `judéo-chrétienn` | `judéo-chrétien` | 60 | review: merge |
| `lasagn` | `lasagne` | 60 | review: merge |
| `mélanocyt` | `mélanocyte` | 60 | review: merge |
| `percal` | `percale` | 60 | review: merge |
| `soutan` | `soutane` | 60 | review: merge |
| `stéarat` | `stéarate` | 60 | review: merge |
| `tout-petits` | `tout-petit` | 60 | review: merge |
| `anti-racist` | `antiraciste` | 59 | review: merge |
| `auto-bronzant` | `autobronzant` | 59 | review: merge |
| `chromosomiqu` | `chromosomique` | 59 | review: merge |
| `entrées-sorti` | `entrée-sortie` | 59 | review: merge |
| `finissants` | `finissant` | 59 | review: merge |
| `hors-normes` | `hors norme` | 59 | review: merge |
| `impriméeà` | `imprimé` | 59 | review: merge |
| `lausannoi` | `lausannois` | 59 | review: merge |
| `mi-durs` | `mi-dur` | 59 | review: merge |
| `multi-plateformes` | `multiplateforme` | 59 | review: merge |
| `pourceal` | `pourceau` | 59 | review: merge |
| `taxabl` | `taxable` | 59 | review: merge |
| `tout-en-un#theft` | `tout-en-un` | 59 | review: merge |
| `trois-pièce` | `trois-pièces` | 59 | review: merge |
| `citoyen-ne-s` | `citoyen` | 58 | review: merge |
| `crève-coeur` | `crève-cœur` | 58 | review: merge |
| `kezako` | `kézako` | 58 | review: merge |
| `liquoreu` | `liquoreux` | 58 | review: merge |
| `multi-couch` | `multicouche` | 58 | review: merge |
| `photoréalist` | `photoréaliste` | 58 | review: merge |
| `portoit` | `porter` | 58 | review: merge |
| `psys` | `psy` | 58 | review: merge |
| `rétrécitr` | `rétrécir` | 58 | review: merge |
| `tats-uni` | `états-unis` | 58 | review: merge |
| `tresx` | `tresse` | 58 | review: merge |
| `viennoiseries` | `viennoiserie` | 58 | review: merge |
| `élu-es` | `élu` | 58 | review: merge |
| `aérothermi` | `aérothermie` | 57 | review: merge |
| `brestoise` | `brestois` | 57 | review: merge |
| `chandell` | `chandelle` | 57 | review: merge |
| `congressist` | `congressiste` | 57 | review: merge |
| `enfichabl` | `enfichable` | 57 | review: merge |
| `envoia` | `envoyer` | 57 | review: merge |
| `equilibré` | `équilibré` | 57 | review: merge |
| `heroine` | `héroïne` | 57 | review: merge |
| `loupes` | `loupe` | 57 | review: merge |
| `macro-économiques` | `macroéconomique` | 57 | review: merge |
| `maîtres-nageur` | `maître-nageur` | 57 | review: merge |
| `mi-lourds` | `mi-lourd` | 57 | review: merge |
| `murmur` | `murmure` | 57 | review: merge |
| `neanmoin` | `néanmoins` | 57 | review: merge |
| `newfoundland` | `terre-neuve` | 57 | review: merge |
| `orthopédist` | `orthopédiste` | 57 | review: merge |
| `paramédicau` | `paramédical` | 57 | review: merge |
| `portes-fenêtres` | `porte-fenêtre` | 57 | review: merge |
| `sigles` | `sigle` | 57 | review: merge |
| `st-jean-sur-richelieu` | `saint-jean-sur-richelieu` | 57 | review: merge |
| `anti-rouil` | `antirouille` | 56 | review: merge |
| `cancérigèn` | `cancérigène` | 56 | review: merge |
| `celcius` | `celsius` | 56 | review: merge |
| `chutes` | `chute` | 56 | review: merge |
| `contre-productiv` | `contre-productif` | 56 | review: merge |
| `différentsplu` | `différent` | 56 | review: merge |
| `député-e-s` | `député` | 56 | review: merge |
| `echangist` | `échangiste` | 56 | review: merge |
| `inclusr` | `inclure` | 56 | review: merge |
| `maitres` | `maître` | 56 | review: merge |
| `mamas` | `mama` | 56 | review: merge |
| `playoff` | `play-off` | 53 | review: merge |
| `leaders` | `leader` | 411 | review: merge |
| `aires` | `buenos aires` | 392 | review: merge |
| `posée` | `poser` | 298 | review: merge |
| `types` | `type` | 254 | review: merge |
| `dechet` | `déchet` | 234 | review: merge |
| `coteaux` | `coteau` | 139 | review: merge |
| `pretre` | `prêtre` | 113 | review: merge |
| `secu` | `sécu` | 108 | review: merge |
| `debavarder` | `bavarder` | 106 | review: merge |
| `datacentre` | `datacenter` | 94 | review: merge |
| `parascolaires` | `parascolaire` | 90 | review: merge |
| `tarifspour` | `tarif` | 90 | review: merge |
| `pié` | `pied` | 87 | review: merge |
| `resemer` | `ressemer` | 23 | review: merge |
| `traine` | `traîne` | 86 | review: merge |
| `produitvoir` | `produit` | 85 | review: merge |
| `burkinabés` | `burkinabè` | 83 | review: merge |
| `nautiques` | `nautique` | 83 | review: merge |
| `exigent` | `exigeant` | 82 | review: merge |
| `grenouiller` | `grenouillère` | 82 | review: merge |
| `pouvoit` | `pouvoir` | 82 | review: merge |
| `bisoussupprimer` | `bisou` | 79 | review: merge |
| `hydratre` | `hydratant` | 79 | review: merge |
| `ravioles` | `raviole` | 76 | review: merge |
| `fonctionsplus` | `fonction` | 75 | review: merge |
| `sculptrice` | `sculpteur` | 75 | review: merge |
| `balleri` | `ballerine` | 74 | review: merge |
| `lutine` | `lutin` | 74 | review: merge |
| `pivotir` | `pivoter` | 74 | review: merge |
| `nivel` | `niveler` | 73 | review: merge |
| `polymères` | `polymère` | 73 | review: merge |
| `azimuts` | `azimut` | 72 | review: merge |
| `diatomées` | `diatomée` | 72 | review: merge |
| `redécouverter` | `redécouverte` | 72 | review: merge |
| `déontologiques` | `déontologique` | 71 | review: merge |
| `lexposition` | `exposition` | 71 | review: merge |
| `realis` | `réaliser` | 71 | review: merge |
| `rochel` | `la rochelle` | 71 | review: merge |
| `vingts` | `vingt` | 71 | review: merge |
| `conquete` | `conquête` | 70 | review: merge |
| `frottre` | `frotter` | 70 | review: merge |
| `partum` | `post-partum` | 70 | review: merge |
| `préfinancé` | `préfinancer` | 70 | review: merge |
| `versatil` | `versatile` | 70 | review: merge |
| `biosourcée` | `biosourcé` | 69 | review: merge |
| `préfigurir` | `préfigurer` | 69 | review: merge |
| `drus` | `dru` | 68 | review: merge |
| `groupir` | `grouper` | 68 | review: merge |
| `rosett` | `rosette` | 68 | review: merge |
| `vaudoiser` | `vaudois` | 68 | review: merge |
| `bavarde` | `bavard` | 67 | review: merge |
| `bulletins` | `bulletin` | 67 | review: merge |
| `enfants` | `enfant` | 67 | review: merge |
| `fient` | `fiente` | 67 | review: merge |
| `herpe` | `herpès` | 67 | review: merge |
| `larmée` | `armée` | 67 | review: merge |
| `patineuse` | `patineur` | 67 | review: merge |
| `afterworks` | `afterwork` | 66 | review: merge |
| `baissant` | `baisser` | 66 | review: merge |
| `barboteur` | `barboteuse` | 66 | review: merge |
| `crou` | `crous` | 66 | review: merge |
| `dentretien` | `entretien` | 66 | review: merge |
| `dexposition` | `exposition` | 66 | review: merge |
| `peaufinent` | `peaufiner` | 66 | review: merge |
| `accusés` | `accusé` | 65 | review: merge |
| `chroniqué` | `chroniquer` | 65 | review: merge |
| `cramoisir` | `cramoisi` | 65 | review: merge |
| `désemplisser` | `désemplir` | 65 | review: merge |
| `humu` | `humus` | 65 | review: merge |
| `inodor` | `inodore` | 65 | review: merge |
| `larrière` | `arrière` | 65 | review: merge |
| `legitime` | `légitime` | 65 | review: merge |
| `refondu` | `refondre` | 65 | review: merge |
| `réfrigérez` | `réfrigérer` | 65 | review: merge |
| `semainesje` | `semaine` | 65 | review: merge |
| `z'ont` | `avoir` | 65 | review: merge |
| `clochards` | `clochard` | 64 | review: merge |
| `corneil` | `corneille` | 64 | review: merge |
| `cotisé` | `cotiser` | 64 | review: merge |
| `dynamisé` | `dynamiser` | 64 | review: merge |
| `envoutante` | `envoûtant` | 64 | review: merge |
| `farineuse` | `farineux` | 64 | review: merge |
| `folliculair` | `folliculaire` | 64 | review: merge |
| `frou` | `froufrou` | 64 | review: merge |
| `glaci` | `glacis` | 64 | review: merge |
| `maitrisées` | `maîtriser` | 64 | review: merge |
| `permanant` | `permanent` | 64 | review: merge |
| `ploier` | `ployer` | 64 | review: merge |
| `sexi` | `sexy` | 64 | review: merge |
| `éspace` | `espace` | 64 | review: merge |
| `balivernes` | `baliverne` | 63 | review: merge |
| `crashé` | `crasher` | 63 | review: merge |
| `délà` | `delà` | 63 | review: merge |
| `encagouler` | `encagoulé` | 63 | review: merge |
| `habitu` | `habitus` | 63 | review: merge |
| `hydrolien` | `hydrolienne` | 63 | review: merge |
| `ionienne` | `ionien` | 63 | review: merge |
| `sucrir` | `sucrer` | 63 | review: merge |
| `superpose` | `superposer` | 63 | review: merge |
| `veinarde` | `veinard` | 63 | review: merge |
| `veineuses` | `veineux` | 63 | review: merge |
| `vitrifié` | `vitrifier` | 63 | review: merge |
| `yavait` | `avoir` | 63 | review: merge |
| `éllipses` | `ellipse` | 63 | review: merge |
| `appliquées` | `appliqué` | 62 | review: merge |
| `clémentines` | `clémentine` | 62 | review: merge |
| `devoit` | `devoir` | 62 | review: merge |
| `diocésainer` | `diocésain` | 62 | review: merge |
| `dénir` | `dénier` | 62 | review: merge |
| `enleve` | `enlever` | 62 | review: merge |
| `excé` | `excès` | 62 | review: merge |
| `indonessia` | `indonésie` | 62 | review: merge |
| `malintentionner` | `malintentionné` | 62 | review: merge |
| `mettreplus` | `mettre` | 62 | review: merge |
| `nantaiser` | `nantais` | 62 | review: merge |
| `poudreur` | `poudreuse` | 62 | review: merge |
| `psychomotricienne` | `psychomotricien` | 62 | review: merge |
| `rimes` | `rime` | 62 | review: merge |
| `scories` | `scorie` | 62 | review: merge |
| `suint` | `suinter` | 62 | review: merge |
| `tenancière` | `tenancier` | 62 | review: merge |
| `thais` | `thaï` | 62 | review: merge |
| `transformabl` | `transformable` | 62 | review: merge |
| `trônir` | `trôner` | 62 | review: merge |
| `avico` | `avicole` | 61 | review: merge |
| `aér` | `aérer` | 61 | review: merge |
| `chutneys` | `chutney` | 61 | review: merge |
| `craqure` | `craquant` | 61 | review: merge |
| `dormeus` | `dormeuse` | 61 | review: merge |
| `dévoreuse` | `dévoreur` | 61 | review: merge |
| `morphin` | `morphine` | 61 | review: merge |
| `ouvrante` | `ouvrant` | 61 | review: merge |
| `p't'être` | `peut-être` | 61 | review: merge |
| `parebrise` | `pare-brise` | 61 | review: merge |
| `pese` | `peser` | 61 | review: merge |
| `polyvalenter` | `polyvalent` | 61 | review: merge |
| `périgourdine` | `périgourdin` | 61 | review: merge |
| `serieu` | `sérieux` | 61 | review: merge |
| `vectrice` | `vecteur` | 61 | review: merge |
| `àobtenir` | `obtenir` | 61 | review: merge |
| `ètes` | `être` | 61 | review: merge |
| `aprendre` | `apprendre` | 60 | review: merge |
| `cantonau` | `cantonal` | 60 | review: merge |
| `cartomancienne` | `cartomancien` | 60 | review: merge |
| `duplique` | `dupliquer` | 60 | review: merge |
| `définie` | `défini` | 60 | review: merge |
| `dépaysants` | `dépaysant` | 60 | review: merge |
| `fortifiante` | `fortifiant` | 60 | review: merge |
| `générationnelle` | `générationnel` | 60 | review: merge |
| `louir` | `louer` | 60 | review: merge |
| `minett` | `minette` | 60 | review: merge |
| `mémoir` | `mémoire` | 60 | review: merge |
| `preferez` | `préférer` | 60 | review: merge |
| `professionell` | `professionnel` | 60 | review: merge |
| `prud'homales` | `prud'homal` | 60 | review: merge |
| `recluse` | `reclus` | 60 | review: merge |
| `reconstructrice` | `reconstructeur` | 60 | review: merge |
| `transis` | `transi` | 60 | review: merge |
| `tutélair` | `tutélaire` | 60 | review: merge |
| `accesible` | `accessible` | 59 | review: merge |
| `amateure` | `amateur` | 59 | review: merge |
| `aumonière` | `aumônière` | 59 | review: merge |
| `bentonit` | `bentonite` | 59 | review: merge |
| `carbus` | `carbu` | 59 | review: merge |
| `disparation` | `disparition` | 59 | review: merge |
| `déprimre` | `déprimant` | 59 | review: merge |
| `détat` | `état` | 59 | review: merge |
| `emboitant` | `emboîter` | 59 | review: merge |
| `gauchère` | `gaucher` | 59 | review: merge |
| `joliement` | `joliment` | 59 | review: merge |
| `leobtenir` | `obtenir` | 59 | review: merge |
| `léchir` | `lécher` | 59 | review: merge |
| `nadu` | `tamil nadu` | 59 | review: merge |
| `négociants` | `négociant` | 59 | review: merge |
| `samoussas` | `samoussa` | 59 | review: merge |
| `skimmers` | `skimmer` | 59 | review: merge |
| `somment` | `sommer` | 59 | review: merge |
| `spontan` | `spontané` | 59 | review: merge |
| `templière` | `templier` | 59 | review: merge |
| `toiletteuse` | `toiletteur` | 59 | review: merge |
| `xive` | `quatorzième` | 59 | review: merge |
| `abreuvent` | `abreuver` | 58 | review: merge |
| `basan` | `basane` | 58 | review: merge |
| `blottier` | `blottir` | 58 | review: merge |
| `cartonnent` | `cartonner` | 58 | review: merge |
| `commment` | `comment` | 58 | review: merge |
| `dragonner` | `dragonne` | 58 | review: merge |
| `eloigné` | `éloigné` | 58 | review: merge |
| `fastfood` | `fast-food` | 58 | review: merge |
| `hétéros` | `hétéro` | 58 | review: merge |
| `iceux` | `icelui` | 58 | review: merge |
| `invertébrer` | `invertébré` | 58 | review: merge |
| `lherbe` | `herbe` | 58 | review: merge |
| `monteuse` | `monteur` | 58 | review: merge |
| `orthèses` | `orthèse` | 58 | review: merge |
| `p'ti` | `petit` | 58 | review: merge |
| `rair` | `rai` | 58 | review: merge |
| `réso` | `réseau` | 58 | review: merge |
| `totallement` | `totalement` | 58 | review: merge |
| `tyrrhénienne` | `tyrrhénien` | 58 | review: merge |
| `véto` | `veto` | 58 | review: merge |
| `épousaille` | `épousailles` | 58 | review: merge |
| `anticapitalist` | `anticapitaliste` | 57 | review: merge |
| `aultre` | `autre` | 57 | review: merge |
| `charmeuse` | `charmeur` | 57 | review: merge |
| `creve` | `crever` | 57 | review: merge |
| `croyir` | `croire` | 57 | review: merge |
| `dilate` | `dilater` | 57 | review: merge |
| `dolimite` | `dolomite` | 57 | review: merge |
| `elasticité` | `élasticité` | 57 | review: merge |
| `endormer` | `endormir` | 57 | review: merge |
| `esquimaux` | `esquimau` | 57 | review: merge |
| `genrés` | `genré` | 57 | review: merge |
| `muré` | `murer` | 57 | review: merge |
| `planéte` | `planète` | 57 | review: merge |
| `pourroit` | `pouvoir` | 57 | review: merge |
| `poutin` | `poutine` | 57 | review: merge |
| `rapel` | `rappel` | 57 | review: merge |
| `responsabilisir` | `responsabiliser` | 57 | review: merge |
| `silentblocs` | `silentbloc` | 57 | review: merge |
| `youtubers` | `youtubeur` | 57 | review: merge |
| `aprioris` | `a priori` | 56 | review: merge |
| `automat` | `automate` | 56 | review: merge |
| `baiss` | `baisse` | 56 | review: merge |
| `bisontine` | `bisontin` | 56 | review: merge |
| `bisoutre` | `bisou` | 56 | review: merge |
| `charnelle` | `charnel` | 56 | review: merge |
| `cossus` | `cossu` | 56 | review: merge |
| `derrire` | `derrière` | 56 | review: merge |
| `faî` | `faire` | 56 | review: merge |
| `finissante` | `finissant` | 56 | review: merge |
| `illus` | `illustration` | 56 | review: merge |
| `intercède` | `intercéder` | 56 | review: merge |
| `légumineure` | `légumineuse` | 56 | review: merge |
| `maitrisons` | `maîtriser` | 56 | review: merge |
| `masc` | `masculin` | 56 | review: merge |
| `masterisé` | `masteriser` | 56 | review: merge |
| `millim` | `millime` | 56 | review: merge |
| `mohawks` | `mohawk` | 56 | review: merge |
| `métamorphos` | `métamorphose` | 56 | review: merge |
| `pickl` | `pickles` | 56 | review: merge |
| `proviseure` | `proviseur` | 56 | review: merge |
| `présentes` | `présent` | 56 | review: merge |
| `prétraité` | `prétraiter` | 56 | review: merge |
| `psychotrop` | `psychotrope` | 56 | review: merge |
| `ragoutant` | `ragoûtant` | 56 | review: merge |
| `rapeller` | `rappeler` | 56 | review: merge |
| `revigorante` | `revigorant` | 56 | review: merge |
| `sont` | `être` | 56 | review: merge |
| `sérré` | `serré` | 56 | review: merge |
| `thermocollé` | `thermocoller` | 56 | review: merge |
| `tonifient` | `tonifier` | 56 | review: merge |
| `uniquenotre` | `unique` | 56 | review: merge |
| `éconduit` | `éconduire` | 56 | review: merge |
| `égrène` | `égrener` | 56 | review: merge |
| `éxécuter` | `exécuter` | 56 | review: merge |
| `albatro` | `albatros` | 55 | review: merge |
| `aliens` | `alien` | 55 | review: merge |
| `arabesqu` | `arabesque` | 55 | review: merge |
| `cabanons` | `cabanon` | 55 | review: merge |
| `cabl` | `câble` | 55 | review: merge |
| `caillouteus` | `caillouteux` | 55 | review: merge |
| `champenoise` | `champenois` | 55 | review: merge |
| `cotire` | `cotiser` | 55 | review: merge |
| `cryptiqu` | `cryptique` | 55 | review: merge |
| `detaillé` | `détaillé` | 55 | review: merge |
| `départementaler` | `départemental` | 55 | review: merge |
| `dépecé` | `dépecer` | 55 | review: merge |
| `echappe` | `échapper` | 55 | review: merge |
| `electricit` | `électricité` | 55 | review: merge |
| `ensorceller` | `ensorceler` | 55 | review: merge |
| `etablis` | `établir` | 55 | review: merge |
| `flashbacks` | `flashback` | 55 | review: merge |
| `graisseus` | `graisseux` | 55 | review: merge |
| `gueulant` | `gueulante` | 55 | review: merge |
| `houil` | `houille` | 55 | review: merge |
| `impertinente` | `impertinent` | 55 | review: merge |
| `inexploitabl` | `inexploitable` | 55 | review: merge |
| `integrant` | `intégrant` | 55 | review: merge |
| `lannonce` | `annonce` | 55 | review: merge |
| `meunière` | `meunier` | 55 | review: merge |
| `micas` | `mica` | 55 | review: merge |
| `papetière` | `papetier` | 55 | review: merge |
| `postopératoir` | `post-opératoire` | 55 | review: merge |
| `presqu’à` | `presque` | 55 | review: merge |
| `pétunias` | `pétunia` | 55 | review: merge |
| `reais` | `real` | 55 | review: merge |
| `riviére` | `rivière` | 55 | review: merge |
| `référencé` | `référencer` | 55 | review: merge |
| `sous-programmes` | `sous-programme` | 55 | review: merge |
| `telecoms` | `télécoms` | 55 | review: merge |
| `trappist` | `trappiste` | 55 | review: merge |
| `troisiéme` | `troisième` | 55 | review: merge |
| `vindre` | `vin` | 55 | review: merge |
| `xxeme` | `vingtième` | 55 | review: merge |
| `annal` | `annales` | 54 | review: merge |
| `autoproclamer` | `autoproclamé` | 54 | review: merge |
| `chatoyir` | `chatoyant` | 54 | review: merge |
| `chtite` | `chtit` | 54 | review: merge |
| `coffr` | `coffre` | 54 | review: merge |
| `commandeexpire` | `commande` | 54 | review: merge |
| `dintérieur` | `intérieur` | 54 | review: merge |
| `défend` | `défendre` | 54 | review: merge |
| `dérogeant` | `déroger` | 54 | review: merge |
| `multi-tâch` | `multitâche` | 56 | review: merge |
| `sous-parti` | `sous-partie` | 56 | review: merge |
| `yards` | `yard` | 56 | review: merge |
| `aigre-douc` | `aigre-doux` | 55 | review: merge |
| `arrière-grands-parent` | `arrière-grands-parents` | 55 | review: merge |
| `auto-nettoyant` | `autonettoyant` | 55 | review: merge |
| `auto-régulation` | `autorégulation` | 55 | review: merge |
| `marque-plac` | `marque-place` | 55 | review: merge |
| `quran` | `coran` | 55 | review: merge |
| `sets` | `set` | 55 | review: merge |
| `anti-communiste` | `anticommuniste` | 54 | review: merge |
| `emploi-retrait` | `emploi-retraite` | 54 | review: merge |
| `faits-diver` | `fait divers` | 54 | review: merge |
| `fenetres` | `fenêtre` | 54 | review: merge |
| `fifti` | `fifties` | 54 | review: merge |
| `gigas` | `giga` | 54 | review: merge |
| `mort-ner` | `mort-né` | 54 | review: merge |
| `saint-martin-d'hère` | `saint-martin-d'hères` | 54 | review: merge |
| `épaulett` | `épaulette` | 54 | review: merge |
| `au-dedan` | `au-dedans` | 53 | review: merge |
| `biocides` | `biocide` | 53 | review: merge |
| `chlorur` | `chlorure` | 53 | review: merge |
| `déterminist` | `déterministe` | 53 | review: merge |
| `ecuador` | `équateur` | 53 | review: merge |
| `facturabl` | `facturable` | 53 | review: merge |
| `futée` | `futé` | 53 | review: merge |
| `gauden` | `saint-gaudens` | 53 | review: merge |
| `inorganiqu` | `inorganique` | 53 | review: merge |
| `josas` | `jouy-en-josas` | 53 | review: merge |
| `monceal` | `monceau` | 53 | review: merge |
| `moulures` | `moulure` | 53 | review: merge |
| `non-conventionnell` | `non-conventionnel` | 53 | review: merge |
| `parodont` | `parodonte` | 53 | review: merge |
| `personnesà` | `personne` | 53 | review: merge |
| `périscolaires` | `périscolaire` | 53 | review: merge |
| `âness` | `ânesse` | 53 | review: merge |
| `clientsplu` | `client` | 52 | review: merge |
| `contre-plongé` | `contre-plongée` | 52 | review: merge |
| `demi-teint` | `demi-teinte` | 52 | review: merge |
| `dosett` | `dosette` | 52 | review: merge |
| `ethnologiqu` | `ethnologique` | 52 | review: merge |
| `geometrie` | `géométrie` | 52 | review: merge |
| `hématologiqu` | `hématologique` | 52 | review: merge |
| `injurieus` | `injurieux` | 52 | review: merge |
| `langousti` | `langoustine` | 52 | review: merge |
| `mechelen` | `malines` | 52 | review: merge |
| `memoir` | `mémoire` | 52 | review: merge |
| `micro-processeur` | `microprocesseur` | 52 | review: merge |
| `moins-valu` | `moins-value` | 52 | review: merge |
| `monocord` | `monocorde` | 52 | review: merge |
| `mutagèn` | `mutagène` | 52 | review: merge |
| `panélist` | `panéliste` | 52 | review: merge |
| `pieg` | `piège` | 52 | review: merge |
| `premiers-né` | `premier-né` | 52 | review: merge |
| `recombinr` | `recombinant` | 52 | review: merge |
| `starting-blocks` | `starting-block` | 52 | review: merge |
| `workflows` | `workflow` | 52 | review: merge |
| `admirabl` | `admirable` | 51 | review: merge |
| `coupell` | `coupelle` | 51 | review: merge |
| `filamenteuse` | `filamenteux` | 54 | review: merge |
| `fleurre` | `fleurer` | 54 | review: merge |
| `hydrolats` | `hydrolat` | 54 | review: merge |
| `loion` | `lotion` | 54 | review: merge |
| `lâch` | `lâche` | 54 | review: merge |
| `margaritas` | `margarita` | 54 | review: merge |
| `markéting` | `marketing` | 54 | review: merge |
| `mixés` | `mixer` | 54 | review: merge |
| `moul` | `moule` | 54 | review: merge |
| `multiplexé` | `multiplexer` | 54 | review: merge |
| `piquée` | `piqué` | 54 | review: merge |
| `pièces` | `pièce` | 54 | review: merge |
| `relookée` | `relooker` | 54 | review: merge |
| `réouvert` | `rouvrir` | 54 | review: merge |
| `rétrécier` | `rétrécir` | 54 | review: merge |
| `sinscrire` | `inscrire` | 54 | review: merge |
| `squattent` | `squatter` | 54 | review: merge |
| `trustent` | `truster` | 54 | review: merge |
| `vaque` | `vaquer` | 54 | review: merge |
| `ventrale` | `ventral` | 54 | review: merge |
| `v’là` | `voilà` | 54 | review: merge |
| `énérgie` | `énergie` | 54 | review: merge |
| `abrege` | `abrégé` | 53 | review: merge |
| `carosse` | `carrosse` | 53 | review: merge |
| `circonscrir` | `circonscrire` | 53 | review: merge |
| `elevateur` | `élévateur` | 53 | review: merge |
| `extrêmité` | `extrémité` | 53 | review: merge |
| `htel` | `hôtel` | 53 | review: merge |
| `hyperactive` | `hyperactif` | 53 | review: merge |
| `infrieur` | `inférieur` | 53 | review: merge |
| `justicière` | `justicier` | 53 | review: merge |
| `labélisée` | `labelliser` | 53 | review: merge |
| `loci` | `locus` | 53 | review: merge |
| `malvenir` | `malvenu` | 53 | review: merge |
| `motocyclist` | `motocycliste` | 53 | review: merge |
| `mâne` | `mânes` | 53 | review: merge |
| `mèches` | `mèche` | 53 | review: merge |
| `poreuser` | `poreux` | 53 | review: merge |
| `préautorisé` | `préautoriser` | 53 | review: merge |
| `précédant` | `précédent` | 53 | review: merge |
| `préferé` | `préféré` | 53 | review: merge |
| `renouvelre` | `renouveler` | 53 | review: merge |
| `repondant` | `répondre` | 53 | review: merge |
| `retraire` | `retraite` | 53 | review: merge |
| `sensitiv` | `sensitif` | 53 | review: merge |
| `siteweb` | `site` | 53 | review: merge |
| `surreprésentés` | `surreprésenter` | 53 | review: merge |
| `abandonnee` | `abandonné` | 52 | review: merge |
| `anesthésir` | `anesthésie` | 52 | review: merge |
| `appliion` | `application` | 52 | review: merge |
| `bocou` | `beaucoup` | 52 | review: merge |
| `coorganisé` | `coorganiser` | 52 | review: merge |
| `coupin` | `copine` | 52 | review: merge |
| `dete` | `été` | 52 | review: merge |
| `deuxime` | `deuxième` | 52 | review: merge |
| `dynamisent` | `dynamiser` | 52 | review: merge |
| `dégénérative` | `dégénératif` | 52 | review: merge |
| `epaules` | `épaule` | 52 | review: merge |
| `eust` | `avoir` | 52 | review: merge |
| `juché` | `jucher` | 52 | review: merge |
| `labelisé` | `labelliser` | 52 | review: merge |
| `lubrifiante` | `lubrifiant` | 52 | review: merge |
| `léchant` | `lécher` | 52 | review: merge |
| `mensualiter` | `mensualité` | 52 | review: merge |
| `poté` | `potée` | 52 | review: merge |
| `privatisé` | `privatiser` | 52 | review: merge |
| `préconisations` | `préconisation` | 52 | review: merge |
| `raidi` | `raidir` | 52 | review: merge |
| `renouvelir` | `renouveler` | 52 | review: merge |
| `reservée` | `réserver` | 52 | review: merge |
| `réfrigérée` | `réfrigéré` | 52 | review: merge |
| `référençons` | `référencer` | 52 | review: merge |
| `susdite` | `susdit` | 52 | review: merge |
| `tacti` | `tactile` | 52 | review: merge |
| `tiraillé` | `tirailler` | 52 | review: merge |
| `traditionnaliste` | `traditionaliste` | 52 | review: merge |
| `truel` | `truelle` | 52 | review: merge |
| `utliser` | `utiliser` | 52 | review: merge |
| `émiratis` | `émirati` | 52 | review: merge |
| `appliquees` | `appliqué` | 51 | review: merge |
| `avilisser` | `avilir` | 51 | review: merge |
| `chate` | `chat` | 51 | review: merge |
| `codirigé` | `codiriger` | 51 | review: merge |
| `compt` | `compte` | 51 | review: merge |
| `consumérist` | `consumériste` | 51 | review: merge |
| `demoisell` | `demoiselle` | 51 | review: merge |
| `determinee` | `déterminé` | 51 | review: merge |
| `diffrence` | `différence` | 51 | review: merge |
| `diététicienne` | `diététicien` | 51 | review: merge |
| `eduque` | `éduqué` | 51 | review: merge |
| `enfanta` | `enfanter` | 51 | review: merge |
| `epargnez` | `épargner` | 51 | review: merge |
| `espana` | `espagne` | 51 | review: merge |
| `essuie-glaces` | `essuie-glace` | 51 | review: merge |
| `ethnoculturell` | `ethnoculturel` | 51 | review: merge |
| `européist` | `européiste` | 51 | review: merge |
| `fonctionnalit` | `fonctionnalité` | 51 | review: merge |
| `fourneaux` | `fourneau` | 51 | review: merge |
| `févr` | `février` | 51 | review: merge |
| `glise` | `église` | 51 | review: merge |
| `handballeuse` | `handballeur` | 51 | review: merge |
| `infidel` | `infidèle` | 51 | review: merge |
| `interrogative` | `interrogatif` | 51 | review: merge |
| `intéractive` | `interactif` | 51 | review: merge |
| `irréductib` | `irréductible` | 51 | review: merge |
| `jete` | `jeter` | 51 | review: merge |
| `jveux` | `vouloir` | 51 | review: merge |
| `laime` | `aimer` | 51 | review: merge |
| `laobtenir` | `obtenir` | 51 | review: merge |
| `patous` | `patou` | 51 | review: merge |
| `pernicieus` | `pernicieux` | 51 | review: merge |
| `sociale-démocrat` | `social-démocrate` | 51 | review: merge |
| `télé-travail` | `télétravail` | 51 | review: merge |
| `broyeurpourvent` | `broyeur` | 50 | review: merge |
| `carmau` | `carmaux` | 50 | review: merge |
| `co-direction` | `codirection` | 50 | review: merge |
| `deurope` | `europe` | 50 | review: merge |
| `disca` | `discal` | 50 | review: merge |
| `déductib` | `déductible` | 50 | review: merge |
| `endoscopiqu` | `endoscopique` | 50 | review: merge |
| `fragrances` | `fragrance` | 50 | review: merge |
| `hauts-parleurs` | `haut-parleur` | 50 | review: merge |
| `helvèt` | `helvète` | 50 | review: merge |
| `lâ` | `le` | 50 | review: merge |
| `margel` | `margelle` | 50 | review: merge |
| `mi-dure` | `mi-dur` | 50 | review: merge |
| `oooooh` | `oh` | 50 | review: merge |
| `ophry` | `ophrys` | 50 | review: merge |
| `nocture` | `nocturne` | 51 | review: merge |
| `observationnelle` | `observationnel` | 51 | review: merge |
| `ordinale` | `ordinal` | 51 | review: merge |
| `polution` | `pollution` | 51 | review: merge |
| `prendreplus` | `prendre` | 51 | review: merge |
| `prestées` | `prester` | 51 | review: merge |
| `probl` | `problème` | 51 | review: merge |
| `programmationplus` | `programmation` | 51 | review: merge |
| `prété` | `prêter` | 51 | review: merge |
| `refugie` | `réfugié` | 51 | review: merge |
| `relationsplus` | `relation` | 51 | review: merge |
| `réconfortre` | `réconfortant` | 51 | review: merge |
| `samuraï` | `samouraï` | 51 | review: merge |
| `saoûler` | `soûler` | 51 | review: merge |
| `sashimis` | `sashimi` | 51 | review: merge |
| `sommir` | `sommer` | 51 | review: merge |
| `sout` | `soute` | 51 | review: merge |
| `soyiez` | `être` | 51 | review: merge |
| `survitaminée` | `survitaminé` | 51 | review: merge |
| `sécrétiir` | `sécrétion` | 51 | review: merge |
| `titube` | `tituber` | 51 | review: merge |
| `tranfert` | `transfert` | 51 | review: merge |
| `trottinettes` | `trottinette` | 51 | review: merge |
| `téte` | `tête` | 51 | review: merge |
| `ultrafi` | `ultrafin` | 51 | review: merge |
| `venteus` | `venteux` | 51 | review: merge |
| `zami` | `ami` | 51 | review: merge |
| `étincelante` | `étincelant` | 51 | review: merge |
| `accéssoire` | `accessoire` | 50 | review: merge |
| `annihile` | `annihiler` | 50 | review: merge |
| `assassinir` | `assassiner` | 50 | review: merge |
| `autodestructrice` | `autodestructeur` | 50 | review: merge |
| `bouffre` | `bouffer` | 50 | review: merge |
| `criture` | `écriture` | 50 | review: merge |
| `diponible` | `disponible` | 50 | review: merge |
| `enchérisser` | `enchérir` | 50 | review: merge |
| `evolue` | `évoluer` | 50 | review: merge |
| `féminise` | `féminiser` | 50 | review: merge |
| `gentilesse` | `gentillesse` | 50 | review: merge |
| `glais` | `glaise` | 50 | review: merge |
| `icel` | `icelui` | 50 | review: merge |
| `infomation` | `information` | 50 | review: merge |
| `laquel` | `lequel` | 50 | review: merge |
| `lécran` | `écran` | 50 | review: merge |
| `manicure` | `manucure` | 50 | review: merge |
| `marionette` | `marionnette` | 50 | review: merge |
| `microcristalline` | `microcristallin` | 50 | review: merge |
| `mitsvot` | `mitsva` | 50 | review: merge |
| `mélé` | `mêler` | 50 | review: merge |
| `nichre` | `nicher` | 50 | review: merge |
| `operer` | `opérer` | 50 | review: merge |
| `pinguin` | `pingouin` | 50 | review: merge |
| `pipis` | `pipi` | 50 | review: merge |
| `poëme` | `poème` | 50 | review: merge |
| `prire` | `prière` | 50 | review: merge |
| `quilibre` | `équilibre` | 50 | review: merge |
| `racinair` | `racinaire` | 50 | review: merge |
| `reclure` | `reclus` | 50 | review: merge |
| `rencotre` | `rencontre` | 50 | review: merge |
| `resident` | `résident` | 50 | review: merge |
| `réglables` | `réglable` | 50 | review: merge |
| `réinvent` | `réinventer` | 50 | review: merge |
| `socio-éducative` | `socio-éducatif` | 50 | review: merge |
| `spcial` | `spécial` | 50 | review: merge |
| `stambouliot` | `stambouliote` | 50 | review: merge |
| `supéret` | `supérette` | 50 | review: merge |
| `trainez` | `traîner` | 50 | review: merge |
| `re-naissance` | `renaissance` | 50 | review: merge |
| `rez-de-jardin#Fem` | `rez-de-jardin` | 50 | review: merge |
| `trapèz` | `trapèze` | 50 | review: merge |
| `ultra-marin` | `ultramarin` | 50 | review: merge |
| `achat-revent` | `achat-revente` | 49 | review: merge |
| `anti-impérialist` | `anti-impérialiste` | 49 | review: merge |
| `anti-infectieus` | `anti-infectieux` | 49 | review: merge |
| `arbust` | `arbuste` | 49 | review: merge |
| `aurr` | `avoir` | 49 | review: merge |
| `bidirectionnell` | `bidirectionnel` | 49 | review: merge |
| `brasur` | `brasure` | 49 | review: merge |
| `casse-têt` | `casse-tête` | 49 | review: merge |
| `cistercienn` | `cistercien` | 49 | review: merge |
| `treil` | `treille` | 50 | review: merge |
| `volre` | `voler` | 50 | review: merge |
| `vosgienne` | `vosgien` | 50 | review: merge |
| `ébouriffée` | `ébouriffé` | 50 | review: merge |
| `étourdie` | `étourdi` | 50 | review: merge |
| `algorythme` | `algorithme` | 49 | review: merge |
| `aquis` | `acquis` | 49 | review: merge |
| `arriérer` | `arriéré` | 49 | review: merge |
| `audessus` | `au-dessus` | 49 | review: merge |
| `auroch` | `aurochs` | 49 | review: merge |
| `balinaise` | `balinais` | 49 | review: merge |
| `cepandant` | `cependant` | 49 | review: merge |
| `consommationplus` | `consommation` | 49 | review: merge |
| `conspire` | `conspirer` | 49 | review: merge |
| `crir` | `cri` | 49 | review: merge |
| `cyberspace` | `cyberespace` | 49 | review: merge |
| `cîme` | `cime` | 49 | review: merge |
| `defini` | `définir` | 49 | review: merge |
| `deprime` | `déprime` | 49 | review: merge |
| `didentité` | `identité` | 49 | review: merge |
| `dijonnaise` | `dijonnais` | 49 | review: merge |
| `discriminante` | `discriminant` | 49 | review: merge |
| `dégré` | `degré` | 49 | review: merge |
| `dériv` | `dérive` | 49 | review: merge |
| `dérégulé` | `déréguler` | 49 | review: merge |
| `désagrèger` | `désagréger` | 49 | review: merge |
| `désespérir` | `désespérant` | 49 | review: merge |
| `egout` | `égout` | 49 | review: merge |
| `enjambé` | `enjambée` | 49 | review: merge |
| `epinglez` | `épingler` | 49 | review: merge |
| `excipients` | `excipient` | 49 | review: merge |
| `fibreus` | `fibreux` | 49 | review: merge |
| `fritte` | `frite` | 49 | review: merge |
| `gavottes` | `gavotte` | 49 | review: merge |
| `glissez-déposez` | `glisser-déposer` | 49 | review: merge |
| `guingoi` | `guingois` | 49 | review: merge |
| `halos` | `halo` | 49 | review: merge |
| `himalayenn` | `himalayen` | 49 | review: merge |
| `hotelière` | `hôtelier` | 49 | review: merge |
| `hummus` | `houmous` | 49 | review: merge |
| `indemnite` | `indemnité` | 49 | review: merge |
| `liegeois` | `liégeois` | 49 | review: merge |
| `lacrymale` | `lacrymal` | 49 | review: merge |
| `lextraction` | `extraction` | 49 | review: merge |
| `malouine` | `malouin` | 49 | review: merge |
| `mangakas` | `mangaka` | 49 | review: merge |
| `martienne` | `martien` | 49 | review: merge |
| `masur` | `masure` | 49 | review: merge |
| `maçonne` | `maçon` | 49 | review: merge |
| `moellir` | `moellon` | 49 | review: merge |
| `multi-couleur` | `multicolore` | 49 | review: merge |
| `multiusage` | `multi-usage` | 49 | review: merge |
| `non-invasive` | `non-invasif` | 49 | review: merge |
| `néolibérau` | `néolibéral` | 49 | review: merge |
| `ontarienn` | `ontarien` | 49 | review: merge |
| `paramétre` | `paramètre` | 49 | review: merge |
| `perlière` | `perlier` | 49 | review: merge |
| `permettreplus` | `permettre` | 49 | review: merge |
| `persiennes` | `persienne` | 49 | review: merge |
| `poussiére` | `poussière` | 49 | review: merge |
| `povre` | `pauvre` | 49 | review: merge |
| `procaryot` | `procaryote` | 49 | review: merge |
| `propriet` | `propriété` | 49 | review: merge |
| `propriètaire` | `propriétaire` | 49 | review: merge |
| `préfigure` | `préfigurer` | 49 | review: merge |
| `reche` | `rêche` | 49 | review: merge |
| `rectangulair` | `rectangulaire` | 49 | review: merge |
| `retrofit` | `rétrofit` | 49 | review: merge |
| `règlementées` | `réglementé` | 49 | review: merge |
| `ré-ouvre` | `rouvrir` | 49 | review: merge |
| `serrar` | `serrer` | 49 | review: merge |
| `serrureri` | `serrurerie` | 49 | review: merge |
| `soussignes` | `soussigné` | 49 | review: merge |
| `sâagit` | `agir` | 49 | review: merge |
| `tagliatel` | `tagliatelle` | 49 | review: merge |
| `trafique` | `trafic` | 49 | review: merge |
| `trapeze` | `trapèze` | 49 | review: merge |
| `verif` | `vérif` | 49 | review: merge |
| `vouler` | `vouloir` | 49 | review: merge |
| `wé` | `week-end` | 49 | review: merge |
| `adorant` | `adorer` | 48 | review: merge |
| `appro` | `approvisionnement` | 48 | review: merge |
| `pure` | `pur` | 2,039 | review: merge |
| `recherches` | `recherche` | 1,803 | review: merge |
| `sociales` | `social` | 1,785 | review: merge |
| `oscars` | `oscar` | 1,477 | review: merge |
| `films` | `film` | 1,208 | review: merge |
| `leds` | `led` | 1,082 | review: merge |
| `sorties` | `sortie` | 1,037 | review: merge |
| `mentions` | `mention` | 825 | review: merge |
| `rêves` | `rêve` | 817 | review: merge |
| `généralités` | `généralité` | 809 | review: merge |
| `moyen-age` | `moyen âge` | 666 | review: merge |
| `mayas` | `maya` | 657 | review: merge |
| `concasseurs` | `concasseur` | 634 | review: merge |
| `appliquée` | `appliqué` | 564 | review: merge |
| `analyses` | `analyse` | 485 | review: merge |
| `codes` | `code` | 471 | review: merge |
| `zombies` | `zombie` | 439 | review: merge |
| `découvertes` | `découverte` | 386 | review: merge |
| `créative` | `créatif` | 382 | review: merge |
| `photographies` | `photographie` | 375 | review: merge |
| `plantes` | `plante` | 372 | review: merge |
| `partis` | `parti` | 368 | review: merge |
| `vieille` | `vieux` | 235 | review: merge |
| `emir` | `émir` | 228 | review: merge |
| `mages` | `mage` | 222 | review: merge |
| `coffrets` | `coffret` | 204 | review: merge |
| `epiphanie` | `épiphanie` | 198 | review: merge |
| `geeks` | `geek` | 194 | review: merge |
| `wallons` | `wallon` | 191 | review: merge |
| `cachée` | `caché` | 184 | review: merge |
| `harkis` | `harki` | 182 | review: merge |
| `référentiels` | `référentiel` | 182 | review: merge |
| `attachée` | `attaché` | 181 | review: merge |
| `communiqués` | `communiqué` | 177 | review: merge |
| `maxima` | `maximum` | 175 | review: merge |
| `vikings` | `viking` | 174 | review: merge |
| `spoilers` | `spoiler` | 170 | review: merge |
| `esports` | `esport` | 168 | review: merge |
| `normands` | `normand` | 164 | review: merge |
| `donjons` | `donjon` | 159 | review: merge |
| `nues` | `nu` | 146 | review: merge |
| `mariés` | `marié` | 144 | review: merge |
| `qrcode` | `code` | 142 | review: merge |
| `microusb` | `usb` | 141 | review: merge |
| `ecolabel` | `écolabel` | 137 | review: merge |
| `béatitudes` | `béatitude` | 136 | review: merge |
| `crit’air` | `crit'air` | 132 | review: merge |
| `verrines` | `verrine` | 131 | review: merge |
| `vignobles` | `vignoble` | 131 | review: merge |
| `ch’tis` | `ch'ti` | 130 | review: merge |
| `wisigoths` | `wisigoth` | 129 | review: merge |
| `battles` | `battle` | 125 | review: merge |
| `burgers` | `burger` | 125 | review: merge |
| `lombards` | `lombard` | 125 | review: merge |
| `avancées` | `avancée` | 124 | review: merge |
| `courtiers` | `courtier` | 124 | review: merge |
| `élue` | `élu` | 124 | review: merge |
| `scouts` | `scout` | 123 | review: merge |
| `tutoriels` | `tutoriel` | 121 | review: merge |
| `agrumes` | `agrume` | 120 | review: merge |
| `widgets` | `widget` | 117 | review: merge |
| `nuggets` | `nugget` | 113 | review: merge |
| `megahertz` | `mégahertz` | 106 | review: merge |
| `calories` | `calorie` | 102 | review: merge |
| `chèques-vacances` | `chèque-vacances` | 102 | review: merge |
| `templiers` | `templier` | 102 | review: merge |
| `sticks` | `stick` | 100 | review: merge |
| `templates` | `template` | 100 | review: merge |
| `moniteurs` | `moniteur` | 98 | review: merge |
| `neandertal` | `néandertal` | 98 | review: merge |
| `revêtements` | `revêtement` | 98 | review: merge |
| `pépinières` | `pépinière` | 96 | review: merge |
| `saxons` | `saxon` | 93 | review: merge |
| `club house` | `club-house` | 91 | review: merge |
| `photocopies` | `photocopie` | 90 | review: merge |
| `tenues` | `tenue` | 90 | review: merge |
| `soviets` | `soviet` | 86 | review: merge |
| `frites` | `frite` | 83 | review: merge |
| `mégapixels` | `mégapixel` | 79 | review: merge |
| `composites` | `composite` | 77 | review: merge |
| `mômes` | `môme` | 76 | review: merge |
| `croisés` | `croisé` | 75 | review: merge |
| `manchons` | `manchon` | 74 | review: merge |
| `boxers` | `boxer` | 72 | review: merge |
| `consommables` | `consommable` | 72 | review: merge |
| `granulats` | `granulat` | 72 | review: merge |
| `dragées` | `dragée` | 71 | review: merge |
| `microphones` | `microphone` | 71 | review: merge |
| `pastilles` | `pastille` | 71 | review: merge |
| `sweatshirts` | `sweat-shirt` | 71 | review: merge |
| `connectés` | `connecté` | 70 | review: merge |
| `garderies` | `garderie` | 70 | review: merge |
| `gothiques` | `gothique` | 70 | review: merge |
| `pivoines` | `pivoine` | 70 | review: merge |
| `tsiganes` | `tsigane` | 68 | review: merge |
| `bobines` | `bobine` | 67 | review: merge |
| `glucides` | `glucide` | 66 | review: merge |
| `el nino` | `el niño` | 65 | review: merge |
| `glyphes` | `glyphe` | 65 | review: merge |
| `bottines` | `bottine` | 64 | review: merge |
| `espadrilles` | `espadrille` | 64 | review: merge |
| `kosovars` | `kosovar` | 64 | review: merge |
| `bikers` | `biker` | 63 | review: merge |
| `nosocomiales` | `nosocomial` | 63 | review: merge |
| `nappes` | `nappe` | 61 | review: merge |
| `partagés` | `partagé` | 61 | review: merge |
| `gones` | `gone` | 60 | review: merge |
| `convertisseurs` | `convertisseur` | 59 | review: merge |
| `datacenters` | `datacenter` | 59 | review: merge |
| `dentelles` | `dentelle` | 59 | review: merge |
| `doctorales` | `doctoral` | 59 | review: merge |
| `imprimantes` | `imprimante` | 59 | review: merge |
| `guildes` | `guilde` | 57 | review: merge |
| `membranes` | `membrane` | 57 | review: merge |
| `pendentifs` | `pendentif` | 57 | review: merge |
| `theta` | `thêta` | 56 | review: merge |
| `albedo` | `albédo` | 55 | review: merge |
| `antipodes` | `antipode` | 55 | review: merge |
| `humanoïdes` | `humanoïde` | 55 | review: merge |
| `maraîchers` | `maraîcher` | 55 | review: merge |
| `musquée` | `musqué` | 55 | review: merge |
| `ormeaux` | `ormeau` | 55 | review: merge |
| `amazighs` | `amazigh` | 54 | review: merge |
| `arceaux` | `arceau` | 54 | review: merge |
| `bites` | `bite` | 54 | review: merge |
| `bookmakers` | `bookmaker` | 54 | review: merge |
| `chouans` | `chouan` | 54 | review: merge |
| `guignols` | `guignol` | 54 | review: merge |
| `monographies` | `monographie` | 54 | review: merge |
| `bagatelles` | `bagatelle` | 53 | review: merge |
| `branchements` | `branchement` | 53 | review: merge |
| `chevrons` | `chevron` | 53 | review: merge |
| `gitans` | `gitan` | 53 | review: merge |
| `hubs` | `hub` | 53 | review: merge |
| `lubrifiants` | `lubrifiant` | 53 | review: merge |
| `actives` | `actif` | 105 | review: merge |
| `armes` | `arme` | 405 | review: merge |
| `bien-sur` | `bien sûr` | 128 | review: merge |
| `causes` | `cause` | 150 | review: merge |
| `cetait` | `être` | 61 | review: merge |
| `creuse` | `creux` | 89 | review: merge |
| `cuisiniere` | `cuisinière` | 106 | review: merge |
| `detre` | `être` | 88 | review: merge |
| `elasthan` | `élasthanne` | 136 | review: merge |
| `evidement` | `évidemment` | 316 | review: merge |
| `fixes` | `fixe` | 75 | review: merge |
| `granules` | `granule` | 54 | review: merge |
| `integrale` | `intégrale` | 69 | review: merge |
| `lacte` | `acte` | 76 | review: merge |
| `mache` | `mâche` | 75 | review: merge |
| `marches` | `marché` | 707 | review: merge |
| `metal` | `métal` | 4,160 | review: merge |
| `paye` | `paie` | 818 | review: merge |
| `portes` | `porte` | 378 | review: merge |
| `rencontres` | `rencontre` | 350 | review: merge |
| `sauve` | `sauf` | 308 | review: merge |
| `signes` | `signe` | 286 | review: merge |
| `tentes` | `tente` | 87 | review: merge |
| `touches` | `touche` | 155 | review: merge |
| `visites` | `visite` | 232 | review: merge |
| `mineur#career` | `mineur` | 233 | review: merge |
| `mineur#Fem` | `mineur` | 192 | review: merge |
| `cordelette#Masc` | `cordelette` | 162 | review: merge |
| `c#Maac` | `ça` | 128 | review: merge |
| `cordelette#Fem` | `cordelette` | 110 | review: merge |
| `signet#Fem` | `signet` | 78 | review: merge |
| `signet#Masc` | `signet` | 69 | review: merge |
| `bd#flight` | `bd` | 65 | review: merge |
| `pisse#Fem` | `pisse` | 64 | review: merge |
| `coordonnées#Masc` | `coordonnées` | 63 | review: merge |
| `lainage#Fem` | `lainage` | 62 | review: merge |
| `frégate#Masc` | `frégate` | 57 | review: merge |
| `élève#flight` | `élève` | 56 | review: merge |
| `frégate#Fem` | `frégate` | 54 | review: merge |
| `pv#flight` | `pv` | 42 | review: merge |
| `rocaille#Fem` | `rocaille` | 42 | review: merge |
| `chef-d’œuvre#Masc` | `chef-d'œuvre` | 41 | review: merge |
| `transformateur#Fem` | `transformateur` | 40 | review: merge |
| `lithosphère#Fem` | `lithosphère` | 35 | review: merge |
| `porte-clé#flight` | `porte-clé` | 34 | review: merge |
| `keum#Masc` | `keum` | 33 | review: merge |
| `sauce#Fem` | `sauce` | 33 | review: merge |
| `enseignement#flight` | `enseignement` | 32 | review: merge |
| `chaudière#Masc` | `chaudière` | 31 | review: merge |
| `corpo#Fem` | `corpo` | 31 | review: merge |
| `turbine#Fem` | `turbine` | 31 | review: merge |
| `lavande#Fem` | `lavande` | 30 | review: merge |
| `cacahuète#Fem` | `cacahuète` | 28 | review: merge |
| `retour#Ma+c` | `retour` | 27 | review: merge |
| `sauce#Masc` | `sauce` | 27 | review: merge |
| `vtt#flight` | `vtt` | 27 | review: merge |
| `dénombrement#Masc` | `dénombrement` | 26 | review: merge |
| `réchaud#Masc` | `réchaud` | 24 | review: merge |
| `écrémé#Masc` | `écrémé` | 24 | review: merge |
| `caftan#Masc` | `caftan` | 23 | review: merge |
| `pc#flight` | `pc` | 23 | review: merge |
| `vtt#fly` | `vtt` | 23 | review: merge |
| `décentralisation#theft` | `décentralisation` | 22 | review: merge |
| `ignominie#Fem` | `ignominie` | 21 | review: merge |
| `polysaccharide#Masc` | `polysaccharide` | 21 | review: merge |
| `shoot#Fem` | `shoot` | 21 | review: merge |
| `tout-en-un#career` | `tout-en-un` | 21 | review: merge |
| `mooc#Fem` | `mooc` | 20 | review: merge |
| `poseur#Masc` | `poseur` | 20 | review: merge |
| `felicitation` | `félicitations` | 195 | review: merge |
| `dalai` | `dalaï-lama` | 75 | review: merge |
| `cret` | `crête` | 58 | review: merge |
| `fev` | `février` | 58 | review: merge |
| `email` | `e-mail` | 14,809 | review: merge |
| `mot clé` | `mot-clé` | 5,511 | review: merge |
| `bande annonce` | `bande-annonce` | 1,316 | review: merge |
| `végan` | `vegan` | 1,005 | review: merge |
| `hip hop` | `hip-hop` | 1,051 | review: merge |
| `écoresponsable` | `éco-responsable` | 835 | review: merge |
| `libre échange` | `libre-échange` | 380 | review: merge |
| `congéler` | `congeler` | 215 | review: merge |
| `burkinabé` | `burkinabè` | 22 | review: merge |
| `cowboy` | `cow-boy` | 583 | review: merge |
| `recéler` | `receler` | 1,211 | review: merge |
| `téléréalité` | `télé-réalité` | 700 | review: merge |
| `libre service` | `libre-service` | 580 | review: merge |
| `allégement` | `allègement` | 588 | review: merge |
| `buccodentaire` | `bucco-dentaire` | 178 | review: merge |
| `émoji` | `emoji` | 130 | review: merge |
| `contreproductif` | `contre-productif` | 153 | review: merge |
| `microentreprise` | `micro-entreprise` | 95 | review: merge |
| `minisérie` | `mini-série` | 87 | review: merge |
| `antistress` | `anti-stress` | 167 | review: merge |
| `ultrarapide` | `ultra-rapide` | 103 | review: merge |
| `postproduction` | `post-production` | 195 | review: merge |
| `ultraléger` | `ultra-léger` | 226 | review: merge |
| `musculosquelettique` | `musculo-squelettique` | 137 | review: merge |
| `prud’homme` | `prud'homme` | 461 | review: merge |
| `coécrire` | `co-écrire` | 105 | review: merge |
| `préinscription` | `pré-inscription` | 313 | review: merge |
| `postopératoire` | `post-opératoire` | 353 | review: merge |
| `piétement` | `piètement` | 354 | review: merge |
| `tiers monde` | `tiers-monde` | 354 | review: merge |
| `écoconception` | `éco-conception` | 151 | review: merge |
| `babysitting` | `baby-sitting` | 230 | review: merge |
| `antipoussière` | `anti-poussière` | 82 | review: merge |
| `hors sujet` | `hors-sujet` | 278 | review: merge |
| `talk show` | `talk-show` | 106 | review: merge |
| `autoédition` | `auto-édition` | 152 | review: merge |
| `minigolf` | `mini-golf` | 129 | review: merge |
| `chouia` | `chouïa` | 102 | review: merge |
| `écoconstruction` | `éco-construction` | 103 | review: merge |
| `raz de marée` | `raz-de-marée` | 168 | review: merge |
| `postélectoral` | `post-électoral` | 107 | review: merge |
| `prorusse` | `pro-russe` | 71 | review: merge |
| `écocitoyen` | `éco-citoyen` | 118 | review: merge |
| `infobulle` | `info-bulle` | 99 | review: merge |
| `minijupe` | `mini-jupe` | 140 | review: merge |
| `postdoctorant` | `post-doctorant` | 82 | review: merge |
| `cyclocross` | `cyclo-cross` | 88 | review: merge |
| `cocréation` | `co-création` | 161 | review: merge |
| `ultralibéral` | `ultra-libéral` | 177 | review: merge |
| `superpouvoir` | `super-pouvoir` | 84 | review: merge |
| `autoguérison` | `auto-guérison` | 75 | review: merge |
| `kakemono` | `kakémono` | 80 | review: merge |
| `prud’homal` | `prud'homal` | 161 | review: merge |
| `autohypnose` | `auto-hypnose` | 114 | review: merge |
| `codéveloppement` | `co-développement` | 123 | review: merge |
| `préélectoral` | `pré-électoral` | 84 | review: merge |
| `préquel` | `prequel` | 130 | review: merge |
| `automassage` | `auto-massage` | 115 | review: merge |
| `strip-teaseur` | `stripteaseur` | 29 | review: merge |
| `néogothique` | `néo-gothique` | 123 | review: merge |
| `bêtabloquant` | `bêta-bloquant` | 89 | review: merge |
| `antisystème` | `anti-système` | 94 | review: merge |
| `microalgue` | `micro-algue` | 91 | review: merge |
| `enfant-soldat` | `enfant soldat` | 20 | review: merge |
| `nid de poule` | `nid-de-poule` | 110 | review: merge |
| `antimusulman` | `anti-musulman` | 67 | review: merge |
| `cardiorespiratoire` | `cardio-respiratoire` | 80 | review: merge |
| `psychocorporel` | `psycho-corporel` | 87 | review: merge |
| `neurolinguistique` | `neuro-linguistique` | 64 | review: merge |
| `climatosceptique` | `climato-sceptique` | 91 | review: merge |
| `multiniveaux` | `multi-niveaux` | 61 | review: merge |
| `pizzaïolo` | `pizzaiolo` | 80 | review: merge |
| `préautorisation` | `pré-autorisation` | 79 | review: merge |
| `ultraconservateur` | `ultra-conservateur` | 83 | review: merge |
| `antidrogue` | `anti-drogue` | 75 | review: merge |
| `empiétement` | `empiètement` | 67 | review: merge |
| `gastroentérologue` | `gastro-entérologue` | 57 | review: merge |
| `postdoc` | `post-doc` | 56 | review: merge |
| `thromboembolique` | `thrombo-embolique` | 57 | review: merge |
| `répartie` | `repartie` | 56 | review: merge |
| `ecosse` | `écosse` | 41 | review: merge |
| `guinée bissau` | `guinée-bissau` | 154 | review: merge |
| `hanoï` | `hanoi` | 595 | review: merge |
| `libéria` | `liberia` | 464 | review: merge |
| `lubéron` | `luberon` | 229 | review: merge |
| `ndjamena` | `n'djamena` | 70 | review: merge |
| `nigéria` | `nigeria` | 1,206 | review: merge |
| `taiwan` | `taïwan` | 946 | review: merge |
| `timor-oriental` | `timor oriental` | 44 | review: merge |
| `vénézuela` | `venezuela` | 145 | review: merge |
| `viêt nam` | `vietnam` | 249 | review: merge |
| `viêtnam` | `vietnam` | 85 | review: merge |
| `zürich` | `zurich` | 429 | review: merge |
| `viet-nam` | `vietnam` | 62 | review: merge |
| `media` | `média` | 6,989 | accented spelling 57,996 vs 6,989 |
| `pole` | `pôle` | 6,947 | accented spelling 38,232 vs 6,947 |
| `ecole` | `école` | 6,459 | accented spelling 217,807 vs 6,459 |
| `etude` | `étude` | 5,959 | accented spelling 192,111 vs 5,959 |
| `ecrire` | `écrire` | 3,839 | accented spelling 157,644 vs 3,839 |
| `evidemment` | `évidemment` | 3,708 | accented spelling 62,399 vs 3,708 |
| `credit` | `crédit` | 3,135 | accented spelling 89,480 vs 3,135 |
| `evolution` | `évolution` | 3,024 | accented spelling 97,067 vs 3,024 |
| `etat` | `état` | 2,977 | accented spelling 336,456 vs 2,977 |
| `ecran` | `écran` | 2,917 | accented spelling 134,726 vs 2,917 |
| `hotels` | `hôtel` | 2,844 | accented spelling 20,593 vs 2,844 |
| `etape` | `étape` | 2,787 | accented spelling 117,330 vs 2,787 |
| `decoration` | `décoration` | 2,615 | accented spelling 64,809 vs 2,615 |
| `presentation` | `présentation` | 2,598 | accented spelling 123,081 vs 2,598 |
| `celibataire` | `célibataire` | 2,570 | accented spelling 20,580 vs 2,570 |
| `machoire` | `mâchoire` | 2,543 | accented spelling 14,648 vs 2,543 |
| `elite` | `élite` | 2,495 | accented spelling 13,460 vs 2,495 |
| `eternel` | `éternel` | 2,308 | accented spelling 16,577 vs 2,308 |
| `zero` | `zéro` | 2,265 | accented spelling 72,573 vs 2,265 |
| `bientot` | `bientôt` | 2,186 | accented spelling 87,271 vs 2,186 |
| `wikipedia` | `wikipédia` | 2,125 | accented spelling 15,236 vs 2,125 |
| `serieux` | `sérieux` | 2,099 | accented spelling 62,353 vs 2,099 |
| `editeur` | `éditeur` | 2,091 | accented spelling 46,067 vs 2,091 |
| `chateau` | `château` | 1,985 | accented spelling 60,524 vs 1,985 |
| `fraicheur` | `fraîcheur` | 1,958 | accented spelling 15,425 vs 1,958 |
| `gateau` | `gâteau` | 1,899 | accented spelling 42,599 vs 1,899 |
| `episode` | `épisode` | 1,851 | accented spelling 59,506 vs 1,851 |
| `detail` | `détail` | 1,830 | accented spelling 406,057 vs 1,830 |
| `generales` | `général` | 1,779 | accented spelling 26,454 vs 1,779 |
| `medical` | `médical` | 1,747 | accented spelling 64,637 vs 1,747 |
| `cinema` | `cinéma` | 1,741 | accented spelling 79,249 vs 1,741 |
| `equipement` | `équipement` | 1,726 | accented spelling 88,344 vs 1,726 |
| `quebec` | `québec` | 1,723 | accented spelling 106,043 vs 1,723 |
| `sejour` | `séjour` | 1,682 | accented spelling 124,291 vs 1,682 |
| `reponse` | `réponse` | 1,675 | accented spelling 169,743 vs 1,675 |
| `metro` | `métro` | 1,639 | accented spelling 27,556 vs 1,639 |
| `garcon` | `garçon` | 1,626 | accented spelling 44,819 vs 1,626 |
| `etui` | `étui` | 1,610 | accented spelling 8,925 vs 1,610 |
| `reseau` | `réseau` | 1,572 | accented spelling 209,909 vs 1,572 |
| `egard` | `égard` | 1,570 | accented spelling 36,663 vs 1,570 |
| `numero` | `numéro` | 1,568 | accented spelling 167,974 vs 1,568 |
| `algerie` | `algérie` | 1,560 | accented spelling 35,827 vs 1,560 |
| `opera` | `opéra` | 1,558 | accented spelling 15,333 vs 1,558 |
| `presenter` | `présenter` | 1,556 | accented spelling 209,491 vs 1,556 |
| `camera` | `caméra` | 1,518 | accented spelling 41,686 vs 1,518 |
| `serieuse` | `sérieux` | 1,505 | accented spelling 10,281 vs 1,505 |
| `etranger` | `étranger` | 1,452 | accented spelling 104,480 vs 1,452 |
| `retro` | `rétro` | 1,430 | accented spelling 11,712 vs 1,430 |
| `rediger` | `rédiger` | 1,428 | accented spelling 29,382 vs 1,428 |
| `ocean` | `océan` | 1,395 | accented spelling 20,718 vs 1,395 |
| `debut` | `début` | 1,395 | accented spelling 234,588 vs 1,395 |
| `interim` | `intérim` | 1,393 | accented spelling 9,138 vs 1,393 |
| `eviter` | `éviter` | 1,375 | accented spelling 158,157 vs 1,375 |
| `edition` | `édition` | 1,352 | accented spelling 155,390 vs 1,352 |
| `ideal` | `idéal` | 1,352 | accented spelling 129,716 vs 1,352 |
| `sante` | `santé` | 1,339 | accented spelling 306,580 vs 1,339 |
| `maitresse` | `maîtresse` | 1,296 | accented spelling 10,241 vs 1,296 |
| `egalement` | `également` | 1,266 | accented spelling 693,626 vs 1,266 |
| `rhone` | `rhône` | 1,264 | accented spelling 12,801 vs 1,264 |
| `monte` | `monter` | 1,255 | accented spelling 8,289 vs 1,255 |
| `reunion` | `réunion` | 1,233 | accented spelling 89,602 vs 1,233 |
| `montreal` | `montréal` | 1,215 | accented spelling 57,956 vs 1,215 |
| `defense` | `défense` | 1,210 | accented spelling 75,114 vs 1,210 |
| `residence` | `résidence` | 1,201 | accented spelling 63,470 vs 1,201 |
| `entrainement` | `entraînement` | 1,170 | accented spelling 41,570 vs 1,170 |
| `dubai` | `dubaï` | 1,154 | accented spelling 6,102 vs 1,154 |
| `pokemon` | `pokémon` | 1,140 | accented spelling 10,868 vs 1,140 |
| `decouvrir` | `découvrir` | 1,121 | accented spelling 328,166 vs 1,121 |
| `conference` | `conférence` | 1,096 | accented spelling 75,581 vs 1,096 |
| `ingenieur` | `ingénieur` | 1,089 | accented spelling 38,116 vs 1,089 |
| `eclairage` | `éclairage` | 1,079 | accented spelling 36,143 vs 1,079 |
| `president` | `président` | 1,062 | accented spelling 271,479 vs 1,062 |
| `leon` | `léon` | 1,058 | accented spelling 6,580 vs 1,058 |
| `republique` | `république` | 1,057 | accented spelling 76,287 vs 1,057 |
| `methode` | `méthode` | 1,054 | accented spelling 115,683 vs 1,054 |
| `enorme` | `énorme` | 1,031 | accented spelling 39,838 vs 1,031 |
| `cone` | `cône` | 1,028 | accented spelling 13,798 vs 1,028 |
| `revolution` | `révolution` | 1,011 | accented spelling 41,319 vs 1,011 |
| `citroen` | `citroën` | 960 | accented spelling 6,133 vs 960 |
| `cle` | `clé` | 956 | accented spelling 93,773 vs 956 |
| `jesus` | `jésus` | 940 | accented spelling 31,046 vs 940 |
| `fevrier` | `février` | 938 | accented spelling 145,885 vs 938 |
| `hopital` | `hôpital` | 934 | accented spelling 52,445 vs 934 |
| `economie` | `économie` | 934 | accented spelling 120,790 vs 934 |
| `felix` | `félix` | 921 | accented spelling 4,640 vs 921 |
| `demo` | `démo` | 916 | accented spelling 7,644 vs 916 |
| `nes` | `naître` | 916 | accented spelling 4,836 vs 916 |
| `eplucher` | `éplucher` | 915 | accented spelling 6,286 vs 915 |
| `joel` | `joël` | 911 | accented spelling 4,661 vs 911 |
| `debutant` | `débutant` | 909 | accented spelling 21,966 vs 909 |
| `decembre` | `décembre` | 907 | accented spelling 175,305 vs 907 |
| `soiree` | `soirée` | 899 | accented spelling 109,053 vs 899 |
| `reel` | `réel` | 896 | accented spelling 97,945 vs 896 |
| `operation` | `opération` | 895 | accented spelling 116,524 vs 895 |
| `repondre` | `répondre` | 892 | accented spelling 199,494 vs 892 |
| `americain` | `américain` | 887 | accented spelling 130,501 vs 887 |
| `departement` | `département` | 887 | accented spelling 101,267 vs 887 |
| `epreuve` | `épreuve` | 881 | accented spelling 46,498 vs 881 |
| `etiquette` | `étiquette` | 870 | accented spelling 23,081 vs 870 |
| `economique` | `économique` | 867 | accented spelling 156,245 vs 867 |
| `realiser` | `réaliser` | 864 | accented spelling 260,261 vs 864 |
| `deposer` | `déposer` | 856 | accented spelling 68,740 vs 856 |
| `regime` | `régime` | 852 | accented spelling 101,768 vs 852 |
| `definition` | `définition` | 845 | accented spelling 56,717 vs 845 |
| `couter` | `coûter` | 843 | accented spelling 26,087 vs 843 |
| `velo` | `vélo` | 842 | accented spelling 68,546 vs 842 |
| `renovation` | `rénovation` | 836 | accented spelling 41,839 vs 836 |
| `evaluation` | `évaluation` | 828 | accented spelling 73,854 vs 828 |
| `reduction` | `réduction` | 827 | accented spelling 83,467 vs 827 |
| `evaluer` | `évaluer` | 823 | accented spelling 41,021 vs 823 |
| `numerique` | `numérique` | 815 | accented spelling 121,446 vs 815 |
| `telechargement` | `téléchargement` | 807 | accented spelling 36,319 vs 807 |
| `accroitre` | `accroître` | 799 | accented spelling 13,249 vs 799 |
| `etablir` | `établir` | 793 | accented spelling 67,361 vs 793 |
| `etaler` | `étaler` | 792 | accented spelling 10,058 vs 792 |
| `peut-etre` | `peut-être` | 791 | accented spelling 171,057 vs 791 |
| `hote` | `hôte` | 788 | accented spelling 28,544 vs 788 |
| `depart` | `départ` | 786 | accented spelling 126,839 vs 786 |
| `generique` | `générique` | 785 | accented spelling 19,011 vs 785 |
| `prevention` | `prévention` | 782 | accented spelling 50,148 vs 782 |
| `federer` | `fédérer` | 779 | accented spelling 4,802 vs 779 |
| `remy` | `rémy` | 777 | accented spelling 4,000 vs 777 |
| `emission` | `émission` | 773 | accented spelling 74,358 vs 773 |
| `jose` | `josé` | 767 | accented spelling 7,603 vs 767 |
| `fraichement` | `fraîchement` | 767 | accented spelling 5,640 vs 767 |
| `desert` | `désert` | 766 | accented spelling 21,321 vs 766 |
| `legal` | `légal` | 762 | accented spelling 37,513 vs 762 |
| `tot` | `tôt` | 761 | accented spelling 58,211 vs 761 |
| `impot` | `impôt` | 757 | accented spelling 49,390 vs 757 |
| `carre` | `carré` | 753 | accented spelling 40,277 vs 753 |
| `resistance` | `résistance` | 751 | accented spelling 59,957 vs 751 |
| `universite` | `université` | 734 | accented spelling 131,484 vs 734 |
| `equation` | `équation` | 728 | accented spelling 6,199 vs 728 |
| `lea` | `léa` | 726 | accented spelling 4,866 vs 726 |
| `depannage` | `dépannage` | 723 | accented spelling 19,002 vs 723 |
| `federal` | `fédéral` | 721 | accented spelling 35,194 vs 721 |
| `raphael` | `raphaël` | 720 | accented spelling 5,362 vs 720 |
| `reparation` | `réparation` | 719 | accented spelling 43,745 vs 719 |
| `andre` | `andré` | 716 | accented spelling 21,997 vs 716 |
| `echec` | `échec` | 712 | accented spelling 29,651 vs 712 |
| `heritage` | `héritage` | 710 | accented spelling 15,920 vs 710 |
| `veritable` | `véritable` | 704 | accented spelling 115,330 vs 704 |
| `hesitez` | `hésiter` | 703 | accented spelling 46,921 vs 703 |
| `gerard` | `gérard` | 702 | accented spelling 16,596 vs 702 |
| `mecanique` | `mécanique` | 695 | accented spelling 38,415 vs 695 |
| `beton` | `béton` | 693 | accented spelling 29,874 vs 693 |
| `canape` | `canapé` | 680 | accented spelling 24,747 vs 680 |
| `regional` | `régional` | 677 | accented spelling 70,689 vs 677 |
| `decision` | `décision` | 673 | accented spelling 127,960 vs 673 |
| `comite` | `comité` | 673 | accented spelling 85,951 vs 673 |
| `precision` | `précision` | 661 | accented spelling 43,739 vs 661 |
| `drole` | `drôle` | 650 | accented spelling 28,226 vs 650 |
| `etudier` | `étudier` | 648 | accented spelling 45,627 vs 648 |
| `echelle` | `échelle` | 639 | accented spelling 48,200 vs 639 |
| `defaut` | `défaut` | 638 | accented spelling 78,597 vs 638 |
| `eveil` | `éveil` | 626 | accented spelling 10,274 vs 626 |
| `genial` | `génial` | 612 | accented spelling 23,028 vs 612 |
| `lycee` | `lycée` | 608 | accented spelling 43,665 vs 608 |
| `preparation` | `préparation` | 608 | accented spelling 91,378 vs 608 |
| `reseaux` | `réseau` | 606 | accented spelling 26,546 vs 606 |
| `memorial` | `mémorial` | 605 | accented spelling 3,493 vs 605 |
| `epoque` | `époque` | 599 | accented spelling 109,724 vs 599 |
| `michele` | `michèle` | 582 | accented spelling 5,414 vs 582 |
| `enchainer` | `enchaîner` | 571 | accented spelling 9,203 vs 571 |
| `crane` | `crâne` | 567 | accented spelling 8,052 vs 567 |
| `decouvrez` | `découvrir` | 565 | accented spelling 62,208 vs 565 |
| `reformer` | `réformer` | 565 | accented spelling 5,056 vs 565 |
| `strategie` | `stratégie` | 564 | accented spelling 96,730 vs 564 |
| `epaisseur` | `épaisseur` | 563 | accented spelling 25,005 vs 563 |
| `cedric` | `cédric` | 562 | accented spelling 6,504 vs 562 |
| `equipements` | `équipement` | 561 | accented spelling 32,074 vs 561 |
| `competition` | `compétition` | 560 | accented spelling 45,422 vs 560 |
| `surcroit` | `surcroît` | 553 | accented spelling 4,607 vs 553 |
| `couteux` | `coûteux` | 552 | accented spelling 11,993 vs 552 |
| `hotesse` | `hôtesse` | 550 | accented spelling 3,413 vs 550 |
| `herault` | `hérault` | 546 | accented spelling 5,664 vs 546 |
| `federation` | `fédération` | 546 | accented spelling 43,759 vs 546 |
| `developper` | `développer` | 544 | accented spelling 131,827 vs 544 |
| `decrire` | `décrire` | 541 | accented spelling 41,185 vs 541 |
| `senegal` | `sénégal` | 540 | accented spelling 17,279 vs 540 |
| `etang` | `étang` | 538 | accented spelling 8,051 vs 538 |
| `communaute` | `communauté` | 538 | accented spelling 127,116 vs 538 |
| `lacher` | `lâcher` | 535 | accented spelling 17,435 vs 535 |
| `echarpe` | `écharpe` | 534 | accented spelling 6,774 vs 534 |
| `elaborer` | `élaborer` | 531 | accented spelling 24,721 vs 531 |
| `geneve` | `genève` | 531 | accented spelling 32,184 vs 531 |
| `stephanie` | `stéphanie` | 530 | accented spelling 6,782 vs 530 |
| `scenario` | `scénario` | 528 | accented spelling 33,456 vs 528 |
| `sebastien` | `sébastien` | 527 | accented spelling 14,000 vs 527 |
| `evasion` | `évasion` | 527 | accented spelling 8,317 vs 527 |
| `imperial` | `impérial` | 526 | accented spelling 5,834 vs 526 |
| `ecologique` | `écologique` | 524 | accented spelling 39,315 vs 524 |
| `controleur` | `contrôleur` | 523 | accented spelling 12,402 vs 523 |
| `medicament` | `médicament` | 522 | accented spelling 55,735 vs 522 |
| `elan` | `élan` | 520 | accented spelling 9,204 vs 520 |
| `verifier` | `vérifier` | 518 | accented spelling 84,681 vs 518 |
| `defi` | `défi` | 511 | accented spelling 52,400 vs 511 |
| `reservation` | `réservation` | 510 | accented spelling 52,579 vs 510 |
| `isere` | `isère` | 509 | accented spelling 6,629 vs 509 |
| `integral` | `intégral` | 508 | accented spelling 16,649 vs 508 |
| `toi-meme` | `toi-même` | 506 | accented spelling 4,908 vs 506 |
| `europeen` | `européen` | 506 | accented spelling 129,702 vs 506 |
| `academie` | `académie` | 502 | accented spelling 27,811 vs 502 |
| `quantite` | `quantité` | 499 | accented spelling 70,388 vs 499 |
| `presence` | `présence` | 498 | accented spelling 119,810 vs 498 |
| `tele` | `télé` | 498 | accented spelling 27,439 vs 498 |
| `beaute` | `beauté` | 497 | accented spelling 82,513 vs 497 |
| `ecriture` | `écriture` | 496 | accented spelling 53,195 vs 496 |
| `declaration` | `déclaration` | 495 | accented spelling 74,217 vs 495 |
| `vous-meme` | `vous-même` | 489 | accented spelling 26,961 vs 489 |
| `eclair` | `éclair` | 488 | accented spelling 12,592 vs 488 |
| `preparer` | `préparer` | 486 | accented spelling 105,545 vs 486 |
| `enchainement` | `enchaînement` | 485 | accented spelling 2,751 vs 485 |
| `possibilite` | `possibilité` | 483 | accented spelling 154,325 vs 483 |
| `details` | `détail` | 483 | accented spelling 46,885 vs 483 |
| `al-qaida` | `al-qaïda` | 483 | accented spelling 2,786 vs 483 |
| `piqure` | `piqûre` | 482 | accented spelling 3,921 vs 482 |
| `algerien` | `algérien` | 479 | accented spelling 16,137 vs 479 |
| `ecolo` | `écolo` | 478 | accented spelling 4,047 vs 478 |
| `emotion` | `émotion` | 477 | accented spelling 38,542 vs 477 |
| `actualite` | `actualité` | 477 | accented spelling 75,046 vs 477 |
| `specialiste` | `spécialiste` | 475 | accented spelling 73,316 vs 475 |
| `echanger` | `échanger` | 475 | accented spelling 37,252 vs 475 |
| `valerie` | `valérie` | 472 | accented spelling 13,394 vs 472 |
| `schema` | `schéma` | 469 | accented spelling 21,918 vs 469 |
| `baton` | `bâton` | 466 | accented spelling 9,864 vs 466 |
| `operations` | `opération` | 463 | accented spelling 32,783 vs 463 |
| `etonnant` | `étonnant` | 461 | accented spelling 22,308 vs 461 |
| `comptabilite` | `comptabilité` | 460 | accented spelling 19,288 vs 460 |
| `consulte` | `consulter` | 459 | accented spelling 11,529 vs 459 |
| `duree` | `durée` | 458 | accented spelling 145,299 vs 458 |
| `lyceen` | `lycéen` | 457 | accented spelling 7,202 vs 457 |
| `temoignage` | `témoignage` | 456 | accented spelling 34,825 vs 456 |
| `thai` | `thaï` | 455 | accented spelling 3,336 vs 455 |
| `aeroport` | `aéroport` | 450 | accented spelling 54,120 vs 450 |
| `prenom` | `prénom` | 447 | accented spelling 31,072 vs 447 |
| `capacite` | `capacité` | 445 | accented spelling 125,849 vs 445 |
| `operateur` | `opérateur` | 443 | accented spelling 38,992 vs 443 |
| `traitre` | `traître` | 442 | accented spelling 2,267 vs 442 |
| `carrement` | `carrément` | 441 | accented spelling 10,749 vs 441 |
| `metallique` | `métallique` | 441 | accented spelling 20,875 vs 441 |
| `expedition` | `expédition` | 440 | accented spelling 37,280 vs 440 |
| `amitie` | `amitié` | 440 | accented spelling 31,109 vs 440 |
| `dome` | `dôme` | 439 | accented spelling 5,846 vs 439 |
| `decor` | `décor` | 437 | accented spelling 35,187 vs 437 |
| `chretien` | `chrétien` | 435 | accented spelling 27,145 vs 435 |
| `chomage` | `chômage` | 432 | accented spelling 28,381 vs 432 |
| `celine` | `céline` | 432 | accented spelling 9,038 vs 432 |
| `independant` | `indépendant` | 431 | accented spelling 54,305 vs 431 |
| `negatif` | `négatif` | 431 | accented spelling 28,692 vs 431 |
| `epicerie` | `épicerie` | 430 | accented spelling 8,968 vs 430 |
| `facade` | `façade` | 428 | accented spelling 25,205 vs 428 |
| `craque` | `craquer` | 426 | accented spelling 2,855 vs 426 |
| `etudes` | `étude` | 424 | accented spelling 62,619 vs 424 |
| `ble` | `blé` | 420 | accented spelling 15,232 vs 420 |
| `assemblee` | `assemblée` | 420 | accented spelling 64,210 vs 420 |
| `ecrin` | `écrin` | 419 | accented spelling 5,980 vs 419 |
| `entrainer` | `entraîner` | 418 | accented spelling 47,155 vs 418 |
| `reussir` | `réussir` | 402 | accented spelling 83,821 vs 402 |
| `demon` | `démon` | 401 | accented spelling 9,256 vs 401 |
| `aie` | `aïe` | 401 | accented spelling 2,015 vs 401 |
| `clement` | `clément` | 399 | accented spelling 9,594 vs 399 |
| `affut` | `affût` | 398 | accented spelling 2,930 vs 398 |
| `feminin` | `féminin` | 397 | accented spelling 36,511 vs 397 |
| `entraineur` | `entraîneur` | 396 | accented spelling 17,841 vs 396 |
| `melanie` | `mélanie` | 395 | accented spelling 4,665 vs 395 |
| `educatif` | `éducatif` | 394 | accented spelling 19,921 vs 394 |
| `equitation` | `équitation` | 393 | accented spelling 5,442 vs 393 |
| `benin` | `bénin` | 391 | accented spelling 7,728 vs 391 |
| `redaction` | `rédaction` | 391 | accented spelling 43,754 vs 391 |
| `medina` | `médina` | 391 | accented spelling 2,006 vs 391 |
| `leopard` | `léopard` | 390 | accented spelling 2,444 vs 390 |
| `penis` | `pénis` | 390 | accented spelling 7,032 vs 390 |
| `recent` | `récent` | 388 | accented spelling 47,353 vs 388 |
| `symptome` | `symptôme` | 380 | accented spelling 20,843 vs 380 |
| `loic` | `loïc` | 379 | accented spelling 3,342 vs 379 |
| `mosaique` | `mosaïque` | 374 | accented spelling 6,000 vs 374 |
| `proximite` | `proximité` | 370 | accented spelling 89,488 vs 370 |
| `ameliorer` | `améliorer` | 370 | accented spelling 135,671 vs 370 |
| `amerique` | `amérique` | 368 | accented spelling 20,827 vs 368 |
| `revision` | `révision` | 365 | accented spelling 21,844 vs 365 |
| `controler` | `contrôler` | 364 | accented spelling 52,142 vs 364 |
| `these` | `thèse` | 358 | accented spelling 18,463 vs 358 |
| `rafraichissement` | `rafraîchissement` | 358 | accented spelling 2,427 vs 358 |
| `ecris` | `écrire` | 357 | accented spelling 6,477 vs 357 |
| `reduire` | `réduire` | 356 | accented spelling 126,939 vs 356 |
| `anais` | `anaïs` | 355 | accented spelling 2,130 vs 355 |
| `repertoire` | `répertoire` | 351 | accented spelling 25,465 vs 351 |
| `legume` | `légume` | 351 | accented spelling 33,411 vs 351 |
| `resolution` | `résolution` | 349 | accented spelling 46,672 vs 349 |
| `egoutter` | `égoutter` | 349 | accented spelling 6,558 vs 349 |
| `precis` | `précis` | 348 | accented spelling 60,136 vs 348 |
| `theo` | `théo` | 347 | accented spelling 2,717 vs 347 |
| `ecouteur` | `écouteur` | 347 | accented spelling 4,632 vs 347 |
| `developpeur` | `développeur` | 345 | accented spelling 22,044 vs 345 |
| `resultats` | `résultat` | 344 | accented spelling 82,367 vs 344 |
| `emissions` | `émission` | 344 | accented spelling 16,596 vs 344 |
| `eglise` | `église` | 344 | accented spelling 80,183 vs 344 |
| `drome` | `drôme` | 344 | accented spelling 4,392 vs 344 |
| `chambery` | `chambéry` | 343 | accented spelling 3,834 vs 343 |
| `unite` | `unité` | 339 | accented spelling 73,907 vs 339 |
| `repond` | `répondre` | 338 | accented spelling 20,163 vs 338 |
| `identite` | `identité` | 337 | accented spelling 55,588 vs 337 |
| `arome` | `arôme` | 334 | accented spelling 13,340 vs 334 |
| `desir` | `désir` | 331 | accented spelling 35,348 vs 331 |
| `agnes` | `agnès` | 331 | accented spelling 5,650 vs 331 |
| `eliminer` | `éliminer` | 329 | accented spelling 35,097 vs 329 |
| `reservoir` | `réservoir` | 329 | accented spelling 17,230 vs 329 |
| `eugene` | `eugène` | 326 | accented spelling 4,158 vs 326 |
| `degustation` | `dégustation` | 325 | accented spelling 15,726 vs 325 |
| `depend` | `dépendre` | 324 | accented spelling 20,274 vs 324 |
| `seminaire` | `séminaire` | 324 | accented spelling 25,889 vs 324 |
| `educateur` | `éducateur` | 323 | accented spelling 7,042 vs 323 |
| `haiti` | `haïti` | 323 | accented spelling 8,969 vs 323 |
| `editer` | `éditer` | 322 | accented spelling 18,058 vs 322 |
| `equivalent` | `équivalent` | 320 | accented spelling 30,368 vs 320 |
| `gerald` | `gérald` | 318 | accented spelling 2,926 vs 318 |
| `ecrans` | `écran` | 318 | accented spelling 10,858 vs 318 |
| `memo` | `mémo` | 315 | accented spelling 1,798 vs 315 |
| `demarrage` | `démarrage` | 315 | accented spelling 24,861 vs 315 |
| `eclat` | `éclat` | 315 | accented spelling 16,007 vs 315 |
| `desormais` | `désormais` | 313 | accented spelling 130,436 vs 313 |
| `finistere` | `finistère` | 312 | accented spelling 4,919 vs 312 |
| `detective` | `détective` | 312 | accented spelling 4,080 vs 312 |
| `delais` | `délai` | 312 | accented spelling 22,454 vs 312 |
| `demenagement` | `déménagement` | 311 | accented spelling 19,736 vs 311 |
| `echantillon` | `échantillon` | 310 | accented spelling 17,952 vs 310 |
| `reussite` | `réussite` | 308 | accented spelling 50,768 vs 308 |
| `neon` | `néon` | 308 | accented spelling 2,537 vs 308 |
| `reveil` | `réveil` | 305 | accented spelling 15,069 vs 305 |
| `ingredients` | `ingrédient` | 300 | accented spelling 27,129 vs 300 |
| `epilation` | `épilation` | 300 | accented spelling 5,435 vs 300 |
| `echappement` | `échappement` | 300 | accented spelling 5,360 vs 300 |
| `delai` | `délai` | 299 | accented spelling 102,987 vs 299 |
| `speculoos` | `spéculoos` | 298 | accented spelling 1,826 vs 298 |
| `bruleur` | `brûleur` | 298 | accented spelling 2,842 vs 298 |
| `redemption` | `rédemption` | 298 | accented spelling 1,939 vs 298 |
| `consequence` | `conséquence` | 296 | accented spelling 58,419 vs 296 |
| `echo` | `écho` | 294 | accented spelling 15,261 vs 294 |
| `hotellerie` | `hôtellerie` | 294 | accented spelling 6,563 vs 294 |
| `ingredient` | `ingrédient` | 294 | accented spelling 33,870 vs 294 |
| `economies` | `économie` | 293 | accented spelling 15,996 vs 293 |
| `cosmetique` | `cosmétique` | 292 | accented spelling 15,823 vs 292 |
| `remi` | `rémi` | 291 | accented spelling 4,089 vs 291 |
| `recit` | `récit` | 291 | accented spelling 35,344 vs 291 |
| `patissier` | `pâtissier` | 291 | accented spelling 4,195 vs 291 |
| `legion` | `légion` | 289 | accented spelling 8,044 vs 289 |
| `prevu` | `prévoir` | 288 | accented spelling 34,488 vs 288 |
| `serieusement` | `sérieusement` | 287 | accented spelling 15,783 vs 287 |
| `createur` | `créateur` | 286 | accented spelling 39,050 vs 286 |
| `valery` | `valéry` | 283 | accented spelling 1,874 vs 283 |
| `personnalite` | `personnalité` | 283 | accented spelling 42,191 vs 283 |
| `stereo` | `stéréo` | 282 | accented spelling 6,409 vs 282 |
| `detection` | `détection` | 280 | accented spelling 17,251 vs 280 |
| `evier` | `évier` | 277 | accented spelling 5,824 vs 277 |
| `deguisement` | `déguisement` | 277 | accented spelling 10,060 vs 277 |
| `cesar` | `césar` | 276 | accented spelling 6,816 vs 276 |
| `jerusalem` | `jérusalem` | 276 | accented spelling 11,762 vs 276 |
| `bien-etre` | `bien-être` | 275 | accented spelling 49,454 vs 275 |
| `exclusivite` | `exclusivité` | 275 | accented spelling 11,735 vs 275 |
| `seance` | `séance` | 274 | accented spelling 83,142 vs 274 |
| `conge` | `congé` | 274 | accented spelling 21,397 vs 274 |
| `evidence` | `évidence` | 273 | accented spelling 26,751 vs 273 |
| `fee` | `fée` | 273 | accented spelling 11,270 vs 273 |
| `detecteur` | `détecteur` | 273 | accented spelling 10,992 vs 273 |
| `ecraser` | `écraser` | 273 | accented spelling 11,929 vs 273 |
| `etat-major` | `état-major` | 273 | accented spelling 3,451 vs 273 |
| `croitre` | `croître` | 272 | accented spelling 6,732 vs 272 |
| `celeste` | `céleste` | 272 | accented spelling 6,414 vs 272 |
| `materiau` | `matériau` | 270 | accented spelling 56,656 vs 270 |
| `croisiere` | `croisière` | 270 | accented spelling 16,037 vs 270 |
| `epoxy` | `époxy` | 269 | accented spelling 2,444 vs 269 |
| `deplacement` | `déplacement` | 267 | accented spelling 46,233 vs 267 |
| `veranda` | `véranda` | 266 | accented spelling 6,009 vs 266 |
| `separation` | `séparation` | 266 | accented spelling 19,288 vs 266 |
| `economiste` | `économiste` | 265 | accented spelling 8,209 vs 265 |
| `crea` | `créer` | 265 | accented spelling 1,748 vs 265 |
| `evident` | `évident` | 260 | accented spelling 31,507 vs 260 |
| `equitable` | `équitable` | 260 | accented spelling 11,894 vs 260 |
| `equestre` | `équestre` | 259 | accented spelling 5,239 vs 259 |
| `regionale` | `régional` | 259 | accented spelling 14,505 vs 259 |
| `gael` | `gaël` | 258 | accented spelling 2,180 vs 258 |
| `coutent` | `coûter` | 258 | accented spelling 2,062 vs 258 |
| `nouveaute` | `nouveauté` | 257 | accented spelling 30,006 vs 257 |
| `regulation` | `régulation` | 257 | accented spelling 16,604 vs 257 |
| `beyonce` | `beyoncé` | 257 | accented spelling 1,643 vs 257 |
| `bouches-du-rhone` | `bouches-du-rhône` | 257 | accented spelling 3,339 vs 257 |
| `resistant` | `résistant` | 256 | accented spelling 30,946 vs 256 |
| `litteraire` | `littéraire` | 256 | accented spelling 23,241 vs 256 |
| `mineral` | `minéral` | 254 | accented spelling 15,845 vs 254 |
| `irene` | `irène` | 254 | accented spelling 1,745 vs 254 |
| `geant` | `géant` | 253 | accented spelling 30,331 vs 253 |
| `photovoltaique` | `photovoltaïque` | 253 | accented spelling 7,336 vs 253 |
| `preciser` | `préciser` | 253 | accented spelling 66,433 vs 253 |
| `epreuves` | `épreuve` | 252 | accented spelling 10,832 vs 252 |
| `europeenne` | `européen` | 252 | accented spelling 30,529 vs 252 |
| `daniele` | `danièle` | 252 | accented spelling 1,564 vs 252 |
| `cine` | `ciné` | 251 | accented spelling 4,870 vs 251 |
| `brulure` | `brûlure` | 250 | accented spelling 4,605 vs 250 |
| `herve` | `hervé` | 250 | accented spelling 9,940 vs 250 |
| `besancon` | `besançon` | 250 | accented spelling 5,723 vs 250 |
| `egypte` | `égypte` | 249 | accented spelling 15,214 vs 249 |
| `ecart` | `écart` | 248 | accented spelling 22,562 vs 248 |
| `regal` | `régal` | 248 | accented spelling 7,495 vs 248 |
| `beatrice` | `béatrice` | 248 | accented spelling 3,308 vs 248 |
| `reaction` | `réaction` | 247 | accented spelling 41,752 vs 247 |
| `emetteur` | `émetteur` | 247 | accented spelling 7,883 vs 247 |
| `materiaux` | `matériau` | 247 | accented spelling 31,807 vs 247 |
| `vallee` | `vallée` | 246 | accented spelling 34,859 vs 246 |
| `eloge` | `éloge` | 246 | accented spelling 3,858 vs 246 |
| `pedagogique` | `pédagogique` | 246 | accented spelling 36,622 vs 246 |
| `preparateur` | `préparateur` | 242 | accented spelling 2,670 vs 242 |
| `immediatement` | `immédiatement` | 240 | accented spelling 58,298 vs 240 |
| `modalites` | `modalité` | 240 | accented spelling 20,063 vs 240 |
| `determiner` | `déterminer` | 239 | accented spelling 55,214 vs 239 |
| `theodore` | `théodore` | 239 | accented spelling 1,454 vs 239 |
| `cooperation` | `coopération` | 239 | accented spelling 40,685 vs 239 |
| `saone-et-loire` | `saône-et-loire` | 239 | accented spelling 1,572 vs 239 |
| `ceramique` | `céramique` | 238 | accented spelling 15,991 vs 238 |
| `emincer` | `émincer` | 238 | accented spelling 4,322 vs 238 |
| `recemment` | `récemment` | 238 | accented spelling 59,879 vs 238 |
| `spe` | `spé` | 236 | accented spelling 1,315 vs 236 |
| `specifique` | `spécifique` | 236 | accented spelling 72,989 vs 236 |
| `electron` | `électron` | 234 | accented spelling 1,758 vs 234 |
| `enigme` | `énigme` | 234 | accented spelling 6,787 vs 234 |
| `musee` | `musée` | 234 | accented spelling 83,383 vs 234 |
| `disponibilite` | `disponibilité` | 233 | accented spelling 36,002 vs 233 |
| `reflexe` | `réflexe` | 233 | accented spelling 7,565 vs 233 |
| `amelioration` | `amélioration` | 233 | accented spelling 55,133 vs 233 |
| `moise` | `moïse` | 232 | accented spelling 4,633 vs 232 |
| `special` | `spécial` | 232 | accented spelling 85,942 vs 232 |
| `egal` | `égal` | 232 | accented spelling 25,627 vs 232 |
| `diner` | `dîner` | 231 | accented spelling 29,585 vs 231 |
| `prevoir` | `prévoir` | 231 | accented spelling 133,632 vs 231 |
| `camescope` | `caméscope` | 231 | accented spelling 1,596 vs 231 |
| `regis` | `régir` | 230 | accented spelling 2,358 vs 230 |
| `recois` | `recevoir` | 229 | accented spelling 3,620 vs 229 |
| `emulateur` | `émulateur` | 229 | accented spelling 2,691 vs 229 |
| `solidarite` | `solidarité` | 228 | accented spelling 41,297 vs 228 |
| `foulee` | `foulée` | 227 | accented spelling 8,500 vs 227 |
| `serum` | `sérum` | 227 | accented spelling 6,185 vs 227 |
| `frejus` | `fréjus` | 225 | accented spelling 1,736 vs 225 |
| `theorie` | `théorie` | 225 | accented spelling 34,714 vs 225 |
| `hotes` | `hôte` | 225 | accented spelling 12,837 vs 225 |
| `referentiel` | `référentiel` | 225 | accented spelling 9,732 vs 225 |
| `mobilite` | `mobilité` | 222 | accented spelling 39,253 vs 222 |
| `prepa` | `prépa` | 220 | accented spelling 4,018 vs 220 |
| `eteindre` | `éteindre` | 220 | accented spelling 10,827 vs 220 |
| `creations` | `création` | 219 | accented spelling 16,588 vs 219 |
| `democratie` | `démocratie` | 219 | accented spelling 37,503 vs 219 |
| `concu` | `concevoir` | 217 | accented spelling 27,477 vs 217 |
| `cecile` | `cécile` | 217 | accented spelling 8,048 vs 217 |
| `liberation` | `libération` | 217 | accented spelling 31,475 vs 217 |
| `consequent` | `conséquent` | 216 | accented spelling 40,388 vs 216 |
| `commercant` | `commerçant` | 216 | accented spelling 16,668 vs 216 |
| `alinea` | `alinéa` | 216 | accented spelling 18,159 vs 216 |
| `conseillere` | `conseiller` | 215 | accented spelling 4,344 vs 215 |
| `pekin` | `pékin` | 212 | accented spelling 9,496 vs 212 |
| `deplacer` | `déplacer` | 212 | accented spelling 21,579 vs 212 |
| `mecanisme` | `mécanisme` | 212 | accented spelling 27,202 vs 212 |
| `faience` | `faïence` | 209 | accented spelling 2,279 vs 209 |
| `bresil` | `brésil` | 209 | accented spelling 24,757 vs 209 |
| `deni` | `déni` | 209 | accented spelling 3,442 vs 209 |
| `demonstration` | `démonstration` | 208 | accented spelling 17,851 vs 208 |
| `editions` | `édition` | 208 | accented spelling 20,506 vs 208 |
| `repondu` | `répondre` | 208 | accented spelling 14,928 vs 208 |
| `ejaculation` | `éjaculation` | 208 | accented spelling 2,456 vs 208 |
| `retroviseur` | `rétroviseur` | 207 | accented spelling 2,822 vs 207 |
| `phenix` | `phénix` | 207 | accented spelling 1,556 vs 207 |
| `hopitaux` | `hôpital` | 207 | accented spelling 7,382 vs 207 |
| `cote-d'or` | `côte-d'or` | 207 | accented spelling 1,200 vs 207 |
| `verification` | `vérification` | 206 | accented spelling 25,454 vs 206 |
| `editorial` | `éditorial` | 205 | accented spelling 9,007 vs 205 |
| `prevenir` | `prévenir` | 205 | accented spelling 42,276 vs 205 |
| `demarrer` | `démarrer` | 205 | accented spelling 33,905 vs 205 |
| `evoquant` | `évoquer` | 204 | accented spelling 3,119 vs 204 |
| `couteuse` | `coûteux` | 204 | accented spelling 1,803 vs 204 |
| `caraibe` | `caraïbe` | 204 | accented spelling 1,830 vs 204 |
| `batir` | `bâtir` | 203 | accented spelling 17,734 vs 203 |
| `seoul` | `séoul` | 203 | accented spelling 2,430 vs 203 |
| `etendre` | `étendre` | 202 | accented spelling 19,048 vs 202 |
| `amenager` | `aménager` | 201 | accented spelling 19,726 vs 201 |
| `apprecier` | `apprécier` | 200 | accented spelling 68,799 vs 200 |
| `regulateur` | `régulateur` | 200 | accented spelling 8,624 vs 200 |
| `celebration` | `célébration` | 200 | accented spelling 11,256 vs 200 |
| `melanger` | `mélanger` | 200 | accented spelling 63,441 vs 200 |
| `elaboration` | `élaboration` | 199 | accented spelling 23,702 vs 199 |
| `evoluer` | `évoluer` | 198 | accented spelling 52,488 vs 198 |
| `napoleon` | `napoléon` | 198 | accented spelling 7,867 vs 198 |
| `delice` | `délice` | 198 | accented spelling 8,723 vs 198 |
| `evacuation` | `évacuation` | 197 | accented spelling 12,572 vs 197 |
| `editeurs` | `éditeur` | 197 | accented spelling 7,708 vs 197 |
| `specification` | `spécification` | 197 | accented spelling 8,279 vs 197 |
| `infidele` | `infidèle` | 197 | accented spelling 2,012 vs 197 |
| `taiwanais` | `taïwanais` | 195 | accented spelling 1,245 vs 195 |
| `oter` | `ôter` | 195 | accented spelling 5,441 vs 195 |
| `ardeche` | `ardèche` | 195 | accented spelling 5,800 vs 195 |
| `georgie` | `géorgie` | 195 | accented spelling 3,686 vs 195 |
| `mecanicien` | `mécanicien` | 195 | accented spelling 3,849 vs 195 |
| `aerien` | `aérien` | 194 | accented spelling 25,394 vs 194 |
| `mechant` | `méchant` | 193 | accented spelling 13,602 vs 193 |
| `barriere` | `barrière` | 193 | accented spelling 16,459 vs 193 |
| `departemental` | `départemental` | 192 | accented spelling 24,224 vs 192 |
| `concrete` | `concret` | 191 | accented spelling 3,613 vs 191 |
| `publicite` | `publicité` | 190 | accented spelling 53,442 vs 190 |
| `renover` | `rénover` | 190 | accented spelling 15,860 vs 190 |
| `lecon` | `leçon` | 190 | accented spelling 20,528 vs 190 |
| `reputation` | `réputation` | 190 | accented spelling 23,500 vs 190 |
| `heros` | `héros` | 190 | accented spelling 37,586 vs 190 |
| `generaux` | `général` | 189 | accented spelling 9,647 vs 189 |
| `reversible` | `réversible` | 189 | accented spelling 5,487 vs 189 |
| `litterature` | `littérature` | 188 | accented spelling 33,692 vs 188 |
| `etapes` | `étape` | 188 | accented spelling 27,344 vs 188 |
| `soirees` | `soirée` | 188 | accented spelling 10,940 vs 188 |
| `eventuel` | `éventuel` | 187 | accented spelling 28,902 vs 187 |
| `defendre` | `défendre` | 186 | accented spelling 39,893 vs 186 |
| `cheminee` | `cheminée` | 186 | accented spelling 18,507 vs 186 |
| `chatain` | `châtain` | 185 | accented spelling 1,184 vs 185 |
| `cliche` | `cliché` | 185 | accented spelling 13,707 vs 185 |
| `moi-meme` | `moi-même` | 185 | accented spelling 19,409 vs 185 |
| `economiser` | `économiser` | 185 | accented spelling 19,327 vs 185 |
| `baccalaureat` | `baccalauréat` | 184 | accented spelling 10,889 vs 184 |
| `revelation` | `révélation` | 184 | accented spelling 13,475 vs 184 |
| `secretariat` | `secrétariat` | 183 | accented spelling 13,331 vs 183 |
| `fantome` | `fantôme` | 183 | accented spelling 9,122 vs 183 |
| `region` | `région` | 182 | accented spelling 239,686 vs 182 |
| `etrangers` | `étranger` | 182 | accented spelling 19,907 vs 182 |
| `regulier` | `régulier` | 182 | accented spelling 36,029 vs 182 |
| `ethique` | `éthique` | 182 | accented spelling 23,132 vs 182 |
| `delicieux` | `délicieux` | 182 | accented spelling 32,169 vs 182 |
| `entrepot` | `entrepôt` | 181 | accented spelling 9,493 vs 181 |
| `bresilien` | `brésilien` | 181 | accented spelling 12,491 vs 181 |
| `veronique` | `véronique` | 181 | accented spelling 7,385 vs 181 |
| `prefet` | `préfet` | 180 | accented spelling 16,563 vs 180 |
| `neanmoins` | `néanmoins` | 180 | accented spelling 51,703 vs 180 |
| `compiegne` | `compiègne` | 180 | accented spelling 2,202 vs 180 |
| `handicape` | `handicapé` | 179 | accented spelling 16,729 vs 179 |
| `mathematique` | `mathématique` | 179 | accented spelling 5,676 vs 179 |
| `decider` | `décider` | 179 | accented spelling 103,053 vs 179 |
| `aussitot` | `aussitôt` | 178 | accented spelling 16,604 vs 178 |
| `etats` | `état` | 178 | accented spelling 24,794 vs 178 |
| `depression` | `dépression` | 177 | accented spelling 15,934 vs 177 |
| `e-reputation` | `e-réputation` | 177 | accented spelling 1,926 vs 177 |
| `karate` | `karaté` | 177 | accented spelling 2,400 vs 177 |
| `resolu` | `résoudre` | 176 | accented spelling 5,603 vs 176 |
| `competent` | `compétent` | 176 | accented spelling 21,194 vs 176 |
| `amelie` | `amélie` | 176 | accented spelling 5,220 vs 176 |
| `reparer` | `réparer` | 175 | accented spelling 23,590 vs 175 |
| `specialement` | `spécialement` | 175 | accented spelling 36,924 vs 175 |
| `negative` | `négatif` | 175 | accented spelling 4,512 vs 175 |
| `ecuries` | `écurie` | 175 | accented spelling 1,150 vs 175 |
| `etudiants` | `étudiant` | 175 | accented spelling 45,945 vs 175 |
| `assistee` | `assister` | 174 | accented spelling 2,286 vs 174 |
| `prevoyance` | `prévoyance` | 173 | accented spelling 9,257 vs 173 |
| `creature` | `créature` | 172 | accented spelling 12,580 vs 172 |
| `veritablement` | `véritablement` | 172 | accented spelling 12,936 vs 172 |
| `magnetique` | `magnétique` | 171 | accented spelling 13,182 vs 171 |
| `angelique` | `angélique` | 171 | accented spelling 2,875 vs 171 |
| `chateaux` | `château` | 171 | accented spelling 4,195 vs 171 |
| `decouvre` | `découvrir` | 170 | accented spelling 16,638 vs 170 |
| `conde` | `condé` | 170 | accented spelling 1,371 vs 170 |
| `karaoke` | `karaoké` | 169 | accented spelling 2,014 vs 169 |
| `eternelle` | `éternel` | 168 | accented spelling 3,795 vs 168 |
| `faculte` | `faculté` | 168 | accented spelling 23,678 vs 168 |
| `creatif` | `créatif` | 168 | accented spelling 24,652 vs 168 |
| `plie` | `plier` | 168 | accented spelling 1,451 vs 168 |
| `abbe` | `abbé` | 167 | accented spelling 7,794 vs 167 |
| `determination` | `détermination` | 167 | accented spelling 15,129 vs 167 |
| `resoudre` | `résoudre` | 166 | accented spelling 44,402 vs 166 |
| `chateauroux` | `châteauroux` | 166 | accented spelling 1,400 vs 166 |
| `methodologie` | `méthodologie` | 166 | accented spelling 11,655 vs 166 |
| `strategies` | `stratégie` | 166 | accented spelling 13,445 vs 166 |
| `la-bas` | `là-bas` | 165 | accented spelling 16,360 vs 165 |
| `immediate` | `immédiat` | 165 | accented spelling 8,995 vs 165 |
| `vegetal` | `végétal` | 164 | accented spelling 29,495 vs 164 |
| `leopold` | `léopold` | 164 | accented spelling 1,886 vs 164 |
| `erable` | `érable` | 163 | accented spelling 7,499 vs 163 |
| `temoin` | `témoin` | 163 | accented spelling 32,786 vs 163 |
| `experimental` | `expérimental` | 162 | accented spelling 7,118 vs 162 |
| `hesiter` | `hésiter` | 162 | accented spelling 73,089 vs 162 |
| `creteil` | `créteil` | 162 | accented spelling 3,410 vs 162 |
| `etrangement` | `étrangement` | 161 | accented spelling 3,436 vs 161 |
| `methodes` | `méthode` | 161 | accented spelling 29,761 vs 161 |
| `gisele` | `gisèle` | 161 | accented spelling 1,210 vs 161 |
| `benevolat` | `bénévolat` | 161 | accented spelling 3,509 vs 161 |
| `demarre` | `démarrer` | 161 | accented spelling 8,083 vs 161 |
| `supplement` | `supplément` | 160 | accented spelling 20,463 vs 160 |
| `ecrivain` | `écrivain` | 160 | accented spelling 27,109 vs 160 |
| `liberal` | `libéral` | 159 | accented spelling 17,566 vs 159 |
| `lui-meme` | `lui-même` | 159 | accented spelling 61,421 vs 159 |
| `eduquer` | `éduquer` | 159 | accented spelling 4,323 vs 159 |
| `ecritures` | `écriture` | 157 | accented spelling 2,814 vs 157 |
| `majorite` | `majorité` | 157 | accented spelling 72,000 vs 157 |
| `adequat` | `adéquat` | 157 | accented spelling 12,842 vs 157 |
| `roti` | `rôti` | 157 | accented spelling 4,588 vs 157 |
| `penetration` | `pénétration` | 157 | accented spelling 6,175 vs 157 |
| `baisee` | `baiser` | 157 | accented spelling 806 vs 157 |
| `chatelet` | `châtelet` | 156 | accented spelling 1,547 vs 156 |
| `ecureuil` | `écureuil` | 156 | accented spelling 2,616 vs 156 |
| `comprehension` | `compréhension` | 156 | accented spelling 31,876 vs 156 |
| `emulation` | `émulation` | 156 | accented spelling 2,469 vs 156 |
| `marlene` | `marlène` | 156 | accented spelling 1,282 vs 156 |
| `gue` | `gué` | 156 | accented spelling 1,142 vs 156 |
| `acquerir` | `acquérir` | 154 | accented spelling 46,099 vs 154 |
| `lefevre` | `lefèvre` | 154 | accented spelling 770 vs 154 |
| `autorite` | `autorité` | 154 | accented spelling 82,148 vs 154 |
| `discretion` | `discrétion` | 154 | accented spelling 9,933 vs 154 |
| `debouchage` | `débouchage` | 154 | accented spelling 4,047 vs 154 |
| `desirez` | `désirer` | 153 | accented spelling 9,300 vs 153 |
| `nucleaire` | `nucléaire` | 153 | accented spelling 33,900 vs 153 |
| `kone` | `koné` | 153 | accented spelling 1,018 vs 153 |
| `detente` | `détente` | 152 | accented spelling 30,032 vs 152 |
| `depasser` | `dépasser` | 152 | accented spelling 46,867 vs 152 |
| `credits` | `crédit` | 152 | accented spelling 15,131 vs 152 |
| `gyneco` | `gynéco` | 152 | accented spelling 1,151 vs 152 |
| `agrement` | `agrément` | 152 | accented spelling 12,101 vs 152 |
| `frequence` | `fréquence` | 151 | accented spelling 33,286 vs 151 |
| `epais` | `épais` | 151 | accented spelling 20,990 vs 151 |
| `diabete` | `diabète` | 151 | accented spelling 13,275 vs 151 |
| `megapixel` | `mégapixel` | 151 | accented spelling 1,423 vs 151 |
| `balneo` | `balnéo` | 151 | accented spelling 1,030 vs 151 |
| `melenchon` | `mélenchon` | 150 | accented spelling 4,070 vs 150 |
| `regent` | `régent` | 150 | accented spelling 847 vs 150 |
| `interessent` | `intéresser` | 150 | accented spelling 5,392 vs 150 |
| `batard` | `bâtard` | 150 | accented spelling 982 vs 150 |
| `democratique` | `démocratique` | 149 | accented spelling 21,869 vs 149 |
| `educative` | `éducatif` | 149 | accented spelling 3,414 vs 149 |
| `independance` | `indépendance` | 149 | accented spelling 27,570 vs 149 |
| `resister` | `résister` | 149 | accented spelling 25,148 vs 149 |
| `prostituee` | `prostituée` | 149 | accented spelling 4,002 vs 149 |
| `naif` | `naïf` | 148 | accented spelling 4,534 vs 148 |
| `equinoxe` | `équinoxe` | 148 | accented spelling 878 vs 148 |
| `esperance` | `espérance` | 148 | accented spelling 9,414 vs 148 |
| `decorer` | `décorer` | 148 | accented spelling 26,016 vs 148 |
| `supermarche` | `supermarché` | 147 | accented spelling 9,937 vs 147 |
| `felicitations` | `félicitations` | 147 | accented spelling 12,496 vs 147 |
| `opportunite` | `opportunité` | 146 | accented spelling 38,996 vs 146 |
| `eleveur` | `éleveur` | 146 | accented spelling 6,970 vs 146 |
| `nationalite` | `nationalité` | 146 | accented spelling 15,553 vs 146 |
| `recup` | `récup` | 146 | accented spelling 2,220 vs 146 |
| `detruire` | `détruire` | 146 | accented spelling 30,508 vs 146 |
| `reveiller` | `réveiller` | 145 | accented spelling 10,229 vs 145 |
| `aurelie` | `aurélie` | 145 | accented spelling 4,648 vs 145 |
| `mediation` | `médiation` | 145 | accented spelling 12,063 vs 145 |
| `seduction` | `séduction` | 145 | accented spelling 6,601 vs 145 |
| `gateaux` | `gâteau` | 145 | accented spelling 6,619 vs 145 |
| `meditation` | `méditation` | 144 | accented spelling 16,143 vs 144 |
| `inconvenient` | `inconvénient` | 144 | accented spelling 12,330 vs 144 |
| `recepteur` | `récepteur` | 144 | accented spelling 8,457 vs 144 |
| `immediat` | `immédiat` | 144 | accented spelling 26,594 vs 144 |
| `hebergeur` | `hébergeur` | 144 | accented spelling 6,186 vs 144 |
| `mouille` | `mouillé` | 143 | accented spelling 5,036 vs 143 |
| `enchere` | `enchère` | 143 | accented spelling 6,574 vs 143 |
| `legislation` | `législation` | 142 | accented spelling 22,959 vs 142 |
| `emergence` | `émergence` | 141 | accented spelling 10,822 vs 141 |
| `speciale` | `spécial` | 141 | accented spelling 18,210 vs 141 |
| `charlene` | `charlène` | 141 | accented spelling 740 vs 141 |
| `haute-saone` | `haute-saône` | 141 | accented spelling 1,180 vs 141 |
| `eolien` | `éolien` | 140 | accented spelling 4,098 vs 140 |
| `adhesion` | `adhésion` | 140 | accented spelling 21,195 vs 140 |
| `guerilla` | `guérilla` | 140 | accented spelling 1,633 vs 140 |
| `coincidence` | `coïncidence` | 140 | accented spelling 3,235 vs 140 |
| `proprete` | `propreté` | 139 | accented spelling 10,929 vs 139 |
| `leman` | `léman` | 139 | accented spelling 2,574 vs 139 |
| `resurrection` | `résurrection` | 139 | accented spelling 4,698 vs 139 |
| `apero` | `apéro` | 137 | accented spelling 7,338 vs 137 |
| `rehabilitation` | `réhabilitation` | 137 | accented spelling 7,894 vs 137 |
| `agglomeration` | `agglomération` | 137 | accented spelling 16,184 vs 137 |
| `eclater` | `éclater` | 137 | accented spelling 12,038 vs 137 |
| `defis` | `défi` | 137 | accented spelling 14,400 vs 137 |
| `medoc` | `médoc` | 136 | accented spelling 1,807 vs 136 |
| `asterix` | `astérix` | 135 | accented spelling 2,320 vs 135 |
| `copropriete` | `copropriété` | 135 | accented spelling 11,120 vs 135 |
| `etrier` | `étrier` | 134 | accented spelling 1,863 vs 134 |
| `collectivites` | `collectivité` | 134 | accented spelling 18,254 vs 134 |
| `pepite` | `pépite` | 134 | accented spelling 5,807 vs 134 |
| `senat` | `sénat` | 134 | accented spelling 20,037 vs 134 |
| `derange` | `déranger` | 134 | accented spelling 4,091 vs 134 |
| `eugenie` | `eugénie` | 133 | accented spelling 1,334 vs 133 |
| `celibataires` | `célibataire` | 133 | accented spelling 6,251 vs 133 |
| `merignac` | `mérignac` | 132 | accented spelling 1,706 vs 132 |
| `comedie` | `comédie` | 132 | accented spelling 19,096 vs 132 |
| `gouteux` | `goûteux` | 132 | accented spelling 1,342 vs 132 |
| `revelations` | `révélation` | 132 | accented spelling 3,646 vs 132 |
| `echographie` | `échographie` | 132 | accented spelling 3,254 vs 132 |
| `chomeur` | `chômeur` | 132 | accented spelling 4,616 vs 132 |
| `ismael` | `ismaël` | 131 | accented spelling 918 vs 131 |
| `equiper` | `équiper` | 131 | accented spelling 52,046 vs 131 |
| `echiquier` | `échiquier` | 131 | accented spelling 2,147 vs 131 |
| `veterinaire` | `vétérinaire` | 131 | accented spelling 13,807 vs 131 |
| `specifiques` | `spécifique` | 131 | accented spelling 25,010 vs 131 |
| `bucheron` | `bûcheron` | 130 | accented spelling 1,061 vs 130 |
| `poignee` | `poignée` | 130 | accented spelling 29,058 vs 130 |
| `speciaux` | `spécial` | 130 | accented spelling 9,248 vs 130 |
| `ecusson` | `écusson` | 130 | accented spelling 1,167 vs 130 |
| `spontanee` | `spontané` | 129 | accented spelling 1,884 vs 129 |
| `adhesif` | `adhésif` | 129 | accented spelling 8,488 vs 129 |
| `definir` | `définir` | 129 | accented spelling 73,383 vs 129 |
| `renaitre` | `renaître` | 129 | accented spelling 10,094 vs 129 |
| `prealable` | `préalable` | 129 | accented spelling 38,044 vs 129 |
| `traore` | `traoré` | 129 | accented spelling 2,152 vs 129 |
| `haitien` | `haïtien` | 129 | accented spelling 3,643 vs 129 |
| `definitivement` | `définitivement` | 128 | accented spelling 23,305 vs 128 |
| `epoux` | `époux` | 128 | accented spelling 26,485 vs 128 |
| `aeronautique` | `aéronautique` | 127 | accented spelling 8,609 vs 127 |
| `geographique` | `géographique` | 127 | accented spelling 22,801 vs 127 |
| `gregoire` | `grégoire` | 127 | accented spelling 3,886 vs 127 |
| `monetaire` | `monétaire` | 127 | accented spelling 15,017 vs 127 |
| `maraicher` | `maraîcher` | 126 | accented spelling 963 vs 126 |
| `detailler` | `détailler` | 126 | accented spelling 17,821 vs 126 |
| `demission` | `démission` | 126 | accented spelling 10,004 vs 126 |
| `clementine` | `clémentine` | 126 | accented spelling 2,863 vs 126 |
| `assidument` | `assidûment` | 126 | accented spelling 634 vs 126 |
| `seville` | `séville` | 126 | accented spelling 3,066 vs 126 |
| `recap` | `récap` | 125 | accented spelling 1,026 vs 125 |
| `prevision` | `prévision` | 125 | accented spelling 16,048 vs 125 |
| `acne` | `acné` | 125 | accented spelling 6,504 vs 125 |
| `emulsion` | `émulsion` | 125 | accented spelling 1,913 vs 125 |
| `receptionniste` | `réceptionniste` | 124 | accented spelling 960 vs 124 |
| `tonalite` | `tonalité` | 124 | accented spelling 4,385 vs 124 |
| `accessibilite` | `accessibilité` | 124 | accented spelling 17,546 vs 124 |
| `felin` | `félin` | 124 | accented spelling 3,160 vs 124 |
| `demonter` | `démonter` | 124 | accented spelling 7,684 vs 124 |
| `hetero` | `hétéro` | 124 | accented spelling 1,194 vs 124 |
| `renee` | `renaître` | 124 | accented spelling 974 vs 124 |
| `emotions` | `émotion` | 123 | accented spelling 17,162 vs 123 |
| `bonsai` | `bonsaï` | 123 | accented spelling 957 vs 123 |
| `economiques` | `économique` | 123 | accented spelling 26,540 vs 123 |
| `separer` | `séparer` | 122 | accented spelling 25,638 vs 122 |
| `detecter` | `détecter` | 122 | accented spelling 20,229 vs 122 |
| `honnetement` | `honnêtement` | 122 | accented spelling 4,991 vs 122 |
| `recoivent` | `recevoir` | 121 | accented spelling 5,654 vs 121 |
| `therapie` | `thérapie` | 121 | accented spelling 16,155 vs 121 |
| `enigmes` | `énigme` | 121 | accented spelling 2,481 vs 121 |
| `fiscalite` | `fiscalité` | 121 | accented spelling 12,440 vs 121 |
| `chatellerault` | `châtellerault` | 121 | accented spelling 642 vs 121 |
| `bucher` | `bûcher` | 121 | accented spelling 1,172 vs 121 |
| `herme` | `hermé` | 120 | accented spelling 936 vs 120 |
| `benefice` | `bénéfice` | 120 | accented spelling 32,083 vs 120 |
| `remuneration` | `rémunération` | 120 | accented spelling 25,591 vs 120 |
| `rateau` | `râteau` | 120 | accented spelling 1,050 vs 120 |
| `dietetique` | `diététique` | 120 | accented spelling 4,715 vs 120 |
| `mekong` | `mékong` | 120 | accented spelling 1,428 vs 120 |
| `surpiqure` | `surpiqûre` | 119 | accented spelling 648 vs 119 |
| `precieux` | `précieux` | 119 | accented spelling 34,841 vs 119 |
| `randonnee` | `randonnée` | 119 | accented spelling 37,326 vs 119 |
| `guerin` | `guérin` | 119 | accented spelling 1,298 vs 119 |
| `eperon` | `éperon` | 119 | accented spelling 870 vs 119 |
| `dependance` | `dépendance` | 118 | accented spelling 16,642 vs 118 |
| `jurgen` | `jürgen` | 118 | accented spelling 601 vs 118 |
| `operationnel` | `opérationnel` | 118 | accented spelling 21,576 vs 118 |
| `geographie` | `géographie` | 118 | accented spelling 10,928 vs 118 |
| `role` | `rôle` | 118 | accented spelling 143,544 vs 118 |
| `seduire` | `séduire` | 118 | accented spelling 23,736 vs 118 |
| `maconnerie` | `maçonnerie` | 118 | accented spelling 6,231 vs 118 |
| `eventail` | `éventail` | 117 | accented spelling 12,232 vs 117 |
| `agree` | `agréer` | 117 | accented spelling 5,367 vs 117 |
| `peripherie` | `périphérie` | 117 | accented spelling 5,217 vs 117 |
| `congelateur` | `congélateur` | 117 | accented spelling 9,416 vs 117 |
| `strategique` | `stratégique` | 117 | accented spelling 34,620 vs 117 |
| `facon` | `façon` | 117 | accented spelling 241,525 vs 117 |
| `gacher` | `gâcher` | 117 | accented spelling 5,921 vs 117 |
| `nee` | `naître` | 116 | accented spelling 13,968 vs 116 |
| `periscolaire` | `périscolaire` | 116 | accented spelling 2,491 vs 116 |
| `hehe` | `héhé` | 116 | accented spelling 1,334 vs 116 |
| `emboiter` | `emboîter` | 116 | accented spelling 1,522 vs 116 |
| `oreal` | `oréal` | 116 | accented spelling 3,094 vs 116 |
| `ecurie` | `écurie` | 116 | accented spelling 5,228 vs 116 |
| `saint-petersbourg` | `saint-pétersbourg` | 115 | accented spelling 2,476 vs 115 |
| `definitions` | `définition` | 115 | accented spelling 4,833 vs 115 |
| `specimen` | `spécimen` | 115 | accented spelling 2,524 vs 115 |
| `videoprojecteur` | `vidéoprojecteur` | 114 | accented spelling 2,183 vs 114 |
| `harcelement` | `harcèlement` | 114 | accented spelling 10,640 vs 114 |
| `itineraire` | `itinéraire` | 114 | accented spelling 21,665 vs 114 |
| `academique` | `académique` | 114 | accented spelling 12,200 vs 114 |
| `sesam` | `sésam` | 114 | accented spelling 1,089 vs 114 |
| `oceans` | `océan` | 114 | accented spelling 3,335 vs 114 |
| `municipalite` | `municipalité` | 114 | accented spelling 20,019 vs 114 |
| `revoila` | `revoilà` | 113 | accented spelling 2,080 vs 113 |
| `reponses` | `réponse` | 113 | accented spelling 33,848 vs 113 |
| `ethanol` | `éthanol` | 113 | accented spelling 1,607 vs 113 |
| `erection` | `érection` | 113 | accented spelling 4,713 vs 113 |
| `goutez` | `goûter` | 112 | accented spelling 841 vs 112 |
| `magnesium` | `magnésium` | 112 | accented spelling 6,644 vs 112 |
| `etablie` | `établir` | 112 | accented spelling 6,111 vs 112 |
| `pensees` | `pensée` | 111 | accented spelling 13,039 vs 111 |
| `indonesie` | `indonésie` | 111 | accented spelling 7,058 vs 111 |
| `residences` | `résidence` | 111 | accented spelling 5,784 vs 111 |
| `epine` | `épine` | 111 | accented spelling 2,297 vs 111 |
| `debriefing` | `débriefing` | 111 | accented spelling 649 vs 111 |
| `couterait` | `coûter` | 110 | accented spelling 577 vs 110 |
| `denicher` | `dénicher` | 110 | accented spelling 7,708 vs 110 |
| `regiment` | `régiment` | 110 | accented spelling 7,292 vs 110 |
| `detruit` | `détruire` | 110 | accented spelling 6,234 vs 110 |
| `debuter` | `débuter` | 109 | accented spelling 34,445 vs 109 |
| `elle-meme` | `elle-même` | 109 | accented spelling 29,383 vs 109 |
| `teton` | `téton` | 109 | accented spelling 1,048 vs 109 |
| `maternite` | `maternité` | 109 | accented spelling 11,652 vs 109 |
| `ariege` | `ariège` | 109 | accented spelling 2,323 vs 109 |
| `detour` | `détour` | 109 | accented spelling 12,757 vs 109 |
| `humanite` | `humanité` | 108 | accented spelling 33,825 vs 108 |
| `benevole` | `bénévole` | 108 | accented spelling 17,533 vs 108 |
| `depistage` | `dépistage` | 108 | accented spelling 10,481 vs 108 |
| `josephine` | `joséphine` | 108 | accented spelling 2,050 vs 108 |
| `dime` | `dîme` | 108 | accented spelling 576 vs 108 |
| `replication` | `réplication` | 108 | accented spelling 1,264 vs 108 |
| `synthetique` | `synthétique` | 107 | accented spelling 14,206 vs 107 |
| `moderation` | `modération` | 107 | accented spelling 11,969 vs 107 |
| `thailandaise` | `thaïlandais` | 107 | accented spelling 706 vs 107 |
| `decrit` | `décrire` | 107 | accented spelling 12,438 vs 107 |
| `presqu'ile` | `presqu'île` | 107 | accented spelling 1,450 vs 107 |
| `marechal` | `maréchal` | 107 | accented spelling 5,462 vs 107 |
| `ecru` | `écru` | 106 | accented spelling 1,525 vs 106 |
| `feminine` | `féminin` | 106 | accented spelling 8,117 vs 106 |
| `anti-age` | `anti-âge` | 106 | accented spelling 3,498 vs 106 |
| `genevieve` | `geneviève` | 106 | accented spelling 5,272 vs 106 |
| `debute` | `débuter` | 106 | accented spelling 14,707 vs 106 |
| `maghrebin` | `maghrébin` | 106 | accented spelling 1,614 vs 106 |
| `peritel` | `péritel` | 106 | accented spelling 679 vs 106 |
| `laique` | `laïque` | 106 | accented spelling 5,133 vs 106 |
| `illustree` | `illustrer` | 106 | accented spelling 1,922 vs 106 |
| `interimaire` | `intérimaire` | 105 | accented spelling 3,796 vs 105 |
| `montelimar` | `montélimar` | 105 | accented spelling 1,482 vs 105 |
| `nous-meme` | `nous-même` | 105 | accented spelling 2,276 vs 105 |
| `definitive` | `définitif` | 105 | accented spelling 7,974 vs 105 |
| `credence` | `crédence` | 105 | accented spelling 831 vs 105 |
| `tenor` | `ténor` | 105 | accented spelling 1,785 vs 105 |
| `mace` | `macé` | 105 | accented spelling 560 vs 105 |
| `delegation` | `délégation` | 105 | accented spelling 23,493 vs 105 |
| `vis-a-vis` | `vis-à-vis` | 104 | accented spelling 18,342 vs 104 |
| `telegramme` | `télégramme` | 104 | accented spelling 1,632 vs 104 |
| `ragout` | `ragoût` | 104 | accented spelling 1,252 vs 104 |
| `sake` | `saké` | 104 | accented spelling 1,095 vs 104 |
| `eclairer` | `éclairer` | 104 | accented spelling 13,450 vs 104 |
| `delicieuse` | `délicieux` | 104 | accented spelling 5,329 vs 104 |
| `metropolitaine` | `métropolitain` | 103 | accented spelling 7,540 vs 103 |
| `profondement` | `profondément` | 103 | accented spelling 19,736 vs 103 |
| `echevin` | `échevin` | 103 | accented spelling 662 vs 103 |
| `peri` | `périr` | 103 | accented spelling 1,109 vs 103 |
| `gerardmer` | `gérardmer` | 103 | accented spelling 888 vs 103 |
| `representer` | `représenter` | 103 | accented spelling 89,627 vs 103 |
| `equipage` | `équipage` | 103 | accented spelling 10,486 vs 103 |
| `etincelle` | `étincelle` | 102 | accented spelling 3,551 vs 102 |
| `difficulte` | `difficulté` | 102 | accented spelling 72,770 vs 102 |
| `dument` | `dûment` | 102 | accented spelling 4,542 vs 102 |
| `defenseur` | `défenseur` | 102 | accented spelling 15,906 vs 102 |
| `echelon` | `échelon` | 102 | accented spelling 5,271 vs 102 |
| `penal` | `pénal` | 102 | accented spelling 15,576 vs 102 |
| `telecommunications` | `télécommunication` | 101 | accented spelling 4,072 vs 101 |
| `modelisme` | `modélisme` | 101 | accented spelling 1,433 vs 101 |
| `daphne` | `daphné` | 101 | accented spelling 857 vs 101 |
| `totalite` | `totalité` | 101 | accented spelling 24,475 vs 101 |
| `tolle` | `tollé` | 101 | accented spelling 1,132 vs 101 |
| `elimination` | `élimination` | 101 | accented spelling 13,704 vs 101 |
| `assener` | `asséner` | 101 | accented spelling 1,096 vs 101 |
| `aurelia` | `aurélia` | 101 | accented spelling 602 vs 101 |
| `diners` | `dîner` | 101 | accented spelling 1,314 vs 101 |
| `situee` | `situer` | 101 | accented spelling 33,408 vs 101 |
| `deroulement` | `déroulement` | 100 | accented spelling 16,954 vs 100 |
| `generaliste` | `généraliste` | 100 | accented spelling 9,391 vs 100 |
| `eligible` | `éligible` | 100 | accented spelling 7,594 vs 100 |
| `toure` | `touré` | 100 | accented spelling 2,292 vs 100 |
| `affutage` | `affûtage` | 100 | accented spelling 777 vs 100 |
| `cisse` | `cissé` | 100 | accented spelling 1,466 vs 100 |
| `desactiver` | `désactiver` | 100 | accented spelling 17,742 vs 100 |
| `helium` | `hélium` | 100 | accented spelling 1,250 vs 100 |
| `pepin` | `pépin` | 99 | accented spelling 3,543 vs 99 |
| `pulverisateur` | `pulvérisateur` | 99 | accented spelling 2,164 vs 99 |
| `reflexologie` | `réflexologie` | 99 | accented spelling 2,198 vs 99 |
| `medicale` | `médical` | 99 | accented spelling 14,367 vs 99 |
| `fonctionnalite` | `fonctionnalité` | 99 | accented spelling 47,925 vs 99 |
| `batonnet` | `bâtonnet` | 99 | accented spelling 1,972 vs 99 |
| `cope` | `copé` | 99 | accented spelling 2,916 vs 99 |
| `gueret` | `guéret` | 99 | accented spelling 708 vs 99 |
| `samourai` | `samouraï` | 99 | accented spelling 1,294 vs 99 |
| `imperativement` | `impérativement` | 99 | accented spelling 8,849 vs 99 |
| `caid` | `caïd` | 99 | accented spelling 1,054 vs 99 |
| `rodeo` | `rodéo` | 98 | accented spelling 608 vs 98 |
| `evolutif` | `évolutif` | 98 | accented spelling 5,854 vs 98 |
| `tantot` | `tantôt` | 98 | accented spelling 9,039 vs 98 |
| `devoile` | `dévoiler` | 98 | accented spelling 15,326 vs 98 |
| `menard` | `ménard` | 98 | accented spelling 1,769 vs 98 |
| `collectivite` | `collectivité` | 98 | accented spelling 32,088 vs 98 |
| `repondez` | `répondre` | 98 | accented spelling 2,661 vs 98 |
| `montenegro` | `monténégro` | 98 | accented spelling 1,190 vs 98 |
| `speciales` | `spécial` | 98 | accented spelling 10,931 vs 98 |
| `feline` | `félin` | 97 | accented spelling 485 vs 97 |
| `nous-memes` | `nous-mêmes` | 97 | accented spelling 7,182 vs 97 |
| `maraichage` | `maraîchage` | 97 | accented spelling 762 vs 97 |
| `mineraux` | `minéral` | 97 | accented spelling 7,683 vs 97 |
| `libertes` | `liberté` | 97 | accented spelling 11,786 vs 97 |
| `alleluia` | `alléluia` | 97 | accented spelling 661 vs 97 |
| `reponds` | `répondre` | 97 | accented spelling 2,646 vs 97 |
| `jaures` | `jaurès` | 97 | accented spelling 2,592 vs 97 |
| `denomination` | `dénomination` | 97 | accented spelling 6,615 vs 97 |
| `presidence` | `présidence` | 96 | accented spelling 22,447 vs 96 |
| `simplicite` | `simplicité` | 96 | accented spelling 24,638 vs 96 |
| `emirat` | `émirat` | 96 | accented spelling 1,308 vs 96 |
| `murir` | `mûrir` | 96 | accented spelling 2,119 vs 96 |
| `bonte` | `bonté` | 96 | accented spelling 4,587 vs 96 |
| `tuv` | `tüv` | 96 | accented spelling 480 vs 96 |
| `ecrou` | `écrou` | 96 | accented spelling 2,336 vs 96 |
| `nestle` | `nestlé` | 96 | accented spelling 2,218 vs 96 |
| `executable` | `exécutable` | 96 | accented spelling 1,454 vs 96 |
| `cede` | `céder` | 95 | accented spelling 4,486 vs 95 |
| `levesque` | `lévesque` | 95 | accented spelling 1,026 vs 95 |
| `kleber` | `kléber` | 95 | accented spelling 556 vs 95 |
| `bemol` | `bémol` | 95 | accented spelling 5,304 vs 95 |
| `prevue` | `prévoir` | 95 | accented spelling 20,522 vs 95 |
| `legales` | `légal` | 95 | accented spelling 10,085 vs 95 |
| `pedagogiques` | `pédagogique` | 95 | accented spelling 9,329 vs 95 |
| `redacteur` | `rédacteur` | 94 | accented spelling 7,492 vs 94 |
| `retractation` | `rétractation` | 94 | accented spelling 9,352 vs 94 |
| `concue` | `concevoir` | 94 | accented spelling 11,265 vs 94 |
| `hotelier` | `hôtelier` | 94 | accented spelling 6,669 vs 94 |
| `impots` | `impôt` | 94 | accented spelling 14,472 vs 94 |
| `lozere` | `lozère` | 93 | accented spelling 2,162 vs 93 |
| `hierarchie` | `hiérarchie` | 93 | accented spelling 8,912 vs 93 |
| `poseidon` | `poséidon` | 93 | accented spelling 490 vs 93 |
| `edifice` | `édifice` | 93 | accented spelling 12,653 vs 93 |
| `decodeur` | `décodeur` | 93 | accented spelling 3,610 vs 93 |
| `deploiement` | `déploiement` | 93 | accented spelling 19,509 vs 93 |
| `conferences` | `conférence` | 92 | accented spelling 12,947 vs 92 |
| `dernierement` | `dernièrement` | 92 | accented spelling 8,330 vs 92 |
| `clemence` | `clémence` | 92 | accented spelling 2,986 vs 92 |
| `heron` | `héron` | 92 | accented spelling 1,053 vs 92 |
| `alphabetique` | `alphabétique` | 92 | accented spelling 3,407 vs 92 |
| `definitif` | `définitif` | 91 | accented spelling 18,896 vs 91 |
| `privees` | `privé` | 91 | accented spelling 11,736 vs 91 |
| `elargir` | `élargir` | 91 | accented spelling 15,008 vs 91 |
| `emmene` | `emmener` | 91 | accented spelling 6,820 vs 91 |
| `designation` | `désignation` | 91 | accented spelling 8,123 vs 91 |
| `repression` | `répression` | 91 | accented spelling 11,674 vs 91 |
| `media#Fem` | `média` | 90 | accented spelling 57,996 vs 90 |
| `equivalence` | `équivalence` | 90 | accented spelling 2,984 vs 90 |
| `provencal` | `provençal` | 90 | accented spelling 4,633 vs 90 |
| `medico` | `médico` | 90 | accented spelling 574 vs 90 |
| `debloquer` | `débloquer` | 90 | accented spelling 10,244 vs 90 |
| `demontrer` | `démontrer` | 90 | accented spelling 29,137 vs 90 |
| `legumes` | `légume` | 90 | accented spelling 29,031 vs 90 |
| `negociation` | `négociation` | 89 | accented spelling 29,034 vs 89 |
| `demolition` | `démolition` | 89 | accented spelling 5,429 vs 89 |
| `detournement` | `détournement` | 89 | accented spelling 5,004 vs 89 |
| `camaieu` | `camaïeu` | 89 | accented spelling 738 vs 89 |
| `seve` | `sève` | 89 | accented spelling 2,474 vs 89 |
| `consideration` | `considération` | 88 | accented spelling 16,211 vs 88 |
| `binome` | `binôme` | 88 | accented spelling 3,130 vs 88 |
| `aimee` | `aimer` | 88 | accented spelling 1,990 vs 88 |
| `ouie` | `ouïe` | 88 | accented spelling 1,855 vs 88 |
| `tolerance` | `tolérance` | 88 | accented spelling 11,121 vs 88 |
| `resiste` | `résister` | 88 | accented spelling 6,093 vs 88 |
| `videosurveillance` | `vidéosurveillance` | 88 | accented spelling 3,834 vs 88 |
| `indesirables` | `indésirable` | 88 | accented spelling 5,967 vs 88 |
| `frequent` | `fréquent` | 87 | accented spelling 18,702 vs 87 |
| `decoratif` | `décoratif` | 87 | accented spelling 12,146 vs 87 |
| `pyrenees-orientales` | `pyrénées-orientales` | 87 | accented spelling 1,726 vs 87 |
| `defaite` | `défaite` | 87 | accented spelling 19,652 vs 87 |
| `gelule` | `gélule` | 87 | accented spelling 3,898 vs 87 |
| `redac` | `rédac` | 87 | accented spelling 1,009 vs 87 |
| `presidente` | `président` | 87 | accented spelling 12,289 vs 87 |
| `etions` | `être` | 86 | accented spelling 11,327 vs 86 |
| `budgetaire` | `budgétaire` | 86 | accented spelling 17,152 vs 86 |
| `recente` | `récent` | 86 | accented spelling 12,790 vs 86 |
| `belvedere` | `belvédère` | 86 | accented spelling 2,064 vs 86 |
| `prejudice` | `préjudice` | 86 | accented spelling 13,019 vs 86 |
| `reelle` | `réel` | 86 | accented spelling 16,452 vs 86 |
| `complicite` | `complicité` | 86 | accented spelling 9,517 vs 86 |
| `prostituees` | `prostituée` | 86 | accented spelling 1,524 vs 86 |
| `emmaus` | `emmaüs` | 85 | accented spelling 1,752 vs 85 |
| `repartition` | `répartition` | 85 | accented spelling 19,701 vs 85 |
| `delicat` | `délicat` | 85 | accented spelling 20,470 vs 85 |
| `conformement` | `conformément` | 85 | accented spelling 45,328 vs 85 |
| `evolutions` | `évolution` | 85 | accented spelling 9,196 vs 85 |
| `telephonie` | `téléphonie` | 85 | accented spelling 11,132 vs 85 |
| `mome` | `môme` | 85 | accented spelling 1,623 vs 85 |
| `montlucon` | `montluçon` | 85 | accented spelling 992 vs 85 |
| `eventuels` | `éventuel` | 85 | accented spelling 6,893 vs 85 |
| `nepal` | `népal` | 84 | accented spelling 3,095 vs 84 |
| `illimite` | `illimité` | 84 | accented spelling 15,257 vs 84 |
| `generateur` | `générateur` | 84 | accented spelling 10,399 vs 84 |
| `eco-responsable` | `éco-responsable` | 84 | accented spelling 2,214 vs 84 |
| `ecuyer` | `écuyer` | 84 | accented spelling 803 vs 84 |
| `genereuse` | `généreux` | 84 | accented spelling 3,268 vs 84 |
| `perou` | `pérou` | 84 | accented spelling 6,336 vs 84 |
| `serieuses` | `sérieux` | 84 | accented spelling 4,118 vs 84 |
| `decouper` | `découper` | 84 | accented spelling 19,533 vs 84 |
| `petrole` | `pétrole` | 84 | accented spelling 25,427 vs 84 |
| `trouvee` | `trouver` | 83 | accented spelling 4,689 vs 83 |
| `moderateur` | `modérateur` | 83 | accented spelling 6,303 vs 83 |
| `cense` | `censé` | 83 | accented spelling 12,756 vs 83 |
| `medicaux` | `médical` | 83 | accented spelling 9,588 vs 83 |
| `avene` | `avène` | 83 | accented spelling 867 vs 83 |
| `elagueur` | `élagueur` | 83 | accented spelling 1,075 vs 83 |
| `numeriques` | `numérique` | 83 | accented spelling 18,460 vs 83 |
| `cotoyer` | `côtoyer` | 83 | accented spelling 4,120 vs 83 |
| `envouter` | `envoûter` | 83 | accented spelling 1,338 vs 83 |
| `jesus-christ` | `jésus-christ` | 83 | accented spelling 6,386 vs 83 |
| `sexualite` | `sexualité` | 83 | accented spelling 9,252 vs 83 |
| `depanneur` | `dépanneur` | 83 | accented spelling 1,732 vs 83 |
| `montbeliard` | `montbéliard` | 83 | accented spelling 1,251 vs 83 |
| `oleron` | `oléron` | 83 | accented spelling 1,196 vs 83 |
| `separateur` | `séparateur` | 82 | accented spelling 2,887 vs 82 |
| `perigord` | `périgord` | 82 | accented spelling 3,452 vs 82 |
| `camelia` | `camélia` | 82 | accented spelling 835 vs 82 |
| `reactif` | `réactif` | 82 | accented spelling 8,718 vs 82 |
| `irresistible` | `irrésistible` | 82 | accented spelling 4,977 vs 82 |
| `neuchatel` | `neuchâtel` | 82 | accented spelling 3,284 vs 82 |
| `ploermel` | `ploërmel` | 82 | accented spelling 482 vs 82 |
| `judaisme` | `judaïsme` | 82 | accented spelling 3,253 vs 82 |
| `velib` | `vélib` | 82 | accented spelling 872 vs 82 |
| `dechire` | `déchirer` | 81 | accented spelling 2,383 vs 81 |
| `geolocalisation` | `géolocalisation` | 81 | accented spelling 4,312 vs 81 |
| `echapper` | `échapper` | 81 | accented spelling 22,606 vs 81 |
| `detendre` | `détendre` | 81 | accented spelling 10,232 vs 81 |
| `devoiler` | `dévoiler` | 81 | accented spelling 33,790 vs 81 |
| `tresorerie` | `trésorerie` | 81 | accented spelling 9,161 vs 81 |
| `nadege` | `nadège` | 81 | accented spelling 944 vs 81 |
| `deliberations` | `délibération` | 81 | accented spelling 1,618 vs 81 |
| `evoluant` | `évoluer` | 80 | accented spelling 1,764 vs 80 |
| `irreprochable` | `irréprochable` | 80 | accented spelling 8,041 vs 80 |
| `mbappe` | `mbappé` | 80 | accented spelling 1,120 vs 80 |
| `preliminaire` | `préliminaire` | 80 | accented spelling 7,515 vs 80 |
| `puy-de-dome` | `puy-de-dôme` | 80 | accented spelling 1,592 vs 80 |
| `sherif` | `shérif` | 80 | accented spelling 1,532 vs 80 |
| `etiquetage` | `étiquetage` | 80 | accented spelling 3,688 vs 80 |
| `consequences` | `conséquence` | 80 | accented spelling 24,597 vs 80 |
| `biodiversite` | `biodiversité` | 80 | accented spelling 16,883 vs 80 |
| `etonnante` | `étonnant` | 79 | accented spelling 3,387 vs 79 |
| `marquee` | `marquer` | 79 | accented spelling 6,684 vs 79 |
| `epaisse` | `épais` | 79 | accented spelling 5,238 vs 79 |
| `preserver` | `préserver` | 79 | accented spelling 36,527 vs 79 |
| `alea` | `aléa` | 79 | accented spelling 3,326 vs 79 |
| `liees` | `lier` | 79 | accented spelling 22,874 vs 79 |
| `equerre` | `équerre` | 79 | accented spelling 1,443 vs 79 |
| `negocier` | `négocier` | 79 | accented spelling 17,843 vs 79 |
| `demontage` | `démontage` | 79 | accented spelling 4,653 vs 79 |
| `plongee` | `plongée` | 79 | accented spelling 19,024 vs 79 |
| `eczema` | `eczéma` | 79 | accented spelling 3,066 vs 79 |
| `benefices` | `bénéfice` | 79 | accented spelling 10,588 vs 79 |
| `percu` | `percevoir` | 78 | accented spelling 3,443 vs 78 |
| `glacage` | `glaçage` | 78 | accented spelling 4,032 vs 78 |
| `utilisees` | `utiliser` | 78 | accented spelling 18,570 vs 78 |
| `creez` | `créer` | 78 | accented spelling 11,614 vs 78 |
| `veloce` | `véloce` | 78 | accented spelling 541 vs 78 |
| `selenium` | `sélénium` | 78 | accented spelling 1,174 vs 78 |
| `coherence` | `cohérence` | 78 | accented spelling 14,518 vs 78 |
| `poupee` | `poupée` | 78 | accented spelling 12,290 vs 78 |
| `nouveautes` | `nouveauté` | 78 | accented spelling 15,486 vs 78 |
| `ribery` | `ribéry` | 78 | accented spelling 838 vs 78 |
| `epuration` | `épuration` | 78 | accented spelling 3,041 vs 78 |
| `brulent` | `brûler` | 78 | accented spelling 763 vs 78 |
| `geraldine` | `géraldine` | 77 | accented spelling 1,790 vs 77 |
| `benediction` | `bénédiction` | 77 | accented spelling 6,058 vs 77 |
| `validite` | `validité` | 77 | accented spelling 14,012 vs 77 |
| `echantillons` | `échantillon` | 77 | accented spelling 5,515 vs 77 |
| `evoquer` | `évoquer` | 77 | accented spelling 40,822 vs 77 |
| `prevost` | `prévost` | 77 | accented spelling 880 vs 77 |
| `comedien` | `comédien` | 77 | accented spelling 11,681 vs 77 |
| `kine` | `kiné` | 77 | accented spelling 2,132 vs 77 |
| `seminaires` | `séminaire` | 77 | accented spelling 4,691 vs 77 |
| `affuter` | `affûter` | 77 | accented spelling 961 vs 77 |
| `reorientation` | `réorientation` | 77 | accented spelling 1,345 vs 77 |
| `itinerant` | `itinérant` | 77 | accented spelling 3,231 vs 77 |
| `aisement` | `aisément` | 77 | accented spelling 13,336 vs 77 |
| `verone` | `vérone` | 77 | accented spelling 814 vs 77 |
| `therese` | `thérèse` | 77 | accented spelling 3,026 vs 77 |
| `decisions` | `décision` | 77 | accented spelling 19,735 vs 77 |
| `bandouliere` | `bandoulière` | 76 | accented spelling 6,322 vs 76 |
| `pelican` | `pélican` | 76 | accented spelling 525 vs 76 |
| `intimite` | `intimité` | 76 | accented spelling 10,446 vs 76 |
| `guerir` | `guérir` | 76 | accented spelling 12,952 vs 76 |
| `reparateur` | `réparateur` | 76 | accented spelling 6,239 vs 76 |
| `diffuse` | `diffuser` | 76 | accented spelling 8,931 vs 76 |
| `argeles` | `argelès` | 76 | accented spelling 380 vs 76 |
| `remedier` | `remédier` | 76 | accented spelling 8,153 vs 76 |
| `sejours` | `séjour` | 75 | accented spelling 8,594 vs 75 |
| `la-dessus` | `là-dessus` | 75 | accented spelling 5,054 vs 75 |
| `eclaireur` | `éclaireur` | 75 | accented spelling 887 vs 75 |
| `vegetarien` | `végétarien` | 75 | accented spelling 6,064 vs 75 |
| `athlete` | `athlète` | 75 | accented spelling 9,864 vs 75 |
| `revolutionnaire` | `révolutionnaire` | 75 | accented spelling 15,942 vs 75 |
| `educatives` | `éducatif` | 74 | accented spelling 2,517 vs 74 |
| `etroite` | `étroit` | 74 | accented spelling 5,822 vs 74 |
| `reagir` | `réagir` | 74 | accented spelling 29,943 vs 74 |
| `hawai` | `hawaï` | 74 | accented spelling 1,878 vs 74 |
| `teleconseiller` | `téléconseiller` | 74 | accented spelling 454 vs 74 |
| `etroit` | `étroit` | 74 | accented spelling 16,467 vs 74 |
| `conformite` | `conformité` | 74 | accented spelling 25,425 vs 74 |
| `revet` | `revêtir` | 74 | accented spelling 1,710 vs 74 |
| `aleatoire` | `aléatoire` | 74 | accented spelling 9,144 vs 74 |
| `scenar` | `scénar` | 74 | accented spelling 472 vs 74 |
| `europeennes` | `européen` | 74 | accented spelling 16,159 vs 74 |
| `seleka` | `séléka` | 74 | accented spelling 651 vs 74 |
| `deguster` | `déguster` | 73 | accented spelling 26,452 vs 73 |
| `dieteticien` | `diététicien` | 73 | accented spelling 1,562 vs 73 |
| `negoce` | `négoce` | 73 | accented spelling 2,963 vs 73 |
| `soi-meme` | `soi-même` | 73 | accented spelling 17,583 vs 73 |
| `severe` | `sévère` | 73 | accented spelling 13,316 vs 73 |
| `casse-croute` | `casse-croûte` | 73 | accented spelling 768 vs 73 |
| `resigner` | `résigner` | 73 | accented spelling 520 vs 73 |
| `algerienne` | `algérien` | 73 | accented spelling 3,419 vs 73 |
| `delicate` | `délicat` | 73 | accented spelling 5,295 vs 73 |
| `penible` | `pénible` | 73 | accented spelling 6,263 vs 73 |
| `yaounde` | `yaoundé` | 73 | accented spelling 2,622 vs 73 |
| `athletisme` | `athlétisme` | 73 | accented spelling 4,430 vs 73 |
| `priorite` | `priorité` | 73 | accented spelling 38,879 vs 73 |
| `troika` | `troïka` | 73 | accented spelling 860 vs 73 |
| `deficit` | `déficit` | 73 | accented spelling 15,979 vs 73 |
| `etalon` | `étalon` | 73 | accented spelling 2,515 vs 73 |
| `preparatoire` | `préparatoire` | 72 | accented spelling 4,290 vs 72 |
| `debattre` | `débattre` | 72 | accented spelling 9,620 vs 72 |
| `verifiez` | `vérifier` | 72 | accented spelling 9,148 vs 72 |
| `aurelien` | `aurélien` | 72 | accented spelling 2,977 vs 72 |
| `bolero` | `boléro` | 72 | accented spelling 767 vs 72 |
| `vendome` | `vendôme` | 72 | accented spelling 1,686 vs 72 |
| `previsionnel` | `prévisionnel` | 72 | accented spelling 4,245 vs 72 |
| `emietter` | `émietter` | 72 | accented spelling 1,239 vs 72 |
| `egyptien` | `égyptien` | 72 | accented spelling 9,176 vs 72 |
| `dede` | `dédé` | 72 | accented spelling 723 vs 72 |
| `defiance` | `défiance` | 72 | accented spelling 2,114 vs 72 |
| `fede` | `fédé` | 72 | accented spelling 467 vs 72 |
| `elites` | `élite` | 71 | accented spelling 2,845 vs 71 |
| `entite` | `entité` | 71 | accented spelling 17,016 vs 71 |
| `epinards` | `épinard` | 71 | accented spelling 3,196 vs 71 |
| `cholesterol` | `cholestérol` | 71 | accented spelling 7,163 vs 71 |
| `tcheque` | `tchèque` | 71 | accented spelling 4,677 vs 71 |
| `atmosphere` | `atmosphère` | 71 | accented spelling 27,668 vs 71 |
| `massena` | `masséna` | 71 | accented spelling 406 vs 71 |
| `affinite` | `affinité` | 71 | accented spelling 3,672 vs 71 |
| `demons` | `démon` | 71 | accented spelling 3,327 vs 71 |
| `melodie` | `mélodie` | 71 | accented spelling 7,169 vs 71 |
| `realiste` | `réaliste` | 71 | accented spelling 14,644 vs 71 |
| `senegalais` | `sénégalais` | 71 | accented spelling 7,708 vs 71 |
| `emet` | `émettre` | 71 | accented spelling 2,657 vs 71 |
| `defiscalisation` | `défiscalisation` | 71 | accented spelling 2,663 vs 71 |
| `illegal` | `illégal` | 71 | accented spelling 12,487 vs 71 |
| `refection` | `réfection` | 70 | accented spelling 3,510 vs 70 |
| `regions` | `région` | 70 | accented spelling 28,172 vs 70 |
| `simeon` | `siméon` | 70 | accented spelling 637 vs 70 |
| `prothesiste` | `prothésiste` | 70 | accented spelling 775 vs 70 |
| `pezenas` | `pézenas` | 70 | accented spelling 546 vs 70 |
| `declic` | `déclic` | 70 | accented spelling 2,162 vs 70 |
| `precoce` | `précoce` | 70 | accented spelling 10,384 vs 70 |
| `emis` | `émettre` | 70 | accented spelling 5,694 vs 70 |
| `inoui` | `inouï` | 70 | accented spelling 1,557 vs 70 |
| `resiliation` | `résiliation` | 70 | accented spelling 9,262 vs 70 |
| `pretention` | `prétention` | 70 | accented spelling 5,516 vs 70 |
| `pieton` | `piéton` | 70 | accented spelling 6,574 vs 70 |
| `electrode` | `électrode` | 70 | accented spelling 1,439 vs 70 |
| `sixieme` | `sixième` | 70 | accented spelling 19,925 vs 70 |
| `dematerialisation` | `dématérialisation` | 70 | accented spelling 3,399 vs 70 |
| `rechauffer` | `réchauffer` | 69 | accented spelling 8,253 vs 69 |
| `perseverance` | `persévérance` | 69 | accented spelling 4,382 vs 69 |
| `hera` | `héra` | 69 | accented spelling 360 vs 69 |
| `clemente` | `clément` | 69 | accented spelling 490 vs 69 |
| `mael` | `maël` | 69 | accented spelling 448 vs 69 |
| `cepe` | `cèpe` | 69 | accented spelling 888 vs 69 |
| `selecteur` | `sélecteur` | 69 | accented spelling 3,269 vs 69 |
| `telechargeable` | `téléchargeable` | 69 | accented spelling 5,743 vs 69 |
| `fumee` | `fumée` | 69 | accented spelling 16,610 vs 69 |
| `demontre` | `démontrer` | 69 | accented spelling 10,568 vs 69 |
| `gege` | `gégé` | 69 | accented spelling 650 vs 69 |
| `precede` | `précéder` | 69 | accented spelling 4,874 vs 69 |
| `nievre` | `nièvre` | 68 | accented spelling 1,665 vs 68 |
| `presidentiel` | `présidentiel` | 68 | accented spelling 18,157 vs 68 |
| `ecoulement` | `écoulement` | 68 | accented spelling 5,387 vs 68 |
| `anterieur` | `antérieur` | 68 | accented spelling 11,084 vs 68 |
| `transparaitre` | `transparaître` | 68 | accented spelling 971 vs 68 |
| `telerama` | `télérama` | 68 | accented spelling 1,222 vs 68 |
| `epargner` | `épargner` | 68 | accented spelling 9,777 vs 68 |
| `ampere` | `ampère` | 68 | accented spelling 1,035 vs 68 |
| `expanse` | `expansé` | 68 | accented spelling 583 vs 68 |
| `therapeutique` | `thérapeutique` | 68 | accented spelling 16,742 vs 68 |
| `metis` | `métis` | 68 | accented spelling 2,479 vs 68 |
| `recus` | `recevoir` | 68 | accented spelling 5,787 vs 68 |
| `theorique` | `théorique` | 68 | accented spelling 13,739 vs 68 |
| `uzes` | `uzès` | 68 | accented spelling 874 vs 68 |
| `idealement` | `idéalement` | 68 | accented spelling 17,805 vs 68 |
| `cameleon` | `caméléon` | 68 | accented spelling 1,190 vs 68 |
| `eventuelle` | `éventuel` | 67 | accented spelling 6,077 vs 67 |
| `prediction` | `prédiction` | 67 | accented spelling 3,796 vs 67 |
| `basee` | `baser` | 67 | accented spelling 15,863 vs 67 |
| `solene` | `solène` | 67 | accented spelling 604 vs 67 |
| `precaution` | `précaution` | 67 | accented spelling 14,717 vs 67 |
| `presentant` | `présenter` | 67 | accented spelling 10,997 vs 67 |
| `prieure` | `prieuré` | 67 | accented spelling 2,078 vs 67 |
| `diversite` | `diversité` | 67 | accented spelling 34,992 vs 67 |
| `verin` | `vérin` | 67 | accented spelling 1,642 vs 67 |
| `naive` | `naïf` | 67 | accented spelling 905 vs 67 |
| `jeremie` | `jérémie` | 67 | accented spelling 2,536 vs 67 |
| `meknes` | `meknès` | 67 | accented spelling 714 vs 67 |
| `reside` | `résider` | 67 | accented spelling 7,374 vs 67 |
| `operatoire` | `opératoire` | 67 | accented spelling 3,585 vs 67 |
| `ieme` | `ième` | 67 | accented spelling 755 vs 67 |
| `pantheon` | `panthéon` | 67 | accented spelling 3,375 vs 67 |
| `difficultes` | `difficulté` | 67 | accented spelling 28,949 vs 67 |
| `edouard` | `édouard` | 67 | accented spelling 5,881 vs 67 |
| `ramene` | `ramener` | 67 | accented spelling 5,447 vs 67 |
| `videoludique` | `vidéoludique` | 67 | accented spelling 775 vs 67 |
| `predictive` | `prédictif` | 67 | accented spelling 527 vs 67 |
| `encyclopedie` | `encyclopédie` | 67 | accented spelling 7,404 vs 67 |
| `reveillon` | `réveillon` | 66 | accented spelling 4,457 vs 66 |
| `declarer` | `déclarer` | 66 | accented spelling 72,664 vs 66 |
| `peril` | `péril` | 66 | accented spelling 8,374 vs 66 |
| `lateral` | `latéral` | 66 | accented spelling 12,752 vs 66 |
| `neant` | `néant` | 66 | accented spelling 4,119 vs 66 |
| `presentent` | `présenter` | 66 | accented spelling 10,440 vs 66 |
| `heracles` | `héraclès` | 66 | accented spelling 388 vs 66 |
| `considerable` | `considérable` | 66 | accented spelling 14,957 vs 66 |
| `depenser` | `dépenser` | 66 | accented spelling 21,400 vs 66 |
| `relacher` | `relâcher` | 66 | accented spelling 5,183 vs 66 |
| `desirer` | `désirer` | 66 | accented spelling 30,451 vs 66 |
| `ukulele` | `ukulélé` | 66 | accented spelling 627 vs 66 |
| `recipient` | `récipient` | 66 | accented spelling 9,413 vs 66 |
| `reels` | `réel` | 66 | accented spelling 6,627 vs 66 |
| `republicain` | `républicain` | 66 | accented spelling 16,091 vs 66 |
| `sement` | `semer` | 66 | accented spelling 403 vs 66 |
| `pylone` | `pylône` | 66 | accented spelling 780 vs 66 |
| `possedent` | `posséder` | 66 | accented spelling 8,037 vs 66 |
| `hades` | `hadès` | 66 | accented spelling 542 vs 66 |
| `determinant` | `déterminant` | 66 | accented spelling 9,164 vs 66 |
| `emouvant` | `émouvant` | 66 | accented spelling 5,737 vs 66 |
| `eclaircir` | `éclaircir` | 66 | accented spelling 3,765 vs 66 |
| `arsene` | `arsène` | 66 | accented spelling 1,354 vs 66 |
| `theoreme` | `théorème` | 66 | accented spelling 1,830 vs 66 |
| `noumea` | `nouméa` | 66 | accented spelling 1,212 vs 66 |
| `detenir` | `détenir` | 65 | accented spelling 20,916 vs 65 |
| `chateaubriant` | `châteaubriant` | 65 | accented spelling 482 vs 65 |
| `agregat` | `agrégat` | 65 | accented spelling 2,104 vs 65 |
| `flaner` | `flâner` | 65 | accented spelling 3,058 vs 65 |
| `dus` | `dûs` | 65 | accented spelling 624 vs 65 |
| `inedit` | `inédit` | 65 | accented spelling 19,935 vs 65 |
| `delit` | `délit` | 65 | accented spelling 10,369 vs 65 |
| `itele` | `itélé` | 65 | accented spelling 398 vs 65 |
| `etole` | `étole` | 65 | accented spelling 554 vs 65 |
| `cretin` | `crétin` | 65 | accented spelling 1,928 vs 65 |
| `briancon` | `briançon` | 65 | accented spelling 929 vs 65 |
| `eco-conception` | `éco-conception` | 65 | accented spelling 725 vs 65 |
| `eloigner` | `éloigner` | 64 | accented spelling 9,590 vs 64 |
| `arkea` | `arkéa` | 64 | accented spelling 382 vs 64 |
| `restes` | `rester` | 64 | accented spelling 3,908 vs 64 |
| `haifa` | `haïfa` | 64 | accented spelling 468 vs 64 |
| `eclats` | `éclat` | 64 | accented spelling 2,816 vs 64 |
| `ecoutons` | `écouter` | 64 | accented spelling 517 vs 64 |
| `desagreable` | `désagréable` | 64 | accented spelling 8,070 vs 64 |
| `polynesie` | `polynésie` | 64 | accented spelling 5,136 vs 64 |
| `cathedrale` | `cathédrale` | 64 | accented spelling 16,090 vs 64 |
| `teletravail` | `télétravail` | 64 | accented spelling 6,980 vs 64 |
| `ideale` | `idéal` | 64 | accented spelling 19,829 vs 64 |
| `montes` | `monter` | 64 | accented spelling 2,782 vs 64 |
| `caledonie` | `calédonie` | 64 | accented spelling 1,268 vs 64 |
| `etend` | `étendre` | 64 | accented spelling 1,536 vs 64 |
| `heritier` | `héritier` | 64 | accented spelling 10,241 vs 64 |
| `survetement` | `survêtement` | 64 | accented spelling 1,234 vs 64 |
| `cegep` | `cégep` | 63 | accented spelling 3,764 vs 63 |
| `emotionnel` | `émotionnel` | 63 | accented spelling 11,697 vs 63 |
| `resilier` | `résilier` | 63 | accented spelling 6,494 vs 63 |
| `reclamation` | `réclamation` | 63 | accented spelling 11,887 vs 63 |
| `cinquieme` | `cinquième` | 63 | accented spelling 30,584 vs 63 |
| `precautions` | `précaution` | 63 | accented spelling 6,247 vs 63 |
| `mecano` | `mécano` | 63 | accented spelling 954 vs 63 |
| `epilepsie` | `épilepsie` | 63 | accented spelling 2,017 vs 63 |
| `etain` | `étain` | 63 | accented spelling 1,957 vs 63 |
| `etirement` | `étirement` | 63 | accented spelling 3,154 vs 63 |
| `appreciation` | `appréciation` | 63 | accented spelling 10,985 vs 63 |
| `entrainements` | `entraînement` | 63 | accented spelling 3,235 vs 63 |
| `zenitude` | `zénitude` | 63 | accented spelling 334 vs 63 |
| `erotisme` | `érotisme` | 63 | accented spelling 1,574 vs 63 |
| `routiere` | `routier` | 63 | accented spelling 5,915 vs 63 |
| `drolement` | `drôlement` | 63 | accented spelling 1,496 vs 63 |
| `operationnelle` | `opérationnel` | 63 | accented spelling 4,760 vs 63 |
| `paton` | `pâton` | 62 | accented spelling 971 vs 62 |
| `implementation` | `implémentation` | 62 | accented spelling 4,287 vs 62 |
| `fermee` | `fermer` | 62 | accented spelling 6,477 vs 62 |
| `sinai` | `sinaï` | 62 | accented spelling 1,260 vs 62 |
| `regnier` | `régnier` | 62 | accented spelling 320 vs 62 |
| `fievre` | `fièvre` | 62 | accented spelling 10,867 vs 62 |
| `equilibrer` | `équilibrer` | 62 | accented spelling 6,206 vs 62 |
| `eruption` | `éruption` | 62 | accented spelling 5,584 vs 62 |
| `telecommunication` | `télécommunication` | 62 | accented spelling 6,448 vs 62 |
| `reze` | `rezé` | 62 | accented spelling 978 vs 62 |
| `velos` | `vélo` | 62 | accented spelling 7,512 vs 62 |
| `genealogique` | `généalogique` | 62 | accented spelling 2,716 vs 62 |
| `precieuse` | `précieux` | 62 | accented spelling 4,729 vs 62 |
| `etablissez` | `établir` | 62 | accented spelling 635 vs 62 |
| `geranium` | `géranium` | 62 | accented spelling 1,604 vs 62 |
| `referencer` | `référencer` | 62 | accented spelling 7,676 vs 62 |
| `monoi` | `monoï` | 62 | accented spelling 718 vs 62 |
| `electeur` | `électeur` | 62 | accented spelling 10,237 vs 62 |
| `seisme` | `séisme` | 62 | accented spelling 5,729 vs 62 |
| `delivrance` | `délivrance` | 62 | accented spelling 9,394 vs 62 |
| `premierement` | `premièrement` | 61 | accented spelling 5,759 vs 61 |
| `kefir` | `kéfir` | 61 | accented spelling 1,071 vs 61 |
| `experimentation` | `expérimentation` | 61 | accented spelling 12,007 vs 61 |
| `compatibilite` | `compatibilité` | 61 | accented spelling 12,553 vs 61 |
| `degorgement` | `dégorgement` | 61 | accented spelling 653 vs 61 |
| `emettre` | `émettre` | 61 | accented spelling 20,599 vs 61 |
| `etiquettes` | `étiquette` | 61 | accented spelling 6,478 vs 61 |
| `luminosite` | `luminosité` | 61 | accented spelling 12,369 vs 61 |
| `fonctionnalites` | `fonctionnalité` | 61 | accented spelling 25,861 vs 61 |
| `utilite` | `utilité` | 61 | accented spelling 18,748 vs 61 |
| `desoler` | `désoler` | 61 | accented spelling 800 vs 61 |
| `genetique` | `génétique` | 61 | accented spelling 14,093 vs 61 |
| `appuye` | `appuyer` | 61 | accented spelling 2,298 vs 61 |
| `jehovah` | `jéhovah` | 61 | accented spelling 928 vs 61 |
| `resonance` | `résonance` | 61 | accented spelling 4,361 vs 61 |
| `realisateur` | `réalisateur` | 61 | accented spelling 26,222 vs 61 |
| `creatine` | `créatine` | 61 | accented spelling 1,698 vs 61 |
| `negociateur` | `négociateur` | 61 | accented spelling 2,211 vs 61 |
| `decrocher` | `décrocher` | 60 | accented spelling 12,194 vs 60 |
| `economiquement` | `économiquement` | 60 | accented spelling 3,571 vs 60 |
| `speculation` | `spéculation` | 60 | accented spelling 4,843 vs 60 |
| `apogee` | `apogée` | 60 | accented spelling 3,255 vs 60 |
| `hebert` | `hébert` | 60 | accented spelling 886 vs 60 |
| `beguin` | `béguin` | 60 | accented spelling 721 vs 60 |
| `recue` | `recevoir` | 60 | accented spelling 4,242 vs 60 |
| `episodes` | `épisode` | 60 | accented spelling 11,692 vs 60 |
| `lineaire` | `linéaire` | 60 | accented spelling 9,690 vs 60 |
| `stabilite` | `stabilité` | 60 | accented spelling 25,054 vs 60 |
| `genealogie` | `généalogie` | 60 | accented spelling 3,258 vs 60 |
| `antiquite` | `antiquité` | 60 | accented spelling 10,058 vs 60 |
| `paquerette` | `pâquerette` | 60 | accented spelling 531 vs 60 |
| `parenthese` | `parenthèse` | 60 | accented spelling 5,382 vs 60 |
| `cimetiere` | `cimetière` | 60 | accented spelling 12,438 vs 60 |
| `preserve` | `préserver` | 60 | accented spelling 3,845 vs 60 |
| `deboucher` | `déboucher` | 60 | accented spelling 6,497 vs 60 |
| `medication` | `médication` | 60 | accented spelling 981 vs 60 |
| `europeens` | `européen` | 60 | accented spelling 22,411 vs 60 |
| `baclofene` | `baclofène` | 60 | accented spelling 300 vs 60 |
| `reussit` | `réussir` | 59 | accented spelling 5,220 vs 59 |
| `mout` | `moût` | 59 | accented spelling 1,015 vs 59 |
| `confrerie` | `confrérie` | 59 | accented spelling 3,193 vs 59 |
| `impermeable` | `imperméable` | 59 | accented spelling 7,998 vs 59 |
| `pompei` | `pompéi` | 59 | accented spelling 792 vs 59 |
| `ecologiste` | `écologiste` | 59 | accented spelling 5,800 vs 59 |
| `preservatif` | `préservatif` | 59 | accented spelling 3,038 vs 59 |
| `guere` | `guère` | 59 | accented spelling 15,642 vs 59 |
| `epoustouflant` | `époustouflant` | 59 | accented spelling 3,378 vs 59 |
| `alencon` | `alençon` | 59 | accented spelling 1,108 vs 59 |
| `ecrivez` | `écrire` | 59 | accented spelling 3,993 vs 59 |
| `herisson` | `hérisson` | 59 | accented spelling 2,226 vs 59 |
| `deblocage` | `déblocage` | 59 | accented spelling 2,451 vs 59 |
| `cocaine` | `cocaïne` | 59 | accented spelling 2,553 vs 59 |
| `rapidite` | `rapidité` | 59 | accented spelling 13,212 vs 59 |
| `regionaux` | `régional` | 59 | accented spelling 7,334 vs 59 |
| `molecule` | `molécule` | 59 | accented spelling 7,746 vs 59 |
| `modelisation` | `modélisation` | 59 | accented spelling 8,792 vs 59 |
| `denonce` | `dénoncer` | 59 | accented spelling 8,993 vs 59 |
| `resulte` | `résulter` | 58 | accented spelling 5,775 vs 58 |
| `maidan` | `maïdan` | 58 | accented spelling 358 vs 58 |
| `creole` | `créole` | 58 | accented spelling 3,478 vs 58 |
| `veterans` | `vétéran` | 58 | accented spelling 1,423 vs 58 |
| `tranquillite` | `tranquillité` | 58 | accented spelling 12,298 vs 58 |
| `residentiel` | `résidentiel` | 58 | accented spelling 11,181 vs 58 |
| `preferable` | `préférable` | 58 | accented spelling 18,223 vs 58 |
| `desespoir` | `désespoir` | 58 | accented spelling 6,509 vs 58 |
| `echauffement` | `échauffement` | 58 | accented spelling 3,357 vs 58 |
| `reconciliation` | `réconciliation` | 58 | accented spelling 6,465 vs 58 |
| `ecoquartier` | `écoquartier` | 58 | accented spelling 712 vs 58 |
| `oue` | `oué` | 58 | accented spelling 465 vs 58 |
| `geres` | `gérer` | 58 | accented spelling 2,883 vs 58 |
| `mylene` | `mylène` | 58 | accented spelling 1,704 vs 58 |
| `menager` | `ménager` | 58 | accented spelling 10,509 vs 58 |
| `debarque` | `débarquer` | 58 | accented spelling 4,396 vs 58 |
| `prets` | `prêt` | 58 | accented spelling 19,766 vs 58 |
| `becane` | `bécane` | 58 | accented spelling 1,012 vs 58 |
| `ecarts` | `écart` | 58 | accented spelling 2,829 vs 58 |
| `ecarlate` | `écarlate` | 58 | accented spelling 1,264 vs 58 |
| `beneficiaire` | `bénéficiaire` | 58 | accented spelling 17,268 vs 58 |
| `emoi` | `émoi` | 57 | accented spelling 2,011 vs 57 |
| `debarrasser` | `débarrasser` | 57 | accented spelling 13,957 vs 57 |
| `serguei` | `sergueï` | 57 | accented spelling 886 vs 57 |
| `resilience` | `résilience` | 57 | accented spelling 5,887 vs 57 |
| `aissa` | `aïssa` | 57 | accented spelling 306 vs 57 |
| `solferino` | `solférino` | 57 | accented spelling 340 vs 57 |
| `allocine` | `allociné` | 57 | accented spelling 948 vs 57 |
| `fonciere` | `foncier` | 57 | accented spelling 3,387 vs 57 |
| `mutualite` | `mutualité` | 57 | accented spelling 3,130 vs 57 |
| `trouvees` | `trouver` | 57 | accented spelling 2,476 vs 57 |
| `kabore` | `kaboré` | 57 | accented spelling 506 vs 57 |
| `reinstaller` | `réinstaller` | 57 | accented spelling 2,600 vs 57 |
| `esperanto` | `espéranto` | 57 | accented spelling 2,076 vs 57 |
| `tetouan` | `tétouan` | 57 | accented spelling 510 vs 57 |
| `scenarios` | `scénario` | 57 | accented spelling 4,752 vs 57 |
| `prothese` | `prothèse` | 57 | accented spelling 6,010 vs 57 |
| `demarquer` | `démarquer` | 57 | accented spelling 1,835 vs 57 |
| `enerver` | `énerver` | 57 | accented spelling 2,637 vs 57 |
| `synthe` | `synthé` | 57 | accented spelling 1,078 vs 57 |
| `scolarite` | `scolarité` | 57 | accented spelling 8,949 vs 57 |
| `roliste` | `rôliste` | 56 | accented spelling 341 vs 56 |
| `decevant` | `décevant` | 56 | accented spelling 4,763 vs 56 |
| `confidentialite` | `confidentialité` | 56 | accented spelling 27,631 vs 56 |
| `ejaculer` | `éjaculer` | 56 | accented spelling 660 vs 56 |
| `mensualite` | `mensualité` | 56 | accented spelling 3,217 vs 56 |
| `imperatif` | `impératif` | 56 | accented spelling 11,581 vs 56 |
| `redemarrer` | `redémarrer` | 56 | accented spelling 6,035 vs 56 |
| `murier` | `mûrier` | 56 | accented spelling 642 vs 56 |
| `chainon` | `chaînon` | 56 | accented spelling 509 vs 56 |
| `beneficiez` | `bénéficier` | 56 | accented spelling 10,056 vs 56 |
| `desirent` | `désirer` | 56 | accented spelling 2,892 vs 56 |
| `decanter` | `décanter` | 56 | accented spelling 469 vs 56 |
| `usees` | `usé` | 56 | accented spelling 1,151 vs 56 |
| `visibilite` | `visibilité` | 55 | accented spelling 25,079 vs 55 |
| `faitage` | `faîtage` | 55 | accented spelling 373 vs 55 |
| `alize` | `alizé` | 55 | accented spelling 526 vs 55 |
| `regaler` | `régaler` | 55 | accented spelling 3,961 vs 55 |
| `apprehender` | `appréhender` | 55 | accented spelling 12,456 vs 55 |
| `electrification` | `électrification` | 55 | accented spelling 1,590 vs 55 |
| `guerison` | `guérison` | 55 | accented spelling 11,131 vs 55 |
| `egaux` | `égal` | 55 | accented spelling 1,894 vs 55 |
| `caiman` | `caïman` | 55 | accented spelling 549 vs 55 |
| `couturiere` | `couturière` | 55 | accented spelling 1,908 vs 55 |
| `reuni` | `réunir` | 55 | accented spelling 4,926 vs 55 |
| `medard` | `médard` | 55 | accented spelling 390 vs 55 |
| `preferent` | `préférer` | 55 | accented spelling 5,284 vs 55 |
| `medicaments` | `médicament` | 55 | accented spelling 22,685 vs 55 |
| `cotes-d'armor` | `côtes-d'armor` | 55 | accented spelling 668 vs 55 |
| `naitra` | `naître` | 54 | accented spelling 313 vs 54 |
| `negre` | `nègre` | 54 | accented spelling 1,852 vs 54 |
| `adhere` | `adhérer` | 54 | accented spelling 2,930 vs 54 |
| `eminent` | `éminent` | 54 | accented spelling 2,955 vs 54 |
| `appreciez` | `apprécier` | 54 | accented spelling 2,437 vs 54 |
| `chataignier` | `châtaignier` | 54 | accented spelling 1,119 vs 54 |
| `etonner` | `étonner` | 54 | accented spelling 7,905 vs 54 |
| `effectuee` | `effectuer` | 54 | accented spelling 9,574 vs 54 |
| `ecarter` | `écarter` | 54 | accented spelling 9,611 vs 54 |
| `ecrasement` | `écrasement` | 54 | accented spelling 1,607 vs 54 |
| `paranoia` | `paranoïa` | 54 | accented spelling 1,260 vs 54 |
| `acerola` | `acérola` | 54 | accented spelling 462 vs 54 |
| `epilateur` | `épilateur` | 54 | accented spelling 895 vs 54 |
| `rechauffement` | `réchauffement` | 54 | accented spelling 10,818 vs 54 |
| `decorative` | `décoratif` | 54 | accented spelling 1,567 vs 54 |
| `balancoire` | `balançoire` | 54 | accented spelling 2,123 vs 54 |
| `sedentaire` | `sédentaire` | 54 | accented spelling 1,931 vs 54 |
| `concus` | `concevoir` | 54 | accented spelling 9,105 vs 54 |
| `peniche` | `péniche` | 54 | accented spelling 1,663 vs 54 |
| `reviser` | `réviser` | 54 | accented spelling 9,640 vs 54 |
| `visceral` | `viscéral` | 54 | accented spelling 1,001 vs 54 |
| `legalement` | `légalement` | 54 | accented spelling 6,354 vs 54 |
| `melina` | `mélina` | 54 | accented spelling 316 vs 54 |
| `genereux` | `généreux` | 54 | accented spelling 15,103 vs 54 |
| `obsolete` | `obsolète` | 54 | accented spelling 4,309 vs 54 |
| `nurburgring` | `nürburgring` | 54 | accented spelling 404 vs 54 |
| `preservation` | `préservation` | 53 | accented spelling 10,454 vs 53 |
| `detresse` | `détresse` | 53 | accented spelling 7,554 vs 53 |
| `perpetuel` | `perpétuel` | 53 | accented spelling 4,786 vs 53 |
| `ecotourisme` | `écotourisme` | 53 | accented spelling 838 vs 53 |
| `criterium` | `critérium` | 53 | accented spelling 824 vs 53 |
| `volonte` | `volonté` | 53 | accented spelling 68,998 vs 53 |
| `eminence` | `éminence` | 53 | accented spelling 564 vs 53 |
| `originalite` | `originalité` | 53 | accented spelling 15,901 vs 53 |
| `epinette` | `épinette` | 53 | accented spelling 329 vs 53 |
| `boreal` | `boréal` | 53 | accented spelling 1,368 vs 53 |
| `handicapees` | `handicapé` | 53 | accented spelling 6,857 vs 53 |
| `sepia` | `sépia` | 53 | accented spelling 563 vs 53 |
| `herpes` | `herpès` | 53 | accented spelling 1,622 vs 53 |
| `montpellierain` | `montpelliérain` | 53 | accented spelling 807 vs 53 |
| `infame` | `infâme` | 53 | accented spelling 1,611 vs 53 |
| `aloes` | `aloès` | 53 | accented spelling 804 vs 53 |
| `pegase` | `pégase` | 53 | accented spelling 679 vs 53 |
| `benedicte` | `bénédicte` | 53 | accented spelling 1,759 vs 53 |
| `decryptage` | `décryptage` | 53 | accented spelling 3,032 vs 53 |
| `heberger` | `héberger` | 53 | accented spelling 11,261 vs 53 |
| `metrage` | `métrage` | 53 | accented spelling 6,489 vs 53 |
| `confederation` | `confédération` | 53 | accented spelling 8,288 vs 53 |
| `decoder` | `décoder` | 53 | accented spelling 1,900 vs 53 |
| `nocibe` | `nocibé` | 53 | accented spelling 548 vs 53 |
| `helico` | `hélico` | 53 | accented spelling 803 vs 53 |
| `denominateur` | `dénominateur` | 53 | accented spelling 1,209 vs 53 |
| `detourage` | `détourage` | 53 | accented spelling 587 vs 53 |
| `interessante` | `intéressant` | 52 | accented spelling 11,855 vs 52 |
| `intermarche` | `intermarché` | 52 | accented spelling 1,368 vs 52 |
| `celebrite` | `célébrité` | 52 | accented spelling 6,810 vs 52 |
| `auto-ecole` | `auto-école` | 52 | accented spelling 2,150 vs 52 |
| `automatise` | `automatiser` | 52 | accented spelling 2,321 vs 52 |
| `competitif` | `compétitif` | 52 | accented spelling 9,963 vs 52 |
| `etonnement` | `étonnement` | 52 | accented spelling 3,425 vs 52 |
| `beneficie` | `bénéficier` | 52 | accented spelling 17,744 vs 52 |
| `bacterie` | `bactérie` | 52 | accented spelling 9,762 vs 52 |
| `petanque` | `pétanque` | 52 | accented spelling 4,111 vs 52 |
| `musees` | `musée` | 52 | accented spelling 9,099 vs 52 |
| `finalite` | `finalité` | 52 | accented spelling 9,460 vs 52 |
| `meridien` | `méridien` | 52 | accented spelling 2,054 vs 52 |
| `deviation` | `déviation` | 52 | accented spelling 2,345 vs 52 |
| `mahe` | `mahé` | 52 | accented spelling 990 vs 52 |
| `reducteur` | `réducteur` | 52 | accented spelling 3,001 vs 52 |
| `barometre` | `baromètre` | 52 | accented spelling 5,920 vs 52 |
| `cheche` | `chèche` | 52 | accented spelling 367 vs 52 |
| `phenoxyethanol` | `phénoxyéthanol` | 52 | accented spelling 283 vs 52 |
| `prophetie` | `prophétie` | 52 | accented spelling 3,155 vs 52 |
| `trocadero` | `trocadéro` | 52 | accented spelling 1,082 vs 52 |
| `paleo` | `paléo` | 52 | accented spelling 810 vs 52 |
| `humidite` | `humidité` | 52 | accented spelling 23,423 vs 52 |
| `retention` | `rétention` | 52 | accented spelling 7,466 vs 52 |
| `champetre` | `champêtre` | 52 | accented spelling 3,440 vs 52 |
| `halogene` | `halogène` | 52 | accented spelling 1,353 vs 52 |
| `juppe` | `juppé` | 52 | accented spelling 3,738 vs 52 |
| `nigerian` | `nigérian` | 51 | accented spelling 2,415 vs 51 |
| `convivialite` | `convivialité` | 51 | accented spelling 12,401 vs 51 |
| `piemont` | `piémont` | 51 | accented spelling 1,288 vs 51 |
| `appat` | `appât` | 51 | accented spelling 2,165 vs 51 |
| `acheve` | `achever` | 51 | accented spelling 3,425 vs 51 |
| `ecolier` | `écolier` | 51 | accented spelling 3,033 vs 51 |
| `echangeur` | `échangeur` | 51 | accented spelling 3,044 vs 51 |
| `creativite` | `créativité` | 51 | accented spelling 25,037 vs 51 |
| `economiseur` | `économiseur` | 51 | accented spelling 1,061 vs 51 |
| `detention` | `détention` | 51 | accented spelling 14,271 vs 51 |
| `passionnee` | `passionné` | 51 | accented spelling 4,617 vs 51 |
| `metallurgie` | `métallurgie` | 51 | accented spelling 2,860 vs 51 |
| `exterieures` | `extérieur` | 51 | accented spelling 7,042 vs 51 |
| `eveiller` | `éveiller` | 51 | accented spelling 6,406 vs 51 |
| `mysterieux` | `mystérieux` | 51 | accented spelling 15,556 vs 51 |
| `telethon` | `téléthon` | 51 | accented spelling 1,958 vs 51 |
| `etrusque` | `étrusque` | 51 | accented spelling 362 vs 51 |
| `expeditions` | `expédition` | 51 | accented spelling 2,397 vs 51 |
| `peronne` | `péronne` | 51 | accented spelling 282 vs 51 |
| `sorciere` | `sorcière` | 51 | accented spelling 6,914 vs 51 |
| `gueguerre` | `guéguerre` | 51 | accented spelling 318 vs 51 |
| `platrerie` | `plâtrerie` | 51 | accented spelling 716 vs 51 |
| `quimperle` | `quimperlé` | 51 | accented spelling 416 vs 51 |
| `catheter` | `cathéter` | 51 | accented spelling 768 vs 51 |
| `crepus` | `crépu` | 51 | accented spelling 558 vs 51 |
| `emotionnelle` | `émotionnel` | 50 | accented spelling 2,845 vs 50 |
| `gaterie` | `gâterie` | 50 | accented spelling 411 vs 50 |
| `lecons` | `leçon` | 50 | accented spelling 7,128 vs 50 |
| `comete` | `comète` | 50 | accented spelling 2,626 vs 50 |
| `electrogene` | `électrogène` | 50 | accented spelling 651 vs 50 |
| `accompagnee` | `accompagner` | 50 | accented spelling 8,234 vs 50 |
| `pecan` | `pécan` | 50 | accented spelling 1,296 vs 50 |
| `lezard` | `lézard` | 50 | accented spelling 1,922 vs 50 |
| `desordre` | `désordre` | 50 | accented spelling 7,182 vs 50 |
| `thailandais` | `thaïlandais` | 50 | accented spelling 3,265 vs 50 |
| `faisabilite` | `faisabilité` | 50 | accented spelling 4,925 vs 50 |
| `periodique` | `périodique` | 50 | accented spelling 5,906 vs 50 |
| `selectif` | `sélectif` | 50 | accented spelling 4,820 vs 50 |
| `editez` | `éditer` | 50 | accented spelling 289 vs 50 |
| `armenien` | `arménien` | 50 | accented spelling 3,417 vs 50 |
| `archeologie` | `archéologie` | 50 | accented spelling 6,347 vs 50 |
| `millenaire` | `millénaire` | 50 | accented spelling 7,093 vs 50 |
| `ophelie` | `ophélie` | 50 | accented spelling 952 vs 50 |
| `proposees` | `proposer` | 49 | accented spelling 15,060 vs 49 |
| `ajoutee` | `ajouter` | 49 | accented spelling 8,301 vs 49 |
| `provence-alpes-cote` | `provence-alpes-côte` | 49 | accented spelling 2,120 vs 49 |
| `taiga` | `taïga` | 49 | accented spelling 307 vs 49 |
| `veran` | `véran` | 49 | accented spelling 958 vs 49 |
| `declin` | `déclin` | 49 | accented spelling 7,018 vs 49 |
| `reminiscence` | `réminiscence` | 49 | accented spelling 674 vs 49 |
| `bruyere` | `bruyère` | 49 | accented spelling 2,183 vs 49 |
| `amethyste` | `améthyste` | 49 | accented spelling 1,688 vs 49 |
| `belier` | `bélier` | 49 | accented spelling 3,128 vs 49 |
| `mediatique` | `médiatique` | 49 | accented spelling 14,392 vs 49 |
| `delirant` | `délirant` | 49 | accented spelling 2,629 vs 49 |
| `regression` | `régression` | 49 | accented spelling 3,428 vs 49 |
| `agregation` | `agrégation` | 49 | accented spelling 2,499 vs 49 |
| `eloignez` | `éloigner` | 49 | accented spelling 311 vs 49 |
| `reveillez` | `réveiller` | 49 | accented spelling 572 vs 49 |
| `degager` | `dégager` | 49 | accented spelling 19,459 vs 49 |
| `presentoir` | `présentoir` | 49 | accented spelling 1,889 vs 49 |
| `evitant` | `éviter` | 49 | accented spelling 4,454 vs 49 |
| `personnalisee` | `personnaliser` | 49 | accented spelling 9,710 vs 49 |
| `pretend` | `prétendre` | 49 | accented spelling 3,743 vs 49 |
| `mediocre` | `médiocre` | 49 | accented spelling 4,550 vs 49 |
| `expressement` | `expressément` | 49 | accented spelling 7,035 vs 49 |
| `deontologie` | `déontologie` | 49 | accented spelling 4,941 vs 49 |
| `aumonier` | `aumônier` | 48 | accented spelling 861 vs 48 |
| `keke` | `kéké` | 48 | accented spelling 260 vs 48 |
| `equipier` | `équipier` | 48 | accented spelling 1,623 vs 48 |
| `elire` | `élire` | 48 | accented spelling 23,114 vs 48 |
| `necessitent` | `nécessiter` | 48 | accented spelling 6,136 vs 48 |
| `funes` | `funès` | 48 | accented spelling 334 vs 48 |
| `etudiantes` | `étudiant` | 48 | accented spelling 2,765 vs 48 |
| `kerastase` | `kérastase` | 48 | accented spelling 296 vs 48 |
| `sondes` | `sonder` | 48 | accented spelling 944 vs 48 |
| `aperitif` | `apéritif` | 48 | accented spelling 9,753 vs 48 |
| `secheresse` | `sécheresse` | 48 | accented spelling 8,552 vs 48 |
| `negatives` | `négatif` | 48 | accented spelling 3,954 vs 48 |
| `thermometre` | `thermomètre` | 48 | accented spelling 4,590 vs 48 |
| `revez` | `rêver` | 48 | accented spelling 2,535 vs 48 |
| `curiosite` | `curiosité` | 48 | accented spelling 16,101 vs 48 |
| `trepied` | `trépied` | 48 | accented spelling 3,257 vs 48 |
| `defaire` | `défaire` | 48 | accented spelling 6,264 vs 48 |
| `retractable` | `rétractable` | 48 | accented spelling 1,956 vs 48 |
| `veteran` | `vétéran` | 48 | accented spelling 3,926 vs 48 |
| `loudeac` | `loudéac` | 48 | accented spelling 316 vs 48 |
| `accelerateur` | `accélérateur` | 48 | accented spelling 4,592 vs 48 |
| `ferriere` | `ferrière` | 48 | accented spelling 372 vs 48 |
| `pecresse` | `pécresse` | 48 | accented spelling 1,832 vs 48 |
| `theiere` | `théière` | 48 | accented spelling 2,235 vs 48 |
| `deplacements` | `déplacement` | 48 | accented spelling 11,664 vs 48 |
| `sophistique` | `sophistiqué` | 48 | accented spelling 4,648 vs 48 |
| `definit` | `définir` | 48 | accented spelling 6,638 vs 48 |
| `cerebral` | `cérébral` | 48 | accented spelling 7,275 vs 48 |
| `numeros` | `numéro` | 47 | accented spelling 9,218 vs 47 |
| `perpetuellement` | `perpétuellement` | 47 | accented spelling 964 vs 47 |
| `poignees` | `poignée` | 47 | accented spelling 5,014 vs 47 |
| `prealablement` | `préalablement` | 47 | accented spelling 13,573 vs 47 |
| `neoprene` | `néoprène` | 47 | accented spelling 2,470 vs 47 |
| `financierement` | `financièrement` | 47 | accented spelling 7,508 vs 47 |
| `experimenter` | `expérimenter` | 47 | accented spelling 15,667 vs 47 |
| `telephoner` | `téléphoner` | 47 | accented spelling 7,101 vs 47 |
| `consideree` | `considérer` | 47 | accented spelling 9,344 vs 47 |
| `posterieur` | `postérieur` | 47 | accented spelling 3,624 vs 47 |
| `tresorier` | `trésorier` | 47 | accented spelling 3,285 vs 47 |
| `genital` | `génital` | 47 | accented spelling 1,922 vs 47 |
| `sitot` | `sitôt` | 47 | accented spelling 2,726 vs 47 |
| `eolienne` | `éolienne` | 47 | accented spelling 5,144 vs 47 |
| `creatures` | `créature` | 47 | accented spelling 5,282 vs 47 |
| `hesitation` | `hésitation` | 47 | accented spelling 6,206 vs 47 |
| `babord` | `bâbord` | 47 | accented spelling 421 vs 47 |
| `arretent` | `arrêter` | 47 | accented spelling 1,686 vs 47 |
| `epinard` | `épinard` | 47 | accented spelling 4,180 vs 47 |
| `recapitulatif` | `récapitulatif` | 47 | accented spelling 6,140 vs 47 |
| `paien` | `païen` | 47 | accented spelling 1,888 vs 47 |
| `citoyennete` | `citoyenneté` | 47 | accented spelling 9,386 vs 47 |
| `puree` | `purée` | 47 | accented spelling 13,787 vs 47 |
| `venissieux` | `vénissieux` | 47 | accented spelling 1,160 vs 47 |
| `benevoles` | `bénévole` | 47 | accented spelling 10,637 vs 47 |
| `sensualite` | `sensualité` | 47 | accented spelling 3,299 vs 47 |
| `etat-civil` | `état-civil` | 47 | accented spelling 562 vs 47 |
| `indument` | `indûment` | 47 | accented spelling 876 vs 47 |
| `traitrise` | `traîtrise` | 47 | accented spelling 281 vs 47 |
| `ideologie` | `idéologie` | 47 | accented spelling 9,562 vs 47 |
| `hospitaliere` | `hospitalier` | 47 | accented spelling 1,832 vs 47 |
| `dependent` | `dépendre` | 46 | accented spelling 4,111 vs 46 |
| `clarte` | `clarté` | 46 | accented spelling 9,064 vs 46 |
| `pulverisation` | `pulvérisation` | 46 | accented spelling 3,313 vs 46 |
| `depister` | `dépister` | 46 | accented spelling 1,815 vs 46 |
| `cameras` | `caméra` | 46 | accented spelling 7,181 vs 46 |
| `encheres` | `enchère` | 46 | accented spelling 4,132 vs 46 |
| `ramses` | `ramsès` | 46 | accented spelling 260 vs 46 |
| `lycees` | `lycée` | 46 | accented spelling 4,254 vs 46 |
| `adaptees` | `adapter` | 46 | accented spelling 12,242 vs 46 |
| `reclamer` | `réclamer` | 46 | accented spelling 19,301 vs 46 |
| `saint-raphael` | `saint-raphaël` | 46 | accented spelling 688 vs 46 |
| `apercoit` | `apercevoir` | 46 | accented spelling 1,686 vs 46 |
| `median` | `médian` | 46 | accented spelling 2,797 vs 46 |
| `denoncer` | `dénoncer` | 46 | accented spelling 25,980 vs 46 |
| `rentabilite` | `rentabilité` | 46 | accented spelling 11,971 vs 46 |
| `reservations` | `réservation` | 46 | accented spelling 6,308 vs 46 |
| `self-defense` | `self-défense` | 46 | accented spelling 306 vs 46 |
| `energique` | `énergique` | 46 | accented spelling 3,672 vs 46 |
| `protegez` | `protéger` | 46 | accented spelling 2,158 vs 46 |
| `extrement` | `extrêmement` | 46 | accented spelling 283 vs 46 |
| `guerande` | `guérande` | 46 | accented spelling 1,470 vs 46 |
| `multitache` | `multitâche` | 46 | accented spelling 1,031 vs 46 |
| `createurs` | `créateur` | 46 | accented spelling 9,600 vs 46 |
| `capacites` | `capacité` | 46 | accented spelling 20,549 vs 46 |
| `dieudonne` | `dieudonné` | 46 | accented spelling 3,353 vs 46 |
| `etendard` | `étendard` | 46 | accented spelling 1,395 vs 46 |
| `deodorant` | `déodorant` | 46 | accented spelling 1,976 vs 46 |
| `elit` | `élire` | 46 | accented spelling 406 vs 46 |
| `huitres` | `huître` | 46 | accented spelling 1,782 vs 46 |
| `reveuse` | `rêveur` | 46 | accented spelling 429 vs 46 |
| `developpant` | `développer` | 46 | accented spelling 2,650 vs 46 |
| `bove` | `bové` | 45 | accented spelling 672 vs 45 |
| `blamer` | `blâmer` | 45 | accented spelling 2,518 vs 45 |
| `decrypter` | `décrypter` | 45 | accented spelling 4,315 vs 45 |
| `lome` | `lomé` | 45 | accented spelling 2,320 vs 45 |
| `lagardere` | `lagardère` | 45 | accented spelling 1,486 vs 45 |
| `educatifs` | `éducatif` | 45 | accented spelling 2,927 vs 45 |
| `eprouvez` | `éprouver` | 45 | accented spelling 454 vs 45 |
| `frequentation` | `fréquentation` | 45 | accented spelling 7,998 vs 45 |
| `realisez` | `réaliser` | 45 | accented spelling 4,013 vs 45 |
| `coreen` | `coréen` | 45 | accented spelling 7,195 vs 45 |
| `relachement` | `relâchement` | 45 | accented spelling 2,446 vs 45 |
| `seduisant` | `séduisant` | 45 | accented spelling 5,498 vs 45 |
| `cohesion` | `cohésion` | 45 | accented spelling 11,042 vs 45 |
| `metropolitain` | `métropolitain` | 45 | accented spelling 10,810 vs 45 |
| `eclectique` | `éclectique` | 45 | accented spelling 2,486 vs 45 |
| `resultant` | `résulter` | 45 | accented spelling 5,239 vs 45 |
| `tater` | `tâter` | 45 | accented spelling 768 vs 45 |
| `croisieres` | `croisière` | 45 | accented spelling 2,372 vs 45 |
| `skai` | `skaï` | 45 | accented spelling 236 vs 45 |
| `epanouissement` | `épanouissement` | 45 | accented spelling 6,642 vs 45 |
| `securisation` | `sécurisation` | 45 | accented spelling 7,918 vs 45 |
| `betement` | `bêtement` | 45 | accented spelling 2,130 vs 45 |
| `destabiliser` | `déstabiliser` | 45 | accented spelling 2,952 vs 45 |
| `modalite` | `modalité` | 45 | accented spelling 22,170 vs 45 |
| `gater` | `gâter` | 45 | accented spelling 4,600 vs 45 |
| `recuperateur` | `récupérateur` | 45 | accented spelling 1,368 vs 45 |
| `legendaire` | `légendaire` | 45 | accented spelling 9,780 vs 45 |
| `funeraire` | `funéraire` | 45 | accented spelling 5,267 vs 45 |
| `independants` | `indépendant` | 45 | accented spelling 9,658 vs 45 |
| `labbe` | `labbé` | 45 | accented spelling 462 vs 45 |
| `batisseur` | `bâtisseur` | 45 | accented spelling 1,218 vs 45 |
| `entraina` | `entraîner` | 45 | accented spelling 274 vs 45 |
| `regine` | `régine` | 45 | accented spelling 1,350 vs 45 |
| `c-a-d` | `c'est-à-dire` | 45 | accented spelling 272 vs 45 |
| `repare` | `réparer` | 45 | accented spelling 2,621 vs 45 |
| `democrate` | `démocrate` | 45 | accented spelling 7,824 vs 45 |
| `averroes` | `averroès` | 45 | accented spelling 272 vs 45 |
| `simplifiee` | `simplifier` | 45 | accented spelling 3,249 vs 45 |
| `pre-requis` | `prérequis` | 45 | accented spelling 1,034 vs 45 |
| `feliciter` | `féliciter` | 45 | accented spelling 9,943 vs 45 |
| `debarasser` | `débarrasser` | 44 | accented spelling 932 vs 44 |
| `insere` | `insérer` | 44 | accented spelling 2,558 vs 44 |
| `draine` | `drainer` | 44 | accented spelling 453 vs 44 |
| `proces-verbal` | `procès-verbal` | 44 | accented spelling 5,505 vs 44 |
| `repondent` | `répondre` | 44 | accented spelling 7,438 vs 44 |
| `e-sante` | `e-santé` | 44 | accented spelling 1,008 vs 44 |
| `elles-memes` | `elles-mêmes` | 44 | accented spelling 6,606 vs 44 |
| `ecotaxe` | `écotaxe` | 44 | accented spelling 741 vs 44 |
| `fatalite` | `fatalité` | 44 | accented spelling 2,661 vs 44 |
| `irreversible` | `irréversible` | 44 | accented spelling 2,977 vs 44 |
| `emancipation` | `émancipation` | 44 | accented spelling 4,016 vs 44 |
| `benisse` | `bénir` | 44 | accented spelling 572 vs 44 |
| `pauvrete` | `pauvreté` | 44 | accented spelling 16,791 vs 44 |
| `eruptions` | `éruption` | 44 | accented spelling 948 vs 44 |
| `echalote` | `échalote` | 44 | accented spelling 4,792 vs 44 |
| `alcove` | `alcôve` | 44 | accented spelling 583 vs 44 |
| `valerian` | `valérian` | 44 | accented spelling 248 vs 44 |
| `infidelite` | `infidélité` | 44 | accented spelling 2,006 vs 44 |
| `independante` | `indépendant` | 44 | accented spelling 11,296 vs 44 |
| `devotion` | `dévotion` | 44 | accented spelling 2,512 vs 44 |
| `franche-comte` | `franche-comté` | 44 | accented spelling 3,688 vs 44 |
| `labege` | `labège` | 44 | accented spelling 340 vs 44 |
| `chainage` | `chaînage` | 44 | accented spelling 237 vs 44 |
| `reflete` | `refléter` | 44 | accented spelling 4,613 vs 44 |
| `reflechis` | `réfléchir` | 44 | accented spelling 1,400 vs 44 |
| `honnetes` | `honnête` | 44 | accented spelling 1,801 vs 44 |
| `lievin` | `liévin` | 44 | accented spelling 488 vs 44 |
| `juges` | `juger` | 44 | accented spelling 2,556 vs 44 |
| `derouler` | `dérouler` | 43 | accented spelling 5,929 vs 43 |
| `demenager` | `déménager` | 43 | accented spelling 9,533 vs 43 |
| `localite` | `localité` | 43 | accented spelling 8,624 vs 43 |
| `degueulasse` | `dégueulasse` | 43 | accented spelling 1,493 vs 43 |
| `poncage` | `ponçage` | 43 | accented spelling 2,069 vs 43 |
| `simultanement` | `simultanément` | 43 | accented spelling 11,707 vs 43 |
| `enterree` | `enterrer` | 43 | accented spelling 889 vs 43 |
| `depanner` | `dépanner` | 43 | accented spelling 3,180 vs 43 |
| `soupcon` | `soupçon` | 43 | accented spelling 5,116 vs 43 |
| `indesirable` | `indésirable` | 43 | accented spelling 9,375 vs 43 |
| `randonnees` | `randonnée` | 43 | accented spelling 6,289 vs 43 |
| `reunir` | `réunir` | 43 | accented spelling 36,543 vs 43 |
| `norvegien` | `norvégien` | 43 | accented spelling 4,787 vs 43 |
| `egide` | `égide` | 43 | accented spelling 3,938 vs 43 |
| `percage` | `perçage` | 43 | accented spelling 2,469 vs 43 |
| `biomedical` | `biomédical` | 43 | accented spelling 823 vs 43 |
| `indecent` | `indécent` | 43 | accented spelling 1,435 vs 43 |
| `demeures` | `demeurer` | 43 | accented spelling 262 vs 43 |
| `ecossais` | `écossais` | 43 | accented spelling 4,794 vs 43 |
| `promene` | `promener` | 43 | accented spelling 594 vs 43 |
| `gaziniere` | `gazinière` | 43 | accented spelling 396 vs 43 |
| `legale` | `légal` | 43 | accented spelling 8,752 vs 43 |
| `epouser` | `épouser` | 43 | accented spelling 7,911 vs 43 |
| `fougere` | `fougère` | 43 | accented spelling 1,697 vs 43 |
| `lachent` | `lâcher` | 43 | accented spelling 468 vs 43 |
| `desastre` | `désastre` | 43 | accented spelling 4,954 vs 43 |
| `electrodes` | `électrode` | 43 | accented spelling 788 vs 43 |
| `charniere` | `charnière` | 43 | accented spelling 4,539 vs 43 |
| `coherent` | `cohérent` | 43 | accented spelling 10,245 vs 43 |
| `fraternite` | `fraternité` | 43 | accented spelling 8,335 vs 43 |
| `specialisation` | `spécialisation` | 43 | accented spelling 6,085 vs 43 |
| `devoiles` | `dévoiler` | 43 | accented spelling 1,172 vs 43 |
| `magnetisme` | `magnétisme` | 42 | accented spelling 2,512 vs 42 |
| `regionales` | `régional` | 42 | accented spelling 9,436 vs 42 |
| `specifications` | `spécification` | 42 | accented spelling 5,434 vs 42 |
| `palir` | `pâlir` | 42 | accented spelling 951 vs 42 |
| `temoigner` | `témoigner` | 42 | accented spelling 20,002 vs 42 |
| `arretons` | `arrêter` | 42 | accented spelling 937 vs 42 |
| `adhesive` | `adhésif` | 42 | accented spelling 797 vs 42 |
| `saint-exupery` | `saint-exupéry` | 42 | accented spelling 838 vs 42 |
| `temoignages` | `témoignage` | 42 | accented spelling 11,357 vs 42 |
| `prevus` | `prévoir` | 42 | accented spelling 8,692 vs 42 |
| `bearn` | `béarn` | 42 | accented spelling 1,476 vs 42 |
| `prone` | `prôner` | 42 | accented spelling 1,976 vs 42 |
| `begonia` | `bégonia` | 42 | accented spelling 229 vs 42 |
| `desinscrire` | `désinscrire` | 42 | accented spelling 1,634 vs 42 |
| `opportunites` | `opportunité` | 42 | accented spelling 10,447 vs 42 |
| `sincerite` | `sincérité` | 42 | accented spelling 4,910 vs 42 |
| `detergent` | `détergent` | 42 | accented spelling 3,637 vs 42 |
| `quietude` | `quiétude` | 42 | accented spelling 3,874 vs 42 |
| `repondra` | `répondre` | 42 | accented spelling 2,719 vs 42 |
| `embete` | `embêter` | 42 | accented spelling 761 vs 42 |
| `ecoeurant` | `écœurant` | 42 | accented spelling 362 vs 42 |
| `meritent` | `mériter` | 42 | accented spelling 3,782 vs 42 |
| `laayoune` | `laâyoune` | 42 | accented spelling 258 vs 42 |
| `numerologie` | `numérologie` | 42 | accented spelling 1,325 vs 42 |
| `edredon` | `édredon` | 42 | accented spelling 303 vs 42 |
| `selectionnant` | `sélectionner` | 41 | accented spelling 1,905 vs 41 |
| `televiseur` | `téléviseur` | 41 | accented spelling 10,420 vs 41 |
| `acquereur` | `acquéreur` | 41 | accented spelling 7,647 vs 41 |
| `anterieure` | `antérieur` | 41 | accented spelling 3,058 vs 41 |
| `organisee` | `organiser` | 41 | accented spelling 16,562 vs 41 |
| `sept-iles` | `sept-îles` | 41 | accented spelling 684 vs 41 |
| `epave` | `épave` | 41 | accented spelling 3,236 vs 41 |
| `inevitable` | `inévitable` | 41 | accented spelling 6,928 vs 41 |
| `desinscription` | `désinscription` | 41 | accented spelling 995 vs 41 |
| `annoncant` | `annoncer` | 41 | accented spelling 2,767 vs 41 |
| `kilometrage` | `kilométrage` | 41 | accented spelling 2,506 vs 41 |
| `androide` | `androïde` | 41 | accented spelling 783 vs 41 |
| `polypropylene` | `polypropylène` | 41 | accented spelling 2,673 vs 41 |
| `selestat` | `sélestat` | 41 | accented spelling 712 vs 41 |
| `yemen` | `yémen` | 41 | accented spelling 4,507 vs 41 |
| `dente` | `denté` | 41 | accented spelling 400 vs 41 |
| `opere` | `opérer` | 41 | accented spelling 5,001 vs 41 |
| `reverend` | `révérend` | 41 | accented spelling 822 vs 41 |
| `comprehensible` | `compréhensible` | 41 | accented spelling 5,151 vs 41 |
| `celestin` | `célestin` | 41 | accented spelling 739 vs 41 |
| `differentiel` | `différentiel` | 41 | accented spelling 3,645 vs 41 |
| `reinitialiser` | `réinitialiser` | 41 | accented spelling 4,437 vs 41 |
| `rhumatoide` | `rhumatoïde` | 41 | accented spelling 1,049 vs 41 |
| `aumone` | `aumône` | 41 | accented spelling 1,075 vs 41 |
| `multimetre` | `multimètre` | 41 | accented spelling 623 vs 41 |
| `decorations` | `décoration` | 41 | accented spelling 4,356 vs 41 |
| `metronome` | `métronome` | 41 | accented spelling 658 vs 41 |
| `incontrolable` | `incontrôlable` | 40 | accented spelling 1,809 vs 40 |
| `erectile` | `érectile` | 40 | accented spelling 1,564 vs 40 |
| `epitaphe` | `épitaphe` | 40 | accented spelling 323 vs 40 |
| `deranger` | `déranger` | 40 | accented spelling 9,622 vs 40 |
| `competitive` | `compétitif` | 40 | accented spelling 1,106 vs 40 |
| `mediateur` | `médiateur` | 40 | accented spelling 7,786 vs 40 |
| `passionnement` | `passionnément` | 40 | accented spelling 1,326 vs 40 |
| `achevement` | `achèvement` | 40 | accented spelling 4,372 vs 40 |
| `assemblees` | `assemblée` | 40 | accented spelling 3,295 vs 40 |
| `recolter` | `récolter` | 40 | accented spelling 14,411 vs 40 |
| `defectueux` | `défectueux` | 40 | accented spelling 6,794 vs 40 |
| `decline` | `décliner` | 40 | accented spelling 6,370 vs 40 |
| `hawaien` | `hawaïen` | 40 | accented spelling 580 vs 40 |
| `anxiete` | `anxiété` | 40 | accented spelling 10,810 vs 40 |
| `melangeur` | `mélangeur` | 40 | accented spelling 3,096 vs 40 |
| `connaitrez` | `connaître` | 40 | accented spelling 358 vs 40 |
| `coit` | `coït` | 40 | accented spelling 258 vs 40 |
| `pitie` | `pitié` | 40 | accented spelling 7,432 vs 40 |
| `securiser` | `sécuriser` | 40 | accented spelling 16,840 vs 40 |
| `fetiche` | `fétiche` | 40 | accented spelling 3,427 vs 40 |
| `kasai` | `kasaï` | 40 | accented spelling 490 vs 40 |
| `trefle` | `trèfle` | 40 | accented spelling 2,074 vs 40 |
| `papandreou` | `papandréou` | 40 | accented spelling 244 vs 40 |
| `litteralement` | `littéralement` | 40 | accented spelling 11,616 vs 40 |
| `dechirer` | `déchirer` | 40 | accented spelling 6,483 vs 40 |
| `trinite` | `trinité` | 40 | accented spelling 2,885 vs 40 |
| `passione` | `passionné` | 40 | accented spelling 253 vs 40 |
| `centimetre` | `centimètre` | 40 | accented spelling 80,171 vs 40 |
| `collateral` | `collatéral` | 40 | accented spelling 1,312 vs 40 |
| `serignan` | `sérignan` | 40 | accented spelling 224 vs 40 |
| `geode` | `géode` | 40 | accented spelling 366 vs 40 |
| `psyche` | `psyché` | 40 | accented spelling 1,644 vs 40 |
| `billere` | `billère` | 40 | accented spelling 276 vs 40 |
| `resolutions` | `résolution` | 40 | accented spelling 3,886 vs 40 |
| `deratisation` | `dératisation` | 40 | accented spelling 1,752 vs 40 |
| `etablit` | `établir` | 39 | accented spelling 3,870 vs 39 |
| `timidite` | `timidité` | 39 | accented spelling 2,252 vs 39 |
| `inedite` | `inédit` | 39 | accented spelling 4,517 vs 39 |
| `creatrice` | `créateur` | 39 | accented spelling 4,639 vs 39 |
| `reunions` | `réunion` | 39 | accented spelling 11,718 vs 39 |
| `credible` | `crédible` | 39 | accented spelling 7,278 vs 39 |
| `deduction` | `déduction` | 39 | accented spelling 6,040 vs 39 |
| `etal` | `étal` | 39 | accented spelling 1,967 vs 39 |
| `frontieres` | `frontière` | 39 | accented spelling 12,564 vs 39 |
| `decisionnel` | `décisionnel` | 39 | accented spelling 2,229 vs 39 |
| `renomme` | `renommé` | 39 | accented spelling 4,832 vs 39 |
| `mecaniques` | `mécanique` | 39 | accented spelling 6,421 vs 39 |
| `trainer` | `traîner` | 39 | accented spelling 11,235 vs 39 |
| `feministe` | `féministe` | 39 | accented spelling 6,770 vs 39 |
| `logitheque` | `logithèque` | 39 | accented spelling 419 vs 39 |
| `melangez` | `mélanger` | 39 | accented spelling 9,813 vs 39 |
| `vice-president` | `vice-président` | 39 | accented spelling 17,739 vs 39 |
| `resveratrol` | `resvératrol` | 39 | accented spelling 320 vs 39 |
| `miserable` | `misérable` | 39 | accented spelling 2,937 vs 39 |
| `accreditation` | `accréditation` | 39 | accented spelling 3,134 vs 39 |
| `alesia` | `alésia` | 39 | accented spelling 588 vs 39 |
| `septieme` | `septième` | 39 | accented spelling 14,592 vs 39 |
| `trophee` | `trophée` | 39 | accented spelling 12,866 vs 39 |
| `methodologique` | `méthodologique` | 39 | accented spelling 2,903 vs 39 |
| `desinfection` | `désinfection` | 39 | accented spelling 4,268 vs 39 |
| `imbecile` | `imbécile` | 39 | accented spelling 3,186 vs 39 |
| `elea` | `eléa` | 39 | accented spelling 206 vs 39 |
| `partagee` | `partager` | 39 | accented spelling 5,372 vs 39 |
| `evocation` | `évocation` | 39 | accented spelling 3,537 vs 39 |
| `deconne` | `déconner` | 39 | accented spelling 695 vs 39 |
| `etudions` | `étudier` | 39 | accented spelling 722 vs 39 |
| `mepris` | `mépris` | 39 | accented spelling 7,984 vs 39 |
| `niece` | `nièce` | 39 | accented spelling 3,012 vs 39 |
| `arete` | `arête` | 39 | accented spelling 2,653 vs 39 |
| `accede` | `accéder` | 38 | accented spelling 2,791 vs 38 |
| `demarque` | `démarquer` | 38 | accented spelling 553 vs 38 |
| `inferieure` | `inférieur` | 38 | accented spelling 9,562 vs 38 |
| `creneau` | `créneau` | 38 | accented spelling 6,766 vs 38 |
| `decadence` | `décadence` | 38 | accented spelling 1,703 vs 38 |
| `apercois` | `apercevoir` | 38 | accented spelling 518 vs 38 |
| `preventive` | `préventif` | 38 | accented spelling 2,587 vs 38 |
| `reduits` | `réduire` | 38 | accented spelling 4,422 vs 38 |
| `chatiment` | `châtiment` | 38 | accented spelling 2,648 vs 38 |
| `congregation` | `congrégation` | 38 | accented spelling 2,730 vs 38 |
| `rejete` | `rejeter` | 38 | accented spelling 4,387 vs 38 |
| `barca` | `barça` | 38 | accented spelling 3,506 vs 38 |
| `creatives` | `créatif` | 38 | accented spelling 2,941 vs 38 |
| `deconner` | `déconner` | 38 | accented spelling 2,049 vs 38 |
| `obelix` | `obélix` | 38 | accented spelling 582 vs 38 |
| `deduit` | `déduire` | 38 | accented spelling 1,248 vs 38 |
| `fiabilite` | `fiabilité` | 38 | accented spelling 16,668 vs 38 |
| `prevoit` | `prévoir` | 38 | accented spelling 14,975 vs 38 |
| `appetissant` | `appétissant` | 38 | accented spelling 1,976 vs 38 |
| `avant-gout` | `avant-goût` | 38 | accented spelling 1,569 vs 38 |
| `odyssee` | `odyssée` | 38 | accented spelling 3,074 vs 38 |
| `bicetre` | `bicêtre` | 38 | accented spelling 338 vs 38 |
| `signaletique` | `signalétique` | 38 | accented spelling 3,479 vs 38 |
| `filieres` | `filière` | 38 | accented spelling 4,700 vs 38 |
| `pretendre` | `prétendre` | 38 | accented spelling 18,727 vs 38 |
| `funebre` | `funèbre` | 38 | accented spelling 1,730 vs 38 |
| `etymologie` | `étymologie` | 38 | accented spelling 1,751 vs 38 |
| `cinemas` | `cinéma` | 38 | accented spelling 1,784 vs 38 |
| `mobilieres` | `mobilier` | 38 | accented spelling 1,323 vs 38 |
| `compaore` | `compaoré` | 38 | accented spelling 554 vs 38 |
| `maghrebine` | `maghrébin` | 38 | accented spelling 558 vs 38 |
| `aeronef` | `aéronef` | 38 | accented spelling 2,175 vs 38 |
| `deployer` | `déployer` | 38 | accented spelling 18,994 vs 38 |
| `competitivite` | `compétitivité` | 38 | accented spelling 10,295 vs 38 |
| `iena` | `iéna` | 38 | accented spelling 390 vs 38 |
| `continuite` | `continuité` | 38 | accented spelling 15,489 vs 38 |
| `spiritualite` | `spiritualité` | 38 | accented spelling 6,535 vs 38 |
| `megaoctet` | `mégaoctet` | 38 | accented spelling 1,492 vs 38 |
| `decennale` | `décennal` | 38 | accented spelling 1,192 vs 38 |
| `determinent` | `déterminer` | 38 | accented spelling 1,529 vs 38 |
| `fleau` | `fléau` | 37 | accented spelling 4,727 vs 37 |
| `reconfort` | `réconfort` | 37 | accented spelling 3,680 vs 37 |
| `creent` | `créer` | 37 | accented spelling 5,167 vs 37 |
| `differencier` | `différencier` | 37 | accented spelling 8,933 vs 37 |
| `intensite` | `intensité` | 37 | accented spelling 21,872 vs 37 |
| `eux-meme` | `eux-mêmes` | 37 | accented spelling 807 vs 37 |
| `paracetamol` | `paracétamol` | 37 | accented spelling 1,099 vs 37 |
| `expedier` | `expédier` | 37 | accented spelling 13,422 vs 37 |
| `cevenne` | `cévenne` | 37 | accented spelling 1,101 vs 37 |
| `eventreur` | `éventreur` | 37 | accented spelling 188 vs 37 |
| `salome` | `salomé` | 37 | accented spelling 1,205 vs 37 |
| `medine` | `médine` | 37 | accented spelling 1,026 vs 37 |
| `assurement` | `assurément` | 37 | accented spelling 6,753 vs 37 |
| `degoter` | `dégoter` | 37 | accented spelling 1,012 vs 37 |
| `odeon` | `odéon` | 37 | accented spelling 760 vs 37 |
| `imprevu` | `imprévu` | 37 | accented spelling 4,357 vs 37 |
| `cranien` | `crânien` | 37 | accented spelling 1,243 vs 37 |
| `reouverture` | `réouverture` | 37 | accented spelling 4,771 vs 37 |
| `segur` | `ségur` | 37 | accented spelling 638 vs 37 |
| `apotre` | `apôtre` | 37 | accented spelling 3,847 vs 37 |
| `sekou` | `sékou` | 37 | accented spelling 388 vs 37 |
| `exiles` | `exiler` | 37 | accented spelling 833 vs 37 |
| `gerez` | `gérer` | 37 | accented spelling 2,680 vs 37 |
| `inactivite` | `inactivité` | 37 | accented spelling 1,776 vs 37 |
| `bebert` | `bébert` | 37 | accented spelling 292 vs 37 |
| `ouvriere` | `ouvrier` | 37 | accented spelling 2,216 vs 37 |
| `sechoir` | `séchoir` | 37 | accented spelling 1,723 vs 37 |
| `evasions` | `évasion` | 37 | accented spelling 216 vs 37 |
| `fecamp` | `fécamp` | 37 | accented spelling 668 vs 37 |
| `decalage` | `décalage` | 37 | accented spelling 8,581 vs 37 |
| `hetre` | `hêtre` | 37 | accented spelling 3,147 vs 37 |
| `vegetation` | `végétation` | 37 | accented spelling 8,215 vs 37 |
| `cancerologie` | `cancérologie` | 37 | accented spelling 1,394 vs 37 |
| `generosite` | `générosité` | 37 | accented spelling 9,050 vs 37 |
| `moliere` | `molière` | 37 | accented spelling 4,010 vs 37 |
| `etirer` | `étirer` | 37 | accented spelling 2,937 vs 37 |
| `helice` | `hélice` | 37 | accented spelling 2,712 vs 37 |
| `elargissement` | `élargissement` | 37 | accented spelling 4,401 vs 37 |
| `diocese` | `diocèse` | 37 | accented spelling 6,093 vs 37 |
| `exoneration` | `exonération` | 37 | accented spelling 6,565 vs 37 |
| `prevert` | `prévert` | 37 | accented spelling 1,256 vs 37 |
| `leonie` | `léonie` | 37 | accented spelling 562 vs 37 |
| `formalites` | `formalité` | 37 | accented spelling 4,764 vs 37 |
| `resilient` | `résilient` | 37 | accented spelling 962 vs 37 |
| `decrite` | `décrire` | 36 | accented spelling 2,746 vs 36 |
| `decroche` | `décrocher` | 36 | accented spelling 3,693 vs 36 |
| `correlation` | `corrélation` | 36 | accented spelling 3,735 vs 36 |
| `decouvrirez` | `découvrir` | 36 | accented spelling 5,069 vs 36 |
| `apprecient` | `apprécier` | 36 | accented spelling 3,004 vs 36 |
| `paturage` | `pâturage` | 36 | accented spelling 2,289 vs 36 |
| `rhinoceros` | `rhinocéros` | 36 | accented spelling 1,442 vs 36 |
| `archeologique` | `archéologique` | 36 | accented spelling 6,992 vs 36 |
| `enormes` | `énorme` | 36 | accented spelling 5,438 vs 36 |
| `densite` | `densité` | 36 | accented spelling 16,153 vs 36 |
| `celibat` | `célibat` | 36 | accented spelling 1,284 vs 36 |
| `previent` | `prévenir` | 36 | accented spelling 3,100 vs 36 |
| `integralement` | `intégralement` | 36 | accented spelling 8,531 vs 36 |
| `seme` | `semer` | 36 | accented spelling 2,502 vs 36 |
| `ebullition` | `ébullition` | 36 | accented spelling 10,814 vs 36 |
| `retif` | `rétif` | 36 | accented spelling 369 vs 36 |
| `renaux` | `rénal` | 36 | accented spelling 427 vs 36 |
| `preparez` | `préparer` | 36 | accented spelling 5,249 vs 36 |
| `vitalite` | `vitalité` | 36 | accented spelling 7,908 vs 36 |
| `la-haut` | `là-haut` | 36 | accented spelling 2,638 vs 36 |
| `mediter` | `méditer` | 36 | accented spelling 5,156 vs 36 |
| `considerablement` | `considérablement` | 36 | accented spelling 17,014 vs 36 |
| `ethylotest` | `éthylotest` | 36 | accented spelling 459 vs 36 |
| `divorcee` | `divorcé` | 36 | accented spelling 555 vs 36 |
| `jeuner` | `jeûner` | 36 | accented spelling 1,314 vs 36 |
| `soignee` | `soigner` | 36 | accented spelling 2,825 vs 36 |
| `deesse` | `déesse` | 36 | accented spelling 6,137 vs 36 |
| `federale` | `fédéral` | 36 | accented spelling 8,040 vs 36 |
| `ethologie` | `éthologie` | 36 | accented spelling 458 vs 36 |
| `desolation` | `désolation` | 36 | accented spelling 1,221 vs 36 |
| `archetype` | `archétype` | 36 | accented spelling 1,581 vs 36 |
| `nerac` | `nérac` | 36 | accented spelling 282 vs 36 |
| `inouie` | `inouï` | 36 | accented spelling 685 vs 36 |
| `pondichery` | `pondichéry` | 36 | accented spelling 494 vs 36 |
| `manometre` | `manomètre` | 36 | accented spelling 721 vs 36 |
| `commenca` | `commencer` | 36 | accented spelling 2,487 vs 36 |
| `slovenie` | `slovénie` | 36 | accented spelling 2,414 vs 36 |
| `laureat` | `lauréat` | 36 | accented spelling 10,766 vs 36 |
| `inegalite` | `inégalité` | 36 | accented spelling 8,880 vs 36 |
| `tolerie` | `tôlerie` | 36 | accented spelling 382 vs 36 |
| `invalidite` | `invalidité` | 36 | accented spelling 5,584 vs 36 |
| `communautes` | `communauté` | 36 | accented spelling 13,422 vs 36 |
| `anesthesiste` | `anesthésiste` | 36 | accented spelling 1,131 vs 36 |
| `reacteur` | `réacteur` | 36 | accented spelling 5,501 vs 36 |
| `residu` | `résidu` | 36 | accented spelling 4,329 vs 36 |
| `prerequis` | `prérequis` | 36 | accented spelling 3,582 vs 36 |
| `grand-duche` | `grand-duché` | 36 | accented spelling 1,232 vs 36 |
| `concoit` | `concevoir` | 35 | accented spelling 3,046 vs 35 |
| `matheo` | `mathéo` | 35 | accented spelling 244 vs 35 |
| `reflechissez` | `réfléchir` | 35 | accented spelling 1,062 vs 35 |
| `temoins` | `témoin` | 35 | accented spelling 9,037 vs 35 |
| `cosmetiques` | `cosmétique` | 35 | accented spelling 7,411 vs 35 |
| `genome` | `génome` | 35 | accented spelling 2,174 vs 35 |
| `eclaircissement` | `éclaircissement` | 35 | accented spelling 1,554 vs 35 |
| `echouer` | `échouer` | 35 | accented spelling 9,279 vs 35 |
| `interference` | `interférence` | 35 | accented spelling 2,599 vs 35 |
| `hebreu` | `hébreu` | 35 | accented spelling 4,381 vs 35 |
| `equin` | `équin` | 35 | accented spelling 594 vs 35 |
| `echoppe` | `échoppe` | 35 | accented spelling 1,008 vs 35 |
| `seances` | `séance` | 35 | accented spelling 17,795 vs 35 |
| `comites` | `comité` | 35 | accented spelling 4,893 vs 35 |
| `ecrivant` | `écrire` | 35 | accented spelling 2,242 vs 35 |
| `murit` | `mûrir` | 35 | accented spelling 201 vs 35 |
| `benefique` | `bénéfique` | 35 | accented spelling 12,571 vs 35 |
| `canope` | `canopé` | 35 | accented spelling 570 vs 35 |
| `egaliseur` | `égaliseur` | 35 | accented spelling 654 vs 35 |
| `aeration` | `aération` | 35 | accented spelling 4,780 vs 35 |
| `telemark` | `télémark` | 35 | accented spelling 210 vs 35 |
| `berard` | `bérard` | 35 | accented spelling 490 vs 35 |
| `decode` | `décoder` | 35 | accented spelling 253 vs 35 |
| `developpez` | `développer` | 35 | accented spelling 1,901 vs 35 |
| `diete` | `diète` | 35 | accented spelling 2,069 vs 35 |
| `remunere` | `rémunérer` | 35 | accented spelling 2,014 vs 35 |
| `geniale` | `génial` | 35 | accented spelling 2,688 vs 35 |
| `probabilite` | `probabilité` | 35 | accented spelling 7,974 vs 35 |
| `archimede` | `archimède` | 35 | accented spelling 507 vs 35 |
| `cleon` | `cléon` | 35 | accented spelling 229 vs 35 |
| `bles` | `blé` | 35 | accented spelling 495 vs 35 |
| `accordeon` | `accordéon` | 35 | accented spelling 2,967 vs 35 |
| `inherent` | `inhérent` | 35 | accented spelling 3,460 vs 35 |
| `temperament` | `tempérament` | 35 | accented spelling 4,024 vs 35 |
| `temperance` | `tempérance` | 35 | accented spelling 411 vs 35 |
| `solfege` | `solfège` | 35 | accented spelling 2,059 vs 35 |
| `decoller` | `décoller` | 35 | accented spelling 7,821 vs 35 |
| `defunt` | `défunt` | 35 | accented spelling 7,626 vs 35 |
| `crepi` | `crépi` | 35 | accented spelling 795 vs 35 |
| `regale` | `régaler` | 35 | accented spelling 843 vs 35 |
| `lievre` | `lièvre` | 35 | accented spelling 2,160 vs 35 |
| `representative` | `représentatif` | 35 | accented spelling 1,470 vs 35 |
| `raphaelle` | `raphaëlle` | 35 | accented spelling 600 vs 35 |
| `aeroplan` | `aéroplan` | 35 | accented spelling 310 vs 35 |
| `poles` | `pôle` | 35 | accented spelling 3,857 vs 35 |
| `defenderesse` | `défendeur` | 35 | accented spelling 238 vs 35 |
| `plantagenet` | `plantagenêt` | 34 | accented spelling 225 vs 34 |
| `repondit` | `répondre` | 34 | accented spelling 4,164 vs 34 |
| `noves` | `novès` | 34 | accented spelling 180 vs 34 |
| `revisions` | `révision` | 34 | accented spelling 2,075 vs 34 |
| `seduit` | `séduire` | 34 | accented spelling 5,547 vs 34 |
| `nouvelle-ecosse` | `nouvelle-écosse` | 34 | accented spelling 1,328 vs 34 |
| `artere` | `artère` | 34 | accented spelling 4,103 vs 34 |
| `societal` | `sociétal` | 34 | accented spelling 4,681 vs 34 |
| `adequate` | `adéquat` | 34 | accented spelling 3,379 vs 34 |
| `bouchee` | `bouchée` | 34 | accented spelling 4,959 vs 34 |
| `berenice` | `bérénice` | 34 | accented spelling 588 vs 34 |
| `commodite` | `commodité` | 34 | accented spelling 6,395 vs 34 |
| `demarreur` | `démarreur` | 34 | accented spelling 1,187 vs 34 |
| `kais` | `kaïs` | 34 | accented spelling 188 vs 34 |
| `monte#Fem` | `monter` | 34 | accented spelling 8,289 vs 34 |
| `angele` | `angèle` | 34 | accented spelling 1,052 vs 34 |
| `recital` | `récital` | 34 | accented spelling 1,510 vs 34 |
| `debloque` | `débloquer` | 34 | accented spelling 1,306 vs 34 |
| `echeance` | `échéance` | 34 | accented spelling 12,705 vs 34 |
| `regeneration` | `régénération` | 34 | accented spelling 4,094 vs 34 |
| `gruyere` | `gruyère` | 34 | accented spelling 2,771 vs 34 |
| `homeopathie` | `homéopathie` | 34 | accented spelling 3,211 vs 34 |
| `annulee` | `annuler` | 34 | accented spelling 2,598 vs 34 |
| `aleas` | `aléa` | 34 | accented spelling 2,352 vs 34 |
| `debarquement` | `débarquement` | 34 | accented spelling 3,885 vs 34 |
| `magnetiseur` | `magnétiseur` | 34 | accented spelling 809 vs 34 |
| `polystyrene` | `polystyrène` | 34 | accented spelling 2,110 vs 34 |
| `presentement` | `présentement` | 34 | accented spelling 4,383 vs 34 |
| `al-khelaifi` | `al-khelaïfi` | 34 | accented spelling 338 vs 34 |
| `seropositif` | `séropositif` | 34 | accented spelling 821 vs 34 |
| `sevigne` | `sévigné` | 34 | accented spelling 750 vs 34 |
| `replonge` | `replonger` | 34 | accented spelling 184 vs 34 |
| `echafaudage` | `échafaudage` | 34 | accented spelling 1,832 vs 34 |
| `kaleidoscope` | `kaléidoscope` | 34 | accented spelling 474 vs 34 |
| `eloquence` | `éloquence` | 34 | accented spelling 1,154 vs 34 |
| `deluge` | `déluge` | 34 | accented spelling 2,483 vs 34 |
| `appreciable` | `appréciable` | 34 | accented spelling 5,761 vs 34 |
| `beji` | `béji` | 34 | accented spelling 372 vs 34 |
| `reciproque` | `réciproque` | 34 | accented spelling 3,889 vs 34 |
| `particularite` | `particularité` | 34 | accented spelling 16,268 vs 34 |
| `reduisent` | `réduire` | 34 | accented spelling 1,859 vs 34 |
| `hericourt` | `héricourt` | 34 | accented spelling 204 vs 34 |
| `cooperatives` | `coopérative` | 34 | accented spelling 2,377 vs 34 |
| `echantillonnage` | `échantillonnage` | 34 | accented spelling 2,357 vs 34 |
| `hebron` | `hébron` | 33 | accented spelling 754 vs 33 |
| `appelees` | `appeler` | 33 | accented spelling 3,321 vs 33 |
| `conquerir` | `conquérir` | 33 | accented spelling 10,641 vs 33 |
| `tremie` | `trémie` | 33 | accented spelling 1,210 vs 33 |
| `remond` | `rémond` | 33 | accented spelling 170 vs 33 |
| `portiere` | `portière` | 33 | accented spelling 1,707 vs 33 |
| `gnassingbe` | `gnassingbé` | 33 | accented spelling 296 vs 33 |
| `frequemment` | `fréquemment` | 33 | accented spelling 17,056 vs 33 |
| `peguy` | `péguy` | 33 | accented spelling 512 vs 33 |
| `debardeur` | `débardeur` | 33 | accented spelling 2,906 vs 33 |
| `creance` | `créance` | 33 | accented spelling 5,601 vs 33 |
| `pedicure` | `pédicure` | 33 | accented spelling 985 vs 33 |
| `raleur` | `râleur` | 33 | accented spelling 437 vs 33 |
| `sensibilite` | `sensibilité` | 33 | accented spelling 18,743 vs 33 |
| `declencher` | `déclencher` | 33 | accented spelling 16,320 vs 33 |
| `presentez` | `présenter` | 33 | accented spelling 2,294 vs 33 |
| `doree` | `doré` | 33 | accented spelling 3,939 vs 33 |
| `adequation` | `adéquation` | 33 | accented spelling 7,323 vs 33 |
| `meriter` | `mériter` | 33 | accented spelling 25,698 vs 33 |
| `recurrent` | `récurrent` | 33 | accented spelling 6,751 vs 33 |
| `chatenay-malabry` | `châtenay-malabry` | 33 | accented spelling 194 vs 33 |
| `decorateur` | `décorateur` | 33 | accented spelling 2,726 vs 33 |
| `epauler` | `épauler` | 33 | accented spelling 2,500 vs 33 |
| `estee` | `estée` | 33 | accented spelling 356 vs 33 |
| `etonnants` | `étonnant` | 33 | accented spelling 1,261 vs 33 |
| `erudit` | `érudit` | 33 | accented spelling 2,003 vs 33 |
| `delicatement` | `délicatement` | 33 | accented spelling 14,184 vs 33 |
| `setif` | `sétif` | 33 | accented spelling 772 vs 33 |
| `rodeur` | `rôdeur` | 33 | accented spelling 381 vs 33 |
| `retablir` | `rétablir` | 33 | accented spelling 11,973 vs 33 |
| `redemarrage` | `redémarrage` | 33 | accented spelling 3,232 vs 33 |
| `heraklion` | `héraklion` | 33 | accented spelling 336 vs 33 |
| `chale` | `châle` | 33 | accented spelling 1,820 vs 33 |
| `prevues` | `prévoir` | 33 | accented spelling 14,542 vs 33 |
| `venitien` | `vénitien` | 33 | accented spelling 1,800 vs 33 |
| `defendu` | `défendre` | 33 | accented spelling 2,997 vs 33 |
| `handicapes` | `handicapé` | 33 | accented spelling 4,573 vs 33 |
| `copie-colle` | `copié-collé` | 33 | accented spelling 394 vs 33 |
| `decade` | `décade` | 33 | accented spelling 412 vs 33 |
| `home-cinema` | `home-cinéma` | 33 | accented spelling 784 vs 33 |
| `piedestal` | `piédestal` | 33 | accented spelling 943 vs 33 |
| `eternellement` | `éternellement` | 33 | accented spelling 2,868 vs 33 |
| `leducation` | `éducation` | 33 | accented spelling 268 vs 33 |
| `dorothee` | `dorothée` | 33 | accented spelling 1,266 vs 33 |
| `lenine` | `lénine` | 33 | accented spelling 1,814 vs 33 |
| `intolerance` | `intolérance` | 33 | accented spelling 4,635 vs 33 |
| `asymetrique` | `asymétrique` | 33 | accented spelling 3,602 vs 33 |
| `delicatesse` | `délicatesse` | 33 | accented spelling 4,923 vs 33 |
| `guerisseur` | `guérisseur` | 33 | accented spelling 1,730 vs 33 |
| `humanoide` | `humanoïde` | 33 | accented spelling 879 vs 33 |
| `cinematique` | `cinématique` | 33 | accented spelling 1,738 vs 33 |
| `drogues` | `drogué` | 33 | accented spelling 271 vs 33 |
| `karzai` | `karzaï` | 33 | accented spelling 328 vs 33 |
| `epanouie` | `épanouir` | 33 | accented spelling 1,001 vs 33 |
| `leglise` | `église` | 33 | accented spelling 202 vs 33 |
| `temeraire` | `téméraire` | 33 | accented spelling 1,597 vs 33 |
| `americaines` | `américain` | 32 | accented spelling 8,638 vs 32 |
| `managerial` | `managérial` | 32 | accented spelling 2,107 vs 32 |
| `graphene` | `graphène` | 32 | accented spelling 388 vs 32 |
| `guerini` | `guérini` | 32 | accented spelling 288 vs 32 |
| `reunit` | `réunir` | 32 | accented spelling 5,634 vs 32 |
| `commemoration` | `commémoration` | 32 | accented spelling 4,428 vs 32 |
| `precieuses` | `précieux` | 32 | accented spelling 3,034 vs 32 |
| `sidibe` | `sidibé` | 32 | accented spelling 566 vs 32 |
| `frequenter` | `fréquenter` | 32 | accented spelling 9,807 vs 32 |
| `ulterieurement` | `ultérieurement` | 32 | accented spelling 6,940 vs 32 |
| `adherents` | `adhérent` | 32 | accented spelling 9,092 vs 32 |
| `pediatre` | `pédiatre` | 32 | accented spelling 2,448 vs 32 |
| `cigeo` | `cigéo` | 32 | accented spelling 216 vs 32 |
| `educateurs` | `éducateur` | 32 | accented spelling 2,136 vs 32 |
| `depassent` | `dépasser` | 32 | accented spelling 2,893 vs 32 |
| `zaire` | `zaïre` | 32 | accented spelling 564 vs 32 |
| `parlees` | `parler` | 32 | accented spelling 500 vs 32 |
| `brievement` | `brièvement` | 32 | accented spelling 6,049 vs 32 |
| `rincage` | `rinçage` | 32 | accented spelling 3,450 vs 32 |
| `retablissement` | `rétablissement` | 32 | accented spelling 6,443 vs 32 |
| `nouvelle-zelande` | `nouvelle-zélande` | 32 | accented spelling 5,500 vs 32 |
| `erosion` | `érosion` | 32 | accented spelling 3,754 vs 32 |
| `fit` | `faire` | 32 | accented spelling 232 vs 32 |
| `curacao` | `curaçao` | 32 | accented spelling 522 vs 32 |
| `instantanement` | `instantanément` | 32 | accented spelling 9,360 vs 32 |
| `equatorial` | `équatorial` | 32 | accented spelling 579 vs 32 |
| `djembe` | `djembé` | 32 | accented spelling 292 vs 32 |
| `deposez` | `déposer` | 32 | accented spelling 5,213 vs 32 |
| `guepe` | `guêpe` | 32 | accented spelling 2,156 vs 32 |
| `creant` | `créer` | 32 | accented spelling 7,871 vs 32 |
| `reconquerir` | `reconquérir` | 32 | accented spelling 2,135 vs 32 |
| `amorcage` | `amorçage` | 32 | accented spelling 1,408 vs 32 |
| `chenove` | `chenôve` | 32 | accented spelling 358 vs 32 |
| `damocles` | `damoclès` | 32 | accented spelling 436 vs 32 |
| `bethel` | `béthel` | 32 | accented spelling 180 vs 32 |
| `caliner` | `câliner` | 32 | accented spelling 699 vs 32 |
| `defrisage` | `défrisage` | 32 | accented spelling 360 vs 32 |
| `calecon` | `caleçon` | 32 | accented spelling 1,340 vs 32 |
| `adhemar` | `adhémar` | 32 | accented spelling 189 vs 32 |
| `decoupage` | `découpage` | 32 | accented spelling 4,828 vs 32 |
| `linoleum` | `linoléum` | 32 | accented spelling 280 vs 32 |
| `hypermarche` | `hypermarché` | 32 | accented spelling 1,408 vs 32 |
| `repondeur` | `répondeur` | 32 | accented spelling 1,789 vs 32 |
| `madere` | `madère` | 32 | accented spelling 1,419 vs 32 |
| `bundchen` | `bündchen` | 32 | accented spelling 190 vs 32 |
| `geometrique` | `géométrique` | 32 | accented spelling 5,105 vs 32 |
| `reverie` | `rêverie` | 32 | accented spelling 1,735 vs 32 |
| `macher` | `mâcher` | 32 | accented spelling 3,987 vs 32 |
| `interessait` | `intéresser` | 32 | accented spelling 816 vs 32 |
| `specifiquement` | `spécifiquement` | 32 | accented spelling 12,519 vs 32 |
| `reagit` | `réagir` | 32 | accented spelling 2,928 vs 32 |
| `obeissance` | `obéissance` | 32 | accented spelling 2,641 vs 32 |
| `debre` | `debré` | 32 | accented spelling 918 vs 32 |
| `elargi` | `élargir` | 32 | accented spelling 1,707 vs 32 |
| `rotie` | `rôtie` | 32 | accented spelling 896 vs 32 |
| `epris` | `épris` | 32 | accented spelling 1,474 vs 32 |
| `indiquee` | `indiquer` | 32 | accented spelling 6,111 vs 32 |
| `meribel` | `méribel` | 32 | accented spelling 532 vs 32 |
| `medicinal` | `médicinal` | 32 | accented spelling 3,159 vs 32 |
| `attiree` | `attirer` | 32 | accented spelling 1,292 vs 32 |
| `etendoir` | `étendoir` | 31 | accented spelling 195 vs 31 |
| `anterieurement` | `antérieurement` | 31 | accented spelling 2,036 vs 31 |
| `notoriete` | `notoriété` | 31 | accented spelling 11,345 vs 31 |
| `associees` | `associer` | 31 | accented spelling 6,308 vs 31 |
| `desimlockage` | `désimlockage` | 31 | accented spelling 315 vs 31 |
| `lelievre` | `lelièvre` | 31 | accented spelling 350 vs 31 |
| `desinstaller` | `désinstaller` | 31 | accented spelling 3,353 vs 31 |
| `appreciee` | `apprécier` | 31 | accented spelling 4,110 vs 31 |
| `feret` | `féret` | 31 | accented spelling 164 vs 31 |
| `laurene` | `laurène` | 31 | accented spelling 178 vs 31 |
| `planetaire` | `planétaire` | 31 | accented spelling 6,118 vs 31 |
| `abreviation` | `abréviation` | 31 | accented spelling 2,547 vs 31 |
| `pareo` | `paréo` | 31 | accented spelling 349 vs 31 |
| `infirmieres` | `infirmier` | 31 | accented spelling 2,789 vs 31 |
| `peage` | `péage` | 31 | accented spelling 2,712 vs 31 |
| `la-dedans` | `là-dedans` | 31 | accented spelling 2,608 vs 31 |
| `thyroide` | `thyroïde` | 31 | accented spelling 2,374 vs 31 |
| `dorenavant` | `dorénavant` | 31 | accented spelling 8,136 vs 31 |
| `trophees` | `trophée` | 31 | accented spelling 2,836 vs 31 |
| `previsions` | `prévision` | 31 | accented spelling 7,780 vs 31 |
| `mecenat` | `mécénat` | 31 | accented spelling 2,766 vs 31 |
| `rivalite` | `rivalité` | 31 | accented spelling 3,122 vs 31 |
| `glacon` | `glaçon` | 31 | accented spelling 2,611 vs 31 |
| `departements` | `département` | 31 | accented spelling 10,359 vs 31 |
| `grand-mere` | `grand-mère` | 31 | accented spelling 13,364 vs 31 |
| `thies` | `thiès` | 31 | accented spelling 836 vs 31 |
| `diakite` | `diakité` | 31 | accented spelling 238 vs 31 |
| `hamecon` | `hameçon` | 31 | accented spelling 1,269 vs 31 |
| `letourneau` | `létourneau` | 31 | accented spelling 188 vs 31 |
| `anemone` | `anémone` | 31 | accented spelling 547 vs 31 |
| `paramedical` | `paramédical` | 31 | accented spelling 1,787 vs 31 |
| `emerveillement` | `émerveillement` | 31 | accented spelling 2,459 vs 31 |
| `rachete` | `racheter` | 31 | accented spelling 3,164 vs 31 |
| `appelee` | `appeler` | 31 | accented spelling 12,562 vs 31 |
| `possibilites` | `possibilité` | 31 | accented spelling 21,001 vs 31 |
| `electeurs` | `électeur` | 31 | accented spelling 7,605 vs 31 |
| `reanimation` | `réanimation` | 31 | accented spelling 2,949 vs 31 |
| `mot-cle` | `mot-clé` | 31 | accented spelling 8,897 vs 31 |
| `decroissant` | `décroissant` | 31 | accented spelling 1,375 vs 31 |
| `souler` | `soûler` | 31 | accented spelling 178 vs 31 |
| `spermatozoide` | `spermatozoïde` | 31 | accented spelling 955 vs 31 |
| `lesions` | `lésion` | 31 | accented spelling 3,269 vs 31 |
| `classees` | `classer` | 31 | accented spelling 3,517 vs 31 |
| `edifier` | `édifier` | 31 | accented spelling 2,992 vs 31 |
| `emane` | `émaner` | 31 | accented spelling 1,219 vs 31 |
| `deduire` | `déduire` | 31 | accented spelling 8,166 vs 31 |
| `desimlocker` | `désimlocker` | 31 | accented spelling 218 vs 31 |
| `herouville` | `hérouville` | 31 | accented spelling 220 vs 31 |
| `pedibus` | `pédibus` | 31 | accented spelling 162 vs 31 |
| `rinpoche` | `rinpoché` | 31 | accented spelling 354 vs 31 |
| `evaporateur` | `évaporateur` | 31 | accented spelling 353 vs 31 |
| `enqueteur` | `enquêteur` | 31 | accented spelling 5,753 vs 31 |
| `chataigneraie` | `châtaigneraie` | 31 | accented spelling 314 vs 31 |
| `parlee` | `parler` | 31 | accented spelling 898 vs 31 |
| `medea` | `médéa` | 31 | accented spelling 158 vs 31 |
| `reflexes` | `réflexe` | 31 | accented spelling 2,377 vs 31 |
| `agreer` | `agréer` | 30 | accented spelling 13,516 vs 30 |
| `emulsionner` | `émulsionner` | 30 | accented spelling 511 vs 30 |
| `budgetaires` | `budgétaire` | 30 | accented spelling 3,809 vs 30 |
| `epingler` | `épingler` | 30 | accented spelling 2,170 vs 30 |
| `liberez` | `libérer` | 30 | accented spelling 887 vs 30 |
| `antecedent` | `antécédent` | 30 | accented spelling 3,328 vs 30 |
| `beta-test` | `bêta-test` | 30 | accented spelling 234 vs 30 |
| `coupes` | `couper` | 30 | accented spelling 3,033 vs 30 |
| `penale` | `pénal` | 30 | accented spelling 5,710 vs 30 |
| `ecartement` | `écartement` | 30 | accented spelling 1,007 vs 30 |
| `ecartez` | `écarter` | 30 | accented spelling 169 vs 30 |
| `mediatheque` | `médiathèque` | 30 | accented spelling 8,469 vs 30 |
| `rotir` | `rôtir` | 30 | accented spelling 1,844 vs 30 |
| `ceret` | `céret` | 30 | accented spelling 282 vs 30 |
| `habilete` | `habileté` | 30 | accented spelling 4,030 vs 30 |
| `paupiere` | `paupière` | 30 | accented spelling 5,833 vs 30 |
| `leonore` | `léonore` | 30 | accented spelling 152 vs 30 |
| `crecy` | `crécy` | 30 | accented spelling 300 vs 30 |
| `legislatifs` | `législatif` | 30 | accented spelling 866 vs 30 |
| `sebum` | `sébum` | 30 | accented spelling 2,674 vs 30 |
| `osteo` | `ostéo` | 30 | accented spelling 310 vs 30 |
| `litiere` | `litière` | 30 | accented spelling 3,055 vs 30 |
| `crees` | `créer` | 30 | accented spelling 8,175 vs 30 |
| `liberalite` | `libéralité` | 30 | accented spelling 421 vs 30 |
| `jesuite` | `jésuite` | 30 | accented spelling 2,171 vs 30 |
| `specifier` | `spécifier` | 30 | accented spelling 10,147 vs 30 |
| `levrier` | `lévrier` | 30 | accented spelling 454 vs 30 |
| `poupees` | `poupée` | 30 | accented spelling 3,111 vs 30 |
| `elevez` | `élever` | 30 | accented spelling 217 vs 30 |
| `defiler` | `défiler` | 30 | accented spelling 8,707 vs 30 |
| `recession` | `récession` | 30 | accented spelling 4,769 vs 30 |
| `operateurs` | `opérateur` | 30 | accented spelling 12,299 vs 30 |
| `appart'hotel` | `apparthôtel` | 30 | accented spelling 232 vs 30 |
| `debrouille` | `débrouiller` | 30 | accented spelling 269 vs 30 |
| `doue` | `doué` | 30 | accented spelling 6,783 vs 30 |
| `etudient` | `étudier` | 30 | accented spelling 1,062 vs 30 |
| `decaler` | `décaler` | 30 | accented spelling 6,882 vs 30 |
| `osteopathe` | `ostéopathe` | 30 | accented spelling 3,239 vs 30 |
| `emblematique` | `emblématique` | 30 | accented spelling 13,243 vs 30 |
| `sortilege` | `sortilège` | 30 | accented spelling 1,197 vs 30 |
| `blogosphere` | `blogosphère` | 30 | accented spelling 3,002 vs 30 |
| `hesites` | `hésiter` | 30 | accented spelling 525 vs 30 |
| `depassement` | `dépassement` | 30 | accented spelling 6,541 vs 30 |
| `senateur` | `sénateur` | 30 | accented spelling 11,494 vs 30 |
| `cinematographique` | `cinématographique` | 30 | accented spelling 8,487 vs 30 |
| `israelite` | `israélite` | 30 | accented spelling 1,031 vs 30 |
| `gerance` | `gérance` | 30 | accented spelling 1,389 vs 30 |
| `deconseille` | `déconseiller` | 30 | accented spelling 3,084 vs 30 |
| `habillee` | `habiller` | 30 | accented spelling 1,404 vs 30 |
| `frene` | `frêne` | 30 | accented spelling 1,524 vs 30 |
| `lodeve` | `lodève` | 30 | accented spelling 370 vs 30 |
| `agreablement` | `agréablement` | 30 | accented spelling 5,799 vs 30 |
| `viry-chatillon` | `viry-châtillon` | 30 | accented spelling 314 vs 30 |
| `archeveque` | `archevêque` | 30 | accented spelling 3,677 vs 30 |
| `circonference` | `circonférence` | 30 | accented spelling 1,502 vs 30 |
| `huitieme` | `huitième` | 30 | accented spelling 11,202 vs 30 |
| `validee` | `valider` | 30 | accented spelling 2,794 vs 30 |
| `geoscience` | `géoscience` | 29 | accented spelling 159 vs 29 |
| `guell` | `güell` | 29 | accented spelling 224 vs 29 |
| `planetarium` | `planétarium` | 29 | accented spelling 647 vs 29 |
| `renegociation` | `renégociation` | 29 | accented spelling 1,014 vs 29 |
| `lancome` | `lancôme` | 29 | accented spelling 780 vs 29 |
| `cereales` | `céréale` | 29 | accented spelling 7,159 vs 29 |
| `specifie` | `spécifier` | 29 | accented spelling 2,594 vs 29 |
| `allegue` | `alléguer` | 29 | accented spelling 325 vs 29 |
| `flexibilite` | `flexibilité` | 29 | accented spelling 11,509 vs 29 |
| `electromecanicien` | `électromécanicien` | 29 | accented spelling 192 vs 29 |
| `bechir` | `béchir` | 29 | accented spelling 244 vs 29 |
| `nefaste` | `néfaste` | 29 | accented spelling 5,156 vs 29 |
| `lequipement` | `équipement` | 29 | accented spelling 152 vs 29 |
| `abimer` | `abîmer` | 29 | accented spelling 6,895 vs 29 |
| `wurth` | `würth` | 29 | accented spelling 208 vs 29 |
| `debrouiller` | `débrouiller` | 29 | accented spelling 592 vs 29 |
| `rotisserie` | `rôtisserie` | 29 | accented spelling 318 vs 29 |
| `fenerbahce` | `fenerbahçe` | 29 | accented spelling 266 vs 29 |
| `theologien` | `théologien` | 29 | accented spelling 1,637 vs 29 |
| `theodora` | `théodora` | 29 | accented spelling 148 vs 29 |
| `balneaire` | `balnéaire` | 29 | accented spelling 5,725 vs 29 |
| `commencons` | `commencer` | 29 | accented spelling 3,354 vs 29 |
| `deme` | `dème` | 29 | accented spelling 296 vs 29 |
| `metallerie` | `métallerie` | 29 | accented spelling 631 vs 29 |
| `bronte` | `brontë` | 29 | accented spelling 242 vs 29 |
| `reciter` | `réciter` | 29 | accented spelling 2,460 vs 29 |
| `maquille` | `maquiller` | 29 | accented spelling 223 vs 29 |
| `implementer` | `implémenter` | 29 | accented spelling 3,071 vs 29 |
| `anerie` | `ânerie` | 29 | accented spelling 434 vs 29 |
| `poses` | `poser` | 29 | accented spelling 2,827 vs 29 |
| `brulait` | `brûler` | 29 | accented spelling 264 vs 29 |
| `maconnais` | `mâconnais` | 29 | accented spelling 330 vs 29 |
| `debrancher` | `débrancher` | 29 | accented spelling 2,908 vs 29 |
| `donnerent` | `donner` | 29 | accented spelling 376 vs 29 |
| `retribution` | `rétribution` | 29 | accented spelling 1,079 vs 29 |
| `cotelette` | `côtelette` | 29 | accented spelling 419 vs 29 |
| `facades` | `façade` | 29 | accented spelling 3,796 vs 29 |
| `plenum` | `plénum` | 29 | accented spelling 235 vs 29 |
| `quebecoise` | `québécois` | 29 | accented spelling 4,354 vs 29 |
| `eco-construction` | `éco-construction` | 29 | accented spelling 418 vs 29 |
| `segolene` | `ségolène` | 29 | accented spelling 1,024 vs 29 |
| `catechisme` | `catéchisme` | 29 | accented spelling 1,306 vs 29 |
| `residents` | `résident` | 29 | accented spelling 7,472 vs 29 |
| `hermetique` | `hermétique` | 29 | accented spelling 3,917 vs 29 |
| `kante` | `kanté` | 29 | accented spelling 290 vs 29 |
| `alienor` | `aliénor` | 29 | accented spelling 580 vs 29 |
| `delinquance` | `délinquance` | 29 | accented spelling 5,383 vs 29 |
| `elargie` | `élargir` | 29 | accented spelling 1,630 vs 29 |
| `balde` | `baldé` | 29 | accented spelling 514 vs 29 |
| `gazelec` | `gazélec` | 29 | accented spelling 188 vs 29 |
| `pokeball` | `pokéball` | 29 | accented spelling 176 vs 29 |
| `deballe` | `déballer` | 29 | accented spelling 390 vs 29 |
| `cesure` | `césure` | 29 | accented spelling 873 vs 29 |
| `decharger` | `décharger` | 28 | accented spelling 3,669 vs 28 |
| `liberale` | `libéral` | 28 | accented spelling 3,122 vs 28 |
| `murement` | `mûrement` | 28 | accented spelling 548 vs 28 |
| `ouzbekistan` | `ouzbékistan` | 28 | accented spelling 972 vs 28 |
| `saint-benoit` | `saint-benoît` | 28 | accented spelling 458 vs 28 |
| `reversion` | `réversion` | 28 | accented spelling 808 vs 28 |
| `etau` | `étau` | 28 | accented spelling 1,586 vs 28 |
| `decomposition` | `décomposition` | 28 | accented spelling 3,052 vs 28 |
| `co-signe` | `cosigner` | 28 | accented spelling 192 vs 28 |
| `petunia` | `pétunia` | 28 | accented spelling 154 vs 28 |
| `obscene` | `obscène` | 28 | accented spelling 1,026 vs 28 |
| `hotel#Fem` | `hôtel` | 28 | accented spelling 186,828 vs 28 |
| `declenche` | `déclencher` | 28 | accented spelling 4,957 vs 28 |
| `antiderapant` | `antidérapant` | 28 | accented spelling 3,471 vs 28 |
| `entrainante` | `entraînant` | 28 | accented spelling 250 vs 28 |
| `entraines` | `entraîner` | 28 | accented spelling 1,039 vs 28 |
| `agrege` | `agréger` | 28 | accented spelling 1,018 vs 28 |
| `delaisse` | `délaisser` | 28 | accented spelling 1,471 vs 28 |
| `decent` | `décent` | 28 | accented spelling 2,871 vs 28 |
| `enigmatique` | `énigmatique` | 28 | accented spelling 2,582 vs 28 |
| `polymere` | `polymère` | 28 | accented spelling 3,476 vs 28 |
| `vulnerables` | `vulnérable` | 28 | accented spelling 4,030 vs 28 |
| `poetique` | `poétique` | 28 | accented spelling 12,320 vs 28 |
| `petrin` | `pétrin` | 28 | accented spelling 1,014 vs 28 |
| `liberee` | `libérer` | 28 | accented spelling 1,947 vs 28 |
| `retracter` | `rétracter` | 28 | accented spelling 543 vs 28 |
| `borneo` | `bornéo` | 28 | accented spelling 504 vs 28 |
| `gynecologue` | `gynécologue` | 28 | accented spelling 2,472 vs 28 |
| `mefiez` | `méfier` | 28 | accented spelling 723 vs 28 |
| `appret` | `apprêt` | 28 | accented spelling 1,224 vs 28 |
| `ataturk` | `atatürk` | 28 | accented spelling 250 vs 28 |
| `detourner` | `détourner` | 28 | accented spelling 8,855 vs 28 |
| `ecrevisse` | `écrevisse` | 28 | accented spelling 787 vs 28 |
| `floreal` | `floréal` | 28 | accented spelling 266 vs 28 |
| `atmospherique` | `atmosphérique` | 28 | accented spelling 4,667 vs 28 |
| `karite` | `karité` | 28 | accented spelling 4,032 vs 28 |
| `maiwenn` | `maïwenn` | 28 | accented spelling 150 vs 28 |
| `fetichisme` | `fétichisme` | 28 | accented spelling 511 vs 28 |
| `atre` | `âtre` | 28 | accented spelling 484 vs 28 |
| `azema` | `azéma` | 28 | accented spelling 190 vs 28 |
| `securitaire` | `sécuritaire` | 28 | accented spelling 10,862 vs 28 |
| `etiologie` | `étiologie` | 28 | accented spelling 503 vs 28 |
| `differences` | `différence` | 28 | accented spelling 11,273 vs 28 |
| `negligeable` | `négligeable` | 28 | accented spelling 7,977 vs 28 |
| `tranquilite` | `tranquillité` | 28 | accented spelling 619 vs 28 |
| `emue` | `ému` | 28 | accented spelling 1,107 vs 28 |
| `degueu` | `dégueu` | 28 | accented spelling 499 vs 28 |
| `jego` | `jégo` | 28 | accented spelling 262 vs 28 |
| `rejouis` | `réjouir` | 28 | accented spelling 317 vs 28 |
| `reveur` | `rêveur` | 28 | accented spelling 3,199 vs 28 |
| `eradiquer` | `éradiquer` | 28 | accented spelling 3,703 vs 28 |
| `bozize` | `bozizé` | 28 | accented spelling 730 vs 28 |
| `meric` | `méric` | 28 | accented spelling 436 vs 28 |
| `fuhrer` | `führer` | 28 | accented spelling 353 vs 28 |
| `vezelay` | `vézelay` | 28 | accented spelling 470 vs 28 |
| `predateur` | `prédateur` | 28 | accented spelling 3,978 vs 28 |
| `vahine` | `vahiné` | 28 | accented spelling 292 vs 28 |
| `departementaux` | `départemental` | 28 | accented spelling 1,993 vs 28 |
| `pluralite` | `pluralité` | 28 | accented spelling 2,397 vs 28 |
| `gouverne` | `gouverner` | 28 | accented spelling 524 vs 28 |
| `arbalete` | `arbalète` | 28 | accented spelling 930 vs 28 |
| `petasse` | `pétasse` | 28 | accented spelling 857 vs 28 |
| `silene` | `silène` | 28 | accented spelling 255 vs 28 |
| `veganisme` | `véganisme` | 28 | accented spelling 384 vs 28 |
| `presentations` | `présentation` | 28 | accented spelling 5,048 vs 28 |
| `gatinais` | `gâtinais` | 28 | accented spelling 219 vs 28 |
| `dignite` | `dignité` | 28 | accented spelling 11,642 vs 28 |
| `emuler` | `émuler` | 28 | accented spelling 817 vs 28 |
| `francois-xavier` | `françois-xavier` | 28 | accented spelling 1,078 vs 28 |
| `presenta` | `présenter` | 28 | accented spelling 403 vs 28 |
| `economie-gestion` | `économie-gestion` | 28 | accented spelling 157 vs 28 |
| `emeute` | `émeute` | 28 | accented spelling 2,768 vs 28 |
| `defendeur` | `défendeur` | 28 | accented spelling 1,767 vs 28 |
| `reclamations` | `réclamation` | 28 | accented spelling 2,374 vs 28 |
| `acheterai` | `acheter` | 27 | accented spelling 609 vs 27 |
| `konate` | `konaté` | 27 | accented spelling 422 vs 27 |
| `episcopal` | `épiscopal` | 27 | accented spelling 1,270 vs 27 |
| `liee` | `lier` | 27 | accented spelling 13,381 vs 27 |
| `garcons` | `garçon` | 27 | accented spelling 10,790 vs 27 |
| `realisent` | `réaliser` | 27 | accented spelling 2,607 vs 27 |
| `francafrique` | `françafrique` | 27 | accented spelling 630 vs 27 |
| `egayer` | `égayer` | 27 | accented spelling 2,504 vs 27 |
| `retromobile` | `rétromobile` | 27 | accented spelling 218 vs 27 |
| `commodement` | `commodément` | 27 | accented spelling 534 vs 27 |
| `denichez` | `dénicher` | 27 | accented spelling 299 vs 27 |
| `noye` | `noyer` | 27 | accented spelling 786 vs 27 |
| `interim#Fem` | `intérim` | 27 | accented spelling 9,138 vs 27 |
| `cavite` | `cavité` | 27 | accented spelling 4,316 vs 27 |
| `enumeration` | `énumération` | 27 | accented spelling 999 vs 27 |
| `dixieme` | `dixième` | 27 | accented spelling 10,220 vs 27 |
| `desabonner` | `désabonner` | 27 | accented spelling 1,661 vs 27 |
| `pean` | `péan` | 27 | accented spelling 308 vs 27 |
| `redeploiement` | `redéploiement` | 27 | accented spelling 703 vs 27 |
| `erotiques` | `érotique` | 27 | accented spelling 1,307 vs 27 |
| `legions` | `légion` | 27 | accented spelling 715 vs 27 |
| `indifference` | `indifférence` | 27 | accented spelling 4,565 vs 27 |
| `phenomenal` | `phénoménal` | 27 | accented spelling 1,856 vs 27 |
| `alteration` | `altération` | 27 | accented spelling 4,556 vs 27 |
| `mi-aout` | `mi-août` | 27 | accented spelling 846 vs 27 |
| `guerillero` | `guérillero` | 27 | accented spelling 181 vs 27 |
| `devorer` | `dévorer` | 27 | accented spelling 5,828 vs 27 |
| `fatiguee` | `fatigué` | 27 | accented spelling 2,004 vs 27 |
| `detenteur` | `détenteur` | 27 | accented spelling 7,506 vs 27 |
| `completez` | `compléter` | 27 | accented spelling 1,803 vs 27 |
| `differemment` | `différemment` | 27 | accented spelling 8,774 vs 27 |
| `compliquee` | `compliqué` | 27 | accented spelling 3,727 vs 27 |
| `reunis` | `réunir` | 27 | accented spelling 6,597 vs 27 |
| `egaliser` | `égaliser` | 27 | accented spelling 1,811 vs 27 |
| `maitriser` | `maîtriser` | 27 | accented spelling 32,830 vs 27 |
| `frederique` | `frédérique` | 27 | accented spelling 2,896 vs 27 |
| `obligee` | `obligé` | 27 | accented spelling 2,398 vs 27 |
| `acheterais` | `acheter` | 27 | accented spelling 192 vs 27 |
| `exupery` | `exupéry` | 27 | accented spelling 614 vs 27 |
| `detient` | `détenir` | 27 | accented spelling 4,773 vs 27 |
| `samourais` | `samouraï` | 27 | accented spelling 304 vs 27 |
| `saint-remy` | `saint-rémy` | 27 | accented spelling 290 vs 27 |
| `joues` | `jouer` | 27 | accented spelling 1,393 vs 27 |
| `epeautre` | `épeautre` | 27 | accented spelling 1,352 vs 27 |
| `moleculaire` | `moléculaire` | 27 | accented spelling 4,486 vs 27 |
| `federateur` | `fédérateur` | 27 | accented spelling 1,480 vs 27 |
| `egouttoir` | `égouttoir` | 27 | accented spelling 478 vs 27 |
| `chretienne` | `chrétien` | 27 | accented spelling 5,860 vs 27 |
| `jeroboam` | `jéroboam` | 27 | accented spelling 267 vs 27 |
| `nescafe` | `nescafé` | 27 | accented spelling 232 vs 27 |
| `potte` | `potté` | 27 | accented spelling 165 vs 27 |
| `medicales` | `médical` | 27 | accented spelling 6,067 vs 27 |
| `metayer` | `métayer` | 27 | accented spelling 292 vs 27 |
| `delemont` | `delémont` | 27 | accented spelling 616 vs 27 |
| `agrees` | `agréer` | 27 | accented spelling 2,978 vs 27 |
| `athee` | `athée` | 26 | accented spelling 2,171 vs 26 |
| `bledina` | `blédina` | 26 | accented spelling 200 vs 26 |
| `eprouver` | `éprouver` | 26 | accented spelling 11,127 vs 26 |
| `neufchateau` | `neufchâteau` | 26 | accented spelling 282 vs 26 |
| `nettoye` | `nettoyer` | 26 | accented spelling 1,749 vs 26 |
| `georgien` | `géorgien` | 26 | accented spelling 1,187 vs 26 |
| `activee` | `activer` | 26 | accented spelling 2,609 vs 26 |
| `barbouille` | `barbouillé` | 26 | accented spelling 140 vs 26 |
| `eco-ptz` | `éco-ptz` | 26 | accented spelling 318 vs 26 |
| `droide` | `droïde` | 26 | accented spelling 448 vs 26 |
| `aerosol` | `aérosol` | 26 | accented spelling 1,966 vs 26 |
| `realisable` | `réalisable` | 26 | accented spelling 4,455 vs 26 |
| `bollene` | `bollène` | 26 | accented spelling 198 vs 26 |
| `epique` | `épique` | 26 | accented spelling 4,621 vs 26 |
| `etirez` | `étirer` | 26 | accented spelling 203 vs 26 |
| `debarquer` | `débarquer` | 26 | accented spelling 10,635 vs 26 |
| `irregulier` | `irrégulier` | 26 | accented spelling 5,079 vs 26 |
| `eclaircit` | `éclaircir` | 26 | accented spelling 170 vs 26 |
| `parfumee` | `parfumer` | 26 | accented spelling 2,486 vs 26 |
| `melanchon` | `mélanchon` | 26 | accented spelling 255 vs 26 |
| `decibel` | `décibel` | 26 | accented spelling 890 vs 26 |
| `developpent` | `développer` | 26 | accented spelling 2,251 vs 26 |
| `forestiere` | `forestier` | 26 | accented spelling 2,192 vs 26 |
| `pietre` | `piètre` | 26 | accented spelling 1,810 vs 26 |
| `lexeme` | `lexème` | 26 | accented spelling 221 vs 26 |
| `telepresence` | `téléprésence` | 26 | accented spelling 158 vs 26 |
| `prehistoire` | `préhistoire` | 26 | accented spelling 2,945 vs 26 |
| `antisemitisme` | `antisémitisme` | 26 | accented spelling 4,840 vs 26 |
| `cinetique` | `cinétique` | 26 | accented spelling 1,397 vs 26 |
| `guerard` | `guérard` | 26 | accented spelling 232 vs 26 |
| `ennuye` | `ennuyer` | 26 | accented spelling 534 vs 26 |
| `pandemie` | `pandémie` | 26 | accented spelling 18,314 vs 26 |
| `departs` | `départ` | 26 | accented spelling 4,323 vs 26 |
| `maitena` | `maïtena` | 26 | accented spelling 142 vs 26 |
| `oedeme` | `œdème` | 26 | accented spelling 650 vs 26 |
| `machouiller` | `mâchouiller` | 26 | accented spelling 179 vs 26 |
| `maprimerenov` | `maprimerénov` | 26 | accented spelling 352 vs 26 |
| `gerontologie` | `gérontologie` | 26 | accented spelling 588 vs 26 |
| `glenat` | `glénat` | 26 | accented spelling 996 vs 26 |
| `controlez` | `contrôler` | 26 | accented spelling 1,410 vs 26 |
| `antidepresseur` | `antidépresseur` | 26 | accented spelling 1,680 vs 26 |
| `mosquee` | `mosquée` | 26 | accented spelling 11,177 vs 26 |
| `echelles` | `échelle` | 26 | accented spelling 1,879 vs 26 |
| `preparent` | `préparer` | 26 | accented spelling 2,035 vs 26 |
| `biosphere` | `biosphère` | 26 | accented spelling 1,462 vs 26 |
| `sterilisation` | `stérilisation` | 26 | accented spelling 3,276 vs 26 |
| `centralisee` | `centraliser` | 26 | accented spelling 1,410 vs 26 |
| `rejouit` | `réjouir` | 26 | accented spelling 820 vs 26 |
| `strategiques` | `stratégique` | 26 | accented spelling 7,217 vs 26 |
| `reynie` | `reynié` | 26 | accented spelling 130 vs 26 |
| `defensif` | `défensif` | 26 | accented spelling 2,850 vs 26 |
| `tresors` | `trésor` | 26 | accented spelling 5,721 vs 26 |
| `tulear` | `tuléar` | 26 | accented spelling 224 vs 26 |
| `peutetre` | `peut-être` | 26 | accented spelling 170 vs 26 |
| `medial` | `médial` | 26 | accented spelling 263 vs 26 |
| `purete` | `pureté` | 26 | accented spelling 6,720 vs 26 |
| `rancon` | `rançon` | 26 | accented spelling 1,907 vs 26 |
| `equilibrage` | `équilibrage` | 26 | accented spelling 2,310 vs 26 |
| `delivrer` | `délivrer` | 26 | accented spelling 23,754 vs 26 |
| `bouchees` | `bouchée` | 26 | accented spelling 1,926 vs 26 |
| `etouffe` | `étouffer` | 26 | accented spelling 1,274 vs 26 |
| `completion` | `complétion` | 26 | accented spelling 350 vs 26 |
| `geometre` | `géomètre` | 26 | accented spelling 972 vs 26 |
| `eventails` | `éventail` | 26 | accented spelling 191 vs 26 |
| `eclosion` | `éclosion` | 26 | accented spelling 2,021 vs 26 |
| `mechoui` | `méchoui` | 26 | accented spelling 285 vs 26 |
| `louviere` | `la louvière` | 26 | accented spelling 566 vs 26 |
| `incompatibilite` | `incompatibilité` | 26 | accented spelling 1,837 vs 26 |
| `pleniere` | `plénier` | 26 | accented spelling 2,524 vs 26 |
| `nullite` | `nullité` | 26 | accented spelling 3,659 vs 26 |
| `decrets` | `décret` | 26 | accented spelling 2,529 vs 26 |
| `desirable` | `désirable` | 26 | accented spelling 1,349 vs 26 |
| `refrigeration` | `réfrigération` | 26 | accented spelling 1,348 vs 26 |
| `lesion` | `lésion` | 25 | accented spelling 6,261 vs 25 |
| `reguler` | `réguler` | 25 | accented spelling 7,644 vs 25 |
| `installee` | `installer` | 25 | accented spelling 7,532 vs 25 |
| `montjuic` | `montjuïc` | 25 | accented spelling 150 vs 25 |
| `touadera` | `touadéra` | 25 | accented spelling 142 vs 25 |
| `signee` | `signer` | 25 | accented spelling 6,220 vs 25 |
| `ethiques` | `éthique` | 25 | accented spelling 2,238 vs 25 |
| `vesinet` | `vésinet` | 25 | accented spelling 320 vs 25 |
| `etreinte` | `étreinte` | 25 | accented spelling 1,320 vs 25 |
| `controlent` | `contrôler` | 25 | accented spelling 1,441 vs 25 |
| `orchidee` | `orchidée` | 25 | accented spelling 2,886 vs 25 |
| `cheminees` | `cheminée` | 25 | accented spelling 1,639 vs 25 |
| `berezina` | `bérézina` | 25 | accented spelling 188 vs 25 |
| `coudiere` | `coudière` | 25 | accented spelling 228 vs 25 |
| `amenagements` | `aménagement` | 25 | accented spelling 6,163 vs 25 |
| `paranoiaque` | `paranoïaque` | 25 | accented spelling 982 vs 25 |
| `negociable` | `négociable` | 25 | accented spelling 1,498 vs 25 |
| `cingle` | `cinglé` | 25 | accented spelling 640 vs 25 |
| `reperage` | `repérage` | 25 | accented spelling 3,584 vs 25 |
| `integrite` | `intégrité` | 25 | accented spelling 11,545 vs 25 |
| `unilateral` | `unilatéral` | 25 | accented spelling 2,065 vs 25 |
| `reclament` | `réclamer` | 25 | accented spelling 2,273 vs 25 |
| `specialistes` | `spécialiste` | 25 | accented spelling 16,391 vs 25 |
| `eventuelles` | `éventuel` | 25 | accented spelling 6,731 vs 25 |
| `decennal` | `décennal` | 25 | accented spelling 1,534 vs 25 |
| `personnalise` | `personnaliser` | 25 | accented spelling 18,636 vs 25 |
| `indeniablement` | `indéniablement` | 25 | accented spelling 2,418 vs 25 |
| `petard` | `pétard` | 25 | accented spelling 1,284 vs 25 |
| `deconnexion` | `déconnexion` | 25 | accented spelling 2,325 vs 25 |
| `formalite` | `formalité` | 25 | accented spelling 7,220 vs 25 |
| `demenageur` | `déménageur` | 25 | accented spelling 1,990 vs 25 |
| `luneville` | `lunéville` | 25 | accented spelling 504 vs 25 |
| `ejecter` | `éjecter` | 25 | accented spelling 1,231 vs 25 |
| `electorat` | `électorat` | 25 | accented spelling 3,057 vs 25 |
| `cesaire` | `césaire` | 25 | accented spelling 401 vs 25 |
| `livree` | `livrer` | 25 | accented spelling 5,111 vs 25 |
| `demare` | `démare` | 25 | accented spelling 170 vs 25 |
| `platrier` | `plâtrier` | 25 | accented spelling 278 vs 25 |
| `plaisante` | `plaisanter` | 25 | accented spelling 127 vs 25 |
| `ingenieurs` | `ingénieur` | 25 | accented spelling 9,456 vs 25 |
| `ecrivons` | `écrire` | 25 | accented spelling 579 vs 25 |
| `lachement` | `lâchement` | 25 | accented spelling 602 vs 25 |
| `aieux` | `aïeul` | 25 | accented spelling 1,054 vs 25 |
| `selectionneur` | `sélectionneur` | 25 | accented spelling 4,170 vs 25 |
| `chereau` | `chéreau` | 25 | accented spelling 304 vs 25 |
| `allegre` | `allègre` | 25 | accented spelling 557 vs 25 |
| `becaud` | `bécaud` | 25 | accented spelling 214 vs 25 |
| `saint-lo` | `saint-lô` | 25 | accented spelling 534 vs 25 |
| `malhonnete` | `malhonnête` | 25 | accented spelling 1,555 vs 25 |
| `repondrais` | `répondre` | 25 | accented spelling 378 vs 25 |
| `pepere` | `pépère` | 25 | accented spelling 743 vs 25 |
| `revelent` | `révéler` | 25 | accented spelling 2,646 vs 25 |
| `colloidal` | `colloïdal` | 25 | accented spelling 599 vs 25 |
| `tetine` | `tétine` | 25 | accented spelling 2,607 vs 25 |
| `eclatant` | `éclatant` | 25 | accented spelling 5,349 vs 25 |
| `generalisation` | `généralisation` | 25 | accented spelling 3,877 vs 25 |
| `preampli` | `préampli` | 25 | accented spelling 765 vs 25 |
| `carenage` | `carénage` | 25 | accented spelling 1,128 vs 25 |
| `levi-strauss` | `lévi-strauss` | 25 | accented spelling 352 vs 25 |
| `hierarchique` | `hiérarchique` | 25 | accented spelling 4,133 vs 25 |
| `abreger` | `abréger` | 25 | accented spelling 1,594 vs 25 |
| `reviseur` | `réviseur` | 25 | accented spelling 1,504 vs 25 |
| `privilegions` | `privilégier` | 25 | accented spelling 549 vs 25 |
| `guillotiere` | `guillotière` | 24 | accented spelling 182 vs 24 |
| `desinfectant` | `désinfectant` | 24 | accented spelling 3,094 vs 24 |
| `coupees` | `couper` | 24 | accented spelling 3,431 vs 24 |
| `apercue` | `apercevoir` | 24 | accented spelling 519 vs 24 |
| `fixee` | `fixer` | 24 | accented spelling 6,645 vs 24 |
| `cooperatif` | `coopératif` | 24 | accented spelling 3,836 vs 24 |
| `facher` | `fâcher` | 24 | accented spelling 803 vs 24 |
| `acceptee` | `accepter` | 24 | accented spelling 3,342 vs 24 |
| `ceto` | `céto` | 24 | accented spelling 168 vs 24 |
| `decrivant` | `décrire` | 24 | accented spelling 1,780 vs 24 |
| `ethiopienne` | `éthiopien` | 24 | accented spelling 286 vs 24 |
| `electrovan` | `électrovanne` | 24 | accented spelling 231 vs 24 |
| `emerger` | `émerger` | 24 | accented spelling 9,114 vs 24 |
| `declenchement` | `déclenchement` | 24 | accented spelling 5,653 vs 24 |
| `modernite` | `modernité` | 24 | accented spelling 10,910 vs 24 |
| `arreta` | `arrêter` | 24 | accented spelling 331 vs 24 |
| `saint-remi` | `saint-rémi` | 24 | accented spelling 148 vs 24 |
| `restee` | `rester` | 24 | accented spelling 4,781 vs 24 |
| `periple` | `périple` | 24 | accented spelling 6,646 vs 24 |
| `surdoue` | `surdoué` | 24 | accented spelling 1,835 vs 24 |
| `gouttiere` | `gouttière` | 24 | accented spelling 3,786 vs 24 |
| `ethiopie` | `éthiopie` | 24 | accented spelling 2,865 vs 24 |
| `desinformation` | `désinformation` | 24 | accented spelling 3,157 vs 24 |
| `dehoussable` | `déhoussable` | 24 | accented spelling 758 vs 24 |
| `brutalite` | `brutalité` | 24 | accented spelling 2,221 vs 24 |
| `beraud` | `béraud` | 24 | accented spelling 172 vs 24 |
| `enclenche` | `enclencher` | 24 | accented spelling 422 vs 24 |
| `numeriser` | `numériser` | 24 | accented spelling 3,541 vs 24 |
| `enoncer` | `énoncer` | 24 | accented spelling 4,507 vs 24 |
| `demandee` | `demander` | 24 | accented spelling 4,383 vs 24 |
| `sous-vetement` | `sous-vêtement` | 24 | accented spelling 3,058 vs 24 |
| `brulez` | `brûler` | 24 | accented spelling 319 vs 24 |
| `electrostimulateur` | `électrostimulateur` | 24 | accented spelling 145 vs 24 |
| `monastere` | `monastère` | 24 | accented spelling 7,794 vs 24 |
| `metaux` | `métal` | 24 | accented spelling 6,587 vs 24 |
| `crepuscule` | `crépuscule` | 24 | accented spelling 3,174 vs 24 |
| `guidee` | `guider` | 24 | accented spelling 4,073 vs 24 |
| `berenger` | `bérenger` | 24 | accented spelling 326 vs 24 |
| `bordelique` | `bordélique` | 24 | accented spelling 469 vs 24 |
| `glissiere` | `glissière` | 24 | accented spelling 3,926 vs 24 |
| `desagrement` | `désagrément` | 24 | accented spelling 3,061 vs 24 |
| `perir` | `périr` | 24 | accented spelling 3,084 vs 24 |
| `traitee` | `traiter` | 24 | accented spelling 4,521 vs 24 |
| `pathetique` | `pathétique` | 24 | accented spelling 2,222 vs 24 |
| `ghardaia` | `ghardaïa` | 24 | accented spelling 178 vs 24 |
| `empechent` | `empêcher` | 24 | accented spelling 3,060 vs 24 |
| `mediametrie` | `médiamétrie` | 24 | accented spelling 930 vs 24 |
| `privilegier` | `privilégier` | 24 | accented spelling 22,038 vs 24 |
| `exigee` | `exiger` | 24 | accented spelling 1,874 vs 24 |
| `supelec` | `supélec` | 24 | accented spelling 132 vs 24 |
| `detester` | `détester` | 24 | accented spelling 8,781 vs 24 |
| `placa` | `placer` | 24 | accented spelling 394 vs 24 |
| `epilations` | `épilation` | 24 | accented spelling 208 vs 24 |
| `sensee` | `sensé` | 24 | accented spelling 473 vs 24 |
| `eblouissant` | `éblouissant` | 24 | accented spelling 2,153 vs 24 |
| `microcontroleur` | `microcontrôleur` | 24 | accented spelling 550 vs 24 |
| `destabilisant` | `déstabilisant` | 24 | accented spelling 778 vs 24 |
| `berbere` | `berbère` | 24 | accented spelling 2,956 vs 24 |
| `chauffee` | `chauffer` | 24 | accented spelling 3,183 vs 24 |
| `benodet` | `bénodet` | 24 | accented spelling 312 vs 24 |
| `syteme` | `système` | 24 | accented spelling 441 vs 24 |
| `valles` | `vallès` | 24 | accented spelling 218 vs 24 |
| `serenade` | `sérénade` | 24 | accented spelling 336 vs 24 |
| `chretiens` | `chrétien` | 24 | accented spelling 9,105 vs 24 |
| `debris` | `débris` | 24 | accented spelling 5,102 vs 24 |
| `americains` | `américain` | 24 | accented spelling 21,514 vs 24 |
| `chataigner` | `châtaignier` | 24 | accented spelling 141 vs 24 |
| `deconnecter` | `déconnecter` | 24 | accented spelling 3,328 vs 24 |
| `mefier` | `méfier` | 24 | accented spelling 2,038 vs 24 |
| `premonition` | `prémonition` | 24 | accented spelling 306 vs 24 |
| `necessiter` | `nécessiter` | 24 | accented spelling 36,606 vs 24 |
| `evaluateur` | `évaluateur` | 24 | accented spelling 1,018 vs 24 |
| `lete` | `été` | 24 | accented spelling 190 vs 24 |
| `surgeres` | `surgère` | 24 | accented spelling 144 vs 24 |
| `malediction` | `malédiction` | 24 | accented spelling 3,761 vs 24 |
| `aieul` | `aïeul` | 24 | accented spelling 523 vs 24 |
| `autorisee` | `autoriser` | 24 | accented spelling 5,589 vs 24 |
| `maiche` | `maîche` | 24 | accented spelling 244 vs 24 |
| `perimetre` | `périmètre` | 24 | accented spelling 11,189 vs 24 |
| `rasee` | `raser` | 24 | accented spelling 604 vs 24 |
| `equiterre` | `équiterre` | 24 | accented spelling 380 vs 24 |
| `etroitement` | `étroitement` | 24 | accented spelling 5,866 vs 24 |
| `biodegradable` | `biodégradable` | 24 | accented spelling 2,122 vs 24 |
| `soutenement` | `soutènement` | 23 | accented spelling 629 vs 23 |
| `episcopat` | `épiscopat` | 23 | accented spelling 510 vs 23 |
| `surentrainement` | `surentraînement` | 23 | accented spelling 140 vs 23 |
| `confrere` | `confrère` | 23 | accented spelling 5,682 vs 23 |
| `enchainez` | `enchaîner` | 23 | accented spelling 124 vs 23 |
| `liberaux` | `libéral` | 23 | accented spelling 3,447 vs 23 |
| `minorite` | `minorité` | 23 | accented spelling 9,398 vs 23 |
| `emissaire` | `émissaire` | 23 | accented spelling 1,218 vs 23 |
| `contree` | `contrée` | 23 | accented spelling 3,607 vs 23 |
| `readaptation` | `réadaptation` | 23 | accented spelling 3,403 vs 23 |
| `demesurement` | `démesurément` | 23 | accented spelling 345 vs 23 |
| `semaphore` | `sémaphore` | 23 | accented spelling 502 vs 23 |
| `egalisation` | `égalisation` | 23 | accented spelling 1,267 vs 23 |
| `homosexualite` | `homosexualité` | 23 | accented spelling 4,087 vs 23 |
| `numerisation` | `numérisation` | 23 | accented spelling 5,532 vs 23 |
| `charite` | `charité` | 23 | accented spelling 5,918 vs 23 |
| `paquis` | `pâquis` | 23 | accented spelling 222 vs 23 |
| `cinematographe` | `cinématographe` | 23 | accented spelling 568 vs 23 |
| `coincider` | `coïncider` | 23 | accented spelling 2,466 vs 23 |
| `bechamel` | `béchamel` | 23 | accented spelling 1,712 vs 23 |
| `debordement` | `débordement` | 23 | accented spelling 3,747 vs 23 |
| `etangs` | `étang` | 23 | accented spelling 1,452 vs 23 |
| `therapeute` | `thérapeute` | 23 | accented spelling 5,958 vs 23 |
| `equipementier` | `équipementier` | 23 | accented spelling 2,588 vs 23 |
| `perigny` | `périgny` | 23 | accented spelling 178 vs 23 |
| `mediations` | `médiation` | 23 | accented spelling 405 vs 23 |
| `etalonnage` | `étalonnage` | 23 | accented spelling 2,001 vs 23 |
| `decident` | `décider` | 23 | accented spelling 4,325 vs 23 |
| `scenariste` | `scénariste` | 23 | accented spelling 7,214 vs 23 |
| `reserviste` | `réserviste` | 23 | accented spelling 895 vs 23 |
| `placant` | `placer` | 23 | accented spelling 2,202 vs 23 |
| `autorites` | `autorité` | 23 | accented spelling 31,062 vs 23 |
| `electorales` | `électoral` | 23 | accented spelling 3,175 vs 23 |
| `haikus` | `haïku` | 23 | accented spelling 160 vs 23 |
| `algebre` | `algèbre` | 23 | accented spelling 1,071 vs 23 |
| `kinesitherapeute` | `kinésithérapeute` | 23 | accented spelling 1,922 vs 23 |
| `evoluez` | `évoluer` | 23 | accented spelling 332 vs 23 |
| `expe` | `expé` | 23 | accented spelling 241 vs 23 |
| `incompetent` | `incompétent` | 23 | accented spelling 1,439 vs 23 |
| `goutant` | `goûter` | 23 | accented spelling 165 vs 23 |
| `batit` | `bâtir` | 23 | accented spelling 480 vs 23 |
| `arretant` | `arrêter` | 23 | accented spelling 544 vs 23 |
| `cambresis` | `cambrésis` | 23 | accented spelling 260 vs 23 |
| `concretiser` | `concrétiser` | 23 | accented spelling 6,327 vs 23 |
| `homogene` | `homogène` | 23 | accented spelling 12,539 vs 23 |
| `qaida` | `qaïda` | 23 | accented spelling 632 vs 23 |
| `decouvrant` | `découvrir` | 23 | accented spelling 2,322 vs 23 |
| `peninsule` | `péninsule` | 23 | accented spelling 5,807 vs 23 |
| `creuses` | `creuser` | 23 | accented spelling 284 vs 23 |
| `memorable` | `mémorable` | 23 | accented spelling 5,360 vs 23 |
| `nigerien` | `nigérien` | 23 | accented spelling 1,361 vs 23 |
| `gerone` | `gérone` | 23 | accented spelling 606 vs 23 |
| `etouffer` | `étouffer` | 23 | accented spelling 5,208 vs 23 |
| `recents` | `récent` | 23 | accented spelling 7,748 vs 23 |
| `redecouvrir` | `redécouvrir` | 23 | accented spelling 7,589 vs 23 |
| `petrir` | `pétrir` | 23 | accented spelling 2,769 vs 23 |
| `editoriale` | `éditorial` | 23 | accented spelling 2,617 vs 23 |
| `creancier` | `créancier` | 23 | accented spelling 5,358 vs 23 |
| `congelo` | `congélo` | 23 | accented spelling 267 vs 23 |
| `decopatch` | `décopatch` | 23 | accented spelling 240 vs 23 |
| `expediteur` | `expéditeur` | 23 | accented spelling 3,052 vs 23 |
| `pregnant` | `prégnant` | 23 | accented spelling 475 vs 23 |
| `bedouin` | `bédouin` | 23 | accented spelling 506 vs 23 |
| `crusoe` | `crusoé` | 23 | accented spelling 198 vs 23 |
| `periph` | `périph` | 23 | accented spelling 378 vs 23 |
| `tiree` | `tirer` | 23 | accented spelling 2,891 vs 23 |
| `liberalisme` | `libéralisme` | 23 | accented spelling 3,779 vs 23 |
| `froler` | `frôler` | 23 | accented spelling 2,231 vs 23 |
| `defectueuse` | `défectueux` | 23 | accented spelling 778 vs 23 |
| `levitation` | `lévitation` | 23 | accented spelling 621 vs 23 |
| `xvieme` | `seizième` | 23 | accented spelling 759 vs 23 |
| `recut` | `recevoir` | 23 | accented spelling 1,422 vs 23 |
| `rencontree` | `rencontrer` | 23 | accented spelling 1,410 vs 23 |
| `representatives` | `représentatif` | 23 | accented spelling 1,581 vs 23 |
| `metalliques` | `métallique` | 23 | accented spelling 5,310 vs 23 |
| `regate` | `régate` | 23 | accented spelling 1,351 vs 23 |
| `ecus` | `écu` | 23 | accented spelling 879 vs 23 |
| `exagerer` | `exagérer` | 23 | accented spelling 2,449 vs 23 |
| `lidocaine` | `lidocaïne` | 23 | accented spelling 218 vs 23 |
| `epuisement` | `épuisement` | 23 | accented spelling 5,790 vs 23 |
| `beranger` | `béranger` | 23 | accented spelling 288 vs 23 |
| `decimal` | `décimal` | 23 | accented spelling 1,115 vs 23 |
| `souleve` | `soulever` | 23 | accented spelling 4,208 vs 23 |
| `minerale` | `minéral` | 23 | accented spelling 1,895 vs 23 |
| `epiderme` | `épiderme` | 23 | accented spelling 4,103 vs 23 |
| `hebergements` | `hébergement` | 23 | accented spelling 4,560 vs 23 |
| `decidez` | `décider` | 23 | accented spelling 3,120 vs 23 |
| `amenageur` | `aménageur` | 23 | accented spelling 582 vs 23 |
| `encherir` | `enchérir` | 23 | accented spelling 774 vs 23 |
| `cadiere` | `cadière` | 23 | accented spelling 148 vs 23 |
| `representations` | `représentation` | 23 | accented spelling 7,180 vs 23 |
| `gely` | `gély` | 23 | accented spelling 118 vs 23 |
| `sterilet` | `stérilet` | 23 | accented spelling 654 vs 23 |
| `modifiee` | `modifier` | 23 | accented spelling 5,798 vs 23 |
| `desinsectisation` | `désinsectisation` | 23 | accented spelling 1,299 vs 23 |
| `lanaudiere` | `lanaudière` | 23 | accented spelling 1,140 vs 23 |
| `degressifs` | `dégressif` | 23 | accented spelling 453 vs 23 |
| `recif` | `récif` | 23 | accented spelling 2,454 vs 23 |
| `evader` | `évader` | 23 | accented spelling 652 vs 23 |
| `penibilite` | `pénibilité` | 23 | accented spelling 2,031 vs 23 |
| `quatorzieme` | `quatorzième` | 23 | accented spelling 5,261 vs 23 |
| `refractaire` | `réfractaire` | 23 | accented spelling 2,101 vs 23 |
| `sebastopol` | `sébastopol` | 22 | accented spelling 596 vs 22 |
| `faycal` | `fayçal` | 22 | accented spelling 280 vs 22 |
| `authenticite` | `authenticité` | 22 | accented spelling 11,364 vs 22 |
| `affectee` | `affecter` | 22 | accented spelling 1,970 vs 22 |
| `geniteur` | `géniteur` | 22 | accented spelling 741 vs 22 |
| `psychotherapie` | `psychothérapie` | 22 | accented spelling 3,408 vs 22 |
| `preferablement` | `préférablement` | 22 | accented spelling 292 vs 22 |
| `destructuration` | `déstructuration` | 22 | accented spelling 263 vs 22 |
| `angelil` | `angélil` | 22 | accented spelling 182 vs 22 |
| `comprehensif` | `compréhensif` | 22 | accented spelling 1,234 vs 22 |
| `adherence` | `adhérence` | 22 | accented spelling 5,505 vs 22 |
| `etable` | `étable` | 22 | accented spelling 1,343 vs 22 |
| `resistent` | `résister` | 22 | accented spelling 1,607 vs 22 |
| `deshabille` | `déshabiller` | 22 | accented spelling 287 vs 22 |
| `chalons-en-champagne` | `châlons-en-champagne` | 22 | accented spelling 556 vs 22 |
| `dexperience` | `expérience` | 22 | accented spelling 121 vs 22 |
| `emmenagement` | `emménagement` | 22 | accented spelling 894 vs 22 |
| `demenage` | `déménager` | 22 | accented spelling 2,704 vs 22 |
| `demangeaison` | `démangeaison` | 22 | accented spelling 2,718 vs 22 |
| `sangare` | `sangaré` | 22 | accented spelling 348 vs 22 |
| `coulee` | `coulée` | 22 | accented spelling 3,210 vs 22 |
| `paitre` | `paître` | 22 | accented spelling 1,031 vs 22 |
| `cesium` | `césium` | 22 | accented spelling 546 vs 22 |
| `maitrisable` | `maîtrisable` | 22 | accented spelling 161 vs 22 |
| `prefectoral` | `préfectoral` | 22 | accented spelling 3,117 vs 22 |
| `abordee` | `aborder` | 22 | accented spelling 1,007 vs 22 |
| `ciceron` | `cicéron` | 22 | accented spelling 576 vs 22 |
| `metabolisme` | `métabolisme` | 22 | accented spelling 6,556 vs 22 |
| `ecoule` | `écouler` | 22 | accented spelling 1,187 vs 22 |
| `josue` | `josué` | 22 | accented spelling 896 vs 22 |
| `epicurien` | `épicurien` | 22 | accented spelling 712 vs 22 |
| `elaborez` | `élaborer` | 22 | accented spelling 210 vs 22 |
| `mederic` | `médéric` | 22 | accented spelling 458 vs 22 |
| `conferencier` | `conférencier` | 22 | accented spelling 4,171 vs 22 |
| `medico-social` | `médico-social` | 22 | accented spelling 3,381 vs 22 |
| `sego` | `ségo` | 22 | accented spelling 204 vs 22 |
| `interieures` | `intérieur` | 22 | accented spelling 4,387 vs 22 |
| `veridique` | `véridique` | 22 | accented spelling 1,132 vs 22 |
| `lachant` | `lâcher` | 22 | accented spelling 233 vs 22 |
| `eparse` | `épars` | 22 | accented spelling 140 vs 22 |
| `cotier` | `côtier` | 22 | accented spelling 4,280 vs 22 |
| `hellebore` | `hellébore` | 22 | accented spelling 176 vs 22 |
| `epluche` | `éplucher` | 22 | accented spelling 535 vs 22 |
| `linterieur` | `intérieur` | 22 | accented spelling 412 vs 22 |
| `guerriere` | `guerrier` | 22 | accented spelling 742 vs 22 |
| `fondee` | `fonder` | 22 | accented spelling 12,154 vs 22 |
| `ceda` | `céder` | 22 | accented spelling 187 vs 22 |
| `gemeau` | `gémeau` | 22 | accented spelling 118 vs 22 |
| `ecclesiastique` | `ecclésiastique` | 22 | accented spelling 1,945 vs 22 |
| `panthere` | `panthère` | 22 | accented spelling 1,462 vs 22 |
| `decompresser` | `décompresser` | 22 | accented spelling 1,923 vs 22 |
| `aerobic` | `aérobic` | 22 | accented spelling 587 vs 22 |
| `interessement` | `intéressement` | 22 | accented spelling 1,413 vs 22 |
| `commodites` | `commodité` | 22 | accented spelling 3,351 vs 22 |
| `epaissir` | `épaissir` | 22 | accented spelling 2,361 vs 22 |
| `motorise` | `motorisé` | 22 | accented spelling 3,013 vs 22 |
| `devore` | `dévorer` | 22 | accented spelling 1,905 vs 22 |
| `commencaient` | `commencer` | 22 | accented spelling 735 vs 22 |
| `chimere` | `chimère` | 22 | accented spelling 1,397 vs 22 |
| `predit` | `prédire` | 22 | accented spelling 1,838 vs 22 |
| `symetrique` | `symétrique` | 22 | accented spelling 2,801 vs 22 |
| `faconnable` | `façonnable` | 22 | accented spelling 110 vs 22 |
| `reamenagement` | `réaménagement` | 22 | accented spelling 2,591 vs 22 |
| `mesange` | `mésange` | 22 | accented spelling 834 vs 22 |
| `evidente` | `évident` | 22 | accented spelling 3,680 vs 22 |
| `interministeriel` | `interministériel` | 22 | accented spelling 3,361 vs 22 |
| `bruler` | `brûler` | 22 | accented spelling 17,893 vs 22 |
| `deformation` | `déformation` | 22 | accented spelling 4,961 vs 22 |
| `videaste` | `vidéaste` | 22 | accented spelling 1,371 vs 22 |
| `vallees` | `vallée` | 22 | accented spelling 2,752 vs 22 |
| `beausejour` | `beauséjour` | 22 | accented spelling 356 vs 22 |
| `oree` | `orée` | 22 | accented spelling 1,838 vs 22 |
| `jamaique` | `jamaïque` | 22 | accented spelling 1,636 vs 22 |
| `complexite` | `complexité` | 22 | accented spelling 13,950 vs 22 |
| `precedement` | `précédemment` | 22 | accented spelling 153 vs 22 |
| `faconner` | `façonner` | 22 | accented spelling 6,608 vs 22 |
| `caithness` | `caïthness` | 22 | accented spelling 116 vs 22 |
| `schemas` | `schéma` | 22 | accented spelling 3,655 vs 22 |
| `europeene` | `européen` | 22 | accented spelling 119 vs 22 |
| `echangeurs` | `échangeur` | 22 | accented spelling 405 vs 22 |
| `reparations` | `réparation` | 22 | accented spelling 4,982 vs 22 |
| `beneficiant` | `bénéficier` | 22 | accented spelling 5,015 vs 22 |
| `diabetique` | `diabétique` | 22 | accented spelling 3,375 vs 22 |
| `derivation` | `dérivation` | 22 | accented spelling 1,520 vs 22 |
| `jeux-video` | `jeu vidéo` | 22 | accented spelling 452 vs 22 |
| `dechirure` | `déchirure` | 22 | accented spelling 2,398 vs 22 |
| `haiku` | `haïku` | 22 | accented spelling 755 vs 22 |
| `decouvrent` | `découvrir` | 22 | accented spelling 3,193 vs 22 |
| `lyceens` | `lycéen` | 22 | accented spelling 3,890 vs 22 |
| `unanimite` | `unanimité` | 22 | accented spelling 9,603 vs 22 |
| `creatifs` | `créatif` | 22 | accented spelling 5,008 vs 22 |
| `litteraires` | `littéraire` | 22 | accented spelling 4,308 vs 22 |
| `fevre` | `fèvre` | 22 | accented spelling 110 vs 22 |
| `refletent` | `refléter` | 22 | accented spelling 2,360 vs 22 |
| `incomplete` | `incomplet` | 22 | accented spelling 1,407 vs 22 |
| `declarations` | `déclaration` | 22 | accented spelling 10,162 vs 22 |
| `demoussage` | `démoussage` | 22 | accented spelling 891 vs 22 |
| `equipementiers` | `équipementier` | 22 | accented spelling 526 vs 22 |
| `bedarieux` | `bédarieux` | 22 | accented spelling 254 vs 22 |
| `guethary` | `guéthary` | 22 | accented spelling 200 vs 22 |
| `beneficiaires` | `bénéficiaire` | 22 | accented spelling 6,776 vs 22 |
| `differer` | `différer` | 22 | accented spelling 9,187 vs 22 |
| `trouverent` | `trouver` | 22 | accented spelling 376 vs 22 |
| `indiquees` | `indiquer` | 22 | accented spelling 3,332 vs 22 |
| `proposee` | `proposer` | 21 | accented spelling 12,640 vs 21 |
| `destresser` | `déstresser` | 21 | accented spelling 320 vs 21 |
| `etasunien` | `étasunien` | 21 | accented spelling 867 vs 21 |
| `coequipier` | `coéquipier` | 21 | accented spelling 5,053 vs 21 |
| `adoree` | `adorer` | 21 | accented spelling 673 vs 21 |
| `popularite` | `popularité` | 21 | accented spelling 10,891 vs 21 |
| `vertebral` | `vertébral` | 21 | accented spelling 2,367 vs 21 |
| `alienation` | `aliénation` | 21 | accented spelling 1,696 vs 21 |
| `cerbere` | `cerbère` | 21 | accented spelling 495 vs 21 |
| `moet` | `moët` | 21 | accented spelling 344 vs 21 |
| `lenotre` | `lenôtre` | 21 | accented spelling 266 vs 21 |
| `aparte` | `aparté` | 21 | accented spelling 668 vs 21 |
| `therapies` | `thérapie` | 21 | accented spelling 2,229 vs 21 |
| `devier` | `dévier` | 21 | accented spelling 1,734 vs 21 |
| `omnipresent` | `omniprésent` | 21 | accented spelling 3,819 vs 21 |
| `persuadee` | `persuader` | 21 | accented spelling 1,069 vs 21 |
| `communement` | `communément` | 21 | accented spelling 5,917 vs 21 |
| `vulnerable` | `vulnérable` | 21 | accented spelling 7,618 vs 21 |
| `percoit` | `percevoir` | 21 | accented spelling 2,282 vs 21 |
| `telefilm` | `téléfilm` | 21 | accented spelling 2,169 vs 21 |
| `escarpe` | `escarpé` | 21 | accented spelling 866 vs 21 |
| `equeuter` | `équeuter` | 21 | accented spelling 439 vs 21 |
| `integraux` | `intégral` | 21 | accented spelling 210 vs 21 |
| `feraud` | `féraud` | 21 | accented spelling 186 vs 21 |
| `meditel` | `méditel` | 21 | accented spelling 148 vs 21 |
| `mecanismes` | `mécanisme` | 21 | accented spelling 8,124 vs 21 |
| `inspiree` | `inspirer` | 21 | accented spelling 5,875 vs 21 |
| `geopolitique` | `géopolitique` | 21 | accented spelling 5,653 vs 21 |
| `prealables` | `préalable` | 21 | accented spelling 1,951 vs 21 |
| `flanerie` | `flânerie` | 21 | accented spelling 589 vs 21 |
| `deportes` | `déporter` | 21 | accented spelling 938 vs 21 |
| `depassant` | `dépasser` | 21 | accented spelling 2,797 vs 21 |
| `gueant` | `guéant` | 21 | accented spelling 2,048 vs 21 |
| `pasteque` | `pastèque` | 21 | accented spelling 2,139 vs 21 |
| `etriers` | `étrier` | 21 | accented spelling 526 vs 21 |
| `videotron` | `vidéotron` | 21 | accented spelling 662 vs 21 |
| `agreee` | `agréer` | 21 | accented spelling 1,892 vs 21 |
| `facheux` | `fâcheux` | 21 | accented spelling 1,134 vs 21 |
| `degradation` | `dégradation` | 21 | accented spelling 11,634 vs 21 |
| `renforcee` | `renforcer` | 21 | accented spelling 4,374 vs 21 |
| `hehehe` | `héhéhé` | 21 | accented spelling 194 vs 21 |
| `geoportail` | `géoportail` | 21 | accented spelling 515 vs 21 |
| `cernes` | `cerner` | 21 | accented spelling 193 vs 21 |
| `amerindien` | `amérindien` | 21 | accented spelling 1,991 vs 21 |
| `prevoyez` | `prévoir` | 21 | accented spelling 3,505 vs 21 |
| `senechal` | `sénéchal` | 21 | accented spelling 392 vs 21 |
| `arrets` | `arrêt` | 21 | accented spelling 4,444 vs 21 |
| `methane` | `méthane` | 21 | accented spelling 2,008 vs 21 |
| `transferez` | `transférer` | 21 | accented spelling 796 vs 21 |
| `taiwanaise` | `taïwanais` | 21 | accented spelling 231 vs 21 |
| `reponde` | `répondre` | 21 | accented spelling 1,258 vs 21 |
| `ecumer` | `écumer` | 21 | accented spelling 835 vs 21 |
| `methotrexate` | `méthotrexate` | 21 | accented spelling 274 vs 21 |
| `decevoir` | `décevoir` | 21 | accented spelling 3,045 vs 21 |
| `rejouir` | `réjouir` | 21 | accented spelling 4,514 vs 21 |
| `echalotte` | `échalote` | 21 | accented spelling 311 vs 21 |
| `maat` | `maât` | 21 | accented spelling 126 vs 21 |
| `defendent` | `défendre` | 21 | accented spelling 1,379 vs 21 |
| `cheneau` | `chéneau` | 21 | accented spelling 205 vs 21 |
| `corticoide` | `corticoïde` | 21 | accented spelling 545 vs 21 |
| `negliger` | `négliger` | 21 | accented spelling 9,779 vs 21 |
| `depressif` | `dépressif` | 21 | accented spelling 2,426 vs 21 |
| `impedance` | `impédance` | 21 | accented spelling 1,119 vs 21 |
| `echauffer` | `échauffer` | 21 | accented spelling 593 vs 21 |
| `pretent` | `prêter` | 21 | accented spelling 1,049 vs 21 |
| `betail` | `bétail` | 21 | accented spelling 3,969 vs 21 |
| `heresie` | `hérésie` | 21 | accented spelling 1,752 vs 21 |
| `dependre` | `dépendre` | 21 | accented spelling 33,173 vs 21 |
| `decorum` | `décorum` | 21 | accented spelling 204 vs 21 |
| `electrostatique` | `électrostatique` | 21 | accented spelling 676 vs 21 |
| `zeros` | `zéro` | 21 | accented spelling 304 vs 21 |
| `epouvantail` | `épouvantail` | 21 | accented spelling 949 vs 21 |
| `eprise` | `épris` | 21 | accented spelling 197 vs 21 |
| `precisions` | `précision` | 21 | accented spelling 5,199 vs 21 |
| `goeland` | `goéland` | 21 | accented spelling 623 vs 21 |
| `seche-cheveux` | `sèche-cheveux` | 21 | accented spelling 6,818 vs 21 |
| `confere` | `conférer` | 21 | accented spelling 4,555 vs 21 |
| `gemenos` | `gémenos` | 21 | accented spelling 242 vs 21 |
| `baikal` | `baïkal` | 21 | accented spelling 158 vs 21 |
| `maimonide` | `maïmonide` | 21 | accented spelling 132 vs 21 |
| `assistees` | `assister` | 21 | accented spelling 241 vs 21 |
| `refugier` | `réfugier` | 21 | accented spelling 752 vs 21 |
| `lucon` | `luçon` | 21 | accented spelling 330 vs 21 |
| `decollement` | `décollement` | 21 | accented spelling 767 vs 21 |
| `inference` | `inférence` | 21 | accented spelling 416 vs 21 |
| `telex` | `télex` | 21 | accented spelling 128 vs 21 |
| `solidarites` | `solidarité` | 21 | accented spelling 1,706 vs 21 |
| `mortalite` | `mortalité` | 21 | accented spelling 7,360 vs 21 |
| `lineaires` | `linéaire` | 21 | accented spelling 1,545 vs 21 |
| `geothermie` | `géothermie` | 21 | accented spelling 1,668 vs 21 |
| `etablissementsplus` | `établissement` | 21 | accented spelling 162 vs 21 |
| `methanisation` | `méthanisation` | 21 | accented spelling 1,293 vs 21 |
| `hesitent` | `hésiter` | 21 | accented spelling 2,299 vs 21 |
| `inepuisable` | `inépuisable` | 21 | accented spelling 1,917 vs 21 |
| `bouake` | `bouaké` | 21 | accented spelling 546 vs 21 |
| `caracterise` | `caractériser` | 20 | accented spelling 4,227 vs 20 |
| `embuche` | `embûche` | 20 | accented spelling 1,017 vs 20 |
| `elles-meme` | `elles-mêmes` | 20 | accented spelling 346 vs 20 |
| `reac` | `réac` | 20 | accented spelling 498 vs 20 |
| `reflecteur` | `réflecteur` | 20 | accented spelling 1,193 vs 20 |
| `detestent` | `détester` | 20 | accented spelling 699 vs 20 |
| `pedagogue` | `pédagogue` | 20 | accented spelling 2,805 vs 20 |
| `cauderan` | `caudéran` | 20 | accented spelling 130 vs 20 |
| `apprehension` | `appréhension` | 20 | accented spelling 3,340 vs 20 |
| `pokedex` | `pokédex` | 20 | accented spelling 268 vs 20 |
| `attenuer` | `atténuer` | 20 | accented spelling 8,427 vs 20 |
| `recoive` | `recevoir` | 20 | accented spelling 582 vs 20 |
| `rechauffe` | `réchauffer` | 20 | accented spelling 1,571 vs 20 |
| `tregor` | `trégor` | 20 | accented spelling 250 vs 20 |
| `redactionnel` | `rédactionnel` | 20 | accented spelling 2,341 vs 20 |
| `videoclip` | `vidéoclip` | 20 | accented spelling 502 vs 20 |
| `disposee` | `disposé` | 20 | accented spelling 656 vs 20 |
| `supplements` | `supplément` | 20 | accented spelling 2,541 vs 20 |
| `abusee` | `abuser` | 20 | accented spelling 178 vs 20 |
| `retinol` | `rétinol` | 20 | accented spelling 319 vs 20 |
| `petain` | `pétain` | 20 | accented spelling 1,599 vs 20 |
| `enneagramme` | `ennéagramme` | 20 | accented spelling 607 vs 20 |
| `possibilte` | `possibilité` | 20 | accented spelling 177 vs 20 |
| `brassiere` | `brassière` | 20 | accented spelling 1,367 vs 20 |
| `benabar` | `bénabar` | 20 | accented spelling 204 vs 20 |
| `vehiculee` | `véhiculer` | 20 | accented spelling 374 vs 20 |
| `entrecote` | `entrecôte` | 20 | accented spelling 571 vs 20 |
| `energisante` | `énergisant` | 20 | accented spelling 255 vs 20 |
| `tisseo` | `tisséo` | 20 | accented spelling 166 vs 20 |
| `chateaugiron` | `châteaugiron` | 20 | accented spelling 144 vs 20 |
| `eviction` | `éviction` | 20 | accented spelling 1,868 vs 20 |
| `abecedaire` | `abécédaire` | 20 | accented spelling 1,139 vs 20 |
| `metalique` | `métallique` | 20 | accented spelling 200 vs 20 |
| `resurgence` | `résurgence` | 20 | accented spelling 1,234 vs 20 |
| `chateauguay` | `châteauguay` | 20 | accented spelling 422 vs 20 |
| `peridot` | `péridot` | 20 | accented spelling 179 vs 20 |
| `incapacite` | `incapacité` | 20 | accented spelling 9,760 vs 20 |
| `coupee` | `couper` | 20 | accented spelling 3,156 vs 20 |
| `desherbage` | `désherbage` | 20 | accented spelling 1,162 vs 20 |
| `precipiter` | `précipiter` | 20 | accented spelling 3,012 vs 20 |
| `detacher` | `détacher` | 20 | accented spelling 5,261 vs 20 |
| `houphouet` | `houphouët` | 20 | accented spelling 204 vs 20 |
| `helicoptere` | `hélicoptère` | 20 | accented spelling 9,263 vs 20 |
| `feroce` | `féroce` | 20 | accented spelling 3,671 vs 20 |
| `georgienne` | `géorgien` | 20 | accented spelling 248 vs 20 |
| `agilite` | `agilité` | 20 | accented spelling 4,358 vs 20 |
| `adoptees` | `adopter` | 20 | accented spelling 1,938 vs 20 |
| `legalite` | `légalité` | 20 | accented spelling 4,539 vs 20 |
| `venal` | `vénal` | 20 | accented spelling 501 vs 20 |
| `controlable` | `contrôlable` | 20 | accented spelling 685 vs 20 |
| `biomecanique` | `biomécanique` | 20 | accented spelling 767 vs 20 |
| `careme` | `carême` | 20 | accented spelling 2,559 vs 20 |
| `prevois` | `prévoir` | 20 | accented spelling 713 vs 20 |
| `entraineurs` | `entraîneur` | 20 | accented spelling 1,991 vs 20 |
| `reinstallation` | `réinstallation` | 20 | accented spelling 1,444 vs 20 |
| `eclatez` | `éclater` | 20 | accented spelling 109 vs 20 |
| `infecte` | `infecter` | 20 | accented spelling 1,065 vs 20 |
| `venerable` | `vénérable` | 20 | accented spelling 2,046 vs 20 |
| `suplementaire` | `supplémentaire` | 20 | accented spelling 155 vs 20 |
| `bucherons` | `bûcheron` | 20 | accented spelling 260 vs 20 |
| `antechrist` | `antéchrist` | 20 | accented spelling 537 vs 20 |
| `pronant` | `prôner` | 20 | accented spelling 536 vs 20 |
| `visiere` | `visière` | 20 | accented spelling 1,927 vs 20 |
| `bienetre` | `bien-être` | 20 | accented spelling 260 vs 20 |
| `reagi` | `réagir` | 20 | accented spelling 3,330 vs 20 |
| `eloignement` | `éloignement` | 20 | accented spelling 3,262 vs 20 |
| `rabacher` | `rabâcher` | 20 | accented spelling 316 vs 20 |
| `baviere` | `bavière` | 20 | accented spelling 2,011 vs 20 |
| `koweit` | `koweït` | 20 | accented spelling 1,426 vs 20 |
| `pecho` | `pécho` | 20 | accented spelling 236 vs 20 |
| `carres` | `carré` | 20 | accented spelling 7,989 vs 20 |
| `appercu` | `aperçu` | 20 | accented spelling 227 vs 20 |
| `jaunatre` | `jaunâtre` | 20 | accented spelling 1,073 vs 20 |
| `presidents` | `président` | 20 | accented spelling 4,461 vs 20 |
| `esperent` | `espérer` | 20 | accented spelling 2,118 vs 20 |
| `degroupage` | `dégroupage` | 20 | accented spelling 537 vs 20 |
| `haissent` | `haïr` | 20 | accented spelling 225 vs 20 |
| `triphase` | `triphasé` | 20 | accented spelling 1,129 vs 20 |
| `hotel-restaurant` | `hôtel-restaurant` | 20 | accented spelling 585 vs 20 |
| `vulnerabilite` | `vulnérabilité` | 20 | accented spelling 6,820 vs 20 |
| `patisser` | `pâtisser` | 20 | accented spelling 425 vs 20 |
| `delices` | `délice` | 20 | accented spelling 2,001 vs 20 |
| `empechant` | `empêcher` | 20 | accented spelling 2,159 vs 20 |
| `philemon` | `philémon` | 20 | accented spelling 166 vs 20 |
| `alleno` | `alléno` | 20 | accented spelling 106 vs 20 |
| `electriquement` | `électriquement` | 20 | accented spelling 1,134 vs 20 |
| `equivaut` | `équivaloir` | 20 | accented spelling 2,092 vs 20 |
| `electrolyte` | `électrolyte` | 20 | accented spelling 690 vs 20 |
| `initiee` | `initier` | 20 | accented spelling 2,068 vs 20 |
| `considerent` | `considérer` | 20 | accented spelling 3,958 vs 20 |
| `policiere` | `policier` | 20 | accented spelling 3,522 vs 20 |
| `mathematicien` | `mathématicien` | 20 | accented spelling 2,145 vs 20 |
| `persecution` | `persécution` | 20 | accented spelling 3,186 vs 20 |
| `voliere` | `volière` | 20 | accented spelling 811 vs 20 |
| `keynesien` | `keynésien` | 20 | accented spelling 295 vs 20 |
| `intensement` | `intensément` | 20 | accented spelling 3,246 vs 20 |
| `fideliser` | `fidéliser` | 20 | accented spelling 4,761 vs 20 |
| `sejourner` | `séjourner` | 20 | accented spelling 11,361 vs 20 |
| `precaire` | `précaire` | 20 | accented spelling 5,090 vs 20 |
| `monetaires` | `monétaire` | 20 | accented spelling 1,569 vs 20 |
| `bebes` | `bébé` | 20 | accented spelling 9,971 vs 20 |
| `aglae` | `aglaé` | 20 | accented spelling 148 vs 20 |
| `eleveuse` | `éleveur` | 20 | accented spelling 184 vs 20 |
| `operatrice` | `opérateur` | 20 | accented spelling 247 vs 20 |
| `negresse` | `négresse` | 20 | accented spelling 155 vs 20 |
| `cybele` | `cybèle` | 20 | accented spelling 312 vs 20 |
| `deletion` | `délétion` | 20 | accented spelling 108 vs 20 |
| `levonorgestrel` | `lévonorgestrel` | 20 | accented spelling 118 vs 20 |
| `chateaulin` | `châteaulin` | 20 | accented spelling 170 vs 20 |
| `socio-educatif` | `socio-éducatif` | 20 | accented spelling 444 vs 20 |
| `regissant` | `régir` | 20 | accented spelling 1,579 vs 20 |
| `penien` | `pénien` | 20 | accented spelling 201 vs 20 |
| `pedicure-podologue` | `pédicure-podologue` | 20 | accented spelling 127 vs 20 |
| `approchee` | `approcher` | 20 | accented spelling 211 vs 20 |
| `armenie` | `arménie` | 19 | accented spelling 2,972 vs 19 |
| `frolement` | `frôlement` | 19 | accented spelling 112 vs 19 |
| `quere` | `quéré` | 19 | accented spelling 204 vs 19 |
| `attenue` | `atténuer` | 19 | accented spelling 1,218 vs 19 |
| `frole` | `frôler` | 19 | accented spelling 999 vs 19 |
| `epatant` | `épatant` | 19 | accented spelling 999 vs 19 |
| `medicinale` | `médicinal` | 19 | accented spelling 458 vs 19 |
| `lerins` | `lérins` | 19 | accented spelling 242 vs 19 |
| `predilection` | `prédilection` | 19 | accented spelling 4,721 vs 19 |
| `detriment` | `détriment` | 19 | accented spelling 8,601 vs 19 |
| `basees` | `baser` | 19 | accented spelling 3,987 vs 19 |
| `affuteur` | `affûteur` | 19 | accented spelling 169 vs 19 |
| `considerez` | `considérer` | 19 | accented spelling 1,443 vs 19 |
| `brize` | `brizé` | 19 | accented spelling 100 vs 19 |
| `thevenin` | `thévenin` | 19 | accented spelling 127 vs 19 |
| `macrame` | `macramé` | 19 | accented spelling 871 vs 19 |
| `precipitation` | `précipitation` | 19 | accented spelling 4,725 vs 19 |
| `belle-mere` | `belle-mère` | 19 | accented spelling 2,469 vs 19 |
| `eclisse` | `éclisse` | 19 | accented spelling 128 vs 19 |
| `deconseiller` | `déconseiller` | 19 | accented spelling 5,187 vs 19 |
| `sepaq` | `sépaq` | 19 | accented spelling 98 vs 19 |
| `athletique` | `athlétique` | 19 | accented spelling 1,806 vs 19 |
| `thes` | `thé` | 19 | accented spelling 2,348 vs 19 |
| `meridional` | `méridional` | 19 | accented spelling 1,927 vs 19 |
| `appater` | `appâter` | 19 | accented spelling 424 vs 19 |
| `kilometrique` | `kilométrique` | 19 | accented spelling 1,174 vs 19 |
| `crument` | `crûment` | 19 | accented spelling 228 vs 19 |
| `pentecote` | `pentecôte` | 19 | accented spelling 2,507 vs 19 |
| `teheran` | `téhéran` | 19 | accented spelling 4,276 vs 19 |
| `evaporation` | `évaporation` | 19 | accented spelling 2,150 vs 19 |
| `achevee` | `achever` | 19 | accented spelling 1,527 vs 19 |
| `ebouillanter` | `ébouillanter` | 19 | accented spelling 268 vs 19 |
| `nazare` | `nazaré` | 19 | accented spelling 172 vs 19 |
| `allegation` | `allégation` | 19 | accented spelling 2,623 vs 19 |
| `imperative` | `impératif` | 19 | accented spelling 559 vs 19 |
| `differen` | `différent` | 19 | accented spelling 107 vs 19 |
| `evry-courcouronnes` | `évry-courcouronnes` | 19 | accented spelling 100 vs 19 |
| `prevenez` | `prévenir` | 19 | accented spelling 738 vs 19 |
| `irrevocable` | `irrévocable` | 19 | accented spelling 1,184 vs 19 |
| `patisson` | `pâtisson` | 19 | accented spelling 172 vs 19 |
| `hypothecaire` | `hypothécaire` | 19 | accented spelling 4,437 vs 19 |
| `evoquez` | `évoquer` | 19 | accented spelling 364 vs 19 |
| `majeste` | `majesté` | 19 | accented spelling 4,837 vs 19 |
| `mauleon` | `mauléon` | 19 | accented spelling 262 vs 19 |
| `cine-club` | `ciné-club` | 19 | accented spelling 365 vs 19 |
| `navre` | `navré` | 19 | accented spelling 587 vs 19 |
| `depit` | `dépit` | 19 | accented spelling 12,278 vs 19 |
| `bacher` | `bâcher` | 19 | accented spelling 139 vs 19 |
| `leognan` | `léognan` | 19 | accented spelling 192 vs 19 |
| `bisphenol` | `bisphénol` | 19 | accented spelling 889 vs 19 |
| `competiteur` | `compétiteur` | 19 | accented spelling 1,921 vs 19 |
| `murissent` | `mûrir` | 19 | accented spelling 157 vs 19 |
| `capre` | `câpre` | 19 | accented spelling 563 vs 19 |
| `organisees` | `organiser` | 19 | accented spelling 7,191 vs 19 |
| `geraniol` | `géraniol` | 19 | accented spelling 109 vs 19 |
| `laniere` | `lanière` | 19 | accented spelling 2,695 vs 19 |
| `recentes` | `récent` | 19 | accented spelling 8,389 vs 19 |
| `mefiance` | `méfiance` | 19 | accented spelling 3,584 vs 19 |
| `demontable` | `démontable` | 19 | accented spelling 1,824 vs 19 |
| `onereux` | `onéreux` | 19 | accented spelling 5,673 vs 19 |
| `metaphore` | `métaphore` | 19 | accented spelling 3,907 vs 19 |
| `eradication` | `éradication` | 19 | accented spelling 1,846 vs 19 |
| `patre` | `pâtre` | 19 | accented spelling 231 vs 19 |
| `bagneres` | `bagnères` | 19 | accented spelling 250 vs 19 |
| `depaysement` | `dépaysement` | 19 | accented spelling 2,886 vs 19 |
| `bome` | `bôme` | 19 | accented spelling 190 vs 19 |
| `proner` | `prôner` | 19 | accented spelling 4,528 vs 19 |
| `ecoutent` | `écouter` | 19 | accented spelling 1,233 vs 19 |
| `pedophile` | `pédophile` | 19 | accented spelling 1,775 vs 19 |
| `geante` | `géant` | 19 | accented spelling 1,990 vs 19 |
| `cotoyant` | `côtoyer` | 19 | accented spelling 147 vs 19 |
| `destabilisation` | `déstabilisation` | 19 | accented spelling 1,377 vs 19 |
| `rez-de-chaussee` | `rez-de-chaussée` | 19 | accented spelling 8,816 vs 19 |
| `bruyeres` | `bruyère` | 19 | accented spelling 502 vs 19 |
| `vetiver` | `vétiver` | 19 | accented spelling 367 vs 19 |
| `ecoutes` | `écouter` | 19 | accented spelling 2,192 vs 19 |
| `ocea` | `océane` | 19 | accented spelling 96 vs 19 |
| `prechauffage` | `préchauffage` | 19 | accented spelling 765 vs 19 |
| `preconise` | `préconiser` | 19 | accented spelling 3,157 vs 19 |
| `realisme` | `réalisme` | 19 | accented spelling 5,915 vs 19 |
| `reductions` | `réduction` | 19 | accented spelling 7,934 vs 19 |
| `circe` | `circé` | 19 | accented spelling 202 vs 19 |
| `amneville` | `amnéville` | 19 | accented spelling 300 vs 19 |
| `lechage` | `léchage` | 19 | accented spelling 295 vs 19 |
| `grossierement` | `grossièrement` | 19 | accented spelling 4,402 vs 19 |
| `decris` | `décrire` | 19 | accented spelling 652 vs 19 |
| `maree` | `marée` | 19 | accented spelling 5,450 vs 19 |
| `generalite` | `généralité` | 19 | accented spelling 2,133 vs 19 |
| `resolus` | `résoudre` | 19 | accented spelling 1,356 vs 19 |
| `nathanael` | `nathanaël` | 19 | accented spelling 310 vs 19 |
| `meteorite` | `météorite` | 19 | accented spelling 1,571 vs 19 |
| `jardiniere` | `jardinier` | 19 | accented spelling 864 vs 19 |
| `etatique` | `étatique` | 19 | accented spelling 2,867 vs 19 |
| `diclofenac` | `diclofénac` | 19 | accented spelling 124 vs 19 |
| `rafraichir` | `rafraîchir` | 19 | accented spelling 5,402 vs 19 |
| `teleassistance` | `téléassistance` | 19 | accented spelling 752 vs 19 |
| `sorbetiere` | `sorbetière` | 19 | accented spelling 977 vs 19 |
| `integrateur` | `intégrateur` | 19 | accented spelling 2,161 vs 19 |
| `delirer` | `délirer` | 19 | accented spelling 679 vs 19 |
| `achetee` | `acheter` | 19 | accented spelling 2,339 vs 19 |
| `repertorier` | `répertorier` | 19 | accented spelling 6,546 vs 19 |
| `emigration` | `émigration` | 19 | accented spelling 1,700 vs 19 |
| `crepiere` | `crêpière` | 19 | accented spelling 457 vs 19 |
| `pamoison` | `pâmoison` | 19 | accented spelling 104 vs 19 |
| `belzebuth` | `belzébuth` | 19 | accented spelling 96 vs 19 |
| `lefebure` | `lefébure` | 19 | accented spelling 116 vs 19 |
| `guerit` | `guérir` | 19 | accented spelling 966 vs 19 |
| `fraiches` | `frais` | 19 | accented spelling 4,751 vs 19 |
| `halterophilie` | `haltérophilie` | 19 | accented spelling 706 vs 19 |

### Possible second spellings, not yet reviewed: 282

Kept lemmas that differ only in accents, hyphens or spaces. Merge the rarer spelling, or mark it `keep` when it is a word of its own.

- `de` / `dé`
- `la` / `là`
- `sur` / `sûr`
- `des` / `dès`
- `ou` / `où`
- `votre` / `vôtre`
- `mais` / `maïs`
- `même` / `mème` / `mémé`
- `quelque` / `quel que`
- `monde` / `mondé`
- `groupe` / `groupé`
- `jeune` / `jeûne`
- `recherche` / `recherché`
- `image` / `imagé`
- `côté` / `côte` / `cote` / `coté`
- `type` / `typé`
- `membre` / `membré`
- `marché` / `marche`
- `code` / `codé`
- `risque` / `risqué`
- `mètre` / `métré`
- `force` / `forcé`
- `autour de` / `au tour de`
- `envie` / `en vie`
- `lettre` / `lettré`
- `style` / `stylé`
- `élève` / `élevé`
- `gamme` / `gammé`
- `endroit` / `en droit`
- `abord` / `à bord`
- `avantage` / `avantagé`
- `âge` / `âgé`
- `double` / `doublé`
- `structure` / `structuré`
- `usage` / `usagé`
- `chiffre` / `chiffré`
- `police` / `policé`
- `pâte` / `pâté`
- `prise` / `prisé`
- `plante` / `planté`
- `millimètre` / `millimétré`
- `peuple` / `peuplé`
- `mur` / `mûr`
- `avenir` / `à venir`
- `e-mail` / `émail`
- `couple` / `couplé`
- `démarche` / `démarché`
- `limite` / `limité`
- `ouvrage` / `ouvragé`
- `rose` / `rosé`
- `outre` / `outré`
- `sucre` / `sucré`
- `fenêtre` / `fenêtré`
- `norme` / `normé`
- `étoile` / `étoilé`
- `chine` / `chiné`
- `arrière` / `arriéré`
- `passé` / `passe`
- `tâche` / `tache`
- `réserve` / `réservé`
- `retraite` / `retraité`
- `paysage` / `paysagé`
- `enjeu` / `en jeu`
- `orange` / `orangé`
- `couche` / `couché`
- `poche` / `poché`
- `désigner` / `designer`
- `ferme` / `fermé`
- `beurre` / `beurré`
- `barre` / `barré`
- `partage` / `partagé`
- `trouble` / `troublé`
- `masque` / `masqué`
- `manque` / `manqué`
- `poudre` / `poudré`
- `diplôme` / `diplômé`
- `phrase` / `phrasé`
- `glace` / `glacé`
- `en cours` / `en-cours`
- `trace` / `tracé`
- `séparer` / `se parer`
- `branche` / `branché`
- `menace` / `menacé`
- `répartir` / `repartir`
- `vitamine` / `vitaminé`
- `grille` / `grillé`
- `chasse` / `châsse`
- `perle` / `perlé`
- `détaillé` / `de taille`
- `muscle` / `musclé`
- `boucle` / `bouclé`
- `protéine` / `protéiné`
- `costume` / `costumé`
- `lame` / `lamé`
- `aile` / `ailé`
- `épice` / `épicé`
- `carbone` / `carboné`
- `remarque` / `remarqué`
- `intégré` / `intègre`
- `aise` / `aisé`
- `corse` / `corsé`
- `souffle` / `soufflé`
- `sale` / `salé`
- `onde` / `ondé`
- `vanille` / `vanillé`
- `franchise` / `franchisé`
- `drogue` / `drogué`
- `fatigue` / `fatigué`
- `médaille` / `médaillé`
- `cuivre` / `cuivré`
- `fortune` / `fortuné`
- `piège` / `piégé`
- `flamme` / `flammé`
- `sublime` / `sublimé`
- `aîné` / `aine`
- `bombe` / `bombé`
- `borne` / `borné`
- `vinaigre` / `vinaigré`
- `demeure` / `demeuré`
- `silicone` / `siliconé`
- `nuance` / `nuancé`
- `serré` / `serre`
- `mature` / `mâture` / `maturé`
- `pêcheur` / `pécheur`
- `péché` / `pêche`
- `divorce` / `divorcé`
- `chrome` / `chromé`
- `balise` / `balisé`
- `mat` / `mât`
- `cure` / `curé`
- `triple` / `triplé`
- `quoique` / `quoi que`
- `bronze` / `bronzé`
- `marbre` / `marbré`
- `grade` / `gradé`
- `dalle` / `dallé`
- `sinistre` / `sinistré`
- `comte` / `comté`
- `ride` / `ridé`
- `cheville` / `chevillé`
- `épuré` / `épure`
- `facette` / `facetté`
- `gène` / `gêne` / `gêné`
- `pêcher` / `pécher`
- `isolement` / `isolément`
- `veine` / `veiné`
- `cendre` / `cendré`
- `attache` / `attaché`
- `fantasme` / `fantasmé`
- `fosse` / `fossé`
- `palme` / `palmé`
- `lamelle` / `lamellé`
- `râpé` / `râpe`
- `spirale` / `spiralé`
- `brioche` / `brioché`
- `recréer` / `récréer`
- `déséquilibre` / `déséquilibré`
- `fouille` / `fouillé`
- `gomme` / `gommé`
- `controversé` / `controverse`
- `laqué` / `laque`
- `en-tête` / `en tête` / `entêté`
- `crête` / `crète`
- `par-dessus` / `pardessus`
- `hydrogène` / `hydrogéné`
- `relève` / `relevé`
- `feutre` / `feutré`
- `aquarelle` / `aquarellé`
- `colon` / `côlon`
- `pique` / `piqué`
- `déformation` / `de formation`
- `soude` / `soudé`
- `soul` / `soûl`
- `par terre` / `parterre`
- `frange` / `frangé`
- `haché` / `hache`
- `granulé` / `granule`
- `paume` / `paumé`
- `lustre` / `lustré`
- `dispute` / `disputé`
- `trempé` / `trempe`
- `surcharge` / `surchargé`
- `voûte` / `voûté`
- `chlore` / `chloré`
- `brise` / `brisé`
- `malte` / `malté`
- `azote` / `azoté`
- `ambre` / `ambré`
- `stéréotype` / `stéréotypé`
- `ombragé` / `ombrage`
- `naufrage` / `naufragé`
- `prêteur` / `préteur`
- `oxyde` / `oxydé`
- `sacrement` / `sacrément`
- `étoffe` / `étoffé`
- `posé` / `pose`
- `gaine` / `gainé`
- `larve` / `larvé`
- `ménopause` / `ménopausé`
- `frise` / `frisé`
- `tacher` / `tâcher`
- `verge` / `vergé`
- `denier` / `dénier`
- `ulcère` / `ulcéré`
- `bitume` / `bitumé`
- `sigle` / `siglé`
- `démesuré` / `démesure`
- `soufre` / `soufré`
- `surchauffe` / `surchauffé`
- `cintre` / `cintré`
- `nacre` / `nacré`
- `bondé` / `bonde`
- `praliné` / `praline`
- `ruse` / `rusé`
- `carie` / `carié`
- `libellé` / `libelle`
- `braise` / `braisé`
- `en herbe` / `enherbé`
- `indigne` / `indigné`
- `zèle` / `zélé`
- `came` / `camé`
- `iode` / `iodé`
- `voile` / `voilé`
- `tourmente` / `tourmenté`
- `enclave` / `enclavé`
- `dauphine` / `dauphiné`
- `rôder` / `roder`
- `compresse` / `compressé`
- `panache` / `panaché`
- `déprime` / `déprimé`
- `lobe` / `lobé`
- `quadruple` / `quadruplé`
- `moulure` / `mouluré`
- `vertèbre` / `vertébré`
- `surtaxé` / `surtaxe`
- `ouate` / `ouaté`
- `baraque` / `baraqué`
- `cagoule` / `cagoulé`
- `chronomètre` / `chronométré`
- `alvéole` / `alvéolé`
- `givre` / `givré`
- `offense` / `offensé`
- `coche` / `coché`
- `vétuste` / `vétusté`
- `nervure` / `nervuré`
- `face-à-face` / `face à face`
- `rosace` / `rosacé`
- `quinté` / `quinte`
- `commandite` / `commandité`
- `mélamine` / `mélaminé`
- `vicomte` / `vicomté`
- `taré` / `tare`
- `planque` / `planqué`
- `bidouille` / `bidouillé`
- `névrose` / `névrosé`
- `hâter` / `hater`
- `saccadé` / `saccade`
- `torsade` / `torsadé`
- `hypertrophie` / `hypertrophié`
- `strie` / `strié`
- `infortune` / `infortuné`
- `bêcher` / `bécher`
- `galbe` / `galbé`
- `embrouille` / `embrouillé`
- `cuirassé` / `cuirasse`
- `défonce` / `défoncé`
- `auréole` / `auréolé`
- `chaloupe` / `chaloupé`
- `indiscipliné` / `indiscipline`
- `brême` / `brème`
- `mole` / `môle`
- `radiocommande` / `radiocommandé`
- `mansardé` / `mansarde`
- `pétiole` / `pétiolé`
- `ouatine` / `ouatiné`
- `basané` / `basane`
- `quarté` / `quarte`
- `patenté` / `patente`
- `fripe` / `fripé`
- `quadrillé` / `quadrille`
- `cabossé` / `cabosse`
- `balafré` / `balafre`

### Dropped by 2+ flags: random sample of 0 of 0 in the window

| rank | lemma | flags |
|---:|---|---|

### Single flag, not yet reviewed: 0 (kept until reviewed)


Reviewed decisions applied in the window: 30,670 (keep 14,699, drop 15,971); review merges: 8,920.
