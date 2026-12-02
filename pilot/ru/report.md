# Review report: ru (pilot)

- Ranking score: `frequency`; 92,887 candidate lemmas ranked.
- Tokens counted: 2,062,831 in 5,310 documents, 10 shards, 100 dispersion parts.
- Lemma release: `honeyeater_lemma_ru` 1.10.0 (sha256 `f6f2f0ade79ccf4e`); fallback `spacy-list`, units on; honeyeater `6fecf5c7ee6d`.

## Corpus and hygiene

| source | shards | documents | lines kept | tokens | dropped by hygiene |
|---|---|---|---|---|---|
| hplt-v2-ru | 8 | 3,736 | 69,282 | 1,568,022 | alpha 1,550, exact_dup 2,254, gap 1,847, langid 3,093, length 9,684, near_dup 838 |
| tatoeba-rus | 2 | 1,574 | 78,302 | 494,809 | alpha 14, gap 8, length 109, near_dup 267 |

Japanese-style host tokens (an ending that took its host's lemma): 0. Occurrences not counted (punctuation, a lemma failing the language pattern): 53,684. Sentences: 212,537.

## Units

Counted occurrences by kind: compound 6,457 (0.31%), compound1 65,946 (3.20%), construction 26,335 (1.28%), phrase 36,736 (1.78%), word 1,927,357 (93.43%). A compound replaces its member words (a compound is a word); a phrase or construction counts next to its member words.

| unit type | distinct headwords found | occurrences found |
|---|---|---|
| compound | 2,198 | 73,897 |
| construction | 26 | 26,568 |
| phrase | 866 | 36,737 |

### Top compound units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `возможность` | 1,272 | 729 | 161 |
| `решение` | 1,185 | 645 | 195 |
| `развитие` | 1,008 | 434 | 228 |
| `использование` | 956 | 476 | 243 |
| `проведение` | 926 | 293 | 240 |
| `лечение` | 841 | 200 | 282 |
| `изменение` | 734 | 327 | 339 |
| `предложение` | 718 | 485 | 346 |
| `требование` | 703 | 310 | 360 |
| `получение` | 636 | 271 | 405 |
| `пользователь` | 611 | 230 | 433 |
| `безопасность` | 577 | 284 | 486 |
| `создание` | 536 | 319 | 519 |
| `применение` | 535 | 274 | 423 |
| `вернуться` | 492 | 417 | 564 |
| `обеспечение` | 479 | 185 | 591 |
| `заявление` | 475 | 172 | 585 |
| `исследование` | 467 | 233 | 598 |
| `нарушение` | 453 | 181 | 619 |
| `название` | 442 | 290 | 645 |
| `представитель` | 441 | 273 | 652 |
| `оформление` | 430 | 197 | 666 |
| `необходимость` | 418 | 270 | 694 |
| `выполнение` | 398 | 190 | 739 |
| `Российская Федерация` | 397 | 153 | 741 |

### Top construction units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `можно + инфинитив` | 3,715 | 1,454 | 52 |
| `быть + краткое причастие` | 3,651 | 1,806 | 54 |
| `буду + инфинитив` | 3,222 | 1,549 | 63 |
| `бы + прошедшее` | 2,435 | 1,292 | 85 |
| `нужно + инфинитив` | 1,604 | 816 | 126 |
| `у кого-то есть` | 1,504 | 1,060 | 133 |
| `чтобы + прошедшее` | 1,381 | 882 | 173 |
| `сравнительная + чем` | 1,241 | 880 | 185 |
| `необходимо + инфинитив` | 1,027 | 480 | 224 |
| `следует + инфинитив` | 818 | 471 | 301 |
| `не … ничего` | 772 | 598 | 315 |
| `не … никогда` | 766 | 577 | 317 |
| `надо + инфинитив` | 718 | 487 | 344 |
| `стоит + инфинитив` | 612 | 403 | 432 |
| `не … никто` | 606 | 489 | 439 |
| `у кого-то нет` | 591 | 485 | 449 |
| `нельзя + инфинитив` | 465 | 316 | 601 |
| `придётся + инфинитив` | 396 | 322 | 747 |
| `давай + глагол` | 380 | 325 | 782 |
| `невозможно + инфинитив` | 177 | 154 | 1695 |
| `приходится + инфинитив` | 133 | 115 | 2167 |
| `пусть + глагол` | 125 | 100 | 2274 |
| `бы … ни + прошедшее` | 121 | 116 | 2337 |
| `кому-то + N + лет` | 70 | 67 | 3535 |
| `не … нигде` | 27 | 25 | 6869 |

### Top phrase units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `если … то` | 1,417 | 712 | 148 |
| `а также` | 1,394 | 749 | 154 |
| `во время` | 702 | 471 | 361 |
| `при этом` | 681 | 424 | 366 |
| `в течение` | 650 | 365 | 390 |
| `потому что` | 640 | 452 | 398 |
| `с помощью` | 613 | 375 | 429 |
| `так как` | 563 | 383 | 485 |
| `не только … но и` | 552 | 413 | 496 |
| `в соответствии с` | 540 | 227 | 513 |
| `в качестве` | 500 | 321 | 552 |
| `в том числе` | 487 | 291 | 572 |
| `для того чтобы` | 432 | 291 | 664 |
| `как … так и` | 409 | 317 | 711 |
| `в виде` | 358 | 217 | 827 |
| `зависеть от чего-то` | 353 | 264 | 839 |
| `кроме того` | 351 | 259 | 847 |
| `в результате` | 343 | 233 | 869 |
| `то есть` | 338 | 208 | 886 |
| `таким образом` | 320 | 237 | 937 |
| `в случае` | 309 | 180 | 963 |
| `вместе с` | 287 | 226 | 1058 |
| `в рамках` | 277 | 192 | 1098 |
| `в зависимости от` | 268 | 189 | 1141 |
| `в связи с` | 251 | 172 | 1204 |

## Co-occurrence (association) table

2,024,766 tokens, 212,537 sentences. After merging and dropping items seen fewer than 5 times: 106,078 items (unigrams, UPOS votes, n-grams, pairs); 60,147 n-grams and pairs scored (n2 45,095, n3 12,326, n4 2,726). Shipped: 35,068 rows, 0.6 MB gzipped (`ru.cooc.tsv.gz`). Measures and the selection are in README §Co-occurrence.

### Labelling queue: top associated combinations not on the unit list

`ru.cooc-queue.tsv` holds 2,000; the first 50 here.

| # | kind | keys | head | f | docs | PMI min | NPMI min | G2 min | extends listed |
|---|---|---|---|---|---|---|---|---|---|
| 1 | n | `не знать` |  | 1,067 | 710 | 4.71 | 0.43 | 5,413 |  |
| 2 | n | `вы мочь` |  | 861 | 555 | 5.01 | 0.45 | 4,516 |  |
| 3 | n | `земельный участок` |  | 293 | 35 | 10.92 | 0.86 | 4,278 |  |
| 4 | n | `я хотеть` |  | 714 | 535 | 4.68 | 0.41 | 3,443 |  |
| 5 | n | `иностранный гражданин` |  | 255 | 12 | 9.86 | 0.76 | 3,216 |  |
| 6 | n | `республика казахстан` |  | 210 | 12 | 10.79 | 0.81 | 2,955 |  |
| 7 | n | `информация о` |  | 416 | 231 | 6.12 | 0.50 | 2,862 |  |
| 8 | n | `я не мочь` |  | 487 | 384 | 4.86 | 0.40 | 2,481 |  |
| 9 | n | `миграционный учёт` |  | 168 | 3 | 10.91 | 0.80 | 2,438 |  |
| 10 | n | `на сайт` |  | 526 | 274 | 4.29 | 0.36 | 2,313 |  |
| 11 | n | `ещё один` |  | 356 | 274 | 5.77 | 0.46 | 2,221 |  |
| 12 | n | `год назад` |  | 261 | 223 | 7.01 | 0.54 | 2,192 |  |
| 13 | n | `предназначить для` |  | 238 | 150 | 6.84 | 0.52 | 2,098 |  |
| 14 | n | `долл. сша` |  | 124 | 3 | 11.79 | 0.84 | 2,046 |  |
| 15 | n | `по сертификация` |  | 255 | 3 | 6.51 | 0.50 | 2,003 |  |
| 16 | n | `я думать` |  | 362 | 301 | 5.02 | 0.40 | 1,931 |  |
| 17 | n | `пенсионный фонд` |  | 138 | 8 | 10.91 | 0.79 | 1,926 |  |
| 18 | n | `хотеть бы` |  | 297 | 237 | 5.91 | 0.46 | 1,906 |  |
| 19 | n | `находиться в` |  | 505 | 345 | 3.64 | 0.30 | 1,838 |  |
| 20 | n | `на территория` |  | 341 | 203 | 4.87 | 0.39 | 1,835 |  |
| 21 | n | `федеральный закон` |  | 154 | 51 | 9.50 | 0.69 | 1,806 |  |
| 22 | n | `разница между` |  | 138 | 62 | 10.06 | 0.73 | 1,758 |  |
| 23 | n | `большой количество` |  | 204 | 160 | 7.41 | 0.56 | 1,749 |  |
| 24 | n | `транспортный средство` |  | 139 | 56 | 9.98 | 0.72 | 1,735 |  |
| 25 | n | `тысяча рубль` |  | 168 | 96 | 8.25 | 0.61 | 1,643 |  |
| 26 | n | `дать мне` |  | 221 | 198 | 6.58 | 0.50 | 1,637 |  |
| 27 | n | `внешний вид` |  | 157 | 111 | 8.36 | 0.61 | 1,578 |  |
| 28 | n | `мне нравиться` |  | 200 | 170 | 6.75 | 0.51 | 1,534 |  |
| 29 | n | `система менеджмент` |  | 121 | 4 | 9.65 | 0.69 | 1,520 |  |
| 30 | n | `русский язык` |  | 149 | 92 | 8.51 | 0.62 | 1,514 |  |
| 31 | n | `доступ к` |  | 178 | 96 | 6.88 | 0.51 | 1,466 |  |
| 32 | n | `подходить для` |  | 211 | 124 | 5.92 | 0.45 | 1,427 |  |
| 33 | n | `один из самый` |  | 192 | 176 | 6.62 | 0.50 | 1,422 |  |
| 34 | n | `я хотеть бы` |  | 189 | 146 | 6.21 | 0.46 | 1,414 |  |
| 35 | n | `не хотеть` |  | 481 | 392 | 3.31 | 0.27 | 1,407 |  |
| 36 | n | `не смочь` |  | 322 | 285 | 4.28 | 0.34 | 1,398 |  |
| 37 | n | `страховый пенсия` |  | 103 | 3 | 10.55 | 0.74 | 1,372 |  |
| 38 | n | `правовой акт` |  | 99 | 18 | 10.86 | 0.76 | 1,362 |  |
| 39 | n | `изложить в следующий редакция` |  | 69 | 5 | 13.72 | 0.92 | 1,351 |  |
| 40 | n | `официальный сайт` |  | 128 | 86 | 8.57 | 0.61 | 1,319 |  |
| 41 | n | `прибор учёт` |  | 124 | 11 | 8.84 | 0.63 | 1,317 |  |
| 42 | n | `я не знать` |  | 260 | 221 | 4.83 | 0.37 | 1,308 |  |
| 43 | n | `английский язык` |  | 126 | 114 | 8.58 | 0.61 | 1,292 |  |
| 44 | n | `ты должен` |  | 265 | 223 | 4.80 | 0.37 | 1,284 |  |
| 45 | n | `вы смочь` |  | 197 | 159 | 5.90 | 0.44 | 1,268 |  |
| 46 | n | `прошлый год` |  | 172 | 150 | 6.45 | 0.48 | 1,268 |  |
| 47 | n | `в школа` |  | 371 | 316 | 3.50 | 0.28 | 1,265 |  |
| 48 | n | `сведения о` |  | 162 | 55 | 6.55 | 0.48 | 1,229 |  |
| 49 | n | `жить в` |  | 403 | 351 | 3.26 | 0.27 | 1,222 |  |
| 50 | n | `играть в теннис` |  | 86 | 80 | 10.86 | 0.75 | 1,222 | играть во что-то |

### Verb pairs in the queue

_none_

## Rank shifts against the live snapshot (`reference/lemmas/ru.json`)

_No live snapshot to compare with._

## Ported frequer checks

### Form-ratio outliers (1)

A surface form far more frequent than the lemma's median form.

| rank | lemma | freq | detail |
|---|---|---|---|
| 12 | `он` | 11,253 | median form 1; `он` 11,251 (11251x) |

### Singular/plural mismatch (390)

Lemma looks like a plural whose stripped form maps to another listed lemma.

| rank | lemma | freq | detail |
|---|---|---|---|
| 9 | `для` | 14,899 | `дл` lemmatises to `дл` (rank 37,190) |
| 24 | `или` | 8,023 | `ил` lemmatises to `ил` (rank 38,034) |
| 31 | `при` | 6,038 | `пр` lemmatises to `пр` (rank 4,237) |
| 34 | `она` | 5,387 | `он` lemmatises to `он` (rank 12) |
| 44 | `два` | 4,428 | `дв` lemmatises to `дв` (rank 37,007) |
| 56 | `они` | 3,547 | `он` lemmatises to `он` (rank 12) |
| 69 | `когда` | 3,026 | `когд` lemmatises to `когд` (rank 69,759) |
| 75 | `три` | 2,820 | `тр` lemmatises to `тр` (rank 21,638) |
| 147 | `статья` | 1,422 | `стать` lemmatises to `стать` (rank 90) |
| 227 | `девушка` | 1,011 | `девушк` lemmatises to `девушкй` (rank 64,956) |
| 264 | `имя` | 906 | `им` lemmatises to `им` (rank 152) |
| 304 | `семья` | 793 | `семь` lemmatises to `семь` (rank 290) |
| 358 | `Мэри` | 703 | `Мэр` lemmatises to `мэр` (rank 3,362) |
| 371 | `основа` | 674 | `основ` lemmatises to `осн` (rank 8,709) |
| 467 | `хотя` | 577 | `хот` lemmatises to `хот` (rank 31,921) |
| 497 | `технология` | 552 | `технологи` lemmatises to `технолог` (rank 43,730) |
| 520 | `благодаря` | 535 | `благодар` lemmatises to `благодар` (rank 60,581) |
| 528 | `почти` | 526 | `почт` lemmatises to `почта` (rank 1,565) |
| 531 | `тема` | 521 | `тем` lemmatises to `тот` (rank 60) |
| 532 | `среди` | 520 | `сред` lemmatises to `сред` (rank 5,713) |
| 588 | `идея` | 472 | `иде` lemmatises to `ид` (rank 67,889) |
| 677 | `вести` | 424 | `вест` lemmatises to `весто` (rank 61,661) |
| 702 | `сестра` | 414 | `сестр` lemmatises to `сестр` (rank 21,431) |
| 706 | `снова` | 413 | `снов` lemmatises to `сон` (rank 800) |
| 766 | `жена` | 387 | `жен` lemmatises to `женный` (rank 28,196) |

_365 more not shown._

### Lemma consistency (652)

Lemma that, met alone, lemmatises to another listed lemma (single words, so a hint, not a verdict).

| rank | lemma | freq | detail |
|---|---|---|---|
| 113 | `чем` | 1,797 | alone, `чем` lemmatises to `что` (rank 7) |
| 181 | `многий` | 1,223 | alone, `многий` lemmatises to `многия` (rank 72,788) |
| 211 | `услуга` | 1,084 | alone, `услуга` lemmatises to `услуг` (rank 5,175) |
| 262 | `минута` | 915 | alone, `минута` lemmatises to `минут` (rank 16,534) |
| 560 | `есть` | 496 | alone, `есть` lemmatises to `быть` (rank 6) |
| 721 | `выплата` | 406 | alone, `выплата` lemmatises to `выплат` (rank 4,564) |
| 754 | `соответствующий` | 393 | alone, `соответствующий` lemmatises to `соответствуть` (rank 10,773) |
| 821 | `дома` | 361 | alone, `дома` lemmatises to `дом` (rank 100) |
| 877 | `политика` | 339 | alone, `политика` lemmatises to `политик` (rank 3,328) |
| 898 | `оттенок` | 335 | alone, `оттенок` lemmatises to `оттенка` (rank 4,733) |
| 1010 | `бумага` | 297 | alone, `бумага` lemmatises to `бумаг` (rank 7,822) |
| 1067 | `рамки` | 284 | alone, `рамки` lemmatises to `рамка` (rank 2,891) |
| 1104 | `обязательно` | 276 | alone, `обязательно` lemmatises to `обязательный` (rank 644) |
| 1127 | `стандарт` | 272 | alone, `стандарт` lemmatises to `стандарта` (rank 9,884) |
| 1134 | `сфера` | 270 | alone, `сфера` lemmatises to `сфёр` (rank 25,362) |
| 1148 | `свежий` | 267 | alone, `свежий` lemmatises to `свежиитй` (rank 13,431) |
| 1151 | `предел` | 266 | alone, `предел` lemmatises to `предеть` (rank 15,478) |
| 1174 | `дальнейший` | 259 | alone, `дальнейший` lemmatises to `дальний` (rank 3,651) |
| 1191 | `труба` | 256 | alone, `труба` lemmatises to `труб` (rank 17,179) |
| 1192 | `тем` | 255 | alone, `тем` lemmatises to `тот` (rank 60) |
| 1231 | `март` | 247 | alone, `март` lemmatises to `марта` (rank 39,142) |
| 1325 | `значит` | 228 | alone, `значит` lemmatises to `значить` (rank 1,948) |
| 1370 | `верхний` | 218 | alone, `верхний` lemmatises to `верхние` (rank 6,989) |
| 1377 | `рисунок` | 218 | alone, `рисунок` lemmatises to `рисунка` (rank 30,901) |
| 1451 | `указанный` | 207 | alone, `указанный` lemmatises to `указать` (rank 595) |

_627 more not shown._

### Short lemmas (111)

Check these are real words.

| rank | lemma | freq | detail |
|---|---|---|---|
| 1 | `в` | 68,459 | `в` -> `в`, `во` -> `в` |
| 2 | `и` | 56,118 | `и` -> `и` |
| 3 | `на` | 33,191 | `на` -> `на` |
| 4 | `не` | 30,244 | `не` -> `не` |
| 5 | `с` | 25,430 | `с` -> `с`, `со` -> `с`, `с.` -> `с`, `c` -> `с`, `сом` -> `с` |
| 8 | `я` | 17,348 | `я` -> `я` |
| 11 | `по` | 13,710 | `по` -> `по` |
| 12 | `он` | 11,253 | `он` -> `он`, `ону` -> `он`, `оне` -> `он` |
| 15 | `к` | 9,100 | `к` -> `к`, `ко` -> `к` |
| 18 | `из` | 8,976 | `из` -> `из`, `изо` -> `из` |
| 19 | `о` | 8,664 | `о` -> `о`, `об` -> `о`, `обо` -> `о`, `ого` -> `ой` |
| 20 | `от` | 8,623 | `от` -> `от`, `ото` -> `от` |
| 22 | `то` | 8,288 | `того` -> `то`, `тем` -> `тот`, `то` -> `то`, `том` -> `то`, `тому` -> `то` |
| 26 | `у` | 7,936 | `у` -> `у` |
| 27 | `а` | 7,815 | `а` -> `а` |
| 30 | `за` | 6,759 | `за` -> `за`, `зам` -> `за` |
| 32 | `вы` | 6,008 | `вы` -> `вы`, `ви` -> `вы` |
| 33 | `но` | 5,922 | `но` -> `но`, `нo` -> `но` |
| 36 | `мы` | 5,322 | `мы` -> `мы` |
| 37 | `ты` | 5,210 | `ты` -> `ты` |
| 40 | `их` | 4,719 | `них` -> `их`, `их` -> `их` |
| 43 | `до` | 4,494 | `до` -> `до` |
| 50 | `её` | 3,857 | `ее` -> `её`, `её` -> `её`, `неё` -> `её`, `нее` -> `её` |
| 64 | `же` | 3,159 | `же` -> `же`, `ж` -> `же` |
| 66 | `бы` | 3,064 | `б` -> `бы`, `бы` -> `бы` |

_86 more not shown._

### Case merges (228)

Non-lowercase lemmas, with the lowercase twin where one is listed.

| rank | lemma | freq | detail |
|---|---|---|---|
| 84 | `Том` | 2,427 | lowercase `том` is rank 7,998 (22): merge candidate |
| 145 | `Россия` | 1,439 | lowercase `россия` is rank 17,007 (7): merge candidate |
| 313 | `Москва` | 772 | lowercase `москва` is rank 4,018 (59): merge candidate |
| 362 | `РФ` | 697 | lowercase `рф` is rank 30,947 (3): merge candidate |
| 504 | `Украина` | 543 | lowercase `украина` is rank 31,713 (3): merge candidate |
| 758 | `Япония` | 390 | lowercase `япония` is rank 44,964 (2): merge candidate |
| 854 | `Казахстан` | 349 | lowercase `казахстан` is rank 68,897 (1): merge candidate |
| 1178 | `Европа` | 258 | lowercase `европа` is rank 17,936 (6): merge candidate |
| 1186 | `Александр` | 256 | lowercase `александр` is rank 59,185 (1): merge candidate |
| 1294 | `Китай` | 233 | lowercase `китай` is rank 18,115 (6): merge candidate |
| 1698 | `Израиль` | 176 | lowercase `израиль` is rank 68,163 (1): merge candidate |
| 1769 | `Германия` | 167 | lowercase `германия` is rank 36,735 (2): merge candidate |
| 1770 | `Франция` | 167 | lowercase `франция` is rank 90,746 (1): merge candidate |
| 1829 | `ООО` | 161 | lowercase `ооо` is rank 40,378 (2): merge candidate |
| 1944 | `Мария` | 151 | lowercase `мария` is rank 39,135 (2): merge candidate |
| 2181 | `НДС` | 131 | lowercase `ндс` is rank 74,128 (1): merge candidate |
| 2192 | `Владимир` | 130 | lowercase `владимир` is rank 36,211 (2): merge candidate |
| 2281 | `Англия` | 124 | lowercase `англия` is rank 59,367 (1): merge candidate |
| 2366 | `Париж` | 119 | lowercase `париж` is rank 77,938 (1): merge candidate |
| 2394 | `Киев` | 117 | lowercase `киев` is rank 23,603 (4): merge candidate |
| 2395 | `Николай` | 117 | lowercase `николай` is rank 75,258 (1): merge candidate |
| 2433 | `ГОСТ` | 115 | lowercase `гост` is rank 36,895 (2): merge candidate |
| 2533 | `И` | 109 | lowercase `и` is rank 2 (56,118): merge candidate |
| 2592 | `Полимербыт` | 106 | lowercase `полимербыт` is rank 11,186 (13): merge candidate |
| 2593 | `Турция` | 106 | lowercase `турция` is rank 43,924 (2): merge candidate |

_203 more not shown._

### wordfreq comparison

Top 1000 lemmas shared with wordfreq's (its forms lemmatised through the runtime): 684 (68.4%).

Ours only: `можно + инфинитив`, `быть + краткое причастие`, `буду + инфинитив`, `Том`, `бы + прошедшее`, `чем`, `процент`, `нужно + инфинитив`, `у кого-то есть`, `если … то`, `а также`, `возможность`, `чтобы + прошедшее`, `сравнительная + чем`, `решение`, `необходимо + инфинитив`, `развитие`, `проведение`, `использование`, `учёт`, `лечение`, `заказ`, `из-за`, `следует + инфинитив`, `тридцать`

wordfreq only: `п`, `матч`, `партия`, `нибудь`, `сссра`, `е`, `советский`, `апрель`, `рождение`, `клуб`, `ноль`, `александр`, `сезон`, `сентябрь`, `май`, `роль`, `победа`, `европа`, `чемпионат`, `значить`, `власти`, `март`, `сборная`, `х`, `общество`

## Foreign-word candidates

_none_

## Proper-noun candidates

| rank | lemma | freq | signal |
|---|---|---|---|
| 84 | `Том` | 2,427 | PROPN 100%, capitalised forms 0% |
| 145 | `Россия` | 1,439 | PROPN 100%, capitalised forms 0% |
| 313 | `Москва` | 772 | PROPN 100%, capitalised forms 0% |
| 358 | `Мэри` | 703 | PROPN 100%, capitalised forms 0% |
| 362 | `РФ` | 697 | PROPN 100%, capitalised forms 0% |
| 489 | `США` | 560 | PROPN 100%, capitalised forms 0% |
| 504 | `Украина` | 543 | PROPN 100%, capitalised forms 0% |
| 758 | `Япония` | 390 | PROPN 98%, capitalised forms 0% |
| 854 | `Казахстан` | 349 | PROPN 100%, capitalised forms 0% |
| 1178 | `Европа` | 258 | PROPN 100%, capitalised forms 0% |
| 1179 | `ПФР` | 258 | PROPN 100%, capitalised forms 0% |
| 1186 | `Александр` | 256 | PROPN 100%, capitalised forms 0% |
| 1294 | `Китай` | 233 | PROPN 100%, capitalised forms 0% |
| 1305 | `Санкт-Петербург` | 231 | PROPN 98%, capitalised forms 0% |
| 1571 | `Джон` | 192 | PROPN 100%, capitalised forms 0% |
| 1593 | `Республика Беларусь` | 189 | PROPN 100%, capitalised forms 0% |
| 1607 | `Америка` | 187 | PROPN 100%, capitalised forms 0% |
| 1622 | `Сергей` | 184 | PROPN 100%, capitalised forms 0% |
| 1698 | `Израиль` | 176 | PROPN 100%, capitalised forms 0% |
| 1769 | `Германия` | 167 | PROPN 100%, capitalised forms 0% |
| 1770 | `Франция` | 167 | PROPN 99%, capitalised forms 0% |
| 1907 | `Токио` | 154 | PROPN 99%, capitalised forms 0% |
| 1944 | `Мария` | 151 | PROPN 100%, capitalised forms 0% |
| 2026 | `СССР` | 144 | PROPN 100%, capitalised forms 0% |
| 2119 | `Лондон` | 136 | PROPN 100%, capitalised forms 0% |

## Alternative ranking scores

How each score reorders the default's top 5,000. Dispersion is over hash buckets of documents; see README for the definitions. Rows are the biggest risers and fallers.

| score | top-5k overlap | Spearman |
|---|---|---|
| document_frequency | 90.2% | 0.896 |
| juilland_u | 95.4% | 0.969 |
| juilland_u_corrected | 95.2% | 0.967 |
| dp_adjusted | 94.4% | 0.959 |
| cd_blend | 94.3% | 0.959 |

### `document_frequency`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `успевать` | 6468 | 4974 | -1,494 | 30 | 30 | 0.788 | 0.702 |
| `сработать` | 6451 | 4973 | -1,478 | 30 | 30 | 0.829 | 0.714 |
| `твёрдо` | 6194 | 4749 | -1,445 | 32 | 32 | 0.813 | 0.735 |
| `свести` | 6188 | 4748 | -1,440 | 32 | 32 | 0.829 | 0.701 |
| `неправда` | 6395 | 4972 | -1,423 | 30 | 30 | 0.794 | 0.751 |
| `финик` | 2129 | 38162 | +36,033 | 136 | 1 | 0.000 | 0.995 |
| `слюнный` | 2500 | 38163 | +35,663 | 111 | 1 | 0.000 | 0.992 |
| `Полимербыт` | 2592 | 38164 | +35,572 | 106 | 1 | 0.000 | 0.992 |
| `Аарон` | 2734 | 38165 | +35,431 | 99 | 1 | 0.000 | 0.981 |
| `паркетник` | 3052 | 38166 | +35,114 | 86 | 1 | 0.000 | 0.995 |

### `juilland_u`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `традиционно` | 5173 | 4620 | -553 | 42 | 42 | 0.857 | 0.597 |
| `скорее` | 5247 | 4711 | -536 | 41 | 39 | 0.850 | 0.627 |
| `согласиться с кем-то` | 5163 | 4639 | -524 | 42 | 41 | 0.851 | 0.627 |
| `недоступный` | 5403 | 4887 | -516 | 39 | 38 | 0.848 | 0.665 |
| `поблизости` | 5232 | 4717 | -515 | 41 | 40 | 0.849 | 0.619 |
| `финик` | 2129 | 44557 | +42,428 | 136 | 1 | 0.000 | 0.995 |
| `слюнный` | 2500 | 44558 | +42,058 | 111 | 1 | 0.000 | 0.992 |
| `Полимербыт` | 2592 | 44559 | +41,967 | 106 | 1 | 0.000 | 0.992 |
| `Аарон` | 2734 | 44560 | +41,826 | 99 | 1 | 0.000 | 0.981 |
| `паркетник` | 3052 | 44561 | +41,509 | 86 | 1 | 0.000 | 0.995 |

### `juilland_u_corrected`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `скорее` | 5247 | 4703 | -544 | 41 | 39 | 0.850 | 0.627 |
| `традиционно` | 5173 | 4629 | -544 | 42 | 42 | 0.857 | 0.597 |
| `течь` | 5350 | 4811 | -539 | 40 | 36 | 0.836 | 0.676 |
| `чрезмерный` | 5438 | 4900 | -538 | 39 | 36 | 0.836 | 0.676 |
| `тем более` | 5252 | 4716 | -536 | 41 | 39 | 0.842 | 0.646 |
| `финик` | 2129 | 38868 | +36,739 | 136 | 1 | 0.000 | 0.995 |
| `слюнный` | 2500 | 38869 | +36,369 | 111 | 1 | 0.000 | 0.992 |
| `Полимербыт` | 2592 | 38870 | +36,278 | 106 | 1 | 0.000 | 0.992 |
| `Аарон` | 2734 | 38871 | +36,137 | 99 | 1 | 0.000 | 0.981 |
| `паркетник` | 3052 | 38872 | +35,820 | 86 | 1 | 0.000 | 0.995 |

### `dp_adjusted`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `примерный` | 5595 | 4661 | -934 | 37 | 34 | 0.834 | 0.639 |
| `носить характер` | 5907 | 4973 | -934 | 34 | 32 | 0.831 | 0.669 |
| `традиционно` | 5173 | 4245 | -928 | 42 | 42 | 0.857 | 0.597 |
| `противоречить` | 5811 | 4934 | -877 | 35 | 32 | 0.826 | 0.670 |
| `справедливость` | 5825 | 4949 | -876 | 35 | 32 | 0.817 | 0.674 |
| `Флемоксин` | 3954 | 17185 | +13,231 | 60 | 1 | 0.000 | 0.995 |
| `ОО` | 4628 | 17127 | +12,499 | 48 | 1 | 0.000 | 0.994 |
| `БРСМ` | 4556 | 17037 | +12,481 | 49 | 2 | 0.000 | 0.994 |
| `паркетник` | 3052 | 15212 | +12,160 | 86 | 1 | 0.000 | 0.995 |
| `СНТ` | 3908 | 15692 | +11,784 | 61 | 1 | 0.000 | 0.994 |

### `cd_blend`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `сплошный` | 5823 | 4991 | -832 | 35 | 35 | 0.788 | 0.780 |
| `удивиться` | 5725 | 4897 | -828 | 36 | 36 | 0.809 | 0.730 |
| `разрешать` | 5600 | 4808 | -792 | 37 | 37 | 0.826 | 0.703 |
| `увлечение` | 5506 | 4714 | -792 | 38 | 38 | 0.832 | 0.665 |
| `традиционно` | 5173 | 4390 | -783 | 42 | 42 | 0.857 | 0.597 |
| `автотехнический` | 4693 | 15001 | +10,308 | 47 | 1 | 0.000 | 0.987 |
| `чрезвычайное положение` | 4757 | 15002 | +10,245 | 47 | 1 | -0.000 | 0.987 |
| `Искуплений` | 4944 | 15101 | +10,157 | 44 | 1 | 0.000 | 0.981 |
| `ОО` | 4628 | 14770 | +10,142 | 48 | 1 | 0.000 | 0.994 |
| `Коммандария` | 4309 | 14181 | +9,872 | 53 | 1 | 0.000 | 0.990 |



## Junk-filter heuristics

Rules on: diversity, citation, shape, propn_band; accent merges at ratio 5.0. Window: the 40,000 ranked lemmas (after the exclusion list) that fill the top 40,000. Actions: keep 25,759, pending 14,241.

### Hits and overlap (window)

Diagonal: lemmas the rule flags; off-diagonal: lemmas both rules flag.

| | diversity | citation | foreign | shape | propn_band | propn_usage |
|---|---:|---:|---:|---:|---:|---:|
| diversity | 621 | 65 | 0 | 11 | 90 | 0 |
| citation | 65 | 7,094 | 0 | 295 | 0 | 0 |
| foreign | 0 | 0 | 0 | 0 | 0 | 0 |
| shape | 11 | 295 | 0 | 1,020 | 177 | 0 |
| propn_band | 90 | 0 | 0 | 177 | 6,136 | 0 |
| propn_usage | 0 | 0 | 0 | 0 | 0 | 0 |

Proper nouns dropped alone (capitalised in >= 90% of running text): 0.

### Low diversity

Documents reached / documents expected at random, below 0.3 (frequency >= 20): 621 in the window. For comparison, each log2-frequency band's 2nd percentile: 16-31: 0.06, 32-63: 0.06, 64-127: 0.12, 128-255: 0.14, 256-511: 0.21, 512-1023: 0.26.

Examples: `гражданин` (183), `документ` (186), `орган#organ` (267), `учёт` (269), `лечение` (282), `договор` (320), `суд` (329), `волос` (333), `прибор` (388), `секс` (391), `пенсия` (484), `препарат` (505), `платёж` (548), `знакомство` (603), `синий` (608), `республика` (614), `оперативно-розыскный` (697), `сертификация` (701), `пенсионный` (709), `порно` (719), `выплата` (721), `земельный` (725), `акт` (729), `сведения` (731), `растение` (753), `проститутка` (776), `пластик` (778), `творческий` (802), `Казахстан` (854), `раствор` (874), `оттенок` (898), `недвижимость` (914), `интерьер` (917), `налог` (923), `заказчик` (949), `налоговый` (991), `муниципальный` (1045), `лаборатория` (1052), `уведомление` (1065), `сельский` (1073)

### Accent merges (117)

| from | into | frequency moved | evidence |
|---|---|---:|---|
| `платеж` | `платёж` | 44 | accented spelling 466 vs 44 |
| `учет` | `учёт` | 40 | accented spelling 843 vs 40 |
| `тяжелый` | `тяжёлый` | 38 | accented spelling 355 vs 38 |
| `путем` | `путём` | 34 | accented spelling 211 vs 34 |
| `отчет` | `отчёт` | 32 | accented spelling 174 vs 32 |
| `четвертый` | `четвёртый` | 28 | accented spelling 161 vs 28 |
| `Объем` | `объём` | 25 | accented spelling 316 vs 25 |
| `лед` | `лёд` | 18 | accented spelling 145 vs 18 |
| `ученый` | `учёный` | 16 | accented spelling 356 vs 16 |
| `придет` | `прийти` | 14 | accented spelling 161 vs 14 |
| `ковер` | `ковёр` | 11 | accented spelling 57 vs 11 |
| `платеж#lock` | `платёж` | 10 | accented spelling 466 vs 10 |
| `Белье` | `бельё` | 8 | accented spelling 142 vs 8 |
| `Лед` | `лёд` | 8 | accented spelling 145 vs 8 |
| `актер` | `актёр` | 7 | accented spelling 128 vs 7 |
| `котенок` | `котёнок` | 7 | accented spelling 38 vs 7 |
| `Учет` | `учёт` | 7 | accented spelling 843 vs 7 |
| `самолет` | `самолёт` | 7 | accented spelling 312 vs 7 |
| `Котел` | `котёл` | 7 | accented spelling 89 vs 7 |
| `Прием` | `приём` | 6 | accented spelling 136 vs 6 |
| `заключенный` | `заключённый` | 6 | accented spelling 30 vs 6 |
| `котел` | `котёл` | 6 | accented spelling 89 vs 6 |
| `режиссер` | `режиссёр` | 5 | accented spelling 39 vs 5 |
| `убежденный` | `убеждённый` | 5 | accented spelling 39 vs 5 |
| `волонтер` | `волонтёр` | 5 | accented spelling 31 vs 5 |
| `вооруженный` | `вооружённый` | 5 | accented spelling 45 vs 5 |
| `Идем` | `идти` | 4 | accented spelling 31 vs 4 |
| `козел` | `козёл` | 4 | accented spelling 52 vs 4 |
| `Петр` | `Пётр` | 4 | accented spelling 65 vs 4 |
| `ружье` | `ружьё` | 4 | accented spelling 26 vs 4 |
| `Пойдем` | `пойти` | 4 | accented spelling 47 vs 4 |
| `лег` | `лечь` | 3 | accented spelling 17 vs 3 |
| `берет` | `брать` | 3 | accented spelling 19 vs 3 |
| `белье` | `бельё` | 3 | accented spelling 142 vs 3 |
| `Черная` | `чёрный` | 2 | accented spelling 24 vs 2 |
| `Взлет` | `взлёт` | 2 | accented spelling 13 vs 2 |
| `обреченный` | `обречённый` | 2 | accented spelling 20 vs 2 |
| `замерзнуть` | `замёрзнуть` | 2 | accented spelling 27 vs 2 |
| `награжден` | `наградить` | 2 | accented spelling 11 vs 2 |
| `Веселый` | `весёлый` | 2 | accented spelling 66 vs 2 |
| `перекресток` | `перекрёсток` | 2 | accented spelling 11 vs 2 |
| `черная` | `чёрный` | 2 | accented spelling 24 vs 2 |
| `умен` | `умный` | 2 | accented spelling 13 vs 2 |
| `Перекресток` | `перекрёсток` | 2 | accented spelling 11 vs 2 |
| `Четвертый` | `четвёртый` | 2 | accented spelling 161 vs 2 |
| `Черт` | `чёрт` | 2 | accented spelling 86 vs 2 |
| `слезный` | `слёзный` | 2 | accented spelling 11 vs 2 |
| `Мертв` | `мёртвый` | 2 | accented spelling 12 vs 2 |
| `пес` | `пёс` | 2 | accented spelling 93 vs 2 |
| `Щелкнить` | `щёлкнить` | 1 | accented spelling 6 vs 1 |
| `клево` | `клёво` | 1 | accented spelling 6 vs 1 |
| `Теплая` | `тёплый` | 1 | accented spelling 5 vs 1 |
| `Зачет` | `зачёт` | 1 | accented spelling 22 vs 1 |
| `Поперек` | `поперёк` | 1 | accented spelling 18 vs 1 |
| `счет` | `счёт` | 1 | accented spelling 920 vs 1 |
| `распространенная` | `распространённый` | 1 | accented spelling 5 vs 1 |
| `Жесткий` | `жёсткий` | 1 | accented spelling 73 vs 1 |
| `Твоем` | `твой` | 1 | accented spelling 43 vs 1 |
| `Изобретен` | `изобретён` | 1 | accented spelling 8 vs 1 |
| `Черных` | `чёрный` | 1 | accented spelling 5 vs 1 |
| `Создаем` | `создавать` | 1 | accented spelling 8 vs 1 |
| `Пес` | `пёс` | 1 | accented spelling 93 vs 1 |
| `орет` | `орать` | 1 | accented spelling 5 vs 1 |
| `Ждешь` | `ждать` | 1 | accented spelling 8 vs 1 |
| `семерка` | `семёрка` | 1 | accented spelling 6 vs 1 |
| `живете` | `жить` | 1 | accented spelling 12 vs 1 |
| `РВЕТСЯ` | `рвётся` | 1 | accented spelling 8 vs 1 |
| `дернуть` | `дёрнуть` | 1 | accented spelling 11 vs 1 |
| `удивленный` | `удивлённый` | 1 | accented spelling 64 vs 1 |
| `просчет` | `просчёт` | 1 | accented spelling 6 vs 1 |
| `берется` | `браться` | 1 | accented spelling 6 vs 1 |
| `ДЕШЕВЫЕ` | `дешёвый` | 1 | accented spelling 6 vs 1 |
| `ЧЕРНАЯ` | `чёрный` | 1 | accented spelling 24 vs 1 |
| `Кошелек` | `кошелёк` | 1 | accented spelling 84 vs 1 |
| `поддается` | `поддаваться` | 1 | accented spelling 5 vs 1 |
| `тетушка` | `тётушка` | 1 | accented spelling 8 vs 1 |
| `зеленой` | `зелёный` | 1 | accented spelling 9 vs 1 |
| `дешевые` | `дешёвый` | 1 | accented spelling 6 vs 1 |
| `ребенок` | `ребёнок` | 1 | accented spelling 3,234 vs 1 |
| `грабеж` | `грабёж` | 1 | accented spelling 18 vs 1 |
| `лжет` | `лгать` | 1 | accented spelling 10 vs 1 |
| `шофер` | `шофёр` | 1 | accented spelling 6 vs 1 |
| `зеленые` | `зелёный` | 1 | accented spelling 15 vs 1 |
| `легкими` | `лёгкое` | 1 | accented spelling 8 vs 1 |
| `Найдем` | `найти` | 1 | accented spelling 5 vs 1 |
| `ПЛАТЕЖ` | `платёж` | 1 | accented spelling 466 vs 1 |
| `Теплое` | `тёплый` | 1 | accented spelling 5 vs 1 |
| `пересчет` | `пересчёт` | 1 | accented spelling 10 vs 1 |
| `котенка` | `котёнок` | 1 | accented spelling 9 vs 1 |
| `песик` | `пёсик` | 1 | accented spelling 7 vs 1 |
| `сева` | `Сёва` | 1 | accented spelling 6 vs 1 |
| `запрещен` | `запретить` | 1 | accented spelling 10 vs 1 |
| `Слез` | `слеза` | 1 | accented spelling 20 vs 1 |
| `Челка` | `чёлка` | 1 | accented spelling 30 vs 1 |
| `Силен` | `сильный` | 1 | accented spelling 17 vs 1 |
| `Актер` | `актёр` | 1 | accented spelling 128 vs 1 |
| `Шофер` | `шофёр` | 1 | accented spelling 6 vs 1 |
| `счел#state` | `счесть` | 1 | accented spelling 8 vs 1 |
| `идем` | `идти` | 1 | accented spelling 31 vs 1 |
| `цыпленка` | `цыплёнка` | 1 | accented spelling 6 vs 1 |
| `черед` | `черёд` | 1 | accented spelling 11 vs 1 |
| `отдохнем` | `отдохнуть` | 1 | accented spelling 5 vs 1 |
| `четче` | `чёткий` | 1 | accented spelling 5 vs 1 |
| `че` | `чё` | 1 | accented spelling 22 vs 1 |
| `партнерство` | `партнёрство` | 1 | accented spelling 29 vs 1 |
| `впечатлен` | `впечатлённый` | 1 | accented spelling 6 vs 1 |
| `орел` | `орёл` | 1 | accented spelling 22 vs 1 |
| `изобретен` | `изобретён` | 1 | accented spelling 8 vs 1 |
| `пойдемте` | `пойти` | 1 | accented spelling 6 vs 1 |
| `везет` | `везти` | 1 | accented spelling 6 vs 1 |
| `врешь` | `врать` | 1 | accented spelling 6 vs 1 |
| `Желтого` | `жёлтый` | 1 | accented spelling 7 vs 1 |
| `вернешься` | `вернуться` | 1 | accented spelling 14 vs 1 |
| `пережевывать` | `пережёвывать` | 1 | accented spelling 6 vs 1 |
| `Шелк` | `шёлк` | 1 | accented spelling 17 vs 1 |
| `пойдем` | `пойти` | 1 | accented spelling 47 vs 1 |
| `приговоренный` | `приговорённый` | 1 | accented spelling 5 vs 1 |

### Dropped by 2+ flags: random sample of 0 of 0 in the window

| rank | lemma | flags |
|---:|---|---|

### Single flag, not yet reviewed: 14,241 (kept until reviewed)

| rank | lemma | flag |
|---:|---|---|
| 84 | `Том` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 145 | `Россия` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 181 | `многий` | citation: spelling written 1 times as a word, against 1,223 occurrences |
| 183 | `гражданин` | diversity: in 222 documents, 0.20 of the 1,222 occurrences' random spread (threshold 0.3) |
| 186 | `документ` | diversity: in 324 documents, 0.30 of the 1,217 occurrences' random spread (threshold 0.3) |
| 267 | `орган#organ` | diversity: in 213 documents, 0.26 of the 887 occurrences' random spread (threshold 0.3) |
| 269 | `учёт` | diversity: in 237 documents, 0.29 of the 877 occurrences' random spread (threshold 0.3) |
| 282 | `лечение` | diversity: in 200 documents, 0.26 of the 841 occurrences' random spread (threshold 0.3) |
| 293 | `из-за` | shape: hyphenated |
| 296 | `различный` | citation: spelling written 3 times as a word, against 811 occurrences |
| 313 | `Москва` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 320 | `договор` | diversity: in 166 documents, 0.23 of the 759 occurrences' random spread (threshold 0.3) |
| 329 | `суд` | diversity: in 179 documents, 0.26 of the 751 occurrences' random spread (threshold 0.3) |
| 333 | `волос` | diversity: in 197 documents, 0.28 of the 744 occurrences' random spread (threshold 0.3) |
| 358 | `Мэри` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 362 | `РФ` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 388 | `прибор` | diversity: in 91 documents, 0.15 of the 651 occurrences' random spread (threshold 0.3) |
| 391 | `секс` | diversity: in 99 documents, 0.16 of the 650 occurrences' random spread (threshold 0.3) |
| 400 | `что-то` | shape: hyphenated |
| 484 | `пенсия` | diversity: in 61 documents, 0.11 of the 563 occurrences' random spread (threshold 0.3) |
| 489 | `США` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 504 | `Украина` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 505 | `препарат` | diversity: in 116 documents, 0.22 of the 543 occurrences' random spread (threshold 0.3) |
| 548 | `платёж` | diversity: in 100 documents, 0.21 of the 504 occurrences' random spread (threshold 0.3) |
| 603 | `знакомство` | diversity: in 69 documents, 0.16 of the 463 occurrences' random spread (threshold 0.3) |
| 608 | `синий` | diversity: in 107 documents, 0.24 of the 462 occurrences' random spread (threshold 0.3) |
| 614 | `республика` | diversity: in 123 documents, 0.28 of the 456 occurrences' random spread (threshold 0.3) |
| 697 | `оперативно-розыскный` | diversity: in 5 documents, 0.01 of the 417 occurrences' random spread (threshold 0.3); citation: spelling written 0 times as a word, against 417 occurrences; shape: hyphenated |
| 701 | `сертификация` | diversity: in 23 documents, 0.06 of the 414 occurrences' random spread (threshold 0.3) |
| 709 | `пенсионный` | diversity: in 30 documents, 0.08 of the 411 occurrences' random spread (threshold 0.3) |
| 713 | `какой-то` | shape: hyphenated |
| 719 | `порно` | diversity: in 69 documents, 0.18 of the 407 occurrences' random spread (threshold 0.3) |
| 721 | `выплата` | diversity: in 58 documents, 0.15 of the 406 occurrences' random spread (threshold 0.3) |
| 725 | `земельный` | diversity: in 56 documents, 0.14 of the 405 occurrences' random spread (threshold 0.3) |
| 729 | `акт` | diversity: in 104 documents, 0.27 of the 403 occurrences' random spread (threshold 0.3) |
| 731 | `сведения` | diversity: in 103 documents, 0.27 of the 403 occurrences' random spread (threshold 0.3) |
| 753 | `растение` | diversity: in 109 documents, 0.29 of the 393 occurrences' random spread (threshold 0.3) |
| 758 | `Япония` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 776 | `проститутка` | diversity: in 39 documents, 0.11 of the 382 occurrences' random spread (threshold 0.3) |
| 778 | `пластик` | diversity: in 79 documents, 0.21 of the 381 occurrences' random spread (threshold 0.3) |
| 785 | `миллиметр` | citation: spelling written 1 times as a word, against 378 occurrences |
| 802 | `творческий` | diversity: in 100 documents, 0.28 of the 371 occurrences' random spread (threshold 0.3) |
| 843 | `кто-то` | shape: hyphenated |
| 854 | `Казахстан` | diversity: in 79 documents, 0.23 of the 349 occurrences' random spread (threshold 0.3); propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 874 | `раствор` | diversity: in 74 documents, 0.22 of the 340 occurrences' random spread (threshold 0.3) |
| 898 | `оттенок` | diversity: in 84 documents, 0.26 of the 335 occurrences' random spread (threshold 0.3) |
| 902 | `невозможный` | citation: spelling written 0 times as a word, against 334 occurrences |
| 914 | `недвижимость` | diversity: in 71 documents, 0.22 of the 331 occurrences' random spread (threshold 0.3) |
| 917 | `интерьер` | diversity: in 94 documents, 0.29 of the 329 occurrences' random spread (threshold 0.3) |
| 923 | `налог` | diversity: in 81 documents, 0.26 of the 325 occurrences' random spread (threshold 0.3) |
| 949 | `заказчик` | diversity: in 80 documents, 0.26 of the 314 occurrences' random spread (threshold 0.3) |
| 991 | `налоговый` | diversity: in 72 documents, 0.25 of the 302 occurrences' random spread (threshold 0.3) |
| 1045 | `муниципальный` | diversity: in 82 documents, 0.29 of the 290 occurrences' random spread (threshold 0.3) |
| 1052 | `лаборатория` | diversity: in 46 documents, 0.16 of the 289 occurrences' random spread (threshold 0.3) |
| 1065 | `уведомление` | diversity: in 66 documents, 0.24 of the 285 occurrences' random spread (threshold 0.3) |
| 1073 | `сельский` | diversity: in 72 documents, 0.26 of the 283 occurrences' random spread (threshold 0.3) |
| 1077 | `груз` | diversity: in 67 documents, 0.24 of the 281 occurrences' random spread (threshold 0.3) |
| 1115 | `лицевой` | diversity: in 43 documents, 0.16 of the 274 occurrences' random spread (threshold 0.3) |
| 1122 | `сделка` | diversity: in 65 documents, 0.24 of the 273 occurrences' random spread (threshold 0.3) |
| 1150 | `орган` | diversity: in 57 documents, 0.22 of the 266 occurrences' random spread (threshold 0.3) |
| 1154 | `узор` | diversity: in 35 documents, 0.14 of the 265 occurrences' random spread (threshold 0.3) |
| 1158 | `упражнение` | diversity: in 68 documents, 0.26 of the 264 occurrences' random spread (threshold 0.3) |
| 1178 | `Европа` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 1179 | `ПФР` | diversity: in 4 documents, 0.02 of the 258 occurrences' random spread (threshold 0.3); propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 1186 | `Александр` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 1191 | `труба` | diversity: in 74 documents, 0.30 of the 256 occurrences' random spread (threshold 0.3) |
| 1218 | `что-нибудь` | shape: hyphenated |
| 1237 | `храм` | diversity: in 68 documents, 0.28 of the 246 occurrences' random spread (threshold 0.3) |
| 1243 | `страховый` | diversity: in 30 documents, 0.13 of the 245 occurrences' random spread (threshold 0.3); citation: spelling written 0 times as a word, against 245 occurrences |
| 1246 | `маска` | diversity: in 68 documents, 0.29 of the 243 occurrences' random spread (threshold 0.3) |
| 1293 | `х` | diversity: in 46 documents, 0.20 of the 234 occurrences' random spread (threshold 0.3) |
| 1294 | `Китай` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 1297 | `занятый` | citation: spelling written 1 times as a word, against 233 occurrences |
| 1305 | `Санкт-Петербург` | shape: hyphenated; propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 1315 | `желудок` | diversity: in 61 documents, 0.27 of the 229 occurrences' random spread (threshold 0.3) |
| 1330 | `перевозка` | diversity: in 54 documents, 0.24 of the 227 occurrences' random spread (threshold 0.3) |
| 1347 | `вешалка` | diversity: in 7 documents, 0.03 of the 224 occurrences' random spread (threshold 0.3) |
| 1380 | `алименты` | diversity: in 11 documents, 0.05 of the 217 occurrences' random spread (threshold 0.3) |
| 1405 | `миграционный` | diversity: in 10 documents, 0.05 of the 213 occurrences' random spread (threshold 0.3) |
| 1434 | `казино` | diversity: in 34 documents, 0.17 of the 209 occurrences' random spread (threshold 0.3) |
| 1440 | `воспаление` | diversity: in 51 documents, 0.25 of the 208 occurrences' random spread (threshold 0.3) |
| 1458 | `оргать` | diversity: in 40 documents, 0.20 of the 206 occurrences' random spread (threshold 0.3) |
| 1469 | `экспертиза` | diversity: in 55 documents, 0.27 of the 205 occurrences' random spread (threshold 0.3) |
| 1477 | `полотно` | diversity: in 50 documents, 0.25 of the 203 occurrences' random spread (threshold 0.3) |
| 1545 | `информатик` | diversity: in 7 documents, 0.04 of the 195 occurrences' random spread (threshold 0.3); citation: spelling written 0 times as a word, against 195 occurrences |
| 1571 | `Джон` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 1586 | `балкон` | diversity: in 27 documents, 0.14 of the 190 occurrences' random spread (threshold 0.3) |
| 1593 | `Республика Беларусь` | diversity: in 17 documents, 0.09 of the 189 occurrences' random spread (threshold 0.3); propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 1607 | `Америка` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 1616 | `иностранец` | diversity: in 48 documents, 0.26 of the 186 occurrences' random spread (threshold 0.3) |
| 1622 | `Сергей` | propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 1633 | `железа` | diversity: in 29 documents, 0.16 of the 183 occurrences' random spread (threshold 0.3) |
| 1642 | `насос` | diversity: in 29 documents, 0.16 of the 182 occurrences' random spread (threshold 0.3) |
| 1643 | `обязанный` | citation: spelling written 0 times as a word, against 182 occurrences |
| 1685 | `пенсионер` | diversity: in 24 documents, 0.14 of the 178 occurrences' random spread (threshold 0.3) |
| 1698 | `Израиль` | diversity: in 29 documents, 0.17 of the 176 occurrences' random spread (threshold 0.3); propn_band: tagged PROPN by the release (no case or dictionary evidence) |
| 1713 | `трудовой` | diversity: in 49 documents, 0.28 of the 175 occurrences' random spread (threshold 0.3) |
| 1716 | `кодекс` | diversity: in 49 documents, 0.29 of the 174 occurrences' random spread (threshold 0.3) |
| 1717 | `нотариус` | diversity: in 16 documents, 0.09 of the 174 occurrences' random spread (threshold 0.3) |
| 1730 | `аукцион` | diversity: in 19 documents, 0.11 of the 172 occurrences' random spread (threshold 0.3) |

_14,141 more in the flags sidecar._

Reviewed decisions applied in the window: 0 (keep 0, drop 0); review merges: 0.
