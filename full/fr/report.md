# Review report: fr (full)

- Ranking score: `frequency`; 120,893 candidate lemmas ranked.
- Tokens counted: 315,185,065 in 933,888 documents, 213 shards, 100 dispersion parts.
- Lemma release: `honeyeater_lemma_fr` 1.13.0 (sha256 `5d1a1962dde50a19`); fallback `spacy-list`, units on; honeyeater `bf46e81a5188`.

## Corpus and hygiene

| source | shards | documents | lines kept | tokens | dropped by hygiene |
|---|---|---|---|---|---|
| hplt-v2-fr | 206 | 919,244 | 12,025,601 | 309,098,470 | alpha 440,837, exact_dup 849,581, gap 3,282,386, langid 821,454, length 2,687,544, near_dup 162,313 |
| tatoeba-fra | 7 | 14,644 | 724,499 | 6,086,595 | alpha 97, exact_dup 299, gap 4,293, length 898, near_dup 2,103 |

Japanese-style host tokens (an ending that took its host's lemma): 0. Occurrences not counted (punctuation, a lemma failing the language pattern): 4,800,490. Sentences: 19,506,294.

## Units

Counted occurrences by kind: compound 2,271,790 (0.72%), compound1 2,941,905 (0.93%), construction 9,624,277 (3.05%), phrase 6,219,111 (1.97%), word 294,127,982 (93.32%). A compound replaces its member words (a compound is a word); a phrase or construction counts next to its member words.

| unit type | distinct headwords found | occurrences found |
|---|---|---|
| compound | 6,085 | 5,370,242 |
| construction | 44 | 9,651,357 |
| phrase | 2,052 | 6,222,673 |

### Top compound units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `également` | 217,229 | 142,879 | 113 |
| `vraiment` | 100,829 | 63,166 | 283 |
| `s'agir` | 79,412 | 58,457 | 729 |
| `seulement` | 78,391 | 60,956 | 397 |
| `possibilité` | 57,000 | 44,414 | 574 |
| `se trouver` | 54,573 | 39,685 | 606 |
| `rapidement` | 51,392 | 41,774 | 646 |
| `simplement` | 50,151 | 39,993 | 662 |
| `directement` | 47,749 | 38,883 | 715 |
| `États-Unis` | 42,284 | 26,263 | - |
| `particulièrement` | 39,493 | 33,546 | 884 |
| `facilement` | 38,934 | 31,920 | 899 |
| `actuellement` | 36,445 | 30,683 | 973 |
| `quelque chose` | 36,153 | 26,168 | 984 |
| `uniquement` | 35,151 | 29,183 | 1008 |
| `se rendre` | 33,833 | 27,443 | 1069 |
| `se passer` | 31,371 | 24,821 | 1162 |
| `se retrouver` | 30,074 | 25,758 | 1181 |
| `parfaitement` | 28,011 | 23,729 | 1264 |
| `généralement` | 27,412 | 21,533 | 1285 |
| `finalement` | 27,108 | 22,805 | 1296 |
| `se sentir` | 26,987 | 20,327 | 1306 |
| `gratuitement` | 26,755 | 20,738 | 1316 |
| `tellement` | 25,884 | 20,329 | 1344 |
| `s'inscrire` | 25,827 | 21,720 | 1385 |

### Top construction units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `avoir + participe passé` | 2,656,221 | 523,542 | 15 |
| `être + participe passé (temps composé)` | 1,338,978 | 476,990 | 31 |
| `ne … pas` | 1,335,753 | 398,196 | 30 |
| `pouvoir + infinitif` | 1,094,057 | 393,770 | 36 |
| `être + participe passé (passif)` | 959,034 | 368,184 | 38 |
| `en + participe présent` | 441,860 | 245,322 | 57 |
| `aller + infinitif` | 261,664 | 136,922 | 88 |
| `faire + infinitif` | 248,906 | 154,996 | 98 |
| `il faut + infinitif` | 146,460 | 91,706 | 179 |
| `c'est … qui / c'est … que` | 145,768 | 100,430 | 182 |
| `ne … que` | 137,061 | 94,139 | 195 |
| `ne … plus` | 112,983 | 78,845 | 251 |
| `plus/moins … que` | 96,032 | 70,861 | 320 |
| `ne … aucun` | 85,669 | 62,396 | 353 |
| `ne … rien` | 81,198 | 56,553 | 380 |
| `ne … jamais` | 74,660 | 53,724 | 428 |
| `laisser + infinitif` | 64,559 | 47,072 | 498 |
| `depuis + durée` | 59,073 | 48,899 | 557 |
| `venir de + infinitif` | 51,656 | 40,336 | 641 |
| `commencer à + infinitif` | 38,051 | 30,116 | 923 |
| `il y a + durée` | 35,263 | 25,864 | 1028 |
| `aussi … que` | 22,554 | 19,723 | 1500 |
| `ne … personne` | 22,368 | 17,474 | 1511 |
| `continuer à + infinitif` | 22,098 | 18,809 | 1527 |
| `continuer de + infinitif` | 15,939 | 13,762 | 2029 |

### Top phrase units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `il y a` | 219,361 | 123,482 | 115 |
| `lors de` | 131,088 | 93,557 | 212 |
| `afin de` | 126,347 | 90,983 | 219 |
| `ainsi que` | 117,288 | 88,319 | 235 |
| `un peu` | 114,847 | 75,340 | 242 |
| `grâce à` | 103,604 | 78,133 | 278 |
| `parce que` | 83,806 | 50,688 | 365 |
| `à partir de` | 80,873 | 58,781 | 381 |
| `avant de` | 77,282 | 60,221 | 411 |
| `jusqu'à` | 74,342 | 57,102 | 427 |
| `alors que` | 73,324 | 55,833 | 435 |
| `en effet` | 70,218 | 54,315 | 450 |
| `en détail` | 69,196 | 4,187 | 458 |
| `par exemple` | 67,228 | 48,286 | 474 |
| `près de` | 58,696 | 46,060 | 560 |
| `autour de` | 57,832 | 46,213 | 570 |
| `pour que` | 55,339 | 44,316 | 601 |
| `dans le cadre de` | 49,875 | 37,179 | 668 |
| `auprès de` | 49,418 | 38,193 | 677 |
| `en cas de` | 49,224 | 30,174 | 681 |
| `profiter de quelque chose` | 49,036 | 39,465 | 686 |
| `tel que` | 46,719 | 36,677 | 736 |
| `à travers` | 45,723 | 37,426 | 761 |
| `au sein de` | 42,759 | 32,949 | 804 |
| `avoir besoin de quelque chose` | 41,649 | 32,801 | 830 |

## Co-occurrence (association) table

24,808,182 tokens, 1,907,338 sentences. After merging and dropping items seen fewer than 5 times: 1,207,674 items (unigrams, UPOS votes, n-grams, pairs); 1,066,617 n-grams and pairs scored (n2 318,913, n3 477,840, n4 268,084, p2 1,780). Shipped: 400,000 rows, 7.4 MB gzipped (`fr.cooc.tsv.gz`). Measures and the selection are in README §Co-occurrence.

### Labelling queue: top associated combinations not on the unit list

`fr.cooc-queue.tsv` holds 2,000; the first 50 here.

| # | kind | keys | head | f | docs | PMI min | NPMI min | G2 min | extends listed |
|---|---|---|---|---|---|---|---|---|---|
| 1 | n | `je ne` |  | 47,384 | 15,818 | 4.06 | 0.45 | 193,485 |  |
| 2 | n | `ne avoir pas` |  | 24,645 | 14,116 | 6.17 | 0.62 | 184,206 |  |
| 3 | n | `avoir pas` |  | 33,127 | 17,127 | 3.19 | 0.33 | 94,263 |  |
| 4 | n | `vous pouvoir` |  | 20,971 | 9,405 | 4.31 | 0.42 | 90,720 |  |
| 5 | n | `ne pouvoir pas` |  | 8,914 | 6,104 | 6.00 | 0.52 | 62,619 |  |
| 6 | n | `cliquer sur` |  | 5,739 | 2,063 | 6.80 | 0.56 | 48,520 |  |
| 7 | n | `penser que` |  | 8,378 | 4,886 | 5.05 | 0.44 | 46,643 |  |
| 8 | n | `je penser` |  | 7,142 | 4,019 | 5.04 | 0.43 | 39,122 |  |
| 9 | n | `je penser que` |  | 5,509 | 3,077 | 5.89 | 0.49 | 39,019 |  |
| 10 | n | `je ne avoir` |  | 11,036 | 6,921 | 3.70 | 0.33 | 38,865 |  |
| 11 | n | `je aimer` |  | 7,453 | 4,732 | 4.84 | 0.41 | 38,324 |  |
| 12 | n | `ne vouloir pas` |  | 4,425 | 3,097 | 6.50 | 0.52 | 36,364 |  |
| 13 | n | `être très` |  | 10,969 | 7,599 | 3.42 | 0.31 | 35,321 |  |
| 14 | n | `lire la suite` |  | 2,655 | 632 | 9.81 | 0.74 | 33,010 |  |
| 15 | n | `en france` |  | 5,905 | 3,796 | 4.92 | 0.41 | 31,702 |  |
| 16 | n | `on pouvoir` |  | 6,982 | 4,659 | 4.50 | 0.38 | 31,364 |  |
| 17 | n | `je ne avoir pas` |  | 6,598 | 4,584 | 4.60 | 0.39 | 31,337 |  |
| 18 | n | `de nombreux` |  | 8,193 | 6,159 | 3.26 | 0.28 | 30,007 |  |
| 19 | n | `ne avoir jamais` |  | 3,615 | 2,840 | 6.14 | 0.48 | 27,355 |  |
| 20 | n | `tu ne` |  | 8,362 | 5,326 | 3.39 | 0.29 | 25,213 |  |
| 21 | n | `vous souhaiter` |  | 3,993 | 2,953 | 5.53 | 0.44 | 24,636 |  |
| 22 | n | `vous devoir` |  | 6,530 | 4,092 | 3.95 | 0.33 | 24,557 |  |
| 23 | n | `ne y avoir pas` |  | 3,513 | 2,903 | 5.98 | 0.47 | 24,464 |  |
| 24 | n | `plus grand` |  | 4,491 | 3,706 | 5.14 | 0.41 | 24,178 |  |
| 25 | n | `je aller` |  | 7,270 | 4,924 | 3.56 | 0.30 | 23,577 |  |
| 26 | n | `tom avoir` |  | 7,881 | 3,816 | 3.32 | 0.29 | 23,419 |  |
| 27 | n | `site de rencontre` |  | 1,884 | 112 | 9.56 | 0.70 | 23,194 |  |
| 28 | n | `savoir que` |  | 6,393 | 4,320 | 3.76 | 0.32 | 22,602 |  |
| 29 | n | `sur le site` |  | 3,047 | 2,114 | 6.42 | 0.49 | 22,232 |  |
| 30 | n | `lier à` |  | 3,805 | 2,723 | 4.79 | 0.38 | 21,903 |  |
| 31 | n | `avoir jamais` |  | 4,945 | 3,698 | 4.26 | 0.35 | 21,644 |  |
| 32 | n | `on ne` |  | 6,837 | 5,033 | 3.42 | 0.29 | 20,860 |  |
| 33 | n | `ne vouloir` |  | 5,791 | 3,901 | 3.81 | 0.32 | 20,740 |  |
| 34 | n | `je ne savoir pas` |  | 3,076 | 2,265 | 5.69 | 0.44 | 20,441 |  |
| 35 | n | `link removed` |  | 954 | 160 | 14.42 | 0.98 | 20,287 |  |
| 36 | n | `répondre à` |  | 4,112 | 3,273 | 4.34 | 0.35 | 19,626 |  |
| 37 | n | `ne devoir pas` |  | 2,408 | 1,877 | 6.49 | 0.49 | 19,387 |  |
| 38 | n | `considérer comme` |  | 2,001 | 1,532 | 7.99 | 0.59 | 19,369 |  |
| 39 | n | `type de` |  | 5,915 | 3,922 | 3.06 | 0.25 | 18,922 |  |
| 40 | n | `ne aimer pas` |  | 2,279 | 1,751 | 6.34 | 0.47 | 18,499 |  |
| 41 | n | `elle ne` |  | 6,851 | 4,844 | 3.16 | 0.27 | 18,467 |  |
| 42 | n | `tenir compte pour améliorer` |  | 1,183 | 466 | 11.15 | 0.78 | 18,418 |  |
| 43 | n | `avoir dire` |  | 6,496 | 4,228 | 3.21 | 0.27 | 18,319 |  |
| 44 | n | `twitter en tenir compte` |  | 1,183 | 466 | 11.06 | 0.77 | 18,257 |  |
| 45 | n | `boîte automatique` |  | 1,297 | 11 | 11.00 | 0.77 | 18,211 |  |
| 46 | n | `avoir déjà` |  | 4,322 | 3,514 | 4.14 | 0.33 | 18,082 |  |
| 47 | n | `croire que` |  | 3,422 | 2,565 | 4.83 | 0.38 | 17,691 |  |
| 48 | n | `ne aller pas` |  | 2,140 | 1,713 | 6.39 | 0.47 | 17,627 |  |
| 49 | n | `pas encore` |  | 3,826 | 3,015 | 4.45 | 0.35 | 17,017 |  |
| 50 | n | `vous permettre de` |  | 3,897 | 2,738 | 3.50 | 0.28 | 16,838 | permettre de + infinitif |

### Verb pairs in the queue

| keys | head | f | docs | PMI | NPMI | G2 |
|---|---|---|---|---|---|---|
| `afficher se` | `` | 1,179 | 726 | 6.65 | 0.46 | 8,793 |
| `contacter se` | `` | 913 | 787 | 6.61 | 0.45 | 6,751 |
| `composer se` | `` | 503 | 442 | 6.28 | 0.40 | 3,469 |
| `séparer se` | `` | 288 | 262 | 6.75 | 0.41 | 2,192 |
| `réserver se` | `` | 375 | 230 | 5.43 | 0.34 | 2,123 |
| `donner se` | `` | 593 | 529 | 3.85 | 0.25 | 2,078 |
| `proposer se` | `` | 508 | 476 | 4.16 | 0.27 | 1,986 |
| `caractériser se` | `` | 208 | 182 | 7.27 | 0.43 | 1,753 |
| `risquer se` | `` | 250 | 226 | 6.18 | 0.37 | 1,687 |
| `conseiller se` | `` | 300 | 270 | 5.13 | 0.31 | 1,573 |
| `libérer se` | `` | 204 | 178 | 6.31 | 0.37 | 1,415 |
| `décliner se` | `` | 164 | 154 | 7.29 | 0.42 | 1,387 |
| `allumer se` | `` | 198 | 139 | 6.28 | 0.37 | 1,365 |

## Rank shifts against the live snapshot (`reference/lemmas/fr.json`)

_No live snapshot to compare with._

## Ported frequer checks

### Form-ratio outliers (640)

A surface form far more frequent than the lemma's median form.

| rank | lemma | freq | detail |
|---|---|---|---|
| 1 | `de` | 25,436,507 | median form 416.5; `de` 15,492,503 (37197x), `du` 2,824,376 (6781x), `des` 2,545,622 (6112x), `d’` 2,215,961 (5320x) |
| 4 | `le` | 8,155,529 | median form 50; `le` 5,425,808 (108516x), `l’` 1,255,781 (25116x), `l'` 1,101,374 (22027x), `L'` 121,622 (2432x) |
| 5 | `et` | 7,037,675 | median form 25; `et` 6,752,496 (270100x), `Et` 246,688 (9868x), `ET` 37,364 (1495x) |
| 6 | `être` | 6,974,671 | median form 107; `est` 3,488,856 (32606x), `sont` 938,922 (8775x), `être` 545,394 (5097x), `été` 415,770 (3886x) |
| 8 | `en` | 4,545,858 | median form 100; `en` 4,112,868 (41129x), `En` 405,483 (4055x) |
| 9 | `un` | 4,356,796 | median form 56; `un` 3,697,189 (66021x), `Un` 282,392 (5043x), `1` 280,246 (5004x), `une` 65,241 (1165x) |
| 10 | `avoir` | 4,146,892 | median form 47; `a` 1,812,909 (38573x), `ont` 511,678 (10887x), `ai` 489,686 (10419x), `avoir` 257,534 (5479x) |
| 12 | `que` | 3,428,482 | median form 513; `que` 2,360,173 (4601x) |
| 13 | `pour` | 3,425,664 | median form 8.5; `pour` 3,052,474 (359115x), `Pour` 358,012 (42119x), `POUR` 14,649 (1723x) |
| 14 | `une` | 3,127,227 | median form 12; `une` 2,865,477 (238790x), `Une` 252,830 (21069x) |
| 16 | `dans` | 2,391,299 | median form 4; `dans` 2,191,348 (547837x), `Dans` 193,722 (48430x), `DANS` 6,100 (1525x) |
| 17 | `sur` | 2,082,064 | median form 10; `sur` 2,012,035 (201204x), `Sur` 57,681 (5768x), `SUR` 10,006 (1001x) |
| 19 | `il` | 2,036,909 | median form 134; `il` 1,258,227 (9390x), `Il` 659,546 (4922x) |
| 20 | `des` | 2,013,802 | median form 15; `des` 1,861,600 (124107x), `Des` 120,700 (8047x), `DES` 31,263 (2084x) |
| 22 | `vous` | 1,948,803 | median form 9; `vous` 1,514,412 (168268x), `Vous` 314,495 (34944x), `-vous` 114,645 (12738x) |
| 23 | `qui` | 1,910,903 | median form 6; `qui` 1,876,990 (312832x), `Qui` 30,952 (5159x) |
| 24 | `son` | 1,786,522 | median form 20; `son` 761,505 (38075x), `sa` 469,549 (23477x), `ses` 455,577 (22779x), `Son` 42,785 (2139x) |
| 25 | `pas` | 1,697,768 | median form 13; `pas` 1,649,914 (126916x), `Pas` 42,573 (3275x) |
| 26 | `par` | 1,615,214 | median form 14; `par` 1,531,221 (109373x), `Par` 79,013 (5644x) |
| 27 | `tout` | 1,484,854 | median form 2; `tout` 589,107 (294554x), `tous` 350,029 (175014x), `toutes` 191,786 (95893x), `toute` 185,270 (92635x) |
| 28 | `avec` | 1,461,334 | median form 7; `avec` 1,368,860 (195551x), `Avec` 87,922 (12560x) |
| 29 | `plus` | 1,444,571 | median form 13.5; `plus` 1,368,504 (101371x), `Plus` 70,195 (5200x) |
| 32 | `ou` | 1,272,640 | median form 275; `ou` 1,251,128 (4550x) |
| 33 | `faire` | 1,262,251 | median form 27; `faire` 504,607 (18689x), `fait` 392,899 (14552x), `font` 68,707 (2545x), `faites` 39,667 (1469x) |
| 34 | `pouvoir` | 1,203,253 | median form 62; `peut` 366,130 (5905x), `pouvez` 157,239 (2536x), `peuvent` 135,207 (2181x), `pouvoir` 91,554 (1477x) |

_615 more not shown._

### Singular/plural mismatch (247)

Lemma looks like a plural whose stripped form maps to another listed lemma.

| rank | lemma | freq | detail |
|---|---|---|---|
| 7 | `les` | 5,592,084 | `le` lemmatises to `le` (rank 4) |
| 16 | `dans` | 2,391,299 | `dan` lemmatises to `dan` (rank 5,756) |
| 20 | `des` | 2,013,802 | `de` lemmatises to `de` (rank 1) |
| 22 | `vous` | 1,948,803 | `vou` lemmatises to `vou` (rank 19,465) |
| 25 | `pas` | 1,697,768 | `pa` lemmatises to `pa` (rank 6,984) |
| 29 | `plus` | 1,444,571 | `plu` lemmatises to `plaire` (rank 1,085) |
| 39 | `nous` | 908,812 | `nou` lemmatises to `nou` (rank 21,928) |
| 41 | `mais` | 799,739 | `mai` lemmatises to `mai` (rank 477) |
| 44 | `deux` | 658,338 | `deu` lemmatises to `deu` (rank 39,780) |
| 53 | `très` | 464,807 | `trè` lemmatises to `trè` (rank 38,131) |
| 62 | `ils` | 383,239 | `il` lemmatises to `il` (rank 19) |
| 66 | `trois` | 356,917 | `troi` lemmatises to `troi` (rank 69,815) |
| 78 | `après` | 299,373 | `aprè` lemmatises to `aprè` (rank 53,813) |
| 79 | `temps` | 290,722 | `temp` lemmatises to `temp` (rank 18,911) |
| 87 | `depuis` | 262,832 | `depui` lemmatises to `depui` (rank 44,659) |
| 102 | `alors` | 229,013 | `alor` lemmatises to `alor` (rank 28,347) |
| 105 | `fois` | 225,183 | `foi` lemmatises to `foi` (rank 2,341) |
| 118 | `sous` | 208,331 | `sou` lemmatises to `sou` (rank 12,917) |
| 122 | `moins` | 200,286 | `moin` lemmatises to `moin` (rank 16,842) |
| 126 | `toujours` | 197,407 | `toujour` lemmatises to `toujour` (rank 22,140) |
| 129 | `cas` | 190,343 | `ca` lemmatises to `ça` (rank 80) |
| 130 | `français` | 189,248 | `françai` lemmatises to `françai` (rank 62,035) |
| 138 | `prix` | 174,726 | `pri` lemmatises to `pri` (rank 27,506) |
| 149 | `mois` | 164,278 | `moi` lemmatises to `moi` (rank 143) |
| 153 | `dix` | 162,234 | `di` lemmatises to `di` (rank 4,939) |

_222 more not shown._

### Lemma consistency (488)

Lemma that, met alone, lemmatises to another listed lemma (single words, so a hint, not a verdict).

| rank | lemma | freq | detail |
|---|---|---|---|
| 20 | `des` | 2,013,802 | alone, `des` lemmatises to `de` (rank 1) |
| 72 | `me` | 326,174 | alone, `me` lemmatises to `se` (rank 40) |
| 112 | `produit` | 219,653 | alone, `produit` lemmatises to `produire` (rank 726) |
| 131 | `entreprise` | 188,369 | alone, `entreprise` lemmatises to `entreprendre` (rank 2,634) |
| 134 | `du` | 180,041 | alone, `du` lemmatises to `de` (rank 1) |
| 214 | `compte` | 128,217 | alone, `compte` lemmatises to `compter` (rank 490) |
| 223 | `recherche` | 124,976 | alone, `recherche` lemmatises to `rechercher` (rank 710) |
| 232 | `fait` | 119,970 | alone, `fait` lemmatises to `faire` (rank 33) |
| 236 | `te` | 116,984 | alone, `te` lemmatises to `se` (rank 40) |
| 259 | `rencontre` | 108,120 | alone, `rencontre` lemmatises to `rencontrer` (rank 563) |
| 298 | `marché` | 97,486 | alone, `marché` lemmatises to `marcher` (rank 1,259) |
| 357 | `aide` | 85,286 | alone, `aide` lemmatises to `aider` (rank 247) |
| 366 | `marque` | 83,463 | alone, `marque` lemmatises to `marquer` (rank 1,062) |
| 371 | `demande` | 82,508 | alone, `demande` lemmatises to `demander` (rank 237) |
| 403 | `offre` | 78,001 | alone, `offre` lemmatises to `offrir` (rank 171) |
| 459 | `liste` | 69,124 | alone, `liste` lemmatises to `lister` (rank 4,731) |
| 469 | `risque` | 67,981 | alone, `risque` lemmatises to `risquer` (rank 1,469) |
| 512 | `porte` | 62,261 | alone, `porte` lemmatises to `porter` (rank 257) |
| 518 | `bois` | 62,008 | alone, `bois` lemmatises to `boire` (rank 1,582) |
| 534 | `mise` | 60,587 | alone, `mise` lemmatises to `mettre` (rank 74) |
| 544 | `mort` | 59,973 | alone, `mort` lemmatises to `mourir` (rank 1,389) |
| 629 | `contrôle` | 52,570 | alone, `contrôle` lemmatises to `contrôler` (rank 1,437) |
| 654 | `sortie` | 50,844 | alone, `sortie` lemmatises to `sortir` (rank 377) |
| 661 | `soit` | 50,352 | alone, `soit` lemmatises to `être` (rank 6) |
| 687 | `annonce` | 49,027 | alone, `annonce` lemmatises to `annoncer` (rank 538) |

_463 more not shown._

### Short lemmas (201)

Check these are real words.

| rank | lemma | freq | detail |
|---|---|---|---|
| 1 | `de` | 25,436,507 | `de` -> `de`, `des` -> `de`, `d'` -> `?`, `du` -> `de`, `d` -> `de` |
| 2 | `la` | 10,795,963 | `la` -> `la`, `l'` -> `?`, `La` -> `la`, `l’` -> `?`, `L’` -> `?` |
| 3 | `à` | 8,614,931 | `au` -> `à`, `à` -> `à`, `aux` -> `à`, `Au` -> `à`, `Aux` -> `à` |
| 4 | `le` | 8,155,529 | `l'` -> `?`, `le` -> `le`, `LE` -> `le`, `l’` -> `?`, `L'` -> `?` |
| 5 | `et` | 7,037,675 | `et` -> `et`, `Et` -> `et`, `ET` -> `et`, `-et` -> `et`, `ets` -> `et` |
| 8 | `en` | 4,545,858 | `en` -> `en`, `En` -> `en`, `EN` -> `en`, `-en` -> `en`, `eN` -> `en` |
| 9 | `un` | 4,356,796 | `un` -> `un`, `1` -> `un`, `Un` -> `un`, `une` -> `une`, `uns` -> `un` |
| 11 | `ce` | 3,488,572 | `ce` -> `ce`, `c'` -> `?`, `C'` -> `?`, `cette` -> `ce`, `cet` -> `ce` |
| 18 | `ne` | 2,081,925 | `ne` -> `ne`, `n'` -> `?`, `Ne` -> `ne`, `n’` -> `?`, `n` -> `n` |
| 19 | `il` | 2,036,909 | `Il` -> `il`, `il` -> `il`, `IL` -> `il`, `-il` -> `il`, `-t-il` -> `?` |
| 21 | `je` | 2,004,459 | `je` -> `je`, `j'` -> `?`, `Je` -> `je`, `J'` -> `?`, `JE` -> `je` |
| 32 | `ou` | 1,272,640 | `ou` -> `ou`, `Ou` -> `ou`, `OU` -> `ou`, `-ou` -> `ou`, `ouais` -> `ou` |
| 40 | `se` | 849,868 | `te` -> `se`, `se` -> `se`, `m'` -> `?`, `s'` -> `?`, `me` -> `se` |
| 42 | `on` | 783,839 | `on` -> `on`, `On` -> `on`, `-on` -> `on`, `-t-on` -> `?`, `ON` -> `on` |
| 43 | `si` | 722,255 | `si` -> `si`, `s'` -> `?`, `Si` -> `si`, `s’` -> `?`, `S'` -> `?` |
| 51 | `y` | 530,607 | `y` -> `y`, `-y` -> `y`, `Y` -> `y`, `-Y` -> `?`, `y'en` -> `y` |
| 72 | `me` | 326,174 | `m'` -> `?`, `ME` -> `me`, `me` -> `se`, `m’` -> `?`, `-m'` -> `?` |
| 76 | `an` | 315,822 | `an` -> `an`, `ans` -> `an`, `An` -> `an`, `annes` -> `an`, `Ans` -> `an` |
| 80 | `ça` | 287,565 | `ça` -> `ça`, `Ca` -> `ça`, `ÇA` -> `ça`, `Ça` -> `ça`, `ca` -> `ça` |
| 81 | `tu` | 283,496 | `Tu` -> `tu`, `tu` -> `tu`, `-tu` -> `tu`, `TU` -> `tu`, `T’` -> `?` |
| 91 | `où` | 257,171 | `où` -> `où`, `Où` -> `où`, `OÙ` -> `où`, `OÚ` -> `où`, `oú` -> `où` |
| 134 | `du` | 180,041 | `du` -> `de`, `Du` -> `de`, `DU` -> `du`, `-du` -> `du`, `dU` -> `du` |
| 228 | `là` | 123,083 | `là` -> `là`, `Là` -> `là`, `LÀ` -> `là`, `-là` -> `là`, `làles` -> `là` |
| 236 | `te` | 116,984 | `te` -> `se`, `t'` -> `?`, `t’` -> `?`, `Te` -> `te`, `TE` -> `te` |
| 416 | `ni` | 76,921 | `ni` -> `ni`, `Ni` -> `ni`, `NI` -> `ni`, `-ni` -> `ni`, `NIs` -> `nis` |

_176 more not shown._

### Case merges (1)

Non-lowercase lemmas, with the lowercase twin where one is listed.

| rank | lemma | freq | detail |
|---|---|---|---|
| 6600 | `c#Mavc` | 2,811 | capitalised but mostly DET; no lowercase twin |

### wordfreq comparison

Top 1000 lemmas shared with wordfreq's (its forms lemmatised through the runtime): 732 (73.2%).

Ours only: `avoir + participe passé`, `des`, `ne … pas`, `être + participe passé (temps composé)`, `pouvoir + infinitif`, `cinquantième`, `être + participe passé (passif)`, `en + participe présent`, `me`, `aller + infinitif`, `centième`, `faire + infinitif`, `également`, `il y a`, `du`, `jusque`, `il faut + infinitif`, `c'est … qui / c'est … que`, `ne … que`, `lors de`, `compte`, `afin de`, `recherche`, `fait`, `souhaiter`

wordfreq only: `c`, `j`, `n`, `s`, `t`, `france`, `mourir`, `pari`, `marcher`, `ci`, `jean`, `quelqu'un`, `truc`, `unir`, `dessus`, `p`, `europe`, `i`, `frère`, `mec`, `ah`, `nord`, `e`, `etc`, `québec`

## Foreign-word candidates

| rank | lemma | freq | signal |
|---|---|---|---|
| 76 | `an` | 315,822 | wordfreq zipf en 6.5 vs fr 5.4 |
| 616 | `but` | 53,683 | wordfreq zipf en 6.6 vs fr 5.3 |
| 714 | `the` | 47,839 | wordfreq zipf en 7.7 vs fr 5.3 |
| 737 | `or` | 46,709 | wordfreq zipf en 6.5 vs fr 5.3 |
| 1032 | `support` | 34,541 | wordfreq zipf en 5.5 vs fr 4.3 |
| 1095 | `of` | 32,463 | wordfreq zipf en 7.4 vs fr 5.2 |
| 1450 | `four` | 23,468 | wordfreq zipf en 5.5 vs fr 4.3 |
| 1452 | `in` | 23,463 | wordfreq zipf en 7.3 vs fr 5.2 |
| 1533 | `i` | 22,025 | wordfreq zipf en 7.1 vs fr 5.3 |
| 1784 | `lot` | 18,487 | wordfreq zipf en 5.6 vs fr 4.4 |
| 1865 | `multiple` | 17,477 | wordfreq zipf en 4.9 vs fr 3.6 |
| 1943 | `and` | 16,867 | wordfreq zipf en 7.4 vs fr 5.0 |
| 2209 | `vol#theft` | 14,346 | wordfreq zipf en 4.0 vs fr 2.8 |
| 2288 | `hotel` | 13,703 | wordfreq zipf en 5.0 vs fr 3.9 |
| 2343 | `business` | 13,325 | wordfreq zipf en 5.6 vs fr 4.4 |
| 2351 | `look` | 13,273 | wordfreq zipf en 5.8 vs fr 4.1 |
| 2380 | `vol#flight` | 13,071 | wordfreq zipf en 4.3 vs fr 3.0 |
| 2525 | `no` | 12,027 | wordfreq zipf en 6.3 vs fr 4.8 |
| 2564 | `to` | 11,830 | wordfreq zipf en 7.4 vs fr 4.9 |
| 2567 | `by` | 11,789 | wordfreq zipf en 6.7 vs fr 4.5 |
| 2633 | `led` | 11,390 | wordfreq zipf en 5.1 vs fr 3.8 |
| 2750 | `us` | 10,710 | wordfreq zipf en 6.0 vs fr 4.7 |
| 2792 | `live` | 10,475 | wordfreq zipf en 5.5 vs fr 4.5 |
| 2833 | `new` | 10,277 | wordfreq zipf en 6.2 vs fr 5.0 |
| 2989 | `go` | 9,595 | wordfreq zipf en 6.0 vs fr 4.5 |

## Proper-noun candidates

| rank | lemma | freq | signal |
|---|---|---|---|
| 37 | `cinquantième` | 1,030,064 | PROPN 0%, capitalised forms 100% |
| 92 | `centième` | 256,235 | PROPN 0%, capitalised forms 100% |
| 273 | `monsieur` | 105,256 | PROPN 3%, capitalised forms 90% |
| 714 | `the` | 47,839 | PROPN 91%, capitalised forms 65% |
| 1001 | `jean` | 35,528 | PROPN 84%, capitalised forms 83% |
| 1004 | `québec` | 35,301 | PROPN 25%, capitalised forms 98% |
| 1072 | `facebook` | 33,054 | PROPN 100%, capitalised forms 86% |
| 1095 | `of` | 32,463 | PROPN 93%, capitalised forms 10% |
| 1097 | `suisse` | 32,397 | PROPN 63%, capitalised forms 63% |
| 1127 | `bref` | 31,599 | PROPN 51%, capitalised forms 53% |
| 1142 | `s` | 31,184 | PROPN 85%, capitalised forms 36% |
| 1233 | `noël` | 28,789 | PROPN 5%, capitalised forms 91% |
| 1295 | `a` | 27,118 | PROPN 22%, capitalised forms 98% |
| 1366 | `iphone` | 25,296 | PROPN 83%, capitalised forms 6% |
| 1425 | `pro` | 24,118 | PROPN 57%, capitalised forms 57% |
| 1452 | `in` | 23,463 | PROPN 67%, capitalised forms 19% |
| 1483 | `de plus` | 22,790 | PROPN 0%, capitalised forms 96% |
| 1565 | `celsius` | 21,582 | PROPN 2%, capitalised forms 100% |
| 1706 | `ii` | 19,603 | PROPN 66%, capitalised forms 94% |
| 1740 | `tv` | 19,038 | PROPN 43%, capitalised forms 90% |
| 1763 | `l` | 18,740 | PROPN 58%, capitalised forms 69% |
| 1800 | `twitter` | 18,248 | PROPN 99%, capitalised forms 87% |
| 1849 | `est` | 17,687 | PROPN 33%, capitalised forms 100% |
| 1943 | `and` | 16,867 | PROPN 75%, capitalised forms 7% |
| 1974 | `maroc` | 16,474 | PROPN 90%, capitalised forms 90% |

## Alternative ranking scores

How each score reorders the default's top 5,000. Dispersion is over hash buckets of documents; see README for the definitions. Rows are the biggest risers and fallers.

| score | top-5k overlap | Spearman |
|---|---|---|
| document_frequency | 94.3% | 0.964 |
| juilland_u | 99.7% | 1.000 |
| juilland_u_corrected | 99.7% | 1.000 |
| dp_adjusted | 99.0% | 0.999 |
| cd_blend | 97.0% | 0.990 |

### `document_frequency`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `permettre de + infinitif` | 5693 | 4678 | -1,015 | 3,750 | 3,606 | 0.983 | 0.063 |
| `malgré tout` | 5923 | 4912 | -1,011 | 3,542 | 3,368 | 0.981 | 0.074 |
| `à l'instar de` | 5652 | 4653 | -999 | 3,800 | 3,626 | 0.984 | 0.069 |
| `en quête de` | 5993 | 4999 | -994 | 3,478 | 3,294 | 0.981 | 0.074 |
| `bon nombre de` | 5845 | 4854 | -991 | 3,602 | 3,420 | 0.983 | 0.073 |
| `suitele` | 4155 | 23420 | +19,265 | 6,041 | 248 | 0.901 | 0.427 |
| `calque` | 4377 | 11283 | +6,906 | 5,591 | 893 | 0.910 | 0.321 |
| `concasseur` | 1262 | 7335 | +6,073 | 28,150 | 1,824 | 0.970 | 0.120 |
| `broyeur` | 2036 | 6906 | +4,870 | 16,016 | 2,020 | 0.962 | 0.157 |
| `concassage` | 3204 | 8020 | +4,816 | 8,941 | 1,576 | 0.968 | 0.131 |

### `juilland_u`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `rattraper` | 5042 | 4983 | -59 | 4,504 | 4,109 | 0.984 | 0.060 |
| `recenser` | 5037 | 4980 | -57 | 4,511 | 3,986 | 0.984 | 0.067 |
| `préalablement` | 5023 | 4974 | -49 | 4,521 | 3,995 | 0.983 | 0.066 |
| `aisé` | 5012 | 4967 | -45 | 4,530 | 4,230 | 0.984 | 0.065 |
| `mouiller` | 5026 | 4984 | -42 | 4,518 | 3,742 | 0.981 | 0.078 |
| `with` | 4561 | 4851 | +290 | 5,241 | 2,052 | 0.883 | 0.404 |
| `audi` | 4926 | 5179 | +253 | 4,648 | 1,426 | 0.907 | 0.216 |
| `suitele` | 4155 | 4383 | +228 | 6,041 | 248 | 0.901 | 0.427 |
| `calque` | 4377 | 4581 | +204 | 5,591 | 893 | 0.910 | 0.321 |
| `excel` | 3703 | 3905 | +202 | 7,253 | 2,154 | 0.901 | 0.338 |

### `juilland_u_corrected`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `rattraper` | 5042 | 4983 | -59 | 4,504 | 4,109 | 0.984 | 0.060 |
| `recenser` | 5037 | 4980 | -57 | 4,511 | 3,986 | 0.984 | 0.067 |
| `préalablement` | 5023 | 4974 | -49 | 4,521 | 3,995 | 0.983 | 0.066 |
| `aisé` | 5012 | 4967 | -45 | 4,530 | 4,230 | 0.984 | 0.065 |
| `impératif` | 5007 | 4964 | -43 | 4,535 | 4,048 | 0.984 | 0.066 |
| `with` | 4561 | 4852 | +291 | 5,241 | 2,052 | 0.883 | 0.404 |
| `audi` | 4926 | 5182 | +256 | 4,648 | 1,426 | 0.907 | 0.216 |
| `suitele` | 4155 | 4384 | +229 | 6,041 | 248 | 0.901 | 0.427 |
| `calque` | 4377 | 4581 | +204 | 5,591 | 893 | 0.910 | 0.321 |
| `excel` | 3703 | 3906 | +203 | 7,253 | 2,154 | 0.901 | 0.338 |

### `dp_adjusted`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `relire` | 5153 | 4979 | -174 | 4,370 | 3,660 | 0.984 | 0.060 |
| `compter sur quelque chose` | 5141 | 4975 | -166 | 4,385 | 4,167 | 0.985 | 0.062 |
| `en partie` | 5149 | 4984 | -165 | 4,376 | 4,048 | 0.985 | 0.062 |
| `globalement` | 5088 | 4927 | -161 | 4,446 | 4,085 | 0.985 | 0.061 |
| `s'associer` | 5140 | 4980 | -160 | 4,386 | 4,038 | 0.984 | 0.064 |
| `suitele` | 4155 | 5576 | +1,421 | 6,041 | 248 | 0.901 | 0.427 |
| `with` | 4561 | 5962 | +1,401 | 5,241 | 2,052 | 0.883 | 0.404 |
| `calque` | 4377 | 5266 | +889 | 5,591 | 893 | 0.910 | 0.321 |
| `excel` | 3703 | 4544 | +841 | 7,253 | 2,154 | 0.901 | 0.338 |
| `amendement` | 3168 | 3873 | +705 | 9,070 | 2,103 | 0.919 | 0.319 |

### `cd_blend`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `se + verbe (sens passif)` | 5406 | 4892 | -514 | 4,061 | 3,908 | 0.984 | 0.065 |
| `à l'image de` | 5507 | 4997 | -510 | 3,968 | 3,774 | 0.983 | 0.070 |
| `non seulement … mais aussi` | 5334 | 4830 | -504 | 4,148 | 3,939 | 0.983 | 0.064 |
| `s'inspirer` | 5327 | 4829 | -498 | 4,158 | 3,932 | 0.984 | 0.065 |
| `d'autant plus … que` | 5440 | 4943 | -497 | 4,022 | 3,844 | 0.983 | 0.069 |
| `suitele` | 4155 | 10298 | +6,143 | 6,041 | 248 | 0.901 | 0.427 |
| `calque` | 4377 | 7157 | +2,780 | 5,591 | 893 | 0.910 | 0.321 |
| `concasseur` | 1262 | 3304 | +2,042 | 28,150 | 1,824 | 0.970 | 0.120 |
| `concassage` | 3204 | 5095 | +1,891 | 8,941 | 1,576 | 0.968 | 0.131 |
| `broyeur` | 2036 | 3861 | +1,825 | 16,016 | 2,020 | 0.962 | 0.157 |



## Junk-filter heuristics

Rules on: diversity, citation, foreign, shape, propn_band; accent merges at ratio 5.0. Window: the 65,274 ranked lemmas (after the exclusion list) that fill the top 50,000. Actions: drop 905, keep 39,208, pending 10,792, propn-drop 14,369.

### Hits and overlap (window)

Diagonal: lemmas the rule flags; off-diagonal: lemmas both rules flag.

| | diversity | citation | foreign | shape | propn_band | propn_usage |
|---|---:|---:|---:|---:|---:|---:|
| diversity | 1,419 | 10 | 28 | 83 | 341 | 0 |
| citation | 10 | 702 | 4 | 72 | 0 | 0 |
| foreign | 28 | 4 | 4,038 | 142 | 2,410 | 0 |
| shape | 83 | 72 | 142 | 3,412 | 387 | 0 |
| propn_band | 341 | 0 | 2,410 | 387 | 11,149 | 0 |
| propn_usage | 0 | 0 | 0 | 0 | 0 | 0 |

Proper nouns dropped alone (capitalised in >= 90% of running text): 14,369.

### Low diversity

Documents reached / documents expected at random, below 0.3 (frequency >= 20): 1,419 in the window. For comparison, each log2-frequency band's 2nd percentile: 16-31: 0.07, 32-63: 0.1, 64-127: 0.2, 128-255: 0.3, 256-511: 0.36, 512-1023: 0.39, 1024-2047: 0.4, 2048-4095: 0.42, 4096-8191: 0.4, 8192-16383: 0.43, 16384-32767: 0.42, 32768-65535: 0.41, 65536-131071: 0.39.

Examples: `tu` (81), `détail` (176), `cv` (432), `en détail` (460), `d` (661), `tom` (702), `concasseur` (1262), `citation` (1903), `répondresupprimer` (1976), `broyeur` (2036), `casino` (2658), `paragraphe` (2662), `palestinien` (3160), `amendement` (3168), `concassage` (3204), `more` (3236), `mg` (3497), `excel` (3703), `porno` (3792), `poker` (3937), `suitele` (4155), `calque` (4377), `rapporteur` (4388), `read` (4585), `allah` (5021), `voyance` (5108), `plusdétails` (5179), `pokémon` (5305), `reblogué` (5433), `cbd` (5524), `bitcoin` (5952), `serbe` (6270), `serrurier` (6493), `cougar` (6668), `vpn` (6692), `psoriasis` (7522), `viagra` (7641), `ziri` (7675), `cialis` (8178), `escort` (8229)

### Accent merges (4,049)

| from | into | frequency moved | evidence |
|---|---|---:|---|
| `media` | `média` | 4,705 | accented spelling 36,983 vs 4,705 |
| `entrainement` | `entraînement` | 4,627 | accented spelling 23,347 vs 4,627 |
| `etude` | `étude` | 4,486 | accented spelling 123,329 vs 4,486 |
| `pole` | `pôle` | 3,681 | accented spelling 25,235 vs 3,681 |
| `ecole` | `école` | 3,371 | accented spelling 142,275 vs 3,371 |
| `metal` | `métal` | 2,589 | accented spelling 31,158 vs 2,589 |
| `evidemment` | `évidemment` | 2,428 | accented spelling 40,377 vs 2,428 |
| `evolution` | `évolution` | 2,286 | accented spelling 63,663 vs 2,286 |
| `ecrire` | `écrire` | 2,208 | accented spelling 110,370 vs 2,208 |
| `credit` | `crédit` | 2,176 | accented spelling 61,059 vs 2,176 |
| `decoration` | `décoration` | 2,084 | accented spelling 42,240 vs 2,084 |
| `ecran` | `écran` | 2,063 | accented spelling 86,908 vs 2,063 |
| `etat` | `état` | 2,024 | accented spelling 215,992 vs 2,024 |
| `entrainer` | `entraîner` | 1,883 | accented spelling 30,103 vs 1,883 |
| `etape` | `étape` | 1,778 | accented spelling 72,763 vs 1,778 |
| `equipement` | `équipement` | 1,661 | accented spelling 55,030 vs 1,661 |
| `celibataire` | `célibataire` | 1,655 | accented spelling 14,164 vs 1,655 |
| `elite` | `élite` | 1,606 | accented spelling 8,831 vs 1,606 |
| `editeur` | `éditeur` | 1,567 | accented spelling 29,058 vs 1,567 |
| `apparaitre` | `apparaître` | 1,550 | accented spelling 43,478 vs 1,550 |
| `eternel` | `éternel` | 1,542 | accented spelling 10,588 vs 1,542 |
| `etudes` | `étude` | 1,539 | accented spelling 41,106 vs 1,539 |
| `presentation` | `présentation` | 1,536 | accented spelling 81,114 vs 1,536 |
| `bientot` | `bientôt` | 1,516 | accented spelling 58,683 vs 1,516 |
| `wikipedia` | `wikipédia` | 1,447 | accented spelling 10,692 vs 1,447 |
| `eviter` | `éviter` | 1,407 | accented spelling 98,887 vs 1,407 |
| `episode` | `épisode` | 1,402 | accented spelling 38,881 vs 1,402 |
| `machoire` | `mâchoire` | 1,401 | accented spelling 8,286 vs 1,401 |
| `serieux` | `sérieux` | 1,368 | accented spelling 41,866 vs 1,368 |
| `region` | `région` | 1,321 | accented spelling 154,771 vs 1,321 |
| `gateau` | `gâteau` | 1,317 | accented spelling 28,862 vs 1,317 |
| `maitriser` | `maîtriser` | 1,287 | accented spelling 19,905 vs 1,287 |
| `fraicheur` | `fraîcheur` | 1,280 | accented spelling 10,035 vs 1,280 |
| `chateau` | `château` | 1,259 | accented spelling 40,468 vs 1,259 |
| `special` | `spécial` | 1,250 | accented spelling 55,309 vs 1,250 |
| `zero` | `zéro` | 1,235 | accented spelling 47,751 vs 1,235 |
| `sante` | `santé` | 1,215 | accented spelling 191,497 vs 1,215 |
| `sejour` | `séjour` | 1,207 | accented spelling 83,584 vs 1,207 |
| `generales` | `général` | 1,204 | accented spelling 17,489 vs 1,204 |
| `garcon` | `garçon` | 1,194 | accented spelling 30,122 vs 1,194 |
| `cinema` | `cinéma` | 1,191 | accented spelling 52,681 vs 1,191 |
| `reponse` | `réponse` | 1,191 | accented spelling 113,805 vs 1,191 |
| `entraineur` | `entraîneur` | 1,172 | accented spelling 10,970 vs 1,172 |
| `quebec` | `québec` | 1,162 | accented spelling 68,274 vs 1,162 |
| `equipements` | `équipement` | 1,128 | accented spelling 20,708 vs 1,128 |
| `metro` | `métro` | 1,119 | accented spelling 18,313 vs 1,119 |
| `medical` | `médical` | 1,113 | accented spelling 42,145 vs 1,113 |
| `serieuse` | `sérieux` | 1,112 | accented spelling 7,273 vs 1,112 |
| `hote` | `hôte` | 1,103 | accented spelling 19,113 vs 1,103 |
| `reseau` | `réseau` | 1,094 | accented spelling 136,088 vs 1,094 |
| `facon` | `façon` | 1,041 | accented spelling 154,973 vs 1,041 |
| `etui` | `étui` | 1,035 | accented spelling 5,632 vs 1,035 |
| `disparaitre` | `disparaître` | 1,011 | accented spelling 22,377 vs 1,011 |
| `numero` | `numéro` | 1,009 | accented spelling 129,815 vs 1,009 |
| `algerie` | `algérie` | 997 | accented spelling 24,231 vs 997 |
| `rhone` | `rhône` | 996 | accented spelling 8,510 vs 996 |
| `detail` | `détail` | 992 | accented spelling 264,548 vs 992 |
| `debut` | `début` | 944 | accented spelling 150,764 vs 944 |
| `opera` | `opéra` | 929 | accented spelling 9,953 vs 929 |
| `edition` | `édition` | 917 | accented spelling 99,379 vs 917 |
| `ideal` | `idéal` | 914 | accented spelling 83,804 vs 914 |
| `trainer` | `traîner` | 888 | accented spelling 6,008 vs 888 |
| `retro` | `rétro` | 886 | accented spelling 7,663 vs 886 |
| `maitresse` | `maîtresse` | 873 | accented spelling 6,857 vs 873 |
| `interim` | `intérim` | 869 | accented spelling 6,031 vs 869 |
| `ocean` | `océan` | 858 | accented spelling 13,307 vs 858 |
| `sacre` | `sacré` | 858 | accented spelling 15,759 vs 858 |
| `camera` | `caméra` | 852 | accented spelling 25,045 vs 852 |
| `egalement` | `également` | 836 | accented spelling 433,252 vs 836 |
| `montreal` | `montréal` | 834 | accented spelling 36,084 vs 834 |
| `residence` | `résidence` | 834 | accented spelling 42,280 vs 834 |
| `monte` | `monter` | 833 | accented spelling 5,518 vs 833 |
| `reunion` | `réunion` | 806 | accented spelling 59,445 vs 806 |
| `defense` | `défense` | 801 | accented spelling 49,779 vs 801 |
| `decouvrir` | `découvrir` | 801 | accented spelling 220,281 vs 801 |
| `egard` | `égard` | 793 | accented spelling 23,509 vs 793 |
| `dubai` | `dubaï` | 767 | accented spelling 4,116 vs 767 |
| `presenter` | `présenter` | 749 | accented spelling 138,483 vs 749 |
| `ingenieur` | `ingénieur` | 743 | accented spelling 25,320 vs 743 |
| `conference` | `conférence` | 741 | accented spelling 51,449 vs 741 |
| `leon` | `léon` | 726 | accented spelling 4,445 vs 726 |
| `hotels` | `hôtel` | 722 | accented spelling 14,122 vs 722 |
| `combine` | `combiné` | 714 | accented spelling 7,455 vs 714 |
| `methode` | `méthode` | 713 | accented spelling 71,679 vs 713 |
| `enorme` | `énorme` | 700 | accented spelling 26,359 vs 700 |
| `president` | `président` | 696 | accented spelling 170,769 vs 696 |
| `republique` | `république` | 688 | accented spelling 54,655 vs 688 |
| `economie` | `économie` | 687 | accented spelling 78,920 vs 687 |
| `pose` | `poser` | 682 | accented spelling 8,585 vs 682 |
| `rediger` | `rédiger` | 671 | accented spelling 19,004 vs 671 |
| `etranger` | `étranger` | 656 | accented spelling 67,656 vs 656 |
| `cle` | `clé` | 656 | accented spelling 59,702 vs 656 |
| `americain` | `américain` | 649 | accented spelling 82,171 vs 649 |
| `citroen` | `citroën` | 648 | accented spelling 4,156 vs 648 |
| `erotique` | `érotique` | 644 | accented spelling 3,660 vs 644 |
| `pokemon` | `pokémon` | 637 | accented spelling 6,877 vs 637 |
| `eplucher` | `éplucher` | 632 | accented spelling 4,130 vs 632 |
| `hopital` | `hôpital` | 630 | accented spelling 33,741 vs 630 |
| `soiree` | `soirée` | 629 | accented spelling 72,359 vs 629 |
| `cone` | `cône` | 623 | accented spelling 7,522 vs 623 |
| `operation` | `opération` | 608 | accented spelling 74,345 vs 608 |
| `economique` | `économique` | 594 | accented spelling 102,260 vs 594 |
| `renovation` | `rénovation` | 593 | accented spelling 26,516 vs 593 |
| `fevrier` | `février` | 592 | accented spelling 95,479 vs 592 |
| `repondre` | `répondre` | 588 | accented spelling 131,788 vs 588 |
| `regime` | `régime` | 586 | accented spelling 66,034 vs 586 |
| `velo` | `vélo` | 584 | accented spelling 43,172 vs 584 |
| `economiques` | `économique` | 577 | accented spelling 17,478 vs 577 |
| `departement` | `département` | 576 | accented spelling 66,065 vs 576 |
| `jesus` | `jésus` | 565 | accented spelling 20,142 vs 565 |
| `definition` | `définition` | 562 | accented spelling 37,091 vs 562 |
| `etaler` | `étaler` | 561 | accented spelling 6,578 vs 561 |
| `reduction` | `réduction` | 558 | accented spelling 54,431 vs 558 |
| `resident` | `résident` | 557 | accented spelling 10,053 vs 557 |
| `couter` | `coûter` | 556 | accented spelling 16,758 vs 556 |
| `decembre` | `décembre` | 552 | accented spelling 115,530 vs 552 |
| `depart` | `départ` | 550 | accented spelling 89,274 vs 550 |
| `impot` | `impôt` | 548 | accented spelling 32,815 vs 548 |
| `numerique` | `numérique` | 547 | accented spelling 75,370 vs 547 |
| `epoque` | `époque` | 547 | accented spelling 71,582 vs 547 |
| `drole` | `drôle` | 542 | accented spelling 18,984 vs 542 |
| `peut-etre` | `peut-être` | 540 | accented spelling 111,468 vs 540 |
| `marches` | `marché` | 534 | accented spelling 20,598 vs 534 |
| `federer` | `fédérer` | 532 | accented spelling 3,110 vs 532 |
| `realiser` | `réaliser` | 527 | accented spelling 168,606 vs 527 |
| `tot` | `tôt` | 526 | accented spelling 37,605 vs 526 |
| `remy` | `rémy` | 523 | accented spelling 2,714 vs 523 |
| `desert` | `désert` | 521 | accented spelling 13,827 vs 521 |
| `accroitre` | `accroître` | 517 | accented spelling 12,127 vs 517 |
| `epreuve` | `épreuve` | 516 | accented spelling 29,774 vs 516 |
| `etablir` | `établir` | 516 | accented spelling 46,356 vs 516 |
| `veritable` | `véritable` | 516 | accented spelling 75,206 vs 516 |
| `generique` | `générique` | 514 | accented spelling 10,971 vs 514 |
| `hesitez` | `hésiter` | 513 | accented spelling 30,094 vs 513 |
| `demo` | `démo` | 512 | accented spelling 4,771 vs 512 |
| `reel` | `réel` | 508 | accented spelling 63,236 vs 508 |
| `eclairage` | `éclairage` | 506 | accented spelling 22,755 vs 506 |
| `lea` | `léa` | 506 | accented spelling 3,236 vs 506 |
| `evaluer` | `évaluer` | 505 | accented spelling 26,122 vs 505 |
| `prevention` | `prévention` | 504 | accented spelling 32,372 vs 504 |
| `andre` | `andré` | 501 | accented spelling 14,239 vs 501 |
| `canape` | `canapé` | 493 | accented spelling 15,561 vs 493 |
| `fraichement` | `fraîchement` | 492 | accented spelling 3,691 vs 492 |
| `evaluation` | `évaluation` | 491 | accented spelling 47,617 vs 491 |
| `debutant` | `débutant` | 490 | accented spelling 14,239 vs 490 |
| `legal` | `légal` | 489 | accented spelling 24,088 vs 489 |
| `mecanique` | `mécanique` | 487 | accented spelling 25,479 vs 487 |
| `rafraichir` | `rafraîchir` | 485 | accented spelling 3,384 vs 485 |
| `consulte` | `consulter` | 482 | accented spelling 7,715 vs 482 |
| `gerard` | `gérard` | 478 | accented spelling 10,754 vs 478 |
| `telechargement` | `téléchargement` | 475 | accented spelling 23,634 vs 475 |
| `decision` | `décision` | 470 | accented spelling 82,998 vs 470 |
| `etiquette` | `étiquette` | 466 | accented spelling 14,120 vs 466 |
| `depannage` | `dépannage` | 463 | accented spelling 12,475 vs 463 |
| `reparation` | `réparation` | 463 | accented spelling 26,641 vs 463 |
| `universite` | `université` | 462 | accented spelling 89,031 vs 462 |
| `emission` | `émission` | 460 | accented spelling 49,282 vs 460 |
| `ecriture` | `écriture` | 460 | accented spelling 33,229 vs 460 |
| `comite` | `comité` | 456 | accented spelling 56,210 vs 456 |
| `heritage` | `héritage` | 455 | accented spelling 9,917 vs 455 |
| `carre` | `carré` | 455 | accented spelling 26,034 vs 455 |
| `raphael` | `raphaël` | 451 | accented spelling 3,520 vs 451 |
| `eveil` | `éveil` | 450 | accented spelling 6,591 vs 450 |
| `genial` | `génial` | 448 | accented spelling 15,702 vs 448 |
| `resistance` | `résistance` | 447 | accented spelling 37,772 vs 447 |
| `regional` | `régional` | 439 | accented spelling 46,403 vs 439 |
| `beton` | `béton` | 436 | accented spelling 18,553 vs 436 |
| `deposer` | `déposer` | 435 | accented spelling 45,569 vs 435 |
| `isere` | `isère` | 429 | accented spelling 4,392 vs 429 |
| `federal` | `fédéral` | 426 | accented spelling 22,293 vs 426 |
| `etudier` | `étudier` | 426 | accented spelling 31,163 vs 426 |
| `jose` | `josé` | 424 | accented spelling 5,152 vs 424 |
| `echec` | `échec` | 421 | accented spelling 18,945 vs 421 |
| `beaute` | `beauté` | 411 | accented spelling 54,706 vs 411 |
| `precision` | `précision` | 411 | accented spelling 27,592 vs 411 |
| `michele` | `michèle` | 410 | accented spelling 3,450 vs 410 |
| `enchainer` | `enchaîner` | 409 | accented spelling 4,915 vs 409 |
| `strategie` | `stratégie` | 408 | accented spelling 61,084 vs 408 |
| `defaut` | `défaut` | 403 | accented spelling 49,413 vs 403 |
| `evasion` | `évasion` | 403 | accented spelling 5,366 vs 403 |
| `preparation` | `préparation` | 399 | accented spelling 59,176 vs 399 |
| `epaisseur` | `épaisseur` | 396 | accented spelling 15,878 vs 396 |
| `echelle` | `échelle` | 391 | accented spelling 31,392 vs 391 |
| `paye#Fem` | `payer` | 386 | accented spelling 6,224 vs 386 |
| `herault` | `hérault` | 386 | accented spelling 3,738 vs 386 |
| `ecologique` | `écologique` | 385 | accented spelling 24,642 vs 385 |
| `developper` | `développer` | 377 | accented spelling 86,643 vs 377 |
| `memorial` | `mémorial` | 370 | accented spelling 2,223 vs 370 |
| `reservation` | `réservation` | 370 | accented spelling 35,520 vs 370 |
| `eclair` | `éclair` | 369 | accented spelling 8,021 vs 369 |
| `couteux` | `coûteux` | 367 | accented spelling 7,394 vs 367 |
| `reformer` | `réformer` | 364 | accented spelling 3,256 vs 364 |
| `surcroit` | `surcroît` | 364 | accented spelling 3,038 vs 364 |
| `comptabilite` | `comptabilité` | 364 | accented spelling 13,047 vs 364 |
| `elan` | `élan` | 362 | accented spelling 5,791 vs 362 |
| `scenario` | `scénario` | 362 | accented spelling 21,278 vs 362 |
| `lycee` | `lycée` | 359 | accented spelling 29,782 vs 359 |
| `competition` | `compétition` | 358 | accented spelling 29,576 vs 358 |
| `preambule` | `préambule` | 357 | accented spelling 3,957 vs 357 |
| `decouvrez` | `découvrir` | 355 | accented spelling 40,300 vs 355 |
| `crane` | `crâne` | 352 | accented spelling 5,118 vs 352 |
| `naitre` | `naître` | 352 | accented spelling 44,021 vs 352 |
| `verifier` | `vérifier` | 351 | accented spelling 53,579 vs 351 |
| `stephanie` | `stéphanie` | 351 | accented spelling 4,220 vs 351 |
| `sebastien` | `sébastien` | 350 | accented spelling 9,106 vs 350 |
| `tele` | `télé` | 350 | accented spelling 18,676 vs 350 |
| `academie` | `académie` | 349 | accented spelling 17,806 vs 349 |
| `controleur` | `contrôleur` | 348 | accented spelling 7,979 vs 348 |
| `educateur` | `éducateur` | 347 | accented spelling 3,703 vs 347 |
| `medecine` | `médecine` | 347 | accented spelling 27,670 vs 347 |
| `declaration` | `déclaration` | 345 | accented spelling 49,889 vs 345 |
| `communaute` | `communauté` | 345 | accented spelling 80,795 vs 345 |
| `echarpe` | `écharpe` | 344 | accented spelling 4,732 vs 344 |
| `imperial` | `impérial` | 343 | accented spelling 3,758 vs 343 |
| `lacher` | `lâcher` | 343 | accented spelling 11,137 vs 343 |
| `details` | `détail` | 341 | accented spelling 30,598 vs 341 |
| `aeroport` | `aéroport` | 341 | accented spelling 35,444 vs 341 |
| `actualite` | `actualité` | 339 | accented spelling 49,566 vs 339 |
| `cedric` | `cédric` | 339 | accented spelling 4,314 vs 339 |
| `senegal` | `sénégal` | 338 | accented spelling 11,550 vs 338 |
| `medicament` | `médicament` | 335 | accented spelling 35,903 vs 335 |
| `epicerie` | `épicerie` | 335 | accented spelling 5,505 vs 335 |
| `decouvert` | `découvrir` | 334 | accented spelling 14,649 vs 334 |
| `thai` | `thaï` | 333 | accented spelling 2,276 vs 333 |
| `specialiste` | `spécialiste` | 332 | accented spelling 47,734 vs 332 |
| `possibilite` | `possibilité` | 325 | accented spelling 100,411 vs 325 |
| `metallique` | `métallique` | 325 | accented spelling 13,319 vs 325 |
| `ecolo` | `écolo` | 322 | accented spelling 2,931 vs 322 |
| `dome` | `dôme` | 321 | accented spelling 3,655 vs 321 |
| `stephane` | `stéphane` | 317 | accented spelling 12,624 vs 317 |
| `bruler` | `brûler` | 314 | accented spelling 11,755 vs 314 |
| `decouverte` | `découverte` | 314 | accented spelling 53,419 vs 314 |
| `elaborer` | `élaborer` | 313 | accented spelling 16,533 vs 313 |
| `baton` | `bâton` | 313 | accented spelling 6,098 vs 313 |
| `emotion` | `émotion` | 313 | accented spelling 24,301 vs 313 |
| `reseaux` | `réseau` | 313 | accented spelling 17,699 vs 313 |
| `prenom` | `prénom` | 312 | accented spelling 20,909 vs 312 |
| `celine` | `céline` | 312 | accented spelling 5,853 vs 312 |
| `piqure` | `piqûre` | 311 | accented spelling 2,490 vs 311 |
| `preparer` | `préparer` | 310 | accented spelling 70,028 vs 310 |
| `desir` | `désir` | 308 | accented spelling 28,274 vs 308 |
| `operateur` | `opérateur` | 307 | accented spelling 26,237 vs 307 |
| `ecouter` | `écouter` | 307 | accented spelling 42,463 vs 307 |
| `haiti` | `haïti` | 307 | accented spelling 6,102 vs 307 |
| `duree` | `durée` | 307 | accented spelling 93,456 vs 307 |
| `presence` | `présence` | 306 | accented spelling 77,125 vs 306 |
| `echo` | `écho` | 305 | accented spelling 9,472 vs 305 |
| `facade` | `façade` | 305 | accented spelling 16,149 vs 305 |
| `algerien` | `algérien` | 305 | accented spelling 11,076 vs 305 |
| `europeen` | `européen` | 303 | accented spelling 83,291 vs 303 |
| `metiers` | `métier` | 303 | accented spelling 17,019 vs 303 |
| `etonnant` | `étonnant` | 302 | accented spelling 14,560 vs 302 |
| `unite` | `unité` | 301 | accented spelling 48,204 vs 301 |
| `schema` | `schéma` | 301 | accented spelling 14,151 vs 301 |
| `enchainement` | `enchaînement` | 301 | accented spelling 1,743 vs 301 |
| `temperature` | `température` | 299 | accented spelling 52,519 vs 299 |
| `etang` | `étang` | 298 | accented spelling 5,373 vs 298 |
| `expedition` | `expédition` | 293 | accented spelling 23,560 vs 293 |
| `dore` | `doré` | 293 | accented spelling 13,840 vs 293 |
| `hotesse` | `hôtesse` | 292 | accented spelling 2,096 vs 292 |
| `loic` | `loïc` | 292 | accented spelling 2,220 vs 292 |
| `melanie` | `mélanie` | 289 | accented spelling 3,110 vs 289 |
| `affut` | `affût` | 289 | accented spelling 1,833 vs 289 |
| `penis` | `pénis` | 286 | accented spelling 4,452 vs 286 |
| `degustation` | `dégustation` | 286 | accented spelling 10,225 vs 286 |
| `decor` | `décor` | 285 | accented spelling 19,562 vs 285 |
| `materiaux` | `matériau` | 283 | accented spelling 19,663 vs 283 |
| `pres` | `près` | 281 | accented spelling 158,764 vs 281 |
| `demon` | `démon` | 281 | accented spelling 6,222 vs 281 |
| `integral` | `intégral` | 280 | accented spelling 11,071 vs 280 |
| `valerie` | `valérie` | 278 | accented spelling 7,612 vs 278 |
| `egoutter` | `égoutter` | 277 | accented spelling 4,209 vs 277 |
| `chomage` | `chômage` | 276 | accented spelling 18,640 vs 276 |
| `finistere` | `finistère` | 275 | accented spelling 3,061 vs 275 |
| `chretien` | `chrétien` | 274 | accented spelling 17,519 vs 274 |
| `amitie` | `amitié` | 273 | accented spelling 20,541 vs 273 |
| `defi` | `défi` | 273 | accented spelling 33,526 vs 273 |
| `medina` | `médina` | 270 | accented spelling 1,451 vs 270 |
| `symptome` | `symptôme` | 269 | accented spelling 13,133 vs 269 |
| `revision` | `révision` | 267 | accented spelling 14,372 vs 267 |
| `capacite` | `capacité` | 265 | accented spelling 79,261 vs 265 |
| `negatif` | `négatif` | 263 | accented spelling 18,155 vs 263 |
| `temoignage` | `témoignage` | 263 | accented spelling 22,864 vs 263 |
| `ecrivain` | `écrivain` | 263 | accented spelling 17,001 vs 263 |
| `ecris` | `écrire` | 262 | accented spelling 4,311 vs 262 |
| `operations` | `opération` | 262 | accented spelling 20,836 vs 262 |
| `legume` | `légume` | 261 | accented spelling 21,862 vs 261 |
| `developpeur` | `développeur` | 260 | accented spelling 13,674 vs 260 |
| `ble` | `blé` | 260 | accented spelling 9,856 vs 260 |
| `traitre` | `traître` | 259 | accented spelling 1,512 vs 259 |
| `ecritures` | `écriture` | 258 | accented spelling 1,804 vs 258 |
| `anais` | `anaïs` | 257 | accented spelling 1,370 vs 257 |
| `carrement` | `carrément` | 256 | accented spelling 6,975 vs 256 |
| `amerique` | `amérique` | 256 | accented spelling 13,524 vs 256 |
| `educatif` | `éducatif` | 255 | accented spelling 12,715 vs 255 |
| `orlean` | `orléan` | 255 | accented spelling 1,619 vs 255 |
| `decrire` | `décrire` | 254 | accented spelling 26,625 vs 254 |
| `assemblee` | `assemblée` | 253 | accented spelling 29,381 vs 253 |
| `demenagement` | `déménagement` | 250 | accented spelling 12,179 vs 250 |
| `feminin` | `féminin` | 249 | accented spelling 23,651 vs 249 |
| `ameliorer` | `améliorer` | 249 | accented spelling 82,646 vs 249 |
| `vous-meme` | `vous-même` | 248 | accented spelling 16,402 vs 248 |
| `etapes` | `étape` | 248 | accented spelling 16,847 vs 248 |
| `chambery` | `chambéry` | 244 | accented spelling 2,434 vs 244 |
| `editorial` | `éditorial` | 243 | accented spelling 5,988 vs 243 |
| `toi-meme` | `toi-même` | 243 | accented spelling 3,293 vs 243 |
| `echanger` | `échanger` | 243 | accented spelling 24,105 vs 243 |
| `demarrage` | `démarrage` | 242 | accented spelling 15,786 vs 242 |
| `independant` | `indépendant` | 241 | accented spelling 35,294 vs 241 |
| `reservoir` | `réservoir` | 240 | accented spelling 11,186 vs 240 |
| `remi` | `rémi` | 238 | accented spelling 2,766 vs 238 |
| `repertoire` | `répertoire` | 238 | accented spelling 16,492 vs 238 |
| `controler` | `contrôler` | 238 | accented spelling 34,010 vs 238 |
| `drome` | `drôme` | 238 | accented spelling 2,730 vs 238 |
| `craque` | `craquer` | 237 | accented spelling 1,934 vs 237 |
| `repond` | `répondre` | 235 | accented spelling 13,045 vs 235 |
| `clement` | `clément` | 234 | accented spelling 6,266 vs 234 |
| `rhone-alpes` | `rhône-alpes` | 234 | accented spelling 4,602 vs 234 |
| `benin` | `bénin` | 233 | accented spelling 4,819 vs 233 |
| `leopard` | `léopard` | 233 | accented spelling 1,773 vs 233 |
| `arome` | `arôme` | 231 | accented spelling 8,223 vs 231 |
| `mosaique` | `mosaïque` | 231 | accented spelling 3,843 vs 231 |
| `reussir` | `réussir` | 231 | accented spelling 53,422 vs 231 |
| `detective` | `détective` | 230 | accented spelling 2,695 vs 230 |
| `eglise` | `église` | 229 | accented spelling 52,200 vs 229 |
| `echappement` | `échappement` | 228 | accented spelling 4,408 vs 228 |
| `depend` | `dépendre` | 227 | accented spelling 12,886 vs 227 |
| `eugene` | `eugène` | 227 | accented spelling 2,644 vs 227 |
| `seminaire` | `séminaire` | 226 | accented spelling 17,280 vs 226 |
| `resolution` | `résolution` | 225 | accented spelling 29,456 vs 225 |
| `proximite` | `proximité` | 225 | accented spelling 59,041 vs 225 |
| `rafraichissement` | `rafraîchissement` | 225 | accented spelling 1,508 vs 225 |
| `resultats` | `résultat` | 223 | accented spelling 53,648 vs 223 |
| `reaction` | `réaction` | 221 | accented spelling 27,353 vs 221 |
| `reveil` | `réveil` | 219 | accented spelling 9,581 vs 219 |
| `precis` | `précis` | 219 | accented spelling 38,239 vs 219 |
| `delais` | `délai` | 219 | accented spelling 14,613 vs 219 |
| `epilation` | `épilation` | 218 | accented spelling 3,301 vs 218 |
| `theo` | `théo` | 217 | accented spelling 1,499 vs 217 |
| `gerald` | `gérald` | 217 | accented spelling 1,656 vs 217 |
| `desormais` | `désormais` | 216 | accented spelling 82,844 vs 216 |
| `lyceen` | `lycéen` | 215 | accented spelling 4,063 vs 215 |
| `speculoos` | `spéculoos` | 214 | accented spelling 1,206 vs 214 |
| `continue#cat` | `continuer` | 213 | accented spelling 3,091 vs 213 |
| `eliminer` | `éliminer` | 213 | accented spelling 22,099 vs 213 |
| `editer` | `éditer` | 212 | accented spelling 12,079 vs 212 |
| `eclat` | `éclat` | 212 | accented spelling 10,277 vs 212 |
| `photovoltaique` | `photovoltaïque` | 210 | accented spelling 4,919 vs 210 |
| `redaction` | `rédaction` | 209 | accented spelling 29,188 vs 209 |
| `etrangers` | `étranger` | 209 | accented spelling 12,615 vs 209 |
| `reduire` | `réduire` | 209 | accented spelling 76,437 vs 209 |
| `bruleur` | `brûleur` | 209 | accented spelling 1,857 vs 209 |
| `recent` | `récent` | 207 | accented spelling 31,095 vs 207 |
| `ecrin` | `écrin` | 206 | accented spelling 4,027 vs 206 |
| `prevu` | `prévoir` | 206 | accented spelling 22,837 vs 206 |
| `crea` | `créer` | 206 | accented spelling 1,146 vs 206 |
| `equitable` | `équitable` | 205 | accented spelling 7,909 vs 205 |
| `cosmetique` | `cosmétique` | 205 | accented spelling 10,266 vs 205 |
| `brulant` | `brûlant` | 205 | accented spelling 2,579 vs 205 |
| `memo` | `mémo` | 203 | accented spelling 1,181 vs 203 |
| `beyonce` | `beyoncé` | 203 | accented spelling 1,220 vs 203 |
| `detection` | `détection` | 202 | accented spelling 10,675 vs 202 |
| `valery` | `valéry` | 201 | accented spelling 1,200 vs 201 |
| `redemption` | `rédemption` | 201 | accented spelling 1,230 vs 201 |
| `evidence` | `évidence` | 199 | accented spelling 17,219 vs 199 |
| `neon` | `néon` | 199 | accented spelling 1,606 vs 199 |
| `economies` | `économie` | 198 | accented spelling 10,272 vs 198 |
| `detecteur` | `détecteur` | 198 | accented spelling 6,737 vs 198 |
| `evidement` | `évidement` | 198 | accented spelling 2,772 vs 198 |
| `evier` | `évier` | 198 | accented spelling 3,546 vs 198 |
| `patissier` | `pâtissier` | 198 | accented spelling 2,852 vs 198 |
| `europeenne` | `européen` | 197 | accented spelling 19,784 vs 197 |
| `veranda` | `véranda` | 195 | accented spelling 3,689 vs 195 |
| `ingredient` | `ingrédient` | 195 | accented spelling 21,373 vs 195 |
| `seance` | `séance` | 195 | accented spelling 52,739 vs 195 |
| `reussite` | `réussite` | 194 | accented spelling 32,563 vs 194 |
| `ingredients` | `ingrédient` | 194 | accented spelling 17,158 vs 194 |
| `createur` | `créateur` | 194 | accented spelling 21,820 vs 194 |
| `parente` | `parenté` | 193 | accented spelling 1,677 vs 193 |
| `deplacement` | `déplacement` | 193 | accented spelling 29,514 vs 193 |
| `echantillon` | `échantillon` | 193 | accented spelling 10,903 vs 193 |
| `celeste` | `céleste` | 193 | accented spelling 3,828 vs 193 |
| `cesar` | `césar` | 193 | accented spelling 4,738 vs 193 |
| `serieusement` | `sérieusement` | 192 | accented spelling 10,513 vs 192 |
| `jerusalem` | `jérusalem` | 192 | accented spelling 8,070 vs 192 |
| `regionale` | `régional` | 192 | accented spelling 9,511 vs 192 |
| `delai` | `délai` | 191 | accented spelling 68,137 vs 191 |
| `stereo` | `stéréo` | 191 | accented spelling 4,162 vs 191 |
| `couteuse` | `coûteux` | 190 | accented spelling 1,103 vs 190 |
| `bien-etre` | `bien-être` | 189 | accented spelling 30,794 vs 189 |
| `regulation` | `régulation` | 189 | accented spelling 11,270 vs 189 |
| `etat-major` | `état-major` | 189 | accented spelling 2,047 vs 189 |
| `hotellerie` | `hôtellerie` | 188 | accented spelling 4,525 vs 188 |
| `separation` | `séparation` | 188 | accented spelling 11,963 vs 188 |
| `legion` | `légion` | 188 | accented spelling 5,051 vs 188 |
| `ejaculation` | `éjaculation` | 188 | accented spelling 1,605 vs 188 |
| `irene` | `irène` | 187 | accented spelling 1,114 vs 187 |
| `litteraire` | `littéraire` | 187 | accented spelling 14,656 vs 187 |
| `evacuation` | `évacuation` | 185 | accented spelling 7,910 vs 185 |
| `identite` | `identité` | 184 | accented spelling 35,660 vs 184 |
| `exclusivite` | `exclusivité` | 184 | accented spelling 7,783 vs 184 |
| `epreuves` | `épreuve` | 182 | accented spelling 7,077 vs 182 |
| `brulure` | `brûlure` | 182 | accented spelling 3,045 vs 182 |
| `croisiere` | `croisière` | 182 | accented spelling 10,621 vs 182 |
| `coutent` | `coûter` | 182 | accented spelling 1,296 vs 182 |
| `quantite` | `quantité` | 181 | accented spelling 44,917 vs 181 |
| `felicitation` | `félicitation` | 180 | accented spelling 1,468 vs 180 |
| `besancon` | `besançon` | 180 | accented spelling 3,590 vs 180 |
| `consequence` | `conséquence` | 179 | accented spelling 37,521 vs 179 |
| `fee` | `fée` | 179 | accented spelling 6,853 vs 179 |
| `emincer` | `émincer` | 179 | accented spelling 3,117 vs 179 |
| `epoxy` | `époxy` | 178 | accented spelling 1,528 vs 178 |
| `etiquettes` | `étiquette` | 178 | accented spelling 4,002 vs 178 |
| `chateaux` | `château` | 177 | accented spelling 2,719 vs 177 |
| `litterature` | `littérature` | 177 | accented spelling 21,863 vs 177 |
| `gael` | `gaël` | 176 | accented spelling 1,316 vs 176 |
| `croitre` | `croître` | 176 | accented spelling 9,837 vs 176 |
| `moise` | `moïse` | 175 | accented spelling 2,880 vs 175 |
| `vallee` | `vallée` | 174 | accented spelling 22,443 vs 174 |
| `retroviseur` | `rétroviseur` | 173 | accented spelling 1,856 vs 173 |
| `ecraser` | `écraser` | 172 | accented spelling 8,015 vs 172 |
| `pedagogique` | `pédagogique` | 172 | accented spelling 23,667 vs 172 |
| `evident` | `évident` | 171 | accented spelling 20,596 vs 171 |
| `deguisement` | `déguisement` | 170 | accented spelling 6,445 vs 170 |
| `elaboration` | `élaboration` | 169 | accented spelling 15,626 vs 169 |
| `alinea` | `alinéa` | 169 | accented spelling 12,829 vs 169 |
| `equestre` | `équestre` | 168 | accented spelling 3,697 vs 168 |
| `recemment` | `récemment` | 168 | accented spelling 39,405 vs 168 |
| `herve` | `hervé` | 167 | accented spelling 6,642 vs 167 |
| `concu` | `concevoir` | 166 | accented spelling 17,508 vs 166 |
| `personnalite` | `personnalité` | 166 | accented spelling 27,439 vs 166 |
| `credits` | `crédit` | 166 | accented spelling 10,481 vs 166 |
| `beatrice` | `béatrice` | 166 | accented spelling 2,076 vs 166 |
| `recois` | `recevoir` | 165 | accented spelling 2,420 vs 165 |
| `recit` | `récit` | 165 | accented spelling 22,342 vs 165 |
| `ecart` | `écart` | 165 | accented spelling 14,676 vs 165 |
| `daniele` | `danièle` | 164 | accented spelling 960 vs 164 |
| `handicape` | `handicapé` | 163 | accented spelling 11,346 vs 163 |
| `specifique` | `spécifique` | 163 | accented spelling 46,329 vs 163 |
| `mineral` | `minéral` | 163 | accented spelling 10,105 vs 163 |
| `prevoir` | `prévoir` | 163 | accented spelling 88,298 vs 163 |
| `geant` | `géant` | 162 | accented spelling 19,538 vs 162 |
| `plonge` | `plonger` | 162 | accented spelling 1,708 vs 162 |
| `assistee` | `assister` | 162 | accented spelling 1,594 vs 162 |
| `renverse` | `renverser` | 161 | accented spelling 1,053 vs 161 |
| `ceramique` | `céramique` | 161 | accented spelling 9,987 vs 161 |
| `paye` | `payer` | 161 | accented spelling 6,224 vs 161 |
| `faience` | `faïence` | 161 | accented spelling 1,568 vs 161 |
| `diffuse` | `diffuser` | 160 | accented spelling 5,837 vs 160 |
| `nouveaute` | `nouveauté` | 160 | accented spelling 19,963 vs 160 |
| `emetteur` | `émetteur` | 160 | accented spelling 4,662 vs 160 |
| `regal` | `régal` | 160 | accented spelling 5,071 vs 160 |
| `democratie` | `démocratie` | 160 | accented spelling 24,425 vs 160 |
| `reflexe` | `réflexe` | 159 | accented spelling 4,746 vs 159 |
| `equivalent` | `équivalent` | 159 | accented spelling 19,811 vs 159 |
| `theodore` | `théodore` | 158 | accented spelling 942 vs 158 |
| `commercant` | `commerçant` | 158 | accented spelling 10,873 vs 158 |
| `heros` | `héros` | 158 | accented spelling 23,679 vs 158 |
| `egypte` | `égypte` | 158 | accented spelling 9,832 vs 158 |
| `hopitaux` | `hôpital` | 158 | accented spelling 4,652 vs 158 |
| `resistant` | `résistant` | 157 | accented spelling 17,637 vs 157 |
| `ecrans` | `écran` | 157 | accented spelling 7,053 vs 157 |
| `cooperation` | `coopération` | 157 | accented spelling 26,908 vs 157 |
| `aerien` | `aérien` | 156 | accented spelling 16,316 vs 156 |
| `solidarite` | `solidarité` | 155 | accented spelling 26,375 vs 155 |
| `liberation` | `libération` | 154 | accented spelling 20,170 vs 154 |
| `camescope` | `caméscope` | 154 | accented spelling 1,102 vs 154 |
| `eleveur` | `éleveur` | 153 | accented spelling 4,443 vs 153 |
| `eteindre` | `éteindre` | 153 | accented spelling 7,687 vs 153 |
| `musee` | `musée` | 153 | accented spelling 55,367 vs 153 |
| `amelioration` | `amélioration` | 153 | accented spelling 35,017 vs 153 |
| `bresil` | `brésil` | 153 | accented spelling 16,800 vs 153 |
| `conge` | `congé` | 152 | accented spelling 14,251 vs 152 |
| `preciser` | `préciser` | 152 | accented spelling 43,509 vs 152 |
| `caraibe` | `caraïbe` | 152 | accented spelling 1,112 vs 152 |
| `cecile` | `cécile` | 151 | accented spelling 5,385 vs 151 |
| `etabli` | `établir` | 150 | accented spelling 8,991 vs 150 |
| `revent` | `rêver` | 150 | accented spelling 1,105 vs 150 |
| `ecouteur` | `écouteur` | 150 | accented spelling 2,841 vs 150 |
| `modalites` | `modalité` | 150 | accented spelling 13,453 vs 150 |
| `cheminee` | `cheminée` | 150 | accented spelling 12,225 vs 150 |
| `referentiel` | `référentiel` | 150 | accented spelling 6,344 vs 150 |
| `publicite` | `publicité` | 149 | accented spelling 35,520 vs 149 |
| `disponibilite` | `disponibilité` | 149 | accented spelling 23,751 vs 149 |
| `pekin` | `pékin` | 149 | accented spelling 5,956 vs 149 |
| `diner` | `dîner` | 149 | accented spelling 20,133 vs 149 |
| `cine` | `ciné` | 148 | accented spelling 3,290 vs 148 |
| `serum` | `sérum` | 147 | accented spelling 3,796 vs 147 |
| `dechet` | `déchet` | 147 | accented spelling 17,600 vs 147 |
| `enigme` | `énigme` | 147 | accented spelling 4,445 vs 147 |
| `adaptee` | `adapter` | 147 | accented spelling 11,815 vs 147 |
| `rentree` | `rentrée` | 147 | accented spelling 29,704 vs 147 |
| `apprecier` | `apprécier` | 146 | accented spelling 45,412 vs 146 |
| `mecanicien` | `mécanicien` | 145 | accented spelling 2,550 vs 145 |
| `eloge` | `éloge` | 144 | accented spelling 2,440 vs 144 |
| `repondu` | `répondre` | 144 | accented spelling 9,878 vs 144 |
| `georgie` | `géorgie` | 144 | accented spelling 2,324 vs 144 |
| `prevenir` | `prévenir` | 143 | accented spelling 26,937 vs 143 |
| `chatain` | `châtain` | 142 | accented spelling 894 vs 142 |
| `amenager` | `aménager` | 142 | accented spelling 12,989 vs 142 |
| `sete` | `sète` | 141 | accented spelling 1,380 vs 141 |
| `rebellion` | `rébellion` | 140 | accented spelling 3,266 vs 140 |
| `regis` | `régir` | 140 | accented spelling 1,488 vs 140 |
| `blinde` | `blindé` | 140 | accented spelling 1,881 vs 140 |
| `equitation` | `équitation` | 140 | accented spelling 3,775 vs 140 |
| `regulateur` | `régulateur` | 139 | accented spelling 5,715 vs 139 |
| `bouches-du-rhone` | `bouches-du-rhône` | 139 | accented spelling 2,124 vs 139 |
| `spe` | `spé` | 138 | accented spelling 909 vs 138 |
| `infidele` | `infidèle` | 138 | accented spelling 1,311 vs 138 |
| `melanger` | `mélanger` | 138 | accented spelling 42,498 vs 138 |
| `difficulte` | `difficulté` | 137 | accented spelling 46,647 vs 137 |
| `batir` | `bâtir` | 137 | accented spelling 9,837 vs 137 |
| `ethique` | `éthique` | 137 | accented spelling 15,061 vs 137 |
| `immediatement` | `immédiatement` | 137 | accented spelling 37,990 vs 137 |
| `compiegne` | `compiègne` | 137 | accented spelling 1,354 vs 137 |
| `speciale` | `spécial` | 137 | accented spelling 11,975 vs 137 |
| `emulateur` | `émulateur` | 136 | accented spelling 1,562 vs 136 |
| `electron` | `électron` | 135 | accented spelling 1,267 vs 135 |
| `generaux` | `général` | 135 | accented spelling 6,338 vs 135 |
| `ardeche` | `ardèche` | 135 | accented spelling 3,856 vs 135 |
| `verification` | `vérification` | 134 | accented spelling 16,776 vs 134 |
| `prepa` | `prépa` | 134 | accented spelling 2,678 vs 134 |
| `barriere` | `barrière` | 133 | accented spelling 10,808 vs 133 |
| `phenix` | `phénix` | 133 | accented spelling 988 vs 133 |
| `theorie` | `théorie` | 133 | accented spelling 23,153 vs 133 |
| `departemental` | `départemental` | 133 | accented spelling 14,685 vs 133 |
| `eternelle` | `éternel` | 132 | accented spelling 2,450 vs 132 |
| `cliche` | `cliché` | 132 | accented spelling 9,070 vs 132 |
| `soirees` | `soirée` | 132 | accented spelling 7,213 vs 132 |
| `cameras` | `caméra` | 131 | accented spelling 4,466 vs 131 |
| `editions` | `édition` | 131 | accented spelling 13,113 vs 131 |
| `barca` | `barça` | 131 | accented spelling 2,086 vs 131 |
| `secretariat` | `secrétariat` | 131 | accented spelling 8,848 vs 131 |
| `balneo` | `balnéo` | 131 | accented spelling 692 vs 131 |
| `conseillere` | `conseillère` | 130 | accented spelling 5,663 vs 130 |
| `oter` | `ôter` | 130 | accented spelling 3,572 vs 130 |
| `detente` | `détente` | 129 | accented spelling 20,156 vs 129 |
| `angelique` | `angélique` | 129 | accented spelling 2,018 vs 129 |
| `economiste` | `économiste` | 129 | accented spelling 5,477 vs 129 |
| `mobilite` | `mobilité` | 128 | accented spelling 24,816 vs 128 |
| `ales` | `alès` | 128 | accented spelling 1,064 vs 128 |
| `reputation` | `réputation` | 128 | accented spelling 15,213 vs 128 |
| `hotes` | `hôte` | 128 | accented spelling 8,777 vs 128 |
| `mechant` | `méchant` | 127 | accented spelling 9,098 vs 127 |
| `deplacer` | `déplacer` | 127 | accented spelling 12,999 vs 127 |
| `thailandais` | `thaïlandais` | 127 | accented spelling 2,146 vs 127 |
| `ecurie` | `écurie` | 127 | accented spelling 3,428 vs 127 |
| `frejus` | `fréjus` | 126 | accented spelling 1,032 vs 126 |
| `demarrer` | `démarrer` | 126 | accented spelling 21,604 vs 126 |
| `reversible` | `réversible` | 126 | accented spelling 3,683 vs 126 |
| `abbe` | `abbé` | 126 | accented spelling 5,201 vs 126 |
| `seoul` | `séoul` | 126 | accented spelling 1,382 vs 126 |
| `veronique` | `véronique` | 126 | accented spelling 4,785 vs 126 |
| `haute-saone` | `haute-saône` | 126 | accented spelling 810 vs 126 |
| `fantome` | `fantôme` | 125 | accented spelling 5,860 vs 125 |
| `creteil` | `créteil` | 125 | accented spelling 2,142 vs 125 |
| `etats` | `état` | 125 | accented spelling 14,943 vs 125 |
| `editeurs` | `éditeur` | 124 | accented spelling 4,978 vs 124 |
| `economiser` | `économiser` | 124 | accented spelling 11,979 vs 124 |
| `opportunite` | `opportunité` | 123 | accented spelling 24,862 vs 123 |
| `encaisse` | `encaisser` | 123 | accented spelling 674 vs 123 |
| `resolu` | `résoudre` | 122 | accented spelling 3,752 vs 122 |
| `taiwanais` | `taïwanais` | 122 | accented spelling 806 vs 122 |
| `amelie` | `amélie` | 122 | accented spelling 3,516 vs 122 |
| `penetration` | `pénétration` | 122 | accented spelling 4,235 vs 122 |
| `decouvre` | `découvrir` | 121 | accented spelling 10,920 vs 121 |
| `portes` | `porter` | 121 | accented spelling 2,563 vs 121 |
| `karate` | `karaté` | 121 | accented spelling 1,334 vs 121 |
| `etudiants` | `étudiant` | 121 | accented spelling 30,436 vs 121 |
| `preparateur` | `préparateur` | 120 | accented spelling 1,748 vs 120 |
| `gisele` | `gisèle` | 120 | accented spelling 816 vs 120 |
| `celebration` | `célébration` | 120 | accented spelling 7,261 vs 120 |
| `hesiter` | `hésiter` | 120 | accented spelling 47,429 vs 120 |
| `entrepot` | `entrepôt` | 120 | accented spelling 6,095 vs 120 |
| `mouille` | `mouiller` | 120 | accented spelling 1,276 vs 120 |
| `elimination` | `élimination` | 120 | accented spelling 8,656 vs 120 |
| `la-bas` | `là-bas` | 119 | accented spelling 11,699 vs 119 |
| `lecon` | `leçon` | 119 | accented spelling 13,889 vs 119 |
| `defendre` | `défendre` | 119 | accented spelling 25,345 vs 119 |
| `nucleaire` | `nucléaire` | 119 | accented spelling 21,570 vs 119 |
| `evoluer` | `évoluer` | 118 | accented spelling 33,699 vs 118 |
| `creature` | `créature` | 118 | accented spelling 8,077 vs 118 |
| `napoleon` | `napoléon` | 118 | accented spelling 5,702 vs 118 |
| `renover` | `rénover` | 117 | accented spelling 10,365 vs 117 |
| `faculte` | `faculté` | 117 | accented spelling 15,947 vs 117 |
| `depression` | `dépression` | 116 | accented spelling 10,330 vs 116 |
| `demonstration` | `démonstration` | 116 | accented spelling 11,813 vs 116 |
| `alle` | `aller` | 116 | accented spelling 7,692 vs 116 |
| `e-reputation` | `e-réputation` | 116 | accented spelling 1,431 vs 116 |
| `competent` | `compétent` | 116 | accented spelling 13,986 vs 116 |
| `evoquant` | `évoquer` | 115 | accented spelling 1,963 vs 115 |
| `temoin` | `témoin` | 115 | accented spelling 24,072 vs 115 |
| `demarre` | `démarrer` | 115 | accented spelling 5,131 vs 115 |
| `delicieux` | `délicieux` | 115 | accented spelling 21,214 vs 115 |
| `prefet` | `préfet` | 114 | accented spelling 10,858 vs 114 |
| `epoux` | `époux` | 113 | accented spelling 8,613 vs 113 |
| `specification` | `spécification` | 113 | accented spelling 5,272 vs 113 |
| `decorer` | `décorer` | 113 | accented spelling 17,434 vs 113 |
| `eventuel` | `éventuel` | 112 | accented spelling 18,691 vs 112 |
| `strategies` | `stratégie` | 112 | accented spelling 8,408 vs 112 |
| `interessent` | `intéresser` | 112 | accented spelling 3,446 vs 112 |
| `decider` | `décider` | 111 | accented spelling 68,141 vs 111 |
| `karaoke` | `karaoké` | 111 | accented spelling 1,421 vs 111 |
| `delice` | `délice` | 111 | accented spelling 5,686 vs 111 |
| `equation` | `équation` | 111 | accented spelling 4,245 vs 111 |
| `educatrice` | `éducatrice` | 110 | accented spelling 1,083 vs 110 |
| `liberal` | `libéral` | 110 | accented spelling 11,330 vs 110 |
| `dechets` | `déchet` | 110 | accented spelling 14,675 vs 110 |
| `debouchage` | `débouchage` | 110 | accented spelling 2,218 vs 110 |
| `resoudre` | `résoudre` | 109 | accented spelling 27,907 vs 109 |
| `epais` | `épais` | 109 | accented spelling 13,602 vs 109 |
| `bucheron` | `bûcheron` | 109 | accented spelling 695 vs 109 |
| `experimental` | `expérimental` | 109 | accented spelling 4,575 vs 109 |
| `methodologie` | `méthodologie` | 109 | accented spelling 7,775 vs 109 |
| `resister` | `résister` | 109 | accented spelling 16,426 vs 109 |
| `acquerir` | `acquérir` | 108 | accented spelling 35,339 vs 108 |
| `etrier` | `étrier` | 108 | accented spelling 1,161 vs 108 |
| `eclater` | `éclater` | 108 | accented spelling 8,622 vs 108 |
| `creatif` | `créatif` | 107 | accented spelling 15,839 vs 107 |
| `detruire` | `détruire` | 107 | accented spelling 19,892 vs 107 |
| `prevoyance` | `prévoyance` | 106 | accented spelling 5,830 vs 106 |
| `coincidence` | `coïncidence` | 106 | accented spelling 2,181 vs 106 |
| `independance` | `indépendance` | 105 | accented spelling 17,871 vs 105 |
| `leopold` | `léopold` | 105 | accented spelling 1,294 vs 105 |
| `discretion` | `discrétion` | 105 | accented spelling 6,501 vs 105 |
| `ecureuil` | `écureuil` | 104 | accented spelling 1,794 vs 104 |
| `noue` | `nouer` | 104 | accented spelling 623 vs 104 |
| `neanmoins` | `néanmoins` | 104 | accented spelling 33,113 vs 104 |
| `enigmes` | `énigme` | 104 | accented spelling 1,691 vs 104 |
| `copropriete` | `copropriété` | 104 | accented spelling 7,327 vs 104 |
| `reparer` | `réparer` | 103 | accented spelling 14,911 vs 103 |
| `veritablement` | `véritablement` | 103 | accented spelling 8,415 vs 103 |
| `immediate` | `immédiat` | 103 | accented spelling 5,762 vs 103 |
| `frequence` | `fréquence` | 102 | accented spelling 21,276 vs 102 |
| `naif` | `naïf` | 102 | accented spelling 3,005 vs 102 |
| `specialement` | `spécialement` | 102 | accented spelling 24,084 vs 102 |
| `foulee` | `foulée` | 102 | accented spelling 5,256 vs 102 |
| `majorite` | `majorité` | 102 | accented spelling 45,586 vs 102 |
| `regulier` | `régulier` | 102 | accented spelling 22,991 vs 102 |
| `megapixel` | `mégapixel` | 102 | accented spelling 935 vs 102 |
| `emulsion` | `émulsion` | 102 | accented spelling 1,203 vs 102 |
| `haitien` | `haïtien` | 102 | accented spelling 2,342 vs 102 |
| `comprehension` | `compréhension` | 101 | accented spelling 20,244 vs 101 |
| `guerilla` | `guérilla` | 101 | accented spelling 1,042 vs 101 |
| `roti` | `rôti` | 101 | accented spelling 3,047 vs 101 |
| `marlene` | `marlène` | 101 | accented spelling 770 vs 101 |
| `defis` | `défi` | 101 | accented spelling 9,098 vs 101 |
| `numeros` | `numéro` | 100 | accented spelling 6,131 vs 100 |
| `moi-meme` | `moi-même` | 100 | accented spelling 12,927 vs 100 |
| `attrape` | `attraper` | 100 | accented spelling 886 vs 100 |
| `illustree` | `illustrer` | 100 | accented spelling 1,355 vs 100 |
| `defend` | `défendre` | 99 | accented spelling 2,402 vs 99 |
| `eduquer` | `éduquer` | 99 | accented spelling 3,458 vs 99 |
| `senat` | `sénat` | 99 | accented spelling 13,053 vs 99 |
| `chatelet` | `châtelet` | 98 | accented spelling 995 vs 98 |
| `baccalaureat` | `baccalauréat` | 98 | accented spelling 7,092 vs 98 |
| `mathematique` | `mathématique` | 98 | accented spelling 3,816 vs 98 |
| `melenchon` | `mélenchon` | 98 | accented spelling 2,444 vs 98 |
| `democratique` | `démocratique` | 98 | accented spelling 13,923 vs 98 |
| `chateauroux` | `châteauroux` | 98 | accented spelling 790 vs 98 |
| `autorite` | `autorité` | 98 | accented spelling 53,505 vs 98 |
| `enchere` | `enchère` | 98 | accented spelling 5,722 vs 98 |
| `seduction` | `séduction` | 98 | accented spelling 4,392 vs 98 |
| `aussitot` | `aussitôt` | 98 | accented spelling 10,797 vs 98 |
| `hebergeur` | `hébergeur` | 98 | accented spelling 4,277 vs 98 |
| `prostituee` | `prostituée` | 98 | accented spelling 2,637 vs 98 |
| `aurelie` | `aurélie` | 97 | accented spelling 3,160 vs 97 |
| `equinoxe` | `équinoxe` | 97 | accented spelling 502 vs 97 |
| `koweit` | `koweït` | 97 | accented spelling 840 vs 97 |
| `nous-meme` | `nous-même` | 97 | accented spelling 1,402 vs 97 |
| `conde` | `condé` | 97 | accented spelling 906 vs 97 |
| `petrole` | `pétrole` | 97 | accented spelling 16,885 vs 97 |
| `medoc` | `médoc` | 96 | accented spelling 1,245 vs 96 |
| `etendre` | `étendre` | 96 | accented spelling 15,333 vs 96 |
| `educative` | `éducatif` | 96 | accented spelling 2,201 vs 96 |
| `etrangement` | `étrangement` | 95 | accented spelling 2,242 vs 95 |
| `merignac` | `mérignac` | 95 | accented spelling 1,186 vs 95 |
| `erable` | `érable` | 95 | accented spelling 4,950 vs 95 |
| `poignee` | `poignée` | 95 | accented spelling 18,180 vs 95 |
| `acne` | `acné` | 95 | accented spelling 3,887 vs 95 |
| `recepteur` | `récepteur` | 95 | accented spelling 5,494 vs 95 |
| `eolien` | `éolien` | 95 | accented spelling 2,815 vs 95 |
| `volonte` | `volonté` | 95 | accented spelling 44,741 vs 95 |
| `ecusson` | `écusson` | 95 | accented spelling 712 vs 95 |
| `medicale` | `médical` | 95 | accented spelling 9,782 vs 95 |
| `bresilien` | `brésilien` | 95 | accented spelling 8,294 vs 95 |
| `charlene` | `charlène` | 95 | accented spelling 500 vs 95 |
| `supplement` | `supplément` | 94 | accented spelling 13,734 vs 94 |
| `egal` | `égal` | 94 | accented spelling 16,900 vs 94 |
| `kone` | `koné` | 94 | accented spelling 668 vs 94 |
| `gateaux` | `gâteau` | 94 | accented spelling 4,486 vs 94 |
| `dietetique` | `diététique` | 94 | accented spelling 3,303 vs 94 |
| `meditation` | `méditation` | 93 | accented spelling 10,150 vs 93 |
| `mecanisme` | `mécanisme` | 93 | accented spelling 17,176 vs 93 |
| `leman` | `léman` | 93 | accented spelling 1,726 vs 93 |
| `seville` | `séville` | 93 | accented spelling 2,334 vs 93 |
| `magnetique` | `magnétique` | 92 | accented spelling 8,687 vs 92 |
| `videoprojecteur` | `vidéoprojecteur` | 92 | accented spelling 1,390 vs 92 |
| `demission` | `démission` | 92 | accented spelling 6,490 vs 92 |
| `eugenie` | `eugénie` | 92 | accented spelling 822 vs 92 |
| `definir` | `définir` | 92 | accented spelling 50,538 vs 92 |
| `gyneco` | `gynéco` | 92 | accented spelling 749 vs 92 |
| `adequat` | `adéquat` | 92 | accented spelling 8,052 vs 92 |
| `remuneration` | `rémunération` | 92 | accented spelling 17,291 vs 92 |
| `geographique` | `géographique` | 92 | accented spelling 15,344 vs 92 |
| `elargissement` | `élargissement` | 92 | accented spelling 2,762 vs 92 |
| `replication` | `réplication` | 92 | accented spelling 804 vs 92 |
| `depasser` | `dépasser` | 91 | accented spelling 30,289 vs 91 |
| `definitivement` | `définitivement` | 91 | accented spelling 15,178 vs 91 |
| `inconvenient` | `inconvénient` | 91 | accented spelling 7,785 vs 91 |
| `nepal` | `népal` | 91 | accented spelling 2,124 vs 91 |
| `pepite` | `pépite` | 91 | accented spelling 3,793 vs 91 |
| `recup` | `récup` | 91 | accented spelling 1,485 vs 91 |
| `prealable` | `préalable` | 91 | accented spelling 24,996 vs 91 |
| `echographie` | `échographie` | 91 | accented spelling 1,978 vs 91 |
| `episodes` | `épisode` | 90 | accented spelling 7,579 vs 90 |
| `comedie` | `comédie` | 90 | accented spelling 12,530 vs 90 |
| `chargee` | `charger` | 90 | accented spelling 7,573 vs 90 |
| `lui-meme` | `lui-même` | 90 | accented spelling 37,846 vs 90 |
| `apero` | `apéro` | 90 | accented spelling 4,487 vs 90 |
| `agglomeration` | `agglomération` | 90 | accented spelling 10,516 vs 90 |
| `paques` | `pâques` | 90 | accented spelling 9,766 vs 90 |
| `gue` | `gué` | 90 | accented spelling 762 vs 90 |
| `proprete` | `propreté` | 89 | accented spelling 6,972 vs 89 |
| `negative` | `négatif` | 89 | accented spelling 2,963 vs 89 |
| `oreal` | `oréal` | 89 | accented spelling 2,174 vs 89 |
| `gregoire` | `grégoire` | 89 | accented spelling 2,544 vs 89 |
| `chomeur` | `chômeur` | 89 | accented spelling 2,971 vs 89 |
| `bien-sur` | `bien-sûr` | 88 | accented spelling 1,074 vs 88 |
| `nationalite` | `nationalité` | 88 | accented spelling 10,007 vs 88 |
| `role` | `rôle` | 88 | accented spelling 93,072 vs 88 |
| `mekong` | `mékong` | 88 | accented spelling 1,020 vs 88 |
| `honnetement` | `honnêtement` | 88 | accented spelling 3,132 vs 88 |
| `adhesif` | `adhésif` | 87 | accented spelling 5,282 vs 87 |
| `mathematiques` | `mathématiques` | 87 | accented spelling 17,345 vs 87 |
| `agrement` | `agrément` | 87 | accented spelling 7,950 vs 87 |
| `reponses` | `réponse` | 87 | accented spelling 22,182 vs 87 |
| `affutage` | `affûtage` | 87 | accented spelling 477 vs 87 |
| `evolutions` | `évolution` | 87 | accented spelling 5,999 vs 87 |
| `recoivent` | `recevoir` | 86 | accented spelling 3,690 vs 86 |
| `renaitre` | `renaître` | 86 | accented spelling 6,611 vs 86 |
| `strategique` | `stratégique` | 86 | accented spelling 22,440 vs 86 |
| `severe` | `sévère` | 86 | accented spelling 8,682 vs 86 |
| `credence` | `crédence` | 86 | accented spelling 596 vs 86 |
| `salaries` | `salarié` | 86 | accented spelling 22,495 vs 86 |
| `mediation` | `médiation` | 86 | accented spelling 7,336 vs 86 |
| `rehabilitation` | `réhabilitation` | 86 | accented spelling 5,027 vs 86 |
| `monetaire` | `monétaire` | 86 | accented spelling 10,157 vs 86 |
| `reveiller` | `réveiller` | 85 | accented spelling 7,492 vs 85 |
| `sejours` | `séjour` | 85 | accented spelling 5,932 vs 85 |
| `ethanol` | `éthanol` | 85 | accented spelling 1,043 vs 85 |
| `renee` | `renaître` | 85 | accented spelling 715 vs 85 |
| `ecuries` | `écurie` | 85 | accented spelling 776 vs 85 |
| `traore` | `traoré` | 85 | accented spelling 1,484 vs 85 |
| `determiner` | `déterminer` | 84 | accented spelling 38,235 vs 84 |
| `supermarche` | `supermarché` | 84 | accented spelling 6,626 vs 84 |
| `equiper` | `équiper` | 84 | accented spelling 34,558 vs 84 |
| `percu` | `percevoir` | 84 | accented spelling 2,268 vs 84 |
| `itineraire` | `itinéraire` | 84 | accented spelling 13,755 vs 84 |
| `randonnee` | `randonnée` | 84 | accented spelling 24,435 vs 84 |
| `therapie` | `thérapie` | 84 | accented spelling 9,620 vs 84 |
| `derange` | `déranger` | 84 | accented spelling 2,700 vs 84 |
| `separer` | `séparer` | 83 | accented spelling 21,211 vs 83 |
| `indonesie` | `indonésie` | 83 | accented spelling 4,374 vs 83 |
| `asterix` | `astérix` | 83 | accented spelling 1,604 vs 83 |
| `benevolat` | `bénévolat` | 83 | accented spelling 2,287 vs 83 |
| `maghrebin` | `maghrébin` | 83 | accented spelling 892 vs 83 |
| `ecru` | `écru` | 82 | accented spelling 1,083 vs 82 |
| `demonter` | `démonter` | 82 | accented spelling 5,091 vs 82 |
| `echangeur` | `échangeur` | 82 | accented spelling 2,037 vs 82 |
| `prises` | `priser` | 82 | accented spelling 582 vs 82 |
| `veterinaire` | `vétérinaire` | 82 | accented spelling 8,636 vs 82 |
| `diabete` | `diabète` | 82 | accented spelling 8,701 vs 82 |
| `epine` | `épine` | 82 | accented spelling 1,717 vs 82 |
| `methodes` | `méthode` | 82 | accented spelling 18,719 vs 82 |
| `ariege` | `ariège` | 82 | accented spelling 1,546 vs 82 |
| `revoila` | `revoilà` | 81 | accented spelling 1,424 vs 81 |
| `residences` | `résidence` | 81 | accented spelling 3,769 vs 81 |
| `geographie` | `géographie` | 81 | accented spelling 7,338 vs 81 |
| `reponds` | `répondre` | 81 | accented spelling 1,750 vs 81 |
| `detournement` | `détournement` | 81 | accented spelling 3,348 vs 81 |
| `spontanee` | `spontané` | 80 | accented spelling 1,231 vs 80 |
| `limitee` | `limiter` | 80 | accented spelling 9,238 vs 80 |
| `echangez` | `échanger` | 80 | accented spelling 402 vs 80 |
| `debute` | `débuter` | 80 | accented spelling 9,612 vs 80 |
| `specifiques` | `spécifique` | 80 | accented spelling 16,022 vs 80 |
| `oceans` | `océan` | 80 | accented spelling 2,111 vs 80 |
| `precieux` | `précieux` | 79 | accented spelling 22,366 vs 79 |
| `collectivites` | `collectivité` | 79 | accented spelling 12,092 vs 79 |
| `esperance` | `espérance` | 79 | accented spelling 6,202 vs 79 |
| `erection` | `érection` | 79 | accented spelling 3,010 vs 79 |
| `echelon` | `échelon` | 79 | accented spelling 3,436 vs 79 |
| `eperon` | `éperon` | 79 | accented spelling 552 vs 79 |
| `delicieuse` | `délicieux` | 79 | accented spelling 3,494 vs 79 |
| `detour` | `détour` | 79 | accented spelling 8,260 vs 79 |
| `herme` | `hermé` | 79 | accented spelling 640 vs 79 |
| `fiscalite` | `fiscalité` | 79 | accented spelling 8,232 vs 79 |
| `cope` | `copé` | 79 | accented spelling 1,873 vs 79 |
| `pensees` | `pensée` | 78 | accented spelling 8,316 vs 78 |
| `emotions` | `émotion` | 78 | accented spelling 10,563 vs 78 |
| `actives` | `activer` | 78 | accented spelling 590 vs 78 |
| `magnesium` | `magnésium` | 78 | accented spelling 4,089 vs 78 |
| `elle-meme` | `elle-même` | 78 | accented spelling 18,795 vs 78 |
| `agree` | `agréer` | 78 | accented spelling 3,564 vs 78 |
| `operationnel` | `opérationnel` | 78 | accented spelling 14,142 vs 78 |
| `cherie` | `chérie` | 78 | accented spelling 3,194 vs 78 |
| `hetero` | `hétéro` | 78 | accented spelling 832 vs 78 |
| `repondez` | `répondre` | 78 | accented spelling 1,725 vs 78 |
| `assidument` | `assidûment` | 78 | accented spelling 402 vs 78 |
| `routiere` | `routier` | 78 | accented spelling 4,089 vs 78 |
| `caid` | `caïd` | 78 | accented spelling 748 vs 78 |
| `chatellerault` | `châtellerault` | 78 | accented spelling 430 vs 78 |
| `tonalite` | `tonalité` | 77 | accented spelling 2,705 vs 77 |
| `definitif` | `définitif` | 77 | accented spelling 12,378 vs 77 |
| `harcelement` | `harcèlement` | 77 | accented spelling 6,395 vs 77 |
| `felin` | `félin` | 77 | accented spelling 2,047 vs 77 |
| `generaliste` | `généraliste` | 77 | accented spelling 7,092 vs 77 |
| `secu` | `sécu` | 77 | accented spelling 1,456 vs 77 |
| `prevue` | `prévoir` | 77 | accented spelling 13,800 vs 77 |
| `emergence` | `émergence` | 77 | accented spelling 7,106 vs 77 |
| `presidente` | `présidente` | 77 | accented spelling 15,687 vs 77 |
| `assener` | `asséner` | 77 | accented spelling 725 vs 77 |
| `pyrenees-orientales` | `pyrénées-orientales` | 77 | accented spelling 1,080 vs 77 |
| `rateau` | `râteau` | 77 | accented spelling 630 vs 77 |
| `impots` | `impôt` | 77 | accented spelling 9,648 vs 77 |
| `seduire` | `séduire` | 77 | accented spelling 15,536 vs 77 |
| `metaux` | `métal` | 77 | accented spelling 4,121 vs 77 |
| `nee` | `naître` | 76 | accented spelling 9,046 vs 76 |
| `hehe` | `héhé` | 76 | accented spelling 1,024 vs 76 |
| `humanite` | `humanité` | 76 | accented spelling 21,882 vs 76 |
| `anti-age` | `anti-âge` | 76 | accented spelling 2,132 vs 76 |
| `speciaux` | `spécial` | 76 | accented spelling 6,006 vs 76 |
| `resurrection` | `résurrection` | 76 | accented spelling 2,904 vs 76 |
| `samourai` | `samouraï` | 76 | accented spelling 856 vs 76 |
| `immediat` | `immédiat` | 76 | accented spelling 17,030 vs 76 |
| `legislation` | `législation` | 76 | accented spelling 14,971 vs 76 |
| `periscolaire` | `périscolaire` | 75 | accented spelling 1,770 vs 75 |
| `recap` | `récap` | 75 | accented spelling 625 vs 75 |
| `peripherie` | `périphérie` | 75 | accented spelling 3,332 vs 75 |
| `benefice` | `bénéfice` | 75 | accented spelling 21,464 vs 75 |
| `devoile` | `dévoiler` | 75 | accented spelling 10,156 vs 75 |
| `batonnet` | `bâtonnet` | 75 | accented spelling 1,188 vs 75 |
| `adhesion` | `adhésion` | 75 | accented spelling 13,812 vs 75 |
| `diners` | `dîner` | 75 | accented spelling 832 vs 75 |
| `mace` | `macé` | 75 | accented spelling 384 vs 75 |
| `independante` | `indépendant` | 75 | accented spelling 7,403 vs 75 |
| `saint-petersbourg` | `saint-pétersbourg` | 74 | accented spelling 1,506 vs 74 |
| `debuter` | `débuter` | 74 | accented spelling 22,705 vs 74 |
| `aeronautique` | `aéronautique` | 74 | accented spelling 5,953 vs 74 |
| `feminine` | `féminin` | 74 | accented spelling 5,284 vs 74 |
| `batard` | `bâtard` | 74 | accented spelling 551 vs 74 |
| `debriefing` | `débriefing` | 74 | accented spelling 370 vs 74 |
| `definitions` | `définition` | 73 | accented spelling 3,137 vs 73 |
| `evangiles` | `évangile` | 73 | accented spelling 383 vs 73 |
| `etions` | `être` | 73 | accented spelling 7,793 vs 73 |
| `rodeo` | `rodéo` | 73 | accented spelling 385 vs 73 |
| `elargir` | `élargir` | 73 | accented spelling 9,529 vs 73 |
| `materiau` | `matériau` | 73 | accented spelling 34,630 vs 73 |
| `vegetal` | `végétal` | 73 | accented spelling 15,638 vs 73 |
| `reelle` | `réel` | 73 | accented spelling 10,644 vs 73 |
| `genereuse` | `généreux` | 73 | accented spelling 2,156 vs 73 |
| `emissions` | `émission` | 73 | accented spelling 10,729 vs 73 |
| `affinite` | `affinité` | 73 | accented spelling 2,615 vs 73 |
| `bucher` | `bûcher` | 73 | accented spelling 747 vs 73 |
| `presqu'ile` | `presqu'île` | 73 | accented spelling 986 vs 73 |
| `pretre` | `prêtre` | 73 | accented spelling 9,439 vs 73 |
| `delegation` | `délégation` | 73 | accented spelling 15,392 vs 73 |
| `manipule` | `manipuler` | 72 | accented spelling 581 vs 72 |
| `modelisme` | `modélisme` | 72 | accented spelling 972 vs 72 |
| `prevision` | `prévision` | 72 | accented spelling 10,876 vs 72 |
| `ragout` | `ragoût` | 72 | accented spelling 848 vs 72 |
| `profondement` | `profondément` | 72 | accented spelling 12,440 vs 72 |
| `moderation` | `modération` | 72 | accented spelling 8,004 vs 72 |
| `eclairer` | `éclairer` | 72 | accented spelling 10,301 vs 72 |
| `toure` | `touré` | 72 | accented spelling 1,654 vs 72 |
| `eleveurs` | `éleveur` | 72 | accented spelling 2,224 vs 72 |
| `peritel` | `péritel` | 72 | accented spelling 464 vs 72 |
| `dependance` | `dépendance` | 71 | accented spelling 10,523 vs 71 |
| `consequent` | `conséquent` | 71 | accented spelling 25,340 vs 71 |
| `receptionniste` | `réceptionniste` | 71 | accented spelling 605 vs 71 |
| `presqu’ile` | `presqu’île` | 71 | accented spelling 935 vs 71 |
| `cavaliere` | `cavalière` | 71 | accented spelling 669 vs 71 |
| `retractation` | `rétractation` | 71 | accented spelling 6,230 vs 71 |
| `evolutif` | `évolutif` | 71 | accented spelling 4,016 vs 71 |
| `fev` | `fév` | 71 | accented spelling 1,132 vs 71 |
| `etangs` | `étang` | 71 | accented spelling 960 vs 71 |
| `bonsai` | `bonsaï` | 71 | accented spelling 493 vs 71 |
| `gacher` | `gâcher` | 71 | accented spelling 3,770 vs 71 |
| `guerin` | `guérin` | 71 | accented spelling 848 vs 71 |
| `marechal` | `maréchal` | 71 | accented spelling 3,283 vs 71 |
| `specimen` | `spécimen` | 71 | accented spelling 1,613 vs 71 |
| `ismael` | `ismaël` | 70 | accented spelling 573 vs 70 |
| `coordonnees` | `coordonnée` | 70 | accented spelling 10,076 vs 70 |
| `passionne` | `passionné` | 70 | accented spelling 18,867 vs 70 |
| `hater` | `hâter` | 70 | accented spelling 755 vs 70 |
| `concue` | `concevoir` | 70 | accented spelling 7,214 vs 70 |
| `kleber` | `kléber` | 70 | accented spelling 394 vs 70 |
| `cuisiniere` | `cuisinière` | 70 | accented spelling 3,123 vs 70 |
| `baisee` | `baiser` | 70 | accented spelling 668 vs 70 |
| `goutez` | `goûter` | 69 | accented spelling 536 vs 69 |
| `mineraux` | `minéral` | 69 | accented spelling 4,843 vs 69 |
| `bemol` | `bémol` | 69 | accented spelling 3,502 vs 69 |
| `petition` | `pétition` | 69 | accented spelling 6,422 vs 69 |
| `collectivite` | `collectivité` | 69 | accented spelling 21,324 vs 69 |
| `speciales` | `spécial` | 69 | accented spelling 7,123 vs 69 |
| `detruit` | `détruire` | 69 | accented spelling 4,055 vs 69 |
| `maconnerie` | `maçonnerie` | 69 | accented spelling 4,263 vs 69 |
| `telecommunications` | `télécommunication` | 68 | accented spelling 2,754 vs 68 |
| `budgetaire` | `budgétaire` | 68 | accented spelling 11,517 vs 68 |
| `peri` | `périr` | 68 | accented spelling 692 vs 68 |
| `eclats` | `éclat` | 68 | accented spelling 1,826 vs 68 |
| `hierarchie` | `hiérarchie` | 68 | accented spelling 5,617 vs 68 |
| `libertes` | `liberté` | 68 | accented spelling 7,845 vs 68 |
| `clemence` | `clémence` | 68 | accented spelling 1,970 vs 68 |
| `pepin` | `pépin` | 67 | accented spelling 2,356 vs 67 |
| `pedal` | `pédal` | 67 | accented spelling 532 vs 67 |
| `depistage` | `dépistage` | 67 | accented spelling 6,716 vs 67 |
| `deploiement` | `déploiement` | 67 | accented spelling 12,071 vs 67 |
| `montlucon` | `montluçon` | 67 | accented spelling 700 vs 67 |
| `montelimar` | `montélimar` | 66 | accented spelling 832 vs 66 |
| `huppe` | `huppé` | 66 | accented spelling 494 vs 66 |
| `epaisse` | `épais` | 66 | accented spelling 3,459 vs 66 |
| `synthetique` | `synthétique` | 66 | accented spelling 9,141 vs 66 |
| `gerardmer` | `gérardmer` | 66 | accented spelling 600 vs 66 |
| `detecter` | `détecter` | 66 | accented spelling 12,570 vs 66 |
| `josephine` | `joséphine` | 66 | accented spelling 1,350 vs 66 |
| `menard` | `ménard` | 66 | accented spelling 1,171 vs 66 |
| `medicaux` | `médical` | 66 | accented spelling 6,047 vs 66 |
| `decouper` | `découper` | 66 | accented spelling 12,596 vs 66 |
| `debloquer` | `débloquer` | 66 | accented spelling 5,946 vs 66 |
| `verone` | `vérone` | 66 | accented spelling 580 vs 66 |
| `videosurveillance` | `vidéosurveillance` | 66 | accented spelling 2,521 vs 66 |
| `deroulement` | `déroulement` | 65 | accented spelling 11,054 vs 65 |
| `utilisee` | `utiliser` | 65 | accented spelling 15,895 vs 65 |
| `dument` | `dûment` | 65 | accented spelling 2,964 vs 65 |
| `emboiter` | `emboîter` | 65 | accented spelling 971 vs 65 |
| `decoratif` | `décoratif` | 65 | accented spelling 7,428 vs 65 |
| `teton` | `téton` | 65 | accented spelling 714 vs 65 |
| `avene` | `avène` | 65 | accented spelling 560 vs 65 |
| `binome` | `binôme` | 65 | accented spelling 1,988 vs 65 |
| `mome` | `môme` | 65 | accented spelling 997 vs 65 |
| `thailandaise` | `thaïlandais` | 65 | accented spelling 496 vs 65 |
| `tolerance` | `tolérance` | 65 | accented spelling 7,596 vs 65 |
| `presidence` | `présidence` | 64 | accented spelling 14,723 vs 64 |
| `perigord` | `périgord` | 64 | accented spelling 2,258 vs 64 |
| `privees` | `privé` | 64 | accented spelling 7,734 vs 64 |
| `couterait` | `coûter` | 64 | accented spelling 367 vs 64 |
| `etablie` | `établir` | 64 | accented spelling 4,116 vs 64 |
| `tuv` | `tüv` | 64 | accented spelling 322 vs 64 |
| `enlevement` | `enlèvement` | 64 | accented spelling 5,946 vs 64 |
| `echauffement` | `échauffement` | 64 | accented spelling 2,158 vs 64 |
| `neuchatel` | `neuchâtel` | 64 | accented spelling 2,266 vs 64 |
| `metis` | `métis` | 64 | accented spelling 1,743 vs 64 |
| `legumes` | `légume` | 64 | accented spelling 19,003 vs 64 |
| `benefices` | `bénéfice` | 64 | accented spelling 6,887 vs 64 |
| `feline` | `félin` | 63 | accented spelling 323 vs 63 |
| `levesque` | `lévesque` | 63 | accented spelling 597 vs 63 |
| `elites` | `élite` | 63 | accented spelling 1,852 vs 63 |
| `redacteur` | `rédacteur` | 63 | accented spelling 4,479 vs 63 |
| `demolition` | `démolition` | 63 | accented spelling 3,273 vs 63 |
| `daphne` | `daphné` | 63 | accented spelling 625 vs 63 |
| `totalite` | `totalité` | 63 | accented spelling 16,330 vs 63 |
| `eligible` | `éligible` | 63 | accented spelling 3,162 vs 63 |
| `itinerant` | `itinérant` | 63 | accented spelling 2,094 vs 63 |
| `demontage` | `démontage` | 63 | accented spelling 2,958 vs 63 |
| `penal` | `pénal` | 63 | accented spelling 11,022 vs 63 |
| `nouveautes` | `nouveauté` | 63 | accented spelling 10,562 vs 63 |
| `renait` | `renaître` | 62 | accented spelling 315 vs 62 |
| `simplicite` | `simplicité` | 62 | accented spelling 16,105 vs 62 |
| `sake` | `saké` | 62 | accented spelling 617 vs 62 |
| `deguise` | `déguiser` | 62 | accented spelling 671 vs 62 |
| `belvedere` | `belvédère` | 62 | accented spelling 1,361 vs 62 |
| `genevieve` | `geneviève` | 62 | accented spelling 3,621 vs 62 |
| `puy-de-dome` | `puy-de-dôme` | 62 | accented spelling 1,028 vs 62 |
| `prejudice` | `préjudice` | 62 | accented spelling 9,036 vs 62 |
| `alphabetique` | `alphabétique` | 62 | accented spelling 2,247 vs 62 |
| `gege` | `gégé` | 62 | accented spelling 490 vs 62 |
| `bethune` | `béthune` | 62 | accented spelling 725 vs 62 |
| `laique` | `laïque` | 62 | accented spelling 3,244 vs 62 |
| `ouie` | `ouïe` | 62 | accented spelling 1,226 vs 62 |
| `tresorerie` | `trésorerie` | 62 | accented spelling 5,751 vs 62 |
| `denomination` | `dénomination` | 62 | accented spelling 4,393 vs 62 |
| `biodiversite` | `biodiversité` | 62 | accented spelling 10,378 vs 62 |
| `detailler` | `détailler` | 61 | accented spelling 21,914 vs 61 |
| `detre` | `dêtre` | 61 | accented spelling 493 vs 61 |
| `provencal` | `provençal` | 61 | accented spelling 2,433 vs 61 |
| `educateurs` | `éducateur` | 61 | accented spelling 1,338 vs 61 |
| `alea` | `aléa` | 61 | accented spelling 622 vs 61 |
| `illimite` | `illimité` | 61 | accented spelling 10,017 vs 61 |
| `aimee` | `aimer` | 61 | accented spelling 1,343 vs 61 |
| `imperativement` | `impérativement` | 61 | accented spelling 5,756 vs 61 |
| `envouter` | `envoûter` | 61 | accented spelling 782 vs 61 |
| `tolle` | `tollé` | 61 | accented spelling 743 vs 61 |
| `municipalite` | `municipalité` | 61 | accented spelling 12,872 vs 61 |
| `metropolitaine` | `métropolitain` | 60 | accented spelling 4,961 vs 60 |
| `vis-a-vis` | `vis-à-vis` | 60 | accented spelling 11,682 vs 60 |
| `etincelle` | `étincelle` | 60 | accented spelling 2,321 vs 60 |
| `surcout` | `surcoût` | 60 | accented spelling 2,183 vs 60 |
| `operationnelle` | `opérationnel` | 60 | accented spelling 3,071 vs 60 |
| `seminaires` | `séminaire` | 60 | accented spelling 3,207 vs 60 |
| `legales` | `légal` | 60 | accented spelling 6,630 vs 60 |
| `echapper` | `échapper` | 60 | accented spelling 14,511 vs 60 |
| `sexualite` | `sexualité` | 60 | accented spelling 5,824 vs 60 |
| `camaieu` | `camaïeu` | 60 | accented spelling 491 vs 60 |
| `eventuels` | `éventuel` | 60 | accented spelling 4,451 vs 60 |
| `indesirables` | `indésirable` | 60 | accented spelling 3,805 vs 60 |
| `prostituees` | `prostituée` | 60 | accented spelling 971 vs 60 |
| `academique` | `académique` | 59 | accented spelling 7,835 vs 59 |
| `preliminaire` | `préliminaire` | 59 | accented spelling 4,182 vs 59 |
| `negocier` | `négocier` | 59 | accented spelling 11,087 vs 59 |
| `desactiver` | `désactiver` | 59 | accented spelling 10,588 vs 59 |
| `alleluia` | `alléluia` | 59 | accented spelling 442 vs 59 |
| `eczema` | `eczéma` | 59 | accented spelling 2,017 vs 59 |
| `unites` | `unité` | 59 | accented spelling 10,245 vs 59 |
| `telephonie` | `téléphonie` | 59 | accented spelling 7,845 vs 59 |
| `montbeliard` | `montbéliard` | 59 | accented spelling 833 vs 59 |
| `velib` | `vélib` | 59 | accented spelling 636 vs 59 |
| `cote-d'or` | `côte-d'or` | 59 | accented spelling 654 vs 59 |
| `equerre` | `équerre` | 58 | accented spelling 916 vs 58 |
| `jurgen` | `jürgen` | 58 | accented spelling 396 vs 58 |
| `mache` | `mâcher` | 58 | accented spelling 957 vs 58 |
| `maraichage` | `maraîchage` | 58 | accented spelling 479 vs 58 |
| `lozere` | `lozère` | 58 | accented spelling 1,388 vs 58 |
| `solene` | `solène` | 58 | accented spelling 352 vs 58 |
| `intimite` | `intimité` | 58 | accented spelling 6,746 vs 58 |
| `dernierement` | `dernièrement` | 58 | accented spelling 5,496 vs 58 |
| `luminosite` | `luminosité` | 58 | accented spelling 7,724 vs 58 |
| `etroit` | `étroit` | 58 | accented spelling 10,718 vs 58 |
| `perou` | `pérou` | 58 | accented spelling 4,240 vs 58 |
| `devoiler` | `dévoiler` | 58 | accented spelling 22,176 vs 58 |
| `jesus-christ` | `jésus-christ` | 58 | accented spelling 3,987 vs 58 |
| `lacte` | `lacté` | 58 | accented spelling 579 vs 58 |
| `antiquite` | `antiquité` | 58 | accented spelling 6,295 vs 58 |
| `athletisme` | `athlétisme` | 58 | accented spelling 2,902 vs 58 |
| `ribery` | `ribéry` | 58 | accented spelling 556 vs 58 |
| `montenegro` | `monténégro` | 58 | accented spelling 780 vs 58 |
| `complicite` | `complicité` | 58 | accented spelling 6,164 vs 58 |
| `eventail` | `éventail` | 57 | accented spelling 7,900 vs 57 |
| `reflexologie` | `réflexologie` | 57 | accented spelling 1,356 vs 57 |
| `moderateur` | `modérateur` | 57 | accented spelling 4,314 vs 57 |
| `echevin` | `échevin` | 57 | accented spelling 417 vs 57 |
| `irreprochable` | `irréprochable` | 57 | accented spelling 5,126 vs 57 |
| `cleo` | `cléo` | 57 | accented spelling 290 vs 57 |
| `bonte` | `bonté` | 57 | accented spelling 2,887 vs 57 |
| `irresistible` | `irrésistible` | 57 | accented spelling 3,248 vs 57 |
| `etudiez` | `étudier` | 57 | accented spelling 374 vs 57 |
| `avise` | `avisé` | 57 | accented spelling 2,896 vs 57 |
| `tcheque` | `tchèque` | 57 | accented spelling 2,992 vs 57 |
| `ecrou` | `écrou` | 57 | accented spelling 1,358 vs 57 |
| `algerienne` | `algérien` | 57 | accented spelling 2,350 vs 57 |
| `defaite` | `défaite` | 57 | accented spelling 12,732 vs 57 |
| `ecureuils` | `écureuil` | 57 | accented spelling 457 vs 57 |
| `redac` | `rédac` | 57 | accented spelling 712 vs 57 |
| `defiscalisation` | `défiscalisation` | 57 | accented spelling 1,746 vs 57 |
| `cisse` | `cissé` | 57 | accented spelling 952 vs 57 |
| `helium` | `hélium` | 57 | accented spelling 820 vs 57 |
| `hotelier` | `hôtelier` | 57 | accented spelling 3,351 vs 57 |
| `priorite` | `priorité` | 57 | accented spelling 24,724 vs 57 |
| `memorandum` | `mémorandum` | 57 | accented spelling 849 vs 57 |
| `seve` | `sève` | 57 | accented spelling 1,656 vs 57 |
| `gueret` | `guéret` | 57 | accented spelling 409 vs 57 |
| `frequent` | `fréquent` | 56 | accented spelling 13,002 vs 56 |
| `educatives` | `éducatif` | 56 | accented spelling 1,602 vs 56 |
| `emirat` | `émirat` | 56 | accented spelling 773 vs 56 |
| `negociation` | `négociation` | 56 | accented spelling 18,746 vs 56 |
| `recente` | `récent` | 56 | accented spelling 8,262 vs 56 |
| `congelateur` | `congélateur` | 56 | accented spelling 6,006 vs 56 |
| `cepe` | `cèpe` | 56 | accented spelling 519 vs 56 |
| `fiance` | `fiancé` | 56 | accented spelling 1,825 vs 56 |
| `negoce` | `négoce` | 56 | accented spelling 1,889 vs 56 |
| `denicher` | `dénicher` | 56 | accented spelling 4,664 vs 56 |
| `raler` | `râler` | 56 | accented spelling 1,487 vs 56 |
| `etiquetage` | `étiquetage` | 56 | accented spelling 2,228 vs 56 |
| `heron` | `héron` | 56 | accented spelling 716 vs 56 |
| `cotoyer` | `côtoyer` | 56 | accented spelling 1,678 vs 56 |
| `aurelia` | `aurélia` | 56 | accented spelling 418 vs 56 |
| `regiment` | `régiment` | 56 | accented spelling 4,325 vs 56 |
| `negociateur` | `négociateur` | 56 | accented spelling 1,411 vs 56 |
| `evoluant` | `évoluer` | 55 | accented spelling 1,182 vs 55 |
| `dechire` | `déchirer` | 55 | accented spelling 1,528 vs 55 |
| `camelia` | `camélia` | 55 | accented spelling 536 vs 55 |
| `marquee` | `marquer` | 55 | accented spelling 4,348 vs 55 |
| `emulation` | `émulation` | 55 | accented spelling 1,321 vs 55 |
| `benevole` | `bénévole` | 55 | accented spelling 11,146 vs 55 |
| `epinard` | `épinard` | 55 | accented spelling 2,620 vs 55 |
| `eminence` | `éminence` | 55 | accented spelling 353 vs 55 |
| `delegue` | `déléguer` | 55 | accented spelling 4,944 vs 55 |
| `decisions` | `décision` | 55 | accented spelling 12,834 vs 55 |
| `europeennes` | `européen` | 55 | accented spelling 10,334 vs 55 |
| `seisme` | `séisme` | 55 | accented spelling 3,969 vs 55 |
| `arkea` | `arkéa` | 54 | accented spelling 280 vs 54 |
| `interimaire` | `intérimaire` | 54 | accented spelling 2,504 vs 54 |
| `amenagee` | `aménager` | 54 | accented spelling 2,326 vs 54 |
| `fonctionnalite` | `fonctionnalité` | 54 | accented spelling 29,018 vs 54 |
| `murir` | `mûrir` | 54 | accented spelling 913 vs 54 |
| `delicat` | `délicat` | 54 | accented spelling 13,085 vs 54 |
| `fascine` | `fasciner` | 54 | accented spelling 748 vs 54 |
| `amene` | `amener` | 54 | accented spelling 9,220 vs 54 |
| `evaluation#flight` | `évaluation` | 54 | accented spelling 47,617 vs 54 |
| `telecommunication` | `télécommunication` | 54 | accented spelling 5,763 vs 54 |
| `designation` | `désignation` | 54 | accented spelling 5,060 vs 54 |
| `detendre` | `détendre` | 54 | accented spelling 12,491 vs 54 |
| `remedier` | `remédier` | 54 | accented spelling 5,226 vs 54 |
| `situee` | `situer` | 54 | accented spelling 21,855 vs 54 |
| `inoui` | `inouï` | 54 | accented spelling 1,068 vs 54 |
| `gelule` | `gélule` | 54 | accented spelling 2,378 vs 54 |
| `repartition` | `répartition` | 53 | accented spelling 13,285 vs 53 |
| `resilier` | `résilier` | 53 | accented spelling 4,135 vs 53 |
| `debattre` | `débattre` | 53 | accented spelling 6,305 vs 53 |
| `emmene` | `emmener` | 53 | accented spelling 4,488 vs 53 |
| `eruption` | `éruption` | 53 | accented spelling 3,833 vs 53 |
| `numeriques` | `numérique` | 53 | accented spelling 11,568 vs 53 |
| `vendome` | `vendôme` | 53 | accented spelling 1,101 vs 53 |
| `deficit` | `déficit` | 53 | accented spelling 10,686 vs 53 |
| `resiste` | `résister` | 53 | accented spelling 3,970 vs 53 |
| `egyptien` | `égyptien` | 53 | accented spelling 5,865 vs 53 |
| `consequences` | `conséquence` | 53 | accented spelling 15,690 vs 53 |
| `coherence` | `cohérence` | 53 | accented spelling 9,168 vs 53 |
| `revolutionnaire` | `révolutionnaire` | 53 | accented spelling 10,316 vs 53 |
| `integrale` | `intégral` | 53 | accented spelling 3,765 vs 53 |
| `jaures` | `jaurès` | 53 | accented spelling 1,713 vs 53 |
| `arsene` | `arsène` | 53 | accented spelling 902 vs 53 |
| `etalon` | `étalon` | 53 | accented spelling 1,653 vs 53 |
| `haim` | `haïm` | 53 | accented spelling 272 vs 53 |
| `pedagogiques` | `pédagogique` | 53 | accented spelling 6,033 vs 53 |
| `deguster` | `déguster` | 52 | accented spelling 16,882 vs 52 |
| `emmaus` | `emmaüs` | 52 | accented spelling 1,096 vs 52 |
| `eventuelle` | `éventuel` | 52 | accented spelling 3,936 vs 52 |
| `equipage` | `équipage` | 52 | accented spelling 6,855 vs 52 |
| `la-dessus` | `là-dessus` | 52 | accented spelling 3,336 vs 52 |
| `dusseldorf` | `düsseldorf` | 52 | accented spelling 646 vs 52 |
| `validite` | `validité` | 52 | accented spelling 9,229 vs 52 |
| `polynesie` | `polynésie` | 52 | accented spelling 3,504 vs 52 |
| `verifiez` | `vérifier` | 52 | accented spelling 5,568 vs 52 |
| `bolero` | `boléro` | 52 | accented spelling 574 vs 52 |
| `eco-responsable` | `éco-responsable` | 52 | accented spelling 1,379 vs 52 |
| `affuter` | `affûter` | 52 | accented spelling 622 vs 52 |
| `therapeutique` | `thérapeutique` | 52 | accented spelling 10,753 vs 52 |
| `decodeur` | `décodeur` | 52 | accented spelling 2,323 vs 52 |
| `emietter` | `émietter` | 52 | accented spelling 706 vs 52 |
| `personnalisee` | `personnaliser` | 52 | accented spelling 6,006 vs 52 |
| `medication` | `médication` | 52 | accented spelling 647 vs 52 |
| `nestle` | `nestlé` | 52 | accented spelling 1,536 vs 52 |
| `dematerialisation` | `dématérialisation` | 52 | accented spelling 2,329 vs 52 |
| `separateur` | `séparateur` | 51 | accented spelling 1,731 vs 51 |
| `accessibilite` | `accessibilité` | 51 | accented spelling 10,914 vs 51 |
| `geraldine` | `géraldine` | 51 | accented spelling 1,118 vs 51 |
| `glacage` | `glaçage` | 51 | accented spelling 2,664 vs 51 |
| `ecoulement` | `écoulement` | 51 | accented spelling 3,413 vs 51 |
| `aurelien` | `aurélien` | 51 | accented spelling 1,860 vs 51 |
| `maternite` | `maternité` | 51 | accented spelling 7,611 vs 51 |
| `representer` | `représenter` | 51 | accented spelling 59,002 vs 51 |
| `evocation` | `évocation` | 51 | accented spelling 2,326 vs 51 |
| `cretin` | `crétin` | 51 | accented spelling 1,345 vs 51 |
| `possedent` | `posséder` | 51 | accented spelling 5,084 vs 51 |
| `guerir` | `guérir` | 51 | accented spelling 8,113 vs 51 |
| `illegal` | `illégal` | 51 | accented spelling 8,009 vs 51 |
| `visibilite` | `visibilité` | 50 | accented spelling 15,722 vs 50 |
| `consideration` | `considération` | 50 | accented spelling 10,497 vs 50 |
| `telegramme` | `télégramme` | 50 | accented spelling 1,153 vs 50 |
| `utilisees` | `utiliser` | 50 | accented spelling 11,713 vs 50 |
| `chateaubriant` | `châteaubriant` | 50 | accented spelling 354 vs 50 |
| `dime` | `dîme` | 50 | accented spelling 432 vs 50 |
| `generateur` | `générateur` | 50 | accented spelling 6,712 vs 50 |
| `sherif` | `shérif` | 50 | accented spelling 1,014 vs 50 |
| `emet` | `émettre` | 50 | accented spelling 1,716 vs 50 |
| `repression` | `répression` | 50 | accented spelling 6,910 vs 50 |
| `difficultes` | `difficulté` | 50 | accented spelling 18,592 vs 50 |
| `reclame` | `réclamer` | 50 | accented spelling 3,449 vs 50 |
| `athlete` | `athlète` | 50 | accented spelling 6,282 vs 50 |
| `encyclopedie` | `encyclopédie` | 50 | accented spelling 5,023 vs 50 |
| `determination` | `détermination` | 50 | accented spelling 9,928 vs 50 |
| `reussit` | `réussir` | 49 | accented spelling 3,422 vs 49 |
| `reveillon` | `réveillon` | 49 | accented spelling 3,074 vs 49 |
| `conferences` | `conférence` | 49 | accented spelling 8,669 vs 49 |
| `etonnante` | `étonnant` | 49 | accented spelling 2,260 vs 49 |
| `prediction` | `prédiction` | 49 | accented spelling 2,542 vs 49 |
| `simeon` | `siméon` | 49 | accented spelling 448 vs 49 |
| `tantot` | `tantôt` | 49 | accented spelling 5,639 vs 49 |
| `evoquer` | `évoquer` | 49 | accented spelling 26,278 vs 49 |
| `preserver` | `préserver` | 49 | accented spelling 23,066 vs 49 |
| `prothesiste` | `prothésiste` | 49 | accented spelling 598 vs 49 |
| `pezenas` | `pézenas` | 49 | accented spelling 394 vs 49 |
| `gouteux` | `goûteux` | 49 | accented spelling 918 vs 49 |
| `inedit` | `inédit` | 49 | accented spelling 12,740 vs 49 |
| `sondes` | `sonder` | 49 | accented spelling 612 vs 49 |
| `edifice` | `édifice` | 49 | accented spelling 8,207 vs 49 |
| `conformite` | `conformité` | 49 | accented spelling 16,160 vs 49 |
| `judaisme` | `judaïsme` | 49 | accented spelling 2,134 vs 49 |
| `ecrivains` | `écrivain` | 49 | accented spelling 2,639 vs 49 |
| `pylone` | `pylône` | 49 | accented spelling 583 vs 49 |
| `alegre` | `alègre` | 49 | accented spelling 318 vs 49 |
| `menagere` | `ménager` | 49 | accented spelling 527 vs 49 |
| `cocaine` | `cocaïne` | 49 | accented spelling 1,650 vs 49 |
| `vegetarien` | `végétarien` | 49 | accented spelling 3,476 vs 49 |
| `predictive` | `prédictif` | 49 | accented spelling 322 vs 49 |
| `deliberations` | `délibération` | 49 | accented spelling 1,080 vs 49 |
| `detourage` | `détourage` | 49 | accented spelling 394 vs 49 |
| `declarer` | `déclarer` | 48 | accented spelling 45,368 vs 48 |
| `restes` | `rester` | 48 | accented spelling 2,656 vs 48 |
| `pompei` | `pompéi` | 48 | accented spelling 562 vs 48 |
| `echantillons` | `échantillon` | 48 | accented spelling 3,335 vs 48 |
| `reagir` | `réagir` | 48 | accented spelling 19,586 vs 48 |
| `hawai` | `hawaï` | 48 | accented spelling 1,250 vs 48 |
| `presentant` | `présenter` | 48 | accented spelling 7,262 vs 48 |
| `fermes` | `fermer` | 48 | accented spelling 4,714 vs 48 |
| `comedien` | `comédien` | 48 | accented spelling 7,251 vs 48 |
| `etain` | `étain` | 48 | accented spelling 1,137 vs 48 |
| `cholesterol` | `cholestérol` | 48 | accented spelling 4,870 vs 48 |
| `precoce` | `précoce` | 48 | accented spelling 6,679 vs 48 |
| `recue` | `recevoir` | 48 | accented spelling 2,908 vs 48 |
| `decrit` | `décrire` | 48 | accented spelling 7,867 vs 48 |
| `aisement` | `aisément` | 48 | accented spelling 8,470 vs 48 |
| `therese` | `thérèse` | 48 | accented spelling 2,044 vs 48 |
| `genocide` | `génocide` | 48 | accented spelling 4,534 vs 48 |
| `executable` | `exécutable` | 48 | accented spelling 905 vs 48 |
| `mylene` | `mylène` | 48 | accented spelling 980 vs 48 |
| `defiance` | `défiance` | 48 | accented spelling 1,269 vs 48 |
| `fumee` | `fumée` | 48 | accented spelling 10,444 vs 48 |
| `briancon` | `briançon` | 48 | accented spelling 594 vs 48 |
| `maraicher` | `maraîcher` | 47 | accented spelling 717 vs 47 |
| `benediction` | `bénédiction` | 47 | accented spelling 4,020 vs 47 |
| `emotionnel` | `émotionnel` | 47 | accented spelling 6,912 vs 47 |
| `basee` | `baser` | 47 | accented spelling 9,966 vs 47 |
| `reactif` | `réactif` | 47 | accented spelling 5,242 vs 47 |
| `flaner` | `flâner` | 47 | accented spelling 2,134 vs 47 |
| `economiquement` | `économiquement` | 47 | accented spelling 2,442 vs 47 |
| `ferriere` | `ferrière` | 47 | accented spelling 330 vs 47 |
| `prieure` | `prieuré` | 47 | accented spelling 1,447 vs 47 |
| `ecrivez` | `écrire` | 47 | accented spelling 2,691 vs 47 |
| `medico` | `médico` | 47 | accented spelling 375 vs 47 |
| `monoi` | `monoï` | 47 | accented spelling 480 vs 47 |
| `felicitations` | `félicitations` | 47 | accented spelling 8,168 vs 47 |
| `theiere` | `théière` | 47 | accented spelling 1,546 vs 47 |
| `erotisme` | `érotisme` | 47 | accented spelling 1,069 vs 47 |
| `naive` | `naïf` | 47 | accented spelling 625 vs 47 |
| `medicaments` | `médicament` | 47 | accented spelling 14,867 vs 47 |
| `ieme` | `ième` | 47 | accented spelling 536 vs 47 |
| `crepus` | `crépu` | 47 | accented spelling 331 vs 47 |
| `eolienne` | `éolienne` | 47 | accented spelling 3,415 vs 47 |
| `senegalais` | `sénégalais` | 47 | accented spelling 5,192 vs 47 |
| `referencer` | `référencer` | 47 | accented spelling 5,244 vs 47 |
| `etroite` | `étroit` | 46 | accented spelling 3,751 vs 46 |
| `precieuse` | `précieux` | 46 | accented spelling 2,996 vs 46 |
| `resigner` | `résigner` | 46 | accented spelling 1,039 vs 46 |
| `sixieme` | `sixième` | 46 | accented spelling 13,289 vs 46 |
| `epuration` | `épuration` | 46 | accented spelling 1,463 vs 46 |
| `brulent` | `brûler` | 46 | accented spelling 467 vs 46 |
| `scenar` | `scénar` | 46 | accented spelling 298 vs 46 |
| `presentoir` | `présentoir` | 46 | accented spelling 1,199 vs 46 |
| `anesse` | `ânesse` | 46 | accented spelling 538 vs 46 |
| `edouard` | `édouard` | 46 | accented spelling 3,765 vs 46 |
| `deboucher` | `déboucher` | 46 | accented spelling 4,133 vs 46 |
| `prophetie` | `prophétie` | 46 | accented spelling 2,064 vs 46 |
| `cotes-d'armor` | `côtes-d'armor` | 46 | accented spelling 420 vs 46 |
| `premierement` | `premièrement` | 45 | accented spelling 3,702 vs 45 |
| `bandouliere` | `bandoulière` | 45 | accented spelling 3,472 vs 45 |
| `haifa` | `haïfa` | 45 | accented spelling 298 vs 45 |
| `preparatoire` | `préparatoire` | 45 | accented spelling 2,961 vs 45 |
| `cense` | `censé` | 45 | accented spelling 8,340 vs 45 |
| `soi-meme` | `soi-même` | 45 | accented spelling 11,312 vs 45 |
| `preservatif` | `préservatif` | 45 | accented spelling 2,150 vs 45 |
| `epilepsie` | `épilepsie` | 45 | accented spelling 1,199 vs 45 |
| `liees` | `lier` | 45 | accented spelling 14,283 vs 45 |
| `geolocalisation` | `géolocalisation` | 45 | accented spelling 2,916 vs 45 |
| `epargner` | `épargner` | 45 | accented spelling 12,725 vs 45 |
| `echelles` | `échelle` | 45 | accented spelling 1,207 vs 45 |
| `etole` | `étole` | 45 | accented spelling 380 vs 45 |
| `melodie` | `mélodie` | 45 | accented spelling 4,574 vs 45 |
| `fonctionnalites` | `fonctionnalité` | 45 | accented spelling 15,722 vs 45 |
| `molecule` | `molécule` | 45 | accented spelling 4,987 vs 45 |
| `sedentaire` | `sédentaire` | 45 | accented spelling 1,260 vs 45 |
| `poupee` | `poupée` | 45 | accented spelling 8,090 vs 45 |
| `desoler` | `désoler` | 45 | accented spelling 566 vs 45 |
| `europeens` | `européen` | 45 | accented spelling 14,325 vs 45 |
| `fede` | `fédé` | 45 | accented spelling 320 vs 45 |
| `merinos` | `mérinos` | 44 | accented spelling 706 vs 44 |
| `rechauffer` | `réchauffer` | 44 | accented spelling 5,158 vs 44 |
| `regions` | `région` | 44 | accented spelling 18,303 vs 44 |
| `paton` | `pâton` | 44 | accented spelling 656 vs 44 |
| `dalai` | `dalaï` | 44 | accented spelling 546 vs 44 |
| `veloce` | `véloce` | 44 | accented spelling 348 vs 44 |
| `apogee` | `apogée` | 44 | accented spelling 2,099 vs 44 |
| `guere` | `guère` | 44 | accented spelling 10,311 vs 44 |
| `prothese` | `prothèse` | 44 | accented spelling 4,005 vs 44 |
| `fonciere` | `foncier` | 44 | accented spelling 2,296 vs 44 |
| `pegase` | `pégase` | 44 | accented spelling 345 vs 44 |
| `teintes` | `teinter` | 44 | accented spelling 286 vs 44 |
| `cimetiere` | `cimetière` | 44 | accented spelling 7,942 vs 44 |
| `delivrance` | `délivrance` | 44 | accented spelling 6,029 vs 44 |
| `catheter` | `cathéter` | 44 | accented spelling 435 vs 44 |
| `elagueur` | `élagueur` | 43 | accented spelling 583 vs 43 |
| `experimentation` | `expérimentation` | 43 | accented spelling 7,824 vs 43 |
| `nievre` | `nièvre` | 43 | accented spelling 1,102 vs 43 |
| `gaterie` | `gâterie` | 43 | accented spelling 267 vs 43 |
| `clemente` | `clément` | 43 | accented spelling 307 vs 43 |
| `inferieure` | `inférieur` | 43 | accented spelling 6,112 vs 43 |
| `ejaculer` | `éjaculer` | 43 | accented spelling 521 vs 43 |
| `mutualise` | `mutualisé` | 43 | accented spelling 770 vs 43 |
| `agregat` | `agrégat` | 43 | accented spelling 1,265 vs 43 |
| `conformement` | `conformément` | 43 | accented spelling 30,764 vs 43 |
| `neant` | `néant` | 43 | accented spelling 2,594 vs 43 |
| `regnier` | `régnier` | 43 | accented spelling 236 vs 43 |
| `poseidon` | `poséidon` | 43 | accented spelling 286 vs 43 |
| `reconciliation` | `réconciliation` | 43 | accented spelling 4,120 vs 43 |
| `emis` | `émettre` | 43 | accented spelling 3,679 vs 43 |
| `reside` | `résider` | 43 | accented spelling 4,808 vs 43 |
| `realisateur` | `réalisateur` | 43 | accented spelling 16,420 vs 43 |
| `medard` | `médard` | 43 | accented spelling 249 vs 43 |
| `survetement` | `survêtement` | 43 | accented spelling 696 vs 43 |
| `electeur` | `électeur` | 43 | accented spelling 6,800 vs 43 |
| `theorique` | `théorique` | 43 | accented spelling 8,876 vs 43 |
| `dede` | `dédé` | 43 | accented spelling 419 vs 43 |
| `paquerette` | `pâquerette` | 43 | accented spelling 370 vs 43 |
| `geres` | `gérer` | 43 | accented spelling 1,838 vs 43 |
| `nurburgring` | `nürburgring` | 43 | accented spelling 316 vs 43 |
| `eco-conception` | `éco-conception` | 43 | accented spelling 468 vs 43 |
| `oleron` | `oléron` | 43 | accented spelling 854 vs 43 |
| `maidan` | `maïdan` | 42 | accented spelling 262 vs 42 |
| `entite` | `entité` | 42 | accented spelling 10,705 vs 42 |
| `lateral` | `latéral` | 42 | accented spelling 6,296 vs 42 |
| `defenseur` | `défenseur` | 42 | accented spelling 9,960 vs 42 |
| `debarrasser` | `débarrasser` | 42 | accented spelling 5,835 vs 42 |
| `compatibilite` | `compatibilité` | 42 | accented spelling 7,886 vs 42 |
| `residentiel` | `résidentiel` | 42 | accented spelling 6,820 vs 42 |
| `precaution` | `précaution` | 42 | accented spelling 9,372 vs 42 |
| `definitive` | `définitif` | 42 | accented spelling 5,170 vs 42 |
| `selenium` | `sélénium` | 42 | accented spelling 776 vs 42 |
| `depenser` | `dépenser` | 42 | accented spelling 13,661 vs 42 |
| `paranoia` | `paranoïa` | 42 | accented spelling 834 vs 42 |
| `epoustouflant` | `époustouflant` | 42 | accented spelling 2,216 vs 42 |
| `verin` | `vérin` | 42 | accented spelling 1,027 vs 42 |
| `musees` | `musée` | 42 | accented spelling 6,083 vs 42 |
| `transparaitre` | `transparaître` | 42 | accented spelling 606 vs 42 |
| `ideale` | `idéal` | 42 | accented spelling 12,547 vs 42 |
| `ecuyer` | `écuyer` | 42 | accented spelling 533 vs 42 |
| `delicate` | `délicat` | 42 | accented spelling 3,432 vs 42 |
| `diese` | `dièse` | 42 | accented spelling 245 vs 42 |
| `guerison` | `guérison` | 42 | accented spelling 7,055 vs 42 |
| `jeremie` | `jérémie` | 42 | accented spelling 1,648 vs 42 |
| `previsionnel` | `prévisionnel` | 42 | accented spelling 2,688 vs 42 |
| `decharge` | `décharger` | 42 | accented spelling 2,803 vs 42 |
| `rechauffement` | `réchauffement` | 42 | accented spelling 3,295 vs 42 |
| `enerver` | `énerver` | 42 | accented spelling 2,115 vs 42 |
| `republicain` | `républicain` | 42 | accented spelling 9,987 vs 42 |
| `seleka` | `séléka` | 42 | accented spelling 422 vs 42 |
| `cret` | `crêt` | 42 | accented spelling 355 vs 42 |
| `metrage` | `métrage` | 42 | accented spelling 3,006 vs 42 |
| `reparateur` | `réparateur` | 42 | accented spelling 3,488 vs 42 |
| `geranium` | `géranium` | 42 | accented spelling 995 vs 42 |
| `decanter` | `décanter` | 42 | accented spelling 316 vs 42 |
| `beneficiaire` | `bénéficiaire` | 42 | accented spelling 11,443 vs 42 |
| `repetition` | `répétition` | 41 | accented spelling 7,871 vs 41 |
| `alize` | `alizé` | 41 | accented spelling 308 vs 41 |
| `confidentialite` | `confidentialité` | 41 | accented spelling 17,321 vs 41 |
| `telephoner` | `téléphoner` | 41 | accented spelling 4,012 vs 41 |
| `serguei` | `sergueï` | 41 | accented spelling 548 vs 41 |
| `mbappe` | `mbappé` | 41 | accented spelling 670 vs 41 |
| `precautions` | `précaution` | 41 | accented spelling 4,008 vs 41 |
| `heracles` | `héraclès` | 41 | accented spelling 222 vs 41 |
| `mecano` | `mécano` | 41 | accented spelling 616 vs 41 |
| `bacterie` | `bactérie` | 41 | accented spelling 6,120 vs 41 |
| `solferino` | `solférino` | 41 | accented spelling 232 vs 41 |
| `granules` | `granulé` | 41 | accented spelling 1,315 vs 41 |
| `sepia` | `sépia` | 41 | accented spelling 390 vs 41 |
| `esperanto` | `espéranto` | 41 | accented spelling 1,664 vs 41 |
| `demons` | `démon` | 41 | accented spelling 2,146 vs 41 |
| `reviser` | `réviser` | 41 | accented spelling 6,336 vs 41 |
| `pantheon` | `panthéon` | 41 | accented spelling 2,326 vs 41 |
| `denonce` | `dénoncer` | 41 | accented spelling 5,434 vs 41 |
| `troika` | `troïka` | 41 | accented spelling 562 vs 41 |
| `champetre` | `champêtre` | 41 | accented spelling 2,188 vs 41 |
| `etablis` | `établir` | 41 | accented spelling 2,927 vs 41 |
| `echiquier` | `échiquier` | 41 | accented spelling 1,426 vs 41 |
| `realiste` | `réaliste` | 41 | accented spelling 9,411 vs 41 |
| `ophelie` | `ophélie` | 41 | accented spelling 556 vs 41 |
| `idealement` | `idéalement` | 41 | accented spelling 11,858 vs 41 |
| `deni` | `déni` | 41 | accented spelling 2,215 vs 41 |
| `platrerie` | `plâtrerie` | 41 | accented spelling 557 vs 41 |
| `jehovah` | `jéhovah` | 41 | accented spelling 622 vs 41 |
| `epuisement` | `épuisement` | 41 | accented spelling 3,680 vs 41 |
| `devoiles` | `dévoiler` | 41 | accented spelling 741 vs 41 |
| `refection` | `réfection` | 40 | accented spelling 2,145 vs 40 |
| `juvenile` | `juvénile` | 40 | accented spelling 1,221 vs 40 |
| `mout` | `moût` | 40 | accented spelling 685 vs 40 |
| `abrege` | `abréger` | 40 | accented spelling 691 vs 40 |
| `presidentiel` | `présidentiel` | 40 | accented spelling 12,647 vs 40 |
| `lecons` | `leçon` | 40 | accented spelling 4,748 vs 40 |
| `impermeable` | `imperméable` | 40 | accented spelling 4,858 vs 40 |
| `emettre` | `émettre` | 40 | accented spelling 13,443 vs 40 |
| `montpellierain` | `montpelliérain` | 40 | accented spelling 449 vs 40 |
| `telerama` | `télérama` | 40 | accented spelling 796 vs 40 |
| `boreal` | `boréal` | 40 | accented spelling 755 vs 40 |
| `alencon` | `alençon` | 40 | accented spelling 690 vs 40 |
| `ukulele` | `ukulélé` | 40 | accented spelling 372 vs 40 |
| `hades` | `hadès` | 40 | accented spelling 362 vs 40 |
| `epargnez` | `épargner` | 40 | accented spelling 205 vs 40 |
| `entrainements` | `entraînement` | 40 | accented spelling 2,005 vs 40 |
| `appreciation` | `appréciation` | 40 | accented spelling 7,305 vs 40 |
| `chainon` | `chaînon` | 40 | accented spelling 322 vs 40 |
| `emouvant` | `émouvant` | 40 | accented spelling 3,719 vs 40 |
| `drolement` | `drôlement` | 40 | accented spelling 1,024 vs 40 |
| `utilite` | `utilité` | 40 | accented spelling 12,314 vs 40 |
| `confederation` | `confédération` | 40 | accented spelling 5,889 vs 40 |
| `meknes` | `meknès` | 40 | accented spelling 374 vs 40 |
| `equivalence` | `équivalence` | 40 | accented spelling 1,985 vs 40 |
| `reveuse` | `rêveur` | 40 | accented spelling 264 vs 40 |
| `viet-nam` | `viêt-nam` | 40 | accented spelling 244 vs 40 |
| `kabore` | `kaboré` | 40 | accented spelling 318 vs 40 |
| `eloigner` | `éloigner` | 39 | accented spelling 8,561 vs 39 |
| `peril` | `péril` | 39 | accented spelling 5,448 vs 39 |
| `convivialite` | `convivialité` | 39 | accented spelling 7,923 vs 39 |
| `cegep` | `cégep` | 39 | accented spelling 2,326 vs 39 |
| `implementation` | `implémentation` | 39 | accented spelling 2,544 vs 39 |
| `fermee` | `fermer` | 39 | accented spelling 4,288 vs 39 |
| `etonner` | `étonner` | 39 | accented spelling 6,197 vs 39 |
| `ecotourisme` | `écotourisme` | 39 | accented spelling 566 vs 39 |
| `desagreable` | `désagréable` | 39 | accented spelling 5,312 vs 39 |
| `teletravail` | `télétravail` | 39 | accented spelling 3,576 vs 39 |
| `declic` | `déclic` | 39 | accented spelling 1,418 vs 39 |
| `legale` | `légal` | 39 | accented spelling 5,540 vs 39 |
| `resonance` | `résonance` | 39 | accented spelling 2,802 vs 39 |
| `comparaitre` | `comparaître` | 39 | accented spelling 1,559 vs 39 |
| `tenor` | `ténor` | 39 | accented spelling 1,162 vs 39 |
| `penible` | `pénible` | 39 | accented spelling 4,048 vs 39 |
| `allocine` | `allociné` | 39 | accented spelling 690 vs 39 |
| `debarque` | `débarquer` | 39 | accented spelling 2,923 vs 39 |
| `gaziniere` | `gazinière` | 39 | accented spelling 267 vs 39 |
| `pieton` | `piéton` | 39 | accented spelling 3,864 vs 39 |
| `eclaircir` | `éclaircir` | 39 | accented spelling 2,334 vs 39 |
| `median` | `médian` | 39 | accented spelling 1,562 vs 39 |
| `rapidite` | `rapidité` | 39 | accented spelling 8,593 vs 39 |
| `numerologie` | `numérologie` | 39 | accented spelling 920 vs 39 |
| `ecoquartier` | `écoquartier` | 39 | accented spelling 458 vs 39 |
| `pulverisateur` | `pulvérisateur` | 38 | accented spelling 1,272 vs 38 |
| `veterans` | `vétéran` | 38 | accented spelling 840 vs 38 |
| `peronne` | `péronne` | 38 | accented spelling 194 vs 38 |
| `lagardere` | `lagardère` | 38 | accented spelling 1,058 vs 38 |
| `creez` | `créer` | 38 | accented spelling 7,049 vs 38 |
| `sinai` | `sinaï` | 38 | accented spelling 764 vs 38 |
| `eduque` | `éduquer` | 38 | accented spelling 472 vs 38 |
| `ecotaxe` | `écotaxe` | 38 | accented spelling 574 vs 38 |
| `hebert` | `hébert` | 38 | accented spelling 558 vs 38 |
| `diversite` | `diversité` | 38 | accented spelling 22,182 vs 38 |
| `casse-croute` | `casse-croûte` | 38 | accented spelling 530 vs 38 |
| `amethyste` | `améthyste` | 38 | accented spelling 1,115 vs 38 |
| `yaounde` | `yaoundé` | 38 | accented spelling 1,804 vs 38 |
| `etend` | `étendre` | 38 | accented spelling 933 vs 38 |
| `resiliation` | `résiliation` | 38 | accented spelling 6,139 vs 38 |
| `parenthese` | `parenthèse` | 38 | accented spelling 3,465 vs 38 |
| `recipient` | `récipient` | 38 | accented spelling 5,752 vs 38 |
| `operatoire` | `opératoire` | 38 | accented spelling 2,256 vs 38 |
| `itele` | `itélé` | 38 | accented spelling 262 vs 38 |
| `delit` | `délit` | 38 | accented spelling 6,559 vs 38 |
| `murier` | `mûrier` | 38 | accented spelling 426 vs 38 |
| `lineaire` | `linéaire` | 38 | accented spelling 5,869 vs 38 |
| `couturiere` | `couturière` | 38 | accented spelling 1,259 vs 38 |
| `depanneur` | `dépanneur` | 38 | accented spelling 1,120 vs 38 |
| `cetait` | `cétait` | 38 | accented spelling 234 vs 38 |
| `caledonie` | `calédonie` | 38 | accented spelling 866 vs 38 |
| `armenien` | `arménien` | 38 | accented spelling 2,071 vs 38 |
| `naitra` | `naître` | 37 | accented spelling 192 vs 37 |
| `negre` | `nègre` | 37 | accented spelling 1,113 vs 37 |
| `creole` | `créole` | 37 | accented spelling 2,300 vs 37 |
| `provence-alpes-cote` | `provence-alpes-côte` | 37 | accented spelling 1,399 vs 37 |
| `appat` | `appât` | 37 | accented spelling 1,324 vs 37 |
| `cinquieme` | `cinquième` | 37 | accented spelling 20,120 vs 37 |
| `encheres` | `enchère` | 37 | accented spelling 4,080 vs 37 |
| `presentent` | `présenter` | 37 | accented spelling 6,490 vs 37 |
| `preparez` | `préparer` | 37 | accented spelling 3,704 vs 37 |
| `vinifie` | `vinifié` | 37 | accented spelling 218 vs 37 |
| `desespoir` | `désespoir` | 37 | accented spelling 4,232 vs 37 |
| `acore` | `açore` | 37 | accented spelling 245 vs 37 |
| `legalement` | `légalement` | 37 | accented spelling 4,206 vs 37 |
| `menager` | `ménager` | 37 | accented spelling 6,743 vs 37 |
| `franche-comte` | `franche-comté` | 37 | accented spelling 2,392 vs 37 |
| `etablissez` | `établir` | 37 | accented spelling 399 vs 37 |
| `sorciere` | `sorcière` | 37 | accented spelling 4,479 vs 37 |
| `melina` | `mélina` | 37 | accented spelling 244 vs 37 |
| `fougere` | `fougère` | 37 | accented spelling 1,027 vs 37 |
| `balancoire` | `balançoire` | 37 | accented spelling 1,248 vs 37 |
| `ecologiques` | `écologique` | 37 | accented spelling 3,859 vs 37 |
| `pretention` | `prétention` | 37 | accented spelling 3,657 vs 37 |
| `reducteur` | `réducteur` | 37 | accented spelling 1,984 vs 37 |
| `cerebral` | `cérébral` | 37 | accented spelling 4,665 vs 37 |
| `synthe` | `synthé` | 37 | accented spelling 663 vs 37 |
| `revet` | `revêtir` | 37 | accented spelling 1,116 vs 37 |
| `aleatoire` | `aléatoire` | 37 | accented spelling 5,632 vs 37 |
| `reservations` | `réservation` | 37 | accented spelling 4,224 vs 37 |
| `echafaudage` | `échafaudage` | 37 | accented spelling 1,160 vs 37 |
| `roliste` | `rôliste` | 36 | accented spelling 242 vs 36 |
| `debarasser` | `débarasser` | 36 | accented spelling 543 vs 36 |
| `decrocher` | `décrocher` | 36 | accented spelling 8,043 vs 36 |
| `lome` | `lomé` | 36 | accented spelling 1,516 vs 36 |
| `emoi` | `émoi` | 36 | accented spelling 1,329 vs 36 |
| `poignees` | `poignée` | 36 | accented spelling 3,114 vs 36 |
| `reclamation` | `réclamation` | 36 | accented spelling 7,477 vs 36 |
| `resilience` | `résilience` | 36 | accented spelling 3,318 vs 36 |
| `ecoutons` | `écouter` | 36 | accented spelling 330 vs 36 |
| `preferable` | `préférable` | 36 | accented spelling 11,370 vs 36 |
| `electrogene` | `électrogène` | 36 | accented spelling 236 vs 36 |
| `kine` | `kiné` | 36 | accented spelling 1,298 vs 36 |
| `petanque` | `pétanque` | 36 | accented spelling 2,734 vs 36 |
| `enormes` | `énorme` | 36 | accented spelling 3,585 vs 36 |
| `originalite` | `originalité` | 36 | accented spelling 10,630 vs 36 |
| `temoignages` | `témoignage` | 36 | accented spelling 7,284 vs 36 |
| `expanse` | `expansé` | 36 | accented spelling 389 vs 36 |
| `il-vous-plait` | `il-vous-plaît` | 36 | accented spelling 200 vs 36 |
| `massena` | `masséna` | 36 | accented spelling 279 vs 36 |
| `heberger` | `héberger` | 36 | accented spelling 7,447 vs 36 |
| `loudeac` | `loudéac` | 36 | accented spelling 208 vs 36 |
| `berbere` | `berbère` | 36 | accented spelling 2,183 vs 36 |
| `trepied` | `trépied` | 36 | accented spelling 2,108 vs 36 |
| `preferent` | `préférer` | 36 | accented spelling 3,380 vs 36 |
| `appuye` | `appuyer` | 36 | accented spelling 1,472 vs 36 |
| `preserve` | `préserver` | 36 | accented spelling 2,430 vs 36 |
| `expressement` | `expressément` | 36 | accented spelling 4,721 vs 36 |
| `aeronef` | `aéronef` | 36 | accented spelling 1,047 vs 36 |
| `desirent` | `désirer` | 36 | accented spelling 1,915 vs 36 |
| `definit` | `définir` | 36 | accented spelling 4,093 vs 36 |
| `helico` | `hélico` | 36 | accented spelling 590 vs 36 |
| `independants` | `indépendant` | 36 | accented spelling 6,362 vs 36 |
| `defini` | `définir` | 36 | accented spelling 5,580 vs 36 |
| `agregation` | `agrégation` | 36 | accented spelling 1,679 vs 36 |
| `dieteticien` | `diététicien` | 36 | accented spelling 909 vs 36 |
| `decrypter` | `décrypter` | 35 | accented spelling 2,849 vs 35 |
| `demenager` | `déménager` | 35 | accented spelling 6,239 vs 35 |
| `kefir` | `kéfir` | 35 | accented spelling 414 vs 35 |
| `tranquillite` | `tranquillité` | 35 | accented spelling 7,944 vs 35 |
| `keke` | `kéké` | 35 | accented spelling 190 vs 35 |
| `decevant` | `décevant` | 35 | accented spelling 3,245 vs 35 |
| `detresse` | `détresse` | 35 | accented spelling 4,743 vs 35 |
| `perpetuel` | `perpétuel` | 35 | accented spelling 3,039 vs 35 |
| `experimenter` | `expérimenter` | 35 | accented spelling 12,855 vs 35 |
| `imperatif` | `impératif` | 35 | accented spelling 7,445 vs 35 |
| `temoigner` | `témoigner` | 35 | accented spelling 12,685 vs 35 |
| `equilibrer` | `équilibrer` | 35 | accented spelling 4,787 vs 35 |
| `bruyere` | `bruyère` | 35 | accented spelling 1,222 vs 35 |
| `adequation` | `adéquation` | 35 | accented spelling 4,765 vs 35 |
| `deblocage` | `déblocage` | 35 | accented spelling 1,516 vs 35 |
| `reinstaller` | `réinstaller` | 35 | accented spelling 1,655 vs 35 |
| `oue` | `oué` | 35 | accented spelling 310 vs 35 |
| `trocadero` | `trocadéro` | 35 | accented spelling 722 vs 35 |
| `millenaire` | `millénaire` | 35 | accented spelling 4,720 vs 35 |
| `labege` | `labège` | 35 | accented spelling 256 vs 35 |
| `eveiller` | `éveiller` | 35 | accented spelling 4,858 vs 35 |
| `venissieux` | `vénissieux` | 35 | accented spelling 612 vs 35 |
| `manometre` | `manomètre` | 35 | accented spelling 492 vs 35 |
| `repare` | `réparer` | 35 | accented spelling 1,759 vs 35 |
| `etat-civil` | `état-civil` | 35 | accented spelling 348 vs 35 |
| `visceral` | `viscéral` | 35 | accented spelling 631 vs 35 |
| `desastre` | `désastre` | 35 | accented spelling 3,229 vs 35 |
| `croisieres` | `croisière` | 35 | accented spelling 1,623 vs 35 |
| `metallurgie` | `métallurgie` | 35 | accented spelling 1,849 vs 35 |
| `karzai` | `karzaï` | 35 | accented spelling 240 vs 35 |
| `reorientation` | `réorientation` | 35 | accented spelling 887 vs 35 |
| `proposees` | `proposer` | 34 | accented spelling 9,798 vs 34 |
| `intermarche` | `intermarché` | 34 | accented spelling 892 vs 34 |
| `appreciez` | `apprécier` | 34 | accented spelling 1,573 vs 34 |
| `confrerie` | `confrérie` | 34 | accented spelling 1,974 vs 34 |
| `chataignier` | `châtaignier` | 34 | accented spelling 685 vs 34 |
| `competitif` | `compétitif` | 34 | accented spelling 6,384 vs 34 |
| `prevost` | `prévost` | 34 | accented spelling 618 vs 34 |
| `ecrasement` | `écrasement` | 34 | accented spelling 1,062 vs 34 |
| `anterieur` | `antérieur` | 34 | accented spelling 7,277 vs 34 |
| `redemarrer` | `redémarrer` | 34 | accented spelling 3,300 vs 34 |
| `detention` | `détention` | 34 | accented spelling 8,746 vs 34 |
| `creatures` | `créature` | 34 | accented spelling 3,395 vs 34 |
| `metropolitain` | `métropolitain` | 34 | accented spelling 6,944 vs 34 |
| `eclaireur` | `éclaireur` | 34 | accented spelling 579 vs 34 |
| `beneficiez` | `bénéficier` | 34 | accented spelling 6,588 vs 34 |
| `humidite` | `humidité` | 34 | accented spelling 14,761 vs 34 |
| `decoder` | `décoder` | 34 | accented spelling 1,184 vs 34 |
| `heritier` | `héritier` | 34 | accented spelling 6,644 vs 34 |
| `reverend` | `révérend` | 34 | accented spelling 535 vs 34 |
| `medicis` | `médicis` | 34 | accented spelling 1,248 vs 34 |
| `carrere` | `carrère` | 34 | accented spelling 354 vs 34 |
| `tressee` | `tresser` | 34 | accented spelling 509 vs 34 |
| `retention` | `rétention` | 34 | accented spelling 4,740 vs 34 |
| `saint-raphael` | `saint-raphaël` | 34 | accented spelling 388 vs 34 |
| `meritent` | `mériter` | 34 | accented spelling 2,384 vs 34 |
| `prets` | `prêt` | 34 | accented spelling 12,975 vs 34 |
| `deplacements` | `déplacement` | 34 | accented spelling 7,381 vs 34 |
| `cameleon` | `caméléon` | 34 | accented spelling 811 vs 34 |
| `solfege` | `solfège` | 34 | accented spelling 1,606 vs 34 |
| `slovenie` | `slovénie` | 34 | accented spelling 1,646 vs 34 |
| `eco-construction` | `éco-construction` | 34 | accented spelling 246 vs 34 |
| `edredon` | `édredon` | 34 | accented spelling 203 vs 34 |
| `scolarite` | `scolarité` | 34 | accented spelling 6,015 vs 34 |
| `archeologie` | `archéologie` | 34 | accented spelling 4,187 vs 34 |
| `nigerian` | `nigérian` | 33 | accented spelling 1,458 vs 33 |
| `faitage` | `faîtage` | 33 | accented spelling 206 vs 33 |
| `adequate` | `adéquat` | 33 | accented spelling 2,154 vs 33 |
| `epique` | `épique` | 33 | accented spelling 2,920 vs 33 |
| `comete` | `comète` | 33 | accented spelling 1,744 vs 33 |
| `mensualite` | `mensualité` | 33 | accented spelling 2,127 vs 33 |
| `telechargeable` | `téléchargeable` | 33 | accented spelling 3,697 vs 33 |
| `e-sante` | `e-santé` | 33 | accented spelling 618 vs 33 |
| `lecole` | `lécole` | 33 | accented spelling 328 vs 33 |
| `reminiscence` | `réminiscence` | 33 | accented spelling 428 vs 33 |
| `speculation` | `spéculation` | 33 | accented spelling 3,404 vs 33 |
| `fievre` | `fièvre` | 33 | accented spelling 7,224 vs 33 |
| `epicurien` | `épicurien` | 33 | accented spelling 416 vs 33 |
| `accompagnee` | `accompagner` | 33 | accented spelling 5,394 vs 33 |
| `resserre` | `resserrer` | 33 | accented spelling 246 vs 33 |
| `relacher` | `relâcher` | 33 | accented spelling 3,343 vs 33 |
| `apprehender` | `appréhender` | 33 | accented spelling 7,909 vs 33 |
| `defectueux` | `défectueux` | 33 | accented spelling 4,545 vs 33 |
| `hesitation` | `hésitation` | 33 | accented spelling 4,094 vs 33 |
| `desirer` | `désirer` | 33 | accented spelling 13,980 vs 33 |
| `appliquees` | `appliquer` | 33 | accented spelling 2,893 vs 33 |
| `bearn` | `béarn` | 33 | accented spelling 968 vs 33 |
| `finalite` | `finalité` | 33 | accented spelling 6,063 vs 33 |
| `recapitulatif` | `récapitulatif` | 33 | accented spelling 4,167 vs 33 |
| `gater` | `gâter` | 33 | accented spelling 3,122 vs 33 |
| `geante` | `géant` | 33 | accented spelling 1,290 vs 33 |
| `zenitude` | `zénitude` | 33 | accented spelling 180 vs 33 |
| `modelisation` | `modélisation` | 33 | accented spelling 5,600 vs 33 |
| `dechirer` | `déchirer` | 33 | accented spelling 4,125 vs 33 |
| `epagneul` | `épagneul` | 33 | accented spelling 199 vs 33 |
| `labbe` | `labbé` | 33 | accented spelling 286 vs 33 |
| `citoyennete` | `citoyenneté` | 33 | accented spelling 5,981 vs 33 |
| `rentabilite` | `rentabilité` | 33 | accented spelling 7,857 vs 33 |
| `gueguerre` | `guéguerre` | 33 | accented spelling 175 vs 33 |
| `compaore` | `compaoré` | 33 | accented spelling 390 vs 33 |
| `infidelite` | `infidélité` | 33 | accented spelling 1,201 vs 33 |
| `eclairages` | `éclairage` | 33 | accented spelling 1,098 vs 33 |
| `regionaux` | `régional` | 33 | accented spelling 4,832 vs 33 |
| `apercoit` | `apercevoir` | 33 | accented spelling 1,091 vs 33 |
| `etonnants` | `étonnant` | 33 | accented spelling 852 vs 33 |
| `rhumatoide` | `rhumatoïde` | 33 | accented spelling 634 vs 33 |
| `laic` | `laïc` | 33 | accented spelling 1,646 vs 33 |
| `teleconseiller` | `téléconseiller` | 33 | accented spelling 297 vs 33 |
| `dependent` | `dépendre` | 32 | accented spelling 2,566 vs 32 |
| `bove` | `bové` | 32 | accented spelling 410 vs 32 |
| `ajoutee` | `ajouter` | 32 | accented spelling 5,264 vs 32 |
| `taiga` | `taïga` | 32 | accented spelling 174 vs 32 |
| `mael` | `maël` | 32 | accented spelling 268 vs 32 |
| `auto-ecole` | `auto-école` | 32 | accented spelling 1,323 vs 32 |
| `funes` | `funès` | 32 | accented spelling 226 vs 32 |
| `anterieure` | `antérieur` | 32 | accented spelling 1,998 vs 32 |
| `repondent` | `répondre` | 32 | accented spelling 4,737 vs 32 |
| `criterium` | `critérium` | 32 | accented spelling 545 vs 32 |
| `frequentation` | `fréquentation` | 32 | accented spelling 5,333 vs 32 |
| `beneficie` | `bénéficier` | 32 | accented spelling 11,677 vs 32 |
| `etal` | `étal` | 32 | accented spelling 967 vs 32 |
| `relachement` | `relâchement` | 32 | accented spelling 1,500 vs 32 |
| `saint-exupery` | `saint-exupéry` | 32 | accented spelling 522 vs 32 |
| `herpes` | `herpès` | 32 | accented spelling 942 vs 32 |
| `periodique` | `périodique` | 32 | accented spelling 3,910 vs 32 |
| `benisse` | `bénir` | 32 | accented spelling 379 vs 32 |
| `pauvrete` | `pauvreté` | 32 | accented spelling 11,343 vs 32 |
| `babord` | `bâbord` | 32 | accented spelling 268 vs 32 |
| `eruptions` | `éruption` | 32 | accented spelling 614 vs 32 |
| `acerola` | `acérola` | 32 | accented spelling 262 vs 32 |
| `extrement` | `extrêment` | 32 | accented spelling 197 vs 32 |
| `cachee` | `cacher` | 32 | accented spelling 2,678 vs 32 |
| `connaitre` | `connaître` | 32 | accented spelling 153,183 vs 32 |
| `stabilite` | `stabilité` | 32 | accented spelling 15,737 vs 32 |
| `entraina` | `entraîner` | 32 | accented spelling 187 vs 32 |
| `genealogique` | `généalogique` | 32 | accented spelling 1,575 vs 32 |
| `pecresse` | `pécresse` | 32 | accented spelling 1,208 vs 32 |
| `emancipation` | `émancipation` | 32 | accented spelling 2,506 vs 32 |
| `trinite` | `trinité` | 32 | accented spelling 1,917 vs 32 |
| `sensualite` | `sensualité` | 32 | accented spelling 2,133 vs 32 |
| `sement` | `semer` | 32 | accented spelling 264 vs 32 |
| `juppe` | `juppé` | 32 | accented spelling 2,300 vs 32 |
| `demarquer` | `démarquer` | 32 | accented spelling 2,069 vs 32 |
| `capacites` | `capacité` | 32 | accented spelling 13,062 vs 32 |
| `betement` | `bêtement` | 32 | accented spelling 1,404 vs 32 |
| `democrate` | `démocrate` | 32 | accented spelling 4,534 vs 32 |
| `funeraire` | `funéraire` | 32 | accented spelling 3,413 vs 32 |
| `mediocre` | `médiocre` | 32 | accented spelling 3,065 vs 32 |
| `genereux` | `généreux` | 32 | accented spelling 9,868 vs 32 |
| `lievin` | `liévin` | 32 | accented spelling 286 vs 32 |
| `obsolete` | `obsolète` | 32 | accented spelling 2,648 vs 32 |
| `noumea` | `nouméa` | 32 | accented spelling 810 vs 32 |
| `modalite` | `modalité` | 32 | accented spelling 14,867 vs 32 |
| `electrode` | `électrode` | 32 | accented spelling 1,035 vs 32 |
| `quimperle` | `quimperlé` | 32 | accented spelling 218 vs 32 |
| `deontologie` | `déontologie` | 32 | accented spelling 3,391 vs 32 |
| `hospitaliere` | `hospitalier` | 32 | accented spelling 1,215 vs 32 |
| `defenderesse` | `défendeur` | 32 | accented spelling 187 vs 32 |
| `ethiopie` | `éthiopie` | 31 | accented spelling 1,753 vs 31 |
| `reels` | `réel` | 31 | accented spelling 4,442 vs 31 |
| `eminent` | `éminent` | 31 | accented spelling 1,910 vs 31 |
| `piemont` | `piémont` | 31 | accented spelling 819 vs 31 |
| `decroche` | `décrocher` | 31 | accented spelling 2,451 vs 31 |
| `equipier` | `équipier` | 31 | accented spelling 1,032 vs 31 |
| `passionnement` | `passionnément` | 31 | accented spelling 914 vs 31 |
| `cevenne` | `cévenne` | 31 | accented spelling 800 vs 31 |
| `ecologiste` | `écologiste` | 31 | accented spelling 3,308 vs 31 |
| `cranien` | `crânien` | 31 | accented spelling 674 vs 31 |
| `equin` | `équin` | 31 | accented spelling 483 vs 31 |
| `epave` | `épave` | 31 | accented spelling 2,149 vs 31 |
| `lezard` | `lézard` | 31 | accented spelling 1,320 vs 31 |
| `segur` | `ségur` | 31 | accented spelling 414 vs 31 |
| `eclectique` | `éclectique` | 31 | accented spelling 1,617 vs 31 |
| `faisabilite` | `faisabilité` | 31 | accented spelling 3,108 vs 31 |
| `seme` | `semer` | 31 | accented spelling 1,629 vs 31 |
| `archetype` | `archétype` | 31 | accented spelling 1,014 vs 31 |
| `ecrites` | `écrire` | 31 | accented spelling 2,631 vs 31 |
| `infame` | `infâme` | 31 | accented spelling 1,103 vs 31 |
| `expeditions` | `expédition` | 31 | accented spelling 1,492 vs 31 |
| `devotion` | `dévotion` | 31 | accented spelling 1,581 vs 31 |
| `alcove` | `alcôve` | 31 | accented spelling 403 vs 31 |
| `papandreou` | `papandréou` | 31 | accented spelling 174 vs 31 |
| `legendaire` | `légendaire` | 31 | accented spelling 6,480 vs 31 |
| `demontrer` | `démontrer` | 31 | accented spelling 18,791 vs 31 |
| `chainage` | `chaînage` | 31 | accented spelling 174 vs 31 |
| `mediter` | `méditer` | 31 | accented spelling 3,305 vs 31 |
| `electrodes` | `électrode` | 31 | accented spelling 580 vs 31 |
| `coherent` | `cohérent` | 31 | accented spelling 6,309 vs 31 |
| `energique` | `énergique` | 31 | accented spelling 2,399 vs 31 |
| `geode` | `géode` | 31 | accented spelling 241 vs 31 |
| `reuni` | `réunir` | 31 | accented spelling 3,194 vs 31 |
| `epanouissement` | `épanouissement` | 31 | accented spelling 4,213 vs 31 |
| `leonie` | `léonie` | 31 | accented spelling 378 vs 31 |
| `paien` | `païen` | 31 | accented spelling 1,180 vs 31 |
| `selectionnant` | `sélectionner` | 30 | accented spelling 1,119 vs 30 |
| `diplomant` | `diplômant` | 30 | accented spelling 318 vs 30 |
| `aumonier` | `aumônier` | 30 | accented spelling 532 vs 30 |
| `clarte` | `clarté` | 30 | accented spelling 5,821 vs 30 |
| `maitrisons` | `maîtriser` | 30 | accented spelling 174 vs 30 |
| `financierement` | `financièrement` | 30 | accented spelling 4,762 vs 30 |
| `poncage` | `ponçage` | 30 | accented spelling 1,320 vs 30 |
| `depanner` | `dépanner` | 30 | accented spelling 1,958 vs 30 |
| `realisez` | `réaliser` | 30 | accented spelling 2,599 vs 30 |
| `reouverture` | `réouverture` | 30 | accented spelling 2,835 vs 30 |
| `equilibrage` | `équilibrage` | 30 | accented spelling 1,386 vs 30 |
| `inevitable` | `inévitable` | 30 | accented spelling 4,465 vs 30 |
| `ecossais` | `écossais` | 30 | accented spelling 2,963 vs 30 |
| `coit` | `coït` | 30 | accented spelling 206 vs 30 |
| `defaire` | `défaire` | 30 | accented spelling 4,064 vs 30 |
| `detergent` | `détergent` | 30 | accented spelling 2,104 vs 30 |
| `celestin` | `célestin` | 30 | accented spelling 509 vs 30 |
| `polystyrene` | `polystyrène` | 30 | accented spelling 1,402 vs 30 |
| `puree` | `purée` | 30 | accented spelling 9,096 vs 30 |
| `c-a-d` | `c-à-d` | 30 | accented spelling 194 vs 30 |
| `editez` | `éditer` | 30 | accented spelling 150 vs 30 |
| `ecarts` | `écart` | 30 | accented spelling 1,894 vs 30 |
| `trophee` | `trophée` | 30 | accented spelling 8,637 vs 30 |
| `egaliseur` | `égaliseur` | 30 | accented spelling 405 vs 30 |
| `etymologie` | `étymologie` | 30 | accented spelling 1,116 vs 30 |
| `pretend` | `prétendre` | 30 | accented spelling 2,444 vs 30 |
| `lachent` | `lâcher` | 30 | accented spelling 316 vs 30 |
| `temperance` | `tempérance` | 30 | accented spelling 260 vs 30 |
| `etudions` | `étudier` | 30 | accented spelling 451 vs 30 |
| `meridien` | `méridien` | 30 | accented spelling 1,267 vs 30 |
| `egide` | `égide` | 30 | accented spelling 2,582 vs 30 |
| `rotie` | `rôtie` | 30 | accented spelling 662 vs 30 |
| `enchante` | `enchanté` | 30 | accented spelling 2,184 vs 30 |
| `reciproque` | `réciproque` | 30 | accented spelling 2,642 vs 30 |
| `caiman` | `caïman` | 30 | accented spelling 384 vs 30 |
| `decennale` | `décennal` | 30 | accented spelling 731 vs 30 |
| `competitive` | `compétitif` | 29 | accented spelling 712 vs 29 |
| `demarque` | `démarquer` | 29 | accented spelling 710 vs 29 |
| `trouvee` | `trouver` | 29 | accented spelling 3,079 vs 29 |
| `acquereur` | `acquéreur` | 29 | accented spelling 5,079 vs 29 |
| `abandonnee` | `abandonner` | 29 | accented spelling 1,413 vs 29 |
| `timidite` | `timidité` | 29 | accented spelling 1,521 vs 29 |
| `detenir` | `détenir` | 29 | accented spelling 13,667 vs 29 |
| `hevea` | `hévéa` | 29 | accented spelling 330 vs 29 |
| `prealablement` | `préalablement` | 29 | accented spelling 8,983 vs 29 |
| `regaler` | `régaler` | 29 | accented spelling 2,695 vs 29 |
| `cosmetiques` | `cosmétique` | 29 | accented spelling 4,805 vs 29 |
| `degorgement` | `dégorgement` | 29 | accented spelling 394 vs 29 |
| `etable` | `étable` | 29 | accented spelling 876 vs 29 |
| `paturage` | `pâturage` | 29 | accented spelling 1,546 vs 29 |
| `decadence` | `décadence` | 29 | accented spelling 1,101 vs 29 |
| `bechir` | `béchir` | 29 | accented spelling 170 vs 29 |
| `pecan` | `pécan` | 29 | accented spelling 958 vs 29 |
| `electrovan` | `électrovan` | 29 | accented spelling 148 vs 29 |
| `epaviste` | `épaviste` | 29 | accented spelling 217 vs 29 |
| `aperitif` | `apéritif` | 29 | accented spelling 6,366 vs 29 |
| `chatiment` | `châtiment` | 29 | accented spelling 1,659 vs 29 |
| `accelerateur` | `accélérateur` | 29 | accented spelling 2,905 vs 29 |
| `decalage` | `décalage` | 29 | accented spelling 5,335 vs 29 |
| `keratine` | `kératine` | 29 | accented spelling 797 vs 29 |
| `comprehensible` | `compréhensible` | 29 | accented spelling 3,363 vs 29 |
| `degager` | `dégager` | 29 | accented spelling 12,825 vs 29 |
| `audite` | `audité` | 29 | accented spelling 275 vs 29 |
| `cancerologie` | `cancérologie` | 29 | accented spelling 842 vs 29 |
| `arretent` | `arrêter` | 29 | accented spelling 744 vs 29 |
| `self-defense` | `self-défense` | 29 | accented spelling 190 vs 29 |
| `pondichery` | `pondichéry` | 29 | accented spelling 338 vs 29 |
| `regression` | `régression` | 29 | accented spelling 2,251 vs 29 |
| `halogene` | `halogène` | 29 | accented spelling 1,013 vs 29 |
| `kilometrage` | `kilométrage` | 29 | accented spelling 1,704 vs 29 |
| `buprenorphine` | `buprénorphine` | 29 | accented spelling 148 vs 29 |
| `dieudonne` | `dieudonné` | 29 | accented spelling 2,484 vs 29 |
| `indument` | `indûment` | 29 | accented spelling 566 vs 29 |
| `competitivite` | `compétitivité` | 29 | accented spelling 6,848 vs 29 |
| `anesthesiste` | `anesthésiste` | 29 | accented spelling 705 vs 29 |
| `fraternite` | `fraternité` | 29 | accented spelling 5,363 vs 29 |
| `eloignez` | `éloigner` | 29 | accented spelling 188 vs 29 |
| `psyche` | `psyché` | 29 | accented spelling 995 vs 29 |
| `billere` | `billère` | 29 | accented spelling 191 vs 29 |
| `aloes` | `aloès` | 29 | accented spelling 522 vs 29 |
| `specifications` | `spécification` | 29 | accented spelling 3,570 vs 29 |
| `curiosite` | `curiosité` | 29 | accented spelling 10,513 vs 29 |
| `incontrolable` | `incontrôlable` | 28 | accented spelling 1,128 vs 28 |
| `avancee` | `avancée` | 28 | accented spelling 14,894 vs 28 |
| `celebrite` | `célébrité` | 28 | accented spelling 4,535 vs 28 |
| `creatrice` | `créatrice` | 28 | accented spelling 6,932 vs 28 |
| `paracetamol` | `paracétamol` | 28 | accented spelling 733 vs 28 |
| `creativite` | `créativité` | 28 | accented spelling 15,646 vs 28 |
| `palir` | `pâlir` | 28 | accented spelling 667 vs 28 |
| `selecteur` | `sélecteur` | 28 | accented spelling 1,878 vs 28 |
| `declin` | `déclin` | 28 | accented spelling 4,925 vs 28 |
| `credible` | `crédible` | 28 | accented spelling 4,747 vs 28 |
| `etymologiquement` | `étymologiquement` | 28 | accented spelling 250 vs 28 |
| `ampere` | `ampère` | 28 | accented spelling 654 vs 28 |
| `desordre` | `désordre` | 28 | accented spelling 4,616 vs 28 |
| `randonnees` | `randonnée` | 28 | accented spelling 4,188 vs 28 |
| `logitheque` | `logithèque` | 28 | accented spelling 256 vs 28 |
| `herisson` | `hérisson` | 28 | accented spelling 1,456 vs 28 |
| `nouvelle-zelande` | `nouvelle-zélande` | 28 | accented spelling 3,504 vs 28 |
| `mot-cle` | `mot-clé` | 28 | accented spelling 5,663 vs 28 |
| `heraklion` | `héraklion` | 28 | accented spelling 194 vs 28 |
| `denoncer` | `dénoncer` | 28 | accented spelling 16,160 vs 28 |
| `melangeur` | `mélangeur` | 28 | accented spelling 1,637 vs 28 |
| `reflechi` | `réfléchir` | 28 | accented spelling 1,694 vs 28 |
| `sevice` | `sévice` | 28 | accented spelling 289 vs 28 |
| `delirant` | `délirant` | 28 | accented spelling 1,764 vs 28 |
| `equestres` | `équestre` | 28 | accented spelling 530 vs 28 |
| `securiser` | `sécuriser` | 28 | accented spelling 22,638 vs 28 |
| `prevoit` | `prévoir` | 28 | accented spelling 9,661 vs 28 |
| `creve` | `crever` | 28 | accented spelling 936 vs 28 |
| `copie-colle` | `copié-collé` | 28 | accented spelling 268 vs 28 |
| `genetique` | `génétique` | 28 | accented spelling 8,960 vs 28 |
| `etendard` | `étendard` | 28 | accented spelling 898 vs 28 |
| `sortilege` | `sortilège` | 28 | accented spelling 735 vs 28 |
| `decoller` | `décoller` | 28 | accented spelling 5,043 vs 28 |
| `laureat` | `lauréat` | 28 | accented spelling 6,095 vs 28 |
| `elixirs` | `élixir` | 28 | accented spelling 261 vs 28 |
| `deviation` | `déviation` | 28 | accented spelling 1,427 vs 28 |
| `guerisseur` | `guérisseur` | 28 | accented spelling 991 vs 28 |
| `exterieures` | `extérieur` | 28 | accented spelling 4,381 vs 28 |
| `feliciter` | `féliciter` | 28 | accented spelling 5,637 vs 28 |
| `usees` | `user` | 28 | accented spelling 550 vs 28 |
| `resilient` | `résilient` | 28 | accented spelling 511 vs 28 |
| `epitaphe` | `épitaphe` | 27 | accented spelling 217 vs 27 |
| `blamer` | `blâmer` | 27 | accented spelling 1,604 vs 27 |
| `magnetisme` | `magnétisme` | 27 | accented spelling 1,573 vs 27 |
| `elles-meme` | `elles-même` | 27 | accented spelling 232 vs 27 |
| `acheve` | `achever` | 27 | accented spelling 2,581 vs 27 |
| `correlation` | `corrélation` | 27 | accented spelling 2,453 vs 27 |
| `desimlockage` | `désimlockage` | 27 | accented spelling 222 vs 27 |
| `connectee` | `connecter` | 27 | accented spelling 2,575 vs 27 |
| `apprecient` | `apprécier` | 27 | accented spelling 1,937 vs 27 |
| `etonnement` | `étonnement` | 27 | accented spelling 2,202 vs 27 |
| `fatalite` | `fatalité` | 27 | accented spelling 1,691 vs 27 |
| `archeologique` | `archéologique` | 27 | accented spelling 4,643 vs 27 |
| `kerastase` | `kérastase` | 27 | accented spelling 221 vs 27 |
| `coreen` | `coréen` | 27 | accented spelling 4,874 vs 27 |
| `sept-iles` | `sept-îles` | 27 | accented spelling 414 vs 27 |
| `lycees` | `lycée` | 27 | accented spelling 2,891 vs 27 |
| `seduisant` | `séduisant` | 27 | accented spelling 3,666 vs 27 |
| `renaux` | `rénal` | 27 | accented spelling 380 vs 27 |
| `anerie` | `ânerie` | 27 | accented spelling 318 vs 27 |
| `paleo` | `paléo` | 27 | accented spelling 582 vs 27 |
| `spermatozoide` | `spermatozoïde` | 27 | accented spelling 663 vs 27 |
| `fetiche` | `fétiche` | 27 | accented spelling 2,310 vs 27 |
| `tetouan` | `tétouan` | 27 | accented spelling 326 vs 27 |
| `geniale` | `génial` | 27 | accented spelling 1,818 vs 27 |
| `bicetre` | `bicêtre` | 27 | accented spelling 216 vs 27 |
| `patre` | `pâtre` | 27 | accented spelling 193 vs 27 |
| `signaletique` | `signalétique` | 27 | accented spelling 2,330 vs 27 |
| `regine` | `régine` | 27 | accented spelling 824 vs 27 |
| `mahe` | `mahé` | 27 | accented spelling 586 vs 27 |
| `aeration` | `aération` | 27 | accented spelling 3,143 vs 27 |
| `passione` | `passioné` | 27 | accented spelling 156 vs 27 |
| `selestat` | `sélestat` | 27 | accented spelling 474 vs 27 |
| `rodeur` | `rôdeur` | 27 | accented spelling 212 vs 27 |
| `decade` | `décade` | 27 | accented spelling 277 vs 27 |
| `ecarlate` | `écarlate` | 27 | accented spelling 873 vs 27 |
| `desolation` | `désolation` | 27 | accented spelling 828 vs 27 |
| `sevigne` | `sévigné` | 27 | accented spelling 524 vs 27 |
| `developpez` | `développer` | 27 | accented spelling 1,173 vs 27 |
| `decryptage` | `décryptage` | 27 | accented spelling 1,966 vs 27 |
| `destabiliser` | `déstabiliser` | 27 | accented spelling 2,061 vs 27 |
| `continuite` | `continuité` | 27 | accented spelling 9,981 vs 27 |
| `enigmatique` | `énigmatique` | 27 | accented spelling 1,608 vs 27 |
| `beji` | `béji` | 27 | accented spelling 274 vs 27 |
| `egouttoir` | `égouttoir` | 27 | accented spelling 337 vs 27 |
| `cachees` | `cacher` | 27 | accented spelling 1,360 vs 27 |
| `barometre` | `baromètre` | 27 | accented spelling 3,708 vs 27 |
| `francois-xavier` | `françois-xavier` | 27 | accented spelling 732 vs 27 |
| `desinfection` | `désinfection` | 27 | accented spelling 2,613 vs 27 |
| `levee` | `levée` | 27 | accented spelling 9,151 vs 27 |
| `multimetre` | `multimètre` | 27 | accented spelling 355 vs 27 |
| `deranger` | `déranger` | 26 | accented spelling 6,300 vs 26 |
| `americaines` | `américain` | 26 | accented spelling 5,566 vs 26 |
| `eprouver` | `éprouver` | 26 | accented spelling 7,611 vs 26 |
| `regionales` | `régional` | 26 | accented spelling 6,194 vs 26 |
| `reunions` | `réunion` | 26 | accented spelling 7,721 vs 26 |
| `simultanement` | `simultanément` | 26 | accented spelling 7,427 vs 26 |
| `odeon` | `odéon` | 26 | accented spelling 462 vs 26 |
| `pepito` | `pépito` | 26 | accented spelling 158 vs 26 |
| `apercois` | `apercevoir` | 26 | accented spelling 490 vs 26 |
| `densite` | `densité` | 26 | accented spelling 10,387 vs 26 |
| `previent` | `prévenir` | 26 | accented spelling 1,907 vs 26 |
| `museal` | `muséal` | 26 | accented spelling 411 vs 26 |
| `belier` | `bélier` | 26 | accented spelling 2,062 vs 26 |
| `economiseur` | `économiseur` | 26 | accented spelling 682 vs 26 |
| `adaptees` | `adapter` | 26 | accented spelling 7,831 vs 26 |
| `beguin` | `béguin` | 26 | accented spelling 515 vs 26 |
| `ayurvedique` | `ayurvédique` | 26 | accented spelling 1,271 vs 26 |
| `retablissement` | `rétablissement` | 26 | accented spelling 4,052 vs 26 |
| `protegez` | `protéger` | 26 | accented spelling 1,464 vs 26 |
| `septieme` | `septième` | 26 | accented spelling 9,683 vs 26 |
| `poupees` | `poupée` | 26 | accented spelling 2,156 vs 26 |
| `levent` | `lever` | 26 | accented spelling 230 vs 26 |
| `chale` | `châle` | 26 | accented spelling 1,280 vs 26 |
| `imbecile` | `imbécile` | 26 | accented spelling 2,214 vs 26 |
| `realisees` | `réaliser` | 26 | accented spelling 8,099 vs 26 |
| `hetre` | `hêtre` | 26 | accented spelling 2,094 vs 26 |
| `federale` | `fédéral` | 26 | accented spelling 5,220 vs 26 |
| `jeuner` | `jeûner` | 26 | accented spelling 794 vs 26 |
| `venitien` | `vénitien` | 26 | accented spelling 1,122 vs 26 |
| `berard` | `bérard` | 26 | accented spelling 332 vs 26 |
| `accordeon` | `accordéon` | 26 | accented spelling 1,932 vs 26 |
| `createurs` | `créateur` | 26 | accented spelling 6,491 vs 26 |
| `evitant` | `éviter` | 26 | accented spelling 2,817 vs 26 |
| `creatine` | `créatine` | 26 | accented spelling 1,152 vs 26 |
| `differentiel` | `différentiel` | 26 | accented spelling 2,461 vs 26 |
| `cinemas` | `cinéma` | 26 | accented spelling 1,162 vs 26 |
| `sekou` | `sékou` | 26 | accented spelling 286 vs 26 |
| `facades` | `façade` | 26 | accented spelling 2,443 vs 26 |
| `averroes` | `averroès` | 26 | accented spelling 146 vs 26 |
| `caliner` | `câliner` | 26 | accented spelling 413 vs 26 |
| `eternellement` | `éternellement` | 26 | accented spelling 1,940 vs 26 |
| `lenine` | `lénine` | 26 | accented spelling 1,022 vs 26 |
| `selectif` | `sélectif` | 26 | accented spelling 3,190 vs 26 |
| `remunere` | `rémunérer` | 26 | accented spelling 1,309 vs 26 |
| `enqueteur` | `enquêteur` | 26 | accented spelling 3,547 vs 26 |
| `retractable` | `rétractable` | 26 | accented spelling 1,156 vs 26 |
| `jeroboam` | `jéroboam` | 26 | accented spelling 181 vs 26 |
| `raphaelle` | `raphaëlle` | 26 | accented spelling 370 vs 26 |
| `genealogie` | `généalogie` | 26 | accented spelling 1,963 vs 26 |
| `leglise` | `léglise` | 26 | accented spelling 132 vs 26 |
| `stupefiant` | `stupéfiant` | 26 | accented spelling 2,239 vs 26 |
| `deballe` | `déballer` | 26 | accented spelling 232 vs 26 |
| `deratisation` | `dératisation` | 26 | accented spelling 1,061 vs 26 |
| `derouler` | `dérouler` | 25 | accented spelling 4,125 vs 25 |
| `reconfort` | `réconfort` | 25 | accented spelling 2,283 vs 25 |
| `preservation` | `préservation` | 25 | accented spelling 6,386 vs 25 |
| `enclenche` | `enclencher` | 25 | accented spelling 266 vs 25 |
| `eoliennes` | `éolienne` | 25 | accented spelling 1,183 vs 25 |
| `localite` | `localité` | 25 | accented spelling 5,577 vs 25 |
| `episcopal` | `épiscopal` | 25 | accented spelling 745 vs 25 |
| `creent` | `créer` | 25 | accented spelling 3,243 vs 25 |
| `budgetaires` | `budgétaire` | 25 | accented spelling 2,538 vs 25 |
| `perpetuellement` | `perpétuellement` | 25 | accented spelling 606 vs 25 |
| `inedite` | `inédit` | 25 | accented spelling 2,863 vs 25 |
| `elire` | `élire` | 25 | accented spelling 14,495 vs 25 |
| `eux-meme` | `eux-même` | 25 | accented spelling 1,020 vs 25 |
| `tranches` | `trancher` | 25 | accented spelling 220 vs 25 |
| `proces-verbal` | `procès-verbal` | 25 | accented spelling 3,624 vs 25 |
| `depister` | `dépister` | 25 | accented spelling 1,207 vs 25 |
| `epilateur` | `épilateur` | 25 | accented spelling 515 vs 25 |
| `echafaudages` | `échafaudage` | 25 | accented spelling 296 vs 25 |
| `genome` | `génome` | 25 | accented spelling 1,379 vs 25 |
| `pitie` | `pitié` | 25 | accented spelling 4,904 vs 25 |
| `enterree` | `enterrer` | 25 | accented spelling 610 vs 25 |
| `ecarter` | `écarter` | 25 | accented spelling 6,203 vs 25 |
| `coudiere` | `coudière` | 25 | accented spelling 174 vs 25 |
| `imprevu` | `imprévu` | 25 | accented spelling 2,346 vs 25 |
| `eclaircissement` | `éclaircissement` | 25 | accented spelling 984 vs 25 |
| `cathedrale` | `cathédrale` | 25 | accented spelling 10,681 vs 25 |
| `irreversible` | `irréversible` | 25 | accented spelling 1,886 vs 25 |
| `antiderapant` | `antidérapant` | 25 | accented spelling 2,215 vs 25 |
| `abimer` | `abîmer` | 25 | accented spelling 3,563 vs 25 |
| `photovoltaiques` | `photovoltaïque` | 25 | accented spelling 1,351 vs 25 |
| `cohesion` | `cohésion` | 25 | accented spelling 7,124 vs 25 |
| `cigeo` | `cigéo` | 25 | accented spelling 132 vs 25 |
| `eliminatoires` | `éliminatoire` | 25 | accented spelling 801 vs 25 |
| `feministe` | `féministe` | 25 | accented spelling 4,093 vs 25 |
| `retif` | `rétif` | 25 | accented spelling 228 vs 25 |
| `negatives` | `négatif` | 25 | accented spelling 2,478 vs 25 |
| `melangez` | `mélanger` | 25 | accented spelling 6,418 vs 25 |
| `levrier` | `lévrier` | 25 | accented spelling 228 vs 25 |
| `glacon` | `glaçon` | 25 | accented spelling 1,647 vs 25 |
| `appret` | `apprêt` | 25 | accented spelling 778 vs 25 |
| `decorateur` | `décorateur` | 25 | accented spelling 1,629 vs 25 |
| `biomedical` | `biomédical` | 25 | accented spelling 564 vs 25 |
| `hypermarche` | `hypermarché` | 25 | accented spelling 959 vs 25 |
| `madere` | `madère` | 25 | accented spelling 863 vs 25 |
| `elevez` | `élever` | 25 | accented spelling 154 vs 25 |
| `bundchen` | `bündchen` | 25 | accented spelling 130 vs 25 |
| `bresilienne` | `brésilien` | 25 | accented spelling 1,496 vs 25 |
| `generosite` | `générosité` | 25 | accented spelling 5,812 vs 25 |
| `uzes` | `uzès` | 25 | accented spelling 526 vs 25 |
| `polymere` | `polymère` | 25 | accented spelling 2,452 vs 25 |
| `deconner` | `déconner` | 25 | accented spelling 1,195 vs 25 |
| `alesia` | `alésia` | 25 | accented spelling 332 vs 25 |
| `specialisation` | `spécialisation` | 25 | accented spelling 3,869 vs 25 |
| `commenca` | `commencer` | 25 | accented spelling 1,785 vs 25 |
| `etirement` | `étirement` | 25 | accented spelling 1,952 vs 25 |
| `egyptiennes` | `égyptien` | 25 | accented spelling 363 vs 25 |
| `reinitialiser` | `réinitialiser` | 25 | accented spelling 2,679 vs 25 |
| `diocese` | `diocèse` | 25 | accented spelling 4,113 vs 25 |
| `traitrise` | `traîtrise` | 25 | accented spelling 148 vs 25 |
| `conforte` | `conforter` | 25 | accented spelling 296 vs 25 |
| `samourais` | `samouraï` | 25 | accented spelling 192 vs 25 |
| `dorothee` | `dorothée` | 25 | accented spelling 842 vs 25 |
| `kaleidoscope` | `kaléidoscope` | 25 | accented spelling 328 vs 25 |
| `intolerance` | `intolérance` | 25 | accented spelling 3,108 vs 25 |
| `gemo` | `gémo` | 25 | accented spelling 148 vs 25 |
| `thies` | `thiès` | 25 | accented spelling 516 vs 25 |
| `commodite` | `commodité` | 25 | accented spelling 4,329 vs 25 |
| `tolerie` | `tôlerie` | 25 | accented spelling 264 vs 25 |
| `habillee` | `habiller` | 25 | accented spelling 1,005 vs 25 |
| `meribel` | `méribel` | 25 | accented spelling 357 vs 25 |
| `mediatique` | `médiatique` | 25 | accented spelling 9,184 vs 25 |
| `benevoles` | `bénévole` | 25 | accented spelling 6,734 vs 25 |
| `telemark` | `télémark` | 25 | accented spelling 152 vs 25 |
| `reunir` | `réunir` | 25 | accented spelling 23,780 vs 25 |
| `temeraire` | `téméraire` | 25 | accented spelling 1,048 vs 25 |
| `previsions` | `prévision` | 25 | accented spelling 5,300 vs 25 |
| `opportunites` | `opportunité` | 25 | accented spelling 6,579 vs 25 |
| `juillet-aout` | `juillet-août` | 25 | accented spelling 610 vs 25 |
| `diete` | `diète` | 25 | accented spelling 1,372 vs 25 |
| `percage` | `perçage` | 25 | accented spelling 1,555 vs 25 |
| `indecent` | `indécent` | 25 | accented spelling 938 vs 25 |
| `televiseur` | `téléviseur` | 24 | accented spelling 6,987 vs 24 |
| `concoit` | `concevoir` | 24 | accented spelling 1,965 vs 24 |
| `guillotiere` | `guillotière` | 24 | accented spelling 138 vs 24 |
| `planetarium` | `planétarium` | 24 | accented spelling 407 vs 24 |
| `graphene` | `graphène` | 24 | accented spelling 214 vs 24 |
| `etablit` | `établir` | 24 | accented spelling 2,540 vs 24 |
| `plantagenet` | `plantagenêt` | 24 | accented spelling 149 vs 24 |
| `pulverisation` | `pulvérisation` | 24 | accented spelling 1,920 vs 24 |
| `intensite` | `intensité` | 24 | accented spelling 13,666 vs 24 |
| `gnassingbe` | `gnassingbé` | 24 | accented spelling 226 vs 24 |
| `animee` | `animer` | 24 | accented spelling 3,934 vs 24 |
| `feret` | `féret` | 24 | accented spelling 140 vs 24 |
| `tresorier` | `trésorier` | 24 | accented spelling 2,003 vs 24 |
| `creance` | `créance` | 24 | accented spelling 3,681 vs 24 |
| `nouvelle-ecosse` | `nouvelle-écosse` | 24 | accented spelling 890 vs 24 |
| `declencher` | `déclencher` | 24 | accented spelling 10,051 vs 24 |
| `echouer` | `échouer` | 24 | accented spelling 5,764 vs 24 |
| `prevus` | `prévoir` | 24 | accented spelling 5,843 vs 24 |
| `congregation` | `congrégation` | 24 | accented spelling 1,723 vs 24 |
| `echoppe` | `échoppe` | 24 | accented spelling 654 vs 24 |
| `rincage` | `rinçage` | 24 | accented spelling 2,197 vs 24 |
| `norvegien` | `norvégien` | 24 | accented spelling 3,146 vs 24 |
| `cheche` | `chèche` | 24 | accented spelling 249 vs 24 |
| `hamecon` | `hameçon` | 24 | accented spelling 873 vs 24 |
| `resveratrol` | `resvératrol` | 24 | accented spelling 240 vs 24 |
| `decoupage` | `découpage` | 24 | accented spelling 3,169 vs 24 |
| `redemarrage` | `redémarrage` | 24 | accented spelling 2,027 vs 24 |
| `methodologique` | `méthodologique` | 24 | accented spelling 2,361 vs 24 |
| `covea` | `covéa` | 24 | accented spelling 130 vs 24 |
| `batisseur` | `bâtisseur` | 24 | accented spelling 779 vs 24 |
| `defiler` | `défiler` | 24 | accented spelling 5,467 vs 24 |
| `funebre` | `funèbre` | 24 | accented spelling 1,558 vs 24 |
| `sterilisation` | `stérilisation` | 24 | accented spelling 1,982 vs 24 |
| `al-khelaifi` | `al-khelaïfi` | 24 | accented spelling 228 vs 24 |
| `centralisee` | `centraliser` | 24 | accented spelling 981 vs 24 |
| `echalotte` | `échalotte` | 24 | accented spelling 207 vs 24 |
| `moliere` | `molière` | 24 | accented spelling 2,542 vs 24 |
| `electro-pop` | `électro-pop` | 24 | accented spelling 122 vs 24 |
| `la-haut` | `là-haut` | 24 | accented spelling 1,664 vs 24 |
| `letourneau` | `létourneau` | 24 | accented spelling 140 vs 24 |
| `obeissance` | `obéissance` | 24 | accented spelling 1,619 vs 24 |
| `seropositif` | `séropositif` | 24 | accented spelling 587 vs 24 |
| `anemone` | `anémone` | 24 | accented spelling 437 vs 24 |
| `leducation` | `léducation` | 24 | accented spelling 158 vs 24 |
| `deposez` | `déposer` | 24 | accented spelling 3,461 vs 24 |
| `pluralite` | `pluralité` | 24 | accented spelling 1,570 vs 24 |
| `telethon` | `téléthon` | 24 | accented spelling 1,300 vs 24 |
| `recus` | `recevoir` | 24 | accented spelling 3,695 vs 24 |
| `ideologie` | `idéologie` | 24 | accented spelling 6,079 vs 24 |
| `elargie` | `élargir` | 24 | accented spelling 1,063 vs 24 |
| `accreditation` | `accréditation` | 24 | accented spelling 2,126 vs 24 |
| `metronome` | `métronome` | 24 | accented spelling 400 vs 24 |
| `potte` | `potté` | 24 | accented spelling 128 vs 24 |
| `mechoui` | `méchoui` | 24 | accented spelling 216 vs 24 |
| `defrisage` | `défrisage` | 24 | accented spelling 278 vs 24 |
| `prerequis` | `prérequis` | 24 | accented spelling 1,565 vs 24 |
| `cesure` | `césure` | 24 | accented spelling 350 vs 24 |
| `bledina` | `blédina` | 23 | accented spelling 130 vs 23 |
| `eco-quartier` | `éco-quartier` | 23 | accented spelling 256 vs 23 |
| `appelees` | `appeler` | 23 | accented spelling 2,086 vs 23 |
| `reunit` | `réunir` | 23 | accented spelling 3,749 vs 23 |
| `soumaila` | `soumaïla` | 23 | accented spelling 132 vs 23 |
| `reversion` | `réversion` | 23 | accented spelling 528 vs 23 |
| `neoprene` | `néoprène` | 23 | accented spelling 1,487 vs 23 |
| `lelievre` | `lelièvre` | 23 | accented spelling 248 vs 23 |
| `salome` | `salomé` | 23 | accented spelling 784 vs 23 |
| `recolter` | `récolter` | 23 | accented spelling 8,227 vs 23 |
| `deduction` | `déduction` | 23 | accented spelling 4,194 vs 23 |
| `preventive` | `préventif` | 23 | accented spelling 1,658 vs 23 |
| `ethiques` | `éthique` | 23 | accented spelling 1,436 vs 23 |
| `raleur` | `râleur` | 23 | accented spelling 295 vs 23 |
| `artere` | `artère` | 23 | accented spelling 2,621 vs 23 |
| `abreviation` | `abréviation` | 23 | accented spelling 1,643 vs 23 |
| `fef` | `fèf` | 23 | accented spelling 212 vs 23 |
| `adherents` | `adhérent` | 23 | accented spelling 5,887 vs 23 |
| `soupcon` | `soupçon` | 23 | accented spelling 3,989 vs 23 |
| `pediatre` | `pédiatre` | 23 | accented spelling 1,619 vs 23 |
| `renomme` | `renommé` | 23 | accented spelling 3,118 vs 23 |
| `peage` | `péage` | 23 | accented spelling 1,905 vs 23 |
| `debrouiller` | `débrouiller` | 23 | accented spelling 461 vs 23 |
| `doree` | `doré` | 23 | accented spelling 2,560 vs 23 |
| `handicapees` | `handicapé` | 23 | accented spelling 4,664 vs 23 |
| `rotir` | `rôtir` | 23 | accented spelling 1,107 vs 23 |
| `electrification` | `électrification` | 23 | accented spelling 1,008 vs 23 |
| `nimois` | `nîmois` | 23 | accented spelling 332 vs 23 |
| `fecamp` | `fécamp` | 23 | accented spelling 412 vs 23 |
| `unanimite` | `unanimité` | 23 | accented spelling 6,264 vs 23 |
| `canope` | `canopé` | 23 | accented spelling 377 vs 23 |
| `setif` | `sétif` | 23 | accented spelling 518 vs 23 |
| `trefle` | `trèfle` | 23 | accented spelling 1,338 vs 23 |
| `debloque` | `débloquer` | 23 | accented spelling 812 vs 23 |
| `guerande` | `guérande` | 23 | accented spelling 1,016 vs 23 |
| `instantanement` | `instantanément` | 23 | accented spelling 5,956 vs 23 |
| `kasai` | `kasaï` | 23 | accented spelling 322 vs 23 |
| `litteralement` | `littéralement` | 23 | accented spelling 7,608 vs 23 |
| `angele` | `angèle` | 23 | accented spelling 682 vs 23 |
| `recession` | `récession` | 23 | accented spelling 3,273 vs 23 |
| `odyssee` | `odyssée` | 23 | accented spelling 1,879 vs 23 |
| `pretendre` | `prétendre` | 23 | accented spelling 11,879 vs 23 |
| `ethylotest` | `éthylotest` | 23 | accented spelling 312 vs 23 |
| `lepine` | `lépine` | 23 | accented spelling 1,118 vs 23 |
| `benefique` | `bénéfique` | 23 | accented spelling 7,872 vs 23 |
| `amorcage` | `amorçage` | 23 | accented spelling 957 vs 23 |
| `fiabilite` | `fiabilité` | 23 | accented spelling 10,800 vs 23 |
| `prohibe` | `prohibé` | 23 | accented spelling 383 vs 23 |
| `ayme` | `aymé` | 23 | accented spelling 156 vs 23 |
| `herouville` | `hérouville` | 23 | accented spelling 122 vs 23 |
| `mepris` | `mépris` | 23 | accented spelling 5,108 vs 23 |
| `rinpoche` | `rinpoché` | 23 | accented spelling 240 vs 23 |
| `paramedical` | `paramédical` | 23 | accented spelling 1,164 vs 23 |
| `rancon` | `rançon` | 23 | accented spelling 1,248 vs 23 |
| `lievre` | `lièvre` | 23 | accented spelling 1,506 vs 23 |
| `asymetrique` | `asymétrique` | 23 | accented spelling 2,430 vs 23 |
| `veteran` | `vétéran` | 23 | accented spelling 2,513 vs 23 |
| `polypropylene` | `polypropylène` | 23 | accented spelling 1,669 vs 23 |
| `serignan` | `sérignan` | 23 | accented spelling 146 vs 23 |
| `elit` | `élire` | 23 | accented spelling 295 vs 23 |
| `delicatesse` | `délicatesse` | 23 | accented spelling 3,174 vs 23 |
| `gerance` | `gérance` | 23 | accented spelling 945 vs 23 |
| `elasthan` | `élasthan` | 23 | accented spelling 559 vs 23 |
| `cinematique` | `cinématique` | 23 | accented spelling 1,116 vs 23 |
| `lodeve` | `lodève` | 23 | accented spelling 232 vs 23 |
| `securisation` | `sécurisation` | 23 | accented spelling 5,110 vs 23 |
| `amenageur` | `aménageur` | 23 | accented spelling 376 vs 23 |
| `aeroplan` | `aéroplan` | 23 | accented spelling 272 vs 23 |
| `gazelec` | `gazélec` | 23 | accented spelling 138 vs 23 |
| `electronicien` | `électronicien` | 23 | accented spelling 174 vs 23 |
| `equiterre` | `équiterre` | 23 | accented spelling 226 vs 23 |
| `ethologie` | `éthologie` | 23 | accented spelling 324 vs 23 |
| `delemont` | `delémont` | 23 | accented spelling 408 vs 23 |
| `echantillonnage` | `échantillonnage` | 23 | accented spelling 1,362 vs 23 |
| `anxiete` | `anxiété` | 23 | accented spelling 6,574 vs 23 |
| `attiree` | `attirer` | 23 | accented spelling 869 vs 23 |
| `agreer` | `agréer` | 22 | accented spelling 8,981 vs 22 |
| `murement` | `mûrement` | 22 | accented spelling 378 vs 22 |
| `differencier` | `différencier` | 22 | accented spelling 5,746 vs 22 |
| `garcons` | `garçon` | 22 | accented spelling 7,110 vs 22 |
| `lancome` | `lancôme` | 22 | accented spelling 536 vs 22 |
| `peguy` | `péguy` | 22 | accented spelling 346 vs 22 |
| `sidibe` | `sidibé` | 22 | accented spelling 388 vs 22 |
| `organisee` | `organiser` | 22 | accented spelling 10,770 vs 22 |
| `decouvrirez` | `découvrir` | 22 | accented spelling 3,285 vs 22 |
| `petunia` | `pétunia` | 22 | accented spelling 139 vs 22 |
| `posterieur` | `postérieur` | 22 | accented spelling 1,397 vs 22 |
| `eco-ptz` | `éco-ptz` | 22 | accented spelling 184 vs 22 |
| `flexibilite` | `flexibilité` | 22 | accented spelling 7,179 vs 22 |
| `presentez` | `présenter` | 22 | accented spelling 1,471 vs 22 |
| `sitot` | `sitôt` | 22 | accented spelling 1,728 vs 22 |
| `hebreu` | `hébreu` | 22 | accented spelling 3,253 vs 22 |
| `bollene` | `bollène` | 22 | accented spelling 114 vs 22 |
| `educatifs` | `éducatif` | 22 | accented spelling 1,903 vs 22 |
| `integralement` | `intégralement` | 22 | accented spelling 5,493 vs 22 |
| `mediatheque` | `médiathèque` | 22 | accented spelling 5,286 vs 22 |
| `zaire` | `zaïre` | 22 | accented spelling 404 vs 22 |
| `reclamer` | `réclamer` | 22 | accented spelling 12,386 vs 22 |
| `vegetation` | `végétation` | 22 | accented spelling 5,226 vs 22 |
| `bles` | `blé` | 22 | accented spelling 304 vs 22 |
| `ramene` | `ramener` | 22 | accented spelling 3,615 vs 22 |
| `demenageur` | `déménageur` | 22 | accented spelling 1,231 vs 22 |
| `deesse` | `déesse` | 22 | accented spelling 3,873 vs 22 |
| `posee` | `poser` | 22 | accented spelling 4,566 vs 22 |
| `grand-mere` | `grand-mère` | 22 | accented spelling 9,075 vs 22 |
| `electeurs` | `électeur` | 22 | accented spelling 4,873 vs 22 |
| `emane` | `émaner` | 22 | accented spelling 779 vs 22 |
| `doue` | `doué` | 22 | accented spelling 4,224 vs 22 |
| `emetteurs` | `émetteur` | 22 | accented spelling 835 vs 22 |
| `helice` | `hélice` | 22 | accented spelling 1,832 vs 22 |
| `temperament` | `tempérament` | 22 | accented spelling 2,719 vs 22 |
| `estee` | `estée` | 22 | accented spelling 246 vs 22 |
| `decaler` | `décaler` | 22 | accented spelling 4,481 vs 22 |
| `vezelay` | `vézelay` | 22 | accented spelling 336 vs 22 |
| `emblematique` | `emblématique` | 22 | accented spelling 8,300 vs 22 |
| `blogosphere` | `blogosphère` | 22 | accented spelling 2,243 vs 22 |
| `reunis` | `réunir` | 22 | accented spelling 4,270 vs 22 |
| `presidents` | `président` | 22 | accented spelling 2,923 vs 22 |
| `reconquerir` | `reconquérir` | 22 | accented spelling 1,460 vs 22 |
| `deport` | `déport` | 22 | accented spelling 279 vs 22 |
| `debre` | `debré` | 22 | accented spelling 546 vs 22 |
| `invalidite` | `invalidité` | 22 | accented spelling 3,495 vs 22 |
| `ataturk` | `atatürk` | 22 | accented spelling 136 vs 22 |
| `prevert` | `prévert` | 22 | accented spelling 810 vs 22 |
| `aumone` | `aumône` | 22 | accented spelling 692 vs 22 |
| `considerable` | `considérable` | 22 | accented spelling 9,441 vs 22 |
| `sorbetiere` | `sorbetière` | 22 | accented spelling 653 vs 22 |
| `miserable` | `misérable` | 22 | accented spelling 1,664 vs 22 |
| `communautes` | `communauté` | 22 | accented spelling 8,208 vs 22 |
| `damocles` | `damoclès` | 22 | accented spelling 272 vs 22 |
| `echeance` | `échéance` | 22 | accented spelling 8,105 vs 22 |
| `gatinais` | `gâtinais` | 22 | accented spelling 145 vs 22 |
| `recital` | `récital` | 22 | accented spelling 990 vs 22 |
| `resolutions` | `résolution` | 22 | accented spelling 2,545 vs 22 |
| `mutualite` | `mutualité` | 22 | accented spelling 2,065 vs 22 |
| `inactivite` | `inactivité` | 22 | accented spelling 1,150 vs 22 |
| `diakite` | `diakité` | 22 | accented spelling 184 vs 22 |
| `envoyes` | `envoyer` | 22 | accented spelling 3,982 vs 22 |
| `medicales` | `médical` | 22 | accented spelling 4,048 vs 22 |
| `comites` | `comité` | 22 | accented spelling 3,208 vs 22 |
| `fatiguee` | `fatigué` | 22 | accented spelling 1,475 vs 22 |
| `agrees` | `agréer` | 22 | accented spelling 2,025 vs 22 |
| `privilegions` | `privilégier` | 22 | accented spelling 344 vs 22 |
| `hebron` | `hébron` | 21 | accented spelling 592 vs 21 |
| `notoriete` | `notoriété` | 21 | accented spelling 7,373 vs 21 |
| `neufchateau` | `neufchâteau` | 21 | accented spelling 202 vs 21 |
| `emollient` | `émollient` | 21 | accented spelling 271 vs 21 |
| `commemoration` | `commémoration` | 21 | accented spelling 2,970 vs 21 |
| `frequemment` | `fréquemment` | 21 | accented spelling 10,932 vs 21 |
| `cereales` | `céréale` | 21 | accented spelling 4,540 vs 21 |
| `desinstaller` | `désinstaller` | 21 | accented spelling 2,123 vs 21 |
| `medine` | `médine` | 21 | accented spelling 724 vs 21 |
| `aures` | `aurès` | 21 | accented spelling 140 vs 21 |
| `noves` | `novès` | 21 | accented spelling 120 vs 21 |
| `ecartement` | `écartement` | 21 | accented spelling 678 vs 21 |
| `frequenter` | `fréquenter` | 21 | accented spelling 5,718 vs 21 |
| `arretons` | `arrêter` | 21 | accented spelling 536 vs 21 |
| `aerosol` | `aérosol` | 21 | accented spelling 1,278 vs 21 |
| `misericorde` | `miséricorde` | 21 | accented spelling 3,018 vs 21 |
| `celibat` | `célibat` | 21 | accented spelling 868 vs 21 |
| `externalise` | `externalisé` | 21 | accented spelling 247 vs 21 |
| `debarquer` | `débarquer` | 21 | accented spelling 7,064 vs 21 |
| `polynome` | `polynôme` | 21 | accented spelling 309 vs 21 |
| `bouchee` | `bouchée` | 21 | accented spelling 2,667 vs 21 |
| `brievement` | `brièvement` | 21 | accented spelling 3,950 vs 21 |
| `ceret` | `céret` | 21 | accented spelling 180 vs 21 |
| `fenerbahce` | `fenerbahçe` | 21 | accented spelling 186 vs 21 |
| `glissiere` | `glissière` | 21 | accented spelling 2,530 vs 21 |
| `maquille` | `maquiller` | 21 | accented spelling 150 vs 21 |
| `creant` | `créer` | 21 | accented spelling 4,971 vs 21 |
| `repondeur` | `répondeur` | 21 | accented spelling 1,221 vs 21 |
| `repondra` | `répondre` | 21 | accented spelling 1,740 vs 21 |
| `magnetiseur` | `magnétiseur` | 21 | accented spelling 461 vs 21 |
| `defenseurs` | `défenseur` | 21 | accented spelling 2,124 vs 21 |
| `biosphere` | `biosphère` | 21 | accented spelling 956 vs 21 |
| `brulait` | `brûler` | 21 | accented spelling 174 vs 21 |
| `classees` | `classer` | 21 | accented spelling 2,390 vs 21 |
| `draine` | `drainer` | 21 | accented spelling 267 vs 21 |
| `debrancher` | `débrancher` | 21 | accented spelling 1,696 vs 21 |
| `frederique` | `frédérique` | 21 | accented spelling 1,972 vs 21 |
| `appetissant` | `appétissant` | 21 | accented spelling 1,313 vs 21 |
| `macher` | `mâcher` | 21 | accented spelling 2,535 vs 21 |
| `etirer` | `étirer` | 21 | accented spelling 2,737 vs 21 |
| `carres` | `carré` | 21 | accented spelling 5,255 vs 21 |
| `specifiquement` | `spécifiquement` | 21 | accented spelling 7,733 vs 21 |
| `meric` | `méric` | 21 | accented spelling 278 vs 21 |
| `retablir` | `rétablir` | 21 | accented spelling 7,548 vs 21 |
| `decopatch` | `décopatch` | 21 | accented spelling 200 vs 21 |
| `home-cinema` | `home-cinéma` | 21 | accented spelling 566 vs 21 |
| `predateur` | `prédateur` | 21 | accented spelling 2,526 vs 21 |
| `chatenay-malabry` | `châtenay-malabry` | 21 | accented spelling 112 vs 21 |
| `vice-president` | `vice-président` | 21 | accented spelling 10,179 vs 21 |
| `clie` | `clié` | 21 | accented spelling 129 vs 21 |
| `chenove` | `chenôve` | 21 | accented spelling 280 vs 21 |
| `gruyere` | `gruyère` | 21 | accented spelling 1,857 vs 21 |
| `frene` | `frêne` | 21 | accented spelling 953 vs 21 |
| `avant-gout` | `avant-goût` | 21 | accented spelling 994 vs 21 |
| `equatorial` | `équatorial` | 21 | accented spelling 364 vs 21 |
| `securitaire` | `sécuritaire` | 21 | accented spelling 6,796 vs 21 |
| `liegeois` | `liégeois` | 21 | accented spelling 921 vs 21 |
| `djembe` | `djembé` | 21 | accented spelling 175 vs 21 |
| `prevois` | `prévoir` | 21 | accented spelling 494 vs 21 |
| `theologien` | `théologien` | 21 | accented spelling 1,040 vs 21 |
| `assistees` | `assister` | 21 | accented spelling 164 vs 21 |
| `balde` | `baldé` | 21 | accented spelling 326 vs 21 |
| `phenomenal` | `phénoménal` | 21 | accented spelling 1,236 vs 21 |
| `maiche` | `maîche` | 21 | accented spelling 226 vs 21 |
| `sterilet` | `stérilet` | 21 | accented spelling 499 vs 21 |
| `editrice` | `éditrice` | 21 | accented spelling 1,053 vs 21 |
| `epire` | `épire` | 21 | accented spelling 122 vs 21 |
| `annulee` | `annuler` | 21 | accented spelling 1,691 vs 21 |
| `reflexes` | `réflexe` | 21 | accented spelling 1,470 vs 21 |
| `reacteur` | `réacteur` | 21 | accented spelling 3,472 vs 21 |
| `cooperatives` | `coopérative` | 21 | accented spelling 1,639 vs 21 |
| `reviseur` | `réviseur` | 21 | accented spelling 1,164 vs 21 |
| `attachee` | `attaché` | 21 | accented spelling 1,742 vs 21 |
| `desinscription` | `désinscription` | 21 | accented spelling 682 vs 21 |
| `legislatifs` | `législatif` | 21 | accented spelling 573 vs 21 |
| `defendeur` | `défendeur` | 21 | accented spelling 1,270 vs 21 |
| `degressifs` | `dégressif` | 21 | accented spelling 287 vs 21 |
| `decouvertes` | `découvrir` | 20 | accented spelling 7,033 vs 20 |
| `etendoir` | `étendoir` | 20 | accented spelling 120 vs 20 |
| `guell` | `güell` | 20 | accented spelling 144 vs 20 |
| `liberale` | `libéral` | 20 | accented spelling 1,993 vs 20 |
| `renegociation` | `renégociation` | 20 | accented spelling 649 vs 20 |
| `remond` | `rémond` | 20 | accented spelling 130 vs 20 |
| `veran` | `véran` | 20 | accented spelling 462 vs 20 |
| `epingler` | `épingler` | 20 | accented spelling 2,656 vs 20 |
| `facons` | `façon` | 20 | accented spelling 6,933 vs 20 |
| `beta-test` | `bêta-test` | 20 | accented spelling 162 vs 20 |
| `egayer` | `égayer` | 20 | accented spelling 1,645 vs 20 |
| `assurement` | `assurément` | 20 | accented spelling 4,374 vs 20 |
| `sensibilite` | `sensibilité` | 20 | accented spelling 11,754 vs 20 |
| `decisionnel` | `décisionnel` | 20 | accented spelling 1,558 vs 20 |
| `negociable` | `négociable` | 20 | accented spelling 954 vs 20 |
| `rotisserie` | `rôtisserie` | 20 | accented spelling 217 vs 20 |
| `restee` | `rester` | 20 | accented spelling 3,196 vs 20 |
| `etincelles` | `étincelle` | 20 | accented spelling 648 vs 20 |
| `differences` | `différence` | 20 | accented spelling 7,224 vs 20 |
| `bethel` | `béthel` | 20 | accented spelling 140 vs 20 |
| `ghardaia` | `ghardaïa` | 20 | accented spelling 142 vs 20 |
| `trophees` | `trophée` | 20 | accented spelling 1,895 vs 20 |
| `negligeable` | `négligeable` | 20 | accented spelling 5,063 vs 20 |
| `exigee` | `exiger` | 20 | accented spelling 1,318 vs 20 |
| `croisee` | `croisée` | 20 | accented spelling 4,050 vs 20 |
| `epaissir` | `épaissir` | 20 | accented spelling 1,569 vs 20 |
| `tombee` | `tomber` | 20 | accented spelling 5,032 vs 20 |
| `determinant` | `déterminant` | 20 | accented spelling 5,886 vs 20 |
| `platrier` | `plâtrier` | 20 | accented spelling 199 vs 20 |
| `epouser` | `épouser` | 20 | accented spelling 5,385 vs 20 |
| `bronte` | `brontë` | 20 | accented spelling 134 vs 20 |
| `valerian` | `valérian` | 20 | accented spelling 199 vs 20 |
| `erables` | `érable` | 20 | accented spelling 184 vs 20 |
| `ecrivons` | `écrire` | 20 | accented spelling 366 vs 20 |
| `handicapes` | `handicapé` | 20 | accented spelling 3,058 vs 20 |
| `retribution` | `rétribution` | 20 | accented spelling 706 vs 20 |
| `collateral` | `collatéral` | 20 | accented spelling 868 vs 20 |
| `departements` | `département` | 20 | accented spelling 6,775 vs 20 |
| `machouiller` | `mâchouiller` | 20 | accented spelling 134 vs 20 |
| `cotelette` | `côtelette` | 20 | accented spelling 263 vs 20 |
| `evidente` | `évident` | 20 | accented spelling 2,403 vs 20 |
| `eradiquer` | `éradiquer` | 20 | accented spelling 2,386 vs 20 |
| `vitalite` | `vitalité` | 20 | accented spelling 4,959 vs 20 |
| `coincide` | `coïncider` | 20 | accented spelling 672 vs 20 |
| `reveillez` | `réveiller` | 20 | accented spelling 453 vs 20 |
| `defensif` | `défensif` | 20 | accented spelling 2,757 vs 20 |
| `soignee` | `soigner` | 20 | accented spelling 1,870 vs 20 |
| `piedestal` | `piédestal` | 20 | accented spelling 548 vs 20 |
| `videaste` | `vidéaste` | 20 | accented spelling 872 vs 20 |
| `gele` | `geler` | 20 | accented spelling 992 vs 20 |
| `saint-lo` | `saint-lô` | 20 | accented spelling 352 vs 20 |
| `deployer` | `déployer` | 20 | accented spelling 11,616 vs 20 |
| `departementaux` | `départemental` | 20 | accented spelling 1,292 vs 20 |
| `complexite` | `complexité` | 20 | accented spelling 8,650 vs 20 |
| `polyurethan` | `polyuréthan` | 20 | accented spelling 300 vs 20 |
| `demarreur` | `démarreur` | 20 | accented spelling 748 vs 20 |
| `elargi` | `élargir` | 20 | accented spelling 1,085 vs 20 |
| `gynecologue` | `gynécologue` | 20 | accented spelling 1,693 vs 20 |
| `deodorant` | `déodorant` | 20 | accented spelling 1,190 vs 20 |
| `montgolfiere` | `montgolfière` | 20 | accented spelling 1,085 vs 20 |
| `azerbaidjan` | `azerbaïdjan` | 20 | accented spelling 1,444 vs 20 |
| `eclairs` | `éclair` | 20 | accented spelling 876 vs 20 |
| `catechisme` | `catéchisme` | 20 | accented spelling 802 vs 20 |
| `deconnecter` | `déconnecter` | 20 | accented spelling 2,350 vs 20 |
| `sebum` | `sébum` | 20 | accented spelling 1,590 vs 20 |
| `seances` | `séance` | 20 | accented spelling 11,190 vs 20 |
| `presentations` | `présentation` | 20 | accented spelling 3,284 vs 20 |
| `vulnerables` | `vulnérable` | 20 | accented spelling 2,367 vs 20 |
| `chataigneraie` | `châtaigneraie` | 20 | accented spelling 244 vs 20 |
| `borneo` | `bornéo` | 20 | accented spelling 344 vs 20 |
| `agreablement` | `agréablement` | 20 | accented spelling 3,816 vs 20 |
| `velos` | `vélo` | 20 | accented spelling 4,599 vs 20 |
| `parlee` | `parler` | 20 | accented spelling 595 vs 20 |
| `dignite` | `dignité` | 20 | accented spelling 7,472 vs 20 |
| `cadiere` | `cadière` | 20 | accented spelling 118 vs 20 |
| `sechoir` | `séchoir` | 20 | accented spelling 1,023 vs 20 |
| `particularite` | `particularité` | 20 | accented spelling 10,531 vs 20 |
| `saone-et-loire` | `saône-et-loire` | 20 | accented spelling 954 vs 20 |
| `alizee` | `alizée` | 20 | accented spelling 344 vs 20 |
| `baclofene` | `baclofène` | 20 | accented spelling 202 vs 20 |
| `mortalite` | `mortalité` | 20 | accented spelling 4,692 vs 20 |
| `nullite` | `nullité` | 20 | accented spelling 2,523 vs 20 |
| `hebergements` | `hébergement` | 20 | accented spelling 2,906 vs 20 |
| `geoscience` | `géoscience` | 19 | accented spelling 112 vs 19 |
| `proposee` | `proposer` | 19 | accented spelling 8,303 vs 19 |
| `connectivite` | `connectivité` | 19 | accented spelling 3,363 vs 19 |
| `ensoleille` | `ensoleillé` | 19 | accented spelling 3,210 vs 19 |
| `associees` | `associer` | 19 | accented spelling 4,100 vs 19 |
| `mediateur` | `médiateur` | 19 | accented spelling 4,878 vs 19 |
| `eprouvez` | `éprouver` | 19 | accented spelling 319 vs 19 |
| `expedier` | `expédier` | 19 | accented spelling 8,466 vs 19 |
| `etau` | `étau` | 19 | accented spelling 884 vs 19 |
| `cerbere` | `cerbère` | 19 | accented spelling 298 vs 19 |
| `achevement` | `achèvement` | 19 | accented spelling 2,835 vs 19 |
| `assemblees` | `assemblée` | 19 | accented spelling 1,948 vs 19 |
| `francafrique` | `françafrique` | 19 | accented spelling 434 vs 19 |
| `cheminees` | `cheminée` | 19 | accented spelling 1,098 vs 19 |
| `emotionnelle` | `émotionnel` | 19 | accented spelling 1,696 vs 19 |
| `degoter` | `dégoter` | 19 | accented spelling 591 vs 19 |
| `societale` | `sociétal` | 19 | accented spelling 851 vs 19 |
| `nefaste` | `néfaste` | 19 | accented spelling 3,321 vs 19 |
| `wurth` | `würth` | 19 | accented spelling 146 vs 19 |
| `emerge` | `émerger` | 19 | accented spelling 1,186 vs 19 |
| `mecaniques` | `mécanique` | 19 | accented spelling 4,109 vs 19 |
| `decentralisation` | `décentralisation` | 19 | accented spelling 2,667 vs 19 |
| `chretiens` | `chrétien` | 19 | accented spelling 5,946 vs 19 |
| `dorenavant` | `dorénavant` | 19 | accented spelling 5,298 vs 19 |
| `parlees` | `parler` | 19 | accented spelling 325 vs 19 |
| `experimentee` | `expérimenter` | 19 | accented spelling 1,072 vs 19 |
| `unilateral` | `unilatéral` | 19 | accented spelling 1,361 vs 19 |
| `ecoule` | `écouler` | 19 | accented spelling 774 vs 19 |
| `elect` | `élect` | 19 | accented spelling 104 vs 19 |
| `reclament` | `réclamer` | 19 | accented spelling 1,427 vs 19 |
| `andresy` | `andrésy` | 19 | accented spelling 132 vs 19 |
| `commodites` | `commodité` | 19 | accented spelling 2,377 vs 19 |
| `methotrexate` | `méthotrexate` | 19 | accented spelling 214 vs 19 |
| `revez` | `rêver` | 19 | accented spelling 1,649 vs 19 |
| `preparent` | `préparer` | 19 | accented spelling 1,322 vs 19 |
| `epinette` | `épinette` | 19 | accented spelling 192 vs 19 |
| `operateurs` | `opérateur` | 19 | accented spelling 8,319 vs 19 |
| `eloignement` | `éloignement` | 19 | accented spelling 1,946 vs 19 |
| `edifier` | `édifier` | 19 | accented spelling 2,038 vs 19 |
| `jego` | `jégo` | 19 | accented spelling 136 vs 19 |
| `obligee` | `obligé` | 19 | accented spelling 1,619 vs 19 |
| `reverie` | `rêverie` | 19 | accented spelling 1,154 vs 19 |
| `rejouis` | `réjouir` | 19 | accented spelling 395 vs 19 |
| `differemment` | `différemment` | 19 | accented spelling 5,550 vs 19 |
| `recents` | `récent` | 19 | accented spelling 5,115 vs 19 |
| `berenice` | `bérénice` | 19 | accented spelling 420 vs 19 |
| `reagit` | `réagir` | 19 | accented spelling 1,873 vs 19 |
| `redecouvrir` | `redécouvrir` | 19 | accented spelling 4,019 vs 19 |
| `mesange` | `mésange` | 19 | accented spelling 566 vs 19 |
| `microcontroleur` | `microcontrôleur` | 19 | accented spelling 299 vs 19 |
| `detient` | `détenir` | 19 | accented spelling 3,042 vs 19 |
| `cacahuete` | `cacahuète` | 19 | accented spelling 1,670 vs 19 |
| `reductions` | `réduction` | 19 | accented spelling 5,325 vs 19 |
| `homeopathie` | `homéopathie` | 19 | accented spelling 2,244 vs 19 |
| `chauffee` | `chauffer` | 19 | accented spelling 2,145 vs 19 |
| `balneaire` | `balnéaire` | 19 | accented spelling 3,665 vs 19 |
| `benodet` | `bénodet` | 19 | accented spelling 208 vs 19 |
| `fetichisme` | `fétichisme` | 19 | accented spelling 338 vs 19 |
| `senateur` | `sénateur` | 19 | accented spelling 6,819 vs 19 |
| `emois` | `émoi` | 19 | accented spelling 167 vs 19 |
| `zeros` | `zéro` | 19 | accented spelling 200 vs 19 |
| `metalliques` | `métallique` | 19 | accented spelling 3,352 vs 19 |
| `lile` | `lîle` | 19 | accented spelling 96 vs 19 |
| `promene` | `promener` | 19 | accented spelling 365 vs 19 |
| `encherir` | `enchérir` | 19 | accented spelling 528 vs 19 |
| `kais` | `kaïs` | 19 | accented spelling 120 vs 19 |
| `inference` | `inférence` | 19 | accented spelling 262 vs 19 |
| `curacao` | `curaçao` | 19 | accented spelling 328 vs 19 |
| `equipementiers` | `équipementier` | 19 | accented spelling 362 vs 19 |
| `devorer` | `dévorer` | 19 | accented spelling 3,912 vs 19 |
| `elagueuse` | `élagueuse` | 19 | accented spelling 96 vs 19 |
| `refractaire` | `réfractaire` | 19 | accented spelling 1,302 vs 19 |
| `saied` | `saïed` | 19 | accented spelling 144 vs 19 |
| `resulte` | `résulter` | 18 | accented spelling 3,854 vs 18 |
| `acheterai` | `acheter` | 18 | accented spelling 536 vs 18 |
| `decharger` | `décharger` | 18 | accented spelling 5,324 vs 18 |
| `litiere` | `litière` | 18 | accented spelling 1,958 vs 18 |
| `brutalite` | `brutalité` | 18 | accented spelling 1,340 vs 18 |
| `authenticite` | `authenticité` | 18 | accented spelling 7,460 vs 18 |
| `revolutions` | `révolution` | 18 | accented spelling 1,106 vs 18 |
| `tremie` | `trémie` | 18 | accented spelling 710 vs 18 |
| `saint-benoit` | `saint-benoît` | 18 | accented spelling 306 vs 18 |
| `temoins` | `témoin` | 18 | accented spelling 6,152 vs 18 |
| `comprehensif` | `compréhensif` | 18 | accented spelling 837 vs 18 |
| `cauderan` | `caudéran` | 18 | accented spelling 94 vs 18 |
| `superett` | `supérett` | 18 | accented spelling 141 vs 18 |
| `rhinoceros` | `rhinocéros` | 18 | accented spelling 752 vs 18 |
| `realisable` | `réalisable` | 18 | accented spelling 2,876 vs 18 |
| `enumeration` | `énumération` | 18 | accented spelling 613 vs 18 |
| `charite` | `charité` | 18 | accented spelling 3,782 vs 18 |
| `depassent` | `dépasser` | 18 | accented spelling 1,868 vs 18 |
| `melanchon` | `mélanchon` | 18 | accented spelling 169 vs 18 |
| `begonia` | `bégonia` | 18 | accented spelling 130 vs 18 |
| `legionnaire` | `légionnaire` | 18 | accented spelling 599 vs 18 |
| `societal` | `sociétal` | 18 | accented spelling 2,828 vs 18 |
| `atre` | `âtre` | 18 | accented spelling 336 vs 18 |
| `reactions` | `réaction` | 18 | accented spelling 7,497 vs 18 |
| `genevrier` | `genévrier` | 18 | accented spelling 369 vs 18 |
| `aerobic` | `aérobic` | 18 | accented spelling 336 vs 18 |
| `nerac` | `nérac` | 18 | accented spelling 174 vs 18 |
| `liberee` | `libérer` | 18 | accented spelling 1,241 vs 18 |
| `adrenalin` | `adrénalin` | 18 | accented spelling 91 vs 18 |
| `peninsule` | `péninsule` | 18 | accented spelling 3,808 vs 18 |
| `creatives` | `créatif` | 18 | accented spelling 1,901 vs 18 |
| `antidepresseur` | `antidépresseur` | 18 | accented spelling 1,056 vs 18 |
| `maiwenn` | `maïwenn` | 18 | accented spelling 112 vs 18 |
| `emue` | `ému` | 18 | accented spelling 754 vs 18 |
| `developpent` | `développer` | 18 | accented spelling 1,463 vs 18 |
| `detachee` | `détacher` | 18 | accented spelling 552 vs 18 |
| `metros` | `métro` | 18 | accented spelling 289 vs 18 |
| `pedophile` | `pédophile` | 18 | accented spelling 1,132 vs 18 |
| `mederic` | `médéric` | 18 | accented spelling 290 vs 18 |
| `inherent` | `inhérent` | 18 | accented spelling 2,220 vs 18 |
| `ingenieurs` | `ingénieur` | 18 | accented spelling 6,377 vs 18 |
| `rejouit` | `réjouir` | 18 | accented spelling 525 vs 18 |
| `creancier` | `créancier` | 18 | accented spelling 3,629 vs 18 |
| `plenum` | `plénum` | 18 | accented spelling 143 vs 18 |
| `regeneration` | `régénération` | 18 | accented spelling 2,555 vs 18 |
| `expediteur` | `expéditeur` | 18 | accented spelling 1,841 vs 18 |
| `osteopathe` | `ostéopathe` | 18 | accented spelling 1,995 vs 18 |
| `bedouin` | `bédouin` | 18 | accented spelling 330 vs 18 |
| `allegre` | `allègre` | 18 | accented spelling 427 vs 18 |
| `peutetre` | `peutêtre` | 18 | accented spelling 114 vs 18 |
| `froler` | `frôler` | 18 | accented spelling 1,458 vs 18 |
| `implementer` | `implémenter` | 18 | accented spelling 1,071 vs 18 |
| `crepuscule` | `crépuscule` | 18 | accented spelling 2,186 vs 18 |
| `arbalete` | `arbalète` | 18 | accented spelling 509 vs 18 |
| `compliquee` | `compliqué` | 18 | accented spelling 2,326 vs 18 |
| `evaporateur` | `évaporateur` | 18 | accented spelling 214 vs 18 |
| `tater` | `tâter` | 18 | accented spelling 512 vs 18 |
| `guerard` | `guérard` | 18 | accented spelling 130 vs 18 |
| `periple` | `périple` | 18 | accented spelling 4,354 vs 18 |
| `schemas` | `schéma` | 18 | accented spelling 2,388 vs 18 |
| `epeautre` | `épeautre` | 18 | accented spelling 824 vs 18 |
| `calecon` | `caleçon` | 18 | accented spelling 891 vs 18 |
| `hermetique` | `hermétique` | 18 | accented spelling 2,464 vs 18 |
| `beneficiant` | `bénéficier` | 18 | accented spelling 3,305 vs 18 |
| `beraud` | `béraud` | 18 | accented spelling 102 vs 18 |
| `legions` | `légion` | 18 | accented spelling 439 vs 18 |
| `exagerer` | `exagérer` | 18 | accented spelling 1,652 vs 18 |
| `maimonide` | `maïmonide` | 18 | accented spelling 92 vs 18 |
| `halterophilie` | `haltérophilie` | 18 | accented spelling 482 vs 18 |
| `monetaires` | `monétaire` | 18 | accented spelling 1,092 vs 18 |
| `decollement` | `décollement` | 18 | accented spelling 601 vs 18 |
| `malediction` | `malédiction` | 18 | accented spelling 2,391 vs 18 |
| `desinscrire` | `désinscrire` | 18 | accented spelling 1,062 vs 18 |
| `demoussage` | `démoussage` | 18 | accented spelling 582 vs 18 |
| `perimetre` | `périmètre` | 18 | accented spelling 7,192 vs 18 |
| `modifiee` | `modifier` | 18 | accented spelling 3,791 vs 18 |
| `specifier` | `spécifier` | 18 | accented spelling 5,739 vs 18 |
| `revisions` | `révision` | 18 | accented spelling 1,387 vs 18 |
| `amienois` | `amiénois` | 18 | accented spelling 223 vs 18 |
| `medicinal` | `médicinal` | 18 | accented spelling 1,981 vs 18 |
| `biomecanique` | `biomécanique` | 18 | accented spelling 515 vs 18 |
| `reciter` | `réciter` | 18 | accented spelling 1,619 vs 18 |
| `guidee` | `guider` | 18 | accented spelling 2,572 vs 18 |
| `federateur` | `fédérateur` | 18 | accented spelling 844 vs 18 |
| `vaureal` | `vauréal` | 18 | accented spelling 90 vs 18 |
| `beranger` | `béranger` | 18 | accented spelling 210 vs 18 |
| `hesitent` | `hésiter` | 18 | accented spelling 1,493 vs 18 |
| `reutilisation` | `réutilisation` | 18 | accented spelling 2,310 vs 18 |
| `penibilite` | `pénibilité` | 18 | accented spelling 1,246 vs 18 |
| `erectile` | `érectile` | 17 | accented spelling 1,016 vs 17 |
| `quere` | `quéré` | 17 | accented spelling 158 vs 17 |
| `touadera` | `touadéra` | 17 | accented spelling 92 vs 17 |
| `epervier` | `épervier` | 17 | accented spelling 307 vs 17 |
| `guerini` | `guérini` | 17 | accented spelling 180 vs 17 |
| `coupees` | `couper` | 17 | accented spelling 2,252 vs 17 |
| `confrere` | `confrère` | 17 | accented spelling 3,726 vs 17 |
| `conquerir` | `conquérir` | 17 | accented spelling 6,925 vs 17 |
| `tetracycline` | `tétracycline` | 17 | accented spelling 104 vs 17 |
| `ecoliers` | `écolier` | 17 | accented spelling 981 vs 17 |
| `fixee` | `fixer` | 17 | accented spelling 4,296 vs 17 |
| `emissaire` | `émissaire` | 17 | accented spelling 805 vs 17 |
| `orchidee` | `orchidée` | 17 | accented spelling 1,986 vs 17 |
| `specifie` | `spécifier` | 17 | accented spelling 1,516 vs 17 |
| `genital` | `génital` | 17 | accented spelling 1,317 vs 17 |
| `allegue` | `alléguer` | 17 | accented spelling 192 vs 17 |
| `laurene` | `laurène` | 17 | accented spelling 136 vs 17 |
| `planetaire` | `planétaire` | 17 | accented spelling 3,964 vs 17 |
| `persuadee` | `persuader` | 17 | accented spelling 680 vs 17 |
| `communement` | `communément` | 17 | accented spelling 3,725 vs 17 |
| `ethiopienne` | `éthiopien` | 17 | accented spelling 190 vs 17 |
| `rechauffe` | `réchauffer` | 17 | accented spelling 1,028 vs 17 |
| `ulterieurement` | `ultérieurement` | 17 | accented spelling 4,454 vs 17 |
| `detache` | `détacher` | 17 | accented spelling 826 vs 17 |
| `noye` | `noyer` | 17 | accented spelling 491 vs 17 |
| `aou` | `aoû` | 17 | accented spelling 330 vs 17 |
| `reperage` | `repérage` | 17 | accented spelling 2,284 vs 17 |
| `cavite` | `cavité` | 17 | accented spelling 2,662 vs 17 |
| `dixieme` | `dixième` | 17 | accented spelling 6,886 vs 17 |
| `eclaircit` | `éclaircir` | 17 | accented spelling 103 vs 17 |
| `devolution` | `dévolution` | 17 | accented spelling 294 vs 17 |
| `ebullition` | `ébullition` | 17 | accented spelling 7,104 vs 17 |
| `indesirable` | `indésirable` | 17 | accented spelling 5,836 vs 17 |
| `pean` | `péan` | 17 | accented spelling 213 vs 17 |
| `bechamel` | `béchamel` | 17 | accented spelling 1,109 vs 17 |
| `roge` | `rogé` | 17 | accented spelling 173 vs 17 |
| `cavailles` | `cavaillès` | 17 | accented spelling 164 vs 17 |
| `erosion` | `érosion` | 17 | accented spelling 2,443 vs 17 |
| `goutant` | `goûter` | 17 | accented spelling 116 vs 17 |
| `souler` | `soûler` | 17 | accented spelling 105 vs 17 |
| `demenage` | `déménager` | 17 | accented spelling 1,917 vs 17 |
| `traitee` | `traiter` | 17 | accented spelling 2,870 vs 17 |
| `scenariste` | `scénariste` | 17 | accented spelling 4,466 vs 17 |
| `epouvantable` | `épouvantable` | 17 | accented spelling 1,154 vs 17 |
| `bugge` | `buggé` | 17 | accented spelling 180 vs 17 |
| `nocibe` | `nocibé` | 17 | accented spelling 374 vs 17 |
| `desireuse` | `désireux` | 17 | accented spelling 411 vs 17 |
| `cleon` | `cléon` | 17 | accented spelling 149 vs 17 |
| `obelix` | `obélix` | 17 | accented spelling 408 vs 17 |
| `taiwanaise` | `taïwanais` | 17 | accented spelling 131 vs 17 |
| `antisemitisme` | `antisémitisme` | 17 | accented spelling 3,251 vs 17 |
| `memorable` | `mémorable` | 17 | accented spelling 3,417 vs 17 |
| `missionne` | `missionner` | 17 | accented spelling 153 vs 17 |
| `crecy` | `crécy` | 17 | accented spelling 214 vs 17 |
| `proner` | `prôner` | 17 | accented spelling 2,836 vs 17 |
| `bienetre` | `bienêtre` | 17 | accented spelling 146 vs 17 |
| `karite` | `karité` | 17 | accented spelling 2,488 vs 17 |
| `gerone` | `gérone` | 17 | accented spelling 398 vs 17 |
| `rejouir` | `réjouir` | 17 | accented spelling 3,566 vs 17 |
| `joues` | `jouer` | 17 | accented spelling 829 vs 17 |
| `pasteque` | `pastèque` | 17 | accented spelling 1,384 vs 17 |
| `eventuelles` | `éventuel` | 17 | accented spelling 4,378 vs 17 |
| `mozaic` | `mozaïc` | 17 | accented spelling 88 vs 17 |
| `equivalente` | `équivalent` | 17 | accented spelling 1,764 vs 17 |
| `archimede` | `archimède` | 17 | accented spelling 352 vs 17 |
| `interessait` | `intéresser` | 17 | accented spelling 487 vs 17 |
| `ecrivant` | `écrire` | 17 | accented spelling 1,476 vs 17 |
| `vulnerable` | `vulnérable` | 17 | accented spelling 4,561 vs 17 |
| `etudient` | `étudier` | 17 | accented spelling 693 vs 17 |
| `corticoide` | `corticoïde` | 17 | accented spelling 386 vs 17 |
| `specialistes` | `spécialiste` | 17 | accented spelling 10,593 vs 17 |
| `jaunatre` | `jaunâtre` | 17 | accented spelling 623 vs 17 |
| `linoleum` | `linoléum` | 17 | accented spelling 138 vs 17 |
| `considerablement` | `considérablement` | 17 | accented spelling 10,600 vs 17 |
| `ecuelle` | `écuelle` | 17 | accented spelling 143 vs 17 |
| `entraineurs` | `entraîneur` | 17 | accented spelling 1,267 vs 17 |
| `tulear` | `tuléar` | 17 | accented spelling 164 vs 17 |
| `defunt` | `défunt` | 17 | accented spelling 4,870 vs 17 |
| `valles` | `vallès` | 17 | accented spelling 128 vs 17 |
| `perigny` | `périgny` | 17 | accented spelling 112 vs 17 |
| `oree` | `orée` | 17 | accented spelling 1,210 vs 17 |
| `videotron` | `vidéotron` | 17 | accented spelling 464 vs 17 |
| `petal` | `pétal` | 17 | accented spelling 89 vs 17 |
| `xvieme` | `seizième` | 17 | accented spelling 538 vs 17 |
| `serenade` | `sérénade` | 17 | accented spelling 187 vs 17 |
| `deluge` | `déluge` | 17 | accented spelling 1,677 vs 17 |
| `bebert` | `bébert` | 17 | accented spelling 174 vs 17 |
| `necessiter` | `nécessiter` | 17 | accented spelling 22,550 vs 17 |
| `delirer` | `délirer` | 17 | accented spelling 351 vs 17 |
| `inne` | `inné` | 17 | accented spelling 993 vs 17 |
| `materielle` | `matériel` | 17 | accented spelling 1,987 vs 17 |
| `indifference` | `indifférence` | 17 | accented spelling 2,881 vs 17 |
| `confere` | `conférer` | 17 | accented spelling 2,946 vs 17 |
| `persecution` | `persécution` | 17 | accented spelling 2,055 vs 17 |
| `docetaxel` | `docétaxel` | 17 | accented spelling 138 vs 17 |
| `evaluateur` | `évaluateur` | 17 | accented spelling 641 vs 17 |
| `chretienne` | `chrétien` | 17 | accented spelling 3,799 vs 17 |
| `attentionne` | `attentionné` | 17 | accented spelling 2,077 vs 17 |
| `triphase` | `triphasé` | 17 | accented spelling 609 vs 17 |
| `refugier` | `réfugier` | 17 | accented spelling 503 vs 17 |
| `gerontologie` | `gérontologie` | 17 | accented spelling 408 vs 17 |
| `calamites` | `calamité` | 17 | accented spelling 230 vs 17 |
| `biodegradable` | `biodégradable` | 17 | accented spelling 1,399 vs 17 |
| `litteraires` | `littéraire` | 17 | accented spelling 2,781 vs 17 |
| `precaire` | `précaire` | 17 | accented spelling 3,292 vs 17 |
| `pepinieriste` | `pépiniériste` | 17 | accented spelling 401 vs 17 |
| `attentionnee` | `attentionné` | 17 | accented spelling 338 vs 17 |
| `detenteur` | `détenteur` | 17 | accented spelling 5,002 vs 17 |
| `viry-chatillon` | `viry-châtillon` | 17 | accented spelling 208 vs 17 |
| `autorisee` | `autoriser` | 17 | accented spelling 3,655 vs 17 |
| `levi-strauss` | `lévi-strauss` | 17 | accented spelling 232 vs 17 |
| `pandemie` | `pandémie` | 17 | accented spelling 8,882 vs 17 |
| `huitieme` | `huitième` | 17 | accented spelling 7,993 vs 17 |
| `deme` | `dème` | 17 | accented spelling 209 vs 17 |
| `operatrice` | `opérateur` | 17 | accented spelling 172 vs 17 |
| `funebres` | `funèbre` | 17 | accented spelling 808 vs 17 |
| `voliere` | `volière` | 17 | accented spelling 588 vs 17 |
| `incompatibilite` | `incompatibilité` | 17 | accented spelling 1,215 vs 17 |
| `departs` | `départ` | 17 | accented spelling 2,776 vs 17 |
| `desirable` | `désirable` | 17 | accented spelling 767 vs 17 |
| `geothermie` | `géothermie` | 17 | accented spelling 1,166 vs 17 |
| `peniche` | `péniche` | 17 | accented spelling 1,188 vs 17 |
| `completez` | `compléter` | 17 | accented spelling 1,168 vs 17 |
| `senegalaise` | `sénégalais` | 17 | accented spelling 804 vs 17 |
| `habilete` | `habileté` | 17 | accented spelling 2,473 vs 17 |
| `algebre` | `algèbre` | 17 | accented spelling 750 vs 17 |
| `prehistoire` | `préhistoire` | 17 | accented spelling 1,955 vs 17 |
| `managerial` | `managérial` | 16 | accented spelling 1,358 vs 16 |
| `destresser` | `déstresser` | 16 | accented spelling 152 vs 16 |
| `anterieurement` | `antérieurement` | 16 | accented spelling 1,464 vs 16 |
| `deposee` | `déposer` | 16 | accented spelling 3,350 vs 16 |
| `ouzbekistan` | `ouzbékistan` | 16 | accented spelling 544 vs 16 |
| `destructuration` | `déstructuration` | 16 | accented spelling 205 vs 16 |
| `liberez` | `libérer` | 16 | accented spelling 595 vs 16 |
| `alienation` | `aliénation` | 16 | accented spelling 1,137 vs 16 |
| `readaptation` | `réadaptation` | 16 | accented spelling 2,127 vs 16 |
| `co-signe` | `co-signé` | 16 | accented spelling 139 vs 16 |
| `lenotre` | `lenôtre` | 16 | accented spelling 188 vs 16 |
| `realisent` | `réaliser` | 16 | accented spelling 1,687 vs 16 |
| `cortege` | `cortège` | 16 | accented spelling 3,366 vs 16 |
| `attenuer` | `atténuer` | 16 | accented spelling 5,274 vs 16 |
| `appreciee` | `apprécier` | 16 | accented spelling 2,678 vs 16 |
| `acceptee` | `accepter` | 16 | accented spelling 2,165 vs 16 |
| `seduit` | `séduire` | 16 | accented spelling 3,616 vs 16 |
| `penale` | `pénal` | 16 | accented spelling 3,404 vs 16 |
| `percoit` | `percevoir` | 16 | accented spelling 1,475 vs 16 |
| `telefilm` | `téléfilm` | 16 | accented spelling 1,497 vs 16 |
| `interference` | `interférence` | 16 | accented spelling 1,311 vs 16 |
| `recues` | `recevoir` | 16 | accented spelling 3,579 vs 16 |
| `la-dedans` | `là-dedans` | 16 | accented spelling 1,726 vs 16 |
| `definie` | `définir` | 16 | accented spelling 3,777 vs 16 |
| `declenchement` | `déclenchement` | 16 | accented spelling 3,652 vs 16 |
| `ciceron` | `cicéron` | 16 | accented spelling 400 vs 16 |
| `prealables` | `préalable` | 16 | accented spelling 1,288 vs 16 |
| `decibel` | `décibel` | 16 | accented spelling 418 vs 16 |
| `flanerie` | `flânerie` | 16 | accented spelling 383 vs 16 |
| `saint-remi` | `saint-rémi` | 16 | accented spelling 120 vs 16 |
| `josue` | `josué` | 16 | accented spelling 590 vs 16 |
| `reinstallation` | `réinstallation` | 16 | accented spelling 837 vs 16 |
| `echalote` | `échalote` | 16 | accented spelling 3,070 vs 16 |
| `arpege` | `arpège` | 16 | accented spelling 253 vs 16 |
| `ejecter` | `éjecter` | 16 | accented spelling 744 vs 16 |
| `pathetique` | `pathétique` | 16 | accented spelling 1,471 vs 16 |
| `electorat` | `électorat` | 16 | accented spelling 1,971 vs 16 |
| `ralent` | `râler` | 16 | accented spelling 84 vs 16 |
| `etiologie` | `étiologie` | 16 | accented spelling 283 vs 16 |
| `precipiter` | `précipiter` | 16 | accented spelling 2,132 vs 16 |
| `debarquement` | `débarquement` | 16 | accented spelling 2,637 vs 16 |
| `mediametrie` | `médiamétrie` | 16 | accented spelling 568 vs 16 |
| `eco-participation` | `éco-participation` | 16 | accented spelling 463 vs 16 |
| `antechrist` | `antéchrist` | 16 | accented spelling 411 vs 16 |
| `redacteurs` | `rédacteur` | 16 | accented spelling 1,152 vs 16 |
| `petrin` | `pétrin` | 16 | accented spelling 738 vs 16 |
| `lesions` | `lésion` | 16 | accented spelling 2,057 vs 16 |
| `reponde` | `répondre` | 16 | accented spelling 777 vs 16 |
| `mosquee` | `mosquée` | 16 | accented spelling 7,136 vs 16 |
| `degueu` | `dégueu` | 16 | accented spelling 331 vs 16 |
| `baleare` | `baléare` | 16 | accented spelling 131 vs 16 |
| `maconnais` | `mâconnais` | 16 | accented spelling 219 vs 16 |
| `rechauffeur` | `réchauffeur` | 16 | accented spelling 421 vs 16 |
| `ecrevisse` | `écrevisse` | 16 | accented spelling 470 vs 16 |
| `sous-vetement` | `sous-vêtement` | 16 | accented spelling 1,789 vs 16 |
| `destabilisation` | `déstabilisation` | 16 | accented spelling 882 vs 16 |
| `predit` | `prédire` | 16 | accented spelling 1,219 vs 16 |
| `lachant` | `lâcher` | 16 | accented spelling 138 vs 16 |
| `interministeriel` | `interministériel` | 16 | accented spelling 2,326 vs 16 |
| `depressif` | `dépressif` | 16 | accented spelling 1,542 vs 16 |
| `bozize` | `bozizé` | 16 | accented spelling 512 vs 16 |
| `selectionneur` | `sélectionneur` | 16 | accented spelling 2,722 vs 16 |
| `congelo` | `congélo` | 16 | accented spelling 184 vs 16 |
| `pretent` | `prêter` | 16 | accented spelling 956 vs 16 |
| `betail` | `bétail` | 16 | accented spelling 2,597 vs 16 |
| `chateauguay` | `châteauguay` | 16 | accented spelling 206 vs 16 |
| `hysterique` | `hystérique` | 16 | accented spelling 917 vs 16 |
| `crusoe` | `crusoé` | 16 | accented spelling 126 vs 16 |
| `chassi` | `châssi` | 16 | accented spelling 114 vs 16 |
| `contremaitre` | `contremaître` | 16 | accented spelling 297 vs 16 |
| `liberalisme` | `libéralisme` | 16 | accented spelling 2,311 vs 16 |
| `vahine` | `vahiné` | 16 | accented spelling 193 vs 16 |
| `jamaique` | `jamaïque` | 16 | accented spelling 1,061 vs 16 |
| `hotel-restaurant` | `hôtel-restaurant` | 16 | accented spelling 351 vs 16 |
| `levitation` | `lévitation` | 16 | accented spelling 439 vs 16 |
| `glenat` | `glénat` | 16 | accented spelling 650 vs 16 |
| `geoportail` | `géoportail` | 16 | accented spelling 385 vs 16 |
| `philatelique` | `philatélique` | 16 | accented spelling 297 vs 16 |
| `jenine` | `jénine` | 16 | accented spelling 172 vs 16 |
| `linterieur` | `lintérieur` | 16 | accented spelling 298 vs 16 |
| `delivrer` | `délivrer` | 16 | accented spelling 15,257 vs 16 |
| `colloidal` | `colloïdal` | 16 | accented spelling 376 vs 16 |
| `jardiniere` | `jardinière` | 16 | accented spelling 1,342 vs 16 |
| `epouvantail` | `épouvantail` | 16 | accented spelling 596 vs 16 |
| `cinematographique` | `cinématographique` | 16 | accented spelling 5,567 vs 16 |
| `mi-aout` | `mi-août` | 16 | accented spelling 532 vs 16 |
| `oedeme` | `oedème` | 16 | accented spelling 442 vs 16 |
| `iena` | `iéna` | 16 | accented spelling 260 vs 16 |
| `chataigner` | `châtaigner` | 16 | accented spelling 95 vs 16 |
| `mefier` | `méfier` | 16 | accented spelling 945 vs 16 |
| `recuperateur` | `récupérateur` | 16 | accented spelling 923 vs 16 |
| `electriquement` | `électriquement` | 16 | accented spelling 734 vs 16 |
| `fit` | `faire` | 16 | accented spelling 144 vs 16 |
| `equivaut` | `équivaloir` | 16 | accented spelling 1,311 vs 16 |
| `autorites` | `autorité` | 16 | accented spelling 19,360 vs 16 |
| `appelee` | `appeler` | 16 | accented spelling 7,968 vs 16 |
| `reparations` | `réparation` | 16 | accented spelling 3,087 vs 16 |
| `completion` | `complétion` | 16 | accented spelling 231 vs 16 |
| `delinquance` | `délinquance` | 16 | accented spelling 3,380 vs 16 |
| `detourner` | `détourner` | 16 | accented spelling 5,826 vs 16 |
| `inseparable` | `inséparable` | 16 | accented spelling 952 vs 16 |
| `lete` | `lété` | 16 | accented spelling 146 vs 16 |
| `poses` | `poser` | 16 | accented spelling 1,819 vs 16 |
| `osteo` | `ostéo` | 16 | accented spelling 229 vs 16 |
| `creatifs` | `créatif` | 16 | accented spelling 3,247 vs 16 |
| `integrative` | `intégrative` | 16 | accented spelling 342 vs 16 |
| `paneliste` | `panéliste` | 16 | accented spelling 112 vs 16 |
| `atmospherique` | `atmosphérique` | 16 | accented spelling 3,108 vs 16 |
| `clezio` | `clézio` | 16 | accented spelling 226 vs 16 |
| `sainte` | `sainté` | 16 | accented spelling 196 vs 16 |
| `lanaudiere` | `lanaudière` | 16 | accented spelling 686 vs 16 |
| `trebes` | `trèbes` | 16 | accented spelling 196 vs 16 |
| `presentationplus` | `présentationplus` | 16 | accented spelling 334 vs 16 |
| `mecenat` | `mécénat` | 16 | accented spelling 1,874 vs 16 |
| `macro-economique` | `macro-économique` | 16 | accented spelling 313 vs 16 |
| `reglette` | `réglette` | 16 | accented spelling 319 vs 16 |
| `inconvenients` | `inconvénient` | 16 | accented spelling 3,635 vs 16 |
| `penien` | `pénien` | 16 | accented spelling 116 vs 16 |
| `grand-duche` | `grand-duché` | 16 | accented spelling 784 vs 16 |
| `alienor` | `aliénor` | 16 | accented spelling 448 vs 16 |
| `pentecotiste` | `pentecôtiste` | 16 | accented spelling 109 vs 16 |
| `maprimerenov` | `maprimerénov` | 16 | accented spelling 128 vs 16 |
| `sebastopol` | `sébastopol` | 15 | accented spelling 378 vs 15 |
| `retoque` | `retoqué` | 15 | accented spelling 108 vs 15 |
| `psychotherapie` | `psychothérapie` | 15 | accented spelling 2,159 vs 15 |
| `coequipier` | `coéquipier` | 15 | accented spelling 3,302 vs 15 |
| `popularite` | `popularité` | 15 | accented spelling 6,946 vs 15 |
| `pousses` | `pousser` | 15 | accented spelling 780 vs 15 |
| `reflecteur` | `réflecteur` | 15 | accented spelling 729 vs 15 |
| `creneau` | `créneau` | 15 | accented spelling 4,246 vs 15 |
| `feminisme` | `féminisme` | 15 | accented spelling 2,039 vs 15 |
| `controlent` | `contrôler` | 15 | accented spelling 879 vs 15 |
| `antecedent` | `antécédent` | 15 | accented spelling 2,103 vs 15 |
| `nettoye` | `nettoyer` | 15 | accented spelling 1,129 vs 15 |
| `predilection` | `prédilection` | 15 | accented spelling 3,102 vs 15 |
| `vertebral` | `vertébral` | 15 | accented spelling 1,470 vs 15 |
| `georgien` | `géorgien` | 15 | accented spelling 676 vs 15 |
| `minorite` | `minorité` | 15 | accented spelling 5,884 vs 15 |
| `adherence` | `adhérence` | 15 | accented spelling 3,541 vs 15 |
| `cooperatif` | `coopératif` | 15 | accented spelling 3,308 vs 15 |
| `therapies` | `thérapie` | 15 | accented spelling 1,416 vs 15 |
| `basees` | `baser` | 15 | accented spelling 2,417 vs 15 |
| `automatises` | `automatiser` | 15 | accented spelling 873 vs 15 |
| `obscene` | `obscène` | 15 | accented spelling 535 vs 15 |
| `debardeur` | `débardeur` | 15 | accented spelling 2,023 vs 15 |
| `affuteur` | `affûteur` | 15 | accented spelling 90 vs 15 |
| `berezina` | `bérézina` | 15 | accented spelling 102 vs 15 |
| `thevenin` | `thévenin` | 15 | accented spelling 95 vs 15 |
| `oidium` | `oïdium` | 15 | accented spelling 228 vs 15 |
| `paranoiaque` | `paranoïaque` | 15 | accented spelling 665 vs 15 |
| `pacse` | `pacsé` | 15 | accented spelling 205 vs 15 |
| `deconseiller` | `déconseiller` | 15 | accented spelling 3,357 vs 15 |
| `thyroide` | `thyroïde` | 15 | accented spelling 1,182 vs 15 |
| `dragee` | `dragée` | 15 | accented spelling 1,383 vs 15 |
| `maitrisable` | `maîtrisable` | 15 | accented spelling 100 vs 15 |
| `athletique` | `athlétique` | 15 | accented spelling 1,166 vs 15 |
| `emerger` | `émerger` | 15 | accented spelling 5,881 vs 15 |
| `feraud` | `féraud` | 15 | accented spelling 126 vs 15 |
| `paquis` | `pâquis` | 15 | accented spelling 132 vs 15 |
| `speculer` | `spéculer` | 15 | accented spelling 844 vs 15 |
| `coincider` | `coïncider` | 15 | accented spelling 1,437 vs 15 |
| `bordelique` | `bordélique` | 15 | accented spelling 328 vs 15 |
| `appeles` | `appeler` | 15 | accented spelling 5,084 vs 15 |
| `transferez` | `transférer` | 15 | accented spelling 501 vs 15 |
| `berenger` | `bérenger` | 15 | accented spelling 220 vs 15 |
| `recentes` | `récent` | 15 | accented spelling 5,458 vs 15 |
| `gueant` | `guéant` | 15 | accented spelling 1,296 vs 15 |
| `cesaire` | `césaire` | 15 | accented spelling 234 vs 15 |
| `cambresis` | `cambrésis` | 15 | accented spelling 110 vs 15 |
| `concretiser` | `concrétiser` | 15 | accented spelling 4,038 vs 15 |
| `deconnexion` | `déconnexion` | 15 | accented spelling 1,372 vs 15 |
| `epuiser` | `épuiser` | 15 | accented spelling 4,114 vs 15 |
| `privilegier` | `privilégier` | 15 | accented spelling 15,172 vs 15 |
| `academies` | `académie` | 15 | accented spelling 594 vs 15 |
| `ecumer` | `écumer` | 15 | accented spelling 721 vs 15 |
| `detester` | `détester` | 15 | accented spelling 6,173 vs 15 |
| `sterile` | `stérile` | 15 | accented spelling 2,415 vs 15 |
| `prevoyez` | `prévoir` | 15 | accented spelling 2,158 vs 15 |
| `placa` | `placer` | 15 | accented spelling 296 vs 15 |
| `partagee` | `partager` | 15 | accented spelling 3,394 vs 15 |
| `varese` | `varèse` | 15 | accented spelling 76 vs 15 |
| `commencaient` | `commencer` | 15 | accented spelling 462 vs 15 |
| `tranquilite` | `tranquillité` | 15 | accented spelling 460 vs 15 |
| `mbacke` | `mbacké` | 15 | accented spelling 290 vs 15 |
| `obesite` | `obésité` | 15 | accented spelling 4,324 vs 15 |
| `epluche` | `éplucher` | 15 | accented spelling 359 vs 15 |
| `defendent` | `défendre` | 15 | accented spelling 890 vs 15 |
| `luneville` | `lunéville` | 15 | accented spelling 336 vs 15 |
| `reamenagement` | `réaménagement` | 15 | accented spelling 1,647 vs 15 |
| `economistes` | `économiste` | 15 | accented spelling 1,772 vs 15 |
| `prechauffage` | `préchauffage` | 15 | accented spelling 480 vs 15 |
| `exupery` | `exupéry` | 15 | accented spelling 422 vs 15 |
| `realisme` | `réalisme` | 15 | accented spelling 3,812 vs 15 |
| `impedance` | `impédance` | 15 | accented spelling 680 vs 15 |
| `decos` | `décos` | 15 | accented spelling 752 vs 15 |
| `numeriser` | `numériser` | 15 | accented spelling 2,042 vs 15 |
| `pedibus` | `pédibus` | 15 | accented spelling 106 vs 15 |
| `geniaux` | `génial` | 15 | accented spelling 535 vs 15 |
| `periodiques` | `périodique` | 15 | accented spelling 1,120 vs 15 |
| `periph` | `périph` | 15 | accented spelling 252 vs 15 |
| `vallees` | `vallée` | 15 | accented spelling 1,832 vs 15 |
| `energisant` | `énergisant` | 15 | accented spelling 749 vs 15 |
| `leognan` | `léognan` | 15 | accented spelling 114 vs 15 |
| `beausejour` | `beauséjour` | 15 | accented spelling 208 vs 15 |
| `aleas` | `aléas` | 15 | accented spelling 2,948 vs 15 |
| `charlety` | `charléty` | 15 | accented spelling 88 vs 15 |
| `etourneau` | `étourneau` | 15 | accented spelling 82 vs 15 |
| `energisante` | `énergisant` | 15 | accented spelling 158 vs 15 |
| `debrider` | `débrider` | 15 | accented spelling 269 vs 15 |
| `veganisme` | `véganisme` | 15 | accented spelling 248 vs 15 |
| `americains` | `américain` | 15 | accented spelling 13,831 vs 15 |
| `commercants` | `commerçant` | 15 | accented spelling 4,888 vs 15 |
| `residents` | `résident` | 15 | accented spelling 4,625 vs 15 |
| `bollore` | `bolloré` | 15 | accented spelling 854 vs 15 |
| `speculo` | `spéculo` | 15 | accented spelling 114 vs 15 |
| `salaun` | `salaün` | 15 | accented spelling 202 vs 15 |
| `kante` | `kanté` | 15 | accented spelling 202 vs 15 |
| `generalisation` | `généralisation` | 15 | accented spelling 2,541 vs 15 |
| `diabetique` | `diabétique` | 15 | accented spelling 2,247 vs 15 |
| `gemenos` | `gémenos` | 15 | accented spelling 140 vs 15 |
| `metallerie` | `métallerie` | 15 | accented spelling 399 vs 15 |
| `recurrent` | `récurrent` | 15 | accented spelling 4,318 vs 15 |
| `boursiere` | `boursier` | 15 | accented spelling 872 vs 15 |
| `probabilite` | `probabilité` | 15 | accented spelling 5,139 vs 15 |
| `intensement` | `intensément` | 15 | accented spelling 2,028 vs 15 |
| `evider` | `évider` | 15 | accented spelling 433 vs 15 |
| `pietre` | `piètre` | 15 | accented spelling 1,189 vs 15 |
| `demouler` | `démouler` | 15 | accented spelling 3,015 vs 15 |
| `evasions` | `évasion` | 15 | accented spelling 144 vs 15 |
| `tremolo` | `trémolo` | 15 | accented spelling 91 vs 15 |
| `dehoussable` | `déhoussable` | 15 | accented spelling 470 vs 15 |
| `refletent` | `refléter` | 15 | accented spelling 1,493 vs 15 |
| `dechirure` | `déchirure` | 15 | accented spelling 1,649 vs 15 |
| `prevenez` | `prévenir` | 15 | accented spelling 456 vs 15 |
| `kobane` | `kobané` | 15 | accented spelling 122 vs 15 |
| `automatisee` | `automatiser` | 15 | accented spelling 869 vs 15 |
| `eleveuse` | `éleveur` | 15 | accented spelling 132 vs 15 |
| `careme` | `carême` | 15 | accented spelling 1,646 vs 15 |
| `desinsectisation` | `désinsectisation` | 15 | accented spelling 1,027 vs 15 |
| `sure` | `sûr` | 15 | accented spelling 7,167 vs 15 |
| `rasee` | `raser` | 15 | accented spelling 477 vs 15 |
| `trelissac` | `trélissac` | 15 | accented spelling 82 vs 15 |
| `habituee` | `habitué` | 15 | accented spelling 876 vs 15 |
| `bedarieux` | `bédarieux` | 15 | accented spelling 176 vs 15 |
| `hierarchique` | `hiérarchique` | 15 | accented spelling 2,654 vs 15 |
| `metayer` | `métayer` | 15 | accented spelling 206 vs 15 |
| `sous-serie` | `sous-série` | 15 | accented spelling 193 vs 15 |
| `decennal` | `décennal` | 15 | accented spelling 960 vs 15 |
| `resurgence` | `résurgence` | 15 | accented spelling 757 vs 15 |
| `dube` | `dubé` | 15 | accented spelling 396 vs 15 |
| `inepuisable` | `inépuisable` | 15 | accented spelling 1,172 vs 15 |
| `societales` | `sociétal` | 15 | accented spelling 455 vs 15 |
| `beneficiaires` | `bénéficiaire` | 15 | accented spelling 4,386 vs 15 |
| `reguler` | `réguler` | 14 | accented spelling 4,681 vs 14 |
| `konate` | `konaté` | 14 | accented spelling 302 vs 14 |
| `batonnier` | `bâtonnier` | 14 | accented spelling 819 vs 14 |
| `montjuic` | `montjuïc` | 14 | accented spelling 106 vs 14 |
| `emergentes` | `émergent` | 14 | accented spelling 656 vs 14 |
| `episcopat` | `épiscopat` | 14 | accented spelling 358 vs 14 |
| `affectee` | `affecter` | 14 | accented spelling 1,275 vs 14 |
| `cezanne` | `cézanne` | 14 | accented spelling 582 vs 14 |
| `repondit` | `répondre` | 14 | accented spelling 2,940 vs 14 |
| `enchainez` | `enchaîner` | 14 | accented spelling 74 vs 14 |
| `editoriale` | `éditorial` | 14 | accented spelling 1,759 vs 14 |
| `radiotherapie` | `radiothérapie` | 14 | accented spelling 1,462 vs 14 |
| `resistent` | `résister` | 14 | accented spelling 1,000 vs 14 |
| `nuoc-mam` | `nuoc-mâm` | 14 | accented spelling 90 vs 14 |
| `aparte` | `aparté` | 14 | accented spelling 435 vs 14 |
| `apotheose` | `apothéose` | 14 | accented spelling 728 vs 14 |
| `semaphore` | `sémaphore` | 14 | accented spelling 297 vs 14 |
| `tenere` | `ténéré` | 14 | accented spelling 96 vs 14 |
| `omnipresent` | `omniprésent` | 14 | accented spelling 2,406 vs 14 |
| `jean-noel` | `jean-noël` | 14 | accented spelling 576 vs 14 |
| `dimensionne` | `dimensionné` | 14 | accented spelling 352 vs 14 |
| `escarpe` | `escarpé` | 14 | accented spelling 364 vs 14 |
| `demangeaison` | `démangeaison` | 14 | accented spelling 1,683 vs 14 |
| `videoclip` | `vidéoclip` | 14 | accented spelling 302 vs 14 |
| `paitre` | `paître` | 14 | accented spelling 405 vs 14 |
| `numerisation` | `numérisation` | 14 | accented spelling 3,474 vs 14 |
| `petain` | `pétain` | 14 | accented spelling 1,163 vs 14 |
| `collectees` | `collecter` | 14 | accented spelling 2,942 vs 14 |
| `meditel` | `méditel` | 14 | accented spelling 111 vs 14 |
| `lactoserum` | `lactosérum` | 14 | accented spelling 326 vs 14 |
| `cinematographe` | `cinématographe` | 14 | accented spelling 462 vs 14 |
| `roles` | `rôle` | 14 | accented spelling 5,154 vs 14 |
| `antibacterien` | `antibactérien` | 14 | accented spelling 1,203 vs 14 |
| `augmentee` | `augmenter` | 14 | accented spelling 2,445 vs 14 |
| `telefoot` | `téléfoot` | 14 | accented spelling 314 vs 14 |
| `deportes` | `déporter` | 14 | accented spelling 568 vs 14 |
| `brulez` | `brûler` | 14 | accented spelling 214 vs 14 |
| `georgienne` | `géorgien` | 14 | accented spelling 152 vs 14 |
| `controlez` | `contrôler` | 14 | accented spelling 940 vs 14 |
| `hamecons` | `hameçon` | 14 | accented spelling 149 vs 14 |
| `emeutes` | `émeute` | 14 | accented spelling 974 vs 14 |
| `qaida` | `qaïda` | 14 | accented spelling 453 vs 14 |
| `teheran` | `téhéran` | 14 | accented spelling 2,589 vs 14 |
| `decouvrant` | `découvrir` | 14 | accented spelling 1,470 vs 14 |
| `egyptologie` | `égyptologie` | 14 | accented spelling 114 vs 14 |
| `metaphore` | `métaphore` | 14 | accented spelling 2,571 vs 14 |
| `equipages` | `équipage` | 14 | accented spelling 820 vs 14 |
| `sego` | `ségo` | 14 | accented spelling 150 vs 14 |
| `sceance` | `scéance` | 14 | accented spelling 177 vs 14 |
| `economise` | `économiser` | 14 | accented spelling 660 vs 14 |
| `tungstene` | `tungstène` | 14 | accented spelling 674 vs 14 |
| `pronant` | `prôner` | 14 | accented spelling 348 vs 14 |
| `crepin` | `crépin` | 14 | accented spelling 124 vs 14 |
| `begles` | `bègles` | 14 | accented spelling 350 vs 14 |
| `depaysement` | `dépaysement` | 14 | accented spelling 1,897 vs 14 |
| `decevoir` | `décevoir` | 14 | accented spelling 1,965 vs 14 |
| `decisive` | `décisif` | 14 | accented spelling 1,283 vs 14 |
| `poincare` | `poincaré` | 14 | accented spelling 530 vs 14 |
| `appart'hotel` | `appart'hôtel` | 14 | accented spelling 192 vs 14 |
| `presentateur` | `présentateur` | 14 | accented spelling 2,087 vs 14 |
| `houphouet` | `houphouët` | 14 | accented spelling 174 vs 14 |
| `cosmeto` | `cosméto` | 14 | accented spelling 123 vs 14 |
| `epaisseurs` | `épaisseur` | 14 | accented spelling 649 vs 14 |
| `aieux` | `aïeux` | 14 | accented spelling 644 vs 14 |
| `breal` | `bréal` | 14 | accented spelling 102 vs 14 |
| `decent` | `décent` | 14 | accented spelling 1,727 vs 14 |
| `magnetoscope` | `magnétoscope` | 14 | accented spelling 631 vs 14 |
| `ennuye` | `ennuyer` | 14 | accented spelling 389 vs 14 |
| `republicaine` | `républicain` | 14 | accented spelling 1,787 vs 14 |
| `fuhrer` | `führer` | 14 | accented spelling 220 vs 14 |
| `pregnant` | `prégnant` | 14 | accented spelling 288 vs 14 |
| `benevent` | `bénévent` | 14 | accented spelling 74 vs 14 |
| `esperent` | `espérer` | 14 | accented spelling 1,364 vs 14 |
| `civilite` | `civilité` | 14 | accented spelling 502 vs 14 |
| `forestiere` | `forestier` | 14 | accented spelling 1,366 vs 14 |
| `pepere` | `pépère` | 14 | accented spelling 483 vs 14 |
| `ecolier` | `écolier` | 14 | accented spelling 1,788 vs 14 |
| `maree` | `marée` | 14 | accented spelling 4,185 vs 14 |
| `purete` | `pureté` | 14 | accented spelling 4,253 vs 14 |
| `mecontent` | `mécontent` | 14 | accented spelling 1,446 vs 14 |
| `decident` | `décider` | 14 | accented spelling 2,763 vs 14 |
| `recut` | `recevoir` | 14 | accented spelling 942 vs 14 |
| `nathanael` | `nathanaël` | 14 | accented spelling 226 vs 14 |
| `hypothecaire` | `hypothécaire` | 14 | accented spelling 2,894 vs 14 |
| `anonymise` | `anonymisé` | 14 | accented spelling 78 vs 14 |
| `rencontree` | `rencontrer` | 14 | accented spelling 947 vs 14 |
| `huitres` | `huître` | 14 | accented spelling 1,196 vs 14 |
| `etouffe` | `étouffer` | 14 | accented spelling 805 vs 14 |
| `degradation` | `dégradation` | 14 | accented spelling 7,276 vs 14 |
| `geni` | `géni` | 14 | accented spelling 543 vs 14 |
| `malefique` | `maléfique` | 14 | accented spelling 1,984 vs 14 |
| `desinformation` | `désinformation` | 14 | accented spelling 1,895 vs 14 |
| `crument` | `crûment` | 14 | accented spelling 156 vs 14 |
| `seche-cheveux` | `sèche-cheveux` | 14 | accented spelling 4,516 vs 14 |
| `developpant` | `développer` | 14 | accented spelling 1,738 vs 14 |
| `pareo` | `paréo` | 14 | accented spelling 248 vs 14 |
| `invitee` | `inviter` | 14 | accented spelling 2,523 vs 14 |
| `prehistorique` | `préhistorique` | 14 | accented spelling 1,447 vs 14 |
| `zelie` | `zélie` | 14 | accented spelling 178 vs 14 |
| `plerin` | `plérin` | 14 | accented spelling 108 vs 14 |
| `receptif` | `réceptif` | 14 | accented spelling 1,168 vs 14 |
| `decidez` | `décider` | 14 | accented spelling 1,988 vs 14 |
| `conferencier` | `conférencier` | 14 | accented spelling 2,723 vs 14 |
| `majeste` | `majesté` | 14 | accented spelling 3,075 vs 14 |
| `echangeurs` | `échangeur` | 14 | accented spelling 246 vs 14 |
| `spiritualite` | `spiritualité` | 14 | accented spelling 4,238 vs 14 |
| `ferocite` | `férocité` | 14 | accented spelling 406 vs 14 |
| `prenatal` | `prénatal` | 14 | accented spelling 664 vs 14 |
| `sequentiel` | `séquentiel` | 14 | accented spelling 593 vs 14 |
| `halevy` | `halévy` | 14 | accented spelling 92 vs 14 |
| `surdite` | `surdité` | 14 | accented spelling 902 vs 14 |
| `feminines` | `féminin` | 14 | accented spelling 1,885 vs 14 |
| `eco-citoyen` | `éco-citoyen` | 14 | accented spelling 214 vs 14 |
| `fondee` | `fonder` | 14 | accented spelling 7,938 vs 14 |
| `telesurveillance` | `télésurveillance` | 14 | accented spelling 934 vs 14 |
| `orfevrerie` | `orfèvrerie` | 14 | accented spelling 418 vs 14 |
| `declarations` | `déclaration` | 14 | accented spelling 6,673 vs 14 |
| `louviere` | `louvière` | 14 | accented spelling 360 vs 14 |
| `brede` | `brède` | 14 | accented spelling 96 vs 14 |
| `etroitement` | `étroitement` | 14 | accented spelling 3,858 vs 14 |
| `feroce` | `féroce` | 14 | accented spelling 2,306 vs 14 |
| `reserviste` | `réserviste` | 14 | accented spelling 522 vs 14 |
| `refrigeration` | `réfrigération` | 14 | accented spelling 817 vs 14 |
| `accordees` | `accorder` | 14 | accented spelling 1,214 vs 14 |
| `evader` | `évader` | 14 | accented spelling 952 vs 14 |
| `reduisez` | `réduire` | 14 | accented spelling 1,021 vs 14 |
| `alteration` | `altération` | 14 | accented spelling 3,061 vs 14 |
| `decouvrable` | `découvrable` | 14 | accented spelling 118 vs 14 |
| `obliteration` | `oblitération` | 14 | accented spelling 122 vs 14 |
| `maitena` | `maïtena` | 14 | accented spelling 76 vs 14 |
| `generalesplus` | `généralesplus` | 14 | accented spelling 106 vs 14 |
| `electrocardiogramme` | `électrocardiogramme` | 14 | accented spelling 316 vs 14 |
| `recif` | `récif` | 14 | accented spelling 1,729 vs 14 |
| `developpementplus` | `développementplus` | 14 | accented spelling 414 vs 14 |
| `romans-sur-isere` | `romans-sur-isère` | 14 | accented spelling 164 vs 14 |
| `derivation` | `dérivation` | 14 | accented spelling 934 vs 14 |
| `brakmar` | `brâkmar` | 14 | accented spelling 90 vs 14 |
| `agilite` | `agilité` | 14 | accented spelling 2,643 vs 14 |
| `deposition` | `déposition` | 14 | accented spelling 1,607 vs 14 |
| `bagneres-de-bigorre` | `bagnères-de-bigorre` | 14 | accented spelling 130 vs 14 |
| `armenie` | `arménie` | 13 | accented spelling 1,932 vs 13 |
| `installee` | `installer` | 13 | accented spelling 5,431 vs 13 |
| `digerer` | `digérer` | 13 | accented spelling 2,684 vs 13 |
| `cine-club` | `ciné-club` | 13 | accented spelling 263 vs 13 |
| `emulsionner` | `émulsionner` | 13 | accented spelling 314 vs 13 |
| `etasunien` | `étasunien` | 13 | accented spelling 581 vs 13 |
| `adoree` | `adorer` | 13 | accented spelling 470 vs 13 |
| `reac` | `réac` | 13 | accented spelling 357 vs 13 |
| `frole` | `frôler` | 13 | accented spelling 665 vs 13 |
| `activee` | `activer` | 13 | accented spelling 1,423 vs 13 |
| `facher` | `fâcher` | 13 | accented spelling 501 vs 13 |
| `commodement` | `commodément` | 13 | accented spelling 388 vs 13 |
| `parallelement` | `parallèlement` | 13 | accented spelling 7,006 vs 13 |
| `ceto` | `céto` | 13 | accented spelling 72 vs 13 |
| `recoive` | `recevoir` | 13 | accented spelling 384 vs 13 |
| `interesserait` | `intéresser` | 13 | accented spelling 245 vs 13 |
| `precipitation` | `précipitation` | 13 | accented spelling 3,035 vs 13 |
| `verdatre` | `verdâtre` | 13 | accented spelling 553 vs 13 |
| `sangare` | `sangaré` | 13 | accented spelling 190 vs 13 |
| `equeuter` | `équeuter` | 13 | accented spelling 334 vs 13 |
| `supplements` | `supplément` | 13 | accented spelling 1,716 vs 13 |
| `obscurite` | `obscurité` | 13 | accented spelling 3,906 vs 13 |
| `macedoine` | `macédoine` | 13 | accented spelling 1,277 vs 13 |
| `reflechit` | `réfléchir` | 13 | accented spelling 1,098 vs 13 |
| `traitees` | `traiter` | 13 | accented spelling 3,874 vs 13 |
| `interferon` | `interféron` | 13 | accented spelling 382 vs 13 |
| `inspiree` | `inspirer` | 13 | accented spelling 3,892 vs 13 |
| `benabar` | `bénabar` | 13 | accented spelling 126 vs 13 |
| `bioethanol` | `bioéthanol` | 13 | accented spelling 302 vs 13 |
| `egrainer` | `égrainer` | 13 | accented spelling 164 vs 13 |
| `erotiques` | `érotique` | 13 | accented spelling 824 vs 13 |
| `theophile` | `théophile` | 13 | accented spelling 652 vs 13 |
| `emergences` | `émergence` | 13 | accented spelling 70 vs 13 |
| `forcee` | `forcer` | 13 | accented spelling 1,478 vs 13 |
| `ashkenaze` | `ashkénaze` | 13 | accented spelling 143 vs 13 |
| `celadon` | `céladon` | 13 | accented spelling 133 vs 13 |
| `clelia` | `clélia` | 13 | accented spelling 68 vs 13 |
| `decompresser` | `décompresser` | 13 | accented spelling 1,316 vs 13 |
| `villabe` | `villabé` | 13 | accented spelling 86 vs 13 |
| `demontable` | `démontable` | 13 | accented spelling 1,024 vs 13 |
| `feron` | `féron` | 13 | accented spelling 66 vs 13 |
| `gaiete` | `gaieté` | 13 | accented spelling 1,225 vs 13 |
| `gouttiere` | `gouttière` | 13 | accented spelling 2,219 vs 13 |
| `energie-climat` | `énergie-climat` | 13 | accented spelling 102 vs 13 |
| `porte-cle` | `porte-clé` | 13 | accented spelling 837 vs 13 |
| `egaliser` | `égaliser` | 13 | accented spelling 1,151 vs 13 |
| `eradication` | `éradication` | 13 | accented spelling 1,250 vs 13 |
| `apotre` | `apôtre` | 13 | accented spelling 2,385 vs 13 |
| `presentement` | `présentement` | 13 | accented spelling 2,743 vs 13 |
| `devore` | `dévorer` | 13 | accented spelling 1,299 vs 13 |
| `pentecote` | `pentecôte` | 13 | accented spelling 1,705 vs 13 |
| `laitiere` | `laitier` | 13 | accented spelling 626 vs 13 |
| `verifiable` | `vérifiable` | 13 | accented spelling 404 vs 13 |
| `jamaicain` | `jamaïcain` | 13 | accented spelling 402 vs 13 |
| `etouffer` | `étouffer` | 13 | accented spelling 3,502 vs 13 |
| `chimere` | `chimère` | 13 | accented spelling 850 vs 13 |
| `salee` | `saler` | 13 | accented spelling 2,685 vs 13 |
| `fleury-merogis` | `fleury-mérogis` | 13 | accented spelling 124 vs 13 |
| `lachement` | `lâchement` | 13 | accented spelling 422 vs 13 |
| `deshumidificateur` | `déshumidificateur` | 13 | accented spelling 305 vs 13 |
| `strategiques` | `stratégique` | 13 | accented spelling 4,614 vs 13 |
| `negliger` | `négliger` | 13 | accented spelling 6,489 vs 13 |
| `deduire` | `déduire` | 13 | accented spelling 3,854 vs 13 |
| `retracter` | `rétracter` | 13 | accented spelling 362 vs 13 |
| `evoluez` | `évoluer` | 13 | accented spelling 207 vs 13 |
| `mossieur` | `môssieur` | 13 | accented spelling 82 vs 13 |
| `enoncer` | `énoncer` | 13 | accented spelling 3,497 vs 13 |
| `separent` | `séparer` | 13 | accented spelling 1,129 vs 13 |
| `tracage` | `traçage` | 13 | accented spelling 845 vs 13 |
| `seraphin` | `séraphin` | 13 | accented spelling 264 vs 13 |
| `brulante` | `brûlant` | 13 | accented spelling 463 vs 13 |
| `syteme` | `sytème` | 13 | accented spelling 305 vs 13 |
| `degressif` | `dégressif` | 13 | accented spelling 1,186 vs 13 |
| `grossierement` | `grossièrement` | 13 | accented spelling 2,881 vs 13 |
| `dependre` | `dépendre` | 13 | accented spelling 21,659 vs 13 |
| `attribuee` | `attribuer` | 13 | accented spelling 1,793 vs 13 |
| `eco-organisme` | `éco-organisme` | 13 | accented spelling 181 vs 13 |
| `defectueuse` | `défectueux` | 13 | accented spelling 491 vs 13 |
| `faconner` | `façonner` | 13 | accented spelling 4,158 vs 13 |
| `etalonnage` | `étalonnage` | 13 | accented spelling 1,286 vs 13 |
| `pretextant` | `prétexter` | 13 | accented spelling 280 vs 13 |
| `panthere` | `panthère` | 13 | accented spelling 860 vs 13 |
| `elective` | `électif` | 13 | accented spelling 128 vs 13 |
| `philemon` | `philémon` | 13 | accented spelling 114 vs 13 |
| `pediatrique` | `pédiatrique` | 13 | accented spelling 1,568 vs 13 |
| `precisant` | `préciser` | 13 | accented spelling 3,032 vs 13 |
| `entraineur-chef` | `entraîneur-chef` | 13 | accented spelling 434 vs 13 |
| `precisions` | `précision` | 13 | accented spelling 3,419 vs 13 |
| `trema` | `tréma` | 13 | accented spelling 111 vs 13 |
| `aubiere` | `aubière` | 13 | accented spelling 116 vs 13 |
| `considerent` | `considérer` | 13 | accented spelling 2,543 vs 13 |
| `delicatement` | `délicatement` | 13 | accented spelling 9,409 vs 13 |
| `rivalite` | `rivalité` | 13 | accented spelling 2,072 vs 13 |
| `lequipe` | `léquipe` | 13 | accented spelling 200 vs 13 |
| `helicoptere` | `hélicoptère` | 13 | accented spelling 6,395 vs 13 |
| `reconcilier` | `réconcilier` | 13 | accented spelling 1,601 vs 13 |
| `previens` | `prévenir` | 13 | accented spelling 567 vs 13 |
| `geometre` | `géomètre` | 13 | accented spelling 582 vs 13 |
| `chateaugiron` | `châteaugiron` | 13 | accented spelling 108 vs 13 |
| `recre` | `récré` | 13 | accented spelling 888 vs 13 |
| `epauler` | `épauler` | 13 | accented spelling 1,821 vs 13 |
| `fleau` | `fléau` | 13 | accented spelling 3,073 vs 13 |
| `liberalite` | `libéralité` | 13 | accented spelling 266 vs 13 |
| `entrecote` | `entrecôte` | 13 | accented spelling 322 vs 13 |
| `veronese` | `véronèse` | 13 | accented spelling 106 vs 13 |
| `echocardiographie` | `échocardiographie` | 13 | accented spelling 67 vs 13 |
| `tocopherol` | `tocophérol` | 13 | accented spelling 95 vs 13 |
| `sejourner` | `séjourner` | 13 | accented spelling 7,451 vs 13 |
| `incomprehensible` | `incompréhensible` | 13 | accented spelling 2,275 vs 13 |
| `baillement` | `bâillement` | 13 | accented spelling 164 vs 13 |
| `etayer` | `étayer` | 13 | accented spelling 1,511 vs 13 |
| `emergents` | `émergent` | 13 | accented spelling 1,842 vs 13 |
| `keynesien` | `keynésien` | 13 | accented spelling 202 vs 13 |
| `littre` | `littré` | 13 | accented spelling 494 vs 13 |
| `banalite` | `banalité` | 13 | accented spelling 847 vs 13 |
| `decouvrent` | `découvrir` | 13 | accented spelling 2,095 vs 13 |
| `vitroceramique` | `vitrocéramique` | 13 | accented spelling 495 vs 13 |
| `solidarites` | `solidarité` | 13 | accented spelling 1,073 vs 13 |
| `gesu` | `gesù` | 13 | accented spelling 72 vs 13 |
| `expe` | `expé` | 13 | accented spelling 153 vs 13 |
| `poussiereux` | `poussiéreux` | 13 | accented spelling 784 vs 13 |
| `dechetterie` | `déchetterie` | 13 | accented spelling 1,202 vs 13 |
| `taoisme` | `taoïsme` | 13 | accented spelling 192 vs 13 |
| `decimal` | `décimal` | 13 | accented spelling 671 vs 13 |
| `peridot` | `péridot` | 13 | accented spelling 113 vs 13 |
| `legalite` | `légalité` | 13 | accented spelling 2,998 vs 13 |
| `interieures` | `intérieur` | 13 | accented spelling 2,814 vs 13 |
| `pokeball` | `pokéball` | 13 | accented spelling 133 vs 13 |
| `particularites` | `particularité` | 13 | accented spelling 2,235 vs 13 |
| `serieuses` | `sérieux` | 13 | accented spelling 2,781 vs 13 |
| `deschenes` | `deschênes` | 13 | accented spelling 210 vs 13 |
| `formalite` | `formalité` | 13 | accented spelling 4,097 vs 13 |
| `reapprovisionnement` | `réapprovisionnement` | 13 | accented spelling 692 vs 13 |
| `securises` | `sécuriser` | 13 | accented spelling 1,969 vs 13 |
| `socio-educatif` | `socio-éducatif` | 13 | accented spelling 323 vs 13 |
| `ethinylestradiol` | `éthinylestradiol` | 13 | accented spelling 78 vs 13 |
| `indeniablement` | `indéniablement` | 13 | accented spelling 1,642 vs 13 |
| `polymerase` | `polymérase` | 12 | accented spelling 139 vs 12 |
| `lesion` | `lésion` | 12 | accented spelling 4,035 vs 12 |
| `guei` | `gueï` | 12 | accented spelling 68 vs 12 |
| `kouame` | `kouamé` | 12 | accented spelling 92 vs 12 |
| `mentore` | `mentoré` | 12 | accented spelling 65 vs 12 |
| `universites` | `université` | 12 | accented spelling 7,028 vs 12 |
| `desinfectant` | `désinfectant` | 12 | accented spelling 1,748 vs 12 |
| `cambadelis` | `cambadélis` | 12 | accented spelling 272 vs 12 |
| `nous-memes` | `nous-mêmes` | 12 | accented spelling 4,472 vs 12 |
| `libe` | `libé` | 12 | accented spelling 598 vs 12 |
| `penurie` | `pénurie` | 12 | accented spelling 4,079 vs 12 |
| `vesinet` | `vésinet` | 12 | accented spelling 144 vs 12 |
| `defouler` | `défouler` | 12 | accented spelling 1,045 vs 12 |
| `detestent` | `détester` | 12 | accented spelling 453 vs 12 |
| `decomposition` | `décomposition` | 12 | accented spelling 1,876 vs 12 |
| `contree` | `contrée` | 12 | accented spelling 2,442 vs 12 |
| `speculum` | `spéculum` | 12 | accented spelling 89 vs 12 |
| `moet` | `moët` | 12 | accented spelling 268 vs 12 |
| `apprehension` | `appréhension` | 12 | accented spelling 2,176 vs 12 |
| `troque` | `troquer` | 12 | accented spelling 184 vs 12 |
| `pokedex` | `pokédex` | 12 | accented spelling 180 vs 12 |
| `yugi` | `yûgi` | 12 | accented spelling 72 vs 12 |
| `integraux` | `intégral` | 12 | accented spelling 148 vs 12 |
| `grossiere` | `grossier` | 12 | accented spelling 664 vs 12 |
| `eblouissant` | `éblouissant` | 12 | accented spelling 1,400 vs 12 |
| `decrivant` | `décrire` | 12 | accented spelling 1,112 vs 12 |
| `pediatrie` | `pédiatrie` | 12 | accented spelling 1,171 vs 12 |
| `democratisation` | `démocratisation` | 12 | accented spelling 1,636 vs 12 |
| `belle-mere` | `belle-mère` | 12 | accented spelling 1,613 vs 12 |
| `eclisse` | `éclisse` | 12 | accented spelling 107 vs 12 |
| `egalisation` | `égalisation` | 12 | accented spelling 815 vs 12 |
| `sekouba` | `sékouba` | 12 | accented spelling 80 vs 12 |
| `coulee` | `coulée` | 12 | accented spelling 1,984 vs 12 |
| `retinol` | `rétinol` | 12 | accented spelling 163 vs 12 |
| `enneagramme` | `ennéagramme` | 12 | accented spelling 472 vs 12 |
| `modernite` | `modernité` | 12 | accented spelling 7,105 vs 12 |
| `geopolitique` | `géopolitique` | 12 | accented spelling 3,547 vs 12 |
| `metabolisme` | `métabolisme` | 12 | accented spelling 4,172 vs 12 |
| `prechauffer` | `préchauffer` | 12 | accented spelling 4,057 vs 12 |
| `debordement` | `débordement` | 12 | accented spelling 2,347 vs 12 |
| `menent` | `mener` | 12 | accented spelling 2,114 vs 12 |
| `melisa` | `mélisa` | 12 | accented spelling 60 vs 12 |
| `ameliorations` | `amélioration` | 12 | accented spelling 4,459 vs 12 |
| `eclatez` | `éclater` | 12 | accented spelling 66 vs 12 |
| `delegues` | `déléguer` | 12 | accented spelling 2,756 vs 12 |
| `tatonnement` | `tâtonnement` | 12 | accented spelling 238 vs 12 |
| `suplementaire` | `suplémentaire` | 12 | accented spelling 108 vs 12 |
| `envoyee` | `envoyer` | 12 | accented spelling 3,377 vs 12 |
| `nevache` | `névache` | 12 | accented spelling 82 vs 12 |
| `itinerants` | `itinérant` | 12 | accented spelling 264 vs 12 |
| `demandee` | `demander` | 12 | accented spelling 2,876 vs 12 |
| `nausees` | `nausée` | 12 | accented spelling 1,474 vs 12 |
| `sures` | `sûr` | 12 | accented spelling 1,197 vs 12 |
| `preoccupation` | `préoccupation` | 12 | accented spelling 9,151 vs 12 |
| `hediard` | `hédiard` | 12 | accented spelling 110 vs 12 |
| `differement` | `différement` | 12 | accented spelling 108 vs 12 |
| `entouree` | `entourer` | 12 | accented spelling 2,415 vs 12 |
| `decapage` | `décapage` | 12 | accented spelling 616 vs 12 |
| `editorialiste` | `éditorialiste` | 12 | accented spelling 830 vs 12 |
| `couteuses` | `coûteux` | 12 | accented spelling 761 vs 12 |
| `mecontentement` | `mécontentement` | 12 | accented spelling 2,278 vs 12 |
| `riberac` | `ribérac` | 12 | accented spelling 120 vs 12 |
| `recevabilite` | `recevabilité` | 12 | accented spelling 957 vs 12 |
| `echappez` | `échapper` | 12 | accented spelling 63 vs 12 |
| `droles` | `drôle` | 12 | accented spelling 2,363 vs 12 |
| `executives` | `exécutif` | 12 | accented spelling 178 vs 12 |
| `danielou` | `daniélou` | 12 | accented spelling 88 vs 12 |
| `detruite` | `détruire` | 12 | accented spelling 1,311 vs 12 |
| `pretentieux` | `prétentieux` | 12 | accented spelling 1,006 vs 12 |
| `haikus` | `haïku` | 12 | accented spelling 110 vs 12 |
| `renforcee` | `renforcer` | 12 | accented spelling 2,822 vs 12 |
| `sequelle` | `séquelle` | 12 | accented spelling 948 vs 12 |
| `echauffer` | `échauffer` | 12 | accented spelling 819 vs 12 |
| `reussies` | `réussir` | 12 | accented spelling 1,060 vs 12 |
| `hehehe` | `héhéhé` | 12 | accented spelling 144 vs 12 |
| `deformation` | `déformation` | 12 | accented spelling 2,996 vs 12 |
| `dechargement` | `déchargement` | 12 | accented spelling 1,441 vs 12 |
| `recompenser` | `récompenser` | 12 | accented spelling 7,406 vs 12 |
| `xveme` | `quinzième` | 12 | accented spelling 383 vs 12 |
| `republicains` | `républicain` | 12 | accented spelling 2,487 vs 12 |
| `memoriser` | `mémoriser` | 12 | accented spelling 2,954 vs 12 |
| `etats-majors` | `état-major` | 12 | accented spelling 156 vs 12 |
| `heresie` | `hérésie` | 12 | accented spelling 1,195 vs 12 |
| `inegalite` | `inégalité` | 12 | accented spelling 5,966 vs 12 |
| `e-commercant` | `e-commerçant` | 12 | accented spelling 776 vs 12 |
| `appercu` | `apperçu` | 12 | accented spelling 153 vs 12 |
| `emise` | `émettre` | 12 | accented spelling 950 vs 12 |
| `itineraires` | `itinéraire` | 12 | accented spelling 2,592 vs 12 |
| `kilometrique` | `kilométrique` | 12 | accented spelling 863 vs 12 |
| `erudit` | `érudit` | 12 | accented spelling 1,350 vs 12 |
| `nego` | `négo` | 12 | accented spelling 94 vs 12 |
| `habre` | `habré` | 12 | accented spelling 494 vs 12 |
| `prematuree` | `prématuré` | 12 | accented spelling 760 vs 12 |
| `deplorable` | `déplorable` | 12 | accented spelling 1,244 vs 12 |
| `auto-proclame` | `auto-proclamé` | 12 | accented spelling 128 vs 12 |
| `saint-remy` | `saint-rémy` | 12 | accented spelling 174 vs 12 |
| `inapercu` | `inaperçu` | 12 | accented spelling 2,513 vs 12 |
| `patisser` | `pâtisser` | 12 | accented spelling 343 vs 12 |
| `crouter` | `croûter` | 12 | accented spelling 214 vs 12 |
| `detectives` | `détective` | 12 | accented spelling 323 vs 12 |
| `empechant` | `empêcher` | 12 | accented spelling 1,366 vs 12 |
| `medico-social` | `médico-social` | 12 | accented spelling 2,133 vs 12 |
| `operee` | `opérer` | 12 | accented spelling 850 vs 12 |
| `fabriquees` | `fabriquer` | 12 | accented spelling 2,144 vs 12 |
| `cremaillere` | `crémaillère` | 12 | accented spelling 1,005 vs 12 |
| `evaporation` | `évaporation` | 12 | accented spelling 1,440 vs 12 |
| `etampe` | `étampe` | 12 | accented spelling 125 vs 12 |
| `alleno` | `alléno` | 12 | accented spelling 66 vs 12 |
| `europeene` | `européene` | 12 | accented spelling 79 vs 12 |
| `premonition` | `prémonition` | 12 | accented spelling 204 vs 12 |
| `moleculaire` | `moléculaire` | 12 | accented spelling 2,898 vs 12 |
| `echappant` | `échapper` | 12 | accented spelling 223 vs 12 |
| `electrolyte` | `électrolyte` | 12 | accented spelling 359 vs 12 |
| `bacler` | `bâcler` | 12 | accented spelling 366 vs 12 |
| `contrefacon` | `contrefaçon` | 12 | accented spelling 3,909 vs 12 |
| `annecien` | `annécien` | 12 | accented spelling 78 vs 12 |
| `moralite` | `moralité` | 12 | accented spelling 1,497 vs 12 |
| `desherbage` | `désherbage` | 12 | accented spelling 636 vs 12 |
| `thevenot` | `thévenot` | 12 | accented spelling 62 vs 12 |
| `repertorier` | `répertorier` | 12 | accented spelling 4,069 vs 12 |
| `electrostatique` | `électrostatique` | 12 | accented spelling 506 vs 12 |
| `aioli` | `aïoli` | 12 | accented spelling 212 vs 12 |
| `diabate` | `diabaté` | 12 | accented spelling 318 vs 12 |
| `kouyate` | `kouyaté` | 12 | accented spelling 210 vs 12 |
| `preampli` | `préampli` | 12 | accented spelling 420 vs 12 |
| `controlable` | `contrôlable` | 12 | accented spelling 444 vs 12 |
| `beautes` | `beauté` | 12 | accented spelling 904 vs 12 |
| `lucidite` | `lucidité` | 12 | accented spelling 1,840 vs 12 |
| `ivanhoe` | `ivanhoé` | 12 | accented spelling 106 vs 12 |
| `fideliser` | `fidéliser` | 12 | accented spelling 2,991 vs 12 |
| `emirats` | `émirat` | 12 | accented spelling 147 vs 12 |
| `khenifra` | `khénifra` | 12 | accented spelling 62 vs 12 |
| `climat-energie` | `climat-énergie` | 12 | accented spelling 76 vs 12 |
| `vetus` | `vêtir` | 12 | accented spelling 466 vs 12 |
| `pole-emploi` | `pôle-emploi` | 12 | accented spelling 142 vs 12 |
| `smain` | `smaïn` | 12 | accented spelling 70 vs 12 |
| `oui-dire` | `ouï-dire` | 12 | accented spelling 134 vs 12 |
| `avant-scene` | `avant-scène` | 12 | accented spelling 193 vs 12 |
| `synthetiseur` | `synthétiseur` | 12 | accented spelling 683 vs 12 |
| `vecue` | `vivre` | 12 | accented spelling 1,503 vs 12 |
| `appart-hotel` | `appart-hôtel` | 12 | accented spelling 87 vs 12 |
| `comparee` | `comparer` | 12 | accented spelling 1,245 vs 12 |
| `juvenal` | `juvénal` | 12 | accented spelling 216 vs 12 |
| `relevent` | `relever` | 12 | accented spelling 2,297 vs 12 |
| `ecologistes` | `écologiste` | 12 | accented spelling 1,264 vs 12 |
| `indigene` | `indigène` | 12 | accented spelling 2,503 vs 12 |
| `floreal` | `floréal` | 12 | accented spelling 188 vs 12 |
| `indeniable` | `indéniable` | 12 | accented spelling 3,400 vs 12 |
| `davezieux` | `davézieux` | 12 | accented spelling 82 vs 12 |
| `derailleur` | `dérailleur` | 12 | accented spelling 629 vs 12 |
| `tabasse` | `tabasser` | 12 | accented spelling 104 vs 12 |
| `selects` | `sélect` | 12 | accented spelling 98 vs 12 |
| `negresse` | `négresse` | 12 | accented spelling 66 vs 12 |
| `broceliande` | `brocéliande` | 12 | accented spelling 536 vs 12 |
| `considerations` | `considération` | 12 | accented spelling 1,796 vs 12 |
| `luthi` | `lüthi` | 12 | accented spelling 80 vs 12 |
| `souverainete` | `souveraineté` | 12 | accented spelling 6,333 vs 12 |
| `monastere` | `monastère` | 12 | accented spelling 4,933 vs 12 |
| `degagee` | `dégager` | 12 | accented spelling 1,980 vs 12 |
| `competitions` | `compétition` | 12 | accented spelling 3,706 vs 12 |
| `reau` | `réau` | 12 | accented spelling 77 vs 12 |
| `labe` | `labé` | 12 | accented spelling 212 vs 12 |
| `depit` | `dépit` | 12 | accented spelling 7,966 vs 12 |
| `calameo` | `calaméo` | 12 | accented spelling 90 vs 12 |
| `trompes` | `tromper` | 12 | accented spelling 253 vs 12 |
| `elevatrice` | `élévateur` | 12 | accented spelling 175 vs 12 |
| `seropositive` | `séropositif` | 12 | accented spelling 76 vs 12 |
| `organisees` | `organiser` | 12 | accented spelling 4,672 vs 12 |
| `courrege` | `courrège` | 12 | accented spelling 66 vs 12 |
| `pathe` | `pathé` | 12 | accented spelling 556 vs 12 |
| `depucelage` | `dépucelage` | 12 | accented spelling 93 vs 12 |
| `decentralisee` | `décentraliser` | 12 | accented spelling 570 vs 12 |
| `assimilees` | `assimiler` | 12 | accented spelling 411 vs 12 |
| `parentalite` | `parentalité` | 12 | accented spelling 1,378 vs 12 |
| `epar` | `épar` | 12 | accented spelling 230 vs 12 |
| `methanisation` | `méthanisation` | 12 | accented spelling 721 vs 12 |
| `bedie` | `bédié` | 11 | accented spelling 192 vs 11 |
| `fleaux` | `fléau` | 11 | accented spelling 307 vs 11 |
| `bielorussie` | `biélorussie` | 11 | accented spelling 1,062 vs 11 |
| `empechait` | `empêcher` | 11 | accented spelling 489 vs 11 |
| `eglantier` | `églantier` | 11 | accented spelling 172 vs 11 |
| `aeroportuaire` | `aéroportuaire` | 11 | accented spelling 905 vs 11 |
| `neron` | `néron` | 11 | accented spelling 672 vs 11 |
| `geniteur` | `géniteur` | 11 | accented spelling 438 vs 11 |
| `epiler` | `épiler` | 11 | accented spelling 1,212 vs 11 |
| `possedons` | `posséder` | 11 | accented spelling 626 vs 11 |
| `denouement` | `dénouement` | 11 | accented spelling 1,747 vs 11 |
| `liee` | `lier` | 11 | accented spelling 8,567 vs 11 |
| `preferablement` | `préférablement` | 11 | accented spelling 192 vs 11 |
| `administree` | `administrer` | 11 | accented spelling 520 vs 11 |
| `brulot` | `brûlot` | 11 | accented spelling 158 vs 11 |
| `bretignolles` | `brétignolles` | 11 | accented spelling 74 vs 11 |
| `lerins` | `lérins` | 11 | accented spelling 134 vs 11 |
| `angelil` | `angélil` | 11 | accented spelling 134 vs 11 |
| `pulveriser` | `pulvériser` | 11 | accented spelling 1,597 vs 11 |
| `prevoient` | `prévoir` | 11 | accented spelling 1,498 vs 11 |
| `emblee` | `emblée` | 11 | accented spelling 3,288 vs 11 |
| `dentrainement` | `dentraînement` | 11 | accented spelling 87 vs 11 |
| `reagissez` | `réagir` | 11 | accented spelling 758 vs 11 |
| `penicaud` | `pénicaud` | 11 | accented spelling 202 vs 11 |
| `renald` | `rénald` | 11 | accented spelling 56 vs 11 |
| `panthenol` | `panthénol` | 11 | accented spelling 84 vs 11 |
| `petrolier` | `pétrolier` | 11 | accented spelling 5,730 vs 11 |
| `reussira` | `réussir` | 11 | accented spelling 456 vs 11 |
| `demesurement` | `démesurément` | 11 | accented spelling 244 vs 11 |
| `retromobile` | `rétromobile` | 11 | accented spelling 124 vs 11 |
| `deshabille` | `déshabiller` | 11 | accented spelling 213 vs 11 |
| `considerez` | `considérer` | 11 | accented spelling 902 vs 11 |
| `bilateral` | `bilatéral` | 11 | accented spelling 2,139 vs 11 |
| `ciblee` | `cibler` | 11 | accented spelling 1,472 vs 11 |
| `kamishibai` | `kamishibaï` | 11 | accented spelling 72 vs 11 |
| `attenuation` | `atténuation` | 11 | accented spelling 1,470 vs 11 |
| `imprevisible` | `imprévisible` | 11 | accented spelling 2,417 vs 11 |
| `macrame` | `macramé` | 11 | accented spelling 533 vs 11 |
| `tregor` | `trégor` | 11 | accented spelling 156 vs 11 |
| `chalons-en-champagne` | `châlons-en-champagne` | 11 | accented spelling 330 vs 11 |
| `neguev` | `néguev` | 11 | accented spelling 160 vs 11 |
| `cesium` | `césium` | 11 | accented spelling 394 vs 11 |
| `bahreini` | `bahreïni` | 11 | accented spelling 60 vs 11 |
| `letranger` | `létranger` | 11 | accented spelling 138 vs 11 |
| `mesaventure` | `mésaventure` | 11 | accented spelling 1,317 vs 11 |
| `prefectoral` | `préfectoral` | 11 | accented spelling 1,928 vs 11 |
| `brassiere` | `brassière` | 11 | accented spelling 795 vs 11 |
| `meridional` | `méridional` | 11 | accented spelling 1,266 vs 11 |
| `delaisser` | `délaisser` | 11 | accented spelling 2,399 vs 11 |
| `piques` | `piquer` | 11 | accented spelling 156 vs 11 |
| `desabonner` | `désabonner` | 11 | accented spelling 1,127 vs 11 |
| `aidee` | `aider` | 11 | accented spelling 1,021 vs 11 |
| `redeploiement` | `redéploiement` | 11 | accented spelling 494 vs 11 |
| `alaia` | `alaïa` | 11 | accented spelling 120 vs 11 |
| `eponyme` | `éponyme` | 11 | accented spelling 2,668 vs 11 |
| `percoivent` | `percevoir` | 11 | accented spelling 819 vs 11 |
| `pretendent` | `prétendre` | 11 | accented spelling 1,357 vs 11 |
| `decidee` | `décider` | 11 | accented spelling 1,643 vs 11 |
| `belisle` | `bélisle` | 11 | accented spelling 60 vs 11 |
| `enfante` | `enfanter` | 11 | accented spelling 119 vs 11 |
| `remontees` | `remonter` | 11 | accented spelling 1,320 vs 11 |
| `grelon` | `grêlon` | 11 | accented spelling 90 vs 11 |
| `ecoulements` | `écoulement` | 11 | accented spelling 260 vs 11 |
| `deuxiemement` | `deuxièmement` | 11 | accented spelling 2,144 vs 11 |
| `negociations` | `négociation` | 11 | accented spelling 7,487 vs 11 |
| `devouement` | `dévouement` | 11 | accented spelling 2,366 vs 11 |
| `mefie` | `méfier` | 11 | accented spelling 114 vs 11 |
| `interessement` | `intéressement` | 11 | accented spelling 927 vs 11 |
| `suprematie` | `suprématie` | 11 | accented spelling 1,156 vs 11 |
| `alles` | `aller` | 11 | accented spelling 3,416 vs 11 |
| `stere` | `stère` | 11 | accented spelling 193 vs 11 |
| `evoluent` | `évoluer` | 11 | accented spelling 2,232 vs 11 |
| `patisson` | `pâtisson` | 11 | accented spelling 121 vs 11 |
| `belanger` | `bélanger` | 11 | accented spelling 522 vs 11 |
| `debutants` | `débutant` | 11 | accented spelling 4,566 vs 11 |
| `reagi` | `réagir` | 11 | accented spelling 2,004 vs 11 |
| `deforestation` | `déforestation` | 11 | accented spelling 1,514 vs 11 |
| `ininteressant` | `inintéressant` | 11 | accented spelling 516 vs 11 |
| `lhotel` | `lhôtel` | 11 | accented spelling 130 vs 11 |
| `ecoutent` | `écouter` | 11 | accented spelling 783 vs 11 |
| `retraitee` | `retraité` | 11 | accented spelling 315 vs 11 |
| `symetrique` | `symétrique` | 11 | accented spelling 1,857 vs 11 |
| `liberaux` | `libéral` | 11 | accented spelling 2,143 vs 11 |
| `heraut` | `héraut` | 11 | accented spelling 347 vs 11 |
| `cichlide` | `cichlidé` | 11 | accented spelling 84 vs 11 |
| `vege` | `végé` | 11 | accented spelling 328 vs 11 |
| `arrets` | `arrêt` | 11 | accented spelling 2,559 vs 11 |
| `menil` | `ménil` | 11 | accented spelling 74 vs 11 |
| `detiens` | `détenir` | 11 | accented spelling 100 vs 11 |
| `algeriens` | `algérien` | 11 | accented spelling 2,290 vs 11 |
| `jean-benoit` | `jean-benoît` | 11 | accented spelling 62 vs 11 |
| `reson` | `réson` | 11 | accented spelling 201 vs 11 |
| `cotier` | `côtier` | 11 | accented spelling 2,660 vs 11 |
| `tebessa` | `tébessa` | 11 | accented spelling 58 vs 11 |
| `ecuyers` | `écuyer` | 11 | accented spelling 75 vs 11 |
| `reunissez` | `réunir` | 11 | accented spelling 138 vs 11 |
| `repetez` | `répéter` | 11 | accented spelling 965 vs 11 |
| `debogage` | `débogage` | 11 | accented spelling 469 vs 11 |
| `emmenager` | `emménager` | 11 | accented spelling 1,517 vs 11 |
| `circe` | `circé` | 11 | accented spelling 126 vs 11 |
| `amneville` | `amnéville` | 11 | accented spelling 208 vs 11 |
| `defends` | `défendre` | 11 | accented spelling 344 vs 11 |
| `bloquee` | `bloquer` | 11 | accented spelling 1,209 vs 11 |
| `defibrillateur` | `défibrillateur` | 11 | accented spelling 1,002 vs 11 |
| `ecail` | `écail` | 11 | accented spelling 245 vs 11 |
| `credibilite` | `crédibilité` | 11 | accented spelling 4,717 vs 11 |
| `beche` | `bêcher` | 11 | accented spelling 152 vs 11 |
| `betonniere` | `bétonnière` | 11 | accented spelling 290 vs 11 |
| `pronent` | `prôner` | 11 | accented spelling 305 vs 11 |
| `becaud` | `bécaud` | 11 | accented spelling 146 vs 11 |
| `karenine` | `karénine` | 11 | accented spelling 64 vs 11 |
| `heroisme` | `héroïsme` | 11 | accented spelling 561 vs 11 |
| `adhemar` | `adhémar` | 11 | accented spelling 156 vs 11 |
| `prepas` | `prépas` | 11 | accented spelling 518 vs 11 |
| `meriter` | `mériter` | 11 | accented spelling 16,495 vs 11 |
| `desinfecter` | `désinfecter` | 11 | accented spelling 1,634 vs 11 |
| `detend` | `détendre` | 11 | accented spelling 590 vs 11 |
| `collee` | `coller` | 11 | accented spelling 695 vs 11 |
| `nazare` | `nazaré` | 11 | accented spelling 84 vs 11 |
| `hesites` | `hésiter` | 11 | accented spelling 346 vs 11 |
| `electrostimulation` | `électrostimulation` | 11 | accented spelling 355 vs 11 |
| `defaillance` | `défaillance` | 11 | accented spelling 4,032 vs 11 |
| `preventif` | `préventif` | 11 | accented spelling 4,480 vs 11 |
| `durete` | `dureté` | 11 | accented spelling 3,001 vs 11 |
| `detourne` | `détourner` | 11 | accented spelling 1,358 vs 11 |
| `facheux` | `fâcheux` | 11 | accented spelling 1,002 vs 11 |
| `echangeons` | `échanger` | 11 | accented spelling 251 vs 11 |
| `crematorium` | `crématorium` | 11 | accented spelling 291 vs 11 |
| `demographie` | `démographie` | 11 | accented spelling 1,658 vs 11 |
| `reorganisation` | `réorganisation` | 11 | accented spelling 2,799 vs 11 |
| `decour` | `décour` | 11 | accented spelling 59 vs 11 |
| `venal` | `vénal` | 11 | accented spelling 300 vs 11 |
| `capre` | `câpre` | 11 | accented spelling 369 vs 11 |
| `destresse` | `déstresse` | 11 | accented spelling 60 vs 11 |
| `impossibilite` | `impossibilité` | 11 | accented spelling 5,230 vs 11 |
| `perol` | `pérol` | 11 | accented spelling 103 vs 11 |
| `melies` | `méliès` | 11 | accented spelling 266 vs 11 |
| `nepalais` | `népalais` | 11 | accented spelling 631 vs 11 |
| `reanimation` | `réanimation` | 11 | accented spelling 1,781 vs 11 |
| `indiquee` | `indiquer` | 11 | accented spelling 3,977 vs 11 |
| `stearate` | `stéarate` | 11 | accented spelling 210 vs 11 |
| `methane` | `méthane` | 11 | accented spelling 1,288 vs 11 |
| `regate` | `régate` | 11 | accented spelling 896 vs 11 |
| `fregate` | `frégate` | 11 | accented spelling 1,008 vs 11 |
| `ravensbruck` | `ravensbrück` | 11 | accented spelling 100 vs 11 |
| `archaique` | `archaïque` | 11 | accented spelling 988 vs 11 |
| `legislatif` | `législatif` | 11 | accented spelling 8,712 vs 11 |
| `integrante` | `intégrant` | 11 | accented spelling 2,242 vs 11 |
| `decoratrice` | `décoratrice` | 11 | accented spelling 623 vs 11 |
| `naivement` | `naïvement` | 11 | accented spelling 564 vs 11 |
| `ecumeur` | `écumeur` | 11 | accented spelling 125 vs 11 |
| `azeri` | `azéri` | 11 | accented spelling 112 vs 11 |
| `perignon` | `pérignon` | 11 | accented spelling 112 vs 11 |
| `souleve` | `soulever` | 11 | accented spelling 2,881 vs 11 |
| `ceda` | `céder` | 11 | accented spelling 134 vs 11 |
| `eclosion` | `éclosion` | 11 | accented spelling 1,219 vs 11 |
| `mielle` | `miellé` | 11 | accented spelling 83 vs 11 |
| `ejection` | `éjection` | 11 | accented spelling 677 vs 11 |
| `inserez` | `insérer` | 11 | accented spelling 955 vs 11 |
| `demandees` | `demander` | 11 | accented spelling 1,867 vs 11 |
| `boulangere` | `boulanger` | 11 | accented spelling 311 vs 11 |
| `letard` | `létard` | 11 | accented spelling 108 vs 11 |
| `decorations` | `décoration` | 11 | accented spelling 2,867 vs 11 |
| `cofinance` | `cofinancer` | 11 | accented spelling 126 vs 11 |
| `amerindien` | `amérindien` | 11 | accented spelling 1,272 vs 11 |
| `thiefaine` | `thiéfaine` | 11 | accented spelling 114 vs 11 |
| `ceze` | `cèze` | 11 | accented spelling 164 vs 11 |
| `surgere` | `surgère` | 11 | accented spelling 113 vs 11 |
| `recitation` | `récitation` | 11 | accented spelling 539 vs 11 |
| `feculent` | `féculent` | 11 | accented spelling 549 vs 11 |
| `emuler` | `émuler` | 11 | accented spelling 308 vs 11 |
| `baikal` | `baïkal` | 11 | accented spelling 208 vs 11 |
| `alphabetisation` | `alphabétisation` | 11 | accented spelling 1,011 vs 11 |
| `geothermique` | `géothermique` | 11 | accented spelling 759 vs 11 |
| `recifal` | `récifal` | 11 | accented spelling 181 vs 11 |
| `reunissent` | `réunir` | 11 | accented spelling 338 vs 11 |
| `representee` | `représenter` | 11 | accented spelling 2,316 vs 11 |
| `epanouir` | `épanouir` | 11 | accented spelling 3,304 vs 11 |
| `darnetal` | `darnétal` | 11 | accented spelling 64 vs 11 |
| `decida` | `décider` | 11 | accented spelling 1,258 vs 11 |
| `periodiquement` | `périodiquement` | 11 | accented spelling 1,822 vs 11 |
| `theories` | `théorie` | 11 | accented spelling 2,648 vs 11 |
| `demago` | `démago` | 11 | accented spelling 152 vs 11 |
| `bedard` | `bédard` | 11 | accented spelling 408 vs 11 |
| `resistances` | `résistance` | 11 | accented spelling 1,589 vs 11 |
| `abecedaire` | `abécédaire` | 11 | accented spelling 733 vs 11 |
| `residu` | `résidu` | 11 | accented spelling 2,635 vs 11 |
| `goelette` | `goélette` | 11 | accented spelling 368 vs 11 |
| `otant` | `ôter` | 11 | accented spelling 109 vs 11 |
| `portabilite` | `portabilité` | 11 | accented spelling 1,871 vs 11 |
| `reticence` | `réticence` | 11 | accented spelling 1,359 vs 11 |
| `eperdument` | `éperdument` | 11 | accented spelling 554 vs 11 |
| `belial` | `bélial` | 11 | accented spelling 86 vs 11 |
| `petroliere` | `pétrolier` | 11 | accented spelling 1,111 vs 11 |
| `ecologiquement` | `écologiquement` | 11 | accented spelling 644 vs 11 |
| `numeration` | `numération` | 11 | accented spelling 596 vs 11 |
| `retraction` | `rétraction` | 11 | accented spelling 416 vs 11 |
| `detacher` | `détacher` | 11 | accented spelling 5,884 vs 11 |
| `negocie` | `négocier` | 11 | accented spelling 1,629 vs 11 |
| `montigny-les-metz` | `montigny-lès-metz` | 11 | accented spelling 78 vs 11 |
| `repulsif` | `répulsif` | 11 | accented spelling 880 vs 11 |
| `priorites` | `priorité` | 11 | accented spelling 4,703 vs 11 |
| `haiku` | `haïku` | 11 | accented spelling 484 vs 11 |
| `cybele` | `cybèle` | 11 | accented spelling 182 vs 11 |
| `privilegiee` | `privilégié` | 11 | accented spelling 1,878 vs 11 |
| `benares` | `bénarès` | 11 | accented spelling 86 vs 11 |
| `progesterone` | `progestérone` | 11 | accented spelling 607 vs 11 |
| `morbidite` | `morbidité` | 11 | accented spelling 427 vs 11 |
| `guineen` | `guinéen` | 11 | accented spelling 1,879 vs 11 |
| `cene` | `cène` | 11 | accented spelling 562 vs 11 |
| `fierement` | `fièrement` | 11 | accented spelling 3,026 vs 11 |
| `lhopital` | `lhôpital` | 11 | accented spelling 96 vs 11 |
| `denrees` | `denrée` | 11 | accented spelling 1,732 vs 11 |
| `equipementier` | `équipementier` | 11 | accented spelling 1,726 vs 11 |
| `xelor` | `xélor` | 11 | accented spelling 116 vs 11 |
| `araignees` | `araignée` | 11 | accented spelling 950 vs 11 |
| `evoquez` | `évoquer` | 11 | accented spelling 246 vs 11 |
| `incompetent` | `incompétent` | 11 | accented spelling 937 vs 11 |
| `regissant` | `régir` | 11 | accented spelling 1,052 vs 11 |
| `irrevocable` | `irrévocable` | 11 | accented spelling 750 vs 11 |
| `incrementation` | `incrémentation` | 11 | accented spelling 152 vs 11 |
| `deviants` | `déviant` | 11 | accented spelling 140 vs 11 |
| `changee` | `changer` | 11 | accented spelling 673 vs 11 |
| `yekini` | `yékini` | 11 | accented spelling 78 vs 11 |
| `andromede` | `andromède` | 11 | accented spelling 208 vs 11 |
| `theoriquement` | `théoriquement` | 11 | accented spelling 1,982 vs 11 |
| `tibetain` | `tibétain` | 11 | accented spelling 2,410 vs 11 |
| `evolutionplus` | `évolutionplus` | 11 | accented spelling 74 vs 11 |
| `penales` | `pénal` | 11 | accented spelling 1,403 vs 11 |
| `guery` | `guéry` | 11 | accented spelling 72 vs 11 |
| `savoir-etre` | `savoir-être` | 11 | accented spelling 789 vs 11 |
| `reglementplus` | `règlementplus` | 11 | accented spelling 120 vs 11 |
| `marieme` | `marième` | 11 | accented spelling 72 vs 11 |
| `eper` | `éper` | 11 | accented spelling 228 vs 11 |
| `doue-la-fontaine` | `doué-la-fontaine` | 11 | accented spelling 76 vs 11 |
| `federalist` | `fédéralist` | 11 | accented spelling 73 vs 11 |
| `caracterise` | `caractériser` | 10 | accented spelling 4,765 vs 10 |
| `laniere` | `lanière` | 10 | accented spelling 1,760 vs 10 |
| `devastation` | `dévastation` | 10 | accented spelling 339 vs 10 |
| `faycal` | `fayçal` | 10 | accented spelling 178 vs 10 |
| `melusine` | `mélusine` | 10 | accented spelling 323 vs 10 |
| `abritee` | `abriter` | 10 | accented spelling 211 vs 10 |
| `abelard` | `abélard` | 10 | accented spelling 294 vs 10 |
| `desinstallation` | `désinstallation` | 10 | accented spelling 770 vs 10 |
| `fabriquee` | `fabriquer` | 10 | accented spelling 2,850 vs 10 |
| `epicentre` | `épicentre` | 10 | accented spelling 691 vs 10 |
| `anes` | `âne` | 10 | accented spelling 654 vs 10 |
| `biometrique` | `biométrique` | 10 | accented spelling 1,224 vs 10 |
| `menagers` | `ménager` | 10 | accented spelling 1,558 vs 10 |
| `buhler` | `bühler` | 10 | accented spelling 76 vs 10 |
| `fidelisation` | `fidélisation` | 10 | accented spelling 2,651 vs 10 |
| `detienne` | `détenir` | 10 | accented spelling 58 vs 10 |
| `monegasque` | `monégasque` | 10 | accented spelling 1,084 vs 10 |
| `santes` | `santé` | 10 | accented spelling 103 vs 10 |
| `apercoivent` | `apercevoir` | 10 | accented spelling 85 vs 10 |
| `chalon-sur-saone` | `chalon-sur-saône` | 10 | accented spelling 482 vs 10 |
| `mentalite` | `mentalité` | 10 | accented spelling 2,968 vs 10 |
| `detriment` | `détriment` | 10 | accented spelling 5,528 vs 10 |
| `cloe` | `cloé` | 10 | accented spelling 148 vs 10 |
| `limitees` | `limiter` | 10 | accented spelling 2,897 vs 10 |
| `viabilise` | `viabilisé` | 10 | accented spelling 504 vs 10 |
| `flechette` | `fléchette` | 10 | accented spelling 618 vs 10 |
| `morlaas` | `morlaàs` | 10 | accented spelling 54 vs 10 |
| `obeir` | `obéir` | 10 | accented spelling 4,201 vs 10 |
| `raffinee` | `raffiné` | 10 | accented spelling 1,734 vs 10 |
| `verandas` | `véranda` | 10 | accented spelling 349 vs 10 |
| `marie-noelle` | `marie-noëlle` | 10 | accented spelling 292 vs 10 |
| `flutiste` | `flûtiste` | 10 | accented spelling 179 vs 10 |
| `tolere` | `tolérer` | 10 | accented spelling 986 vs 10 |
| `evitent` | `éviter` | 10 | accented spelling 708 vs 10 |
| `timothe` | `timothé` | 10 | accented spelling 82 vs 10 |
| `geants` | `géant` | 10 | accented spelling 3,101 vs 10 |
| `incoherence` | `incohérence` | 10 | accented spelling 1,452 vs 10 |
| `decollage` | `décollage` | 10 | accented spelling 2,714 vs 10 |
| `homeo` | `homéo` | 10 | accented spelling 90 vs 10 |
| `dexperience` | `dexpérience` | 10 | accented spelling 89 vs 10 |
| `passionnes` | `passionné` | 10 | accented spelling 6,674 vs 10 |
| `bonbonniere` | `bonbonnière` | 10 | accented spelling 218 vs 10 |
| `acharne` | `acharné` | 10 | accented spelling 1,654 vs 10 |
| `soulevement` | `soulèvement` | 10 | accented spelling 1,741 vs 10 |
| `enqueter` | `enquêter` | 10 | accented spelling 3,557 vs 10 |
| `destinees` | `destiner` | 10 | accented spelling 5,476 vs 10 |
| `karateka` | `karatéka` | 10 | accented spelling 111 vs 10 |
| `obeit` | `obéir` | 10 | accented spelling 701 vs 10 |
| `petrissage` | `pétrissage` | 10 | accented spelling 572 vs 10 |
| `cancerologue` | `cancérologue` | 10 | accented spelling 203 vs 10 |
| `gabes` | `gabès` | 10 | accented spelling 156 vs 10 |
| `impregnation` | `imprégnation` | 10 | accented spelling 495 vs 10 |
| `appater` | `appâter` | 10 | accented spelling 242 vs 10 |
| `premature` | `prématuré` | 10 | accented spelling 2,843 vs 10 |
| `perriere` | `perrière` | 10 | accented spelling 124 vs 10 |
| `genepi` | `génépi` | 10 | accented spelling 78 vs 10 |
| `commencait` | `commencer` | 10 | accented spelling 1,690 vs 10 |
| `decines` | `décines` | 10 | accented spelling 160 vs 10 |
| `achetent` | `acheter` | 10 | accented spelling 1,501 vs 10 |
| `arretant` | `arrêter` | 10 | accented spelling 350 vs 10 |
| `calamite` | `calamité` | 10 | accented spelling 589 vs 10 |
| `dalai-lama` | `dalaï-lama` | 10 | accented spelling 406 vs 10 |
| `relachez` | `relâcher` | 10 | accented spelling 342 vs 10 |
| `protegees` | `protéger` | 10 | accented spelling 2,772 vs 10 |
| `decideur` | `décideur` | 10 | accented spelling 2,482 vs 10 |
| `regularite` | `régularité` | 10 | accented spelling 2,852 vs 10 |
| `munchen` | `münchen` | 10 | accented spelling 88 vs 10 |
| `emerveiller` | `émerveiller` | 10 | accented spelling 2,562 vs 10 |
| `pinede` | `pinède` | 10 | accented spelling 731 vs 10 |
| `conquerant` | `conquérant` | 10 | accented spelling 1,178 vs 10 |
| `laius` | `laïus` | 10 | accented spelling 138 vs 10 |
| `deplaise` | `déplaire` | 10 | accented spelling 578 vs 10 |
| `petard` | `pétard` | 10 | accented spelling 861 vs 10 |
| `nouvelle-orleans` | `nouvelle-orléans` | 10 | accented spelling 858 vs 10 |
| `imperialisme` | `impérialisme` | 10 | accented spelling 1,604 vs 10 |
| `derangent` | `déranger` | 10 | accented spelling 374 vs 10 |
| `integriste` | `intégriste` | 10 | accented spelling 639 vs 10 |
| `metalique` | `métalique` | 10 | accented spelling 120 vs 10 |
| `retrouvee` | `retrouver` | 10 | accented spelling 1,591 vs 10 |
| `visiere` | `visière` | 10 | accented spelling 1,200 vs 10 |
| `dorees` | `doré` | 10 | accented spelling 1,298 vs 10 |
| `deshydratation` | `déshydratation` | 10 | accented spelling 1,837 vs 10 |
| `symetrie` | `symétrie` | 10 | accented spelling 1,449 vs 10 |
| `guines` | `guînes` | 10 | accented spelling 66 vs 10 |
| `devisser` | `dévisser` | 10 | accented spelling 1,074 vs 10 |
| `lubeck` | `lübeck` | 10 | accented spelling 162 vs 10 |
| `rabacher` | `rabâcher` | 10 | accented spelling 181 vs 10 |
| `reelles` | `réel` | 10 | accented spelling 3,753 vs 10 |
| `concus` | `concevoir` | 10 | accented spelling 5,763 vs 10 |
| `menilmontant` | `ménilmontant` | 10 | accented spelling 278 vs 10 |
| `murissement` | `mûrissement` | 10 | accented spelling 104 vs 10 |
| `larret` | `larrêt` | 10 | accented spelling 88 vs 10 |
| `reconnaitrait` | `reconnaître` | 10 | accented spelling 57 vs 10 |
| `emotionnellement` | `émotionnellement` | 10 | accented spelling 879 vs 10 |
| `methadone` | `méthadone` | 10 | accented spelling 274 vs 10 |
| `metrologie` | `métrologie` | 10 | accented spelling 673 vs 10 |
| `dinez` | `dîner` | 10 | accented spelling 63 vs 10 |
| `deborder` | `déborder` | 10 | accented spelling 4,171 vs 10 |
| `pecho` | `pécho` | 10 | accented spelling 146 vs 10 |
| `vetiver` | `vétiver` | 10 | accented spelling 220 vs 10 |
| `megabit` | `mégabit` | 10 | accented spelling 58 vs 10 |
| `dedier` | `dédier` | 10 | accented spelling 29,425 vs 10 |
| `durabilite` | `durabilité` | 10 | accented spelling 6,421 vs 10 |
| `etonnerait` | `étonner` | 10 | accented spelling 320 vs 10 |
| `daira` | `daïra` | 10 | accented spelling 156 vs 10 |
| `presentees` | `présenter` | 10 | accented spelling 4,941 vs 10 |
| `secretement` | `secrètement` | 10 | accented spelling 1,574 vs 10 |
| `vacuite` | `vacuité` | 10 | accented spelling 464 vs 10 |
| `repercussion` | `répercussion` | 10 | accented spelling 2,067 vs 10 |
| `hebreux` | `hébreu` | 10 | accented spelling 511 vs 10 |
| `al-quaida` | `al-quaïda` | 10 | accented spelling 126 vs 10 |
| `hemon` | `hémon` | 10 | accented spelling 82 vs 10 |
| `memorisation` | `mémorisation` | 10 | accented spelling 1,711 vs 10 |
| `requisition` | `réquisition` | 10 | accented spelling 1,206 vs 10 |
| `gevaudan` | `gévaudan` | 10 | accented spelling 228 vs 10 |
| `elaborez` | `élaborer` | 10 | accented spelling 136 vs 10 |
| `suroit` | `suroît` | 10 | accented spelling 76 vs 10 |
| `orfevre` | `orfèvre` | 10 | accented spelling 685 vs 10 |
| `decocher` | `décocher` | 10 | accented spelling 1,062 vs 10 |
| `congelation` | `congélation` | 10 | accented spelling 1,410 vs 10 |
| `cinetique` | `cinétique` | 10 | accented spelling 902 vs 10 |
| `michaelle` | `michaëlle` | 10 | accented spelling 90 vs 10 |
| `dage` | `dâge` | 10 | accented spelling 143 vs 10 |
| `sanhedrin` | `sanhédrin` | 10 | accented spelling 126 vs 10 |
| `warre` | `warré` | 10 | accented spelling 321 vs 10 |
| `geriatrie` | `gériatrie` | 10 | accented spelling 521 vs 10 |
| `lechage` | `léchage` | 10 | accented spelling 215 vs 10 |
| `appuyee` | `appuyer` | 10 | accented spelling 652 vs 10 |
| `enormissime` | `énormissime` | 10 | accented spelling 91 vs 10 |
| `evidez` | `évider` | 10 | accented spelling 51 vs 10 |
| `gwenael` | `gwenaël` | 10 | accented spelling 96 vs 10 |
| `momentanement` | `momentanément` | 10 | accented spelling 1,284 vs 10 |
| `agrementer` | `agrémenter` | 10 | accented spelling 5,487 vs 10 |
| `theologie` | `théologie` | 10 | accented spelling 3,051 vs 10 |
| `molinie` | `molinié` | 10 | accented spelling 58 vs 10 |
| `etonnament` | `étonnament` | 10 | accented spelling 68 vs 10 |
| `desirs` | `désir` | 10 | accented spelling 3,513 vs 10 |
| `martiniere` | `martinière` | 10 | accented spelling 401 vs 10 |
| `placee` | `placer` | 10 | accented spelling 4,232 vs 10 |
| `desactivation` | `désactivation` | 10 | accented spelling 1,295 vs 10 |
| `neophyte` | `néophyte` | 10 | accented spelling 1,229 vs 10 |
| `interieurement` | `intérieurement` | 10 | accented spelling 1,030 vs 10 |
| `orchidees` | `orchidée` | 10 | accented spelling 792 vs 10 |
| `geraud` | `géraud` | 10 | accented spelling 144 vs 10 |
| `repi` | `répi` | 10 | accented spelling 76 vs 10 |
| `etatique` | `étatique` | 10 | accented spelling 1,866 vs 10 |
| `renvoye` | `renvoyer` | 10 | accented spelling 1,540 vs 10 |
| `modeliser` | `modéliser` | 10 | accented spelling 1,502 vs 10 |
| `reglo` | `réglo` | 10 | accented spelling 139 vs 10 |
| `cetirizine` | `cétirizine` | 10 | accented spelling 52 vs 10 |
| `melodies` | `mélodie` | 10 | accented spelling 1,402 vs 10 |
| `nutrisante` | `nutrisanté` | 10 | accented spelling 52 vs 10 |
| `testee` | `tester` | 10 | accented spelling 1,416 vs 10 |
| `legat` | `légat` | 10 | accented spelling 124 vs 10 |
| `metreur` | `métreur` | 10 | accented spelling 172 vs 10 |
| `payee` | `payer` | 10 | accented spelling 1,505 vs 10 |
| `dipole` | `dipôle` | 10 | accented spelling 131 vs 10 |
| `demissionner` | `démissionner` | 10 | accented spelling 3,436 vs 10 |
| `referenceur` | `référenceur` | 10 | accented spelling 696 vs 10 |
| `zenon` | `zénon` | 10 | accented spelling 58 vs 10 |
| `menuires` | `ménuire` | 10 | accented spelling 59 vs 10 |
| `dende` | `dendé` | 10 | accented spelling 52 vs 10 |
| `detecteurs` | `détecteur` | 10 | accented spelling 1,394 vs 10 |
| `desaccord` | `désaccord` | 10 | accented spelling 3,947 vs 10 |
| `hieroglyphe` | `hiéroglyphe` | 10 | accented spelling 187 vs 10 |
| `cap-haitien` | `cap-haïtien` | 10 | accented spelling 90 vs 10 |
| `lefebure` | `lefébure` | 10 | accented spelling 82 vs 10 |
| `ecoconception` | `écoconception` | 10 | accented spelling 174 vs 10 |
| `gedeon` | `gédéon` | 10 | accented spelling 210 vs 10 |
| `competiteur` | `compétiteur` | 10 | accented spelling 1,262 vs 10 |
| `esthetisme` | `esthétisme` | 10 | accented spelling 1,754 vs 10 |
| `timeo` | `timéo` | 10 | accented spelling 86 vs 10 |
| `emotive` | `émotif` | 10 | accented spelling 179 vs 10 |
| `motivees` | `motiver` | 10 | accented spelling 543 vs 10 |
| `lucon` | `luçon` | 10 | accented spelling 204 vs 10 |
| `lorene` | `lorène` | 10 | accented spelling 66 vs 10 |
| `gregaire` | `grégaire` | 10 | accented spelling 262 vs 10 |
| `detourer` | `détourer` | 10 | accented spelling 257 vs 10 |
| `beaupreau` | `beaupréau` | 10 | accented spelling 64 vs 10 |
| `reincarnation` | `réincarnation` | 10 | accented spelling 932 vs 10 |
| `meandre` | `méandre` | 10 | accented spelling 827 vs 10 |
| `delepine` | `delépine` | 10 | accented spelling 112 vs 10 |
| `receptionner` | `réceptionner` | 10 | accented spelling 1,432 vs 10 |
| `ameliorez` | `améliorer` | 10 | accented spelling 1,094 vs 10 |
| `tesse` | `tessé` | 10 | accented spelling 66 vs 10 |
| `pedophilie` | `pédophilie` | 10 | accented spelling 1,067 vs 10 |
| `veridique` | `véridique` | 10 | accented spelling 807 vs 10 |
| `beaupre` | `beaupré` | 10 | accented spelling 176 vs 10 |
| `batons` | `bâton` | 10 | accented spelling 1,514 vs 10 |
| `presenta` | `présenter` | 10 | accented spelling 257 vs 10 |
| `medaillon` | `médaillon` | 10 | accented spelling 1,426 vs 10 |
| `teintees` | `teinter` | 10 | accented spelling 464 vs 10 |
| `troncon` | `tronçon` | 10 | accented spelling 2,609 vs 10 |
| `aglae` | `aglaé` | 10 | accented spelling 100 vs 10 |
| `definies` | `définir` | 10 | accented spelling 3,781 vs 10 |
| `develloper` | `dévelloper` | 10 | accented spelling 50 vs 10 |
| `isolee` | `isolé` | 10 | accented spelling 1,805 vs 10 |
| `dependra` | `dépendre` | 10 | accented spelling 1,553 vs 10 |
| `bacher` | `bâcher` | 10 | accented spelling 107 vs 10 |
| `debris` | `débris` | 10 | accented spelling 3,374 vs 10 |
| `degrader` | `dégrader` | 10 | accented spelling 4,809 vs 10 |
| `eloquence` | `éloquence` | 10 | accented spelling 729 vs 10 |
| `lenergie` | `lénergie` | 10 | accented spelling 166 vs 10 |
| `celest` | `célest` | 10 | accented spelling 425 vs 10 |
| `dupre` | `dupré` | 10 | accented spelling 252 vs 10 |
| `rigidite` | `rigidité` | 10 | accented spelling 2,246 vs 10 |
| `quiles` | `quilès` | 10 | accented spelling 58 vs 10 |
| `trevidic` | `trévidic` | 10 | accented spelling 130 vs 10 |
| `surelevation` | `surélévation` | 10 | accented spelling 388 vs 10 |
| `jeux-video` | `jeux-vidéo` | 10 | accented spelling 389 vs 10 |
| `scenarios` | `scénario` | 10 | accented spelling 2,983 vs 10 |
| `hexadecimal` | `hexadécimal` | 10 | accented spelling 394 vs 10 |
| `inedits` | `inédit` | 10 | accented spelling 1,870 vs 10 |
| `desertion` | `désertion` | 10 | accented spelling 284 vs 10 |
| `mefiez` | `méfier` | 10 | accented spelling 384 vs 10 |
| `incapacite` | `incapacité` | 10 | accented spelling 6,409 vs 10 |
| `aeromodelisme` | `aéromodélisme` | 10 | accented spelling 210 vs 10 |
| `epreuvage` | `épreuvage` | 10 | accented spelling 58 vs 10 |
| `senechal` | `sénéchal` | 10 | accented spelling 263 vs 10 |
| `precarite` | `précarité` | 10 | accented spelling 4,377 vs 10 |
| `ecoresponsable` | `écoresponsable` | 10 | accented spelling 650 vs 10 |
| `decompression` | `décompression` | 10 | accented spelling 741 vs 10 |
| `kinesiologie` | `kinésiologie` | 10 | accented spelling 413 vs 10 |
| `pratiquee` | `pratiquer` | 10 | accented spelling 1,536 vs 10 |
| `maido` | `maïdo` | 10 | accented spelling 94 vs 10 |
| `pret-a-porter` | `prêt-à-porter` | 10 | accented spelling 2,673 vs 10 |
| `receptive` | `réceptif` | 10 | accented spelling 172 vs 10 |
| `labruguiere` | `labruguière` | 10 | accented spelling 52 vs 10 |
| `emigration` | `émigration` | 10 | accented spelling 1,072 vs 10 |
| `bonzai` | `bonzaï` | 10 | accented spelling 50 vs 10 |
| `numerotation` | `numérotation` | 10 | accented spelling 1,369 vs 10 |
| `blackliste` | `blacklisté` | 10 | accented spelling 86 vs 10 |
| `prevues` | `prévoir` | 10 | accented spelling 10,095 vs 10 |
| `astarte` | `astarté` | 10 | accented spelling 51 vs 10 |
| `saint-felix` | `saint-félix` | 10 | accented spelling 60 vs 10 |
| `chateaulin` | `châteaulin` | 10 | accented spelling 82 vs 10 |
| `promethee` | `prométhée` | 10 | accented spelling 288 vs 10 |
| `delegations` | `délégation` | 10 | accented spelling 1,144 vs 10 |
| `aventuriere` | `aventurier` | 10 | accented spelling 207 vs 10 |
| `subsequent` | `subséquent` | 10 | accented spelling 425 vs 10 |
| `celibataires` | `célibataire` | 10 | accented spelling 4,311 vs 10 |
| `remediation` | `remédiation` | 10 | accented spelling 445 vs 10 |
| `suivi-evaluation` | `suivi-évaluation` | 10 | accented spelling 101 vs 10 |
| `ecoleplus` | `écoleplus` | 10 | accented spelling 58 vs 10 |
| `aesio` | `aésio` | 10 | accented spelling 52 vs 10 |
| `perimetres` | `périmètre` | 10 | accented spelling 374 vs 10 |
| `represailles` | `représailles` | 10 | accented spelling 1,852 vs 10 |
| `escortes` | `escorter` | 10 | accented spelling 90 vs 10 |
| `prepuce` | `prépuce` | 10 | accented spelling 171 vs 10 |
| `feminite` | `féminité` | 9 | accented spelling 2,681 vs 9 |
| `chondroitine` | `chondroïtine` | 9 | accented spelling 248 vs 9 |
| `personalite` | `personalité` | 9 | accented spelling 100 vs 9 |
| `frolement` | `frôlement` | 9 | accented spelling 71 vs 9 |
| `decrite` | `décrire` | 9 | accented spelling 1,778 vs 9 |
| `decliner` | `décliner` | 9 | accented spelling 8,822 vs 9 |
| `belves` | `belvès` | 9 | accented spelling 82 vs 9 |
| `baleze` | `balèze` | 9 | accented spelling 198 vs 9 |
| `variees` | `varié` | 9 | accented spelling 3,965 vs 9 |
| `temoignent` | `témoigner` | 9 | accented spelling 2,444 vs 9 |
| `revee` | `rêver` | 9 | accented spelling 642 vs 9 |
| `delimitation` | `délimitation` | 9 | accented spelling 900 vs 9 |
| `equeutez` | `équeuter` | 9 | accented spelling 87 vs 9 |
| `apercue` | `apercevoir` | 9 | accented spelling 357 vs 9 |
| `hypothetique` | `hypothétique` | 9 | accented spelling 1,527 vs 9 |
| `a-coup` | `à-coup` | 9 | accented spelling 117 vs 9 |
| `completent` | `compléter` | 9 | accented spelling 1,498 vs 9 |
| `decoule` | `découler` | 9 | accented spelling 1,611 vs 9 |
| `concoivent` | `concevoir` | 9 | accented spelling 343 vs 9 |
| `elles-memes` | `elles-mêmes` | 9 | accented spelling 4,240 vs 9 |
| `dechiffrer` | `déchiffrer` | 9 | accented spelling 1,361 vs 9 |
| `traitresse` | `traître` | 9 | accented spelling 45 vs 9 |
| `secur` | `sécur` | 9 | accented spelling 87 vs 9 |
| `abandonnees` | `abandonner` | 9 | accented spelling 612 vs 9 |
| `secession` | `sécession` | 9 | accented spelling 966 vs 9 |
| `imposees` | `imposer` | 9 | accented spelling 1,893 vs 9 |
| `enregistree` | `enregistrer` | 9 | accented spelling 3,257 vs 9 |
| `categorique` | `catégorique` | 9 | accented spelling 875 vs 9 |
| `emirati` | `émirati` | 9 | accented spelling 126 vs 9 |
| `buchettes` | `bûchette` | 9 | accented spelling 47 vs 9 |
| `decourager` | `décourager` | 9 | accented spelling 3,070 vs 9 |
| `diarrhee` | `diarrhée` | 9 | accented spelling 3,077 vs 9 |
| `treguier` | `tréguier` | 9 | accented spelling 184 vs 9 |
| `preavi` | `préavi` | 9 | accented spelling 2,725 vs 9 |
| `illimitee` | `illimité` | 9 | accented spelling 1,379 vs 9 |
| `faineant` | `fainéant` | 9 | accented spelling 648 vs 9 |
| `emmenagement` | `emménagement` | 9 | accented spelling 541 vs 9 |
| `medico-psychologique` | `médico-psychologique` | 9 | accented spelling 275 vs 9 |
| `rougeatre` | `rougeâtre` | 9 | accented spelling 561 vs 9 |
| `coignieres` | `coignières` | 9 | accented spelling 88 vs 9 |
| `dostoievski` | `dostoïevski` | 9 | accented spelling 336 vs 9 |
| `automatise` | `automatiser` | 9 | accented spelling 1,553 vs 9 |
| `homosexualite` | `homosexualité` | 9 | accented spelling 2,819 vs 9 |
| `desirons` | `désirer` | 9 | accented spelling 376 vs 9 |
| `concede` | `concéder` | 9 | accented spelling 1,042 vs 9 |
| `indecis` | `indécis` | 9 | accented spelling 1,272 vs 9 |
| `reinitialisation` | `réinitialisation` | 9 | accented spelling 1,149 vs 9 |
| `previsible` | `prévisible` | 9 | accented spelling 3,283 vs 9 |
| `machiavelique` | `machiavélique` | 9 | accented spelling 574 vs 9 |
| `genot` | `génot` | 9 | accented spelling 62 vs 9 |
| `defendant` | `défendre` | 9 | accented spelling 592 vs 9 |
| `negligence` | `négligence` | 9 | accented spelling 2,552 vs 9 |
| `velodrome` | `vélodrome` | 9 | accented spelling 1,028 vs 9 |
| `comedies` | `comédie` | 9 | accented spelling 860 vs 9 |
| `celimene` | `célimène` | 9 | accented spelling 112 vs 9 |
| `bousse` | `boussé` | 9 | accented spelling 82 vs 9 |
| `abordee` | `aborder` | 9 | accented spelling 682 vs 9 |
| `energiquement` | `énergiquement` | 9 | accented spelling 1,114 vs 9 |
| `elaguer` | `élaguer` | 9 | accented spelling 414 vs 9 |
| `gouterez` | `goûter` | 9 | accented spelling 70 vs 9 |
| `belle-ile-en-mer` | `belle-île-en-mer` | 9 | accented spelling 66 vs 9 |
| `proliferation` | `prolifération` | 9 | accented spelling 2,718 vs 9 |
| `rechaud` | `réchaud` | 9 | accented spelling 695 vs 9 |
| `moderee` | `modéré` | 9 | accented spelling 1,689 vs 9 |
| `reactiver` | `réactiver` | 9 | accented spelling 1,521 vs 9 |
| `meriterait` | `mériter` | 9 | accented spelling 625 vs 9 |
| `maturite` | `maturité` | 9 | accented spelling 6,639 vs 9 |
| `videophone` | `vidéophone` | 9 | accented spelling 120 vs 9 |
| `prevalence` | `prévalence` | 9 | accented spelling 1,526 vs 9 |
| `aerodynamique` | `aérodynamique` | 9 | accented spelling 1,157 vs 9 |
| `lyceenne` | `lycéenne` | 9 | accented spelling 1,272 vs 9 |
| `reali` | `réali` | 9 | accented spelling 45 vs 9 |
| `dominee` | `dominer` | 9 | accented spelling 795 vs 9 |
| `venerable` | `vénérable` | 9 | accented spelling 1,354 vs 9 |
| `boel` | `boël` | 9 | accented spelling 46 vs 9 |
| `echalotes` | `échalote` | 9 | accented spelling 1,176 vs 9 |
| `cassee` | `casser` | 9 | accented spelling 1,083 vs 9 |
| `mefiance` | `méfiance` | 9 | accented spelling 2,240 vs 9 |
| `flanant` | `flâner` | 9 | accented spelling 114 vs 9 |
| `deverrouiller` | `déverrouiller` | 9 | accented spelling 1,971 vs 9 |
| `trophe` | `trophé` | 9 | accented spelling 50 vs 9 |
| `preferentiel` | `préférentiel` | 9 | accented spelling 2,196 vs 9 |
| `plesse` | `plessé` | 9 | accented spelling 69 vs 9 |
| `preco` | `préco` | 9 | accented spelling 122 vs 9 |
| `tatonner` | `tâtonner` | 9 | accented spelling 221 vs 9 |
| `egoutte` | `égoutter` | 9 | accented spelling 267 vs 9 |
| `recuperable` | `récupérable` | 9 | accented spelling 534 vs 9 |
| `crealine` | `créaline` | 9 | accented spelling 80 vs 9 |
| `deforme` | `déformer` | 9 | accented spelling 518 vs 9 |
| `ancone` | `ancône` | 9 | accented spelling 96 vs 9 |
| `epistaxis` | `épistaxis` | 9 | accented spelling 60 vs 9 |
| `chateau-gontier` | `château-gontier` | 9 | accented spelling 110 vs 9 |
| `coupee` | `couper` | 9 | accented spelling 2,079 vs 9 |
| `en-tete` | `en-tête` | 9 | accented spelling 2,370 vs 9 |
| `saint-saens` | `saint-saëns` | 9 | accented spelling 140 vs 9 |
| `henin-beaumont` | `hénin-beaumont` | 9 | accented spelling 352 vs 9 |
| `renouvelement` | `renouvèlement` | 9 | accented spelling 72 vs 9 |
| `ecrivent` | `écrire` | 9 | accented spelling 1,209 vs 9 |
| `dut#Mayc` | `devoir` | 9 | accented spelling 170 vs 9 |
| `cotoyant` | `côtoyer` | 9 | accented spelling 101 vs 9 |
| `vulgarite` | `vulgarité` | 9 | accented spelling 716 vs 9 |
| `melangeant` | `mélanger` | 9 | accented spelling 2,037 vs 9 |
| `erudition` | `érudition` | 9 | accented spelling 692 vs 9 |
| `seralini` | `séralini` | 9 | accented spelling 142 vs 9 |
| `possibilites` | `possibilité` | 9 | accented spelling 13,574 vs 9 |
| `eclatement` | `éclatement` | 9 | accented spelling 1,647 vs 9 |
| `regularisation` | `régularisation` | 9 | accented spelling 2,306 vs 9 |
| `eponger` | `éponger` | 9 | accented spelling 885 vs 9 |
| `destocker` | `déstocker` | 9 | accented spelling 96 vs 9 |
| `serail` | `sérail` | 9 | accented spelling 347 vs 9 |
| `repechage` | `repêchage` | 9 | accented spelling 674 vs 9 |
| `veritables` | `véritable` | 9 | accented spelling 5,301 vs 9 |
| `preparant` | `préparer` | 9 | accented spelling 1,007 vs 9 |
| `petrir` | `pétrir` | 9 | accented spelling 1,925 vs 9 |
| `villers-cotterets` | `villers-cotterêts` | 9 | accented spelling 92 vs 9 |
| `theoreme` | `théorème` | 9 | accented spelling 1,218 vs 9 |
| `bere` | `béré` | 9 | accented spelling 46 vs 9 |
| `dolle` | `dollé` | 9 | accented spelling 80 vs 9 |
| `depourvu` | `dépourvu` | 9 | accented spelling 3,641 vs 9 |
| `chereau` | `chéreau` | 9 | accented spelling 220 vs 9 |
| `besseges` | `bessèges` | 9 | accented spelling 90 vs 9 |
| `acetone` | `acétone` | 9 | accented spelling 429 vs 9 |
| `tisseo` | `tisséo` | 9 | accented spelling 98 vs 9 |
| `cinemascope` | `cinémascope` | 9 | accented spelling 80 vs 9 |
| `etourneaux` | `étourneal` | 9 | accented spelling 72 vs 9 |
| `routieres` | `routier` | 9 | accented spelling 831 vs 9 |
| `defier` | `défier` | 9 | accented spelling 3,909 vs 9 |
| `surrealiste` | `surréaliste` | 9 | accented spelling 1,828 vs 9 |
| `gecamines` | `gécamines` | 9 | accented spelling 68 vs 9 |
| `posees` | `poser` | 9 | accented spelling 3,232 vs 9 |
| `thorigne` | `thorigné` | 9 | accented spelling 90 vs 9 |
| `imperative` | `impératif` | 9 | accented spelling 384 vs 9 |
| `epater` | `épater` | 9 | accented spelling 1,520 vs 9 |
| `eliminatoire` | `éliminatoire` | 9 | accented spelling 1,182 vs 9 |
| `humilite` | `humilité` | 9 | accented spelling 3,259 vs 9 |
| `replonge` | `replonger` | 9 | accented spelling 117 vs 9 |
| `leser` | `léser` | 9 | accented spelling 537 vs 9 |
| `degroupage` | `dégroupage` | 9 | accented spelling 398 vs 9 |
| `haissent` | `haïr` | 9 | accented spelling 148 vs 9 |
| `decris` | `décrire` | 9 | accented spelling 439 vs 9 |
| `legaux` | `légal` | 9 | accented spelling 1,634 vs 9 |
| `agreee` | `agréer` | 9 | accented spelling 1,251 vs 9 |
| `laureate` | `lauréate` | 9 | accented spelling 1,533 vs 9 |
| `desireux` | `désireux` | 9 | accented spelling 5,166 vs 9 |
| `benoitement` | `benoîtement` | 9 | accented spelling 56 vs 9 |
| `danael` | `danaël` | 9 | accented spelling 164 vs 9 |
| `jonquiere` | `jonquière` | 9 | accented spelling 456 vs 9 |
| `zezette` | `zézette` | 9 | accented spelling 626 vs 9 |
| `obstetrique` | `obstétrique` | 9 | accented spelling 618 vs 9 |
| `gynecologie` | `gynécologie` | 9 | accented spelling 736 vs 9 |
| `naives` | `naïf` | 9 | accented spelling 152 vs 9 |
| `argeles-sur-mer` | `argelès-sur-mer` | 9 | accented spelling 222 vs 9 |
| `heraud` | `héraud` | 9 | accented spelling 46 vs 9 |
| `resolus` | `résoudre` | 9 | accented spelling 818 vs 9 |
| `cesarienne` | `césarienne` | 9 | accented spelling 1,218 vs 9 |
| `machicouli` | `mâchicouli` | 9 | accented spelling 45 vs 9 |
| `reveillent` | `réveiller` | 9 | accented spelling 174 vs 9 |
| `ebouillanter` | `ébouillanter` | 9 | accented spelling 189 vs 9 |
| `petales` | `pétale` | 9 | accented spelling 1,669 vs 9 |
| `saintete` | `sainteté` | 9 | accented spelling 1,751 vs 9 |
| `monetiser` | `monétiser` | 9 | accented spelling 859 vs 9 |
| `tragedie` | `tragédie` | 9 | accented spelling 4,753 vs 9 |
| `deballer` | `déballer` | 9 | accented spelling 891 vs 9 |
| `eclipser` | `éclipser` | 9 | accented spelling 618 vs 9 |
| `reciprocite` | `réciprocité` | 9 | accented spelling 1,068 vs 9 |
| `alopecie` | `alopécie` | 9 | accented spelling 425 vs 9 |
| `epaves` | `épave` | 9 | accented spelling 430 vs 9 |
| `baties` | `bâtir` | 9 | accented spelling 300 vs 9 |
| `andrezieux` | `andrézieux` | 9 | accented spelling 66 vs 9 |
| `electro-acoustique` | `électro-acoustique` | 9 | accented spelling 181 vs 9 |
| `percue` | `percevoir` | 9 | accented spelling 1,540 vs 9 |
| `delair` | `délair` | 9 | accented spelling 51 vs 9 |
| `verificateur` | `vérificateur` | 9 | accented spelling 936 vs 9 |
| `beneficient` | `bénéficier` | 9 | accented spelling 5,650 vs 9 |
| `reouvrir` | `réouvrir` | 9 | accented spelling 314 vs 9 |
| `gerez` | `gérer` | 9 | accented spelling 1,795 vs 9 |
| `mereau` | `méreau` | 9 | accented spelling 176 vs 9 |
| `achetee` | `acheter` | 9 | accented spelling 1,637 vs 9 |
| `acheterais` | `acheter` | 9 | accented spelling 136 vs 9 |
| `presentons` | `présenter` | 9 | accented spelling 1,794 vs 9 |
| `saint-remy-de-provence` | `saint-rémy-de-provence` | 9 | accented spelling 136 vs 9 |
| `autorisees` | `autoriser` | 9 | accented spelling 2,140 vs 9 |
| `teles` | `télé` | 9 | accented spelling 322 vs 9 |

### Dropped by 2+ flags: random sample of 50 of 905 in the window

| rank | lemma | flags |
|---:|---|---|
| 49517 | `sahoo` | diversity: in 2 documents, 0.02 of the 89 occurrences' random spread (threshold 0.3); propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 49559 | `wrong` | foreign: wordfreq zipf en 5.4 vs fr 3.0; propn_band: capitalised in 39% of running text |
| 49789 | `playing` | foreign: wordfreq zipf en 5.4 vs fr 2.7; propn_band: capitalised in 28% of running text |
| 49824 | `soixante-dix-neuvième` | citation: spelling written 0 times as a word, against 88 occurrences; shape: hyphenated |
| 50202 | `broke` | foreign: wordfreq zipf en 4.8 vs fr 2.5; propn_band: capitalised in 67% of running text |
| 50254 | `efficiency` | foreign: wordfreq zipf en 4.4 vs fr 2.1; propn_band: capitalised in 61% of running text |
| 50409 | `silly` | foreign: wordfreq zipf en 4.4 vs fr 2.4; propn_band: capitalised in 86% of running text |
| 50809 | `accounting` | foreign: wordfreq zipf en 4.3 vs fr 2.1; propn_band: capitalised in 85% of running text |
| 51047 | `presse-citron` | shape: hyphenated; propn_band: capitalised in 74% of running text |
| 51117 | `top-case` | foreign: wordfreq zipf en 5.3 vs fr 4.1; shape: hyphenated |
| 51146 | `almost` | foreign: wordfreq zipf en 5.4 vs fr 2.7; propn_band: capitalised in 75% of running text |
| 51268 | `goods` | foreign: wordfreq zipf en 4.6 vs fr 2.4; propn_band: capitalised in 83% of running text |
| 51495 | `amlodipine` | diversity: in 20 documents, 0.24 of the 82 occurrences' random spread (threshold 0.3); propn_band: capitalised in 53% of running text |
| 51560 | `closed` | foreign: wordfreq zipf en 4.9 vs fr 2.5; propn_band: capitalised in 44% of running text |
| 51835 | `anchor` | foreign: wordfreq zipf en 4.0 vs fr 2.2; propn_band: capitalised in 79% of running text |
| 52295 | `gearbox` | foreign: wordfreq zipf en 3.2 vs fr 1.6; propn_band: capitalised in 70% of running text |
| 52419 | `producer` | foreign: wordfreq zipf en 4.4 vs fr 2.2; propn_band: capitalised in 65% of running text |
| 52908 | `bedroom` | foreign: wordfreq zipf en 4.5 vs fr 2.5; propn_band: capitalised in 65% of running text |
| 53220 | `swimming` | foreign: wordfreq zipf en 4.4 vs fr 2.2; propn_band: capitalised in 74% of running text |
| 53359 | `cruelty` | foreign: wordfreq zipf en 3.8 vs fr 2.0; propn_band: capitalised in 40% of running text |
| 53801 | `fluid` | foreign: wordfreq zipf en 4.2 vs fr 2.4; propn_band: capitalised in 83% of running text |
| 54134 | `crafts` | foreign: wordfreq zipf en 3.7 vs fr 2.2; propn_band: capitalised in 50% of running text |
| 54337 | `playground` | foreign: wordfreq zipf en 3.8 vs fr 2.2; propn_band: capitalised in 61% of running text |
| 54673 | `letren` | diversity: in 19 documents, 0.26 of the 74 occurrences' random spread (threshold 0.3); propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 54773 | `pw` | shape: length 2; propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 54988 | `emergent` | foreign: wordfreq zipf en 3.1 vs fr 1.9; propn_band: capitalised in 72% of running text |
| 55202 | `seae` | diversity: in 16 documents, 0.22 of the 73 occurrences' random spread (threshold 0.3); propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 55821 | `cefpodoxime` | diversity: in 6 documents, 0.08 of the 71 occurrences' random spread (threshold 0.3); propn_band: capitalised in 36% of running text |
| 55923 | `gz` | shape: length 2; propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 56267 | `colorful` | foreign: wordfreq zipf en 3.8 vs fr 1.8; propn_band: capitalised in 69% of running text |
| 57060 | `titres-service` | citation: spelling written 0 times as a word, against 69 occurrences; shape: hyphenated |
| 57899 | `pest` | foreign: wordfreq zipf en 3.6 vs fr 2.4; propn_band: capitalised in 85% of running text |
| 57951 | `sgss` | diversity: in 12 documents, 0.18 of the 67 occurrences' random spread (threshold 0.3); propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 58016 | `worm` | foreign: wordfreq zipf en 3.8 vs fr 2.4; propn_band: capitalised in 74% of running text |
| 59128 | `drugs` | foreign: wordfreq zipf en 4.8 vs fr 2.6; propn_band: capitalised in 55% of running text |
| 60750 | `demi-journé` | citation: spelling written 0 times as a word, against 61 occurrences; shape: hyphenated |
| 60829 | `grammar` | foreign: wordfreq zipf en 4.2 vs fr 2.8; propn_band: capitalised in 75% of running text |
| 61133 | `until` | foreign: wordfreq zipf en 5.6 vs fr 2.8; propn_band: capitalised in 58% of running text |
| 61696 | `teaching` | foreign: wordfreq zipf en 4.7 vs fr 2.4; propn_band: capitalised in 74% of running text |
| 61829 | `calculator` | foreign: wordfreq zipf en 3.6 vs fr 1.7; propn_band: capitalised in 86% of running text |
| 62568 | `glasses` | foreign: wordfreq zipf en 4.3 vs fr 2.1; propn_band: capitalised in 67% of running text |
| 63093 | `contre-sen` | citation: spelling written 0 times as a word, against 57 occurrences; shape: hyphenated |
| 63114 | `docking` | foreign: wordfreq zipf en 3.3 vs fr 1.5; propn_band: capitalised in 59% of running text |
| 63555 | `weird` | foreign: wordfreq zipf en 4.8 vs fr 2.9; propn_band: capitalised in 73% of running text |
| 64411 | `dmdts` | diversity: in 4 documents, 0.07 of the 55 occurrences' random spread (threshold 0.3); propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 64494 | `gastro-résistant` | diversity: in 11 documents, 0.20 of the 55 occurrences' random spread (threshold 0.3); shape: hyphenated |
| 64552 | `jiu-jitsu` | shape: hyphenated; propn_band: capitalised in 51% of running text |
| 64847 | `vaires-sur-marne` | diversity: in 15 documents, 0.27 of the 55 occurrences' random spread (threshold 0.3); shape: hyphenated |
| 65093 | `facilities` | foreign: wordfreq zipf en 4.7 vs fr 2.1; propn_band: capitalised in 82% of running text |
| 65156 | `hover` | foreign: wordfreq zipf en 3.3 vs fr 2.0; propn_band: capitalised in 64% of running text |

### Single flag, not yet reviewed: 10,792 (kept until reviewed)

| rank | lemma | flag |
|---:|---|---|
| 37 | `cinquantième` | citation: spelling written 197 times as a word, against 1,030,064 occurrences |
| 76 | `an` | foreign: wordfreq zipf en 6.5 vs fr 5.4 |
| 81 | `tu` | diversity: in 63,556 documents, 0.26 of the 283,496 occurrences' random spread (threshold 0.3) |
| 92 | `centième` | citation: spelling written 339 times as a word, against 256,235 occurrences |
| 176 | `détail` | diversity: in 35,903 documents, 0.26 of the 148,908 occurrences' random spread (threshold 0.3) |
| 386 | `chercher` | shape: reduplication |
| 432 | `cv` | diversity: in 5,707 documents, 0.08 of the 74,056 occurrences' random spread (threshold 0.3) |
| 460 | `en détail` | diversity: in 4,187 documents, 0.06 of the 69,196 occurrences' random spread (threshold 0.3) |
| 475 | `celui-ci` | shape: hyphenated |
| 556 | `vingt-cinq` | shape: hyphenated |
| 589 | `peut-être` | shape: hyphenated |
| 595 | `dix-huit` | shape: hyphenated |
| 619 | `but` | foreign: wordfreq zipf en 6.6 vs fr 5.3 |
| 660 | `vingt-quatre` | shape: hyphenated |
| 661 | `d` | diversity: in 12,905 documents, 0.26 of the 50,618 occurrences' random spread (threshold 0.3); propn_band: capitalised in 40% of running text |
| 718 | `the` | foreign: wordfreq zipf en 7.7 vs fr 5.3; propn_band: capitalised in 42% of running text |
| 741 | `or` | foreign: wordfreq zipf en 6.5 vs fr 5.3 |
| 768 | `dix-sept` | shape: hyphenated |
| 910 | `dix-neuf` | shape: hyphenated |
| 924 | `vingt-deux` | shape: hyphenated |
| 934 | `rendez-vous` | shape: hyphenated |
| 1002 | `x` | propn_band: capitalised in 29% of running text |
| 1007 | `jean` | propn_band: capitalised in 72% of running text |
| 1033 | `vingt-trois` | shape: hyphenated |
| 1038 | `support` | foreign: wordfreq zipf en 5.5 vs fr 4.3 |
| 1079 | `facebook` | propn_band: capitalised in 82% of running text |
| 1102 | `of` | foreign: wordfreq zipf en 7.4 vs fr 5.2 |
| 1104 | `suisse` | propn_band: capitalised in 57% of running text |
| 1149 | `s` | propn_band: capitalised in 25% of running text |
| 1201 | `vingt-huit` | shape: hyphenated |
| 1204 | `vingt-six` | shape: hyphenated |
| 1247 | `vingt-sept` | shape: hyphenated |
| 1258 | `ci-dessous` | shape: hyphenated |
| 1262 | `concasseur` | diversity: in 1,824 documents, 0.07 of the 28,150 occurrences' random spread (threshold 0.3) |
| 1373 | `iphone` | propn_band: capitalised in 85% of running text |
| 1396 | `quatre-vingts` | shape: hyphenated |
| 1427 | `vingt-neuf` | shape: hyphenated |
| 1434 | `pro` | propn_band: capitalised in 49% of running text |
| 1459 | `four` | foreign: wordfreq zipf en 5.5 vs fr 4.3 |
| 1461 | `in` | foreign: wordfreq zipf en 7.3 vs fr 5.2 |
| 1542 | `i` | foreign: wordfreq zipf en 7.1 vs fr 5.3; propn_band: capitalised in 58% of running text |
| 1554 | `week-end` | shape: hyphenated |
| 1635 | `soixante-dix` | shape: hyphenated |
| 1668 | `orange` | propn_band: capitalised in 29% of running text |
| 1719 | `ii` | propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 1757 | `lui-même` | shape: hyphenated |
| 1777 | `quatre-vingt-dix` | shape: hyphenated |
| 1780 | `l` | propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 1802 | `lot` | foreign: wordfreq zipf en 5.6 vs fr 4.4 |
| 1818 | `twitter` | propn_band: capitalised in 79% of running text |
| 1839 | `trente-cinq` | shape: hyphenated |
| 1860 | `au-delà` | shape: hyphenated |
| 1883 | `multiple` | foreign: wordfreq zipf en 4.9 vs fr 3.6 |
| 1903 | `citation` | diversity: in 5,034 documents, 0.29 of the 17,333 occurrences' random spread (threshold 0.3) |
| 1961 | `and` | foreign: wordfreq zipf en 7.4 vs fr 5.0 |
| 1971 | `quarante-cinq` | shape: hyphenated |
| 1994 | `maroc` | propn_band: capitalised in 88% of running text |
| 2036 | `broyeur` | diversity: in 2,020 documents, 0.13 of the 16,016 occurrences' random spread (threshold 0.3) |
| 2080 | `après-midi` | shape: hyphenated |
| 2081 | `bien-être` | shape: hyphenated |
| 2143 | `ben` | propn_band: capitalised in 40% of running text |
| 2147 | `troiième` | citation: spelling written 0 times as a word, against 15,058 occurrences |
| 2261 | `bordeaux` | propn_band: capitalised in 89% of running text |
| 2289 | `v` | propn_band: capitalised in 71% of running text |
| 2308 | `e-mail` | shape: hyphenated |
| 2319 | `hotel` | foreign: wordfreq zipf en 5.0 vs fr 3.9; propn_band: capitalised in 40% of running text |
| 2347 | `master` | propn_band: capitalised in 48% of running text |
| 2356 | `pdf` | propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 2363 | `au-dessus` | shape: hyphenated |
| 2377 | `business` | foreign: wordfreq zipf en 5.6 vs fr 4.4; propn_band: capitalised in 39% of running text |
| 2385 | `look` | foreign: wordfreq zipf en 5.8 vs fr 4.1 |
| 2400 | `st` | propn_band: capitalised in 79% of running text |
| 2410 | `toulouse` | propn_band: capitalised in 90% of running text |
| 2416 | `usb` | propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 2505 | `ci-dessus` | shape: hyphenated |
| 2548 | `ue` | propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 2550 | `inde` | propn_band: capitalised in 86% of running text |
| 2561 | `no` | foreign: wordfreq zipf en 6.3 vs fr 4.8 |
| 2601 | `to` | foreign: wordfreq zipf en 7.4 vs fr 4.9 |
| 2604 | `by` | foreign: wordfreq zipf en 6.7 vs fr 4.5 |
| 2658 | `casino` | diversity: in 3,362 documents, 0.30 of the 11,446 occurrences' random spread (threshold 0.3); propn_band: capitalised in 25% of running text |
| 2662 | `paragraphe` | diversity: in 3,088 documents, 0.27 of the 11,428 occurrences' random spread (threshold 0.3) |
| 2670 | `led` | foreign: wordfreq zipf en 5.1 vs fr 3.8; propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 2673 | `mac` | propn_band: capitalised in 86% of running text |
| 2674 | `olivier` | propn_band: capitalised in 74% of running text |
| 2689 | `trente-deux` | shape: hyphenated |
| 2733 | `dvd` | propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 2766 | `o` | propn_band: capitalised in 25% of running text |
| 2775 | `villa` | propn_band: capitalised in 22% of running text |
| 2781 | `savoir-faire` | shape: hyphenated |
| 2795 | `us` | foreign: wordfreq zipf en 6.0 vs fr 4.7; propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 2834 | `max` | propn_band: capitalised in 40% of running text |
| 2842 | `live` | foreign: wordfreq zipf en 5.5 vs fr 4.5; propn_band: capitalised in 28% of running text |
| 2847 | `soixante-quinze` | shape: hyphenated |
| 2862 | `sommaire` | propn_band: capitalised in 24% of running text |
| 2866 | `flash` | propn_band: capitalised in 35% of running text |
| 2871 | `iii` | propn_band: proper noun with no case evidence (all-capitals or sentence-initial) |
| 2883 | `new` | foreign: wordfreq zipf en 6.2 vs fr 5.0; propn_band: capitalised in 76% of running text |
| 2888 | `express` | propn_band: capitalised in 40% of running text |
| 2980 | `youtube` | propn_band: capitalised in 83% of running text |

_10,692 more in the flags sidecar._

Reviewed decisions applied in the window: 0 (keep 0, drop 0); review merges: 0.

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

