# Review report: de (full)

- Ranking score: `frequency`; 137,808 candidate lemmas ranked.
- Tokens counted: 452,606,888 in 1,427,093 documents, 274 shards, 100 dispersion parts.
- Lemma release: `honeyeater_lemma_de` 1.21.0 (sha256 `c8ff353945f059b8`); fallback `spacy-list`, units on; honeyeater `7a13c663ac3b`.

## Corpus and hygiene

| source | shards | documents | lines kept | tokens | dropped by hygiene |
|---|---|---|---|---|---|
| hplt-v2-de-deep | 102 | 524,285 | 7,329,833 | 165,806,441 | alpha 132,824, exact_dup 488,154, gap 237,300, langid 377,319, length 1,429,662, near_dup 92,908 |
| hplt-v2-de | 170 | 887,011 | 11,955,050 | 280,652,865 | alpha 228,346, exact_dup 845,733, gap 399,834, langid 618,332, length 2,396,507, near_dup 145,589 |
| tatoeba-deu | 2 | 15,797 | 784,873 | 6,147,582 | alpha 35, exact_dup 10, gap 407, length 1,176, near_dup 3,330 |

Japanese-style host tokens (an ending that took its host's lemma): 0. Occurrences not counted (punctuation, a lemma failing the language pattern): 7,175,100. Sentences: 38,269,209.

## Units

Counted occurrences by kind: compound 3,428,060 (0.76%), compound1 43,516,649 (9.61%), construction 5,709,845 (1.26%), phrase 5,691,940 (1.26%), word 394,260,394 (87.11%). A compound replaces its member words (a compound is a word); a phrase or construction counts next to its member words.

| unit type | distinct headwords found | occurrences found |
|---|---|---|
| compound | 861,790 | 48,331,545 |
| construction | 15 | 5,724,133 |
| phrase | 2,055 | 5,697,398 |

### Top compound units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `damit` | 399,169 | 262,134 | 107 |
| `dabei` | 354,758 | 244,626 | 117 |
| `dazu` | 281,565 | 198,423 | 144 |
| `natürlich` | 255,050 | 167,750 | 156 |
| `dafür` | 194,191 | 146,069 | 209 |
| `Möglichkeit` | 181,911 | 133,429 | 223 |
| `kostenlos` | 165,171 | 89,505 | 246 |
| `anbieten` | 160,569 | 117,359 | 250 |
| `darauf` | 159,747 | 121,342 | 252 |
| `persönlich` | 151,234 | 106,582 | 263 |
| `unterstützen` | 136,436 | 98,916 | 279 |
| `zusätzlich` | 134,371 | 100,820 | 288 |
| `davon` | 133,231 | 103,423 | 300 |
| `darüber` | 131,149 | 103,116 | 306 |
| `sich freuen` | 123,738 | 96,579 | 701 |
| `Erfahrung` | 122,024 | 89,470 | 316 |
| `sich befinden` | 116,907 | 83,389 | 346 |
| `Verfügung` | 116,746 | 90,676 | 339 |
| `stattfinden` | 113,579 | 82,702 | 352 |
| `unterschiedlich` | 111,261 | 85,953 | 362 |
| `Mitarbeiter` | 110,121 | 62,422 | 354 |
| `international` | 106,457 | 69,117 | 332 |
| `Entwicklung` | 105,484 | 71,903 | 379 |
| `bearbeiten` | 99,356 | 32,226 | 405 |
| `Leistung` | 98,752 | 61,763 | 404 |

### Top construction units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `werden + Partizip II` | 3,498,138 | 897,280 | 14 |
| `sein + Partizip II` | 608,886 | 361,465 | 82 |
| `um … zu + Infinitiv` | 582,427 | 326,373 | 87 |
| `lassen + Infinitiv` | 362,339 | 237,815 | 116 |
| `würde + Infinitiv` | 205,626 | 121,792 | 197 |
| `werden + Infinitiv` | 193,059 | 123,125 | 212 |
| `sein + zu + Infinitiv` | 185,145 | 138,732 | 225 |
| `ohne … zu + Infinitiv` | 25,009 | 22,348 | 1732 |
| `Modalverb + Infinitiv Perfekt` | 23,055 | 19,808 | 1814 |
| `gehen + Infinitiv` | 17,578 | 15,245 | 2570 |
| `haben … zu + Infinitiv` | 9,869 | 9,336 | 3769 |
| `werden + Infinitiv Perfekt` | 5,602 | 5,185 | 5355 |
| `(an)statt … zu + Infinitiv` | 5,590 | 5,164 | 5363 |
| `statt … zu + Infinitiv` | 1,781 | 1,726 | 11627 |
| `vorhaben + zu + Infinitiv` | 29 | 28 | - |

### Top phrase units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `es gibt` | 647,804 | 345,181 | 76 |
| `nicht mehr` | 190,941 | 133,275 | 213 |
| `vor allem` | 155,009 | 117,444 | 258 |
| `ein paar` | 111,562 | 82,072 | 360 |
| `für etwas sorgen` | 98,392 | 78,330 | 411 |
| `zu etwas gehören` | 95,248 | 78,247 | 424 |
| `zum Beispiel` | 86,278 | 65,385 | 472 |
| `im Rahmen` | 85,067 | 61,964 | 481 |
| `immer wieder` | 78,439 | 63,319 | 529 |
| `nicht nur … sondern auch` | 72,663 | 63,390 | 581 |
| `es handelt sich um etwas` | 70,765 | 56,419 | 596 |
| `sowohl … als auch` | 70,631 | 61,242 | 598 |
| `immer noch` | 70,476 | 55,050 | 599 |
| `es geht um etwas` | 67,620 | 54,429 | 629 |
| `über etwas verfügen` | 63,886 | 49,386 | 676 |
| `unter anderem` | 63,524 | 53,955 | 678 |
| `aus etwas bestehen` | 62,306 | 50,094 | 696 |
| `rund um` | 60,073 | 49,555 | 719 |
| `es kommt zu etwas` | 53,931 | 43,361 | 792 |
| `je nach` | 53,816 | 44,685 | 794 |
| `in der Regel` | 50,311 | 38,975 | 854 |
| `darüber hinaus` | 50,095 | 42,795 | 858 |
| `vor Ort` | 47,151 | 37,253 | 919 |
| `ein wenig` | 47,132 | 37,017 | 915 |
| `zur Verfügung stehen` | 45,454 | 39,326 | 962 |

## Co-occurrence (association) table

45,701,071 tokens, 4,229,367 sentences. After merging and dropping items seen fewer than 5 times: 2,031,186 items (unigrams, UPOS votes, n-grams, pairs); 1,587,926 n-grams and pairs scored (n2 690,916, n3 644,610, n4 223,075, p2 26,699, p3 2,626). Shipped: 400,000 rows, 7.9 MB gzipped (`de.cooc.tsv.gz`). Measures and the selection are in README §Co-occurrence.

### Labelling queue: top associated combinations not on the unit list

`de.cooc-queue.tsv` holds 2,000; the first 50 here.

| # | kind | keys | head | f | docs | PMI min | NPMI min | G2 min | extends listed |
|---|---|---|---|---|---|---|---|---|---|
| 1 | n | `tom und maria` |  | 6,370 | 2,299 | 8.61 | 0.67 | 74,750 |  |
| 2 | n | `personenbezogen datum` |  | 4,352 | 807 | 10.94 | 0.82 | 62,862 |  |
| 3 | n | `finden sie` |  | 14,263 | 9,960 | 4.16 | 0.36 | 58,380 |  |
| 4 | n | `sehr gut` |  | 9,208 | 6,419 | 5.52 | 0.45 | 54,252 |  |
| 5 | n | `per e-mail` |  | 3,414 | 2,629 | 10.32 | 0.75 | 44,472 |  |
| 6 | n | `hundert prozent` |  | 3,725 | 2,686 | 8.64 | 0.64 | 38,768 |  |
| 7 | n | `weiter information` |  | 4,532 | 3,647 | 7.08 | 0.53 | 36,642 |  |
| 8 | n | `noch nicht` |  | 11,234 | 8,738 | 3.59 | 0.30 | 36,543 |  |
| 9 | n | `zu b.` |  | 4,846 | 2,838 | 5.78 | 0.44 | 35,621 |  |
| 10 | n | `ich glauben` |  | 6,105 | 4,241 | 5.25 | 0.41 | 34,939 |  |
| 11 | n | `tom haben` |  | 11,776 | 5,830 | 3.30 | 0.28 | 33,997 |  |
| 12 | n | `ich denken` |  | 6,205 | 4,337 | 4.88 | 0.38 | 31,756 |  |
| 13 | n | `jahr alt` |  | 4,370 | 3,252 | 6.40 | 0.48 | 31,089 |  |
| 14 | n | `million euro` |  | 2,549 | 1,429 | 9.08 | 0.64 | 28,013 |  |
| 15 | n | `noch einmal` |  | 4,061 | 3,318 | 6.10 | 0.45 | 27,246 |  |
| 16 | n | `bitte beachten` |  | 2,460 | 2,011 | 9.06 | 0.64 | 27,147 |  |
| 17 | p | `finden hier` | `hierfinden` | 2,840 | 2,198 | 8.27 | 0.59 | 27,122 |  |
| 18 | n | `information zu` |  | 6,551 | 4,973 | 4.02 | 0.31 | 25,868 |  |
| 19 | n | `wir freuen sich` |  | 3,415 | 2,900 | 6.44 | 0.47 | 25,386 | sich freuen |
| 20 | n | `quelltext bearbeiten` |  | 1,424 | 190 | 12.78 | 0.85 | 25,154 |  |
| 21 | n | `letzte jahr` |  | 3,591 | 3,098 | 6.22 | 0.46 | 24,569 |  |
| 22 | n | `umgang mit` |  | 3,000 | 2,447 | 6.34 | 0.46 | 24,241 |  |
| 23 | n | `schüler und schüler` |  | 1,496 | 754 | 12.03 | 0.81 | 24,018 |  |
| 24 | n | `ich hoffen` |  | 3,677 | 2,733 | 5.69 | 0.42 | 23,806 |  |
| 25 | n | `noch nie` |  | 3,396 | 2,847 | 6.30 | 0.46 | 23,784 |  |
| 26 | n | `professor doktor` |  | 1,640 | 801 | 11.04 | 0.75 | 22,945 |  |
| 27 | p | `nehmen sich` | `sich nehmen` | 2,774 | 2,368 | 7.29 | 0.52 | 22,778 |  |
| 28 | n | `egal ob` |  | 2,112 | 1,919 | 8.90 | 0.62 | 22,765 |  |
| 29 | n | `nur noch` |  | 5,389 | 4,502 | 4.22 | 0.32 | 21,816 |  |
| 30 | n | `an samstag` |  | 2,947 | 2,090 | 6.22 | 0.45 | 21,630 |  |
| 31 | n | `book of` |  | 1,303 | 297 | 12.16 | 0.81 | 21,235 |  |
| 32 | n | `in bereich` |  | 5,499 | 4,155 | 3.89 | 0.30 | 21,221 |  |
| 33 | n | `online casino` |  | 1,700 | 562 | 9.86 | 0.67 | 20,586 |  |
| 34 | n | `book of =Ra` |  | 978 | 227 | 14.76 | 0.95 | 20,525 |  |
| 35 | n | `vergangen jahr` |  | 2,226 | 1,894 | 7.52 | 0.53 | 19,727 |  |
| 36 | n | `in den letzte` |  | 3,207 | 2,819 | 5.07 | 0.37 | 19,700 |  |
| 37 | n | `beitrag werden bereits` |  | 1,417 | 1,048 | 10.42 | 0.70 | 19,531 |  |
| 38 | n | `personenbezogen daten` |  | 1,547 | 607 | 10.11 | 0.68 | 19,251 |  |
| 39 | n | `kind und jugendliche` |  | 1,405 | 989 | 10.15 | 0.68 | 19,236 |  |
| 40 | n | `erhalten sie` |  | 4,764 | 3,721 | 4.12 | 0.31 | 19,096 |  |
| 41 | n | `zehn jahr` |  | 2,805 | 2,330 | 6.05 | 0.43 | 18,436 |  |
| 42 | n | `ich wissen nicht` |  | 3,186 | 2,325 | 5.32 | 0.38 | 18,362 |  |
| 43 | n | `mal editieren` |  | 1,421 | 1,050 | 9.62 | 0.64 | 18,224 |  |
| 44 | n | `in internet` |  | 3,801 | 2,949 | 4.39 | 0.32 | 17,888 |  |
| 45 | n | `in dieser fall` |  | 2,554 | 2,078 | 5.33 | 0.38 | 17,638 |  |
| 46 | n | `wissen nicht` |  | 5,119 | 3,592 | 3.73 | 0.28 | 17,537 |  |
| 47 | n | `bieten ihnen` |  | 2,517 | 2,073 | 6.19 | 0.44 | 16,959 |  |
| 48 | n | `finden sie hier` |  | 2,322 | 1,778 | 6.54 | 0.46 | 16,920 |  |
| 49 | n | `an freitag` |  | 2,436 | 1,775 | 6.01 | 0.42 | 16,892 |  |
| 50 | n | `milliarde euro` |  | 1,356 | 793 | 9.81 | 0.65 | 16,502 |  |

### Verb pairs in the queue

| keys | head | f | docs | PMI | NPMI | G2 |
|---|---|---|---|---|---|---|
| `finden hier` | `hierfinden` | 2,840 | 2,198 | 8.27 | 0.59 | 27,122 |
| `nehmen sich` | `sich nehmen` | 2,774 | 2,368 | 7.29 | 0.52 | 22,778 |
| `kaufen sich` | `sich kaufen` | 1,204 | 972 | 6.88 | 0.45 | 9,180 |
| `präsentieren sich` | `sich präsentieren` | 930 | 837 | 8.26 | 0.53 | 8,970 |
| `gehen gut` | `gutgehen` | 1,193 | 1,054 | 6.26 | 0.41 | 8,034 |
| `gefallen gut` | `gutgefallen` | 746 | 599 | 8.61 | 0.54 | 7,483 |
| `tun sich` | `sich tun` | 1,145 | 1,035 | 5.88 | 0.38 | 7,127 |
| `wissen genau` | `genauwissen` | 682 | 595 | 8.83 | 0.55 | 7,022 |
| `denken sich` | `sich denken` | 957 | 854 | 6.21 | 0.40 | 6,387 |
| `dauern lange` | `langedauern` | 426 | 407 | 11.64 | 0.70 | 6,068 |
| `beraten gern` | `gernberaten` | 436 | 416 | 11.05 | 0.66 | 5,859 |
| `schmecken gut` | `gutschmecken` | 494 | 438 | 9.60 | 0.58 | 5,665 |
| `suchen sich` | `sich suchen` | 789 | 719 | 6.21 | 0.39 | 5,266 |
| `finden gut` | `gutfinden` | 799 | 662 | 5.79 | 0.37 | 4,859 |
| `sprechen sich` | `sich sprechen` | 745 | 684 | 5.88 | 0.37 | 4,631 |
| `scheinen sich` | `sich scheinen` | 607 | 544 | 6.83 | 0.42 | 4,582 |
| `finden unter` | `unterfinden` | 611 | 549 | 6.56 | 0.41 | 4,358 |
| `schlagen sich` | `sich schlagen` | 515 | 483 | 7.32 | 0.45 | 4,249 |
| `kommen spät` | `spätkommen` | 374 | 329 | 9.55 | 0.57 | 4,240 |
| `gehen schnell` | `schnellgehen` | 509 | 456 | 7.15 | 0.43 | 4,049 |
| `versuchen sich` | `sich versuchen` | 581 | 512 | 6.36 | 0.39 | 3,999 |
| `klicken hier` | `hierklicken` | 387 | 333 | 8.71 | 0.52 | 3,923 |
| `rund ab` | `abrund` | 381 | 375 | 8.46 | 0.50 | 3,721 |
| `sagen sich` | `sich sagen` | 831 | 745 | 4.60 | 0.29 | 3,714 |
| `sehen unten` | `untensehen` | 327 | 293 | 9.33 | 0.55 | 3,599 |

## Rank shifts against the live snapshot (`reference/lemmas/de.json`)

Live list 40,274 lemmas, this build 137,808; 38,546 shared. Spearman rank correlation on the shared lemmas 0.978; median rank ratio 1.01x.
Overlap of this build's top-k with the live top-k: top 1,000 98.0%, top 5,000 96.3%, top 20,000 94.5%.

### Biggest risers (rank improves)

| lemma | live rank | new rank | change |
|---|---|---|---|
| `WM` | 36167 | 3853 | -32,314 |
| `Futter` | 29911 | 4149 | -25,762 |
| `Megabyte` | 27221 | 3736 | -23,485 |
| `Vorgehen` | 25225 | 3726 | -21,499 |
| `verbreitet` | 21471 | 3539 | -17,932 |
| `Pflege` | 18201 | 1374 | -16,827 |
| `eine Rolle spielen` | 18908 | 2617 | -16,291 |
| `royal` | 20832 | 4973 | -15,859 |
| `verbunden` | 16939 | 1355 | -15,584 |
| `überzeugt` | 17751 | 3842 | -13,909 |
| `outdoor` | 17955 | 4947 | -13,008 |
| `gelegen` | 14541 | 1667 | -12,874 |
| `wissenswert` | 16884 | 4978 | -11,906 |
| `kommend` | 12745 | 923 | -11,822 |
| `begeistert` | 12918 | 1466 | -11,452 |

### Biggest fallers (rank worsens)

| lemma | live rank | new rank | change |
|---|---|---|---|
| `aufgeführt` | 4541 | 80991 | +76,450 |
| `Mitarbeiterin` | 3055 | 61706 | +58,651 |
| `besetzt` | 3866 | 31577 | +27,711 |
| `für etwas stehen` | 3850 | 31392 | +27,542 |
| `Germane` | 4474 | 21810 | +17,336 |
| `Ton` | 4572 | 20474 | +15,902 |
| `berechtigen` | 1804 | 17580 | +15,776 |
| `in etwas bestehen` | 3440 | 16855 | +13,415 |
| `Futter#feed` | 3854 | 16419 | +12,565 |
| `in Hinblick auf` | 3534 | 15191 | +11,657 |
| `sich an jemanden richten` | 4966 | 16179 | +11,213 |
| `Leiter` | 1983 | 13114 | +11,131 |
| `keiner` | 1661 | 11771 | +10,110 |
| `kehren` | 4508 | 13508 | +9,000 |
| `bedingen` | 3436 | 10865 | +7,429 |

### Newly in the top 5,000

| lemma | live rank | new rank | change |
|---|---|---|---|
| `rund um` | - | 719 | - |
| `AG` | - | 886 | - |
| `kommend` | 12745 | 923 | -11,822 |
| `zur Verfügung stehen` | - | 962 | - |
| `Sankt` | - | 1196 | - |
| `bis hin zu` | - | 1273 | - |
| `verbunden` | 16939 | 1355 | -15,584 |
| `Pflege` | 18201 | 1374 | -16,827 |
| `begeistert` | 12918 | 1466 | -11,452 |
| `berechtigt` | 6439 | 1619 | -4,820 |
| `gelegen` | 14541 | 1667 | -12,874 |
| `DSGVO` | - | 1695 | - |
| `sich über etwas freuen` | 6409 | 1755 | -4,654 |
| `Leiter#Masc` | - | 1767 | - |
| `spätestens` | 6367 | 1980 | -4,387 |

### Dropped out of the live top 5,000

| lemma | live rank | new rank | change |
|---|---|---|---|
| `auch wenn` | 709 | - | - |
| `Aktiengesellschaft` | 789 | 7046 | +6,257 |
| `zusammen mit` | 999 | - | - |
| `zwar … aber` | 1093 | - | - |
| `als etwas gelten` | 1149 | 5028 | +3,879 |
| `Freundin` | 1517 | - | - |
| `es geht jemandem` | 1524 | 6319 | +4,795 |
| `Klick` | 1558 | 5374 | +3,816 |
| `ne` | 1592 | - | - |
| `keiner` | 1661 | 11771 | +10,110 |
| `berechtigen` | 1804 | 17580 | +15,776 |
| `Schülerin` | 1924 | - | - |
| `Leiter` | 1983 | 13114 | +11,131 |
| `recht haben` | 2104 | - | - |
| `mit Hilfe` | 2146 | - | - |

## Ported frequer checks

### Form-ratio outliers (445)

A surface form far more frequent than the lemma's median form.

| rank | lemma | freq | detail |
|---|---|---|---|
| 1 | `und` | 13,258,844 | median form 3; `und` 13,252,734 (4417578x), `u` 5,296 (1765x) |
| 3 | `der` | 11,760,798 | median form 43; `der` 11,729,429 (272777x) |
| 4 | `in` | 10,472,320 | median form 33.5; `in` 7,025,241 (209709x), `im` 3,261,122 (97347x), `ins` 178,445 (5327x) |
| 5 | `sein` | 9,608,044 | median form 303; `ist` 4,381,028 (14459x), `sind` 1,845,383 (6090x), `war` 775,427 (2559x), `sein` 681,603 (2250x) |
| 6 | `zu` | 6,821,254 | median form 13; `zu` 4,420,501 (340039x), `zum` 1,299,618 (99971x), `zur` 1,042,446 (80188x), `z.` 58,662 (4512x) |
| 7 | `das` | 4,981,554 | median form 10; `das` 4,979,900 (497990x) |
| 8 | `von` | 4,851,442 | median form 3; `von` 4,302,625 (1434208x), `vom` 548,783 (182928x) |
| 9 | `werden` | 4,839,982 | median form 234; `werden` 1,916,765 (8191x), `wird` 1,478,983 (6320x), `wurde` 613,770 (2623x), `wurden` 259,963 (1111x) |
| 10 | `mit` | 4,778,744 | median form 1; `mit` 4,778,698 (4778698x) |
| 11 | `für` | 4,414,519 | median form 6; `für` 4,359,809 (726635x), `fürs` 22,967 (3828x), `fr` 15,210 (2535x), `fuer` 8,544 (1424x) |
| 12 | `den` | 4,349,914 | median form 7; `den` 4,349,651 (621379x) |
| 13 | `haben` | 3,760,241 | median form 118; `hat` 1,308,142 (11086x), `haben` 1,106,471 (9377x), `habe` 515,902 (4372x), `hatte` 291,410 (2470x) |
| 15 | `auf` | 3,468,217 | median form 10; `auf` 3,444,849 (344485x), `aufs` 21,905 (2190x) |
| 16 | `ein` | 3,083,840 | median form 12; `ein` 3,081,329 (256777x) |
| 17 | `es` | 3,035,532 | median form 7; `es` 3,001,954 (428851x), `’s` 33,569 (4796x) |
| 18 | `an` | 2,975,314 | median form 23; `an` 1,728,223 (75140x), `am` 1,224,980 (53260x) |
| 19 | `eine` | 2,966,372 | median form 2; `eine` 2,932,462 (1466231x), `ne` 27,860 (13930x), `ner` 3,349 (1674x), `1` 2,691 (1346x) |
| 20 | `nicht` | 2,886,998 | median form 63; `nicht` 2,872,526 (45596x) |
| 21 | `können` | 2,805,120 | median form 344; `kann` 1,150,863 (3346x), `können` 1,031,890 (3000x) |
| 22 | `ich` | 2,690,126 | median form 24; `ich` 2,674,299 (111429x) |
| 23 | `auch` | 2,668,802 | median form 7.5; `auch` 2,668,785 (355838x) |
| 24 | `dieser` | 2,634,687 | median form 56; `diese` 852,820 (15229x), `dieser` 567,469 (10133x), `diesem` 357,621 (6386x), `dieses` 335,271 (5987x) |
| 25 | `bei` | 2,466,507 | median form 5; `bei` 2,028,088 (405618x), `beim` 437,889 (87578x) |
| 27 | `des` | 2,353,213 | median form 9; `des` 2,353,183 (261465x) |
| 28 | `dem` | 2,331,731 | median form 4; `dem` 2,331,700 (582925x) |

_420 more not shown._

### Singular/plural mismatch (1,014)

Lemma looks like a plural whose stripped form maps to another listed lemma.

| rank | lemma | freq | detail |
|---|---|---|---|
| 7 | `das` | 4,981,554 | `da` lemmatises to `da` (rank 81) |
| 19 | `eine` | 2,966,372 | `ein` lemmatises to `ein` (rank 16) |
| 21 | `können` | 2,805,120 | `könn` lemmatises to `könn` (rank 47,256) |
| 37 | `dass` | 1,515,156 | `das` lemmatises to `das` (rank 7) |
| 38 | `aus` | 1,472,932 | `au` lemmatises to `au` (rank 9,860) |
| 40 | `einen` | 1,373,401 | `ein` lemmatises to `ein` (rank 16) |
| 40 | `einen` | 1,373,401 | `eine` lemmatises to `eine` (rank 19) |
| 43 | `unser` | 1,243,296 | `uns` lemmatises to `uns` (rank 80) |
| 44 | `über` | 1,240,107 | `üb` lemmatises to `üb` (rank 49,491) |
| 45 | `einer` | 1,233,295 | `ein` lemmatises to `ein` (rank 16) |
| 47 | `aber` | 1,138,937 | `ab` lemmatises to `ab` (rank 129) |
| 51 | `wenn` | 1,112,540 | `wen` lemmatises to `wer` (rank 151) |
| 60 | `kein` | 893,319 | `kei` lemmatises to `kei` (rank 60,521) |
| 69 | `hier` | 766,659 | `hi` lemmatises to `hi` (rank 9,343) |
| 70 | `ander` | 758,353 | `and` lemmatises to `an` (rank 18) |
| 77 | `weiter` | 634,477 | `weit` lemmatises to `weit` (rank 420) |
| 83 | `unter` | 603,926 | `unt` lemmatises to `und` (rank 1) |
| 85 | `erste` | 589,011 | `erst` lemmatises to `erst` (rank 224) |
| 86 | `immer` | 586,040 | `imm` lemmatises to `imm` (rank 56,063) |
| 98 | `eins` | 431,418 | `ein` lemmatises to `ein` (rank 16) |
| 102 | `eines` | 420,680 | `eine` lemmatises to `eine` (rank 19) |
| 105 | `ohne` | 401,226 | `ohn` lemmatises to `ohn` (rank 53,523) |
| 114 | `gegen` | 369,006 | `geg` lemmatises to `geg` (rank 64,504) |
| 118 | `etwas` | 352,226 | `etwa` lemmatises to `etwa` (rank 278) |
| 121 | `Ihnen` | 336,583 | `Ihn` lemmatises to `ihn` (rank 219) |

_989 more not shown._

### Lemma consistency (254)

Lemma that, met alone, lemmatises to another listed lemma (single words, so a hint, not a verdict).

| rank | lemma | freq | detail |
|---|---|---|---|
| 26 | `Sie` | 2,412,951 | alone, `Sie` lemmatises to `sie` (rank 31) |
| 55 | `Ihr` | 1,014,455 | alone, `Ihr` lemmatises to `ihr` (rank 35) |
| 63 | `was` | 866,169 | alone, `was` lemmatises to `etwas` (rank 118) |
| 70 | `ander` | 758,353 | alone, `ander` lemmatises to `an` (rank 18) |
| 168 | `dir` | 228,696 | alone, `dir` lemmatises to `sich` (rank 32) |
| 214 | `folgend` | 191,412 | alone, `folgend` lemmatises to `folgen` (rank 402) |
| 242 | `euch` | 168,666 | alone, `euch` lemmatises to `sich` (rank 32) |
| 255 | `dich` | 157,560 | alone, `dich` lemmatises to `sich` (rank 32) |
| 304 | `lange` | 132,418 | alone, `lange` lemmatises to `lang` (rank 175) |
| 384 | `bestimmt` | 104,848 | alone, `bestimmt` lemmatises to `bestimmen` (rank 914) |
| 408 | `Daten` | 99,217 | alone, `Daten` lemmatises to `Datum` (rank 257) |
| 435 | `Stelle` | 92,852 | alone, `Stelle` lemmatises to `stellen` (rank 186) |
| 602 | `Folge` | 70,017 | alone, `Folge` lemmatises to `folgen` (rank 402) |
| 622 | `meinen` | 68,029 | alone, `meinen` lemmatises to `mein` (rank 67) |
| 667 | `Suche` | 64,728 | alone, `Suche` lemmatises to `suchen` (rank 189) |
| 669 | `vergangen` | 64,665 | alone, `vergangen` lemmatises to `vergehen` (rank 3,553) |
| 799 | `Dank` | 53,669 | alone, `Dank` lemmatises to `dank` (rank 664) |
| 815 | `weiß` | 52,524 | alone, `weiß` lemmatises to `wissen` (rank 141) |
| 980 | `Kauf` | 44,732 | alone, `Kauf` lemmatises to `kaufen` (rank 273) |
| 1099 | `Pflanze` | 39,375 | alone, `Pflanze` lemmatises to `pflanzen` (rank 4,905) |
| 1206 | `Alternative` | 35,669 | alone, `Alternative` lemmatises to `alternativ` (rank 1,473) |
| 1288 | `Deutsch` | 33,298 | alone, `Deutsch` lemmatises to `deutsch` (rank 145) |
| 1366 | `Morgen` | 31,722 | alone, `Morgen` lemmatises to `morgen` (rank 1,281) |
| 1376 | `Ruhe` | 31,609 | alone, `Ruhe` lemmatises to `ruhen` (rank 4,195) |
| 1417 | `Beste` | 30,923 | alone, `Beste` lemmatises to `gut` (rank 48) |

_229 more not shown._

### Short lemmas (55)

Check these are real words.

| rank | lemma | freq | detail |
|---|---|---|---|
| 4 | `in` | 10,472,320 | `in` -> `in`, `im` -> `in`, `ins` -> `in`, `i.` -> `in`, `inder` -> `in` |
| 6 | `zu` | 6,821,254 | `zum` -> `zu`, `zu` -> `zu`, `zur` -> `zu`, `z.` -> `zu`, `zuer` -> `zu` |
| 17 | `es` | 3,035,532 | `es` -> `es`, `’s` -> `es`, `eser` -> `es`, `esen` -> `esen`, `eses` -> `es` |
| 18 | `an` | 2,975,314 | `an` -> `an`, `am` -> `an`, `ans` -> `an`, `a` -> `a`, `and` -> `an` |
| 41 | `um` | 1,355,959 | `um` -> `um`, `ums` -> `um`, `umden` -> `um`, `ume` -> `ume`, `umes` -> `um` |
| 42 | `so` | 1,294,785 | `so` -> `so`, `soder` -> `so`, `soden` -> `so`, `sos` -> `sos`, `sooooo` -> `sooooo` |
| 54 | `er` | 1,033,751 | `er` -> `er`, `eres` -> `er`, `erm` -> `erm`, `eren` -> `eren`, `erden` -> `er` |
| 58 | `du` | 901,662 | `du` -> `du`, `dues` -> `du`, `dudes` -> `dud`, `dus` -> `dus`, `dir` -> `sich` |
| 81 | `da` | 610,885 | `da` -> `da`, `ba` -> `ba`, `daer` -> `daer` |
| 123 | `ja` | 326,955 | `ja` -> `ja`, `jas` -> `jas` |
| 129 | `ab` | 314,510 | `ab` -> `ab`, `abs` -> `ab`, `abden` -> `abden`, `abder` -> `abd`, `abere` -> `ab` |
| 132 | `ob` | 295,862 | `ob` -> `ob`, `ober` -> `ob`, `obes` -> `ob`, `obem` -> `ob`, `obst` -> `obst` |
| 182 | `wo` | 217,811 | `wo` -> `wo` |
| 298 | `je` | 133,637 | `je` -> `je` |
| 886 | `AG` | 48,524 | `ag` -> `ag`, `ag's` -> `?`, `ags` -> `ags`, `agem` -> `ag`, `ager` -> `ag` |
| 1045 | `EU` | 41,523 | `eu` -> `eu`, `eus` -> `eus`, `euere` -> `eu`, `euen` -> `euen`, `eue` -> `eu` |
| 1178 | `PC` | 36,566 | `pc` -> `pc`, `pcs` -> `pcs`, `pc's` -> `?` |
| 1275 | `Öl` | 33,720 | `öl` -> `öl`, `öls` -> `öls`, `öle` -> `öle`, `ölen` -> `ölen`, `öles` -> `öl` |
| 1522 | `TV` | 28,349 | `tv` -> `tv`, `tvs` -> `tvs` |
| 1768 | `Ei` | 23,761 | `eier` -> `ei`, `ei` -> `ei`, `eiern` -> `eiern`, `eies` -> `eies`, `eie` -> `ei` |
| 2114 | `na` | 19,372 | `na` -> `na`, `nas` -> `nas` |
| 2281 | `CD` | 17,602 | `cds` -> `cds`, `cd` -> `cd`, `cder` -> `cd`, `cden` -> `c` |
| 2314 | `PS` | 17,340 | `ps` -> `ps` |
| 2628 | `oh` | 14,846 | `oh` -> `oh`, `ohen` -> `oh`, `oher` -> `oh`, `ohem` -> `ohem`, `ohs` -> `ohs` |
| 2699 | `eh` | 14,451 | `eh` -> `eh`, `ehem` -> `eh`, `ehm` -> `ehm`, `ehsten` -> `ehsten`, `ehen` -> `ehen` |

_30 more not shown._

### Case merges (1,613)

Non-lowercase lemmas, with the lowercase twin where one is listed.

| rank | lemma | freq | detail |
|---|---|---|---|
| 26 | `Sie` | 2,412,951 | lowercase `sie` is rank 31 (1,899,771): merge candidate |
| 55 | `Ihr` | 1,014,455 | lowercase `ihr` is rank 35 (1,545,315): merge candidate |
| 121 | `Ihnen` | 336,583 | lowercase `ihnen` is rank 414 (97,570): merge candidate |
| 170 | `Unternehmen` | 227,656 | lowercase `unternehmen` is rank 2,534 (15,621): merge candidate |
| 180 | `Leben` | 219,275 | lowercase `leben` is rank 334 (120,360): merge candidate |
| 247 | `Weg` | 165,260 | lowercase `weg` is rank 1,128 (38,086): merge candidate |
| 257 | `Datum` | 156,052 | lowercase `datum` is rank 43,919 (225): merge candidate |
| 317 | `Recht` | 124,445 | lowercase `recht` is rank 395 (102,044): merge candidate |
| 353 | `Mal` | 113,623 | lowercase `mal` is rank 113 (371,507): merge candidate |
| 367 | `Rahmen` | 109,501 | lowercase `rahmen` is rank 13,732 (1,369): merge candidate |
| 408 | `Daten` | 99,217 | lowercase `daten` is rank 12,790 (1,530): merge candidate |
| 412 | `Kilometer` | 98,106 | lowercase `kilometer` is rank 81,635 (114): merge candidate |
| 430 | `Doktor` | 93,533 | lowercase `doktor` is rank 133,094 (63): merge candidate |
| 445 | `Aufgabe` | 91,697 | lowercase `aufgabe` is rank 44,298 (223): merge candidate |
| 454 | `Wert` | 89,079 | lowercase `wert` is rank 2,181 (18,526): merge candidate |
| 475 | `Gast` | 85,601 | lowercase `gast` is rank 58,865 (165): merge candidate |
| 479 | `Link` | 85,264 | lowercase `link` is rank 1,407 (31,066): merge candidate |
| 480 | `Kosten` | 85,139 | lowercase `kosten` is rank 859 (50,062): merge candidate |
| 517 | `Veranstaltung` | 79,936 | lowercase `veranstaltung` is rank 49,268 (200): merge candidate |
| 533 | `Angabe` | 77,978 | lowercase `angabe` is rank 102,379 (87): merge candidate |
| 542 | `Absatz` | 77,234 | lowercase `absatz` is rank 105,312 (84): merge candidate |
| 569 | `September` | 74,360 | lowercase `september` is rank 42,216 (235): merge candidate |
| 621 | `Juni` | 68,220 | lowercase `juni` is rank 49,466 (199): merge candidate |
| 654 | `Cookie` | 65,554 | lowercase `cookie` is rank 98,586 (91): merge candidate |
| 694 | `November` | 62,370 | lowercase `november` is rank 46,178 (214): merge candidate |

_1,588 more not shown._

### wordfreq comparison

wordfreq is not installed in this environment (install it into FREQUER_DEPS).

## Foreign-word candidates

_none_

## Proper-noun candidates

| rank | lemma | freq | signal |
|---|---|---|---|
| 139 | `Deutschland` | 287,340 | PROPN 100%, capitalised forms 0% |
| 275 | `Berlin` | 142,438 | PROPN 98%, capitalised forms 0% |
| 497 | `Europa` | 82,141 | PROPN 100%, capitalised forms 0% |
| 506 | `USA` | 81,131 | PROPN 99%, capitalised forms 0% |
| 646 | `Schweiz` | 66,040 | PROPN 98%, capitalised forms 0% |
| 686 | `München` | 62,905 | PROPN 99%, capitalised forms 0% |
| 711 | `Österreich` | 61,102 | PROPN 97%, capitalised forms 0% |
| 772 | `Hamburg` | 55,930 | PROPN 99%, capitalised forms 0% |
| 1017 | `Frankfurt` | 42,625 | PROPN 98%, capitalised forms 0% |
| 1039 | `Wien` | 41,782 | PROPN 96%, capitalised forms 0% |
| 1045 | `EU` | 41,523 | PROPN 98%, capitalised forms 0% |
| 1072 | `Köln` | 40,256 | PROPN 99%, capitalised forms 0% |
| 1256 | `Frankreich` | 34,199 | PROPN 99%, capitalised forms 0% |
| 1262 | `China` | 33,941 | PROPN 100%, capitalised forms 0% |
| 1391 | `Bayern` | 31,366 | PROPN 99%, capitalised forms 0% |
| 1450 | `Russland` | 30,054 | PROPN 100%, capitalised forms 0% |
| 1527 | `Stuttgart` | 28,257 | PROPN 98%, capitalised forms 0% |
| 1570 | `Italien` | 27,039 | PROPN 99%, capitalised forms 0% |
| 1647 | `SPD` | 25,639 | PROPN 100%, capitalised forms 0% |
| 1695 | `DSGVO` | 24,928 | PROPN 96%, capitalised forms 0% |
| 1699 | `Düsseldorf` | 24,836 | PROPN 98%, capitalised forms 0% |
| 1806 | `News` | 23,120 | PROPN 67%, capitalised forms 0% |
| 1905 | `Hannover` | 21,805 | PROPN 98%, capitalised forms 0% |
| 1967 | `Spanien` | 21,039 | PROPN 100%, capitalised forms 0% |
| 1979 | `Leipzig` | 20,890 | PROPN 97%, capitalised forms 0% |

## Alternative ranking scores

How each score reorders the default's top 5,000. Dispersion is over hash buckets of documents; see README for the definitions. Rows are the biggest risers and fallers.

| score | top-5k overlap | Spearman |
|---|---|---|
| document_frequency | 94.2% | 0.960 |
| juilland_u | 99.8% | 1.000 |
| juilland_u_corrected | 99.8% | 1.000 |
| dp_adjusted | 99.4% | 0.999 |
| cd_blend | 97.1% | 0.989 |

### `document_frequency`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `eigens` | 5965 | 4937 | -1,028 | 5,307 | 5,073 | 0.984 | 0.061 |
| `einerseits … andererseits` | 5853 | 4835 | -1,018 | 5,446 | 5,227 | 0.986 | 0.058 |
| `fündig` | 5715 | 4724 | -991 | 5,622 | 5,375 | 0.986 | 0.054 |
| `verhelfen` | 5900 | 4916 | -984 | 5,383 | 5,104 | 0.984 | 0.062 |
| `sich entschließen` | 5971 | 4995 | -976 | 5,300 | 4,992 | 0.986 | 0.057 |
| `Krampfader` | 3295 | 18774 | +15,479 | 11,700 | 783 | 0.930 | 0.278 |
| `Beklagte` | 3346 | 10981 | +7,635 | 11,461 | 1,697 | 0.948 | 0.194 |
| `Ähnlichkeitsmerkmal` | 4638 | 9303 | +4,665 | 7,461 | 2,130 | 0.976 | 0.094 |
| `Kläger` | 2519 | 7174 | +4,655 | 16,405 | 3,047 | 0.961 | 0.149 |
| `lit` | 3520 | 8090 | +4,570 | 10,777 | 2,588 | 0.967 | 0.131 |

### `juilland_u`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `sozusagen` | 4852 | 4799 | -53 | 7,076 | 6,485 | 0.988 | 0.049 |
| `etwas für etwas halten` | 4839 | 4793 | -46 | 7,091 | 6,745 | 0.987 | 0.052 |
| `was etwas angeht` | 4830 | 4787 | -43 | 7,101 | 6,537 | 0.988 | 0.048 |
| `herauskommen` | 4856 | 4813 | -43 | 7,066 | 6,536 | 0.987 | 0.049 |
| `Charme` | 4593 | 4552 | -41 | 7,583 | 6,834 | 0.990 | 0.042 |
| `Mallorca` | 4504 | 4855 | +351 | 7,786 | 3,063 | 0.886 | 0.174 |
| `Harry` | 3017 | 3330 | +313 | 13,152 | 3,402 | 0.866 | 0.243 |
| `Buchstabe` | 2791 | 3084 | +293 | 14,528 | 7,008 | 0.869 | 0.168 |
| `Outfit` | 3768 | 4037 | +269 | 9,875 | 6,282 | 0.896 | 0.134 |
| `Mitgliedstaat` | 4691 | 4899 | +208 | 7,343 | 2,882 | 0.928 | 0.222 |

### `juilland_u_corrected`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `sozusagen` | 4852 | 4799 | -53 | 7,076 | 6,485 | 0.988 | 0.049 |
| `etwas für etwas halten` | 4839 | 4792 | -47 | 7,091 | 6,745 | 0.987 | 0.052 |
| `was etwas angeht` | 4830 | 4787 | -43 | 7,101 | 6,537 | 0.988 | 0.048 |
| `herauskommen` | 4856 | 4813 | -43 | 7,066 | 6,536 | 0.987 | 0.049 |
| `bitter` | 4838 | 4797 | -41 | 7,091 | 6,045 | 0.986 | 0.053 |
| `Mallorca` | 4504 | 4859 | +355 | 7,786 | 3,063 | 0.886 | 0.174 |
| `Harry` | 3017 | 3331 | +314 | 13,152 | 3,402 | 0.866 | 0.243 |
| `Buchstabe` | 2791 | 3084 | +293 | 14,528 | 7,008 | 0.869 | 0.168 |
| `Outfit` | 3768 | 4038 | +270 | 9,875 | 6,282 | 0.896 | 0.134 |
| `Mitgliedstaat` | 4691 | 4900 | +209 | 7,343 | 2,882 | 0.928 | 0.222 |

### `dp_adjusted`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `eines Tages` | 4874 | 4746 | -128 | 7,018 | 6,281 | 0.988 | 0.047 |
| `hinterher` | 4923 | 4799 | -124 | 6,921 | 6,302 | 0.988 | 0.048 |
| `sozusagen` | 4852 | 4731 | -121 | 7,076 | 6,485 | 0.988 | 0.049 |
| `ersparen` | 4936 | 4819 | -117 | 6,879 | 6,431 | 0.988 | 0.047 |
| `herauskommen` | 4856 | 4739 | -117 | 7,066 | 6,536 | 0.987 | 0.049 |
| `Krampfader` | 3295 | 4023 | +728 | 11,700 | 783 | 0.930 | 0.278 |
| `Mitgliedstaat` | 4691 | 5298 | +607 | 7,343 | 2,882 | 0.928 | 0.222 |
| `Frisur` | 4816 | 5377 | +561 | 7,115 | 2,603 | 0.945 | 0.213 |
| `Harry` | 3017 | 3556 | +539 | 13,152 | 3,402 | 0.866 | 0.243 |
| `Beklagte` | 3346 | 3761 | +415 | 11,461 | 1,697 | 0.948 | 0.194 |

### `cd_blend`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `kein Wunder` | 5284 | 4772 | -512 | 6,254 | 5,991 | 0.986 | 0.054 |
| `sich erfreuen` | 5296 | 4789 | -507 | 6,230 | 5,959 | 0.986 | 0.056 |
| `voran` | 5470 | 4981 | -489 | 5,939 | 5,632 | 0.987 | 0.056 |
| `als etwas gelten` | 5372 | 4890 | -482 | 6,097 | 5,759 | 0.987 | 0.052 |
| `auseinandersetzen` | 5175 | 4694 | -481 | 6,415 | 6,153 | 0.986 | 0.053 |
| `Krampfader` | 3295 | 8015 | +4,720 | 11,700 | 783 | 0.930 | 0.278 |
| `Beklagte` | 3346 | 6100 | +2,754 | 11,461 | 1,697 | 0.948 | 0.194 |
| `Ähnlichkeitsmerkmal` | 4638 | 6553 | +1,915 | 7,461 | 2,130 | 0.976 | 0.094 |
| `Ra` | 4575 | 6443 | +1,868 | 7,616 | 2,186 | 0.970 | 0.124 |
| `lit` | 3520 | 5335 | +1,815 | 10,777 | 2,588 | 0.967 | 0.131 |

## Excluded lemmas

`de.tsv` (sha256 `ba6d10dc1b2dc232`) lists 1,163 exclusions; 1,118 lemmas were dropped from the top 40,000 before cutting it (exclude-english 1,117, exclude-unit 1). Lower ranks moved up.

| rank before | lemma | class | reason |
|---|---|---|---|
| 840 | `The` | exclude-english | agreed: English |
| 854 | `A` | exclude-english | agreed: single letter |
| 1004 | `a` | exclude-english | agreed: single letter |
| 1075 | `the` | exclude-english | agreed: English |
| 1093 | `I` | exclude-english | agreed: single letter |
| 1441 | `and` | exclude-english | agreed: English |
| 1875 | `Game` | exclude-english | agreed: not established |
| 1952 | `to` | exclude-english | agreed: English |
| 2004 | `for` | exclude-english | agreed: English |
| 2042 | `is` | exclude-english | agreed: English |
| 2724 | `on` | exclude-english | agreed: English |
| 2725 | `New` | exclude-english | agreed: English |
| 2913 | `World` | exclude-english | agreed: English |
| 3207 | `by` | exclude-english | agreed: English |
| 3220 | `Group` | exclude-english | agreed: English |
| 3243 | `One` | exclude-english | agreed: English |
| 3279 | `Book` | exclude-english | agreed: English |
| 3600 | `high` | exclude-english | agreed: English word |
| 3607 | `Home` | exclude-english | agreed: English |
| 3939 | `i` | exclude-english | agreed: single letter |
| 3996 | `Play` | exclude-english | agreed: English |
| 4136 | `Player` | exclude-english | agreed: English |
| 4257 | `Girl` | exclude-english | agreed: English |
| 4274 | `Data` | exclude-english | agreed: English |
| 4286 | `Big` | exclude-english | agreed: English |
| 4329 | `Free` | exclude-english | agreed: English |
| 4440 | `Best` | exclude-english | agreed: English |
| 4532 | `No` | exclude-english | agreed: English |
| 4623 | `Read` | exclude-english | agreed: English |
| 4684 | `at` | exclude-english | agreed: English |
| 4744 | `University` | exclude-english | agreed: English |
| 4776 | `more` | exclude-english | agreed: English word |
| 4920 | `More` | exclude-english | agreed: English word/name |
| 4995 | `Day` | exclude-english | agreed: English word |
| 5014 | `it` | exclude-english | agreed: English |
| 5023 | `Like` | exclude-english | agreed: English |
| 5049 | `you` | exclude-english | agreed: English word |
| 5105 | `Life` | exclude-english | agreed: English word |
| 5257 | `American` | exclude-english | agreed: English word |
| 5270 | `Security` | exclude-english | agreed: English word |
| 5379 | `Network` | exclude-english | agreed: English word |
| 5476 | `House` | exclude-english | agreed: English word |
| 5544 | `Of` | exclude-english | agreed: English word |
| 5608 | `School` | exclude-english | agreed: English word |
| 5674 | `Creative` | exclude-english | agreed: English word |
| 5683 | `Skill` | exclude-english | agreed: English |
| 5703 | `Music` | exclude-english | agreed: English word |
| 5959 | `White` | exclude-english | agreed: English surname |
| 6088 | `with` | exclude-english | agreed: English word |
| 6210 | `European` | exclude-english | agreed: English word |
| 6258 | `Up` | exclude-english | agreed: English word |
| 6296 | `IS` | exclude-english | agreed: English/junk |
| 6301 | `Hot` | exclude-english | agreed: English word |
| 6434 | `My` | exclude-english | agreed: English word |
| 6603 | `Public` | exclude-english | agreed: English word |
| 6608 | `up` | exclude-english | agreed: English word |
| 6644 | `Professional` | exclude-english | agreed: English |
| 6650 | `Food` | exclude-english | agreed: English word |
| 6657 | `free` | exclude-english | agreed: English word |
| 6680 | `Line` | exclude-english | agreed: English word |

_1,058 more in the exclusion file._


## Junk-filter heuristics

Rules on: diversity, citation, foreign, shape, propn_usage; accent merges at ratio 5.0. Window: the 50,346 ranked lemmas (after the exclusion list) that fill the top 40,000. Actions: keep 28,504, place-drop 422, review-drop 9,924, review-keep 11,496.

### Hits and overlap (window)

Diagonal: lemmas the rule flags; off-diagonal: lemmas both rules flag.

| | diversity | citation | foreign | shape | propn_band | propn_usage | respelled |
|---|---:|---:|---:|---:|---:|---:|---:|
| diversity | 447 | 9 | 0 | 24 | 0 | 189 | 0 |
| citation | 9 | 513 | 0 | 104 | 0 | 0 | 0 |
| foreign | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| shape | 24 | 104 | 0 | 1,638 | 0 | 482 | 0 |
| propn_band | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| propn_usage | 189 | 0 | 0 | 482 | 0 | 8,740 | 0 |
| respelled | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Proper nouns dropped alone (capitalised in >= 90% of running text): 0.

### Low diversity

Documents reached / documents expected at random, below 0.3 (frequency >= 20): 447 in the window. For comparison, each log2-frequency band's 2nd percentile: 32-63: 0.19, 64-127: 0.25, 128-255: 0.32, 256-511: 0.36, 512-1023: 0.38, 1024-2047: 0.41, 2048-4095: 0.42, 4096-8191: 0.45, 8192-16383: 0.4, 16384-32767: 0.42, 32768-65535: 0.45, 65536-131071: 0.35.

Examples: `du` (58), `Tom` (330), `weiterlesen` (527), `Absatz` (547), `Casino` (637), `Cookie` (664), `personenbezogen` (817), `DSGVO` (1744), `Quelltext` (1803), `Adobe` (1959), `Arzneimittel` (2502), `Kläger` (2509), `mg` (2661), `AntwortenLöschen` (2782), `Harry` (3004), `Krampfader` (3278), `Beklagte` (3329), `lit` (3503), `Bitcoin` (3719), `SAP` (3919), `Ra` (4547), `Ähnlichkeitsmerkmal` (4609), `Besteller` (5036), `Merkliste` (5263), `CEST` (5271), `TG` (5641), `Hermine` (5705), `CBD` (5978), `Verschlagwortet` (6075), `Ron` (6291), `gerebloggt` (7013), `CET` (7251), `Draco` (7306), `speichernJob` (7946), `Auftragnehmer` (8020), `Schuppenflechte` (8041), `Nephi` (8304), `Lightroom` (8330), `FRITZ` (8538), `Allah` (8749)

### Accent merges (6,836)

| from | into | frequency moved | evidence |
|---|---|---:|---|
| `AB` | `ab` | 2,419 | review: merge |
| `ABER` | `aber` | 1,736 | review: merge |
| `AH` | `ah` | 502 | review: merge |
| `ALL` | `all` | 554 | review: merge |
| `ALS` | `als` | 1,350 | review: merge |
| `AM` | `an` | 2,330 | review: merge |
| `AN` | `an` | 2,352 | review: merge |
| `ART` | `Art` | 1,066 | review: merge |
| `AU` | `aus` | 689 | review: merge |
| `AUF` | `auf` | 4,093 | review: merge |
| `AUS` | `aus` | 2,306 | review: merge |
| `AUTO` | `Auto` | 599 | review: merge |
| `Abos` | `Abo` | 1,088 | review: merge |
| `Absag` | `absagen` | 618 | review: merge |
| `Absolventinn` | `Absolvent` | 661 | review: merge |
| `Add-On` | `Add-on` | 506 | review: merge |
| `Addon` | `Add-on` | 788 | review: merge |
| `Africa` | `Afrika` | 717 | review: merge |
| `Aktivier` | `aktivieren` | 521 | review: merge |
| `Aktualisier` | `aktualisieren` | 201 | review: merge |
| `Akzeptier` | `akzeptieren` | 827 | review: merge |
| `Algorithm` | `Algorithmus` | 1,907 | review: merge |
| `Algorithme` | `Algorithmus` | 135 | review: merge |
| `Allen` | `all` | 3,215 | review: merge |
| `Alpin` | `alpin` | 485 | review: merge |
| `Alumni` | `Alumnus` | 661 | review: merge |
| `Anal` | `anal` | 1,837 | review: merge |
| `Anbiet` | `anbieten` | 597 | review: merge |
| `Anderenfall` | `anderenfalls` | 627 | review: merge |
| `Andernfall` | `andernfalls` | 246 | review: merge |
| `Ankomm` | `ankommen` | 67 | review: merge |
| `Anmeldedat` | `Anmeldedaten` | 70 | review: merge |
| `Anno` | `anno` | 585 | review: merge |
| `Anschlussfrag` | `Anschlussfrage` | 602 | review: merge |
| `Ansinn` | `Ansinnen` | 494 | review: merge |
| `Antidepressiva` | `Antidepressivum` | 853 | review: merge |
| `Aquarie` | `Aquarium` | 445 | review: merge |
| `Arbeitsverhaeltnis` | `Arbeitsverhältnis` | 341 | review: merge |
| `Armbänder` | `Armband` | 292 | review: merge |
| `Assassin` | `Assassine` | 542 | review: merge |
| `Assets` | `Asset` | 528 | review: merge |
| `Atome` | `Atom` | 586 | review: merge |
| `Attack` | `Attacke` | 911 | review: merge |
| `Aufhang` | `aufhängen` | 225 | review: merge |
| `Aufsichtsrät` | `Aufsichtsrat` | 532 | review: merge |
| `Auspack` | `auspacken` | 110 | review: merge |
| `Ausricht` | `ausrichten` | 372 | review: merge |
| `Aussendienst` | `Außendienst` | 533 | review: merge |
| `Aussenminister` | `Außenminister` | 345 | review: merge |
| `Ausserdem` | `außerdem` | 2,386 | review: merge |
| `Austrockn` | `austrocknen` | 609 | review: merge |
| `Auswander` | `auswandern` | 521 | review: merge |
| `Automatenspiele` | `Automatenspiel` | 438 | review: merge |
| `BANK` | `Bank` | 365 | review: merge |
| `BASE` | `Base` | 484 | review: merge |
| `BAU` | `Bau` | 703 | review: merge |
| `BBQ` | `Barbecue` | 1,045 | review: merge |
| `BEI` | `bei` | 1,865 | review: merge |
| `BERLIN` | `Berlin` | 1,681 | review: merge |
| `BESCHLUSS` | `Beschluss` | 753 | review: merge |
| `BIO` | `bio` | 888 | review: merge |
| `BIS` | `bis` | 925 | review: merge |
| `BITTE` | `bitte` | 446 | review: merge |
| `BOSS` | `Boss` | 563 | review: merge |
| `BUND` | `Bund` | 1,570 | review: merge |
| `BUNDESGERICHTSHOF` | `Bundesgerichtshof` | 827 | review: merge |
| `Bachelor-Studiengang` | `Bachelorstudiengang` | 653 | review: merge |
| `Backstag` | `Backstage` | 475 | review: merge |
| `Bang` | `bang` | 1,350 | review: merge |
| `Barrier` | `Barriere` | 1,788 | review: merge |
| `Basteln` | `basteln` | 570 | review: merge |
| `Bdsm` | `BDSM` | 467 | review: merge |
| `Beamtinn` | `Beamte` | 597 | review: merge |
| `Begrifflichkeite` | `Begrifflichkeit` | 448 | review: merge |
| `Beijing` | `Peking` | 784 | review: merge |
| `Bemerkenswert` | `bemerkenswert` | 1,156 | review: merge |
| `Beobacht` | `beobachten` | 194 | review: merge |
| `Berufliche` | `beruflich` | 311 | review: merge |
| `Bescheinigunge` | `Bescheinigung` | 695 | review: merge |
| `Bestandsdat` | `Bestandsdaten` | 620 | review: merge |
| `Bestelldate` | `Bestelldaten` | 864 | review: merge |
| `Bestens` | `bestens` | 84 | review: merge |
| `Bestätig` | `bestätigen` | 473 | review: merge |
| `BesucherInn` | `Besucher` | 86 | review: merge |
| `Besucherinn` | `Besucher` | 1,690 | review: merge |
| `Betriebsrät` | `Betriebsrat` | 404 | review: merge |
| `Bewerbungsschreibe` | `Bewerbungsschreiben` | 441 | review: merge |
| `Bewert` | `bewerten` | 798 | review: merge |
| `Bikes` | `Bike` | 503 | review: merge |
| `Bin` | `sein` | 3,177 | review: merge |
| `Bitter` | `bitter` | 626 | review: merge |
| `Blank` | `blank` | 530 | review: merge |
| `Blog-Beitrag` | `Blogbeitrag` | 711 | review: merge |
| `Blu-Ray` | `Blu-ray` | 494 | review: merge |
| `Bodenbeläg` | `Bodenbelag` | 480 | review: merge |
| `Braun` | `braun` | 3,025 | review: merge |
| `Browser-Einstellung` | `Browsereinstellung` | 559 | review: merge |
| `Browsergames` | `Browsergame` | 521 | review: merge |
| `Brutto` | `brutto` | 564 | review: merge |
| `Byt` | `Byte` | 484 | review: merge |
| `BÜNDNIS` | `Bündnis` | 755 | review: merge |
| `CHIP` | `Chip` | 544 | review: merge |
| `CPUs` | `CPU` | 97 | review: merge |
| `Chakr` | `Chakra` | 548 | review: merge |
| `Champions` | `Champion` | 2,436 | review: merge |
| `Check-In` | `Check-in` | 786 | review: merge |
| `Chic` | `chic` | 1,054 | review: merge |
| `Clean` | `clean` | 1,588 | review: merge |
| `Clever` | `clever` | 688 | review: merge |
| `Communitie` | `Community` | 607 | review: merge |
| `Contra` | `Kontra` | 831 | review: merge |
| `Cool` | `cool` | 2,162 | review: merge |
| `Corona-Virus` | `Coronavirus` | 1,131 | review: merge |
| `Cottag` | `Cottage` | 487 | review: merge |
| `Coupe` | `Coupé` | 515 | review: merge |
| `Crazy` | `crazy` | 1,038 | review: merge |
| `Creatin` | `Kreatin` | 104 | review: merge |
| `DA` | `da` | 1,281 | review: merge |
| `DACH` | `Dach` | 532 | review: merge |
| `DANKE` | `danke` | 2,475 | review: merge |
| `DANN` | `dann` | 530 | review: merge |
| `DASS` | `dass` | 276 | review: merge |
| `DATEN` | `Daten` | 896 | review: merge |
| `DESIGN` | `Design` | 819 | review: merge |
| `DOWNLOAD` | `Download` | 736 | review: merge |
| `DS-GVO` | `DSGVO` | 3,108 | review: merge |
| `DU` | `du` | 2,366 | review: merge |
| `DURCH` | `durch` | 747 | review: merge |
| `Debut` | `Debüt` | 373 | review: merge |
| `Deckenleucht` | `Deckenleuchte` | 786 | review: merge |
| `Demontag` | `Demontage` | 1,314 | review: merge |
| `Desweitere` | `weiter` | 2,608 | review: merge |
| `Detaillierter` | `detailliert` | 436 | review: merge |
| `Deutscher Bundestag` | `Bundestag` | 3,775 | review: merge |
| `Dick` | `dick` | 1,553 | review: merge |
| `Digital` | `digital` | 10,947 | review: merge |
| `Diskutier` | `diskutieren` | 1,724 | review: merge |
| `Doll` | `doll` | 747 | review: merge |
| `Druckdat` | `Druckdaten` | 477 | review: merge |
| `Druckstell` | `Druckstelle` | 585 | review: merge |
| `Dual` | `dual` | 1,761 | review: merge |
| `E-Bikes` | `E-Bike` | 1,402 | review: merge |
| `E-Mailadresse` | `E-Mail-Adresse` | 1,537 | review: merge |
| `EINER` | `ein` | 686 | review: merge |
| `EINFACH` | `einfach` | 774 | review: merge |
| `ERGO` | `ergo` | 613 | review: merge |
| `ETFs` | `ETF` | 1,805 | review: merge |
| `EU-Mitgliedsstaat` | `EU-Mitgliedstaat` | 526 | review: merge |
| `EURO` | `Euro` | 2,458 | review: merge |
| `EX` | `Ex` | 477 | review: merge |
| `Easy` | `easy` | 2,244 | review: merge |
| `Echt` | `echt` | 588 | review: merge |
| `Ehrlich` | `ehrlich` | 476 | review: merge |
| `Eindring` | `eindringen` | 1,507 | review: merge |
| `Email-Adresse` | `E-Mail-Adresse` | 1,606 | review: merge |
| `Englischkenntnis` | `Englischkenntnisse` | 2,154 | review: merge |
| `Enter` | `entern` | 594 | review: merge |
| `Erarbeit` | `erarbeiten` | 550 | review: merge |
| `Ermesse` | `Ermessen` | 2,476 | review: merge |
| `Erwart` | `erwarten` | 716 | review: merge |
| `Erziehungsberechtigt` | `Erziehungsberechtigte` | 1,424 | review: merge |
| `Evtl` | `eventuell` | 1,605 | review: merge |
| `Exklusiv` | `exklusiv` | 1,986 | review: merge |
| `Expert` | `Experte` | 2,795 | review: merge |
| `FAQs` | `FAQ` | 134 | review: merge |
| `FED` | `Fed` | 527 | review: merge |
| `FIT` | `fit` | 856 | review: merge |
| `FORUM` | `Forum` | 584 | review: merge |
| `FRANKFURT` | `Frankfurt` | 617 | review: merge |
| `Fers` | `Ferse` | 1,628 | review: merge |
| `Festleg` | `festlegen` | 130 | review: merge |
| `Fettsäur` | `Fettsäure` | 3,637 | review: merge |
| `Final` | `final` | 2,880 | review: merge |
| `Finanz` | `Finanzen` | 983 | review: merge |
| `Fitness-Studio` | `Fitnessstudio` | 648 | review: merge |
| `Fkk` | `FKK` | 543 | review: merge |
| `Flat` | `Flatrate` | 1,938 | review: merge |
| `Flatrat` | `Flatrate` | 375 | review: merge |
| `Flied` | `Flieder` | 482 | review: merge |
| `Fohle` | `Fohlen` | 1,067 | review: merge |
| `Fortschreit` | `fortschreiten` | 101 | review: merge |
| `Fotografier` | `fotografieren` | 2,391 | review: merge |
| `Fototapet` | `Fototapete` | 372 | review: merge |
| `Fotz` | `Fotze` | 1,442 | review: merge |
| `Fröhlich` | `fröhlich` | 940 | review: merge |
| `Fur` | `für` | 952 | review: merge |
| `Futures` | `Future` | 316 | review: merge |
| `Für` | `für` | 966 | review: merge |
| `Füs` | `Fuß` | 865 | review: merge |
| `GANZ` | `ganz` | 292 | review: merge |
| `GEGEN` | `gegen` | 659 | review: merge |
| `GMBH` | `GmbH` | 841 | review: merge |
| `GNU` | `Gnu` | 770 | review: merge |
| `GOLD` | `Gold` | 613 | review: merge |
| `GOTT` | `Gott` | 797 | review: merge |
| `GRATIS` | `gratis` | 842 | review: merge |
| `GUT` | `gut` | 1,036 | review: merge |
| `Games` | `Game` | 11,332 | review: merge |
| `Gar` | `gar` | 1,527 | review: merge |
| `Gay` | `gay` | 1,074 | review: merge |
| `Geland` | `Geländer` | 1,270 | review: merge |
| `Gemeinderät` | `Gemeinderat` | 547 | review: merge |
| `Gemäss` | `gemäß` | 1,415 | review: merge |
| `Generika` | `Generikum` | 918 | review: merge |
| `Geschenkideen` | `Geschenkidee` | 695 | review: merge |
| `Gesundheitsdat` | `Gesundheitsdaten` | 556 | review: merge |
| `Getreu` | `getreu` | 827 | review: merge |
| `Gewind` | `Gewinde` | 1,758 | review: merge |
| `Global` | `global` | 7,400 | review: merge |
| `Gmbh` | `GmbH` | 672 | review: merge |
| `Golden` | `golden` | 3,783 | review: merge |
| `Gro` | `Gros` | 481 | review: merge |
| `Gross` | `groß` | 1,224 | review: merge |
| `Gutschein-Code` | `Gutscheincode` | 618 | review: merge |
| `HAMBURG` | `Hamburg` | 605 | review: merge |
| `HAUS` | `Haus` | 531 | review: merge |
| `HERRN` | `Herr` | 1,273 | review: merge |
| `HEUTE` | `heute` | 810 | review: merge |
| `HIER` | `hier` | 5,409 | review: merge |
| `HILFE` | `Hilfe` | 476 | review: merge |
| `HINWEIS` | `Hinweis` | 1,236 | review: merge |
| `HM` | `hm` | 781 | review: merge |
| `HOTEL` | `Hotel` | 511 | review: merge |
| `Handtaschen` | `Handtasche` | 316 | review: merge |
| `Handumdreh` | `Handumdrehen` | 2,728 | review: merge |
| `Happy` | `happy` | 3,265 | review: merge |
| `Hart` | `hart` | 902 | review: merge |
| `Hauptroll` | `Hauptrolle` | 3,592 | review: merge |
| `Heilig` | `heilig` | 982 | review: merge |
| `Her` | `her` | 1,307 | review: merge |
| `Heraus` | `heraus` | 429 | review: merge |
| `Herzogin` | `Herzog` | 1,173 | review: merge |
| `Herzrase` | `Herzrasen` | 463 | review: merge |
| `High` | `high` | 8,557 | review: merge |
| `Hode` | `Hoden` | 1,195 | review: merge |
| `Hol` | `holen` | 1,555 | review: merge |
| `Home-Office` | `Homeoffice` | 1,056 | review: merge |
| `Homepag` | `Homepage` | 880 | review: merge |
| `Homosexuell` | `homosexuell` | 939 | review: merge |
| `Human` | `human` | 2,591 | review: merge |
| `ICH` | `ich` | 4,019 | review: merge |
| `IMMER` | `immer` | 601 | review: merge |
| `IN` | `in` | 9,258 | review: merge |
| `INFO` | `Info` | 553 | review: merge |
| `INFORMATION` | `Information` | 629 | review: merge |
| `INFORMATIONEN` | `Information` | 681 | review: merge |
| `INHALT` | `Inhalt` | 812 | review: merge |
| `INHALTSVERZEICHNIS` | `Inhaltsverzeichnis` | 631 | review: merge |
| `ISS` | `essen` | 1,064 | review: merge |
| `Importier` | `importieren` | 865 | review: merge |
| `Indizier` | `indizieren` | 551 | review: merge |
| `Inflationsrat` | `Inflationsrate` | 672 | review: merge |
| `Inhouse` | `inhouse` | 469 | review: merge |
| `Inner` | `inner` | 296 | review: merge |
| `Inserente` | `Inserent` | 788 | review: merge |
| `Institute` | `Institut` | 3,634 | review: merge |
| `Intensiv` | `intensiv` | 68 | review: merge |
| `International` | `international` | 13,607 | review: merge |
| `Internet-Angebot` | `Internetangebot` | 511 | review: merge |
| `Internet-Browser` | `Internetbrowser` | 1,002 | review: merge |
| `Internet-Seite` | `Internetseite` | 1,298 | review: merge |
| `Investieren` | `investieren` | 158 | review: merge |
| `JETZT` | `jetzt` | 1,435 | review: merge |
| `Jahrelang` | `jahrelang` | 941 | review: merge |
| `Jeweils` | `jeweils` | 267 | review: merge |
| `Jg` | `Jahrgang` | 998 | review: merge |
| `Jogg` | `joggen` | 1,686 | review: merge |
| `Jugendherberg` | `Jugendherberge` | 455 | review: merge |
| `Jung` | `jung` | 6,804 | review: merge |
| `Just` | `just` | 1,952 | review: merge |
| `KFZ` | `Kfz` | 2,084 | review: merge |
| `KLICK` | `Klick` | 685 | review: merge |
| `KO` | `K.o.` | 621 | review: merge |
| `KOSTENLOS` | `kostenlos` | 1,068 | review: merge |
| `Kanar` | `Kanaren` | 660 | review: merge |
| `Kapitaliste` | `Kapitalist` | 577 | review: merge |
| `Karpfe` | `Karpfen` | 818 | review: merge |
| `Kartenleg` | `Kartenlegen` | 1,496 | review: merge |
| `Kath` | `katholisch` | 534 | review: merge |
| `Kleinanzeig` | `Kleinanzeige` | 775 | review: merge |
| `Kleinanzeigen` | `Kleinanzeige` | 187 | review: merge |
| `Know-How` | `Know-how` | 2,562 | review: merge |
| `Koch-Institut` | `Robert-Koch-Institut` | 667 | review: merge |
| `Kommentier` | `kommentieren` | 984 | review: merge |
| `Kompatibel` | `kompatibel` | 1,508 | review: merge |
| `Konfitür` | `Konfitüre` | 525 | review: merge |
| `Konsen` | `Konsens` | 2,025 | review: merge |
| `Kontaktanzeig` | `Kontaktanzeige` | 101 | review: merge |
| `Kontodate` | `Kontodaten` | 786 | review: merge |
| `Konversations-Lexikon` | `Konversationslexikon` | 620 | review: merge |
| `Kreditkartendat` | `Kreditkartendaten` | 393 | review: merge |
| `Kundendate` | `Kundendaten` | 2,225 | review: merge |
| `Kunstrase` | `Kunstrasen` | 349 | review: merge |
| `Kurzum` | `kurzum` | 1,423 | review: merge |
| `Kuvertür` | `Kuvertüre` | 598 | review: merge |
| `KÖNNEN` | `können` | 642 | review: merge |
| `LEBEN` | `Leben` | 1,059 | review: merge |
| `LESEN` | `lesen` | 446 | review: merge |
| `LINK` | `Link` | 648 | review: merge |
| `LINZ` | `Linz` | 625 | review: merge |
| `LIVE` | `live` | 1,419 | review: merge |
| `LOTTO` | `Lotto` | 737 | review: merge |
| `LSF` | `Lichtschutzfaktor` | 545 | review: merge |
| `Lahm` | `lahm` | 951 | review: merge |
| `Lange` | `lang` | 5,412 | review: merge |
| `Leckereie` | `Leckerei` | 1,926 | review: merge |
| `Led` | `LED` | 1,040 | review: merge |
| `Legal` | `legal` | 1,289 | review: merge |
| `LehrerInnen` | `Lehrer` | 786 | review: merge |
| `Leistungsdate` | `Leistungsdaten` | 444 | review: merge |
| `Liebevoll` | `liebevoll` | 123 | review: merge |
| `Live` | `live` | 11,960 | review: merge |
| `Live-Ticker` | `Liveticker` | 689 | review: merge |
| `Logisch` | `logisch` | 518 | review: merge |
| `Looks` | `Look` | 770 | review: merge |
| `Lustig` | `lustig` | 463 | review: merge |
| `MACHEN` | `machen` | 493 | review: merge |
| `MAN` | `man` | 1,652 | review: merge |
| `MEGA` | `mega` | 474 | review: merge |
| `MENSCHEN` | `Mensch` | 484 | review: merge |
| `MIT` | `mit` | 6,637 | review: merge |
| `MUSS` | `müssen` | 1,470 | review: merge |
| `Mail-Adresse` | `Mailadresse` | 491 | review: merge |
| `Make-Up` | `Make-up` | 1,115 | review: merge |
| `Manner` | `Mann` | 732 | review: merge |
| `Massnahme` | `Maßnahme` | 625 | review: merge |
| `Master-Studiengang` | `Masterstudiengang` | 622 | review: merge |
| `Masterstudiengäng` | `Masterstudiengang` | 644 | review: merge |
| `Matt` | `matt` | 3,305 | review: merge |
| `Maxim` | `Maxime` | 705 | review: merge |
| `Mental` | `mental` | 482 | review: merge |
| `Menu` | `Menü` | 947 | review: merge |
| `Merke` | `merken` | 1,190 | review: merge |
| `Messdat` | `Messdaten` | 439 | review: merge |
| `Metadat` | `Metadaten` | 1,627 | review: merge |
| `Metallic` | `metallic` | 626 | review: merge |
| `Mi` | `Mittwoch` | 1,833 | review: merge |
| `Migrantinn` | `Migrant` | 681 | review: merge |
| `Mini` | `mini` | 7,994 | review: merge |
| `Missständ` | `Missstand` | 1,230 | review: merge |
| `Mo` | `Montag` | 1,966 | review: merge |
| `Modern` | `modern` | 3,897 | review: merge |
| `Moin` | `moin` | 1,915 | review: merge |
| `Mormon` | `Mormone` | 1,971 | review: merge |
| `Mountainbik` | `Mountainbike` | 649 | review: merge |
| `Musikante` | `Musikant` | 610 | review: merge |
| `Musizier` | `musizieren` | 982 | review: merge |
| `MÜNCHEN` | `München` | 521 | review: merge |
| `NACH` | `nach` | 1,463 | review: merge |
| `NEIN` | `nein` | 1,935 | review: merge |
| `NEU` | `neu` | 4,675 | review: merge |
| `NICHTS` | `nichts` | 901 | review: merge |
| `NIE` | `nie` | 1,069 | review: merge |
| `NOCH` | `noch` | 1,178 | review: merge |
| `NORD` | `Nord` | 466 | review: merge |
| `NS` | `Nationalsozialismus` | 799 | review: merge |
| `NUR` | `nur` | 2,763 | review: merge |
| `Nachfrag` | `Nachfrage` | 1,869 | review: merge |
| `Nackt` | `nackt` | 1,323 | review: merge |
| `Nah` | `nah` | 690 | review: merge |
| `National` | `national` | 6,530 | review: merge |
| `Navigier` | `navigieren` | 315 | review: merge |
| `Neopr` | `Neopren` | 484 | review: merge |
| `Netto` | `netto` | 1,433 | review: merge |
| `Neuer` | `neu` | 1,335 | review: merge |
| `Neuerscheinunge` | `Neuerscheinung` | 477 | review: merge |
| `Neutral` | `neutral` | 476 | review: merge |
| `Nie` | `nie` | 277 | review: merge |
| `Normal` | `normal` | 331 | review: merge |
| `Nutzungsdate` | `Nutzungsdaten` | 465 | review: merge |
| `OB` | `ob` | 1,570 | review: merge |
| `ODER` | `oder` | 2,273 | review: merge |
| `OHNE` | `ohne` | 2,025 | review: merge |
| `ORIGINAL` | `Original` | 504 | review: merge |
| `Och` | `och` | 564 | review: merge |
| `Ochs` | `Ochse` | 329 | review: merge |
| `Oder` | `oder` | 8,538 | review: merge |
| `Onlinemarketing` | `Online-Marketing` | 478 | review: merge |
| `Oral` | `oral` | 681 | review: merge |
| `Out` | `out` | 2,493 | review: merge |
| `PEGIDA` | `Pegida` | 517 | review: merge |
| `PI` | `Pi` | 1,387 | review: merge |
| `PIRATEN` | `Pirat` | 665 | review: merge |
| `PLUS` | `plus` | 2,071 | review: merge |
| `PREMIUM` | `Premium` | 796 | review: merge |
| `PRO` | `pro` | 2,591 | review: merge |
| `PULS` | `Puls` | 1,128 | review: merge |
| `Paillett` | `Paillette` | 600 | review: merge |
| `Paprikaschot` | `Paprikaschote` | 225 | review: merge |
| `Parties` | `Party` | 805 | review: merge |
| `Performances` | `Performance` | 618 | review: merge |
| `Personendat` | `Personendaten` | 512 | review: merge |
| `Photo` | `Foto` | 1,989 | review: merge |
| `Photovoltaik-Anlage` | `Photovoltaikanlage` | 686 | review: merge |
| `Platzier` | `platzieren` | 285 | review: merge |
| `Plug-Ins` | `Plugin` | 543 | review: merge |
| `Plug-in` | `Plugin` | 901 | review: merge |
| `Populiste` | `Populist` | 478 | review: merge |
| `Postbot` | `Postbote` | 148 | review: merge |
| `Potential` | `Potenzial` | 1,822 | review: merge |
| `Praktikante` | `Praktikant` | 1,376 | review: merge |
| `Preis-Leistungsverhältnis` | `Preis-Leistungs-Verhältnis` | 2,346 | review: merge |
| `Preiswert` | `preiswert` | 532 | review: merge |
| `Prellunge` | `Prellung` | 502 | review: merge |
| `Presse-Agentur` | `Presseagentur` | 1,858 | review: merge |
| `Prima` | `prima` | 1,424 | review: merge |
| `Probiotika` | `Probiotikum` | 530 | review: merge |
| `Produktionsstätt` | `Produktionsstätte` | 849 | review: merge |
| `Professionals` | `Professional` | 356 | review: merge |
| `Promis` | `Promi` | 1,296 | review: merge |
| `Präsentier` | `präsentieren` | 392 | review: merge |
| `Punkto` | `puncto` | 560 | review: merge |
| `QM` | `qm` | 676 | review: merge |
| `QR` | `QR-Code` | 652 | review: merge |
| `QUALITÄT` | `Qualität` | 721 | review: merge |
| `Quasi` | `quasi` | 789 | review: merge |
| `ROM` | `Rom` | 534 | review: merge |
| `Rally` | `Rallye` | 792 | review: merge |
| `Rasch` | `rasch` | 651 | review: merge |
| `Raus` | `raus` | 213 | review: merge |
| `Real` | `real` | 5,447 | review: merge |
| `Regularie` | `Regularien` | 64 | review: merge |
| `Reichweit` | `Reichweite` | 343 | review: merge |
| `Reisedat` | `Reisedaten` | 549 | review: merge |
| `Render` | `rendern` | 532 | review: merge |
| `Reviews` | `Review` | 871 | review: merge |
| `Rosa` | `rosa` | 4,514 | review: merge |
| `Rot-Weiß` | `rot-weiß` | 632 | review: merge |
| `Royal` | `royal` | 5,483 | review: merge |
| `Röntg` | `Röntgen` | 734 | review: merge |
| `Rückleucht` | `Rückleuchte` | 472 | review: merge |
| `SAT-TV` | `Sat-TV` | 491 | review: merge |
| `SCHUFA` | `Schufa` | 617 | review: merge |
| `SEHR` | `sehr` | 1,209 | review: merge |
| `SELBST` | `selbst` | 546 | review: merge |
| `SERVICE` | `Service` | 645 | review: merge |
| `SET` | `Set` | 506 | review: merge |
| `SICH` | `sich` | 1,094 | review: merge |
| `SICHERHEIT` | `Sicherheit` | 474 | review: merge |
| `SMART` | `smart` | 608 | review: merge |
| `SO` | `so` | 1,561 | review: merge |
| `SOFORT` | `sofort` | 966 | review: merge |
| `SPA` | `Spa` | 1,082 | review: merge |
| `SPIEGEL` | `Spiegel` | 2,459 | review: merge |
| `SPORT` | `Sport` | 661 | review: merge |
| `STADT` | `Stadt` | 465 | review: merge |
| `STANDARD` | `Standard` | 1,619 | review: merge |
| `STAR` | `Star` | 555 | review: merge |
| `SUPER` | `super` | 779 | review: merge |
| `SYSTEM` | `System` | 475 | review: merge |
| `Sa` | `Samstag` | 2,086 | review: merge |
| `Saucen` | `Sauce` | 359 | review: merge |
| `Saun` | `Sauna` | 932 | review: merge |
| `Schalott` | `Schalotte` | 882 | review: merge |
| `Schlafengehe` | `Schlafengehen` | 937 | review: merge |
| `Schlank` | `schlank` | 591 | review: merge |
| `Schlauf` | `Schlaufe` | 796 | review: merge |
| `Schleimhäut` | `Schleimhaut` | 812 | review: merge |
| `Schliessung` | `Schließung` | 312 | review: merge |
| `Schritt-für-Schritt` | `Schritt für Schritt` | 464 | review: merge |
| `Schulranz` | `Schulranzen` | 726 | review: merge |
| `Schwarz` | `schwarz` | 17,192 | review: merge |
| `Schweißen` | `schweißen` | 219 | review: merge |
| `Schwellunge` | `Schwellung` | 1,695 | review: merge |
| `Schwäbisch` | `schwäbisch` | 1,918 | review: merge |
| `Schön` | `schön` | 1,027 | review: merge |
| `Services` | `Service` | 12,340 | review: merge |
| `Serviett` | `Serviette` | 821 | review: merge |
| `Sexy` | `sexy` | 3,194 | review: merge |
| `Short` | `Shorts` | 3,721 | review: merge |
| `Singen` | `singen` | 1,303 | review: merge |
| `Sinti` | `Sinto` | 786 | review: merge |
| `Skills` | `Skill` | 2,620 | review: merge |
| `Skipist` | `Skipiste` | 487 | review: merge |
| `Sklavin` | `Sklave` | 836 | review: merge |
| `Slots` | `Slot` | 3,680 | review: merge |
| `Smart` | `smart` | 10,804 | review: merge |
| `Soft` | `soft` | 2,329 | review: merge |
| `Software-Entwicklung` | `Softwareentwicklung` | 586 | review: merge |
| `Software-Lösung` | `Softwarelösung` | 563 | review: merge |
| `Solar` | `solar` | 2,687 | review: merge |
| `Solid` | `solide` | 1,053 | review: merge |
| `Sonnencrem` | `Sonnencreme` | 658 | review: merge |
| `Spermie` | `Spermium` | 190 | review: merge |
| `Spielwar` | `Spielwaren` | 907 | review: merge |
| `Sports` | `Sport` | 2,893 | review: merge |
| `Spots` | `Spot` | 518 | review: merge |
| `Spring` | `springen` | 1,356 | review: merge |
| `Springen` | `springen` | 1,096 | review: merge |
| `Stammdat` | `Stammdaten` | 635 | review: merge |
| `Standardmäßig` | `standardmäßig` | 320 | review: merge |
| `Start-Up` | `Startup` | 510 | review: merge |
| `Start-up` | `Startup` | 2,846 | review: merge |
| `Start-ups` | `Startup` | 470 | review: merge |
| `Std` | `Stunde` | 969 | review: merge |
| `Steh` | `stehen` | 359 | review: merge |
| `Steroide` | `Steroid` | 498 | review: merge |
| `Stimmungsschwankunge` | `Stimmungsschwankung` | 633 | review: merge |
| `Stop` | `Stopp` | 2,216 | review: merge |
| `Strassenverkehr` | `Straßenverkehr` | 365 | review: merge |
| `Strg` | `Steuerung` | 547 | review: merge |
| `Sträng` | `Strang` | 131 | review: merge |
| `Studiengäng` | `Studiengang` | 4,107 | review: merge |
| `Suchergebnisse` | `Suchergebnis` | 283 | review: merge |
| `Suit` | `Suite` | 302 | review: merge |
| `Synergien` | `Synergie` | 765 | review: merge |
| `SÜD` | `Süd` | 720 | review: merge |
| `TAG` | `Tag#day` | 1,024 | review: merge |
| `TEAM` | `Team` | 612 | review: merge |
| `TEIL` | `Teil` | 471 | review: merge |
| `TIPP` | `Tipp` | 988 | review: merge |
| `TOP` | `Top` | 6,139 | review: merge |
| `Tabs` | `Tab` | 310 | review: merge |
| `Tauchgäng` | `Tauchgang` | 504 | review: merge |
| `Tausende` | `Tausend` | 1,872 | review: merge |
| `TeilnehmerInn` | `Teilnehmer` | 137 | review: merge |
| `Templat` | `Template` | 1,256 | review: merge |
| `Tigers` | `Tiger` | 701 | review: merge |
| `Tirols` | `Tirol` | 515 | review: merge |
| `Tischleucht` | `Tischleuchte` | 159 | review: merge |
| `Tokyo` | `Tokio` | 1,660 | review: merge |
| `Tomat` | `Tomate` | 558 | review: merge |
| `Total` | `total` | 2,932 | review: merge |
| `Touchscree` | `Touchscreen` | 1,025 | review: merge |
| `Turn` | `turnen` | 893 | review: merge |
| `Tv` | `TV` | 860 | review: merge |
| `Türki` | `Türkis` | 389 | review: merge |
| `UND` | `und` | 18,545 | review: merge |
| `UNTER` | `unter` | 263 | review: merge |
| `UPS` | `ups` | 1,412 | review: merge |
| `US` | `USA` | 6,719 | review: merge |
| `Umsetz` | `umsetzen` | 873 | review: merge |
| `Unkompliziert` | `unkompliziert` | 422 | review: merge |
| `Unternehmensdat` | `Unternehmensdaten` | 507 | review: merge |
| `Unternehmerinn` | `Unternehmer` | 602 | review: merge |
| `Ups` | `ups` | 804 | review: merge |
| `Urban` | `urban` | 3,342 | review: merge |
| `VIDEO` | `Video` | 658 | review: merge |
| `VIEL` | `viel` | 377 | review: merge |
| `VOM` | `vom` | 718 | review: merge |
| `VON` | `von` | 5,276 | review: merge |
| `VOR` | `vor` | 1,375 | review: merge |
| `Vanilleschot` | `Vanilleschote` | 125 | review: merge |
| `Variz` | `Varize` | 1,937 | review: merge |
| `Vegan` | `vegan` | 1,493 | review: merge |
| `Ven` | `Vene` | 1,792 | review: merge |
| `Verbesser` | `verbessern` | 342 | review: merge |
| `Verbraucherinn` | `Verbraucher` | 520 | review: merge |
| `Verfehlunge` | `Verfehlung` | 501 | review: merge |
| `Verguetung` | `Vergütung` | 346 | review: merge |
| `Verschuld` | `verschulden` | 1,369 | review: merge |
| `Verstrickunge` | `Verstrickung` | 139 | review: merge |
| `Vital` | `vital` | 963 | review: merge |
| `Vorab` | `vorab` | 1,484 | review: merge |
| `Vorlieg` | `vorliegen` | 2,731 | review: merge |
| `Vorraussetzunge` | `Voraussetzung` | 553 | review: merge |
| `Vorstoss` | `Vorstoß` | 361 | review: merge |
| `W-LAN` | `WLAN` | 935 | review: merge |
| `W-Lan` | `WLAN` | 861 | review: merge |
| `WARUM` | `warum` | 489 | review: merge |
| `WEG` | `weg` | 1,300 | review: merge |
| `WENN` | `wenn` | 719 | review: merge |
| `WER` | `wer` | 666 | review: merge |
| `WERDEN` | `werden` | 1,077 | review: merge |
| `WICHTIG` | `wichtig` | 1,298 | review: merge |
| `WIE` | `wie` | 2,414 | review: merge |
| `WIEDER` | `wieder` | 478 | review: merge |
| `WIEN` | `Wien` | 562 | review: merge |
| `WILLKOMMEN` | `willkommen` | 638 | review: merge |
| `WOW` | `wow` | 1,212 | review: merge |
| `Wachstumsrat` | `Wachstumsrate` | 469 | review: merge |
| `Wandleucht` | `Wandleuchte` | 283 | review: merge |
| `Wandmontag` | `Wandmontage` | 663 | review: merge |
| `Ward` | `werden` | 717 | review: merge |
| `Web-Browser` | `Webbrowser` | 642 | review: merge |
| `Web-Seite` | `Webseite` | 941 | review: merge |
| `Webcrwaler` | `Webcrawler` | 829 | review: merge |
| `Wechseljahr` | `Wechseljahre` | 1,536 | review: merge |
| `Wegweise` | `Wegweiser` | 2,232 | review: merge |
| `Weisse` | `weiß` | 970 | review: merge |
| `Weisswein` | `Weißwein` | 315 | review: merge |
| `Wel` | `Wels` | 1,246 | review: merge |
| `Wi-Fi` | `WiFi` | 1,271 | review: merge |
| `Wild` | `wild` | 6,213 | review: merge |
| `Wissenschaftlerinne` | `Wissenschaftler` | 388 | review: merge |
| `WoW` | `wow` | 1,142 | review: merge |
| `Wohlwolle` | `Wohlwollen` | 326 | review: merge |
| `Wurstwar` | `Wurstware` | 374 | review: merge |
| `Yeah` | `yeah` | 743 | review: merge |
| `Youtube-Kanal` | `YouTube-Kanal` | 477 | review: merge |
| `Youtube-Video` | `YouTube-Video` | 567 | review: merge |
| `ZEIT` | `Zeit` | 2,619 | review: merge |
| `ZUM` | `zu` | 2,347 | review: merge |
| `ZUR` | `zu` | 1,748 | review: merge |
| `Zahlungsdate` | `Zahlungsdaten` | 790 | review: merge |
| `Zahnbürst` | `Zahnbürste` | 564 | review: merge |
| `Zahnspang` | `Zahnspange` | 252 | review: merge |
| `Zertifizierunge` | `Zertifizierung` | 766 | review: merge |
| `Zufrieden` | `zufrieden` | 286 | review: merge |
| `Zugriffsdat` | `Zugriffsdaten` | 505 | review: merge |
| `Zuhör` | `zuhören` | 972 | review: merge |
| `Zuverlässig` | `zuverlässig` | 189 | review: merge |
| `Zwischendurch` | `zwischendurch` | 379 | review: merge |
| `Zähneputz` | `Zähneputzen` | 529 | review: merge |
| `abhan` | `abhanden` | 189 | review: merge |
| `action` | `Action` | 597 | review: merge |
| `alle` | `all` | 3,865 | review: merge |
| `alleinerziehen` | `alleinerziehend` | 705 | review: merge |
| `allerbe` | `allerbest` | 178 | review: merge |
| `andr` | `ander` | 416 | review: merge |
| `anfallend` | `anfallen` | 4,376 | review: merge |
| `anfragend` | `anfragen` | 441 | review: merge |
| `atemberauben` | `atemberaubend` | 3,580 | review: merge |
| `ausbleibend` | `ausbleiben` | 420 | review: merge |
| `ausserdem` | `außerdem` | 5,891 | review: merge |
| `ausserordentlich` | `außerordentlich` | 1,097 | review: merge |
| `bahnbrechen` | `bahnbrechend` | 603 | review: merge |
| `beieinan` | `beieinander` | 77 | review: merge |
| `bequemen` | `bequem` | 1,558 | review: merge |
| `beschliessen` | `beschließen` | 309 | review: merge |
| `beschliesst` | `beschließen` | 366 | review: merge |
| `bewertet` | `bewerten` | 926 | review: merge |
| `bewölken` | `bewölkt` | 150 | review: merge |
| `bildgeben` | `bildgebend` | 364 | review: merge |
| `bit` | `Bit` | 731 | review: merge |
| `blin` | `blind` | 1,139 | review: merge |
| `boomend` | `boomen` | 513 | review: merge |
| `brilliant` | `brillant` | 430 | review: merge |
| `brüst` | `Brust` | 705 | review: merge |
| `business` | `Business` | 991 | review: merge |
| `ca` | `circa` | 8,743 | review: merge |
| `check` | `checken` | 702 | review: merge |
| `clonen` | `klonen` | 503 | review: merge |
| `deutschen` | `deutsch` | 496 | review: merge |
| `dezidieren` | `dezidiert` | 500 | review: merge |
| `dosierung` | `Dosierung` | 1,135 | review: merge |
| `draussen` | `draußen` | 3,059 | review: merge |
| `dünnen` | `dünn` | 595 | review: merge |
| `e-Commerce` | `E-Commerce` | 352 | review: merge |
| `e-Mail` | `E-Mail` | 832 | review: merge |
| `e-mail` | `E-Mail` | 1,687 | review: merge |
| `eMail-Adresse` | `E-Mail-Adresse` | 739 | review: merge |
| `einfliessen` | `einfließen` | 309 | review: merge |
| `einigermassen` | `einigermaßen` | 499 | review: merge |
| `einladung` | `Einladung` | 1,232 | review: merge |
| `entgegenstehend` | `entgegenstehen` | 546 | review: merge |
| `entstehend` | `entstehen` | 1,388 | review: merge |
| `entzündungshemmen` | `entzündungshemmend` | 478 | review: merge |
| `erfrag` | `erfragen` | 195 | review: merge |
| `faulen` | `faul` | 566 | review: merge |
| `first` | `First` | 1,370 | review: merge |
| `flachen` | `flach` | 660 | review: merge |
| `fliesst` | `fließen` | 682 | review: merge |
| `folgendermaß` | `folgendermaßen` | 741 | review: merge |
| `fr` | `für` | 15,213 | review: merge |
| `frisur` | `Frisur` | 575 | review: merge |
| `fun` | `Fun` | 834 | review: merge |
| `füreinand` | `füreinander` | 382 | review: merge |
| `generika` | `Generikum` | 1,384 | review: merge |
| `geniesst` | `genießen` | 757 | review: merge |
| `gezahlt` | `zahlen` | 1,561 | review: merge |
| `giessen` | `gießen` | 392 | review: merge |
| `girl` | `Girl` | 581 | review: merge |
| `gleichermassen` | `gleichermaßen` | 465 | review: merge |
| `großhandel` | `Großhandel` | 727 | review: merge |
| `hd` | `HD` | 980 | review: merge |
| `hiess` | `heißen` | 1,155 | review: merge |
| `iMMER` | `immer` | 1,015 | review: merge |
| `jed` | `jeder` | 2,057 | review: merge |
| `jedwed` | `jedweder` | 1,964 | review: merge |
| `karieren` | `kariert` | 781 | review: merge |
| `koennte` | `können` | 488 | review: merge |
| `krampfadern` | `Krampfader` | 605 | review: merge |
| `köln` | `Köln` | 766 | review: merge |
| `küch` | `Küche` | 837 | review: merge |
| `langanhalten` | `langanhaltend` | 382 | review: merge |
| `led` | `LED` | 1,091 | review: merge |
| `level` | `Level` | 663 | review: merge |
| `like` | `Like` | 2,001 | review: merge |
| `look` | `Look` | 625 | review: merge |
| `länderübergreifen` | `länderübergreifend` | 224 | review: merge |
| `mangelnd` | `mangeln` | 2,243 | review: merge |
| `menschenverachten` | `menschenverachtend` | 92 | review: merge |
| `most` | `Most` | 417 | review: merge |
| `multipl` | `multipel` | 516 | review: merge |
| `mutmasslich` | `mutmaßlich` | 409 | review: merge |
| `männ` | `Mann` | 2,021 | review: merge |
| `nchst` | `nächst` | 93 | review: merge |
| `neuest` | `neu` | 2,233 | review: merge |
| `news` | `News` | 1,894 | review: merge |
| `nullen` | `null` | 513 | review: merge |
| `part` | `Part` | 1,175 | review: merge |
| `partn` | `Partner` | 908 | review: merge |
| `partnersuch` | `Partnersuche` | 2,652 | review: merge |
| `pdf-Datei` | `PDF-Datei` | 774 | review: merge |
| `preisvergleich` | `Preisvergleich` | 1,007 | review: merge |
| `probi` | `probieren` | 517 | review: merge |
| `probl` | `Problem` | 150 | review: merge |
| `raffinieren` | `raffiniert` | 3,416 | review: merge |
| `raum` | `Raum` | 13,039 | review: merge |
| `rechtssich` | `rechtssicher` | 580 | review: merge |
| `reichern` | `reich` | 577 | review: merge |
| `retweets` | `Retweet` | 741 | review: merge |
| `run` | `Run` | 498 | review: merge |
| `sass` | `sitzen` | 508 | review: merge |
| `sauern` | `sauer` | 240 | review: merge |
| `schaltfläch` | `Schaltfläche` | 930 | review: merge |
| `schiesst` | `schießen` | 314 | review: merge |
| `schlafzimm` | `Schlafzimmer` | 1,566 | review: merge |
| `schliesslich` | `schließlich` | 1,229 | review: merge |
| `schnöd` | `schnöde` | 544 | review: merge |
| `schwanz` | `Schwanz` | 3,126 | review: merge |
| `see` | `See#Masc` | 1,136 | review: merge |
| `serv` | `Server` | 598 | review: merge |
| `set` | `Set` | 1,259 | review: merge |
| `sex` | `Sex` | 13,388 | review: merge |
| `singl` | `Single#Masc` | 347 | review: merge |
| `skill` | `Skill` | 469 | review: merge |
| `skills` | `Skill` | 638 | review: merge |
| `softwar` | `Software` | 627 | review: merge |
| `somm` | `Sommer` | 867 | review: merge |
| `stern` | `Stern` | 767 | review: merge |
| `stop` | `Stopp` | 419 | review: merge |
| `strengen` | `streng` | 102 | review: merge |
| `support` | `Support` | 751 | review: merge |
| `swingerclub` | `Swingerclub` | 1,124 | review: merge |
| `talk` | `Talk` | 473 | review: merge |
| `taste` | `Taste` | 218 | review: merge |
| `teilweis` | `teilweise` | 1,085 | review: merge |
| `touch` | `Touch` | 676 | review: merge |
| `tour` | `Tour` | 619 | review: merge |
| `tub` | `Tube` | 141 | review: merge |
| `umweltschonen` | `umweltschonend` | 1,000 | review: merge |
| `unbewus` | `unbewusst` | 166 | review: merge |
| `ungeheur` | `ungeheuer` | 1,048 | review: merge |
| `unterschätzend` | `unterschätzen` | 324 | review: merge |
| `vertuen` | `vertun` | 576 | review: merge |
| `verwinkeln` | `verwinkelt` | 711 | review: merge |
| `vorhergehen` | `vorhergehend` | 1,331 | review: merge |
| `waere` | `sein` | 466 | review: merge |
| `wandtattoo` | `Wandtattoo` | 211 | review: merge |
| `wasserabweisen` | `wasserabweisend` | 1,000 | review: merge |
| `weisse` | `weiß` | 1,376 | review: merge |
| `weiterentwickel` | `weiterentwickeln` | 308 | review: merge |
| `weltgroß` | `weltgrößt` | 1,437 | review: merge |
| `who` | `WHO` | 1,194 | review: merge |
| `wohnung` | `Wohnung` | 3,228 | review: merge |
| `wohnungen` | `Wohnung` | 834 | review: merge |
| `wohnzimm` | `Wohnzimmer` | 959 | review: merge |
| `zukunftsweisen` | `zukunftsweisend` | 959 | review: merge |
| `zustehend` | `zustehen` | 944 | review: merge |
| `zweien` | `zwei` | 1,778 | review: merge |
| `zweithoch` | `zweithöchste` | 376 | review: merge |
| `Ändern` | `ändern` | 1,439 | review: merge |
| `Öle` | `Öl` | 719 | review: merge |
| `übereinan` | `übereinander` | 680 | review: merge |
| `übereinand` | `übereinander` | 129 | review: merge |
| `Ardenn` | `Ardennen` | 540 | review: merge |
| `begrün` | `begrünen` | 442 | review: merge |
| `Hautreizunge` | `Hautreizung` | 472 | review: merge |
| `Reisebüros` | `Reisebüro` | 505 | review: merge |
| `MANAGEMENT` | `Management` | 459 | review: merge |
| `SEITE` | `Seite` | 459 | review: merge |
| `Sozialangabe` | `Sozialabgabe` | 458 | review: merge |
| `Pigmentflecke` | `Pigmentfleck` | 459 | review: merge |
| `versteuernd` | `versteuern` | 458 | review: merge |
| `Jucke` | `jucken` | 326 | review: merge |
| `Service-Team` | `Serviceteam` | 459 | review: merge |
| `kontaktanzeig` | `Kontaktanzeige` | 415 | review: merge |
| `wochenen` | `Wochenende` | 476 | review: merge |
| `Vorverkaufsstell` | `Vorverkaufsstelle` | 69 | review: merge |
| `ÖSTERREICH` | `Österreich` | 455 | review: merge |
| `Casino-Spiel` | `Casinospiel` | 488 | review: merge |
| `Start-Ups` | `Startup` | 458 | review: merge |
| `eu` | `EU` | 638 | review: merge |
| `COMPUTER` | `Computer` | 453 | review: merge |
| `Sekundarstuf` | `Sekundarstufe` | 201 | review: merge |
| `trading` | `Trading` | 452 | review: merge |
| `Clouds` | `Cloud` | 451 | review: merge |
| `Internet-Auftritt` | `Internetauftritt` | 451 | review: merge |
| `e-Bikes` | `E-Bike` | 67 | review: merge |
| `Klug` | `klug` | 412 | review: merge |
| `Befestig` | `befestigen` | 640 | review: merge |
| `Freitagmorge` | `Freitagmorgen` | 553 | review: merge |
| `Nude` | `nude` | 558 | review: merge |
| `diplomieren` | `diplomiert` | 449 | review: merge |
| `siebent` | `siebte` | 98 | review: merge |
| `Kinderbecke` | `Kinderbecken` | 449 | review: merge |
| `Basiswisse` | `Basiswissen` | 1,073 | review: merge |
| `MitarbeiterInnen` | `Mitarbeiter` | 2,233 | review: merge |
| `nicht-kommerziell` | `nichtkommerziell` | 442 | review: merge |
| `AktivistInnen` | `Aktivist` | 991 | review: merge |
| `Plug-In` | `Plugin` | 443 | review: merge |
| `Einleg` | `einlegen` | 293 | review: merge |
| `Heimtextilie` | `Heimtextilien` | 441 | review: merge |
| `RECHT` | `Recht` | 441 | review: merge |
| `Schulferie` | `Schulferien` | 353 | review: merge |
| `Add-Ons` | `Add-on` | 439 | review: merge |
| `nebenh` | `nebenher` | 978 | review: merge |
| `Exclusive` | `exklusiv` | 468 | review: merge |
| `Extensions` | `Extension` | 714 | review: merge |
| `Telefonate` | `Telefonat` | 392 | review: merge |
| `Anfahr` | `anfahren` | 216 | review: merge |
| `KundInnen` | `Kunde#Masc` | 519 | review: merge |
| `Lan` | `LAN` | 419 | review: merge |
| `AFD` | `AfD` | 434 | review: merge |
| `Transportier` | `transportieren` | 252 | review: merge |
| `hannov` | `Hannover` | 118 | review: merge |
| `lebensretten` | `lebensrettend` | 288 | review: merge |
| `Fehlerbehebunge` | `Fehlerbehebung` | 288 | review: merge |
| `FRAGEN` | `Frage` | 436 | review: merge |
| `Hellsehe` | `Hellsehen` | 410 | review: merge |
| `START` | `Start` | 427 | review: merge |
| `Synchronisier` | `synchronisieren` | 255 | review: merge |
| `Tavern` | `Taverne` | 349 | review: merge |
| `selbstreden` | `selbstredend` | 347 | review: merge |
| `Social-Media` | `Social Media` | 424 | review: merge |
| `namenhaft` | `namhaft` | 329 | review: merge |
| `Überschreit` | `überschreiten` | 608 | review: merge |
| `KINDER` | `Kind` | 424 | review: merge |
| `herauskristallisi` | `herauskristallisieren` | 423 | review: merge |
| `Kaffeetrinke` | `Kaffeetrinken` | 435 | review: merge |
| `Töt` | `töten` | 452 | review: merge |
| `body` | `Body` | 421 | review: merge |
| `BUSINESS` | `Business` | 422 | review: merge |
| `Nutzungsdat` | `Nutzungsdaten` | 403 | review: merge |
| `Schuppenflecht` | `Schuppenflechte` | 1,180 | review: merge |
| `Eckdat` | `Eckdaten` | 1,145 | review: merge |
| `Expertinn` | `Experte` | 227 | review: merge |
| `LKW-Fahrer` | `Lkw-Fahrer` | 429 | review: merge |
| `Tabellenzweit` | `Tabellenzweite` | 419 | review: merge |
| `ENDLICH` | `endlich` | 418 | review: merge |
| `mind` | `mindestens` | 419 | review: merge |
| `MWST` | `Mehrwertsteuer` | 417 | review: merge |
| `Planschbecke` | `Planschbecken` | 419 | review: merge |
| `Weiters` | `weiters` | 1,448 | review: merge |
| `anzuwendend` | `anwenden` | 353 | review: merge |
| `büch` | `Buch` | 408 | review: merge |
| `Din` | `DIN` | 411 | review: merge |
| `Gefickt` | `ficken` | 395 | review: merge |
| `Scharf` | `scharf` | 529 | review: merge |
| `T-shirt` | `T-Shirt` | 228 | review: merge |
| `EWE` | `Ewe` | 414 | review: merge |
| `UNTERNEHMEN` | `Unternehmen` | 414 | review: merge |
| `Geschäftsstell` | `Geschäftsstelle` | 498 | review: merge |
| `essbereich` | `Essbereich` | 135 | review: merge |
| `Aufsetz` | `aufsetzen` | 556 | review: merge |
| `Kundennutz` | `Kundennutzen` | 446 | review: merge |
| `Auschecke` | `auschecken` | 409 | review: merge |
| `Chill` | `chillen` | 668 | review: merge |
| `FREI` | `frei` | 411 | review: merge |
| `Kürbiskerne` | `Kürbiskern` | 441 | review: merge |
| `WIRKLICH` | `wirklich` | 411 | review: merge |
| `Monatsrat` | `Monatsrate` | 135 | review: merge |
| `TUN` | `tun` | 410 | review: merge |
| `VIA` | `via` | 412 | review: merge |
| `Bilddat` | `Bilddaten` | 409 | review: merge |
| `CLUB` | `Club` | 407 | review: merge |
| `Gewerbeimmobilien` | `Gewerbeimmobilie` | 81 | review: merge |
| `Fortan` | `fortan` | 407 | review: merge |
| `Gesichtscrem` | `Gesichtscreme` | 349 | review: merge |
| `Satellite` | `Satellit` | 408 | review: merge |
| `speed` | `Speed` | 403 | review: merge |
| `KAUFEN` | `kaufen` | 403 | review: merge |
| `Must-have` | `Must-Have` | 405 | review: merge |
| `Web-Sit` | `Website` | 162 | review: merge |
| `WOHNEN` | `wohnen` | 402 | review: merge |
| `Eislaufen` | `eislaufen` | 212 | review: merge |
| `AntifaschistInnen` | `Antifaschist` | 855 | review: merge |
| `Klickrat` | `Klickrate` | 398 | review: merge |
| `Spiegelunge` | `Spiegelung` | 401 | review: merge |
| `Pancakes` | `Pancake` | 391 | review: merge |
| `Pendelleucht` | `Pendelleuchte` | 204 | review: merge |
| `Brustwarz` | `Brustwarze` | 1,016 | review: merge |
| `EU-Datenschutzgrundverordnung` | `EU-Datenschutz-Grundverordnung` | 396 | review: merge |
| `portabl` | `portabel` | 491 | review: merge |
| `EFH` | `Einfamilienhaus` | 395 | review: merge |
| `IT-Services` | `IT-Service` | 396 | review: merge |
| `Internet-Zugang` | `Internetzugang` | 395 | review: merge |
| `Frühschoppe` | `Frühschoppen` | 502 | review: merge |
| `Initial` | `initial` | 395 | review: merge |
| `Monitore` | `Monitor` | 1,091 | review: merge |
| `fü` | `für` | 413 | review: merge |
| `BAD` | `Bad` | 375 | review: merge |
| `DIGITAL` | `digital` | 387 | review: merge |
| `Vorhofflimmer` | `Vorhofflimmern` | 454 | review: merge |
| `massag` | `Massage` | 189 | review: merge |
| `Malereie` | `Malerei` | 403 | review: merge |
| `Ziernäht` | `Ziernaht` | 333 | review: merge |
| `Prof` | `Professor` | 425 | review: merge |
| `Spielstätt` | `Spielstätte` | 382 | review: merge |
| `branchenübergreifen` | `branchenübergreifend` | 317 | review: merge |
| `Absterbe` | `absterben` | 382 | review: merge |
| `Mamma` | `Mama` | 379 | review: merge |
| `Service-Center` | `Servicecenter` | 387 | review: merge |
| `ebendies` | `ebendieser` | 206 | review: merge |
| `zukunftssich` | `zukunftssicher` | 429 | review: merge |
| `Backlinks` | `Backlink` | 131 | review: merge |
| `Produzier` | `produzieren` | 359 | review: merge |
| `SPIEL` | `Spiel` | 376 | review: merge |
| `Stickereie` | `Stickerei` | 600 | review: merge |
| `Exportier` | `exportieren` | 699 | review: merge |
| `Wdr` | `WDR` | 394 | review: merge |
| `Gesundheitsfrag` | `Gesundheitsfrage` | 387 | review: merge |
| `Installateure` | `Installateur` | 268 | review: merge |
| `feuchtigkeitsspenden` | `feuchtigkeitsspendend` | 396 | review: merge |
| `KONTAKT` | `Kontakt` | 375 | review: merge |
| `Stallunge` | `Stallung` | 375 | review: merge |
| `Crews` | `Crew` | 403 | review: merge |
| `Mop` | `Mops` | 161 | review: merge |
| `Wasserbecke` | `Wasserbecken` | 373 | review: merge |
| `Eintret` | `eintreten` | 436 | review: merge |
| `Incentives` | `Incentive` | 336 | review: merge |
| `Langlebig` | `langlebig` | 372 | review: merge |
| `Massachusett` | `Massachusetts` | 668 | review: merge |
| `Patientendat` | `Patientendaten` | 268 | review: merge |
| `cash` | `Cash` | 374 | review: merge |
| `Mitsegel` | `mitsegeln` | 70 | review: merge |
| `minimal-invasiv` | `minimalinvasiv` | 338 | review: merge |
| `Übertragungsrat` | `Übertragungsrate` | 250 | review: merge |
| `nachleg` | `nachlegen` | 157 | review: merge |
| `Aerosole` | `Aerosol` | 342 | review: merge |
| `Rundgäng` | `Rundgang` | 417 | review: merge |
| `timelin` | `Timeline` | 382 | review: merge |
| `Domain-Name` | `Domainname` | 365 | review: merge |
| `Online-Casinos` | `Online-Casino` | 66 | review: merge |
| `Streitereie` | `Streiterei` | 453 | review: merge |
| `selbstsich` | `selbstsicher` | 474 | review: merge |
| `Lässig` | `lässig` | 368 | review: merge |
| `Staunäs` | `Staunässe` | 151 | review: merge |
| `EXTRA` | `extra` | 365 | review: merge |
| `Fußball-Verband` | `Fußballverband` | 365 | review: merge |
| `Gründerinne` | `Gründer` | 421 | review: merge |
| `Membrane` | `Membran` | 458 | review: merge |
| `Zistern` | `Zisterne` | 368 | review: merge |
| `inch` | `Inch` | 384 | review: merge |
| `senior` | `Senior` | 211 | review: merge |
| `Bye` | `bye` | 364 | review: merge |
| `URTEIL` | `Urteil` | 363 | review: merge |
| `Mitsing` | `mitsingen` | 562 | review: merge |
| `POLO` | `Polo` | 362 | review: merge |
| `Rückenlehn` | `Rückenlehne` | 93 | review: merge |
| `IMMOBILIEN` | `Immobilie` | 361 | review: merge |
| `Interfaces` | `Interface` | 397 | review: merge |
| `BEACHTEN` | `beachten` | 360 | review: merge |
| `LAND` | `Land` | 360 | review: merge |
| `NIEMALS` | `niemals` | 360 | review: merge |
| `Selbstmontag` | `Selbstmontage` | 361 | review: merge |
| `oberfläch` | `Oberfläche` | 281 | review: merge |
| `Wellness-Bereich` | `Wellnessbereich` | 358 | review: merge |
| `untergehend` | `untergehen` | 349 | review: merge |
| `Bettwanz` | `Bettwanze` | 90 | review: merge |
| `Logfiles` | `Logfile` | 864 | review: merge |
| `Professorinn` | `Professorin` | 203 | review: merge |
| `Lau` | `lau` | 356 | review: merge |
| `AUCH` | `auch` | 228 | review: merge |
| `Bolschewiki` | `Bolschewik` | 362 | review: merge |
| `MAL` | `mal` | 355 | review: merge |
| `SHOP` | `Shop` | 355 | review: merge |
| `VOLKES` | `Volk` | 355 | review: merge |
| `Ballerinas` | `Ballerina` | 806 | review: merge |
| `NA` | `na` | 372 | review: merge |
| `AUFGABEN` | `Aufgabe` | 352 | review: merge |
| `Blog-Artikel` | `Blogartikel` | 347 | review: merge |
| `Flavonoide` | `Flavonoid` | 347 | review: merge |
| `RICHTIG` | `richtig` | 352 | review: merge |
| `SPAM` | `Spam` | 352 | review: merge |
| `COVID` | `Covid` | 351 | review: merge |
| `Erwachsenwerde` | `Erwachsenwerden` | 351 | review: merge |
| `Flander` | `Flandern` | 342 | review: merge |
| `DREI` | `drei` | 179 | review: merge |
| `Musikhör` | `Musikhören` | 353 | review: merge |
| `Stadtverordnet` | `Stadtverordnete` | 134 | review: merge |
| `review` | `Review` | 300 | review: merge |
| `Alleinreisendim` | `alleinreisend` | 348 | review: merge |
| `brows` | `Browser` | 168 | review: merge |
| `Bundesliga-Spiel` | `Bundesligaspiel` | 349 | review: merge |
| `Download-Bereich` | `Downloadbereich` | 352 | review: merge |
| `Print-Ausgabe` | `Printausgabe` | 347 | review: merge |
| `Geiles` | `geil` | 348 | review: merge |
| `Web-Anwendung` | `Webanwendung` | 347 | review: merge |
| `match` | `Match` | 347 | review: merge |
| `Ionen` | `Ion` | 569 | review: merge |
| `Alias` | `alias` | 310 | review: merge |
| `BLZ` | `Bankleitzahl` | 343 | review: merge |
| `Limett` | `Limette` | 439 | review: merge |
| `ANWENDUNG` | `Anwendung` | 342 | review: merge |
| `Pantolett` | `Pantolette` | 360 | review: merge |
| `Spülbecke` | `Spülbecken` | 323 | review: merge |
| `Wunderlich` | `wunderlich` | 361 | review: merge |
| `ARBEIT` | `Arbeit` | 340 | review: merge |
| `Gedankengäng` | `Gedankengang` | 258 | review: merge |
| `Informationssysteme` | `Informationssystem` | 72 | review: merge |
| `Master-Studiengänge` | `Masterstudiengang` | 117 | review: merge |
| `Atembeschwerde` | `Atembeschwerden` | 315 | review: merge |
| `Beats` | `Beat` | 132 | review: merge |
| `DIREKT` | `direkt` | 339 | review: merge |
| `TOUR` | `Tour` | 339 | review: merge |
| `Trainerinne` | `Trainer` | 382 | review: merge |
| `rigid` | `rigide` | 341 | review: merge |
| `Citronensäure` | `Zitronensäure` | 338 | review: merge |
| `Feuchtigkeitscrem` | `Feuchtigkeitscreme` | 162 | review: merge |
| `überdi` | `überdies` | 345 | review: merge |
| `BESCHREIBUNG` | `Beschreibung` | 337 | review: merge |
| `Barfuß` | `barfuß` | 265 | review: merge |
| `Brasil` | `Brasilien` | 341 | review: merge |
| `Corpus` | `Korpus` | 337 | review: merge |
| `SALE` | `Sale` | 337 | review: merge |
| `multiple` | `multipel` | 379 | review: merge |
| `xxl` | `XXL` | 337 | review: merge |
| `Autoteile` | `Autoteil` | 105 | review: merge |
| `Caramel` | `Karamell` | 336 | review: merge |
| `Linear` | `linear` | 337 | review: merge |
| `Netzteile` | `Netzteil` | 179 | review: merge |
| `Ranze` | `Ranzen` | 332 | review: merge |
| `Referentinn` | `Referent` | 305 | review: merge |
| `Russ` | `Ruß` | 338 | review: merge |
| `Ufo` | `UFO` | 329 | review: merge |
| `VISION` | `Vision` | 336 | review: merge |
| `Zimbabwe` | `Simbabwe` | 337 | review: merge |
| `ARENA` | `Arena` | 335 | review: merge |
| `BOX` | `Box` | 335 | review: merge |
| `Euro-Land` | `Euroland` | 335 | review: merge |
| `HERZLICH` | `herzlich` | 335 | review: merge |
| `Kinderschmink` | `Kinderschminken` | 182 | review: merge |
| `Marktdat` | `Marktdaten` | 294 | review: merge |
| `Modular` | `modular` | 294 | review: merge |
| `maschin` | `Maschine` | 121 | review: merge |
| `Barmherzige` | `barmherzig` | 317 | review: merge |
| `Fickt` | `ficken` | 334 | review: merge |
| `Hint` | `hinten` | 404 | review: merge |
| `Top-Modell` | `Topmodell` | 336 | review: merge |
| `AddOn` | `Add-on` | 332 | review: merge |
| `GEBRAUCHSINFORMATION` | `Gebrauchsinformation` | 332 | review: merge |
| `Internet-Verbindung` | `Internetverbindung` | 329 | review: merge |
| `Notebooks` | `Notebook` | 336 | review: merge |
| `INTERNATIONAL` | `international` | 134 | review: merge |
| `Waschlappe` | `Waschlappen` | 413 | review: merge |
| `Entrümpelunge` | `Entrümpelung` | 321 | review: merge |
| `Bafög` | `BAföG` | 324 | review: merge |
| `Sprachreisen` | `Sprachreise` | 811 | review: merge |
| `steifen` | `steif` | 1,084 | review: merge |
| `motor` | `Motor` | 799 | review: merge |
| `cod` | `Code` | 181 | review: merge |
| `fliessen` | `fließen` | 736 | review: merge |
| `verzichte` | `verzichten` | 722 | review: merge |
| `Erfassen` | `erfassen` | 509 | review: merge |
| `typ` | `Typ` | 1,006 | review: merge |
| `Trad` | `Trade` | 730 | review: merge |
| `erleuchtet` | `erleuchten` | 183 | review: merge |
| `gruppe` | `Gruppe` | 816 | review: merge |
| `aufgelöst` | `auflösen` | 800 | review: merge |
| `fitt` | `fit` | 715 | review: merge |
| `eingebracht` | `einbringen` | 348 | review: merge |
| `Kreativ` | `kreativ` | 893 | review: merge |
| `dargeboten` | `darbieten` | 798 | review: merge |
| `holz` | `Holz` | 799 | review: merge |
| `gescannt` | `scannen` | 302 | review: merge |
| `user` | `User` | 313 | review: merge |
| `Liquids` | `Liquid` | 465 | review: merge |
| `gesendet` | `senden` | 620 | review: merge |
| `Echte` | `echt` | 749 | review: merge |
| `lud` | `laden` | 140 | review: merge |
| `besprochen` | `besprechen` | 790 | review: merge |
| `Geschöpfe` | `Geschöpf` | 152 | review: merge |
| `Paarim` | `Paar` | 786 | review: merge |
| `Genial` | `genial` | 814 | review: merge |
| `Robust` | `robust` | 785 | review: merge |
| `orangen` | `orange` | 352 | review: merge |
| `gebracht` | `bringen` | 403 | review: merge |
| `herausgenommen` | `herausnehmen` | 694 | review: merge |
| `solls` | `sollen` | 795 | review: merge |
| `sperma` | `Sperma` | 774 | review: merge |
| `ebook` | `E-Book` | 804 | review: merge |
| `Konfiguriere` | `konfigurieren` | 215 | review: merge |
| `Zusammengefasst` | `zusammenfassen` | 756 | review: merge |
| `verstellbaren` | `verstellbar` | 552 | review: merge |
| `Okt` | `Oktober` | 780 | review: merge |
| `ausbalanciert` | `ausbalancieren` | 399 | review: merge |
| `mchte` | `mögen` | 716 | review: merge |
| `Organisieren` | `organisieren` | 441 | review: merge |
| `ernannt` | `ernennen` | 63 | review: merge |
| `Ausszeichnungssprache` | `Auszeichnungssprache` | 777 | review: merge |
| `druck` | `Druck` | 992 | review: merge |
| `rock` | `Rock` | 729 | review: merge |
| `dellen` | `Delle` | 770 | review: merge |
| `schaun` | `schauen` | 775 | review: merge |
| `erfasste` | `erfassen` | 309 | review: merge |
| `weiber` | `Weib` | 772 | review: merge |
| `begrüsst` | `begrüßen` | 777 | review: merge |
| `äusser` | `äußere` | 208 | review: merge |
| `boden` | `Boden` | 745 | review: merge |
| `nummeriert` | `nummerieren` | 554 | review: merge |
| `weihnachten` | `Weihnachten` | 747 | review: merge |
| `Rundum` | `rundum` | 742 | review: merge |
| `schn` | `schön` | 753 | review: merge |
| `Bademäntel` | `Bademantel` | 705 | review: merge |
| `gedanken` | `Gedanke` | 588 | review: merge |
| `gehörend` | `gehören` | 87 | review: merge |
| `Pur` | `pur` | 763 | review: merge |
| `drück` | `drücken` | 387 | review: merge |
| `gutschein` | `Gutschein` | 752 | review: merge |
| `lsst` | `lassen` | 760 | review: merge |
| `adaptiert` | `adaptieren` | 380 | review: merge |
| `funktion` | `Funktion` | 689 | review: merge |
| `öffnend` | `öffnen` | 106 | review: merge |
| `Fünfter` | `fünfte` | 752 | review: merge |
| `regierend` | `regieren` | 200 | review: merge |
| `umschlossen` | `umschließen` | 780 | review: merge |
| `exclusiv` | `exklusiv` | 829 | review: merge |
| `schul` | `Schule` | 118 | review: merge |
| `erwartend` | `erwarten` | 97 | review: merge |
| `stielen` | `Stiel` | 755 | review: merge |
| `Polar` | `polar` | 743 | review: merge |
| `Komisch` | `komisch` | 769 | review: merge |
| `anläßlich` | `anlässlich` | 752 | review: merge |
| `tiefst` | `tief` | 86 | review: merge |
| `Hausbesuche` | `Hausbesuch` | 718 | review: merge |
| `Musste` | `müssen` | 764 | review: merge |
| `Nee` | `nee` | 277 | review: merge |
| `recherchiert` | `recherchieren` | 80 | review: merge |
| `Sehenswert` | `sehenswert` | 1,122 | review: merge |
| `Wissenschaftliche` | `wissenschaftlich` | 659 | review: merge |
| `Mint` | `mint` | 768 | review: merge |
| `kämpfe` | `kämpfen` | 411 | review: merge |
| `mitversichert` | `mitversichern` | 751 | review: merge |
| `rat` | `Rat` | 520 | review: merge |
| `Insoweit` | `insoweit` | 714 | review: merge |
| `Eingreifen` | `eingreifen` | 532 | review: merge |
| `Fränkische` | `fränkisch` | 272 | review: merge |
| `wirkung` | `Wirkung` | 750 | review: merge |
| `Übernacht` | `übernachten` | 591 | review: merge |
| `hund` | `Hund` | 820 | review: merge |
| `Angenehm` | `angenehm` | 733 | review: merge |
| `Bzw` | `beziehungsweise` | 739 | review: merge |
| `arzt` | `Arzt` | 759 | review: merge |
| `bitcoin` | `Bitcoin` | 729 | review: merge |
| `liste` | `Liste` | 653 | review: merge |
| `programm` | `Programm` | 765 | review: merge |
| `beauftragt` | `Beauftragte` | 724 | review: merge |
| `usb` | `USB` | 829 | review: merge |
| `famili` | `Familie` | 91 | review: merge |
| `orgasmus` | `Orgasmus` | 733 | review: merge |
| `Zertifizierte` | `zertifiziert` | 757 | review: merge |
| `Ausziehe` | `ausziehen` | 671 | review: merge |
| `fan` | `Fan` | 876 | review: merge |
| `feien` | `gefeit` | 736 | review: merge |
| `mchten` | `möchten` | 720 | review: merge |
| `Beende` | `beenden` | 739 | review: merge |
| `inkl` | `inklusive` | 1,540 | review: merge |
| `verfügung` | `Verfügung` | 727 | review: merge |
| `wrde` | `werden` | 696 | review: merge |
| `Weihnacht` | `Weihnachten` | 788 | review: merge |
| `ham` | `haben` | 741 | review: merge |
| `lösung` | `Lösung` | 608 | review: merge |
| `Gurk` | `Gurke` | 72 | review: merge |
| `getönt` | `tönen` | 636 | review: merge |
| `beschädigt` | `beschädigen` | 504 | review: merge |
| `geölt` | `ölen` | 756 | review: merge |
| `kontakte` | `Kontakt` | 185 | review: merge |
| `gedreht` | `drehen` | 452 | review: merge |
| `Entladen` | `entladen` | 734 | review: merge |
| `kryptowährungen` | `Kryptowährung` | 889 | review: merge |
| `schiessen` | `schießen` | 666 | review: merge |
| `Riß` | `Riss` | 752 | review: merge |
| `bestickt` | `besticken` | 395 | review: merge |
| `bissel` | `bisschen` | 722 | review: merge |
| `glas` | `Glas` | 435 | review: merge |
| `hinzugekommen` | `hinzukommen` | 799 | review: merge |
| `schoen` | `schön` | 966 | review: merge |
| `einsatz` | `Einsatz` | 698 | review: merge |
| `Birk` | `Birke` | 687 | review: merge |
| `Nachfahr` | `Nachfahre` | 768 | review: merge |
| `darber` | `darüber` | 507 | review: merge |
| `dildo` | `Dildo` | 713 | review: merge |
| `gechipt` | `chippen` | 718 | review: merge |
| `vermindert` | `vermindern` | 713 | review: merge |
| `iPads` | `iPad` | 170 | review: merge |
| `Österreichischer` | `österreichisch` | 713 | review: merge |
| `deko` | `Deko` | 727 | review: merge |
| `Treu` | `treu` | 715 | review: merge |
| `ausgeübt` | `ausüben` | 711 | review: merge |
| `infiziert` | `infizieren` | 716 | review: merge |
| `magazin` | `Magazin` | 733 | review: merge |
| `verstrickt` | `verstricken` | 65 | review: merge |
| `Kelt` | `Kelte` | 716 | review: merge |
| `solang` | `solange` | 711 | review: merge |
| `gewaschen` | `waschen` | 589 | review: merge |
| `Prüfe` | `prüfen` | 626 | review: merge |
| `abgelehnt` | `ablehnen` | 417 | review: merge |
| `aktualisiert` | `aktualisieren` | 696 | review: merge |
| `gelangt` | `gelangen` | 1,031 | review: merge |
| `revidiert` | `revidieren` | 217 | review: merge |
| `gepresst` | `pressen` | 682 | review: merge |
| `tasch` | `Tasche` | 788 | review: merge |
| `eingeschaltet` | `einschalten` | 607 | review: merge |
| `getreten` | `treten` | 441 | review: merge |
| `Grübel` | `grübeln` | 602 | review: merge |
| `Zapfe` | `Zapfen` | 792 | review: merge |
| `Biet` | `bieten` | 661 | review: merge |
| `blowjob` | `Blowjob` | 656 | review: merge |
| `gewicht` | `Gewicht` | 710 | review: merge |
| `stehn` | `stehen` | 654 | review: merge |
| `Phantasien` | `Phantasie` | 689 | review: merge |
| `geschicht` | `Geschichte` | 193 | review: merge |
| `gewiß` | `gewiss` | 724 | review: merge |
| `beworben` | `bewerben` | 696 | review: merge |
| `option` | `Option` | 768 | review: merge |
| `unsern` | `unser` | 593 | review: merge |
| `versch` | `verschieden` | 692 | review: merge |
| `content` | `Content` | 696 | review: merge |
| `zustzlich` | `zusätzlich` | 705 | review: merge |
| `kreuz` | `Kreuz` | 697 | review: merge |
| `exponieren` | `exponiert` | 695 | review: merge |
| `gleichmässig` | `gleichmäßig` | 724 | review: merge |
| `verregnen` | `verregnet` | 693 | review: merge |
| `HABEN` | `haben` | 354 | review: merge |
| `geschildert` | `schildern` | 398 | review: merge |
| `weils` | `weil` | 756 | review: merge |
| `Charakteristisch` | `charakteristisch` | 696 | review: merge |
| `Energetische` | `energetisch` | 484 | review: merge |
| `optionen` | `Option` | 617 | review: merge |
| `sohn` | `Sohn` | 553 | review: merge |
| `unserm` | `unser` | 698 | review: merge |
| `Rhodo` | `Rhodos` | 262 | review: merge |
| `profil` | `Profil` | 719 | review: merge |
| `öden` | `öde` | 679 | review: merge |
| `Nö` | `nö` | 68 | review: merge |
| `aufgeladen` | `aufladen` | 682 | review: merge |
| `beleuchtet` | `beleuchten` | 687 | review: merge |
| `stein` | `Stein` | 568 | review: merge |
| `wiedermal` | `wieder` | 679 | review: merge |
| `Mitunter` | `mitunter` | 884 | review: merge |
| `beziehung` | `Beziehung` | 664 | review: merge |
| `Badische` | `badisch` | 524 | review: merge |
| `Grossteil` | `Großteil` | 681 | review: merge |
| `siehts` | `sehen` | 682 | review: merge |
| `ausgegeben` | `ausgeben` | 685 | review: merge |
| `Eur` | `Euro` | 681 | review: merge |
| `Herrlich` | `herrlich` | 144 | review: merge |
| `Kasern` | `Kaserne` | 726 | review: merge |
| `Nirgendwo` | `nirgendwo` | 1,103 | review: merge |
| `modell` | `Modell` | 724 | review: merge |
| `talentierte` | `talentiert` | 416 | review: merge |
| `besuch` | `Besuch` | 747 | review: merge |
| `bevollmächtigt` | `Bevollmächtigte` | 677 | review: merge |
| `eingeleitet` | `einleiten` | 418 | review: merge |
| `geblockt` | `blocken` | 68 | review: merge |
| `geäußert` | `äußern` | 210 | review: merge |
| `massgeblich` | `maßgeblich` | 696 | review: merge |
| `unterlagen` | `Unterlage` | 585 | review: merge |
| `Permanent` | `permanent` | 692 | review: merge |
| `Anonym` | `anonym` | 674 | review: merge |
| `Wifi` | `WiFi` | 595 | review: merge |
| `kredit` | `Kredit` | 674 | review: merge |
| `gekommen` | `kommen` | 670 | review: merge |
| `Cafe` | `Café` | 3,594 | review: merge |
| `gesandt` | `Gesandter` | 104 | review: merge |
| `udn` | `und` | 668 | review: merge |
| `Überleg` | `überlegen` | 125 | review: merge |
| `Dez` | `Dezember` | 497 | review: merge |
| `vorteil` | `Vorteil` | 691 | review: merge |
| `zukunft` | `Zukunft` | 667 | review: merge |
| `Haha` | `haha` | 113 | review: merge |
| `werte` | `Wert` | 716 | review: merge |
| `Cach` | `Cache` | 3,366 | review: merge |
| `fisch` | `Fisch` | 636 | review: merge |
| `name` | `Name` | 1,822 | review: merge |
| `unsr` | `unser` | 711 | review: merge |
| `Schreibe` | `Schreiben` | 62 | review: merge |
| `Apr` | `April` | 308 | review: merge |
| `Kalt` | `kalt` | 679 | review: merge |
| `Schwanger` | `schwanger` | 682 | review: merge |
| `webcam` | `Webcam` | 668 | review: merge |
| `Charakteristika` | `Charakteristikum` | 660 | review: merge |
| `Erneuerbare` | `erneuerbar` | 1,098 | review: merge |
| `guck` | `gucken` | 1,032 | review: merge |
| `freizuschalten` | `freischalten` | 609 | review: merge |
| `Appartment` | `Apartment` | 688 | review: merge |
| `stoff` | `Stoff` | 581 | review: merge |
| `Telefonisch` | `telefonisch` | 723 | review: merge |
| `hän` | `Hand` | 473 | review: merge |
| `scheiss` | `Scheiß` | 616 | review: merge |
| `spielzeug` | `Spielzeug` | 536 | review: merge |
| `Golfe` | `golfen` | 385 | review: merge |
| `geilst` | `geil` | 396 | review: merge |
| `sooooo` | `so` | 652 | review: merge |
| `Längst` | `längst` | 1,067 | review: merge |
| `Reflektion` | `Reflexion` | 653 | review: merge |
| `hochgeladen` | `hochladen` | 121 | review: merge |
| `zuwenig` | `wenig` | 666 | review: merge |
| `Ram` | `RAM` | 715 | review: merge |
| `begriff` | `Begriff` | 501 | review: merge |
| `datei` | `Datei` | 666 | review: merge |
| `gearbeitet` | `arbeiten` | 436 | review: merge |
| `Abhängig` | `abhängig` | 159 | review: merge |
| `Günstig` | `günstig` | 1,221 | review: merge |
| `anonymisierte` | `anonymisieren` | 896 | review: merge |
| `feinschleifen` | `Feinschliff` | 647 | review: merge |
| `Zitier` | `zitieren` | 393 | review: merge |
| `erkrankt` | `erkranken` | 746 | review: merge |
| `herangeführt` | `heranführen` | 376 | review: merge |
| `skaliert` | `skalieren` | 64 | review: merge |
| `Versende` | `versenden` | 1,451 | review: merge |
| `installiert` | `installieren` | 624 | review: merge |
| `nachlässt` | `nachlassen` | 646 | review: merge |
| `energie` | `Energie` | 629 | review: merge |
| `liebenswerte` | `liebenswert` | 357 | review: merge |
| `hinzugefügt` | `hinzufügen` | 644 | review: merge |
| `Teilnehmen` | `teilnehmen` | 824 | review: merge |
| `großgeschrieben` | `großschreiben` | 642 | review: merge |
| `geschmolzen` | `schmelzen` | 640 | review: merge |
| `machts` | `machen` | 636 | review: merge |
| `stil` | `Stil` | 653 | review: merge |
| `telefon` | `Telefon` | 653 | review: merge |
| `erster` | `erstere` | 770 | review: merge |
| `geparkt` | `parken` | 620 | review: merge |
| `versicherung` | `Versicherung` | 615 | review: merge |
| `vertrieben` | `vertreiben` | 454 | review: merge |
| `zerbrochen` | `zerbrechen` | 380 | review: merge |
| `Traurig` | `traurig` | 635 | review: merge |
| `reinigend` | `reinigen` | 608 | review: merge |
| `Zurücksetze` | `zurücksetzen` | 359 | review: merge |
| `Gastro` | `Gastronomie` | 633 | review: merge |
| `Spielmodi` | `Spielmodus` | 642 | review: merge |
| `dezente` | `dezent` | 524 | review: merge |
| `groe` | `groß` | 634 | review: merge |
| `Eiserne` | `eisern` | 631 | review: merge |
| `dreh` | `drehen` | 881 | review: merge |
| `gepflastert` | `pflastern` | 251 | review: merge |
| `kommentar` | `Kommentar` | 649 | review: merge |
| `login` | `Login` | 628 | review: merge |
| `subventioniert` | `subventionieren` | 245 | review: merge |
| `soetwas` | `so etwas` | 629 | review: merge |
| `ZUKUNFT` | `Zukunft` | 629 | review: merge |
| `Haselnuß` | `Haselnuss` | 502 | review: merge |
| `Optionale` | `optional` | 574 | review: merge |
| `beschenkt` | `Beschenkte` | 628 | review: merge |
| `Deaktivier` | `deaktivieren` | 552 | review: merge |
| `duch` | `durch` | 636 | review: merge |
| `nenn` | `nennen` | 661 | review: merge |
| `stillgelegt` | `stilllegen` | 73 | review: merge |
| `vll` | `vielleicht` | 630 | review: merge |
| `anleitung` | `Anleitung` | 628 | review: merge |
| `abgestellt` | `abstellen` | 552 | review: merge |
| `aufgetreten` | `auftreten` | 605 | review: merge |
| `fenster` | `Fenster` | 454 | review: merge |
| `gesteckt` | `stecken` | 465 | review: merge |
| `tür` | `Tür` | 650 | review: merge |
| `ändernd` | `ändern` | 235 | review: merge |
| `scho` | `schon` | 617 | review: merge |
| `knnt` | `können` | 572 | review: merge |
| `Entdecke` | `entdecken` | 618 | review: merge |
| `Uno` | `UNO` | 627 | review: merge |
| `gekürzt` | `kürzen` | 613 | review: merge |
| `geschwächt` | `schwächen` | 476 | review: merge |
| `Achso` | `ach` | 599 | review: merge |
| `account` | `Account` | 715 | review: merge |
| `kan` | `können` | 611 | review: merge |
| `schutz` | `Schutz` | 621 | review: merge |
| `Sonnenlieg` | `Sonnenliege` | 593 | review: merge |
| `eidg` | `eidgenössisch` | 618 | review: merge |
| `Schwache` | `schwach` | 632 | review: merge |
| `Volle` | `voll` | 637 | review: merge |
| `Vorzugsweise` | `vorzugsweise` | 338 | review: merge |
| `Wahre` | `wahr` | 775 | review: merge |
| `entwicklung` | `Entwicklung` | 604 | review: merge |
| `expertinnen` | `Experte` | 62 | review: merge |
| `kund` | `Kunde#Masc` | 778 | review: merge |
| `Minis` | `mini` | 465 | review: merge |
| `angeboten` | `anbieten` | 573 | review: merge |
| `wahl` | `Wahl` | 628 | review: merge |
| `Kompetent` | `kompetent` | 617 | review: merge |
| `gewinn` | `Gewinn` | 575 | review: merge |
| `herren` | `Herr` | 1,193 | review: merge |
| `Jüdin` | `Jude` | 614 | review: merge |
| `Alt` | `alt` | 1,540 | review: merge |
| `Vodka` | `Wodka` | 624 | review: merge |
| `casinos` | `Casino` | 601 | review: merge |
| `garnichts` | `nichts` | 505 | review: merge |
| `unkomplizierte` | `unkompliziert` | 1,618 | review: merge |
| `show` | `Show` | 627 | review: merge |
| `verschoben` | `verschieben` | 610 | review: merge |
| `Spielerisch` | `spielerisch` | 618 | review: merge |
| `ausdauern` | `ausdauernd` | 610 | review: merge |
| `mama` | `Mama` | 583 | review: merge |
| `lt` | `laut` | 275 | review: merge |
| `mbh` | `GmbH` | 608 | review: merge |
| `möglichkeiten` | `Möglichkeit` | 617 | review: merge |
| `webbasierte` | `webbasiert` | 592 | review: merge |
| `episode` | `Episode` | 120 | review: merge |
| `monaten` | `Monat` | 616 | review: merge |
| `stillschweigen` | `stillschweigend` | 628 | review: merge |
| `Traumata` | `Trauma` | 610 | review: merge |
| `eingeschlagen` | `einschlagen` | 606 | review: merge |
| `filter` | `Filter` | 219 | review: merge |
| `verbindung` | `Verbindung` | 622 | review: merge |
| `Verfgung` | `Verfügung` | 605 | review: merge |
| `Kompressionsstrümpfe` | `Kompressionsstrumpf` | 146 | review: merge |
| `Langarm` | `langarm` | 604 | review: merge |
| `Rollos` | `Rollo` | 383 | review: merge |
| `Untere` | `untere` | 604 | review: merge |
| `souveräne` | `souverän` | 542 | review: merge |
| `story` | `Story` | 610 | review: merge |
| `Prüf` | `prüfen` | 289 | review: merge |
| `erlitten` | `erleiden` | 602 | review: merge |
| `sau` | `Sau` | 603 | review: merge |
| `Kombiniere` | `kombinieren` | 628 | review: merge |
| `Diakonische` | `diakonisch` | 692 | review: merge |
| `Verschenken` | `verschenken` | 197 | review: merge |
| `Rogg` | `Roggen` | 675 | review: merge |
| `Mnner` | `Mann` | 599 | review: merge |
| `beispielweise` | `beispielsweise` | 632 | review: merge |
| `ausgerüstet` | `ausrüsten` | 428 | review: merge |
| `training` | `Training` | 584 | review: merge |
| `willigen` | `willig` | 673 | review: merge |
| `obs` | `ob` | 618 | review: merge |
| `radio` | `Radio` | 597 | review: merge |
| `Stärkere` | `stark` | 594 | review: merge |
| `ag` | `AG` | 576 | review: merge |
| `Retrospektiv` | `Retrospektive` | 68 | review: merge |
| `lesben` | `Lesbe` | 608 | review: merge |
| `vorgesetzt` | `Vorgesetzter` | 138 | review: merge |
| `Aussenbereich` | `Außenbereich` | 583 | review: merge |
| `flächendecken` | `flächendeckend` | 1,229 | review: merge |
| `umgebung` | `Umgebung` | 590 | review: merge |
| `vorlagen` | `vorliegen` | 541 | review: merge |
| `getränkt` | `tränken` | 373 | review: merge |
| `weile` | `Weile` | 235 | review: merge |
| `event` | `Event` | 598 | review: merge |
| `grüß` | `grüßen` | 72 | review: merge |
| `kleidung` | `Kleidung` | 587 | review: merge |
| `Gewächse` | `Gewächs` | 591 | review: merge |
| `Häkel` | `häkeln` | 569 | review: merge |
| `geglaubt` | `glauben` | 529 | review: merge |
| `Müsste` | `müssen` | 622 | review: merge |
| `eingespeist` | `einspeisen` | 655 | review: merge |
| `versand` | `Versand` | 608 | review: merge |
| `Aussteig` | `aussteigen` | 473 | review: merge |
| `selbstfahren` | `selbstfahrend` | 371 | review: merge |
| `anwendung` | `Anwendung` | 564 | review: merge |
| `lieferung` | `Lieferung` | 588 | review: merge |
| `ring` | `Ring` | 595 | review: merge |
| `tagesaktuellen` | `tagesaktuell` | 237 | review: merge |
| `Trennen` | `trennen` | 374 | review: merge |
| `nummer` | `Nummer` | 232 | review: merge |
| `Profitier` | `profitieren` | 719 | review: merge |
| `gehend` | `gehen` | 205 | review: merge |
| `schluss` | `Schluss` | 494 | review: merge |
| `uraufgeführt` | `uraufführen` | 619 | review: merge |
| `Augenlider` | `Augenlid` | 152 | review: merge |
| `Microfaser` | `Mikrofaser` | 581 | review: merge |
| `vergrössern` | `vergrößern` | 630 | review: merge |
| `vater` | `Vater` | 227 | review: merge |
| `Dips` | `Dip` | 650 | review: merge |
| `wetter` | `Wetter` | 311 | review: merge |
| `zusammengetan` | `zusammentun` | 128 | review: merge |
| `Quer` | `quer` | 593 | review: merge |
| `Südtirols` | `Südtirol` | 370 | review: merge |
| `sicht` | `Sicht` | 587 | review: merge |
| `stumpfen` | `stumpf` | 800 | review: merge |
| `Umschalte` | `umschalten` | 277 | review: merge |
| `edition` | `Edition` | 580 | review: merge |
| `warscheinlich` | `wahrscheinlich` | 577 | review: merge |
| `wellen` | `Welle` | 522 | review: merge |
| `Geiler` | `geil` | 535 | review: merge |
| `auswahl` | `Auswahl` | 572 | review: merge |
| `augen` | `Auge` | 91 | review: merge |
| `Abstell` | `abstellen` | 125 | review: merge |
| `infos` | `Info` | 220 | review: merge |
| `leder` | `Leder` | 562 | review: merge |
| `rechnung` | `Rechnung` | 582 | review: merge |
| `vermochte` | `vermögen` | 571 | review: merge |
| `Gemeinsamen` | `gemeinsam` | 1,041 | review: merge |
| `Göttliche` | `göttlich` | 227 | review: merge |
| `strand` | `Strand` | 564 | review: merge |
| `gesagt` | `sagen` | 518 | review: merge |
| `kreis` | `Kreis` | 577 | review: merge |
| `sonn` | `Sonne` | 511 | review: merge |
| `ansich` | `an sich` | 592 | review: merge |
| `Färbe` | `färben` | 500 | review: merge |
| `inclusiv` | `inklusive` | 548 | review: merge |
| `Ausse` | `außen` | 423 | review: merge |
| `kino` | `Kino` | 559 | review: merge |
| `mitarbeiter` | `Mitarbeiter` | 585 | review: merge |
| `rausgesucht` | `raussuchen` | 563 | review: merge |
| `Releas` | `Release` | 580 | review: merge |
| `Vorbereiten` | `vorbereiten` | 251 | review: merge |
| `ungesättigte` | `ungesättigt` | 416 | review: merge |
| `vorraus` | `voraus` | 560 | review: merge |
| `ausgestreckt` | `ausstrecken` | 780 | review: merge |
| `po` | `Po` | 467 | review: merge |
| `tier` | `Tier` | 490 | review: merge |
| `vollgepackt` | `vollpacken` | 662 | review: merge |
| `groen` | `groß` | 558 | review: merge |
| `informationen` | `Information` | 723 | review: merge |
| `Jährige` | `jährig` | 1,315 | review: merge |
| `Styl` | `Style` | 270 | review: merge |
| `Vorweg` | `vorweg` | 724 | review: merge |
| `schlaf` | `Schlaf` | 501 | review: merge |
| `werbung` | `Werbung` | 558 | review: merge |
| `Wiederhole` | `wiederholen` | 237 | review: merge |
| `knnte` | `können` | 617 | review: merge |
| `ermäßigungen` | `Ermäßigung` | 647 | review: merge |
| `getan` | `tun` | 556 | review: merge |
| `million` | `Million` | 612 | review: merge |
| `Fallstricke` | `Fallstrick` | 98 | review: merge |
| `Fuer` | `für` | 345 | review: merge |
| `Kommunale` | `kommunal` | 552 | review: merge |
| `Shar` | `Share` | 184 | review: merge |
| `gesehn` | `sehen` | 543 | review: merge |
| `Tenside` | `Tensid` | 541 | review: merge |
| `anvisiert` | `anvisieren` | 385 | review: merge |
| `karten` | `Karte` | 458 | review: merge |
| `sofa` | `Sofa` | 555 | review: merge |
| `umwickelt` | `umwickeln` | 102 | review: merge |
| `WO` | `wo` | 670 | review: merge |
| `treff` | `Treff` | 446 | review: merge |
| `vorbeizuschauen` | `vorbeischauen` | 551 | review: merge |
| `wasserdichte` | `wasserdicht` | 148 | review: merge |
| `automaten` | `Automat` | 450 | review: merge |
| `Energiespar` | `Energiesparen` | 619 | review: merge |
| `PARTNER` | `Partner` | 550 | review: merge |
| `eigendlich` | `eigentlich` | 555 | review: merge |
| `schule` | `Schule` | 1,133 | review: merge |
| `Reissverschluss` | `Reißverschluss` | 542 | review: merge |
| `pack` | `packen` | 549 | review: merge |
| `persnlich` | `persönlich` | 569 | review: merge |
| `rauh` | `rau` | 548 | review: merge |
| `zukunftsorientierte` | `zukunftsorientiert` | 356 | review: merge |
| `Radel` | `radeln` | 426 | review: merge |
| `bauch` | `Bauch` | 539 | review: merge |
| `bey` | `bei` | 505 | review: merge |
| `bedienend` | `bedienen` | 893 | review: merge |
| `häßlich` | `hässlich` | 551 | review: merge |
| `Marg` | `Marge` | 729 | review: merge |
| `fördernd` | `fördern` | 466 | review: merge |
| `hülsen` | `Hülse` | 545 | review: merge |
| `netz` | `Netz` | 571 | review: merge |
| `trauernd` | `trauern` | 238 | review: merge |
| `Dauerhaft` | `dauerhaft` | 543 | review: merge |
| `Reiben` | `reiben` | 530 | review: merge |
| `kunst` | `Kunst` | 532 | review: merge |
| `wiederentdeckt` | `wiederentdecken` | 95 | review: merge |
| `Anschließe` | `anschließen` | 403 | review: merge |
| `herstell` | `Hersteller` | 567 | review: merge |
| `Ruh` | `Ruhe` | 541 | review: merge |
| `Westdeutsche` | `westdeutsch` | 376 | review: merge |
| `gewonnen` | `gewinnen` | 526 | review: merge |
| `Kau` | `kauen` | 511 | review: merge |
| `hos` | `Hose` | 660 | review: merge |
| `Ordn` | `ordnen` | 60 | review: merge |
| `hoff` | `hoffen` | 515 | review: merge |
| `setz` | `setzen` | 530 | review: merge |
| `Elektrische` | `elektrisch` | 345 | review: merge |
| `Töten` | `töten` | 430 | review: merge |
| `grins` | `grinsen` | 418 | review: merge |
| `nichtmehr` | `nicht mehr` | 536 | review: merge |
| `beginn` | `Beginn` | 527 | review: merge |
| `computer` | `Computer` | 527 | review: merge |
| `Gezeit` | `Gezeiten` | 534 | review: merge |
| `Staatlich` | `staatlich` | 458 | review: merge |
| `Zweit` | `zweite` | 533 | review: merge |
| `akku` | `Akku` | 457 | review: merge |
| `sound` | `Sound` | 465 | review: merge |
| `Ki` | `KI` | 380 | review: merge |
| `Kleben` | `kleben` | 804 | review: merge |
| `angefallen` | `anfallen` | 219 | review: merge |
| `gefunden` | `finden` | 520 | review: merge |
| `Vorraussetzung` | `Voraussetzung` | 528 | review: merge |
| `mark` | `Mark` | 427 | review: merge |
| `maus` | `Maus` | 531 | review: merge |
| `muessen` | `müssen` | 573 | review: merge |
| `Archiviert` | `archivieren` | 415 | review: merge |
| `Balear` | `Balearen` | 751 | review: merge |
| `freigegeben` | `freigeben` | 523 | review: merge |
| `versierte` | `versiert` | 479 | review: merge |
| `Herstell` | `herstellen` | 110 | review: merge |
| `seperat` | `separat` | 622 | review: merge |
| `Farbiger` | `farbig` | 361 | review: merge |
| `behandlung` | `Behandlung` | 534 | review: merge |
| `wechsel` | `wechseln` | 530 | review: merge |
| `handel` | `Handel` | 548 | review: merge |
| `nutz` | `nutzen` | 672 | review: merge |
| `wohlgefühlt` | `sich wohlfühlen` | 524 | review: merge |
| `zahl` | `Zahl` | 530 | review: merge |
| `zeug` | `Zeug` | 586 | review: merge |
| `ö` | `öde` | 513 | review: merge |
| `Biege` | `biegen` | 518 | review: merge |
| `Kuschel` | `kuscheln` | 491 | review: merge |
| `bewertung` | `Bewertung` | 491 | review: merge |
| `moeglich` | `möglich` | 526 | review: merge |
| `meter` | `Meter` | 557 | review: merge |
| `zurck` | `zurück` | 551 | review: merge |
| `Komfortabel` | `komfortabel` | 522 | review: merge |
| `situation` | `Situation` | 540 | review: merge |
| `gestossen` | `stoßen` | 797 | review: merge |
| `wein` | `Wein` | 397 | review: merge |
| `Brauner` | `braun` | 517 | review: merge |
| `Ausgehe` | `ausgehen` | 599 | review: merge |
| `Kratze` | `kratzen` | 635 | review: merge |
| `eingeräumt` | `einräumen` | 517 | review: merge |
| `serie` | `Serie` | 548 | review: merge |
| `tglich` | `täglich` | 518 | review: merge |
| `Geheime` | `geheim` | 524 | review: merge |
| `Kung` | `Kung-Fu` | 516 | review: merge |
| `NAMEN` | `Name` | 515 | review: merge |
| `management` | `Management` | 516 | review: merge |
| `Chalets` | `Chalet` | 277 | review: merge |
| `Schwing` | `schwingen` | 459 | review: merge |
| `crem` | `Creme` | 692 | review: merge |
| `erfassten` | `erfassen` | 583 | review: merge |
| `hardcore` | `Hardcore` | 571 | review: merge |
| `Jogge` | `joggen` | 243 | review: merge |
| `Sing` | `singen` | 743 | review: merge |
| `wasser` | `Wasser` | 759 | review: merge |
| `Blattläuse` | `Blattlaus` | 77 | review: merge |
| `Ernste` | `ernst` | 512 | review: merge |
| `Poppe` | `poppen` | 513 | review: merge |
| `stech` | `stechen` | 114 | review: merge |
| `Auslösen` | `auslösen` | 172 | review: merge |
| `Fremdgehe` | `fremdgehen` | 409 | review: merge |
| `freigeschalten` | `freischalten` | 280 | review: merge |
| `masse` | `Masse` | 391 | review: merge |
| `Verschleißteile` | `Verschleißteil` | 633 | review: merge |
| `fürn` | `für` | 509 | review: merge |
| `Einzelnachweise` | `Einzelnachweis` | 791 | review: merge |
| `baust` | `bauen` | 506 | review: merge |
| `bock` | `Bock` | 508 | review: merge |
| `lvl` | `Level` | 509 | review: merge |
| `pol` | `Pol` | 484 | review: merge |
| `titel` | `Titel` | 502 | review: merge |
| `Grob` | `grob` | 549 | review: merge |
| `Tot` | `tot` | 494 | review: merge |
| `Zuschneide` | `zuschneiden` | 400 | review: merge |
| `drfen` | `dürfen` | 515 | review: merge |
| `sek` | `Sekunde` | 571 | review: merge |
| `Ausmass` | `Ausmaß` | 519 | review: merge |
| `watt` | `Watt` | 495 | review: merge |
| `büro` | `Büro` | 529 | review: merge |
| `lied` | `Lied` | 507 | review: merge |
| `loch` | `Loch` | 516 | review: merge |
| `studierend` | `Studierende` | 645 | review: merge |
| `vormontiert` | `vormontieren` | 328 | review: merge |
| `Busreisen` | `Busreise` | 538 | review: merge |
| `Verbring` | `verbringen` | 360 | review: merge |
| `Vertikal` | `vertikal` | 434 | review: merge |
| `gelscht` | `löschen` | 560 | review: merge |
| `immense` | `immens` | 254 | review: merge |
| `position` | `Position` | 509 | review: merge |
| `Veränder` | `verändern` | 483 | review: merge |
| `herausnehmbaren` | `herausnehmbar` | 435 | review: merge |
| `Problematisch` | `problematisch` | 895 | review: merge |
| `einlässt` | `einlassen` | 544 | review: merge |
| `lag` | `Lager` | 367 | review: merge |
| `vlt` | `vielleicht` | 457 | review: merge |
| `Vielseitig` | `vielseitig` | 899 | review: merge |
| `ausm` | `aus` | 501 | review: merge |
| `bekanntschaften` | `Bekanntschaft` | 525 | review: merge |
| `nocheinmal` | `noch einmal` | 499 | review: merge |
| `rde` | `werden` | 502 | review: merge |
| `reihe` | `Reihe` | 461 | review: merge |
| `wre` | `sein` | 504 | review: merge |
| `apach` | `Apache` | 869 | review: merge |
| `Chemtrails` | `Chemtrail` | 487 | review: merge |
| `dreien` | `drei` | 207 | review: merge |
| `muster` | `Muster` | 130 | review: merge |
| `Müde` | `müde` | 492 | review: merge |
| `wett` | `wettmachen` | 781 | review: merge |
| `kun` | `Kunde#Masc` | 211 | review: merge |
| `aufgefasst` | `auffassen` | 476 | review: merge |
| `bildend` | `bilden` | 3,119 | review: merge |
| `installation` | `Installation` | 497 | review: merge |
| `Gei` | `Geier` | 503 | review: merge |
| `Versandkostenfreie` | `versandkostenfrei` | 506 | review: merge |
| `Vierte` | `vierte` | 1,592 | review: merge |
| `dafuer` | `dafür` | 492 | review: merge |
| `gespalten` | `spalten` | 343 | review: merge |
| `überwacht` | `überwachen` | 368 | review: merge |
| `abgespeckt` | `abspecken` | 464 | review: merge |
| `beigelegt` | `beilegen` | 494 | review: merge |
| `erschlossen` | `erschließen` | 494 | review: merge |
| `träg` | `träge` | 457 | review: merge |
| `Gruppenreisen` | `Gruppenreise` | 510 | review: merge |
| `Sozial` | `sozial` | 607 | review: merge |
| `Unbewusst` | `unbewusst` | 412 | review: merge |
| `erstellt` | `erstellen` | 649 | review: merge |
| `reglementiert` | `reglementieren` | 78 | review: merge |
| `Erzeuge` | `erzeugen` | 164 | review: merge |
| `Lesen` | `lesen` | 485 | review: merge |
| `bewussten` | `bewusst` | 882 | review: merge |
| `freude` | `Freude` | 492 | review: merge |
| `umringt` | `umringen` | 81 | review: merge |
| `überlegt` | `überlegen` | 471 | review: merge |
| `Dreißigjährige` | `dreißigjährig` | 499 | review: merge |
| `Toxine` | `Toxin` | 483 | review: merge |
| `Freske` | `Fresko` | 487 | review: merge |
| `Hut` | `Hut#Masc` | 397 | review: merge |
| `Sauge` | `saugen` | 449 | review: merge |
| `bezwungen` | `bezwingen` | 480 | review: merge |
| `flasch` | `Flasche` | 393 | review: merge |
| `geschlagen` | `schlagen` | 212 | review: merge |
| `hälfte` | `Hälfte` | 493 | review: merge |
| `regel` | `Regel` | 481 | review: merge |
| `Breit` | `breit` | 489 | review: merge |
| `Traditionelle` | `traditionell` | 488 | review: merge |
| `gegn` | `Gegner` | 313 | review: merge |
| `kalibriert` | `kalibrieren` | 113 | review: merge |
| `zunchst` | `zunächst` | 486 | review: merge |
| `getarnt` | `tarnen` | 488 | review: merge |
| `punkt` | `Punkt` | 123 | review: merge |
| `Apothekerin` | `Apotheker` | 462 | review: merge |
| `Scheiss` | `Scheiß` | 647 | review: merge |
| `gebastelt` | `basteln` | 458 | review: merge |
| `gemahl` | `mahlen` | 478 | review: merge |
| `Blond` | `blond` | 486 | review: merge |
| `Offroad` | `offroad` | 468 | review: merge |
| `arbeitend` | `arbeiten` | 788 | review: merge |
| `gegossen` | `gießen` | 485 | review: merge |
| `gespendet` | `spenden` | 313 | review: merge |
| `treiber` | `Treiber` | 483 | review: merge |
| `Benutzerdefinierte` | `benutzerdefiniert` | 274 | review: merge |
| `abgewandelt` | `abwandeln` | 485 | review: merge |
| `ausgesetzt` | `aussetzen` | 298 | review: merge |
| `dusch` | `Dusche` | 450 | review: merge |
| `ordnung` | `Ordnung` | 484 | review: merge |
| `eintretend` | `eintreten` | 229 | review: merge |
| `heikle` | `heikel` | 267 | review: merge |
| `tod` | `Tod` | 424 | review: merge |
| `waer` | `sein` | 306 | review: merge |
| `Exakt` | `exakt` | 494 | review: merge |
| `Wär` | `sein` | 200 | review: merge |
| `automatenspiele` | `Automatenspiel` | 385 | review: merge |
| `erteilt` | `erteilen` | 481 | review: merge |
| `gesundheitsfördern` | `gesundheitsfördernd` | 342 | review: merge |
| `Hobbies` | `Hobby` | 382 | review: merge |
| `apps` | `App` | 65 | review: merge |
| `essentiellen` | `essentiell` | 401 | review: merge |
| `meld` | `melden` | 478 | review: merge |
| `destilliert` | `destillieren` | 331 | review: merge |
| `kindern` | `Kind` | 492 | review: merge |
| `lehne` | `lehnen` | 358 | review: merge |
| `lichtdurchflutete` | `lichtdurchflutet` | 467 | review: merge |
| `fing` | `fangen` | 879 | review: merge |
| `möbel` | `Möbel` | 491 | review: merge |
| `nachgebessert` | `nachbessern` | 492 | review: merge |
| `übermässig` | `übermäßig` | 475 | review: merge |
| `Anhebe` | `anheben` | 127 | review: merge |
| `Industrieller` | `industriell` | 713 | review: merge |
| `aktion` | `Aktion` | 462 | review: merge |
| `angeguckt` | `angucken` | 186 | review: merge |
| `familiengeführte` | `familiengeführt` | 391 | review: merge |
| `gelinkten` | `linken` | 171 | review: merge |
| `gestorben` | `sterben` | 359 | review: merge |
| `erreicht` | `erreichen` | 441 | review: merge |
| `kunststoff` | `Kunststoff` | 478 | review: merge |
| `politik` | `Politik` | 512 | review: merge |
| `sms` | `SMS` | 471 | review: merge |
| `Grosshandel` | `Großhandel` | 478 | review: merge |
| `Reig` | `Reigen` | 466 | review: merge |
| `code` | `Code` | 943 | review: merge |
| `nebenwirkungen` | `Nebenwirkung` | 313 | review: merge |
| `sympatisch` | `sympathisch` | 507 | review: merge |
| `validiert` | `validieren` | 451 | review: merge |
| `Orga` | `Organisation` | 513 | review: merge |
| `abgerieben` | `abreiben` | 476 | review: merge |
| `flauen` | `Flaute` | 416 | review: merge |
| `sportwetten` | `Sportwette` | 582 | review: merge |
| `gewissenhafte` | `gewissenhaft` | 544 | review: merge |
| `sodaß` | `sodass` | 474 | review: merge |
| `Gulde` | `Gulden` | 112 | review: merge |
| `Lehe` | `Lehen` | 444 | review: merge |
| `Spate` | `Spaten` | 478 | review: merge |
| `gelschte` | `löschen` | 544 | review: merge |
| `tricks` | `Trick` | 447 | review: merge |
| `Anhören` | `anhören` | 105 | review: merge |
| `Richt` | `richten` | 243 | review: merge |
| `Barrierefreie` | `barrierefrei` | 467 | review: merge |
| `Lupin` | `Lupine` | 488 | review: merge |
| `Stecklinge` | `Steckling` | 461 | review: merge |
| `Verschluß` | `Verschluss` | 475 | review: merge |
| `Pr` | `PR` | 473 | review: merge |
| `Einchecke` | `einchecken` | 80 | review: merge |
| `Schieb` | `schieben` | 101 | review: merge |
| `einstellung` | `Einstellung` | 461 | review: merge |
| `gaaanz` | `ganz` | 475 | review: merge |
| `getaggt` | `taggen` | 239 | review: merge |
| `kleinanzeigen` | `Kleinanzeige` | 99 | review: merge |
| `Cranberries` | `Cranberry` | 509 | review: merge |
| `Rolladen` | `Rollladen` | 490 | review: merge |
| `Traumhaft` | `traumhaft` | 467 | review: merge |
| `sing` | `singen` | 178 | review: merge |
| `stösst` | `stoßen` | 472 | review: merge |
| `Stck` | `Stück` | 465 | review: merge |
| `nachhause` | `nach Hause` | 465 | review: merge |
| `detailiert` | `detailliert` | 435 | review: merge |
| `eich` | `Eiche` | 428 | review: merge |
| `erscheinend` | `erscheinen` | 154 | review: merge |
| `wiederholend` | `wiederholen` | 135 | review: merge |
| `zugeteilt` | `zuteilen` | 314 | review: merge |
| `Duale` | `dual` | 464 | review: merge |
| `Jage` | `jagen` | 88 | review: merge |
| `katze` | `Katze` | 460 | review: merge |
| `manag` | `Manager` | 516 | review: merge |
| `Renovier` | `renovieren` | 88 | review: merge |
| `lebend` | `leben` | 336 | review: merge |
| `rbb` | `RBB` | 463 | review: merge |
| `verwendung` | `Verwendung` | 463 | review: merge |
| `Blöd` | `blöd` | 462 | review: merge |
| `Erlernte` | `erlernen` | 464 | review: merge |
| `hintergrund` | `Hintergrund` | 462 | review: merge |
| `leuten` | `Leute` | 568 | review: merge |
| `sal` | `Sale` | 380 | review: merge |
| `whlen` | `wählen` | 465 | review: merge |
| `ersteinmal` | `erst einmal` | 459 | review: merge |
| `trau` | `trauen` | 519 | review: merge |
| `Liegestütze` | `Liegestütz` | 181 | review: merge |
| `model` | `Model` | 470 | review: merge |
| `album` | `Album` | 469 | review: merge |
| `fetisch` | `Fetisch` | 461 | review: merge |
| `konstante` | `konstant` | 994 | review: merge |
| `projekt` | `Projekt` | 452 | review: merge |
| `moechte` | `mögen` | 484 | review: merge |
| `ebendiese` | `ebendieser` | 257 | review: merge |
| `verliehen` | `verleihen` | 465 | review: merge |
| `Deppe` | `Depp` | 456 | review: merge |
| `pediküren` | `Pediküre` | 455 | review: merge |
| `schwester` | `Schwester` | 200 | review: merge |
| `zeitgemäss` | `zeitgemäß` | 260 | review: merge |
| `Bolze` | `Bolzen` | 680 | review: merge |
| `Trese` | `Tresen` | 285 | review: merge |
| `eingeblendet` | `einblenden` | 454 | review: merge |
| `gesellschaft` | `Gesellschaft` | 453 | review: merge |
| `handgefertigten` | `handgefertigt` | 494 | review: merge |
| `montag` | `Montag` | 276 | review: merge |
| `nachricht` | `Nachricht` | 642 | review: merge |
| `tantra` | `Tantra` | 453 | review: merge |
| `unterstützung` | `Unterstützung` | 453 | review: merge |
| `aufwarts` | `aufwärts` | 446 | review: merge |
| `brig` | `übrig` | 163 | review: merge |
| `nehmend` | `nehmen` | 228 | review: merge |
| `Beispielhaft` | `beispielhaft` | 451 | review: merge |
| `Pflegeleicht` | `pflegeleicht` | 451 | review: merge |
| `Presets` | `Preset` | 137 | review: merge |
| `WISSEN` | `wissen` | 451 | review: merge |
| `ausbildung` | `Ausbildung` | 453 | review: merge |
| `mist` | `Mist` | 440 | review: merge |
| `satz` | `Satz` | 446 | review: merge |
| `Deutschlandweit` | `deutschlandweit` | 767 | review: merge |
| `Staud` | `Staude` | 1,044 | review: merge |
| `adresse` | `Adresse` | 440 | review: merge |
| `hren` | `hören` | 482 | review: merge |
| `Überhole` | `überholen` | 94 | review: merge |
| `Cas` | `Case` | 377 | review: merge |
| `produziert` | `produzieren` | 349 | review: merge |
| `Zusammenschluß` | `Zusammenschluss` | 323 | review: merge |
| `fünfjährigen` | `fünfjährig` | 70 | review: merge |
| `gebrauch` | `Gebrauch` | 450 | review: merge |
| `Electro` | `Elektro` | 446 | review: merge |
| `Hau` | `hauen` | 436 | review: merge |
| `Saniere` | `sanieren` | 477 | review: merge |
| `reissen` | `reißen` | 454 | review: merge |
| `Kostenfrei` | `kostenfrei` | 445 | review: merge |
| `Persönlich` | `persönlich` | 496 | review: merge |
| `Stabil` | `stabil` | 445 | review: merge |
| `mitgelesen` | `mitlesen` | 450 | review: merge |
| `zugesagt` | `zusagen` | 417 | review: merge |
| `Relativ` | `relativ` | 710 | review: merge |
| `eingemacht` | `Eingemachte` | 444 | review: merge |
| `haette` | `haben` | 411 | review: merge |
| `stade` | `stad` | 63 | review: merge |
| `angegeben` | `angeben` | 438 | review: merge |
| `bin` | `sein` | 870 | review: merge |
| `gerendert` | `rendern` | 78 | review: merge |
| `Nasa` | `NASA` | 442 | review: merge |
| `beratung` | `Beratung` | 441 | review: merge |
| `extravaganten` | `extravagant` | 585 | review: merge |
| `hnlich` | `ähnlich` | 452 | review: merge |
| `Dunkelblau` | `dunkelblau` | 443 | review: merge |
| `MEHR` | `mehr` | 1,439 | review: merge |
| `ala` | `à la` | 425 | review: merge |
| `leg` | `leger` | 679 | review: merge |
| `trag` | `tragen` | 434 | review: merge |
| `Behältnisse` | `Behältnis` | 141 | review: merge |
| `Boxershort` | `Boxershorts` | 423 | review: merge |
| `Minusgrade` | `Minusgrad` | 169 | review: merge |
| `Unglaublich` | `unglaublich` | 325 | review: merge |
| `angefragt` | `anfragen` | 362 | review: merge |
| `bedurfte` | `bedürfen` | 439 | review: merge |
| `eingeschrieben` | `einschreiben` | 440 | review: merge |
| `pool` | `Pool` | 440 | review: merge |
| `studio` | `Studio` | 439 | review: merge |
| `Schwer` | `schwer` | 264 | review: merge |
| `schlag` | `Schlag` | 461 | review: merge |
| `termin` | `Termin` | 435 | review: merge |
| `Bedrucke` | `bedrucken` | 263 | review: merge |
| `Verlinke` | `verlinken` | 400 | review: merge |
| `ffentlich` | `öffentlich` | 430 | review: merge |
| `geförderten` | `fördern` | 1,720 | review: merge |
| `lösungsorientierte` | `lösungsorientiert` | 426 | review: merge |
| `Besucherströme` | `Besucherstrom` | 438 | review: merge |
| `Breitengrade` | `Breitengrad` | 89 | review: merge |
| `Leichte` | `leicht` | 624 | review: merge |
| `Nom` | `Nomen` | 133 | review: merge |
| `Trockene` | `trocken` | 436 | review: merge |
| `blogge` | `bloggen` | 104 | review: merge |
| `dargelegt` | `darlegen` | 436 | review: merge |
| `eloxiert` | `eloxieren` | 261 | review: merge |
| `gekoppelt` | `koppeln` | 345 | review: merge |
| `laptop` | `Laptop` | 431 | review: merge |
| `produkte` | `Produkt` | 306 | review: merge |
| `ehr` | `eher` | 438 | review: merge |
| `handvoll` | `Handvoll` | 435 | review: merge |
| `Schlecht` | `schlecht` | 801 | review: merge |
| `Sonnenblumenkerne` | `Sonnenblumenkern` | 499 | review: merge |
| `bemisst` | `bemessen` | 434 | review: merge |
| `rausgekommen` | `rauskommen` | 459 | review: merge |
| `technik` | `Technik` | 526 | review: merge |
| `Hauf` | `Haufen` | 184 | review: merge |
| `Schütte` | `schütten` | 406 | review: merge |
| `Toben` | `toben` | 391 | review: merge |
| `eingelassen` | `einlassen` | 434 | review: merge |
| `gestützt` | `stützen` | 268 | review: merge |
| `scheisse` | `Scheiße` | 518 | review: merge |
| `wusstest` | `wissen` | 432 | review: merge |
| `Finanzinstitute` | `Finanzinstitut` | 248 | review: merge |
| `Paß` | `Pass` | 506 | review: merge |
| `mattiert` | `mattieren` | 291 | review: merge |
| `wertgeschätzt` | `wertschätzen` | 424 | review: merge |
| `Falsche` | `falsch` | 978 | review: merge |
| `Parabene` | `Paraben` | 437 | review: merge |
| `aufjedenfall` | `auf jeden Fall` | 389 | review: merge |
| `edelstahl` | `Edelstahl` | 429 | review: merge |
| `einsetzend` | `einsetzen` | 297 | review: merge |
| `marketing` | `Marketing` | 430 | review: merge |
| `miteinbezogen` | `miteinbeziehen` | 419 | review: merge |
| `Fabrikate` | `Fabrikat` | 429 | review: merge |
| `Hierunter` | `hierunter` | 429 | review: merge |
| `brand` | `Brand` | 399 | review: merge |
| `gelaufen` | `laufen` | 312 | review: merge |
| `Affiliat` | `Affiliate` | 1,316 | review: merge |
| `Fak` | `Fake` | 141 | review: merge |
| `Füll` | `füllen` | 283 | review: merge |
| `Psychopathen` | `Psychopath` | 442 | review: merge |
| `Bildende` | `bilden` | 273 | review: merge |
| `Bewahr` | `bewahren` | 382 | review: merge |
| `Dicht` | `dicht` | 639 | review: merge |
| `Privat` | `privat` | 266 | review: merge |
| `Vegetarisch` | `vegetarisch` | 409 | review: merge |
| `berhaupt` | `überhaupt` | 425 | review: merge |
| `bestrichen` | `bestreichen` | 405 | review: merge |
| `gefestigt` | `festigen` | 305 | review: merge |
| `Speis` | `Speise` | 435 | review: merge |
| `appliziert` | `applizieren` | 422 | review: merge |
| `zubehör` | `Zubehör` | 429 | review: merge |
| `Blutergüsse` | `Bluterguss` | 380 | review: merge |
| `Familieim` | `Familie` | 423 | review: merge |
| `Geb` | `geboren` | 462 | review: merge |
| `Russin` | `Russe` | 414 | review: merge |
| `Vs` | `versus` | 451 | review: merge |
| `beschieden` | `bescheiden` | 418 | review: merge |
| `verpackung` | `Verpackung` | 411 | review: merge |
| `wurd` | `werden` | 422 | review: merge |
| `Telegraph` | `Telegraf` | 368 | review: merge |
| `fnf` | `fünf` | 423 | review: merge |
| `roulette` | `Roulette` | 738 | review: merge |
| `verletzten` | `verletzen` | 92 | review: merge |
| `vorgenannten` | `vorgenannt` | 64 | review: merge |
| `hinzubekommen` | `hinbekommen` | 117 | review: merge |
| `hochglanz` | `Hochglanz` | 415 | review: merge |
| `vertrag` | `Vertrag` | 396 | review: merge |
| `zurueck` | `zurück` | 421 | review: merge |
| `aufgegeben` | `aufgeben` | 423 | review: merge |
| `cookies` | `Cookie` | 62 | review: merge |
| `eingepflegt` | `einpflegen` | 416 | review: merge |
| `geschmiedet` | `schmieden` | 305 | review: merge |
| `Knacken` | `knacken` | 424 | review: merge |
| `Pdf` | `PDF` | 416 | review: merge |
| `florierend` | `florieren` | 420 | review: merge |
| `gespeichert` | `speichern` | 480 | review: merge |
| `kostüm` | `Kostüm` | 447 | review: merge |
| `seufz` | `seufzen` | 428 | review: merge |
| `sonntag` | `Sonntag` | 415 | review: merge |
| `tip` | `Tipp` | 421 | review: merge |
| `elektr` | `elektrisch` | 418 | review: merge |
| `zugeführt` | `zuführen` | 418 | review: merge |
| `Berühmt` | `berühmt` | 417 | review: merge |
| `Em` | `EM` | 455 | review: merge |
| `grösst` | `groß` | 580 | review: merge |
| `hufig` | `häufig` | 477 | review: merge |
| `mai` | `Mai` | 417 | review: merge |
| `park` | `Park` | 366 | review: merge |
| `Deg` | `Degen` | 448 | review: merge |
| `Erinnern` | `erinnern` | 62 | review: merge |
| `Spazierengehe` | `spazieren gehen` | 432 | review: merge |
| `angedeutet` | `andeuten` | 416 | review: merge |
| `beschleunigt` | `beschleunigen` | 427 | review: merge |
| `bewegung` | `Bewegung` | 391 | review: merge |
| `einzuloggen` | `einloggen` | 349 | review: merge |
| `Psycholog` | `Psychologe` | 92 | review: merge |
| `Selbstständiger` | `Selbstständige` | 275 | review: merge |
| `geschmack` | `Geschmack` | 406 | review: merge |
| `vorlage` | `Vorlage` | 436 | review: merge |
| `firma` | `Firma` | 414 | review: merge |
| `versierten` | `versiert` | 101 | review: merge |
| `zeichen` | `Zeichen` | 381 | review: merge |
| `sicherzugehen` | `sichergehen` | 414 | review: merge |
| `Entsprechende` | `entsprechend` | 412 | review: merge |
| `Feucht` | `feucht` | 412 | review: merge |
| `lampe` | `Lampe` | 412 | review: merge |
| `samstag` | `Samstag` | 429 | review: merge |
| `stehts` | `stets` | 412 | review: merge |
| `vorallem` | `vor allem` | 674 | review: merge |
| `angesammelt` | `ansammeln` | 301 | review: merge |
| `auserwählt` | `auserwählen` | 407 | review: merge |
| `ARTIKEL` | `Artikel` | 410 | review: merge |
| `Antifaschistische` | `antifaschistisch` | 391 | review: merge |
| `Wett` | `wettmachen` | 442 | review: merge |
| `begünstigt` | `begünstigen` | 388 | review: merge |
| `erzeugt` | `erzeugen` | 269 | review: merge |
| `gewährt` | `gewähren` | 91 | review: merge |
| `bestell` | `bestellen` | 209 | review: merge |
| `geschenkt` | `schenken` | 425 | review: merge |
| `hervorgerufen` | `hervorrufen` | 410 | review: merge |
| `hälst` | `halten` | 257 | review: merge |
| `lern` | `lernen` | 398 | review: merge |
| `minute` | `Minute` | 1,816 | review: merge |
| `upgrade` | `Upgrade` | 498 | review: merge |
| `Kaufmännische` | `kaufmännisch` | 260 | review: merge |
| `kuchen` | `Kuchen` | 634 | review: merge |
| `lage` | `Lage` | 543 | review: merge |
| `BHs` | `BH` | 83 | review: merge |
| `abgeschnitten` | `abschneiden` | 407 | review: merge |
| `fermentiert` | `fermentieren` | 471 | review: merge |
| `nachhinein` | `Nachhinein` | 407 | review: merge |
| `Bestimmte` | `bestimmt` | 91 | review: merge |
| `Chatt` | `chatten` | 169 | review: merge |
| `Ergonomisch` | `ergonomisch` | 405 | review: merge |
| `Vorraus` | `voraus` | 408 | review: merge |
| `Weblinks` | `Weblink` | 256 | review: merge |
| `gelingend` | `gelingen` | 377 | review: merge |
| `kampf` | `Kampf` | 408 | review: merge |
| `modifiziert` | `modifizieren` | 260 | review: merge |
| `nachrichten` | `Nachrichten` | 221 | review: merge |
| `nr` | `Nummer` | 339 | review: merge |
| `pornofilm` | `Pornofilm` | 511 | review: merge |
| `verein` | `Verein` | 400 | review: merge |
| `bestellung` | `Bestellung` | 418 | review: merge |
| `frh` | `früh` | 407 | review: merge |
| `Anomali` | `Anomalie` | 512 | review: merge |
| `Challeng` | `Challenge` | 180 | review: merge |
| `Murr` | `murren` | 234 | review: merge |
| `prozent` | `Prozent` | 403 | review: merge |
| `schaff` | `schaffen` | 442 | review: merge |
| `Rubbellose` | `Rubbellos` | 446 | review: merge |
| `Verkleben` | `verkleben` | 405 | review: merge |
| `fÜr` | `für` | 398 | review: merge |
| `gesundheit` | `Gesundheit` | 404 | review: merge |
| `mittag` | `Mittag` | 402 | review: merge |
| `Effizient` | `effizient` | 404 | review: merge |
| `Mißbrauch` | `Missbrauch` | 428 | review: merge |
| `Wenigste` | `wenig` | 401 | review: merge |
| `angehäuft` | `anhäufen` | 77 | review: merge |
| `angereist` | `anreisen` | 110 | review: merge |
| `merkur` | `Merkur` | 399 | review: merge |
| `vordefinierte` | `vordefiniert` | 235 | review: merge |
| `Vorteilhaft` | `vorteilhaft` | 401 | review: merge |
| `größen` | `Größe` | 464 | review: merge |
| `heranzuziehen` | `heranziehen` | 409 | review: merge |
| `maß` | `Maß` | 447 | review: merge |
| `zugreifend` | `zugreifen` | 403 | review: merge |
| `Eiweiss` | `Eiweiß` | 442 | review: merge |
| `Erwähnenswert` | `erwähnenswert` | 372 | review: merge |
| `Primär` | `primär` | 409 | review: merge |
| `austretend` | `austreten` | 113 | review: merge |
| `vibriert` | `vibrieren` | 400 | review: merge |
| `Inhaltstoff` | `Inhaltsstoff` | 399 | review: merge |
| `anbieter` | `Anbieter` | 269 | review: merge |
| `Sanft` | `sanft` | 472 | review: merge |
| `doofe` | `doof` | 398 | review: merge |
| `eingescannt` | `einscannen` | 117 | review: merge |
| `kuratiert` | `kuratieren` | 346 | review: merge |
| `sähen` | `sehen` | 108 | review: merge |
| `Pflanzenextrakte` | `Pflanzenextrakt` | 397 | review: merge |
| `heist` | `heißen` | 399 | review: merge |
| `konto` | `Konto` | 402 | review: merge |
| `Mem` | `Meme` | 342 | review: merge |
| `Osmanische` | `osmanisch` | 413 | review: merge |
| `Trocke` | `trocken` | 357 | review: merge |
| `hintern` | `Hintern` | 396 | review: merge |
| `müll` | `Müll` | 398 | review: merge |
| `Barrierefrei` | `barrierefrei` | 301 | review: merge |
| `Querverweise` | `Querverweis` | 124 | review: merge |
| `Wenn` | `wenn` | 703 | review: merge |
| `fehlgeschlagen` | `fehlschlagen` | 396 | review: merge |
| `gelegenheit` | `Gelegenheit` | 385 | review: merge |
| `spter` | `später` | 346 | review: merge |
| `Flint` | `Flinte` | 520 | review: merge |
| `dvd` | `DVD` | 406 | review: merge |
| `registrierung` | `Registrierung` | 394 | review: merge |
| `wald` | `Wald` | 432 | review: merge |
| `Scheitern` | `scheitern` | 393 | review: merge |
| `machend` | `machen` | 297 | review: merge |
| `werk` | `Werk` | 394 | review: merge |
| `Intensive` | `intensiv` | 291 | review: merge |
| `beleuchtung` | `Beleuchtung` | 391 | review: merge |
| `bemehlten` | `bemehlen` | 92 | review: merge |
| `Blockieren` | `blockieren` | 104 | review: merge |
| `MWSt` | `Mehrwertsteuer` | 392 | review: merge |
| `Süss` | `süß` | 183 | review: merge |
| `ergebnis` | `Ergebnis` | 563 | review: merge |
| `papier` | `Papier` | 477 | review: merge |
| `Tätige` | `tätig` | 381 | review: merge |
| `Tüv` | `TÜV` | 390 | review: merge |
| `bericht` | `Bericht` | 459 | review: merge |
| `erde` | `Erde` | 360 | review: merge |
| `kaffee` | `Kaffee` | 398 | review: merge |
| `leerstehend` | `leerstehen` | 330 | review: merge |
| `unterbrochen` | `unterbrechen` | 390 | review: merge |
| `Antragsstellung` | `Antragstellung` | 408 | review: merge |
| `Singleborse` | `Singlebörse` | 406 | review: merge |
| `Innehalte` | `innehalten` | 272 | review: merge |
| `einzigste` | `einzig` | 214 | review: merge |
| `hygienischen` | `hygienisch` | 269 | review: merge |
| `meer` | `Meer` | 396 | review: merge |
| `paket` | `Paket` | 373 | review: merge |
| `stress` | `Stress` | 383 | review: merge |
| `umrissen` | `umreißen` | 404 | review: merge |
| `balkon` | `Balkon` | 381 | review: merge |
| `freitag` | `Freitag` | 377 | review: merge |
| `gegensatz` | `Gegensatz` | 385 | review: merge |
| `sep` | `September` | 469 | review: merge |
| `Hellblau` | `hellblau` | 388 | review: merge |
| `Unsicher` | `unsicher` | 389 | review: merge |
| `ball` | `Ball` | 408 | review: merge |
| `beigeordnet` | `Beigeordnete` | 384 | review: merge |
| `fabrik` | `Fabrik` | 389 | review: merge |
| `gespräch` | `Gespräch` | 379 | review: merge |
| `Fa` | `Firma` | 371 | review: merge |
| `grossen` | `groß` | 123 | review: merge |
| `smartphon` | `Smartphone` | 122 | review: merge |
| `technologie` | `Technologie` | 424 | review: merge |
| `jobs` | `Job` | 382 | review: merge |
| `reisst` | `reißen` | 382 | review: merge |
| `stick` | `Stick` | 351 | review: merge |
| `verstossen` | `verstoßen` | 375 | review: merge |
| `Kahl` | `kahl` | 368 | review: merge |
| `Luch` | `Luchs` | 333 | review: merge |
| `akzeptiert` | `akzeptieren` | 376 | review: merge |
| `gerettet` | `retten` | 452 | review: merge |
| `herangetragen` | `herantragen` | 381 | review: merge |
| `nebensachlich` | `nebensächlich` | 357 | review: merge |
| `streamt` | `streamen` | 380 | review: merge |
| `Ausbleibe` | `ausbleiben` | 322 | review: merge |
| `aufgezeichnet` | `aufzeichnen` | 380 | review: merge |
| `ecke` | `Ecke` | 376 | review: merge |
| `eingeklemmt` | `einklemmen` | 380 | review: merge |
| `verantwortungsbewussten` | `verantwortungsbewusst` | 271 | review: merge |
| `Anwende` | `anwenden` | 68 | review: merge |
| `Sechste` | `sechste` | 912 | review: merge |
| `herstellung` | `Herstellung` | 378 | review: merge |
| `sehbehinderte` | `sehbehindert` | 116 | review: merge |
| `sekundar` | `sekundär` | 343 | review: merge |
| `metall` | `Metall` | 381 | review: merge |
| `neig` | `neigen` | 288 | review: merge |
| `waehrend` | `während` | 381 | review: merge |
| `Abspritz` | `abspritzen` | 117 | review: merge |
| `Nachschlage` | `nachschlagen` | 358 | review: merge |
| `befragt` | `Befragte` | 233 | review: merge |
| `brief` | `Brief` | 363 | review: merge |
| `gewinnbringen` | `gewinnbringend` | 88 | review: merge |
| `Christliche` | `christlich` | 111 | review: merge |
| `Glck` | `Glück` | 377 | review: merge |
| `Hierüber` | `hierüber` | 375 | review: merge |
| `berg` | `Berg` | 279 | review: merge |
| `geschossen` | `schießen` | 377 | review: merge |
| `teilzuhaben` | `teilhaben` | 376 | review: merge |
| `vorkommend` | `vorkommen` | 533 | review: merge |
| `zurückzulegen` | `zurücklegen` | 373 | review: merge |
| `Brownies` | `Brownie` | 335 | review: merge |
| `ideen` | `Idee` | 1,006 | review: merge |
| `Frühe` | `früh` | 374 | review: merge |
| `Hooligans` | `Hooligan` | 236 | review: merge |
| `Umsteige` | `umsteigen` | 605 | review: merge |
| `kerl` | `Kerl` | 370 | review: merge |
| `verringert` | `verringern` | 368 | review: merge |
| `Gebrauchte` | `gebraucht` | 373 | review: merge |
| `Mysteri` | `Mysterium` | 384 | review: merge |
| `anschluss` | `Anschluss` | 389 | review: merge |
| `events` | `Event` | 363 | review: merge |
| `gaaaanz` | `ganz` | 366 | review: merge |
| `glitzert` | `glitzern` | 356 | review: merge |
| `lter` | `alt` | 349 | review: merge |
| `sprach` | `Sprache` | 267 | review: merge |
| `verarbeitung` | `Verarbeitung` | 375 | review: merge |
| `Ablege` | `ablegen` | 121 | review: merge |
| `Arbeitnehmende` | `Arbeitnehmer` | 381 | review: merge |
| `Ausschluß` | `Ausschluss` | 453 | review: merge |
| `fahrzeug` | `Fahrzeug` | 406 | review: merge |
| `gesetz` | `Gesetz` | 333 | review: merge |
| `kindgerechten` | `kindgerecht` | 153 | review: merge |
| `Abg` | `Abgeordnete` | 373 | review: merge |
| `Vorbeigehe` | `vorbeigehen` | 375 | review: merge |
| `brave` | `brav` | 306 | review: merge |
| `erreichend` | `erreichen` | 248 | review: merge |
| `ingesamt` | `insgesamt` | 379 | review: merge |
| `seeehr` | `sehr` | 371 | review: merge |
| `spezial` | `speziell` | 288 | review: merge |
| `vorneherein` | `von vornherein` | 371 | review: merge |
| `Atmungsaktiv` | `atmungsaktiv` | 186 | review: merge |
| `Profiteure` | `Profiteur` | 349 | review: merge |
| `gebloggt` | `bloggen` | 90 | review: merge |
| `rutsch` | `rutschen` | 202 | review: merge |
| `tanz` | `tanzen` | 241 | review: merge |
| `Büffet` | `Buffet` | 390 | review: merge |
| `Erweiter` | `erweitern` | 356 | review: merge |
| `Op` | `Operation` | 389 | review: merge |
| `netzwerk` | `Netzwerk` | 395 | review: merge |
| `systems` | `System` | 414 | review: merge |
| `teppich` | `Teppich` | 366 | review: merge |
| `Langweilig` | `langweilig` | 77 | review: merge |
| `gehegt` | `hegen` | 133 | review: merge |
| `Baß` | `Bass` | 1,184 | review: merge |
| `Erhitz` | `erhitzen` | 83 | review: merge |
| `Koenig` | `König` | 361 | review: merge |
| `einladungskarten` | `Einladungskarte` | 273 | review: merge |
| `ti` | `Tier` | 463 | review: merge |
| `Meditier` | `meditieren` | 339 | review: merge |
| `Universelle` | `universell` | 325 | review: merge |
| `Zeitlos` | `zeitlos` | 84 | review: merge |
| `blut` | `Blut` | 362 | review: merge |
| `Fünfte` | `fünfte` | 365 | review: merge |
| `GELD` | `Geld` | 365 | review: merge |
| `recyceltem` | `recyceln` | 406 | review: merge |
| `schränken` | `einschränken` | 440 | review: merge |
| `Sera` | `Serum` | 405 | review: merge |
| `abgesagt` | `absagen` | 86 | review: merge |
| `angaben` | `Angabe` | 365 | review: merge |
| `entstanden` | `entstehen` | 364 | review: merge |
| `hlt` | `halten` | 362 | review: merge |
| `Bort` | `Borte` | 375 | review: merge |
| `rasante` | `rasant` | 229 | review: merge |
| `straße` | `Straße` | 247 | review: merge |
| `techn` | `technisch` | 362 | review: merge |
| `Parcour` | `Parcours` | 262 | review: merge |
| `Zuschau` | `zuschauen` | 405 | review: merge |
| `dutzend` | `Dutzend` | 1,248 | review: merge |
| `kommunikation` | `Kommunikation` | 360 | review: merge |
| `sehnlichst` | `sehnlich` | 364 | review: merge |
| `tuen` | `tun` | 362 | review: merge |
| `Bolz` | `bolzen` | 125 | review: merge |
| `Inh` | `Inhaber` | 386 | review: merge |
| `JAHRE` | `Jahr` | 360 | review: merge |
| `Mopped` | `Moped` | 366 | review: merge |
| `Unbekannt` | `unbekannt` | 637 | review: merge |
| `beschreibung` | `Beschreibung` | 353 | review: merge |
| `mißbrauchen` | `missbrauchen` | 330 | review: merge |
| `transfer` | `Transfer` | 160 | review: merge |
| `verstanden` | `verstehen` | 356 | review: merge |
| `Außergewöhnlich` | `außergewöhnlich` | 121 | review: merge |
| `Irgendwas` | `irgendwas` | 111 | review: merge |
| `Problemlos` | `problemlos` | 272 | review: merge |
| `deal` | `Deal` | 381 | review: merge |
| `moderne` | `modern` | 552 | review: merge |
| `ohr` | `Ohr` | 382 | review: merge |
| `Üben` | `üben` | 204 | review: merge |
| `Aufgepasst` | `aufpassen` | 219 | review: merge |
| `Aufkleben` | `aufkleben` | 358 | review: merge |
| `Kürzere` | `kurz` | 358 | review: merge |
| `geburt` | `Geburt` | 362 | review: merge |
| `traum` | `Traum` | 360 | review: merge |
| `vhs` | `Volkshochschule` | 361 | review: merge |
| `Esch` | `Esche` | 534 | review: merge |
| `Pädophil` | `pädophil` | 90 | review: merge |
| `dekoration` | `Dekoration` | 362 | review: merge |
| `Hinten` | `hinten` | 199 | review: merge |
| `Teuer` | `teuer` | 374 | review: merge |
| `Verstellbarer` | `verstellbar` | 367 | review: merge |
| `bestätigt` | `bestätigen` | 180 | review: merge |
| `linie` | `Linie` | 364 | review: merge |
| `Donuts` | `Donut` | 363 | review: merge |
| `Idealerweise` | `idealerweise` | 85 | review: merge |
| `ausgestrahlt` | `ausstrahlen` | 355 | review: merge |
| `bordell` | `Bordell` | 140 | review: merge |
| `dermassen` | `dermaßen` | 358 | review: merge |
| `mindesten` | `mindeste` | 411 | review: merge |
| `Cd` | `CD` | 355 | review: merge |
| `Lenke` | `lenken` | 172 | review: merge |
| `display` | `Display` | 364 | review: merge |
| `Berufsbildende` | `berufsbildend` | 282 | review: merge |
| `Fernreisen` | `Fernreise` | 353 | review: merge |
| `Gleit` | `gleiten` | 315 | review: merge |
| `begleitet` | `begleiten` | 299 | review: merge |
| `medikament` | `Medikament` | 442 | review: merge |
| `verfgbar` | `verfügbar` | 370 | review: merge |
| `zugeschaltet` | `zuschalten` | 357 | review: merge |
| `Brandenburgische` | `brandenburgisch` | 80 | review: merge |
| `Geringste` | `gering` | 549 | review: merge |
| `grundiert` | `grundieren` | 78 | review: merge |
| `missglückt` | `missglücken` | 191 | review: merge |
| `mässig` | `mäßig` | 344 | review: merge |
| `orginal` | `original` | 351 | review: merge |
| `populärst` | `populär` | 346 | review: merge |
| `reisend` | `Reisende` | 388 | review: merge |
| `wiki` | `Wiki` | 304 | review: merge |
| `Geistige` | `geistig` | 295 | review: merge |
| `geliehen` | `leihen` | 352 | review: merge |
| `gesenkt` | `senken` | 316 | review: merge |
| `heranzukommen` | `herankommen` | 349 | review: merge |
| `lippen` | `Lippe` | 312 | review: merge |
| `schwerbehinderte` | `schwerbehindert` | 306 | review: merge |
| `selbstbewussten` | `selbstbewusst` | 459 | review: merge |
| `weiterbildend` | `weiterbilden` | 345 | review: merge |
| `Bestehende` | `bestehend` | 142 | review: merge |
| `MÜSSEN` | `müssen` | 384 | review: merge |
| `Sideboards` | `Sideboard` | 191 | review: merge |
| `beilaufig` | `beiläufig` | 322 | review: merge |
| `vergrößert` | `vergrößern` | 320 | review: merge |
| `Einmalig` | `einmalig` | 75 | review: merge |
| `Himbeer` | `Himbeere` | 165 | review: merge |
| `detail` | `Detail` | 257 | review: merge |
| `herbst` | `Herbst` | 350 | review: merge |
| `steifer` | `steif` | 199 | review: merge |
| `FeWo` | `Ferienwohnung` | 348 | review: merge |
| `IDs` | `ID` | 527 | review: merge |
| `Rech` | `Rechen` | 353 | review: merge |
| `Schneeschuhwander` | `Schneeschuhwandern` | 387 | review: merge |
| `VIER` | `vier` | 237 | review: merge |
| `dreissig` | `dreißig` | 361 | review: merge |
| `getrieben` | `treiben` | 350 | review: merge |
| `gruppen` | `Gruppe` | 353 | review: merge |
| `saison` | `Saison` | 347 | review: merge |
| `Grüß` | `grüßen` | 407 | review: merge |
| `Handlungsstränge` | `Handlungsstrang` | 137 | review: merge |
| `Persi` | `Persien` | 380 | review: merge |
| `abgetreten` | `abtreten` | 347 | review: merge |
| `ebenholz` | `Ebenholz` | 321 | review: merge |
| `flash` | `Flash` | 363 | review: merge |
| `portal` | `Portal` | 351 | review: merge |
| `restaurant` | `Restaurant` | 339 | review: merge |
| `tee` | `Tee` | 297 | review: merge |
| `änderung` | `Änderung` | 407 | review: merge |
| `Klack` | `Klacks` | 289 | review: merge |
| `award` | `Award` | 346 | review: merge |
| `center` | `Center` | 378 | review: merge |
| `eingeloggte` | `einloggen` | 356 | review: merge |
| `kreiert` | `kreieren` | 67 | review: merge |
| `Investier` | `investieren` | 906 | review: merge |
| `Schnapp` | `schnappen` | 217 | review: merge |
| `Wunderbares` | `wunderbar` | 487 | review: merge |
| `dessous` | `Dessous` | 185 | review: merge |
| `frites` | `Pommes` | 344 | review: merge |
| `sechst` | `sechste` | 223 | review: merge |
| `übern` | `über` | 346 | review: merge |
| `Emotional` | `emotional` | 340 | review: merge |
| `Tyrannen` | `Tyrann` | 342 | review: merge |
| `bersicht` | `Übersicht` | 344 | review: merge |
| `boot` | `Boot` | 380 | review: merge |
| `bus` | `Bus` | 351 | review: merge |
| `erlernt` | `erlernen` | 329 | review: merge |
| `klassich` | `klassisch` | 351 | review: merge |
| `sieg` | `Sieg` | 299 | review: merge |
| `Gnome` | `Gnom` | 295 | review: merge |
| `Markier` | `markieren` | 413 | review: merge |
| `Wfl` | `Wohnfläche` | 343 | review: merge |
| `fhrt` | `führen` | 334 | review: merge |
| `imag` | `Image` | 566 | review: merge |
| `selbstkleben` | `selbstklebend` | 468 | review: merge |
| `Abhole` | `abholen` | 66 | review: merge |
| `Dachgeschoß` | `Dachgeschoss` | 341 | review: merge |
| `Krper` | `Körper` | 342 | review: merge |
| `Mic` | `Mikrofon` | 365 | review: merge |
| `Wurz` | `Wurzel` | 347 | review: merge |
| `aufnahmen` | `Aufnahme` | 338 | review: merge |
| `besucht` | `besuchen` | 287 | review: merge |
| `gestärkt` | `stärken` | 231 | review: merge |
| `medien` | `Medien` | 407 | review: merge |
| `sexfilme` | `Sexfilm` | 196 | review: merge |
| `zeitung` | `Zeitung` | 351 | review: merge |
| `balance` | `Balance` | 235 | review: merge |
| `laesst` | `lassen` | 343 | review: merge |
| `selbsternannte` | `selbsternannt` | 670 | review: merge |
| `wunsch` | `Wunsch` | 347 | review: merge |
| `Minimal` | `minimal` | 365 | review: merge |
| `gehört` | `hören` | 305 | review: merge |
| `latex` | `Latex` | 378 | review: merge |
| `wärend` | `während` | 184 | review: merge |
| `Atlantische` | `atlantisch` | 190 | review: merge |
| `Mecklenburgische` | `mecklenburgisch` | 236 | review: merge |
| `festgehalten` | `festhalten` | 140 | review: merge |
| `geist` | `Geist` | 345 | review: merge |
| `mitglied` | `Mitglied` | 405 | review: merge |
| `saug` | `saugen` | 534 | review: merge |
| `startend` | `starten` | 310 | review: merge |
| `Editier` | `editieren` | 340 | review: merge |
| `Einsteig` | `einsteigen` | 112 | review: merge |
| `Hindus` | `Hindu` | 304 | review: merge |
| `Pfefferkörner` | `Pfefferkorn` | 375 | review: merge |
| `Thal` | `Tal` | 301 | review: merge |
| `diplomarbeit` | `Diplomarbeit` | 264 | review: merge |
| `ergebnisse` | `Ergebnis` | 186 | review: merge |
| `fahrrad` | `Fahrrad` | 338 | review: merge |
| `gelösten` | `lösen` | 444 | review: merge |
| `hall` | `Halle` | 468 | review: merge |
| `interactiv` | `interaktiv` | 133 | review: merge |
| `lizensiert` | `lizenzieren` | 422 | review: merge |
| `pornokino` | `Pornokino` | 342 | review: merge |
| `vergrössert` | `vergrößern` | 375 | review: merge |
| `werd` | `werden` | 89 | review: merge |
| `zahlung` | `Zahlung` | 330 | review: merge |
| `Begrüssung` | `Begrüßung` | 337 | review: merge |
| `Erotisch` | `erotisch` | 61 | review: merge |
| `Mountainbikes` | `Mountainbike` | 593 | review: merge |
| `Vot` | `Vote` | 154 | review: merge |
| `alliierte` | `alliiert` | 160 | review: merge |
| `jeans` | `Jeans` | 299 | review: merge |
| `polizei` | `Polizei` | 339 | review: merge |
| `schuh` | `Schuh` | 967 | review: merge |
| `übung` | `Übung` | 283 | review: merge |
| `Diss` | `Dissertation` | 333 | review: merge |
| `Muck` | `Mucke` | 478 | review: merge |
| `Sach` | `Sache` | 167 | review: merge |
| `Verf` | `Verfasser` | 312 | review: merge |
| `block` | `Block` | 321 | review: merge |
| `consulting` | `Consulting` | 333 | review: merge |
| `existireren` | `existieren` | 279 | review: merge |
| `fleisch` | `Fleisch` | 337 | review: merge |
| `gegner` | `Gegner` | 519 | review: merge |
| `herausgeholt` | `herausholen` | 163 | review: merge |
| `mio` | `Million` | 395 | review: merge |
| `ruck` | `Ruck` | 344 | review: merge |
| `status` | `Status` | 333 | review: merge |
| `Auf` | `auf` | 169 | review: merge |
| `Ausweiche` | `ausweichen` | 357 | review: merge |
| `Eßplatz` | `Essplatz` | 335 | review: merge |
| `Sämlinge` | `Sämling` | 248 | review: merge |
| `april` | `April` | 336 | review: merge |
| `stars` | `Star` | 350 | review: merge |
| `zielgerichteten` | `zielgerichtet` | 387 | review: merge |
| `Atla` | `Atlas` | 634 | review: merge |
| `Maritime` | `maritim` | 422 | review: merge |
| `Orginal` | `Original` | 359 | review: merge |
| `produktion` | `Produktion` | 334 | review: merge |
| `Empfehl` | `empfehlen` | 210 | review: merge |
| `Parallel` | `Parallele` | 549 | review: merge |
| `Pfr` | `Pfarrer` | 343 | review: merge |
| `tank` | `Tank` | 342 | review: merge |
| `ausgehebelt` | `aushebeln` | 270 | review: merge |
| `gekannt` | `kennen` | 332 | review: merge |
| `grösstenteils` | `größtenteils` | 343 | review: merge |
| `kombination` | `Kombination` | 333 | review: merge |
| `sterreich` | `Österreich` | 341 | review: merge |
| `trink` | `trinken` | 343 | review: merge |
| `wun` | `Wunde` | 148 | review: merge |
| `Krass` | `krass` | 282 | review: merge |
| `Verwandel` | `verwandeln` | 313 | review: merge |
| `htte` | `haben` | 349 | review: merge |
| `tatschlich` | `tatsächlich` | 336 | review: merge |
| `ton` | `Ton` | 340 | review: merge |
| `Thür` | `Tür` | 276 | review: merge |
| `aufgaben` | `Aufgabe` | 267 | review: merge |
| `gönn` | `gönnen` | 255 | review: merge |
| `hrt` | `hören` | 334 | review: merge |
| `Ander` | `ander` | 377 | review: merge |
| `ne` | `eine` | 26,899 | review: merge |
| `ober` | `obere` | 20,951 | review: merge |
| `mittler` | `mittlere` | 21,275 | review: merge |
| `selb` | `selbe` | 23,197 | review: merge |
| `Super` | `super` | 18,360 | review: merge |
| `Allgemeine` | `allgemein` | 8,562 | review: merge |
| `Folgende` | `folgend` | 15,788 | review: merge |
| `Prozeß` | `Prozess` | 784 | review: merge |
| `frau` | `Frau` | 16,795 | review: merge |
| `Weitere` | `weiter` | 14,984 | review: merge |
| `letzter` | `letztere` | 9,709 | review: merge |
| `casino` | `Casino` | 10,674 | review: merge |
| `ber` | `über` | 9,092 | review: merge |
| `Große` | `groß` | 6,397 | review: merge |
| `Klein` | `klein` | 8,929 | review: merge |
| `Gleiche` | `gleich` | 9,465 | review: merge |
| `NICHT` | `nicht` | 7,054 | review: merge |
| `eingesetzt` | `einsetzen` | 2,918 | review: merge |
| `Kurze` | `kurz` | 6,588 | review: merge |
| `fuer` | `für` | 3,523 | review: merge |
| `besseres` | `gut` | 531 | review: merge |
| `Voraus` | `voraus` | 7,689 | review: merge |
| `Keywords` | `Keyword` | 6,978 | review: merge |
| `jahr` | `Jahr` | 8,438 | review: merge |
| `bzw` | `beziehungsweise` | 6,812 | review: merge |
| `Schöne` | `schön` | 10,699 | review: merge |
| `nich` | `nicht` | 6,508 | review: merge |
| `geniessen` | `genießen` | 4,774 | review: merge |
| `schonmal` | `schon` | 5,662 | review: merge |
| `gross` | `groß` | 5,133 | review: merge |
| `u` | `und` | 5,297 | review: merge |
| `grösser` | `groß` | 4,073 | review: merge |
| `gestellt` | `stellen` | 463 | review: merge |
| `Andere` | `andere` | 4,747 | review: merge |
| `Mögliche` | `möglich` | 2,145 | review: merge |
| `Wissenswerte` | `wissenswert` | 5,267 | review: merge |
| `präzis` | `präzise` | 5,175 | review: merge |
| `Wichtigste` | `wichtig` | 6,032 | review: merge |
| `porno` | `Porno` | 5,115 | review: merge |
| `zuviel` | `viel` | 429 | review: merge |
| `nem` | `einem` | 5,091 | review: merge |
| `Busse` | `Bus` | 1,540 | review: merge |
| `Frei` | `frei` | 1,975 | review: merge |
| `Becke` | `Becken` | 6,000 | review: merge |
| `gekauft` | `kaufen` | 1,906 | review: merge |
| `bereitgestellt` | `bereitstellen` | 1,171 | review: merge |
| `erworben` | `erwerben` | 2,341 | review: merge |
| `FH` | `Fachhochschule` | 4,709 | review: merge |
| `kind` | `Kind` | 4,827 | review: merge |
| `geliefert` | `liefern` | 2,697 | review: merge |
| `fur` | `für` | 4,588 | review: merge |
| `hergestellt` | `herstellen` | 2,725 | review: merge |
| `gesammelt` | `sammeln` | 1,314 | review: merge |
| `email` | `E-Mail` | 5,752 | review: merge |
| `Deluxe` | `deluxe` | 4,586 | review: merge |
| `vorgestellt` | `vorstellen` | 4,396 | review: merge |
| `Tip` | `Tipp` | 2,272 | review: merge |
| `dating` | `Dating` | 4,124 | review: merge |
| `geschnitten` | `schneiden` | 4,287 | review: merge |
| `geprägt` | `prägen` | 2,068 | review: merge |
| `vorgeschrieben` | `vorschreiben` | 1,795 | review: merge |
| `erschienen` | `erscheinen` | 1,620 | review: merge |
| `geld` | `Geld` | 4,175 | review: merge |
| `Grösse` | `Größe` | 3,437 | review: merge |
| `getrocknet` | `trocknen` | 2,622 | review: merge |
| `anmeldung` | `Anmeldung` | 4,082 | review: merge |
| `Dass` | `dass` | 828 | review: merge |
| `gemäss` | `gemäß` | 4,045 | review: merge |
| `personenbezogene` | `personenbezogen` | 70 | review: merge |
| `knnen` | `können` | 5,033 | review: merge |
| `Einzige` | `einzig` | 5,759 | review: merge |
| `gezeigt` | `zeigen` | 165 | review: merge |
| `Aktuelle` | `aktuell` | 6,030 | review: merge |
| `gefordert` | `fordern` | 122 | review: merge |
| `preis` | `Preis` | 2,913 | review: merge |
| `Anlaß` | `Anlass` | 879 | review: merge |
| `ausschliesslich` | `ausschließlich` | 3,912 | review: merge |
| `übermittelt` | `übermitteln` | 1,223 | review: merge |
| `benannt` | `benennen` | 2,541 | review: merge |
| `gebucht` | `buchen` | 2,829 | review: merge |
| `seite` | `Seite` | 2,563 | review: merge |
| `Fit` | `fit` | 4,259 | review: merge |
| `Sichere` | `sicher` | 3,675 | review: merge |
| `ZU` | `zu` | 2,049 | review: merge |
| `heissen` | `heißen` | 1,786 | review: merge |
| `schliessen` | `schließen` | 1,973 | review: merge |
| `CA` | `circa` | 3,595 | review: merge |
| `Beliebe` | `Belieben` | 1,069 | review: merge |
| `resultierend` | `resultieren` | 610 | review: merge |
| `frauen` | `Frau` | 300 | review: merge |
| `mittel` | `Mittel` | 3,274 | review: merge |
| `Mio` | `Million` | 3,165 | review: merge |
| `gesünder` | `gesund` | 992 | review: merge |
| `Awards` | `Award` | 3,089 | review: merge |
| `pdf` | `PDF` | 3,139 | review: merge |
| `Universal` | `universal` | 3,038 | review: merge |
| `Absolut` | `absolut` | 2,921 | review: merge |
| `Neueste` | `neu` | 3,075 | review: merge |
| `geschrieben` | `schreiben` | 1,840 | review: merge |
| `funktionierend` | `funktionieren` | 2,046 | review: merge |
| `zugeschnitten` | `zuschneiden` | 3,019 | review: merge |
| `wenns` | `wenn` | 2,462 | review: merge |
| `Passende` | `passend` | 1,001 | review: merge |
| `Yorker` | `New Yorker` | 2,340 | review: merge |
| `sohlen` | `Sohle` | 2,982 | review: merge |
| `eingeloggt` | `einloggen` | 253 | review: merge |
| `sooo` | `so` | 3,040 | review: merge |
| `gegründet` | `gründen` | 2,890 | review: merge |
| `ner` | `eine` | 3,357 | review: merge |
| `gehalt` | `halten` | 84 | review: merge |
| `Kompromiß` | `Kompromiss` | 363 | review: merge |
| `wachsend` | `wachsen` | 1,197 | review: merge |
| `ausgebildet` | `ausbilden` | 687 | review: merge |
| `mEHR` | `mehr` | 1,899 | review: merge |
| `mädchen` | `Mädchen` | 1,705 | review: merge |
| `wars` | `sein` | 2,881 | review: merge |
| `knn` | `können` | 1,851 | review: merge |
| `Ähnliche` | `ähnlich` | 2,848 | review: merge |
| `freund` | `Freund` | 3,868 | review: merge |
| `herangezogen` | `heranziehen` | 2,846 | review: merge |
| `skifahren` | `Ski fahren` | 2,802 | review: merge |
| `aussen` | `außen` | 2,774 | review: merge |
| `Fussball` | `Fußball` | 2,784 | review: merge |
| `beid` | `beide` | 1,089 | review: merge |
| `Inkl` | `inklusive` | 1,960 | review: merge |
| `eingegeben` | `eingeben` | 2,758 | review: merge |
| `Fair` | `fair` | 2,774 | review: merge |
| `vorgeschlagen` | `vorschlagen` | 162 | review: merge |
| `letzt` | `letzte` | 1,529 | review: merge |
| `Optional` | `optional` | 1,033 | review: merge |
| `Anschluß` | `Anschluss` | 3,154 | review: merge |
| `erbracht` | `erbringen` | 2,706 | review: merge |
| `Ficke` | `ficken` | 1,685 | review: merge |
| `Script` | `Skript` | 2,101 | review: merge |
| `Mobil` | `mobil` | 2,690 | review: merge |
| `gutgeschrieben` | `gutschreiben` | 2,511 | review: merge |
| `weis` | `wissen` | 2,600 | review: merge |
| `engen` | `eng` | 2,565 | review: merge |
| `Schwitz` | `schwitzen` | 2,214 | review: merge |
| `Verweile` | `verweilen` | 265 | review: merge |
| `JA` | `ja` | 2,529 | review: merge |
| `ONLINE` | `online` | 1,775 | review: merge |
| `Palm` | `Palme` | 2,218 | review: merge |
| `verblieben` | `verbleiben` | 658 | review: merge |
| `Schluß` | `Schluss` | 2,294 | review: merge |
| `seh` | `sehen` | 2,556 | review: merge |
| `anschliessend` | `anschließend` | 4,033 | review: merge |
| `Mega` | `mega` | 2,827 | review: merge |
| `ueber` | `über` | 882 | review: merge |
| `film` | `Film` | 2,857 | review: merge |
| `getroffen` | `treffen` | 2,375 | review: merge |
| `Frisch` | `frisch` | 2,265 | review: merge |
| `Gesund` | `gesund` | 2,374 | review: merge |
| `läng` | `Länge` | 976 | review: merge |
| `Via` | `via` | 2,433 | review: merge |
| `mitgeliefert` | `mitliefern` | 4,938 | review: merge |
| `heiss` | `heiß` | 3,637 | review: merge |
| `Höchste` | `hoch` | 2,337 | review: merge |
| `angestellt` | `Angestellte` | 1,394 | review: merge |
| `bonus` | `Bonus` | 2,280 | review: merge |
| `nächstes` | `nächst` | 1,441 | review: merge |
| `Gruss` | `Gruß` | 1,266 | review: merge |
| `Ausbild` | `Ausbilder` | 2,187 | review: merge |
| `silber` | `Silber` | 2,267 | review: merge |
| `eingereicht` | `einreichen` | 2,301 | review: merge |
| `riesen` | `Riese` | 1,140 | review: merge |
| `verlinkt` | `verlinken` | 4,001 | review: merge |
| `festgelegt` | `festlegen` | 2,015 | review: merge |
| `eingeführt` | `einführen` | 1,171 | review: merge |
| `Mass` | `Maß` | 2,254 | review: merge |
| `Zurück` | `zurück` | 1,827 | review: merge |
| `Hin` | `hin` | 2,233 | review: merge |
| `gemacht` | `machen` | 344 | review: merge |
| `durchgeführt` | `durchführen` | 445 | review: merge |
| `eingebaut` | `einbauen` | 2,259 | review: merge |
| `erfahrung` | `Erfahrung` | 2,352 | review: merge |
| `Startups` | `Startup` | 1,265 | review: merge |
| `videos` | `Video` | 134 | review: merge |
| `schi` | `schier` | 1,334 | review: merge |
| `liess` | `lassen` | 2,206 | review: merge |
| `geworden` | `werden` | 1,847 | review: merge |
| `hand` | `Hand` | 2,245 | review: merge |
| `Schweizerische` | `schweizerisch` | 588 | review: merge |
| `geschaffen` | `schaffen` | 573 | review: merge |
| `Abschluß` | `Abschluss` | 2,189 | review: merge |
| `weissen` | `weiß` | 536 | review: merge |
| `gestiegen` | `steigen` | 901 | review: merge |
| `ding` | `Ding` | 2,245 | review: merge |
| `vornherein` | `von vornherein` | 2,176 | review: merge |
| `gabs` | `geben` | 2,111 | review: merge |
| `Strasse` | `Straße` | 2,164 | review: merge |
| `Kopiere` | `kopieren` | 2,130 | review: merge |
| `rezept` | `Rezept` | 1,866 | review: merge |
| `Jahrtausende` | `Jahrtausend` | 2,027 | review: merge |
| `weiss` | `weiß` | 1,910 | review: merge |
| `bewußt` | `bewusst` | 337 | review: merge |
| `Änder` | `ändern` | 1,278 | review: merge |
| `Vgl` | `vergleichen` | 2,128 | review: merge |
| `internet` | `Internet` | 2,108 | review: merge |
| `Münchener` | `Münchner` | 2,016 | review: merge |
| `äusserst` | `äußerst` | 2,101 | review: merge |
| `jedesmal` | `jedes Mal` | 2,184 | review: merge |
| `herunterzuladen` | `herunterladen` | 2,093 | review: merge |
| `arbeit` | `Arbeit` | 2,093 | review: merge |
| `Weiter` | `weiter` | 1,017 | review: merge |
| `satte` | `satt` | 2,000 | review: merge |
| `Shoppe` | `shoppen` | 2,018 | review: merge |
| `Sträucher` | `Strauch` | 2,239 | review: merge |
| `produkt` | `Produkt` | 2,016 | review: merge |
| `Km` | `Kilometer` | 1,951 | review: merge |
| `habs` | `haben` | 409 | review: merge |
| `Rühr` | `rühren` | 982 | review: merge |
| `Komplett` | `komplett` | 1,898 | review: merge |
| `gr` | `groß` | 1,835 | review: merge |
| `wirds` | `werden` | 1,947 | review: merge |
| `facebook` | `Facebook` | 1,954 | review: merge |
| `stück` | `Stück` | 1,918 | review: merge |
| `Fel` | `Fels` | 373 | review: merge |
| `Grosse` | `groß` | 2,140 | review: merge |
| `erfolgt` | `erfolgen` | 1,917 | review: merge |
| `Regelmäßig` | `regelmäßig` | 1,932 | review: merge |
| `woch` | `Woche` | 2,551 | review: merge |
| `krieg` | `Krieg` | 1,859 | review: merge |
| `Probier` | `probieren` | 713 | review: merge |
| `Positiv` | `positiv` | 531 | review: merge |
| `Virtuelle` | `virtuell` | 1,746 | review: merge |
| `Heiz` | `heizen` | 278 | review: merge |
| `erotik` | `Erotik` | 1,872 | review: merge |
| `wünsch` | `wünschen` | 1,720 | review: merge |
| `mitgelieferten` | `mitliefern` | 99 | review: merge |
| `lust` | `Lust` | 1,842 | review: merge |
| `Unabhängige` | `unabhängig` | 1,330 | review: merge |
| `regelmässig` | `regelmäßig` | 1,747 | review: merge |
| `max` | `maximal` | 1,803 | review: merge |
| `nunmal` | `nun mal` | 1,800 | review: merge |
| `größ` | `Größe` | 78 | review: merge |
| `lach` | `lachen` | 1,357 | review: merge |
| `Modi` | `Modus` | 1,772 | review: merge |
| `ausgeführt` | `ausführen` | 1,765 | review: merge |
| `kleid` | `Kleid` | 1,210 | review: merge |
| `geleistet` | `leisten` | 943 | review: merge |
| `spaß` | `Spaß` | 1,742 | review: merge |
| `Schlimmste` | `schlimm` | 1,751 | review: merge |
| `Frames` | `Frame` | 1,659 | review: merge |
| `Kolbe` | `Kolben` | 1,743 | review: merge |
| `meinung` | `Meinung` | 1,693 | review: merge |
| `vorgegeben` | `vorgeben` | 509 | review: merge |
| `koennen` | `können` | 1,769 | review: merge |
| `Kat` | `Katalysator` | 1,670 | review: merge |
| `beig` | `beige` | 1,646 | review: merge |
| `angeführt` | `anführen` | 61 | review: merge |
| `gezogen` | `ziehen` | 1,733 | review: merge |
| `Brennen` | `brennen` | 1,528 | review: merge |
| `ausgelegt` | `auslegen` | 554 | review: merge |
| `slots` | `Slot` | 1,924 | review: merge |
| `auseinanderzusetzen` | `auseinandersetzen` | 1,717 | review: merge |
| `kauf` | `Kauf` | 1,816 | review: merge |
| `gefertigt` | `fertigen` | 1,681 | review: merge |
| `mail` | `Mail` | 1,698 | review: merge |
| `Azubis` | `Azubi` | 1,765 | review: merge |
| `Typisch` | `typisch` | 1,753 | review: merge |
| `zertifizierter` | `zertifizieren` | 417 | review: merge |
| `Lade` | `laden` | 1,348 | review: merge |
| `sach` | `Sache` | 2,019 | review: merge |
| `Absende` | `absenden` | 1,384 | review: merge |
| `Nuß` | `Nuss` | 69 | review: merge |
| `Telefoniere` | `telefonieren` | 1,465 | review: merge |
| `muschi` | `Muschi` | 1,682 | review: merge |
| `Technisch` | `technisch` | 1,792 | review: merge |
| `Emailadresse` | `E-Mail-Adresse` | 1,669 | review: merge |
| `plan` | `Plan` | 885 | review: merge |
| `Aufl` | `Auflage` | 1,913 | review: merge |
| `bett` | `Bett` | 1,684 | review: merge |
| `platz` | `Platz` | 1,605 | review: merge |
| `ei` | `Ei` | 1,783 | review: merge |
| `reg` | `rege` | 1,727 | review: merge |
| `IM` | `im` | 5,126 | review: merge |
| `dam` | `Dame` | 745 | review: merge |
| `soooo` | `so` | 1,674 | review: merge |
| `jahren` | `Jahr` | 119 | review: merge |
| `Kleinste` | `klein` | 1,640 | review: merge |
| `Kongreß` | `Kongress` | 1,752 | review: merge |
| `archiviert` | `archivieren` | 235 | review: merge |
| `Studier` | `studieren` | 272 | review: merge |
| `dritt` | `dritte` | 2,028 | review: merge |
| `chat` | `Chat` | 1,589 | review: merge |
| `Optimal` | `optimal` | 1,571 | review: merge |
| `monat` | `Monat` | 1,700 | review: merge |
| `HERR` | `Herr` | 1,605 | review: merge |
| `natur` | `Natur` | 1,609 | review: merge |
| `Spezielle` | `speziell` | 1,599 | review: merge |
| `kopf` | `Kopf` | 1,572 | review: merge |
| `Jederzeit` | `jederzeit` | 1,622 | review: merge |
| `Wohlfühle` | `wohlfühlen` | 1,138 | review: merge |
| `gro` | `groß` | 1,670 | review: merge |
| `google` | `Google` | 1,555 | review: merge |
| `ichs` | `ich` | 1,584 | review: merge |
| `test` | `Test` | 2,047 | review: merge |
| `freundin` | `Freund` | 409 | review: merge |
| `Putze` | `putzen` | 180 | review: merge |
| `anfang` | `Anfang` | 1,607 | review: merge |
| `einzahlung` | `Einzahlung` | 1,570 | review: merge |
| `arsch` | `Arsch` | 1,573 | review: merge |
| `Eindrücken` | `Eindruck` | 1,570 | review: merge |
| `süss` | `süß` | 1,476 | review: merge |
| `fönen` | `föhnen` | 1,563 | review: merge |
| `nichtmal` | `nicht` | 1,539 | review: merge |
| `bloss` | `bloß` | 1,651 | review: merge |
| `letz` | `letzte` | 354 | review: merge |
| `Wichtige` | `wichtig` | 1,602 | review: merge |
| `Indoor` | `indoor` | 1,382 | review: merge |
| `zieh` | `ziehen` | 1,142 | review: merge |
| `Wilder` | `Wilde` | 1,850 | review: merge |
| `Eigen` | `eigen` | 1,466 | review: merge |
| `Kaufleute` | `Kaufmann` | 1,482 | review: merge |
| `Tapet` | `Tapete` | 213 | review: merge |
| `Ziff` | `Ziffer` | 1,641 | review: merge |
| `äussern` | `äußern` | 642 | review: merge |
| `zurückgelegen` | `zurücklegen` | 360 | review: merge |
| `Davor` | `davor` | 78 | review: merge |
| `Hop` | `Hip-Hop` | 655 | review: merge |
| `smarte` | `smart` | 1,324 | review: merge |
| `platzsparen` | `platzsparend` | 253 | review: merge |
| `vergleich` | `Vergleich` | 1,606 | review: merge |
| `Polle` | `Pollen` | 276 | review: merge |
| `viert` | `vierte` | 145 | review: merge |
| `MitarbeiterIn` | `Mitarbeiterin` | 156 | review: merge |
| `text` | `Text` | 1,487 | review: merge |
| `Hur` | `Hure` | 1,680 | review: merge |
| `buch` | `Buch` | 1,538 | review: merge |
| `Keiner` | `keiner` | 99 | review: merge |
| `nasse` | `nass` | 220 | review: merge |
| `ÜBER` | `über` | 885 | review: merge |
| `haar` | `Haar` | 1,495 | review: merge |
| `Stolle` | `Stollen` | 1,477 | review: merge |
| `NEUE` | `neu` | 1,475 | review: merge |
| `website` | `Website` | 878 | review: merge |
| `stammend` | `stammen` | 229 | review: merge |
| `Mischen` | `mischen` | 1,124 | review: merge |
| `grund` | `Grund` | 1,408 | review: merge |
| `Kg` | `Kilogramm` | 1,461 | review: merge |
| `Klare` | `klar` | 1,466 | review: merge |
| `Optisch` | `optisch` | 1,441 | review: merge |
| `pornos` | `Porno` | 1,454 | review: merge |
| `gings` | `gehen` | 1,454 | review: merge |
| `bisch` | `bisschen` | 1,504 | review: merge |
| `drückt` | `drücken` | 282 | review: merge |
| `mitgebracht` | `mitbringen` | 646 | review: merge |
| `Bohr` | `bohren` | 1,266 | review: merge |
| `Schönste` | `schön` | 1,444 | review: merge |
| `signiert` | `signieren` | 730 | review: merge |
| `vorangetrieben` | `vorantreiben` | 1,449 | review: merge |
| `Versandkostenfrei` | `versandkostenfrei` | 1,549 | review: merge |
| `mssen` | `müssen` | 1,538 | review: merge |
| `gesehen` | `sehen` | 696 | review: merge |
| `wass` | `Wasser` | 1,178 | review: merge |
| `Regional` | `regional` | 1,192 | review: merge |
| `gestohlen` | `stehlen` | 817 | review: merge |
| `sachen` | `Sache` | 863 | review: merge |
| `vllt` | `vielleicht` | 1,587 | review: merge |
| `nachgewiesen` | `nachweisen` | 1,428 | review: merge |
| `respektiv` | `respektive` | 1,536 | review: merge |
| `club` | `Club` | 74 | review: merge |
| `Zin` | `Zins` | 192 | review: merge |
| `iss` | `essen` | 698 | review: merge |
| `Einfluß` | `Einfluss` | 1,659 | review: merge |
| `Schlitt` | `Schlitten` | 1,412 | review: merge |
| `handy` | `Handy` | 1,312 | review: merge |
| `bestanden` | `bestehen` | 1,392 | review: merge |
| `whrend` | `während` | 933 | review: merge |
| `farbe` | `Farbe` | 893 | review: merge |
| `versuch` | `versuchen` | 1,183 | review: merge |
| `aufgesetzt` | `aufsetzen` | 1,283 | review: merge |
| `angezeigt` | `anzeigen` | 649 | review: merge |
| `stehend` | `stehen` | 1,428 | review: merge |
| `teen` | `Teen` | 1,273 | review: merge |
| `klingend` | `klingen` | 386 | review: merge |
| `beschlossen` | `beschließen` | 96 | review: merge |
| `Beschluß` | `Beschluss` | 1,140 | review: merge |
| `Radikaler` | `Radikale` | 1,192 | review: merge |
| `Größte` | `groß` | 1,376 | review: merge |
| `Blogg` | `bloggen` | 69 | review: merge |
| `eMail` | `E-Mail` | 73 | review: merge |
| `Lappe` | `Lappen` | 1,372 | review: merge |
| `material` | `Material` | 1,629 | review: merge |
| `Guides` | `Guide` | 511 | review: merge |
| `geimpft` | `impfen` | 1,413 | review: merge |
| `Ambient` | `Ambiente` | 370 | review: merge |
| `Offen` | `offen` | 1,003 | review: merge |
| `idee` | `Idee` | 1,484 | review: merge |
| `gam` | `Game` | 3,069 | review: merge |
| `rest` | `Rest` | 1,382 | review: merge |
| `zugedeckt` | `zudecken` | 1,522 | review: merge |
| `beispiel` | `Beispiel` | 1,262 | review: merge |
| `frohe` | `froh` | 83 | review: merge |
| `form` | `Form` | 1,359 | review: merge |
| `grossartig` | `großartig` | 883 | review: merge |
| `Geile` | `geil` | 1,590 | review: merge |
| `partnervermittlung` | `Partnervermittlung` | 1,357 | review: merge |
| `Hip` | `hip` | 522 | review: merge |
| `fängt` | `fangen` | 3,653 | review: merge |
| `bad` | `Bad` | 1,255 | review: merge |
| `vorgenommen` | `vornehmen` | 777 | review: merge |
| `anpasst` | `anpassen` | 1,656 | review: merge |
| `bein` | `Bein` | 1,362 | review: merge |
| `shop` | `Shop` | 1,321 | review: merge |
| `hats` | `haben` | 1,328 | review: merge |
| `statten` | `gestatten` | 1,956 | review: merge |
| `fick` | `ficken` | 1,363 | review: merge |
| `slot` | `Slot` | 954 | review: merge |
| `Installieren` | `installieren` | 125 | review: merge |
| `baby` | `Baby` | 1,301 | review: merge |
| `schrägen` | `schräg` | 789 | review: merge |
| `Klickt` | `klicken` | 256 | review: merge |
| `geblieben` | `bleiben` | 172 | review: merge |
| `ggf` | `gegebenenfalls` | 1,510 | review: merge |
| `Blind` | `blind` | 1,290 | review: merge |
| `version` | `Version` | 1,281 | review: merge |
| `angepassten` | `angepasst` | 73 | review: merge |
| `natrlich` | `natürlich` | 1,303 | review: merge |
| `land` | `Land` | 1,412 | review: merge |
| `Feinste` | `fein` | 1,288 | review: merge |
| `menschen` | `Mensch` | 1,232 | review: merge |
| `titten` | `Titte` | 1,171 | review: merge |
| `schritt` | `Schritt` | 727 | review: merge |
| `fahr` | `fahren` | 985 | review: merge |
| `person` | `Person` | 1,224 | review: merge |
| `jen` | `jener` | 1,486 | review: merge |
| `Vibrationen` | `Vibration` | 540 | review: merge |
| `herausgekommen` | `herauskommen` | 427 | review: merge |
| `Pilat` | `Pilates` | 1,085 | review: merge |
| `geschenk` | `Geschenk` | 1,414 | review: merge |
| `KM` | `Kilometer` | 1,258 | review: merge |
| `Lecker` | `lecker` | 1,257 | review: merge |
| `bescheid` | `Bescheid` | 1,286 | review: merge |
| `od` | `oder` | 1,251 | review: merge |
| `Toke` | `Token` | 885 | review: merge |
| `begonnen` | `beginnen` | 1,223 | review: merge |
| `genommen` | `nehmen` | 783 | review: merge |
| `kontrolliert` | `kontrollieren` | 1,004 | review: merge |
| `berichte` | `berichten` | 299 | review: merge |
| `dichter` | `dicht` | 1,478 | review: merge |
| `Theoretisch` | `theoretisch` | 1,313 | review: merge |
| `Empfehlenswert` | `empfehlenswert` | 158 | review: merge |
| `angehörig` | `Angehörige` | 1,247 | review: merge |
| `Nass` | `nass` | 1,035 | review: merge |
| `befüllt` | `befüllen` | 234 | review: merge |
| `mglich` | `möglich` | 1,276 | review: merge |
| `sO` | `so` | 787 | review: merge |
| `schweizer` | `Schweizer` | 516 | review: merge |
| `Zentral` | `zentral` | 1,050 | review: merge |
| `Individuell` | `individuell` | 297 | review: merge |
| `blog` | `Blog` | 944 | review: merge |
| `fleissig` | `fleißig` | 1,245 | review: merge |
| `ausgeschieden` | `ausscheiden` | 959 | review: merge |
| `eingegangen` | `eingehen` | 939 | review: merge |
| `aufgerufen` | `aufrufen` | 1,175 | review: merge |
| `Faß` | `Fass` | 1,093 | review: merge |
| `resp` | `respektive` | 1,209 | review: merge |
| `naß` | `nass` | 868 | review: merge |
| `Ne` | `eine` | 379 | review: merge |
| `anschliessen` | `anschließen` | 1,030 | review: merge |
| `angst` | `Angst` | 1,205 | review: merge |
| `glück` | `Glück` | 1,205 | review: merge |
| `blick` | `Blick` | 1,021 | review: merge |
| `konnen` | `können` | 397 | review: merge |
| `bereich` | `Bereich` | 1,098 | review: merge |
| `mitgelieferte` | `mitliefern` | 364 | review: merge |
| `jetz` | `jetzt` | 1,198 | review: merge |
| `mund` | `Mund` | 1,213 | review: merge |
| `Ziehe` | `ziehen` | 1,449 | review: merge |
| `angebot` | `Angebot` | 1,232 | review: merge |
| `angefochten` | `anfechten` | 1,193 | review: merge |
| `MwSt` | `Mehrwertsteuer` | 1,250 | review: merge |
| `auseinandergesetzt` | `auseinandersetzen` | 1,104 | review: merge |
| `hätt` | `haben` | 1,206 | review: merge |
| `menge` | `Menge` | 922 | review: merge |
| `Upgrad` | `Upgrade` | 1,192 | review: merge |
| `versteh` | `verstehen` | 1,001 | review: merge |
| `Analog` | `analog` | 1,228 | review: merge |
| `Sicher` | `sichern` | 433 | review: merge |
| `gefühl` | `Gefühl` | 1,134 | review: merge |
| `Öfter` | `oft` | 1,287 | review: merge |
| `gesicht` | `Gesicht` | 1,171 | review: merge |
| `Schießen` | `schießen` | 139 | review: merge |
| `Elegant` | `elegant` | 668 | review: merge |
| `gebaut` | `bauen` | 491 | review: merge |
| `verbündet` | `Verbündete` | 1,444 | review: merge |
| `updat` | `Update` | 1,324 | review: merge |
| `Lokomotiv` | `Lokomotive` | 1,277 | review: merge |
| `aug` | `Auge` | 255 | review: merge |
| `ergebend` | `ergeben` | 819 | review: merge |
| `Mglichkeit` | `Möglichkeit` | 949 | review: merge |
| `Rheinische` | `rheinisch` | 365 | review: merge |
| `erfahrungen` | `Erfahrung` | 1,028 | review: merge |
| `leser` | `Leser` | 282 | review: merge |
| `Sauber` | `sauber` | 1,141 | review: merge |
| `körper` | `Körper` | 1,137 | review: merge |
| `gehostet` | `hosten` | 203 | review: merge |
| `Brocke` | `Brocken` | 1,267 | review: merge |
| `Stk` | `Stück` | 1,131 | review: merge |
| `sexkontakte` | `Sexkontakt` | 766 | review: merge |
| `soo` | `so` | 1,131 | review: merge |
| `spiel` | `Spiel` | 1,156 | review: merge |
| `Flexibel` | `flexibel` | 1,138 | review: merge |
| `fu` | `für` | 4,926 | review: merge |
| `gedacht` | `denken` | 1,123 | review: merge |
| `Lego` | `LEGO` | 1,535 | review: merge |
| `ide` | `Idee` | 364 | review: merge |
| `erhoben` | `erheben` | 1,119 | review: merge |
| `dargestellt` | `darstellen` | 1,118 | review: merge |
| `Ergo` | `ergo` | 1,113 | review: merge |
| `kastriert` | `kastrieren` | 216 | review: merge |
| `AGBs` | `AGB` | 264 | review: merge |
| `getätigt` | `tätigen` | 102 | review: merge |
| `Warm` | `warm` | 1,122 | review: merge |
| `flirt` | `Flirt` | 675 | review: merge |
| `Jüngste` | `jung` | 1,129 | review: merge |
| `Superlative` | `Superlativ` | 226 | review: merge |
| `Beweg` | `bewegen` | 474 | review: merge |
| `nam` | `Name` | 810 | review: merge |
| `tisch` | `Tisch` | 1,084 | review: merge |
| `apotheke` | `Apotheke` | 1,102 | review: merge |
| `oma` | `Oma` | 1,109 | review: merge |
| `swing` | `Swing` | 1,089 | review: merge |
| `Wasserdicht` | `wasserdicht` | 1,100 | review: merge |
| `musik` | `Musik` | 1,125 | review: merge |
| `escort` | `Escort` | 839 | review: merge |
| `verkauf` | `Verkauf` | 1,095 | review: merge |
| `Datenschutzgrundverordnung` | `Datenschutz-Grundverordnung` | 1,092 | review: merge |
| `damen` | `Dame` | 705 | review: merge |
| `kryptowährung` | `Kryptowährung` | 928 | review: merge |
| `Kompakt` | `kompakt` | 1,096 | review: merge |
| `zeig` | `zeigen` | 1,094 | review: merge |
| `benutzerdefinierte` | `benutzerdefiniert` | 1,162 | review: merge |
| `spass` | `Spaß` | 1,092 | review: merge |
| `sinn` | `Sinn` | 1,097 | review: merge |
| `Anpasse` | `anpassen` | 278 | review: merge |
| `Anschaue` | `anschauen` | 212 | review: merge |
| `ergangen` | `ergehen` | 72 | review: merge |
| `uber` | `über` | 1,061 | review: merge |
| `Auffällig` | `auffällig` | 72 | review: merge |
| `möglichkeit` | `Möglichkeit` | 1,070 | review: merge |
| `einher` | `einhergehen` | 1,840 | review: merge |
| `magern` | `mager` | 388 | review: merge |
| `jedenfall` | `jedenfalls` | 1,075 | review: merge |
| `eig` | `eigentlich` | 1,084 | review: merge |
| `amateur` | `Amateur` | 826 | review: merge |
| `Stor` | `Store` | 784 | review: merge |
| `urlaub` | `Urlaub` | 1,096 | review: merge |
| `energiesparen` | `energiesparend` | 1,109 | review: merge |
| `start` | `Start` | 1,104 | review: merge |
| `massage` | `Massage` | 1,255 | review: merge |
| `Genuß` | `Genuss` | 625 | review: merge |
| `verträumen` | `verträumt` | 1,054 | review: merge |
| `wg` | `Wohngemeinschaft` | 1,086 | review: merge |
| `Lebende` | `leben` | 1,068 | review: merge |
| `Aug` | `Auge` | 1,045 | review: merge |
| `Ficht` | `Fichte` | 1,125 | review: merge |
| `artikel` | `Artikel` | 1,072 | review: merge |
| `unterlegt` | `unterlegen` | 413 | review: merge |
| `Bewußtsein` | `Bewusstsein` | 1,039 | review: merge |
| `kanns` | `können` | 511 | review: merge |
| `antwort` | `Antwort` | 1,050 | review: merge |
| `kunden` | `Kunde#Masc` | 1,217 | review: merge |
| `bissl` | `bisschen` | 1,022 | review: merge |
| `Trainiere` | `trainieren` | 1,015 | review: merge |
| `hochzeit` | `Hochzeit` | 1,027 | review: merge |
| `Starke` | `stark` | 1,524 | review: merge |
| `exkl` | `exklusive` | 1,035 | review: merge |
| `fallend` | `fallen` | 1,079 | review: merge |
| `schuhe` | `Schuh` | 388 | review: merge |
| `Di` | `Dienstag` | 779 | review: merge |
| `mitgeteilt` | `mitteilen` | 1,014 | review: merge |
| `web` | `Web` | 1,056 | review: merge |
| `Psych` | `Psyche` | 188 | review: merge |
| `ect` | `etc` | 1,013 | review: merge |
| `mitte` | `Mitte` | 1,014 | review: merge |
| `Kollage` | `Collage` | 942 | review: merge |
| `Informieren` | `informieren` | 5,438 | review: merge |
| `Mrz` | `März` | 1,064 | review: merge |
| `aufsteigend` | `aufsteigen` | 310 | review: merge |
| `benötigt` | `benötigen` | 1,259 | review: merge |
| `dr` | `Doktor` | 1,006 | review: merge |
| `Relaxen` | `relaxen` | 678 | review: merge |
| `entscheide` | `entscheiden` | 1,083 | review: merge |
| `Hilfreich` | `hilfreich` | 551 | review: merge |
| `transparente` | `transparent` | 191 | review: merge |
| `namen` | `Name` | 137 | review: merge |
| `Bik` | `Bike` | 986 | review: merge |
| `Vorn` | `vorn` | 959 | review: merge |
| `rückblicken` | `rückblickend` | 997 | review: merge |
| `Schloß` | `Schloss` | 103 | review: merge |
| `fühl` | `fühlen` | 827 | review: merge |
| `Pauschalreisen` | `Pauschalreise` | 973 | review: merge |
| `zarte` | `zart` | 1,883 | review: merge |
| `Cupcakes` | `Cupcake` | 804 | review: merge |
| `detaillierter` | `detailliert` | 87 | review: merge |
| `Bänder` | `Band` | 1,136 | review: merge |
| `gefahren` | `fahren` | 1,043 | review: merge |
| `kontakt` | `Kontakt` | 1,517 | review: merge |
| `Gültig` | `gültig` | 902 | review: merge |
| `fahrt` | `Fahrt` | 96 | review: merge |
| `Automatisch` | `automatisch` | 977 | review: merge |
| `Schmunzel` | `schmunzeln` | 975 | review: merge |
| `Klassisch` | `klassisch` | 886 | review: merge |
| `stossen` | `stoßen` | 615 | review: merge |
| `Sortier` | `sortieren` | 977 | review: merge |
| `gelegt` | `legen` | 136 | review: merge |
| `erhälst` | `erhalten` | 966 | review: merge |
| `markt` | `Markt` | 965 | review: merge |
| `Außergewöhnliche` | `außergewöhnlich` | 845 | review: merge |
| `beidem` | `beide` | 116 | review: merge |
| `gesetzl` | `gesetzlich` | 966 | review: merge |
| `Verleg` | `verlegen` | 986 | review: merge |
| `Pflegebedürftiger` | `Pflegebedürftige` | 966 | review: merge |
| `richtung` | `Richtung` | 955 | review: merge |
| `Nachlaß` | `Nachlass` | 958 | review: merge |
| `feuchten` | `feucht` | 979 | review: merge |
| `übernommen` | `übernehmen` | 955 | review: merge |
| `nciht` | `nicht` | 952 | review: merge |
| `Zuschuß` | `Zuschuss` | 100 | review: merge |
| `Anfasse` | `anfassen` | 120 | review: merge |
| `herzlichst` | `herzlich` | 1,169 | review: merge |
| `Zeugin` | `Zeuge` | 533 | review: merge |
| `abgeleitet` | `ableiten` | 948 | review: merge |
| `Nicht` | `nicht` | 1,012 | review: merge |
| `grosszügig` | `großzügig` | 1,015 | review: merge |
| `Bürgerliche` | `bürgerlich` | 945 | review: merge |
| `UM` | `um` | 645 | review: merge |
| `gefördert` | `fördern` | 307 | review: merge |
| `ort` | `Ort` | 1,026 | review: merge |
| `Lach` | `Lachs` | 395 | review: merge |
| `unterschrieben` | `unterschreiben` | 944 | review: merge |
| `jungs` | `Junge#Masc` | 931 | review: merge |
| `gekühlt` | `kühlen` | 942 | review: merge |
| `pulverbeschichtet` | `pulverbeschichten` | 1,257 | review: merge |
| `gesperrt` | `sperren` | 849 | review: merge |
| `singlebörse` | `Singlebörse` | 686 | review: merge |
| `Bedien` | `bedienen` | 545 | review: merge |
| `Gelernte` | `gelernt` | 920 | review: merge |
| `einzelnen` | `einzeln` | 2,896 | review: merge |
| `Briefumschläge` | `Briefumschlag` | 197 | review: merge |
| `eltern` | `Eltern` | 930 | review: merge |
| `Fluß` | `Fluss` | 978 | review: merge |
| `Offensichtlich` | `offensichtlich` | 157 | review: merge |
| `geburtstag` | `Geburtstag` | 783 | review: merge |
| `Maser` | `Masern` | 937 | review: merge |
| `farben` | `Farbe` | 522 | review: merge |
| `nimm` | `nimmer` | 1,353 | review: merge |
| `praxisnahe` | `praxisnah` | 105 | review: merge |
| `Intelligent` | `intelligent` | 861 | review: merge |
| `interesse` | `Interesse` | 925 | review: merge |
| `Geschenkgutscheine` | `Geschenkgutschein` | 306 | review: merge |
| `Sep` | `September` | 838 | review: merge |
| `echtgeld` | `Echtgeld` | 907 | review: merge |
| `gang` | `Gang` | 1,046 | review: merge |
| `gegangen` | `gehen` | 861 | review: merge |
| `Lösen` | `lösen` | 460 | review: merge |
| `Selbstständig` | `selbstständig` | 303 | review: merge |
| `Erdgeschoß` | `Erdgeschoss` | 834 | review: merge |
| `KIT` | `Kit` | 924 | review: merge |
| `dafr` | `dafür` | 911 | review: merge |
| `gehandelt` | `handeln` | 492 | review: merge |
| `geilen` | `geil` | 825 | review: merge |
| `beitrag` | `Beitrag` | 907 | review: merge |
| `mitgeführt` | `mitführen` | 532 | review: merge |
| `wort` | `Wort` | 848 | review: merge |
| `kabel` | `Kabel` | 896 | review: merge |
| `bdsm` | `BDSM` | 902 | review: merge |
| `unsre` | `unser` | 814 | review: merge |
| `Abschalte` | `abschalten` | 839 | review: merge |
| `Terasse` | `Terrasse` | 898 | review: merge |
| `erlebt` | `erleben` | 890 | review: merge |
| `Experimentier` | `experimentieren` | 641 | review: merge |
| `einschl` | `einschließlich` | 896 | review: merge |
| `vieleicht` | `vielleicht` | 909 | review: merge |
| `zeitnahe` | `zeitnah` | 130 | review: merge |
| `stunde` | `Stunde` | 724 | review: merge |
| `box` | `Box` | 914 | review: merge |
| `job` | `Job` | 892 | review: merge |
| `Gefall` | `Gefälle` | 892 | review: merge |
| `Jüdische` | `jüdisch` | 862 | review: merge |
| `roll` | `Rolle` | 798 | review: merge |
| `Sele` | `Selen` | 890 | review: merge |
| `Freu` | `sich freuen` | 652 | review: merge |
| `Zang` | `Zange` | 70 | review: merge |
| `leistung` | `Leistung` | 824 | review: merge |
| `Anziehe` | `anziehen` | 565 | review: merge |
| `wärs` | `sein` | 875 | review: merge |
| `Gibts` | `geben` | 86 | review: merge |
| `poste` | `posten` | 274 | review: merge |
| `Geil` | `geil` | 716 | review: merge |
| `Herberg` | `Herberge` | 741 | review: merge |
| `Programmieren` | `programmieren` | 367 | review: merge |
| `lik` | `Like` | 317 | review: merge |
| `orang` | `orange` | 2,124 | review: merge |
| `admin` | `Admin` | 860 | review: merge |
| `geschichte` | `Geschichte` | 894 | review: merge |
| `ziel` | `Ziel` | 591 | review: merge |
| `Außen` | `außen` | 160 | review: merge |
| `zurückgeschickt` | `zurückschicken` | 866 | review: merge |
| `ahnung` | `Ahnung` | 869 | review: merge |
| `evt` | `eventuell` | 981 | review: merge |
| `höhe` | `Höhe` | 867 | review: merge |
| `Westfälische` | `westfälisch` | 793 | review: merge |
| `luft` | `Luft` | 863 | review: merge |
| `aufm` | `auf` | 861 | review: merge |
| `Programmier` | `programmieren` | 609 | review: merge |
| `angesteuert` | `ansteuern` | 973 | review: merge |
| `umgesetzt` | `umsetzen` | 856 | review: merge |
| `Ambulante` | `ambulant` | 1,002 | review: merge |
| `nrw` | `NRW` | 808 | review: merge |
| `Pc` | `PC` | 851 | review: merge |
| `Rach` | `Rachen` | 193 | review: merge |
| `vgl` | `vergleichen` | 826 | review: merge |
| `angetrieben` | `antreiben` | 851 | review: merge |
| `ists` | `sein` | 849 | review: merge |
| `kannste` | `können` | 849 | review: merge |
| `wuerde` | `werden` | 814 | review: merge |
| `Höchst` | `höchst` | 1,053 | review: merge |
| `komplizieren` | `kompliziert` | 1,295 | review: merge |
| `erfolg` | `Erfolg` | 1,157 | review: merge |
| `pass` | `passen` | 791 | review: merge |
| `zoll` | `Zoll` | 1,072 | review: merge |
| `Mwst` | `Mehrwertsteuer` | 847 | review: merge |
| `bezug` | `Bezug` | 848 | review: merge |
| `begangen` | `begehen` | 100 | review: merge |
| `Botanische` | `botanisch` | 851 | review: merge |
| `Ruhig` | `ruhig` | 825 | review: merge |
| `Vorlese` | `vorlesen` | 882 | review: merge |
| `gelinkt` | `linken` | 83 | review: merge |
| `Jüngere` | `jung` | 841 | review: merge |
| `vereinigt` | `vereinigen` | 76 | review: merge |
| `Loslasse` | `loslassen` | 603 | review: merge |
| `finds` | `finden` | 837 | review: merge |
| `Fein` | `fein` | 658 | review: merge |
| `Mrd` | `Milliarde` | 855 | review: merge |
| `abschliessen` | `abschließen` | 648 | review: merge |
| `gestaltet` | `gestalten` | 835 | review: merge |
| `Verfügbar` | `verfügbar` | 1,395 | review: merge |
| `kraß` | `krass` | 285 | review: merge |
| `natuerlich` | `natürlich` | 844 | review: merge |
| `Kribbel` | `kribbeln` | 924 | review: merge |
| `genutzt` | `nutzen` | 778 | review: merge |
| `vereinbart` | `vereinbaren` | 759 | review: merge |
| `Befülle` | `befüllen` | 444 | review: merge |
| `aUCH` | `auch` | 951 | review: merge |
| `Dumme` | `dumm` | 823 | review: merge |
| `bekomm` | `bekommen` | 830 | review: merge |
| `cd` | `CD` | 819 | review: merge |
| `Fifa` | `FIFA` | 820 | review: merge |
| `Füsse` | `Fuß` | 1,771 | review: merge |
| `herausgegeben` | `herausgeben` | 401 | review: merge |
| `jmd` | `jemand` | 819 | review: merge |
| `multipliziert` | `multiplizieren` | 803 | review: merge |
| `Bünde` | `Bund` | 820 | review: merge |
| `Förder` | `fördern` | 859 | review: merge |
| `Norddeutsche` | `norddeutsch` | 559 | review: merge |
| `Knowhow` | `Know-how` | 841 | review: merge |
| `m` | `M` | 33,948 | review: merge |
| `x` | `X` | 62,292 | review: merge |
| `s` | `S` | 45,180 | review: merge |
| `g` | `G` | 29,168 | review: merge |
| `Gern` | `gern` | 22,904 | review: merge |
| `Online` | `online` | 6,160 | review: merge |
| `b` | `B` | 19,940 | review: merge |
| `e` | `E` | 14,533 | review: merge |
| `l` | `L` | 11,294 | review: merge |
| `c` | `C` | 11,596 | review: merge |
| `t` | `T` | 503 | review: merge |
| `Erste` | `erste` | 10,396 | review: merge |
| `Mag` | `mögen` | 6,748 | review: merge |
| `Nächste` | `nächst` | 4,289 | review: merge |
| `eBook` | `E-Book` | 5,527 | review: merge |
| `radfahren` | `Rad fahren` | 4,700 | review: merge |
| `Lieber` | `lieber` | 770 | review: merge |
| `fall` | `Fall` | 3,560 | review: merge |
| `Mehr` | `mehr` | 2,680 | review: merge |
| `Werkstätte` | `Werkstatt` | 3,721 | review: merge |
| `Tablets` | `Tablet` | 117 | review: merge |
| `Praktische` | `praktisch` | 3,540 | review: merge |
| `Perfekt` | `perfekt` | 3,313 | review: merge |
| `Letzte` | `letzte` | 1,335 | review: merge |
| `DVDs` | `DVD` | 70 | review: merge |
| `hellen` | `hell` | 2,449 | review: merge |
| `Potenziale` | `Potenzial` | 2,743 | review: merge |
| `Handeln` | `handeln` | 2,386 | review: merge |
| `Dinger` | `Ding` | 2,393 | review: merge |
| `Displays` | `Display` | 2,121 | review: merge |
| `Lassen` | `lassen` | 93 | review: merge |
| `Tippen` | `tippen` | 1,791 | review: merge |
| `Module` | `Modul` | 2,334 | review: merge |
| `samen` | `Samen` | 2,458 | review: merge |
| `Aktiv` | `aktiv` | 1,688 | review: merge |
| `Medizinische` | `medizinisch` | 1,672 | review: merge |
| `Mods` | `Mod` | 969 | review: merge |
| `Größere` | `groß` | 1,784 | review: merge |
| `Pools` | `Pool` | 1,637 | review: merge |
| `Negativ` | `negativ` | 1,318 | review: merge |
| `Prüfen` | `prüfen` | 233 | review: merge |
| `Single` | `Single#Masc` | 128 | review: merge |
| `uhr` | `Uhr` | 1,493 | review: merge |
| `Hierzu` | `hierzu` | 7,411 | review: merge |
| `Tattoos` | `Tattoo` | 1,519 | review: merge |
| `Studiengänge` | `Studiengang` | 231 | review: merge |
| `Kreditinstitute` | `Kreditinstitut` | 1,057 | review: merge |
| `wii` | `Wii` | 262 | review: merge |
| `thema` | `Thema` | 1,323 | review: merge |
| `Scannen` | `scannen` | 836 | review: merge |
| `Gräber` | `Grab` | 1,050 | review: merge |
| `Workflows` | `Workflow` | 1,028 | review: merge |
| `pc` | `PC` | 1,239 | review: merge |
| `Buse` | `Busen` | 1,066 | review: merge |
| `Testen` | `testen` | 1,541 | review: merge |
| `Grüsse` | `Gruß` | 711 | review: merge |
| `Wunderbar` | `wunderbar` | 883 | review: merge |
| `Staun` | `staunen` | 1,240 | review: merge |
| `Automobile` | `Automobil` | 354 | review: merge |
| `Digitale` | `digital` | 205 | review: merge |
| `ex` | `Ex` | 1,011 | review: merge |
| `Labore` | `Labor` | 993 | review: merge |
| `Gass` | `Gasse` | 100 | review: merge |
| `Downloade` | `downloaden` | 288 | review: merge |
| `Pedale` | `Pedal` | 1,048 | review: merge |
| `Schals` | `Schal` | 1,514 | review: merge |
| `Neugierig` | `neugierig` | 1,092 | review: merge |
| `Kindertagesstätten` | `Kindertagesstätte` | 1,524 | review: merge |
| `Sonnenschirme` | `Sonnenschirm` | 356 | review: merge |
| `Grüße` | `Gruß` | 166 | review: merge |
| `Schwierigkeitsgrade` | `Schwierigkeitsgrad` | 574 | review: merge |
| `Jackpots` | `Jackpot` | 967 | review: merge |
| `herz` | `Herz` | 1,029 | review: merge |
| `Urlaube` | `Urlaub` | 843 | review: merge |
| `Achja` | `ach` | 1,000 | review: merge |
| `Nahezu` | `nahezu` | 341 | review: merge |
| `Wahlweise` | `wahlweise` | 434 | review: merge |
| `Rote` | `rot` | 917 | review: merge |
| `Tutorials` | `Tutorial` | 86 | review: merge |
| `Musikalisch` | `musikalisch` | 997 | review: merge |
| `Patche` | `Patch` | 261 | review: merge |
| `Webinare` | `Webinar` | 985 | review: merge |
| `Willen` | `Wille` | 356 | review: merge |
| `Materiale` | `Material` | 917 | review: merge |
| `Dates` | `Date` | 222 | review: merge |
| `wichtigste` | `wichtig` | 497 | review: merge |
| `rauen` | `rau` | 728 | review: merge |
| `ausser` | `außer` | 929 | review: merge |
| `ps` | `PS` | 878 | review: merge |
| `PDFs` | `PDF` | 578 | review: merge |
| `Auslaufen` | `auslaufen` | 649 | review: merge |
| `iPhon` | `iPhone` | 306 | review: merge |
| `icloud` | `iCloud` | 490 | review: merge |
| `kamera` | `Kamera` | 773 | review: merge |
| `Vintage` | `vintage` | 568 | review: merge |
| `Nr` | `Nummer` | 877 | review: merge |
| `Deutlich` | `deutlich` | 855 | review: merge |
| `Schleimhäute` | `Schleimhaut` | 897 | review: merge |
| `Erneuerbar` | `erneuerbar` | 1,947 | review: merge |
| `Ü` | `ü` | 781 | review: merge |
| `Unikate` | `Unikat` | 893 | review: merge |
| `Kreative` | `kreativ` | 764 | review: merge |
| `Shampoos` | `Shampoo` | 737 | review: merge |
| `So` | `so` | 2,162 | review: merge |
| `Politische` | `politisch` | 303 | review: merge |
| `Eigene` | `eigen` | 908 | review: merge |
| `Definitiv` | `definitiv` | 102 | review: merge |
| `Spitäler` | `Spital` | 91 | review: merge |
| `chance` | `Chance` | 685 | review: merge |
| `Städtereisen` | `Städtereise` | 661 | review: merge |
| `lumen` | `Lumen` | 1,100 | review: merge |
| `Rundreisen` | `Rundreise` | 668 | review: merge |
| `Nachhaltig` | `nachhaltig` | 1,068 | review: merge |
| `Faxe` | `Fax` | 603 | review: merge |
| `Wusstest` | `wissen` | 642 | review: merge |
| `Bewusst` | `bewusst` | 768 | review: merge |
| `Wunderschön` | `wunderschön` | 249 | review: merge |
| `eau` | `Eau` | 65 | review: merge |
| `Hmmm` | `hmmm` | 664 | review: merge |
| `Ihrerseits` | `ihrerseits` | 271 | review: merge |
| `Künftig` | `künftig` | 1,495 | review: merge |
| `dasMehr` | `mehr` | 613 | review: merge |
| `eckdaten` | `Eckdaten` | 166 | review: merge |
| `lego` | `LEGO` | 172 | review: merge |
| `Verstellbare` | `verstellbar` | 567 | review: merge |
| `Campe` | `campen` | 656 | review: merge |
| `Optimieren` | `optimieren` | 355 | review: merge |
| `Ähm` | `ähm` | 411 | review: merge |
| `selbermachen` | `Selbermachen` | 182 | review: merge |
| `Freien` | `Freie` | 4,924 | review: merge |
| `Arbeiten` | `arbeiten` | 657 | review: merge |
| `Headsets` | `Headset` | 142 | review: merge |
| `autofahren` | `Auto fahren` | 1,732 | review: merge |
| `details` | `Detail` | 675 | review: merge |
| `Historisch` | `historisch` | 579 | review: merge |
| `Objektive` | `Objektiv` | 583 | review: merge |
| `Schreie` | `Schrei` | 408 | review: merge |
| `ai` | `AI` | 227 | review: merge |
| `Fußballspielen` | `Fußballspiel` | 565 | review: merge |
| `Pulse` | `Puls` | 561 | review: merge |
| `Lang` | `lang` | 3,313 | review: merge |
| `Graphen` | `Graph` | 71 | review: merge |
| `Griechische` | `Griechisch` | 143 | review: merge |
| `Lippenstifte` | `Lippenstift` | 160 | review: merge |
| `penis` | `Penis` | 601 | review: merge |
| `Rotweine` | `Rotwein` | 768 | review: merge |
| `Vegane` | `vegan` | 557 | review: merge |
| `Whirlpools` | `Whirlpool` | 540 | review: merge |
| `Puzzles` | `Puzzle` | 229 | review: merge |
| `schmerz` | `Schmerz` | 809 | review: merge |
| `ggmbH` | `gGmbH` | 1,335 | review: merge |
| `Dampfen` | `dampfen` | 456 | review: merge |
| `KMUs` | `KMU` | 529 | review: merge |
| `Bundesamts` | `Bundesamt` | 623 | review: merge |
| `Hämorrhoiden` | `Hämorrhoide` | 856 | review: merge |
| `Zertifiziert` | `zertifiziert` | 572 | review: merge |
| `Wohnen` | `wohnen` | 513 | review: merge |
| `Hotspots` | `Hotspot` | 354 | review: merge |
| `Audits` | `Audit` | 205 | review: merge |
| `Hoodies` | `Hoodie` | 649 | review: merge |
| `Tanke` | `tanken` | 598 | review: merge |
| `Gewänder` | `Gewand` | 489 | review: merge |
| `Schlafsäcke` | `Schlafsack` | 136 | review: merge |
| `Grosser` | `groß` | 496 | review: merge |
| `Huhu` | `huhu` | 509 | review: merge |
| `Neuerscheinungen` | `Neuerscheinung` | 621 | review: merge |
| `Öffentlich` | `öffentlich` | 584 | review: merge |
| `Halb` | `halb` | 439 | review: merge |
| `Räucher` | `räuchern` | 437 | review: merge |
| `Balladen` | `Ballade` | 425 | review: merge |
| `kurs` | `Kurs` | 522 | review: merge |
| `oz` | `Oz` | 478 | review: merge |
| `Balle` | `Ballen` | 448 | review: merge |
| `Derivate` | `Derivat` | 94 | review: merge |
| `Interessieren` | `interessieren` | 82 | review: merge |
| `Seltsam` | `seltsam` | 66 | review: merge |
| `Paneele` | `Paneel` | 123 | review: merge |
| `Kuscheln` | `kuscheln` | 512 | review: merge |
| `Solide` | `solide` | 640 | review: merge |
| `Königreiche` | `Königreich` | 457 | review: merge |
| `Unfassbar` | `unfassbar` | 108 | review: merge |
| `Gesuche` | `Gesuch` | 576 | review: merge |
| `Heile` | `heilen` | 658 | review: merge |
| `Aufklebern` | `Aufkleber` | 460 | review: merge |
| `Preisnachlässe` | `Preisnachlass` | 408 | review: merge |
| `Sonnenuntergänge` | `Sonnenuntergang` | 312 | review: merge |
| `Gewiss` | `gewiss` | 484 | review: merge |
| `Sinnvoll` | `sinnvoll` | 997 | review: merge |
| `Qualitativ` | `qualitativ` | 453 | review: merge |
| `Moduls` | `Modul` | 109 | review: merge |
| `Weißweine` | `Weißwein` | 542 | review: merge |
| `Messestände` | `Messestand` | 245 | review: merge |
| `Wehre` | `Wehr` | 447 | review: merge |
| `gb` | `GB` | 431 | review: merge |
| `Konstrukteure` | `Konstrukteur` | 330 | review: merge |
| `Dashboards` | `Dashboard` | 225 | review: merge |
| `Bedarfe` | `Bedarf` | 808 | review: merge |
| `Altenheime` | `Altenheim` | 306 | review: merge |
| `Spielotheke` | `Spielothek` | 649 | review: merge |
| `Smileys` | `Smiley` | 302 | review: merge |
| `Stadträte` | `Stadtrat` | 172 | review: merge |
| `Innovativ` | `innovativ` | 300 | review: merge |
| `Urlaubsreisen` | `Urlaubsreise` | 437 | review: merge |
| `Wollen` | `wollen` | 675 | review: merge |
| `Teilnahmeberechtigt` | `teilnahmeberechtigt` | 420 | review: merge |
| `q` | `Q` | 419 | review: merge |
| `Leckerlis` | `Leckerli` | 312 | review: merge |
| `zunge` | `Zunge` | 537 | review: merge |
| `Hochwertig` | `hochwertig` | 358 | review: merge |
| `Reisemobile` | `Reisemobil` | 158 | review: merge |
| `Hande` | `Hand` | 68 | review: merge |
| `Revolutionäre` | `Revolutionär` | 410 | review: merge |
| `Geldgebern` | `Geldgeber` | 412 | review: merge |
| `Synonyme` | `Synonym` | 1,200 | review: merge |
| `Dritten` | `dritte` | 1,847 | review: merge |
| `Faire` | `fair` | 400 | review: merge |
| `Gehölze` | `Gehölz` | 780 | review: merge |
| `Diebstähle` | `Diebstahl` | 134 | review: merge |
| `Fahren` | `fahren` | 421 | review: merge |
| `Spielen` | `spielen` | 312 | review: merge |
| `Wegen` | `wegen` | 67 | review: merge |
| `Heut` | `heute` | 111 | review: merge |
| `Pellets` | `Pellet` | 137 | review: merge |
| `Wünsch` | `wünschen` | 561 | review: merge |
| `Reisen` | `reisen` | 334 | review: merge |
| `Jahresabschlüsse` | `Jahresabschluss` | 402 | review: merge |
| `Hübsch` | `hübsch` | 453 | review: merge |
| `erspart` | `Ersparte` | 337 | review: merge |
| `Langlaufen` | `langlaufen` | 334 | review: merge |
| `Playliste` | `Playlist` | 60 | review: merge |
| `Beete` | `Beet` | 385 | review: merge |
| `Tannen` | `Tanne` | 268 | review: merge |
| `kw` | `kW` | 381 | review: merge |
| `Jedesmal` | `jedes Mal` | 260 | review: merge |
| `demo` | `Demo` | 377 | review: merge |
| `Bellen` | `bellen` | 210 | review: merge |
| `Farbtöne` | `Farbton` | 272 | review: merge |
| `Schwärme` | `Schwarm` | 154 | review: merge |
| `cent` | `Cent` | 336 | review: merge |
| `Geschosse` | `Geschoss` | 542 | review: merge |
| `Wirtschafts` | `Wirtschaft` | 378 | review: merge |
| `Gesunde` | `gesund` | 328 | review: merge |
| `Talkshows` | `Talkshow` | 262 | review: merge |
| `Trau` | `trauen` | 364 | review: merge |
| `xy` | `XY` | 369 | review: merge |
| `Ergebniss` | `Ergebnis` | 385 | review: merge |
| `Finanziell` | `finanziell` | 105 | review: merge |
| `mb` | `MB` | 361 | review: merge |
| `Lecke` | `lecken#lick` | 273 | review: merge |
| `Demnächst` | `demnächst` | 105 | review: merge |
| `auerdem` | `außerdem` | 334 | review: merge |
| `Ödeme` | `Ödem` | 362 | review: merge |
| `Brokern` | `Broker` | 365 | review: merge |
| `Mamis` | `Mami` | 359 | review: merge |
| `Diagramme` | `Diagramm` | 367 | review: merge |
| `amen` | `Amen` | 1,389 | review: merge |
| `hopfen` | `Hopfen` | 198 | review: merge |
| `Zaubern` | `zaubern` | 342 | review: merge |
| `Lattenroste` | `Lattenrost` | 345 | review: merge |
| `Antifas` | `Antifa` | 352 | review: merge |
| `Importeure` | `Importeur` | 229 | review: merge |
| `Regionale` | `regional` | 222 | review: merge |
| `Bauen` | `bauen` | 352 | review: merge |
| `Pseudonyme` | `Pseudonym` | 265 | review: merge |
| `Ökologisch` | `ökologisch` | 352 | review: merge |
| `Mixen` | `mixen` | 410 | review: merge |
| `Eigelbe` | `Eigelb` | 344 | review: merge |
| `Auslandsaufenthalte` | `Auslandsaufenthalt` | 423 | review: merge |
| `hefe` | `Hefe` | 148 | review: merge |
| `pr` | `PR` | 347 | review: merge |
| `Elektronische` | `elektronisch` | 204 | review: merge |
| `Herzlichst` | `herzlich` | 123 | review: merge |
| `Tragegriffe` | `Tragegriff` | 64 | review: merge |
| `Vllt` | `vielleicht` | 184 | review: merge |
| `Kupplunge` | `Kupplung` | 341 | review: merge |
| `Stickern` | `Sticker` | 339 | review: merge |
| `Süsse` | `süß` | 563 | review: merge |
| `Sorgfältig` | `sorgfältig` | 60 | review: merge |
| `Wraps` | `Wrap` | 315 | review: merge |
| `Dokus` | `Doku` | 333 | review: merge |
| `Erfolgreich` | `erfolgreich` | 517 | review: merge |
| `Blutgefäßen` | `Blutgefäß` | 69 | review: merge |
| `Dekore` | `Dekor` | 317 | review: merge |
| `Schwarz-Weiß` | `schwarz-weiß` | 594 | review: merge |
| `kids` | `Kid` | 377 | review: merge |
| `gestres` | `gestresst` | 328 | review: merge |
| `Anfertig` | `anfertigen` | 232 | review: merge |
| `Sneakers` | `Sneaker` | 153 | review: merge |
| `Goji` | `Gojibeere` | 332 | review: merge |
| `füreinan` | `füreinander` | 726 | review: merge |
| `BLOG` | `Blog` | 322 | review: merge |
| `institutionalisiere` | `institutionalisieren` | 164 | review: merge |
| `Silhouett` | `Silhouette` | 334 | review: merge |
| `FOTO` | `Foto` | 324 | review: merge |
| `Wassereinlagerunge` | `Wassereinlagerung` | 326 | review: merge |
| `Rollenspiele` | `Rollenspiel` | 235 | review: merge |
| `Sodann` | `sodann` | 488 | review: merge |
| `WERBUNG` | `Werbung` | 321 | review: merge |
| `Audiodat` | `Audiodaten` | 312 | review: merge |
| `Aufzeichn` | `aufzeichnen` | 143 | review: merge |
| `Bachelor-Studium` | `Bachelorstudium` | 320 | review: merge |
| `GESUNDHEIT` | `Gesundheit` | 320 | review: merge |
| `MitarbeiterInn` | `Mitarbeiter` | 87 | review: merge |
| `Scene` | `Szene` | 467 | review: merge |
| `Agier` | `agieren` | 133 | review: merge |
| `Malerarbeite` | `Malerarbeit` | 83 | review: merge |
| `NATUR` | `Natur` | 319 | review: merge |
| `Nicht-Mitglied` | `Nichtmitglied` | 334 | review: merge |
| `Play-off` | `Playoff` | 255 | review: merge |
| `ROCK` | `Rock` | 319 | review: merge |
| `filmtabletten` | `Filmtablette` | 314 | review: merge |
| `klaren` | `klar` | 319 | review: merge |
| `ÜBERBLICK` | `Überblick` | 319 | review: merge |
| `Augencrem` | `Augencreme` | 75 | review: merge |
| `CASINO` | `Casino` | 318 | review: merge |
| `Usa` | `USA` | 334 | review: merge |
| `up-to-dat` | `up-to-date` | 337 | review: merge |
| `Fantastisch` | `fantastisch` | 317 | review: merge |
| `HIT` | `Hit` | 320 | review: merge |
| `KUNDEN` | `Kunde#Masc` | 317 | review: merge |
| `sprüch` | `Spruch` | 321 | review: merge |
| `BLICK` | `Blick` | 316 | review: merge |
| `Kunterbunt` | `kunterbunt` | 317 | review: merge |
| `amtsblatt` | `Amtsblatt` | 72 | review: merge |
| `FINDEN` | `finden` | 315 | review: merge |
| `Bauspare` | `Bausparen` | 215 | review: merge |
| `Gewinnerinn` | `Gewinner` | 312 | review: merge |
| `Hängeleucht` | `Hängeleuchte` | 369 | review: merge |
| `Nebenan` | `nebenan` | 314 | review: merge |
| `schwin` | `schwinden` | 90 | review: merge |
| `ESSEN` | `Essen` | 313 | review: merge |
| `Sandstränd` | `Sandstrand` | 160 | review: merge |
| `Zahncrem` | `Zahncreme` | 321 | review: merge |
| `excellent` | `exzellent` | 300 | review: merge |
| `meinerein` | `meinereiner` | 665 | review: merge |
| `VORTEILE` | `Vorteil` | 312 | review: merge |
| `Angepasst` | `angepasst` | 161 | review: merge |
| `Burn-out` | `Burnout` | 318 | review: merge |
| `E-Bik` | `E-Bike` | 97 | review: merge |
| `Textstell` | `Textstelle` | 303 | review: merge |
| `lack` | `Lack` | 289 | review: merge |
| `ENERGIE` | `Energie` | 310 | review: merge |
| `V-Leute` | `V-Mann` | 334 | review: merge |
| `anfäng` | `Anfänger` | 316 | review: merge |
| `held` | `Held` | 226 | review: merge |
| `Abdicht` | `abdichten` | 85 | review: merge |
| `DOCH` | `doch` | 308 | review: merge |
| `Druckerpatron` | `Druckerpatrone` | 469 | review: merge |
| `GPS-Dat` | `GPS-Daten` | 309 | review: merge |
| `Info-Veranstaltung` | `Infoveranstaltung` | 312 | review: merge |
| `KFZ-Versicherung` | `Kfz-Versicherung` | 309 | review: merge |
| `SONNTAG` | `Sonntag` | 309 | review: merge |
| `marktführen` | `marktführend` | 126 | review: merge |
| `DOM` | `Dom` | 312 | review: merge |
| `EXPO` | `Expo` | 308 | review: merge |
| `Getaggt` | `taggen` | 337 | review: merge |
| `SOFTWARE` | `Software` | 308 | review: merge |
| `STOP` | `Stopp` | 308 | review: merge |
| `fachübergreifen` | `fachübergreifend` | 113 | review: merge |
| `Aktienfond` | `Aktienfonds` | 240 | review: merge |
| `Denkspiele` | `Denkspiel` | 93 | review: merge |
| `Kündigungsschreibe` | `Kündigungsschreiben` | 385 | review: merge |
| `Chilischot` | `Chilischote` | 289 | review: merge |
| `Edelweiss` | `Edelweiß` | 329 | review: merge |
| `Erfreulicherweis` | `erfreulicherweise` | 358 | review: merge |
| `Open-Air` | `Open Air` | 305 | review: merge |
| `Gebietskörperschafte` | `Gebietskörperschaft` | 286 | review: merge |
| `Schwarzweiß` | `schwarz-weiß` | 303 | review: merge |
| `angetraut` | `Angetraute` | 304 | review: merge |
| `Kurzerhand` | `kurzerhand` | 302 | review: merge |
| `Service-Angebot` | `Serviceangebot` | 301 | review: merge |
| `Shuttle-Service` | `Shuttleservice` | 303 | review: merge |
| `Unwägbarkeite` | `Unwägbarkeit` | 256 | review: merge |
| `ZOOM` | `Zoom` | 303 | review: merge |
| `teenag` | `Teenager` | 181 | review: merge |
| `ALT` | `alt` | 302 | review: merge |
| `PO` | `Po` | 311 | review: merge |
| `scroll` | `scrollen` | 286 | review: merge |
| `BEIM` | `beim` | 301 | review: merge |
| `Ersteres` | `erstere` | 326 | review: merge |
| `Halbe` | `halb` | 480 | review: merge |
| `TVs` | `TV` | 126 | review: merge |
| `Zusammenstell` | `zusammenstellen` | 164 | review: merge |
| `Badeseen` | `Badesee` | 385 | review: merge |
| `Landeszentral` | `Landeszentrale` | 201 | review: merge |
| `Brilliant` | `Brillant` | 293 | review: merge |
| `FAZIT` | `Fazit` | 299 | review: merge |
| `Innengewind` | `Innengewinde` | 299 | review: merge |
| `KUNST` | `Kunst` | 299 | review: merge |
| `KURIER` | `Kurier` | 299 | review: merge |
| `Vans` | `Van` | 106 | review: merge |
| `schwänz` | `Schwanz` | 157 | review: merge |
| `Bürgerinitiativen` | `Bürgerinitiative` | 199 | review: merge |
| `ERFOLG` | `Erfolg` | 298 | review: merge |
| `FREIE` | `frei` | 298 | review: merge |
| `GEMEINSAM` | `gemeinsam` | 298 | review: merge |
| `Meßgerät` | `Messgerät` | 298 | review: merge |
| `innenliegen` | `innenliegend` | 299 | review: merge |
| `Betriebsstätt` | `Betriebsstätte` | 311 | review: merge |
| `Gateways` | `Gateway` | 195 | review: merge |
| `Login-Dat` | `Login-Daten` | 417 | review: merge |
| `Tapes` | `Tape` | 234 | review: merge |
| `Zimmer-Wohnung` | `Wohnung` | 296 | review: merge |
| `Hiernach` | `hiernach` | 293 | review: merge |
| `Komischerweis` | `komischerweise` | 279 | review: merge |
| `erfas` | `erfassen` | 239 | review: merge |
| `Hochzeitsreportag` | `Hochzeitsreportage` | 103 | review: merge |
| `INS` | `in` | 295 | review: merge |
| `Livewett` | `Livewette` | 235 | review: merge |
| `Gentleme` | `Gentleman` | 160 | review: merge |
| `SEHEN` | `sehen` | 294 | review: merge |
| `UNI` | `Uni` | 294 | review: merge |
| `darnach` | `danach` | 324 | review: merge |
| `Hilfslinien` | `Hilfslinie` | 421 | review: merge |
| `Internet-Portal` | `Internetportal` | 330 | review: merge |
| `MITMACHEN` | `mitmachen` | 293 | review: merge |
| `MÖGLICH` | `möglich` | 293 | review: merge |
| `WANN` | `wann` | 293 | review: merge |
| `BERATUNG` | `Beratung` | 292 | review: merge |
| `KLEINE` | `klein` | 292 | review: merge |
| `VERSAND` | `Versand` | 292 | review: merge |
| `Wetterdat` | `Wetterdaten` | 508 | review: merge |
| `Antioxidan` | `Antioxidans` | 322 | review: merge |
| `Gastriti` | `Gastritis` | 189 | review: merge |
| `Verbindungsdat` | `Verbindungsdaten` | 291 | review: merge |
| `vorsitzend` | `Vorsitzende` | 276 | review: merge |
| `Aufspür` | `aufspüren` | 105 | review: merge |
| `Erdbeer` | `Erdbeere` | 281 | review: merge |
| `Motivationsschreibe` | `Motivationsschreiben` | 482 | review: merge |
| `Südost` | `Südosten` | 268 | review: merge |
| `Villas` | `Villa` | 184 | review: merge |
| `Bambini` | `Bambino` | 288 | review: merge |
| `FRAU` | `Frau` | 289 | review: merge |
| `Mecklenburg-Vorpommerns` | `Mecklenburg-Vorpommern` | 97 | review: merge |
| `Protokolldat` | `Protokolldaten` | 260 | review: merge |
| `ANWENDER` | `Anwender` | 288 | review: merge |
| `CLOUD` | `Cloud` | 288 | review: merge |
| `Kantat` | `Kantate` | 125 | review: merge |
| `Pauschal` | `pauschal` | 289 | review: merge |
| `Plastike` | `Plastik` | 282 | review: merge |
| `FAST` | `fast` | 287 | review: merge |
| `POP` | `Pop` | 304 | review: merge |
| `WEISS` | `weiß` | 287 | review: merge |
| `eLearning` | `E-Learning` | 278 | review: merge |
| `Auflös` | `auflösen` | 169 | review: merge |
| `Buttercrem` | `Buttercreme` | 317 | review: merge |
| `zielführen` | `zielführend` | 390 | review: merge |
| `BAR` | `Bar#Fem` | 286 | review: merge |
| `ECHO` | `Echo` | 285 | review: merge |
| `Existenzgründunge` | `Existenzgründung` | 209 | review: merge |
| `Express-Versand` | `Expressversand` | 285 | review: merge |
| `JOB` | `Job` | 285 | review: merge |
| `Ohrenschmerz` | `Ohrenschmerzen` | 286 | review: merge |
| `Satte` | `satt` | 293 | review: merge |
| `TIPPS` | `Tipp` | 285 | review: merge |
| `Team-Mitglied` | `Teammitglied` | 289 | review: merge |
| `Durchblatt` | `durchblättern` | 283 | review: merge |
| `Fahrzeugdat` | `Fahrzeugdaten` | 287 | review: merge |
| `AKTUELL` | `aktuell` | 283 | review: merge |
| `Freitagmorg` | `Freitagmorgen` | 161 | review: merge |
| `Kernbuch` | `Kernbuche` | 288 | review: merge |
| `Samples` | `Sample` | 206 | review: merge |
| `Sicherheitsfrag` | `Sicherheitsfrage` | 283 | review: merge |
| `Web-Server` | `Webserver` | 381 | review: merge |
| `these` | `These` | 405 | review: merge |
| `AHA` | `aha` | 283 | review: merge |
| `ANGEBOT` | `Angebot` | 282 | review: merge |
| `Antihistaminika` | `Antihistaminikum` | 282 | review: merge |
| `Blu-rays` | `Blu-ray` | 295 | review: merge |
| `Eu` | `EU` | 281 | review: merge |
| `FREIHEIT` | `Freiheit` | 282 | review: merge |
| `NAME` | `Name` | 282 | review: merge |
| `ABO` | `Abo` | 301 | review: merge |
| `Blumentöpf` | `Blumentopf` | 225 | review: merge |
| `Östrog` | `Östrogen` | 389 | review: merge |
| `Ausbildungsstätt` | `Ausbildungsstätte` | 173 | review: merge |
| `ENDE` | `Ende` | 280 | review: merge |
| `Firmendat` | `Firmendaten` | 336 | review: merge |
| `Website-Besucher` | `Websitebesucher` | 281 | review: merge |
| `GENAU` | `genau` | 172 | review: merge |
| `Girland` | `Girlande` | 270 | review: merge |
| `Idealerweis` | `idealerweise` | 587 | review: merge |
| `Karrierechancen` | `Karrierechance` | 211 | review: merge |
| `Taktrat` | `Taktrate` | 246 | review: merge |
| `Webservices` | `Webservice` | 275 | review: merge |
| `verdünn` | `verdünnen` | 266 | review: merge |
| `BUCHEN` | `buchen` | 277 | review: merge |
| `CITY` | `City` | 275 | review: merge |
| `Grün-weiß` | `grün-weiß` | 258 | review: merge |
| `HANNOVER` | `Hannover` | 278 | review: merge |
| `Hitzewallunge` | `Hitzewallung` | 415 | review: merge |
| `POST` | `Post` | 278 | review: merge |
| `Stehleucht` | `Stehleuchte` | 426 | review: merge |
| `Diplome` | `Diplom` | 150 | review: merge |
| `Optimier` | `optimieren` | 566 | review: merge |
| `Ponyreit` | `Ponyreiten` | 273 | review: merge |
| `ROT` | `rot` | 281 | review: merge |
| `Abtaste` | `abtasten` | 282 | review: merge |
| `Aufnehm` | `aufnehmen` | 214 | review: merge |
| `EINFÜHRUNG` | `Einführung` | 276 | review: merge |
| `Kehren` | `kehren` | 141 | review: merge |
| `PRAXIS` | `Praxis` | 276 | review: merge |
| `STERN` | `Stern` | 276 | review: merge |
| `Styliste` | `Stylist` | 276 | review: merge |
| `Zuallererst` | `zuallererst` | 399 | review: merge |
| `DUO` | `Duo` | 275 | review: merge |
| `FRAUEN` | `Frau` | 275 | review: merge |
| `Kräftemesse` | `Kräftemessen` | 278 | review: merge |
| `LICHT` | `Licht` | 275 | review: merge |
| `pill` | `Pille` | 365 | review: merge |
| `geleakt` | `leaken` | 314 | review: merge |
| `handumdreh` | `Handumdrehen` | 145 | review: merge |
| `himmel` | `Himmel` | 318 | review: merge |
| `personen` | `Person` | 360 | review: merge |
| `Bd` | `Band` | 147 | review: merge |
| `Rechtsakte` | `Rechtsakt` | 299 | review: merge |
| `ausschliessen` | `ausschließen` | 299 | review: merge |
| `effekt` | `Effekt` | 321 | review: merge |
| `frühstück` | `Frühstück` | 303 | review: merge |
| `girocard` | `Girocard` | 299 | review: merge |
| `persoenlich` | `persönlich` | 301 | review: merge |
| `vintag` | `vintage` | 296 | review: merge |
| `weitern` | `weiter` | 295 | review: merge |
| `Definiere` | `definieren` | 294 | review: merge |
| `Dien` | `dienen` | 86 | review: merge |
| `Gleichgesinnt` | `Gleichgesinnte` | 515 | review: merge |
| `Modellier` | `modellieren` | 243 | review: merge |
| `Niedrig` | `niedrig` | 280 | review: merge |
| `Ran` | `heran` | 236 | review: merge |
| `Rechtsbehelfe` | `Rechtsbehelf` | 188 | review: merge |
| `Shak` | `Shake` | 159 | review: merge |
| `miete` | `mieten` | 295 | review: merge |
| `peu` | `peu à peu` | 287 | review: merge |
| `saft` | `Saft` | 297 | review: merge |
| `Attraktiv` | `attraktiv` | 114 | review: merge |
| `Fliegende` | `fliegen` | 305 | review: merge |
| `Handgefertigt` | `handgefertigt` | 285 | review: merge |
| `Weihnachtsgrüße` | `Weihnachtsgruß` | 248 | review: merge |
| `garkein` | `kein` | 281 | review: merge |
| `geeignetsten` | `geeignet` | 81 | review: merge |
| `Durchhalte` | `durchhalten` | 276 | review: merge |
| `Knochenbrüche` | `Knochenbruch` | 276 | review: merge |
| `Osteopathen` | `Osteopath` | 301 | review: merge |
| `Sehen` | `sehen` | 296 | review: merge |
| `Thaler` | `Taler` | 295 | review: merge |
| `Wässer` | `Wasser` | 300 | review: merge |
| `abstand` | `Abstand` | 255 | review: merge |
| `chef` | `Chef` | 343 | review: merge |
| `deckel` | `Deckel` | 299 | review: merge |
| `diesesmal` | `diesmal` | 79 | review: merge |
| `konzept` | `Konzept` | 241 | review: merge |
| `vergoren` | `vergären` | 322 | review: merge |
| `Eidg` | `eidgenössisch` | 295 | review: merge |
| `Staubsauge` | `staubsaugen` | 297 | review: merge |
| `Wetterfest` | `wetterfest` | 274 | review: merge |
| `auszahlung` | `Auszahlung` | 276 | review: merge |
| `bekannten` | `bekannt` | 140 | review: merge |
| `duell` | `Duell` | 115 | review: merge |
| `hoffnung` | `Hoffnung` | 300 | review: merge |
| `MARKETING` | `Marketing` | 294 | review: merge |
| `Netzbetreibern` | `Netzbetreiber` | 275 | review: merge |
| `Scirocco` | `Schirokko` | 301 | review: merge |
| `Vergleichbar` | `vergleichbar` | 327 | review: merge |
| `Wm` | `WM` | 348 | review: merge |
| `delux` | `deluxe` | 77 | review: merge |
| `generation` | `Generation` | 293 | review: merge |
| `Darstellende` | `darstellen` | 241 | review: merge |
| `Freiheitliche` | `freiheitlich` | 83 | review: merge |
| `Leit` | `leiten` | 125 | review: merge |
| `Qualitt` | `Qualität` | 292 | review: merge |
| `Reiß` | `reißen` | 188 | review: merge |
| `Schultergurte` | `Schultergurt` | 344 | review: merge |
| `beeinflussten` | `beeinflussen` | 307 | review: merge |
| `benutz` | `benutzen` | 374 | review: merge |
| `händl` | `Händler` | 291 | review: merge |
| `inspiration` | `Inspiration` | 230 | review: merge |
| `Bespiel` | `Beispiel` | 221 | review: merge |
| `Buß` | `Buße` | 92 | review: merge |
| `Kürz` | `kürzen` | 266 | review: merge |
| `Reagier` | `reagieren` | 114 | review: merge |
| `Relevant` | `relevant` | 290 | review: merge |
| `coloriert` | `kolorieren` | 325 | review: merge |
| `element` | `Element` | 301 | review: merge |
| `grenzend` | `grenzen` | 226 | review: merge |
| `herauszufordern` | `herausfordern` | 252 | review: merge |
| `männern` | `Mann` | 292 | review: merge |
| `märchenhafte` | `märchenhaft` | 454 | review: merge |
| `zähne` | `Zahn` | 307 | review: merge |
| `Öbung` | `Übung` | 118 | review: merge |
| `Einpark` | `einparken` | 168 | review: merge |
| `Elektrisch` | `elektrisch` | 365 | review: merge |
| `Happ` | `Happen` | 155 | review: merge |
| `Leckerlie` | `Leckerli` | 141 | review: merge |
| `Montier` | `montieren` | 313 | review: merge |
| `Stellvertretend` | `stellvertretend` | 337 | review: merge |
| `Tränensäcke` | `Tränensack` | 296 | review: merge |
| `UnternehmenMehr` | `Unternehmen` | 300 | review: merge |
| `Vieleicht` | `vielleicht` | 277 | review: merge |
| `schrank` | `Schrank` | 287 | review: merge |
| `shirt` | `Shirt` | 290 | review: merge |
| `versierter` | `versiert` | 255 | review: merge |
| `Hhe` | `Höhe` | 296 | review: merge |
| `Klettersteige` | `Klettersteig` | 286 | review: merge |
| `Liefer` | `liefern` | 183 | review: merge |
| `Mehrfach` | `mehrfach` | 480 | review: merge |
| `aufgezeigt` | `aufzeigen` | 289 | review: merge |
| `Blinke` | `blinken` | 150 | review: merge |
| `Strandkörbe` | `Strandkorb` | 292 | review: merge |
| `Württembergische` | `württembergisch` | 250 | review: merge |
| `abzuschliessen` | `abschließen` | 288 | review: merge |
| `batterie` | `Batterie` | 303 | review: merge |
| `daumen` | `Daumen` | 277 | review: merge |
| `grafik` | `Grafik` | 271 | review: merge |
| `stuhl` | `Stuhl` | 290 | review: merge |
| `vollzogen` | `vollziehen` | 289 | review: merge |
| `Heiligtümer` | `Heiligtum` | 286 | review: merge |
| `Pseudonyms` | `Pseudonym` | 288 | review: merge |
| `geklaut` | `klauen` | 170 | review: merge |
| `gerät` | `Gerät` | 206 | review: merge |
| `geschäftsbereich` | `Geschäftsbereich` | 78 | review: merge |
| `materialien` | `Material` | 73 | review: merge |
| `mitlerweil` | `mittlerweile` | 269 | review: merge |
| `steig` | `steigen` | 66 | review: merge |
| `wartend` | `warten` | 125 | review: merge |
| `Flaniere` | `flanieren` | 287 | review: merge |
| `Klatschen` | `klatschen` | 285 | review: merge |
| `Lockerungen` | `Lockerung` | 949 | review: merge |
| `Mißverständnis` | `Missverständnis` | 287 | review: merge |
| `ausbreitend` | `ausbreiten` | 180 | review: merge |
| `diät` | `Diät` | 290 | review: merge |
| `fabriziert` | `fabrizieren` | 233 | review: merge |
| `parkplatz` | `Parkplatz` | 287 | review: merge |
| `rausgeholt` | `rausholen` | 248 | review: merge |
| `überweisung` | `Überweisung` | 279 | review: merge |
| `MO` | `Montag` | 287 | review: merge |
| `ausstellung` | `Ausstellung` | 288 | review: merge |
| `blaß` | `blass` | 438 | review: merge |
| `börsennotierte` | `börsennotiert` | 100 | review: merge |
| `lebensmittel` | `Lebensmittel` | 285 | review: merge |
| `wüsstest` | `wissen` | 286 | review: merge |
| `Einnehmen` | `einnehmen` | 360 | review: merge |
| `Lsung` | `Lösung` | 270 | review: merge |
| `Vieren` | `Vier` | 120 | review: merge |
| `Wohlgemerkt` | `wohlgemerkt` | 285 | review: merge |
| `bluetooth` | `Bluetooth` | 286 | review: merge |
| `button` | `Button` | 286 | review: merge |
| `charakter` | `Charakter` | 114 | review: merge |
| `erklär` | `erklären` | 313 | review: merge |
| `genehmigt` | `genehmigen` | 285 | review: merge |
| `neugestaltet` | `neugestalten` | 182 | review: merge |
| `verffentlicht` | `veröffentlichen` | 294 | review: merge |
| `Inhaltlich` | `inhaltlich` | 114 | review: merge |
| `Kopier` | `kopieren` | 160 | review: merge |
| `Krapf` | `Krapfen` | 250 | review: merge |
| `ausgezahlt` | `auszahlen` | 284 | review: merge |
| `behandelnd` | `behandeln` | 1,222 | review: merge |
| `bier` | `Bier` | 363 | review: merge |
| `delegiert` | `Delegierte` | 284 | review: merge |
| `einnahmen` | `Einnahme` | 290 | review: merge |
| `jacke` | `Jacke` | 177 | review: merge |
| `verschliessen` | `verschließen` | 274 | review: merge |
| `vertretend` | `vertreten` | 474 | review: merge |
| `Bunte` | `bunt` | 172 | review: merge |
| `rad` | `Rad` | 283 | review: merge |
| `vorgebracht` | `vorbringen` | 283 | review: merge |
| `werkzeug` | `Werkzeug` | 285 | review: merge |
| `Garniere` | `garnieren` | 272 | review: merge |
| `Jahrzehntelang` | `jahrzehntelang` | 276 | review: merge |
| `Unterstützende` | `unterstützen` | 128 | review: merge |
| `abgeschottet` | `abschotten` | 326 | review: merge |
| `anforderungen` | `Anforderung` | 247 | review: merge |
| `blos` | `bloß` | 271 | review: merge |
| `ensteht` | `entstehen` | 283 | review: merge |
| `farb` | `Farbe` | 1,187 | review: merge |
| `gespart` | `sparen` | 325 | review: merge |
| `quest` | `Quest` | 281 | review: merge |
| `Klöße` | `Kloß` | 255 | review: merge |
| `Personenbezogen` | `personenbezogen` | 286 | review: merge |
| `Spät` | `spät` | 284 | review: merge |
| `allerbeste` | `allerbest` | 403 | review: merge |
| `anzusteuern` | `ansteuern` | 163 | review: merge |
| `austria` | `Österreich` | 281 | review: merge |
| `norden` | `Norden` | 275 | review: merge |
| `schlaffen` | `schlaff` | 336 | review: merge |
| `verschrieben` | `verschreiben` | 259 | review: merge |
| `Bastel` | `basteln` | 1,611 | review: merge |
| `Hamburgische` | `hamburgisch` | 258 | review: merge |
| `Lipide` | `Lipid` | 163 | review: merge |
| `Smilies` | `Smiley` | 257 | review: merge |
| `ain` | `ein` | 295 | review: merge |
| `gestapelt` | `stapeln` | 166 | review: merge |
| `zurückgelegt` | `zurücklegen` | 155 | review: merge |
| `Adaptive` | `adaptiv` | 241 | review: merge |
| `Einspiel` | `einspielen` | 284 | review: merge |
| `Kenn` | `kennen` | 68 | review: merge |
| `aufgehend` | `aufgehen` | 126 | review: merge |
| `partnerbörse` | `Partnerbörse` | 74 | review: merge |
| `wrden` | `werden` | 289 | review: merge |
| `Durchstöbern` | `durchstöbern` | 277 | review: merge |
| `Erster` | `erste` | 61 | review: merge |
| `THEMA` | `Thema` | 277 | review: merge |
| `Volum` | `Volumen` | 81 | review: merge |
| `WLANs` | `WLAN` | 309 | review: merge |
| `brok` | `Broker` | 353 | review: merge |
| `haftend` | `haften` | 285 | review: merge |
| `ibis` | `Ibis` | 280 | review: merge |
| `motorrad` | `Motorrad` | 278 | review: merge |
| `ndern` | `ändern` | 267 | review: merge |
| `Beladen` | `beladen` | 264 | review: merge |
| `Hompage` | `Homepage` | 275 | review: merge |
| `Pesos` | `Peso` | 276 | review: merge |
| `Wenige` | `wenig` | 274 | review: merge |
| `dagewesenen` | `dagewesen` | 72 | review: merge |
| `durchgesickert` | `durchsickern` | 260 | review: merge |
| `fernseh` | `fernsehen` | 256 | review: merge |
| `hosen` | `Hose` | 276 | review: merge |
| `Ausblende` | `ausblenden` | 106 | review: merge |
| `Erfasst` | `erfassen` | 126 | review: merge |
| `Gurus` | `Guru` | 275 | review: merge |
| `Nachladen` | `nachladen` | 272 | review: merge |
| `abgedunkelt` | `abdunkeln` | 275 | review: merge |
| `gekreuzt` | `kreuzen` | 275 | review: merge |
| `tools` | `Tool` | 206 | review: merge |
| `unterschätzt` | `unterschätzen` | 270 | review: merge |
| `verzögert` | `verzögern` | 275 | review: merge |
| `vorangekommen` | `vorankommen` | 275 | review: merge |
| `Abhör` | `abhören` | 171 | review: merge |
| `Aufhöre` | `aufhören` | 311 | review: merge |
| `Erhöhe` | `erhöhen` | 217 | review: merge |
| `SERVICES` | `Service` | 274 | review: merge |
| `Selbstbewusst` | `selbstbewusst` | 199 | review: merge |
| `Softdrinks` | `Softdrink` | 341 | review: merge |
| `VERARBEITUNG` | `Verarbeitung` | 274 | review: merge |
| `Chilli` | `Chili` | 271 | review: merge |
| `TECHNISCHE` | `technisch` | 273 | review: merge |
| `Formulardat` | `Formulardaten` | 272 | review: merge |
| `Fotomontag` | `Fotomontage` | 270 | review: merge |
| `WEBSITE` | `Website` | 272 | review: merge |
| `Zealand` | `Neuseeland` | 271 | review: merge |
| `Zuschauerinn` | `Zuschauer` | 272 | review: merge |
| `Achillessehn` | `Achillessehne` | 98 | review: merge |
| `Apart` | `apart` | 254 | review: merge |
| `Aufzeig` | `aufzeigen` | 278 | review: merge |
| `Clevere` | `clever` | 263 | review: merge |
| `Ferienhaeuser` | `Ferienhaus` | 271 | review: merge |
| `LOS` | `los` | 273 | review: merge |
| `OpenSource` | `Open-Source` | 270 | review: merge |
| `RADIO` | `Radio` | 271 | review: merge |
| `Toscana` | `Toskana` | 271 | review: merge |
| `grenzüberschreiten` | `grenzüberschreitend` | 143 | review: merge |
| `AGENDA` | `Agenda` | 269 | review: merge |
| `Fernab` | `fernab` | 270 | review: merge |
| `Kartonag` | `Kartonage` | 126 | review: merge |
| `SUCHE` | `Suche` | 270 | review: merge |
| `Wüst` | `wüst` | 257 | review: merge |
| `nicht-öffentlich` | `nichtöffentlich` | 265 | review: merge |
| `Communities` | `Community` | 357 | review: merge |
| `Einmalein` | `Einmaleins` | 274 | review: merge |
| `SCHRITT` | `Schritt` | 269 | review: merge |
| `ingam` | `ingame` | 220 | review: merge |
| `Abspeicher` | `abspeichern` | 245 | review: merge |
| `EINLEITUNG` | `Einleitung` | 235 | review: merge |
| `EXPRESS` | `Express` | 269 | review: merge |
| `Hautbarrier` | `Hautbarriere` | 276 | review: merge |
| `Konjunkturdat` | `Konjunkturdaten` | 242 | review: merge |
| `Lineup` | `Line-Up` | 280 | review: merge |
| `PLAYMOBIL` | `Playmobil` | 268 | review: merge |
| `PRODUKTE` | `Produkt` | 268 | review: merge |
| `Spezialwisse` | `Spezialwissen` | 128 | review: merge |
| `Verkehrsdat` | `Verkehrsdaten` | 268 | review: merge |
| `Verwicklunge` | `Verwicklung` | 267 | review: merge |
| `tips` | `Tipp` | 265 | review: merge |
| `GRÜN` | `grün` | 267 | review: merge |
| `Samtpfot` | `Samtpfote` | 179 | review: merge |
| `Starr` | `starr` | 265 | review: merge |
| `Wurzelballe` | `Wurzelballen` | 232 | review: merge |
| `jenig` | `derjenige` | 235 | review: merge |
| `spring` | `springen` | 270 | review: merge |
| `wohnwagen` | `Wohnwagen` | 186 | review: merge |
| `Skispring` | `Skispringen` | 285 | review: merge |
| `VERLAG` | `Verlag` | 265 | review: merge |
| `BluRay` | `Blu-ray` | 265 | review: merge |
| `Outlets` | `Outlet` | 112 | review: merge |
| `Schlagober` | `Schlagobers` | 330 | review: merge |
| `Service-Leistung` | `Serviceleistung` | 264 | review: merge |
| `western` | `Western` | 209 | review: merge |
| `Ansammlunge` | `Ansammlung` | 265 | review: merge |
| `INFOS` | `Info` | 263 | review: merge |
| `JAHR` | `Jahr` | 263 | review: merge |
| `Sardini` | `Sardinien` | 95 | review: merge |
| `SmartHome` | `Smart Home` | 264 | review: merge |
| `WOLLEN` | `wollen` | 265 | review: merge |
| `al-Qaida` | `Al-Qaida` | 273 | review: merge |
| `Debüt-Album` | `Debütalbum` | 194 | review: merge |
| `Herz-Kreislaufsystem` | `Herz-Kreislauf-System` | 263 | review: merge |
| `Internet-Plattform` | `Internetplattform` | 263 | review: merge |
| `MESSE` | `Messe` | 262 | review: merge |
| `Master-Abschluss` | `Masterabschluss` | 270 | review: merge |
| `Textile` | `textil` | 219 | review: merge |
| `allergrößt` | `groß` | 222 | review: merge |
| `pubertierend` | `pubertieren` | 257 | review: merge |
| `MENSCH` | `Mensch` | 261 | review: merge |
| `Tagsüber` | `tagsüber` | 1,126 | review: merge |
| `Trink` | `trinken` | 267 | review: merge |
| `aufbau` | `Aufbau` | 274 | review: merge |
| `gepostet` | `posten` | 192 | review: merge |
| `geschaltet` | `schalten` | 232 | review: merge |
| `Übergewichtig` | `übergewichtig` | 217 | review: merge |
| `Typischerweise` | `typischerweise` | 166 | review: merge |
| `frieden` | `Frieden` | 328 | review: merge |
| `maßen` | `messen` | 224 | review: merge |
| `zurückgegeben` | `zurückgeben` | 273 | review: merge |
| `Drinn` | `drinnen` | 433 | review: merge |
| `Nhe` | `Nähe` | 265 | review: merge |
| `eingeschweißt` | `einschweißen` | 248 | review: merge |
| `frühlingshaften` | `frühlingshaft` | 168 | review: merge |
| `fussball` | `Fußball` | 269 | review: merge |
| `fänd` | `finden` | 267 | review: merge |
| `untern` | `unter` | 281 | review: merge |
| `verbrauch` | `Verbrauch` | 300 | review: merge |
| `zurückgeschnitten` | `zurückschneiden` | 267 | review: merge |
| `Übrig` | `übrig` | 85 | review: merge |
| `Bestenfall` | `bestenfalls` | 101 | review: merge |
| `Flurförderzeuge` | `Flurförderzeug` | 275 | review: merge |
| `Milliardäre` | `Milliardär` | 66 | review: merge |
| `Patter` | `Pattern` | 249 | review: merge |
| `aufgehübscht` | `aufhübschen` | 118 | review: merge |
| `feedback` | `Feedback` | 266 | review: merge |
| `gewidmet` | `widmen` | 157 | review: merge |
| `kissen` | `Kissen` | 270 | review: merge |
| `koloriert` | `kolorieren` | 139 | review: merge |
| `nippel` | `Nippel` | 271 | review: merge |
| `singles` | `Single#Masc` | 1,558 | review: merge |
| `verhassten` | `verhasst` | 270 | review: merge |
| `verstehn` | `verstehen` | 269 | review: merge |
| `Gefolgsleute` | `Gefolgsmann` | 266 | review: merge |
| `Pamper` | `Pampers` | 258 | review: merge |
| `Schwangerschaftsabbrüche` | `Schwangerschaftsabbruch` | 224 | review: merge |
| `Silberne` | `silbern` | 222 | review: merge |
| `Vegetarische` | `vegetarisch` | 161 | review: merge |
| `aufgefunden` | `auffinden` | 117 | review: merge |
| `aufgeteilt` | `aufteilen` | 255 | review: merge |
| `dis` | `dieser` | 287 | review: merge |
| `ehefrau` | `Ehefrau` | 256 | review: merge |
| `entgültig` | `endgültig` | 272 | review: merge |
| `gestreut` | `streuen` | 79 | review: merge |
| `ko` | `k.o.` | 270 | review: merge |
| `süsse` | `süß` | 223 | review: merge |
| `Gynäkolog` | `Gynäkologe` | 421 | review: merge |
| `Heimlich` | `heimlich` | 267 | review: merge |
| `Selbige` | `selbig` | 247 | review: merge |
| `agressiv` | `aggressiv` | 286 | review: merge |
| `gepusht` | `pushen` | 95 | review: merge |
| `gestiftet` | `stiften` | 184 | review: merge |
| `lancierte` | `lancieren` | 256 | review: merge |
| `massgebend` | `maßgebend` | 353 | review: merge |
| `zugesetzt` | `zusetzen` | 266 | review: merge |
| `Antippe` | `antippen` | 119 | review: merge |
| `Hochs` | `Hoch` | 263 | review: merge |
| `Reimen` | `Reim` | 181 | review: merge |
| `Servier` | `servieren` | 1,089 | review: merge |
| `Vorstösse` | `Vorstoß` | 105 | review: merge |
| `Wasserhähne` | `Wasserhahn` | 211 | review: merge |
| `aufgespannt` | `aufspannen` | 260 | review: merge |
| `ausland` | `Ausland` | 257 | review: merge |
| `blackjack` | `Blackjack` | 265 | review: merge |
| `räume` | `räumen` | 304 | review: merge |
| `schlüssel` | `Schlüssel` | 266 | review: merge |
| `Lokale` | `Lokal` | 963 | review: merge |
| `Vermiete` | `vermieten` | 265 | review: merge |
| `burg` | `Burg` | 268 | review: merge |
| `gaming` | `Gaming` | 263 | review: merge |
| `gegebenfalls` | `gegebenenfalls` | 264 | review: merge |
| `merk` | `merken` | 222 | review: merge |
| `Fingerabdrücken` | `Fingerabdruck` | 262 | review: merge |
| `GenossInnen` | `Genosse` | 409 | review: merge |
| `Heuschrecken` | `Heuschrecke` | 297 | review: merge |
| `Maßgebend` | `maßgebend` | 294 | review: merge |
| `Oel` | `Öl` | 258 | review: merge |
| `berall` | `überall` | 263 | review: merge |
| `enthaltend` | `enthalten` | 308 | review: merge |
| `ersatz` | `Ersatz` | 263 | review: merge |
| `fliessend` | `fließend` | 397 | review: merge |
| `minimum` | `Minimum` | 264 | review: merge |
| `silikon` | `Silikon` | 265 | review: merge |
| `wohlschmecken` | `wohlschmeckend` | 167 | review: merge |
| `Provisionsfrei` | `provisionsfrei` | 262 | review: merge |
| `Synchro` | `Synchronisation` | 259 | review: merge |
| `Verschiedene` | `verschieden` | 304 | review: merge |
| `eingepasst` | `einpassen` | 235 | review: merge |
| `verlaufend` | `verlaufen` | 461 | review: merge |
| `wasserlassen` | `Wasserlassen` | 375 | review: merge |
| `Gürtelschlaufen` | `Gürtelschlaufe` | 298 | review: merge |
| `Herzkranzgefäße` | `Herzkranzgefäß` | 268 | review: merge |
| `Menstruationsbeschwerde` | `Menstruationsbeschwerden` | 257 | review: merge |
| `Warmweiß` | `warmweiß` | 262 | review: merge |
| `Arse` | `Arsen` | 284 | review: merge |
| `Auswert` | `auswerten` | 217 | review: merge |
| `Hiergeg` | `hiergegen` | 251 | review: merge |
| `LEICHT` | `leicht` | 260 | review: merge |
| `Schleswig-Holsteinische` | `schleswig-holsteinisch` | 293 | review: merge |
| `Strumpfhosen` | `Strumpfhose` | 146 | review: merge |
| `Call-Center` | `Callcenter` | 288 | review: merge |
| `KFW` | `KfW` | 259 | review: merge |
| `SCHWEIZ` | `Schweiz` | 259 | review: merge |
| `Wester` | `Western` | 587 | review: merge |
| `GARANTIE` | `Garantie` | 258 | review: merge |
| `GESCHÄFTSBEDINGUNGEN` | `Geschäftsbedingung` | 258 | review: merge |
| `LERNEN` | `lernen` | 258 | review: merge |
| `MORGEN` | `morgen` | 258 | review: merge |
| `Manschettenknöpfe` | `Manschettenknopf` | 185 | review: merge |
| `Präsen` | `Präsens` | 307 | review: merge |
| `LIEFERUNG` | `Lieferung` | 257 | review: merge |
| `LÖSUNGEN` | `Lösung` | 257 | review: merge |
| `Selig` | `selig` | 178 | review: merge |
| `bob` | `Bob` | 261 | review: merge |
| `ermglicht` | `ermöglichen` | 256 | review: merge |
| `insg` | `insgesamt` | 285 | review: merge |
| `temperatur` | `Temperatur` | 260 | review: merge |
| `wenigkeit` | `Wenigkeit` | 261 | review: merge |
| `Behördengänge` | `Behördengang` | 226 | review: merge |
| `Erneuerbarer` | `erneuerbar` | 264 | review: merge |
| `Gedanken` | `Gedanke` | 265 | review: merge |
| `Grooves` | `Groove` | 217 | review: merge |
| `darueber` | `darüber` | 241 | review: merge |
| `februar` | `Februar` | 260 | review: merge |
| `guenstig` | `günstig` | 263 | review: merge |
| `kit` | `Kit` | 206 | review: merge |
| `schmeckend` | `schmecken` | 189 | review: merge |
| `schwangerschaft` | `Schwangerschaft` | 260 | review: merge |
| `sklavin` | `Sklave` | 259 | review: merge |
| `startguthaben` | `Startguthaben` | 309 | review: merge |
| `Aufsteig` | `aufsteigen` | 193 | review: merge |
| `Geschriebene` | `schreiben` | 267 | review: merge |
| `Passier` | `passieren` | 191 | review: merge |
| `Pflegegrade` | `Pflegegrad` | 197 | review: merge |
| `Psychosomatisch` | `psychosomatisch` | 263 | review: merge |
| `Sulfite` | `Sulfit` | 259 | review: merge |
| `enstehen` | `entstehen` | 253 | review: merge |
| `fitness` | `Fitness` | 259 | review: merge |
| `nutzung` | `Nutzung` | 259 | review: merge |
| `zurich` | `Zürich` | 161 | review: merge |
| `Behandel` | `behandeln` | 424 | review: merge |
| `Fühl` | `fühlen` | 164 | review: merge |
| `Negative` | `negativ` | 1,445 | review: merge |
| `Unglücklicherweise` | `unglücklicherweise` | 238 | review: merge |
| `Virtuell` | `virtuell` | 265 | review: merge |
| `Werd` | `werden` | 521 | review: merge |
| `ernährung` | `Ernährung` | 259 | review: merge |
| `partei` | `Partei` | 274 | review: merge |
| `rhodiniert` | `rhodinieren` | 116 | review: merge |
| `Leggin` | `Leggings` | 264 | review: merge |
| `Preisvergleiche` | `Preisvergleich` | 174 | review: merge |
| `Sicherheits-Update` | `Sicherheitsupdate` | 330 | review: merge |
| `Verhinder` | `verhindern` | 338 | review: merge |
| `BAYERN` | `Bayern` | 256 | review: merge |
| `Blockflöt` | `Blockflöte` | 96 | review: merge |
| `Pence` | `Penny` | 256 | review: merge |
| `alkohol` | `Alkohol` | 261 | review: merge |
| `drinn` | `drinnen` | 251 | review: merge |
| `ess` | `essen` | 299 | review: merge |
| `führ` | `führen` | 251 | review: merge |
| `innehatte` | `innehaben` | 126 | review: merge |
| `katz` | `Katze` | 119 | review: merge |
| `papa` | `Papa` | 243 | review: merge |
| `patient` | `Patient` | 218 | review: merge |
| `rauszuholen` | `rausholen` | 282 | review: merge |
| `trainer` | `Trainer` | 83 | review: merge |
| `wirksamste` | `wirksam` | 105 | review: merge |
| `zielorientierte` | `zielorientiert` | 337 | review: merge |
| `zusammenarbeit` | `Zusammenarbeit` | 257 | review: merge |
| `Grossbank` | `Großbank` | 255 | review: merge |
| `Klumpe` | `Klumpen` | 488 | review: merge |
| `Themenbereiche` | `Themenbereich` | 123 | review: merge |
| `Unendlich` | `unendlich` | 130 | review: merge |
| `Volumina` | `Volumen` | 256 | review: merge |
| `ausserhalb` | `außerhalb` | 258 | review: merge |
| `medizin` | `Medizin` | 275 | review: merge |
| `prinzip` | `Prinzip` | 256 | review: merge |
| `remis` | `Remis` | 184 | review: merge |
| `ueberhaupt` | `überhaupt` | 264 | review: merge |
| `Abfüll` | `abfüllen` | 165 | review: merge |
| `Coutur` | `Couture` | 145 | review: merge |
| `Kapitänin` | `Kapitän` | 255 | review: merge |
| `Praktikern` | `Praktiker` | 255 | review: merge |
| `Rouladen` | `Roulade` | 255 | review: merge |
| `Sprachenlerne` | `Sprachenlernen` | 67 | review: merge |
| `Wiederherstellen` | `wiederherstellen` | 62 | review: merge |
| `aufgeboten` | `aufbieten` | 253 | review: merge |
| `singend` | `singen` | 480 | review: merge |
| `gesungen` | `singen` | 393 | review: merge |
| `riechend` | `riechen` | 304 | review: merge |
| `gehäkelt` | `häkeln` | 391 | review: merge |
| `ausgeschlossen` | `ausschließen` | 387 | review: merge |
| `eingefroren` | `einfrieren` | 389 | review: merge |
| `stimulierend` | `stimulieren` | 383 | review: merge |
| `Mähen` | `mähen` | 511 | review: merge |
| `Youtuber` | `YouTuber` | 411 | review: merge |
| `Hui` | `hui` | 409 | review: merge |
| `Nirvana` | `Nirwana` | 375 | review: merge |
| `Lehrbeauftragter` | `Lehrbeauftragte` | 390 | review: merge |
| `grassierend` | `grassieren` | 263 | review: merge |
| `knisternd` | `knistern` | 375 | review: merge |
| `nachgefragt` | `nachfragen` | 374 | review: merge |
| `gleichgestellt` | `gleichstellen` | 226 | review: merge |
| `dampfend` | `dampfen` | 395 | review: merge |
| `allerletzte` | `allerletzt` | 111 | review: merge |
| `praxisorientierte` | `praxisorientiert` | 304 | review: merge |
| `eingezogen` | `einziehen` | 366 | review: merge |
| `lesend` | `lesen` | 324 | review: merge |
| `anzulocken` | `anlocken` | 362 | review: merge |
| `eingenäht` | `einnähen` | 362 | review: merge |
| `massgeschneidert` | `maßgeschneidert` | 452 | review: merge |
| `karamellisiert` | `karamellisieren` | 219 | review: merge |
| `mitgereist` | `mitreisen` | 361 | review: merge |
| `allzuviel` | `viel` | 366 | review: merge |
| `eingefärbt` | `einfärben` | 360 | review: merge |
| `kodiert` | `kodieren` | 90 | review: merge |
| `beglaubigt` | `beglaubigen` | 336 | review: merge |
| `gepackt` | `packen` | 202 | review: merge |
| `gegart` | `garen` | 357 | review: merge |
| `schließend` | `schließen` | 271 | review: merge |
| `eingespart` | `einsparen` | 350 | review: merge |
| `abgestuft` | `abstufen` | 254 | review: merge |
| `festgeschrieben` | `festschreiben` | 354 | review: merge |
| `feuerverzinkt` | `feuerverzinken` | 262 | review: merge |
| `nährend` | `nähren` | 363 | review: merge |
| `angemietet` | `anmieten` | 346 | review: merge |
| `einfallend` | `einfallen` | 207 | review: merge |
| `zubereitet` | `zubereiten` | 344 | review: merge |
| `unbewußt` | `unbewusst` | 92 | review: merge |
| `abgedeckt` | `abdecken` | 367 | review: merge |
| `Kleck` | `Klecks` | 303 | review: merge |
| `verschmutzt` | `verschmutzen` | 203 | review: merge |
| `geschmort` | `schmoren` | 329 | review: merge |
| `gesplittet` | `splitten` | 220 | review: merge |
| `angepeilt` | `anpeilen` | 335 | review: merge |
| `abgeflacht` | `abflachen` | 333 | review: merge |
| `angebrochen` | `anbrechen` | 333 | review: merge |
| `sachte` | `sacht` | 139 | review: merge |
| `zerstört` | `zerstören` | 323 | review: merge |
| `angefeuchtet` | `anfeuchten` | 332 | review: merge |
| `ausgeschnitten` | `ausschneiden` | 333 | review: merge |
| `angezogen` | `anziehen` | 331 | review: merge |
| `entnommen` | `entnehmen` | 330 | review: merge |
| `Setups` | `Setup` | 148 | review: merge |
| `Sicherstelle` | `sicherstellen` | 317 | review: merge |
| `Säubern` | `säubern` | 322 | review: merge |
| `Theil` | `Teil` | 342 | review: merge |
| `Wichsen` | `wichsen` | 188 | review: merge |
| `auff` | `auf` | 323 | review: merge |
| `basis` | `Basis` | 329 | review: merge |
| `verfasst` | `verfassen` | 103 | review: merge |
| `zukunftsorientierten` | `zukunftsorientiert` | 609 | review: merge |
| `Gestelle` | `Gestell` | 263 | review: merge |
| `Kartuschen` | `Kartusche` | 333 | review: merge |
| `Landstriche` | `Landstrich` | 329 | review: merge |
| `Männlich` | `männlich` | 304 | review: merge |
| `Selbe` | `selbe` | 349 | review: merge |
| `Strateg` | `Stratege` | 306 | review: merge |
| `Tobe` | `toben` | 358 | review: merge |
| `ausgelösten` | `auslösen` | 427 | review: merge |
| `bewusster` | `bewusst` | 305 | review: merge |
| `definitv` | `definitiv` | 312 | review: merge |
| `kommts` | `kommen` | 328 | review: merge |
| `rausgenommen` | `rausnehmen` | 328 | review: merge |
| `zeitpunkt` | `Zeitpunkt` | 328 | review: merge |
| `Bugfixes` | `Bugfix` | 193 | review: merge |
| `aufgezählt` | `aufzählen` | 327 | review: merge |
| `deck` | `decken` | 218 | review: merge |
| `einzuschüchtern` | `einschüchtern` | 326 | review: merge |
| `inclusive` | `inklusive` | 345 | review: merge |
| `kämpfend` | `kämpfen` | 249 | review: merge |
| `song` | `Song` | 310 | review: merge |
| `Elben` | `Elb` | 228 | review: merge |
| `Inlays` | `Inlay` | 92 | review: merge |
| `abgefragt` | `abfragen` | 326 | review: merge |
| `fhren` | `führen` | 334 | review: merge |
| `hausfrau` | `Hausfrau` | 501 | review: merge |
| `kfz` | `Kfz` | 326 | review: merge |
| `Beschaeftigungsverhaeltnis` | `Beschäftigungsverhältnis` | 325 | review: merge |
| `Integrieren` | `integrieren` | 296 | review: merge |
| `Kickbox` | `Kickboxen` | 277 | review: merge |
| `Polstern` | `Polster` | 328 | review: merge |
| `Reine` | `rein` | 325 | review: merge |
| `Sextoys` | `Sextoy` | 325 | review: merge |
| `eingesandt` | `einsenden` | 325 | review: merge |
| `favorit` | `Favorit` | 379 | review: merge |
| `stellung` | `Stellung` | 297 | review: merge |
| `Scherg` | `Scherge` | 326 | review: merge |
| `Warten` | `warten` | 324 | review: merge |
| `Wirkliche` | `wirklich` | 324 | review: merge |
| `angeraut` | `anrauen` | 142 | review: merge |
| `din` | `DIN` | 268 | review: merge |
| `geschäft` | `Geschäft` | 299 | review: merge |
| `kundenorientierte` | `kundenorientiert` | 305 | review: merge |
| `milch` | `Milch` | 324 | review: merge |
| `wikipedia` | `Wikipedia` | 324 | review: merge |
| `überstanden` | `überstehen` | 325 | review: merge |
| `Arbeitszeugnisse` | `Arbeitszeugnis` | 378 | review: merge |
| `Chatte` | `chatten` | 714 | review: merge |
| `Maximal` | `maximal` | 984 | review: merge |
| `Rauchen` | `rauchen` | 323 | review: merge |
| `Würd` | `werden` | 334 | review: merge |
| `geflasht` | `flashen` | 107 | review: merge |
| `kultur` | `Kultur` | 325 | review: merge |
| `püriert` | `pürieren` | 223 | review: merge |
| `schaft` | `Schaft` | 331 | review: merge |
| `Fll` | `Fall` | 235 | review: merge |
| `Konsequent` | `konsequent` | 323 | review: merge |
| `Nordische` | `nordisch` | 312 | review: merge |
| `format` | `Format` | 335 | review: merge |
| `gehoert` | `gehören` | 325 | review: merge |
| `markiert` | `markieren` | 311 | review: merge |
| `satiniert` | `satinieren` | 165 | review: merge |
| `verdickt` | `verdicken` | 157 | review: merge |
| `Antik` | `antik` | 321 | review: merge |
| `Höchsten` | `höchstens` | 134 | review: merge |
| `hals` | `Hals` | 322 | review: merge |
| `sprüh` | `sprühen` | 102 | review: merge |
| `Bevölkerungsdicht` | `Bevölkerungsdichte` | 515 | review: merge |
| `Greifen` | `greifen` | 864 | review: merge |
| `InhaltsverzeichnisMehr` | `Inhaltsverzeichnis` | 320 | review: merge |
| `Mnchen` | `München` | 317 | review: merge |
| `Professionell` | `professionell` | 444 | review: merge |
| `Schärfste` | `scharf` | 320 | review: merge |
| `abgepackt` | `abpacken` | 166 | review: merge |
| `alpha` | `Alpha` | 318 | review: merge |
| `bewerbung` | `Bewerbung` | 313 | review: merge |
| `geerntet` | `ernten` | 98 | review: merge |
| `mädels` | `Mädel` | 298 | review: merge |
| `wüssten` | `wissen` | 878 | review: merge |
| `Fecht` | `fechten` | 318 | review: merge |
| `Münde` | `münden` | 276 | review: merge |
| `Schüttel` | `schütteln` | 366 | review: merge |
| `Spikes` | `Spike` | 477 | review: merge |
| `Wünschenswert` | `wünschenswert` | 206 | review: merge |
| `Zeitreisen` | `Zeitreise` | 312 | review: merge |
| `deutschlandweite` | `deutschlandweit` | 114 | review: merge |
| `hochgezogen` | `hochziehen` | 315 | review: merge |
| `rabatt` | `Rabatt` | 314 | review: merge |
| `ros` | `rosé` | 431 | review: merge |
| `Asiatisch` | `asiatisch` | 320 | review: merge |
| `Grnde` | `Grund` | 140 | review: merge |
| `rechn` | `Rechner` | 451 | review: merge |
| `region` | `Region` | 320 | review: merge |
| `schnapp` | `schnappen` | 309 | review: merge |
| `umfasste` | `umfassen` | 1,203 | review: merge |
| `Ernsthaft` | `ernsthaft` | 317 | review: merge |
| `Testern` | `Tester` | 320 | review: merge |
| `angegliedert` | `angliedern` | 317 | review: merge |
| `anzahl` | `Anzahl` | 351 | review: merge |
| `schein` | `Schein` | 326 | review: merge |
| `veröffentlicht` | `veröffentlichen` | 287 | review: merge |
| `wahrheit` | `Wahrheit` | 319 | review: merge |
| `Codecs` | `Codec` | 314 | review: merge |
| `Energieeffizient` | `energieeffizient` | 253 | review: merge |
| `Forschen` | `forschen` | 602 | review: merge |
| `Glutenfrei` | `glutenfrei` | 309 | review: merge |
| `Mediatheken` | `Mediathek` | 281 | review: merge |
| `Mobs` | `Mob` | 326 | review: merge |
| `angeleitet` | `anleiten` | 316 | review: merge |
| `bestückt` | `bestücken` | 344 | review: merge |
| `inszeniert` | `inszenieren` | 224 | review: merge |
| `notwenig` | `notwendig` | 345 | review: merge |
| `pferd` | `Pferd` | 378 | review: merge |
| `voranzukommen` | `vorankommen` | 316 | review: merge |
| `wiedergegeben` | `wiedergeben` | 315 | review: merge |
| `Flüstern` | `flüstern` | 318 | review: merge |
| `Fuss` | `Fuß` | 1,427 | review: merge |
| `Kufen` | `Kufe` | 313 | review: merge |
| `angelehnt` | `anlehnen` | 304 | review: merge |
| `angerichtet` | `anrichten` | 315 | review: merge |
| `benachteiligt` | `benachteiligen` | 254 | review: merge |
| `geschichten` | `Geschichte` | 1,282 | review: merge |
| `komprimiert` | `komprimieren` | 311 | review: merge |
| `nachteil` | `Nachteil` | 278 | review: merge |
| `reichend` | `reichen` | 98 | review: merge |
| `Antragssteller` | `Antragsteller` | 325 | review: merge |
| `Pflanzenöle` | `Pflanzenöl` | 256 | review: merge |
| `Umfalle` | `umfallen` | 313 | review: merge |
| `Umziehe` | `umziehen` | 258 | review: merge |
| `Wellensittiche` | `Wellensittich` | 242 | review: merge |
| `alters` | `Alter` | 304 | review: merge |
| `dachen` | `denken` | 313 | review: merge |
| `lschen` | `löschen` | 290 | review: merge |
| `stock` | `Stock` | 311 | review: merge |
| `switch` | `switchen` | 305 | review: merge |
| `vordefinierten` | `vordefiniert` | 190 | review: merge |
| `Peinlich` | `peinlich` | 313 | review: merge |
| `Recherchier` | `recherchieren` | 66 | review: merge |
| `Schnupper` | `schnuppern` | 283 | review: merge |
| `Verlier` | `verlieren` | 242 | review: merge |
| `aggregiert` | `aggregieren` | 162 | review: merge |
| `liebend` | `lieben` | 557 | review: merge |
| `zuMehr` | `mehr` | 313 | review: merge |
| `Lider` | `Lid` | 91 | review: merge |
| `Zarg` | `Zarge` | 281 | review: merge |
| `diskussion` | `Diskussion` | 272 | review: merge |
| `stk` | `Stück` | 312 | review: merge |
| `untergebracht` | `unterbringen` | 312 | review: merge |
| `Korrekt` | `korrekt` | 311 | review: merge |
| `Normale` | `normal` | 740 | review: merge |
| `Runter` | `runter` | 313 | review: merge |
| `bedeutung` | `Bedeutung` | 311 | review: merge |
| `dazugehörend` | `dazugehören` | 306 | review: merge |
| `gemanagt` | `managen` | 311 | review: merge |
| `verfolgt` | `verfolgen` | 66 | review: merge |
| `Aufwache` | `aufwachen` | 356 | review: merge |
| `Gesetzliche` | `gesetzlich` | 304 | review: merge |
| `angeliefert` | `anliefern` | 310 | review: merge |
| `couch` | `Couch` | 316 | review: merge |
| `Allerg` | `Allergen` | 443 | review: merge |
| `Funkel` | `funkeln` | 374 | review: merge |
| `Krücken` | `Krücke` | 314 | review: merge |
| `Neuronen` | `Neuron` | 306 | review: merge |
| `Niederländische` | `niederländisch` | 309 | review: merge |
| `Rett` | `retten` | 332 | review: merge |
| `ambulante` | `ambulant` | 930 | review: merge |
| `gas` | `Gas` | 318 | review: merge |
| `gegenteil` | `Gegenteil` | 309 | review: merge |
| `loslässt` | `loslassen` | 213 | review: merge |
| `nurnoch` | `nur` | 305 | review: merge |
| `symbol` | `Symbol` | 301 | review: merge |
| `verweise` | `verweisen` | 453 | review: merge |
| `zweck` | `Zweck` | 274 | review: merge |
| `GIFs` | `GIF` | 308 | review: merge |
| `Manuell` | `manuell` | 289 | review: merge |
| `Multipler` | `multipel` | 308 | review: merge |
| `iQ` | `IQ` | 185 | review: merge |
| `lady` | `Lady` | 309 | review: merge |
| `männer` | `Mann` | 321 | review: merge |
| `worte` | `Wort` | 376 | review: merge |
| `Allround` | `allround` | 303 | review: merge |
| `Betreuerinn` | `Betreuer` | 325 | review: merge |
| `Vermittel` | `vermitteln` | 310 | review: merge |
| `erz` | `Erz` | 147 | review: merge |
| `kritik` | `Kritik` | 317 | review: merge |
| `zugesandt` | `zusenden` | 307 | review: merge |
| `öffentlichkeit` | `Öffentlichkeit` | 307 | review: merge |
| `Austattung` | `Ausstattung` | 302 | review: merge |
| `Beitrge` | `Beitrag` | 308 | review: merge |
| `Bisschen` | `bisschen` | 293 | review: merge |
| `Ermittel` | `ermitteln` | 329 | review: merge |
| `PREIS` | `Preis` | 306 | review: merge |
| `Sparr` | `Sparren` | 301 | review: merge |
| `etw` | `etwas` | 308 | review: merge |
| `hausfrauen` | `Hausfrau` | 131 | review: merge |
| `herausgebildet` | `sich herausbilden` | 305 | review: merge |
| `iwie` | `irgendwie` | 343 | review: merge |
| `zeitlang` | `Zeitlang` | 302 | review: merge |
| `Microfasertuch` | `Mikrofasertuch` | 317 | review: merge |
| `Platziert` | `platzieren` | 71 | review: merge |
| `Schmökern` | `schmökern` | 332 | review: merge |
| `Streichel` | `streicheln` | 426 | review: merge |
| `bruder` | `Bruder` | 313 | review: merge |
| `gekränkt` | `kränken` | 326 | review: merge |
| `gemeint` | `meinen` | 377 | review: merge |
| `staat` | `Staat` | 313 | review: merge |
| `stiess` | `stoßen` | 308 | review: merge |
| `überm` | `über` | 286 | review: merge |
| `Antipasti` | `Antipasto` | 398 | review: merge |
| `ArbeiterInnen` | `Arbeiter` | 610 | review: merge |
| `Gesamte` | `gesamt` | 304 | review: merge |
| `Melass` | `Melasse` | 68 | review: merge |
| `Zweifelsfalle` | `Zweifelsfall` | 303 | review: merge |
| `auszuschliessen` | `ausschließen` | 305 | review: merge |
| `emittiert` | `emittieren` | 264 | review: merge |
| `entscheidung` | `Entscheidung` | 327 | review: merge |
| `ffnen` | `öffnen` | 309 | review: merge |
| `Brumme` | `brummen` | 170 | review: merge |
| `Jhdt` | `Jahrhundert` | 330 | review: merge |
| `auftrag` | `Auftrag` | 301 | review: merge |
| `eingeschickt` | `einschicken` | 214 | review: merge |
| `nmlich` | `nämlich` | 294 | review: merge |
| `ser` | `unser` | 258 | review: merge |
| `ungeschlagenen` | `ungeschlagen` | 233 | review: merge |
| `verscheiden` | `verschieden` | 312 | review: merge |
| `vielzahl` | `Vielzahl` | 303 | review: merge |
| `Beantrage` | `beantragen` | 313 | review: merge |
| `Grosses` | `groß` | 185 | review: merge |
| `Interkulturelle` | `interkulturell` | 302 | review: merge |
| `Lebensentwürfe` | `Lebensentwurf` | 79 | review: merge |
| `artgerechten` | `artgerecht` | 284 | review: merge |
| `derselb` | `derselbe` | 1,284 | review: merge |
| `gebiet` | `Gebiet` | 263 | review: merge |
| `risiko` | `Risiko` | 302 | review: merge |
| `Anzünde` | `anzünden` | 78 | review: merge |
| `Entwickel` | `entwickeln` | 670 | review: merge |
| `Homöopathen` | `Homöopath` | 313 | review: merge |
| `Lnder` | `Land` | 387 | review: merge |
| `Wasserfest` | `wasserfest` | 318 | review: merge |
| `Zubettgehe` | `zu Bett gehen` | 304 | review: merge |
| `brill` | `Brille` | 331 | review: merge |
| `domina` | `Domina` | 301 | review: merge |
| `freigesetzt` | `freisetzen` | 167 | review: merge |
| `kirch` | `Kirche` | 297 | review: merge |
| `lächelnd` | `lächeln` | 100 | review: merge |
| `quatsch` | `Quatsch` | 328 | review: merge |
| `gerahmt` | `rahmen` | 252 | review: merge |
| `hinausgehend` | `hinausgehen` | 245 | review: merge |
| `runderneuert` | `runderneuern` | 266 | review: merge |
| `staunend` | `staunen` | 298 | review: merge |
| `auferstanden` | `auferstehen` | 299 | review: merge |
| `explodierend` | `explodieren` | 404 | review: merge |
| `trocknend` | `trocknen` | 159 | review: merge |
| `aufgebläht` | `aufblähen` | 297 | review: merge |
| `erdacht` | `erdenken` | 297 | review: merge |
| `weinend` | `weinen` | 128 | review: merge |
| `angespart` | `ansparen` | 292 | review: merge |
| `geriffelt` | `riffeln` | 295 | review: merge |
| `gestrandet` | `stranden` | 72 | review: merge |
| `ausgelöst` | `auslösen` | 138 | review: merge |
| `WLan` | `WLAN` | 291 | review: merge |
| `Neunte` | `neunte` | 332 | review: merge |
| `flackernd` | `flackern` | 286 | review: merge |
| `dringendst` | `dringend` | 133 | review: merge |
| `gebleicht` | `bleichen` | 207 | review: merge |
| `Gyro` | `Gyros` | 160 | review: merge |
| `Slaw` | `Slawe` | 262 | review: merge |
| `Versteh` | `verstehen` | 274 | review: merge |
| `agentur` | `Agentur` | 271 | review: merge |
| `bildergalerie` | `Bildergalerie` | 274 | review: merge |
| `seyn` | `sein` | 274 | review: merge |
| `stattfindend` | `stattfinden` | 178 | review: merge |
| `strategie` | `Strategie` | 309 | review: merge |
| `transnationalen` | `transnational` | 79 | review: merge |
| `warn` | `sein` | 272 | review: merge |
| `Bloß` | `bloß` | 807 | review: merge |
| `Evang` | `evangelisch` | 273 | review: merge |
| `eichel` | `Eichel` | 273 | review: merge |
| `eis` | `Eis` | 281 | review: merge |
| `montiert` | `montieren` | 266 | review: merge |
| `std` | `Stunde` | 273 | review: merge |
| `verfgt` | `verfügen` | 273 | review: merge |
| `zuschau` | `zuschauen` | 74 | review: merge |
| `überhand` | `überhandnehmen` | 273 | review: merge |
| `Familienfreundliche` | `familienfreundlich` | 111 | review: merge |
| `Goodies` | `Goodie` | 402 | review: merge |
| `Heimwerk` | `heimwerken` | 278 | review: merge |
| `Röm` | `römisch` | 271 | review: merge |
| `Sportfreunde` | `Sportfreund` | 78 | review: merge |
| `Verzieren` | `verzieren` | 128 | review: merge |
| `blumen` | `Blume` | 264 | review: merge |
| `gehobelt` | `hobeln` | 272 | review: merge |
| `hippe` | `hip` | 271 | review: merge |
| `hunde` | `Hund` | 159 | review: merge |
| `mix` | `Mix` | 311 | review: merge |
| `moglich` | `möglich` | 270 | review: merge |
| `reinigung` | `Reinigung` | 270 | review: merge |
| `rohr` | `Rohr` | 257 | review: merge |
| `slip` | `Slip` | 262 | review: merge |
| `Ggf` | `gegebenenfalls` | 68 | review: merge |
| `Ländliche` | `ländlich` | 241 | review: merge |
| `Pressen` | `pressen` | 66 | review: merge |
| `anstehend` | `anstehen` | 184 | review: merge |
| `Dolmetschen` | `dolmetschen` | 276 | review: merge |
| `mitreisend` | `mitreisen` | 264 | review: merge |
| `aufgewachsen` | `aufwachsen` | 268 | review: merge |
| `schreibend` | `schreiben` | 237 | review: merge |
| `aufbereitet` | `aufbereiten` | 266 | review: merge |
| `bemehlt` | `bemehlen` | 280 | review: merge |
| `gefräst` | `fräsen` | 265 | review: merge |
| `parkend` | `parken` | 242 | review: merge |
| `versucht` | `versuchen` | 217 | review: merge |
| `Äh` | `äh` | 571 | review: merge |
| `eingeweicht` | `einweichen` | 263 | review: merge |
| `gezapft` | `zapfen` | 263 | review: merge |
| `Joa` | `joa` | 286 | review: merge |
| `Einlesen` | `einlesen` | 88 | review: merge |
| `Erweiterte` | `erweitern` | 256 | review: merge |
| `ausgelagert` | `auslagern` | 247 | review: merge |
| `geeint` | `einen` | 240 | review: merge |
| `tiefgefroren` | `tiefgefrieren` | 241 | review: merge |
| `gramm` | `Gramm` | 283 | review: merge |
| `Endmontag` | `Endmontage` | 242 | review: merge |
| `Festsetzunge` | `Festsetzung` | 90 | review: merge |
| `GROSSE` | `groß` | 254 | review: merge |
| `Magnolia` | `Magnolie` | 254 | review: merge |
| `Publizier` | `publizieren` | 346 | review: merge |
| `dahinterstehend` | `dahinterstehen` | 254 | review: merge |
| `gemeinden` | `Gemeinde` | 213 | review: merge |
| `richtungsweisen` | `richtungsweisend` | 169 | review: merge |
| `Animes` | `Anime` | 182 | review: merge |
| `Beschrift` | `beschriften` | 154 | review: merge |
| `EDITION` | `Edition` | 253 | review: merge |
| `KLICKEN` | `klicken` | 253 | review: merge |
| `Shop-Betreiber` | `Shopbetreiber` | 253 | review: merge |
| `Tagescrem` | `Tagescreme` | 284 | review: merge |
| `Transformier` | `transformieren` | 177 | review: merge |
| `UNIVERSITÄT` | `Universität` | 256 | review: merge |
| `WASSER` | `Wasser` | 253 | review: merge |
| `zurückzusendend` | `zurücksenden` | 247 | review: merge |
| `AWARD` | `Award` | 252 | review: merge |
| `Baden-Wrttemberg` | `Baden-Württemberg` | 258 | review: merge |
| `DÜSSELDORF` | `Düsseldorf` | 252 | review: merge |
| `GLOBAL` | `global` | 248 | review: merge |
| `Kohort` | `Kohorte` | 257 | review: merge |
| `Pop-Up` | `Popup` | 251 | review: merge |
| `hung` | `Hunger` | 257 | review: merge |
| `Büchereie` | `Bücherei` | 289 | review: merge |
| `Datenrat` | `Datenrate` | 238 | review: merge |
| `FAX` | `Fax` | 251 | review: merge |
| `Gerst` | `Gerste` | 295 | review: merge |
| `Markenlos` | `markenlos` | 251 | review: merge |
| `Praxisbeispiele` | `Praxisbeispiel` | 424 | review: merge |
| `RUNDSCHAU` | `Rundschau` | 252 | review: merge |
| `Böhmische` | `böhmisch` | 111 | review: merge |
| `Einsteigen` | `einsteigen` | 548 | review: merge |
| `Est` | `Este` | 290 | review: merge |
| `Gabion` | `Gabione` | 171 | review: merge |
| `Pflanzgefäße` | `Pflanzgefäß` | 245 | review: merge |
| `Rezi` | `Rezension` | 249 | review: merge |
| `Spazier` | `spazieren` | 610 | review: merge |
| `allermeisten` | `meist` | 1,601 | review: merge |
| `ausgerufen` | `ausrufen` | 236 | review: merge |
| `biedern` | `bieder` | 252 | review: merge |
| `bildern` | `Bild` | 253 | review: merge |
| `gegenber` | `gegenüber` | 257 | review: merge |
| `gehypt` | `hypen` | 132 | review: merge |
| `letzlich` | `letztlich` | 252 | review: merge |
| `mails` | `Mail` | 252 | review: merge |
| `müsstet` | `müssen` | 252 | review: merge |
| `vorsicht` | `Vorsicht` | 251 | review: merge |
| `wollend` | `wollen` | 71 | review: merge |
| `zweckmässig` | `zweckmäßig` | 259 | review: merge |
| `Buggys` | `Buggy` | 266 | review: merge |
| `Kontrakte` | `Kontrakt` | 252 | review: merge |
| `Käpt` | `Kapitän` | 229 | review: merge |
| `Nachteilig` | `nachteilig` | 204 | review: merge |
| `Rtl` | `RTL` | 250 | review: merge |
| `UHR` | `Uhr` | 251 | review: merge |
| `abgesperrt` | `absperren` | 260 | review: merge |
| `ausgeliehen` | `ausleihen` | 250 | review: merge |
| `durchzuführen` | `durchführen` | 126 | review: merge |
| `flankierend` | `flankieren` | 277 | review: merge |
| `katzen` | `Katze` | 381 | review: merge |
| `Devot` | `devot` | 202 | review: merge |
| `Diuretika` | `Diuretikum` | 237 | review: merge |
| `Euro-Raum` | `Euroraum` | 253 | review: merge |
| `Fußsohl` | `Fußsohle` | 331 | review: merge |
| `SUCHEN` | `suchen` | 250 | review: merge |
| `Herunterfahre` | `herunterfahren` | 90 | review: merge |
| `Meckern` | `meckern` | 248 | review: merge |
| `Moeglichkeit` | `Möglichkeit` | 179 | review: merge |
| `anspruch` | `Anspruch` | 247 | review: merge |
| `aufragend` | `aufragen` | 250 | review: merge |
| `ausgelaufen` | `auslaufen` | 249 | review: merge |
| `einzuhauchen` | `einhauchen` | 250 | review: merge |
| `gestrafft` | `straffen` | 127 | review: merge |
| `gestuft` | `stufen` | 129 | review: merge |
| `regal` | `Regal` | 264 | review: merge |
| `salz` | `salzen` | 1,002 | review: merge |
| `umjubelt` | `umjubeln` | 279 | review: merge |
| `wiederaufgebaut` | `wiederaufbauen` | 223 | review: merge |
| `ziehn` | `ziehen` | 250 | review: merge |
| `Boß` | `Boss` | 207 | review: merge |
| `Hehe` | `hehe` | 257 | review: merge |
| `Kajaks` | `Kajak` | 367 | review: merge |
| `Karnevaliste` | `Karnevalist` | 249 | review: merge |
| `Lkr` | `Landkreis` | 271 | review: merge |
| `Pris` | `Prise` | 189 | review: merge |
| `Traden` | `traden` | 93 | review: merge |
| `angerufen` | `anrufen` | 249 | review: merge |
| `blondin` | `Blondine` | 196 | review: merge |
| `gewalt` | `Gewalt` | 252 | review: merge |
| `gleichbleiben` | `gleichbleibend` | 667 | review: merge |
| `cover` | `Cover` | 88 | review: merge |
| `hamm` | `haben` | 819 | review: merge |
| `Ähnlichkeitsmerkmale` | `Ähnlichkeitsmerkmal` | 7,461 | review: merge |
| `Kids` | `Kid` | 7,428 | review: merge |
| `Jobs` | `Job` | 5,365 | review: merge |
| `Girls` | `Girl` | 4,912 | review: merge |
| `Kliente` | `Klient` | 4,420 | review: merge |
| `War` | `sein` | 4,120 | review: merge |
| `deutschland` | `Deutschland` | 3,689 | review: merge |
| `Pink` | `pink` | 3,327 | review: merge |
| `ok` | `okay` | 3,236 | review: merge |
| `Weiss` | `weiß` | 3,165 | review: merge |
| `Man` | `man` | 2,653 | review: merge |
| `Vintag` | `vintage` | 2,559 | review: merge |
| `Systems` | `System` | 2,420 | review: merge |
| `Schwachstell` | `Schwachstelle` | 2,244 | review: merge |
| `Umgebunge` | `Umgebung` | 2,213 | review: merge |
| `übermittel` | `übermitteln` | 2,047 | review: merge |
| `Carita` | `Caritas` | 1,935 | review: merge |
| `angepas` | `anpassen` | 1,923 | review: merge |
| `ER` | `er` | 1,887 | review: merge |
| `Merken` | `merken` | 1,843 | review: merge |
| `Mikroorganisme` | `Mikroorganismus` | 1,827 | review: merge |
| `Lila` | `lila` | 1,813 | review: merge |
| `gröss` | `groß` | 1,791 | review: merge |
| `Stars` | `Star` | 1,711 | review: merge |
| `Grüs` | `Gruß` | 1,590 | review: merge |
| `zU` | `zu` | 1,655 | review: merge |
| `clev` | `clever` | 1,641 | review: merge |
| `dU` | `du` | 1,641 | review: merge |
| `Verbraucherzentral` | `Verbraucherzentrale` | 1,628 | review: merge |
| `Ausprobier` | `ausprobieren` | 1,585 | review: merge |
| `zimm` | `Zimmer` | 1,523 | review: merge |
| `Moore` | `Moor` | 1,505 | review: merge |
| `Nato` | `NATO` | 1,482 | review: merge |
| `ueb` | `über` | 1,448 | review: merge |
| `Anders` | `anders` | 1,440 | review: merge |
| `Freizeitzündung` | `Freizeit` | 1,434 | review: merge |
| `Nikot` | `Nikotin` | 1,374 | review: merge |
| `punken` | `Punkt` | 1,345 | review: merge |
| `mädch` | `Mädchen` | 1,304 | review: merge |
| `ph-wert` | `pH-Wert` | 1,292 | review: merge |
| `Arztprax` | `Arztpraxis` | 1,237 | review: merge |
| `He` | `he` | 1,226 | review: merge |
| `ausschelten` | `ausschalten` | 1,172 | review: merge |
| `Gegebenenfall` | `gegebenenfalls` | 1,136 | review: merge |
| `Kleinreise` | `klein` | 1,129 | review: merge |
| `Resorts` | `Resort` | 1,122 | review: merge |
| `Cholester` | `Cholesterin` | 1,080 | review: merge |
| `Motors` | `Motor` | 1,032 | review: merge |
| `Session-Cookies` | `Session-Cookie` | 1,032 | review: merge |
| `Videosequenze` | `Videosequenz` | 1,022 | review: merge |
| `Abzock` | `Abzocke` | 1,002 | review: merge |
| `Ok` | `okay` | 1,000 | review: merge |
| `affiliat` | `Affiliate` | 996 | review: merge |
| `Verkaufsstell` | `Verkaufsstelle` | 979 | review: merge |
| `Abseit` | `Abseits` | 962 | review: merge |
| `Bits` | `Bit` | 924 | review: merge |
| `Binäre` | `binär` | 923 | review: merge |
| `Nächstenlieb` | `Nächstenliebe` | 921 | review: merge |
| `Offline` | `offline` | 916 | review: merge |
| `Adressdate` | `Adressdaten` | 903 | review: merge |
| `Auffälligkeite` | `Auffälligkeit` | 885 | review: merge |
| `Suites` | `Suite` | 871 | review: merge |
| `Hm` | `hm` | 870 | review: merge |
| `Anbei` | `anbei` | 867 | review: merge |
| `dt` | `deutsch` | 860 | review: merge |
| `Unisex` | `unisex` | 853 | review: merge |
| `Plantag` | `Plantage` | 849 | review: merge |
| `Verantwortlichkeite` | `Verantwortlichkeit` | 848 | review: merge |
| `Abituriente` | `Abiturient` | 814 | review: merge |
| `pok` | `Poker` | 811 | review: merge |
| `Rassiste` | `Rassist` | 810 | review: merge |
| `Stadträt` | `Stadtrat` | 804 | review: merge |
| `Glycer` | `Glycerin` | 803 | review: merge |
| `Hurra` | `hurra` | 782 | review: merge |
| `Überdies` | `überdies` | 776 | review: merge |
| `Vlie` | `Vlies` | 764 | review: merge |
| `Hong Kong` | `Hongkong` | 758 | review: merge |
| `Styles` | `Style` | 758 | review: merge |
| `Plug-ins` | `Plugin` | 749 | review: merge |
| `UV-Strahlen` | `UV-Strahl` | 740 | review: merge |
| `websit` | `Website` | 738 | review: merge |
| `Zack` | `zack` | 735 | review: merge |
| `Menüleist` | `Menüleiste` | 723 | review: merge |
| `tocht` | `Tochter` | 721 | review: merge |
| `abbieg` | `abbiegen` | 720 | review: merge |
| `Nachtruh` | `Nachtruhe` | 708 | review: merge |
| `Wasserfäll` | `Wasserfall` | 692 | review: merge |
| `Jalousien` | `Jalousie` | 686 | review: merge |
| `Stellenausschreibunge` | `Stellenausschreibung` | 672 | review: merge |
| `Sportwett` | `Sportwette` | 668 | review: merge |
| `Elektrogeräte` | `Elektrogerät` | 666 | review: merge |
| `Videokonferenze` | `Videokonferenz` | 664 | review: merge |
| `Broschiertes` | `broschiert` | 663 | review: merge |
| `Gebruder` | `Gebrüder` | 653 | review: merge |
| `Aubergin` | `Aubergine` | 641 | review: merge |
| `einbezieh` | `einbeziehen` | 638 | review: merge |
| `Spermien` | `Spermium` | 627 | review: merge |
| `Slid` | `Slider` | 621 | review: merge |
| `Körperstell` | `Körperstelle` | 620 | review: merge |
| `Emittente` | `Emittent` | 616 | review: merge |
| `Verfügbarkeite` | `Verfügbarkeit` | 607 | review: merge |
| `Expertenwisse` | `Expertenwissen` | 599 | review: merge |
| `Reservierunge` | `Reservierung` | 596 | review: merge |
| `Hacks` | `Hack` | 594 | review: merge |
| `Polyethyle` | `Polyethylen` | 590 | review: merge |
| `Asse` | `Ass` | 586 | review: merge |
| `n#Maec` | `eine` | 584 | review: merge |
| `Ey` | `ey` | 580 | review: merge |
| `badezimm` | `Badezimmer` | 580 | review: merge |
| `Hat` | `haben` | 578 | review: merge |
| `erfindungsgemäßen` | `erfindungsgemäß` | 565 | review: merge |
| `unzutreffen` | `unzutreffend` | 558 | review: merge |
| `Flüssigga` | `Flüssiggas` | 556 | review: merge |
| `Kleingruppen` | `Kleingruppe` | 551 | review: merge |
| `Psychopharmaka` | `Psychopharmakon` | 551 | review: merge |
| `eS` | `es` | 538 | review: merge |
| `Gegenübersetzer` | `Gegenüber` | 536 | review: merge |
| `Gutscheincodes` | `Gutscheincode` | 520 | review: merge |
| `Textdateie` | `Textdatei` | 520 | review: merge |
| `Informationsmaterialien` | `Informationsmaterial` | 519 | review: merge |
| `Mediadat` | `Mediadaten` | 513 | review: merge |
| `Kreditkartendate` | `Kreditkartendaten` | 512 | review: merge |
| `cooki` | `Cookie` | 510 | review: merge |
| `Schlafsäck` | `Schlafsack` | 506 | review: merge |
| `stilsich` | `stilsicher` | 505 | review: merge |
| `Dias` | `Dia` | 500 | review: merge |
| `drittgroß` | `drittgrößte` | 499 | review: merge |
| `Jaja` | `jaja` | 494 | review: merge |
| `aN` | `an` | 486 | review: merge |
| `PatientInnen` | `Patient` | 484 | review: merge |
| `Küchenutensilie` | `Küchenutensil` | 479 | review: merge |
| `Dummerweis` | `dummerweise` | 477 | review: merge |
| `Innereie` | `Innereien` | 477 | review: merge |
| `Vertragsdat` | `Vertragsdaten` | 477 | review: merge |
| `Arbeitsstell` | `Arbeitsstelle` | 473 | review: merge |
| `Volkswirtschafte` | `Volkswirtschaft` | 471 | review: merge |
| `Leckereien` | `Leckerei` | 470 | review: merge |
| `Einlogg` | `einloggen` | 469 | review: merge |
| `Gesetzmäßigkeite` | `Gesetzmäßigkeit` | 469 | review: merge |
| `Betätig` | `betätigen` | 468 | review: merge |
| `Knopfleist` | `Knopfleiste` | 465 | review: merge |
| `verbun` | `verbinden` | 460 | review: merge |
| `Minijobs` | `Minijob` | 459 | review: merge |
| `Karabine` | `Karabiner` | 456 | review: merge |
| `Diebstähl` | `Diebstahl` | 454 | review: merge |
| `Kollisione` | `Kollision` | 454 | review: merge |
| `Wahlweis` | `wahlweise` | 453 | review: merge |
| `Feuermanagementagentur` | `Feuer` | 449 | review: merge |
| `uM` | `um` | 447 | review: merge |
| `Abends` | `abends` | 445 | review: merge |
| `Guidelines` | `Guideline` | 444 | review: merge |
| `Konfigurier` | `konfigurieren` | 443 | review: merge |
| `Personendate` | `Personendaten` | 443 | review: merge |
| `Geodate` | `Geodaten` | 441 | review: merge |
| `Nordamerikas` | `Nordamerika` | 440 | review: merge |
| `ausschnei` | `ausschneiden` | 436 | review: merge |
| `Lyric` | `Lyrics` | 435 | review: merge |
| `seelber` | `selber` | 435 | review: merge |
| `Gerne` | `gern` | 434 | review: merge |
| `L-Carnit` | `L-Carnitin` | 432 | review: merge |
| `Nebenjobs` | `Nebenjob` | 432 | review: merge |
| `Corona-Regeln` | `Corona-Regel` | 429 | review: merge |
| `Gunstgewerbler` | `Gunstgewerblerin` | 427 | review: merge |
| `Hintergrundwisse` | `Hintergrundwissen` | 427 | review: merge |
| `Steuer` | `Steuer#Fem` | 421 | review: merge |
| `Mittendr` | `mittendrin` | 418 | review: merge |
| `kleinanzeig` | `Kleinanzeige` | 416 | review: merge |
| `Düng` | `düngen` | 413 | review: merge |
| `china` | `China` | 411 | review: merge |
| `viertgrößt` | `viertgrößte` | 410 | review: merge |
| `Ihrerseit` | `ihrerseits` | 407 | review: merge |
| `verantwortungsbewus` | `verantwortungsbewusst` | 407 | review: merge |
| `Jesuite` | `Jesuit` | 405 | review: merge |
| `Hifi` | `HiFi` | 402 | review: merge |
| `übrigbleiben` | `übrig bleiben` | 401 | review: merge |
| `Befahr` | `befahren` | 400 | review: merge |
| `Hab` | `haben` | 400 | review: merge |
| `ausgezeichnen` | `ausgezeichnet` | 400 | review: merge |
| `Maisstärk` | `Maisstärke` | 399 | review: merge |
| `Dungeons` | `Dungeon` | 397 | review: merge |
| `Web-Site` | `Website` | 392 | review: merge |
| `Naturmaterialien` | `Naturmaterial` | 391 | review: merge |
| `Resistenze` | `Resistenz` | 391 | review: merge |
| `Makros` | `Makro` | 389 | review: merge |
| `Bilden` | `bilden` | 388 | review: merge |
| `arte` | `ARTE` | 388 | review: merge |
| `wARUM` | `warum` | 387 | review: merge |
| `Einbring` | `einbringen` | 385 | review: merge |
| `Wohlgefalle` | `Wohlgefallen` | 381 | review: merge |
| `Ports` | `Port` | 380 | review: merge |
| `Evangelie` | `Evangelium` | 379 | review: merge |
| `Spätfolg` | `Spätfolge` | 378 | review: merge |
| `Saudi Arabien` | `Saudi-Arabien` | 375 | review: merge |
| `Talks` | `Talk` | 374 | review: merge |
| `Wohnimmobilien` | `Wohnimmobilie` | 372 | review: merge |
| `filt` | `Filter` | 367 | review: merge |
| `Vorbereit` | `vorbereiten` | 365 | review: merge |
| `Klitori` | `Klitoris` | 364 | review: merge |
| `ärg` | `arg` | 364 | review: merge |
| `ERSTE` | `erste` | 363 | review: merge |
| `Laufruhr` | `Laufruhe` | 363 | review: merge |
| `aufkommend` | `aufkommen` | 362 | review: merge |
| `Shakes` | `Shake` | 361 | review: merge |
| `immobiliensuch` | `Immobiliensuche` | 361 | review: merge |
| `schmerzlindern` | `schmerzlindernd` | 361 | review: merge |
| `Zahlungsmethoden` | `Zahlungsmethode` | 360 | review: merge |
| `Rohdat` | `Rohdaten` | 359 | review: merge |
| `Forscherinne` | `Forscher` | 358 | review: merge |
| `Keyfram` | `Keyframe` | 358 | review: merge |
| `anhäng` | `anhängen` | 358 | review: merge |
| `Halse` | `Hals` | 357 | review: merge |
| `gedank` | `Gedanke` | 355 | review: merge |
| `numm` | `Nummer` | 355 | review: merge |
| `Pädagogin` | `Pädagoge` | 354 | review: merge |
| `Teigwar` | `Teigwaren` | 354 | review: merge |
| `Steinreise` | `Stein` | 353 | review: merge |
| `Allgemeinreise` | `allgemein` | 352 | review: merge |
| `italien` | `Italien` | 352 | review: merge |
| `Kartusch` | `Kartusche` | 351 | review: merge |
| `Leasingrat` | `Leasingrate` | 344 | review: merge |
| `Schreien` | `schreien` | 342 | review: merge |
| `Asanas` | `Asana` | 340 | review: merge |
| `Witzig` | `witzig` | 339 | review: merge |
| `Schriftroll` | `Schriftrolle` | 338 | review: merge |
| `Läsione` | `Läsion` | 337 | review: merge |
| `Sockelleist` | `Sockelleiste` | 337 | review: merge |
| `zielsich` | `zielsicher` | 337 | review: merge |
| `Tabakwar` | `Tabakwaren` | 336 | review: merge |
| `Bürgschafte` | `Bürgschaft` | 335 | review: merge |
| `Motorradfahre` | `Motorradfahren` | 334 | review: merge |
| `Landrät` | `Landrat` | 333 | review: merge |
| `Geschlechterroll` | `Geschlechterrolle` | 332 | review: merge |
| `Chilis` | `Chili` | 331 | review: merge |
| `Gebrauchtwar` | `Gebrauchtware` | 331 | review: merge |
| `Tabellenletzt` | `Tabellenletzte` | 327 | review: merge |
| `runterla` | `runterladen` | 327 | review: merge |
| `Kommunikationsstärk` | `Kommunikationsstärke` | 324 | review: merge |
| `Kartendat` | `Kartendaten` | 320 | review: merge |
| `Lothring` | `Lothringen` | 320 | review: merge |
| `zuwi` | `zuwider` | 318 | review: merge |
| `Finals` | `Finale` | 317 | review: merge |
| `Reißverschluß` | `Reißverschluss` | 317 | review: merge |
| `Schimmelpilze` | `Schimmelpilz` | 317 | review: merge |
| `Bestseller-Autor` | `Bestsellerautor` | 315 | review: merge |
| `Sopranist` | `Sopranistin` | 315 | review: merge |
| `Ferienhäuser` | `Ferienhaus` | 314 | review: merge |
| `Gräfin` | `Graf` | 314 | review: merge |
| `Bienenwach` | `Bienenwachs` | 313 | review: merge |
| `unterrühr` | `unterrühren` | 313 | review: merge |
| `Textpassag` | `Textpassage` | 312 | review: merge |
| `Abbieg` | `abbiegen` | 310 | review: merge |
| `Propoli` | `Propolis` | 310 | review: merge |
| `abschnei` | `abschneiden` | 309 | review: merge |
| `treffsich` | `treffsicher` | 309 | review: merge |
| `Icons` | `Icon` | 307 | review: merge |
| `Typischerweis` | `typischerweise` | 306 | review: merge |
| `Syndrome` | `Syndrom` | 305 | review: merge |
| `Doktr` | `Doktrin` | 304 | review: merge |
| `Handlungssträng` | `Handlungsstrang` | 303 | review: merge |
| `Glätt` | `glätten` | 302 | review: merge |
| `Nix` | `nix` | 302 | review: merge |
| `Providers` | `Provider` | 302 | review: merge |
| `Allerlei` | `allerlei` | 300 | review: merge |
| `Pipelines` | `Pipeline` | 300 | review: merge |
| `Spas` | `Spa` | 300 | review: merge |
| `Beanspruchunge` | `Beanspruchung` | 299 | review: merge |
| `Computerspiele` | `Computerspiel` | 299 | review: merge |
| `Energiedicht` | `Energiedichte` | 299 | review: merge |
| `Lehr` | `Lehre` | 299 | review: merge |
| `OH` | `oh` | 299 | review: merge |
| `Haushaltswar` | `Haushaltswaren` | 297 | review: merge |
| `Jen` | `jener` | 297 | review: merge |
| `Kommunizier` | `kommunizieren` | 297 | review: merge |
| `Heilen` | `heilen` | 296 | review: merge |
| `Istrie` | `Istrien` | 295 | review: merge |
| `Versaille` | `Versailles` | 295 | review: merge |
| `Arzneien` | `Arznei` | 293 | review: merge |
| `Auswärt` | `auswärts` | 293 | review: merge |
| `Monde` | `Mond` | 291 | review: merge |
| `Werbeagenture` | `Werbeagentur` | 291 | review: merge |
| `bevölkerungsreichst` | `bevölkerungsreich` | 291 | review: merge |
| `Goldbarr` | `Goldbarren` | 290 | review: merge |
| `Wiederholen` | `wiederholen` | 290 | review: merge |
| `umsatzstärkst` | `umsatzstark` | 290 | review: merge |
| `Zusatznutz` | `Zusatznutzen` | 289 | review: merge |
| `Analyse-Tool` | `Analysetool` | 288 | review: merge |
| `Appstore` | `App-Store` | 288 | review: merge |
| `Lichtverhältniss` | `Lichtverhältnisse` | 288 | review: merge |
| `Rechtsanwältinne` | `Rechtsanwalt` | 288 | review: merge |
| `Initiante` | `Initiant` | 287 | review: merge |
| `Blütenständ` | `Blütenstand` | 286 | review: merge |
| `Ostereier` | `Osterei` | 286 | review: merge |
| `Praxiswiss` | `Praxiswissen` | 286 | review: merge |
| `Lötkolbe` | `Lötkolben` | 283 | review: merge |
| `Master-Studiengäng` | `Masterstudiengang` | 283 | review: merge |
| `Video-Clip` | `Videoclip` | 283 | review: merge |
| `modebewus` | `modebewusst` | 282 | review: merge |
| `Urkundsbeamt` | `Urkundsbeamte` | 281 | review: merge |
| `Harnröhr` | `Harnröhre` | 280 | review: merge |
| `Kundin` | `Kunde#Masc` | 280 | review: merge |
| `Meteoritus` | `Meteorit` | 280 | review: merge |
| `Audio-Datei` | `Audiodatei` | 279 | review: merge |
| `Juniors` | `Junior` | 278 | review: merge |
| `Mietzin` | `Mietzins` | 278 | review: merge |
| `Bachelor-Studiengäng` | `Bachelorstudiengang` | 277 | review: merge |
| `Frites` | `Pommes frites` | 277 | review: merge |
| `Gutdünk` | `Gutdünken` | 277 | review: merge |
| `Nachtcrem` | `Nachtcreme` | 277 | review: merge |
| `Beta-Carot` | `Beta-Carotin` | 276 | review: merge |
| `Dachschräg` | `Dachschräge` | 276 | review: merge |
| `Grabstätt` | `Grabstätte` | 275 | review: merge |
| `Adliga` | `Adlige` | 274 | review: merge |
| `Barrierefreies` | `barrierefrei` | 274 | review: merge |
| `Prämis` | `Prämisse` | 274 | review: merge |
| `obliegend` | `obliegen` | 273 | review: merge |
| `Handschlauf` | `Handschlaufe` | 272 | review: merge |
| `Pick-up` | `Pickup` | 272 | review: merge |
| `Uff` | `uff` | 272 | review: merge |
| `Website-Betreiber` | `Websitebetreiber` | 272 | review: merge |
| `Android-Geräte` | `Android-Gerät` | 271 | review: merge |
| `Nichterscheine` | `Nichterscheinen` | 271 | review: merge |
| `teil` | `Teil` | 16,007 | review: merge |
| `Rückgängig` | `rückgängig` | 15,246 | review: merge |
| `geboten` | `bieten` | 11,901 | review: merge |
| `nähern` | `nah` | 7,359 | review: merge |
| `zeit` | `Zeit` | 7,255 | review: merge |
| `Besten` | `Beste` | 7,115 | review: merge |
| `Ebook` | `E-Book` | 981 | review: merge |
| `bild` | `Bild` | 6,167 | review: merge |
| `Laufende` | `laufend` | 5,581 | review: merge |
| `video` | `Video` | 5,513 | review: merge |
| `Outdoor` | `outdoor` | 5,231 | review: merge |
| `empfohlen` | `empfehlen` | 4,568 | review: merge |
| `tag` | `Tag#day` | 4,359 | review: merge |
| `problem` | `Problem` | 4,050 | review: merge |
| `design` | `Design` | 3,673 | review: merge |
| `evtl` | `eventuell` | 1,709 | review: merge |
| `zertifizierte` | `zertifizieren` | 3,070 | review: merge |
| `download` | `Download` | 3,031 | review: merge |
| `desweiteren` | `des Weiteren` | 396 | review: merge |
| `gehalten` | `halten` | 2,800 | review: merge |
| `mensch` | `Mensch` | 2,781 | review: merge |
| `wirkend` | `wirken` | 2,742 | review: merge |
| `wesentlichen` | `wesentlich` | 2,739 | review: merge |
| `berlin` | `Berlin` | 2,732 | review: merge |
| `Tolle` | `toll` | 2,669 | review: merge |
| `Interessante` | `interessant` | 2,601 | review: merge |
| `auto` | `Auto` | 2,587 | review: merge |
| `beschrieben` | `beschreiben` | 2,577 | review: merge |
| `geprüft` | `prüfen` | 2,548 | review: merge |
| `app` | `App` | 2,544 | review: merge |
| `single` | `Single#Masc` | 2,537 | review: merge |
| `Freiwilligen` | `Freiwillige` | 2,528 | review: merge |
| `art` | `Art` | 2,432 | review: merge |
| `wahrsten` | `wahr` | 2,404 | review: merge |
| `Kund` | `Kunde#Masc` | 2,397 | review: merge |
| `Hündin` | `Hund` | 2,380 | review: merge |
| `Private` | `privat` | 2,364 | review: merge |
| `Nähere` | `nah` | 2,324 | review: merge |
| `aufgestellt` | `aufstellen` | 2,301 | review: merge |
| `euro` | `Euro` | 2,287 | review: merge |
| `info` | `Info` | 2,205 | review: merge |
| `welt` | `Welt` | 2,203 | review: merge |
| `bräuchte` | `brauchen` | 2,202 | review: merge |
| `Maschen` | `Masche` | 2,175 | review: merge |
| `gelebt` | `leben` | 2,159 | review: merge |
| `abgebildet` | `abbilden` | 2,155 | review: merge |
| `gold` | `Gold` | 2,136 | review: merge |
| `auftretend` | `auftreten` | 2,135 | review: merge |
| `tag#day` | `Tag#day` | 2,105 | review: merge |
| `Kirschen` | `Kirsche` | 2,023 | review: merge |
| `Verweilen` | `verweilen` | 2,023 | review: merge |
| `Sonnenstrahlen` | `Sonnenstrahl` | 2,014 | review: merge |
| `klick` | `klicken` | 2,005 | review: merge |
| `Zweite` | `zweite` | 1,964 | review: merge |
| `Senden` | `senden` | 1,957 | review: merge |
| `genannt` | `nennen` | 1,942 | review: merge |
| `vorgeheizt` | `vorheizen` | 1,932 | review: merge |
| `foto` | `Foto` | 1,918 | review: merge |
| `ausgestellt` | `ausstellen` | 1,912 | review: merge |
| `angesprochen` | `ansprechen` | 1,910 | review: merge |
| `TeilnehmerInnen` | `Teilnehmer` | 1,908 | review: merge |
| `pflegend` | `pflegen` | 1,862 | review: merge |
| `Boys` | `Boy` | 1,860 | review: merge |
| `team` | `Team` | 1,828 | review: merge |
| `Einfache` | `einfach` | 1,811 | review: merge |
| `Einstellen` | `einstellen` | 1,809 | review: merge |
| `geführt` | `führen` | 1,804 | review: merge |
| `Strahlen` | `Strahl` | 1,800 | review: merge |
| `registriert` | `registrieren` | 1,798 | review: merge |
| `jETZT` | `jetzt` | 1,794 | review: merge |
| `Nachfolgende` | `nachfolgend` | 1,793 | review: merge |
| `service` | `Service` | 1,782 | review: merge |
| `gekennzeichnet` | `kennzeichnen` | 1,760 | review: merge |
| `Englische` | `englisch` | 1,754 | review: merge |
| `größe` | `Größe` | 1,750 | review: merge |
| `tipp` | `Tipp` | 1,742 | review: merge |
| `designt` | `designen` | 1,721 | review: merge |
| `qualität` | `Qualität` | 1,704 | review: merge |
| `aufgebaut` | `aufbauen` | 1,702 | review: merge |
| `aussergewöhnlich` | `außergewöhnlich` | 1,686 | review: merge |
| `spielautomaten` | `Spielautomat` | 1,667 | review: merge |
| `eingebettet` | `einbetten` | 1,665 | review: merge |
| `Implantate` | `Implantat` | 1,664 | review: merge |
| `auge` | `Auge` | 1,660 | review: merge |
| `gekocht` | `kochen` | 1,640 | review: merge |
| `joch` | `Joch` | 1,633 | review: merge |
| `optimiert` | `optimieren` | 1,623 | review: merge |
| `Mir` | `mir` | 1,618 | review: merge |
| `Dir` | `du` | 1,604 | review: merge |
| `verwendet` | `verwenden` | 1,603 | review: merge |
| `Blutgefäße` | `Blutgefäß` | 1,593 | review: merge |
| `schweiz` | `Schweiz` | 1,584 | review: merge |
| `system` | `System` | 1,571 | review: merge |
| `Trage` | `tragen` | 1,551 | review: merge |
| `labels` | `Label` | 1,533 | review: merge |
| `dame` | `Dame` | 1,530 | review: merge |
| `Teste` | `testen` | 1,506 | review: merge |
| `hab` | `haben` | 1,504 | review: merge |
| `ran` | `heran` | 1,498 | review: merge |
| `Schweizerischen` | `schweizerisch` | 1,497 | review: merge |
| `Angeboten` | `anbieten` | 1,495 | review: merge |
| `Installier` | `installieren` | 1,495 | review: merge |
| `Gönne` | `gönnen` | 1,488 | review: merge |
| `Entlang` | `entlang` | 1,487 | review: merge |
| `Wiking` | `Wikinger` | 1,469 | review: merge |
| `hilfe` | `Hilfe` | 1,466 | review: merge |
| `Sowas` | `sowas` | 1,454 | review: merge |
| `Kurz` | `kurz` | 1,444 | review: merge |
| `les` | `Leser` | 1,439 | review: merge |
| `lässt` | `lassen` | 1,436 | review: merge |
| `angefordert` | `anfordern` | 1,415 | review: merge |
| `Aufenthalts` | `Aufenthalt` | 1,406 | review: merge |
| `nICHT` | `nicht` | 1,405 | review: merge |
| `betreut` | `betreuen` | 1,398 | review: merge |
| `gewünscht` | `wünschen` | 1,395 | review: merge |
| `party` | `Party` | 1,395 | review: merge |
| `getragen` | `tragen` | 1,390 | review: merge |
| `gerichtet` | `richten` | 1,387 | review: merge |
| `Den` | `der` | 1,381 | review: merge |
| `Ord` | `Orden` | 1,375 | review: merge |
| `ries` | `Riese` | 1,372 | review: merge |
| `Sessions` | `Session` | 1,370 | review: merge |
| `Welch` | `welcher` | 1,364 | review: merge |
| `moment#Masc` | `Moment` | 1,347 | review: merge |
| `stadt` | `Stadt` | 1,345 | review: merge |
| `zeuge` | `zeugen` | 1,345 | review: merge |
| `mutter#mother` | `Mutter#mother` | 1,334 | review: merge |
| `Smoothies` | `Smoothie` | 1,326 | review: merge |
| `hamburg` | `Hamburg` | 1,325 | review: merge |
| `gehärtet` | `härten` | 1,324 | review: merge |
| `autonome` | `autonom` | 1,287 | review: merge |
| `schliesst` | `schließen` | 1,285 | review: merge |
| `Sieben` | `sieben` | 1,268 | review: merge |
| `funkelnd` | `funkeln` | 1,255 | review: merge |
| `sport` | `Sport` | 1,237 | review: merge |
| `ausgestattet` | `ausstatten` | 1,236 | review: merge |
| `gereinigt` | `reinigen` | 1,235 | review: merge |
| `Pads` | `Pad` | 1,233 | review: merge |
| `achja` | `ach` | 231 | review: merge |
| `Auftragen` | `auftragen` | 1,206 | review: merge |
| `gmbh` | `GmbH` | 1,201 | review: merge |
| `veganen` | `vegan` | 1,160 | review: merge |
| `herr` | `Herr` | 1,159 | review: merge |
| `Handgriffe` | `Handgriff` | 1,156 | review: merge |
| `gelesen` | `lesen` | 1,156 | review: merge |
| `verlängert` | `verlängern` | 1,156 | review: merge |
| `rotierend` | `rotieren` | 1,149 | review: merge |
| `hotel` | `Hotel` | 1,147 | review: merge |
| `zugewiesen` | `zuweisen` | 1,147 | review: merge |
| `Bewegen` | `bewegen` | 1,144 | review: merge |
| `Solche` | `solcher` | 1,142 | review: merge |
| `Ökonomen` | `Ökonom` | 1,139 | review: merge |
| `österreich` | `Österreich` | 1,127 | review: merge |
| `basierend` | `basieren` | 1,126 | review: merge |
| `Heiden` | `Heide` | 1,116 | review: merge |
| `Trainerin` | `Trainer` | 715 | review: merge |
| `Bandes` | `Band` | 1,091 | review: merge |
| `Schätze` | `Schatz` | 1,091 | review: merge |
| `Führende` | `führend` | 1,078 | review: merge |
| `drum` | `darum` | 1,073 | review: merge |
| `zusammengestellt` | `zusammenstellen` | 1,052 | review: merge |
| `eingebunden` | `einbinden` | 1,051 | review: merge |
| `eingearbeitet` | `einarbeiten` | 1,048 | review: merge |
| `aufgedruckt` | `aufdrucken` | 1,034 | review: merge |
| `Ersatzteilen` | `Ersatzteil` | 1,032 | review: merge |
| `aufgelistet` | `auflisten` | 1,028 | review: merge |
| `gleichgesinnt` | `Gleichgesinnte` | 507 | review: merge |
| `produzierend` | `produzieren` | 1,020 | review: merge |
| `Pigmente` | `Pigment` | 1,016 | review: merge |
| `Users` | `User` | 1,016 | review: merge |
| `Benötigen` | `benötigen` | 1,015 | review: merge |
| `Grossen` | `groß` | 1,014 | review: merge |
| `wochen` | `Woche` | 1,013 | review: merge |
| `aussehend` | `aussehen` | 1,012 | review: merge |
| `entworfen` | `entwerfen` | 996 | review: merge |
| `abgesichert` | `absichern` | 991 | review: merge |
| `Bessere` | `gut` | 990 | review: merge |
| `keinster` | `kein` | 986 | review: merge |
| `familie` | `Familie` | 977 | review: merge |
| `platziert` | `platzieren` | 950 | review: merge |
| `kühlend` | `kühlen` | 947 | review: merge |
| `Hole` | `holen` | 938 | review: merge |
| `information` | `Information` | 938 | review: merge |
| `Rutschen` | `Rutsche` | 935 | review: merge |
| `Guid` | `Guide` | 929 | review: merge |
| `abgerufen` | `abrufen` | 926 | review: merge |
| `gesprochen` | `sprechen` | 923 | review: merge |
| `Veröffentlichen` | `veröffentlichen` | 922 | review: merge |
| `Retour` | `Retoure` | 920 | review: merge |
| `sorg` | `sorgen` | 916 | review: merge |
| `gott` | `Gott` | 910 | review: merge |
| `eingerichtet` | `einrichten` | 906 | review: merge |
| `herauszuholen` | `herausholen` | 904 | review: merge |
| `Robben` | `Robbe` | 902 | review: merge |
| `Psychologin` | `Psychologe` | 900 | review: merge |
| `Sauer` | `sauer` | 900 | review: merge |
| `aktiviert` | `aktivieren` | 900 | review: merge |
| `ertönt` | `ertönen` | 900 | review: merge |
| `lies` | `lesen` | 898 | review: merge |
| `denkend` | `denken` | 896 | review: merge |
| `empfunden` | `empfinden` | 895 | review: merge |
| `Lässt` | `lassen` | 889 | review: merge |
| `definiert` | `definieren` | 886 | review: merge |
| `wien` | `Wien` | 886 | review: merge |
| `Kost#mail` | `Kost` | 881 | review: merge |
| `entgangen` | `entgehen` | 881 | review: merge |
| `Acts` | `Act` | 875 | review: merge |
| `Glute` | `Gluten` | 875 | review: merge |
| `klickt` | `klicken` | 871 | review: merge |
| `versandt` | `versenden` | 871 | review: merge |
| `Steuerpflichtiger` | `Steuerpflichtige` | 870 | review: merge |
| `fkk` | `FKK` | 870 | review: merge |
| `längsten` | `lang` | 869 | review: merge |
| `versichert` | `versichern` | 869 | review: merge |
| `sicherheit` | `Sicherheit` | 867 | review: merge |
| `Bewerberin` | `Bewerber` | 865 | review: merge |
| `beunruhigt` | `beunruhigen` | 860 | review: merge |
| `hinterm` | `hinter` | 859 | review: merge |
| `angeordnet` | `anordnen` | 857 | review: merge |
| `Tschechischen` | `tschechisch` | 855 | review: merge |
| `gesteigert` | `steigern` | 841 | review: merge |
| `Guck` | `gucken` | 837 | review: merge |
| `angelegt` | `anlegen` | 830 | review: merge |
| `vereinfacht` | `vereinfachen` | 826 | review: merge |
| `KollegInnen` | `Kollege` | 825 | review: merge |
| `erzwungen` | `erzwingen` | 824 | review: merge |
| `gibts` | `geben` | 821 | review: merge |
| `Referentin` | `Referent` | 515 | review: merge |
| `Weil` | `weil` | 807 | review: merge |
| `Armaturen` | `Armatur` | 796 | review: merge |
| `tv` | `TV` | 793 | review: merge |
| `standard` | `Standard` | 791 | review: merge |
| `Expertinnen` | `Experte` | 788 | review: merge |
| `bank#bank` | `Bank` | 786 | review: merge |
| `Einbinden` | `einbinden` | 782 | review: merge |
| `Patches` | `Patch` | 782 | review: merge |
| `Fragmente` | `Fragment` | 781 | review: merge |
| `Besonderes` | `besondere` | 772 | review: merge |
| `Neu` | `neu` | 768 | review: merge |
| `gelistet` | `listen` | 767 | review: merge |
| `gem` | `gemäß` | 765 | review: merge |
| `sehenswerte` | `sehenswert` | 764 | review: merge |
| `Sportwetten` | `Sportwette` | 760 | review: merge |
| `münchen` | `München` | 758 | review: merge |
| `Gräf` | `Graf` | 657 | review: merge |
| `angebaut` | `anbauen` | 753 | review: merge |
| `hint` | `hintere` | 752 | review: merge |
| `Durchschnittlich` | `durchschnittlich` | 751 | review: merge |
| `Downloaden` | `downloaden` | 749 | review: merge |
| `wahrgenommen` | `wahrnehmen` | 748 | review: merge |
| `angefangen` | `anfangen` | 747 | review: merge |
| `verwoben` | `verweben` | 741 | review: merge |
| `Stories` | `Story` | 740 | review: merge |
| `vorgetragen` | `vortragen` | 739 | review: merge |
| `verarbeitet` | `verarbeiten` | 737 | review: merge |
| `abgetrennt` | `abtrennen` | 735 | review: merge |
| `bITTE` | `bitte` | 734 | review: merge |
| `Unterm` | `unter` | 732 | review: merge |
| `tabletten` | `Tablette` | 731 | review: merge |
| `fertiggestellt` | `fertigstellen` | 726 | review: merge |
| `favorisiert` | `favorisieren` | 723 | review: merge |
| `empfehlenswerte` | `empfehlenswert` | 722 | review: merge |
| `Kulinarische` | `kulinarisch` | 718 | review: merge |
| `mode` | `Mode` | 714 | review: merge |
| `Ornamente` | `Ornament` | 703 | review: merge |
| `bestellt` | `bestellen` | 702 | review: merge |
| `handgefertigte` | `handgefertigt` | 700 | review: merge |
| `Vereines` | `Verein` | 696 | review: merge |
| `isses` | `sein` | 695 | review: merge |
| `Admins` | `Admin` | 691 | review: merge |
| `Gröss` | `Größe` | 686 | review: merge |
| `Koko` | `Kokos` | 686 | review: merge |
| `bau` | `Bau` | 685 | review: merge |
| `Pers` | `Person` | 681 | review: merge |
| `Bugs` | `Bug` | 680 | review: merge |
| `küsst` | `küssen` | 680 | review: merge |
| `Falls` | `falls` | 673 | review: merge |
| `Füg` | `fügen` | 669 | review: merge |
| `Anim` | `Anime` | 668 | review: merge |
| `Steinen` | `Stein` | 668 | review: merge |
| `eingezahlt` | `einzahlen` | 666 | review: merge |
| `cleveren` | `clever` | 664 | review: merge |
| `abgesetzt` | `absetzen` | 662 | review: merge |
| `Vorpommer` | `Vorpommern` | 659 | review: merge |
| `umgebaut` | `umbauen` | 659 | review: merge |
| `wint` | `Winter` | 659 | review: merge |
| `premium` | `Premium` | 658 | review: merge |
| `gefaltet` | `falten` | 657 | review: merge |
| `schwimmend` | `schwimmen` | 655 | review: merge |
| `angewendet` | `anwenden` | 654 | review: merge |
| `fortgesetzt` | `fortsetzen` | 654 | review: merge |
| `Erwache` | `erwachen` | 652 | review: merge |
| `BürgerInnen` | `Bürger` | 650 | review: merge |
| `eingeschlossen` | `einschließen` | 648 | review: merge |
| `Fügen` | `fügen` | 647 | review: merge |
| `frankfurt` | `Frankfurt` | 645 | review: merge |
| `Zehnte` | `zehnte` | 640 | review: merge |
| `Fütter` | `füttern` | 639 | review: merge |
| `Sünd` | `Sünde` | 451 | review: merge |
| `Geniessen` | `genießen` | 635 | review: merge |
| `Remi` | `Remis` | 634 | review: merge |
| `karte` | `Karte` | 634 | review: merge |
| `Verarbeite` | `verarbeiten` | 632 | review: merge |
| `tube` | `Tube` | 630 | review: merge |
| `Creat` | `Kreatin` | 627 | review: merge |
| `Orde` | `Orden` | 627 | review: merge |
| `Mittleren` | `mittlere` | 620 | review: merge |
| `gefettet` | `fetten` | 618 | review: merge |
| `geschätzt` | `schätzen` | 618 | review: merge |
| `vorgelegt` | `vorlegen` | 616 | review: merge |
| `recherchierte` | `recherchieren` | 615 | review: merge |
| `entwickelnd` | `entwickeln` | 614 | review: merge |
| `kann` | `können` | 614 | review: merge |
| `Biot` | `Biotin` | 613 | review: merge |
| `Cops` | `Cop` | 611 | review: merge |
| `Nachsehe` | `Nachsehen` | 610 | review: merge |
| `festgestellt` | `feststellen` | 610 | review: merge |
| `gemalt` | `malen` | 608 | review: merge |
| `mindest` | `mindeste` | 196 | review: merge |
| `üBER` | `über` | 607 | review: merge |
| `pi` | `Pi` | 605 | review: merge |
| `uni` | `Uni` | 601 | review: merge |
| `Kontrollieren` | `kontrollieren` | 599 | review: merge |
| `nas` | `Nase` | 593 | review: merge |
| `öl` | `Öl` | 593 | review: merge |
| `Besuche` | `Besuch` | 591 | review: merge |
| `altbekannten` | `altbekannt` | 591 | review: merge |
| `Expertin` | `Experte` | 301 | review: merge |
| `ergattert` | `ergattern` | 589 | review: merge |
| `geschmückt` | `schmücken` | 588 | review: merge |
| `spazierengehen` | `spazieren gehen` | 156 | review: merge |
| `gefeiert` | `feiern` | 587 | review: merge |
| `gesteuert` | `steuern` | 587 | review: merge |
| `Workouts` | `Workout` | 586 | review: merge |
| `abschliessend` | `abschließend` | 586 | review: merge |
| `star` | `Star` | 585 | review: merge |
| `KünstlerInnen` | `Künstler` | 584 | review: merge |
| `Vorlieb` | `Vorliebe` | 584 | review: merge |
| `Waden` | `Wade` | 583 | review: merge |
| `Bestimme` | `bestimmen` | 578 | review: merge |
| `Statute` | `Statut` | 578 | review: merge |
| `MigrantInnen` | `Migrant` | 576 | review: merge |
| `Willens` | `Wille` | 573 | review: merge |
| `Zumeist` | `zumeist` | 573 | review: merge |
| `zeiten` | `Zeit` | 573 | review: merge |
| `verifiziert` | `verifizieren` | 567 | review: merge |
| `gewebt` | `weben` | 566 | review: merge |
| `Mütz` | `Mütze` | 565 | review: merge |
| `plazieren` | `platzieren` | 565 | review: merge |
| `drehend` | `drehen` | 563 | review: merge |
| `eingeladen` | `einladen` | 563 | review: merge |
| `Organisiere` | `organisieren` | 562 | review: merge |
| `Befolgen` | `befolgen` | 558 | review: merge |
| `Feministin` | `Feminist` | 557 | review: merge |
| `Kaffe` | `Kaffee` | 556 | review: merge |
| `brillante` | `brillant` | 555 | review: merge |
| `Nachher` | `nachher` | 549 | review: merge |
| `Bieten` | `bieten` | 548 | review: merge |
| `Kassenärztlichen` | `kassenärztlich` | 543 | review: merge |
| `Vorwärts` | `vorwärts` | 543 | review: merge |
| `Zieh` | `ziehen` | 541 | review: merge |
| `maschine` | `Maschine` | 541 | review: merge |
| `ummantelt` | `ummanteln` | 541 | review: merge |
| `hau` | `hauen` | 538 | review: merge |
| `inhalt` | `Inhalt` | 537 | review: merge |
| `eingestuft` | `einstufen` | 536 | review: merge |
| `Edel` | `edel` | 534 | review: merge |
| `bogenschießen` | `Bogenschießen` | 534 | review: merge |
| `brillanten` | `brillant` | 534 | review: merge |
| `LeserInnen` | `Leser` | 533 | review: merge |
| `dau` | `Dauer` | 533 | review: merge |
| `zug` | `Zug` | 533 | review: merge |
| `Doktoranden` | `Doktorand` | 531 | review: merge |
| `Graue` | `Grauen` | 531 | review: merge |
| `grill` | `Grill` | 530 | review: merge |
| `Betriebsräte` | `Betriebsrat` | 529 | review: merge |
| `imprägniert` | `imprägnieren` | 529 | review: merge |
| `Zubereite` | `zubereiten` | 528 | review: merge |
| `graviert` | `gravieren` | 525 | review: merge |
| `gerösteten` | `rösten` | 524 | review: merge |
| `usa` | `USA` | 522 | review: merge |
| `Unweit` | `unweit` | 521 | review: merge |
| `Stutz` | `Stutzen` | 519 | review: merge |
| `stuttgart` | `Stuttgart` | 519 | review: merge |
| `brust` | `Brust` | 518 | review: merge |
| `nchsten` | `nächst` | 517 | review: merge |
| `kick` | `Kick` | 516 | review: merge |
| `Verlieben` | `verlieben` | 515 | review: merge |
| `Zweimal` | `zweimal` | 515 | review: merge |
| `eingedeckt` | `eindecken` | 515 | review: merge |
| `handgemachte` | `handgemacht` | 514 | review: merge |
| `leipzig` | `Leipzig` | 513 | review: merge |
| `zurücksende` | `zurücksenden` | 513 | review: merge |
| `Bremsscheiben` | `Bremsscheibe` | 512 | review: merge |
| `wohlfühl` | `wohlfühlen` | 512 | review: merge |
| `angefasst` | `anfassen` | 511 | review: merge |
| `software` | `Software` | 511 | review: merge |
| `deutschlandweiten` | `deutschlandweit` | 510 | review: merge |
| `Hiervon` | `hiervon` | 509 | review: merge |
| `angemeldet` | `anmelden` | 509 | review: merge |
| `geändert` | `ändern` | 509 | review: merge |
| `schlafend` | `schlafen` | 509 | review: merge |
| `Rüschen` | `Rüsche` | 506 | review: merge |
| `Arbeitsverhältnisse` | `Arbeitsverhältnis` | 504 | review: merge |
| `Radwegen` | `Radweg` | 503 | review: merge |
| `Sakramente` | `Sakrament` | 501 | review: merge |
| `community` | `Community` | 501 | review: merge |
| `heisse` | `heiß` | 501 | review: merge |
| `Nomaden` | `Nomade` | 500 | review: merge |
| `sauna` | `Sauna` | 500 | review: merge |
| `gemauert` | `mauern` | 499 | review: merge |
| `hauptsach` | `Hauptsache` | 499 | review: merge |
| `Lackieren` | `lackieren` | 498 | review: merge |
| `ausgeschaltet` | `ausschalten` | 498 | review: merge |
| `Wählerin` | `Wähler` | 497 | review: merge |
| `Landen` | `landen` | 496 | review: merge |
| `Tannine` | `Tannin` | 496 | review: merge |
| `beruhend` | `beruhen` | 495 | review: merge |
| `liegend` | `liegen` | 493 | review: merge |
| `Cannabinoide` | `Cannabinoid` | 491 | review: merge |
| `Großes` | `groß` | 491 | review: merge |
| `apr` | `April` | 489 | review: merge |
| `Addons` | `Add-on` | 487 | review: merge |
| `Bedürftiger` | `Bedürftige` | 487 | review: merge |
| `Hier` | `hierin` | 486 | review: merge |
| `Kameradin` | `Kamerad` | 486 | review: merge |
| `Oberfrank` | `Oberfranken` | 484 | review: merge |
| `Außerirdischen` | `Außerirdische` | 481 | review: merge |
| `anonymisierter` | `anonymisieren` | 481 | review: merge |
| `äusseren` | `äußere` | 481 | review: merge |
| `gelöscht` | `löschen` | 479 | review: merge |
| `Tops` | `Top` | 478 | review: merge |
| `Herstelle` | `herstellen` | 477 | review: merge |
| `Schwierigkeitsgraden` | `Schwierigkeitsgrad` | 477 | review: merge |
| `genäht` | `nähen` | 477 | review: merge |
| `Kniebeugen` | `Kniebeuge` | 476 | review: merge |
| `Sitzbänke` | `Sitzbank` | 476 | review: merge |
| `beulen` | `Beule` | 476 | review: merge |
| `erwartet` | `erwarten` | 476 | review: merge |
| `AutorInnen` | `Autor` | 475 | review: merge |
| `Sonnenblumen` | `Sonnenblume` | 474 | review: merge |
| `vegane` | `vegan` | 474 | review: merge |
| `Aquarien` | `Aquarium` | 472 | review: merge |
| `Fränkischen` | `fränkisch` | 472 | review: merge |
| `benutzerdefinierten` | `benutzerdefiniert` | 471 | review: merge |
| `verteilt` | `verteilen` | 471 | review: merge |
| `vorgeformt` | `vorformen` | 471 | review: merge |
| `überlebend` | `überleben` | 471 | review: merge |
| `inn` | `inner` | 469 | review: merge |
| `Präsente` | `Präsent` | 468 | review: merge |
| `eingetreten` | `eintreten` | 468 | review: merge |
| `Irgendetwas` | `irgendetwas` | 467 | review: merge |
| `Orks` | `Ork` | 467 | review: merge |
| `Spiral` | `Spirale` | 465 | review: merge |
| `abzieh` | `abziehen` | 464 | review: merge |
| `gäbe` | `geben` | 464 | review: merge |
| `hinweise` | `hinweisen` | 464 | review: merge |
| `überrascht` | `überraschen` | 464 | review: merge |
| `Empfehlen` | `empfehlen` | 463 | review: merge |
| `Verschulde` | `Verschulden` | 463 | review: merge |
| `homepage` | `Homepage` | 462 | review: merge |
| `Brau` | `brauen` | 461 | review: merge |
| `gestrickt` | `stricken` | 460 | review: merge |
| `Fern` | `fern` | 459 | review: merge |
| `Norddeutscher` | `norddeutsch` | 459 | review: merge |
| `Schlimm` | `schlimm` | 459 | review: merge |
| `whren` | `während` | 458 | review: merge |
| `gerundet` | `runden` | 457 | review: merge |
| `niederösterreich` | `Niederösterreich` | 457 | review: merge |
| `Betriebswirtschaftliche` | `betriebswirtschaftlich` | 456 | review: merge |
| `beieinand` | `beieinander` | 456 | review: merge |
| `bildschirmen` | `Bildschirm` | 456 | review: merge |
| `Photographie` | `Fotografie` | 455 | review: merge |
| `Vergrößern` | `vergrößern` | 455 | review: merge |
| `bremen` | `Bremen` | 455 | review: merge |
| `tick` | `ticken` | 455 | review: merge |
| `behandelt` | `behandeln` | 454 | review: merge |
| `hervorgehoben` | `hervorheben` | 454 | review: merge |
| `Travers` | `Traverse` | 452 | review: merge |
| `heut` | `heute` | 451 | review: merge |
| `Flecht` | `Flechte` | 450 | review: merge |
| `weitergereicht` | `weiterreichen` | 450 | review: merge |
| `Springe` | `springen` | 449 | review: merge |
| `Niemand` | `niemand` | 446 | review: merge |
| `Freaks` | `Freak` | 445 | review: merge |
| `Politikerin` | `Politiker` | 445 | review: merge |
| `europa` | `Europa` | 443 | review: merge |
| `print` | `Print` | 443 | review: merge |
| `Bemerkenswerte` | `bemerkenswert` | 442 | review: merge |
| `bayern` | `Bayern` | 442 | review: merge |
| `stand` | `Stand` | 439 | review: merge |
| `Griechischen` | `Griechisch` | 438 | review: merge |
| `Keinesfalls` | `keinesfalls` | 437 | review: merge |
| `epaper` | `E-Paper` | 437 | review: merge |
| `Faszien` | `Faszie` | 435 | review: merge |
| `vorangestellt` | `voranstellen` | 435 | review: merge |
| `brigen` | `übrig` | 434 | review: merge |
| `zeitsparen` | `zeitsparend` | 434 | review: merge |
| `Beamt` | `Beamte` | 432 | review: merge |
| `ExpertInnen` | `Experte` | 430 | review: merge |
| `Portfolios` | `Portfolio` | 429 | review: merge |
| `Leitfäden` | `Leitfaden` | 428 | review: merge |
| `VertreterInnen` | `Vertreter` | 428 | review: merge |
| `eingraviert` | `eingravieren` | 428 | review: merge |
| `vorgehalten` | `vorhalten` | 428 | review: merge |
| `Farbpigmente` | `Farbpigment` | 427 | review: merge |
| `erklärend` | `erklären` | 427 | review: merge |
| `zugesichert` | `zusichern` | 427 | review: merge |
| `älterwerden` | `Älterwerden` | 426 | review: merge |
| `Cowboys` | `Cowboy` | 425 | review: merge |
| `Labels` | `Label` | 425 | review: merge |
| `Abschicken` | `abschicken` | 424 | review: merge |
| `Naß` | `nass` | 424 | review: merge |
| `unkomplizierter` | `unkompliziert` | 424 | review: merge |
| `Überlegen` | `überlegen` | 424 | review: merge |
| `Eintragen` | `eintragen` | 422 | review: merge |
| `Challenges` | `Challenge` | 421 | review: merge |
| `miese` | `mies` | 421 | review: merge |
| `Andenk` | `Andenken` | 420 | review: merge |
| `Bleiche` | `bleichen` | 420 | review: merge |
| `Kreat` | `Kreatin` | 420 | review: merge |
| `energieeffizienten` | `energieeffizient` | 420 | review: merge |
| `hABEN` | `haben` | 420 | review: merge |
| `Berühren` | `berühren` | 419 | review: merge |
| `durchatme` | `durchatmen` | 419 | review: merge |
| `meng` | `Menge` | 419 | review: merge |
| `Jag` | `jagen` | 418 | review: merge |
| `Memoire` | `Memoiren` | 417 | review: merge |
| `Untot` | `Untote` | 417 | review: merge |
| `alm` | `Alm` | 417 | review: merge |
| `Haben` | `haben` | 416 | review: merge |
| `Monatlich` | `monatlich` | 416 | review: merge |
| `Protagonistin` | `Protagonist` | 416 | review: merge |
| `netzteil` | `Netzteil` | 416 | review: merge |
| `Turnerin` | `Turner` | 415 | review: merge |
| `image` | `Image` | 415 | review: merge |
| `list` | `List` | 412 | review: merge |
| `äussert` | `äußern` | 411 | review: merge |
| `illustriert` | `illustrieren` | 410 | review: merge |
| `Handen` | `Hand` | 406 | review: merge |
| `Identitär` | `identitär` | 406 | review: merge |
| `Löt` | `löten` | 405 | review: merge |
| `Scripts` | `Skript` | 405 | review: merge |
| `violette` | `violett` | 404 | review: merge |
| `Klar` | `klar` | 403 | review: merge |
| `Zahnimplantate` | `Zahnimplantat` | 403 | review: merge |
| `fuß` | `Fuß` | 403 | review: merge |
| `gin` | `Gin` | 403 | review: merge |
| `vat` | `Vater` | 401 | review: merge |
| `designe` | `designen` | 400 | review: merge |
| `laufenden` | `laufend` | 400 | review: merge |
| `chip` | `Chip` | 399 | review: merge |
| `selbstbestimmte` | `selbstbestimmt` | 399 | review: merge |
| `tra` | `traden` | 398 | review: merge |
| `aufgetragen` | `auftragen` | 394 | review: merge |
| `Stengel` | `Stängel` | 393 | review: merge |
| `Zertifizierter` | `zertifizieren` | 393 | review: merge |
| `Eindringlinge` | `Eindringling` | 392 | review: merge |
| `Monatsraten` | `Monatsrate` | 392 | review: merge |
| `Schweiße` | `schweißen` | 392 | review: merge |
| `geäussert` | `äußern` | 392 | review: merge |
| `Tippe` | `tippen` | 391 | review: merge |
| `Beobachte` | `beobachten` | 390 | review: merge |
| `Löse` | `lösen` | 390 | review: merge |
| `hinweis` | `Hinweis` | 390 | review: merge |
| `Benötig` | `benötigen` | 389 | review: merge |
| `haferflocken` | `Haferflocken` | 389 | review: merge |
| `Email` | `E-Mail` | 388 | review: merge |
| `Monarchen` | `Monarch` | 388 | review: merge |
| `Charg` | `Charge` | 387 | review: merge |
| `Beschleunigen` | `beschleunigen` | 385 | review: merge |
| `Halbfinal` | `Halbfinale` | 385 | review: merge |
| `blas` | `blasen` | 384 | review: merge |
| `Druckknöpfe` | `Druckknopf` | 383 | review: merge |
| `contra` | `kontra` | 383 | review: merge |
| `bank` | `Bank` | 382 | review: merge |
| `zähneputzen` | `Zähneputzen` | 382 | review: merge |
| `Einlöse` | `einlösen` | 380 | review: merge |
| `spin` | `Spin` | 380 | review: merge |
| `Achte` | `achte` | 378 | review: merge |
| `Berechne` | `berechnen` | 378 | review: merge |
| `Erhöhen` | `erhöhen` | 378 | review: merge |
| `Pinienkerne` | `Pinienkern` | 376 | review: merge |
| `Verschiebe` | `verschieben` | 375 | review: merge |
| `Äusserung` | `Äußerung` | 375 | review: merge |
| `genauesten` | `genau` | 374 | review: merge |
| `wohlwollen` | `wohlwollend` | 374 | review: merge |
| `FreundInnen` | `Freund` | 373 | review: merge |
| `Erkunde` | `erkunden` | 371 | review: merge |
| `BesucherInnen` | `Besucher` | 370 | review: merge |
| `Christin` | `Christ` | 370 | review: merge |
| `Verschenke` | `verschenken` | 370 | review: merge |
| `Ärmste` | `arm` | 370 | review: merge |
| `Nunmehr` | `nunmehr` | 367 | review: merge |
| `Warme` | `warm` | 367 | review: merge |
| `verbot` | `Verbot` | 367 | review: merge |
| `Genaueres` | `genau` | 366 | review: merge |
| `Richterin` | `Richter` | 365 | review: merge |
| `aufgeklärten` | `aufgeklärt` | 365 | review: merge |
| `lehr` | `Lehre` | 365 | review: merge |
| `Viecher` | `Viech` | 364 | review: merge |
| `potentiellen` | `potentiell` | 364 | review: merge |
| `Brit` | `Brite` | 363 | review: merge |
| `Nachrüste` | `nachrüsten` | 363 | review: merge |
| `Unkomplizierte` | `unkompliziert` | 363 | review: merge |
| `Bettwar` | `Bettwaren` | 362 | review: merge |
| `Erstere` | `erstere` | 362 | review: merge |
| `Ideale` | `Ideal` | 362 | review: merge |
| `Medizinisch` | `medizinisch` | 362 | review: merge |
| `Vatikanische` | `vatikanisch` | 362 | review: merge |
| `Limonaden` | `Limonade` | 361 | review: merge |
| `Studiere` | `studieren` | 361 | review: merge |
| `gest` | `sterben` | 361 | review: merge |
| `spiegel` | `Spiegel` | 361 | review: merge |
| `Skripts` | `Skript` | 360 | review: merge |
| `Festlege` | `festlegen` | 359 | review: merge |
| `lieferzeit` | `Lieferzeit` | 359 | review: merge |
| `Maron` | `Marone` | 358 | review: merge |
| `autor` | `Autor` | 358 | review: merge |
| `scha` | `Schaden` | 358 | review: merge |
| `Vielfach` | `vielfach` | 357 | review: merge |
| `clip` | `Clip` | 357 | review: merge |
| `dresden` | `Dresden` | 356 | review: merge |
| `grin` | `grinsen` | 356 | review: merge |
| `Begleit` | `begleiten` | 355 | review: merge |
| `Schreib` | `schreiben` | 355 | review: merge |
| `Trolleys` | `Trolley` | 354 | review: merge |
| `Vertreten` | `vertreten` | 354 | review: merge |
| `Jüngst` | `jüngst` | 353 | review: merge |
| `probleme` | `Problem` | 353 | review: merge |
| `waffen` | `Waffe` | 353 | review: merge |
| `tool` | `Tool` | 352 | review: merge |
| `nachbar` | `Nachbar` | 351 | review: merge |
| `Lorbeere` | `Lorbeer` | 350 | review: merge |
| `Breitengraden` | `Breitengrad` | 349 | review: merge |
| `Durchatme` | `durchatmen` | 347 | review: merge |
| `Preislich` | `preislich` | 347 | review: merge |
| `Protests` | `Protest` | 347 | review: merge |
| `einsteig` | `Einsteiger` | 347 | review: merge |
| `gekleidet` | `kleiden` | 347 | review: merge |
| `Bytes` | `Byte` | 346 | review: merge |
| `Mobiltelefone` | `Mobiltelefon` | 346 | review: merge |
| `insb` | `insbesondere` | 346 | review: merge |
| `schliesse` | `schließen` | 345 | review: merge |
| `Kundenwünschen` | `Kundenwunsch` | 343 | review: merge |
| `Rezepturen` | `Rezeptur` | 343 | review: merge |
| `rezepte` | `Rezept` | 343 | review: merge |
| `folgenden` | `folgend` | 342 | review: merge |
| `Göttlichen` | `göttlich` | 341 | review: merge |
| `Möhr` | `Möhre` | 341 | review: merge |
| `Nock` | `Nocken` | 341 | review: merge |
| `Scripte` | `Skript` | 339 | review: merge |
| `Mdchen` | `Mädchen` | 338 | review: merge |
| `chill` | `chillen` | 338 | review: merge |
| `düsseldorf` | `Düsseldorf` | 338 | review: merge |
| `restaurierte` | `restaurieren` | 338 | review: merge |
| `ArbeitnehmerInnen` | `Arbeitnehmer` | 337 | review: merge |
| `Sozialpädagogin` | `Sozialpädagoge` | 337 | review: merge |
| `suchend` | `suchen` | 337 | review: merge |
| `Reißverschlüsse` | `Reißverschluss` | 336 | review: merge |
| `Stellv` | `stellvertretend` | 336 | review: merge |
| `Steueroasen` | `Steueroase` | 336 | review: merge |
| `Ueber` | `über` | 336 | review: merge |
| `begabte` | `begabt` | 336 | review: merge |
| `wENN` | `wenn` | 336 | review: merge |
| `befestigt` | `befestigen` | 335 | review: merge |
| `geschält` | `schälen` | 335 | review: merge |
| `Mutig` | `mutig` | 334 | review: merge |
| `Urteile` | `Urteil` | 334 | review: merge |
| `zünde` | `zünden` | 334 | review: merge |
| `becken` | `Becken` | 333 | review: merge |
| `immobilie` | `Immobilie` | 333 | review: merge |
| `spaet` | `spät` | 333 | review: merge |
| `unterstützt` | `unterstützen` | 333 | review: merge |
| `Leaks` | `Leak` | 332 | review: merge |
| `Hochdeutschen` | `Hochdeutsch` | 331 | review: merge |
| `süssen` | `süßen` | 331 | review: merge |
| `Erforschen` | `erforschen` | 330 | review: merge |
| `heruntergeladenen` | `herunterladen` | 329 | review: merge |
| `Fließe` | `fließen` | 328 | review: merge |
| `adapt` | `Adapter` | 328 | review: merge |
| `gruß` | `Gruß` | 328 | review: merge |
| `wär` | `sein` | 328 | review: merge |
| `knnten` | `können` | 327 | review: merge |
| `Euron` | `Euro` | 326 | review: merge |
| `vorgesehen` | `vorsehen` | 326 | review: merge |
| `Schieße` | `schießen` | 325 | review: merge |
| `spielregeln` | `Spielregel` | 325 | review: merge |
| `zukunftssichere` | `zukunftssicher` | 325 | review: merge |
| `Abbrechen` | `abbrechen` | 324 | review: merge |
| `Schler` | `Schüler` | 324 | review: merge |
| `Trocken` | `trocken` | 324 | review: merge |
| `abzeichnend` | `abzeichnen` | 324 | review: merge |
| `nerv` | `Nerv` | 324 | review: merge |
| `track` | `Track` | 324 | review: merge |
| `Bundesrät` | `Bundesrat` | 323 | review: merge |
| `busen` | `Busen` | 323 | review: merge |
| `gescheitert` | `scheitern` | 323 | review: merge |
| `märz` | `März` | 323 | review: merge |
| `aufgenommen` | `aufnehmen` | 322 | review: merge |
| `fassend` | `fassen` | 322 | review: merge |
| `hannover` | `Hannover` | 322 | review: merge |
| `rollend` | `rollen` | 322 | review: merge |
| `smartphone` | `Smartphone` | 322 | review: merge |
| `soviele` | `viel` | 322 | review: merge |
| `Eiskönig` | `Eiskönigin` | 321 | review: merge |
| `Renovieren` | `renovieren` | 321 | review: merge |
| `Verweil` | `verweilen` | 321 | review: merge |
| `garantie` | `Garantie` | 321 | review: merge |
| `Agieren` | `agieren` | 320 | review: merge |
| `Beenden` | `beenden` | 320 | review: merge |
| `Unterhalb` | `unterhalb` | 320 | review: merge |
| `berliner` | `Berliner` | 320 | review: merge |
| `innehat` | `innehaben` | 320 | review: merge |
| `Werbe` | `werben` | 319 | review: merge |
| `flow` | `Flow` | 319 | review: merge |
| `getestet` | `testen` | 319 | review: merge |
| `karge` | `karg` | 319 | review: merge |
| `volk` | `Volk` | 319 | review: merge |
| `Würz` | `würzen` | 318 | review: merge |
| `audio` | `Audio` | 318 | review: merge |
| `listet` | `listen` | 318 | review: merge |
| `Spielerin` | `Spieler` | 317 | review: merge |
| `Authentisch` | `authentisch` | 316 | review: merge |
| `Diabetikern` | `Diabetiker` | 316 | review: merge |
| `werkstücken` | `Werkstück` | 316 | review: merge |
| `Ebooks` | `E-Book` | 315 | review: merge |
| `lebens` | `Leben` | 315 | review: merge |
| `praxisorientierten` | `praxisorientiert` | 315 | review: merge |
| `spt` | `spät` | 315 | review: merge |
| `Schwed` | `Schwede` | 314 | review: merge |
| `cremigen` | `cremig` | 314 | review: merge |
| `ermäßigten` | `ermäßigen` | 313 | review: merge |
| `Aggregate` | `Aggregat` | 312 | review: merge |
| `mass` | `Maß` | 312 | review: merge |
| `student` | `Student` | 312 | review: merge |
| `überleg` | `überlegen` | 312 | review: merge |
| `activ` | `aktiv` | 311 | review: merge |
| `schmeiß` | `schmeißen` | 244 | review: merge |
| `Blumensträuße` | `Blumenstrauß` | 310 | review: merge |
| `Vermeiden` | `vermeiden` | 310 | review: merge |
| `schiefen` | `schief` | 310 | review: merge |
| `strom` | `Strom` | 310 | review: merge |
| `Staatlichen` | `staatlich` | 309 | review: merge |
| `StudentInnen` | `Student` | 309 | review: merge |
| `Tumore` | `Tumor` | 309 | review: merge |
| `begabten` | `begabt` | 309 | review: merge |
| `energieeffiziente` | `energieeffizient` | 309 | review: merge |
| `Freigebe` | `freigeben` | 308 | review: merge |
| `Laschen` | `Lasche` | 308 | review: merge |
| `anwendungsbereich` | `Anwendungsbereich` | 308 | review: merge |
| `ernstzunehmen` | `ernstzunehmend` | 308 | review: merge |
| `karst` | `Karst` | 308 | review: merge |
| `Erklären` | `erklären` | 307 | review: merge |
| `Muskelkrämpfe` | `Muskelkrampf` | 307 | review: merge |
| `Schwärmen` | `schwärmen` | 307 | review: merge |
| `auswärtsspielen` | `Auswärtsspiel` | 307 | review: merge |
| `wind` | `Wind` | 307 | review: merge |
| `Glücklichen` | `glücklich` | 306 | review: merge |
| `Konfigurieren` | `konfigurieren` | 306 | review: merge |
| `Leiten` | `leiten` | 306 | review: merge |
| `steck` | `stecken` | 306 | review: merge |
| `Erbin` | `Erbe` | 305 | review: merge |
| `Lebensläufe` | `Lebenslauf` | 305 | review: merge |
| `Sonnenuntergäng` | `Sonnenuntergang` | 305 | review: merge |
| `Loops` | `Loop` | 304 | review: merge |
| `Hinterfrag` | `hinterfragen` | 303 | review: merge |
| `Konfirmanden` | `Konfirmand` | 302 | review: merge |
| `Selbiges` | `selbig` | 302 | review: merge |
| `mittelständig` | `mittelständisch` | 302 | review: merge |
| `sexualisierter` | `sexualisieren` | 302 | review: merge |
| `Batz` | `Batzen` | 301 | review: merge |
| `Beruflich` | `beruflich` | 301 | review: merge |
| `cach` | `Cache` | 301 | review: merge |
| `chatt` | `chatten` | 301 | review: merge |
| `einsatzbereich` | `Einsatzbereich` | 301 | review: merge |
| `montage` | `Montage` | 301 | review: merge |
| `performance` | `Performance` | 301 | review: merge |
| `themen` | `Thema` | 301 | review: merge |
| `unbehandelte` | `unbehandelt` | 301 | review: merge |
| `Ignoriere` | `ignorieren` | 300 | review: merge |
| `Rechtlich` | `rechtlich` | 300 | review: merge |
| `Ulcus` | `Ulkus` | 300 | review: merge |
| `provisionsfreien` | `provisionsfrei` | 300 | review: merge |
| `rechte` | `recht` | 300 | review: merge |
| `spruch` | `Spruch` | 300 | review: merge |
| `anlage` | `Anlage` | 299 | review: merge |
| `Gespanne` | `Gespann` | 298 | review: merge |
| `Gesuchte` | `suchen` | 298 | review: merge |
| `PolitikerInnen` | `Politiker` | 298 | review: merge |
| `eindruck` | `Eindruck` | 298 | review: merge |
| `mann` | `Mann` | 298 | review: merge |
| `trend` | `Trend` | 298 | review: merge |
| `altersbedingte` | `altersbedingt` | 297 | review: merge |
| `heruntergeladene` | `herunterladen` | 297 | review: merge |
| `Maisch` | `Maische` | 296 | review: merge |
| `Palliative` | `palliativ` | 296 | review: merge |
| `Supplemente` | `Supplement` | 296 | review: merge |
| `sexkontakt` | `Sexkontakt` | 296 | review: merge |
| `Betrieblichen` | `betrieblich` | 295 | review: merge |
| `Pastinaken` | `Pastinake` | 295 | review: merge |
| `Werbespots` | `Werbespot` | 295 | review: merge |
| `brünette` | `brünett` | 295 | review: merge |
| `smiley` | `Smiley` | 294 | review: merge |
| `Tabletts` | `Tablett` | 293 | review: merge |
| `grüsse` | `Gruß` | 293 | review: merge |
| `Beobachten` | `beobachten` | 292 | review: merge |
| `Preisleistungsverhältnis` | `Preis-Leistungs-Verhältnis` | 292 | review: merge |
| `saniert` | `sanieren` | 292 | review: merge |
| `Vorbehaltlich` | `vorbehaltlich` | 291 | review: merge |
| `dreie` | `drei` | 291 | review: merge |
| `mün` | `münden` | 291 | review: merge |
| `vernickelt` | `vernickeln` | 291 | review: merge |
| `Generieren` | `generieren` | 290 | review: merge |
| `Vorstell` | `vorstellen` | 289 | review: merge |
| `ass` | `Ass` | 289 | review: merge |
| `Erfas` | `erfassen` | 288 | review: merge |
| `Patriarchen` | `Patriarch` | 288 | review: merge |
| `atlas` | `Atlas` | 288 | review: merge |
| `gekonnten` | `gekonnt` | 288 | review: merge |
| `patienten` | `Patient` | 288 | review: merge |
| `studie` | `Studie` | 288 | review: merge |
| `gleichgroß` | `groß` | 287 | review: merge |
| `öffnungszeiten` | `Öffnungszeit` | 287 | review: merge |
| `Sedimente` | `Sediment` | 286 | review: merge |
| `gegend` | `Gegend` | 286 | review: merge |
| `händen` | `Hand` | 286 | review: merge |
| `wirtschaft` | `Wirtschaft` | 286 | review: merge |
| `Genaue` | `genau` | 285 | review: merge |
| `Lichtstrahlen` | `Lichtstrahl` | 285 | review: merge |
| `Stundenlang` | `stundenlang` | 285 | review: merge |
| `Versandfertig` | `versandfertig` | 285 | review: merge |
| `frankreich` | `Frankreich` | 285 | review: merge |
| `zock` | `zocken` | 285 | review: merge |
| `ErzieherInnen` | `Erzieher` | 284 | review: merge |
| `golf` | `Golf` | 284 | review: merge |
| `sache` | `Sache` | 284 | review: merge |
| `zielgerichteter` | `zielgerichtet` | 284 | review: merge |
| `Grünen` | `Grüne` | 283 | review: merge |
| `Templates` | `Template` | 283 | review: merge |
| `Theologischen` | `theologisch` | 283 | review: merge |
| `Aufstoße` | `aufstoßen` | 282 | review: merge |
| `Handyhüllen` | `Handyhülle` | 282 | review: merge |
| `Näher` | `Näherin` | 282 | review: merge |
| `Vererbe` | `vererben` | 282 | review: merge |
| `bedingung` | `Bedingung` | 282 | review: merge |
| `identität` | `Identität` | 282 | review: merge |
| `project` | `Projekt` | 282 | review: merge |
| `sand` | `Sand` | 282 | review: merge |
| `tablet` | `Tablet` | 282 | review: merge |
| `umfassten` | `umfassen` | 282 | review: merge |
| `Hach` | `hach` | 281 | review: merge |
| `beat` | `Beat` | 281 | review: merge |
| `leistungen` | `Leistung` | 281 | review: merge |
| `mission` | `Mission` | 281 | review: merge |
| `wlan` | `WLAN` | 281 | review: merge |
| `geilsten` | `geil` | 280 | review: merge |
| `landbasierten` | `landbasiert` | 280 | review: merge |
| `stücke` | `Stück` | 280 | review: merge |
| `Euros` | `Euro` | 279 | review: merge |
| `Schiele` | `schielen` | 279 | review: merge |
| `arena` | `Arena` | 279 | review: merge |
| `figur` | `Figur` | 279 | review: merge |
| `wahnsinn` | `Wahnsinn` | 279 | review: merge |
| `äusserlich` | `äußerlich` | 279 | review: merge |
| `Gesetzlichen` | `gesetzlich` | 278 | review: merge |
| `Kunstdrucke` | `Kunstdruck` | 278 | review: merge |
| `Persönlichen` | `persönlich` | 278 | review: merge |
| `Pharaonen` | `Pharao` | 278 | review: merge |
| `Schmuckstücken` | `Schmuckstück` | 276 | review: merge |
| `Halog` | `Halogen` | 275 | review: merge |
| `konn` | `können` | 275 | review: merge |
| `spül` | `spülen` | 275 | review: merge |
| `Erhol` | `erholen` | 274 | review: merge |
| `Lebendige` | `lebendig` | 274 | review: merge |
| `Leut` | `Leute` | 274 | review: merge |
| `duft` | `dufte` | 274 | review: merge |
| `Gema` | `GEMA` | 273 | review: merge |
| `senkrechte` | `senkrecht` | 273 | review: merge |
| `Brandenburgischen` | `brandenburgisch` | 272 | review: merge |
| `Helmes` | `Helm` | 272 | review: merge |
| `Pervers` | `pervers` | 272 | review: merge |
| `Vornamen` | `Vorname` | 272 | review: merge |
| `Minusgraden` | `Minusgrad` | 271 | review: merge |
| `eshop` | `E-Shop` | 271 | review: merge |
| `häng` | `hängen` | 271 | review: merge |
| `Grotten` | `Grotte` | 270 | review: merge |
| `Kammerspiele` | `Kammerspiel` | 270 | review: merge |
| `Terrarie` | `Terrarium` | 270 | review: merge |
| `aBER` | `aber` | 270 | review: merge |
| `zurechtfinde` | `zurechtfinden` | 270 | review: merge |
| `äuss` | `äußere` | 270 | review: merge |
| `Avatare` | `Avatar` | 269 | review: merge |
| `Hochsteckfrisure` | `Hochsteckfrisur` | 269 | review: merge |
| `Hä` | `hä` | 269 | review: merge |
| `Verifizierter` | `verifizieren` | 269 | review: merge |
| `aphorismen` | `Aphorismus` | 269 | review: merge |
| `oktober` | `Oktober` | 269 | review: merge |
| `t-shirt` | `T-Shirt` | 269 | review: merge |
| `umweltweit` | `Umwelt` | 269 | review: merge |
| `Gewäch` | `Gewächs` | 268 | review: merge |
| `Platzieren` | `platzieren` | 268 | review: merge |
| `Weiterempfehlen` | `weiterempfehlen` | 268 | review: merge |
| `Wohnideen` | `Wohnidee` | 268 | review: merge |
| `abspül` | `abspülen` | 268 | review: merge |
| `bh` | `BH` | 268 | review: merge |
| `hIER` | `hier` | 268 | review: merge |
| `schrumpfend` | `schrumpfen` | 268 | review: merge |
| `wohnend` | `wohnen` | 268 | review: merge |
| `Handicaps` | `Handicap` | 267 | review: merge |
| `Stammdate` | `Stammdaten` | 267 | review: merge |
| `ordn` | `ordnen` | 267 | review: merge |
| `pseudonymisiert` | `pseudonymisieren` | 267 | review: merge |
| `sexfilm` | `Sexfilm` | 267 | review: merge |
| `Escorts` | `Escort` | 266 | review: merge |
| `Gelatin` | `Gelatine` | 266 | review: merge |
| `Muttergott` | `Muttergottes` | 266 | review: merge |
| `Mühsam` | `mühsam` | 266 | review: merge |
| `bondage` | `Bondage` | 266 | review: merge |
| `haltend` | `halten` | 266 | review: merge |
| `haus` | `Haus` | 266 | review: merge |
| `selbstbestimmten` | `selbstbestimmt` | 266 | review: merge |
| `zwischendr` | `zwischendrin` | 266 | review: merge |
| `Beschäftigungsverhältnisse` | `Beschäftigungsverhältnis` | 265 | review: merge |
| `Bildungsgäng` | `Bildungsgang` | 265 | review: merge |
| `Christlichen` | `christlich` | 265 | review: merge |
| `gepflegen` | `gepflegt` | 265 | review: merge |
| `schlüsselanhäng` | `Schlüsselanhänger` | 265 | review: merge |
| `wEITERLESEN` | `weiterlesen` | 265 | review: merge |
| `Benzodiazepine` | `Benzodiazepin` | 264 | review: merge |
| `Erstaun` | `Erstaunen` | 264 | review: merge |
| `Lodg` | `Lodge` | 264 | review: merge |
| `Schriftstell` | `Schriftstelle` | 264 | review: merge |
| `Evangelisch-Lutherischen` | `evangelisch-lutherisch` | 263 | review: merge |
| `Vogese` | `Vogesen` | 263 | review: merge |
| `unternehm` | `Unternehmer` | 263 | review: merge |
| `Verschluck` | `verschlucken` | 262 | review: merge |
| `Begehrlichkeite` | `Begehrlichkeit` | 261 | review: merge |
| `Bildrat` | `Bildrate` | 261 | review: merge |
| `Kanufahr` | `Kanu fahren` | 261 | review: merge |
| `kinderzimm` | `Kinderzimmer` | 261 | review: merge |
| `Leckag` | `Leckage` | 260 | review: merge |
| `salzburg` | `Salzburg` | 260 | review: merge |
| `NutzerInnen` | `Nutzer` | 259 | review: merge |
| `Verkehrsaufkomme` | `Verkehrsaufkommen` | 259 | review: merge |
| `Nichtgefalle` | `Nichtgefallen` | 258 | review: merge |
| `bruchsich` | `bruchsicher` | 258 | review: merge |
| `Verfahrensweis` | `Verfahrensweise` | 257 | review: merge |
| `Hörensag` | `Hörensagen` | 256 | review: merge |
| `Karawan` | `Karawane` | 256 | review: merge |
| `Rezensente` | `Rezensent` | 256 | review: merge |
| `schwest` | `Schwester` | 256 | review: merge |
| `Sterberat` | `Sterberate` | 255 | review: merge |
| `Swaps` | `Swap` | 255 | review: merge |
| `Gewinnzahlen` | `Gewinnzahl` | 254 | review: merge |
| `Glatt` | `glatt` | 254 | review: merge |
| `leistungsstärkst` | `leistungsstark` | 254 | review: merge |
| `Altbatterien` | `Altbatterie` | 253 | review: merge |
| `Umwandel` | `umwandeln` | 253 | review: merge |
| `durchmess` | `Durchmesser` | 253 | review: merge |
| `vorhäng` | `Vorhang` | 253 | review: merge |
| `Balkongeland` | `Balkongeländer` | 252 | review: merge |
| `Clutches` | `Clutch` | 252 | review: merge |
| `Lockdowns` | `Lockdown` | 252 | review: merge |
| `anfrag` | `anfragen` | 252 | review: merge |
| `Formal` | `formal` | 251 | review: merge |
| `Grundsatzfrag` | `Grundsatzfrage` | 251 | review: merge |
| `AMI` | `Ami` | 250 | review: merge |
| `Interne` | `intern` | 264 | review: merge |
| `Kuß` | `Kuss` | 264 | review: merge |
| `Rare` | `rar` | 264 | review: merge |
| `Sichern` | `sichern` | 264 | review: merge |
| `angel` | `angeln` | 264 | review: merge |
| `belässt` | `belassen` | 264 | review: merge |
| `eingenommen` | `einnehmen` | 264 | review: merge |
| `kill` | `killen` | 264 | review: merge |
| `Fussgänger` | `Fußgänger` | 263 | review: merge |
| `eim` | `einem` | 263 | review: merge |
| `europisch` | `europäisch` | 263 | review: merge |
| `therapie` | `Therapie` | 263 | review: merge |
| `Harten` | `hart` | 262 | review: merge |
| `Spreads` | `Spread` | 262 | review: merge |
| `erinnerung` | `Erinnerung` | 262 | review: merge |
| `freunden` | `anfreunden` | 262 | review: merge |
| `gesündesten` | `gesund` | 262 | review: merge |
| `ggmbh` | `gGmbH` | 262 | review: merge |
| `grundstzlich` | `grundsätzlich` | 262 | review: merge |
| `kacke` | `Kacke` | 262 | review: merge |
| `Geldinstitute` | `Geldinstitut` | 261 | review: merge |
| `artgerechter` | `artgerecht` | 261 | review: merge |
| `freu` | `sich freuen` | 261 | review: merge |
| `muskuläre` | `muskulär` | 261 | review: merge |
| `verf` | `verfügbar` | 261 | review: merge |
| `Andernfalls` | `andernfalls` | 260 | review: merge |
| `Entleere` | `entleeren` | 260 | review: merge |
| `Geometrien` | `Geometrie` | 260 | review: merge |
| `Optimisten` | `Optimist` | 260 | review: merge |
| `jackpot` | `Jackpot` | 260 | review: merge |
| `Einverstanden` | `einverstanden` | 259 | review: merge |
| `Macarons` | `Macaron` | 259 | review: merge |
| `Möpse` | `Mops` | 259 | review: merge |
| `Verstösse` | `Verstoß` | 259 | review: merge |
| `uNTER` | `unter` | 259 | review: merge |
| `Dehn` | `dehnen` | 258 | review: merge |
| `Happe` | `Happen` | 258 | review: merge |
| `Hinterlasst` | `hinterlassen` | 258 | review: merge |
| `Terpene` | `Terpen` | 258 | review: merge |
| `dekor` | `Dekor` | 258 | review: merge |
| `examinierte` | `examiniert` | 257 | review: merge |
| `fllt` | `fallen` | 257 | review: merge |
| `schlie` | `schließen` | 257 | review: merge |
| `Herausnehme` | `herausnehmen` | 256 | review: merge |
| `Masseurin` | `Masseur` | 256 | review: merge |
| `Norddeutschen` | `norddeutsch` | 256 | review: merge |
| `Verfeinern` | `verfeinern` | 256 | review: merge |
| `standardmässig` | `standardmäßig` | 256 | review: merge |
| `Chefin` | `Chef` | 255 | review: merge |
| `Compagnie` | `Kompanie` | 255 | review: merge |
| `Diesbezüglich` | `diesbezüglich` | 255 | review: merge |
| `Plauder` | `plaudern` | 255 | review: merge |
| `front` | `Front` | 255 | review: merge |
| `rüstung` | `Rüstung` | 255 | review: merge |
| `Definier` | `definieren` | 254 | review: merge |
| `Fussballer` | `Fußballer` | 254 | review: merge |
| `Schweiss` | `Schweiß` | 254 | review: merge |
| `UnterstützerInnen` | `Unterstützer` | 254 | review: merge |
| `Verwöhnen` | `verwöhnen` | 254 | review: merge |
| `beruf` | `Beruf` | 254 | review: merge |
| `gehäuse` | `Gehäuse` | 254 | review: merge |
| `kilo` | `Kilo` | 254 | review: merge |
| `mannheim` | `Mannheim` | 254 | review: merge |
| `verändernd` | `verändern` | 254 | review: merge |
| `Essbare` | `essbar` | 253 | review: merge |
| `Frittier` | `frittieren` | 253 | review: merge |
| `Massstäbe` | `Maßstab` | 253 | review: merge |
| `Sauerkirschen` | `Sauerkirsche` | 253 | review: merge |
| `Verzeihen` | `verzeihen` | 253 | review: merge |
| `familiengeführten` | `familiengeführt` | 253 | review: merge |
| `übertragend` | `übertragen` | 253 | review: merge |
| `Bris` | `Brise` | 252 | review: merge |
| `Reels` | `Reel` | 252 | review: merge |
| `Umweltgifte` | `Umweltgift` | 252 | review: merge |
| `ergangenen` | `ergehen` | 252 | review: merge |
| `grundwissen` | `Grundwissen` | 252 | review: merge |
| `selbsternannten` | `selbsternannt` | 252 | review: merge |
| `Arkaden` | `Arkade` | 251 | review: merge |
| `Brennessel` | `Brennnessel` | 251 | review: merge |
| `Brosch` | `Brosche` | 251 | review: merge |
| `DemonstrantInnen` | `Demonstrant` | 251 | review: merge |
| `Kündig` | `kündigen` | 251 | review: merge |
| `freiheit` | `Freiheit` | 251 | review: merge |
| `input` | `Input` | 251 | review: merge |
| `seeeehr` | `sehr` | 251 | review: merge |
| `Netbooks` | `Netbook` | 250 | review: merge |
| `Rohlinge` | `Rohling` | 250 | review: merge |
| `Weinguts` | `Weingut` | 250 | review: merge |
| `auffang` | `auffangen` | 250 | review: merge |
| `bildung` | `Bildung` | 250 | review: merge |
| `marke` | `Marke` | 250 | review: merge |
| `nebenwirkung` | `Nebenwirkung` | 250 | review: merge |
| `praxis` | `Praxis` | 250 | review: merge |
| `unterander` | `unter anderem` | 250 | review: merge |
| `wiederspiegeln` | `widerspiegeln` | 250 | review: merge |
| `Abmelde` | `abmelden` | 249 | review: merge |
| `Ordnen` | `ordnen` | 249 | review: merge |
| `Seh` | `sehen` | 249 | review: merge |
| `Unbedingt` | `unbedingt` | 249 | review: merge |
| `alltag` | `Alltag` | 249 | review: merge |
| `aufn` | `auf` | 249 | review: merge |
| `fungier` | `fungieren` | 249 | review: merge |
| `geplant` | `planen` | 249 | review: merge |
| `master` | `Master` | 249 | review: merge |
| `tausch` | `Tausch` | 249 | review: merge |
| `wol` | `wohl` | 249 | review: merge |
| `wos` | `was` | 249 | review: merge |
| `zufall` | `Zufall` | 249 | review: merge |
| `Abendkleider` | `Abendkleid` | 248 | review: merge |
| `Bandscheiben` | `Bandscheibe` | 248 | review: merge |
| `Erneuerbaren` | `erneuerbar` | 248 | review: merge |
| `Hostesse` | `Hostess` | 248 | review: merge |
| `Imame` | `Imam` | 248 | review: merge |
| `Jour` | `Jour fixe` | 248 | review: merge |
| `Klientinn` | `Klient` | 248 | review: merge |
| `Mahal` | `Taj Mahal` | 248 | review: merge |
| `Realistisch` | `realistisch` | 248 | review: merge |
| `SCHWARZ` | `schwarz` | 248 | review: merge |
| `einwenig` | `ein wenig` | 248 | review: merge |
| `komfort` | `Komfort` | 248 | review: merge |
| `modus` | `Modus` | 248 | review: merge |
| `sedcards` | `Sedcard` | 248 | review: merge |
| `vibrator` | `Vibrator` | 248 | review: merge |
| `wil` | `wollen` | 248 | review: merge |
| `übertrieb` | `übertrieben` | 248 | review: merge |
| `ARBEITEN` | `arbeiten` | 247 | review: merge |
| `Betrieben` | `betreiben` | 247 | review: merge |
| `Curcuma` | `Kurkuma` | 247 | review: merge |
| `Dülme` | `Dülmen` | 247 | review: merge |
| `Einsparpotenziale` | `Einsparpotenzial` | 247 | review: merge |
| `Gewinnspielen` | `Gewinnspiel` | 247 | review: merge |
| `Mieterinn` | `Mieter` | 247 | review: merge |
| `Veränderungsprozessen` | `Veränderungsprozess` | 247 | review: merge |
| `deutsch-Französisch` | `deutsch-französisch` | 247 | review: merge |
| `ers` | `er` | 247 | review: merge |
| `giebt` | `geben` | 247 | review: merge |
| `persöhnlich` | `persönlich` | 247 | review: merge |
| `unterstütz` | `unterstützen` | 247 | review: merge |
| `ANLEITUNG` | `Anleitung` | 246 | review: merge |
| `HAMMER` | `Hammer` | 246 | review: merge |
| `zuhause` | `zu Hause` | 23,674 | review: merge |
| `integriert` | `integrieren` | 7,645 | review: merge |
| `eingetragen` | `eintragen` | 7,507 | review: merge |
| `abgestimmt` | `abstimmen` | 6,385 | review: merge |
| `abgeschlossen` | `abschließen` | 5,661 | review: merge |
| `ausgewählt` | `auswählen` | 5,442 | review: merge |
| `dies` | `dieser` | 4,400 | review: merge |
| `erhöht` | `erhöhen` | 4,198 | review: merge |
| `angeschlossen` | `anschließen` | 3,829 | review: merge |
| `verbessert` | `verbessern` | 3,539 | review: merge |
| `gebunden` | `binden` | 3,428 | review: merge |
| `erweitert` | `erweitern` | 3,330 | review: merge |
| `na ja` | `naja` | 3,279 | review: merge |
| `ausgerichtet` | `ausrichten` | 2,960 | review: merge |
| `wechselnd` | `wechseln` | 2,662 | review: merge |
| `geliebt` | `lieben` | 2,619 | review: merge |
| `Trocknen` | `trocknen` | 2,441 | review: merge |
| `duftend` | `duften` | 2,322 | review: merge |
| `Geflüchteter` | `Geflüchtete` | 2,312 | review: merge |
| `unterstützend` | `unterstützen` | 2,295 | review: merge |
| `strukturiert` | `strukturieren` | 2,207 | review: merge |
| `gebacken` | `backen` | 2,137 | review: merge |
| `gedruckt` | `drucken` | 2,127 | review: merge |
| `getrennt` | `trennen` | 2,111 | review: merge |
| `existierend` | `existieren` | 2,091 | review: merge |
| `abgerundet` | `abrunden` | 2,087 | review: merge |
| `ausgefüllt` | `ausfüllen` | 2,033 | review: merge |
| `Retro` | `retro` | 2,032 | review: merge |
| `automatisiert` | `automatisieren` | 2,015 | review: merge |
| `bezogen` | `beziehen` | 1,989 | review: merge |
| `reduziert` | `reduzieren` | 1,933 | review: merge |
| `gebraten` | `braten` | 1,912 | review: merge |
| `vorgefertigt` | `vorfertigen` | 1,904 | review: merge |
| `bestreben` | `bestrebt` | 1,873 | review: merge |
| `geformt` | `formen` | 1,836 | review: merge |
| `gerieben` | `reiben` | 1,833 | review: merge |
| `beigefügt` | `beifügen` | 1,821 | review: merge |
| `zugelassen` | `zulassen` | 1,738 | review: merge |
| `Parfüm` | `Parfum` | 1,632 | review: merge |
| `fliegend` | `fliegen` | 1,284 | review: merge |
| `gehackt` | `hacken` | 1,578 | review: merge |
| `anmutend` | `anmuten` | 1,577 | review: merge |
| `gespielt` | `spielen` | 1,570 | review: merge |
| `ausgebaut` | `ausbauen` | 1,552 | review: merge |
| `personalisiert` | `personalisieren` | 1,533 | review: merge |
| `entwickelt` | `entwickeln` | 1,531 | review: merge |
| `angestrebt` | `anstreben` | 1,517 | review: merge |
| `schimmernd` | `schimmern` | 1,516 | review: merge |
| `geteilt` | `teilen` | 1,496 | review: merge |
| `begleitend` | `begleiten` | 1,490 | review: merge |
| `Grinsen` | `grinsen` | 1,477 | review: merge |
| `umgebend` | `umgeben` | 1,468 | review: merge |
| `eingelegt` | `einlegen` | 1,467 | review: merge |
| `pulsierend` | `pulsieren` | 1,463 | review: merge |
| `gegrillt` | `grillen` | 1,451 | review: merge |
| `bekannt geben` | `bekanntgeben` | 1,437 | review: merge |
| `Sanitär` | `sanitär` | 1,414 | review: merge |
| `geschult` | `schulen` | 1,385 | review: merge |
| `Einsetzen` | `einsetzen` | 1,374 | review: merge |
| `es ist soweit` | `es ist so weit` | 1,339 | review: merge |
| `schwarzweiß` | `schwarz-weiß` | 1,030 | review: merge |
| `bevorzugt` | `bevorzugen` | 1,313 | review: merge |
| `treibend` | `treiben` | 1,308 | review: merge |
| `gebogen` | `biegen` | 1,307 | review: merge |
| `lecken` | `lecken#lick` | 1,020 | review: merge |
| `gedrückt` | `drücken` | 1,288 | review: merge |
| `verstärkt` | `verstärken` | 1,283 | review: merge |
| `Portrait` | `Porträt` | 1,282 | review: merge |
| `gepolstert` | `polstern` | 1,265 | review: merge |
| `ausgeschrieben` | `ausschreiben` | 1,263 | review: merge |
| `See` | `See#Masc` | 116 | review: merge |
| `Aufladen` | `aufladen` | 1,169 | review: merge |
| `Aha` | `aha` | 1,148 | review: merge |
| `organisiert` | `organisieren` | 1,111 | review: merge |
| `zugeordnet` | `zuordnen` | 1,099 | review: merge |
| `Betreiben` | `betreiben` | 1,083 | review: merge |
| `geschützt` | `schützen` | 1,083 | review: merge |
| `Zustandekommen` | `zustande kommen` | 1,081 | review: merge |
| `festgesetzt` | `festsetzen` | 1,079 | review: merge |
| `patentiert` | `patentieren` | 1,074 | review: merge |
| `schwebend` | `schweben` | 1,047 | review: merge |
| `erloschen` | `erlöschen` | 1,009 | review: merge |
| `beginnend` | `beginnen` | 1,003 | review: merge |
| `beratend` | `beraten` | 995 | review: merge |
| `ausführend` | `ausführen` | 993 | review: merge |
| `gefüllt` | `füllen` | 991 | review: merge |
| `abgestorben` | `absterben` | 984 | review: merge |
| `geflochten` | `flechten` | 978 | review: merge |
| `überliefert` | `überliefern` | 963 | review: merge |
| `geräuchert` | `räuchern` | 956 | review: merge |
| `geröstet` | `rösten` | 953 | review: merge |
| `kochend` | `kochen` | 947 | review: merge |
| `Coronakrise` | `Corona-Krise` | 917 | review: merge |
| `gefroren` | `gefrieren` | 912 | review: merge |
| `Wlan` | `WLAN` | 900 | review: merge |
| `zusammengesetzt` | `zusammensetzen` | 895 | review: merge |
| `limitiert` | `limitieren` | 879 | review: merge |
| `ferngesteuert` | `fernsteuern` | 865 | review: merge |
| `hängend` | `hängen` | 862 | review: merge |
| `krönend` | `krönen` | 860 | review: merge |
| `lackiert` | `lackieren` | 859 | review: merge |
| `Studieren` | `studieren` | 844 | review: merge |
| `Onlinespiel` | `Online-Spiel` | 841 | review: merge |
| `reflektierend` | `reflektieren` | 840 | review: merge |
| `gewölbt` | `wölben` | 835 | review: merge |
| `vernetzt` | `vernetzen` | 826 | review: merge |
| `gezeichnet` | `zeichnen` | 796 | review: merge |
| `überarbeitet` | `überarbeiten` | 796 | review: merge |
| `angefertigt` | `anfertigen` | 795 | review: merge |
| `Zittern` | `zittern` | 783 | review: merge |
| `standardisiert` | `standardisieren` | 783 | review: merge |
| `gemessen` | `messen` | 782 | review: merge |
| `kombiniert` | `kombinieren` | 782 | review: merge |
| `Livemusik` | `Live-Musik` | 776 | review: merge |
| `nachwachsend` | `nachwachsen` | 773 | review: merge |
| `Stöbern` | `stöbern` | 772 | review: merge |
| `Onlinehandel` | `Online-Handel` | 771 | review: merge |
| `bezahlt` | `bezahlen` | 764 | review: merge |
| `heilend` | `heilen` | 755 | review: merge |
| `steigend` | `steigen` | 755 | review: merge |
| `Schnarchen` | `schnarchen` | 744 | review: merge |
| `beheizt` | `beheizen` | 737 | review: merge |
| `vertiefend` | `vertiefen` | 737 | review: merge |
| `Verschieben` | `verschieben` | 736 | review: merge |
| `bedruckt` | `bedrucken` | 727 | review: merge |
| `Staunen` | `staunen` | 716 | review: merge |
| `abfallend` | `abfallen` | 712 | review: merge |
| `helfend` | `helfen` | 712 | review: merge |
| `Rühren` | `rühren` | 702 | review: merge |
| `geschädigt` | `schädigen` | 702 | review: merge |
| `gestrichen` | `streichen` | 692 | review: merge |
| `poliert` | `polieren` | 691 | review: merge |
| `einhergehend` | `einhergehen` | 689 | review: merge |
| `Heizen` | `heizen` | 686 | review: merge |
| `sinkend` | `sinken` | 684 | review: merge |
| `Flitterwoche` | `Flitterwochen` | 682 | review: merge |
| `Einatmen` | `einatmen` | 681 | review: merge |
| `verschlüsselt` | `verschlüsseln` | 680 | review: merge |
| `Onlineportal` | `Online-Portal` | 679 | review: merge |
| `verändert` | `verändern` | 669 | review: merge |
| `gefärbt` | `färben` | 661 | review: merge |
| `erfunden` | `erfinden` | 657 | review: merge |
| `geschuldet` | `schulden` | 657 | review: merge |
| `eingezäunt` | `einzäunen` | 643 | review: merge |
| `stillend` | `stillen` | 640 | review: merge |
| `vorangegangen` | `vorangehen` | 640 | review: merge |
| `anonymisiert` | `anonymisieren` | 637 | review: merge |
| `beschichtet` | `beschichten` | 630 | review: merge |
| `schwankend` | `schwanken` | 624 | review: merge |
| `zahlend` | `zahlen` | 624 | review: merge |
| `Buchse#Fem` | `Buchse` | 623 | review: merge |
| `abnehmend` | `abnehmen` | 615 | review: merge |
| `zweit` | `zweite` | 613 | review: merge |
| `schützend` | `schützen` | 612 | review: merge |
| `Turnen` | `turnen` | 598 | review: merge |
| `verzinkt` | `verzinken` | 596 | review: merge |
| `teilnehmend` | `teilnehmen` | 594 | review: merge |
| `betreuend` | `betreuen` | 587 | review: merge |
| `sprechend` | `sprechen` | 587 | review: merge |
| `expandierend` | `expandieren` | 585 | review: merge |
| `autorisiert` | `autorisieren` | 581 | review: merge |
| `darstellend` | `darstellen` | 330 | review: merge |
| `tosend` | `tosen` | 564 | review: merge |
| `wiederkehrend` | `wiederkehren` | 564 | review: merge |
| `belegt` | `belegen` | 563 | review: merge |
| `gekrümmt` | `krümmen` | 558 | review: merge |
| `Hi-Fi` | `HiFi` | 153 | review: merge |
| `einführend` | `einführen` | 552 | review: merge |
| `KiTa` | `Kita` | 549 | review: merge |
| `gesichert` | `sichern` | 547 | review: merge |
| `schmerzend` | `schmerzen` | 547 | review: merge |
| `sitzend` | `sitzen` | 547 | review: merge |
| `fehlend` | `fehlen` | 541 | review: merge |
| `geflüchtet` | `flüchten` | 540 | review: merge |
| `geöffnet` | `öffnen` | 538 | review: merge |
| `Anfassen` | `anfassen` | 537 | review: merge |
| `gefährdet` | `gefährden` | 537 | review: merge |
| `angereichert` | `anreichern` | 534 | review: merge |
| `fortschreitend` | `fortschreiten` | 533 | review: merge |
| `Obergeschoß` | `Obergeschoss` | 532 | review: merge |
| `ausgedruckt` | `ausdrucken` | 532 | review: merge |
| `gebrannt` | `brennen` | 530 | review: merge |
| `ausgetreten` | `austreten` | 527 | review: merge |
| `Suchmaschinenmarketing` | `Suchmaschinen-Marketing` | 524 | review: merge |
| `aufbauend` | `aufbauen` | 522 | review: merge |
| `feststehend` | `feststehen` | 522 | review: merge |
| `vor kurzem` | `vor Kurzem` | 522 | review: merge |
| `Verrutschen` | `verrutschen` | 520 | review: merge |
| `Wischen` | `wischen` | 519 | review: merge |
| `gerötet` | `röten` | 516 | review: merge |
| `Heben` | `heben` | 512 | review: merge |
| `Streamingdienst` | `Streaming-Dienst` | 509 | review: merge |
| `hängenbleiben` | `hängen bleiben` | 509 | review: merge |
| `verpönen` | `verpönt` | 509 | review: merge |
| `Fortschreiten` | `fortschreiten` | 507 | review: merge |
| `ausgeschildert` | `ausschildern` | 505 | review: merge |
| `gedämpft` | `dämpfen` | 505 | review: merge |
| `animiert` | `animieren` | 502 | review: merge |
| `renoviert` | `renovieren` | 502 | review: merge |
| `genormt` | `normen` | 498 | review: merge |
| `Aufwärmen` | `aufwärmen` | 496 | review: merge |
| `Onlinekurs` | `Online-Kurs` | 492 | review: merge |
| `Nachmachen` | `nachmachen` | 490 | review: merge |
| `umkämpft` | `umkämpfen` | 488 | review: merge |
| `Entwerfen` | `entwerfen` | 487 | review: merge |
| `überdacht` | `überdachen` | 485 | review: merge |
| `Bedienen` | `bedienen` | 484 | review: merge |
| `orientiert` | `orientieren` | 482 | review: merge |
| `Tauschen` | `tauschen` | 481 | review: merge |
| `wärmend` | `wärmen` | 475 | review: merge |
| `Erlöschen` | `erlöschen` | 473 | review: merge |
| `festsitzend` | `festsitzen` | 473 | review: merge |
| `juckend` | `jucken` | 465 | review: merge |
| `restauriert` | `restaurieren` | 462 | review: merge |
| `alternd` | `altern` | 454 | review: merge |
| `Call Center` | `Callcenter` | 450 | review: merge |
| `abgelaufen` | `ablaufen` | 443 | review: merge |
| `abgebrochen` | `abbrechen` | 442 | review: merge |
| `Loslassen` | `loslassen` | 440 | review: merge |
| `lachend` | `lachen` | 439 | review: merge |
| `Onlinedienst` | `Online-Dienst` | 438 | review: merge |
| `Vorbeugen` | `vorbeugen` | 437 | review: merge |
| `beschreibend` | `beschreiben` | 437 | review: merge |
| `versunken` | `versinken` | 435 | review: merge |
| `zulaufend` | `zulaufen` | 435 | review: merge |
| `ablaufend` | `ablaufen` | 432 | review: merge |
| `vorliegend` | `vorliegen` | 424 | review: merge |
| `begeisternd` | `begeistern` | 423 | review: merge |
| `Naschen` | `naschen` | 419 | review: merge |
| `gefliest` | `fliesen` | 415 | review: merge |
| `Vorbringen` | `vorbringen` | 414 | review: merge |
| `isolierend` | `isolieren` | 412 | review: merge |
| `Verschließen` | `verschließen` | 406 | review: merge |
| `überlappend` | `überlappen` | 406 | review: merge |
| `sterbend` | `sterben` | 404 | review: merge |
| `abgegrenzt` | `abgrenzen` | 402 | review: merge |
| `festgefahren` | `festfahren` | 401 | review: merge |
| `gereift` | `reifen` | 401 | review: merge |
| `vorbereitend` | `vorbereiten` | 401 | review: merge |
| `agierend` | `agieren` | 400 | review: merge |
| `zugewandert` | `zuwandern` | 397 | review: merge |
| `klärend` | `klären` | 395 | review: merge |
| `schwingend` | `schwingen` | 388 | review: merge |
| `absteigend` | `absteigen` | 387 | review: merge |
| `ausgeliefert` | `ausliefern` | 387 | review: merge |
| `gestaffelt` | `staffeln` | 387 | review: merge |
| `forschend` | `forschen` | 386 | review: merge |
| `Sprühen` | `sprühen` | 382 | review: merge |
| `Mitwirken` | `mitwirken` | 381 | review: merge |
| `zerrissen` | `zerreißen` | 380 | review: merge |
| `Bioprodukt` | `Bio-Produkt` | 379 | review: merge |
| `bitte schön` | `bitteschön` | 374 | review: merge |
| `Ansprechen` | `ansprechen` | 371 | review: merge |
| `geweiht` | `weihen` | 365 | review: merge |
| `umgestürzt` | `umstürzen` | 360 | review: merge |
| `Anheben` | `anheben` | 356 | review: merge |
| `eingewachsen` | `einwachsen` | 348 | review: merge |
| `liebgewonnen` | `liebgewinnen` | 348 | review: merge |
| `vergoldet` | `vergolden` | 345 | review: merge |
| `Zurücksetzen` | `zurücksetzen` | 343 | review: merge |
| `Überqueren` | `überqueren` | 343 | review: merge |
| `werdend` | `werden` | 340 | review: merge |
| `nachlassend` | `nachlassen` | 339 | review: merge |
| `abgeschrägt` | `abschrägen` | 338 | review: merge |
| `angesiedelt` | `ansiedeln` | 338 | review: merge |
| `verarbeitend` | `verarbeiten` | 338 | review: merge |
| `ruhend` | `ruhen` | 333 | review: merge |
| `gestreckt` | `strecken` | 332 | review: merge |
| `regenerierend` | `regenerieren` | 331 | review: merge |
| `gedämmt` | `dämmen` | 329 | review: merge |
| `abgenutzt` | `abnutzen` | 327 | review: merge |
| `ausufernd` | `ausufern` | 323 | review: merge |
| `Coronapandemie` | `Corona-Pandemie` | 322 | review: merge |
| `Insidertipp` | `Insider-Tipp` | 321 | review: merge |
| `Unesco` | `UNESCO` | 321 | review: merge |
| `innewohnend` | `innewohnen` | 321 | review: merge |
| `variierend` | `variieren` | 320 | review: merge |
| `Onlineformular` | `Online-Formular` | 319 | review: merge |
| `angebunden` | `anbinden` | 316 | review: merge |
| `Behandelte` | `behandeln` | 315 | review: merge |
| `Auskühlen` | `auskühlen` | 314 | review: merge |
| `Downloadlink` | `Download-Link` | 314 | review: merge |
| `Onlineplattform` | `Online-Plattform` | 312 | review: merge |
| `eindringend` | `eindringen` | 312 | review: merge |
| `angedacht` | `andenken` | 311 | review: merge |
| `gebürstet` | `bürsten` | 309 | review: merge |
| `gewürzt` | `würzen` | 309 | review: merge |
| `tanzend` | `tanzen` | 309 | review: merge |
| `eingelagert` | `einlagern` | 308 | review: merge |
| `vorgewärmt` | `vorwärmen` | 304 | review: merge |
| `überstehend` | `überstehen` | 304 | review: merge |
| `durchgestrichen` | `durchstreichen` | 303 | review: merge |
| `Obendrein` | `obendrein` | 302 | review: merge |
| `versiegelt` | `versiegeln` | 302 | review: merge |
| `Betaversion` | `Beta-Version` | 300 | review: merge |
| `kontrastierend` | `kontrastieren` | 300 | review: merge |
| `dienend` | `dienen` | 295 | review: merge |
| `geladen` | `laden` | 293 | review: merge |
| `Sticken` | `sticken` | 292 | review: merge |
| `gesteppt` | `steppen` | 291 | review: merge |
| `stinkend` | `stinken` | 290 | review: merge |
| `Abrutschen` | `abrutschen` | 289 | review: merge |
| `sprudelnd` | `sprudeln` | 288 | review: merge |
| `Ersetzen` | `ersetzen` | 286 | review: merge |
| `Simkarte` | `SIM-Karte` | 286 | review: merge |
| `Frühstücksbüffet` | `Frühstücksbuffet` | 285 | review: merge |
| `ablehnend` | `ablehnen` | 283 | review: merge |
| `Kopieren` | `kopieren` | 281 | review: merge |
| `gummiert` | `gummieren` | 280 | review: merge |
| `erlaubt` | `erlauben` | 279 | review: merge |
| `unterliegend` | `unterliegen` | 279 | review: merge |
| `gewachst` | `wachsen` | 278 | review: merge |
| `importiert` | `importieren` | 278 | review: merge |
| `Fortbestehen` | `fortbestehen` | 277 | review: merge |
| `strapaziert` | `strapazieren` | 277 | review: merge |
| `vorbereitet` | `vorbereiten` | 277 | review: merge |
| `ausgebrannt` | `ausbrennen` | 276 | review: merge |
| `Premiumqualität` | `Premium-Qualität` | 275 | review: merge |
| `desinfizierend` | `desinfizieren` | 275 | review: merge |
| `gepanzert` | `panzern` | 275 | review: merge |
| `abstehend` | `abstehen` | 274 | review: merge |
| `bearbeitend` | `bearbeiten` | 274 | review: merge |
| `handelnd` | `handeln` | 274 | review: merge |
| `Knistern` | `knistern` | 273 | review: merge |
| `abgeschwächt` | `abschwächen` | 273 | review: merge |
| `benutzt` | `benutzen` | 273 | review: merge |
| `lobend` | `loben` | 273 | review: merge |
| `Unterlassen` | `unterlassen` | 272 | review: merge |
| `Pornovideo` | `Porno-Video` | 271 | review: merge |
| `Vorankommen` | `vorankommen` | 271 | review: merge |
| `Dienen` | `dienen` | 270 | review: merge |
| `Joggen` | `joggen` | 267 | review: merge |
| `gegliedert` | `gliedern` | 267 | review: merge |
| `Beheben` | `beheben` | 266 | review: merge |
| `inspiriert` | `inspirieren` | 266 | review: merge |
| `Jucken` | `jucken` | 265 | review: merge |
| `Coronazeit` | `Corona-Zeit` | 264 | review: merge |
| `Letztere` | `letztere` | 263 | review: merge |
| `gefedert` | `federn` | 263 | review: merge |
| `Onlinebestellung` | `Online-Bestellung` | 261 | review: merge |
| `Onlinewerbung` | `Online-Werbung` | 261 | review: merge |
| `eingeweiht` | `einweihen` | 261 | review: merge |
| `Zuhören` | `zuhören` | 258 | review: merge |
| `Fangen` | `fangen` | 256 | review: merge |
| `fahrend` | `fahren` | 256 | review: merge |
| `schwelend` | `schwelen` | 256 | review: merge |
| `Biobaumwolle` | `Bio-Baumwolle` | 255 | review: merge |
| `gefiltert` | `filtern` | 253 | review: merge |
| `Onlinemedium` | `Online-Medium` | 252 | review: merge |
| `ionisierend` | `ionisieren` | 252 | review: merge |
| `Erstarken` | `erstarken` | 251 | review: merge |
| `motorisiert` | `motorisieren` | 251 | review: merge |
| `verschärft` | `verschärfen` | 251 | review: merge |
| `LANDTAG` | `Landtag` | 246 | review: merge |
| `Lud` | `Luder` | 246 | review: merge |
| `Skalier` | `skalieren` | 246 | review: merge |
| `Yogis` | `Yogi` | 246 | review: merge |
| `angetreten` | `antreten` | 246 | review: merge |
| `bike` | `Bike` | 246 | review: merge |
| `daf` | `dafür` | 246 | review: merge |
| `eisen` | `Eisen` | 246 | review: merge |
| `gedeckelt` | `deckeln` | 246 | review: merge |
| `haufen` | `Haufen` | 246 | review: merge |
| `location` | `Location` | 246 | review: merge |
| `product` | `Produkt` | 246 | review: merge |
| `tuts` | `tun` | 246 | review: merge |
| `verziert` | `verzieren` | 246 | review: merge |
| `Angemessene` | `angemessen` | 245 | review: merge |
| `Ans` | `an` | 245 | review: merge |
| `Anwaltskanzleie` | `Anwaltskanzlei` | 245 | review: merge |
| `Bastelideen` | `Bastelidee` | 245 | review: merge |
| `Berghütt` | `Berghütte` | 245 | review: merge |
| `Citrus` | `Zitrus` | 245 | review: merge |
| `Enthalten` | `enthalten` | 245 | review: merge |
| `Gesagte` | `sagen` | 245 | review: merge |
| `Gymnasiaste` | `Gymnasiast` | 245 | review: merge |
| `erhalt` | `Erhalt` | 253 | review: merge |
| `Füne` | `Fünen` | 144 | review: merge |
| `Hebride` | `Hebriden` | 64 | review: merge |
| `Karpate` | `Karpaten` | 233 | review: merge |
| `fünft` | `fünfte` | 1,560 | review: merge |
| `allererst` | `allererste` | 1,139 | review: merge |
| `Datenschutzbeauftragter` | `Datenschutzbeauftragte` | 1,123 | review: merge |
| `Stadtwerk` | `Stadtwerke` | 720 | review: merge |
| `Snowboarden` | `snowboarden` | 548 | review: merge |
| `beinah` | `beinahe` | 468 | review: merge |
| `Queer` | `queer` | 463 | review: merge |
| `rapid` | `rapide` | 320 | review: merge |
| `irgendwem` | `irgendwer` | 283 | review: merge |
| `weisst` | `wissen` | 1,512 | accented spelling 12,344 vs 1,512 |
| `Gunter` | `Günter` | 748 | accented spelling 9,391 vs 748 |
| `Gartner` | `Gärtner` | 636 | accented spelling 6,220 vs 636 |
| `Enthalt` | `enthalten` | 631 | accented spelling 49,887 vs 631 |
| `Gunther` | `Günther` | 626 | accented spelling 8,814 vs 626 |
| `Bader` | `Bad` | 535 | accented spelling 2,936 vs 535 |
| `Kohler` | `Köhler` | 514 | accented spelling 3,861 vs 514 |
| `Lucke` | `Lücke` | 511 | accented spelling 12,605 vs 511 |
| `konnt` | `können` | 477 | accented spelling 55,178 vs 477 |
| `OVP` | `ÖVP` | 435 | accented spelling 5,084 vs 435 |
| `Damon` | `Dämon` | 431 | accented spelling 3,671 vs 431 |
| `Gruner` | `grün` | 429 | accented spelling 5,556 vs 429 |
| `Berat` | `beraten` | 414 | accented spelling 5,856 vs 414 |
| `geniesse` | `genießen` | 406 | accented spelling 3,810 vs 406 |
| `Jaeger` | `Jäger` | 310 | accented spelling 12,419 vs 310 |
| `Geniesse` | `genießen` | 300 | accented spelling 3,810 vs 300 |
| `Schroeder` | `Schröder` | 296 | accented spelling 7,165 vs 296 |
| `Grossmutter` | `Großmutter` | 286 | accented spelling 5,790 vs 286 |
| `Tribune` | `Tribüne` | 269 | accented spelling 2,362 vs 269 |
| `heissem` | `heiß` | 261 | accented spelling 2,213 vs 261 |
| `SPO` | `SPÖ` | 255 | accented spelling 4,804 vs 255 |
| `frueh` | `früh` | 250 | accented spelling 69,830 vs 250 |
| `Gmund` | `Gmünd` | 248 | accented spelling 1,802 vs 248 |
| `daruber` | `darüber` | 247 | accented spelling 256,029 vs 247 |
| `schmeissen` | `schmeißen` | 240 | accented spelling 3,580 vs 240 |
| `Goetz` | `Götz` | 240 | accented spelling 3,308 vs 240 |
| `Lugner` | `Lügner` | 239 | accented spelling 2,115 vs 239 |
| `weissem` | `weiß` | 236 | accented spelling 2,777 vs 236 |
| `walzen` | `wälzen` | 235 | accented spelling 1,465 vs 235 |
| `Verstoss` | `Verstoß` | 235 | accented spelling 13,878 vs 235 |
| `Preussen` | `Preußen` | 232 | accented spelling 4,438 vs 232 |
| `Aussenpolitik` | `Außenpolitik` | 232 | accented spelling 4,431 vs 232 |
| `Massstab` | `Maßstab` | 228 | accented spelling 12,318 vs 228 |
| `Grosseltern` | `Großeltern` | 227 | accented spelling 6,881 vs 227 |
| `Kraemer` | `Krämer` | 220 | accented spelling 1,863 vs 220 |
| `Weisser` | `weiß` | 219 | accented spelling 5,448 vs 219 |
| `aehnlich` | `ähnlich` | 219 | accented spelling 112,021 vs 219 |
| `Blaser` | `Bläser` | 216 | accented spelling 1,283 vs 216 |
| `Kruger` | `Krüger` | 212 | accented spelling 3,973 vs 212 |
| `Grossraum` | `Großraum` | 210 | accented spelling 4,677 vs 210 |
| `sassen` | `sitzen` | 208 | accented spelling 3,041 vs 208 |
| `Strassburg` | `Straßburg` | 207 | accented spelling 3,533 vs 207 |
| `Anstoss` | `Anstoß` | 206 | accented spelling 3,747 vs 206 |
| `Erschliessung` | `Erschließung` | 206 | accented spelling 3,633 vs 206 |
| `erschliessen` | `erschließen` | 205 | accented spelling 9,009 vs 205 |
| `Fussballspiel` | `Fußballspiel` | 205 | accented spelling 2,443 vs 205 |
| `zusatzlich` | `zusätzlich` | 204 | accented spelling 203,190 vs 204 |
| `Grossvater` | `Großvater` | 204 | accented spelling 5,240 vs 204 |
| `fahig` | `fähig` | 201 | accented spelling 6,992 vs 201 |
| `verliess` | `verlassen` | 201 | accented spelling 3,507 vs 201 |
| `zusaetzlich` | `zusätzlich` | 195 | accented spelling 203,190 vs 195 |
| `uebrigens` | `übrigens` | 194 | accented spelling 79,828 vs 194 |
| `Buchner` | `Büchner` | 192 | accented spelling 1,046 vs 192 |
| `Fussboden` | `Fußboden` | 191 | accented spelling 3,926 vs 191 |
| `naechst` | `nächst` | 190 | accented spelling 167,748 vs 190 |
| `Schoner` | `schön` | 189 | accented spelling 20,708 vs 189 |
| `Aussenseiter` | `Außenseiter` | 189 | accented spelling 2,813 vs 189 |
| `massgeschneiderte` | `maßgeschneidert` | 188 | accented spelling 3,949 vs 188 |
| `Grossstadt` | `Großstadt` | 186 | accented spelling 8,318 vs 186 |
| `BADER` | `Bad` | 183 | accented spelling 2,936 vs 183 |
| `Worth` | `Wörth` | 182 | accented spelling 1,676 vs 182 |
| `Fussweg` | `Fußweg` | 181 | accented spelling 3,514 vs 181 |
| `Strassenbahn` | `Straßenbahn` | 180 | accented spelling 5,255 vs 180 |
| `Fuller` | `Füller` | 176 | accented spelling 1,247 vs 176 |
| `voellig` | `völlig` | 175 | accented spelling 100,739 vs 175 |
| `ARA` | `Ära` | 174 | accented spelling 6,243 vs 174 |
| `offnen` | `öffnen` | 173 | accented spelling 114,238 vs 173 |
| `fruh` | `früh` | 173 | accented spelling 69,830 vs 173 |
| `Kalter` | `kalt` | 173 | accented spelling 1,275 vs 173 |
| `Spiess` | `Spieß` | 172 | accented spelling 1,767 vs 172 |
| `Ara` | `Ära` | 171 | accented spelling 6,243 vs 171 |
| `zugange` | `Zugang` | 170 | accented spelling 1,676 vs 170 |
| `mittelgross` | `mittelgroß` | 168 | accented spelling 3,540 vs 168 |
| `Duster` | `düster` | 167 | accented spelling 5,765 vs 167 |
| `Daemon` | `Dämon` | 167 | accented spelling 3,671 vs 167 |
| `naechsten` | `nächst` | 165 | accented spelling 101,316 vs 165 |
| `Goebel` | `Göbel` | 165 | accented spelling 943 vs 165 |
| `gewissermassen` | `gewissermaßen` | 164 | accented spelling 3,268 vs 164 |
| `Fussbodenheizung` | `Fußbodenheizung` | 164 | accented spelling 3,877 vs 164 |
| `Umfasst` | `umfassen` | 163 | accented spelling 930 vs 163 |
| `Aussenseite` | `Außenseite` | 162 | accented spelling 2,895 vs 162 |
| `spassig` | `spaßig` | 162 | accented spelling 1,741 vs 162 |
| `duerfen` | `dürfen` | 160 | accented spelling 316,908 vs 160 |
| `Oeko-Tex` | `Öko-Tex` | 159 | accented spelling 914 vs 159 |
| `Jah` | `jäh` | 159 | accented spelling 998 vs 159 |
| `Weissensee` | `Weißensee` | 158 | accented spelling 1,048 vs 158 |
| `verliessen` | `verlassen` | 158 | accented spelling 1,596 vs 158 |
| `tatsachlich` | `tatsächlich` | 157 | accented spelling 122,584 vs 157 |
| `Aussenanlage` | `Außenanlage` | 157 | accented spelling 1,603 vs 157 |
| `Hansel` | `Hänsel` | 157 | accented spelling 1,046 vs 157 |
| `Heisst` | `heißen` | 157 | accented spelling 73,594 vs 157 |
| `erschliesst` | `erschließen` | 156 | accented spelling 1,567 vs 156 |
| `russ` | `Ruß` | 156 | accented spelling 1,134 vs 156 |
| `EPU` | `EPÜ` | 155 | accented spelling 929 vs 155 |
| `gespurt` | `spüren` | 155 | accented spelling 1,179 vs 155 |
| `Weissrussland` | `Weißrussland` | 154 | accented spelling 2,003 vs 154 |
| `Grunwald` | `Grünwald` | 153 | accented spelling 1,057 vs 153 |
| `anzuschliessen` | `anschließen` | 153 | accented spelling 982 vs 153 |
| `Wolfe` | `Wolf` | 153 | accented spelling 2,248 vs 153 |
| `Joerg` | `Jörg` | 148 | accented spelling 15,919 vs 148 |
| `Menus` | `Menü` | 147 | accented spelling 2,614 vs 147 |
| `Strassenrand` | `Straßenrand` | 146 | accented spelling 2,243 vs 146 |
| `Fussballfan` | `Fußballfan` | 145 | accented spelling 1,716 vs 145 |
| `naemlich` | `nämlich` | 145 | accented spelling 93,205 vs 145 |
| `tatsaechlich` | `tatsächlich` | 143 | accented spelling 122,584 vs 143 |
| `Dune` | `Düne` | 143 | accented spelling 2,534 vs 143 |
| `Weissgold` | `Weißgold` | 140 | accented spelling 963 vs 140 |
| `funf` | `fünf` | 140 | accented spelling 354,798 vs 140 |
| `Wurmer` | `Wurm` | 139 | accented spelling 2,730 vs 139 |
| `Laufer` | `Läufer` | 138 | accented spelling 9,045 vs 138 |
| `hinreissen` | `hinreißen` | 137 | accented spelling 2,458 vs 137 |
| `Grossprojekt` | `Großprojekt` | 136 | accented spelling 1,756 vs 136 |
| `fande` | `finden` | 136 | accented spelling 1,789 vs 136 |
| `Graber` | `Grab` | 135 | accented spelling 2,098 vs 135 |
| `Wachter` | `Wächter` | 135 | accented spelling 3,509 vs 135 |
| `Moerser` | `Mörser` | 134 | accented spelling 1,212 vs 134 |
| `aussenpolitisch` | `außenpolitisch` | 134 | accented spelling 974 vs 134 |
| `Beschlage` | `Beschlag` | 132 | accented spelling 836 vs 132 |
| `Oekonomie` | `Ökonomie` | 132 | accented spelling 5,198 vs 132 |
| `Walder` | `Wald` | 132 | accented spelling 4,949 vs 132 |
| `Mohren` | `Möhre` | 131 | accented spelling 1,769 vs 131 |
| `dune` | `Düne` | 130 | accented spelling 2,534 vs 130 |
| `Fussball-Weltmeisterschaft` | `Fußball-Weltmeisterschaft` | 130 | accented spelling 1,600 vs 130 |
| `haufig` | `häufig` | 129 | accented spelling 153,018 vs 129 |
| `Schliesse` | `schließen` | 129 | accented spelling 1,693 vs 129 |
| `koennt` | `können` | 129 | accented spelling 55,178 vs 129 |
| `Grossunternehmen` | `Großunternehmen` | 128 | accented spelling 1,921 vs 128 |
| `Grusskarte` | `Grußkarte` | 128 | accented spelling 1,707 vs 128 |
| `beschworen` | `beschwören` | 128 | accented spelling 2,158 vs 128 |
| `Foerster` | `Förster` | 127 | accented spelling 2,575 vs 127 |
| `masslos` | `maßlos` | 126 | accented spelling 1,163 vs 126 |
| `verhangen` | `verhängen` | 126 | accented spelling 4,097 vs 126 |
| `haetten` | `haben` | 124 | accented spelling 39,873 vs 124 |
| `Juerg` | `Jürg` | 124 | accented spelling 1,652 vs 124 |
| `Massgabe` | `Maßgabe` | 124 | accented spelling 6,824 vs 124 |
| `Fussball-WM` | `Fußball-WM` | 123 | accented spelling 2,192 vs 123 |
| `Aussenministerium` | `Außenministerium` | 123 | accented spelling 1,961 vs 123 |
| `Debutalbum` | `Debütalbum` | 123 | accented spelling 1,950 vs 123 |
| `Fleiss` | `Fleiß` | 123 | accented spelling 2,203 vs 123 |
| `Freistoss` | `Freistoß` | 122 | accented spelling 3,008 vs 122 |
| `fundig` | `fündig` | 121 | accented spelling 10,996 vs 121 |
| `Fussmatte` | `Fußmatte` | 121 | accented spelling 966 vs 121 |
| `Aussenwelt` | `Außenwelt` | 119 | accented spelling 2,124 vs 119 |
| `nachst` | `nächst` | 118 | accented spelling 167,748 vs 118 |
| `koennten` | `können` | 118 | accented spelling 49,171 vs 118 |
| `antragen` | `Antrag` | 117 | accented spelling 1,269 vs 117 |
| `Sosse` | `Soße` | 115 | accented spelling 5,210 vs 115 |
| `Preuss` | `Preuß` | 115 | accented spelling 680 vs 115 |
| `Koehler` | `Köhler` | 114 | accented spelling 3,861 vs 114 |
| `Bahnhofstrasse` | `Bahnhofstraße` | 114 | accented spelling 2,595 vs 114 |
| `Geissler` | `Geißler` | 113 | accented spelling 794 vs 113 |
| `Grues` | `Gruß` | 113 | accented spelling 1,590 vs 113 |
| `Aussenspiegel` | `Außenspiegel` | 112 | accented spelling 1,540 vs 112 |
| `zahnen` | `Zahn` | 112 | accented spelling 2,866 vs 112 |
| `Lunette` | `Lünette` | 112 | accented spelling 796 vs 112 |
| `besass` | `besitzen` | 110 | accented spelling 1,832 vs 110 |
| `Islander` | `Isländer` | 110 | accented spelling 759 vs 110 |
| `Strassenseite` | `Straßenseite` | 109 | accented spelling 1,861 vs 109 |
| `gemutlich` | `gemütlich` | 109 | accented spelling 41,437 vs 109 |
| `topfen` | `Topf` | 109 | accented spelling 838 vs 109 |
| `samtlich` | `sämtlich` | 108 | accented spelling 35,474 vs 108 |
| `stiessen` | `stoßen` | 108 | accented spelling 852 vs 108 |
| `nutzlich` | `nützlich` | 107 | accented spelling 26,603 vs 107 |
| `Tucher` | `Tuch` | 107 | accented spelling 2,018 vs 107 |
| `Proll` | `Pröll` | 106 | accented spelling 731 vs 106 |
| `riesengross` | `riesengroß` | 105 | accented spelling 1,805 vs 105 |
| `Verfuge` | `verfügen` | 103 | accented spelling 832 vs 103 |
| `Aussentemperatur` | `Außentemperatur` | 102 | accented spelling 1,613 vs 102 |
| `Fussballverein` | `Fußballverein` | 101 | accented spelling 1,505 vs 101 |
| `Ausmasse` | `Ausmaß` | 101 | accented spelling 928 vs 101 |
| `ahnlich` | `ähnlich` | 100 | accented spelling 112,021 vs 100 |
| `schoenen` | `schön` | 100 | accented spelling 45,731 vs 100 |
| `Fussabdruck` | `Fußabdruck` | 99 | accented spelling 1,446 vs 99 |
| `Fussballplatz` | `Fußballplatz` | 99 | accented spelling 1,311 vs 99 |
| `Dorfer` | `Dorf` | 99 | accented spelling 3,943 vs 99 |
| `haschen` | `Häschen` | 98 | accented spelling 934 vs 98 |
| `Aussenwand` | `Außenwand` | 98 | accented spelling 1,770 vs 98 |
| `abschliessbar` | `abschließbar` | 97 | accented spelling 1,504 vs 97 |
| `abreissen` | `abreißen` | 97 | accented spelling 4,651 vs 97 |
| `sund` | `Sünde` | 97 | accented spelling 493 vs 97 |
| `Fussmarsch` | `Fußmarsch` | 97 | accented spelling 914 vs 97 |
| `Strassenbau` | `Straßenbau` | 97 | accented spelling 1,932 vs 97 |
| `Traumen` | `träumen` | 97 | accented spelling 22,252 vs 97 |
| `Krueger` | `Krüger` | 97 | accented spelling 3,973 vs 97 |
| `Taufer` | `Täufer` | 97 | accented spelling 927 vs 97 |
| `Graef` | `Graf` | 97 | accented spelling 767 vs 97 |
| `grossformatig` | `großformatig` | 96 | accented spelling 1,298 vs 96 |
| `zerreissen` | `zerreißen` | 95 | accented spelling 2,377 vs 95 |
| `Fussballstadion` | `Fußballstadion` | 95 | accented spelling 824 vs 95 |
| `Moeller` | `Möller` | 94 | accented spelling 2,646 vs 94 |
| `haeufig` | `häufig` | 93 | accented spelling 153,018 vs 93 |
| `Thur` | `Tür` | 93 | accented spelling 537 vs 93 |
| `Boehm` | `Böhm` | 93 | accented spelling 2,196 vs 93 |
| `Ruediger` | `Rüdiger` | 93 | accented spelling 4,525 vs 93 |
| `Trummer` | `Trümmer` | 92 | accented spelling 1,764 vs 92 |
| `aussergerichtlich` | `außergerichtlich` | 92 | accented spelling 3,375 vs 92 |
| `AUSSCHLIESSLICHER` | `ausschließlich` | 90 | accented spelling 789 vs 90 |
| `geheissen` | `heißen` | 90 | accented spelling 748 vs 90 |
| `Fusspflege` | `Fußpflege` | 90 | accented spelling 1,400 vs 90 |
| `Mucke` | `Mücke` | 89 | accented spelling 2,735 vs 89 |
| `Sund` | `Sünde` | 89 | accented spelling 493 vs 89 |
| `fon` | `föhnen` | 89 | accented spelling 1,498 vs 89 |
| `Grosskonzern` | `Großkonzern` | 87 | accented spelling 965 vs 87 |
| `Fussnote` | `Fußnote` | 87 | accented spelling 1,408 vs 87 |
| `Weissen` | `weiß` | 86 | accented spelling 15,951 vs 86 |
| `berat` | `beraten` | 85 | accented spelling 5,856 vs 85 |
| `Menupunkt` | `Menüpunkt` | 85 | accented spelling 5,730 vs 85 |
| `Jager` | `Jäger` | 84 | accented spelling 12,419 vs 84 |
| `Kuch` | `Küche` | 84 | accented spelling 837 vs 84 |
| `verschliessbar` | `verschließbar` | 84 | accented spelling 1,155 vs 84 |
| `fuenf` | `fünf` | 84 | accented spelling 354,798 vs 84 |
| `Strassennetz` | `Straßennetz` | 83 | accented spelling 1,796 vs 83 |
| `ploetzlich` | `plötzlich` | 83 | accented spelling 60,283 vs 83 |
| `Ausstoss` | `Ausstoß` | 83 | accented spelling 1,428 vs 83 |
| `gemuetlich` | `gemütlich` | 83 | accented spelling 41,437 vs 83 |
| `Gaertner` | `Gärtner` | 83 | accented spelling 6,220 vs 83 |
| `Drucken` | `drücken` | 83 | accented spelling 49,751 vs 83 |
| `vergass` | `vergessen` | 83 | accented spelling 828 vs 83 |
| `hinterliess` | `hinterlassen` | 82 | accented spelling 1,049 vs 82 |
| `Spassfaktor` | `Spaßfaktor` | 82 | accented spelling 1,072 vs 82 |
| `ODP` | `ÖDP` | 82 | accented spelling 482 vs 82 |
| `Backer` | `Bäcker` | 82 | accented spelling 5,785 vs 82 |
| `Tischfussball` | `Tischfußball` | 81 | accented spelling 433 vs 81 |
| `unabhaengig` | `unabhängig` | 81 | accented spelling 74,680 vs 81 |
| `mitreissen` | `mitreißen` | 81 | accented spelling 3,136 vs 81 |
| `PASST` | `passen` | 81 | accented spelling 1,329 vs 81 |
| `verrat` | `verraten` | 80 | accented spelling 5,720 vs 80 |
| `hiessen` | `heißen` | 80 | accented spelling 562 vs 80 |
| `selbstverstaendlich` | `selbstverständlich` | 80 | accented spelling 74,679 vs 80 |
| `Fus` | `Fuß` | 78 | accented spelling 867 vs 78 |
| `entschliessen` | `entschließen` | 78 | accented spelling 4,797 vs 78 |
| `Blumenstrauss` | `Blumenstrauß` | 78 | accented spelling 1,735 vs 78 |
| `aelter` | `alt` | 78 | accented spelling 9,451 vs 78 |
| `Mohring` | `Möhring` | 78 | accented spelling 463 vs 78 |
| `ausserirdisch` | `außerirdisch` | 77 | accented spelling 1,473 vs 77 |
| `lastig` | `lästig` | 76 | accented spelling 6,996 vs 76 |
| `spriessen` | `sprießen` | 76 | accented spelling 1,325 vs 76 |
| `mocht` | `möchten` | 76 | accented spelling 600 vs 76 |
| `LASS` | `lassen` | 75 | accented spelling 1,548 vs 75 |
| `Geniesst` | `genießen` | 75 | accented spelling 6,733 vs 75 |
| `Roeder` | `Röder` | 74 | accented spelling 480 vs 74 |
| `Zuschlage` | `Zuschlag` | 73 | accented spelling 1,339 vs 73 |
| `namlich` | `nämlich` | 73 | accented spelling 93,205 vs 73 |
| `Massnahmenpaket` | `Maßnahmenpaket` | 73 | accented spelling 688 vs 73 |
| `zellular` | `zellulär` | 73 | accented spelling 486 vs 73 |
| `hoeher` | `hoch` | 73 | accented spelling 26,456 vs 73 |
| `gunther` | `Günther` | 73 | accented spelling 8,814 vs 73 |
| `Bussgeld` | `Bußgeld` | 73 | accented spelling 4,401 vs 73 |
| `abzuglich` | `abzüglich` | 72 | accented spelling 2,690 vs 72 |
| `Graeber` | `Grab` | 72 | accented spelling 2,098 vs 72 |
| `Standfuss` | `Standfuß` | 72 | accented spelling 1,793 vs 72 |
| `Neustadter` | `Neustädter` | 72 | accented spelling 995 vs 72 |
| `verschliesst` | `verschließen` | 72 | accented spelling 665 vs 72 |
| `gangen` | `Gang` | 72 | accented spelling 1,023 vs 72 |
| `Grossmacht` | `Großmacht` | 72 | accented spelling 741 vs 72 |
| `Jorg` | `Jörg` | 72 | accented spelling 15,919 vs 72 |
| `Aussenpool` | `Außenpool` | 72 | accented spelling 2,364 vs 72 |
| `ermoeglicht` | `ermöglichen` | 72 | accented spelling 51,980 vs 72 |
| `Aussendienstmitarbeiter` | `Außendienstmitarbeiter` | 72 | accented spelling 1,064 vs 72 |
| `Ganzkoerpermassage` | `Ganzkörpermassage` | 72 | accented spelling 620 vs 72 |
| `Grafe` | `Gräfe` | 71 | accented spelling 432 vs 71 |
| `enthalt` | `enthalten` | 71 | accented spelling 49,887 vs 71 |
| `Mariae` | `Maria` | 71 | accented spelling 469 vs 71 |
| `massvoll` | `maßvoll` | 70 | accented spelling 521 vs 70 |
| `Sunde` | `Sünde` | 70 | accented spelling 9,804 vs 70 |
| `gegenwartig` | `gegenwärtig` | 69 | accented spelling 13,234 vs 69 |
| `scheissegal` | `scheißegal` | 69 | accented spelling 542 vs 69 |
| `Schiesserei` | `Schießerei` | 69 | accented spelling 1,128 vs 69 |
| `damon` | `Dämon` | 69 | accented spelling 3,671 vs 69 |
| `Uebernachtung` | `Übernachtung` | 69 | accented spelling 19,896 vs 69 |
| `duerfte` | `dürfen` | 68 | accented spelling 26,043 vs 68 |
| `Debut-Album` | `Debütalbum` | 68 | accented spelling 365 vs 68 |
| `erschiessen` | `erschießen` | 68 | accented spelling 4,595 vs 68 |
| `schmeiss` | `schmeißen` | 67 | accented spelling 488 vs 67 |
| `Durkheim` | `Dürkheim` | 67 | accented spelling 760 vs 67 |
| `Todesfalle` | `Todesfall` | 66 | accented spelling 2,144 vs 66 |
| `Bohm` | `Böhm` | 66 | accented spelling 2,196 vs 66 |
| `Weissbier` | `Weißbier` | 66 | accented spelling 623 vs 66 |
| `grundsaetzlich` | `grundsätzlich` | 66 | accented spelling 86,678 vs 66 |
| `aufreissen` | `aufreißen` | 66 | accented spelling 1,825 vs 66 |
| `Parfumerie` | `Parfümerie` | 66 | accented spelling 1,018 vs 66 |
| `Huter` | `Hüter` | 66 | accented spelling 1,973 vs 66 |
| `Grusswort` | `Grußwort` | 66 | accented spelling 2,828 vs 66 |
| `Draeger` | `Dräger` | 66 | accented spelling 1,104 vs 66 |
| `Heisser` | `heiß` | 65 | accented spelling 2,918 vs 65 |
| `Lammer` | `Lamm` | 65 | accented spelling 382 vs 65 |
| `Eheschliessung` | `Eheschließung` | 64 | accented spelling 2,208 vs 64 |
| `dufte` | `Duft` | 64 | accented spelling 2,370 vs 64 |
| `Resumee` | `Resümee` | 64 | accented spelling 1,760 vs 64 |
| `Praxisnahe` | `Praxisnähe` | 64 | accented spelling 422 vs 64 |
| `Fussballclub` | `Fußballclub` | 64 | accented spelling 425 vs 64 |
| `Fussbad` | `Fußbad` | 64 | accented spelling 767 vs 64 |
| `zugegebenermassen` | `zugegebenermaßen` | 64 | accented spelling 1,747 vs 64 |
| `Karcher` | `Kärcher` | 64 | accented spelling 1,636 vs 64 |
| `praesentiert` | `präsentieren` | 64 | accented spelling 29,000 vs 64 |
| `Dobel` | `Döbel` | 64 | accented spelling 466 vs 64 |
| `getauscht` | `täuschen` | 63 | accented spelling 1,013 vs 63 |
| `heisst` | `heißen` | 63 | accented spelling 73,594 vs 63 |
| `Boller` | `Böller` | 63 | accented spelling 1,011 vs 63 |
| `Waechter` | `Wächter` | 63 | accented spelling 3,509 vs 63 |
| `Menuepunkt` | `Menüpunkt` | 63 | accented spelling 5,730 vs 63 |
| `Aufzahlung` | `Aufzählung` | 63 | accented spelling 2,423 vs 63 |
| `einschliessen` | `einschließen` | 63 | accented spelling 6,977 vs 63 |
| `ueblich` | `üblich` | 63 | accented spelling 37,443 vs 63 |
| `Zollner` | `Zöllner` | 63 | accented spelling 1,085 vs 63 |
| `SCHLIESSEN` | `schließen` | 63 | accented spelling 76,004 vs 63 |
| `abschliesst` | `abschließen` | 63 | accented spelling 1,409 vs 63 |
| `wegschmeissen` | `wegschmeißen` | 62 | accented spelling 810 vs 62 |
| `worth` | `Wörth` | 62 | accented spelling 1,676 vs 62 |
| `Gauss` | `Gauß` | 62 | accented spelling 380 vs 62 |
| `aufdrucken` | `aufdrücken` | 62 | accented spelling 805 vs 62 |
| `Zuechter` | `Züchter` | 62 | accented spelling 5,109 vs 62 |
| `Gruenwald` | `Grünwald` | 62 | accented spelling 1,057 vs 62 |
| `Fussballfeld` | `Fußballfeld` | 61 | accented spelling 586 vs 61 |
| `saemtlich` | `sämtlich` | 61 | accented spelling 35,474 vs 61 |
| `urspruenglich` | `ursprünglich` | 61 | accented spelling 49,422 vs 61 |
| `Gliedmasse` | `Gliedmaße` | 61 | accented spelling 983 vs 61 |
| `oesterreichischen` | `österreichisch` | 61 | accented spelling 12,918 vs 61 |
| `Grossbritannien` | `Großbritannien` | 61 | accented spelling 25,909 vs 61 |
| `Schliessen` | `schließen` | 61 | accented spelling 76,004 vs 61 |
| `KOEHLER` | `Köhler` | 61 | accented spelling 3,861 vs 61 |
| `enthaelt` | `enthalten` | 60 | accented spelling 49,887 vs 60 |
| `aufgiessen` | `aufgießen` | 60 | accented spelling 1,658 vs 60 |
| `zukunftig` | `zukünftig` | 60 | accented spelling 37,879 vs 60 |
| `Loew` | `Löw` | 60 | accented spelling 3,466 vs 60 |

### Possible second spellings, not yet reviewed: 19

Kept lemmas that differ only in accents, hyphens or spaces. Merge the rarer spelling, or mark it `keep` when it is a word of its own.

- `schon` / `schön`
- `nutzen` / `nützen`
- `fallen` / `fällen`
- `zählen` / `zahlen`
- `fördern` / `fordern`
- `achten` / `ächten`
- `Bürger` / `Burger`
- `drücken` / `drucken`
- `verbunden` / `verbünden`
- `Förderung` / `Forderung`
- `Zahlung` / `Zählung`
- `lauten` / `läuten`
- `auslösen` / `auslosen`
- `ausdrücken` / `ausdrucken`
- `vertraglich` / `verträglich`
- `Währung` / `Wahrung`
- `auszahlen` / `auszählen`
- `schwul` / `schwül`
- `Bewährung` / `Bewahrung`

### Dropped by 2+ flags: random sample of 0 of 0 in the window

| rank | lemma | flags |
|---:|---|---|

### Single flag, not yet reviewed: 0 (kept until reviewed)


Reviewed decisions applied in the window: 21,420 (keep 11,496, drop 9,924); review merges: 6,511.

## Convergence

One row per counted shard: the shards counted so far, in the order they finished. Per band N: **chg** = share of the top N not in the previous checkpoint's top N; **shift** = median |rank shift| of the lemmas in both; **f@N** = raw frequency at rank N; **split** = split-half disagreement (1 - overlap of the top N ranked from half A against half B, shards dealt alternately within each source; a source with an odd count leaves its newest shard out). Stopping rule: 3 consecutive full-mix checkpoints with split <= 5% at 20k and <= 10% at 50k.

| tokens | per source | mix | 5k chg | 5k shift | f@5k | 5k split | 10k chg | 10k shift | f@10k | 10k split | 20k chg | 20k shift | f@20k | 20k split | 50k chg | 50k shift | f@50k | 50k split | stop |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1,863,966 | hplt-v2-de 1,863,966 | partial (lacks hplt-v2-de-deep, tatoeba-deu) | - | - | 26 | - | - | - | 10 | - | - | - | 4 | - | - | - | 1 | - | 0/3 |
| 4,707,931 | hplt-v2-de 1,863,966, tatoeba-deu 2,843,965 | partial (lacks hplt-v2-de-deep, tatoeba-deu) | 19.4% | 623 | 53 | - | 18.8% | 1,122 | 19 | - | 20.3% | 2,178 | 7 | - | 19.9% | 6,702 | 2 | - | 0/3 |
| 6,648,553 | hplt-v2-de 3,804,588, tatoeba-deu 2,843,965 | partial (lacks hplt-v2-de-deep, tatoeba-deu) | 8.0% | 232 | 81 | 17.6% | 9.2% | 443 | 29 | 24.8% | 12.6% | 956 | 10 | 36.6% | 21.0% | 3,316 | 3 | 53.3% | 0/3 |
| 9,952,170 | hplt-v2-de 3,804,588, tatoeba-deu 6,147,582 | partial (lacks hplt-v2-de-deep) | 7.3% | 276 | 115 | 12.4% | 7.8% | 502 | 40 | 16.1% | 8.8% | 979 | 13 | 24.0% | 10.2% | 2,967 | 4 | 42.4% | 0/3 |
| 11,783,415 | hplt-v2-de 5,635,833, tatoeba-deu 6,147,582 | partial (lacks hplt-v2-de-deep) | 3.9% | 136 | 142 | 12.4% | 4.1% | 252 | 50 | 16.1% | 6.0% | 509 | 17 | 24.0% | 10.3% | 1,749 | 5 | 42.4% | 0/3 |
| 13,567,985 | hplt-v2-de 7,420,403, tatoeba-deu 6,147,582 | partial (lacks hplt-v2-de-deep) | 2.8% | 107 | 168 | 9.0% | 3.3% | 199 | 59 | 12.7% | 4.8% | 416 | 20 | 19.8% | 8.4% | 1,450 | 6 | 37.1% | 0/3 |
| 15,466,584 | hplt-v2-de 9,319,002, tatoeba-deu 6,147,582 | partial (lacks hplt-v2-de-deep) | 2.3% | 73 | 194 | 9.0% | 2.6% | 140 | 68 | 12.7% | 3.7% | 314 | 24 | 19.8% | 6.9% | 1,168 | 7 | 37.1% | 0/3 |
| 17,374,230 | hplt-v2-de 11,226,648, tatoeba-deu 6,147,582 | partial (lacks hplt-v2-de-deep) | 1.8% | 57 | 220 | 8.7% | 2.6% | 118 | 78 | 12.1% | 3.5% | 283 | 27 | 18.5% | 6.3% | 1,125 | 8 | 34.7% | 0/3 |
| 28,498,879 | hplt-v2-de 22,351,297, tatoeba-deu 6,147,582 | partial (lacks hplt-v2-de-deep) | 4.7% | 172 | 375 | 7.0% | 5.6% | 315 | 134 | 9.7% | 7.1% | 636 | 47 | 14.6% | 13.3% | 2,000 | 13 | 29.2% | 0/3 |
| 34,992,943 | hplt-v2-de 28,845,361, tatoeba-deu 6,147,582 | partial (lacks hplt-v2-de-deep) | 1.7% | 52 | 465 | 6.0% | 2.1% | 103 | 165 | 8.5% | 3.0% | 242 | 58 | 13.0% | 6.1% | 922 | 16 | 26.6% | 0/3 |
| 60,483,323 | hplt-v2-de 54,335,741, tatoeba-deu 6,147,582 | partial (lacks hplt-v2-de-deep) | 3.0% | 85 | 809 | 4.7% | 3.6% | 173 | 293 | 6.8% | 5.0% | 388 | 102 | 10.1% | 10.1% | 1,350 | 28 | 21.5% | 0/3 |
| 86,126,086 | hplt-v2-de 79,978,504, tatoeba-deu 6,147,582 | partial (lacks hplt-v2-de-deep) | 2.5% | 55 | 1,144 | 4.9% | 2.5% | 107 | 411 | 6.3% | 3.2% | 239 | 143 | 9.2% | 7.0% | 859 | 40 | 19.9% | 0/3 |
| 112,778,329 | hplt-v2-de 106,630,747, tatoeba-deu 6,147,582 | partial (lacks hplt-v2-de-deep) | 1.1% | 29 | 1,507 | 4.0% | 1.4% | 63 | 541 | 5.0% | 2.0% | 152 | 189 | 7.4% | 4.7% | 616 | 52 | 17.1% | 0/3 |
| 158,035,038 | hplt-v2-de 151,887,456, tatoeba-deu 6,147,582 | partial (lacks hplt-v2-de-deep) | 1.2% | 29 | 2,112 | 3.4% | 1.6% | 63 | 759 | 4.2% | 2.0% | 157 | 266 | 6.2% | 4.8% | 610 | 72 | 15.0% | 0/3 |
| 159,834,666 | hplt-v2-de 153,687,084, tatoeba-deu 6,147,582 | partial (lacks hplt-v2-de-deep) | 0.1% | 3 | 2,138 | 3.3% | 0.1% | 7 | 768 | 4.2% | 0.2% | 18 | 270 | 6.1% | 0.6% | 71 | 73 | 14.9% | 0/3 |
| 194,096,983 | hplt-v2-de 187,949,401, tatoeba-deu 6,147,582 | partial (lacks hplt-v2-de-deep) | 0.7% | 18 | 2,607 | 3.0% | 0.9% | 38 | 933 | 4.0% | 1.2% | 97 | 328 | 5.7% | 3.0% | 396 | 88 | 13.5% | 0/3 |
| 247,899,747 | hplt-v2-de-deep 9,444,299, hplt-v2-de 232,307,866, tatoeba-deu 6,147,582 | full | 0.6% | 17 | 3,326 | 2.7% | 1.1% | 38 | 1,194 | 3.5% | 1.2% | 100 | 419 | 5.0% | 3.3% | 406 | 113 | 12.4% | 0/3 |
| 303,434,138 | hplt-v2-de-deep 53,687,097, hplt-v2-de 243,599,459, tatoeba-deu 6,147,582 | full | 0.7% | 16 | 4,078 | 2.2% | 0.9% | 35 | 1,475 | 3.2% | 1.2% | 88 | 515 | 4.4% | 2.8% | 345 | 138 | 11.4% | 0/3 |
| 369,363,407 | hplt-v2-de-deep 109,382,334, hplt-v2-de 253,833,491, tatoeba-deu 6,147,582 | full | 0.5% | 13 | 4,973 | 2.1% | 0.6% | 28 | 1,798 | 2.6% | 0.9% | 71 | 630 | 4.0% | 2.3% | 290 | 169 | 10.3% | 0/3 |
| 417,494,367 | hplt-v2-de-deep 130,693,920, hplt-v2-de 280,652,865, tatoeba-deu 6,147,582 | full | 0.3% | 8 | 5,628 | 1.8% | 0.5% | 18 | 2,033 | 2.5% | 0.6% | 50 | 713 | 3.7% | 1.7% | 213 | 191 | 9.7% | 1/3 |
| 448,529,831 | hplt-v2-de-deep 161,729,384, hplt-v2-de 280,652,865, tatoeba-deu 6,147,582 | full | 0.2% | 6 | 6,041 | 1.8% | 0.4% | 15 | 2,186 | 2.4% | 0.5% | 38 | 768 | 3.6% | 1.2% | 158 | 205 | 9.4% | 2/3 |
| 452,606,888 | hplt-v2-de-deep 165,806,441, hplt-v2-de 280,652,865, tatoeba-deu 6,147,582 | full | 0.0% | 2 | 6,092 | 1.8% | 0.1% | 4 | 2,206 | 2.4% | 0.2% | 11 | 774 | 3.5% | 0.3% | 44 | 207 | 9.4% | 3/3 |

Decision: **stop** at 452,606,888 tokens.
Final list: 452,606,888 tokens (full).

### Calibration

Each checkpoint's full-data top N against the final list's top N (**vs final**: share of the final top N not in the checkpoint's), next to its split-half disagreement. If split-half estimates the remaining change, split ~ 2 x vs final.

| tokens | 5k split | 5k vs final | 5k ratio | 10k split | 10k vs final | 10k ratio | 20k split | 20k vs final | 20k ratio | 50k split | 50k vs final | 50k ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1,863,966 | - | 10.4% | - | - | 15.8% | - | - | 25.4% | - | - | 41.3% | - |
| 4,707,931 | - | 19.3% | - | - | 19.8% | - | - | 24.0% | - | - | 37.5% | - |
| 6,648,553 | 17.6% | 13.8% | 1.27 | 24.8% | 15.4% | 1.61 | 36.6% | 19.8% | 1.85 | 53.3% | 32.6% | 1.64 |
| 9,952,170 | 12.4% | 19.4% | 0.64 | 16.1% | 19.2% | 0.84 | 24.0% | 22.0% | 1.09 | 42.4% | 31.9% | 1.33 |
| 11,783,415 | 12.4% | 16.2% | 0.77 | 16.1% | 16.1% | 1.00 | 24.0% | 19.1% | 1.26 | 42.4% | 29.0% | 1.46 |
| 13,567,985 | 9.0% | 13.9% | 0.65 | 12.7% | 14.2% | 0.89 | 19.8% | 17.1% | 1.16 | 37.1% | 26.8% | 1.38 |
| 15,466,584 | 9.0% | 12.1% | 0.75 | 12.7% | 12.7% | 1.00 | 19.8% | 15.5% | 1.28 | 37.1% | 25.2% | 1.47 |
| 17,374,230 | 8.7% | 11.2% | 0.77 | 12.1% | 11.8% | 1.03 | 18.5% | 14.6% | 1.26 | 34.7% | 24.2% | 1.43 |
| 28,498,879 | 7.0% | 7.4% | 0.95 | 9.7% | 8.1% | 1.20 | 14.6% | 10.9% | 1.33 | 29.2% | 19.9% | 1.47 |
| 34,992,943 | 6.0% | 6.2% | 0.97 | 8.5% | 7.0% | 1.21 | 13.0% | 9.8% | 1.34 | 26.6% | 18.4% | 1.44 |
| 60,483,323 | 4.7% | 4.2% | 1.12 | 6.8% | 5.1% | 1.32 | 10.1% | 7.4% | 1.35 | 21.5% | 14.7% | 1.46 |
| 86,126,086 | 4.9% | 3.9% | 1.26 | 6.3% | 4.7% | 1.35 | 9.2% | 6.8% | 1.34 | 19.9% | 13.8% | 1.44 |
| 112,778,329 | 4.0% | 3.2% | 1.27 | 5.0% | 4.1% | 1.22 | 7.4% | 6.0% | 1.23 | 17.1% | 12.3% | 1.39 |
| 158,035,038 | 3.4% | 2.5% | 1.33 | 4.2% | 3.5% | 1.21 | 6.2% | 5.2% | 1.20 | 15.0% | 10.6% | 1.41 |
| 159,834,666 | 3.3% | 2.5% | 1.33 | 4.2% | 3.5% | 1.22 | 6.1% | 5.1% | 1.19 | 14.9% | 10.5% | 1.41 |
| 194,096,983 | 3.0% | 2.1% | 1.41 | 4.0% | 3.2% | 1.26 | 5.7% | 4.7% | 1.20 | 13.5% | 9.6% | 1.41 |
| 247,899,747 | 2.7% | 1.9% | 1.39 | 3.5% | 2.9% | 1.20 | 5.0% | 4.3% | 1.16 | 12.4% | 8.5% | 1.46 |
| 303,434,138 | 2.2% | 1.5% | 1.46 | 3.2% | 2.5% | 1.27 | 4.4% | 3.9% | 1.14 | 11.4% | 7.6% | 1.50 |
| 369,363,407 | 2.1% | 1.3% | 1.61 | 2.6% | 2.2% | 1.19 | 4.0% | 3.5% | 1.13 | 10.3% | 6.7% | 1.54 |
| 417,494,367 | 1.8% | 1.2% | 1.52 | 2.5% | 2.0% | 1.28 | 3.7% | 3.2% | 1.13 | 9.7% | 6.1% | 1.60 |
| 448,529,831 | 1.8% | 1.2% | 1.53 | 2.4% | 1.8% | 1.34 | 3.6% | 3.2% | 1.13 | 9.4% | 6.0% | 1.57 |
| 452,606,888 | 1.8% | 1.2% | 1.59 | 2.4% | 1.8% | 1.34 | 3.5% | 3.2% | 1.13 | 9.4% | 6.0% | 1.56 |

