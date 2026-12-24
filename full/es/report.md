# Review report: es (full)

- Ranking score: `frequency`; 56,347 candidate lemmas ranked.
- Tokens counted: 753,727,126 in 958,455 documents, 262 shards, 100 dispersion parts.
- Lemma release: `honeyeater_lemma_es` 1.16.0 (sha256 `3c1178524b5e6f76`); fallback `spacy-list`, units on; honeyeater `f9da3adefcc8`.

## Corpus and hygiene

| source | shards | documents | lines kept | tokens | dropped by hygiene |
|---|---|---|---|---|---|
| paracrawl-en-es | 257 | 949,564 | 36,325,944 | 750,400,040 | alpha 292,672, exact_dup 178,009, gap 280,151, langid 9,640,486, length 742,077, near_dup 18,861 |
| tatoeba-spa | 5 | 8,891 | 442,783 | 3,327,086 | alpha 35, gap 96, length 504, near_dup 1,106 |

Japanese-style host tokens (an ending that took its host's lemma): 0. Occurrences not counted (punctuation, a lemma failing the language pattern): 11,999,394. Sentences: 39,013,763.

## Units

Counted occurrences by kind: compound 6,417,021 (0.85%), compound1 6,310,770 (0.84%), construction 15,209,378 (2.02%), phrase 13,873,679 (1.84%), word 711,916,278 (94.45%). A compound replaces its member words (a compound is a word); a phrase or construction counts next to its member words.

| unit type | distinct headwords found | occurrences found |
|---|---|---|
| compound | 22,906 | 13,293,255 |
| construction | 27 | 15,309,471 |
| phrase | 1,798 | 13,873,869 |

### Top compound units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `encontrarse` | 424,739 | 340,754 | 166 |
| `sitio web` | 343,961 | 258,989 | 218 |
| `internacional` | 215,643 | 187,004 | 245 |
| `Estados Unidos` | 208,838 | 182,308 | 363 |
| `correo electrónico` | 178,315 | 153,320 | 481 |
| `convertirse` | 164,244 | 149,083 | 1216 |
| `directamente` | 144,393 | 133,225 | 596 |
| `especialmente` | 123,650 | 115,567 | 722 |
| `por qué` | 123,548 | 112,417 | 739 |
| `simplemente` | 115,849 | 108,679 | 770 |
| `asegurarse` | 115,800 | 108,542 | 1409 |
| `actualmente` | 113,423 | 106,740 | 794 |
| `página web` | 108,566 | 97,498 | 822 |
| `tratarse` | 107,167 | 100,487 | 3438 |
| `realmente` | 103,667 | 97,026 | 871 |
| `completamente` | 99,915 | 94,317 | 899 |
| `sentirse` | 98,678 | 92,188 | 912 |
| `totalmente` | 95,999 | 90,475 | 940 |
| `ponerse` | 85,923 | 81,654 | 1117 |
| `rápidamente` | 83,801 | 79,843 | 1066 |
| `fácilmente` | 82,598 | 78,858 | 1084 |
| `estadounidense` | 82,028 | 76,072 | 1089 |
| `solamente` | 80,343 | 76,397 | 1120 |
| `hacerse` | 77,174 | 73,579 | 1186 |
| `aproximadamente` | 72,940 | 68,414 | 1180 |

### Top construction units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `poder + infinitivo` | 4,285,572 | 945,364 | 19 |
| `haber + participio` | 2,969,317 | 898,092 | 27 |
| `se + verbo (impersonal/pasiva)` | 2,756,527 | 893,284 | 30 |
| `ser + participio` | 1,614,697 | 762,706 | 37 |
| `estar + gerundio` | 980,372 | 604,467 | 59 |
| `lo + adjetivo` | 506,704 | 381,600 | 165 |
| `al + infinitivo` | 405,378 | 325,390 | 173 |
| `tener que + infinitivo` | 363,649 | 297,258 | 198 |
| `ir a + infinitivo` | 245,102 | 206,176 | 326 |
| `más/menos … que` | 233,487 | 203,930 | 357 |
| `seguir + gerundio` | 151,857 | 138,263 | 572 |
| `hace + tiempo` | 110,058 | 101,950 | 812 |
| `volver a + infinitivo` | 95,112 | 88,305 | 946 |
| `comenzar a + infinitivo` | 90,740 | 85,414 | 994 |
| `empezar a + infinitivo` | 82,328 | 77,583 | 1088 |
| `dejar de + infinitivo` | 68,558 | 64,776 | 1266 |
| `soler + infinitivo` | 66,788 | 63,719 | 1297 |
| `hacer que + subjuntivo` | 64,485 | 61,978 | 1339 |
| `tan … como` | 63,109 | 60,124 | 1369 |
| `quedar + participio` | 48,190 | 46,598 | 1764 |
| `acabar de + infinitivo` | 38,378 | 33,817 | 2054 |
| `tan … que` | 29,206 | 28,575 | 2497 |
| `tener + N + años` | 18,485 | 18,069 | 3373 |
| `qué + adjetivo/sustantivo` | 11,419 | 10,977 | 4503 |
| `hace + tiempo + que` | 7,403 | 7,314 | 5735 |

### Top phrase units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `a través de` | 435,262 | 342,165 | 156 |
| `después de` | 406,334 | 326,703 | 169 |
| `para que` | 390,866 | 315,760 | 178 |
| `cerca de` | 298,398 | 249,005 | 252 |
| `antes de` | 286,637 | 244,512 | 260 |
| `acerca de` | 282,478 | 236,100 | 270 |
| `así como` | 276,696 | 239,058 | 278 |
| `sin embargo` | 269,692 | 235,326 | 290 |
| `en línea` | 238,003 | 205,420 | 342 |
| `dentro de` | 227,108 | 197,857 | 367 |
| `por ejemplo` | 211,937 | 187,766 | 405 |
| `ya que` | 195,654 | 176,156 | 440 |
| `por favor` | 140,197 | 128,410 | 618 |
| `además de` | 137,138 | 127,303 | 636 |
| `gracias a` | 131,081 | 121,933 | 675 |
| `debido a` | 130,620 | 120,908 | 677 |
| `a partir de` | 129,544 | 119,764 | 684 |
| `a continuación` | 127,277 | 118,796 | 699 |
| `así que` | 125,613 | 117,424 | 706 |
| `contar con algo` | 123,941 | 115,750 | 718 |
| `alrededor de` | 117,510 | 108,836 | 765 |
| `mientras que` | 114,206 | 107,273 | 786 |
| `tanto … como` | 101,893 | 96,456 | 881 |
| `tal como` | 100,863 | 95,066 | 892 |
| `disponer de algo` | 100,190 | 94,599 | 894 |

## Co-occurrence (association) table

128,592,808 tokens, 7,058,265 sentences. After merging and dropping items seen fewer than 5 times: 5,114,984 items (unigrams, UPOS votes, n-grams, pairs); 4,729,983 n-grams and pairs scored (n2 1,037,316, n3 2,069,060, n4 1,620,569, p2 3,038). Shipped: 400,000 rows, 8.5 MB gzipped (`es.cooc.tsv.gz`). Measures and the selection are in README §Co-occurrence.

### Labelling queue: top associated combinations not on the unit list

`es.cooc-queue.tsv` holds 2,000; the first 50 here.

| # | kind | keys | head | f | docs | PMI min | NPMI min | G2 min | extends listed |
|---|---|---|---|---|---|---|---|---|---|
| 1 | n | `mejor precio` |  | 79,214 | 61,988 | 7.74 | 0.73 | 759,469 |  |
| 2 | n | `respuesta rápido de personal` |  | 29,330 | 26,845 | 10.29 | 0.85 | 427,079 |  |
| 3 | n | `más barato` |  | 46,553 | 40,165 | 6.81 | 0.60 | 385,728 |  |
| 4 | n | `buscar el mejor precio` |  | 28,927 | 26,568 | 9.48 | 0.78 | 384,081 |  |
| 5 | n | `regular o vuelo low` |  | 22,128 | 20,716 | 11.75 | 0.94 | 377,205 |  |
| 6 | n | `continuar con la búsqueda` |  | 22,186 | 20,778 | 11.22 | 0.90 | 351,696 |  |
| 7 | n | `personal y los huésped` |  | 23,610 | 21,959 | 10.28 | 0.83 | 341,113 |  |
| 8 | n | `pasaje aéreo` |  | 21,169 | 11,213 | 11.41 | 0.91 | 335,454 |  |
| 9 | n | `manual de instrucción` |  | 21,849 | 20,163 | 11.15 | 0.89 | 333,038 |  |
| 10 | n | `ser posible` |  | 52,248 | 44,852 | 5.41 | 0.48 | 332,524 |  |
| 11 | n | `buscador de vuelo` |  | 26,158 | 24,181 | 9.17 | 0.75 | 324,179 |  |
| 12 | n | `mejor precio en jetcost` |  | 25,642 | 23,752 | 8.92 | 0.73 | 319,628 |  |
| 13 | n | `estar buscar el mejor` |  | 28,922 | 26,563 | 7.54 | 0.62 | 302,489 |  |
| 14 | n | `precio para su vuelo` |  | 23,056 | 21,526 | 9.30 | 0.75 | 299,566 |  |
| 15 | n | `vuelo regular o vuelo` |  | 22,128 | 20,716 | 9.30 | 0.74 | 287,751 |  |
| 16 | n | `alto calidad` |  | 26,098 | 23,792 | 8.44 | 0.69 | 268,746 |  |
| 17 | n | `estar buscar` |  | 39,536 | 35,248 | 6.00 | 0.51 | 268,587 |  |
| 18 | n | `vuelo low cost` |  | 22,201 | 20,775 | 8.98 | 0.72 | 261,198 |  |
| 19 | n | `posible que no haber` |  | 22,204 | 20,794 | 7.40 | 0.59 | 222,756 |  |
| 20 | n | `tipo de` |  | 66,922 | 53,750 | 3.04 | 0.28 | 220,494 |  |
| 21 | n | `para encontrar los vuelo` |  | 25,136 | 23,341 | 6.21 | 0.50 | 209,911 |  |
| 22 | n | `información sobre` |  | 29,022 | 26,257 | 6.18 | 0.51 | 199,217 |  |
| 23 | n | `querer continuar con` |  | 22,206 | 20,793 | 6.49 | 0.52 | 198,859 |  |
| 24 | n | `pronóstico de tiempo` |  | 16,074 | 15,240 | 9.24 | 0.71 | 198,426 |  |
| 25 | n | `ser posible que` |  | 33,954 | 30,706 | 4.99 | 0.42 | 197,493 |  |
| 26 | n | `relacionar con` |  | 27,201 | 24,693 | 5.95 | 0.49 | 196,478 |  |
| 27 | n | `ser posible que no` |  | 23,085 | 21,586 | 6.09 | 0.49 | 190,315 |  |
| 28 | n | `ser muy` |  | 42,499 | 36,942 | 4.26 | 0.37 | 183,405 |  |
| 29 | n | `mejor precio para` |  | 32,180 | 29,225 | 4.97 | 0.42 | 174,450 |  |
| 30 | n | `que no haber resultado` |  | 22,177 | 20,769 | 5.59 | 0.45 | 169,333 |  |
| 31 | n | `a los mejor precio` |  | 27,926 | 25,691 | 4.93 | 0.40 | 163,702 |  |
| 32 | n | `creer que` |  | 29,004 | 25,063 | 4.88 | 0.40 | 161,899 |  |
| 33 | n | `billete avión` |  | 10,784 | 5,482 | 11.25 | 0.83 | 158,452 |  |
| 34 | n | `en vuelo regular` |  | 22,137 | 20,723 | 5.09 | 0.41 | 155,700 |  |
| 35 | n | `estar disponible` |  | 21,286 | 19,772 | 6.09 | 0.48 | 147,108 |  |
| 36 | n | `cosa que hacer` |  | 15,901 | 14,955 | 7.47 | 0.58 | 146,228 |  |
| 37 | n | `política de privacidad` |  | 10,062 | 9,302 | 11.00 | 0.81 | 144,313 |  |
| 38 | n | `decir que` |  | 41,803 | 35,606 | 3.57 | 0.31 | 140,323 |  |
| 39 | n | `obtener respuesta rápido de` |  | 28,586 | 26,223 | 3.53 | 0.29 | 139,921 |  |
| 40 | n | `acero inoxidable` |  | 7,973 | 7,086 | 12.46 | 0.89 | 138,821 |  |
| 41 | n | `dato personal` |  | 15,592 | 13,603 | 7.35 | 0.57 | 132,536 |  |
| 42 | n | `acceso a` |  | 27,513 | 24,746 | 4.41 | 0.36 | 131,442 |  |
| 43 | n | `que no haber` |  | 30,249 | 27,622 | 4.13 | 0.34 | 127,823 |  |
| 44 | n | `más información` |  | 26,567 | 24,485 | 4.71 | 0.38 | 126,896 |  |
| 45 | n | `necesario para` |  | 23,104 | 21,346 | 4.99 | 0.40 | 126,019 |  |
| 46 | n | `comparar tu pasaje aéreo` |  | 9,625 | 9,373 | 10.27 | 0.75 | 125,086 |  |
| 47 | n | `vuelo barato` |  | 15,406 | 11,567 | 6.97 | 0.53 | 122,630 |  |
| 48 | n | `alquiler vacacional` |  | 9,083 | 8,559 | 10.47 | 0.76 | 122,119 |  |
| 49 | n | `utilizar nuestro buscador de` |  | 24,982 | 23,210 | 3.53 | 0.29 | 121,874 |  |
| 50 | n | `situar en` |  | 24,671 | 22,831 | 4.39 | 0.36 | 121,872 |  |

### Verb pairs in the queue

_none_

## Rank shifts against the live snapshot (`reference/lemmas/es.json`)

Live list 40,063 lemmas, this build 56,347; 38,540 shared. Spearman rank correlation on the shared lemmas 0.985; median rank ratio 1.04x.
Overlap of this build's top-k with the live top-k: top 1,000 98.2%, top 5,000 96.9%, top 20,000 92.8%.

### Biggest risers (rank improves)

| lemma | live rank | new rank | change |
|---|---|---|---|
| `prohibido` | 33797 | 2898 | -30,899 |
| `bañar` | 29430 | 4541 | -24,889 |
| `base de datos` | 25511 | 3889 | -21,622 |
| `hacer frente a algo` | 15294 | 4948 | -10,346 |
| `filme` | 14367 | 4045 | -10,322 |
| `carrito` | 12902 | 3010 | -9,892 |
| `gigabyte` | 12828 | 2955 | -9,873 |
| `teléfono móvil` | 12562 | 2780 | -9,782 |
| `rin` | 11523 | 2688 | -8,835 |
| `encargo` | 12445 | 4403 | -8,042 |
| `importe` | 11250 | 3500 | -7,750 |
| `tuit` | 10867 | 4180 | -6,687 |
| `a la hora de` | 9596 | 2972 | -6,624 |
| `silla de ruedas` | 10076 | 4055 | -6,021 |
| `por su cuenta` | 8875 | 3088 | -5,787 |

### Biggest fallers (rank worsens)

| lemma | live rank | new rank | change |
|---|---|---|---|
| `contribuir a algo` | 3405 | 36796 | +33,391 |
| `la mayor parte de` | 4333 | 29917 | +25,584 |
| `en conjunto` | 3136 | 28272 | +25,136 |
| `alinear` | 4091 | 28150 | +24,059 |
| `querer decir` | 4991 | 27300 | +22,309 |
| `radio#Masc` | 3892 | 18048 | +14,156 |
| `un poco de` | 2299 | 15739 | +13,440 |
| `dudar en + infinitivo` | 3848 | 17271 | +13,423 |
| `guarda` | 4062 | 17410 | +13,348 |
| `dar a algo` | 4504 | 17349 | +12,845 |
| `los ángeles` | 2362 | 12902 | +10,540 |
| `experimentado` | 3706 | 13849 | +10,143 |
| `orden` | 3853 | 11816 | +7,963 |
| `a disposición de` | 3712 | 11551 | +7,839 |
| `presión arterial` | 4409 | 11025 | +6,616 |

### Newly in the top 5,000

| lemma | live rank | new rank | change |
|---|---|---|---|
| `una vez` | - | 1220 | - |
| `interesado` | 6611 | 1238 | -5,373 |
| `hacer que + subjuntivo` | 5364 | 1339 | -4,025 |
| `aire acondicionado` | - | 1548 | - |
| `limitado` | - | 1614 | - |
| `quedar + participio` | - | 1764 | - |
| `cada uno` | 7454 | 1857 | -5,597 |
| `preparado` | - | 1879 | - |
| `a largo plazo` | - | 2177 | - |
| `estar orgulloso de algo` | 6408 | 2501 | -3,907 |
| `en el caso de` | - | 2600 | - |
| `conforme a` | - | 2605 | - |
| `llevar a cabo algo` | 5496 | 2627 | -2,869 |
| `rin` | 11523 | 2688 | -8,835 |
| `reservarse` | - | 2699 | - |

### Dropped out of the live top 5,000

| lemma | live rank | new rank | change |
|---|---|---|---|
| `un poco` | 1209 | 7590 | +6,381 |
| `wi-fi` | 1326 | - | - |
| `real` | 1546 | - | - |
| `chica` | 1558 | - | - |
| `niña` | 1571 | - | - |
| `hija` | 1789 | - | - |
| `pro` | 1834 | - | - |
| `kayak` | 2168 | - | - |
| `metro` | 2286 | 7925 | +5,639 |
| `un poco de` | 2299 | 15739 | +13,440 |
| `al final de` | 2304 | - | - |
| `los ángeles` | 2362 | 12902 | +10,540 |
| `señora` | 2364 | - | - |
| `hermana` | 2392 | - | - |
| `desde hace + tiempo` | 2422 | - | - |

## Ported frequer checks

### Form-ratio outliers (1,713)

A surface form far more frequent than the lemma's median form.

| rank | lemma | freq | detail |
|---|---|---|---|
| 1 | `de` | 63,557,739 | median form 11; `de` 54,778,150 (4979832x), `del` 8,076,889 (734263x), `De` 478,427 (43493x), `DE` 146,031 (13276x) |
| 2 | `la` | 24,773,839 | median form 974.5; `la` 22,488,397 (23077x), `La` 2,219,663 (2278x) |
| 3 | `en` | 21,683,226 | median form 1160.5; `en` 20,180,520 (17390x), `En` 1,456,247 (1255x) |
| 4 | `y` | 21,668,329 | median form 1142; `y` 20,569,877 (18012x) |
| 5 | `el` | 19,876,668 | median form 8; `el` 16,816,436 (2102054x), `El` 3,014,592 (376824x), `EL` 43,134 (5392x) |
| 6 | `a` | 17,265,386 | median form 25; `a` 13,394,822 (535793x), `al` 3,109,848 (124394x), `A` 523,361 (20934x), `Al` 226,545 (9062x) |
| 7 | `que` | 14,970,536 | median form 6.5; `que` 14,920,878 (2295520x), `Que` 34,246 (5269x), `QUE` 13,060 (2009x) |
| 8 | `los` | 12,681,955 | median form 4; `los` 11,217,116 (2804279x), `Los` 1,440,404 (360101x), `LOS` 21,943 (5486x) |
| 9 | `ser` | 10,527,841 | median form 21; `es` 4,556,052 (216955x), `son` 1,183,115 (56339x), `ser` 979,835 (46659x), `fue` 597,804 (28467x) |
| 10 | `para` | 9,657,228 | median form 2.5; `para` 8,858,729 (3543492x), `Para` 770,314 (308126x), `PARA` 18,550 (7420x), `PA` 6,694 (2678x) |
| 11 | `con` | 8,212,668 | median form 11; `con` 7,870,586 (715508x), `Con` 327,913 (29810x), `CON` 13,217 (1202x) |
| 12 | `un` | 7,779,101 | median form 726; `un` 7,444,133 (10254x) |
| 13 | `las` | 7,676,862 | median form 2; `las` 6,901,084 (3450542x), `Las` 762,073 (381036x), `LAS` 13,401 (6700x) |
| 14 | `una` | 6,470,225 | median form 3; `una` 6,122,242 (2040747x), `Una` 336,582 (112194x), `UNA` 6,872 (2291x) |
| 16 | `por` | 5,679,737 | median form 6; `por` 5,156,383 (859397x), `Por` 506,757 (84460x), `POR` 12,209 (2035x) |
| 17 | `no` | 4,529,621 | median form 17; `no` 3,791,093 (223005x), `No` 714,677 (42040x), `NO` 22,790 (1341x) |
| 18 | `poder` | 4,528,848 | median form 23; `puede` 1,473,913 (64083x), `pueden` 715,086 (31091x), `puedes` 308,840 (13428x), `poder` 232,367 (10103x) |
| 21 | `este` | 4,097,680 | median form 42; `este` 1,309,655 (31182x), `esta` 980,140 (23337x), `Este` 478,918 (11403x), `estos` 384,814 (9162x) |
| 22 | `haber` | 4,075,617 | median form 20.5; `ha` 1,181,260 (57622x), `han` 551,070 (26881x), `hay` 519,029 (25318x), `haya` 267,329 (13040x) |
| 23 | `o` | 3,976,379 | median form 9.5; `o` 3,778,580 (397745x), `u` 130,194 (13705x), `O` 50,070 (5271x), `ó` 16,350 (1721x) |
| 24 | `más` | 3,948,760 | median form 16; `más` 3,625,361 (226585x), `Más` 199,147 (12447x), `mas` 94,761 (5923x), `Mas` 19,520 (1220x) |
| 25 | `estar` | 3,788,835 | median form 20; `está` 1,319,051 (65953x), `están` 594,336 (29717x), `estar` 282,614 (14131x), `Estás` 208,180 (10409x) |
| 26 | `todo` | 3,062,450 | median form 4.5; `todos` 932,874 (207305x), `todo` 902,958 (200657x), `todas` 502,098 (111577x), `toda` 272,157 (60479x) |
| 28 | `tener` | 2,881,689 | median form 14; `tiene` 809,778 (57841x), `tienen` 348,769 (24912x), `tener` 343,772 (24555x), `tienes` 137,760 (9840x) |
| 29 | `como` | 2,838,371 | median form 4; `como` 2,638,378 (659594x), `Como` 195,583 (48896x) |

_1,688 more not shown._

### Singular/plural mismatch (47)

Lemma looks like a plural whose stripped form maps to another listed lemma.

| rank | lemma | freq | detail |
|---|---|---|---|
| 8 | `los` | 12,681,955 | `lo` lemmatises to `lo` (rank 31) |
| 13 | `las` | 7,676,862 | `la` lemmatises to `la` (rank 2) |
| 103 | `después` | 558,679 | `despué` lemmatises to `despué` (rank 44,511) |
| 115 | `país` | 515,809 | `paí` lemmatises to `paí` (rank 54,931) |
| 145 | `antes` | 445,489 | `ante` lemmatises to `ante` (rank 724) |
| 155 | `nos` | 435,824 | `no` lemmatises to `no` (rank 17) |
| 157 | `dios` | 433,923 | `dio` lemmatises to `dar` (rank 72) |
| 167 | `además` | 410,202 | `ademá` lemmatises to `ademá` (rank 55,427) |
| 213 | `unos` | 346,194 | `uno` lemmatises to `uno` (rank 52) |
| 214 | `ellos` | 345,818 | `ello` lemmatises to `ello` (rank 683) |
| 219 | `nosotros` | 342,067 | `nosotro` lemmatises to `nosotro` (rank 41,402) |
| 261 | `les` | 286,633 | `le` lemmatises to `le` (rank 61) |
| 271 | `mes` | 282,116 | `me` lemmatises to `me` (rank 125) |
| 369 | `gracias` | 225,613 | `gracia` lemmatises to `gracia` (rank 2,710) |
| 393 | `inglés` | 215,518 | `inglé` lemmatises to `inglé` (rank 53,043) |
| 793 | `ambos` | 113,513 | `ambo` lemmatises to `ambo` (rank 32,977) |
| 1026 | `ellas` | 86,820 | `ella` lemmatises to `ella` (rank 324) |
| 1149 | `parís` | 76,257 | `parí` lemmatises to `parir` (rank 9,809) |
| 1465 | `lejos` | 57,185 | `lejo` lemmatises to `lejo` (rank 49,000) |
| 1806 | `alrededores` | 44,862 | `alrededor` lemmatises to `alrededor` (rank 621) |
| 1988 | `martes` | 39,943 | `marte` lemmatises to `mar` (rank 535) |
| 2158 | `quizás` | 36,256 | `quizá` lemmatises to `quizá` (rank 3,133) |
| 2311 | `apenas` | 32,898 | `apena` lemmatises to `apenar` (rank 18,839) |
| 3243 | `cumpleaños` | 19,802 | `cumpleaño` lemmatises to `cumpleaño` (rank 45,408) |
| 3770 | `mediados` | 15,431 | `mediado` lemmatises to `mediar` (rank 9,995) |

_22 more not shown._

### Lemma consistency (295)

Lemma that, met alone, lemmatises to another listed lemma (single words, so a hint, not a verdict).

| rank | lemma | freq | detail |
|---|---|---|---|
| 29 | `como` | 2,838,371 | alone, `como` lemmatises to `cómo` (rank 86) |
| 34 | `tu` | 1,999,950 | alone, `tu` lemmatises to `tú` (rank 435) |
| 78 | `mi` | 746,843 | alone, `mi` lemmatises to `mí` (rank 720) |
| 164 | `cuenta` | 420,815 | alone, `cuenta` lemmatises to `contar` (rank 189) |
| 200 | `cual` | 359,884 | alone, `cual` lemmatises to `cuál` (rank 558) |
| 354 | `vista` | 232,022 | alone, `vista` lemmatises to `ver` (rank 55) |
| 374 | `política` | 224,154 | alone, `política` lemmatises to `político` (rank 764) |
| 412 | `marca` | 205,899 | alone, `marca` lemmatises to `marcar` (rank 1,218) |
| 413 | `paso` | 205,417 | alone, `paso` lemmatises to `pasar` (rank 210) |
| 501 | `entrada` | 173,007 | alone, `entrada` lemmatises to `entrar` (rank 545) |
| 506 | `dicho` | 171,236 | alone, `dicho` lemmatises to `decir` (rank 63) |
| 542 | `hecho` | 159,018 | alone, `hecho` lemmatises to `hacer` (rank 32) |
| 565 | `pago` | 153,659 | alone, `pago` lemmatises to `pagar` (rank 540) |
| 570 | `china` | 152,188 | alone, `china` lemmatises to `chino` (rank 1,698) |
| 593 | `compra` | 145,423 | alone, `compra` lemmatises to `comprar` (rank 257) |
| 609 | `pasado` | 141,969 | alone, `pasado` lemmatises to `pasar` (rank 210) |
| 627 | `fuera` | 138,156 | alone, `fuera` lemmatises to `ser` (rank 9) |
| 738 | `peso` | 121,921 | alone, `peso` lemmatises to `pesar` (rank 837) |
| 760 | `inicio` | 117,796 | alone, `inicio` lemmatises to `iniciar` (rank 779) |
| 790 | `cuanto` | 113,922 | alone, `cuanto` lemmatises to `cuánto` (rank 957) |
| 792 | `envío` | 113,608 | alone, `envío` lemmatises to `enviar` (rank 175) |
| 810 | `pedido` | 110,056 | alone, `pedido` lemmatises to `pedir` (rank 551) |
| 818 | `visita` | 109,116 | alone, `visita` lemmatises to `visitar` (rank 343) |
| 823 | `causa` | 108,438 | alone, `causa` lemmatises to `causar` (rank 672) |
| 875 | `anuncio` | 103,038 | alone, `anuncio` lemmatises to `anunciar` (rank 1,145) |

_270 more not shown._

### Short lemmas (51)

Check these are real words.

| rank | lemma | freq | detail |
|---|---|---|---|
| 1 | `de` | 63,557,739 | `de` -> `de`, `del` -> `de`, `De` -> `de`, `DE` -> `de`, `Del` -> `de` |
| 2 | `la` | 24,773,839 | `La` -> `la`, `la` -> `la`, `LA` -> `la`, `le` -> `le`, `-la` -> `la` |
| 3 | `en` | 21,683,226 | `en` -> `en`, `En` -> `en`, `EN` -> `en`, `-en` -> `en`, `Em` -> `en` |
| 4 | `y` | 21,668,329 | `y` -> `y`, `Y` -> `y`, `e` -> `y`, `-y` -> `y`, `yes` -> `y` |
| 5 | `el` | 19,876,668 | `el` -> `el`, `El` -> `el`, `EL` -> `el`, `-El` -> `el`, `-Ella` -> `el` |
| 6 | `a` | 17,265,386 | `al` -> `a`, `a` -> `a`, `A` -> `a`, `Al` -> `a`, `AL` -> `a` |
| 12 | `un` | 7,779,101 | `un` -> `un`, `Un` -> `un`, `UN` -> `un`, `1` -> `uno`, `-un` -> `un` |
| 15 | `su` | 6,366,939 | `su` -> `su`, `sus` -> `su`, `Su` -> `su`, `Sus` -> `su`, `SU` -> `su` |
| 17 | `no` | 4,529,621 | `no` -> `no`, `No` -> `no`, `NO` -> `no`, `-No` -> `no`, `-no` -> `no` |
| 20 | `se` | 4,172,762 | `se` -> `se`, `me` -> `me`, `Se` -> `se`, `Te` -> `te`, `te` -> `te` |
| 23 | `o` | 3,976,379 | `o` -> `o`, `u` -> `o`, `O` -> `o`, `ó` -> `o`, `O.` -> `o` |
| 31 | `lo` | 2,454,286 | `lo` -> `lo`, `Lo` -> `lo`, `LO` -> `lo`, `-Lo` -> `lo`, `-lo` -> `lo` |
| 34 | `tu` | 1,999,950 | `tus` -> `tu`, `tu` -> `tú`, `Tus` -> `tu`, `Tu` -> `tú`, `TU` -> `tu` |
| 35 | `si` | 1,908,220 | `Si` -> `si`, `si` -> `si`, `SI` -> `si`, `SiS` -> `sis`, `-Si` -> `si` |
| 61 | `le` | 956,485 | `le` -> `le`, `Le` -> `le`, `LE` -> `le`, `-le` -> `le`, `-Le` -> `le` |
| 78 | `mi` | 746,843 | `mi` -> `mí`, `mis` -> `mi`, `Mis` -> `mi`, `Mi` -> `mi`, `MI` -> `mi` |
| 89 | `ir` | 671,820 | `iba` -> `ir`, `ir` -> `ir`, `vaya` -> `ir`, `va` -> `ir`, `vayamos` -> `ir` |
| 92 | `ya` | 654,261 | `ya` -> `ya`, `Ya` -> `ya`, `YA` -> `ya`, `-ya` -> `ya`, `-Ya` -> `ya` |
| 95 | `te` | 642,506 | `te` -> `te`, `Te` -> `te`, `TE` -> `te`, `tees` -> `te`, `tes` -> `tes` |
| 125 | `me` | 479,745 | `Me` -> `me`, `me` -> `me`, `ME` -> `me`, `-me` -> `me`, `mE` -> `me` |
| 160 | `él` | 426,300 | `él` -> `él`, `Él` -> `él`, `ÉL` -> `él`, `Èl` -> `él`, `-él` -> `él` |
| 241 | `ni` | 311,467 | `ni` -> `ni`, `Ni` -> `ni`, `NI` -> `ni`, `-ni` -> `ni`, `Nis` -> `nis` |
| 250 | `yo` | 299,876 | `yo` -> `yo`, `Yo` -> `yo`, `YO` -> `yo`, `-yo` -> `yo`, `yos` -> `yo` |
| 352 | `sí` | 232,987 | `sí` -> `sí`, `Sí` -> `sí`, `Si` -> `si`, `si` -> `si`, `SÍ` -> `sí` |
| 435 | `tú` | 197,395 | `tú` -> `tú`, `tu` -> `tú`, `Tú` -> `tú`, `Tu` -> `tú`, `TÚ` -> `tú` |

_26 more not shown._

### Case merges (0)

Non-lowercase lemmas, with the lowercase twin where one is listed.

_none_

### wordfreq comparison

wordfreq is not installed in this environment (install it into FREQUER_DEPS).

## Foreign-word candidates

_none_

## Proper-noun candidates

| rank | lemma | freq | signal |
|---|---|---|---|
| 157 | `dios` | 433,923 | PROPN 0%, capitalised forms 94% |
| 363 | `estados unidos` | 227,982 | PROPN 9%, capitalised forms 100% |
| 436 | `españa` | 196,406 | PROPN 100%, capitalised forms 100% |
| 570 | `china` | 152,188 | PROPN 100%, capitalised forms 100% |
| 641 | `san` | 136,617 | PROPN 1%, capitalised forms 97% |
| 674 | `méxico` | 131,128 | PROPN 100%, capitalised forms 100% |
| 691 | `tv` | 128,526 | PROPN 2%, capitalised forms 97% |
| 746 | `europa` | 120,765 | PROPN 99%, capitalised forms 100% |
| 829 | `barcelona` | 107,729 | PROPN 100%, capitalised forms 100% |
| 855 | `madrid` | 105,046 | PROPN 99%, capitalised forms 99% |
| 991 | `israel` | 90,858 | PROPN 100%, capitalised forms 100% |
| 1149 | `parís` | 76,257 | PROPN 100%, capitalised forms 100% |
| 1197 | `francia` | 72,975 | PROPN 100%, capitalised forms 100% |
| 1200 | `nueva york` | 72,884 | PROPN 100%, capitalised forms 100% |
| 1248 | `londres` | 69,453 | PROPN 100%, capitalised forms 100% |
| 1362 | `alemania` | 62,923 | PROPN 100%, capitalised forms 100% |
| 1395 | `italia` | 60,814 | PROPN 100%, capitalised forms 100% |
| 1412 | `colombia` | 59,948 | PROPN 99%, capitalised forms 99% |
| 1427 | `pc` | 59,216 | PROPN 2%, capitalised forms 98% |
| 1495 | `roma` | 55,937 | PROPN 100%, capitalised forms 100% |
| 1579 | `reino unido` | 52,889 | PROPN 0%, capitalised forms 100% |
| 1607 | `canadá` | 52,131 | PROPN 100%, capitalised forms 100% |
| 1619 | `usb` | 51,500 | PROPN 27%, capitalised forms 98% |
| 1636 | `ue` | 50,750 | PROPN 100%, capitalised forms 100% |
| 1638 | `chile` | 50,703 | PROPN 93%, capitalised forms 93% |

## Alternative ranking scores

How each score reorders the default's top 5,000. Dispersion is over hash buckets of documents; see README for the definitions. Rows are the biggest risers and fallers.

| score | top-5k overlap | Spearman |
|---|---|---|
| document_frequency | 99.0% | 0.998 |
| juilland_u | 100.0% | 1.000 |
| juilland_u_corrected | 100.0% | 1.000 |
| dp_adjusted | 99.9% | 1.000 |
| cd_blend | 99.5% | 0.999 |

### `document_frequency`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `por el contrario` | 4869 | 4719 | -150 | 11,059 | 10,984 | 0.990 | 0.039 |
| `esencialmente` | 4841 | 4694 | -147 | 11,136 | 11,066 | 0.991 | 0.037 |
| `profundizar` | 4921 | 4774 | -147 | 10,852 | 10,774 | 0.989 | 0.046 |
| `activamente` | 4913 | 4766 | -147 | 10,869 | 10,796 | 0.991 | 0.035 |
| `gratuitamente` | 4349 | 4203 | -146 | 13,216 | 13,114 | 0.991 | 0.036 |
| `tom` | 1830 | 4051 | +2,221 | 45,004 | 13,908 | 0.983 | 0.063 |
| `love` | 3132 | 5066 | +1,934 | 21,934 | 9,823 | 0.987 | 0.052 |
| `ascendente` | 4401 | 6149 | +1,748 | 12,939 | 7,131 | 0.985 | 0.062 |
| `remate` | 4283 | 5656 | +1,373 | 13,462 | 8,196 | 0.987 | 0.052 |
| `mary` | 4046 | 5352 | +1,306 | 14,649 | 8,973 | 0.977 | 0.088 |

### `juilland_u`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `por su parte` | 4480 | 4470 | -10 | 12,590 | 12,502 | 0.992 | 0.031 |
| `beneficioso` | 4744 | 4735 | -9 | 11,448 | 11,308 | 0.991 | 0.036 |
| `a la vez que` | 4774 | 4765 | -9 | 11,359 | 11,292 | 0.991 | 0.035 |
| `corporación` | 4294 | 4285 | -9 | 13,424 | 12,874 | 0.992 | 0.030 |
| `gritar` | 3938 | 3930 | -8 | 15,420 | 14,913 | 0.993 | 0.030 |
| `mary` | 4046 | 4086 | +40 | 14,649 | 8,973 | 0.977 | 0.088 |
| `tom` | 1830 | 1851 | +21 | 45,004 | 13,908 | 0.983 | 0.063 |
| `ascendente` | 4401 | 4419 | +18 | 12,939 | 7,131 | 0.985 | 0.062 |
| `remate` | 4283 | 4298 | +15 | 13,462 | 8,196 | 0.987 | 0.052 |
| `client` | 4761 | 4776 | +15 | 11,387 | 7,615 | 0.987 | 0.053 |

### `juilland_u_corrected`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `rentabilidad` | 4776 | 4769 | -7 | 11,359 | 10,957 | 0.991 | 0.039 |
| `a la vez que` | 4774 | 4768 | -6 | 11,359 | 11,292 | 0.991 | 0.035 |
| `venezolano` | 4768 | 4762 | -6 | 11,373 | 10,746 | 0.991 | 0.036 |
| `sonreír` | 4767 | 4761 | -6 | 11,376 | 11,012 | 0.991 | 0.036 |
| `ajeno` | 4773 | 4767 | -6 | 11,360 | 11,154 | 0.991 | 0.035 |
| `mary` | 4046 | 4086 | +40 | 14,649 | 8,973 | 0.977 | 0.088 |
| `tom` | 1830 | 1851 | +21 | 45,004 | 13,908 | 0.983 | 0.063 |
| `ascendente` | 4401 | 4418 | +17 | 12,939 | 7,131 | 0.985 | 0.062 |
| `remate` | 4283 | 4298 | +15 | 13,462 | 8,196 | 0.987 | 0.052 |
| `client` | 4761 | 4776 | +15 | 11,387 | 7,615 | 0.987 | 0.053 |

### `dp_adjusted`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `casual` | 4865 | 4833 | -32 | 11,074 | 10,692 | 0.992 | 0.032 |
| `herencia` | 4785 | 4758 | -27 | 11,311 | 10,906 | 0.992 | 0.033 |
| `intestino` | 4797 | 4770 | -27 | 11,276 | 10,584 | 0.992 | 0.033 |
| `consistente` | 4681 | 4655 | -26 | 11,736 | 11,602 | 0.992 | 0.032 |
| `ilusión` | 4840 | 4814 | -26 | 11,138 | 10,769 | 0.992 | 0.034 |
| `mary` | 4046 | 4195 | +149 | 14,649 | 8,973 | 0.977 | 0.088 |
| `tom` | 1830 | 1907 | +77 | 45,004 | 13,908 | 0.983 | 0.063 |
| `ascendente` | 4401 | 4472 | +71 | 12,939 | 7,131 | 0.985 | 0.062 |
| `remate` | 4283 | 4338 | +55 | 13,462 | 8,196 | 0.987 | 0.052 |
| `love` | 3132 | 3179 | +47 | 21,934 | 9,823 | 0.987 | 0.052 |

### `cd_blend`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `por el contrario` | 4869 | 4781 | -88 | 11,059 | 10,984 | 0.990 | 0.039 |
| `esencialmente` | 4841 | 4762 | -79 | 11,136 | 11,066 | 0.991 | 0.037 |
| `resumir` | 4880 | 4804 | -76 | 11,006 | 10,907 | 0.991 | 0.037 |
| `empeorar` | 4860 | 4785 | -75 | 11,089 | 10,940 | 0.990 | 0.038 |
| `dedicarse` | 4944 | 4870 | -74 | 10,780 | 10,665 | 0.990 | 0.037 |
| `tom` | 1830 | 2796 | +966 | 45,004 | 13,908 | 0.983 | 0.063 |
| `love` | 3132 | 3978 | +846 | 21,934 | 9,823 | 0.987 | 0.052 |
| `ascendente` | 4401 | 5215 | +814 | 12,939 | 7,131 | 0.985 | 0.062 |
| `remate` | 4283 | 4938 | +655 | 13,462 | 8,196 | 0.987 | 0.052 |
| `mary` | 4046 | 4667 | +621 | 14,649 | 8,973 | 0.977 | 0.088 |

## Excluded lemmas

`es.tsv` (sha256 `d65cd2427cf419f2`) lists 1,404 exclusions; 979 lemmas were dropped from the top 40,000 before cutting it (exclude-abbreviation 46, exclude-boilerplate 28, exclude-english 824, exclude-foreign 16, exclude-fragment 10, exclude-letter 24, exclude-numeral 31). Lower ranks moved up.

| rank before | lemma | class | reason |
|---|---|---|---|
| 466 | `jetcost` | exclude-boilerplate | flight-search site brand |
| 532 | `low` | exclude-fragment | developer 2026-11-01: fragment of a loan phrase or plural form, excluded |
| 539 | `cost` | exclude-fragment | developer 2026-11-01: fragment of a loan phrase or plural form, excluded |
| 743 | `the` | exclude-english | English article |
| 1007 | `x` | exclude-letter | developer 2026-11-01: single letters excluded |
| 1147 | `c` | exclude-letter | developer 2026-11-01: single letters excluded |
| 1188 | `of` | exclude-english | English preposition |
| 1202 | `á` | exclude-letter | developer 2026-11-01: single letters excluded |
| 1278 | `b` | exclude-letter | developer 2026-11-01: single letters excluded |
| 1299 | `city` | exclude-english | English word in names |
| 1363 | `g` | exclude-letter | developer 2026-11-01: single letters excluded |
| 1400 | `i` | exclude-letter | developer 2026-11-01: single letters excluded |
| 1453 | `in` | exclude-english | English preposition |
| 1620 | `and` | exclude-english | English conjunction |
| 1726 | `beach` | exclude-english | not a Spanish loan |
| 1759 | `s` | exclude-letter | developer 2026-11-01: single letters excluded |
| 1828 | `ii` | exclude-numeral | developer 2026-11-01: roman numerals excluded |
| 1874 | `d` | exclude-letter | developer 2026-11-01: single letters excluded |
| 2024 | `new` | exclude-english | English template text |
| 2055 | `home` | exclude-english | English template text |
| 2202 | `t` | exclude-letter | developer 2026-11-01: single letters excluded |
| 2373 | `to` | exclude-english | English preposition |
| 2401 | `m` | exclude-letter | developer 2026-11-01: single letters excluded |
| 2461 | `house` | exclude-english | English template text |
| 2498 | `v` | exclude-letter | developer 2026-11-01: single letters excluded |
| 2566 | `hp` | exclude-foreign | developer 2026-11-01: brand acronym excluded |
| 2658 | `by` | exclude-english | English preposition |
| 2768 | `n` | exclude-letter | developer 2026-11-01: single letters excluded |
| 2791 | `black` | exclude-english | English colour word |
| 2842 | `grand` | exclude-english | English in brand names |
| 2853 | `e` | exclude-letter | developer 2026-11-01: single letters excluded |
| 2884 | `f` | exclude-letter | developer 2026-11-01: single letters excluded |
| 2903 | `airport` | exclude-english | English for aeropuerto |
| 2983 | `island` | exclude-english | English place word |
| 3022 | `on` | exclude-english | English preposition |
| 3061 | `iii` | exclude-numeral | developer 2026-11-01: roman numerals excluded |
| 3075 | `for` | exclude-english | English preposition |
| 3081 | `international` | exclude-english | English for internacional |
| 3092 | `best` | exclude-english | English word |
| 3120 | `west` | exclude-english | English place word |
| 3132 | `love` | exclude-english | English word |
| 3141 | `air` | exclude-english | English in brand names |
| 3160 | `ltd` | exclude-boilerplate | company-name template suffix |
| 3192 | `lg` | exclude-foreign | developer 2026-11-01: brand acronym excluded |
| 3257 | `world` | exclude-english | English word |
| 3278 | `group` | exclude-english | English word in names |
| 3324 | `di` | exclude-foreign | developer 2026-11-01: foreign name particle excluded |
| 3366 | `mb` | exclude-abbreviation | abbreviation or unit symbol (developer 2026-11-01: abbreviations excluded for now) |
| 3413 | `english` | exclude-english | English word |
| 3499 | `white` | exclude-english | English colour word |
| 3570 | `do` | exclude-foreign | developer 2026-11-01: foreign name particle excluded |
| 3593 | `us` | exclude-english | English pronoun/domain |
| 3600 | `one` | exclude-english | English word |
| 3622 | `l` | exclude-letter | developer 2026-11-01: single letters excluded |
| 3630 | `file` | exclude-english | English for archivo |
| 3631 | `car` | exclude-english | English word |
| 3689 | `mainland` | exclude-english | English listing text |
| 3696 | `am` | exclude-english | English time suffix |
| 3736 | `business` | exclude-english | English word |
| 3763 | `free` | exclude-english | English word |

_919 more in the exclusion file._


## Junk-filter heuristics

Rules on: diversity, citation, foreign, shape, propn_band; accent merges at ratio 5.0. Window: the 105,425 ranked lemmas (after the exclusion list) that fill the top 40,000. Actions: keep 28,425, number-drop 5, pending 3, place-drop 822, propn-drop 38,623, review-drop 25,975, review-keep 11,572.

### Hits and overlap (window)

Diagonal: lemmas the rule flags; off-diagonal: lemmas both rules flag.

| | diversity | citation | foreign | shape | propn_band | propn_usage |
|---|---:|---:|---:|---:|---:|---:|
| diversity | 421 | 4 | 0 | 34 | 106 | 0 |
| citation | 4 | 326 | 0 | 38 | 0 | 0 |
| foreign | 0 | 0 | 0 | 0 | 0 | 0 |
| shape | 34 | 38 | 0 | 4,613 | 1,740 | 0 |
| propn_band | 106 | 0 | 0 | 1,740 | 18,603 | 0 |
| propn_usage | 0 | 0 | 0 | 0 | 0 | 0 |

Proper nouns dropped alone (capitalised in >= 90% of running text): 38,623.

### Low diversity

Documents reached / documents expected at random, below 0.6 (frequency >= 20): 421 in the window. For comparison, each log2-frequency band's 2nd percentile: 16-31: 0.72, 32-63: 0.74, 64-127: 0.77, 128-255: 0.78, 256-511: 0.78, 512-1023: 0.78, 1024-2047: 0.79, 2048-4095: 0.82, 4096-8191: 0.83, 8192-16383: 0.84, 16384-32767: 0.85, 32768-65535: 0.86, 65536-131071: 0.87, 131072-262143: 0.86.

Examples: `tom` (1813), `tiquete` (2260), `ascendente` (4323), `pseudónimo` (5645), `pseudo` (5702), `netcomponents` (6440), `de aquí en adelante` (6565), `bora` (9039), `microarea` (9733), `moncler` (11008), `wishtrips` (11969), `asimtap` (14358), `fpnm` (16741), `vbulletin` (16990), `luge` (17071), `invoice` (18491), `langa` (20294), `pcbs` (21637), `idnet` (22262), `stardoll` (22348), `nopb` (22470), `allover` (23311), `megaexit` (23326), `prorock-perforación` (23753), `subiza` (24059), `tradingview` (24486), `dimatra` (24581), `gotesa` (24711), `yanni` (24908), `tomasa` (25327), `cinvestav` (25518), `naf` (25718), `tudanca` (26045), `al-tec` (26795), `linked` (27458), `whaly` (28669), `jovees` (29157), `kendu` (29410), `mectrol` (30027), `desguace` (30675)

### Accent merges (8,970)

| from | into | frequency moved | evidence |
|---|---|---:|---|
| `cimbrar` | `cimbra` | 81 | review: split (cimbra, cimbras) |
| `hombr` | `hombre` | 32 | review: split (Hombr, hombr) |
| `afijar` | `afijo` | 56 | review: split (afijo) |
| `desparejar` | `desparejo` | 36 | review: split (desparejo) |
| `emplomar` | `emplomado` | 28 | review: split (emplomado, emplomados) |
| `bazucar` | `bazuco` | 9 | review: split (bazuco) |
| `mariscar` | `mariscada` | 51 | review: split (Mariscada, Mariscadas, mariscada, mariscadas) |
| `desplantar` | `desplante` | 35 | review: split (Desplante, desplante) |
| `salariar` | `salariado` | 21 | review: split (salariado, salariados) |
| `trajinero` | `trajinera` | 35 | review: split (Trajinera, trajinera, trajineras) |
| `importuno` | `importunar` | 25 | review: split (importuna) |
| `escorzar` | `escorzo` | 32 | review: split (escorzo) |
| `faldear` | `faldeo` | 30 | review: split (Faldeo, faldeo) |
| `verdear` | `verdeo` | 22 | review: split (Verdeo, verdeo) |
| `miniar` | `minio` | 16 | review: split (Minio, minio) |
| `canana` | `cananeo` | 11 | review: split (cananita) |
| `emplastar` | `emplasto` | 38 | review: split (Emplaste, Emplasto, emplaste, emplasto) |
| `albardar` | `albarda` | 37 | review: split (Albarda, albarda, albardas) |
| `secretaria` | `secretario` | 725 | review: merge |
| `wi-fi` | `wifi` | 61,500 | review: merge |
| `gb` | `gigabyte` | 1,577 | review: merge |
| `manager` | `mánager` | 13,685 | review: merge |
| `info` | `información` | 12,690 | review: merge |
| `felicitaciones` | `felicitación` | 10,314 | review: merge |
| `tweet` | `tuit` | 10,356 | review: merge |
| `junior` | `júnior` | 6,697 | review: merge |
| `inscríbete` | `inscribir` | 3,945 | review: merge |
| `altísimo` | `alto` | 1,343 | review: merge |
| `santa` | `santo` | 5,335 | review: merge |
| `pixel` | `píxel` | 4,075 | review: merge |
| `aparthotel` | `apartotel` | 4,500 | review: merge |
| `indígeno` | `indígena` | 39 | review: merge |
| `herpe` | `herpes` | 3,281 | review: merge |
| `boulevard` | `bulevar` | 3,422 | review: merge |
| `lesbiano` | `lesbiana` | 37 | review: merge |
| `alojándote` | `alojarse` | 3,050 | review: merge |
| `bowl` | `bol` | 2,075 | review: merge |
| `sofá-cama` | `sofá cama` | 2,781 | review: merge |
| `abagado` | `abogado` | 2,969 | review: merge |
| `ud` | `usted` | 2,774 | review: merge |
| `cappuccino` | `capuchino` | 2,722 | review: merge |
| `bermuda` | `bermudas` | 1,973 | review: merge |
| `corner` | `córner` | 1,857 | review: merge |
| `pymes` | `pyme` | 1,769 | review: merge |
| `guru` | `gurú` | 1,961 | review: merge |
| `tragamoneda` | `tragamonedas` | 2,624 | review: merge |
| `drone` | `dron` | 1,120 | review: merge |
| `vendidor` | `vendedor` | 1,827 | review: merge |
| `fotocopiador` | `fotocopiadora` | 1,784 | review: merge |
| `morena` | `moreno` | 1,948 | review: merge |
| `champagne` | `champán` | 1,417 | review: merge |
| `ecg` | `electrocardiograma` | 1,648 | review: merge |
| `bistro` | `bistró` | 1,696 | review: merge |
| `garage` | `garaje` | 1,488 | review: merge |
| `carita` | `cara` | 1,485 | review: merge |
| `cricket` | `críquet` | 1,629 | review: merge |
| `padel` | `pádel` | 1,236 | review: merge |
| `scanner` | `escáner` | 1,284 | review: merge |
| `post-venta` | `posventa` | 490 | review: merge |
| `lavaplato` | `lavaplatos` | 1,530 | review: merge |
| `mándano` | `mandar` | 40 | review: merge |
| `eua` | `estados unidos` | 2,367 | review: merge |
| `cactu` | `cactus` | 1,559 | review: merge |
| `sandwich` | `sándwich` | 1,409 | review: merge |
| `basándono` | `basarse` | 1,962 | review: merge |
| `derby` | `derbi` | 1,414 | review: merge |
| `ton` | `tonelada` | 1,302 | review: merge |
| `mg` | `miligramo` | 1,001 | review: merge |
| `sabienda` | `a sabiendas` | 998 | review: merge |
| `techno` | `tecno` | 1,175 | review: merge |
| `shampoo` | `champú` | 1,356 | review: merge |
| `euromillón` | `euromillones` | 1,399 | review: merge |
| `pizzeria` | `pizzería` | 964 | review: merge |
| `surfing` | `surf` | 1,182 | review: merge |
| `epidermi` | `epidermis` | 1,259 | review: merge |
| `tobogan` | `tobogán` | 1,225 | review: merge |
| `seca` | `seco` | 1,035 | review: merge |
| `mola` | `molar` | 33 | review: merge |
| `trio` | `trío` | 1,042 | review: merge |
| `escoje` | `escoger` | 1,036 | review: merge |
| `baccarat` | `bacarrá` | 1,129 | review: merge |
| `ofreciéndol` | `ofrecer` | 1,045 | review: merge |
| `pony` | `poni` | 1,097 | review: merge |
| `cdmx` | `ciudad de méxico` | 1,000 | review: merge |
| `sha` | `sah` | 953 | review: merge |
| `directa` | `directo` | 596 | review: merge |
| `reunion` | `reunión` | 179 | review: merge |
| `samurai` | `samurái` | 1,080 | review: merge |
| `pbi` | `pib` | 918 | review: merge |
| `cds` | `cd` | 1,011 | review: merge |
| `implícitas` | `implícito` | 654 | review: merge |
| `llámeno` | `llamar` | 24 | review: merge |
| `crash` | `crac` | 815 | review: merge |
| `profilaxi` | `profilaxis` | 371 | review: merge |
| `ayúdeno` | `ayudar` | 300 | review: merge |
| `ebooks` | `ebook` | 762 | review: merge |
| `l-carnitina` | `carnitina` | 876 | review: merge |
| `permitiéndol` | `permitir` | 862 | review: merge |
| `serum` | `sérum` | 869 | review: merge |
| `guardabarro` | `guardabarros` | 869 | review: merge |
| `aparcacoche` | `aparcacoches` | 845 | review: merge |
| `camper` | `cámper` | 869 | review: merge |
| `fue` | `ser` | 732 | review: merge |
| `ria` | `ría` | 667 | review: merge |
| `handicap` | `hándicap` | 718 | review: merge |
| `déco` | `art déco` | 829 | review: merge |
| `limpiaparabrisa` | `limpiaparabrisas` | 330 | review: merge |
| `sildenafil` | `sildenafilo` | 768 | review: merge |
| `contactándono` | `contactar` | 681 | review: merge |
| `tinnitu` | `tinnitus` | 263 | review: merge |
| `baseball` | `béisbol` | 608 | review: merge |
| `popup` | `pop-up` | 619 | review: merge |
| `tablets` | `tablet` | 537 | review: merge |
| `boxer` | `bóxer` | 640 | review: merge |
| `mini-bar` | `minibar` | 709 | review: merge |
| `switche` | `switch` | 992 | review: merge |
| `watt` | `vatio` | 725 | review: merge |
| `botox` | `bótox` | 757 | review: merge |
| `chili` | `chile` | 657 | review: merge |
| `kung` | `kung fu` | 575 | review: merge |
| `cutter` | `cúter` | 681 | review: merge |
| `raton` | `ratón` | 437 | review: merge |
| `reposacabeza` | `reposacabezas` | 694 | review: merge |
| `tumbón` | `tumbona` | 544 | review: merge |
| `iran` | `irán` | 446 | review: merge |
| `salmonella` | `salmonela` | 746 | review: merge |
| `permítano` | `permitir` | 32 | review: merge |
| `anti-envejecimiento` | `antienvejecimiento` | 633 | review: merge |
| `carótido` | `carótida` | 479 | review: merge |
| `co-fundador` | `cofundador` | 60 | review: merge |
| `haciéndol` | `hacer` | 106 | review: merge |
| `clorofilo` | `clorofila` | 700 | review: merge |
| `decó` | `art déco` | 580 | review: merge |
| `rodillero` | `rodillera` | 536 | review: merge |
| `sintaxi` | `sintaxis` | 41 | review: merge |
| `proporcionarno` | `proporcionar` | 34 | review: merge |
| `anti-virus` | `antivirus` | 429 | review: merge |
| `vu` | `déjà vu` | 567 | review: merge |
| `público-privada` | `público-privado` | 184 | review: merge |
| `das` | `dar` | 592 | review: merge |
| `perrero` | `perrera` | 567 | review: merge |
| `reflex` | `réflex` | 481 | review: merge |
| `público-privadas` | `público-privado` | 337 | review: merge |
| `recorré` | `recorrer` | 546 | review: merge |
| `siéntete` | `sentir` | 1,355 | review: merge |
| `ponerno` | `ponerse` | 54 | review: merge |
| `proporcionándol` | `proporcionar` | 506 | review: merge |
| `rayos-x` | `rayos x` | 474 | review: merge |
| `socio-económico` | `socioeconómico` | 536 | review: merge |
| `elevaluna` | `elevalunas` | 52 | review: merge |
| `volveo` | `volver` | 456 | review: merge |
| `adentrarno` | `adentrarse` | 82 | review: merge |
| `bunker` | `búnker` | 597 | review: merge |
| `portavaso` | `portavasos` | 462 | review: merge |
| `yoyo` | `yoyó` | 585 | review: merge |
| `basket` | `básquet` | 608 | review: merge |
| `candida` | `cándida` | 537 | review: merge |
| `cuclilla` | `cuclillas` | 296 | review: merge |
| `plu` | `plus` | 566 | review: merge |
| `albatro` | `albatros` | 337 | review: merge |
| `paris` | `parís` | 4,709 | review: merge |
| `roulette` | `ruleta` | 489 | review: merge |
| `notificarno` | `notificar` | 35 | review: merge |
| `antiarruga` | `antiarrugas` | 435 | review: merge |
| `configure` | `configurar` | 252 | review: merge |
| `maquilador` | `maquiladora` | 494 | review: merge |
| `troll` | `trol` | 384 | review: merge |
| `bonsai` | `bonsái` | 431 | review: merge |
| `boomerang` | `bumerán` | 467 | review: merge |
| `co-creación` | `cocreación` | 436 | review: merge |
| `reposabrazo` | `reposabrazos` | 455 | review: merge |
| `cognac` | `coñac` | 394 | review: merge |
| `gachó` | `gachas` | 386 | review: merge |
| `magnifico` | `magnífico` | 247 | review: merge |
| `mrur` | `morir` | 154 | review: merge |
| `outlets` | `outlet` | 359 | review: merge |
| `regañadiente` | `a regañadientes` | 384 | review: merge |
| `acompáñano` | `acompañar` | 309 | review: merge |
| `anti-spam` | `antispam` | 181 | review: merge |
| `ohm` | `ohmio` | 453 | review: merge |
| `brindándol` | `brindar` | 215 | review: merge |
| `anti-inflamatorio` | `antiinflamatorio` | 294 | review: merge |
| `centrándono` | `centrarse` | 150 | review: merge |
| `chia` | `chía` | 146 | review: merge |
| `corticoesteroid` | `corticoesteroide` | 363 | review: merge |
| `sana` | `sano` | 1,006 | review: merge |
| `sharia` | `sharía` | 386 | review: merge |
| `lio` | `lío` | 281 | review: merge |
| `sockets` | `socket` | 310 | review: merge |
| `vicenciana` | `vicenciano` | 381 | review: merge |
| `socio-cultural` | `sociocultural` | 388 | review: merge |
| `crucis` | `viacrucis` | 397 | review: merge |
| `empleados` | `empleado` | 286 | review: merge |
| `folder` | `fólder` | 551 | review: merge |
| `pop-ups` | `pop-up` | 409 | review: merge |
| `ad-hoc` | `ad hoc` | 335 | review: merge |
| `tio` | `tío` | 328 | review: merge |
| `coupon` | `cupón` | 303 | review: merge |
| `hornea` | `hornear` | 28 | review: merge |
| `hosteria` | `hostería` | 409 | review: merge |
| `máquinas-herramienta` | `máquina herramienta` | 254 | review: merge |
| `oblast` | `óblast` | 450 | review: merge |
| `publico` | `público` | 58 | review: merge |
| `implícita` | `implícito` | 366 | review: merge |
| `djs` | `dj` | 794 | review: merge |
| `espacio-temporal` | `espaciotemporal` | 229 | review: merge |
| `facilitarno` | `facilitar` | 257 | review: merge |
| `oceano` | `océano` | 128 | review: merge |
| `pre-venta` | `preventa` | 342 | review: merge |
| `pídel` | `pedir` | 72 | review: merge |
| `silicone` | `silicona` | 303 | review: merge |
| `actua` | `actuar` | 186 | review: merge |
| `aliens` | `alien` | 592 | review: merge |
| `catalog` | `catálogo` | 366 | review: merge |
| `escribiéndono` | `escribir` | 79 | review: merge |
| `eucarioto` | `eucariota` | 117 | review: merge |
| `pidiéndol` | `pedir` | 109 | review: merge |
| `sweater` | `suéter` | 295 | review: merge |
| `ying` | `yin` | 265 | review: merge |
| `apartaos` | `apartarse` | 459 | review: merge |
| `condominiums` | `condominio` | 374 | review: merge |
| `l-arginina` | `arginina` | 399 | review: merge |
| `meta-análisis` | `metaanálisis` | 369 | review: merge |
| `sur-oeste` | `suroeste` | 349 | review: merge |
| `vitamin` | `vitamina` | 392 | review: merge |
| `yogi` | `yogui` | 449 | review: merge |
| `zloty` | `esloti` | 367 | review: merge |
| `cabriolet` | `cabriolé` | 314 | review: merge |
| `dumplings` | `dumpling` | 305 | review: merge |
| `khmer` | `jemer` | 290 | review: merge |
| `orad` | `orar` | 354 | review: merge |
| `aluminium` | `aluminio` | 256 | review: merge |
| `polyester` | `poliéster` | 390 | review: merge |
| `anti-edad` | `antiedad` | 401 | review: merge |
| `prediabete` | `prediabetes` | 407 | review: merge |
| `vegan` | `vegano` | 390 | review: merge |
| `negarno` | `negarse` | 261 | review: merge |
| `pro-vida` | `provida` | 348 | review: merge |
| `rna` | `arn` | 347 | review: merge |
| `smoking` | `esmoquin` | 264 | review: merge |
| `tendr` | `tener` | 72 | review: merge |
| `escapatorio` | `escapatoria` | 284 | review: merge |
| `espantapájaro` | `espantapájaros` | 63 | review: merge |
| `euromillone` | `euromillones` | 127 | review: merge |
| `blazers` | `blazer` | 228 | review: merge |
| `bongo` | `bongó` | 342 | review: merge |
| `budas` | `buda` | 413 | review: merge |
| `costillita` | `costilla` | 378 | review: merge |
| `entr` | `entre` | 220 | review: merge |
| `micro-ondas` | `microondas` | 191 | review: merge |
| `muay` | `muay thai` | 292 | review: merge |
| `nautico` | `náutico` | 258 | review: merge |
| `disyuntivo` | `disyuntiva` | 29 | review: merge |
| `ruégote` | `rogar` | 92 | review: merge |
| `aluminum` | `aluminio` | 374 | review: merge |
| `anti-inmigrante` | `antiinmigrante` | 272 | review: merge |
| `bistrot` | `bistró` | 263 | review: merge |
| `co-autor` | `coautor` | 273 | review: merge |
| `en-línea` | `en línea` | 233 | review: merge |
| `freak` | `friki` | 306 | review: merge |
| `masai` | `masái` | 297 | review: merge |
| `no-violencia` | `no violencia` | 238 | review: merge |
| `paises` | `país` | 49 | review: merge |
| `pesaj` | `pésaj` | 238 | review: merge |
| `quiénes` | `quién` | 318 | review: merge |
| `shogun` | `sogún` | 298 | review: merge |
| `burdeo` | `burdeos` | 248 | review: merge |
| `díjol` | `decir` | 271 | review: merge |
| `ephod` | `efod` | 161 | review: merge |
| `portaobjeto` | `portaobjetos` | 384 | review: merge |
| `sentaos` | `sentarse` | 147 | review: merge |
| `sur-este` | `sureste` | 274 | review: merge |
| `ayudándono` | `ayudar` | 114 | review: merge |
| `co-creador` | `cocreador` | 199 | review: merge |
| `lactobacillus` | `lactobacilo` | 305 | review: merge |
| `magister` | `magíster` | 268 | review: merge |
| `portapapel` | `portapapeles` | 262 | review: merge |
| `afro-americano` | `afroamericano` | 132 | review: merge |
| `calculo` | `calcular` | 29 | review: merge |
| `casuístico` | `casuística` | 264 | review: merge |
| `expresas` | `expresar` | 248 | review: merge |
| `beta-caroteno` | `betacaroteno` | 134 | review: merge |
| `centr` | `centrar` | 239 | review: merge |
| `electronica` | `electrónica` | 275 | review: merge |
| `gabion` | `gavión` | 216 | review: merge |
| `muselino` | `muselina` | 261 | review: merge |
| `paratiroid` | `paratiroides` | 317 | review: merge |
| `totem` | `tótem` | 255 | review: merge |
| `virolo` | `virola` | 202 | review: merge |
| `acercándono` | `acercarse` | 117 | review: merge |
| `ctra` | `carretera` | 251 | review: merge |
| `enséñano` | `enseñar` | 28 | review: merge |
| `extragrand` | `extragrande` | 207 | review: merge |
| `mecena` | `mecenas` | 333 | review: merge |
| `post-producción` | `posproducción` | 295 | review: merge |
| `telex` | `télex` | 265 | review: merge |
| `tipográficos` | `tipográfico` | 284 | review: merge |
| `auto-realización` | `autorrealización` | 203 | review: merge |
| `catalogo` | `catálogo` | 220 | review: merge |
| `sofás-cama` | `sofá cama` | 239 | review: merge |
| `apartao` | `apartar` | 55 | review: merge |
| `contacteno` | `contactar` | 82 | review: merge |
| `cortex` | `córtex` | 243 | review: merge |
| `expresso` | `expreso` | 212 | review: merge |
| `khaki` | `caqui` | 244 | review: merge |
| `microfiber` | `microfibra` | 258 | review: merge |
| `plegador` | `plegadora` | 331 | review: merge |
| `pre-escolar` | `preescolar` | 213 | review: merge |
| `subid` | `subir` | 229 | review: merge |
| `auditorium` | `auditorio` | 243 | review: merge |
| `excreto` | `excretar` | 316 | review: merge |
| `pavimentador` | `pavimentadora` | 251 | review: merge |
| `pintalabio` | `pintalabios` | 280 | review: merge |
| `plantas` | `planta` | 204 | review: merge |
| `portabicicleta` | `portabicicletas` | 250 | review: merge |
| `pre-producción` | `preproducción` | 221 | review: merge |
| `reggaeton` | `reguetón` | 90 | review: merge |
| `verl` | `ver` | 149 | review: merge |
| `actualice` | `actualizar` | 291 | review: merge |
| `anti-polvo` | `antipolvo` | 35 | review: merge |
| `cuentagota` | `cuentagotas` | 212 | review: merge |
| `etica` | `ética` | 158 | review: merge |
| `gramíneo` | `gramínea` | 255 | review: merge |
| `otror` | `otrora` | 435 | review: merge |
| `quads` | `quad` | 48 | review: merge |
| `quasar` | `cuásar` | 222 | review: merge |
| `ame` | `amar` | 253 | review: merge |
| `condominium` | `condominio` | 194 | review: merge |
| `dejándol` | `dejar` | 144 | review: merge |
| `después-venta` | `posventa` | 207 | review: merge |
| `in-situ` | `in situ` | 312 | review: merge |
| `plexiglas` | `plexiglás` | 185 | review: merge |
| `pre-entrenamiento` | `preentrenamiento` | 217 | review: merge |
| `spirulina` | `espirulina` | 190 | review: merge |
| `vegana` | `vegano` | 505 | review: merge |
| `yo-yo` | `yoyó` | 188 | review: merge |
| `apocalypse` | `apocalipsis` | 245 | review: merge |
| `bendecida` | `bendecir` | 190 | review: merge |
| `cañado` | `cañada` | 1,027 | review: merge |
| `dra` | `doctor` | 261 | review: merge |
| `epsilon` | `épsilon` | 172 | review: merge |
| `imprime` | `imprimir` | 131 | review: merge |
| `intramuro` | `intramuros` | 175 | review: merge |
| `multi-función` | `multifunción` | 248 | review: merge |
| `raglan` | `raglán` | 189 | review: merge |
| `wraps` | `wrap` | 196 | review: merge |
| `correo-e` | `correo electrónico` | 261 | review: merge |
| `estr` | `estrás` | 62 | review: merge |
| `incidentales` | `incidental` | 156 | review: merge |
| `magnesium` | `magnesio` | 203 | review: merge |
| `moka` | `moca` | 175 | review: merge |
| `omnibus` | `ómnibus` | 171 | review: merge |
| `post-it` | `pósit` | 205 | review: merge |
| `rizada` | `rizado` | 230 | review: merge |
| `swingers` | `swinger` | 167 | review: merge |
| `anti-inflamatorias` | `antiinflamatorio` | 134 | review: merge |
| `bloq` | `bloqueo` | 148 | review: merge |
| `crayon` | `crayón` | 151 | review: merge |
| `cyan` | `cian` | 195 | review: merge |
| `hablándol` | `hablar` | 47 | review: merge |
| `hobbie` | `hobby` | 117 | review: merge |
| `inexactitudes` | `inexactitud` | 268 | review: merge |
| `leds` | `led` | 169 | review: merge |
| `naif` | `naíf` | 177 | review: merge |
| `patche` | `parche` | 136 | review: merge |
| `patr` | `patrón` | 58 | review: merge |
| `senora` | `señor` | 238 | review: merge |
| `tutu` | `tutú` | 174 | review: merge |
| `volleyball` | `voleibol` | 177 | review: merge |
| `barbecue` | `barbacoa` | 199 | review: merge |
| `centro-izquierda` | `centroizquierda` | 165 | review: merge |
| `doxycycline` | `doxiciclina` | 180 | review: merge |
| `enséñel` | `enseñar` | 146 | review: merge |
| `mini-juego` | `minijuego` | 205 | review: merge |
| `nickel` | `níquel` | 156 | review: merge |
| `re-enfocar` | `reenfocar` | 200 | review: merge |
| `volley` | `vóley` | 225 | review: merge |
| `afrikaans` | `afrikáans` | 173 | review: merge |
| `apart-hotel` | `apartahotel` | 161 | review: merge |
| `años-luz` | `año luz` | 260 | review: merge |
| `bazooka` | `bazuca` | 172 | review: merge |
| `brasileiro` | `brasileño` | 166 | review: merge |
| `chassis` | `chasis` | 181 | review: merge |
| `enviándol` | `enviar` | 167 | review: merge |
| `escribirno` | `escribir` | 28 | review: merge |
| `fakir` | `faquir` | 144 | review: merge |
| `garifuna` | `garífuna` | 208 | review: merge |
| `indústria` | `industria` | 164 | review: merge |
| `jajajaja` | `jaja` | 191 | review: merge |
| `minibu` | `minibús` | 83 | review: merge |
| `máquina-herramienta` | `máquina herramienta` | 265 | review: merge |
| `pyrex` | `pírex` | 151 | review: merge |
| `sudadero` | `sudadera` | 286 | review: merge |
| `anti-estrés` | `antiestrés` | 128 | review: merge |
| `antiarañazo` | `antiarañazos` | 133 | review: merge |
| `codero` | `codera` | 169 | review: merge |
| `cuidados` | `cuidado` | 158 | review: merge |
| `encuenstra` | `encontrar` | 172 | review: merge |
| `gilipolla` | `gilipollas` | 92 | review: merge |
| `golem` | `gólem` | 221 | review: merge |
| `grátis` | `gratis` | 186 | review: merge |
| `llamarno` | `llamar` | 26 | review: merge |
| `magyar` | `magiar` | 148 | review: merge |
| `materno-infantil` | `maternoinfantil` | 159 | review: merge |
| `mostraro` | `mostrar` | 134 | review: merge |
| `multi-funcional` | `multifuncional` | 177 | review: merge |
| `notícias` | `noticia` | 92 | review: merge |
| `olvidarno` | `olvidarse` | 40 | review: merge |
| `parpar` | `párpado` | 148 | review: merge |
| `planifique` | `planificar` | 36 | review: merge |
| `posavaso` | `posavasos` | 304 | review: merge |
| `spanglish` | `espanglish` | 109 | review: merge |
| `unisexo` | `unisex` | 186 | review: merge |
| `abrelata` | `abrelatas` | 213 | review: merge |
| `acercaos` | `acercarse` | 53 | review: merge |
| `alejarno` | `alejarse` | 41 | review: merge |
| `barberos` | `barbero` | 28 | review: merge |
| `centro-derecha` | `centroderecha` | 147 | review: merge |
| `corta` | `corto` | 686 | review: merge |
| `e-cigarrillo` | `cigarrillo electrónico` | 175 | review: merge |
| `guardacosta` | `guardacostas` | 292 | review: merge |
| `muell` | `muelle` | 1,385 | review: merge |
| `personalizabl` | `personalizable` | 2,817 | review: merge |
| `ofrecerl` | `ofrecer` | 2,230 | review: merge |
| `dobl` | `doble` | 285 | review: merge |
| `encuentr` | `encontrar` | 1,334 | review: merge |
| `brindarl` | `brindar` | 952 | review: merge |
| `puzl` | `puzle` | 1,094 | review: merge |
| `descargabl` | `descargable` | 1,034 | review: merge |
| `mostrarl` | `mostrar` | 420 | review: merge |
| `coleccionabl` | `coleccionable` | 143 | review: merge |
| `start-ups` | `startup` | 578 | review: merge |
| `prevenibl` | `prevenible` | 498 | review: merge |
| `jugabl` | `jugable` | 581 | review: merge |
| `waffl` | `wafle` | 474 | review: merge |
| `masticabl` | `masticable` | 330 | review: merge |
| `invaluabl` | `invaluable` | 300 | review: merge |
| `agradecerl` | `agradecer` | 262 | review: merge |
| `otorgarl` | `otorgar` | 125 | review: merge |
| `descartabl` | `descartable` | 245 | review: merge |
| `cazadores-recolector` | `cazador-recolector` | 198 | review: merge |
| `enviarl` | `enviar` | 410 | review: merge |
| `espectrometr` | `espectrometría` | 75 | review: merge |
| `idolatr` | `idolatría` | 97 | review: merge |
| `liposolubl` | `liposoluble` | 165 | review: merge |
| `compartirl` | `compartir` | 112 | review: merge |
| `hablarl` | `hablar` | 249 | review: merge |
| `llevarl` | `llevar` | 125 | review: merge |
| `portacabl` | `portacables` | 168 | review: merge |
| `psiquiátra` | `psiquiatra` | 122 | review: merge |
| `quitanieve` | `quitanieves` | 311 | review: merge |
| `roast` | `rosbif` | 160 | review: merge |
| `superf` | `superficie` | 160 | review: merge |
| `veintitanto` | `veintitantos` | 126 | review: merge |
| `agrocombustibl` | `agrocombustible` | 208 | review: merge |
| `aparcamento` | `aparcamiento` | 139 | review: merge |
| `arrepentío` | `arrepentirse` | 190 | review: merge |
| `auto-ayuda` | `autoayuda` | 56 | review: merge |
| `concordancias` | `concordancia` | 152 | review: merge |
| `curcumin` | `curcumina` | 220 | review: merge |
| `desbloqueabl` | `desbloqueable` | 108 | review: merge |
| `diciéndono` | `decir` | 66 | review: merge |
| `e-books` | `e-book` | 49 | review: merge |
| `emulator` | `emulador` | 163 | review: merge |
| `enséñal` | `enseñar` | 165 | review: merge |
| `ex-presidente` | `expresidente` | 93 | review: merge |
| `fueron` | `ser` | 73 | review: merge |
| `l-glutamina` | `glutamina` | 196 | review: merge |
| `l-teanina` | `teanina` | 104 | review: merge |
| `legionella` | `legionela` | 229 | review: merge |
| `muéstral` | `mostrar` | 77 | review: merge |
| `neuroendocrinos` | `neuroendocrino` | 174 | review: merge |
| `off-line` | `offline` | 36 | review: merge |
| `pancakes` | `panqueque` | 206 | review: merge |
| `polyimide` | `poliimida` | 143 | review: merge |
| `strikes` | `strike` | 184 | review: merge |
| `teka` | `teca` | 234 | review: merge |
| `vice-presidente` | `vicepresidente` | 116 | review: merge |
| `zig-zag` | `zigzag` | 206 | review: merge |
| `abrebotella` | `abrebotellas` | 134 | review: merge |
| `bajero` | `bajera` | 186 | review: merge |
| `boomers` | `boomer` | 173 | review: merge |
| `cazafantasma` | `cazafantasmas` | 133 | review: merge |
| `co-fundadora` | `cofundador` | 114 | review: merge |
| `conserve` | `conservar` | 185 | review: merge |
| `gangster` | `gánster` | 179 | review: merge |
| `informándol` | `informar` | 160 | review: merge |
| `kilate` | `quilate` | 142 | review: merge |
| `mamás` | `mamá` | 190 | review: merge |
| `poniéndono` | `ponerse` | 40 | review: merge |
| `reumatoideo` | `reumatoide` | 158 | review: merge |
| `aymara` | `aimara` | 356 | review: merge |
| `bacterial` | `bacteriano` | 146 | review: merge |
| `catamaran` | `catamarán` | 166 | review: merge |
| `cubano-americano` | `cubanoamericano` | 92 | review: merge |
| `ex-novia` | `exnovio` | 163 | review: merge |
| `hryvnia` | `grivna` | 172 | review: merge |
| `intimo` | `íntimo` | 145 | review: merge |
| `kilométro` | `kilómetro` | 219 | review: merge |
| `lapis` | `lapislázuli` | 143 | review: merge |
| `lic` | `licenciado` | 146 | review: merge |
| `mesquita` | `mezquita` | 88 | review: merge |
| `mitzvot` | `mitzvá` | 175 | review: merge |
| `multiplex` | `múltiplex` | 158 | review: merge |
| `otorgándol` | `otorgar` | 44 | review: merge |
| `portadocumento` | `portadocumentos` | 156 | review: merge |
| `portatarjeta` | `portatarjetas` | 224 | review: merge |
| `post-procesamiento` | `posprocesamiento` | 87 | review: merge |
| `quran` | `corán` | 149 | review: merge |
| `quórume` | `quórum` | 96 | review: merge |
| `recopilamos` | `recopilar` | 60 | review: merge |
| `requiem` | `réquiem` | 163 | review: merge |
| `retinoid` | `retinoide` | 163 | review: merge |
| `rodero` | `rodera` | 127 | review: merge |
| `sheij` | `jeque` | 142 | review: merge |
| `socio-económica` | `socioeconómico` | 197 | review: merge |
| `sur-oriental` | `suroriental` | 102 | review: merge |
| `telemetr` | `telemetría` | 260 | review: merge |
| `zircon` | `circón` | 195 | review: merge |
| `apocal` | `apocalipsis` | 235 | review: merge |
| `audio-visual` | `audiovisual` | 155 | review: merge |
| `berebere` | `bereber` | 43 | review: merge |
| `co-director` | `codirector` | 165 | review: merge |
| `consor` | `consorte` | 165 | review: merge |
| `cosmetica` | `cosmética` | 74 | review: merge |
| `explicaro` | `explicar` | 57 | review: merge |
| `gatero` | `gatera` | 123 | review: merge |
| `interoperabl` | `interoperable` | 92 | review: merge |
| `invitarl` | `invitar` | 127 | review: merge |
| `kilovatios-hora` | `kilovatio-hora` | 191 | review: merge |
| `kpop` | `k-pop` | 95 | review: merge |
| `limousine` | `limusina` | 187 | review: merge |
| `lockers` | `locker` | 66 | review: merge |
| `megapixels` | `megapíxel` | 133 | review: merge |
| `muertos` | `muerto` | 126 | review: merge |
| `niacin` | `niacina` | 131 | review: merge |
| `optimice` | `optimizar` | 113 | review: merge |
| `perjuicios` | `perjuicio` | 56 | review: merge |
| `playoffs` | `playoff` | 105 | review: merge |
| `polka` | `polca` | 159 | review: merge |
| `ponerl` | `poner` | 96 | review: merge |
| `portapapele` | `portapapeles` | 845 | review: merge |
| `pre-instalación` | `preinstalación` | 245 | review: merge |
| `pregúntel` | `preguntar` | 77 | review: merge |
| `socio-político` | `sociopolítico` | 166 | review: merge |
| `spin-offs` | `spin-off` | 95 | review: merge |
| `tamoxifen` | `tamoxifeno` | 153 | review: merge |
| `taser` | `táser` | 159 | review: merge |
| `tretinoin` | `tretinoína` | 117 | review: merge |
| `univ` | `universidad` | 200 | review: merge |
| `albume` | `álbum` | 76 | review: merge |
| `ansiso` | `ansioso` | 108 | review: merge |
| `apoyándono` | `apoyarse` | 25 | review: merge |
| `atrave` | `atravesar` | 127 | review: merge |
| `auto-conocimiento` | `autoconocimiento` | 87 | review: merge |
| `benchmarks` | `benchmark` | 148 | review: merge |
| `co-crear` | `cocrear` | 174 | review: merge |
| `co-presidente` | `copresidente` | 72 | review: merge |
| `convertío` | `convertir` | 39 | review: merge |
| `freelancers` | `freelance` | 85 | review: merge |
| `gral` | `general` | 134 | review: merge |
| `inclina` | `inclinar` | 99 | review: merge |
| `inmobiliarias` | `inmobiliaria` | 92 | review: merge |
| `inserte` | `insertar` | 97 | review: merge |
| `lame` | `lamer` | 56 | review: merge |
| `lanzallama` | `lanzallamas` | 164 | review: merge |
| `liquitación` | `liquidación` | 136 | review: merge |
| `mostrándol` | `mostrar` | 134 | review: merge |
| `nublo` | `nublar` | 210 | review: merge |
| `palabras-clave` | `palabra clave` | 176 | review: merge |
| `penalty` | `penalti` | 145 | review: merge |
| `pinado` | `pinada` | 162 | review: merge |
| `portabroca` | `portabrocas` | 117 | review: merge |
| `sacarino` | `sacarina` | 122 | review: merge |
| `click` | `clic` | 27,560 | review: merge |
| `rines` | `rin` | 24,527 | review: merge |
| `reserve` | `reservar` | 22,702 | review: merge |
| `jul` | `julio` | 19,402 | review: merge |
| `descargue` | `descargar` | 19,003 | review: merge |
| `poker` | `póker` | 11,990 | review: merge |
| `atrever` | `atreverse` | 6,599 | review: merge |
| `familiarízate` | `familiarizarse` | 10,311 | review: merge |
| `visto` | `ver` | 2,221 | review: merge |
| `administrativa` | `administrativo` | 100 | review: merge |
| `reyes` | `rey` | 1,719 | review: merge |
| `regístrese` | `registrarse` | 8,080 | review: merge |
| `guárdela` | `guardar` | 7,698 | review: merge |
| `campos` | `campo` | 6,138 | review: merge |
| `flores` | `flor` | 2,950 | review: merge |
| `almohadillar` | `almohadilla` | 6,308 | review: merge |
| `ponte` | `ponerse` | 5,674 | review: merge |
| `iglesias` | `iglesia` | 3,269 | review: merge |
| `hechos` | `hecho` | 675 | review: merge |
| `consultá` | `consultar` | 5,858 | review: merge |
| `suscríbase` | `suscribirse` | 580 | review: merge |
| `damas` | `dama` | 2,635 | review: merge |
| `explore` | `explorar` | 5,305 | review: merge |
| `re` | `res` | 2,050 | review: merge |
| `derechar` | `derecho` | 289 | review: merge |
| `roturar` | `rotura` | 5,107 | review: merge |
| `reales` | `real` | 1,427 | review: merge |
| `fallir` | `fallar` | 268 | review: merge |
| `oct` | `octubre` | 4,637 | review: merge |
| `jun` | `junio` | 4,675 | review: merge |
| `ejecutiva` | `ejecutivo` | 162 | review: merge |
| `turbinar` | `turbina` | 176 | review: merge |
| `ref` | `referencia` | 4,567 | review: merge |
| `senior` | `sénior` | 4,304 | review: merge |
| `máx` | `máximo` | 4,189 | review: merge |
| `forjado` | `forjar` | 3,822 | review: merge |
| `llamadas` | `llamada` | 944 | review: merge |
| `nov` | `noviembre` | 3,946 | review: merge |
| `bridar` | `brida` | 4,218 | review: merge |
| `esterar` | `estera` | 3,887 | review: merge |
| `cargue` | `cargar` | 3,570 | review: merge |
| `magnificar` | `magnífico` | 2,275 | review: merge |
| `azufrar` | `azufrado` | 77 | review: merge |
| `guión` | `guion` | 2,800 | review: merge |
| `seguida` | `enseguida` | 3,376 | review: merge |
| `sobretodo` | `sobre todo` | 31 | review: merge |
| `charter` | `chárter` | 3,364 | review: merge |
| `dic` | `diciembre` | 3,338 | review: merge |
| `plugins` | `plugin` | 3,427 | review: merge |
| `cápita` | `per cápita` | 3,141 | review: merge |
| `vitro` | `in vitro` | 3,131 | review: merge |
| `manuscribir` | `manuscrito` | 2,648 | review: merge |
| `frita` | `frito` | 28 | review: merge |
| `cabalá` | `cábala` | 2,945 | review: merge |
| `fuiste` | `ser` | 59 | review: merge |
| `introcuzca` | `introducir` | 3,125 | review: merge |
| `arroyar` | `arroyo` | 27 | review: merge |
| `ozonar` | `ozono` | 26 | review: merge |
| `diafragmar` | `diafragma` | 3,065 | review: merge |
| `trailer` | `tráiler` | 2,707 | review: merge |
| `olear` | `oleada` | 106 | review: merge |
| `llagar` | `llaga` | 3,211 | review: merge |
| `cariar` | `caries` | 3,002 | review: merge |
| `status` | `estatus` | 2,720 | review: merge |
| `pigmentar` | `pigmento` | 3,094 | review: merge |
| `posts` | `post` | 180 | review: merge |
| `yodar` | `yodo` | 2,843 | review: merge |
| `duplex` | `dúplex` | 2,872 | review: merge |
| `relájese` | `relajarse` | 2,746 | review: merge |
| `gifs` | `gif` | 4,416 | review: merge |
| `asesora` | `asesor` | 249 | review: merge |
| `providenciar` | `providencia` | 138 | review: merge |
| `solarium` | `solárium` | 2,927 | review: merge |
| `cargada` | `cargado` | 2,783 | review: merge |
| `ajuster` | `ajustar` | 3,414 | review: merge |
| `limpia` | `limpio` | 1,352 | review: merge |
| `redirigido` | `redirigir` | 2,301 | review: merge |
| `ene` | `enero` | 2,413 | review: merge |
| `dile` | `decir` | 2,256 | review: merge |
| `ping` | `ping-pong` | 2,658 | review: merge |
| `alójate` | `alojarse` | 94 | review: merge |
| `macizar` | `macizo` | 2,870 | review: merge |
| `mazar` | `maza` | 630 | review: merge |
| `cocar` | `coque` | 467 | review: merge |
| `felpar` | `felpa` | 2,294 | review: merge |
| `ven` | `venir` | 515 | review: merge |
| `cárita` | `cáritas` | 550 | review: merge |
| `startups` | `startup` | 2,654 | review: merge |
| `manir` | `maní` | 1,789 | review: merge |
| `broker` | `bróker` | 2,185 | review: merge |
| `relájate` | `relajarse` | 501 | review: merge |
| `clorurar` | `cloruro` | 2,285 | review: merge |
| `computarizada` | `computarizado` | 2,107 | review: merge |
| `tragaperra` | `tragaperras` | 1,068 | review: merge |
| `moldurar` | `moldura` | 2,262 | review: merge |
| `hip` | `hip hop` | 1,251 | review: merge |
| `cuantiar` | `cuantía` | 1,977 | review: merge |
| `penitenciar` | `penitenciaría` | 294 | review: merge |
| `mirá` | `mirar` | 1,700 | review: merge |
| `cluster` | `clúster` | 1,903 | review: merge |
| `expensar` | `expensas` | 75 | review: merge |
| `substanciar` | `sustancia` | 1,774 | review: merge |
| `escobillar` | `escobilla` | 1,840 | review: merge |
| `singlar` | `single` | 1,953 | review: merge |
| `poster` | `póster` | 841 | review: merge |
| `cielos` | `cielo` | 511 | review: merge |
| `sumérgete` | `sumergirse` | 1,800 | review: merge |
| `carburar` | `carburo` | 1,985 | review: merge |
| `hamburgués` | `hamburguesa` | 239 | review: merge |
| `escorts` | `escort` | 1,864 | review: merge |
| `dele` | `dar` | 1,848 | review: merge |
| `curriculum` | `currículum` | 1,586 | review: merge |
| `carbonatar` | `carbonatado` | 643 | review: merge |
| `cortocircuitar` | `cortocircuito` | 1,641 | review: merge |
| `rallye` | `rally` | 1,435 | review: merge |
| `sulfatar` | `sulfato` | 1,676 | review: merge |
| `avellanar` | `avellana` | 1,466 | review: merge |
| `ecommerce` | `e-commerce` | 1,557 | review: merge |
| `desplácese` | `desplazarse` | 1,479 | review: merge |
| `pilate` | `pilates` | 860 | review: merge |
| `fosar` | `foso` | 1,293 | review: merge |
| `cadmiar` | `cadmio` | 1,503 | review: merge |
| `facto` | `de facto` | 1,668 | review: merge |
| `totál` | `total` | 1,440 | review: merge |
| `bitcoins` | `bitcoin` | 1,322 | review: merge |
| `toldar` | `toldo` | 1,636 | review: merge |
| `buscá` | `buscar` | 1,564 | review: merge |
| `especímenes` | `espécimen` | 1,109 | review: merge |
| `daro` | `dar` | 270 | review: merge |
| `lujuriar` | `lujuria` | 1,467 | review: merge |
| `subscríbete` | `suscribirse` | 1,489 | review: merge |
| `arpar` | `arpa` | 1,303 | review: merge |
| `explorá` | `explorar` | 1,407 | review: merge |
| `petar` | `peto` | 560 | review: merge |
| `coupé` | `cupé` | 1,418 | review: merge |
| `únete` | `unirse` | 173 | review: merge |
| `espanol` | `español` | 1,278 | review: merge |
| `spas` | `spa` | 834 | review: merge |
| `fosfatar` | `fosfato` | 1,454 | review: merge |
| `runo` | `runa` | 1,113 | review: merge |
| `políticas` | `política` | 247 | review: merge |
| `elije` | `elegir` | 1,498 | review: merge |
| `buffer` | `búfer` | 1,273 | review: merge |
| `inox` | `inoxidable` | 1,211 | review: merge |
| `pulg` | `pulgada` | 1,319 | review: merge |
| `suramérica` | `sudamérica` | 1,262 | review: merge |
| `empiece` | `empezar` | 1,187 | review: merge |
| `embudar` | `embudo` | 1,341 | review: merge |
| `resor` | `resorte` | 1,281 | review: merge |
| `cocktail` | `cóctel` | 1,281 | review: merge |
| `webcams` | `webcam` | 1,431 | review: merge |
| `cassette` | `casete` | 1,213 | review: merge |
| `conciente` | `consciente` | 1,080 | review: merge |
| `estampillar` | `estampilla` | 371 | review: merge |
| `avispar` | `avispado` | 79 | review: merge |
| `vistar` | `vista` | 1,175 | review: merge |
| `imagínese` | `imaginarse` | 1,175 | review: merge |
| `tranzar` | `trance` | 1,115 | review: merge |
| `reale` | `real` | 302 | review: merge |
| `ojalar` | `ojal` | 1,067 | review: merge |
| `traders` | `trader` | 310 | review: merge |
| `caligrafiar` | `caligrafía` | 1,163 | review: merge |
| `candar` | `candado` | 620 | review: merge |
| `indulgenciar` | `indulgencia` | 1,078 | review: merge |
| `llegarí` | `llegar` | 1,207 | review: merge |
| `trinchero` | `trinchera` | 1,097 | review: merge |
| `uds` | `ustedes` | 1,158 | review: merge |
| `escoriar` | `escoria` | 1,028 | review: merge |
| `usá` | `usar` | 1,038 | review: merge |
| `demando` | `demanda` | 86 | review: merge |
| `ej` | `ejemplo` | 1,089 | review: merge |
| `correar` | `correa` | 291 | review: merge |
| `está` | `estar` | 429 | review: merge |
| `vol` | `volumen` | 1,205 | review: merge |
| `resúmen` | `resumen` | 1,046 | review: merge |
| `pallet` | `palé` | 1,123 | review: merge |
| `paracaída` | `paracaídas` | 949 | review: merge |
| `priori` | `a priori` | 1,052 | review: merge |
| `balar` | `balada` | 880 | review: merge |
| `millennials` | `millennial` | 1,126 | review: merge |
| `bugs` | `bug` | 1,174 | review: merge |
| `recamar` | `recámara` | 1,106 | review: merge |
| `tajar` | `tajada` | 836 | review: merge |
| `atópica` | `atópico` | 48 | review: merge |
| `gofrar` | `gofre` | 947 | review: merge |
| `ampere` | `amperio` | 1,192 | review: merge |
| `maliciar` | `malicia` | 957 | review: merge |
| `motora` | `motor` | 410 | review: merge |
| `fuer` | `ser` | 58 | review: merge |
| `planificá` | `planificar` | 956 | review: merge |
| `deshabilita` | `deshabilitar` | 61 | review: merge |
| `flavonoid` | `flavonoide` | 947 | review: merge |
| `softwar` | `software` | 951 | review: merge |
| `técnicar` | `técnica` | 88 | review: merge |
| `intimar` | `íntimo` | 722 | review: merge |
| `cripto` | `criptomoneda` | 932 | review: merge |
| `fórum` | `foro` | 831 | review: merge |
| `mander` | `mando` | 37 | review: merge |
| `clica` | `clicar` | 894 | review: merge |
| `odenador` | `ordenador` | 861 | review: merge |
| `arenisco` | `arenisca` | 928 | review: merge |
| `cupcakes` | `cupcake` | 949 | review: merge |
| `hacé` | `hacer` | 165 | review: merge |
| `racks` | `rack` | 1,151 | review: merge |
| `cachar` | `caché` | 807 | review: merge |
| `papar` | `papada` | 171 | review: merge |
| `refiérase` | `referirse` | 115 | review: merge |
| `listonar` | `listón` | 80 | review: merge |
| `visitá` | `visitar` | 969 | review: merge |
| `burritos` | `burrito` | 426 | review: merge |
| `folklore` | `folclore` | 888 | review: merge |
| `newsletters` | `newsletter` | 1,596 | review: merge |
| `muerta` | `muerto` | 258 | review: merge |
| `endurar` | `enduro` | 559 | review: merge |
| `laptops` | `laptop` | 877 | review: merge |
| `mismísimo` | `mismo` | 71 | review: merge |
| `muelles` | `muelle` | 618 | review: merge |
| `suelta` | `suelto` | 233 | review: merge |
| `redireccionado` | `redireccionar` | 284 | review: merge |
| `nitratar` | `nitrato` | 999 | review: merge |
| `pellets` | `pellet` | 1,388 | review: merge |
| `plug-ins` | `plug-in` | 1,012 | review: merge |
| `bendecido` | `bendecir` | 1,603 | review: merge |
| `colorar` | `colorado` | 473 | review: merge |
| `desusar` | `desuso` | 963 | review: merge |
| `iner` | `inerte` | 1,020 | review: merge |
| `cizañar` | `cizaña` | 900 | review: merge |
| `emojis` | `emoji` | 202 | review: merge |
| `hocicar` | `hocico` | 798 | review: merge |
| `feeds` | `feed` | 801 | review: merge |
| `codec` | `códec` | 899 | review: merge |
| `lavada` | `lavar` | 740 | review: merge |
| `lazar` | `lazada` | 864 | review: merge |
| `parafinar` | `parafinado` | 78 | review: merge |
| `querellar` | `querellarse` | 91 | review: merge |
| `twittear` | `tuitear` | 817 | review: merge |
| `likes` | `like` | 796 | review: merge |
| `estufar` | `estufa` | 655 | review: merge |
| `expandiéndose` | `expandirse` | 668 | review: merge |
| `inmersiva` | `inmersivo` | 26 | review: merge |
| `maderar` | `madero` | 910 | review: merge |
| `veintiún` | `veintiuno` | 1,321 | review: merge |
| `boyar` | `boya` | 787 | review: merge |
| `seriar` | `seriado` | 343 | review: merge |
| `stress` | `estrés` | 843 | review: merge |
| `clicks` | `clic` | 895 | review: merge |
| `dermi` | `dermis` | 801 | review: merge |
| `nótese` | `notar` | 829 | review: merge |
| `cintar` | `cinto` | 704 | review: merge |
| `ve` | `ver` | 1,131 | review: merge |
| `gadgets` | `gadget` | 726 | review: merge |
| `asegurese` | `asegurarse` | 26 | review: merge |
| `catastrar` | `catastro` | 760 | review: merge |
| `comisaria` | `comisaría` | 107 | review: merge |
| `riquísimo` | `rico` | 140 | review: merge |
| `cobaltar` | `cobalto` | 942 | review: merge |
| `apartmento` | `apartamento` | 632 | review: merge |
| `cambiá` | `cambiar` | 4,024 | review: merge |
| `hisopar` | `hisopo` | 850 | review: merge |
| `microfinanza` | `microfinanzas` | 154 | review: merge |
| `rendido` | `rendir` | 161 | review: merge |
| `últma` | `último` | 814 | review: merge |
| `blister` | `blíster` | 755 | review: merge |
| `desinstale` | `desinstalar` | 717 | review: merge |
| `laparoscópica` | `laparoscópico` | 65 | review: merge |
| `llámano` | `llamar` | 596 | review: merge |
| `primerísimo` | `primero` | 529 | review: merge |
| `páde` | `pádel` | 210 | review: merge |
| `brumar` | `bruma` | 696 | review: merge |
| `chalar` | `chalé` | 766 | review: merge |
| `primarias` | `primario` | 829 | review: merge |
| `adolecente` | `adolescente` | 243 | review: merge |
| `basta` | `bastar` | 219 | review: merge |
| `envia` | `enviar` | 717 | review: merge |
| `podeis` | `poder` | 161 | review: merge |
| `sufijar` | `sufijo` | 38 | review: merge |
| `atalayar` | `atalaya` | 505 | review: merge |
| `hab` | `habitación` | 802 | review: merge |
| `majar` | `majada` | 582 | review: merge |
| `bellísimo` | `bello` | 726 | review: merge |
| `granar` | `granado` | 453 | review: merge |
| `sumérjase` | `sumergirse` | 767 | review: merge |
| `cilindrar` | `cilindrada` | 706 | review: merge |
| `defendido` | `defender` | 883 | review: merge |
| `malabar` | `malabares` | 621 | review: merge |
| `oprobiar` | `oprobio` | 756 | review: merge |
| `suscríbete` | `suscribirse` | 189 | review: merge |
| `variz` | `várice` | 694 | review: merge |
| `atla` | `atlas` | 713 | review: merge |
| `dema` | `demás` | 35 | review: merge |
| `preludiar` | `preludio` | 30 | review: merge |
| `remolinar` | `remolino` | 675 | review: merge |
| `sulfurar` | `sulfurado` | 66 | review: merge |
| `alfalfar` | `alfalfa` | 596 | review: merge |
| `deshelar` | `deshielo` | 664 | review: merge |
| `huespede` | `huésped` | 291 | review: merge |
| `reestablecer` | `restablecer` | 639 | review: merge |
| `suba` | `subir` | 270 | review: merge |
| `capotar` | `capota` | 642 | review: merge |
| `cómpralo` | `comprar` | 681 | review: merge |
| `entrepernar` | `entrepierna` | 709 | review: merge |
| `envió` | `enviar` | 344 | review: merge |
| `lofts` | `loft` | 660 | review: merge |
| `muertar` | `muerto` | 58 | review: merge |
| `piercings` | `piercing` | 706 | review: merge |
| `prediseñadas` | `prediseñado` | 498 | review: merge |
| `strass` | `estrás` | 743 | review: merge |
| `cavo` | `cava` | 536 | review: merge |
| `murmullar` | `murmullo` | 594 | review: merge |
| `remansar` | `remanso` | 668 | review: merge |
| `erar` | `ser` | 573 | review: merge |
| `garzo` | `garza` | 621 | review: merge |
| `lacrar` | `lacre` | 595 | review: merge |
| `platinar` | `platina` | 693 | review: merge |
| `posteriori` | `a posteriori` | 600 | review: merge |
| `cizallar` | `cizalla` | 652 | review: merge |
| `guindar` | `guinda` | 609 | review: merge |
| `hojaldrar` | `hojaldre` | 706 | review: merge |
| `lavamano` | `lavamanos` | 657 | review: merge |
| `leída` | `leer` | 691 | review: merge |
| `mezclo` | `mezcla` | 176 | review: merge |
| `apostillar` | `apostilla` | 631 | review: merge |
| `dejá` | `dejar` | 46 | review: merge |
| `rededor` | `alrededor` | 652 | review: merge |
| `webmasters` | `webmaster` | 172 | review: merge |
| `bichar` | `bicho` | 28 | review: merge |
| `construída` | `construir` | 666 | review: merge |
| `modus` | `modus operandi` | 759 | review: merge |
| `palés` | `palé` | 645 | review: merge |
| `sneakers` | `sneaker` | 220 | review: merge |
| `stickers` | `sticker` | 564 | review: merge |
| `adéntrate` | `adentrarse` | 640 | review: merge |
| `gruesa` | `grueso` | 1,217 | review: merge |
| `royo` | `roya` | 600 | review: merge |
| `folklórico` | `folclórico` | 400 | review: merge |
| `alójese` | `alojarse` | 549 | review: merge |
| `catamar` | `catamarán` | 153 | review: merge |
| `cetogénica` | `cetogénico` | 69 | review: merge |
| `desapegar` | `desapego` | 559 | review: merge |
| `outfits` | `outfit` | 99 | review: merge |
| `sabés` | `saber` | 182 | review: merge |
| `tertulio` | `tertulia` | 49 | review: merge |
| `carenar` | `carenado` | 693 | review: merge |
| `estas` | `este` | 630 | review: merge |
| `jacuzzis` | `jacuzzi` | 610 | review: merge |
| `antiinflamatorios` | `antiinflamatorio` | 671 | review: merge |
| `cubiertar` | `cubierta` | 214 | review: merge |
| `plomer` | `plomería` | 143 | review: merge |
| `tarar` | `tara` | 628 | review: merge |
| `cerciórese` | `cerciorarse` | 611 | review: merge |
| `fui` | `ir` | 30 | review: merge |
| `pósters` | `póster` | 97 | review: merge |
| `repe` | `repeler` | 652 | review: merge |
| `bellísima` | `bello` | 890 | review: merge |
| `firewalls` | `firewall` | 723 | review: merge |
| `logs` | `log` | 149 | review: merge |
| `prepagada` | `prepagado` | 138 | review: merge |
| `cosquillar` | `cosquillas` | 441 | review: merge |
| `dismiuye` | `disminuir` | 459 | review: merge |
| `electrica` | `eléctrico` | 95 | review: merge |
| `encintar` | `encinta` | 626 | review: merge |
| `fúngicas` | `fúngico` | 70 | review: merge |
| `guárdelo` | `guardar` | 555 | review: merge |
| `solidar` | `sólido` | 59 | review: merge |
| `sáb` | `sábado` | 596 | review: merge |
| `bariátrica` | `bariátrico` | 32 | review: merge |
| `bor` | `borla` | 522 | review: merge |
| `leé` | `leer` | 590 | review: merge |
| `volt` | `voltio` | 560 | review: merge |
| `carillo` | `carilla` | 575 | review: merge |
| `códecs` | `códec` | 537 | review: merge |
| `dese` | `dar` | 478 | review: merge |
| `disfrutá` | `disfrutar` | 582 | review: merge |
| `luchadora` | `luchador` | 451 | review: merge |
| `plotter` | `plóter` | 558 | review: merge |
| `valiéndose` | `valerse` | 520 | review: merge |
| `mantenlo` | `mantener` | 437 | review: merge |
| `statu` | `statu quo` | 49 | review: merge |
| `torrents` | `torrent` | 610 | review: merge |
| `trolls` | `trol` | 474 | review: merge |
| `arcoiris` | `arcoíris` | 59 | review: merge |
| `contrapuntar` | `contrapunto` | 633 | review: merge |
| `electricas` | `eléctrico` | 155 | review: merge |
| `reservá` | `reservar` | 594 | review: merge |
| `toquar` | `tocar` | 163 | review: merge |
| `avezar` | `avezado` | 448 | review: merge |
| `carpir` | `carpo` | 189 | review: merge |
| `conecciones` | `conexión` | 640 | review: merge |
| `cotar` | `coto` | 607 | review: merge |
| `engranar` | `engrane` | 669 | review: merge |
| `mampar` | `mampara` | 462 | review: merge |
| `nuesto` | `nuestro` | 504 | review: merge |
| `purpurino` | `purpurina` | 509 | review: merge |
| `croissant` | `cruasán` | 554 | review: merge |
| `metaboliza` | `metabolizar` | 25 | review: merge |
| `workshops` | `workshop` | 596 | review: merge |
| `compasar` | `compás` | 580 | review: merge |
| `eslingar` | `eslinga` | 360 | review: merge |
| `invasiva` | `invasivo` | 528 | review: merge |
| `discrección` | `discreción` | 411 | review: merge |
| `físicar` | `física` | 35 | review: merge |
| `hacedlo` | `hacer` | 455 | review: merge |
| `hipar` | `hipo` | 380 | review: merge |
| `márketing` | `marketing` | 594 | review: merge |
| `antibacteriana` | `antibacteriano` | 478 | review: merge |
| `antiinflamatoria` | `antiinflamatorio` | 206 | review: merge |
| `cristaler` | `cristalería` | 63 | review: merge |
| `cucar` | `cuco` | 453 | review: merge |
| `desmesurar` | `desmesurado` | 280 | review: merge |
| `feminizada` | `feminizar` | 320 | review: merge |
| `hippy` | `hippie` | 612 | review: merge |
| `oid` | `oír` | 480 | review: merge |
| `caminito` | `camino` | 457 | review: merge |
| `família` | `familia` | 373 | review: merge |
| `minibus` | `minibús` | 631 | review: merge |
| `pizzer` | `pizzería` | 321 | review: merge |
| `encontrá` | `encontrar` | 424 | review: merge |
| `ghetto` | `gueto` | 532 | review: merge |
| `hazle` | `hacer` | 328 | review: merge |
| `importantísima` | `importante` | 440 | review: merge |
| `monitoree` | `monitorear` | 460 | review: merge |
| `muera` | `morir` | 69 | review: merge |
| `punir` | `puna` | 303 | review: merge |
| `vente` | `venirse` | 401 | review: merge |
| `aproximamente` | `aproximadamente` | 468 | review: merge |
| `litografiar` | `litografía` | 625 | review: merge |
| `secuestrado` | `secuestrar` | 262 | review: merge |
| `abordo` | `a bordo` | 528 | review: merge |
| `acaudalar` | `acaudalado` | 524 | review: merge |
| `descripto` | `describir` | 489 | review: merge |
| `illustración` | `ilustración` | 511 | review: merge |
| `obten` | `obtener` | 452 | review: merge |
| `porfavor` | `por favor` | 373 | review: merge |
| `baldar` | `balda` | 558 | review: merge |
| `contraído` | `contraer` | 454 | review: merge |
| `contínua` | `continuo` | 467 | review: merge |
| `ingresá` | `ingresar` | 449 | review: merge |
| `macar` | `maca` | 473 | review: merge |
| `acérquese` | `acercarse` | 34 | review: merge |
| `gavillar` | `gavilla` | 417 | review: merge |
| `hipertrofiar` | `hipertrofia` | 574 | review: merge |
| `acidar` | `ácido` | 586 | review: merge |
| `carbonar` | `carbonara` | 146 | review: merge |
| `compártalo` | `compartir` | 260 | review: merge |
| `dejadme` | `dejar` | 52 | review: merge |
| `harmonía` | `armonía` | 28 | review: merge |
| `dadme` | `dar` | 297 | review: merge |
| `danados` | `dañar` | 485 | review: merge |
| `desconéctate` | `desconectarse` | 511 | review: merge |
| `nausear` | `náusea` | 183 | review: merge |
| `percutánea` | `percutáneo` | 65 | review: merge |
| `sálvame` | `salvar` | 394 | review: merge |
| `tardo` | `tardar` | 324 | review: merge |
| `autocaravanas` | `autocaravana` | 178 | review: merge |
| `créanme` | `creer` | 407 | review: merge |
| `estilismos` | `estilismo` | 226 | review: merge |
| `hosteler` | `hostelería` | 443 | review: merge |
| `hubs` | `hub` | 205 | review: merge |
| `izq` | `izquierda` | 495 | review: merge |
| `manténgalo` | `mantener` | 190 | review: merge |
| `masajea` | `masajear` | 239 | review: merge |
| `restructuración` | `reestructuración` | 36 | review: merge |
| `retenida` | `retener` | 370 | review: merge |
| `seleccioná` | `seleccionar` | 412 | review: merge |
| `déle` | `dar` | 429 | review: merge |
| `diviértase` | `divertirse` | 415 | review: merge |
| `entérese` | `enterarse` | 362 | review: merge |
| `informaciónes` | `información` | 502 | review: merge |
| `tvs` | `tv` | 389 | review: merge |
| `panorámicar` | `panorámica` | 437 | review: merge |
| `routers` | `router` | 178 | review: merge |
| `acogido` | `acoger` | 806 | review: merge |
| `innings` | `inning` | 219 | review: merge |
| `izquierdar` | `izquierda` | 58 | review: merge |
| `vd` | `usted` | 725 | review: merge |
| `almenar` | `almena` | 389 | review: merge |
| `amplísima` | `amplio` | 458 | review: merge |
| `esplender` | `espléndido` | 337 | review: merge |
| `lagrimar` | `lágrima` | 85 | review: merge |
| `perfumer` | `perfumería` | 268 | review: merge |
| `rocio` | `rocío` | 328 | review: merge |
| `ultralenta` | `ultralento` | 29 | review: merge |
| `absortar` | `absorto` | 318 | review: merge |
| `bienvenidar` | `bienvenida` | 166 | review: merge |
| `catálago` | `catálogo` | 387 | review: merge |
| `muffins` | `muffin` | 457 | review: merge |
| `novelar` | `novel` | 383 | review: merge |
| `posters` | `póster` | 158 | review: merge |
| `seleccciones` | `selección` | 317 | review: merge |
| `titulo` | `título` | 208 | review: merge |
| `altísimos` | `alto` | 61 | review: merge |
| `bungalós` | `bungaló` | 387 | review: merge |
| `concéntrese` | `concentrarse` | 397 | review: merge |
| `dpto` | `departamento` | 522 | review: merge |
| `empodera` | `empoderar` | 64 | review: merge |
| `whiskey` | `whisky` | 408 | review: merge |
| `gatita` | `gato` | 293 | review: merge |
| `hachar` | `hacha` | 72 | review: merge |
| `hipoalergénica` | `hipoalergénico` | 53 | review: merge |
| `imagínense` | `imaginarse` | 390 | review: merge |
| `arencar` | `arenque` | 358 | review: merge |
| `desarollo` | `desarrollo` | 400 | review: merge |
| `estilosa` | `estiloso` | 46 | review: merge |
| `ictu` | `ictus` | 581 | review: merge |
| `kármicas` | `kármico` | 213 | review: merge |
| `musicar` | `música` | 171 | review: merge |
| `perfiladora` | `perfilador` | 112 | review: merge |
| `regulatoria` | `regulatorio` | 273 | review: merge |
| `usario` | `usuario` | 450 | review: merge |
| `apártate` | `apartarse` | 376 | review: merge |
| `armadar` | `armada` | 26 | review: merge |
| `bollar` | `bollo` | 336 | review: merge |
| `cnel` | `coronel` | 321 | review: merge |
| `dura` | `duro` | 446 | review: merge |
| `díselo` | `decir` | 194 | review: merge |
| `ferrar` | `fierro` | 182 | review: merge |
| `pequeñita` | `pequeño` | 470 | review: merge |
| `pormás` | `por más` | 327 | review: merge |
| `péguelo` | `pegar` | 348 | review: merge |
| `reinicie` | `reiniciar` | 127 | review: merge |
| `agradécele` | `agradecer` | 44 | review: merge |
| `alhajar` | `alhaja` | 319 | review: merge |
| `computarizadas` | `computarizado` | 350 | review: merge |
| `mismísima` | `mismo` | 324 | review: merge |
| `pelis` | `peli` | 308 | review: merge |
| `projecto` | `proyecto` | 359 | review: merge |
| `surfea` | `surfear` | 283 | review: merge |
| `adecue` | `adecuar` | 290 | review: merge |
| `commentario` | `comentario` | 384 | review: merge |
| `formadora` | `formador` | 393 | review: merge |
| `playlists` | `playlist` | 27 | review: merge |
| `translado` | `traslado` | 292 | review: merge |
| `amalfitana` | `amalfitano` | 289 | review: merge |
| `através` | `a través` | 433 | review: merge |
| `feminizadas` | `feminizado` | 519 | review: merge |
| `glamurosa` | `glamuroso` | 124 | review: merge |
| `hno` | `hermano` | 289 | review: merge |
| `levántese` | `levantarse` | 44 | review: merge |
| `softball` | `sóftbol` | 259 | review: merge |
| `solito` | `solo` | 218 | review: merge |
| `sálvate` | `salvarse` | 314 | review: merge |
| `acuéstate` | `acostarse` | 342 | review: merge |
| `bailaora` | `bailaor` | 93 | review: merge |
| `cocino` | `cocina` | 91 | review: merge |
| `dales` | `dar` | 156 | review: merge |
| `deslízate` | `deslizarse` | 235 | review: merge |
| `endechar` | `endecha` | 315 | review: merge |
| `hiperenlaces` | `hiperenlace` | 350 | review: merge |
| `poquísimo` | `poco` | 174 | review: merge |
| `postrer` | `postrero` | 264 | review: merge |
| `smatphone` | `smartphone` | 442 | review: merge |
| `tenida` | `tener` | 310 | review: merge |
| `texturizada` | `texturizado` | 39 | review: merge |
| `todxs` | `todo` | 268 | review: merge |
| `arrástrelo` | `arrastrar` | 322 | review: merge |
| `añádelo` | `añadir` | 239 | review: merge |
| `bromar` | `bromo` | 339 | review: merge |
| `dadle` | `dar` | 267 | review: merge |
| `disenado` | `diseñar` | 366 | review: merge |
| `etho` | `ethos` | 203 | review: merge |
| `finar` | `finado` | 667 | review: merge |
| `funcionabilidad` | `funcionalidad` | 345 | review: merge |
| `fín` | `fin` | 330 | review: merge |
| `pequena` | `pequeño` | 414 | review: merge |
| `purísima` | `puro` | 281 | review: merge |
| `abiertas` | `abierto` | 170 | review: merge |
| `comisariada` | `comisariar` | 63 | review: merge |
| `conocés` | `conocer` | 78 | review: merge |
| `despúes` | `después` | 124 | review: merge |
| `enséñame` | `enseñar` | 231 | review: merge |
| `espíritas` | `espírita` | 385 | review: merge |
| `experiéncia` | `experiencia` | 283 | review: merge |
| `incluídas` | `incluir` | 368 | review: merge |
| `pallets` | `palé` | 328 | review: merge |
| `pruébalo` | `probar` | 868 | review: merge |
| `actualizá` | `actualizar` | 216 | review: merge |
| `bagels` | `bagel` | 251 | review: merge |
| `cúal` | `cuál` | 240 | review: merge |
| `haciéndolo` | `hacer` | 95 | review: merge |
| `prensadora` | `prensador` | 339 | review: merge |
| `sunnah` | `sunna` | 378 | review: merge |
| `bautizándolo` | `bautizar` | 293 | review: merge |
| `botulínica` | `botulínico` | 30 | review: merge |
| `cardigan` | `cárdigan` | 315 | review: merge |
| `deléitate` | `deleitarse` | 296 | review: merge |
| `extesión` | `extensión` | 365 | review: merge |
| `ponis` | `poni` | 97 | review: merge |
| `reinicia` | `reiniciar` | 282 | review: merge |
| `sarmentar` | `sarmiento` | 213 | review: merge |
| `vidéo` | `vídeo` | 327 | review: merge |
| `accesso` | `acceso` | 256 | review: merge |
| `amenudo` | `a menudo` | 281 | review: merge |
| `andá` | `andar` | 81 | review: merge |
| `avda` | `avenida` | 279 | review: merge |
| `brackets` | `bracket` | 74 | review: merge |
| `equipamento` | `equipamiento` | 394 | review: merge |
| `glamouroso` | `glamuroso` | 233 | review: merge |
| `guapísima` | `guapo` | 289 | review: merge |
| `modulo` | `módulo` | 205 | review: merge |
| `promos` | `promo` | 246 | review: merge |
| `regálate` | `regalar` | 253 | review: merge |
| `vencida` | `vencer` | 334 | review: merge |
| `decidme` | `decir` | 196 | review: merge |
| `districto` | `distrito` | 190 | review: merge |
| `iro` | `irse` | 232 | review: merge |
| `jihad` | `yihad` | 277 | review: merge |
| `lechar` | `lechada` | 169 | review: merge |
| `volúmen` | `volumen` | 260 | review: merge |
| `ópticar` | `óptica` | 158 | review: merge |
| `añadiéndole` | `añadir` | 295 | review: merge |
| `basándome` | `basarse` | 101 | review: merge |
| `bulldozer` | `buldócer` | 311 | review: merge |
| `guardarlo` | `guardar` | 54 | review: merge |
| `indisciplinar` | `indisciplinado` | 275 | review: merge |
| `insolentar` | `insolente` | 212 | review: merge |
| `milimétrica` | `milimétrico` | 93 | review: merge |
| `panty` | `panti` | 425 | review: merge |
| `pasados` | `pasado` | 34 | review: merge |
| `plante` | `plantar` | 212 | review: merge |
| `reproductora` | `reproductor` | 296 | review: merge |
| `retweet` | `retuit` | 255 | review: merge |
| `abróchate` | `abrocharse` | 210 | review: merge |
| `ammonita` | `amonita` | 238 | review: merge |
| `centellar` | `centella` | 297 | review: merge |
| `chaise` | `chaise longue` | 316 | review: merge |
| `grandísima` | `grande` | 349 | review: merge |
| `introdúzca` | `introducir` | 286 | review: merge |
| `mancornar` | `mancuerna` | 259 | review: merge |
| `videollamadas` | `videollamada` | 89 | review: merge |
| `acordao` | `acordarse` | 325 | review: merge |
| `afrutados` | `afrutado` | 286 | review: merge |
| `enséñale` | `enseñar` | 190 | review: merge |
| `intersex` | `intersexual` | 226 | review: merge |
| `introducí` | `introducir` | 231 | review: merge |
| `absténgase` | `abstenerse` | 262 | review: merge |
| `agárrate` | `agarrarse` | 149 | review: merge |
| `amplísimo` | `amplio` | 250 | review: merge |
| `avísenme` | `avisar` | 227 | review: merge |
| `añádele` | `añadir` | 233 | review: merge |
| `bájate` | `bajarse` | 206 | review: merge |
| `conocé` | `conocer` | 285 | review: merge |
| `creedme` | `creer` | 193 | review: merge |
| `esfuérzate` | `esforzarse` | 296 | review: merge |
| `gais` | `gay` | 316 | review: merge |
| `paprika` | `páprika` | 260 | review: merge |
| `prepárense` | `prepararse` | 133 | review: merge |
| `rappel` | `rápel` | 299 | review: merge |
| `termográfica` | `termográfico` | 35 | review: merge |
| `tiar` | `tiara` | 198 | review: merge |
| `caballer` | `caballería` | 128 | review: merge |
| `dad` | `dar` | 362 | review: merge |
| `despacito` | `despacio` | 197 | review: merge |
| `fíjense` | `fijarse` | 282 | review: merge |
| `infrastructura` | `infraestructura` | 175 | review: merge |
| `precancerosas` | `precanceroso` | 48 | review: merge |
| `quintaesenciar` | `quintaesencia` | 249 | review: merge |
| `sinó` | `sino` | 183 | review: merge |
| `vávula` | `válvula` | 304 | review: merge |
| `amadísimos` | `amado` | 226 | review: merge |
| `decidle` | `decir` | 238 | review: merge |
| `facilísimo` | `fácil` | 237 | review: merge |
| `fúngica` | `fúngico` | 58 | review: merge |
| `hiperbárica` | `hiperbárico` | 46 | review: merge |
| `hozar` | `hoz` | 114 | review: merge |
| `mesía` | `mesías` | 28 | review: merge |
| `octavar` | `octava` | 119 | review: merge |
| `plomar` | `plomada` | 229 | review: merge |
| `pregrabada` | `pregrabado` | 233 | review: merge |
| `sueñar` | `sueño` | 144 | review: merge |
| `cliquea` | `cliquear` | 115 | review: merge |
| `debés` | `deber` | 91 | review: merge |
| `eligir` | `elegir` | 212 | review: merge |
| `espontanear` | `espontáneo` | 272 | review: merge |
| `familiarícese` | `familiarizarse` | 259 | review: merge |
| `húerfano` | `huérfano` | 296 | review: merge |
| `nosotrxs` | `nosotros` | 273 | review: merge |
| `permitidme` | `permitir` | 193 | review: merge |
| `remítase` | `remitirse` | 200 | review: merge |
| `swaps` | `swap` | 264 | review: merge |
| `windsurfing` | `windsurf` | 179 | review: merge |
| `úsala` | `usar` | 223 | review: merge |
| `aprovéchese` | `aprovecharse` | 276 | review: merge |
| `artesonar` | `artesonado` | 245 | review: merge |
| `aymar` | `aimara` | 43 | review: merge |
| `cerciórate` | `cerciorarse` | 212 | review: merge |
| `contralora` | `contralor` | 172 | review: merge |
| `daos` | `darse` | 151 | review: merge |
| `descaregar` | `descargar` | 230 | review: merge |
| `ferrys` | `ferri` | 246 | review: merge |
| `fresquita` | `fresco` | 168 | review: merge |
| `masajee` | `masajear` | 273 | review: merge |
| `millenials` | `milenial` | 186 | review: merge |
| `netbooks` | `netbook` | 66 | review: merge |
| `prononciación` | `pronunciación` | 203 | review: merge |
| `recuéstate` | `recostarse` | 133 | review: merge |
| `valido` | `valer` | 36 | review: merge |
| `ahorrá` | `ahorrar` | 323 | review: merge |
| `asegúrense` | `asegurarse` | 261 | review: merge |
| `clausular` | `cláusula` | 183 | review: merge |
| `computarizados` | `computarizado` | 233 | review: merge |
| `correción` | `corrección` | 278 | review: merge |
| `decile` | `decir` | 50 | review: merge |
| `dente` | `al dente` | 296 | review: merge |
| `escollar` | `escollo` | 196 | review: merge |
| `mantenla` | `mantener` | 181 | review: merge |
| `prémium` | `premium` | 279 | review: merge |
| `quijar` | `quijada` | 109 | review: merge |
| `remítale` | `remitir` | 272 | review: merge |
| `savoir` | `savoir faire` | 152 | review: merge |
| `sujección` | `sujeción` | 164 | review: merge |
| `suráfrica` | `sudáfrica` | 237 | review: merge |
| `sáltese` | `saltarse` | 220 | review: merge |
| `són` | `ser` | 205 | review: merge |
| `alegraos` | `alegrarse` | 108 | review: merge |
| `boller` | `bollería` | 374 | review: merge |
| `bruzar` | `bruces` | 179 | review: merge |
| `conectándote` | `conectarse` | 24 | review: merge |
| `crio` | `criar` | 192 | review: merge |
| `cómprate` | `comprarse` | 158 | review: merge |
| `decimotercer` | `decimotercero` | 196 | review: merge |
| `depués` | `después` | 174 | review: merge |
| `destruído` | `destruir` | 222 | review: merge |
| `determinadar` | `determinado` | 95 | review: merge |
| `dáselo` | `dar` | 162 | review: merge |
| `energizado` | `energizar` | 104 | review: merge |
| `extraña` | `extraño` | 91 | review: merge |
| `llamadme` | `llamar` | 161 | review: merge |
| `miente` | `mentir` | 141 | review: merge |
| `poned` | `poner` | 183 | review: merge |
| `traillar` | `traílla` | 203 | review: merge |
| `transformándola` | `transformar` | 104 | review: merge |
| `amazigh` | `amazig` | 60 | review: merge |
| `balinesas` | `balinés` | 194 | review: merge |
| `contracto` | `contrato` | 243 | review: merge |
| `céntrese` | `centrarse` | 190 | review: merge |
| `diclofenac` | `diclofenaco` | 248 | review: merge |
| `dto` | `descuento` | 205 | review: merge |
| `envíar` | `enviar` | 208 | review: merge |
| `mobilidad` | `movilidad` | 201 | review: merge |
| `museística` | `museístico` | 154 | review: merge |
| `operarador` | `operador` | 185 | review: merge |
| `proveído` | `proveer` | 231 | review: merge |
| `sheik` | `jeque` | 226 | review: merge |
| `siguente` | `siguiente` | 223 | review: merge |
| `snowboarding` | `snowboard` | 170 | review: merge |
| `súmate` | `sumarse` | 177 | review: merge |
| `telclado` | `teclado` | 139 | review: merge |
| `carísimos` | `caro` | 94 | review: merge |
| `ceno` | `cenar` | 31 | review: merge |
| `chillout` | `chill-out` | 205 | review: merge |
| `cyberpunk` | `ciberpunk` | 188 | review: merge |
| `cúbrase` | `cubrirse` | 152 | review: merge |
| `encuntre` | `encontrar` | 206 | review: merge |
| `enjuáguese` | `enjuagarse` | 174 | review: merge |
| `enséñele` | `enseñar` | 235 | review: merge |
| `escuchadme` | `escuchar` | 55 | review: merge |
| `habito` | `hábito` | 35 | review: merge |
| `inclínate` | `inclinarse` | 186 | review: merge |
| `indicá` | `indicar` | 140 | review: merge |
| `musculoesqueléticas` | `musculoesquelético` | 134 | review: merge |
| `notifíquenme` | `notificar` | 250 | review: merge |
| `paulownia` | `paulonia` | 212 | review: merge |
| `pequeñísima` | `pequeño` | 191 | review: merge |
| `podium` | `podio` | 223 | review: merge |
| `rapidísimo` | `rápido` | 169 | review: merge |
| `regocijaos` | `regocijarse` | 86 | review: merge |
| `tíralo` | `tirar` | 109 | review: merge |
| `bioregión` | `biorregión` | 218 | review: merge |
| `compañerxs` | `compañero` | 184 | review: merge |
| `diaconar` | `diaconado` | 231 | review: merge |
| `fontaner` | `fontanería` | 115 | review: merge |
| `fíjese` | `fijarse` | 196 | review: merge |
| `grabados` | `grabado` | 64 | review: merge |
| `habitaciónes` | `habitación` | 218 | review: merge |
| `hydráulica` | `hidráulico` | 183 | review: merge |
| `ibíd` | `ibídem` | 245 | review: merge |
| `instálelo` | `instalar` | 208 | review: merge |
| `levántense` | `levantarse` | 112 | review: merge |
| `mutatis` | `mutatis mutandis` | 203 | review: merge |
| `objectivo` | `objetivo` | 276 | review: merge |
| `prediseñados` | `prediseñado` | 105 | review: merge |
| `remixes` | `remix` | 94 | review: merge |
| `retroiluminada` | `retroiluminado` | 291 | review: merge |
| `superalimentar` | `superalimento` | 143 | review: merge |
| `tediar` | `tedio` | 145 | review: merge |
| `acordaos` | `acordarse` | 75 | review: merge |
| `acuícolas` | `acuícola` | 28 | review: merge |
| `ayduar` | `ayudar` | 158 | review: merge |
| `bacar` | `bacará` | 183 | review: merge |
| `celiaca` | `celíaco` | 164 | review: merge |
| `compruébelo` | `comprobar` | 189 | review: merge |
| `conserjer` | `conserjería` | 36 | review: merge |
| `contínuamente` | `continuamente` | 147 | review: merge |
| `downlights` | `downlight` | 192 | review: merge |
| `durísimo` | `duro` | 117 | review: merge |
| `enjuágate` | `enjuagarse` | 207 | review: merge |
| `esper` | `esperar` | 122 | review: merge |
| `exelente` | `excelente` | 204 | review: merge |
| `kilometrar` | `kilómetro` | 81 | review: merge |
| `metalmecánica` | `metalmecánico` | 124 | review: merge |
| `nitrurar` | `nitruro` | 202 | review: merge |
| `objecto` | `objeto` | 154 | review: merge |
| `redar` | `red` | 215 | review: merge |
| `restraso` | `retraso` | 242 | review: merge |
| `semiestructuradas` | `semiestructurado` | 165 | review: merge |
| `suéltalo` | `soltar` | 141 | review: merge |
| `travez` | `través` | 170 | review: merge |
| `trizar` | `triza` | 39 | review: merge |
| `walkie` | `walkie-talkie` | 221 | review: merge |
| `yodurar` | `yoduro` | 156 | review: merge |
| `úsalo` | `usar` | 168 | review: merge |
| `alelar` | `alelo` | 250 | review: merge |
| `antiquísima` | `antiguo` | 196 | review: merge |
| `bellísimos` | `bello` | 48 | review: merge |
| `bioclimática` | `bioclimático` | 47 | review: merge |
| `compuestar` | `compuesto` | 184 | review: merge |
| `construído` | `construido` | 156 | review: merge |
| `cuídese` | `cuidarse` | 56 | review: merge |
| `descripta` | `describir` | 259 | review: merge |
| `destruída` | `destruir` | 119 | review: merge |
| `déjala` | `dejar` | 124 | review: merge |
| `dése` | `darse` | 154 | review: merge |
| `energizada` | `energizar` | 52 | review: merge |
| `estambrar` | `estambre` | 180 | review: merge |
| `interesantísimo` | `interesante` | 159 | review: merge |
| `marketplaces` | `marketplace` | 306 | review: merge |
| `misionario` | `misionero` | 150 | review: merge |
| `morenita` | `moreno` | 157 | review: merge |
| `nuevos` | `nuevo` | 396 | review: merge |
| `obsérvese` | `observar` | 223 | review: merge |
| `pónte` | `ponerse` | 194 | review: merge |
| `sumergiéndose` | `sumergirse` | 142 | review: merge |
| `alfarer` | `alfarería` | 249 | review: merge |
| `alguién` | `alguien` | 157 | review: merge |
| `almazar` | `almazara` | 70 | review: merge |
| `arabica` | `arábico` | 207 | review: merge |
| `añádela` | `añadir` | 73 | review: merge |
| `bautícese` | `bautizar` | 180 | review: merge |
| `biofarmacéutica` | `biofarmacéutico` | 122 | review: merge |
| `centrándose` | `centrarse` | 1,951 | review: merge |
| `comodísima` | `cómodo` | 118 | review: merge |
| `comprá` | `comprar` | 85 | review: merge |
| `constituyéndose` | `constituirse` | 197 | review: merge |
| `divertidísimo` | `divertido` | 65 | review: merge |
| `esforzaos` | `esforzarse` | 198 | review: merge |
| `inspírese` | `inspirarse` | 145 | review: merge |
| `keratina` | `queratina` | 227 | review: merge |
| `madurita` | `maduro` | 180 | review: merge |
| `noviolenta` | `noviolento` | 26 | review: merge |
| `permitirle` | `permitir` | 94 | review: merge |
| `pretzels` | `pretzel` | 158 | review: merge |
| `proprietario` | `propietario` | 212 | review: merge |
| `showrooms` | `showroom` | 238 | review: merge |
| `sálvano` | `salvar` | 36 | review: merge |
| `tambíen` | `también` | 230 | review: merge |
| `trabajadorxs` | `trabajador` | 187 | review: merge |
| `traedme` | `traer` | 115 | review: merge |
| `triage` | `triaje` | 110 | review: merge |
| `vestío` | `vestirse` | 73 | review: merge |
| `accessorio` | `accesorio` | 210 | review: merge |
| `acérquense` | `acercarse` | 136 | review: merge |
| `adio` | `adiós` | 58 | review: merge |
| `aerotransportada` | `aerotransportado` | 36 | review: merge |
| `antinflamatorio` | `antiinflamatorio` | 178 | review: merge |
| `aplícalo` | `aplicar` | 149 | review: merge |
| `años` | `año` | 50 | review: merge |
| `balinesa` | `balinés` | 211 | review: merge |
| `bitcóin` | `bitcoin` | 206 | review: merge |
| `cello` | `chelo` | 237 | review: merge |
| `cómprame` | `comprar` | 48 | review: merge |
| `dinamica` | `dinámica` | 61 | review: merge |
| `felíz` | `feliz` | 161 | review: merge |
| `finísima` | `fino` | 117 | review: merge |
| `hablás` | `hablar` | 32 | review: merge |
| `imaginer` | `imaginería` | 63 | review: merge |
| `infanter` | `infantería` | 191 | review: merge |
| `insurreccionar` | `insurrección` | 178 | review: merge |
| `maritimas` | `marítimo` | 203 | review: merge |
| `mielógena` | `mielógeno` | 131 | review: merge |
| `naútico` | `náutico` | 141 | review: merge |
| `nuesta` | `nuestro` | 170 | review: merge |
| `oídme` | `oír` | 195 | review: merge |
| `panoramicas` | `panorámico` | 155 | review: merge |
| `particionado` | `particionar` | 130 | review: merge |
| `pontar` | `ponerse` | 640 | review: merge |
| `recatar` | `recatado` | 185 | review: merge |
| `repito` | `repetir` | 41 | review: merge |
| `shoppings` | `shopping` | 93 | review: merge |
| `sobrasar` | `sobrasada` | 132 | review: merge |
| `tomá` | `tomar` | 75 | review: merge |
| `ámense` | `amar` | 101 | review: merge |
| `éso` | `eso` | 281 | review: merge |
| `adecuen` | `adecuar` | 179 | review: merge |
| `adéntrese` | `adentrarse` | 159 | review: merge |
| `asique` | `así que` | 171 | review: merge |
| `bájese` | `bajarse` | 198 | review: merge |
| `carteler` | `cartelería` | 251 | review: merge |
| `cepíllate` | `cepillarse` | 45 | review: merge |
| `cerchar` | `cercha` | 151 | review: merge |
| `comarcar` | `comarca` | 30 | review: merge |
| `contribuído` | `contribuir` | 122 | review: merge |
| `conéctor` | `conector` | 140 | review: merge |
| `desarollar` | `desarrollar` | 171 | review: merge |
| `escúchenme` | `escuchar` | 61 | review: merge |
| `facetados` | `facetado` | 166 | review: merge |
| `famosísima` | `famoso` | 109 | review: merge |
| `finísimo` | `fino` | 187 | review: merge |
| `fuése` | `irse` | 171 | review: merge |
| `geeks` | `geek` | 174 | review: merge |
| `informaión` | `información` | 174 | review: merge |
| `límpiela` | `limpiar` | 121 | review: merge |
| `milliones` | `millón` | 133 | review: merge |
| `minis` | `mini` | 226 | review: merge |
| `monoinsaturadas` | `monoinsaturado` | 156 | review: merge |
| `neuropsicológica` | `neuropsicológico` | 48 | review: merge |
| `nostro` | `nosotros` | 192 | review: merge |
| `públicado` | `publicar` | 141 | review: merge |
| `recodar` | `recodo` | 192 | review: merge |
| `representaciónes` | `representación` | 43 | review: merge |
| `shéij` | `jeque` | 162 | review: merge |
| `spaghetti` | `espagueti` | 213 | review: merge |
| `sírvanse` | `servirse` | 168 | review: merge |
| `tecnicas` | `técnico` | 71 | review: merge |
| `testeado` | `testear` | 74 | review: merge |
| `triar` | `tríada` | 222 | review: merge |
| `tántrica` | `tántrico` | 75 | review: merge |
| `tírate` | `tirarse` | 136 | review: merge |
| `ultrabaja` | `ultrabajo` | 162 | review: merge |
| `abierta` | `abierto` | 150 | review: merge |
| `albar` | `albarán` | 152 | review: merge |
| `amiotrófica` | `amiotrófico` | 35 | review: merge |
| `auror` | `aurora` | 853 | review: merge |
| `bioenergética` | `bioenergético` | 74 | review: merge |
| `comuniquese` | `comunicarse` | 210 | review: merge |
| `coupage` | `cupaje` | 171 | review: merge |
| `depto` | `departamento` | 197 | review: merge |
| `dres` | `doctor` | 82 | review: merge |
| `enséñaselo` | `enseñar` | 130 | review: merge |
| `erotica` | `erótico` | 120 | review: merge |
| `famila` | `familia` | 95 | review: merge |
| `frote` | `frotar` | 115 | review: merge |
| `lasaliana` | `lasaliano` | 78 | review: merge |
| `límpielo` | `limpiar` | 183 | review: merge |
| `medecina` | `medicina` | 148 | review: merge |
| `multiplíquense` | `multiplicarse` | 198 | review: merge |
| `novísimo` | `nuevo` | 164 | review: merge |
| `pedigree` | `pedigrí` | 192 | review: merge |
| `poniéndote` | `ponerse` | 39 | review: merge |
| `posbilidad` | `posibilidad` | 180 | review: merge |
| `preinstalada` | `preinstalar` | 24 | review: merge |
| `prepaga` | `prepago` | 121 | review: merge |
| `probá` | `probar` | 95 | review: merge |
| `riffs` | `riff` | 234 | review: merge |
| `ráton` | `ratón` | 123 | review: merge |
| `sotaventar` | `sotavento` | 287 | review: merge |
| `trasparentar` | `transparente` | 169 | review: merge |
| `weblog` | `blog` | 319 | review: merge |
| `welter` | `wélter` | 152 | review: merge |
| `acomódate` | `acomodarse` | 189 | review: merge |
| `adolorida` | `adolorido` | 38 | review: merge |
| `brio` | `brío` | 160 | review: merge |
| `clickea` | `cliquear` | 150 | review: merge |
| `cojiendo` | `coger` | 124 | review: merge |
| `comúnes` | `común` | 122 | review: merge |
| `contáctese` | `contactar` | 1,292 | review: merge |
| `cria` | `cría` | 57 | review: merge |
| `encontar` | `encontrar` | 155 | review: merge |
| `enjuáguelo` | `enjuagar` | 120 | review: merge |
| `esfuércense` | `esforzarse` | 104 | review: merge |
| `exilar` | `exiliado` | 131 | review: merge |
| `facetada` | `facetado` | 113 | review: merge |
| `finanza` | `finanzas` | 154 | review: merge |
| `firmwar` | `firmware` | 259 | review: merge |
| `fotogáfico` | `fotográfico` | 150 | review: merge |
| `frikis` | `friki` | 45 | review: merge |
| `hipoalergénicas` | `hipoalergénico` | 34 | review: merge |
| `huevar` | `hueva` | 185 | review: merge |
| `huído` | `huir` | 154 | review: merge |
| `identificarlas` | `identificar` | 43 | review: merge |
| `intranets` | `intranet` | 28 | review: merge |
| `jameos` | `jameo` | 207 | review: merge |
| `malísimo` | `malo` | 40 | review: merge |
| `metalica` | `metálico` | 77 | review: merge |
| `ministrando` | `ministrar` | 36 | review: merge |
| `nuestrxs` | `nuestro` | 100 | review: merge |
| `permeado` | `permear` | 74 | review: merge |
| `preparaos` | `prepararse` | 29 | review: merge |
| `purpurar` | `purpurado` | 224 | review: merge |
| `pza` | `pieza` | 130 | review: merge |
| `subsanarlo` | `subsanar` | 131 | review: merge |
| `technología` | `tecnología` | 146 | review: merge |
| `uff` | `uf` | 132 | review: merge |
| `utilizá` | `utilizar` | 168 | review: merge |
| `vacar` | `vacada` | 142 | review: merge |
| `voodoo` | `vudú` | 185 | review: merge |
| `abilidad` | `habilidad` | 148 | review: merge |
| `adhiriéndose` | `adherirse` | 152 | review: merge |
| `agorar` | `agüero` | 91 | review: merge |
| `antialérgicas` | `antialérgico` | 44 | review: merge |
| `antiquísimo` | `antiguo` | 113 | review: merge |
| `antocianinas` | `antocianina` | 64 | review: merge |
| `aplíquelo` | `aplicar` | 209 | review: merge |
| `besame` | `besar` | 26 | review: merge |
| `buenísimos` | `bueno` | 159 | review: merge |
| `codeine` | `codeína` | 153 | review: merge |
| `dalo` | `dar` | 144 | review: merge |
| `descriptas` | `describir` | 82 | review: merge |
| `empoderando` | `empoderar` | 97 | review: merge |
| `enamórate` | `enamorarse` | 194 | review: merge |
| `específicado` | `especificado` | 126 | review: merge |
| `fanzines` | `fanzine` | 162 | review: merge |
| `habérsele` | `haber` | 40 | review: merge |
| `haciéndola` | `hacer` | 182 | review: merge |
| `hermosísima` | `hermoso` | 146 | review: merge |
| `indizado` | `indizar` | 131 | review: merge |
| `larguísima` | `largo` | 196 | review: merge |
| `linck` | `link` | 100 | review: merge |
| `losar` | `losa` | 85 | review: merge |
| `marrónes` | `marrón` | 148 | review: merge |
| `metida` | `meter` | 130 | review: merge |
| `mixturar` | `mixtura` | 184 | review: merge |
| `sikh` | `sij` | 149 | review: merge |
| `socio-ambiental` | `socioambiental` | 78 | review: merge |
| `standar` | `estándar` | 112 | review: merge |
| `transponder` | `transpondedor` | 124 | review: merge |
| `triathlon` | `triatlón` | 102 | review: merge |
| `apoyarno` | `apoyarse` | 24 | review: merge |
| `auto-evaluación` | `autoevaluación` | 120 | review: merge |
| `auto-servicio` | `autoservicio` | 123 | review: merge |
| `autobúse` | `autobús` | 104 | review: merge |
| `bisuteria` | `bisutería` | 69 | review: merge |
| `chi-cuadrado` | `chi cuadrado` | 108 | review: merge |
| `contraofensivo` | `contraofensiva` | 166 | review: merge |
| `culinaria` | `culinario` | 60 | review: merge |
| `disconfor` | `disconforme` | 91 | review: merge |
| `dándono` | `dar` | 49 | review: merge |
| `ex-alumno` | `exalumno` | 49 | review: merge |
| `fintechs` | `fintech` | 114 | review: merge |
| `jaro` | `jara` | 117 | review: merge |
| `monástica` | `monástico` | 70 | review: merge |
| `muggl` | `muggle` | 186 | review: merge |
| `multi-capa` | `multicapa` | 67 | review: merge |
| `multi-color` | `multicolor` | 127 | review: merge |
| `nupcia` | `nupcias` | 98 | review: merge |
| `optimal` | `óptimo` | 168 | review: merge |
| `penthous` | `penthouse` | 118 | review: merge |
| `post-conflicto` | `posconflicto` | 82 | review: merge |
| `pre-pago` | `prepago` | 103 | review: merge |
| `pregúntal` | `preguntar` | 292 | review: merge |
| `psico-social` | `psicosocial` | 43 | review: merge |
| `puños` | `puño` | 52 | review: merge |
| `re-edición` | `reedición` | 110 | review: merge |
| `rias` | `ría` | 147 | review: merge |
| `socio-económicas` | `socioeconómico` | 170 | review: merge |
| `stakeholders` | `stakeholder` | 73 | review: merge |
| `ultra-delgado` | `ultradelgado` | 96 | review: merge |
| `vaping` | `vapeo` | 150 | review: merge |
| `acompáñeno` | `acompañar` | 258 | review: merge |
| `anti-huella` | `antihuellas` | 95 | review: merge |
| `arq` | `arquitecto` | 151 | review: merge |
| `auto-control` | `autocontrol` | 44 | review: merge |
| `auto-estima` | `autoestima` | 65 | review: merge |
| `autoalineabl` | `autoalineable` | 116 | review: merge |
| `bebed` | `beber` | 41 | review: merge |
| `berber` | `bereber` | 84 | review: merge |
| `carraco` | `carraca` | 108 | review: merge |
| `co-pago` | `copago` | 88 | review: merge |
| `fisica` | `física` | 113 | review: merge |
| `garantizarl` | `garantizar` | 91 | review: merge |
| `hashe` | `hash` | 128 | review: merge |
| `jesu` | `jesús` | 74 | review: merge |
| `lanzacohete` | `lanzacohetes` | 120 | review: merge |
| `licenciantes` | `licenciante` | 91 | review: merge |
| `parótido` | `parótida` | 123 | review: merge |
| `pic-nic` | `picnic` | 90 | review: merge |
| `ponero` | `poner` | 45 | review: merge |
| `socio-política` | `sociopolítico` | 92 | review: merge |
| `testers` | `tester` | 52 | review: merge |
| `tupper` | `táper` | 137 | review: merge |
| `acerquémono` | `acercarse` | 42 | review: merge |
| `anti-corrupción` | `anticorrupción` | 113 | review: merge |
| `anti-robo` | `antirrobo` | 101 | review: merge |
| `antilla` | `antillas` | 188 | review: merge |
| `arrepiéntanse` | `arrepentirse` | 118 | review: merge |
| `auto-expresión` | `autoexpresión` | 72 | review: merge |
| `cajun` | `cajún` | 87 | review: merge |
| `dadito` | `dado` | 96 | review: merge |
| `encontr` | `encontrar` | 133 | review: merge |
| `esforzándo` | `esforzarse` | 797 | review: merge |
| `esperad` | `esperar` | 120 | review: merge |
| `galeon` | `galeón` | 93 | review: merge |
| `guiándo` | `guiar` | 73 | review: merge |
| `implantabl` | `implantable` | 148 | review: merge |
| `lanzamisil` | `lanzamisiles` | 78 | review: merge |
| `lapsu` | `lapsus` | 72 | review: merge |
| `londr` | `londres` | 99 | review: merge |
| `macrame` | `macramé` | 113 | review: merge |
| `mandarl` | `mandar` | 28 | review: merge |
| `manteneo` | `mantenerse` | 87 | review: merge |
| `nosostro` | `nosotros` | 153 | review: merge |
| `notifíqueno` | `notificar` | 65 | review: merge |
| `okay` | `okey` | 184 | review: merge |
| `pickups` | `pickup` | 145 | review: merge |
| `post-traumático` | `postraumático` | 103 | review: merge |
| `provea` | `proveer` | 49 | review: merge |
| `puedr` | `poder` | 109 | review: merge |
| `rompeola` | `rompeolas` | 56 | review: merge |
| `semi-nuevo` | `seminuevo` | 58 | review: merge |
| `stupa` | `estupa` | 106 | review: merge |
| `suministrarl` | `suministrar` | 95 | review: merge |
| `tipa` | `tipo` | 115 | review: merge |
| `vibrio` | `vibrión` | 129 | review: merge |
| `yiddish` | `yidis` | 82 | review: merge |
| `aiea` | `oiea` | 144 | review: merge |
| `anti-arruga` | `antiarrugas` | 72 | review: merge |
| `aros` | `aro` | 258 | review: merge |
| `arrepentirno` | `arrepentirse` | 58 | review: merge |
| `auto-determinación` | `autodeterminación` | 113 | review: merge |
| `añadiéndol` | `añadir` | 79 | review: merge |
| `cardiac` | `cardíaco` | 591 | review: merge |
| `confetti` | `confeti` | 111 | review: merge |
| `confíen` | `confiar` | 75 | review: merge |
| `crean` | `crear` | 182 | review: merge |
| `dejándono` | `dejar` | 42 | review: merge |
| `despertarno` | `despertarse` | 39 | review: merge |
| `hotelera` | `hotelero` | 674 | review: merge |
| `espana` | `españa` | 629 | review: merge |
| `logistica` | `logística` | 240 | review: merge |
| `biociencias` | `biociencia` | 247 | review: merge |
| `inglésd` | `inglés` | 172 | review: merge |
| `facilitarl` | `facilitar` | 195 | review: merge |
| `estados-nación` | `estado-nación` | 141 | review: merge |
| `maritima` | `marítimo` | 89 | review: merge |
| `chlamydia` | `clamidia` | 121 | review: merge |
| `aplicada` | `aplicado` | 97 | review: merge |
| `echinacea` | `equinácea` | 126 | review: merge |
| `sufi` | `sufí` | 126 | review: merge |
| `multidepor` | `multideporte` | 62 | review: merge |
| `pre-tratamiento` | `pretratamiento` | 128 | review: merge |
| `cerciorarno` | `cerciorarse` | 26 | review: merge |
| `hiphop` | `hip hop` | 110 | review: merge |
| `punjabi` | `panyabí` | 107 | review: merge |
| `piretroid` | `piretroide` | 92 | review: merge |
| `diám` | `diámetro` | 109 | review: merge |
| `ingl` | `inglés` | 84 | review: merge |
| `fluoxetine` | `fluoxetina` | 111 | review: merge |
| `explicándol` | `explicar` | 24 | review: merge |
| `padrespadr` | `padre` | 91 | review: merge |
| `by-pass` | `bypass` | 81 | review: merge |
| `nanoparticl` | `nanopartícula` | 87 | review: merge |
| `mantras` | `mantra` | 120 | review: merge |
| `mecca` | `meca` | 92 | review: merge |
| `meterno` | `meterse` | 77 | review: merge |
| `mycoplasma` | `micoplasma` | 89 | review: merge |
| `go-go` | `gogó` | 80 | review: merge |
| `igloo` | `iglú` | 80 | review: merge |
| `metrobus` | `metrobús` | 70 | review: merge |
| `gingko` | `ginkgo` | 79 | review: merge |
| `convencerl` | `convencer` | 55 | review: merge |
| `reusabl` | `reusable` | 78 | review: merge |
| `kleenex` | `clínex` | 72 | review: merge |
| `wenge` | `wengué` | 81 | review: merge |
| `vóley-playa` | `vóley playa` | 49 | review: merge |
| `litchi` | `lichi` | 77 | review: merge |
| `nacidos` | `nacido` | 113 | review: merge |
| `pre-autorización` | `preautorización` | 82 | review: merge |
| `adhoc` | `ad hoc` | 71 | review: merge |
| `marathi` | `maratí` | 74 | review: merge |
| `anti-gravedad` | `antigravedad` | 82 | review: merge |
| `renuncian` | `renunciar` | 67 | review: merge |
| `dedicándono` | `dedicarse` | 29 | review: merge |
| `co-producción` | `coproducción` | 79 | review: merge |
| `cazacarro` | `cazacarros` | 72 | review: merge |
| `penis` | `pene` | 69 | review: merge |
| `concederl` | `conceder` | 42 | review: merge |
| `pagada` | `pagar` | 53 | review: merge |
| `curiosidades` | `curiosidad` | 107 | review: merge |
| `aparthotels` | `apartahotel` | 70 | review: merge |
| `infanto-juvenil` | `infantojuvenil` | 67 | review: merge |
| `oxicor` | `oxicorte` | 41 | review: merge |
| `córneo` | `córnea` | 2,005 | review: merge |
| `bocinar` | `bocina` | 73 | review: merge |
| `jovenes` | `joven` | 44 | review: merge |
| `mullir` | `mullido` | 863 | review: merge |
| `transplante` | `trasplante` | 785 | review: merge |
| `pasamano` | `pasamanos` | 642 | review: merge |
| `start-up` | `startup` | 542 | review: merge |
| `calentito` | `caliente` | 372 | review: merge |
| `amarar` | `amar` | 282 | review: merge |
| `cerdito` | `cerdo` | 413 | review: merge |
| `patito` | `pato` | 416 | review: merge |
| `sobreescribir` | `sobrescribir` | 336 | review: merge |
| `brear` | `brea` | 364 | review: merge |
| `disparatar` | `disparatado` | 114 | review: merge |
| `vetear` | `veteado` | 342 | review: merge |
| `valorarse` | `valorar` | 113 | review: merge |
| `espejar` | `espejado` | 301 | review: merge |
| `fregón` | `fregona` | 259 | review: merge |
| `cuadrito` | `cuadro` | 227 | review: merge |
| `congojar` | `congoja` | 234 | review: merge |
| `quilatar` | `quilate` | 265 | review: merge |
| `despechar` | `despecho` | 257 | review: merge |
| `catolica` | `católico` | 236 | review: merge |
| `trozar` | `troza` | 223 | review: merge |
| `playita` | `playa` | 205 | review: merge |
| `demacrar` | `demacrado` | 199 | review: merge |
| `fotograbar` | `fotograbado` | 197 | review: merge |
| `propuestar` | `propuesta` | 43 | review: merge |
| `coñito` | `coño` | 36 | review: merge |
| `dildos` | `dildo` | 102 | review: merge |
| `agusto` | `a gusto` | 150 | review: merge |
| `ripiar` | `ripio` | 152 | review: merge |
| `desalmar` | `desalmado` | 145 | review: merge |
| `pasad` | `pasar` | 156 | review: merge |
| `telefonica` | `telefónico` | 63 | review: merge |
| `agroecológica` | `agroecológico` | 34 | review: merge |
| `alijar` | `alijo` | 121 | review: merge |
| `actualícelo` | `actualizar` | 146 | review: merge |
| `daimyo` | `daimio` | 144 | review: merge |
| `transcendencia` | `trascendencia` | 134 | review: merge |
| `esclerótico` | `esclerótica` | 155 | review: merge |
| `peplum` | `péplum` | 123 | review: merge |
| `papeleria` | `papelería` | 35 | review: merge |
| `enaguar` | `enagua` | 125 | review: merge |
| `ticks` | `tic` | 123 | review: merge |
| `jurisdiciones` | `jurisdicción` | 132 | review: merge |
| `regulamiento` | `reglamento` | 111 | review: merge |
| `sopar` | `sope` | 93 | review: merge |
| `septum` | `septo` | 124 | review: merge |
| `arrobar` | `arroba` | 124 | review: merge |
| `maravíllese` | `maravillarse` | 123 | review: merge |
| `minivans` | `minivan` | 138 | review: merge |
| `completísima` | `completo` | 104 | review: merge |
| `inconciente` | `inconsciente` | 131 | review: merge |
| `cantonero` | `cantonera` | 128 | review: merge |
| `coporativo` | `corporativo` | 121 | review: merge |
| `ejecútelo` | `ejecutar` | 127 | review: merge |
| `blasonar` | `blasón` | 118 | review: merge |
| `presidium` | `presídium` | 120 | review: merge |
| `omelettes` | `omelette` | 108 | review: merge |
| `lacito` | `lazo` | 99 | review: merge |
| `úselo` | `usar` | 89 | review: merge |
| `huesecillo` | `hueso` | 118 | review: merge |
| `refrésquese` | `refrescarse` | 113 | review: merge |
| `sijs` | `sij` | 113 | review: merge |
| `compártala` | `compartir` | 77 | review: merge |
| `culturistas` | `culturista` | 1,230 | review: merge |
| `acomódese` | `acomodarse` | 116 | review: merge |
| `raviolis` | `ravioli` | 118 | review: merge |
| `jabonar` | `jabón` | 183 | review: merge |
| `precisa` | `preciso` | 849 | review: merge |
| `intalaciones` | `instalación` | 125 | review: merge |
| `fentanyl` | `fentanilo` | 115 | review: merge |
| `visítame` | `visitar` | 78 | review: merge |
| `buenísimas` | `bueno` | 54 | review: merge |
| `desconéctelo` | `desconectar` | 112 | review: merge |
| `suporta` | `soportar` | 112 | review: merge |
| `atravez` | `a través` | 108 | review: merge |
| `pidámosle` | `pedir` | 123 | review: merge |
| `transdermal` | `transdérmico` | 95 | review: merge |
| `rutilar` | `rutilo` | 114 | review: merge |
| `llamarle` | `llamar` | 38 | review: merge |
| `subcategoria` | `subcategoría` | 60 | review: merge |
| `triatletas` | `triatleta` | 88 | review: merge |
| `florecita` | `flor` | 105 | review: merge |
| `diria` | `decir` | 90 | review: merge |
| `floreria` | `florería` | 173 | review: merge |
| `estratégia` | `estrategia` | 98 | review: merge |
| `transsexual` | `transexual` | 98 | review: merge |
| `corderito` | `cordero` | 106 | review: merge |
| `dividiéndolo` | `dividir` | 66 | review: merge |
| `pobrecito` | `pobre` | 107 | review: merge |
| `viejecito` | `viejo` | 93 | review: merge |
| `contenio` | `contenido` | 99 | review: merge |
| `espejito` | `espejo` | 129 | review: merge |
| `retorciéndose` | `retorcerse` | 123 | review: merge |
| `amadísimo` | `amado` | 44 | review: merge |
| `clústers` | `clúster` | 39 | review: merge |
| `veracruzana` | `veracruzano` | 40 | review: merge |
| `ofrec` | `ofrecer` | 100 | review: merge |
| `ramito` | `ramo` | 78 | review: merge |
| `haciéndonoslo` | `hacer` | 97 | review: merge |
| `tempertura` | `temperatura` | 84 | review: merge |
| `ventanita` | `ventana` | 93 | review: merge |
| `coffeeshops` | `coffeeshop` | 66 | review: merge |
| `transcutánea` | `transcutáneo` | 61 | review: merge |
| `excluído` | `excluido` | 52 | review: merge |
| `monitoreen` | `monitorear` | 70 | review: merge |
| `ocaciones` | `ocasión` | 87 | review: merge |
| `suscripto` | `suscribir` | 92 | review: merge |
| `autocontener` | `autocontenido` | 82 | review: merge |
| `portamaleta` | `portamaletas` | 92 | review: merge |
| `dashboards` | `dashboard` | 173 | review: merge |
| `destajar` | `destajo` | 89 | review: merge |
| `queridísimos` | `querido` | 108 | review: merge |
| `utizada` | `utilizar` | 91 | review: merge |
| `populación` | `población` | 78 | review: merge |
| `omnichannel` | `omnicanal` | 79 | review: merge |
| `durísima` | `duro` | 26 | review: merge |
| `otrxs` | `otro` | 73 | review: merge |
| `balotar` | `balota` | 85 | review: merge |
| `fundiéndose` | `fundirse` | 79 | review: merge |
| `queridísima` | `querido` | 86 | review: merge |
| `tesorer` | `tesorería` | 128 | review: merge |
| `collección` | `colección` | 87 | review: merge |
| `digita` | `digitar` | 57 | review: merge |
| `comuniciación` | `comunicación` | 87 | review: merge |
| `sáquelo` | `sacar` | 72 | review: merge |
| `capuccino` | `capuchino` | 84 | review: merge |
| `párking` | `parking` | 86 | review: merge |
| `tornasolar` | `tornasolado` | 65 | review: merge |
| `nanométrica` | `nanométrico` | 83 | review: merge |
| `amoratar` | `amoratado` | 86 | review: merge |
| `electronicos` | `electrónico` | 76 | review: merge |
| `selecionado` | `seleccionado` | 79 | review: merge |
| `enjuágala` | `enjuagar` | 80 | review: merge |
| `doradito` | `dorado` | 96 | review: merge |
| `interes` | `interés` | 103 | review: merge |
| `toppings` | `topping` | 87 | review: merge |
| `glorifícame` | `glorificar` | 78 | review: merge |
| `qeu` | `que` | 81 | review: merge |
| `consérvelo` | `conservar` | 82 | review: merge |
| `edificándoos` | `edificar` | 84 | review: merge |
| `vivifícame` | `vivificar` | 74 | review: merge |
| `criminalístico` | `criminalística` | 74 | review: merge |
| `differente` | `diferente` | 67 | review: merge |
| `muestreadas` | `muestrear` | 40 | review: merge |
| `datasets` | `dataset` | 59 | review: merge |
| `esfuércese` | `esforzarse` | 64 | review: merge |
| `ismos` | `ismo` | 58 | review: merge |
| `actívela` | `activar` | 82 | review: merge |
| `artesanias` | `artesanía` | 37 | review: merge |
| `capsaicin` | `capsaicina` | 45 | review: merge |
| `shinto` | `sintoísmo` | 71 | review: merge |
| `agende` | `agendar` | 76 | review: merge |
| `completá` | `completar` | 76 | review: merge |
| `loque` | `lo que` | 82 | review: merge |
| `pixelados` | `pixelado` | 69 | review: merge |
| `numerosísimo` | `numeroso` | 66 | review: merge |
| `zooms` | `zoom` | 75 | review: merge |
| `apropriada` | `apropiado` | 58 | review: merge |
| `ole` | `olé` | 810 | review: merge |
| `articulos` | `artículo` | 447 | review: merge |
| `lgbtt` | `lgbt` | 165 | review: merge |
| `symposium` | `simposio` | 131 | review: merge |
| `artemisia` | `artemisa` | 127 | review: merge |
| `formica` | `fórmica` | 100 | review: merge |
| `post-operatorio` | `postoperatorio` | 54 | review: merge |
| `anti-oxidante` | `antioxidante` | 68 | review: merge |
| `joule` | `julio` | 126 | review: merge |
| `namaste` | `namasté` | 108 | review: merge |
| `lir` | `lira` | 481 | review: merge |
| `ojosojo` | `ojo` | 111 | review: merge |
| `produsctos` | `producto` | 108 | review: merge |
| `ntra` | `nuestro` | 107 | review: merge |
| `post-entrenamiento` | `postentrenamiento` | 86 | review: merge |
| `sinópsis` | `sinopsis` | 108 | review: merge |
| `fotografica` | `fotográfico` | 97 | review: merge |
| `ayúdal` | `ayudar` | 138 | review: merge |
| `post-tratamiento` | `postratamiento` | 95 | review: merge |
| `entérate` | `enterarse` | 932 | review: merge |
| `entregarl` | `entregar` | 25 | review: merge |
| `multi-plataforma` | `multiplataforma` | 100 | review: merge |
| `sub-páginas` | `subpágina` | 101 | review: merge |
| `cubrebota` | `cubrebotas` | 94 | review: merge |
| `siervosiervo` | `siervo` | 96 | review: merge |
| `post-grado` | `posgrado` | 85 | review: merge |
| `dispararl` | `disparar` | 39 | review: merge |
| `rooibo` | `rooibos` | 62 | review: merge |
| `biblica` | `bíblico` | 91 | review: merge |
| `cordobé` | `cordobés` | 128 | review: merge |
| `instagramers` | `instagramer` | 53 | review: merge |
| `post-sinodal` | `postsinodal` | 60 | review: merge |
| `cortaseto` | `cortasetos` | 78 | review: merge |
| `insomnia` | `insomnio` | 81 | review: merge |
| `siervossiervo` | `siervo` | 94 | review: merge |
| `tíos` | `tío` | 60 | review: merge |
| `bricolage` | `bricolaje` | 90 | review: merge |
| `auto-regulación` | `autorregulación` | 57 | review: merge |
| `dongl` | `dongle` | 31 | review: merge |
| `eucaliptu` | `eucalipto` | 60 | review: merge |
| `taqueria` | `taquería` | 82 | review: merge |
| `acercarno` | `acercarse` | 28 | review: merge |
| `qibla` | `quibla` | 80 | review: merge |
| `neanderthal` | `neandertal` | 71 | review: merge |
| `concibió` | `concebir` | 24 | review: merge |
| `animándol` | `animar` | 65 | review: merge |
| `tomarl` | `tomar` | 83 | review: merge |
| `rosacruces` | `rosacruz` | 59 | review: merge |
| `tierna` | `tierno` | 65 | review: merge |
| `co-propietario` | `copropietario` | 75 | review: merge |
| `concentrándono` | `concentrarse` | 66 | review: merge |
| `anti-guerra` | `antiguerra` | 53 | review: merge |
| `centrémono` | `centrarse` | 38 | review: merge |
| `semi-profesional` | `semiprofesional` | 65 | review: merge |
| `neoprene` | `neopreno` | 78 | review: merge |
| `pre-final` | `prefinal` | 67 | review: merge |
| `proporcionada` | `proporcionar` | 108 | review: merge |
| `aportarl` | `aportar` | 35 | review: merge |
| `internaciol` | `internacional` | 60 | review: merge |
| `licence` | `licencia` | 70 | review: merge |
| `bulevard` | `bulevar` | 69 | review: merge |
| `co-escribió` | `coescribir` | 66 | review: merge |
| `nervios` | `nervio` | 78 | review: merge |
| `film` | `filme` | 10,067 | review: merge |
| `medioambiente` | `medio ambiente` | 8,143 | review: merge |
| `comisar` | `comiso` | 96 | review: merge |
| `fajar` | `faja` | 1,538 | review: merge |
| `indexado` | `indexar` | 678 | review: merge |
| `vacación` | `vacaciones` | 602 | review: merge |
| `trasporte` | `transporte` | 433 | review: merge |
| `inscripto` | `inscrito` | 259 | review: merge |
| `sicológico` | `psicológico` | 301 | review: merge |
| `culotte` | `culote` | 376 | review: merge |
| `pajarito` | `pájaro` | 325 | review: merge |
| `tocadisco` | `tocadiscos` | 272 | review: merge |
| `enlucir` | `enlucido` | 247 | review: merge |
| `desvergonzar` | `desvergonzado` | 256 | review: merge |
| `abigarrar` | `abigarrado` | 265 | review: merge |
| `sendo` | `sendos` | 52 | review: merge |
| `emplumar` | `emplumado` | 265 | review: merge |
| `terraplenar` | `terraplén` | 237 | review: merge |
| `alambicar` | `alambique` | 252 | review: merge |
| `taladrador` | `taladradora` | 233 | review: merge |
| `trasferencia` | `transferencia` | 216 | review: merge |
| `afelpar` | `afelpado` | 212 | review: merge |
| `conectador` | `conector` | 211 | review: merge |
| `manzanar` | `manzanares` | 111 | review: merge |
| `transcendental` | `trascendental` | 220 | review: merge |
| `anillar` | `anillado` | 236 | review: merge |
| `barbechar` | `barbecho` | 218 | review: merge |
| `solario` | `solárium` | 219 | review: merge |
| `nectarino` | `nectarina` | 210 | review: merge |
| `farolito` | `farol` | 203 | review: merge |
| `logar` | `lograr` | 198 | review: merge |
| `preste` | `prestar` | 82 | review: merge |
| `formo` | `forma` | 38 | review: merge |
| `convesaciones` | `conversación` | 190 | review: merge |
| `pocito` | `pozo` | 46 | review: merge |
| `interlinear` | `interlineado` | 166 | review: merge |
| `echadle` | `echar` | 177 | review: merge |
| `departmento` | `departamento` | 169 | review: merge |
| `colonoscopía` | `colonoscopia` | 147 | review: merge |
| `angelus` | `ángelus` | 155 | review: merge |
| `notifiqueme` | `notificar` | 147 | review: merge |
| `aplíquese` | `aplicarse` | 142 | review: merge |
| `hydráulico` | `hidráulico` | 140 | review: merge |
| `consellera` | `conseller` | 143 | review: merge |
| `paqueter` | `paquetería` | 246 | review: merge |
| `kebabs` | `kebab` | 122 | review: merge |
| `pequenas` | `pequeño` | 125 | review: merge |
| `cafetalera` | `cafetalero` | 24 | review: merge |
| `ensenanza` | `enseñanza` | 126 | review: merge |
| `desganar` | `desgana` | 122 | review: merge |
| `cacito` | `cazo` | 123 | review: merge |
| `gruas` | `grúa` | 77 | review: merge |
| `proteje` | `proteger` | 126 | review: merge |
| `alégrense` | `alegrarse` | 110 | review: merge |
| `compadrar` | `compadre` | 121 | review: merge |
| `patita` | `pata` | 128 | review: merge |
| `optimas` | `óptimo` | 142 | review: merge |
| `redirigiremos` | `redirigir` | 122 | review: merge |
| `touchdowns` | `touchdown` | 141 | review: merge |
| `significantemente` | `significativamente` | 124 | review: merge |
| `tenar` | `tener` | 45 | review: merge |
| `decider` | `decidir` | 118 | review: merge |
| `solita` | `solo` | 135 | review: merge |
| `hahaha` | `jaja` | 113 | review: merge |
| `vallecito` | `valle` | 93 | review: merge |
| `simposium` | `simposio` | 111 | review: merge |
| `violaciónes` | `violación` | 185 | review: merge |
| `acuérdense` | `acordarse` | 113 | review: merge |
| `invítelo` | `invitar` | 39 | review: merge |
| `separándolo` | `separar` | 96 | review: merge |
| `propriedad` | `propiedad` | 216 | review: merge |
| `rooteado` | `rootear` | 118 | review: merge |
| `mantita` | `manta` | 113 | review: merge |
| `pelet` | `pélet` | 124 | review: merge |
| `sepultáronlo` | `sepultar` | 104 | review: merge |
| `cusqueña` | `cusqueño` | 55 | review: merge |
| `dotándola` | `dotar` | 111 | review: merge |
| `cocteler` | `coctelería` | 270 | review: merge |
| `empápate` | `empaparse` | 93 | review: merge |
| `prepar` | `preparar` | 123 | review: merge |
| `alojándose` | `alojarse` | 269 | review: merge |
| `estandardizar` | `estandarizar` | 94 | review: merge |
| `horcajada` | `horcajadas` | 39 | review: merge |
| `perdonándoos` | `perdonar` | 74 | review: merge |
| `companero` | `compañero` | 107 | review: merge |
| `deseás` | `desear` | 95 | review: merge |
| `íconos` | `ícono` | 75 | review: merge |
| `gistograma` | `histograma` | 98 | review: merge |
| `recuéstese` | `recostarse` | 93 | review: merge |
| `famlia` | `familia` | 87 | review: merge |
| `brahmana` | `brahmán` | 100 | review: merge |
| `actora` | `actor` | 60 | review: merge |
| `dovelar` | `dovela` | 108 | review: merge |
| `transcendente` | `trascendente` | 96 | review: merge |
| `digite` | `digitar` | 36 | review: merge |
| `scones` | `scone` | 89 | review: merge |
| `electromágnetico` | `electromagnético` | 88 | review: merge |
| `mézclelo` | `mezclar` | 89 | review: merge |
| `danar` | `dañar` | 99 | review: merge |
| `quadrados` | `cuadrado` | 97 | review: merge |
| `arrastrándolo` | `arrastrar` | 136 | review: merge |
| `destruídos` | `destruir` | 86 | review: merge |
| `rigoroso` | `riguroso` | 90 | review: merge |
| `descargá` | `descargar` | 92 | review: merge |
| `anio` | `año` | 86 | review: merge |
| `girándola` | `girar` | 80 | review: merge |
| `hermosísimo` | `hermoso` | 106 | review: merge |
| `vouchers` | `voucher` | 24 | review: merge |
| `desinstala` | `desinstalar` | 32 | review: merge |
| `etiqueado` | `etiquetar` | 101 | review: merge |
| `martinis` | `martini` | 34 | review: merge |
| `archeologico` | `arqueológico` | 78 | review: merge |
| `consígalo` | `conseguir` | 51 | review: merge |
| `cyberbullying` | `ciberbullying` | 74 | review: merge |
| `enséñanos` | `enseñar` | 92 | review: merge |
| `mandarno` | `mandar` | 135 | review: merge |
| `serigrafiada` | `serigrafiar` | 55 | review: merge |
| `contruir` | `construir` | 83 | review: merge |
| `cubico` | `cúbico` | 71 | review: merge |
| `desatadlo` | `desatar` | 82 | review: merge |
| `randomizados` | `randomizado` | 90 | review: merge |
| `ferratas` | `ferrata` | 99 | review: merge |
| `matémosle` | `matar` | 77 | review: merge |
| `proyectación` | `proyección` | 87 | review: merge |
| `niñxs` | `niño` | 94 | review: merge |
| `preveer` | `prever` | 98 | review: merge |
| `jjoo` | `juegos olímpicos` | 75 | review: merge |
| `superfície` | `superficie` | 74 | review: merge |
| `ohhh` | `oh` | 78 | review: merge |
| `súmese` | `sumarse` | 69 | review: merge |
| `gloríese` | `gloriarse` | 81 | review: merge |
| `droguer` | `droguería` | 55 | review: merge |
| `tiquet` | `tique` | 78 | review: merge |
| `desarollado` | `desarrollado` | 83 | review: merge |
| `peraltar` | `peralte` | 79 | review: merge |
| `sidrer` | `sidrería` | 123 | review: merge |
| `teatralizadas` | `teatralizado` | 46 | review: merge |
| `prolífero` | `prolífico` | 76 | review: merge |
| `sincopar` | `sincopado` | 74 | review: merge |
| `aerotransportadas` | `aerotransportado` | 69 | review: merge |
| `orfebrer` | `orfebrería` | 109 | review: merge |
| `prescolar` | `preescolar` | 80 | review: merge |
| `sencillísimo` | `sencillo` | 28 | review: merge |
| `artísta` | `artista` | 67 | review: merge |
| `contrareembolso` | `contrarreembolso` | 78 | review: merge |
| `esgrafiar` | `esgrafiado` | 80 | review: merge |
| `instálela` | `instalar` | 86 | review: merge |
| `utlizar` | `utilizar` | 78 | review: merge |
| `diputar` | `diputado` | 110 | review: merge |
| `estámos` | `estar` | 70 | review: merge |
| `rápidaente` | `rápidamente` | 79 | review: merge |
| `ámplia` | `amplio` | 77 | review: merge |
| `creosotar` | `creosota` | 84 | review: merge |
| `nerds` | `nerd` | 158 | review: merge |
| `santer` | `santería` | 30 | review: merge |
| `arpegiar` | `arpegio` | 76 | review: merge |
| `lapices` | `lápiz` | 80 | review: merge |
| `plomeria` | `plomería` | 66 | review: merge |
| `acaramelar` | `acaramelado` | 74 | review: merge |
| `ahusar` | `ahusado` | 73 | review: merge |
| `senor` | `señor` | 1,902 | review: merge |
| `zirconia` | `circonia` | 565 | review: merge |
| `bazaar` | `bazar` | 434 | review: merge |
| `oops` | `ups` | 394 | review: merge |
| `gestiona` | `gestionar` | 451 | review: merge |
| `medica` | `médico` | 259 | review: merge |
| `dandy` | `dandi` | 203 | review: merge |
| `bluray` | `blu-ray` | 212 | review: merge |
| `monoblock` | `monobloque` | 172 | review: merge |
| `hábea` | `hábeas corpus` | 136 | review: merge |
| `pre-existente` | `preexistente` | 262 | review: merge |
| `maasai` | `masái` | 132 | review: merge |
| `pullover` | `pulóver` | 134 | review: merge |
| `post-apocalíptico` | `postapocalíptico` | 95 | review: merge |
| `auto-cuidado` | `autocuidado` | 87 | review: merge |
| `tecnologias` | `tecnología` | 101 | review: merge |
| `ponibl` | `ponible` | 122 | review: merge |
| `queloid` | `queloide` | 134 | review: merge |
| `chilli` | `chile` | 112 | review: merge |
| `descagar` | `descargar` | 118 | review: merge |
| `fedor` | `fedora` | 173 | review: merge |
| `musica` | `música` | 65 | review: merge |
| `callejas` | `calleja` | 79 | review: merge |
| `lumens` | `lumen` | 110 | review: merge |
| `bioflavonoid` | `bioflavonoide` | 158 | review: merge |
| `marcapunto` | `marcapuntos` | 105 | review: merge |
| `afloje` | `aflojar` | 56 | review: merge |
| `asignarl` | `asignar` | 42 | review: merge |
| `biotec` | `biotecnología` | 105 | review: merge |
| `post-parto` | `posparto` | 93 | review: merge |
| `desprendibl` | `desprendible` | 98 | review: merge |
| `e-bikes` | `e-bike` | 107 | review: merge |
| `papito` | `papá` | 108 | review: merge |
| `pre-escucha` | `preescucha` | 77 | review: merge |
| `considerarno` | `considerarse` | 26 | review: merge |
| `auto-conciencia` | `autoconciencia` | 77 | review: merge |
| `punky` | `punki` | 109 | review: merge |
| `semi-automática` | `semiautomático` | 91 | review: merge |
| `alegrémono` | `alegrarse` | 76 | review: merge |
| `exequia` | `exequias` | 80 | review: merge |
| `semi-intensivo` | `semiintensivo` | 85 | review: merge |
| `limpiacristal` | `limpiacristales` | 96 | review: merge |
| `moje` | `mojar` | 31 | review: merge |
| `spoilers` | `spoiler` | 99 | review: merge |
| `meleno` | `melena` | 39 | review: merge |
| `comentatio` | `comentario` | 345 | review: merge |
| `coroid` | `coroides` | 91 | review: merge |
| `chaise-longue` | `chaise longue` | 84 | review: merge |
| `opensource` | `open source` | 79 | review: merge |
| `autoga` | `autogás` | 65 | review: merge |
| `cuentakilómetro` | `cuentakilómetros` | 85 | review: merge |
| `franco-prusiana` | `franco-prusiano` | 76 | review: merge |
| `alejándono` | `alejarse` | 73 | review: merge |
| `tiendetubo` | `tiendetubos` | 69 | review: merge |
| `standart` | `estándar` | 75 | review: merge |
| `contra-notificación` | `contranotificación` | 82 | review: merge |
| `pre-evento` | `preevento` | 86 | review: merge |
| `sisben` | `sisbén` | 67 | review: merge |
| `fué` | `ser` | 75 | review: merge |
| `arnica` | `árnica` | 64 | review: merge |
| `nodosa` | `nodoso` | 47 | review: merge |
| `nnuu` | `onu` | 72 | review: merge |
| `interferometr` | `interferometría` | 100 | review: merge |
| `respondí` | `responder` | 66 | review: merge |
| `diaspora` | `diáspora` | 59 | review: merge |
| `bíblia` | `biblia` | 64 | review: merge |
| `addendum` | `adenda` | 70 | review: merge |
| `auto-defensa` | `autodefensa` | 47 | review: merge |
| `hadith` | `hadiz` | 77 | review: merge |
| `multi-jugador` | `multijugador` | 73 | review: merge |
| `passiflora` | `pasiflora` | 57 | review: merge |
| `remoje` | `remojar` | 29 | review: merge |
| `viburnum` | `viburno` | 77 | review: merge |
| `distraerno` | `distraerse` | 24 | review: merge |
| `siller` | `sillería` | 70 | review: merge |
| `pendientes` | `pendiente` | 86 | review: merge |
| `ayudarse` | `ayudar` | 2,057 | review: merge |
| `abstener` | `abstenerse` | 1,617 | review: merge |
| `silicón` | `silicona` | 2,445 | review: merge |
| `rielar` | `riel` | 1,783 | review: merge |
| `substituir` | `sustituir` | 1,057 | review: merge |
| `valles` | `valle` | 887 | review: merge |
| `podrir` | `pudrir` | 134 | review: merge |
| `aposentar` | `aposento` | 768 | review: merge |
| `agraciar` | `agraciado` | 711 | review: merge |
| `trasmisión` | `transmisión` | 638 | review: merge |
| `alambrar` | `alambrada` | 613 | review: merge |
| `gotita` | `gota` | 101 | review: merge |
| `descabellar` | `descabellado` | 137 | review: merge |
| `cosido` | `coser` | 483 | review: merge |
| `cinchar` | `cincha` | 466 | review: merge |
| `confederar` | `confederado` | 335 | review: merge |
| `charolar` | `charola` | 399 | review: merge |
| `cyborg` | `cíborg` | 365 | review: merge |
| `barrenar` | `barrena` | 392 | review: merge |
| `caracteristicas` | `característica` | 789 | review: merge |
| `triplex` | `tríplex` | 362 | review: merge |
| `fluidizado` | `fluidizar` | 149 | review: merge |
| `podador` | `podadora` | 381 | review: merge |
| `pretensar` | `pretensado` | 354 | review: merge |
| `recuestar` | `recostar` | 316 | review: merge |
| `aureolar` | `aureola` | 309 | review: merge |
| `logos` | `logo` | 163 | review: merge |
| `anejar` | `anejo` | 273 | review: merge |
| `frisar` | `friso` | 276 | review: merge |
| `reasegurar` | `reaseguro` | 261 | review: merge |
| `ahincar` | `ahínco` | 263 | review: merge |
| `best-seller` | `bestseller` | 267 | review: merge |
| `hacendar` | `hacendado` | 276 | review: merge |
| `rwandés` | `ruandés` | 68 | review: merge |
| `desentender` | `desentenderse` | 263 | review: merge |
| `laurear` | `laureado` | 460 | review: merge |
| `gangrenar` | `gangrena` | 265 | review: merge |
| `intensión` | `intención` | 40 | review: merge |
| `superpoblar` | `superpoblado` | 226 | review: merge |
| `ovillar` | `ovillo` | 219 | review: merge |
| `eslálom` | `slalom` | 203 | review: merge |
| `artroscópica` | `artroscópico` | 78 | review: merge |
| `colocado` | `colocar` | 164 | review: merge |
| `cohechar` | `cohecho` | 217 | review: merge |
| `reggaetón` | `reguetón` | 307 | review: merge |
| `blockchains` | `blockchain` | 178 | review: merge |
| `estipendiar` | `estipendio` | 182 | review: merge |
| `elijen` | `elegir` | 190 | review: merge |
| `construción` | `construcción` | 147 | review: merge |
| `afrutada` | `afrutado` | 141 | review: merge |
| `oaxaqueña` | `oaxaqueño` | 40 | review: merge |
| `tica` | `tico` | 87 | review: merge |
| `madreper` | `madreperla` | 172 | review: merge |
| `entarimar` | `entarimado` | 144 | review: merge |
| `kaki` | `caqui` | 162 | review: merge |
| `crucifícalo` | `crucificar` | 153 | review: merge |
| `enmedio` | `en medio` | 148 | review: merge |
| `innovativo` | `innovador` | 143 | review: merge |
| `estrellita` | `estrella` | 180 | review: merge |
| `abullonar` | `abullonado` | 151 | review: merge |
| `hoteler` | `hotelería` | 196 | review: merge |
| `lurex` | `lúrex` | 143 | review: merge |
| `prácticar` | `practicar` | 518 | review: merge |
| `seleciona` | `seleccionar` | 135 | review: merge |
| `hospédate` | `hospedarse` | 139 | review: merge |
| `acolchonar` | `acolchonado` | 136 | review: merge |
| `pequeñísimo` | `pequeño` | 104 | review: merge |
| `halogenar` | `halogenado` | 134 | review: merge |
| `equípate` | `equipar` | 132 | review: merge |
| `oceáno` | `océano` | 135 | review: merge |
| `preciosísima` | `precioso` | 96 | review: merge |
| `deslavar` | `deslavado` | 75 | review: merge |
| `adaptándolo` | `adaptar` | 72 | review: merge |
| `bajísimo` | `bajo` | 132 | review: merge |
| `sueno` | `sueño` | 114 | review: merge |
| `bodie` | `body` | 31 | review: merge |
| `enlances` | `enlace` | 137 | review: merge |
| `parquing` | `parking` | 120 | review: merge |
| `dividiéndose` | `dividirse` | 137 | review: merge |
| `rrss` | `red social` | 126 | review: merge |
| `comedir` | `comedido` | 130 | review: merge |
| `despreocúpate` | `despreocuparse` | 82 | review: merge |
| `suscribiéndote` | `suscribirse` | 96 | review: merge |
| `desvio` | `desvío` | 75 | review: merge |
| `relajándote` | `relajarse` | 107 | review: merge |
| `balinese` | `balinés` | 77 | review: merge |
| `metereológico` | `meteorológico` | 116 | review: merge |
| `albañiler` | `albañilería` | 52 | review: merge |
| `microempresas` | `microempresa` | 50 | review: merge |
| `translucir` | `translúcido` | 104 | review: merge |
| `propria` | `propio` | 101 | review: merge |
| `inovación` | `innovación` | 108 | review: merge |
| `violoncello` | `violonchelo` | 92 | review: merge |
| `agréguenme` | `agregar` | 108 | review: merge |
| `cols` | `colaborador` | 112 | review: merge |
| `cilndro` | `cilindro` | 110 | review: merge |
| `relojer` | `relojería` | 27 | review: merge |
| `stalinismo` | `estalinismo` | 118 | review: merge |
| `estadío` | `estadio` | 98 | review: merge |
| `minicargadoras` | `minicargadora` | 69 | review: merge |
| `arrástrela` | `arrastrar` | 119 | review: merge |
| `portapieza` | `portapiezas` | 110 | review: merge |
| `infomación` | `información` | 86 | review: merge |
| `sinergía` | `sinergia` | 101 | review: merge |
| `porticada` | `porticado` | 49 | review: merge |
| `responsibilidad` | `responsabilidad` | 115 | review: merge |
| `habitacionales` | `habitacional` | 174 | review: merge |
| `hidraulica` | `hidráulica` | 95 | review: merge |
| `sitema` | `sistema` | 99 | review: merge |
| `exterminarlo` | `exterminar` | 73 | review: merge |
| `quitadle` | `quitar` | 103 | review: merge |
| `aplíquela` | `aplicar` | 87 | review: merge |
| `instalaciónes` | `instalación` | 111 | review: merge |
| `tapacubo` | `tapacubos` | 90 | review: merge |
| `mamita` | `mamá` | 98 | review: merge |
| `desmedrar` | `desmedro` | 96 | review: merge |
| `tagalog` | `tagalo` | 97 | review: merge |
| `cogida` | `coger` | 102 | review: merge |
| `digámoslo` | `decir` | 33 | review: merge |
| `exculparse` | `exculpar` | 97 | review: merge |
| `desbarajustar` | `desbarajuste` | 85 | review: merge |
| `kasbahs` | `casba` | 89 | review: merge |
| `podeís` | `poder` | 104 | review: merge |
| `fluído` | `fluido` | 94 | review: merge |
| `deslícese` | `deslizarse` | 68 | review: merge |
| `freaks` | `friki` | 82 | review: merge |
| `rapidito` | `rápido` | 93 | review: merge |
| `ché` | `che` | 84 | review: merge |
| `deltoid` | `deltoides` | 80 | review: merge |
| `giradisco` | `giradiscos` | 68 | review: merge |
| `refino` | `refinar` | 334 | review: merge |
| `siembrar` | `sembrar` | 79 | review: merge |
| `brevísimo` | `breve` | 94 | review: merge |
| `revisita` | `revisitar` | 37 | review: merge |
| `cúbrala` | `cubrir` | 91 | review: merge |
| `guiarlo` | `guiar` | 144 | review: merge |
| `critico` | `crítico` | 26 | review: merge |
| `texturada` | `texturado` | 62 | review: merge |
| `geocaché` | `geocache` | 109 | review: merge |
| `seguidle` | `seguir` | 83 | review: merge |
| `provedor` | `proveedor` | 96 | review: merge |
| `lobbista` | `lobista` | 81 | review: merge |
| `transformándo` | `transformar` | 106 | review: merge |
| `gob` | `gobierno` | 85 | review: merge |
| `príncipal` | `principal` | 78 | review: merge |
| `transplantar` | `trasplantar` | 77 | review: merge |
| `eléctronico` | `electrónico` | 74 | review: merge |
| `granear` | `graneado` | 85 | review: merge |
| `destruídas` | `destruir` | 73 | review: merge |
| `ganacia` | `ganancia` | 85 | review: merge |
| `acompañándola` | `acompañar` | 56 | review: merge |
| `rusticas` | `rústico` | 92 | review: merge |
| `ilegitimar` | `ilegítimo` | 27 | review: merge |
| `organofosforados` | `organofosforado` | 70 | review: merge |
| `palmita` | `palma` | 97 | review: merge |
| `acompáñalo` | `acompañar` | 78 | review: merge |
| `cualquie` | `cualquier` | 60 | review: merge |
| `desparecido` | `desaparecer` | 80 | review: merge |
| `párrs` | `párrafo` | 67 | review: merge |
| `marrar` | `marras` | 61 | review: merge |
| `conyugue` | `cónyuge` | 61 | review: merge |
| `síquico` | `psíquico` | 76 | review: merge |
| `veintiuna` | `veintiuno` | 125 | review: merge |
| `bitcoines` | `bitcoin` | 83 | review: merge |
| `lasagna` | `lasaña` | 71 | review: merge |
| `targeta` | `tarjeta` | 87 | review: merge |
| `estár` | `estar` | 85 | review: merge |
| `visítalo` | `visitar` | 61 | review: merge |
| `ellxs` | `ellos` | 73 | review: merge |
| `envolviéndolo` | `envolver` | 78 | review: merge |
| `melamine` | `melamina` | 68 | review: merge |
| `chaflanar` | `chaflán` | 83 | review: merge |
| `inmunodeprimidos` | `inmunodeprimido` | 82 | review: merge |
| `landa` | `landas` | 647 | review: merge |
| `nandrolone` | `nandrolona` | 265 | review: merge |
| `auto-organización` | `autoorganización` | 144 | review: merge |
| `harem` | `harén` | 130 | review: merge |
| `mini-nevera` | `mininevera` | 123 | review: merge |
| `noodl` | `noodles` | 80 | review: merge |
| `policias` | `policía` | 81 | review: merge |
| `echarl` | `echar` | 50 | review: merge |
| `músculo-esquelético` | `musculoesquelético` | 100 | review: merge |
| `ultrabooks` | `ultrabook` | 80 | review: merge |
| `seguidme` | `seguir` | 98 | review: merge |
| `encontrarl` | `encontrar` | 90 | review: merge |
| `checkin` | `check-in` | 113 | review: merge |
| `restaura` | `restaurar` | 189 | review: merge |
| `rezad` | `rezar` | 132 | review: merge |
| `ferreteria` | `ferretería` | 89 | review: merge |
| `socio-emocional` | `socioemocional` | 58 | review: merge |
| `alqueria` | `alquería` | 90 | review: merge |
| `ordenada` | `ordenado` | 77 | review: merge |
| `afiliadas` | `afiliado` | 118 | review: merge |
| `semi-automático` | `semiautomático` | 59 | review: merge |
| `belladonna` | `belladona` | 95 | review: merge |
| `rimmel` | `rímel` | 84 | review: merge |
| `llámenos` | `llamar` | 146 | review: merge |
| `échal` | `echar` | 32 | review: merge |
| `geriatr` | `geriatría` | 48 | review: merge |
| `cabochon` | `cabujón` | 81 | review: merge |
| `bi-direccional` | `bidireccional` | 68 | review: merge |
| `judeo-cristiana` | `judeocristiano` | 73 | review: merge |
| `cous` | `cuscús` | 98 | review: merge |
| `supón` | `suponer` | 37 | review: merge |
| `floristeria` | `floristería` | 75 | review: merge |
| `guiarl` | `guiar` | 38 | review: merge |
| `pasacabl` | `pasacables` | 24 | review: merge |
| `summum` | `súmmum` | 78 | review: merge |
| `greco-romana` | `grecorromano` | 67 | review: merge |
| `anti-ultravioleta` | `antiultravioleta` | 58 | review: merge |
| `semi-transparente` | `semitransparente` | 68 | review: merge |
| `cerebro-vascular` | `cerebrovascular` | 66 | review: merge |
| `taino` | `taíno` | 85 | review: merge |
| `afro-americana` | `afroamericano` | 75 | review: merge |
| `surjan` | `surgir` | 71 | review: merge |
| `micro-sd` | `microsd` | 64 | review: merge |
| `peritado` | `peritar` | 64 | review: merge |
| `ultra-ligero` | `ultraligero` | 64 | review: merge |
| `auto-estudio` | `autoestudio` | 70 | review: merge |
| `replicabl` | `replicable` | 77 | review: merge |
| `pre-construcción` | `preconstrucción` | 71 | review: merge |
| `bobinar` | `bobina` | 3,544 | review: merge |
| `desproporcionar` | `desproporcionado` | 941 | review: merge |
| `alcantarillar` | `alcantarillado` | 45 | review: merge |
| `dobladillar` | `dobladillo` | 2,042 | review: merge |
| `dentar` | `dentado` | 1,835 | review: merge |
| `diluviar` | `diluvio` | 35 | review: merge |
| `escarpar` | `escarpado` | 1,759 | review: merge |
| `elevadora` | `elevador` | 1,765 | review: merge |
| `recordarse` | `recordar` | 191 | review: merge |
| `bolsita` | `bolsa` | 1,414 | review: merge |
| `jalear` | `jalea` | 1,208 | review: merge |
| `murar` | `morir` | 922 | review: merge |
| `tétano` | `tétanos` | 155 | review: merge |
| `portaherramienta` | `portaherramientas` | 529 | review: merge |
| `leguminoso` | `leguminosa` | 566 | review: merge |
| `substituto` | `sustituto` | 532 | review: merge |
| `archidiócesis` | `arquidiócesis` | 500 | review: merge |
| `esputar` | `esputo` | 426 | review: merge |
| `microcosmo` | `microcosmos` | 376 | review: merge |
| `atarear` | `atareado` | 148 | review: merge |
| `habeis` | `haber` | 31 | review: merge |
| `creatura` | `criatura` | 165 | review: merge |
| `pulimentar` | `pulimento` | 266 | review: merge |
| `ahijar` | `ahijado` | 231 | review: merge |
| `lidio` | `lidia` | 119 | review: merge |
| `lavarropa` | `lavarropas` | 37 | review: merge |
| `eclíptico` | `eclíptica` | 205 | review: merge |
| `piedrecita` | `piedra` | 109 | review: merge |
| `kiosko` | `quiosco` | 299 | review: merge |
| `consejer` | `consejería` | 519 | review: merge |
| `ojito` | `ojo` | 181 | review: merge |
| `pedicure` | `pedicura` | 190 | review: merge |
| `chenille` | `chenilla` | 169 | review: merge |
| `eléctrica` | `eléctrico` | 532 | review: merge |
| `podreis` | `poder` | 174 | review: merge |
| `gravísimo` | `grave` | 169 | review: merge |
| `enramar` | `enramada` | 182 | review: merge |
| `mímico` | `mímica` | 157 | review: merge |
| `hospédese` | `hospedarse` | 164 | review: merge |
| `liquido` | `líquido` | 79 | review: merge |
| `recicladores` | `reciclador` | 62 | review: merge |
| `rimel` | `rímel` | 159 | review: merge |
| `chequee` | `chequear` | 124 | review: merge |
| `hidraulico` | `hidráulico` | 97 | review: merge |
| `twitteado` | `tuitear` | 145 | review: merge |
| `santificaos` | `santificar` | 129 | review: merge |
| `sofas` | `sofá` | 25 | review: merge |
| `dexamethasone` | `dexametasona` | 137 | review: merge |
| `corset` | `corsé` | 155 | review: merge |
| `famíla` | `familia` | 139 | review: merge |
| `altivar` | `altivo` | 33 | review: merge |
| `prepintada` | `prepintado` | 98 | review: merge |
| `concluído` | `concluir` | 130 | review: merge |
| `pregrabados` | `pregrabado` | 56 | review: merge |
| `tersar` | `terso` | 136 | review: merge |
| `reproduciéndose` | `reproducirse` | 129 | review: merge |
| `cúbralo` | `cubrir` | 142 | review: merge |
| `periurbana` | `periurbano` | 56 | review: merge |
| `reciprocar` | `recíproco` | 127 | review: merge |
| `rectar` | `recta` | 57 | review: merge |
| `salita` | `sala` | 199 | review: merge |
| `móbil` | `móvil` | 118 | review: merge |
| `telf` | `teléfono` | 87 | review: merge |
| `gratuíto` | `gratuito` | 119 | review: merge |
| `puntación` | `puntuación` | 110 | review: merge |
| `devolviéndole` | `devolver` | 116 | review: merge |
| `paquetito` | `paquete` | 124 | review: merge |
| `soldadito` | `soldado` | 125 | review: merge |
| `matadlo` | `matar` | 119 | review: merge |
| `série` | `serie` | 110 | review: merge |
| `renders` | `render` | 81 | review: merge |
| `barrar` | `barrado` | 104 | review: merge |
| `animatronic` | `animatrónico` | 113 | review: merge |
| `gruesar` | `grueso` | 99 | review: merge |
| `inscribiéndose` | `inscribirse` | 93 | review: merge |
| `suscribiéndose` | `suscribirse` | 113 | review: merge |
| `deseleccione` | `deseleccionar` | 37 | review: merge |
| `equipaciones` | `equipación` | 103 | review: merge |
| `rapidísima` | `rápido` | 140 | review: merge |
| `ampli` | `amplificador` | 130 | review: merge |
| `methotrexate` | `metotrexato` | 130 | review: merge |
| `díficil` | `difícil` | 99 | review: merge |
| `cebollita` | `cebolla` | 108 | review: merge |
| `descatalogados` | `descatalogado` | 72 | review: merge |
| `experencia` | `experiencia` | 109 | review: merge |
| `nanotube` | `nanotubo` | 65 | review: merge |
| `shampoos` | `champú` | 102 | review: merge |
| `encripción` | `encriptación` | 105 | review: merge |
| `viéndola` | `ver` | 77 | review: merge |
| `tattoos` | `tatuaje` | 90 | review: merge |
| `elastane` | `elastano` | 108 | review: merge |
| `separadora` | `separador` | 100 | review: merge |
| `zapar` | `zapatilla` | 89 | review: merge |
| `papita` | `papa` | 127 | review: merge |
| `regocíjense` | `regocijarse` | 108 | review: merge |
| `malls` | `mall` | 102 | review: merge |
| `periódo` | `período` | 82 | review: merge |
| `tazo` | `taza` | 28 | review: merge |
| `vinotecas` | `vinoteca` | 118 | review: merge |
| `añádalo` | `añadir` | 83 | review: merge |
| `guardadlo` | `guardar` | 95 | review: merge |
| `alabear` | `alabeo` | 87 | review: merge |
| `añadió` | `añadir` | 80 | review: merge |
| `puden` | `poder` | 94 | review: merge |
| `deshabilite` | `deshabilitar` | 36 | review: merge |
| `malhumorar` | `malhumorado` | 64 | review: merge |
| `aimar` | `aimara` | 96 | review: merge |
| `semanita` | `semana` | 41 | review: merge |
| `realize` | `realizar` | 93 | review: merge |
| `córtelo` | `cortar` | 43 | review: merge |
| `neuropsicológicas` | `neuropsicológico` | 78 | review: merge |
| `ahórrese` | `ahorrar` | 76 | review: merge |
| `pastorcito` | `pastor` | 90 | review: merge |
| `nitroglycerin` | `nitroglicerina` | 93 | review: merge |
| `pelito` | `pelo` | 58 | review: merge |
| `smileys` | `smiley` | 83 | review: merge |
| `servidle` | `servir` | 82 | review: merge |
| `voilá` | `voilà` | 92 | review: merge |
| `kernels` | `kernel` | 27 | review: merge |
| `mendocina` | `mendocino` | 92 | review: merge |
| `prebendar` | `prebenda` | 83 | review: merge |
| `torito` | `toro` | 91 | review: merge |
| `computerizada` | `computerizado` | 25 | review: merge |
| `habitac` | `habitación` | 84 | review: merge |
| `huskie` | `husky` | 60 | review: merge |
| `pasaro` | `pasar` | 117 | review: merge |
| `molesta` | `molesto` | 49 | review: merge |
| `obtenlo` | `obtener` | 87 | review: merge |
| `karaokes` | `karaoke` | 80 | review: merge |
| `priesa` | `prisa` | 87 | review: merge |
| `companía` | `compañía` | 93 | review: merge |
| `semiárida` | `semiárido` | 82 | review: merge |
| `habitacio` | `habitación` | 79 | review: merge |
| `vírgen` | `virgen` | 89 | review: merge |
| `camiónes` | `camión` | 150 | review: merge |
| `mirándola` | `mirar` | 74 | review: merge |
| `lowcost` | `low cost` | 86 | review: merge |
| `benzocaine` | `benzocaína` | 81 | review: merge |
| `diríjanse` | `dirigirse` | 72 | review: merge |
| `redirige` | `redirigir` | 48 | review: merge |
| `naproxen` | `naproxeno` | 73 | review: merge |
| `sostenlo` | `sostener` | 87 | review: merge |
| `asiatica` | `asiático` | 53 | review: merge |
| `búfala` | `búfalo` | 75 | review: merge |
| `kayac` | `kayak` | 81 | review: merge |
| `sustituyéndolo` | `sustituir` | 83 | review: merge |
| `veranito` | `verano` | 77 | review: merge |
| `bolsito` | `bolso` | 228 | review: merge |
| `cómprala` | `comprar` | 86 | review: merge |
| `desestacionalizada` | `desestacionalizado` | 84 | review: merge |
| `hidración` | `hidratación` | 79 | review: merge |
| `deciembre` | `diciembre` | 73 | review: merge |
| `mashups` | `mashup` | 88 | review: merge |
| `báñate` | `bañarse` | 82 | review: merge |
| `cheesecakes` | `cheesecake` | 75 | review: merge |
| `conversoras` | `conversor` | 70 | review: merge |
| `rembolso` | `reembolso` | 69 | review: merge |
| `licua` | `licuar` | 40 | review: merge |
| `desenrolladoras` | `desenrolladora` | 78 | review: merge |
| `sastrer` | `sastrería` | 142 | review: merge |
| `desdentar` | `desdentado` | 88 | review: merge |
| `mujeres` | `mujer` | 43 | review: merge |
| `enseñárselo` | `enseñar` | 82 | review: merge |
| `gamification` | `gamificación` | 72 | review: merge |
| `típo` | `tipo` | 77 | review: merge |
| `bolshevique` | `bolchevique` | 74 | review: merge |
| `hase` | `haber` | 69 | review: merge |
| `fontaneria` | `fontanería` | 48 | review: merge |
| `applicación` | `aplicación` | 73 | review: merge |
| `pasamanar` | `pasamanos` | 72 | review: merge |
| `ñoquis` | `ñoqui` | 32 | review: merge |
| `abuelita` | `abuelo` | 72 | review: merge |
| `sacapunta` | `sacapuntas` | 299 | review: merge |
| `pua` | `púa` | 162 | review: merge |
| `construya` | `construir` | 239 | review: merge |
| `manzanita` | `manzana` | 134 | review: merge |
| `austro-húngaro` | `austrohúngaro` | 130 | review: merge |
| `pruébelo` | `probar` | 38 | review: merge |
| `seca-toallas` | `secatoallas` | 115 | review: merge |
| `practico` | `práctico` | 128 | review: merge |
| `auto-adhesivo` | `autoadhesivo` | 121 | review: merge |
| `anti-corrosión` | `anticorrosión` | 125 | review: merge |
| `anti-estática` | `antiestático` | 109 | review: merge |
| `performers` | `performer` | 50 | review: merge |
| `peridot` | `peridoto` | 100 | review: merge |
| `boxers` | `bóxer` | 40 | review: merge |
| `salvaescalera` | `salvaescaleras` | 104 | review: merge |
| `rectángular` | `rectangular` | 108 | review: merge |
| `pre-reserva` | `prerreserva` | 94 | review: merge |
| `kalashnikov` | `kalásnikov` | 102 | review: merge |
| `recordándol` | `recordar` | 119 | review: merge |
| `ayudándol` | `ayudar` | 160 | review: merge |
| `metr` | `metro` | 95 | review: merge |
| `yoes` | `yo` | 90 | review: merge |
| `rajador` | `rajadora` | 89 | review: merge |
| `habilite` | `habilitar` | 53 | review: merge |
| `nicks` | `nick` | 97 | review: merge |
| `off-shore` | `offshore` | 84 | review: merge |
| `píceo` | `pícea` | 84 | review: merge |
| `auto-confianza` | `autoconfianza` | 79 | review: merge |
| `informándono` | `informar` | 54 | review: merge |
| `insertabl` | `insertable` | 90 | review: merge |
| `multi-canal` | `multicanal` | 84 | review: merge |
| `pirifor` | `piriforme` | 95 | review: merge |
| `d-os` | `dios` | 84 | review: merge |
| `post-guerra` | `posguerra` | 85 | review: merge |
| `anti-imperialista` | `antiimperialista` | 70 | review: merge |
| `chiffon` | `chifón` | 91 | review: merge |
| `multi-nivel` | `multinivel` | 75 | review: merge |
| `co-working` | `coworking` | 89 | review: merge |
| `no-ficción` | `no ficción` | 86 | review: merge |
| `anti-inflamatoria` | `antiinflamatorio` | 131 | review: merge |
| `pre-aprobación` | `preaprobación` | 85 | review: merge |
| `amoladoras` | `amoladora` | 238 | review: merge |
| `punitivos` | `punitivo` | 88 | review: merge |
| `resulten` | `resultar` | 76 | review: merge |
| `calabacero` | `calabacera` | 92 | review: merge |
| `commentarios` | `comentario` | 81 | review: merge |
| `anis` | `anís` | 77 | review: merge |
| `llamándono` | `llamar` | 37 | review: merge |
| `ciudadciudad` | `ciudad` | 72 | review: merge |
| `factoria` | `factoría` | 68 | review: merge |
| `semi-estructurada` | `semiestructurado` | 67 | review: merge |
| `identificativos` | `identificativo` | 69 | review: merge |
| `alef` | `álef` | 73 | review: merge |
| `auto-descubrimiento` | `autodescubrimiento` | 37 | review: merge |
| `muar` | `muaré` | 92 | review: merge |
| `alter-ego` | `alter ego` | 71 | review: merge |
| `respóndeme` | `responder` | 70 | review: merge |
| `sub-licenciar` | `sublicenciar` | 76 | review: merge |
| `arriendos` | `arriendo` | 46 | review: merge |
| `open-source` | `open source` | 65 | review: merge |
| `reunámono` | `reunirse` | 79 | review: merge |
| `mullah` | `mulá` | 58 | review: merge |
| `durian` | `durián` | 67 | review: merge |
| `post-mortem` | `post mortem` | 73 | review: merge |
| `albo` | `alba` | 137 | review: merge |
| `pornostars` | `pornostar` | 76 | review: merge |
| `bafl` | `bafle` | 63 | review: merge |
| `grupales` | `grupal` | 24 | review: merge |
| `teletranspor` | `teletransporte` | 71 | review: merge |
| `pipi` | `pipí` | 62 | review: merge |
| `impidiéndol` | `impedir` | 29 | review: merge |
| `asegurarl` | `asegurar` | 69 | review: merge |
| `platear` | `plateado` | 2,096 | review: merge |
| `balizar` | `baliza` | 2,154 | review: merge |
| `sillita` | `silla` | 1,884 | review: merge |
| `perrito` | `perro` | 34 | review: merge |
| `graffiti` | `grafiti` | 1,659 | review: merge |
| `ornamentar` | `ornamento` | 1,647 | review: merge |
| `anticuar` | `anticuado` | 417 | review: merge |
| `entramar` | `entramado` | 78 | review: merge |
| `perchar` | `percha` | 1,524 | review: merge |
| `revistar` | `revestir` | 1,406 | review: merge |
| `negrito` | `negrita` | 1,309 | review: merge |
| `poseído` | `poseer` | 754 | review: merge |
| `descarar` | `descarado` | 445 | review: merge |
| `abovedar` | `abovedado` | 1,108 | review: merge |
| `ensilar` | `ensilado` | 1,085 | review: merge |
| `federar` | `federado` | 1,068 | review: merge |
| `recidivar` | `recidiva` | 924 | review: merge |
| `recocer` | `recocido` | 1,004 | review: merge |
| `orejero` | `orejera` | 419 | review: merge |
| `rapiñar` | `rapiña` | 400 | review: merge |
| `herrumbrar` | `herrumbre` | 401 | review: merge |
| `ciar` | `cian` | 365 | review: merge |
| `depilador` | `depiladora` | 283 | review: merge |
| `desconsolar` | `desconsolado` | 324 | review: merge |
| `serigrafiado` | `serigrafiar` | 32 | review: merge |
| `trasformar` | `transformar` | 249 | review: merge |
| `mestizar` | `mestizo` | 328 | review: merge |
| `gángster` | `gánster` | 336 | review: merge |
| `arenar` | `arenado` | 310 | review: merge |
| `substitución` | `sustitución` | 263 | review: merge |
| `damnificar` | `damnificado` | 204 | review: merge |
| `servico` | `servicio` | 234 | review: merge |
| `neoyorkino` | `neoyorquino` | 200 | review: merge |
| `eléct` | `eléctrico` | 202 | review: merge |
| `gravísima` | `grave` | 169 | review: merge |
| `ganas` | `gana` | 202 | review: merge |
| `diviértete` | `divertirse` | 29 | review: merge |
| `macarons` | `macaron` | 99 | review: merge |
| `aparecido` | `aparecer` | 208 | review: merge |
| `insulin` | `insulina` | 181 | review: merge |
| `autosómica` | `autosómico` | 123 | review: merge |
| `frasear` | `fraseo` | 189 | review: merge |
| `mandrilar` | `mandril` | 198 | review: merge |
| `eolio` | `eolias` | 172 | review: merge |
| `ibuprofen` | `ibuprofeno` | 164 | review: merge |
| `trefilar` | `trefilado` | 185 | review: merge |
| `emoticon` | `emoticono` | 143 | review: merge |
| `solido` | `sólido` | 137 | review: merge |
| `endocannabinoid` | `endocannabinoide` | 159 | review: merge |
| `arbequino` | `arbequina` | 177 | review: merge |
| `consultación` | `consulta` | 167 | review: merge |
| `apropriado` | `apropiado` | 93 | review: merge |
| `posiblidad` | `posibilidad` | 157 | review: merge |
| `tramontano` | `tramontana` | 85 | review: merge |
| `vidio` | `vídeo` | 122 | review: merge |
| `añádelas` | `añadir` | 27 | review: merge |
| `cintur` | `cinturón` | 38 | review: merge |
| `subscríbase` | `suscribir` | 90 | review: merge |
| `obstetras` | `obstetra` | 25 | review: merge |
| `píxels` | `píxel` | 141 | review: merge |
| `tascar` | `tasca` | 140 | review: merge |
| `enviá` | `enviar` | 132 | review: merge |
| `absteniéndose` | `abstenerse` | 50 | review: merge |
| `pararrayo` | `pararrayos` | 165 | review: merge |
| `trols` | `trol` | 124 | review: merge |
| `mipymes` | `mipyme` | 116 | review: merge |
| `pasteler` | `pastelería` | 850 | review: merge |
| `argamasar` | `argamasa` | 118 | review: merge |
| `bochar` | `bocha` | 108 | review: merge |
| `história` | `historia` | 113 | review: merge |
| `microfilm` | `microfilme` | 107 | review: merge |
| `applets` | `applet` | 124 | review: merge |
| `pandear` | `pandeo` | 117 | review: merge |
| `traédmelo` | `traer` | 66 | review: merge |
| `demonstrar` | `demostrar` | 124 | review: merge |
| `ascención` | `ascensión` | 105 | review: merge |
| `mostro` | `mostrar` | 30 | review: merge |
| `siquiente` | `siguiente` | 97 | review: merge |
| `calcetar` | `calceta` | 125 | review: merge |
| `informacin` | `información` | 98 | review: merge |
| `ahhh` | `ah` | 98 | review: merge |
| `dipositivo` | `dispositivo` | 116 | review: merge |
| `enjuágalo` | `enjuagar` | 113 | review: merge |
| `hematite` | `hematita` | 112 | review: merge |
| `cierrapuerta` | `cierrapuertas` | 107 | review: merge |
| `introduciéndose` | `introducirse` | 71 | review: merge |
| `debiéndose` | `deberse` | 51 | review: merge |
| `conviértanse` | `convertirse` | 99 | review: merge |
| `dibujito` | `dibujo` | 107 | review: merge |
| `vuélvete` | `volverse` | 40 | review: merge |
| `apor` | `aporte` | 55 | review: merge |
| `buro` | `buró` | 98 | review: merge |
| `melar` | `melé` | 117 | review: merge |
| `atadla` | `atar` | 91 | review: merge |
| `frótalo` | `frotar` | 78 | review: merge |
| `globulin` | `globulina` | 106 | review: merge |
| `oxycodone` | `oxicodona` | 93 | review: merge |
| `escarolar` | `escarola` | 90 | review: merge |
| `irisar` | `irisado` | 110 | review: merge |
| `lascar` | `lasca` | 104 | review: merge |
| `separándola` | `separar` | 97 | review: merge |
| `notícia` | `noticia` | 140 | review: merge |
| `pistar` | `pisto` | 80 | review: merge |
| `comodísimos` | `cómodo` | 81 | review: merge |
| `espitar` | `espita` | 95 | review: merge |
| `ultraelevada` | `ultraelevado` | 73 | review: merge |
| `córtela` | `cortar` | 53 | review: merge |
| `agregá` | `agregar` | 98 | review: merge |
| `fibroid` | `fibroide` | 84 | review: merge |
| `sonrosar` | `sonrosado` | 89 | review: merge |
| `técnología` | `tecnología` | 102 | review: merge |
| `sevicio` | `servicio` | 110 | review: merge |
| `enseriar` | `en serio` | 82 | review: merge |
| `apróximadamente` | `aproximadamente` | 81 | review: merge |
| `bajísima` | `bajo` | 101 | review: merge |
| `divertidísima` | `divertido` | 101 | review: merge |
| `fotorrealistas` | `fotorrealista` | 67 | review: merge |
| `punzonador` | `punzonadora` | 175 | review: merge |
| `garantir` | `garantizar` | 89 | review: merge |
| `conectándolo` | `conectar` | 47 | review: merge |
| `escuelita` | `escuela` | 131 | review: merge |
| `monobloc` | `monobloque` | 87 | review: merge |
| `timpo` | `tiempo` | 90 | review: merge |
| `escencia` | `esencia` | 85 | review: merge |
| `storyboards` | `storyboard` | 64 | review: merge |
| `buenísimo` | `bueno` | 27 | review: merge |
| `confiriéndole` | `conferir` | 83 | review: merge |
| `comprueba` | `comprobar` | 69 | review: merge |
| `separada` | `separado` | 231 | review: merge |
| `subtitulo` | `subtítulo` | 32 | review: merge |
| `empalizar` | `empalizada` | 81 | review: merge |
| `elijes` | `elegir` | 60 | review: merge |
| `piés` | `pie` | 76 | review: merge |
| `palosanto` | `palo santo` | 93 | review: merge |
| `escudillar` | `escudilla` | 75 | review: merge |
| `entrenimiento` | `entretenimiento` | 77 | review: merge |
| `texana` | `texano` | 30 | review: merge |
| `estírate` | `estirarse` | 83 | review: merge |
| `abonador` | `abonadora` | 82 | review: merge |
| `demonstración` | `demostración` | 71 | review: merge |
| `desición` | `decisión` | 59 | review: merge |
| `gestionarlas` | `gestionar` | 34 | review: merge |
| `marrueco` | `marruecos` | 81 | review: merge |
| `farmaceutico` | `farmacéutico` | 73 | review: merge |
| `sobrecito` | `sobre` | 69 | review: merge |
| `recordá` | `recordar` | 73 | review: merge |
| `amiguita` | `amigo` | 87 | review: merge |
| `buscadme` | `buscar` | 82 | review: merge |
| `deslícelo` | `deslizar` | 77 | review: merge |
| `snob` | `esnob` | 79 | review: merge |
| `ámplio` | `amplio` | 76 | review: merge |
| `alabadle` | `alabar` | 68 | review: merge |
| `quipo` | `quipu` | 84 | review: merge |
| `mercedita` | `merceditas` | 79 | review: merge |
| `warrants` | `warrant` | 73 | review: merge |
| `deejay` | `dj` | 84 | review: merge |
| `destiler` | `destilería` | 72 | review: merge |
| `eléctricas` | `eléctrico` | 76 | review: merge |
| `notifíque` | `notificar` | 99 | review: merge |
| `embolismar` | `embolismo` | 74 | review: merge |
| `frótala` | `frotar` | 37 | review: merge |
| `rinoplastía` | `rinoplastia` | 66 | review: merge |
| `estaciónes` | `estación` | 32 | review: merge |
| `iodo` | `yodo` | 82 | review: merge |
| `pasamaner` | `pasamanería` | 57 | review: merge |
| `customizadas` | `customizado` | 25 | review: merge |
| `epóxica` | `epóxico` | 37 | review: merge |
| `pio` | `pío` | 346 | review: merge |
| `cerrito` | `cerro` | 668 | review: merge |
| `fenix` | `fénix` | 653 | review: merge |
| `hibiscus` | `hibisco` | 251 | review: merge |
| `kilogram` | `kilogramo` | 205 | review: merge |
| `mini-golf` | `minigolf` | 161 | review: merge |
| `sangr` | `sangría` | 317 | review: merge |
| `multi-idioma` | `multiidioma` | 141 | review: merge |
| `borosilicate` | `borosilicato` | 140 | review: merge |
| `ciudades-estado` | `ciudad-estado` | 140 | review: merge |
| `inflatabl` | `inflable` | 126 | review: merge |
| `rgdp` | `rgpd` | 117 | review: merge |
| `rellena` | `rellenar` | 157 | review: merge |
| `avecilla` | `ave` | 102 | review: merge |
| `vermouth` | `vermut` | 114 | review: merge |
| `hadice` | `hadiz` | 174 | review: merge |
| `enseñaro` | `enseñar` | 100 | review: merge |
| `cazatalento` | `cazatalentos` | 123 | review: merge |
| `acompañarl` | `acompañar` | 52 | review: merge |
| `desearl` | `desear` | 26 | review: merge |
| `planetarium` | `planetario` | 114 | review: merge |
| `hamman` | `hammam` | 110 | review: merge |
| `multiplicao` | `multiplicarse` | 303 | review: merge |
| `pre-instalado` | `preinstalado` | 122 | review: merge |
| `amoxicillin` | `amoxicilina` | 101 | review: merge |
| `panaderías` | `panadería` | 62 | review: merge |
| `gigavatios-hora` | `gigavatio-hora` | 97 | review: merge |
| `mistica` | `mística` | 90 | review: merge |
| `teórico-práctica` | `teórico-práctico` | 52 | review: merge |
| `arra` | `arras` | 119 | review: merge |
| `panna` | `panna cotta` | 108 | review: merge |
| `deseándol` | `desear` | 26 | review: merge |
| `kibbutz` | `kibutz` | 100 | review: merge |
| `taichi` | `taichí` | 97 | review: merge |
| `pre-registro` | `preregistro` | 106 | review: merge |
| `aupair` | `au pair` | 86 | review: merge |
| `gehenna` | `gehena` | 95 | review: merge |
| `bbdd` | `base de datos` | 81 | review: merge |
| `cód` | `código` | 89 | review: merge |
| `ibérica` | `ibérico` | 94 | review: merge |
| `semi-remolque` | `semirremolque` | 78 | review: merge |
| `omisiones` | `omisión` | 100 | review: merge |
| `pre-lanzamiento` | `prelanzamiento` | 94 | review: merge |
| `adentrándono` | `adentrarse` | 46 | review: merge |
| `bodies` | `body` | 193 | review: merge |
| `muéstrame` | `mostrar` | 680 | review: merge |
| `re-creación` | `recreación` | 77 | review: merge |
| `fluo` | `fluorescente` | 82 | review: merge |
| `hermanoshermano` | `hermano` | 72 | review: merge |
| `aventurino` | `aventurina` | 88 | review: merge |
| `garantizándol` | `garantizar` | 36 | review: merge |
| `infórmele` | `informar` | 103 | review: merge |
| `multi-usuario` | `multiusuario` | 62 | review: merge |
| `post-industrial` | `postindustrial` | 62 | review: merge |
| `seguirno` | `seguir` | 44 | review: merge |
| `anti-capitalista` | `anticapitalista` | 30 | review: merge |
| `iaea` | `oiea` | 82 | review: merge |
| `glbt` | `lgbt` | 91 | review: merge |
| `tetracycline` | `tetraciclina` | 81 | review: merge |
| `post-cosecha` | `poscosecha` | 75 | review: merge |
| `auto-disciplina` | `autodisciplina` | 70 | review: merge |
| `ultra-rápido` | `ultrarrápido` | 87 | review: merge |
| `diagnostico` | `diagnóstico` | 116 | review: merge |
| `amiloid` | `amiloide` | 79 | review: merge |
| `mahjongg` | `mahjong` | 72 | review: merge |
| `post-secundaria` | `postsecundario` | 70 | review: merge |
| `fuchsia` | `fucsia` | 78 | review: merge |
| `multi-uso` | `multiuso` | 64 | review: merge |
| `guardamuebl` | `guardamuebles` | 80 | review: merge |
| `practicum` | `prácticum` | 61 | review: merge |
| `cuasi-experimental` | `cuasiexperimental` | 62 | review: merge |
| `post-consumo` | `posconsumo` | 73 | review: merge |
| `decima` | `décima` | 41 | review: merge |
| `in-vitro` | `in vitro` | 68 | review: merge |
| `auto-renovación` | `autorrenovación` | 68 | review: merge |
| `pre-kinder` | `prekínder` | 66 | review: merge |
| `imprimirlo` | `imprimir` | 31 | review: merge |
| `audiometr` | `audiometría` | 31 | review: merge |
| `diesel` | `diésel` | 5,734 | review: merge |
| `solear` | `soleado` | 2,320 | review: merge |
| `desfavorecer` | `desfavorecido` | 2,404 | review: merge |
| `contrachapar` | `contrachapado` | 2,408 | review: merge |
| `azular` | `azulado` | 173 | review: merge |
| `rasar` | `raso` | 1,312 | review: merge |
| `pincelar` | `pincelada` | 1,347 | review: merge |
| `malentender` | `malentendido` | 1,304 | review: merge |
| `subscribir` | `suscribir` | 985 | review: merge |
| `subscripción` | `suscripción` | 1,084 | review: merge |
| `alar` | `alado` | 465 | review: merge |
| `envie` | `enviar` | 141 | review: merge |
| `tuno` | `tuna` | 525 | review: merge |
| `hidrogenar` | `hidrogenado` | 386 | review: merge |
| `cámping` | `camping` | 270 | review: merge |
| `descampar` | `descampado` | 161 | review: merge |
| `obscurecer` | `oscurecer` | 251 | review: merge |
| `stalinista` | `estalinista` | 250 | review: merge |
| `menudear` | `menudeo` | 225 | review: merge |
| `quilómetro` | `kilómetro` | 32 | review: merge |
| `arcillar` | `arcilla` | 54 | review: merge |
| `pespuntar` | `pespunte` | 192 | review: merge |
| `inspirándose` | `inspirarse` | 186 | review: merge |
| `resinar` | `resina` | 92 | review: merge |
| `maleficiar` | `maleficio` | 175 | review: merge |
| `cocinita` | `cocina` | 198 | review: merge |
| `completísimo` | `completo` | 176 | review: merge |
| `trovar` | `trova` | 95 | review: merge |
| `maño` | `maña` | 79 | review: merge |
| `jabonero` | `jabonera` | 171 | review: merge |
| `chatee` | `chatear` | 137 | review: merge |
| `dumper` | `dúmper` | 170 | review: merge |
| `contrucción` | `construcción` | 132 | review: merge |
| `terracita` | `terraza` | 191 | review: merge |
| `acessorio` | `accesorio` | 151 | review: merge |
| `zoster` | `zóster` | 158 | review: merge |
| `afrutadas` | `afrutado` | 94 | review: merge |
| `quejas` | `queja` | 157 | review: merge |
| `personalízalo` | `personalizar` | 114 | review: merge |
| `tonar` | `tonada` | 157 | review: merge |
| `meteo` | `meteorología` | 150 | review: merge |
| `escencial` | `esencial` | 155 | review: merge |
| `indigena` | `indígena` | 58 | review: merge |
| `regocíjate` | `regocijarse` | 136 | review: merge |
| `tercerizado` | `tercerizar` | 55 | review: merge |
| `plater` | `platería` | 147 | review: merge |
| `multicámar` | `multicámara` | 148 | review: merge |
| `qualquier` | `cualquier` | 111 | review: merge |
| `crucifícale` | `crucificar` | 140 | review: merge |
| `electromágnetica` | `electromagnético` | 110 | review: merge |
| `metil` | `metilo` | 141 | review: merge |
| `pasteleria` | `pastelería` | 141 | review: merge |
| `margar` | `marga` | 138 | review: merge |
| `sisar` | `sisa` | 134 | review: merge |
| `cabestrar` | `cabestro` | 137 | review: merge |
| `avisadme` | `avisar` | 141 | review: merge |
| `mallar` | `mallado` | 144 | review: merge |
| `enrutado` | `enrutar` | 59 | review: merge |
| `tupi` | `tupí` | 152 | review: merge |
| `tolar` | `tólar` | 123 | review: merge |
| `sigua` | `seguir` | 101 | review: merge |
| `mantram` | `mantra` | 109 | review: merge |
| `facilitarle` | `facilitar` | 35 | review: merge |
| `desionizada` | `desionizado` | 124 | review: merge |
| `maldecido` | `maldecir` | 63 | review: merge |
| `difrutar` | `disfrutar` | 123 | review: merge |
| `nuve` | `nube` | 106 | review: merge |
| `gurdo` | `gurda` | 112 | review: merge |
| `bendíceme` | `bendecir` | 104 | review: merge |
| `famosísimo` | `famoso` | 131 | review: merge |
| `boolean` | `booleano` | 107 | review: merge |
| `oleo` | `óleo` | 100 | review: merge |
| `doctrinar` | `doctrina` | 43 | review: merge |
| `postmoderna` | `postmoderno` | 55 | review: merge |
| `pomeranio` | `pomerania` | 64 | review: merge |
| `smartwatche` | `smartwatch` | 111 | review: merge |
| `transtorno` | `trastorno` | 111 | review: merge |
| `clinicas` | `clínica` | 49 | review: merge |
| `distro` | `distribución` | 97 | review: merge |
| `cunar` | `cuna` | 126 | review: merge |
| `copita` | `copa` | 160 | review: merge |
| `disponde` | `disponer` | 101 | review: merge |
| `laborear` | `laboreo` | 94 | review: merge |
| `menúes` | `menú` | 41 | review: merge |
| `personalízala` | `personalizar` | 92 | review: merge |
| `cepíllese` | `cepillarse` | 102 | review: merge |
| `elfa` | `elfo` | 108 | review: merge |
| `homogenización` | `homogeneización` | 110 | review: merge |
| `escojer` | `escoger` | 103 | review: merge |
| `cancerar` | `cáncer` | 97 | review: merge |
| `vampira` | `vampiro` | 98 | review: merge |
| `insercciones` | `inserción` | 99 | review: merge |
| `cronica` | `crónica` | 38 | review: merge |
| `yihada` | `yihad` | 95 | review: merge |
| `sojuzgadla` | `sojuzgar` | 105 | review: merge |
| `empieze` | `empezar` | 90 | review: merge |
| `traedlo` | `traer` | 92 | review: merge |
| `incluydo` | `incluir` | 101 | review: merge |
| `teasers` | `teaser` | 27 | review: merge |
| `shells` | `shell` | 90 | review: merge |
| `estadisticas` | `estadística` | 69 | review: merge |
| `coloraciónes` | `coloración` | 88 | review: merge |
| `fintar` | `finta` | 97 | review: merge |
| `asóciese` | `asociarse` | 95 | review: merge |
| `acojedor` | `acogedor` | 83 | review: merge |
| `habitaci` | `habitación` | 101 | review: merge |
| `chiquitito` | `chiquito` | 81 | review: merge |
| `fantacia` | `fantasía` | 96 | review: merge |
| `mískito` | `miskito` | 84 | review: merge |
| `quantidad` | `cantidad` | 87 | review: merge |
| `hosteleria` | `hostelería` | 91 | review: merge |
| `testosterone` | `testosterona` | 91 | review: merge |
| `lucecita` | `luz` | 95 | review: merge |
| `sobrescriben` | `sobrescribir` | 81 | review: merge |
| `danado` | `dañado` | 73 | review: merge |
| `ummah` | `umma` | 85 | review: merge |
| `infrarojo` | `infrarrojo` | 98 | review: merge |
| `placita` | `plaza` | 89 | review: merge |
| `cuartito` | `cuarto` | 73 | review: merge |
| `anodinar` | `anodino` | 103 | review: merge |
| `consejeria` | `consejería` | 85 | review: merge |
| `aceso` | `acceso` | 79 | review: merge |
| `encartar` | `encarte` | 66 | review: merge |
| `masturbandose` | `masturbarse` | 59 | review: merge |
| `papeler` | `papelería` | 365 | review: merge |
| `omeprazole` | `omeprazol` | 82 | review: merge |
| `historiar` | `historia` | 80 | review: merge |
| `telefóno` | `teléfono` | 66 | review: merge |
| `automóbil` | `automóvil` | 85 | review: merge |
| `gratuíta` | `gratuito` | 81 | review: merge |
| `mixes` | `mix` | 61 | review: merge |
| `escusa` | `excusa` | 88 | review: merge |
| `muestreado` | `muestrear` | 59 | review: merge |
| `vistiéndose` | `vestirse` | 87 | review: merge |
| `distinguiéndose` | `distinguirse` | 88 | review: merge |
| `pedrer` | `pedrería` | 177 | review: merge |
| `matrizar` | `matriz` | 917 | review: merge |
| `ateniéndose` | `atenerse` | 38 | review: merge |
| `abiertar` | `abierto` | 295 | review: merge |
| `cualquiero` | `cualquiera` | 79 | review: merge |
| `deslícela` | `deslizar` | 84 | review: merge |
| `quántica` | `cuántico` | 76 | review: merge |
| `vertir` | `verter` | 103 | review: merge |
| `eternalmente` | `eternamente` | 92 | review: merge |
| `soufflé` | `suflé` | 83 | review: merge |
| `mapeando` | `mapear` | 31 | review: merge |
| `abónese` | `abonarse` | 78 | review: merge |
| `borrarlas` | `borrar` | 62 | review: merge |
| `coladuria` | `coladuría` | 71 | review: merge |
| `dcha` | `derecha` | 88 | review: merge |
| `enfrie` | `enfriar` | 28 | review: merge |
| `abuhardillada` | `abuhardillado` | 65 | review: merge |
| `cebollines` | `cebollín` | 88 | review: merge |
| `suscribite` | `suscribir` | 74 | review: merge |
| `distribuídos` | `distribuir` | 79 | review: merge |
| `inscripta` | `inscribir` | 86 | review: merge |
| `tambi` | `también` | 72 | review: merge |
| `tapita` | `tapa` | 100 | review: merge |
| `vivenda` | `vivienda` | 81 | review: merge |
| `construídas` | `construir` | 79 | review: merge |
| `rejuvenecedoras` | `rejuvenecedor` | 64 | review: merge |
| `monoinsaturados` | `monoinsaturado` | 39 | review: merge |
| `quiéres` | `querer` | 77 | review: merge |
| `acompáñame` | `acompañar` | 67 | review: merge |
| `avatars` | `avatar` | 84 | review: merge |
| `comenzá` | `comenzar` | 61 | review: merge |
| `prendedle` | `prender` | 81 | review: merge |
| `mezclándola` | `mezclar` | 71 | review: merge |
| `multipar` | `multiparte` | 73 | review: merge |
| `deséchelo` | `desechar` | 55 | review: merge |
| `laxar` | `laxo` | 74 | review: merge |
| `etáreo` | `etario` | 75 | review: merge |
| `trombocitopénica` | `trombocitopénico` | 73 | review: merge |
| `clomiphene` | `clomifeno` | 75 | review: merge |
| `vítae` | `currículum vítae` | 76 | review: merge |
| `amantísima` | `amante` | 275 | review: merge |
| `bajísimos` | `bajo` | 60 | review: merge |
| `buenísima` | `bueno` | 124 | review: merge |
| `comodísimo` | `cómodo` | 96 | review: merge |
| `conocidísimo` | `conocido` | 56 | review: merge |
| `divertidísimos` | `divertido` | 61 | review: merge |
| `elegantísima` | `elegante` | 54 | review: merge |
| `elevadísima` | `elevado` | 70 | review: merge |
| `esperadísima` | `esperado` | 38 | review: merge |
| `esperadísimo` | `esperado` | 50 | review: merge |
| `facilísima` | `fácil` | 51 | review: merge |
| `fortísimo` | `fuerte` | 102 | review: merge |
| `guapísimo` | `guapo` | 77 | review: merge |
| `jovencísimo` | `joven` | 79 | review: merge |
| `larguísimas` | `largo` | 25 | review: merge |
| `lindísimo` | `lindo` | 56 | review: merge |
| `monísima` | `mono` | 57 | review: merge |
| `personalísimo` | `personal` | 61 | review: merge |
| `potentísimo` | `potente` | 65 | review: merge |
| `preciosísimo` | `precioso` | 51 | review: merge |
| `queridísimo` | `querido` | 58 | review: merge |
| `rarísima` | `raro` | 45 | review: merge |
| `rarísimo` | `raro` | 25 | review: merge |
| `sapientísimo` | `sapiente` | 81 | review: merge |
| `tantísimas` | `tanto` | 54 | review: merge |
| `tantísimo` | `tanto` | 114 | review: merge |
| `valiosísima` | `valioso` | 30 | review: merge |
| `multi-propósito` | `multipropósito` | 63 | review: merge |
| `ashkenazi` | `asquenazí` | 67 | review: merge |
| `entregándol` | `entregar` | 38 | review: merge |
| `check-ins` | `check-in` | 68 | review: merge |
| `insitu` | `in situ` | 53 | review: merge |
| `geo-localización` | `geolocalización` | 65 | review: merge |
| `pelacabl` | `pelacables` | 54 | review: merge |
| `gorrita` | `gorra` | 60 | review: merge |
| `monorail` | `monorraíl` | 66 | review: merge |
| `all-inclusive` | `all inclusive` | 66 | review: merge |
| `hypervisor` | `hipervisor` | 70 | review: merge |
| `l-tirosina` | `tirosina` | 66 | review: merge |
| `oxfords` | `oxford` | 51 | review: merge |
| `prednisone` | `prednisona` | 68 | review: merge |
| `co-productor` | `coproductor` | 43 | review: merge |
| `pre-inscripción` | `preinscripción` | 64 | review: merge |
| `costo-efectivo` | `costoefectivo` | 64 | review: merge |
| `kungfu` | `kung-fu` | 64 | review: merge |
| `anti-desgaste` | `antidesgaste` | 44 | review: merge |
| `pidan` | `pedir` | 59 | review: merge |
| `anti-reflectante` | `antirreflectante` | 58 | review: merge |
| `l-triptófano` | `triptófano` | 56 | review: merge |
| `lychee` | `lichi` | 59 | review: merge |
| `cuneifor` | `cuneiforme` | 79 | review: merge |
| `arawak` | `arahuaco` | 60 | review: merge |
| `auto-sacrificio` | `autosacrificio` | 54 | review: merge |
| `sub-grupo` | `subgrupo` | 77 | review: merge |
| `greco-romano` | `grecorromano` | 53 | review: merge |
| `invócalo` | `invocar` | 64 | review: merge |
| `luces` | `luz` | 61 | review: merge |
| `materail` | `material` | 61 | review: merge |
| `re-evaluación` | `reevaluación` | 56 | review: merge |
| `semi-abierta` | `semiabierto` | 56 | review: merge |
| `rapper` | `rapero` | 51 | review: merge |
| `contadno` | `contar` | 30 | review: merge |
| `micro-momento` | `micromomento` | 49 | review: merge |
| `otorrinos` | `otorrino` | 104 | review: merge |
| `negarl` | `negar` | 79 | review: merge |
| `riads` | `riad` | 36 | review: merge |
| `carrousel` | `carrusel` | 58 | review: merge |
| `guadalupana` | `guadalupano` | 46 | review: merge |
| `illegal` | `ilegal` | 63 | review: merge |
| `aah` | `ah` | 50 | review: merge |
| `auto-organizado` | `autoorganizado` | 35 | review: merge |
| `beta-glucano` | `betaglucano` | 55 | review: merge |
| `semi-acabado` | `semiacabado` | 47 | review: merge |
| `socio-sanitario` | `sociosanitario` | 49 | review: merge |
| `barbeque` | `barbacoa` | 59 | review: merge |
| `sacerdotessacerdote` | `sacerdote` | 64 | review: merge |
| `ciclocros` | `ciclocrós` | 44 | review: merge |
| `conéctese` | `conectarse` | 187 | review: merge |
| `diós` | `dios` | 55 | review: merge |
| `ultra-rápida` | `ultrarrápido` | 59 | review: merge |
| `avambrazos` | `avambrazo` | 56 | review: merge |
| `pre-ordenar` | `preordenar` | 52 | review: merge |
| `licenciatarios` | `licenciatario` | 44 | review: merge |
| `semi-preciosas` | `semiprecioso` | 61 | review: merge |
| `chil` | `chile` | 28 | review: merge |
| `judeo-cristiano` | `judeocristiano` | 52 | review: merge |
| `leerl` | `leer` | 29 | review: merge |
| `auto-observación` | `autoobservación` | 47 | review: merge |
| `poniéndol` | `poner` | 34 | review: merge |
| `pre-orden` | `preorden` | 53 | review: merge |
| `caloria` | `caloría` | 100 | review: merge |
| `no-violento` | `no violento` | 25 | review: merge |
| `tiempo-real` | `tiempo real` | 50 | review: merge |
| `emtricitabine` | `emtricitabina` | 64 | review: merge |
| `échalo` | `echar` | 99 | review: merge |
| `desapasionar` | `desapasionado` | 71 | review: merge |
| `meperidine` | `meperidina` | 76 | review: merge |
| `tambié` | `también` | 70 | review: merge |
| `cerrajeria` | `cerrajería` | 61 | review: merge |
| `botitas` | `bota` | 32 | review: merge |
| `harmonioso` | `armonioso` | 81 | review: merge |
| `rocíalo` | `rociar` | 69 | review: merge |
| `payé` | `payés` | 70 | review: merge |
| `anágena` | `anágeno` | 71 | review: merge |
| `viajá` | `viajar` | 64 | review: merge |
| `animistas` | `animista` | 54 | review: merge |
| `bollito` | `bollo` | 71 | review: merge |
| `fresquitas` | `fresco` | 57 | review: merge |
| `subnutridas` | `subnutrido` | 30 | review: merge |
| `comienze` | `comenzar` | 64 | review: merge |
| `encamar` | `encamado` | 75 | review: merge |
| `gordita` | `gordo` | 73 | review: merge |
| `introduciéndolo` | `introducir` | 37 | review: merge |
| `warfarin` | `warfarina` | 76 | review: merge |
| `boligrafos` | `bolígrafo` | 71 | review: merge |
| `conectándola` | `conectar` | 71 | review: merge |
| `pregrabadas` | `pregrabado` | 49 | review: merge |
| `adecua` | `adecuar` | 26 | review: merge |
| `flaccidez` | `flacidez` | 72 | review: merge |
| `polcar` | `polca` | 69 | review: merge |
| `produción` | `producción` | 66 | review: merge |
| `retroiluminadas` | `retroiluminado` | 53 | review: merge |
| `sáquele` | `sacar` | 72 | review: merge |
| `aprovechá` | `aprovechar` | 59 | review: merge |
| `estádio` | `estadio` | 66 | review: merge |
| `furgónes` | `furgón` | 94 | review: merge |
| `integrándolo` | `integrar` | 64 | review: merge |
| `pasamuro` | `pasamuros` | 69 | review: merge |
| `portacuchilla` | `portacuchillas` | 52 | review: merge |
| `aquellxs` | `aquel` | 73 | review: merge |
| `bioga` | `biogás` | 74 | review: merge |
| `implicita` | `implícito` | 60 | review: merge |
| `pañito` | `paño` | 71 | review: merge |
| `selecionar` | `seleccionar` | 61 | review: merge |
| `tiramisu` | `tiramisú` | 61 | review: merge |
| `ususario` | `usuario` | 62 | review: merge |
| `rápidez` | `rapidez` | 62 | review: merge |
| `desparecer` | `desaparecer` | 173 | review: merge |
| `lecha` | `leche` | 56 | review: merge |
| `osteopática` | `osteopático` | 27 | review: merge |
| `ruína` | `ruina` | 45 | review: merge |
| `industría` | `industria` | 57 | review: merge |
| `substraer` | `sustraer` | 64 | review: merge |
| `bautizándola` | `bautizar` | 66 | review: merge |
| `cormor` | `cormorán` | 29 | review: merge |
| `mímate` | `mimar` | 66 | review: merge |
| `nuetra` | `nuestro` | 51 | review: merge |
| `rumorar` | `rumorear` | 139 | review: merge |
| `trasuntar` | `trasunto` | 65 | review: merge |
| `vitrocerámicas` | `vitrocerámica` | 51 | review: merge |
| `geociencias` | `geociencia` | 120 | review: merge |
| `soltándolo` | `soltar` | 60 | review: merge |
| `taimar` | `taimado` | 57 | review: merge |
| `gánate` | `ganarse` | 74 | review: merge |
| `opci` | `opción` | 24 | review: merge |
| `translación` | `traslación` | 60 | review: merge |
| `álter` | `alter ego` | 65 | review: merge |
| `frequencia` | `frecuencia` | 54 | review: merge |
| `gobernancia` | `gobernanza` | 60 | review: merge |
| `acyclovir` | `aciclovir` | 63 | review: merge |
| `besitos` | `beso` | 42 | review: merge |
| `extrafuer` | `extrafuerte` | 52 | review: merge |
| `mezclándolo` | `mezclar` | 117 | review: merge |
| `artculo` | `artículo` | 49 | review: merge |
| `buggys` | `buggy` | 61 | review: merge |
| `contruido` | `construir` | 44 | review: merge |
| `esforzándote` | `esforzarse` | 50 | review: merge |
| `princípio` | `principio` | 59 | review: merge |
| `bivouac` | `vivac` | 47 | review: merge |
| `fideliza` | `fidelizar` | 28 | review: merge |
| `márgen` | `margen` | 49 | review: merge |
| `permean` | `permear` | 47 | review: merge |
| `smarttv` | `smart tv` | 59 | review: merge |
| `sosténgalo` | `sostener` | 57 | review: merge |
| `dulcer` | `dulcería` | 26 | review: merge |
| `lasreseñas` | `reseña` | 53 | review: merge |
| `previsualiza` | `previsualizar` | 25 | review: merge |
| `romanticas` | `romántico` | 69 | review: merge |
| `stilettos` | `stiletto` | 28 | review: merge |
| `suspención` | `suspensión` | 55 | review: merge |
| `averígualo` | `averiguar` | 55 | review: merge |
| `calientita` | `caliente` | 46 | review: merge |
| `examinarlas` | `examinar` | 41 | review: merge |
| `patchouli` | `pachulí` | 59 | review: merge |
| `suéltala` | `soltar` | 53 | review: merge |
| `anyo` | `año` | 61 | review: merge |
| `disenada` | `diseñar` | 58 | review: merge |
| `mesias` | `mesías` | 88 | review: merge |
| `rescribir` | `reescribir` | 51 | review: merge |
| `flúida` | `fluido` | 56 | review: merge |
| `parejita` | `pareja` | 51 | review: merge |
| `poltrón` | `poltrona` | 40 | review: merge |
| `sitioweb` | `sitio web` | 58 | review: merge |
| `estaci` | `estación` | 55 | review: merge |
| `pasandolo` | `pasar` | 52 | review: merge |
| `tomarlo` | `tomar` | 27 | review: merge |
| `bancarizados` | `bancarizado` | 57 | review: merge |
| `mezlador` | `mezclador` | 61 | review: merge |
| `aparencia` | `apariencia` | 52 | review: merge |
| `pequeo` | `pequeño` | 53 | review: merge |
| `resturante` | `restaurante` | 47 | review: merge |
| `automedicar` | `automedicarse` | 44 | review: merge |
| `ministr` | `ministrar` | 164 | review: merge |
| `terracotta` | `terracota` | 80 | review: merge |
| `concediéndol` | `conceder` | 71 | review: merge |
| `detengámono` | `detenerse` | 29 | review: merge |
| `geckos` | `gecko` | 27 | review: merge |
| `greco-católica` | `grecocatólico` | 54 | review: merge |
| `glucosamine` | `glucosamina` | 75 | review: merge |
| `geyser` | `géiser` | 65 | review: merge |
| `kaftan` | `caftán` | 62 | review: merge |
| `multi-cultural` | `multicultural` | 67 | review: merge |
| `regocijémono` | `regocijarse` | 33 | review: merge |
| `gujarati` | `guyaratí` | 64 | review: merge |
| `preguntándol` | `preguntar` | 97 | review: merge |
| `ruso-japonesa` | `ruso-japonés` | 77 | review: merge |
| `vestibl` | `vestible` | 58 | review: merge |
| `anti-vibración` | `antivibración` | 47 | review: merge |
| `proveerl` | `proveer` | 90 | review: merge |
| `socio-laboral` | `sociolaboral` | 57 | review: merge |
| `bifida` | `bífido` | 63 | review: merge |
| `comparta` | `compartir` | 38 | review: merge |
| `d-manosa` | `manosa` | 59 | review: merge |
| `nylón` | `nailon` | 70 | review: merge |
| `chaga` | `chagas` | 343 | review: merge |
| `restaure` | `restaurar` | 56 | review: merge |
| `art-deco` | `art déco` | 60 | review: merge |
| `avatara` | `avatar` | 49 | review: merge |
| `moissanite` | `moissanita` | 56 | review: merge |
| `todo-incluido` | `todo incluido` | 58 | review: merge |
| `auto-aprendizaje` | `autoaprendizaje` | 63 | review: merge |
| `eco-diseño` | `ecodiseño` | 60 | review: merge |
| `hotspots` | `hotspot` | 61 | review: merge |
| `terrino` | `terrina` | 53 | review: merge |
| `bungy` | `bungee` | 62 | review: merge |
| `l-leucina` | `leucina` | 58 | review: merge |
| `strip-tease` | `striptease` | 65 | review: merge |
| `anti-inmigración` | `antiinmigración` | 58 | review: merge |
| `arthritis` | `artritis` | 57 | review: merge |
| `despuésdespués` | `después` | 63 | review: merge |
| `eximirno` | `eximir` | 58 | review: merge |
| `hermanohermano` | `hermano` | 51 | review: merge |
| `proveyéndol` | `proveer` | 36 | review: merge |
| `pre-diabete` | `prediabetes` | 36 | review: merge |
| `público-privados` | `público-privado` | 58 | review: merge |
| `viruse` | `virus` | 82 | review: merge |
| `pinup` | `pin-up` | 55 | review: merge |
| `co-directora` | `codirector` | 43 | review: merge |
| `robarl` | `robar` | 38 | review: merge |
| `diabla` | `diablo` | 76 | review: merge |
| `minipimer` | `minipímer` | 54 | review: merge |
| `científico-tecnológica` | `científico-tecnológico` | 83 | review: merge |
| `horrocruxes` | `horrocrux` | 48 | review: merge |
| `karate-do` | `karate` | 49 | review: merge |
| `masterclasse` | `masterclass` | 29 | review: merge |
| `rishis` | `rishi` | 52 | review: merge |
| `subsidiarias` | `subsidiario` | 39 | review: merge |
| `anti-vaho` | `antivaho` | 45 | review: merge |
| `aportándol` | `aportar` | 46 | review: merge |
| `juntaos` | `juntarse` | 69 | review: merge |
| `anti-olor` | `antiolor` | 52 | review: merge |
| `bootcamps` | `bootcamp` | 38 | review: merge |
| `saciarno` | `saciarse` | 57 | review: merge |
| `srta` | `señorita` | 57 | review: merge |
| `analizamos` | `analizar` | 98 | review: merge |
| `azithromycin` | `azitromicina` | 57 | review: merge |
| `dirigirl` | `dirigir` | 46 | review: merge |
| `semi-esencial` | `semiesencial` | 50 | review: merge |
| `socio-ecológico` | `socioecológico` | 49 | review: merge |
| `sultano` | `sultán` | 59 | review: merge |
| `aromatase` | `aromatasa` | 66 | review: merge |
| `seguid` | `seguir` | 66 | review: merge |
| `lamprear` | `lamprea` | 90 | review: merge |
| `pings` | `ping-pong` | 63 | review: merge |
| `problemilla` | `problema` | 68 | review: merge |
| `notica` | `noticia` | 85 | review: merge |
| `raps` | `rap` | 69 | review: merge |
| `diskette` | `disquete` | 72 | review: merge |
| `hidraúlico` | `hidráulico` | 66 | review: merge |
| `farmaceútico` | `farmacéutico` | 69 | review: merge |
| `premontados` | `premontado` | 64 | review: merge |
| `excluídos` | `excluir` | 69 | review: merge |
| `ferreter` | `ferretería` | 53 | review: merge |
| `nubuc` | `nubuck` | 64 | review: merge |
| `tipis` | `tipi` | 27 | review: merge |
| `bebita` | `bebé` | 63 | review: merge |
| `distribuída` | `distribuir` | 59 | review: merge |
| `entronar` | `entorno` | 63 | review: merge |
| `estós` | `este` | 71 | review: merge |
| `numerico` | `numérico` | 36 | review: merge |
| `parasitado` | `parasitar` | 52 | review: merge |
| `prendido` | `prender` | 60 | review: merge |
| `llevadlo` | `llevar` | 78 | review: merge |
| `ponedlo` | `poner` | 75 | review: merge |
| `proxys` | `proxy` | 69 | review: merge |
| `parket` | `parqué` | 63 | review: merge |
| `ufanar` | `ufanarse` | 68 | review: merge |
| `entradas` | `entrada` | 73 | review: merge |
| `rickshaws` | `rickshaw` | 65 | review: merge |
| `transmitencia` | `transmitancia` | 70 | review: merge |
| `campanita` | `campana` | 67 | review: merge |
| `portorriqueño` | `puertorriqueño` | 71 | review: merge |
| `econtrar` | `encontrar` | 60 | review: merge |
| `lógicar` | `lógica` | 77 | review: merge |
| `reinvierten` | `reinvertir` | 61 | review: merge |
| `extrudado` | `extrudir` | 58 | review: merge |
| `ingerencia` | `injerencia` | 73 | review: merge |
| `neuquina` | `neuquino` | 66 | review: merge |
| `truquito` | `truco` | 61 | review: merge |
| `alcántar` | `alcántara` | 53 | review: merge |
| `cortita` | `corto` | 70 | review: merge |
| `sacándolo` | `sacar` | 38 | review: merge |
| `digitado` | `digitar` | 35 | review: merge |
| `fuéronse` | `irse` | 64 | review: merge |
| `muuuy` | `muy` | 55 | review: merge |
| `innovativa` | `innovador` | 68 | review: merge |
| `simpre` | `siempre` | 61 | review: merge |
| `abdominoplastía` | `abdominoplastia` | 63 | review: merge |
| `guárdese` | `guardarse` | 67 | review: merge |
| `nebulizada` | `nebulizar` | 42 | review: merge |
| `purito` | `puro` | 47 | review: merge |
| `heramienta` | `herramienta` | 73 | review: merge |
| `rivaroxaban` | `rivaroxabán` | 75 | review: merge |
| `yoe` | `yo` | 65 | review: merge |
| `harmónica` | `armónico` | 56 | review: merge |
| `isoniazid` | `isoniazida` | 63 | review: merge |
| `muchxs` | `mucho` | 61 | review: merge |
| `reestablecimiento` | `restablecimiento` | 64 | review: merge |
| `culés` | `culé` | 64 | review: merge |
| `encuentrar` | `encontrar` | 61 | review: merge |
| `jarciar` | `jarcia` | 47 | review: merge |
| `peguntar` | `preguntar` | 54 | review: merge |
| `pued` | `poder` | 49 | review: merge |
| `apropriadas` | `apropiado` | 55 | review: merge |
| `orginal` | `original` | 43 | review: merge |
| `preocupándote` | `preocuparse` | 52 | review: merge |
| `anticipándose` | `anticiparse` | 65 | review: merge |
| `desenchúfelo` | `desenchufar` | 58 | review: merge |
| `contácte` | `contactar` | 60 | review: merge |
| `encendiéndose` | `encenderse` | 65 | review: merge |
| `excluyéndose` | `excluir` | 45 | review: merge |
| `llevándola` | `llevar` | 25 | review: merge |
| `solter` | `soltería` | 34 | review: merge |
| `agítelo` | `agitar` | 45 | review: merge |
| `clorina` | `cloro` | 59 | review: merge |
| `familial` | `familiar` | 53 | review: merge |
| `gasífera` | `gasífero` | 29 | review: merge |
| `líbido` | `libido` | 61 | review: merge |
| `matémoslo` | `matar` | 47 | review: merge |
| `risita` | `risa` | 78 | review: merge |
| `chasís` | `chasis` | 66 | review: merge |
| `desestructurada` | `desestructurado` | 58 | review: merge |
| `tratativas` | `tratativa` | 64 | review: merge |
| `casette` | `casete` | 62 | review: merge |
| `expectacular` | `espectacular` | 54 | review: merge |
| `dósis` | `dosis` | 57 | review: merge |
| `senorita` | `señorita` | 52 | review: merge |
| `asanas` | `asana` | 318 | review: merge |
| `compatir` | `compartir` | 55 | review: merge |
| `mescla` | `mezcla` | 58 | review: merge |
| `subterranea` | `subterráneo` | 49 | review: merge |
| `distribuídas` | `distribuir` | 48 | review: merge |
| `drizar` | `driza` | 64 | review: merge |
| `semi-independiente` | `semiindependiente` | 73 | review: merge |
| `lecto-escritura` | `lectoescritura` | 78 | review: merge |
| `traves` | `través` | 59 | review: merge |
| `back-up` | `backup` | 63 | review: merge |
| `esforcémo` | `esforzarse` | 75 | review: merge |
| `pre-pagada` | `prepagado` | 67 | review: merge |
| `tai-chi` | `tai chi` | 68 | review: merge |
| `jacarando` | `jacaranda` | 55 | review: merge |
| `auto-suficiente` | `autosuficiente` | 40 | review: merge |
| `carbamazepine` | `carbamazepina` | 46 | review: merge |
| `co-organizado` | `coorganizar` | 58 | review: merge |
| `mugs` | `mug` | 74 | review: merge |
| `saciaro` | `saciar` | 60 | review: merge |
| `asignándol` | `asignar` | 49 | review: merge |
| `morbi-mortalidad` | `morbimortalidad` | 64 | review: merge |
| `atrapasueño` | `atrapasueños` | 48 | review: merge |
| `manipule` | `manipular` | 24 | review: merge |
| `pre-selección` | `preselección` | 60 | review: merge |
| `binador` | `binadora` | 55 | review: merge |
| `auto-descarga` | `autodescarga` | 55 | review: merge |
| `corruptibl` | `corruptible` | 61 | review: merge |
| `practique` | `practicar` | 64 | review: merge |
| `tenerl` | `tener` | 51 | review: merge |
| `dosimetr` | `dosimetría` | 30 | review: merge |
| `ofreciéndono` | `ofrecer` | 41 | review: merge |
| `aquiler` | `alquiler` | 60 | review: merge |
| `bonsáis` | `bonsái` | 46 | review: merge |
| `slim-fit` | `slim fit` | 47 | review: merge |
| `confirmaro` | `confirmar` | 31 | review: merge |
| `horas-hombre` | `hora hombre` | 60 | review: merge |
| `pre-requisito` | `prerrequisito` | 70 | review: merge |
| `seguís` | `seguir` | 53 | review: merge |
| `ex-novio` | `exnovio` | 38 | review: merge |
| `jejejeje` | `jeje` | 46 | review: merge |
| `reconfigur` | `reconfigurar` | 52 | review: merge |
| `sangria` | `sangría` | 53 | review: merge |
| `corregidos` | `corregir` | 56 | review: merge |
| `ex-compañero` | `excompañero` | 41 | review: merge |
| `fijémono` | `fijarse` | 53 | review: merge |
| `sub-sahariana` | `subsahariano` | 57 | review: merge |
| `olanzapine` | `olanzapina` | 61 | review: merge |
| `explíquel` | `explicar` | 42 | review: merge |
| `metrica` | `métrica` | 53 | review: merge |
| `nicotine` | `nicotina` | 50 | review: merge |
| `consecuenciales` | `consecuencial` | 32 | review: merge |
| `broccoli` | `brócoli` | 47 | review: merge |
| `aprenda` | `aprender` | 46 | review: merge |
| `pizarras` | `pizarra` | 93 | review: merge |
| `pre-filtro` | `prefiltro` | 59 | review: merge |
| `elevabl` | `elevable` | 49 | review: merge |
| `ex-director` | `exdirector` | 60 | review: merge |
| `post-doctoral` | `posdoctoral` | 40 | review: merge |
| `anti-cristo` | `anticristo` | 45 | review: merge |
| `co-autora` | `coautor` | 73 | review: merge |
| `ex-jugador` | `exjugador` | 48 | review: merge |
| `agítalo` | `agitar` | 65 | review: merge |
| `asechar` | `acechar` | 71 | review: merge |
| `intrucciones` | `instrucción` | 81 | review: merge |
| `neomycin` | `neomicina` | 66 | review: merge |
| `rugbi` | `rugby` | 67 | review: merge |
| `anímense` | `animarse` | 67 | review: merge |
| `jihadista` | `yihadista` | 30 | review: merge |
| `notifícame` | `notificar` | 65 | review: merge |
| `tomadle` | `tomar` | 76 | review: merge |
| `crímen` | `crimen` | 63 | review: merge |
| `doberman` | `dóberman` | 64 | review: merge |
| `críticar` | `crítica` | 77 | review: merge |
| `desgobernar` | `desgobierno` | 65 | review: merge |
| `liberándolo` | `liberar` | 37 | review: merge |
| `notifíquelo` | `notificar` | 78 | review: merge |
| `camita` | `cama` | 101 | review: merge |
| `empodere` | `empoderar` | 57 | review: merge |
| `creá` | `crear` | 68 | review: merge |
| `macero` | `macerar` | 64 | review: merge |
| `bloggera` | `bloguero` | 64 | review: merge |
| `búqueda` | `búsqueda` | 59 | review: merge |
| `chapuzar` | `chapuza` | 73 | review: merge |
| `extramuro` | `extramuros` | 76 | review: merge |
| `imprímalo` | `imprimir` | 60 | review: merge |
| `hazla` | `hacer` | 65 | review: merge |
| `preguntá` | `preguntar` | 64 | review: merge |
| `respingar` | `respingo` | 67 | review: merge |
| `centrándote` | `centrarse` | 56 | review: merge |
| `cocínelo` | `cocinar` | 72 | review: merge |
| `kerosene` | `queroseno` | 68 | review: merge |
| `pídanle` | `pedir` | 67 | review: merge |
| `dejadla` | `dejar` | 35 | review: merge |
| `estrategía` | `estrategia` | 60 | review: merge |
| `hiperlink` | `hipervínculo` | 66 | review: merge |
| `indentificar` | `identificar` | 65 | review: merge |
| `intesificado` | `intensificar` | 75 | review: merge |
| `tambin` | `también` | 64 | review: merge |
| `circumstancia` | `circunstancia` | 72 | review: merge |
| `aceptás` | `aceptar` | 87 | review: merge |
| `contadme` | `contar` | 62 | review: merge |
| `apliqúese` | `aplicar` | 56 | review: merge |
| `innovativas` | `innovador` | 57 | review: merge |
| `buenisima` | `bueno` | 52 | review: merge |
| `domotica` | `domótica` | 63 | review: merge |
| `imprímelo` | `imprimir` | 67 | review: merge |
| `perfomance` | `performance` | 65 | review: merge |
| `selecione` | `seleccionar` | 64 | review: merge |
| `taquigrafiar` | `taquigrafía` | 68 | review: merge |
| `configúralo` | `configurar` | 57 | review: merge |
| `línia` | `línea` | 59 | review: merge |
| `niñ` | `niño` | 61 | review: merge |
| `perdonadme` | `perdonar` | 60 | review: merge |
| `abuhardillados` | `abuhardillado` | 70 | review: merge |
| `omelet` | `omelette` | 63 | review: merge |
| `serums` | `sérum` | 59 | review: merge |
| `trás` | `tras` | 35 | review: merge |
| `apartir` | `a partir` | 64 | review: merge |
| `pingpong` | `ping-pong` | 55 | review: merge |
| `amigxs` | `amigo` | 64 | review: merge |
| `añádase` | `añadir` | 64 | review: merge |
| `concentrándote` | `concentrarse` | 59 | review: merge |
| `harpa` | `arpa` | 57 | review: merge |
| `naloxone` | `naloxona` | 52 | review: merge |
| `sumergiéndote` | `sumergirse` | 58 | review: merge |
| `acidular` | `acidulado` | 57 | review: merge |
| `cúanto` | `cuánto` | 62 | review: merge |
| `generalicia` | `generalicio` | 60 | review: merge |
| `rigida` | `rígido` | 55 | review: merge |
| `excursiónes` | `excursión` | 48 | review: merge |
| `gnocchi` | `ñoqui` | 69 | review: merge |
| `laissez` | `laissez faire` | 56 | review: merge |
| `prinicipal` | `principal` | 66 | review: merge |
| `antigüa` | `antiguo` | 43 | review: merge |
| `diviértanse` | `divertirse` | 56 | review: merge |
| `habitu` | `habitus` | 32 | review: merge |
| `ponys` | `poni` | 60 | review: merge |
| `surfeando` | `surfear` | 57 | review: merge |
| `adivasis` | `adivasi` | 65 | review: merge |
| `conexionar` | `conexionado` | 66 | review: merge |
| `deslízalo` | `deslizar` | 66 | review: merge |
| `jajajajaja` | `jaja` | 53 | review: merge |
| `nimbar` | `nimbo` | 48 | review: merge |
| `travéz` | `través` | 63 | review: merge |
| `achaparrar` | `achaparrado` | 52 | review: merge |
| `amitriptyline` | `amitriptilina` | 52 | review: merge |
| `ayúdalo` | `ayudar` | 190 | review: merge |
| `flashearla` | `flashear` | 54 | review: merge |
| `mufti` | `muftí` | 49 | review: merge |
| `téxtil` | `textil` | 65 | review: merge |
| `inmunocomprometidos` | `inmunocomprometido` | 57 | review: merge |
| `asícomo` | `así como` | 58 | review: merge |
| `extrano` | `extraño` | 57 | review: merge |
| `infórmacion` | `información` | 64 | review: merge |
| `noticas` | `noticia` | 36 | review: merge |
| `conocimento` | `conocimiento` | 60 | review: merge |
| `postprocesamiento` | `posprocesamiento` | 62 | review: merge |
| `dijó` | `decir` | 55 | review: merge |
| `hize` | `hacer` | 53 | review: merge |
| `roadtrip` | `road trip` | 54 | review: merge |
| `fútsal` | `futsal` | 44 | review: merge |
| `presxs` | `preso` | 44 | review: merge |
| `sudcoreano` | `surcoreano` | 45 | review: merge |
| `élla` | `ella` | 66 | review: merge |
| `boulevar` | `bulevar` | 48 | review: merge |
| `prohibidas` | `prohibido` | 88 | review: merge |
| `co-fundó` | `cofundar` | 67 | review: merge |
| `amonestaro` | `amonestar` | 43 | review: merge |
| `pre-test` | `pretest` | 63 | review: merge |
| `capris` | `capri` | 67 | review: merge |
| `sumak` | `sumak kawsay` | 76 | review: merge |
| `aplicarl` | `aplicar` | 38 | review: merge |
| `audio-guía` | `audioguía` | 59 | review: merge |
| `eco-turismo` | `ecoturismo` | 63 | review: merge |
| `haver` | `haber` | 70 | review: merge |
| `oxido` | `óxido` | 27 | review: merge |
| `semi-permanente` | `semipermanente` | 34 | review: merge |
| `sikhs` | `sij` | 64 | review: merge |
| `anti-falsificación` | `antifalsificación` | 26 | review: merge |
| `betamethasone` | `betametasona` | 52 | review: merge |
| `guiándono` | `guiar` | 52 | review: merge |
| `subwoofers` | `subwoofer` | 191 | review: merge |
| `autoelevadore` | `autoelevador` | 76 | review: merge |
| `reunío` | `reunirse` | 38 | review: merge |
| `sobreponerno` | `sobreponerse` | 32 | review: merge |
| `físico-química` | `fisicoquímico` | 152 | review: merge |
| `lasers` | `láser` | 37 | review: merge |
| `paranoid` | `paranoide` | 65 | review: merge |
| `anti-reflejo` | `antirreflejo` | 46 | review: merge |
| `outsiders` | `outsider` | 42 | review: merge |
| `wafl` | `wafle` | 71 | review: merge |
| `caracter` | `carácter` | 68 | review: merge |
| `escritos` | `escrito` | 43 | review: merge |
| `cryolipolysis` | `criolipólisis` | 60 | review: merge |
| `urbanizaciones` | `urbanización` | 56 | review: merge |
| `agar-agar` | `agar` | 58 | review: merge |
| `furosemide` | `furosemida` | 68 | review: merge |
| `nacional-socialista` | `nacionalsocialista` | 63 | review: merge |
| `auto-reflexión` | `autorreflexión` | 57 | review: merge |
| `common-rail` | `common rail` | 50 | review: merge |
| `triple-doble` | `triple doble` | 63 | review: merge |
| `co-líder` | `colíder` | 57 | review: merge |
| `gobernancía` | `gobernanza` | 65 | review: merge |
| `ordenándol` | `ordenar` | 27 | review: merge |
| `vá` | `ir` | 58 | review: merge |
| `humillaos` | `humillarse` | 66 | review: merge |
| `ex-esposa` | `exesposo` | 58 | review: merge |
| `multi-dimensional` | `multidimensional` | 43 | review: merge |
| `snorkling` | `esnórquel` | 56 | review: merge |
| `todo-terreno` | `todoterreno` | 47 | review: merge |
| `tenedur` | `teneduría` | 76 | review: merge |
| `cerveceria` | `cervecería` | 35 | review: merge |
| `fuel-oil` | `fueloil` | 50 | review: merge |
| `semi-automáticas` | `semiautomático` | 54 | review: merge |
| `acolchada` | `acolchado` | 55 | review: merge |
| `econometr` | `econometría` | 64 | review: merge |
| `grababl` | `grabable` | 40 | review: merge |
| `luthiers` | `luthier` | 74 | review: merge |
| `notificarl` | `notificar` | 38 | review: merge |
| `queen-size` | `queen size` | 52 | review: merge |
| `pre-adolescentes` | `preadolescente` | 36 | review: merge |
| `semi-sótano` | `semisótano` | 28 | review: merge |
| `sugerirl` | `sugerir` | 32 | review: merge |
| `habiéndol` | `haber` | 66 | review: merge |
| `n-hexano` | `hexano` | 51 | review: merge |
| `antillana` | `antillano` | 44 | review: merge |
| `glicosilada` | `glicosilado` | 73 | review: merge |
| `infographic` | `infografía` | 73 | review: merge |
| `añádale` | `añadir` | 66 | review: merge |
| `castellers` | `casteller` | 45 | review: merge |
| `extrañas` | `extraño` | 47 | review: merge |
| `justica` | `justicia` | 68 | review: merge |
| `sútil` | `sutil` | 82 | review: merge |
| `insértelo` | `insertar` | 57 | review: merge |
| `soriasis` | `psoriasis` | 62 | review: merge |
| `bahiana` | `bahiano` | 25 | review: merge |
| `bitumen` | `betún` | 69 | review: merge |
| `fanes` | `fan` | 27 | review: merge |
| `revuélvelo` | `revolver` | 83 | review: merge |
| `súmale` | `sumar` | 71 | review: merge |
| `devolverse` | `devolver` | 2,783 | review: merge |
| `guiándote` | `guiar` | 55 | review: merge |
| `econtraremos` | `encontrar` | 66 | review: merge |
| `exáctamente` | `exactamente` | 77 | review: merge |
| `metronidazole` | `metronidazol` | 69 | review: merge |
| `reglón` | `renglón` | 75 | review: merge |
| `cester` | `cestería` | 136 | review: merge |
| `poblana` | `poblano` | 37 | review: merge |
| `inovador` | `innovador` | 85 | review: merge |
| `cabriolar` | `cabriola` | 68 | review: merge |
| `construídos` | `construido` | 131 | review: merge |
| `empezé` | `empezar` | 83 | review: merge |
| `huzí` | `hutí` | 58 | review: merge |
| `bisuter` | `bisutería` | 391 | review: merge |
| `garífunas` | `garífuna` | 111 | review: merge |
| `inalambrica` | `inalámbrico` | 67 | review: merge |
| `resistiéndose` | `resistirse` | 56 | review: merge |
| `acrítica` | `acrítico` | 29 | review: merge |
| `añadiéndose` | `añadirse` | 66 | review: merge |
| `previsualice` | `previsualizar` | 71 | review: merge |
| `salté` | `saltar` | 58 | review: merge |
| `insértela` | `insertar` | 53 | review: merge |
| `propositiva` | `propositivo` | 42 | review: merge |
| `vistir` | `vista` | 281 | review: merge |
| `configúrelo` | `configurar` | 74 | review: merge |
| `muel` | `muelle` | 118 | review: merge |
| `vídeojuego` | `videojuego` | 64 | review: merge |
| `yogis` | `yogui` | 64 | review: merge |
| `aventúrese` | `aventurarse` | 101 | review: merge |
| `contínuo` | `continuo` | 59 | review: merge |
| `esperiencia` | `experiencia` | 58 | review: merge |
| `pantie` | `panti` | 76 | review: merge |
| `edif` | `edificio` | 57 | review: merge |
| `miconazole` | `miconazol` | 70 | review: merge |
| `preprints` | `preprint` | 60 | review: merge |
| `resilencia` | `resiliencia` | 69 | review: merge |
| `snorkelling` | `snorkel` | 64 | review: merge |
| `tráder` | `trader` | 71 | review: merge |
| `ketoconazole` | `ketoconazol` | 62 | review: merge |
| `ultradelgada` | `ultradelgado` | 57 | review: merge |
| `clorpirifo` | `clorpirifós` | 68 | review: merge |
| `desague` | `desagüe` | 45 | review: merge |
| `notifíqueme` | `notificar` | 65 | review: merge |
| `potenciadora` | `potenciador` | 28 | review: merge |
| `aplicaciónes` | `aplicación` | 58 | review: merge |
| `azúl` | `azul` | 53 | review: merge |
| `briza` | `brisa` | 55 | review: merge |
| `enrutaremos` | `enrutar` | 64 | review: merge |
| `incio` | `inicio` | 53 | review: merge |
| `terapeutico` | `terapéutico` | 59 | review: merge |
| `chondroitin` | `condroitina` | 61 | review: merge |
| `cualquer` | `cualquier` | 54 | review: merge |
| `díganle` | `decir` | 129 | review: merge |
| `rocíe` | `rociar` | 278 | review: merge |
| `nanomaterials` | `nanomaterial` | 55 | review: merge |
| `resi` | `residencia` | 70 | review: merge |
| `seleccíon` | `selección` | 54 | review: merge |
| `deslizándola` | `deslizar` | 49 | review: merge |
| `dotándolo` | `dotar` | 93 | review: merge |
| `loratadine` | `loratadina` | 61 | review: merge |
| `decóralo` | `decorar` | 54 | review: merge |
| `eliga` | `elegir` | 55 | review: merge |
| `expidir` | `expedir` | 60 | review: merge |
| `pobrecita` | `pobre` | 53 | review: merge |
| `yedra` | `hiedra` | 56 | review: merge |
| `entrá` | `entrar` | 59 | review: merge |
| `haciéndo` | `hacer` | 298 | review: merge |
| `malwar` | `malware` | 107 | review: merge |
| `mesothelioma` | `mesotelioma` | 68 | review: merge |
| `chauvinismo` | `chovinismo` | 61 | review: merge |
| `adoloridas` | `adolorido` | 49 | review: merge |
| `antimicrobial` | `antimicrobiano` | 43 | review: merge |
| `cuelga` | `colgar` | 59 | review: merge |
| `hipospadia` | `hipospadias` | 71 | review: merge |
| `revuélvela` | `revolver` | 59 | review: merge |
| `ínglés` | `inglés` | 61 | review: merge |
| `báñese` | `bañarse` | 49 | review: merge |
| `carnita` | `carnitas` | 56 | review: merge |
| `licue` | `licuar` | 43 | review: merge |
| `sinte` | `sintetizador` | 59 | review: merge |
| `bármanes` | `bárman` | 61 | review: merge |
| `diam` | `diámetro` | 51 | review: merge |
| `hacedla` | `hacer` | 52 | review: merge |
| `mientra` | `mientras` | 54 | review: merge |
| `oscarizada` | `oscarizado` | 49 | review: merge |
| `sujételo` | `sujetar` | 63 | review: merge |
| `traquear` | `tráquea` | 65 | review: merge |
| `videoar` | `videoarte` | 82 | review: merge |
| `amplis` | `amplificador` | 51 | review: merge |
| `deacuerdo` | `de acuerdo` | 59 | review: merge |
| `fluoroscopía` | `fluoroscopia` | 55 | review: merge |
| `penicillin` | `penicilina` | 46 | review: merge |
| `suitte` | `suite` | 61 | review: merge |
| `apriscar` | `aprisco` | 63 | review: merge |
| `contínuas` | `continuo` | 55 | review: merge |
| `definiéndose` | `definir` | 46 | review: merge |
| `diseñ` | `diseño` | 45 | review: merge |
| `glucosilada` | `glucosilado` | 49 | review: merge |
| `incluímos` | `incluir` | 156 | review: merge |
| `involúcrese` | `involucrarse` | 62 | review: merge |
| `mountainbike` | `mountain bike` | 51 | review: merge |
| `protable` | `portátil` | 49 | review: merge |
| `maldíceme` | `maldecir` | 50 | review: merge |
| `melatonin` | `melatonina` | 86 | review: merge |
| `ruedecita` | `rueda` | 59 | review: merge |
| `co-financiado` | `cofinanciar` | 45 | review: merge |
| `borax` | `bórax` | 49 | review: merge |
| `ex-empleado` | `exempleado` | 34 | review: merge |
| `lookbooks` | `lookbook` | 25 | review: merge |
| `bigdata` | `big data` | 51 | review: merge |
| `in-company` | `in company` | 62 | review: merge |
| `auto-proclamado` | `autoproclamado` | 25 | review: merge |
| `filisteosfilisteo` | `filisteo` | 49 | review: merge |
| `go-kart` | `kart` | 51 | review: merge |
| `martingale` | `martingala` | 42 | review: merge |
| `pre-incas` | `preinca` | 44 | review: merge |
| `explícal` | `explicar` | 45 | review: merge |
| `re-elección` | `reelección` | 37 | review: merge |
| `thermos` | `termo` | 49 | review: merge |
| `exigiéndol` | `exigir` | 41 | review: merge |
| `médico-quirúrgica` | `médico-quirúrgico` | 91 | review: merge |
| `anti-deslizante` | `antideslizante` | 33 | review: merge |
| `co-estrella` | `coestrella` | 33 | review: merge |
| `ex-post` | `ex post` | 55 | review: merge |
| `brochur` | `brochure` | 49 | review: merge |
| `clematis` | `clemátide` | 49 | review: merge |
| `contra-ángulo` | `contraángulo` | 29 | review: merge |
| `posicionándono` | `posicionarse` | 35 | review: merge |
| `anti-gay` | `antigay` | 52 | review: merge |
| `pro-activa` | `proactivo` | 42 | review: merge |
| `servío` | `servirse` | 52 | review: merge |
| `aplicá` | `aplicar` | 46 | review: merge |
| `cobertero` | `cobertera` | 44 | review: merge |
| `extraibl` | `extraíble` | 38 | review: merge |
| `leukemia` | `leucemia` | 46 | review: merge |
| `descárgalo` | `descargar` | 421 | review: merge |
| `excederá` | `exceder` | 31 | review: merge |
| `reyesrey` | `rey` | 47 | review: merge |
| `room-service` | `room service` | 38 | review: merge |
| `súper-tierra` | `supertierra` | 37 | review: merge |
| `druid` | `druida` | 45 | review: merge |
| `reyno` | `reino` | 53 | review: merge |
| `viértela` | `verter` | 48 | review: merge |
| `ajuarar` | `ajuar` | 57 | review: merge |
| `animarle` | `animar` | 107 | review: merge |
| `biblicas` | `bíblico` | 51 | review: merge |
| `correciones` | `corrección` | 56 | review: merge |
| `cumunidad` | `comunidad` | 54 | review: merge |
| `huequito` | `hueco` | 51 | review: merge |
| `lense` | `lente` | 44 | review: merge |
| `yazidis` | `yazidí` | 46 | review: merge |
| `ratona` | `ratón` | 51 | review: merge |
| `seguiriya` | `siguiriya` | 62 | review: merge |
| `habiéndolo` | `haber` | 221 | review: merge |
| `ketorolac` | `ketorolaco` | 48 | review: merge |
| `listando` | `listar` | 78 | review: merge |
| `milenials` | `milenial` | 50 | review: merge |
| `twitteó` | `tuitear` | 55 | review: merge |
| `bebito` | `bebé` | 54 | review: merge |
| `dirigío` | `dirigirse` | 25 | review: merge |
| `estatica` | `estático` | 49 | review: merge |
| `habilítelo` | `habilitar` | 54 | review: merge |
| `precortadas` | `precortado` | 43 | review: merge |
| `sáquela` | `sacar` | 62 | review: merge |
| `cigarillo` | `cigarrillo` | 62 | review: merge |
| `dadlo` | `dar` | 55 | review: merge |
| `desagradecer` | `desagradecido` | 51 | review: merge |
| `flúido` | `fluido` | 54 | review: merge |
| `imporante` | `importante` | 51 | review: merge |
| `millenial` | `milenial` | 46 | review: merge |
| `moussaka` | `musaca` | 43 | review: merge |
| `pensá` | `pensar` | 38 | review: merge |
| `párkings` | `parking` | 41 | review: merge |
| `sobrescriba` | `sobrescribir` | 44 | review: merge |
| `sérums` | `sérum` | 57 | review: merge |
| `candelita` | `candela` | 67 | review: merge |
| `hacédmelo` | `hacer` | 51 | review: merge |
| `intracitoplasmática` | `intracitoplasmático` | 61 | review: merge |
| `perdónenme` | `perdonar` | 48 | review: merge |
| `precortada` | `precortado` | 57 | review: merge |
| `rosacea` | `rosácea` | 51 | review: merge |
| `transplantado` | `trasplantado` | 37 | review: merge |
| `disenter` | `disentería` | 66 | review: merge |
| `satisfación` | `satisfacción` | 56 | review: merge |
| `aproximádamente` | `aproximadamente` | 53 | review: merge |
| `cianobacterias` | `cianobacteria` | 49 | review: merge |
| `edifício` | `edificio` | 42 | review: merge |
| `frótela` | `frotar` | 50 | review: merge |
| `ministre` | `ministrar` | 27 | review: merge |
| `intrínsicamente` | `intrínsecamente` | 63 | review: merge |
| `trolleys` | `trolley` | 57 | review: merge |
| `afgani` | `afgano` | 53 | review: merge |
| `autoproclamada` | `autoproclamado` | 41 | review: merge |
| `cilíndro` | `cilindro` | 48 | review: merge |
| `emparrar` | `emparrado` | 54 | review: merge |
| `mueso` | `museo` | 43 | review: merge |
| `xylitol` | `xilitol` | 46 | review: merge |
| `abstente` | `abstenerse` | 54 | review: merge |
| `consúmate` | `consumir` | 44 | review: merge |
| `escofinar` | `escofina` | 44 | review: merge |
| `frótate` | `frotarse` | 48 | review: merge |
| `informaci` | `información` | 47 | review: merge |
| `santifícalo` | `santificar` | 48 | review: merge |
| `suavecito` | `suave` | 49 | review: merge |
| `tené` | `tener` | 130 | review: merge |
| `yanki` | `yanqui` | 55 | review: merge |
| `identificarlo` | `identificar` | 56 | review: merge |
| `influente` | `influyente` | 41 | review: merge |
| `proponiéndole` | `proponer` | 54 | review: merge |
| `tene` | `tener` | 37 | review: merge |
| `traslocación` | `translocación` | 56 | review: merge |
| `télefono` | `teléfono` | 52 | review: merge |
| `vols` | `volumen` | 38 | review: merge |
| `garam` | `garam masala` | 54 | review: merge |
| `arquita` | `arca` | 40 | review: merge |
| `acoplabl` | `acoplable` | 57 | review: merge |
| `afro-descendiente` | `afrodescendiente` | 38 | review: merge |
| `ex-ministro` | `exministro` | 42 | review: merge |
| `costes` | `coste` | 42 | review: merge |
| `falcifor` | `falciforme` | 159 | review: merge |
| `bussiness` | `business` | 41 | review: merge |
| `ecowas` | `cedeao` | 53 | review: merge |
| `semi-industrial` | `semiindustrial` | 38 | review: merge |
| `ultra-lujo` | `ultralujo` | 52 | review: merge |
| `enemigosenemigo` | `enemigo` | 46 | review: merge |
| `puffs` | `puf` | 25 | review: merge |
| `social-demócrata` | `socialdemócrata` | 48 | review: merge |
| `log-in` | `login` | 44 | review: merge |
| `medio-ambiental` | `medioambiental` | 51 | review: merge |
| `notificándono` | `notificar` | 42 | review: merge |
| `pro-democracia` | `prodemocracia` | 48 | review: merge |
| `purificaos` | `purificar` | 46 | review: merge |
| `ex-testigo` | `extestigo` | 42 | review: merge |
| `inhala` | `inhalar` | 121 | review: merge |
| `re-crear` | `recrear` | 53 | review: merge |
| `brujita` | `bruja` | 42 | review: merge |
| `agrícolo` | `agrícola` | 56 | review: merge |
| `creperie` | `crepería` | 42 | review: merge |
| `fuegofuego` | `fuego` | 51 | review: merge |
| `multi-tarea` | `multitarea` | 30 | review: merge |
| `devolviéndol` | `devolver` | 30 | review: merge |
| `hipodermi` | `hipodermis` | 42 | review: merge |
| `háblal` | `hablar` | 43 | review: merge |
| `pre-aprobado` | `preaprobado` | 49 | review: merge |
| `desiertodesierto` | `desierto` | 47 | review: merge |
| `montabl` | `montable` | 49 | review: merge |
| `norte-oeste` | `noroeste` | 42 | review: merge |
| `palabrapalabra` | `palabra` | 47 | review: merge |
| `recuérdel` | `recordar` | 27 | review: merge |
| `tfno` | `teléfono` | 38 | review: merge |
| `táctiles` | `táctil` | 53 | review: merge |
| `ayto` | `ayuntamiento` | 36 | review: merge |
| `portamoneda` | `portamonedas` | 65 | review: merge |
| `reconfigurabl` | `reconfigurable` | 43 | review: merge |
| `shilling` | `chelín` | 42 | review: merge |
| `socio-demográfico` | `sociodemográfico` | 54 | review: merge |
| `golems` | `gólem` | 52 | review: merge |
| `palabrer` | `palabrería` | 127 | review: merge |
| `ponedla` | `poner` | 38 | review: merge |
| `sirgar` | `sirga` | 59 | review: merge |
| `asómate` | `asomarse` | 62 | review: merge |
| `dijo` | `decir` | 173 | review: merge |
| `ebanister` | `ebanistería` | 86 | review: merge |
| `epinephrine` | `epinefrina` | 50 | review: merge |
| `moais` | `moai` | 25 | review: merge |
| `mágia` | `magia` | 53 | review: merge |
| `absorve` | `absorber` | 50 | review: merge |
| `feminina` | `femenino` | 44 | review: merge |
| `mantenme` | `mantener` | 53 | review: merge |
| `permítaseme` | `permitir` | 52 | review: merge |
| `respondedme` | `responder` | 54 | review: merge |
| `antirresbaladiza` | `antirresbaladizo` | 53 | review: merge |
| `habitacione` | `habitación` | 51 | review: merge |
| `asígnele` | `asignar` | 53 | review: merge |
| `enfríar` | `enfriar` | 53 | review: merge |
| `hiperrealistas` | `hiperrealista` | 38 | review: merge |
| `ruter` | `router` | 62 | review: merge |
| `sumergiéndolo` | `sumergir` | 31 | review: merge |
| `banera` | `bañera` | 42 | review: merge |
| `moldeadora` | `moldeador` | 68 | review: merge |
| `tangara` | `tángara` | 42 | review: merge |
| `acesorio` | `accesorio` | 48 | review: merge |
| `gengibre` | `jengibre` | 42 | review: merge |
| `goulash` | `gulash` | 42 | review: merge |
| `leit` | `leitmotiv` | 56 | review: merge |
| `alrrededor` | `alrededor` | 57 | review: merge |
| `harálo` | `hacer` | 31 | review: merge |
| `insisto` | `insistir` | 52 | review: merge |
| `ropita` | `ropa` | 104 | review: merge |
| `substracción` | `sustracción` | 46 | review: merge |
| `disponte` | `disponerse` | 56 | review: merge |
| `entonce` | `entonces` | 49 | review: merge |
| `immediatamente` | `inmediatamente` | 50 | review: merge |
| `interpretarlo` | `interpretar` | 43 | review: merge |
| `jajaj` | `jaja` | 52 | review: merge |
| `malísima` | `malo` | 54 | review: merge |
| `robusteza` | `robustez` | 43 | review: merge |
| `tomadlo` | `tomar` | 42 | review: merge |
| `decidlo` | `decir` | 51 | review: merge |
| `empezá` | `empezar` | 50 | review: merge |
| `idish` | `yidis` | 55 | review: merge |
| `mútua` | `mutua` | 51 | review: merge |
| `nigún` | `ningún` | 47 | review: merge |
| `província` | `provincia` | 30 | review: merge |
| `coneccion` | `conexión` | 42 | review: merge |
| `horita` | `hora` | 51 | review: merge |
| `ranitidine` | `ranitidina` | 50 | review: merge |
| `antitetánica` | `antitetánico` | 49 | review: merge |
| `incomodo` | `incómodo` | 40 | review: merge |
| `superfice` | `superficie` | 43 | review: merge |
| `arrepentiras` | `arrepentirse` | 49 | review: merge |
| `communidad` | `comunidad` | 46 | review: merge |
| `desestructurados` | `desestructurado` | 44 | review: merge |
| `escuchándola` | `escuchar` | 33 | review: merge |
| `mensajito` | `mensaje` | 47 | review: merge |
| `nootropic` | `nootrópico` | 44 | review: merge |
| `stablecoins` | `stablecoin` | 50 | review: merge |
| `tantísima` | `tanto` | 49 | review: merge |
| `atrápame` | `atrapar` | 49 | review: merge |
| `eco-eficiencia` | `ecoeficiencia` | 53 | review: merge |
| `laminada` | `laminado` | 38 | review: merge |
| `anti-colisión` | `anticolisión` | 47 | review: merge |
| `comprometámono` | `comprometerse` | 53 | review: merge |
| `covariabl` | `covariable` | 57 | review: merge |
| `euro-mediterránea` | `euromediterráneo` | 53 | review: merge |
| `mandal` | `mandala` | 69 | review: merge |
| `terrazzo` | `terrazo` | 52 | review: merge |
| `pcia` | `provincia` | 43 | review: merge |
| `racquetball` | `raquetbol` | 50 | review: merge |
| `rhesu` | `rhesus` | 33 | review: merge |
| `juré` | `jurar` | 46 | review: merge |
| `polihidramnio` | `polihidramnios` | 59 | review: merge |
| `vaisnavas` | `vaisnava` | 34 | review: merge |
| `aplicacisn` | `aplicación` | 53 | review: merge |
| `insulino-dependiente` | `insulinodependiente` | 40 | review: merge |
| `portacoche` | `portacoches` | 51 | review: merge |
| `multi-efecto` | `multiefecto` | 29 | review: merge |
| `adaptor` | `adaptador` | 37 | review: merge |
| `pólvor` | `pólvora` | 671 | review: merge |
| `co-organizador` | `coorganizador` | 35 | review: merge |
| `re-diseño` | `rediseño` | 51 | review: merge |
| `vitro-cerámica` | `vitrocerámica` | 56 | review: merge |
| `cefixime` | `cefixima` | 36 | review: merge |
| `ganarl` | `ganar` | 47 | review: merge |
| `ginko` | `ginkgo` | 46 | review: merge |
| `auto-suficiencia` | `autosuficiencia` | 45 | review: merge |
| `beta-bloqueante` | `betabloqueante` | 35 | review: merge |
| `chipotl` | `chipotle` | 51 | review: merge |
| `indicándono` | `indicar` | 137 | review: merge |
| `plexi` | `plexiglás` | 44 | review: merge |
| `disfruté` | `disfrutar` | 32 | review: merge |
| `fabulosas` | `fabuloso` | 61 | review: merge |
| `galimatía` | `galimatías` | 45 | review: merge |
| `metoclopramide` | `metoclopramida` | 48 | review: merge |
| `transceiver` | `transceptor` | 48 | review: merge |
| `agnus` | `agnus dei` | 44 | review: merge |
| `concédeno` | `conceder` | 90 | review: merge |
| `eco-eficiente` | `ecoeficiente` | 70 | review: merge |
| `formaciónformación` | `formación` | 48 | review: merge |
| `jute` | `yute` | 49 | review: merge |
| `vice-versa` | `viceversa` | 52 | review: merge |
| `claúsula` | `cláusula` | 56 | review: merge |
| `enviadme` | `enviar` | 53 | review: merge |
| `gorditas` | `gordo` | 30 | review: merge |
| `voluntarixs` | `voluntario` | 49 | review: merge |
| `creisteis` | `creer` | 55 | review: merge |
| `cubicar` | `cúbico` | 50 | review: merge |
| `ninis` | `nini` | 56 | review: merge |
| `añadiéndolo` | `añadir` | 51 | review: merge |
| `escán` | `escáner` | 53 | review: merge |
| `fluída` | `fluido` | 57 | review: merge |
| `hechicer` | `hechicería` | 180 | review: merge |
| `kasba` | `casba` | 54 | review: merge |
| `nocáut` | `nocaut` | 69 | review: merge |
| `parapanamericanos` | `parapanamericano` | 25 | review: merge |
| `péguela` | `pegar` | 51 | review: merge |
| `telefonos` | `teléfono` | 27 | review: merge |
| `acompañándo` | `acompañar` | 174 | review: merge |
| `albúm` | `álbum` | 44 | review: merge |
| `levothyroxine` | `levotiroxina` | 52 | review: merge |
| `muuuuy` | `muy` | 53 | review: merge |
| `recojer` | `recoger` | 44 | review: merge |
| `amurar` | `amura` | 43 | review: merge |
| `antropomorfa` | `antropomorfo` | 48 | review: merge |
| `despídase` | `despedirse` | 52 | review: merge |
| `disminuído` | `disminuir` | 45 | review: merge |
| `especialemente` | `especialmente` | 57 | review: merge |
| `meciéndose` | `mecerse` | 77 | review: merge |
| `sobrescriban` | `sobrescribir` | 46 | review: merge |
| `juntxs` | `junto` | 52 | review: merge |
| `rodiada` | `rodiado` | 51 | review: merge |
| `sorbito` | `sorbo` | 35 | review: merge |
| `trabajito` | `trabajo` | 45 | review: merge |
| `cannabinoid` | `cannabinoide` | 1,348 | review: merge |
| `envuélvalo` | `envolver` | 49 | review: merge |
| `proporcionás` | `proporcionar` | 50 | review: merge |
| `bástate` | `bastar` | 51 | review: merge |
| `estatinas` | `estatina` | 47 | review: merge |
| `hileradores` | `hilerador` | 57 | review: merge |
| `independente` | `independiente` | 47 | review: merge |
| `pisci` | `piscis` | 101 | review: merge |
| `recoje` | `recoger` | 44 | review: merge |
| `examínese` | `examinarse` | 51 | review: merge |
| `legrar` | `legrado` | 53 | review: merge |
| `microempresaria` | `microempresario` | 38 | review: merge |
| `premezclados` | `premezclado` | 38 | review: merge |
| `redilar` | `redil` | 50 | review: merge |
| `consiéntase` | `consentirse` | 57 | review: merge |
| `familar` | `familiar` | 49 | review: merge |
| `fuéle` | `ser` | 48 | review: merge |
| `guardándola` | `guardar` | 50 | review: merge |
| `odontologicas` | `odontológico` | 41 | review: merge |
| `quarterbacks` | `quarterback` | 58 | review: merge |
| `redireccione` | `redireccionar` | 45 | review: merge |
| `teatralizada` | `teatralizado` | 43 | review: merge |
| `arrastrándola` | `arrastrar` | 60 | review: merge |
| `brevísima` | `breve` | 45 | review: merge |
| `clarithromycin` | `claritromicina` | 50 | review: merge |
| `hornéalo` | `hornear` | 62 | review: merge |
| `lindísima` | `lindo` | 54 | review: merge |
| `mismísimas` | `mismo` | 42 | review: merge |
| `pecanas` | `pecana` | 46 | review: merge |
| `socórreme` | `socorrer` | 46 | review: merge |
| `tranferencia` | `transferencia` | 45 | review: merge |
| `zurriagar` | `zurriago` | 50 | review: merge |
| `competividad` | `competitividad` | 43 | review: merge |
| `disenados` | `diseñar` | 51 | review: merge |
| `eletrónico` | `electrónico` | 52 | review: merge |
| `preguntadle` | `preguntar` | 47 | review: merge |
| `semillita` | `semilla` | 45 | review: merge |
| `viajecito` | `viaje` | 43 | review: merge |
| `alcanze` | `alcance` | 45 | review: merge |
| `canillero` | `canillera` | 38 | review: merge |
| `enjuáguela` | `enjuagar` | 55 | review: merge |
| `fakes` | `fake` | 39 | review: merge |
| `foodies` | `foodie` | 56 | review: merge |
| `relájense` | `relajarse` | 50 | review: merge |
| `sonografico` | `sonográfico` | 40 | review: merge |
| `antiquísimos` | `antiguo` | 36 | review: merge |
| `calefación` | `calefacción` | 48 | review: merge |
| `elíxir` | `elixir` | 52 | review: merge |
| `excusión` | `excursión` | 42 | review: merge |
| `hipsters` | `hipster` | 104 | review: merge |
| `montadora` | `montador` | 50 | review: merge |
| `mquina` | `máquina` | 56 | review: merge |
| `quántum` | `quantum` | 39 | review: merge |
| `sustituído` | `sustituir` | 41 | review: merge |
| `alquien` | `alguien` | 40 | review: merge |
| `bikiní` | `bikini` | 50 | review: merge |
| `comentário` | `comentario` | 36 | review: merge |
| `confie` | `confiar` | 58 | review: merge |
| `chollos` | `chollo` | 56 | review: merge |
| `negro-jack` | `blackjack` | 56 | review: merge |
| `yin-yang` | `yin yang` | 52 | review: merge |
| `auto-destrucción` | `autodestrucción` | 53 | review: merge |
| `co-creativo` | `cocreativo` | 56 | review: merge |
| `pre-inca` | `preinca` | 62 | review: merge |
| `au-pair` | `au pair` | 50 | review: merge |
| `dracaena` | `drácena` | 51 | review: merge |
| `físico-deportiva` | `físico-deportivo` | 51 | review: merge |
| `opec` | `opep` | 47 | review: merge |
| `polder` | `pólder` | 44 | review: merge |
| `triangulo` | `triángulo` | 74 | review: merge |
| `acordándono` | `acordarse` | 40 | review: merge |
| `valkiria` | `valquiria` | 52 | review: merge |
| `orooro` | `oro` | 51 | review: merge |
| `mini-mercado` | `minimercado` | 26 | review: merge |
| `pickl` | `pickles` | 70 | review: merge |
| `pro-vitamina` | `provitamina` | 49 | review: merge |
| `proponerl` | `proponer` | 26 | review: merge |
| `medio-ambiente` | `medio ambiente` | 48 | review: merge |
| `socio-demográficas` | `sociodemográfico` | 44 | review: merge |
| `sub-nacional` | `subnacional` | 70 | review: merge |
| `anti-choque` | `antichoque` | 37 | review: merge |
| `casbah` | `casba` | 47 | review: merge |
| `cubano-americana` | `cubanoamericano` | 43 | review: merge |
| `inumerabl` | `innumerable` | 43 | review: merge |
| `respondióle` | `responder` | 61 | review: merge |
| `anti-lavado` | `antilavado` | 44 | review: merge |
| `chitosan` | `quitosano` | 40 | review: merge |
| `go-karts` | `kart` | 45 | review: merge |
| `infaltabl` | `infaltable` | 46 | review: merge |
| `jet-set` | `jet set` | 51 | review: merge |
| `goggl` | `goggles` | 72 | review: merge |
| `loperamide` | `loperamida` | 48 | review: merge |
| `síganos` | `seguir` | 121 | review: merge |
| `aguaagua` | `agua` | 48 | review: merge |
| `bohio` | `bohío` | 41 | review: merge |
| `co-escrito` | `coescribir` | 41 | review: merge |
| `archaea` | `arquea` | 47 | review: merge |
| `dividiéndol` | `dividir` | 31 | review: merge |
| `semi-rígido` | `semirrígido` | 42 | review: merge |
| `emitado` | `emitir` | 58 | review: merge |
| `funcionamento` | `funcionamiento` | 50 | review: merge |
| `márqueting` | `marketing` | 46 | review: merge |
| `portacarga` | `portacargas` | 51 | review: merge |
| `rubiecita` | `rubio` | 63 | review: merge |
| `tómalo` | `tomar` | 446 | review: merge |
| `ayudadme` | `ayudar` | 56 | review: merge |
| `coje` | `coger` | 54 | review: merge |
| `enriqueciéndose` | `enriquecerse` | 79 | review: merge |
| `escuchá` | `escuchar` | 55 | review: merge |
| `nébula` | `nebulosa` | 72 | review: merge |
| `gorgojar` | `gorgojo` | 67 | review: merge |
| `observándola` | `observar` | 55 | review: merge |
| `santisima` | `santo` | 45 | review: merge |
| `cuécelo` | `cocer` | 39 | review: merge |
| `desiciones` | `decisión` | 52 | review: merge |
| `echadlo` | `echar` | 61 | review: merge |
| `fragrancia` | `fragancia` | 46 | review: merge |
| `gintonic` | `gin-tonic` | 56 | review: merge |
| `juzgad` | `juzgar` | 39 | review: merge |
| `terasse` | `terraza` | 50 | review: merge |
| `transmitiéndose` | `transmitir` | 58 | review: merge |
| `basándo` | `basarse` | 60 | review: merge |
| `diminuir` | `disminuir` | 46 | review: merge |
| `hackea` | `hackear` | 47 | review: merge |
| `leguaje` | `lenguaje` | 54 | review: merge |
| `oyéndolo` | `oír` | 95 | review: merge |
| `retazar` | `retazo` | 56 | review: merge |
| `averigue` | `averiguar` | 68 | review: merge |
| `cabar` | `cabaré` | 58 | review: merge |
| `caulquier` | `cualquier` | 51 | review: merge |
| `ergométrica` | `ergométrico` | 25 | review: merge |
| `excellente` | `excelente` | 44 | review: merge |
| `senal` | `señal` | 62 | review: merge |
| `bodhisatva` | `bodhisattva` | 57 | review: merge |
| `créanlo` | `creer` | 54 | review: merge |
| `etil` | `etilo` | 50 | review: merge |
| `ketoprofen` | `ketoprofeno` | 47 | review: merge |
| `mesurable` | `mensurable` | 46 | review: merge |
| `preocues` | `preocuparse` | 59 | review: merge |
| `vmdeo` | `vídeo` | 51 | review: merge |
| `conexi` | `conexión` | 39 | review: merge |
| `crucer` | `cruzar` | 59 | review: merge |
| `estrendo` | `estreno` | 45 | review: merge |
| `intricado` | `intrincado` | 69 | review: merge |
| `muuuucho` | `mucho` | 46 | review: merge |
| `requintar` | `requinto` | 48 | review: merge |
| `rigiéndose` | `regirse` | 49 | review: merge |
| `aereopuerto` | `aeropuerto` | 49 | review: merge |
| `angioplastía` | `angioplastia` | 47 | review: merge |
| `deslízala` | `deslizar` | 36 | review: merge |
| `embolar` | `émbolo` | 57 | review: merge |
| `moverla` | `mover` | 63 | review: merge |
| `muuucho` | `mucho` | 55 | review: merge |
| `posquirúrgica` | `posquirúrgico` | 54 | review: merge |
| `segundario` | `secundario` | 34 | review: merge |
| `viértelo` | `verter` | 49 | review: merge |
| `aera` | `área` | 48 | review: merge |
| `llevarla` | `llevar` | 66 | review: merge |
| `proponiéndose` | `proponerse` | 43 | review: merge |
| `zambúllete` | `zambullirse` | 51 | review: merge |
| `conoceis` | `conocer` | 32 | review: merge |
| `cómprale` | `comprar` | 45 | review: merge |
| `dificilísimo` | `difícil` | 46 | review: merge |
| `geminar` | `geminado` | 50 | review: merge |
| `integrándola` | `integrar` | 46 | review: merge |
| `límpiese` | `limpiar` | 48 | review: merge |
| `mátenlo` | `matar` | 47 | review: merge |
| `paddel` | `pádel` | 86 | review: merge |
| `satisfecen` | `satisfacer` | 50 | review: merge |
| `sicoterapia` | `psicoterapia` | 55 | review: merge |
| `sobreponiéndose` | `sobreponerse` | 67 | review: merge |
| `teconología` | `tecnología` | 54 | review: merge |
| `viritual` | `virtual` | 45 | review: merge |
| `carino` | `cariño` | 53 | review: merge |
| `marginalizados` | `marginalizado` | 77 | review: merge |
| `mímese` | `mimar` | 44 | review: merge |
| `portatraje` | `portatrajes` | 35 | review: merge |
| `umpire` | `ampáyer` | 40 | review: merge |
| `autentico` | `auténtico` | 76 | review: merge |
| `construímos` | `construir` | 48 | review: merge |
| `engañándoos` | `engañarse` | 52 | review: merge |
| `exitante` | `excitante` | 45 | review: merge |
| `taaan` | `tan` | 46 | review: merge |
| `trazodone` | `trazodona` | 43 | review: merge |
| `copito` | `copo` | 37 | review: merge |
| `anti-aborto` | `antiaborto` | 44 | review: merge |
| `auto-gestión` | `autogestión` | 52 | review: merge |
| `cachet` | `caché` | 40 | review: merge |
| `especímene` | `espécimen` | 432 | review: merge |
| `houthi` | `hutí` | 49 | review: merge |
| `proponiéndol` | `proponer` | 48 | review: merge |
| `sub-licenciable` | `sublicenciable` | 43 | review: merge |
| `anti-rayado` | `antirrayado` | 43 | review: merge |
| `co-diseño` | `codiseño` | 45 | review: merge |
| `eco-amigable` | `ecoamigable` | 59 | review: merge |
| `lavaparabrisa` | `lavaparabrisas` | 37 | review: merge |
| `ultra-delgada` | `ultradelgado` | 43 | review: merge |
| `video-clip` | `videoclip` | 38 | review: merge |
| `configuracisn` | `configuración` | 49 | review: merge |
| `linfocitos` | `linfocito` | 37 | review: merge |
| `ultra-moderno` | `ultramoderno` | 42 | review: merge |
| `auto-eficacia` | `autoeficacia` | 29 | review: merge |
| `pitiusa` | `pitiuso` | 44 | review: merge |
| `post-crisis` | `poscrisis` | 42 | review: merge |
| `sub-sección` | `subsección` | 41 | review: merge |
| `semi-amueblado` | `semiamueblado` | 39 | review: merge |
| `socio-espacial` | `socioespacial` | 38 | review: merge |
| `purifíquense` | `purificarse` | 39 | review: merge |
| `taina` | `taíno` | 40 | review: merge |
| `auto-compasión` | `autocompasión` | 37 | review: merge |
| `geo-cerca` | `geocerca` | 38 | review: merge |
| `post-electoral` | `postelectoral` | 40 | review: merge |
| `semi-estructuradas` | `semiestructurado` | 39 | review: merge |
| `afro-americanas` | `afroamericano` | 48 | review: merge |
| `ampicillin` | `ampicilina` | 35 | review: merge |
| `desarrolado` | `desarrollado` | 47 | review: merge |
| `estrogenic` | `estrogénico` | 44 | review: merge |
| `transpondor` | `transpondedor` | 42 | review: merge |
| `dueno` | `dueño` | 48 | review: merge |
| `encontraro` | `encontrar` | 35 | review: merge |
| `hagámoslo` | `hacer` | 122 | review: merge |
| `pasajess` | `pasaje` | 49 | review: merge |
| `recriar` | `recría` | 38 | review: merge |
| `apredizaje` | `aprendizaje` | 48 | review: merge |
| `extráigalo` | `extraer` | 43 | review: merge |
| `hidraúlica` | `hidráulico` | 47 | review: merge |
| `personalícelo` | `personalizar` | 28 | review: merge |
| `santificarlo` | `santificar` | 43 | review: merge |
| `venlafaxine` | `venlafaxina` | 42 | review: merge |
| `búsque` | `buscar` | 48 | review: merge |
| `mírala` | `mirar` | 48 | review: merge |
| `orecemos` | `ofrecer` | 42 | review: merge |
| `regocíjese` | `regocijarse` | 43 | review: merge |
| `videoclips` | `videoclip` | 27 | review: merge |
| `apedrearlo` | `apedrear` | 44 | review: merge |
| `empújelo` | `empujar` | 41 | review: merge |
| `habar` | `hablar` | 46 | review: merge |
| `mercaderia` | `mercadería` | 33 | review: merge |
| `registar` | `registrar` | 45 | review: merge |
| `teneís` | `tener` | 51 | review: merge |
| `aguafuer` | `aguafuerte` | 60 | review: merge |
| `colesistectomía` | `colecistectomía` | 44 | review: merge |
| `copisteria` | `copistería` | 42 | review: merge |
| `demonstraciones` | `demostración` | 46 | review: merge |
| `fríelo` | `freír` | 28 | review: merge |
| `jovencísima` | `joven` | 40 | review: merge |
| `prática` | `práctica` | 42 | review: merge |
| `revenir` | `revenido` | 49 | review: merge |
| `anticípese` | `anticiparse` | 44 | review: merge |
| `esparciéndose` | `esparcirse` | 55 | review: merge |
| `personalísima` | `personal` | 36 | review: merge |
| `porporcionando` | `proporcionar` | 42 | review: merge |
| `rasuradoras` | `rasuradora` | 37 | review: merge |
| `abuhardilladas` | `abuhardillado` | 50 | review: merge |
| `cómos` | `cómo` | 36 | review: merge |
| `dedicándome` | `dedicarse` | 32 | review: merge |
| `liberándola` | `liberar` | 43 | review: merge |
| `lubrificación` | `lubricación` | 46 | review: merge |
| `déjal` | `dejar` | 29 | review: merge |
| `espritu` | `espíritu` | 47 | review: merge |
| `limpiapipa` | `limpiapipas` | 37 | review: merge |
| `mercadito` | `mercado` | 77 | review: merge |
| `multi-núcleo` | `multinúcleo` | 40 | review: merge |
| `nereido` | `nereida` | 43 | review: merge |
| `re-entrada` | `reentrada` | 27 | review: merge |
| `satana` | `satanás` | 25 | review: merge |
| `consultabl` | `consultable` | 53 | review: merge |
| `emoticons` | `emoticono` | 51 | review: merge |
| `ex-jefe` | `exjefe` | 36 | review: merge |
| `semi-privada` | `semiprivado` | 44 | review: merge |
| `feed-back` | `feedback` | 47 | review: merge |
| `pro-capitalista` | `procapitalista` | 44 | review: merge |
| `anti-arañazo` | `antiarañazos` | 36 | review: merge |
| `feng-shui` | `feng shui` | 38 | review: merge |
| `inspirándono` | `inspirarse` | 71 | review: merge |
| `multi-pantalla` | `multipantalla` | 36 | review: merge |
| `allopurinol` | `alopurinol` | 42 | review: merge |
| `pre-seleccionados` | `preseleccionar` | 39 | review: merge |
| `web-site` | `website` | 41 | review: merge |
| `molecule` | `molécula` | 36 | review: merge |
| `sorbida` | `sorber` | 42 | review: merge |
| `sub-región` | `subregión` | 43 | review: merge |
| `mini-torneo` | `minitorneo` | 36 | review: merge |
| `regrababl` | `regrabable` | 40 | review: merge |
| `sub-regional` | `subregional` | 45 | review: merge |
| `auditabl` | `auditable` | 42 | review: merge |
| `desestacionalizados` | `desestacionalizado` | 50 | review: merge |
| `dijéronle` | `decir` | 53 | review: merge |
| `esque` | `es que` | 43 | review: merge |
| `adaptivo` | `adaptativo` | 29 | review: merge |
| `antipasti` | `antipasto` | 39 | review: merge |
| `atreviéndose` | `atreverse` | 43 | review: merge |
| `cortatubo` | `cortatubos` | 38 | review: merge |
| `midiéndose` | `medir` | 52 | review: merge |
| `níque` | `níquel` | 42 | review: merge |
| `quinceanera` | `quinceañera` | 33 | review: merge |
| `sertraline` | `sertralina` | 47 | review: merge |
| `tornáronse` | `tornarse` | 38 | review: merge |
| `admitámoslo` | `admitir` | 46 | review: merge |
| `aúnque` | `aunque` | 44 | review: merge |
| `bumerang` | `bumerán` | 55 | review: merge |
| `clickar` | `clicar` | 42 | review: merge |
| `cítar` | `cítara` | 84 | review: merge |
| `frezar` | `freza` | 45 | review: merge |
| `añádala` | `añadir` | 35 | review: merge |
| `desarolla` | `desarrollar` | 41 | review: merge |
| `escúrrelo` | `escurrir` | 58 | review: merge |
| `pantis` | `panti` | 54 | review: merge |
| `pregúntate` | `preguntarse` | 651 | review: merge |
| `salidad` | `salida` | 56 | review: merge |
| `tarjetita` | `tarjeta` | 47 | review: merge |
| `transformándolo` | `transformar` | 156 | review: merge |
| `asíque` | `así que` | 50 | review: merge |
| `numerosísima` | `numeroso` | 35 | review: merge |
| `palabrita` | `palabra` | 45 | review: merge |
| `paseíto` | `paseo` | 41 | review: merge |
| `profecional` | `profesional` | 54 | review: merge |
| `superelásticas` | `superelástico` | 39 | review: merge |
| `terapeútico` | `terapéutico` | 44 | review: merge |
| `brandie` | `brandy` | 41 | review: merge |
| `cochinita` | `cochinita pibil` | 40 | review: merge |
| `enfurruñar` | `enfurruñarse` | 51 | review: merge |
| `indivíduo` | `individuo` | 44 | review: merge |
| `izda` | `izquierdo` | 47 | review: merge |
| `lazuli` | `lapislázuli` | 46 | review: merge |
| `llamémosle` | `llamar` | 46 | review: merge |
| `naive` | `naíf` | 45 | review: merge |
| `repartidlo` | `repartir` | 50 | review: merge |
| `substantivar` | `sustantivo` | 47 | review: merge |
| `taaaan` | `tan` | 40 | review: merge |
| `telekinesis` | `telequinesis` | 45 | review: merge |
| `verdurita` | `verdura` | 39 | review: merge |
| `véa` | `ver` | 40 | review: merge |
| `comedla` | `comer` | 42 | review: merge |
| `enseñándoos` | `enseñar` | 42 | review: merge |
| `especio` | `espacio` | 53 | review: merge |
| `estarcir` | `estarcido` | 43 | review: merge |
| `fluconazole` | `fluconazol` | 44 | review: merge |
| `gestionarla` | `gestionar` | 32 | review: merge |
| `mútuo` | `mutuo` | 43 | review: merge |
| `correspondente` | `correspondiente` | 39 | review: merge |
| `cubreboca` | `cubrebocas` | 48 | review: merge |
| `eduación` | `educación` | 38 | review: merge |
| `improviso` | `improvisar` | 67 | review: merge |
| `cephalexin` | `cefalexina` | 41 | review: merge |
| `estandard` | `estándar` | 37 | review: merge |
| `mega-proyecto` | `megaproyecto` | 34 | review: merge |
| `passepartout` | `paspartú` | 40 | review: merge |
| `reabsorbibl` | `reabsorbible` | 48 | review: merge |
| `sufis` | `sufí` | 47 | review: merge |
| `buscapersona` | `buscapersonas` | 57 | review: merge |
| `derivabrisa` | `derivabrisas` | 46 | review: merge |
| `garrapatas` | `garrapata` | 36 | review: merge |
| `importarl` | `importar` | 41 | review: merge |
| `sonreí` | `sonreír` | 44 | review: merge |
| `cattleya` | `catleya` | 44 | review: merge |
| `dotándol` | `dotar` | 41 | review: merge |
| `hablól` | `hablar` | 74 | review: merge |
| `ibidem` | `ibídem` | 41 | review: merge |
| `piperine` | `piperina` | 41 | review: merge |
| `pre-temporada` | `pretemporada` | 40 | review: merge |
| `véase` | `ver` | 54 | review: merge |
| `comfortabl` | `confortable` | 42 | review: merge |
| `pre-electoral` | `preelectoral` | 42 | review: merge |
| `co-creando` | `cocrear` | 32 | review: merge |
| `fijaos` | `fijarse` | 38 | review: merge |
| `invitándol` | `invitar` | 96 | review: merge |
| `profetiza` | `profetizar` | 117 | review: merge |
| `subliminales` | `subliminal` | 26 | review: merge |
| `anti-mancha` | `antimanchas` | 35 | review: merge |
| `colchicine` | `colchicina` | 40 | review: merge |
| `neo-liberal` | `neoliberal` | 70 | review: merge |
| `parasitoid` | `parasitoide` | 56 | review: merge |
| `auto-registro` | `autorregistro` | 43 | review: merge |
| `logins` | `login` | 36 | review: merge |
| `paninis` | `panini` | 46 | review: merge |
| `usuário` | `usuario` | 41 | review: merge |
| `directar` | `directo` | 73 | review: merge |
| `losartan` | `losartán` | 33 | review: merge |
| `previéndose` | `prever` | 49 | review: merge |
| `pupusas` | `pupusa` | 26 | review: merge |
| `antirracistas` | `antirracista` | 38 | review: merge |
| `arrepintiéndose` | `arrepentirse` | 43 | review: merge |
| `colleción` | `colección` | 47 | review: merge |
| `despu` | `después` | 45 | review: merge |
| `proprietad` | `propiedad` | 38 | review: merge |
| `capot` | `capó` | 48 | review: merge |
| `empoderen` | `empoderar` | 65 | review: merge |
| `incial` | `inicial` | 36 | review: merge |
| `perfiladoras` | `perfilador` | 77 | review: merge |
| `desmopressin` | `desmopresina` | 43 | review: merge |
| `hotcakes` | `hotcake` | 44 | review: merge |
| `academía` | `academia` | 46 | review: merge |
| `bolsillito` | `bolsillo` | 47 | review: merge |
| `cocínela` | `cocinar` | 42 | review: merge |
| `ejércitos` | `ejército` | 67 | review: merge |
| `proteción` | `protección` | 44 | review: merge |
| `putita` | `puta` | 73 | review: merge |
| `resíduo` | `residuo` | 57 | review: merge |
| `rindiéndose` | `rendirse` | 37 | review: merge |
| `tirolinas` | `tirolina` | 141 | review: merge |
| `algúna` | `alguno` | 43 | review: merge |
| `aréola` | `areola` | 41 | review: merge |
| `atropine` | `atropina` | 45 | review: merge |
| `enseñándote` | `enseñar` | 33 | review: merge |
| `específi` | `específico` | 43 | review: merge |
| `instruciones` | `instrucción` | 44 | review: merge |
| `ojillo` | `ojo` | 38 | review: merge |
| `revisá` | `revisar` | 44 | review: merge |
| `selyúcidas` | `selyúcida` | 41 | review: merge |
| `supóngase` | `suponer` | 43 | review: merge |
| `termoselladas` | `termosellado` | 38 | review: merge |
| `totems` | `tótem` | 47 | review: merge |
| `acartonar` | `acartonado` | 44 | review: merge |
| `amplísimos` | `amplio` | 42 | review: merge |
| `arquitectonica` | `arquitectónico` | 43 | review: merge |
| `botoncito` | `botón` | 45 | review: merge |
| `currys` | `curry` | 36 | review: merge |
| `desarrolo` | `desarrollo` | 45 | review: merge |
| `gastronomica` | `gastronómico` | 30 | review: merge |
| `happenings` | `happening` | 49 | review: merge |
| `poney` | `poni` | 39 | review: merge |
| `efemérid` | `efeméride` | 152 | review: merge |
| `flip-flops` | `flip-flop` | 43 | review: merge |
| `reembolsos` | `reembolso` | 217 | review: merge |
| `compr` | `comprar` | 49 | review: merge |
| `levantémono` | `levantarse` | 72 | review: merge |
| `dirigiro` | `dirigirse` | 42 | review: merge |
| `leoncito` | `león` | 38 | review: merge |
| `multi-media` | `multimedia` | 44 | review: merge |
| `ongs` | `ong` | 46 | review: merge |
| `pre-exposición` | `preexposición` | 51 | review: merge |
| `limpiémono` | `limpiarse` | 46 | review: merge |
| `pre-kínder` | `prekínder` | 36 | review: merge |
| `ruso-turca` | `ruso-turco` | 57 | review: merge |
| `semi-auto` | `semiautomático` | 38 | review: merge |
| `freesia` | `fresia` | 44 | review: merge |
| `l-dopa` | `levodopa` | 36 | review: merge |
| `partenariados` | `partenariado` | 39 | review: merge |
| `recomendarl` | `recomendar` | 70 | review: merge |
| `bahai` | `bahaí` | 41 | review: merge |
| `cumpleano` | `cumpleaños` | 48 | review: merge |
| `dentellar` | `dentellada` | 40 | review: merge |
| `gentamicin` | `gentamicina` | 50 | review: merge |
| `sencillito` | `sencillo` | 27 | review: merge |
| `acojedora` | `acogedor` | 41 | review: merge |
| `máquinaria` | `maquinaria` | 46 | review: merge |
| `propolis` | `própolis` | 52 | review: merge |
| `remitiéndose` | `remitirse` | 38 | review: merge |
| `alheñar` | `alheña` | 46 | review: merge |
| `anótelo` | `anotar` | 49 | review: merge |
| `docusate` | `docusato` | 50 | review: merge |
| `presición` | `precisión` | 39 | review: merge |
| `pránica` | `pránico` | 25 | review: merge |
| `vedio` | `vídeo` | 43 | review: merge |
| `adríatica` | `adriático` | 48 | review: merge |
| `conocidísima` | `conocido` | 38 | review: merge |
| `cópielo` | `copiar` | 75 | review: merge |
| `estralla` | `estrella` | 40 | review: merge |
| `indomethacin` | `indometacina` | 33 | review: merge |
| `multivitamin` | `multivitamínico` | 46 | review: merge |
| `sométase` | `someterse` | 47 | review: merge |
| `topiramate` | `topiramato` | 47 | review: merge |
| `tremolar` | `trémolo` | 61 | review: merge |
| `guiándolo` | `guiar` | 117 | review: merge |
| `llamémoslo` | `llamar` | 48 | review: merge |
| `mobilización` | `movilización` | 41 | review: merge |
| `prellenada` | `prellenado` | 44 | review: merge |
| `rellénalo` | `rellenar` | 38 | review: merge |
| `stricto` | `stricto sensu` | 52 | review: merge |
| `frustado` | `frustrado` | 49 | review: merge |
| `inciativa` | `iniciativa` | 39 | review: merge |
| `lansoprazole` | `lansoprazol` | 55 | review: merge |
| `pescaito` | `pescado` | 41 | review: merge |
| `retwittear` | `retuitear` | 41 | review: merge |
| `sitúese` | `situarse` | 43 | review: merge |
| `ashaninka` | `asháninka` | 38 | review: merge |
| `grampones` | `crampón` | 42 | review: merge |
| `paséate` | `pasearse` | 39 | review: merge |
| `sonrie` | `sonreír` | 45 | review: merge |
| `transfiéralo` | `transferir` | 34 | review: merge |
| `ungiéndole` | `ungir` | 45 | review: merge |
| `atraidos` | `atraer` | 44 | review: merge |
| `cañoner` | `cañonera` | 42 | review: merge |
| `compasivísimo` | `compasivo` | 48 | review: merge |
| `cubertura` | `cobertura` | 47 | review: merge |
| `guardavida` | `guardavidas` | 30 | review: merge |
| `intestar` | `intestado` | 38 | review: merge |
| `multipremiada` | `multipremiado` | 34 | review: merge |
| `nutriéndose` | `nutrirse` | 41 | review: merge |
| `pistónes` | `pistón` | 56 | review: merge |
| `primula` | `prímula` | 33 | review: merge |
| `casita` | `casa` | 1,483 | review: merge |
| `bolita` | `bola` | 1,771 | review: merge |
| `pequeñito` | `pequeño` | 405 | review: merge |
| `conejito` | `conejo` | 1,369 | review: merge |
| `trocito` | `trozo` | 1,078 | review: merge |
| `pueblecito` | `pueblo` | 1,017 | review: merge |
| `hijito` | `hijo` | 1,023 | review: merge |
| `jovencito` | `joven` | 1,128 | review: merge |
| `palito` | `palo` | 958 | review: merge |
| `fresquito` | `fresco` | 63 | review: merge |
| `cosita` | `cosa` | 817 | review: merge |
| `golpecito` | `golpe` | 638 | review: merge |
| `ramita` | `rama` | 768 | review: merge |
| `chorrito` | `chorro` | 572 | review: merge |
| `cajita` | `caja` | 265 | review: merge |
| `pueblito` | `pueblo` | 948 | review: merge |
| `braguita` | `braga` | 507 | review: merge |
| `pastelito` | `pastel` | 451 | review: merge |
| `bajito` | `bajo` | 418 | review: merge |
| `regalito` | `regalo` | 210 | review: merge |
| `angelito` | `ángel` | 206 | review: merge |
| `palmadita` | `palmada` | 357 | review: merge |
| `puntito` | `punto` | 186 | review: merge |
| `besito` | `beso` | 270 | review: merge |
| `arbolito` | `árbol` | 314 | review: merge |
| `galletita` | `galleta` | 45 | review: merge |
| `plaquita` | `placa` | 310 | review: merge |
| `amiguito` | `amigo` | 160 | review: merge |
| `añito` | `año` | 286 | review: merge |
| `pasito` | `paso` | 272 | review: merge |
| `saquito` | `saco` | 279 | review: merge |
| `cosilla` | `cosa` | 254 | review: merge |
| `gordito` | `gordo` | 188 | review: merge |
| `vasito` | `vaso` | 241 | review: merge |
| `pajarillo` | `pájaro` | 264 | review: merge |
| `rinconcito` | `rincón` | 231 | review: merge |
| `hermanita` | `hermano` | 119 | review: merge |
| `pollito` | `pollo` | 37 | review: merge |
| `hombrecito` | `hombre` | 227 | review: merge |
| `toquecito` | `toque` | 200 | review: merge |
| `gorrito` | `gorro` | 170 | review: merge |
| `cachorrito` | `cachorro` | 204 | review: merge |
| `barquito` | `barco` | 194 | review: merge |
| `culito` | `culo` | 184 | review: merge |
| `cabecita` | `cabeza` | 164 | review: merge |
| `vestidito` | `vestido` | 170 | review: merge |
| `hotelito` | `hotel` | 178 | review: merge |
| `agujerito` | `agujero` | 167 | review: merge |
| `papelito` | `papel` | 171 | review: merge |
| `clarito` | `claro` | 157 | review: merge |
| `cuadradito` | `cuadrado` | 159 | review: merge |
| `leoncillo` | `león` | 152 | review: merge |
| `cafecito` | `café` | 157 | review: merge |
| `modelito` | `modelo` | 155 | review: merge |
| `animalito` | `animal` | 141 | review: merge |
| `fotito` | `foto` | 147 | review: merge |
| `bodeguita` | `bodega` | 141 | review: merge |
| `callecita` | `calle` | 167 | review: merge |
| `putilla` | `puta` | 151 | review: merge |
| `muchachito` | `muchacho` | 137 | review: merge |
| `grupito` | `grupo` | 136 | review: merge |
| `bosquecillo` | `bosque` | 140 | review: merge |
| `calorcito` | `calor` | 140 | review: merge |
| `pececillo` | `pez` | 144 | review: merge |
| `empujoncito` | `empujón` | 144 | review: merge |
| `piedrita` | `piedra` | 165 | review: merge |
| `pastelillo` | `pastel` | 124 | review: merge |
| `cadenilla` | `cadena` | 143 | review: merge |
| `ruedecilla` | `rueda` | 145 | review: merge |
| `hojita` | `hoja` | 143 | review: merge |
| `botellita` | `botella` | 134 | review: merge |
| `cortito` | `corto` | 130 | review: merge |
| `islita` | `isla` | 127 | review: merge |
| `botita` | `bota` | 84 | review: merge |
| `perrillo` | `perro` | 137 | review: merge |
| `colita` | `cola` | 55 | review: merge |
| `diablillo` | `diablo` | 118 | review: merge |
| `taquito` | `taco` | 124 | review: merge |
| `hermanito` | `hermano` | 113 | review: merge |
| `conejita` | `conejo` | 116 | review: merge |
| `corazoncito` | `corazón` | 103 | review: merge |
| `tubito` | `tubo` | 109 | review: merge |
| `cañita` | `caña` | 62 | review: merge |
| `personita` | `persona` | 107 | review: merge |
| `viejito` | `viejo` | 179 | review: merge |
| `barriguita` | `barriga` | 115 | review: merge |
| `detallito` | `detalle` | 105 | review: merge |
| `zapatito` | `zapato` | 107 | review: merge |
| `calientito` | `caliente` | 111 | review: merge |
| `muñequita` | `muñeca` | 89 | review: merge |
| `cervecita` | `cerveza` | 92 | review: merge |
| `ruedita` | `rueda` | 113 | review: merge |
| `banderita` | `bandera` | 116 | review: merge |
| `polvillo` | `polvo` | 97 | review: merge |
| `librito` | `libro` | 88 | review: merge |
| `dedito` | `dedo` | 63 | review: merge |
| `boquita` | `boca` | 95 | review: merge |
| `trenecito` | `tren` | 75 | review: merge |
| `duendecillo` | `duende` | 81 | review: merge |
| `maquinita` | `máquina` | 82 | review: merge |
| `pececito` | `pez` | 80 | review: merge |
| `princesita` | `princesa` | 130 | review: merge |
| `florecilla` | `flor` | 65 | review: merge |
| `cerrillo` | `cerro` | 95 | review: merge |
| `blandito` | `blando` | 96 | review: merge |
| `rayito` | `rayo` | 79 | review: merge |
| `ranita` | `rana` | 133 | review: merge |
| `pescadito` | `pescado` | 79 | review: merge |
| `mejorcito` | `mejor` | 76 | review: merge |
| `mujercita` | `mujer` | 92 | review: merge |
| `tiendecita` | `tienda` | 65 | review: merge |
| `cachito` | `cacho` | 80 | review: merge |
| `juguetito` | `juguete` | 66 | review: merge |
| `cestillo` | `cesto` | 69 | review: merge |
| `plantita` | `planta` | 92 | review: merge |
| `abuelito` | `abuelo` | 62 | review: merge |
| `lamparita` | `lámpara` | 70 | review: merge |
| `solecito` | `sol` | 69 | review: merge |
| `tiendita` | `tienda` | 104 | review: merge |
| `muñequito` | `muñeco` | 69 | review: merge |
| `ricito` | `rizo` | 69 | review: merge |
| `saltito` | `salto` | 55 | review: merge |
| `joyita` | `joya` | 122 | review: merge |
| `tortuguita` | `tortuga` | 71 | review: merge |
| `platito` | `plato` | 64 | review: merge |
| `cuerpecito` | `cuerpo` | 52 | review: merge |
| `frasquito` | `frasco` | 72 | review: merge |
| `niñita` | `niño` | 31 | review: merge |
| `botecito` | `bote` | 62 | review: merge |
| `saloncito` | `salón` | 56 | review: merge |
| `huevito` | `huevo` | 63 | review: merge |
| `tiempito` | `tiempo` | 70 | review: merge |
| `zorrita` | `zorra` | 51 | review: merge |
| `gusanito` | `gusano` | 72 | review: merge |
| `orejita` | `oreja` | 63 | review: merge |
| `ovejita` | `oveja` | 78 | review: merge |
| `huevecillo` | `huevo` | 61 | review: merge |
| `banquito` | `banco` | 63 | review: merge |
| `normalito` | `normal` | 62 | review: merge |
| `bichito` | `bicho` | 52 | review: merge |
| `manchita` | `mancha` | 64 | review: merge |
| `montoncito` | `montón` | 46 | review: merge |
| `manito` | `mano` | 58 | review: merge |
| `piedrecilla` | `piedra` | 51 | review: merge |
| `barquita` | `barca` | 49 | review: merge |
| `amorcito` | `amor` | 47 | review: merge |
| `cochecillo` | `coche` | 56 | review: merge |
| `cadenita` | `cadena` | 75 | review: merge |
| `raicilla` | `raíz` | 52 | review: merge |
| `cartelito` | `cartel` | 38 | review: merge |
| `esponjita` | `esponja` | 30 | review: merge |
| `madrecita` | `madre` | 52 | review: merge |
| `diablito` | `diablo` | 49 | review: merge |
| `monedita` | `moneda` | 53 | review: merge |
| `planchita` | `plancha` | 55 | review: merge |
| `bizcochito` | `bizcocho` | 40 | review: merge |
| `lugarcito` | `lugar` | 48 | review: merge |
| `chochito` | `chocho` | 43 | review: merge |
| `pelotita` | `pelota` | 79 | review: merge |
| `hombrecillo` | `hombre` | 35 | review: merge |
| `abrigadito` | `abrigado` | 38 | review: merge |
| `carbonio` | `carbono` | 30 | review: merge |
| `co-creativa` | `cocreativo` | 51 | review: merge |
| `llenándono` | `llenar` | 36 | review: merge |
| `utilízalos` | `utilizar` | 40 | review: merge |
| `electro-hidráulico` | `electrohidráulico` | 37 | review: merge |
| `entregaro` | `entregarse` | 39 | review: merge |
| `greco-católico` | `grecocatólico` | 40 | review: merge |
| `merch` | `merchandising` | 36 | review: merge |
| `bi-xenón` | `bixenón` | 34 | review: merge |
| `fitocannabinoid` | `fitocannabinoide` | 39 | review: merge |
| `pre-embarque` | `preembarque` | 39 | review: merge |
| `transgender` | `transgénero` | 43 | review: merge |
| `clutche` | `clutch` | 45 | review: merge |
| `couscous` | `cuscús` | 47 | review: merge |
| `ingenería` | `ingeniería` | 57 | review: merge |
| `serl` | `ser` | 45 | review: merge |
| `doble-clic` | `doble clic` | 36 | review: merge |
| `ex-marido` | `exmarido` | 35 | review: merge |
| `vendr` | `venir` | 42 | review: merge |
| `comedlo` | `comer` | 43 | review: merge |
| `déme` | `dar` | 38 | review: merge |
| `envienos` | `enviar` | 41 | review: merge |
| `nucléico` | `nucleico` | 44 | review: merge |
| `oisteis` | `oír` | 43 | review: merge |
| `panderia` | `panadería` | 35 | review: merge |
| `treking` | `trekking` | 45 | review: merge |
| `twitear` | `tuitear` | 38 | review: merge |
| `cansadísimo` | `cansado` | 42 | review: merge |
| `cliparts` | `clipart` | 40 | review: merge |
| `depue` | `después` | 32 | review: merge |
| `distribuyéndose` | `distribuirse` | 36 | review: merge |
| `enrrollable` | `enrollable` | 34 | review: merge |
| `famotidine` | `famotidina` | 42 | review: merge |
| `inconcientemente` | `inconscientemente` | 35 | review: merge |
| `mísil` | `misil` | 39 | review: merge |
| `polícia` | `policía` | 41 | review: merge |
| `tratá` | `tratar` | 41 | review: merge |
| `beig` | `beige` | 43 | review: merge |
| `cirujía` | `cirugía` | 39 | review: merge |
| `cristaleria` | `cristalería` | 40 | review: merge |
| `desconéctese` | `desconectarse` | 39 | review: merge |
| `diólo` | `dar` | 45 | review: merge |
| `frotándola` | `frotar` | 44 | review: merge |
| `rellénala` | `rellenar` | 38 | review: merge |
| `acompañándote` | `acompañar` | 37 | review: merge |
| `cestita` | `cesta` | 51 | review: merge |
| `cremita` | `crema` | 61 | review: merge |
| `ejercítese` | `ejercitarse` | 38 | review: merge |
| `enseñároslo` | `enseñar` | 35 | review: merge |
| `impérial` | `imperial` | 37 | review: merge |
| `mantenimento` | `mantenimiento` | 34 | review: merge |
| `multiplícate` | `multiplicarse` | 40 | review: merge |
| `pareciéndose` | `parecerse` | 44 | review: merge |
| `ponie` | `poni` | 32 | review: merge |
| `antibacterias` | `antibacteriano` | 26 | review: merge |
| `avaluo` | `avalúo` | 38 | review: merge |
| `cholecalciferol` | `colecalciferol` | 42 | review: merge |
| `creps` | `crepe` | 43 | review: merge |
| `holgóse` | `holgarse` | 35 | review: merge |
| `echándol` | `echar` | 32 | review: merge |
| `graba` | `grabar` | 152 | review: merge |
| `post-tensión` | `postensión` | 41 | review: merge |
| `tapatía` | `tapatío` | 29 | review: merge |
| `usabl` | `usable` | 130 | review: merge |
| `detritu` | `detritus` | 59 | review: merge |
| `post-ciclo` | `posciclo` | 41 | review: merge |
| `pre-impresión` | `preimpresión` | 35 | review: merge |
| `rpms` | `rpm` | 37 | review: merge |
| `anti-terrorista` | `antiterrorista` | 44 | review: merge |
| `audiobooks` | `audiolibro` | 39 | review: merge |
| `dormid` | `dormir` | 44 | review: merge |
| `exhortándol` | `exhortar` | 29 | review: merge |
| `misericordiosísimo` | `misericordioso` | 45 | review: merge |
| `pre-factibilidad` | `prefactibilidad` | 42 | review: merge |
| `auto-desarrollo` | `autodesarrollo` | 30 | review: merge |
| `l-isoleucina` | `isoleucina` | 33 | review: merge |
| `pompom` | `pompón` | 42 | review: merge |
| `amorita` | `amorreo` | 37 | review: merge |
| `co-investigador` | `coinvestigador` | 27 | review: merge |
| `post-colonial` | `poscolonial` | 28 | review: merge |
| `prometiéndol` | `prometer` | 31 | review: merge |
| `rosetas` | `roseta` | 26 | review: merge |
| `amaderados` | `amaderado` | 38 | review: merge |
| `comfortablemente` | `confortablemente` | 52 | review: merge |
| `empápese` | `empaparse` | 40 | review: merge |
| `extractivistas` | `extractivista` | 46 | review: merge |
| `inciar` | `iniciar` | 43 | review: merge |
| `nooo` | `no` | 43 | review: merge |
| `proinflamatoria` | `proinflamatorio` | 33 | review: merge |
| `sugiérale` | `sugerir` | 36 | review: merge |
| `trimethoprim` | `trimetoprima` | 30 | review: merge |
| `actualemente` | `actualmente` | 38 | review: merge |
| `algunxs` | `alguno` | 35 | review: merge |
| `biga` | `viga` | 50 | review: merge |
| `chupacabra` | `chupacabras` | 37 | review: merge |
| `cogido` | `coger` | 210 | review: merge |
| `contenter` | `contener` | 37 | review: merge |
| `desestimiento` | `desistimiento` | 41 | review: merge |
| `domitorio` | `dormitorio` | 33 | review: merge |
| `interdisciplinaridad` | `interdisciplinariedad` | 38 | review: merge |
| `ufff` | `uf` | 38 | review: merge |
| `adámica` | `adámico` | 24 | review: merge |
| `facsímile` | `facsímil` | 38 | review: merge |
| `huerfano` | `huérfano` | 41 | review: merge |
| `inmediatemente` | `inmediatamente` | 39 | review: merge |
| `metalurgía` | `metalurgia` | 44 | review: merge |
| `actualizarlo` | `actualizar` | 27 | review: merge |
| `alábenlo` | `alabar` | 41 | review: merge |
| `arquivolta` | `archivolta` | 39 | review: merge |
| `contralaminada` | `contralaminado` | 31 | review: merge |
| `disponiblidad` | `disponibilidad` | 39 | review: merge |
| `encoje` | `encoger` | 35 | review: merge |
| `evacue` | `evacuar` | 38 | review: merge |
| `extensísima` | `extenso` | 31 | review: merge |
| `nustro` | `nuestro` | 35 | review: merge |
| `selecc` | `selección` | 36 | review: merge |
| `voltéalo` | `voltear` | 30 | review: merge |
| `antifosfolípidos` | `antifosfolípido` | 41 | review: merge |
| `butiescopolamina` | `butilescopolamina` | 45 | review: merge |
| `consequencia` | `consecuencia` | 36 | review: merge |
| `guíese` | `guiarse` | 35 | review: merge |
| `proviniente` | `proveniente` | 34 | review: merge |
| `remuévelo` | `remover` | 43 | review: merge |
| `situándola` | `situar` | 34 | review: merge |
| `esterilizabl` | `esterilizable` | 31 | review: merge |
| `trabajad` | `trabajar` | 57 | review: merge |
| `evaluaciones` | `evaluación` | 209 | review: merge |
| `surah` | `sura` | 34 | review: merge |
| `autocares` | `autocar` | 186 | review: merge |
| `francésd` | `francés` | 37 | review: merge |
| `liliums` | `lilium` | 41 | review: merge |
| `pre-programados` | `preprogramar` | 37 | review: merge |
| `sobre-descarga` | `sobredescarga` | 41 | review: merge |
| `terminados` | `terminado` | 49 | review: merge |
| `ex-militar` | `exmilitar` | 40 | review: merge |
| `indexabl` | `indexable` | 41 | review: merge |
| `neo-nazis` | `neonazi` | 35 | review: merge |
| `sub-licencia` | `sublicencia` | 42 | review: merge |
| `acompañándol` | `acompañar` | 70 | review: merge |
| `auto-sanación` | `autosanación` | 31 | review: merge |
| `electro-óptico` | `electroóptico` | 34 | review: merge |
| `liposuction` | `liposucción` | 25 | review: merge |
| `pre-grabadas` | `pregrabado` | 34 | review: merge |
| `re-establecer` | `restablecer` | 31 | review: merge |
| `cúando` | `cuándo` | 42 | review: merge |
| `paraque` | `para que` | 46 | review: merge |
| `ponchado` | `ponchar` | 26 | review: merge |
| `volvé` | `volver` | 39 | review: merge |
| `adems` | `además` | 40 | review: merge |
| `adviértase` | `advertir` | 43 | review: merge |
| `direcciónes` | `dirección` | 38 | review: merge |
| `empeze` | `empezar` | 43 | review: merge |
| `escúrrela` | `escurrir` | 37 | review: merge |
| `esteroideas` | `esteroideo` | 26 | review: merge |
| `modernísima` | `moderno` | 47 | review: merge |
| `suéltate` | `soltarse` | 41 | review: merge |
| `vestidle` | `vestir` | 41 | review: merge |
| `alagar` | `halagar` | 49 | review: merge |
| `balancéate` | `balancearse` | 38 | review: merge |
| `fijaciónes` | `fijación` | 48 | review: merge |
| `pedrizo` | `pedriza` | 56 | review: merge |
| `pintacarita` | `pintacaritas` | 43 | review: merge |
| `quinolonas` | `quinolona` | 41 | review: merge |
| `acuaticas` | `acuático` | 41 | review: merge |
| `apeguen` | `apegarse` | 38 | review: merge |
| `imigrante` | `inmigrante` | 43 | review: merge |
| `redímeme` | `redimir` | 42 | review: merge |
| `actualícese` | `actualizarse` | 34 | review: merge |
| `hidrátate` | `hidratarse` | 42 | review: merge |
| `pánel` | `panel` | 40 | review: merge |
| `co-autoría` | `coautoría` | 28 | review: merge |
| `espaciadora` | `espaciador` | 35 | review: merge |
| `gigolo` | `gigoló` | 38 | review: merge |
| `faciles` | `fácil` | 35 | review: merge |
| `anti-cáncer` | `anticáncer` | 41 | review: merge |
| `autosostenibl` | `autosostenible` | 36 | review: merge |
| `layouts` | `layout` | 30 | review: merge |
| `anti-bacteriano` | `antibacteriano` | 32 | review: merge |
| `campuse` | `campus` | 40 | review: merge |
| `post-procesado` | `postprocesado` | 34 | review: merge |
| `pre-programadas` | `preprogramado` | 32 | review: merge |
| `re-escribir` | `reescribir` | 34 | review: merge |
| `acompáñe` | `acompañar` | 39 | review: merge |
| `carnecarne` | `carne` | 44 | review: merge |
| `comprarl` | `comprar` | 29 | review: merge |
| `moviéndono` | `moverse` | 34 | review: merge |
| `nacional-socialismo` | `nacionalsocialismo` | 35 | review: merge |
| `re-lanzamiento` | `relanzamiento` | 28 | review: merge |
| `elejir` | `elegir` | 35 | review: merge |
| `solidariedad` | `solidaridad` | 41 | review: merge |
| `étnia` | `etnia` | 48 | review: merge |
| `crep` | `crepe` | 41 | review: merge |
| `enoxaparin` | `enoxaparina` | 44 | review: merge |
| `esphritu` | `espíritu` | 45 | review: merge |
| `hablá` | `hablar` | 47 | review: merge |
| `jázar` | `jázaro` | 44 | review: merge |
| `sométanse` | `someterse` | 37 | review: merge |
| `utilizen` | `utilizar` | 36 | review: merge |
| `alimonar` | `alimonado` | 40 | review: merge |
| `desarollador` | `desarrollador` | 48 | review: merge |
| `diran` | `decir` | 27 | review: merge |
| `décimocuarto` | `decimocuarto` | 37 | review: merge |
| `encuetra` | `encontrar` | 50 | review: merge |
| `envíamos` | `enviar` | 37 | review: merge |
| `financiamento` | `financiamiento` | 37 | review: merge |
| `possibilidad` | `posibilidad` | 45 | review: merge |
| `reconcíliate` | `reconciliarse` | 45 | review: merge |
| `tantísimos` | `tanto` | 62 | review: merge |
| `acídico` | `ácido` | 32 | review: merge |
| `aplicaci` | `aplicación` | 40 | review: merge |
| `capacítese` | `capacitarse` | 35 | review: merge |
| `enróllalo` | `enrollar` | 38 | review: merge |
| `molona` | `molón` | 44 | review: merge |
| `propietário` | `propietario` | 45 | review: merge |
| `simpatiquísimo` | `simpático` | 34 | review: merge |
| `calef` | `calefacción` | 40 | review: merge |
| `dirije` | `dirigir` | 44 | review: merge |
| `economicos` | `económico` | 54 | review: merge |
| `ocación` | `ocasión` | 31 | review: merge |
| `querosén` | `queroseno` | 38 | review: merge |
| `cetera` | `etcétera` | 36 | review: merge |
| `inculcarl` | `inculcar` | 51 | review: merge |
| `nochenoche` | `noche` | 33 | review: merge |
| `solidos` | `sólido` | 40 | review: merge |
| `trabalengua` | `trabalenguas` | 33 | review: merge |
| `auto-percepción` | `autopercepción` | 39 | review: merge |
| `escafoid` | `escafoides` | 50 | review: merge |
| `hooligans` | `hooligan` | 46 | review: merge |
| `multi-táctil` | `multitáctil` | 25 | review: merge |
| `re-evaluar` | `reevaluar` | 38 | review: merge |
| `semi-cubierto` | `semicubierto` | 37 | review: merge |
| `contra-reembolso` | `contrarreembolso` | 37 | review: merge |
| `diakonia` | `diaconía` | 41 | review: merge |
| `sumérgelo` | `sumergir` | 39 | review: merge |
| `alergía` | `alergia` | 38 | review: merge |
| `bonuse` | `bonus` | 49 | review: merge |
| `megawatts` | `megavatio` | 40 | review: merge |
| `proponte` | `proponerse` | 36 | review: merge |
| `quántico` | `cuántico` | 39 | review: merge |
| `resurección` | `resurrección` | 38 | review: merge |
| `videogame` | `videojuego` | 35 | review: merge |
| `asisitir` | `asistir` | 46 | review: merge |
| `autoexcluir` | `autoexcluirse` | 44 | review: merge |
| `fexiblemente` | `flexiblemente` | 43 | review: merge |
| `methylphenidate` | `metilfenidato` | 34 | review: merge |
| `progesterone` | `progesterona` | 36 | review: merge |
| `tabajo` | `trabajo` | 31 | review: merge |
| `bús` | `bus` | 38 | review: merge |
| `enseñaza` | `enseñanza` | 39 | review: merge |
| `estrese` | `estresarse` | 26 | review: merge |
| `fuxia` | `fucsia` | 37 | review: merge |
| `jijiji` | `jiji` | 46 | review: merge |
| `llamadle` | `llamar` | 48 | review: merge |
| `methadone` | `metadona` | 42 | review: merge |
| `remise` | `remís` | 27 | review: merge |
| `rodhio` | `rodio` | 30 | review: merge |
| `apartemento` | `apartamento` | 31 | review: merge |
| `apdo` | `apartado` | 30 | review: merge |
| `bien-estar` | `bienestar` | 45 | review: merge |
| `despojémono` | `despojarse` | 32 | review: merge |
| `nuestr` | `nuestro` | 39 | review: merge |
| `sangresangre` | `sangre` | 38 | review: merge |
| `buganvilia` | `buganvilla` | 50 | review: merge |
| `embalajes` | `embalaje` | 88 | review: merge |
| `norte-este` | `noreste` | 42 | review: merge |
| `valiéndono` | `valerse` | 33 | review: merge |
| `acuarelabl` | `acuarelable` | 35 | review: merge |
| `anti-austeridad` | `antiausteridad` | 28 | review: merge |
| `esperándol` | `esperar` | 25 | review: merge |
| `mantra-s` | `mantra` | 49 | review: merge |
| `desmemoriar` | `desmemoriado` | 46 | review: merge |
| `empavesar` | `empavesado` | 45 | review: merge |
| `frite` | `fritar` | 36 | review: merge |
| `guantero` | `guantera` | 30 | review: merge |
| `incredula` | `incrédulo` | 32 | review: merge |
| `práxis` | `praxis` | 39 | review: merge |
| `telefilm` | `telefilme` | 40 | review: merge |
| `tranquilla` | `tranquilo` | 34 | review: merge |
| `yankis` | `yanqui` | 29 | review: merge |
| `acostúmbrese` | `acostumbrarse` | 46 | review: merge |
| `affidávit` | `afidávit` | 45 | review: merge |
| `amenza` | `amenaza` | 37 | review: merge |
| `aprovado` | `aprobar` | 39 | review: merge |
| `autoimpuesta` | `autoimpuesto` | 30 | review: merge |
| `chlorhexidine` | `clorhexidina` | 37 | review: merge |
| `ciñéndose` | `ceñirse` | 35 | review: merge |
| `cuotidiano` | `cotidiano` | 39 | review: merge |
| `estress` | `estrés` | 47 | review: merge |
| `hornéala` | `hornear` | 56 | review: merge |
| `reabastecido` | `reabastecer` | 44 | review: merge |
| `agítala` | `agitar` | 37 | review: merge |
| `apágalo` | `apagar` | 26 | review: merge |
| `batanar` | `batán` | 54 | review: merge |
| `cdta` | `cucharadita` | 37 | review: merge |
| `concédale` | `conceder` | 35 | review: merge |
| `huéspued` | `huésped` | 38 | review: merge |
| `larguísimos` | `largo` | 42 | review: merge |
| `mójate` | `mojarse` | 38 | review: merge |
| `plantéese` | `plantearse` | 43 | review: merge |
| `pricipal` | `principal` | 40 | review: merge |
| `átate` | `atarse` | 36 | review: merge |
| `aver` | `a ver` | 44 | review: merge |
| `auto-consciente` | `autoconsciente` | 29 | review: merge |
| `corta-césped` | `cortacésped` | 36 | review: merge |
| `sub-tropical` | `subtropical` | 38 | review: merge |
| `ammonite` | `amonita` | 33 | review: merge |
| `bar-b-que` | `barbacoa` | 39 | review: merge |
| `dícel` | `decir` | 40 | review: merge |
| `ergonómica` | `ergonómico` | 51 | review: merge |
| `estilistas` | `estilista` | 40 | review: merge |
| `jóven` | `joven` | 55 | review: merge |
| `vozvoz` | `voz` | 39 | review: merge |
| `estándard` | `estándar` | 34 | review: merge |
| `hotdog` | `hot dog` | 44 | review: merge |
| `neo-colonial` | `neocolonial` | 42 | review: merge |
| `prestándol` | `prestar` | 42 | review: merge |
| `tomaro` | `tomarse` | 25 | review: merge |
| `sustitúyase` | `sustituir` | 44 | review: merge |
| `dialogo` | `diálogo` | 27 | review: merge |
| `itinere` | `in itinere` | 43 | review: merge |
| `kilims` | `kilim` | 34 | review: merge |
| `oxymetazoline` | `oximetazolina` | 40 | review: merge |
| `profesionistas` | `profesionista` | 48 | review: merge |
| `redirijan` | `redirigir` | 42 | review: merge |
| `adjúntelo` | `adjuntar` | 34 | review: merge |
| `dedíquese` | `dedicarse` | 42 | review: merge |
| `enrrollado` | `enrollado` | 37 | review: merge |
| `nuetro` | `nuestro` | 45 | review: merge |
| `usuarixs` | `usuario` | 44 | review: merge |
| `disfrázate` | `disfrazarse` | 36 | review: merge |
| `fribra` | `fibra` | 42 | review: merge |
| `harmónico` | `armónico` | 36 | review: merge |
| `movidito` | `movido` | 43 | review: merge |
| `phising` | `phishing` | 39 | review: merge |
| `arrepiéntase` | `arrepentirse` | 40 | review: merge |
| `balnerario` | `balneario` | 43 | review: merge |
| `anafilaxi` | `anafilaxis` | 28 | review: merge |
| `mañanamañana` | `mañana` | 39 | review: merge |
| `membresías` | `membresía` | 88 | review: merge |
| `pro-bono` | `pro bono` | 42 | review: merge |
| `anti-incendio` | `antiincendios` | 40 | review: merge |
| `bodysuit` | `body` | 36 | review: merge |
| `co-conspirador` | `coconspirador` | 42 | review: merge |
| `jatoba` | `jatobá` | 43 | review: merge |
| `platanito` | `plátano` | 36 | review: merge |
| `yurt` | `yurta` | 34 | review: merge |
| `dabigatr` | `dabigatrán` | 26 | review: merge |
| `eco-sostenible` | `ecosostenible` | 42 | review: merge |
| `gels` | `gel` | 28 | review: merge |
| `oh-oh` | `oh` | 43 | review: merge |
| `torreña` | `torreño` | 34 | review: merge |
| `campesinxs` | `campesino` | 32 | review: merge |
| `comuníquele` | `comunicar` | 34 | review: merge |
| `dulcísimo` | `dulce` | 38 | review: merge |
| `ejecútela` | `ejecutar` | 42 | review: merge |
| `inaguración` | `inauguración` | 33 | review: merge |
| `mátalo` | `matar` | 25 | review: merge |
| `pgina` | `página` | 34 | review: merge |
| `potentísima` | `potente` | 43 | review: merge |
| `psycodelico` | `psicodélico` | 36 | review: merge |
| `rebufar` | `rebufo` | 36 | review: merge |
| `requisite` | `requisito` | 36 | review: merge |
| `autodirigidos` | `autodirigido` | 54 | review: merge |
| `crucificadle` | `crucificar` | 39 | review: merge |
| `eligido` | `elegir` | 37 | review: merge |
| `enjutar` | `enjuto` | 49 | review: merge |
| `folklor` | `folclore` | 47 | review: merge |
| `glissando` | `glisando` | 41 | review: merge |
| `koreano` | `coreano` | 41 | review: merge |
| `naútica` | `náutica` | 44 | review: merge |
| `platforma` | `plataforma` | 33 | review: merge |
| `vistante` | `visitante` | 44 | review: merge |
| `zakaah` | `zakat` | 32 | review: merge |
| `caloroso` | `caluroso` | 36 | review: merge |
| `crowfunding` | `crowdfunding` | 41 | review: merge |
| `enfrentémoslo` | `enfrentar` | 37 | review: merge |
| `gólems` | `gólem` | 43 | review: merge |
| `mantené` | `mantener` | 46 | review: merge |
| `microbial` | `microbiano` | 43 | review: merge |
| `refrigérala` | `refrigerar` | 34 | review: merge |
| `alentejana` | `alentejano` | 31 | review: merge |
| `borreguito` | `borrego` | 29 | review: merge |
| `búscar` | `buscar` | 43 | review: merge |
| `comenzé` | `comenzar` | 34 | review: merge |
| `cuboid` | `cuboide` | 34 | review: merge |
| `desamorar` | `desamor` | 42 | review: merge |
| `dimenhydrinate` | `dimenhidrinato` | 41 | review: merge |
| `disfutar` | `disfrutar` | 37 | review: merge |
| `disponiéndose` | `disponerse` | 46 | review: merge |
| `dándo` | `dar` | 48 | review: merge |
| `fresquísimo` | `fresco` | 41 | review: merge |
| `heparin` | `heparina` | 36 | review: merge |
| `linguística` | `lingüística` | 41 | review: merge |
| `linguístico` | `lingüístico` | 38 | review: merge |
| `morenito` | `moreno` | 38 | review: merge |
| `mostradme` | `mostrar` | 44 | review: merge |
| `netural` | `neutral` | 41 | review: merge |
| `nisiquiera` | `ni siquiera` | 32 | review: merge |
| `nmero` | `número` | 28 | review: merge |
| `personalícela` | `personalizar` | 35 | review: merge |
| `procedimento` | `procedimiento` | 37 | review: merge |
| `pulgs` | `pulgada` | 39 | review: merge |
| `quier` | `querer` | 47 | review: merge |
| `representate` | `representante` | 47 | review: merge |
| `sostenla` | `sostener` | 43 | review: merge |
| `símplemente` | `simplemente` | 41 | review: merge |
| `afrontémoslo` | `afrontar` | 34 | review: merge |
| `canalera` | `canalero` | 25 | review: merge |
| `carenciadas` | `carenciado` | 42 | review: merge |
| `cerdita` | `cerdo` | 36 | review: merge |
| `contrasena` | `contraseña` | 36 | review: merge |
| `cuchiller` | `cuchillería` | 40 | review: merge |
| `desátenlo` | `desatar` | 33 | review: merge |
| `enjuagarla` | `enjuagar` | 36 | review: merge |
| `enstala` | `instalar` | 34 | review: merge |
| `estuprar` | `estupro` | 29 | review: merge |
| `exhortándoos` | `exhortar` | 42 | review: merge |
| `fandoms` | `fandom` | 37 | review: merge |
| `fríela` | `freír` | 46 | review: merge |
| `frótelo` | `frotar` | 32 | review: merge |
| `gravísimas` | `grave` | 80 | review: merge |
| `colorectal` | `colorrectal` | 93 | review: merge |
| `insértese` | `insertar` | 35 | review: merge |
| `interesantísimas` | `interesante` | 34 | review: merge |
| `lubrificar` | `lubricar` | 30 | review: merge |
| `límpio` | `limpio` | 36 | review: merge |
| `manano` | `mañana` | 210 | review: merge |
| `monísimo` | `mono` | 43 | review: merge |
| `mézclela` | `mezclar` | 43 | review: merge |
| `parabenes` | `parabeno` | 47 | review: merge |
| `pronostico` | `pronóstico` | 59 | review: merge |
| `péinate` | `peinarse` | 38 | review: merge |
| `relizar` | `realizar` | 39 | review: merge |
| `sazónalo` | `sazonar` | 40 | review: merge |
| `sometedla` | `someter` | 37 | review: merge |
| `subatendidas` | `subatendido` | 30 | review: merge |
| `sustitúyalo` | `sustituir` | 39 | review: merge |
| `sílica` | `sílice` | 47 | review: merge |
| `sóis` | `ser` | 25 | review: merge |
| `tempranito` | `temprano` | 31 | review: merge |
| `trasládese` | `trasladarse` | 35 | review: merge |
| `trinidade` | `trinidad` | 83 | review: merge |
| `vacúnese` | `vacunarse` | 34 | review: merge |
| `rencontrar` | `reencontrarse` | 36 | review: merge |
| `vestidores` | `vestidor` | 28 | review: merge |
| `beatísima` | `beato` | 40 | review: merge |
| `cantaloupe` | `cantalupo` | 40 | review: merge |
| `corazóncorazón` | `corazón` | 41 | review: merge |
| `destacadas` | `destacado` | 196 | review: merge |
| `digoxin` | `digoxina` | 35 | review: merge |
| `e-bicis` | `e-bici` | 29 | review: merge |
| `eco-sistema` | `ecosistema` | 40 | review: merge |
| `consérvela` | `conservar` | 30 | review: merge |
| `contario` | `contrario` | 33 | review: merge |
| `covertura` | `cobertura` | 35 | review: merge |
| `cámera` | `cámara` | 40 | review: merge |
| `desabrir` | `desabrido` | 59 | review: merge |
| `desosar` | `deshuesar` | 37 | review: merge |
| `detentor` | `detentador` | 43 | review: merge |
| `discrminación` | `discriminación` | 34 | review: merge |
| `echá` | `echar` | 51 | review: merge |
| `engalletadoras` | `engalletadora` | 29 | review: merge |
| `estírese` | `estirarse` | 29 | review: merge |
| `exhibiéndose` | `exhibirse` | 38 | review: merge |
| `fluídez` | `fluidez` | 38 | review: merge |
| `insituto` | `instituto` | 40 | review: merge |
| `intégrelo` | `integrar` | 30 | review: merge |
| `jajajaj` | `jajaja` | 37 | review: merge |
| `kilito` | `kilo` | 32 | review: merge |
| `logeado` | `loguear` | 40 | review: merge |
| `lujazo` | `lujo` | 33 | review: merge |
| `matifica` | `matificar` | 41 | review: merge |
| `mayorcito` | `mayor` | 33 | review: merge |
| `modifíquelo` | `modificar` | 32 | review: merge |
| `mtro` | `maestro` | 35 | review: merge |
| `mudas` | `mudar` | 48 | review: merge |
| `peruviano` | `peruano` | 40 | review: merge |
| `playazo` | `playa` | 41 | review: merge |
| `protectiva` | `protector` | 48 | review: merge |
| `purifícate` | `purificarse` | 39 | review: merge |
| `regálale` | `regalar` | 35 | review: merge |
| `sacadla` | `sacar` | 41 | review: merge |
| `suminístrele` | `suministrar` | 35 | review: merge |
| `testerone` | `testosterona` | 37 | review: merge |
| `transfondo` | `trasfondo` | 33 | review: merge |
| `tóquelo` | `tocar` | 35 | review: merge |
| `valroaciones` | `valoración` | 36 | review: merge |
| `vedlo` | `ver` | 27 | review: merge |
| `voltéala` | `voltear` | 31 | review: merge |
| `átalo` | `atar` | 45 | review: merge |
| `acoje` | `acoger` | 35 | review: merge |
| `aferrándome` | `aferrarse` | 27 | review: merge |
| `alumino` | `aluminio` | 31 | review: merge |
| `analizarlo` | `analizar` | 30 | review: merge |
| `anterógrada` | `anterógrado` | 35 | review: merge |
| `apartadme` | `apartar` | 47 | review: merge |
| `arréglate` | `arreglarse` | 37 | review: merge |
| `blanquito` | `blanco` | 40 | review: merge |
| `brunchs` | `brunch` | 34 | review: merge |
| `clicka` | `clicar` | 39 | review: merge |
| `desenchúfela` | `desenchufar` | 44 | review: merge |
| `deslizándose` | `deslizarse` | 396 | review: merge |
| `dulcísima` | `dulce` | 36 | review: merge |
| `dásela` | `dar` | 36 | review: merge |
| `dúchese` | `ducharse` | 40 | review: merge |
| `edificaos` | `edificar` | 46 | review: merge |
| `exhuberante` | `exuberante` | 38 | review: merge |
| `experienca` | `experiencia` | 46 | review: merge |
| `fruter` | `frutería` | 54 | review: merge |
| `ghrelin` | `grelina` | 33 | review: merge |
| `gruir` | `gruyer` | 52 | review: merge |
| `l-cisteína` | `cisteína` | 35 | review: merge |
| `l-lisina` | `lisina` | 31 | review: merge |
| `l-valina` | `valina` | 36 | review: merge |
| `multi-hilo` | `multihilo` | 38 | review: merge |
| `revestío` | `revestirse` | 32 | review: merge |
| `rogad` | `rogar` | 39 | review: merge |
| `rosuvastatin` | `rosuvastatina` | 44 | review: merge |
| `semi-abierto` | `semiabierto` | 30 | review: merge |
| `sheol` | `seol` | 35 | review: merge |
| `yoghurt` | `yogur` | 28 | review: merge |
| `zakah` | `zakat` | 38 | review: merge |
| `abrumante` | `abrumador` | 42 | review: merge |
| `aceptémoslo` | `aceptar` | 44 | review: merge |
| `amabilísimo` | `amable` | 34 | review: merge |
| `amnéstico` | `amnésico` | 37 | review: merge |
| `atribuído` | `atribuir` | 41 | review: merge |
| `instruído` | `instruir` | 35 | review: merge |
| `jueguito` | `juego` | 42 | review: merge |
| `juzgadle` | `juzgar` | 38 | review: merge |
| `maculosa` | `maculoso` | 35 | review: merge |
| `menthol` | `mentol` | 35 | review: merge |
| `misma` | `mismo` | 54 | review: merge |
| `mismxs` | `mismo` | 37 | review: merge |
| `muéstrenme` | `mostrar` | 37 | review: merge |
| `pagadle` | `pagar` | 30 | review: merge |
| `pendenciar` | `pendencia` | 39 | review: merge |
| `pisicina` | `piscina` | 30 | review: merge |
| `pitbulls` | `pitbull` | 42 | review: merge |
| `postherpética` | `postherpético` | 35 | review: merge |
| `prekindergarten` | `prekínder` | 41 | review: merge |
| `protejer` | `proteger` | 43 | review: merge |
| `rayita` | `raya` | 91 | review: merge |
| `recibidle` | `recibir` | 35 | review: merge |
| `rosto` | `rostro` | 32 | review: merge |
| `sencillísima` | `sencillo` | 31 | review: merge |
| `sidrera` | `sidrero` | 41 | review: merge |
| `sopresa` | `sorpresa` | 42 | review: merge |
| `spaming` | `spam` | 37 | review: merge |
| `sujétela` | `sujetar` | 36 | review: merge |
| `superviviencia` | `supervivencia` | 27 | review: merge |
| `predeterminar` | `predeterminado` | 23,355 | review: merge |
| `el tiempo` | `tiempo` | 16,775 | review: merge |
| `usa` | `estados unidos` | 11,751 | review: merge |
| `dotarse` | `dotar` | 11,167 | review: merge |
| `climatizar` | `climatizado` | 9,533 | review: merge |
| `señora` | `señor` | 10,095 | review: merge |
| `baños` | `baño` | 9,909 | review: merge |
| `acolchar` | `acolchado` | 6,848 | review: merge |
| `zombie` | `zombi` | 5,691 | review: merge |
| `completa` | `completo` | 4,788 | review: merge |
| `celar` | `celo` | 3,042 | review: merge |
| `entendido` | `entender` | 3,427 | review: merge |
| `euros` | `euro` | 3,309 | review: merge |
| `arrepentir` | `arrepentirse` | 2,804 | review: merge |
| `muell#Fem` | `muelle` | 3,202 | review: merge |
| `ovalar` | `ovalado` | 2,705 | review: merge |
| `limarse` | `limar` | 2,670 | review: merge |
| `cabañas` | `cabaña` | 2,770 | review: merge |
| `preestablecer` | `preestablecido` | 2,931 | review: merge |
| `getro#metre` | `gramo` | 2,897 | review: merge |
| `guardado` | `guardar` | 2,704 | review: merge |
| `sudader` | `sudadera` | 2,417 | review: merge |
| `tragaperr` | `tragaperras` | 2,195 | review: merge |
| `arreglado` | `arreglar` | 2,313 | review: merge |
| `estriar` | `estría` | 2,334 | review: merge |
| `parábol` | `parábola` | 2,480 | review: merge |
| `palet` | `palé` | 2,408 | review: merge |
| `closet` | `clóset` | 2,216 | review: merge |
| `estacar` | `estaca` | 2,119 | review: merge |
| `acanalar` | `acanalado` | 2,081 | review: merge |
| `grata` | `grato` | 2,020 | review: merge |
| `estañar` | `estaño` | 1,998 | review: merge |
| `inactivar` | `inactivo` | 2,033 | review: merge |
| `ájuste` | `ajuste` | 1,992 | review: merge |
| `jerez de la frontera` | `jerez` | 2,036 | review: merge |
| `perra` | `perro` | 1,722 | review: merge |
| `satinar` | `satinado` | 1,871 | review: merge |
| `asalariar` | `asalariado` | 1,865 | review: merge |
| `azucarar` | `azucarado` | 1,821 | review: merge |
| `infórmate` | `informarse` | 1,393 | review: merge |
| `licuador` | `licuadora` | 1,818 | review: merge |
| `redonda` | `redondo` | 1,615 | review: merge |
| `estimada` | `estimado` | 1,765 | review: merge |
| `ión` | `ion` | 1,697 | review: merge |
| `holgar` | `holgado` | 1,534 | review: merge |
| `hormiguear` | `hormigueo` | 1,624 | review: merge |
| `amurallar` | `amurallado` | 1,539 | review: merge |
| `salva` | `salvo` | 1,510 | review: merge |
| `amonestado` | `amonestar` | 1,441 | review: merge |
| `singles` | `single` | 1,473 | review: merge |
| `migar` | `miga` | 1,316 | review: merge |
| `bidet` | `bidé` | 1,503 | review: merge |
| `trufar` | `trufa` | 1,482 | review: merge |
| `beba` | `beber` | 1,295 | review: merge |
| `almeria` | `almería` | 1,532 | review: merge |
| `núm` | `número` | 1,262 | review: merge |
| `desolar` | `desolado` | 1,368 | review: merge |
| `manténte` | `mantenerse` | 1,445 | review: merge |
| `descárgate` | `descargar` | 1,116 | review: merge |
| `acorazar` | `acorazado` | 1,197 | review: merge |
| `obstinar` | `obstinado` | 1,177 | review: merge |
| `lycra` | `licra` | 1,278 | review: merge |
| `sabiendas` | `a sabiendas` | 282 | review: merge |
| `guias` | `guía` | 1,213 | review: merge |
| `dándole` | `dar` | 1,235 | review: merge |
| `balcan` | `balcanes` | 1,198 | review: merge |
| `compendiar` | `compendio` | 1,114 | review: merge |
| `usada` | `usado` | 1,130 | review: merge |
| `llámame` | `llamar` | 626 | review: merge |
| `estucar` | `estuco` | 1,130 | review: merge |
| `órdenes` | `orden` | 1,065 | review: merge |
| `características` | `característica` | 1,071 | review: merge |
| `encofrar` | `encofrado` | 1,057 | review: merge |
| `cardiacar` | `cardíaco` | 1,110 | review: merge |
| `clasificadar` | `clasificar` | 1,114 | review: merge |
| `derivo` | `derivar` | 1,168 | review: merge |
| `sexta` | `sexto` | 1,017 | review: merge |
| `los angeles` | `los ángeles` | 1,006 | review: merge |
| `engañado` | `engañar` | 1,116 | review: merge |
| `desenfadar` | `desenfadado` | 954 | review: merge |
| `fresador` | `fresadora` | 1,046 | review: merge |
| `contenidos` | `contenido` | 1,015 | review: merge |
| `teledirigir` | `teledirigido` | 923 | review: merge |
| `escritar` | `escribir` | 1,028 | review: merge |
| `megapíxele` | `megapíxel` | 904 | review: merge |
| `cosechador` | `cosechadora` | 1,052 | review: merge |
| `montacarga` | `montacargas` | 976 | review: merge |
| `on-line` | `online` | 1,079 | review: merge |
| `antedecir` | `antedicho` | 979 | review: merge |
| `hendir` | `hendido` | 920 | review: merge |
| `llena` | `lleno` | 936 | review: merge |
| `castilla-la` | `castilla-la mancha` | 912 | review: merge |
| `monogram` | `monograma` | 1,051 | review: merge |
| `afeitador` | `afeitadora` | 955 | review: merge |
| `metáfor` | `metáfora` | 829 | review: merge |
| `a pesar que` | `a pesar de que` | 1,034 | review: merge |
| `marcapaso` | `marcapasos` | 794 | review: merge |
| `hemoglobin#Maac` | `hemoglobina` | 857 | review: merge |
| `apuestar` | `apostar` | 790 | review: merge |
| `hipervíncu` | `hipervínculo` | 804 | review: merge |
| `pormenorizar` | `pormenorizado` | 748 | review: merge |
| `desgraciar` | `desgraciado` | 683 | review: merge |
| `dí` | `dar` | 671 | review: merge |
| `lencer` | `lencería` | 865 | review: merge |
| `ayúdame` | `ayudar` | 709 | review: merge |
| `descolorir` | `descolorido` | 663 | review: merge |
| `colegiar` | `colegiado` | 912 | review: merge |
| `mejores` | `mejor` | 800 | review: merge |
| `portuguesa` | `portugués` | 807 | review: merge |
| `sixtina` | `sixtino` | 710 | review: merge |
| `tómate` | `tomarse` | 867 | review: merge |
| `yates` | `yate` | 634 | review: merge |
| `ácta` | `acta` | 676 | review: merge |
| `cursivo` | `cursiva` | 878 | review: merge |
| `espinar` | `espino` | 801 | review: merge |
| `interiorlista` | `interiorista` | 694 | review: merge |
| `rotativa` | `rotativo` | 821 | review: merge |
| `cáza` | `caza` | 717 | review: merge |
| `demor` | `demorar` | 674 | review: merge |
| `caminador` | `caminadora` | 618 | review: merge |
| `biogá` | `biogás` | 733 | review: merge |
| `activa` | `activo` | 690 | review: merge |
| `chásis` | `chasis` | 584 | review: merge |
| `preguntas` | `pregunta` | 743 | review: merge |
| `cañas` | `caña` | 688 | review: merge |
| `sra` | `señor` | 717 | review: merge |
| `metros` | `metro` | 657 | review: merge |
| `recogidar` | `recogida` | 876 | review: merge |
| `proporcionarle` | `proporcionar` | 685 | review: merge |
| `florlista` | `florista` | 579 | review: merge |
| `grués` | `grueso` | 510 | review: merge |
| `une` | `unir` | 550 | review: merge |
| `tweets` | `tuit` | 652 | review: merge |
| `estaciones` | `estación` | 549 | review: merge |
| `postr` | `post` | 659 | review: merge |
| `sembrado` | `sembrar` | 549 | review: merge |
| `conífero` | `conífera` | 646 | review: merge |
| `microonda` | `microondas` | 584 | review: merge |
| `seychelle` | `seychelles` | 650 | review: merge |
| `ii guerra mundial` | `segunda guerra mundial` | 590 | review: merge |
| `matamoro` | `matamoros` | 584 | review: merge |
| `prototipar` | `prototipado` | 571 | review: merge |
| `situándose` | `situarse` | 608 | review: merge |
| `cortaviento` | `cortavientos` | 544 | review: merge |
| `deshabitar` | `deshabitado` | 617 | review: merge |
| `notas` | `nota` | 638 | review: merge |
| `fíjate` | `fijarse` | 546 | review: merge |
| `vistas` | `vista` | 621 | review: merge |
| `cuberter` | `cubertería` | 498 | review: merge |
| `vidriar` | `vidriado` | 522 | review: merge |
| `ajetrear` | `ajetreado` | 622 | review: merge |
| `apoyabrazo` | `apoyabrazos` | 514 | review: merge |
| `háganoslo` | `hacer` | 538 | review: merge |
| `puestar` | `puesta` | 578 | review: merge |
| `desnivelar` | `desnivel` | 551 | review: merge |
| `indicada` | `indicado` | 472 | review: merge |
| `instale` | `instalar` | 556 | review: merge |
| `vistasr` | `vista` | 492 | review: merge |
| `amolador` | `amoladora` | 538 | review: merge |
| `desactualizar` | `desactualizado` | 549 | review: merge |
| `tupir` | `tupido` | 559 | review: merge |
| `amistosa` | `amistoso` | 967 | review: merge |
| `mezcle` | `mezclar` | 840 | review: merge |
| `tintorer` | `tintorería` | 512 | review: merge |
| `corrugar` | `corrugado` | 494 | review: merge |
| `desmedir` | `desmedido` | 512 | review: merge |
| `purísimo` | `puro` | 204 | review: merge |
| `expresa` | `expresar` | 490 | review: merge |
| `endemoniar` | `endemoniado` | 498 | review: merge |
| `gafa` | `gafas` | 450 | review: merge |
| `perdir` | `perder` | 501 | review: merge |
| `traslar` | `traslado` | 477 | review: merge |
| `rembolsar` | `reembolsar` | 461 | review: merge |
| `depravar` | `depravado` | 480 | review: merge |
| `enchapar` | `enchapado` | 460 | review: merge |
| `transformándose` | `transformarse` | 455 | review: merge |
| `fland` | `flandes` | 419 | review: merge |
| `extremamente` | `extremadamente` | 439 | review: merge |
| `tazar` | `taza` | 466 | review: merge |
| `sígueme` | `seguir` | 416 | review: merge |
| `lávate` | `lavarse` | 396 | review: merge |
| `nuevas` | `nuevo` | 429 | review: merge |
| `hna` | `hermano` | 395 | review: merge |
| `portafolios` | `portafolio` | 433 | review: merge |
| `estampados` | `estampado` | 444 | review: merge |
| `freidor` | `freidora` | 427 | review: merge |
| `reglar` | `reglado` | 415 | review: merge |
| `croupier` | `crupier` | 382 | review: merge |
| `lubricantes` | `lubricante` | 386 | review: merge |
| `tarífa` | `tarifa` | 413 | review: merge |
| `jaspear` | `jaspeado` | 425 | review: merge |
| `acodar` | `acodado` | 392 | review: merge |
| `corresponderl` | `corresponder` | 395 | review: merge |
| `avícol` | `avícola` | 425 | review: merge |
| `ciudad de buenos aires` | `buenos aires` | 378 | review: merge |
| `lisiar` | `lisiado` | 402 | review: merge |
| `parabe` | `parabeno` | 393 | review: merge |
| `ex jugador` | `exjugador` | 429 | review: merge |
| `vídeos` | `vídeo` | 393 | review: merge |
| `reales#royal` | `real#royal` | 387 | review: merge |
| `corredores` | `corredor` | 394 | review: merge |
| `empedernir` | `empedernido` | 381 | review: merge |
| `serpentino` | `serpentina` | 389 | review: merge |
| `plásticar` | `plástico` | 370 | review: merge |
| `sienta` | `sentar` | 369 | review: merge |
| `tened` | `tener` | 367 | review: merge |
| `colorlista` | `colorista` | 328 | review: merge |
| `muéstrale` | `mostrar` | 370 | review: merge |
| `bur` | `burla` | 357 | review: merge |
| `entrecortar` | `entrecortado` | 364 | review: merge |
| `repujar` | `repujado` | 351 | review: merge |
| `cuadricular` | `cuadriculado` | 347 | review: merge |
| `escabechar` | `escabeche` | 343 | review: merge |
| `ajusr` | `ajuste` | 318 | review: merge |
| `condolencias` | `condolencia` | 324 | review: merge |
| `interculturale` | `intercultural` | 352 | review: merge |
| `aspartame` | `aspartamo` | 349 | review: merge |
| `consientar` | `consentir` | 346 | review: merge |
| `dichas` | `dicho` | 345 | review: merge |
| `veganos` | `vegano` | 375 | review: merge |
| `clickear` | `cliquear` | 180 | review: merge |
| `cohor` | `cohorte` | 343 | review: merge |
| `especializándose` | `especializarse` | 359 | review: merge |
| `conocida` | `conocido` | 379 | review: merge |
| `desenlazar` | `desenlace` | 342 | review: merge |
| `formas` | `forma` | 343 | review: merge |
| `maquilar` | `maquila` | 308 | review: merge |
| `masturbándose` | `masturbarse` | 355 | review: merge |
| `químicar` | `química` | 353 | review: merge |
| `recogedoras-picadoras` | `recogedora-picadora` | 330 | review: merge |
| `carritar` | `carrito` | 349 | review: merge |
| `commodities` | `commodity` | 371 | review: merge |
| `fluor` | `flúor` | 320 | review: merge |
| `concreta` | `concreto` | 344 | review: merge |
| `champagne#Masc` | `champán` | 320 | review: merge |
| `a principio de` | `a principios de` | 310 | review: merge |
| `centrándo` | `centrarse` | 289 | review: merge |
| `ayúdale` | `ayudar` | 299 | review: merge |
| `urticar` | `urticaria` | 323 | review: merge |
| `colposcopía` | `colposcopia` | 269 | review: merge |
| `portacontenedor` | `portacontenedores` | 327 | review: merge |
| `caír` | `caído` | 328 | review: merge |
| `cuéntale` | `contar` | 297 | review: merge |
| `mecedor` | `mecedora` | 293 | review: merge |
| `dinámicar` | `dinámico` | 310 | review: merge |
| `aerolineas argentinas` | `aerolíneas argentinas` | 278 | review: merge |
| `gbit` | `gigabit` | 267 | review: merge |
| `vidar` | `vida` | 310 | review: merge |
| `actar` | `acta` | 274 | review: merge |
| `elfo#gulf` | `elfo` | 254 | review: merge |
| `pediatr` | `pediatría` | 286 | review: merge |
| `íniciado` | `iniciar` | 345 | review: merge |
| `empoder` | `empoderar` | 307 | review: merge |
| `enchilar` | `enchilada` | 296 | review: merge |
| `vanagloriar` | `vanagloriarse` | 293 | review: merge |
| `celebrities` | `celebrity` | 329 | review: merge |
| `conectándose` | `conectarse` | 300 | review: merge |
| `ránking` | `ranking` | 294 | review: merge |
| `temas` | `tema` | 263 | review: merge |
| `grifer` | `grifería` | 299 | review: merge |
| `adecuan` | `adecuar` | 303 | review: merge |
| `cibercriminale` | `cibercriminal` | 269 | review: merge |
| `haced` | `hacer` | 300 | review: merge |
| `adinerar` | `adinerado` | 313 | review: merge |
| `jactar` | `jactarse` | 260 | review: merge |
| `coctele` | `cóctel` | 283 | review: merge |
| `plétor` | `plétora` | 269 | review: merge |
| `proxies` | `proxy` | 265 | review: merge |
| `muéstrate` | `mostrarse` | 272 | review: merge |
| `smoothies` | `smoothie` | 273 | review: merge |
| `añáde` | `añadir` | 294 | review: merge |
| `centrifugador` | `centrifugadora` | 260 | review: merge |
| `dronar` | `dron` | 263 | review: merge |
| `alterna` | `alterno` | 261 | review: merge |
| `adecu` | `adecuar` | 262 | review: merge |
| `buenas` | `bueno` | 262 | review: merge |
| `mordiscar` | `mordisco` | 258 | review: merge |
| `galjanoplastia` | `galvanoplastia` | 272 | review: merge |
| `capital federal` | `buenos aires` | 262 | review: merge |
| `directivar` | `directiva` | 253 | review: merge |
| `policromar` | `policromado` | 238 | review: merge |
| `aguerrir` | `aguerrido` | 244 | review: merge |
| `apartándose` | `apartarse` | 255 | review: merge |
| `impresar` | `impreso` | 225 | review: merge |
| `levántate` | `levantarse` | 231 | review: merge |
| `pruebas` | `prueba` | 271 | review: merge |
| `salvapantalla` | `salvapantallas` | 251 | review: merge |
| `suicidar` | `suicidarse` | 254 | review: merge |
| `bikinis` | `bikini` | 256 | review: merge |
| `llámalo` | `llamar` | 211 | review: merge |
| `quimica` | `química` | 259 | review: merge |
| `trotamundo` | `trotamundos` | 253 | review: merge |
| `recorridar` | `recorrido` | 252 | review: merge |
| `waffles` | `waffle` | 259 | review: merge |
| `alcancer` | `alcance` | 238 | review: merge |
| `duchas` | `ducha` | 259 | review: merge |
| `inclinándose` | `inclinarse` | 227 | review: merge |
| `prácticas` | `práctica` | 246 | review: merge |
| `tácticar` | `táctica` | 245 | review: merge |
| `calefactar` | `calefactado` | 257 | review: merge |
| `exprese` | `expresar` | 222 | review: merge |
| `cambodia` | `camboya` | 240 | review: merge |
| `troquelador` | `troqueladora` | 227 | review: merge |
| `dignar` | `dignarse` | 216 | review: merge |
| `señales` | `señal` | 231 | review: merge |
| `desarrollada` | `desarrollado` | 223 | review: merge |
| `saquir` | `sacar` | 229 | review: merge |
| `atrezzo` | `atrezo` | 218 | review: merge |
| `cortafuego` | `cortafuegos` | 202 | review: merge |
| `tomada` | `tomar` | 214 | review: merge |
| `contraria` | `contrario` | 197 | review: merge |
| `córtala` | `cortar` | 207 | review: merge |
| `rellanar` | `rellano` | 219 | review: merge |
| `altísima` | `alto` | 226 | review: merge |
| `exteriores` | `exterior` | 232 | review: merge |
| `alargue` | `alargar` | 211 | review: merge |
| `descarnar` | `descarnado` | 219 | review: merge |
| `sabinor` | `sino` | 210 | review: merge |
| `acequiar` | `acequia` | 176 | review: merge |
| `aplomar` | `aplomo` | 222 | review: merge |
| `brindarle` | `brindar` | 221 | review: merge |
| `desconsiderar` | `desconsiderado` | 195 | review: merge |
| `desorbitar` | `desorbitado` | 221 | review: merge |
| `encendida` | `encendido` | 204 | review: merge |
| `estetica` | `estética` | 212 | review: merge |
| `plastilin` | `plastilina` | 190 | review: merge |
| `sacacorcho` | `sacacorchos` | 212 | review: merge |
| `mancho` | `mancha` | 182 | review: merge |
| `númer` | `número` | 202 | review: merge |
| `baale` | `baal` | 242 | review: merge |
| `chilena` | `chileno` | 214 | review: merge |
| `ratonero` | `ratonera` | 214 | review: merge |
| `ventiscar` | `ventisca` | 195 | review: merge |
| `otorgándo` | `otorgar` | 149 | review: merge |
| `parilla` | `parrilla` | 193 | review: merge |
| `sentadar` | `sentado` | 201 | review: merge |
| `cuéntame` | `contar` | 167 | review: merge |
| `cára` | `cara` | 183 | review: merge |
| `estadunidens` | `estadounidense` | 207 | review: merge |
| `inversa` | `inverso` | 182 | review: merge |
| `proveniendo` | `provenir` | 169 | review: merge |
| `enséña` | `enseñar` | 165 | review: merge |
| `lentejuelas` | `lentejuela` | 192 | review: merge |
| `topador` | `topadora` | 174 | review: merge |
| `alternativar` | `alternativa` | 189 | review: merge |
| `consiente` | `consciente` | 185 | review: merge |
| `elevada` | `elevado` | 182 | review: merge |
| `emociones` | `emoción` | 204 | review: merge |
| `pruébala` | `probar` | 177 | review: merge |
| `asilar` | `asilado` | 169 | review: merge |
| `consiéntete` | `consentir` | 174 | review: merge |
| `el infierno` | `infierno` | 155 | review: merge |
| `llamarlo` | `llamar` | 163 | review: merge |
| `trasladándose` | `trasladarse` | 148 | review: merge |
| `comora` | `comoras` | 169 | review: merge |
| `estás` | `estar` | 164 | review: merge |
| `no-muertos` | `no muerto` | 190 | review: merge |
| `upgrad` | `upgrade` | 191 | review: merge |
| `espirita` | `espírita` | 161 | review: merge |
| `codecir` | `código` | 182 | review: merge |
| `viser` | `visera` | 160 | review: merge |
| `áseo` | `aseo` | 158 | review: merge |
| `apalache` | `apalaches` | 169 | review: merge |
| `aquitaine` | `aquitania` | 180 | review: merge |
| `circenses` | `circense` | 147 | review: merge |
| `cuantar` | `cuanto` | 156 | review: merge |
| `notificándolo` | `notificar` | 156 | review: merge |
| `siéntate` | `sentarse` | 146 | review: merge |
| `a medida de que` | `a medida que` | 164 | review: merge |
| `electroestático` | `electrostático` | 179 | review: merge |
| `habilita` | `habilitar` | 146 | review: merge |
| `inalterar` | `inalterado` | 146 | review: merge |
| `omegar` | `omega` | 169 | review: merge |
| `postmenopáusica` | `posmenopáusico` | 176 | review: merge |
| `árma` | `arma` | 157 | review: merge |
| `arranquer` | `arrancar` | 150 | review: merge |
| `ayúdala` | `ayudar` | 152 | review: merge |
| `decidl` | `decir` | 159 | review: merge |
| `guíame` | `guiar` | 155 | review: merge |
| `eslor` | `eslora` | 148 | review: merge |
| `famíli` | `familia` | 172 | review: merge |
| `habeas` | `habeas corpus` | 134 | review: merge |
| `incontrolar` | `incontrolado` | 154 | review: merge |
| `nueva` | `nuevo` | 172 | review: merge |
| `visitas` | `visita` | 176 | review: merge |
| `asesoro` | `asesor` | 182 | review: merge |
| `propuestas` | `propuesta` | 149 | review: merge |
| `realístico` | `realista` | 165 | review: merge |
| `regalándole` | `regalar` | 161 | review: merge |
| `consolidándose` | `consolidarse` | 175 | review: merge |
| `puncionar` | `punción` | 139 | review: merge |
| `torrents#railway` | `torrent` | 154 | review: merge |
| `aproximándose` | `aproximarse` | 145 | review: merge |
| `despú` | `después` | 141 | review: merge |
| `precanceros` | `precanceroso` | 157 | review: merge |
| `sueñor` | `sueño` | 142 | review: merge |
| `txakoli` | `chacolí` | 140 | review: merge |
| `inscriptos` | `inscrito` | 164 | review: merge |
| `pitufos` | `pitufo` | 135 | review: merge |
| `sientar` | `sentir` | 167 | review: merge |
| `habitacionale` | `habitacional` | 130 | review: merge |
| `marroquiner` | `marroquinería` | 172 | review: merge |
| `regocijao` | `regocijarse` | 136 | review: merge |
| `relaciones` | `relación` | 175 | review: merge |
| `cibercafés` | `cibercafé` | 137 | review: merge |
| `cierrer` | `cerrar` | 132 | review: merge |
| `descárgala` | `descargar` | 123 | review: merge |
| `escuchas` | `escuchar` | 119 | review: merge |
| `exprésate` | `expresarse` | 109 | review: merge |
| `jardínes` | `jardín` | 149 | review: merge |
| `rompehielo` | `rompehielos` | 137 | review: merge |
| `asistí` | `asistir` | 130 | review: merge |
| `sultana` | `sultán` | 86 | review: merge |
| `antimalwar` | `antimalware` | 147 | review: merge |
| `desbrozador` | `desbrozadora` | 155 | review: merge |
| `fotodinámica` | `fotodinámico` | 133 | review: merge |
| `marcapágina` | `marcapáginas` | 142 | review: merge |
| `cielar` | `cielo` | 148 | review: merge |
| `cálmate` | `calmarse` | 107 | review: merge |
| `inacabar` | `inacabado` | 123 | review: merge |
| `omeg` | `omega` | 139 | review: merge |
| `preclínicos` | `preclínico` | 131 | review: merge |
| `acuícol` | `acuícola` | 118 | review: merge |
| `adoloridos` | `adolorido` | 129 | review: merge |
| `córta` | `cortar` | 115 | review: merge |
| `nórdica` | `nórdico` | 136 | review: merge |
| `autar` | `auto` | 139 | review: merge |
| `compárta` | `compartir` | 136 | review: merge |
| `dalai` | `dalái lama` | 125 | review: merge |
| `redondar` | `redondo` | 129 | review: merge |
| `carib` | `caribe` | 115 | review: merge |
| `cuentas` | `cuenta` | 125 | review: merge |
| `escribiéndo` | `escribir` | 122 | review: merge |
| `monitorean` | `monitorear` | 132 | review: merge |
| `otorgándole` | `otorgar` | 103 | review: merge |
| `rookies` | `rookie` | 114 | review: merge |
| `apoyacabeza` | `apoyacabezas` | 127 | review: merge |
| `elx` | `elche` | 135 | review: merge |
| `identificándose` | `identificarse` | 136 | review: merge |
| `play-offs` | `play-off` | 110 | review: merge |
| `ribera occidental` | `cisjordania` | 117 | review: merge |
| `acordándose` | `acordarse` | 130 | review: merge |
| `coladur` | `coladuría` | 96 | review: merge |
| `guías` | `guía` | 137 | review: merge |
| `hacérnoslo` | `hacer` | 139 | review: merge |
| `menarquía` | `menarquia` | 91 | review: merge |
| `retírelo` | `retirar` | 125 | review: merge |
| `synopsis` | `sinopsis` | 121 | review: merge |
| `ukulele` | `ukelele` | 130 | review: merge |
| `zimbabwe` | `zimbabue` | 128 | review: merge |
| `corregirlo` | `corregir` | 132 | review: merge |
| `lavavajilla` | `lavavajillas` | 127 | review: merge |
| `sabé` | `saber` | 101 | review: merge |
| `beth-lehem` | `belén` | 126 | review: merge |
| `carambolo` | `carambola` | 92 | review: merge |
| `compuesta` | `componer` | 137 | review: merge |
| `desalador` | `desaladora` | 125 | review: merge |
| `encontrada` | `encontrar` | 95 | review: merge |
| `portavela` | `portavelas` | 124 | review: merge |
| `amaos` | `amar` | 115 | review: merge |
| `anisar` | `anisado` | 98 | review: merge |
| `extenuant` | `extenuante` | 129 | review: merge |
| `guarde` | `guardar` | 114 | review: merge |
| `motivarlo` | `motivar` | 109 | review: merge |
| `nicotin` | `nicotina` | 111 | review: merge |
| `pesquer` | `pesquería` | 111 | review: merge |
| `apropiándose` | `apropiarse` | 106 | review: merge |
| `cepilla` | `cepillar` | 109 | review: merge |
| `hipervínculos` | `hipervínculo` | 130 | review: merge |
| `llameno` | `llamar` | 121 | review: merge |
| `máximar` | `máximo` | 128 | review: merge |
| `orzar` | `orzo` | 120 | review: merge |
| `sibilancias` | `sibilancia` | 113 | review: merge |
| `vacia` | `vacío` | 123 | review: merge |
| `ayudas` | `ayuda` | 108 | review: merge |
| `brownies` | `brownie` | 121 | review: merge |
| `hay` | `haber` | 98 | review: merge |
| `infórmale` | `informar` | 110 | review: merge |
| `pruébate` | `probarse` | 95 | review: merge |
| `añadiste` | `añadir` | 106 | review: merge |
| `camióne#Masc` | `camión` | 109 | review: merge |
| `entreguerr` | `entreguerras` | 104 | review: merge |
| `límpialo` | `limpiar` | 118 | review: merge |
| `mauser` | `máuser` | 103 | review: merge |
| `mediopie` | `mediopié` | 117 | review: merge |
| `ordenes` | `orden` | 125 | review: merge |
| `remixe` | `remix` | 106 | review: merge |
| `retroiluminados` | `retroiluminado` | 123 | review: merge |
| `ámame` | `amar` | 109 | review: merge |
| `barbies` | `barbie` | 106 | review: merge |
| `blandita` | `blando` | 101 | review: merge |
| `droides` | `droide` | 114 | review: merge |
| `entera` | `entero` | 103 | review: merge |
| `mancar` | `manco` | 110 | review: merge |
| `micro-onda` | `microondas` | 106 | review: merge |
| `monitoreamos` | `monitorear` | 98 | review: merge |
| `venderdor` | `vendedor` | 119 | review: merge |
| `envuélvete` | `envolver` | 92 | review: merge |
| `estrogens` | `estrógeno` | 87 | review: merge |
| `kazako` | `kazajo` | 127 | review: merge |
| `no-musulmanes` | `musulmán` | 93 | review: merge |
| `obispa` | `obispo` | 90 | review: merge |
| `sommier` | `somier` | 104 | review: merge |
| `superiora` | `superior` | 104 | review: merge |
| `sé` | `saber` | 124 | review: merge |
| `tarjar` | `tarja` | 83 | review: merge |
| `unidos` | `unido` | 114 | review: merge |
| `vístase` | `vestirse` | 107 | review: merge |
| `endócrino` | `endocrino` | 111 | review: merge |
| `espacio-temporales` | `espaciotemporal` | 112 | review: merge |
| `faldita` | `falda` | 80 | review: merge |
| `geminis` | `géminis` | 106 | review: merge |
| `mtrs` | `metro` | 104 | review: merge |
| `plasmodium` | `plasmodio` | 130 | review: merge |
| `recicladore` | `reciclador` | 96 | review: merge |
| `suscribase` | `suscribirse` | 106 | review: merge |
| `colombofilo` | `colombófilo` | 108 | review: merge |
| `factoringlés` | `factoring` | 93 | review: merge |
| `lávame` | `lavar` | 93 | review: merge |
| `muéstrales` | `mostrar` | 101 | review: merge |
| `preséntese` | `presentarse` | 107 | review: merge |
| `recordé` | `recordar` | 113 | review: merge |
| `aní` | `anís` | 86 | review: merge |
| `empúrie` | `ampurias` | 105 | review: merge |
| `inquieta` | `inquieto` | 71 | review: merge |
| `manifiesta` | `manifestar` | 107 | review: merge |
| `quebrantahueso` | `quebrantahuesos` | 101 | review: merge |
| `solfear` | `solfeo` | 93 | review: merge |
| `transformándol` | `transformar` | 87 | review: merge |
| `tórtol` | `tórtola` | 87 | review: merge |
| `yoguis` | `yogui` | 94 | review: merge |
| `acuíco` | `acuícola` | 104 | review: merge |
| `adecuándose` | `adecuarse` | 88 | review: merge |
| `apoyarte` | `apoyar` | 93 | review: merge |
| `carar` | `cara` | 99 | review: merge |
| `clinker` | `clínker` | 96 | review: merge |
| `contrar` | `contrario` | 95 | review: merge |
| `deslízate#drink` | `deslizarse` | 103 | review: merge |
| `juzgados` | `juzgado` | 85 | review: merge |
| `muyahidines` | `muyahidín` | 95 | review: merge |
| `parabola` | `parábola` | 100 | review: merge |
| `asociada` | `asociado` | 84 | review: merge |
| `caed` | `caer` | 105 | review: merge |
| `darwiniana` | `darwiniano` | 80 | review: merge |
| `enseñándo` | `enseñar` | 105 | review: merge |
| `ex asesor` | `asesor` | 98 | review: merge |
| `fija` | `fijo` | 99 | review: merge |
| `miniexcavador` | `miniexcavadora` | 102 | review: merge |
| `plastica` | `plástico` | 91 | review: merge |
| `quejo` | `queja` | 91 | review: merge |
| `realeis` | `real` | 93 | review: merge |
| `apropriados` | `apropiado` | 87 | review: merge |
| `ayúda` | `ayudar` | 84 | review: merge |
| `dígnate` | `dignarse` | 81 | review: merge |
| `integrándose` | `integrarse` | 110 | review: merge |
| `limpiabota` | `limpiabotas` | 86 | review: merge |
| `sólo` | `solo` | 100 | review: merge |
| `alejándose` | `alejarse` | 94 | review: merge |
| `antipersonale` | `antipersonal` | 84 | review: merge |
| `canabinoid` | `cannabinoide` | 96 | review: merge |
| `chava` | `chavo` | 108 | review: merge |
| `fijao` | `fijarse` | 96 | review: merge |
| `frotándose` | `frotar` | 80 | review: merge |
| `liberándose` | `liberarse` | 83 | review: merge |
| `vigia` | `vigía` | 88 | review: merge |
| `visualice` | `visualizar` | 89 | review: merge |
| `acetil` | `acetilo` | 105 | review: merge |
| `actívala` | `activar` | 95 | review: merge |
| `compra-venta` | `compraventa` | 103 | review: merge |
| `conté` | `contar` | 82 | review: merge |
| `copio` | `copia` | 80 | review: merge |
| `déjelo` | `dejar` | 100 | review: merge |
| `esquinera` | `esquinero` | 99 | review: merge |
| `meriendo` | `merienda` | 92 | review: merge |
| `moocs` | `mooc` | 92 | review: merge |
| `neonicotinoid` | `neonicotinoide` | 87 | review: merge |
| `orquíde` | `orquídea` | 92 | review: merge |
| `rine` | `rin` | 93 | review: merge |
| `unámo` | `unirse` | 86 | review: merge |
| `azimo` | `ázimo` | 79 | review: merge |
| `catequinas` | `catequina` | 71 | review: merge |
| `envíel` | `enviar` | 106 | review: merge |
| `lemur` | `lémur` | 100 | review: merge |
| `poneo` | `ponerse` | 92 | review: merge |
| `retírela` | `retirar` | 95 | review: merge |
| `shia` | `chií` | 91 | review: merge |
| `álcance` | `alcance` | 95 | review: merge |
| `angor` | `angora` | 89 | review: merge |
| `ayúdate` | `ayudar` | 74 | review: merge |
| `cantimplor` | `cantimplora` | 72 | review: merge |
| `esperándo` | `esperar` | 69 | review: merge |
| `ex-alumnos` | `exalumno` | 82 | review: merge |
| `fane` | `fan` | 90 | review: merge |
| `izquierr` | `izquierda` | 82 | review: merge |
| `rejuntar` | `rejuntado` | 89 | review: merge |
| `retirándose` | `retirarse` | 81 | review: merge |
| `séquit#Maoc` | `séquito` | 95 | review: merge |
| `vocales` | `vocal` | 79 | review: merge |
| `agrar` | `agrado` | 77 | review: merge |
| `alientar` | `aliento` | 84 | review: merge |
| `aovar` | `aove` | 88 | review: merge |
| `arrodillándose` | `arrodillarse` | 78 | review: merge |
| `ashrams` | `ashram` | 69 | review: merge |
| `autóloga` | `autólogo` | 90 | review: merge |
| `carpinter` | `carpintería` | 71 | review: merge |
| `concediéndole` | `conceder` | 88 | review: merge |
| `concientemente` | `conscientemente` | 89 | review: merge |
| `cubiertos` | `cubierto` | 80 | review: merge |
| `envuélvelo` | `envolver` | 83 | review: merge |
| `etceter` | `etcétera` | 74 | review: merge |
| `importir` | `importe` | 90 | review: merge |
| `memoría` | `memoria` | 90 | review: merge |
| `prefabricados` | `prefabricado` | 75 | review: merge |
| `retírese` | `retirarse` | 84 | review: merge |
| `sentenciado` | `sentenciar` | 99 | review: merge |
| `siento` | `sentir` | 71 | review: merge |
| `antiretroviral` | `antirretroviral` | 87 | review: merge |
| `entere` | `entero` | 76 | review: merge |
| `envuélvela` | `envolver` | 71 | review: merge |
| `eosinofílica` | `eosinofílico` | 73 | review: merge |
| `estratósfera` | `estratosfera` | 82 | review: merge |
| `frambuesas` | `frambuesa` | 79 | review: merge |
| `habiéndole` | `haber` | 76 | review: merge |
| `koricancha` | `coricancha` | 83 | review: merge |
| `portabulto` | `portabultos` | 81 | review: merge |
| `supervilla` | `supervillano` | 80 | review: merge |
| `tómame` | `tomar` | 88 | review: merge |
| `antibacteria` | `antibacteriano` | 73 | review: merge |
| `colócala` | `colocar` | 96 | review: merge |
| `encogiéndose` | `encogerse` | 79 | review: merge |
| `gaseoducto` | `gasoducto` | 80 | review: merge |
| `guárde` | `guardar` | 81 | review: merge |
| `hidraulicos` | `hidráulico` | 75 | review: merge |
| `ilocalizabl` | `ilocalizable` | 70 | review: merge |
| `invitadar` | `invitado` | 99 | review: merge |
| `lávalo` | `lavar` | 95 | review: merge |
| `mediasuela#candle` | `mediasuela` | 89 | review: merge |
| `piramid` | `pirámide` | 65 | review: merge |
| `anti-inflamatorios` | `antiinflamatorio` | 90 | review: merge |
| `arrastrándo` | `arrastrar` | 73 | review: merge |
| `besada` | `besar` | 66 | review: merge |
| `continúa` | `continuar` | 71 | review: merge |
| `disculpas` | `disculpa` | 87 | review: merge |
| `discúlpame` | `disculpar` | 71 | review: merge |
| `enviarle` | `enviar` | 76 | review: merge |
| `fijate` | `fijarse` | 68 | review: merge |
| `gobos` | `gobo` | 67 | review: merge |
| `hidrogele` | `hidrogel` | 72 | review: merge |
| `llamarlas` | `llamar` | 64 | review: merge |
| `marcasa` | `marcasita` | 78 | review: merge |
| `nichrome` | `nicromo` | 70 | review: merge |
| `nómade` | `nómada` | 81 | review: merge |
| `patho` | `pathos` | 83 | review: merge |
| `tomaos` | `tomar` | 76 | review: merge |
| `valvulas` | `válvula` | 70 | review: merge |
| `alejándolo` | `alejar` | 84 | review: merge |
| `antirrobos` | `antirrobo` | 61 | review: merge |
| `autoemple#Maoc` | `autoempleo` | 66 | review: merge |
| `ciegar` | `cegar` | 64 | review: merge |
| `cuénta` | `contar` | 100 | review: merge |
| `cuéntaselo` | `contar` | 58 | review: merge |
| `digitizadore` | `digitalizador` | 65 | review: merge |
| `disculpándose` | `disculparse` | 62 | review: merge |
| `disfrut` | `disfrutar` | 69 | review: merge |
| `encuéntranos` | `encontrar` | 69 | review: merge |
| `guadalajar` | `guadalajara` | 70 | review: merge |
| `hidrolimpiador` | `hidrolimpiadora` | 78 | review: merge |
| `identificatoria` | `identificatorio` | 68 | review: merge |
| `identificándo` | `identificarse` | 69 | review: merge |
| `instalarlo` | `instalar` | 77 | review: merge |
| `marlista` | `marista` | 61 | review: merge |
| `prohibida` | `prohibido` | 71 | review: merge |
| `visbir` | `vista` | 88 | review: merge |
| `zarzamor` | `zarzamora` | 70 | review: merge |
| `étnica` | `étnico` | 66 | review: merge |
| `accesa` | `accesar` | 64 | review: merge |
| `ayúdenos` | `ayudar` | 67 | review: merge |
| `champagnes` | `champán` | 85 | review: merge |
| `cuentar` | `contar` | 72 | review: merge |
| `desvaler` | `desvalido` | 60 | review: merge |
| `determinadas` | `determinado` | 75 | review: merge |
| `facilitándole` | `facilitar` | 60 | review: merge |
| `insidiar` | `insidia` | 67 | review: merge |
| `instantanea` | `instantáneo` | 84 | review: merge |
| `llámala` | `llamar` | 55 | review: merge |
| `machnovista` | `majnovista` | 70 | review: merge |
| `maciza` | `macizo` | 81 | review: merge |
| `muchacha` | `muchacho` | 73 | review: merge |
| `prader` | `pradera` | 65 | review: merge |
| `reinicies` | `reiniciar` | 67 | review: merge |
| `sorprendidar` | `sorprendido` | 72 | review: merge |
| `vestíos` | `vestirse` | 76 | review: merge |
| `visíteno` | `visitar` | 72 | review: merge |
| `volvióse` | `volverse` | 79 | review: merge |
| `alegor` | `alegoría` | 77 | review: merge |
| `asomándose` | `asomarse` | 60 | review: merge |
| `bordados` | `bordado` | 54 | review: merge |
| `cardigans` | `cárdigan` | 79 | review: merge |
| `cdas` | `cucharada` | 79 | review: merge |
| `córte` | `cortar` | 64 | review: merge |
| `detallada` | `detallado` | 63 | review: merge |
| `doradita` | `dorado` | 54 | review: merge |
| `júntate` | `juntarse` | 78 | review: merge |
| `limpiaos` | `limpiarse` | 61 | review: merge |
| `manifestó` | `manifestar` | 71 | review: merge |
| `mariupol` | `mariúpol` | 78 | review: merge |
| `muéstralo` | `mostrar` | 70 | review: merge |
| `obr` | `obra` | 74 | review: merge |
| `pintos` | `pinto` | 54 | review: merge |
| `pre-establecido` | `preestablecido` | 70 | review: merge |
| `pregúntese` | `preguntarse` | 65 | review: merge |
| `relajándose` | `relajarse` | 84 | review: merge |
| `toquer` | `tocar` | 72 | review: merge |
| `transmitirle` | `transmitir` | 66 | review: merge |
| `abre-puertas` | `abrepuertas` | 72 | review: merge |
| `acompáña` | `acompañar` | 62 | review: merge |
| `alérge` | `alérgeno` | 66 | review: merge |
| `asegurándono` | `asegurarse` | 62 | review: merge |
| `correcamino` | `correcaminos` | 68 | review: merge |
| `desearo` | `desear` | 83 | review: merge |
| `escribo` | `escriba` | 75 | review: merge |
| `flamboyan` | `flamboyán` | 51 | review: merge |
| `haciéndole` | `hacer` | 64 | review: merge |
| `invitados` | `invitado` | 63 | review: merge |
| `lávala` | `lavar` | 85 | review: merge |
| `metas` | `meta` | 68 | review: merge |
| `peleter` | `peletería` | 85 | review: merge |
| `pregúntano` | `preguntar` | 56 | review: merge |
| `sensitividad` | `sensibilidad` | 75 | review: merge |
| `socio-ambientales` | `socioambiental` | 67 | review: merge |
| `sonida` | `sonido` | 62 | review: merge |
| `sumergiéndo` | `sumergirse` | 52 | review: merge |
| `trivio` | `trivia` | 69 | review: merge |
| `ultracompacta` | `ultracompacto` | 52 | review: merge |
| `areat` | `areata` | 67 | review: merge |
| `autorespuesta` | `autorrespuesta` | 74 | review: merge |
| `bromelias` | `bromelia` | 68 | review: merge |
| `comodísimas` | `cómodo` | 65 | review: merge |
| `comprometidar` | `comprometido` | 60 | review: merge |
| `consolidadore` | `consolidador` | 57 | review: merge |
| `denominándose` | `denominarse` | 51 | review: merge |
| `eligibilidad` | `elegibilidad` | 72 | review: merge |
| `empujándol` | `empujar` | 65 | review: merge |
| `entrevistas` | `entrevista` | 75 | review: merge |
| `escribid` | `escribir` | 57 | review: merge |
| `galer` | `galería` | 59 | review: merge |
| `grandísimo` | `grande` | 56 | review: merge |
| `habiéndono` | `haber` | 56 | review: merge |
| `jabar` | `ja` | 57 | review: merge |
| `límpiala` | `limpiar` | 85 | review: merge |
| `mantarrayas` | `mantarraya` | 79 | review: merge |
| `matasello` | `matasellos` | 71 | review: merge |
| `mobil-homes` | `mobil-home` | 71 | review: merge |
| `prensaestopa` | `prensaestopas` | 81 | review: merge |
| `reingenier` | `reingeniería` | 69 | review: merge |
| `scandinavia` | `escandinavia` | 82 | review: merge |
| `semiáridos` | `semiárido` | 51 | review: merge |
| `seol#boat` | `seol` | 65 | review: merge |
| `sub-categoría` | `subcategoría` | 68 | review: merge |
| `tranquilízate` | `tranquilizarse` | 41 | review: merge |
| `abrepuerta` | `abrepuertas` | 59 | review: merge |
| `calés` | `calesa` | 57 | review: merge |
| `codicion` | `condición` | 59 | review: merge |
| `desviándose` | `desviarse` | 59 | review: merge |
| `difter` | `difteria` | 58 | review: merge |
| `eicosanoid` | `eicosanoide` | 54 | review: merge |
| `hurde` | `hurdes` | 65 | review: merge |
| `lenceria` | `lencería` | 94 | review: merge |
| `linoléico` | `linoleico` | 63 | review: merge |
| `maternizada` | `maternizado` | 79 | review: merge |
| `multiplicándose` | `multiplicarse` | 61 | review: merge |
| `organizada` | `organizado` | 67 | review: merge |
| `portabotella` | `portabotellas` | 57 | review: merge |
| `pásese` | `pasarse` | 59 | review: merge |
| `rapaces` | `rapaz` | 54 | review: merge |
| `robos` | `robo` | 66 | review: merge |
| `robándole` | `robar` | 75 | review: merge |
| `tripta` | `triptán` | 79 | review: merge |
| `vih-positivos` | `vih-positivo` | 54 | review: merge |
| `antispywar` | `antispyware` | 52 | review: merge |
| `churrasquer` | `churrasquería` | 55 | review: merge |
| `dietar` | `dietario` | 64 | review: merge |
| `gemela` | `gemelo` | 59 | review: merge |
| `higiénico-sanitaria` | `higiénico-sanitario` | 63 | review: merge |
| `jor` | `jora` | 56 | review: merge |
| `manteniéndolo` | `mantener` | 63 | review: merge |
| `niños` | `niño` | 62 | review: merge |
| `orquidea` | `orquídea` | 86 | review: merge |
| `orquideas` | `orquídea` | 63 | review: merge |
| `oísteis` | `oír` | 57 | review: merge |
| `pantallazos` | `pantallazo` | 77 | review: merge |
| `pre-configurado` | `preconfigurar` | 54 | review: merge |
| `pre-diabetes` | `prediabetes` | 49 | review: merge |
| `prontito` | `pronto` | 46 | review: merge |
| `quásar` | `cuásar` | 73 | review: merge |
| `semiprofesionale` | `semiprofesional` | 50 | review: merge |
| `vinale` | `viñales` | 64 | review: merge |
| `adentrándose` | `adentrarse` | 59 | review: merge |
| `agroindustr` | `agroindustria` | 60 | review: merge |
| `amad` | `amar` | 56 | review: merge |
| `antecámar` | `antecámara` | 68 | review: merge |
| `arranqué` | `arranque` | 54 | review: merge |
| `caidos` | `caído` | 54 | review: merge |
| `calentao` | `calentarse` | 64 | review: merge |
| `ciérrela` | `cerrar` | 63 | review: merge |
| `combos` | `combo` | 61 | review: merge |
| `conóceno` | `conocer` | 56 | review: merge |
| `cuyes` | `cuy` | 46 | review: merge |
| `desarrollados` | `desarrollar` | 58 | review: merge |
| `discúlpate` | `disculparse` | 58 | review: merge |
| `ficu` | `ficus` | 50 | review: merge |
| `imprimida` | `imprimir` | 73 | review: merge |
| `leyes fundamentales` | `ley fundamental` | 65 | review: merge |
| `millisecond` | `milisegundo` | 61 | review: merge |
| `moverlo` | `mover` | 43 | review: merge |
| `nofrost` | `no frost` | 59 | review: merge |
| `pasiflor` | `pasiflora` | 55 | review: merge |
| `períor` | `período` | 72 | review: merge |
| `pircar` | `pirca` | 45 | review: merge |
| `pregúnta` | `preguntar` | 50 | review: merge |
| `prepintadas` | `prepintado` | 58 | review: merge |
| `realities` | `reality` | 55 | review: merge |
| `sacrificándose` | `sacrificarse` | 45 | review: merge |
| `subcategor` | `subcategoría` | 72 | review: merge |
| `sucumbio` | `sucumbíos` | 75 | review: merge |
| `suministre` | `suministrar` | 84 | review: merge |
| `superr` | `súper` | 51 | review: merge |
| `viéndose` | `verse` | 55 | review: merge |
| `acuáticas` | `acuático` | 45 | review: merge |
| `afectados` | `afectado` | 47 | review: merge |
| `autoregulación` | `autorregulación` | 52 | review: merge |
| `carcaza` | `carcasa` | 68 | review: merge |
| `ciérrelo` | `cerrar` | 52 | review: merge |
| `cubreobjeto` | `cubreobjetos` | 58 | review: merge |
| `debé` | `deber` | 50 | review: merge |
| `dispon` | `disponer` | 52 | review: merge |
| `engrudar` | `engrudo` | 61 | review: merge |
| `inscribirme` | `inscribirse` | 53 | review: merge |
| `institucionales` | `institucional` | 55 | review: merge |
| `jabones` | `jabón` | 70 | review: merge |
| `mic#Masc` | `micrófono` | 64 | review: merge |
| `multisistémica` | `multisistémico` | 62 | review: merge |
| `pongámoslo` | `poner` | 42 | review: merge |
| `preocupándo` | `preocuparse` | 57 | review: merge |
| `pruéba` | `probar` | 70 | review: merge |
| `págame` | `pagar` | 55 | review: merge |
| `quiebras` | `quiebra` | 53 | review: merge |
| `recibirl` | `recibir` | 55 | review: merge |
| `rogativo` | `rogativa` | 57 | review: merge |
| `specie` | `especie` | 47 | review: merge |
| `sumérge` | `sumergir` | 56 | review: merge |
| `transportines` | `transportín` | 42 | review: merge |
| `volvámo` | `volverse` | 57 | review: merge |
| `acerquémo` | `acercarse` | 56 | review: merge |
| `agrege` | `agregar` | 46 | review: merge |
| `antinflamatoria` | `antiinflamatorio` | 59 | review: merge |
| `autoinfligida` | `autoinfligido` | 46 | review: merge |
| `ceñío` | `ceñirse` | 56 | review: merge |
| `córtate` | `cortarse` | 59 | review: merge |
| `desearle` | `desear` | 60 | review: merge |
| `enferma` | `enfermo` | 51 | review: merge |
| `enfocarno` | `enfocarse` | 42 | review: merge |
| `frutícolas` | `frutícola` | 41 | review: merge |
| `ganader` | `ganadería` | 49 | review: merge |
| `gazebos` | `gazebo` | 52 | review: merge |
| `hormigo` | `hormiga` | 49 | review: merge |
| `imponerl` | `imponer` | 65 | review: merge |
| `intensificándose` | `intensificarse` | 52 | review: merge |
| `jabs` | `jab` | 49 | review: merge |
| `lmnea` | `línea` | 38 | review: merge |
| `manipula` | `manipular` | 51 | review: merge |
| `miniexcavadoras` | `miniexcavadora` | 58 | review: merge |
| `misivo` | `misiva` | 54 | review: merge |
| `máquinas-herramientas` | `máquina herramienta` | 50 | review: merge |
| `márchate` | `marcharse` | 59 | review: merge |
| `nachos` | `nacho` | 62 | review: merge |
| `nanotub` | `nanotubo` | 48 | review: merge |
| `objectos` | `objeto` | 68 | review: merge |
| `otra` | `otro` | 53 | review: merge |
| `preindustriale` | `preindustrial` | 46 | review: merge |
| `puesbir` | `puesta` | 69 | review: merge |
| `sentidos` | `sentido` | 57 | review: merge |
| `sociales` | `social` | 61 | review: merge |
| `taracear` | `taracea` | 54 | review: merge |
| `termoretráctil` | `termorretráctil` | 57 | review: merge |
| `americas` | `américa` | 60 | review: merge |
| `asociándo` | `asociarse` | 49 | review: merge |
| `boter` | `botar` | 66 | review: merge |
| `bucodentale` | `bucodental` | 54 | review: merge |
| `cafetaler` | `cafetalero` | 70 | review: merge |
| `carácteristicas` | `característica` | 51 | review: merge |
| `cerrá` | `cerrar` | 32 | review: merge |
| `congregaos` | `congregarse` | 45 | review: merge |
| `crónicar` | `crónico` | 62 | review: merge |
| `espráis` | `espray` | 46 | review: merge |
| `frutícol` | `frutícola` | 62 | review: merge |
| `mails` | `mail` | 48 | review: merge |
| `mangosteen` | `mangostán` | 64 | review: merge |
| `mieloproliferativas` | `mieloproliferativo` | 51 | review: merge |
| `mitigation` | `mitigación` | 53 | review: merge |
| `modificándose` | `modificar` | 54 | review: merge |
| `muévalo` | `mover` | 42 | review: merge |
| `optómetro` | `optómetra` | 55 | review: merge |
| `outfit#candle` | `outfit` | 53 | review: merge |
| `parqu` | `parque` | 40 | review: merge |
| `pequeñines` | `pequeño` | 48 | review: merge |
| `recuperándose` | `recuperarse` | 51 | review: merge |
| `silenciosa` | `silencioso` | 59 | review: merge |
| `siniestrar` | `siniestrado` | 75 | review: merge |
| `subsidiaridad` | `subsidiariedad` | 58 | review: merge |
| `suplemental` | `suplementario` | 57 | review: merge |
| `trans-pacífico` | `transpacífico` | 51 | review: merge |
| `abrígate` | `abrigarse` | 37 | review: merge |
| `amao` | `amar` | 47 | review: merge |
| `aventurándose` | `aventurarse` | 45 | review: merge |
| `beta-bloqueadores` | `betabloqueador` | 48 | review: merge |
| `cara-a-cara` | `cara a cara` | 48 | review: merge |
| `causándol` | `causar` | 52 | review: merge |
| `ceftriaxone` | `ceftriaxona` | 39 | review: merge |
| `cerrados` | `cerrado` | 38 | review: merge |
| `compartirle` | `compartir` | 60 | review: merge |
| `cubierte` | `cubierta` | 52 | review: merge |
| `dirigido` | `dirigir` | 39 | review: merge |
| `distractore` | `distractor` | 52 | review: merge |
| `encargándo` | `encargarse` | 39 | review: merge |
| `enseñarno` | `enseñar` | 46 | review: merge |
| `esconded` | `esconder` | 54 | review: merge |
| `estremeciéndose` | `estremecerse` | 44 | review: merge |
| `fraganti` | `in fraganti` | 35 | review: merge |
| `hayais` | `haber` | 40 | review: merge |
| `histórico-literaria` | `histórico-literario` | 52 | review: merge |
| `jingl` | `jingle` | 58 | review: merge |
| `lapi` | `lápiz` | 53 | review: merge |
| `madra` | `madrás` | 46 | review: merge |
| `maizena` | `maicena` | 62 | review: merge |
| `masajean` | `masajear` | 47 | review: merge |
| `modernísimo` | `moderno` | 49 | review: merge |
| `monoamino` | `monoamina` | 47 | review: merge |
| `naufragos` | `náufrago` | 50 | review: merge |
| `pasama` | `pasamanos` | 49 | review: merge |
| `plantines` | `plantín` | 45 | review: merge |
| `preséntelo` | `presentar` | 52 | review: merge |
| `principals` | `principal` | 36 | review: merge |
| `páselo` | `pasar` | 52 | review: merge |
| `quitándo` | `quitar` | 54 | review: merge |
| `recordarle` | `recordar` | 51 | review: merge |
| `roso` | `rosa` | 47 | review: merge |
| `semiprivada` | `semiprivado` | 44 | review: merge |
| `smilies` | `smiley` | 43 | review: merge |
| `sra#Fem` | `señor` | 47 | review: merge |
| `traédme` | `traer` | 66 | review: merge |
| `ventilator` | `ventilatorio` | 63 | review: merge |
| `video-vigilancia` | `videovigilancia` | 40 | review: merge |
| `échales` | `echar` | 62 | review: merge |
| `ahorrarl` | `ahorrar` | 46 | review: merge |
| `alantoín` | `alantoína` | 41 | review: merge |
| `bendiciéndo` | `bendecir` | 44 | review: merge |
| `representacióne` | `representación` | 198 | review: merge |
| `calvado` | `calvados` | 204 | review: merge |
| `cerrada` | `cerrado` | 167 | review: merge |
| `psiqui` | `psique` | 134 | review: merge |
| `gymkhana` | `gincana` | 108 | review: merge |
| `potabilizador` | `potabilizadora` | 96 | review: merge |
| `encintador` | `encintadora` | 69 | review: merge |
| `flejador` | `flejadora` | 70 | review: merge |
| `haima` | `jaima` | 67 | review: merge |
| `encajonador` | `encajonadora` | 45 | review: merge |
| `encartonador` | `encartonadora` | 56 | review: merge |
| `eco-responsable` | `ecorresponsable` | 42 | review: merge |
| `iraq` | `irak` | 62 | review: merge |
| `recuérdame` | `recordar` | 191 | review: merge |
| `amores` | `amor` | 212 | review: merge |
| `krav` | `krav maga` | 123 | review: merge |
| `moselle` | `mosela` | 96 | review: merge |
| `parkings` | `parking` | 83 | review: merge |
| `decorativa` | `decorativo` | 83 | review: merge |
| `cister` | `císter` | 63 | review: merge |
| `recuérdal` | `recordar` | 56 | review: merge |
| `permitiéndo` | `permitir` | 75 | review: merge |
| `observatorios` | `observatorio` | 61 | review: merge |
| `moldea` | `moldear` | 47 | review: merge |
| `morenaza` | `moreno` | 62 | review: merge |
| `alejándola` | `alejar` | 59 | review: merge |
| `mástere` | `máster` | 51 | review: merge |
| `paragolpe` | `paragolpes` | 56 | review: merge |
| `exprimero` | `primero` | 57 | review: merge |
| `herrer` | `herrería` | 57 | review: merge |
| `karateka` | `karateca` | 53 | review: merge |
| `metabilito` | `metabolito` | 61 | review: merge |
| `privados` | `privado` | 58 | review: merge |
| `endocarditi` | `endocarditis` | 49 | review: merge |
| `llamándolo` | `llamar` | 46 | review: merge |
| `seguirl` | `seguir` | 58 | review: merge |
| `sujeta` | `sujetar` | 53 | review: merge |
| `apegue` | `apegarse` | 46 | review: merge |
| `arrepiéntete` | `arrepentirse` | 46 | review: merge |
| `cyborgs` | `cíborg` | 48 | review: merge |
| `dividiéndo` | `dividir` | 56 | review: merge |
| `efectuándose` | `efectuar` | 46 | review: merge |
| `empujándolo` | `empujar` | 63 | review: merge |
| `fanartículo` | `fanart` | 47 | review: merge |
| `heridas` | `herida` | 48 | review: merge |
| `jesuítica` | `jesuítico` | 58 | review: merge |
| `prerequisito` | `prerrequisito` | 58 | review: merge |
| `procesarlo` | `procesar` | 48 | review: merge |
| `sexies` | `sexi` | 42 | review: merge |
| `sorpresita` | `sorpresa` | 48 | review: merge |
| `apostoles` | `apóstol` | 54 | review: merge |
| `austro-húngar` | `austrohúngaro` | 45 | review: merge |
| `añadiéndo` | `añadir` | 49 | review: merge |
| `complementándose` | `complementarse` | 51 | review: merge |
| `delgadita` | `delgado` | 48 | review: merge |
| `envíal` | `enviar` | 53 | review: merge |
| `esperándolo` | `esperar` | 51 | review: merge |
| `impedirle` | `impedir` | 53 | review: merge |
| `implicándose` | `implicarse` | 48 | review: merge |
| `incomprender` | `incomprendido` | 53 | review: merge |
| `investigaciónes` | `investigación` | 42 | review: merge |
| `megapíxeles` | `megapíxel` | 48 | review: merge |
| `preparándo` | `prepararse` | 47 | review: merge |
| `quitándose` | `quitarse` | 59 | review: merge |
| `requir` | `requerir` | 49 | review: merge |
| `sunnitas` | `sunita` | 43 | review: merge |
| `sustituyéndola` | `sustituir` | 54 | review: merge |
| `adorne` | `adornar` | 50 | review: merge |
| `autotranspor` | `autotransporte` | 51 | review: merge |
| `cardia` | `cardias` | 60 | review: merge |
| `considerad` | `considerar` | 43 | review: merge |
| `conviertiendo` | `convertir` | 38 | review: merge |
| `espirometr` | `espirometría` | 49 | review: merge |
| `etico` | `ético` | 47 | review: merge |
| `jebuseos` | `jebuseo` | 57 | review: merge |
| `macrólidos` | `macrólido` | 49 | review: merge |
| `mallin` | `mallín` | 51 | review: merge |
| `monoinsaturada` | `monoinsaturado` | 48 | review: merge |
| `numeros` | `número` | 57 | review: merge |
| `ocupada` | `ocupado` | 44 | review: merge |
| `plexiglá` | `plexiglás` | 45 | review: merge |
| `queser` | `quesería` | 51 | review: merge |
| `suabio` | `suabia` | 41 | review: merge |
| `yeguas` | `yegua` | 53 | review: merge |
| `ábrela` | `abrir` | 65 | review: merge |
| `ágave` | `agave` | 49 | review: merge |
| `biomarcadores` | `biomarcador` | 40 | review: merge |
| `bobino` | `bobina` | 38 | review: merge |
| `cabala` | `cábala` | 48 | review: merge |
| `colombianita` | `colombiano` | 53 | review: merge |
| `completándose` | `completar` | 53 | review: merge |
| `cuidad` | `ciudad` | 43 | review: merge |
| `cárgalo` | `cargar` | 56 | review: merge |
| `célebe` | `célebes` | 43 | review: merge |
| `dardanelo` | `dardanelos` | 47 | review: merge |
| `demostrarl` | `demostrar` | 46 | review: merge |
| `dúchate` | `ducharse` | 46 | review: merge |
| `electromágneticas` | `electromagnético` | 45 | review: merge |
| `elevadar` | `elevado` | 44 | review: merge |
| `enseñad` | `enseñar` | 45 | review: merge |
| `fríe` | `freír` | 54 | review: merge |
| `idoneamente` | `idóneamente` | 39 | review: merge |
| `imaginate` | `imaginarse` | 41 | review: merge |
| `impidiéndoles` | `impedir` | 39 | review: merge |
| `intraoperator` | `intraoperatorio` | 39 | review: merge |
| `lavaojo` | `lavaojos` | 54 | review: merge |
| `marxistas-leninista` | `marxista-leninista` | 44 | review: merge |
| `portati` | `portátil` | 43 | review: merge |
| `potabilizadoras` | `potabilizadora` | 48 | review: merge |
| `repartiéndose` | `repartir` | 38 | review: merge |
| `semicurados` | `semicurado` | 45 | review: merge |
| `sitúe` | `situar` | 39 | review: merge |
| `sírvelo` | `servir` | 43 | review: merge |
| `súperr` | `súper` | 56 | review: merge |
| `tambaleándose` | `tambalearse` | 54 | review: merge |
| `teepee` | `tipi` | 49 | review: merge |
| `untabl` | `untable` | 47 | review: merge |
| `étíco` | `ética` | 57 | review: merge |
| `apks` | `apk` | 38 | review: merge |
| `aspartam` | `aspartamo` | 45 | review: merge |
| `cabañita` | `cabaña` | 49 | review: merge |
| `copenague` | `copenhague` | 39 | review: merge |
| `cubiertás` | `cubierta` | 44 | review: merge |
| `descárgatelo` | `descargar` | 46 | review: merge |
| `ensembl` | `ensemble` | 42 | review: merge |
| `enseñársela` | `enseñar` | 41 | review: merge |
| `entregarle` | `entregar` | 49 | review: merge |
| `fórmate` | `formarse` | 56 | review: merge |
| `hidrocarbono` | `hidrocarburo` | 45 | review: merge |
| `holistica` | `holístico` | 36 | review: merge |
| `instálala` | `instalar` | 47 | review: merge |
| `miniseries` | `miniserie` | 43 | review: merge |
| `mosquiteras` | `mosquitera` | 38 | review: merge |
| `multi-compra` | `multicompra` | 42 | review: merge |
| `obligándol` | `obligar` | 49 | review: merge |
| `paisas` | `paisa` | 39 | review: merge |
| `pro-activo` | `proactivo` | 38 | review: merge |
| `sub-menú` | `submenú` | 42 | review: merge |
| `tenerla` | `tener` | 45 | review: merge |
| `tenero` | `tener` | 42 | review: merge |
| `traerlas` | `traer` | 47 | review: merge |
| `transfiére` | `transferir` | 34 | review: merge |
| `ubicándolo` | `ubicar` | 39 | review: merge |
| `wiffi` | `wifi` | 41 | review: merge |
| `adentrándo` | `adentrarse` | 42 | review: merge |
| `agarrándolo` | `agarrar` | 47 | review: merge |
| `alizar` | `alisar` | 46 | review: merge |
| `alumbrarle` | `alumbrar` | 50 | review: merge |
| `araño` | `araña` | 40 | review: merge |
| `bariatrica` | `bariátrico` | 40 | review: merge |
| `besucona` | `besucón` | 43 | review: merge |
| `bisar` | `bis` | 35 | review: merge |
| `cierrar` | `cierre` | 53 | review: merge |
| `consejal` | `concejal` | 41 | review: merge |
| `cuéntales` | `contar` | 41 | review: merge |
| `dadl` | `dar` | 41 | review: merge |
| `decidida` | `decidido` | 42 | review: merge |
| `deséchela` | `desechar` | 38 | review: merge |
| `diciéndo` | `decir` | 42 | review: merge |
| `doodl` | `doodle` | 40 | review: merge |
| `drafts` | `draft` | 38 | review: merge |
| `edifcio` | `edificio` | 41 | review: merge |
| `electroforesi` | `electroforesis` | 49 | review: merge |
| `escribiro` | `escribir` | 37 | review: merge |
| `falencias` | `falencia` | 51 | review: merge |
| `hallándose` | `hallarse` | 40 | review: merge |
| `infrarroja` | `infrarrojo` | 40 | review: merge |
| `introduciéndo` | `introducir` | 42 | review: merge |
| `invítelos` | `invitar` | 38 | review: merge |
| `la negra` | `negro` | 41 | review: merge |
| `lymphoma` | `linfoma` | 39 | review: merge |
| `lápice` | `lápiz` | 36 | review: merge |
| `microbicidas` | `microbicida` | 38 | review: merge |
| `mísmo` | `mismo` | 37 | review: merge |
| `nootropics` | `nootrópico` | 39 | review: merge |
| `organoid` | `organoide` | 36 | review: merge |
| `pouf` | `puf` | 43 | review: merge |
| `rvdo` | `reverendo` | 38 | review: merge |
| `secundariar` | `secundario` | 59 | review: merge |
| `sintéticos` | `sintético` | 46 | review: merge |
| `siéntase` | `sentirse` | 44 | review: merge |
| `subdelegar` | `subdelegado` | 41 | review: merge |
| `subidar` | `subida` | 39 | review: merge |
| `sumate` | `sumarse` | 41 | review: merge |
| `sáname` | `sanar` | 37 | review: merge |
| `tapo` | `tapa` | 50 | review: merge |
| `transmisiónes` | `transmisión` | 51 | review: merge |
| `tómale` | `tomar` | 39 | review: merge |
| `umbos` | `umbo` | 39 | review: merge |
| `vih-positiva` | `vih-positivo` | 50 | review: merge |
| `véis` | `ver` | 38 | review: merge |
| `acantilar` | `acantilado` | 35 | review: merge |
| `adhiérase` | `adherirse` | 35 | review: merge |
| `adánica` | `adánico` | 45 | review: merge |
| `afectarl` | `afectar` | 44 | review: merge |
| `apretadito` | `apretado` | 40 | review: merge |
| `artesanales` | `artesanal` | 39 | review: merge |
| `avísano` | `avisar` | 47 | review: merge |
| `baratísimo` | `barato` | 35 | review: merge |
| `bífida` | `bífido` | 49 | review: merge |
| `churrascaria` | `churrasquería` | 35 | review: merge |
| `commerical` | `comercial` | 32 | review: merge |
| `contacte` | `contactar` | 37 | review: merge |
| `contradiciones` | `contradicción` | 38 | review: merge |
| `contramarchar` | `contramarcha` | 38 | review: merge |
| `contáctame` | `contactar` | 39 | review: merge |
| `cumpleañera` | `cumpleañero` | 48 | review: merge |
| `curcuminoid` | `curcuminoide` | 39 | review: merge |
| `descárgatela` | `descargar` | 45 | review: merge |
| `dichar` | `dicho` | 48 | review: merge |
| `diponible` | `disponible` | 40 | review: merge |
| `encontradas` | `encontrar` | 48 | review: merge |
| `envidio` | `envidia` | 39 | review: merge |
| `estaos` | `estar` | 36 | review: merge |
| `excurciones` | `excursión` | 38 | review: merge |
| `garaj` | `garaje` | 38 | review: merge |
| `gymkana` | `yincana` | 41 | review: merge |
| `hechar` | `echar` | 39 | review: merge |
| `hectar` | `hectárea` | 37 | review: merge |
| `inhalatoria` | `inhalatorio` | 40 | review: merge |
| `inspirarl` | `inspirar` | 41 | review: merge |
| `invítalo` | `invitar` | 48 | review: merge |
| `liberándono` | `liberar` | 46 | review: merge |
| `ltimo` | `último` | 40 | review: merge |
| `necrópoli` | `necrópolis` | 42 | review: merge |
| `organización mundial de salud` | `organización mundial de la salud` | 46 | review: merge |
| `parcializada` | `parcializado` | 34 | review: merge |
| `parteagua` | `parteaguas` | 48 | review: merge |
| `pokémons` | `pokémon` | 44 | review: merge |
| `portaesquí` | `portaesquís` | 46 | review: merge |
| `post-operatorias` | `posoperatorio` | 43 | review: merge |
| `pre-universitario` | `preuniversitario` | 49 | review: merge |
| `pro-ruso` | `prorruso` | 39 | review: merge |
| `propociona` | `proporcionar` | 40 | review: merge |
| `pruébame#pier` | `probar` | 43 | review: merge |
| `psoa` | `psoas` | 32 | review: merge |
| `quizze` | `quiz` | 38 | review: merge |
| `recomiende` | `recomendar` | 40 | review: merge |
| `respalde` | `respaldar` | 35 | review: merge |
| `reverbs` | `reverb` | 37 | review: merge |
| `saldr` | `salir` | 31 | review: merge |
| `servivio` | `servicio` | 35 | review: merge |
| `shamán` | `chamán` | 36 | review: merge |
| `sub-contratista` | `subcontratista` | 40 | review: merge |
| `subutilizados` | `subutilizado` | 34 | review: merge |
| `terpenoid` | `terpenoide` | 47 | review: merge |
| `thinner` | `tíner` | 40 | review: merge |
| `tomamuestr` | `tomamuestras` | 43 | review: merge |
| `traero` | `traer` | 46 | review: merge |
| `tunele` | `túnel` | 44 | review: merge |
| `twit` | `tuit` | 37 | review: merge |
| `ultrarápido` | `ultrarrápido` | 45 | review: merge |
| `accedé` | `acceder` | 39 | review: merge |
| `acendrar` | `acendrado` | 35 | review: merge |
| `acneica` | `acneico` | 44 | review: merge |
| `safeno` | `safena` | 51 | review: merge |
| `granallador` | `granalladora` | 46 | review: merge |
| `post-proceso` | `postproceso` | 39 | review: merge |
| `anti-acné` | `antiacné` | 30 | review: merge |
| `reputar` | `reputado` | 1,345 | review: merge |
| `afamar` | `afamado` | 1,066 | review: merge |
| `obras` | `obra` | 205 | review: merge |
| `volear` | `volea` | 209 | review: merge |
| `sueltar` | `soltar` | 213 | review: merge |
| `buggies` | `buggy` | 193 | review: merge |
| `considerado` | `considerar` | 176 | review: merge |
| `córtalo` | `cortar` | 199 | review: merge |
| `presentes` | `presente` | 147 | review: merge |
| `pechero` | `pechera` | 142 | review: merge |
| `quemagrasa` | `quemagrasas` | 135 | review: merge |
| `currícula` | `currículum` | 129 | review: merge |
| `roba` | `robar` | 142 | review: merge |
| `estados unidos de américa` | `estados unidos` | 4,985 | review: merge |
| `rumania` | `rumanía` | 4,237 | review: merge |
| `qatar` | `catar` | 4,084 | review: merge |
| `compras` | `compra` | 3,632 | review: merge |
| `recambios` | `recambio` | 2,810 | review: merge |
| `continua` | `continuar` | 2,433 | review: merge |
| `campings` | `camping` | 2,118 | review: merge |
| `minas` | `mina` | 1,916 | review: merge |
| `furgonetas` | `furgoneta` | 2,006 | review: merge |
| `limpie` | `limpiar` | 1,898 | review: merge |
| `sentimentales` | `sentimental` | 1,878 | review: merge |
| `bungalows` | `bungalow` | 1,682 | review: merge |
| `he` | `haber` | 1,649 | review: merge |
| `malí` | `mali` | 1,612 | review: merge |
| `impuestos` | `impuesto` | 1,470 | review: merge |
| `caritas` | `cáritas` | 1,455 | review: merge |
| `flojito` | `flojo` | 1,384 | review: merge |
| `magna` | `magno` | 1,322 | review: merge |
| `maestrías` | `maestría` | 1,364 | review: merge |
| `causas` | `causa` | 1,334 | review: merge |
| `amazonia` | `amazonía` | 1,250 | review: merge |
| `asistida` | `asistido` | 1,232 | review: merge |
| `malawi` | `malaui` | 1,167 | review: merge |
| `gipuzkoa` | `guipúzcoa` | 1,216 | review: merge |
| `bahréin` | `baréin` | 1,175 | review: merge |
| `niñera` | `niñero` | 1,052 | review: merge |
| `nueva zelandia` | `nueva zelanda` | 941 | review: merge |
| `albornoces` | `albornoz` | 968 | review: merge |
| `shorts` | `short` | 934 | review: merge |
| `riyal` | `rial` | 927 | review: merge |
| `botswana` | `botsuana` | 806 | review: merge |
| `méjico` | `méxico` | 823 | review: merge |
| `scouts` | `scout` | 873 | review: merge |
| `fogones` | `fogón` | 790 | review: merge |
| `auditorías` | `auditoría` | 708 | review: merge |
| `cruces` | `cruz` | 691 | review: merge |
| `cooperativas` | `cooperativa` | 693 | review: merge |
| `generalidades` | `generalidad` | 670 | review: merge |
| `campesina` | `campesino` | 712 | review: merge |
| `mayas` | `maya` | 657 | review: merge |
| `consultores` | `consultor` | 636 | review: merge |
| `afiliados` | `afiliado` | 646 | review: merge |
| `técnicas` | `técnica` | 614 | review: merge |
| `nena` | `nene` | 542 | review: merge |
| `herrajes` | `herraje` | 517 | review: merge |
| `gráficas` | `gráfica` | 500 | review: merge |
| `vestidos` | `vestido` | 474 | review: merge |
| `adhesivos` | `adhesivo` | 478 | review: merge |
| `bufandas` | `bufanda` | 452 | review: merge |
| `brunei` | `brunéi` | 459 | review: merge |
| `moteles` | `motel` | 439 | review: merge |
| `compatibilidades` | `compatibilidad` | 429 | review: merge |
| `chalets` | `chalet` | 413 | review: merge |
| `bíblica` | `bíblico` | 416 | review: merge |
| `cayos` | `cayo` | 424 | review: merge |
| `gabinetes` | `gabinete` | 411 | review: merge |
| `cristianas` | `cristiano` | 412 | review: merge |
| `condominios` | `condominio` | 402 | review: merge |
| `paquistán` | `pakistán` | 398 | review: merge |
| `marines` | `marine` | 376 | review: merge |
| `bolígrafos` | `bolígrafo` | 391 | review: merge |
| `licenciada` | `licenciado` | 395 | review: merge |
| `suizos` | `suizo` | 359 | review: merge |
| `bobinas` | `bobina` | 401 | review: merge |
| `utilidades` | `utilidad` | 385 | review: merge |
| `pulverizadores` | `pulverizador` | 404 | review: merge |
| `oculta` | `oculto` | 359 | review: merge |
| `cosechadoras` | `cosechadora` | 372 | review: merge |
| `puzzles` | `puzzle` | 352 | review: merge |
| `follando` | `follar` | 341 | review: merge |
| `oíd` | `oír` | 385 | review: merge |
| `snacks` | `snack` | 337 | review: merge |
| `brokers` | `bróker` | 330 | review: merge |
| `pastora` | `pastor` | 306 | review: merge |
| `amueblada` | `amueblado` | 314 | review: merge |
| `videocámaras` | `videocámara` | 305 | review: merge |
| `planeo` | `planear` | 302 | review: merge |
| `alternos` | `alterno` | 304 | review: merge |
| `cargadoras` | `cargadora` | 306 | review: merge |
| `revendedores` | `revendedor` | 303 | review: merge |
| `lápices` | `lápiz` | 294 | review: merge |
| `bisagras` | `bisagra` | 280 | review: merge |
| `bíblicas` | `bíblico` | 296 | review: merge |
| `descargas` | `descarga` | 285 | review: merge |
| `halógenos` | `halógeno` | 308 | review: merge |
| `managers` | `mánager` | 301 | review: merge |
| `adaptadores` | `adaptador` | 290 | review: merge |
| `limpiadores` | `limpiador` | 277 | review: merge |
| `másters` | `máster` | 298 | review: merge |
| `caldeos` | `caldeo` | 284 | review: merge |
| `nacimientos` | `nacimiento` | 294 | review: merge |
| `mamadas` | `mamada` | 292 | review: merge |
| `recubierto` | `recubrir` | 261 | review: merge |
| `averigua` | `averiguar` | 288 | review: merge |
| `hits` | `hit` | 309 | review: merge |
| `pelucas` | `peluca` | 245 | review: merge |
| `habaneras` | `habanera` | 282 | review: merge |
| `al-andalus` | `al-ándalus` | 287 | review: merge |
| `soviets` | `soviet` | 255 | review: merge |
| `conexos` | `conexo` | 260 | review: merge |
| `balanzas` | `balanza` | 263 | review: merge |
| `cubiertas` | `cubierta` | 237 | review: merge |
| `grúas` | `grúa` | 212 | review: merge |
| `torah` | `torá` | 236 | review: merge |
| `biblias` | `biblia` | 235 | review: merge |
| `tumbonas` | `tumbona` | 227 | review: merge |
| `arroyos` | `arroyo` | 238 | review: merge |
| `tarots` | `tarot` | 216 | review: merge |
| `gofres` | `gofre` | 229 | review: merge |
| `regalías` | `regalía` | 210 | review: merge |
| `holandesas` | `holandés` | 241 | review: merge |
| `partituras` | `partitura` | 214 | review: merge |
| `pasiva` | `pasivo` | 212 | review: merge |
| `híbrida` | `híbrido` | 227 | review: merge |
| `maharaja` | `maharajá` | 218 | review: merge |
| `carmelitas` | `carmelita` | 204 | review: merge |
| `alquileres` | `alquiler` | 212 | review: merge |
| `cabezales` | `cabezal` | 200 | review: merge |
| `bahama` | `bahamas` | 187 | review: merge |
| `tintas` | `tinta` | 191 | review: merge |
| `cargadores` | `cargador` | 184 | review: merge |
| `irlandesa` | `irlandés` | 203 | review: merge |
| `pronunciada` | `pronunciar` | 186 | review: merge |
| `esponjas` | `esponja` | 192 | review: merge |
| `inhibidores` | `inhibidor` | 182 | review: merge |
| `sables` | `sable` | 188 | review: merge |
| `safaris` | `safari` | 183 | review: merge |
| `fusibles` | `fusible` | 181 | review: merge |
| `gótica` | `gótico` | 167 | review: merge |
| `seniors` | `sénior` | 181 | review: merge |
| `trailers` | `tráiler` | 174 | review: merge |
| `donuts` | `dónut` | 193 | review: merge |
| `yugoslava` | `yugoslavo` | 193 | review: merge |
| `tetas` | `teta` | 170 | review: merge |
| `críticas` | `crítica` | 162 | review: merge |
| `dunas` | `duna` | 191 | review: merge |
| `imprima` | `imprimir` | 197 | review: merge |
| `planchas` | `plancha` | 180 | review: merge |
| `reconstructiva` | `reconstructivo` | 179 | review: merge |
| `remolques` | `remolque` | 177 | review: merge |
| `garantizada` | `garantizar` | 172 | review: merge |
| `guarderías` | `guardería` | 187 | review: merge |
| `tomad` | `tomar` | 175 | review: merge |
| `procesadoras` | `procesadora` | 195 | review: merge |
| `vedas` | `veda` | 184 | review: merge |
| `girasoles` | `girasol` | 165 | review: merge |
| `oficios` | `oficio` | 177 | review: merge |
| `secadoras` | `secadora` | 191 | review: merge |
| `hidráulicos` | `hidráulico` | 179 | review: merge |
| `nepalesa` | `nepalés` | 174 | review: merge |
| `madrileña` | `madrileño` | 165 | review: merge |
| `andaluza` | `andaluz` | 181 | review: merge |
| `neerlandesas` | `neerlandés` | 172 | review: merge |
| `boloña` | `bolonia` | 169 | review: merge |
| `aduaneros` | `aduanero` | 143 | review: merge |
| `fotográfica` | `fotográfico` | 156 | review: merge |
| `hebillas` | `hebilla` | 151 | review: merge |
| `licenciaturas` | `licenciatura` | 152 | review: merge |
| `magnificat` | `magníficat` | 146 | review: merge |
| `mancuernas` | `mancuerna` | 161 | review: merge |
| `microformatos` | `microformato` | 147 | review: merge |
| `rodillos` | `rodillo` | 154 | review: merge |
| `certificaciones` | `certificación` | 153 | review: merge |
| `conservas` | `conserva` | 141 | review: merge |
| `desagües` | `desagüe` | 152 | review: merge |
| `hebrea` | `hebreo` | 148 | review: merge |
| `lotes` | `lote` | 144 | review: merge |
| `bananas` | `banana` | 135 | review: merge |
| `básculas` | `báscula` | 150 | review: merge |
| `closets` | `clóset` | 153 | review: merge |
| `mezcladores` | `mezclador` | 153 | review: merge |
| `autónomos` | `autónomo` | 130 | review: merge |
| `loba` | `lobo` | 124 | review: merge |
| `cerveceros` | `cervecero` | 132 | review: merge |
| `agroalimentaria` | `agroalimentario` | 139 | review: merge |
| `comparativas` | `comparativa` | 151 | review: merge |
| `localizaciones` | `localización` | 130 | review: merge |
| `manijas` | `manija` | 138 | review: merge |
| `reproductiva` | `reproductivo` | 140 | review: merge |
| `apliques` | `aplique` | 159 | review: merge |
| `escénicas` | `escénico` | 153 | review: merge |
| `oigan` | `oír` | 133 | review: merge |
| `pijamas` | `pijama` | 135 | review: merge |
| `tuercas` | `tuerca` | 158 | review: merge |
| `alcalina` | `alcalino` | 134 | review: merge |
| `iniciados` | `iniciado` | 150 | review: merge |
| `mamelucos` | `mameluco` | 127 | review: merge |
| `refacciones` | `refacción` | 130 | review: merge |
| `reparadora` | `reparador` | 124 | review: merge |
| `bienaventuranzas` | `bienaventuranza` | 125 | review: merge |
| `cepillos` | `cepillo` | 133 | review: merge |
| `cuervos` | `cuervo` | 131 | review: merge |
| `decorativas` | `decorativo` | 118 | review: merge |
| `garantizados` | `garantizar` | 150 | review: merge |
| `mareas` | `marea` | 149 | review: merge |
| `novias` | `novio` | 132 | review: merge |
| `nómadas` | `nómada` | 125 | review: merge |
| `obtendrás` | `obtener` | 124 | review: merge |
| `teletipos` | `teletipo` | 122 | review: merge |
| `catacumbas` | `catacumba` | 125 | review: merge |
| `desnuda` | `desnudo` | 124 | review: merge |
| `guardas` | `guardar` | 119 | review: merge |
| `recomendado` | `recomendar` | 121 | review: merge |
| `compresores` | `compresor` | 123 | review: merge |
| `parkas` | `parka` | 125 | review: merge |
| `pontificias` | `pontificio` | 130 | review: merge |
| `esbozos` | `esbozo` | 118 | review: merge |
| `imaginen` | `imaginar` | 118 | review: merge |
| `muñecos` | `muñeco` | 122 | review: merge |
| `mágicos` | `mágico` | 120 | review: merge |
| `navajas` | `navaja` | 124 | review: merge |
| `beata` | `beato` | 132 | review: merge |
| `bulbos` | `bulbo` | 118 | review: merge |
| `franciscanos` | `franciscano` | 125 | review: merge |
| `fregaderos` | `fregadero` | 110 | review: merge |
| `ingenierías` | `ingeniería` | 128 | review: merge |
| `henificadoras` | `henificadora` | 103 | review: merge |
| `rotaria` | `rotario` | 121 | review: merge |
| `aduanera` | `aduanero` | 103 | review: merge |
| `monederos` | `monedero` | 110 | review: merge |
| `pinceles` | `pincel` | 106 | review: merge |
| `recomendados` | `recomendar` | 103 | review: merge |
| `saunas` | `sauna` | 114 | review: merge |
| `soviéticas` | `soviético` | 97 | review: merge |
| `coleccionables` | `coleccionable` | 97 | review: merge |
| `giratoria` | `giratorio` | 110 | review: merge |
| `humeantes` | `humeante` | 116 | review: merge |
| `lijadoras` | `lijadora` | 106 | review: merge |
| `rusa` | `ruso` | 107 | review: merge |
| `samaritana` | `samaritano` | 95 | review: merge |
| `guerrera` | `guerrero` | 94 | review: merge |
| `fresadoras` | `fresadora` | 100 | review: merge |
| `golondrinas` | `golondrina` | 106 | review: merge |
| `autopartes` | `autoparte` | 108 | review: merge |
| `ingeniera` | `ingeniero` | 117 | review: merge |
| `jardinerías` | `jardinería` | 105 | review: merge |
| `bytes` | `byte` | 123 | review: merge |
| `contratistas` | `contratista` | 108 | review: merge |
| `jardineros` | `jardinero` | 95 | review: merge |
| `hebreas` | `hebreo` | 101 | review: merge |
| `másteres` | `máster` | 96 | review: merge |
| `salesianos` | `salesiano` | 90 | review: merge |
| `deflectores` | `deflector` | 91 | review: merge |
| `lavanderías` | `lavandería` | 97 | review: merge |
| `mercadillos` | `mercadillo` | 100 | review: merge |
| `pasantías` | `pasantía` | 83 | review: merge |
| `excluidos` | `excluir` | 89 | review: merge |
| `ferroviaria` | `ferroviario` | 90 | review: merge |
| `fianzas` | `fianza` | 92 | review: merge |
| `galgos` | `galgo` | 92 | review: merge |
| `gurus` | `gurú` | 87 | review: merge |
| `manillas` | `manilla` | 102 | review: merge |
| `aretes` | `arete` | 99 | review: merge |
| `astros` | `astro` | 86 | review: merge |
| `candelas` | `candela` | 89 | review: merge |
| `catedrales` | `catedral` | 96 | review: merge |
| `cincos` | `cinco` | 97 | review: merge |
| `politécnica` | `politécnico` | 90 | review: merge |
| `rejillas` | `rejilla` | 96 | review: merge |
| `taquillas` | `taquilla` | 92 | review: merge |
| `atlánticos` | `atlántico` | 103 | review: merge |
| `colchones` | `colchón` | 88 | review: merge |
| `invitada` | `invitado` | 96 | review: merge |
| `jerséis` | `jersey` | 85 | review: merge |
| `recopile` | `recopilar` | 91 | review: merge |
| `seleccionados` | `seleccionar` | 95 | review: merge |
| `sillones` | `sillón` | 87 | review: merge |
| `aditiva` | `aditivo` | 87 | review: merge |
| `yoyos` | `yoyó` | 80 | review: merge |
| `alabado` | `alabar` | 81 | review: merge |
| `barandillas` | `barandilla` | 98 | review: merge |
| `conserjes` | `conserje` | 93 | review: merge |
| `frigoríficos` | `frigorífico` | 78 | review: merge |
| `metalúrgica` | `metalúrgico` | 71 | review: merge |
| `moros` | `moro` | 81 | review: merge |
| `zuecos` | `zueco` | 79 | review: merge |
| `abrasivos` | `abrasivo` | 83 | review: merge |
| `clasificados` | `clasificado` | 100 | review: merge |
| `consagrada` | `consagrado` | 91 | review: merge |
| `constructoras` | `constructora` | 107 | review: merge |
| `eólica` | `eólico` | 92 | review: merge |
| `horquillas` | `horquilla` | 97 | review: merge |
| `inalámbricas` | `inalámbrico` | 77 | review: merge |
| `rollos` | `rollo` | 89 | review: merge |
| `arroces` | `arroz` | 91 | review: merge |
| `bandejas` | `bandeja` | 96 | review: merge |
| `botánicos` | `botánico` | 77 | review: merge |
| `cojinetes` | `cojinete` | 87 | review: merge |
| `gaviotas` | `gaviota` | 95 | review: merge |
| `margaritas` | `margarita` | 96 | review: merge |
| `reproduciendo` | `reproducir` | 81 | review: merge |
| `suprimida` | `suprimir` | 92 | review: merge |
| `síndromes` | `síndrome` | 81 | review: merge |
| `ningunos` | `ninguno` | 86 | review: merge |
| `redescubiertas` | `redescubrir` | 83 | review: merge |
| `traumatismos` | `traumatismo` | 86 | review: merge |
| `vectoriales` | `vectorial` | 77 | review: merge |
| `anómalos` | `anómalo` | 74 | review: merge |
| `bandoleras` | `bandolera` | 81 | review: merge |
| `heroica` | `heroico` | 75 | review: merge |
| `licuadoras` | `licuadora` | 78 | review: merge |
| `monografías` | `monografía` | 73 | review: merge |
| `mutantes` | `mutante` | 78 | review: merge |
| `reflectores` | `reflector` | 84 | review: merge |
| `refrigerado` | `refrigerar` | 88 | review: merge |
| `salvadores` | `salvador` | 88 | review: merge |
| `tibetana` | `tibetano` | 83 | review: merge |
| `ultrasonidos` | `ultrasonido` | 86 | review: merge |
| `mormona` | `mormón` | 76 | review: merge |
| `patológica` | `patológico` | 79 | review: merge |
| `personaliza` | `personalizar` | 84 | review: merge |
| `autogas` | `autogás` | 74 | review: merge |
| `bautistas` | `bautista` | 73 | review: merge |
| `biotrituradoras` | `biotrituradora` | 73 | review: merge |
| `dados` | `dado` | 84 | review: merge |
| `desguaces` | `desguace` | 87 | review: merge |
| `guiones` | `guion` | 79 | review: merge |
| `sierva` | `siervo` | 71 | review: merge |
| `clónicas` | `clónico` | 70 | review: merge |
| `criolla` | `criollo` | 91 | review: merge |
| `hidratantes` | `hidratante` | 69 | review: merge |
| `mariachis` | `mariachi` | 74 | review: merge |
| `mezcladoras` | `mezcladora` | 75 | review: merge |
| `anclajes` | `anclaje` | 72 | review: merge |
| `asturiana` | `asturiano` | 76 | review: merge |
| `bujes` | `buje` | 80 | review: merge |
| `camaradas` | `camarada` | 69 | review: merge |
| `hachas` | `hacha` | 67 | review: merge |
| `helénica` | `helénico` | 79 | review: merge |
| `kirguizistán` | `kirguistán` | 94 | review: merge |
| `maracas` | `maraca` | 73 | review: merge |
| `obstructiva` | `obstructivo` | 82 | review: merge |
| `pediátrica` | `pediátrico` | 67 | review: merge |
| `saharauis` | `saharaui` | 73 | review: merge |
| `temáticas` | `temática` | 81 | review: merge |
| `galesa` | `galés` | 63 | review: merge |
| `neumáticas` | `neumático` | 73 | review: merge |
| `aragonesa` | `aragonés` | 84 | review: merge |
| `cancioneros` | `cancionero` | 74 | review: merge |
| `cazadoras` | `cazadora` | 76 | review: merge |
| `hileradoras` | `hileradora` | 61 | review: merge |
| `sustentables` | `sustentable` | 72 | review: merge |
| `teórica` | `teórico` | 75 | review: merge |
| `dentada` | `dentado` | 70 | review: merge |
| `editoriales` | `editorial` | 67 | review: merge |
| `halógena` | `halógeno` | 80 | review: merge |
| `gimnasios` | `gimnasio` | 64 | review: merge |
| `misioneras` | `misionero` | 62 | review: merge |
| `recubrimientos` | `recubrimiento` | 68 | review: merge |
| `sectoriales` | `sectorial` | 71 | review: merge |
| `telenovelas` | `telenovela` | 59 | review: merge |
| `podómetros` | `podómetro` | 63 | review: merge |
| `polarizadas` | `polarizado` | 58 | review: merge |
| `proletaria` | `proletario` | 70 | review: merge |
| `reducida` | `reducido` | 75 | review: merge |
| `registrarme` | `registrarse` | 61 | review: merge |
| `troqueles` | `troquel` | 58 | review: merge |
| `adelfas` | `adelfa` | 58 | review: merge |
| `arados` | `arado` | 71 | review: merge |
| `atajos` | `atajo` | 61 | review: merge |
| `atarazanas` | `atarazana` | 68 | review: merge |
| `barnices` | `barniz` | 61 | review: merge |
| `barredoras` | `barredora` | 68 | review: merge |
| `establos` | `establo` | 71 | review: merge |
| `fideicomisarios` | `fideicomisario` | 66 | review: merge |
| `oídos` | `oído` | 68 | review: merge |
| `relés` | `relé` | 56 | review: merge |
| `solitaria` | `solitario` | 61 | review: merge |
| `ornamentos` | `ornamento` | 59 | review: merge |
| `airbags` | `airbag` | 65 | review: merge |
| `bañeras` | `bañera` | 72 | review: merge |
| `blu-rays` | `blu-ray` | 73 | review: merge |
| `chakras` | `chakra` | 71 | review: merge |
| `clusters` | `clúster` | 58 | review: merge |
| `franciscanas` | `franciscano` | 57 | review: merge |
| `gerberas` | `gerbera` | 62 | review: merge |
| `graduados` | `graduado` | 68 | review: merge |
| `lentejas` | `lenteja` | 57 | review: merge |
| `limpiezas` | `limpieza` | 60 | review: merge |
| `minimiza` | `minimizar` | 55 | review: merge |
| `optimizado` | `optimizar` | 53 | review: merge |
| `pendejas` | `pendejo` | 67 | review: merge |
| `pernos` | `perno` | 60 | review: merge |
| `libretas` | `libreta` | 57 | review: merge |
| `litigios` | `litigio` | 59 | review: merge |
| `miniaturas` | `miniatura` | 66 | review: merge |
| `pelirroja` | `pelirrojo` | 59 | review: merge |
| `abrazaderas` | `abrazadera` | 52 | review: merge |
| `culos` | `culo` | 59 | review: merge |
| `despachos` | `despacho` | 78 | review: merge |
| `freidoras` | `freidora` | 58 | review: merge |
| `gnósticos` | `gnóstico` | 61 | review: merge |
| `huskies` | `husky` | 62 | review: merge |
| `jacobea` | `jacobeo` | 55 | review: merge |
| `mazmorras` | `mazmorra` | 55 | review: merge |
| `temporizadores` | `temporizador` | 56 | review: merge |
| `ajustables` | `ajustable` | 53 | review: merge |
| `amenidades` | `amenidad` | 59 | review: merge |
| `bautizos` | `bautizo` | 60 | review: merge |
| `champús` | `champú` | 50 | review: merge |
| `cualesquier` | `cualquier` | 47 | review: merge |
| `fichajes` | `fichaje` | 56 | review: merge |
| `flaca` | `flaco` | 44 | review: merge |
| `fotocopias` | `fotocopia` | 53 | review: merge |
| `metadatos` | `metadato` | 56 | review: merge |
| `minijuegos` | `minijuego` | 65 | review: merge |
| `molduras` | `moldura` | 52 | review: merge |
| `náuticas` | `náutico` | 45 | review: merge |
| `prefabricadas` | `prefabricado` | 60 | review: merge |
| `restauradores` | `restaurador` | 45 | review: merge |
| `adopciones` | `adopción` | 63 | review: merge |
| `analógicos` | `analógico` | 47 | review: merge |
| `anticoagulantes` | `anticoagulante` | 49 | review: merge |
| `aprendo` | `aprender` | 54 | review: merge |
| `calcule` | `calcular` | 61 | review: merge |
| `copyrights` | `copyright` | 57 | review: merge |
| `corrediza` | `corredizo` | 47 | review: merge |
| `navieras` | `naviera` | 59 | review: merge |
| `ninfas` | `ninfa` | 76 | review: merge |
| `organizados` | `organizado` | 54 | review: merge |
| `pasivas` | `pasivo` | 52 | review: merge |
| `pequín` | `pekín` | 50 | review: merge |
| `pinares` | `pinar` | 65 | review: merge |
| `veleros` | `velero` | 53 | review: merge |
| `alpargatas` | `alpargata` | 54 | review: merge |
| `bravos` | `bravo` | 59 | review: merge |
| `camelias` | `camelia` | 49 | review: merge |
| `carabelas` | `carabela` | 50 | review: merge |
| `clasificatorios` | `clasificatorio` | 52 | review: merge |
| `colonos` | `colono` | 58 | review: merge |
| `contables` | `contable` | 62 | review: merge |
| `convertidores` | `convertidor` | 51 | review: merge |
| `fijas` | `fijo` | 56 | review: merge |
| `gastronómicas` | `gastronómico` | 53 | review: merge |
| `hitlerianas` | `hitleriano` | 52 | review: merge |
| `hídrica` | `hídrico` | 46 | review: merge |
| `llamados` | `llamado` | 59 | review: merge |
| `manantiales` | `manantial` | 51 | review: merge |
| `védica` | `védico` | 54 | review: merge |
| `acuática` | `acuático` | 50 | review: merge |
| `amasadorar` | `amasadora` | 51 | review: merge |
| `aperturas` | `apertura` | 51 | review: merge |
| `concesionarios` | `concesionario` | 48 | review: merge |
| `cordobesa` | `cordobés` | 44 | review: merge |
| `cortadoras` | `cortadora` | 51 | review: merge |
| `cortas` | `corto` | 56 | review: merge |
| `desensiladoras` | `desensiladora` | 43 | review: merge |
| `diabéticos` | `diabético` | 61 | review: merge |
| `machaca` | `machacar` | 56 | review: merge |
| `mamaria` | `mamario` | 48 | review: merge |
| `pintxos` | `pintxo` | 48 | review: merge |
| `recipientes` | `recipiente` | 66 | review: merge |
| `transiciones` | `transición` | 45 | review: merge |
| `vaticana` | `vaticano` | 59 | review: merge |
| `vendas` | `venda` | 59 | review: merge |
| `ártica` | `ártico` | 50 | review: merge |
| `índica` | `índico` | 60 | review: merge |
| `apartahoteles` | `apartahotel` | 52 | review: merge |
| `benemérita` | `benemérito` | 50 | review: merge |
| `hechicera` | `hechicero` | 54 | review: merge |
| `humectadores` | `humectador` | 61 | review: merge |
| `lanceros` | `lancero` | 49 | review: merge |
| `mandalas` | `mandala` | 48 | review: merge |
| `menorquina` | `menorquín` | 55 | review: merge |
| `montañesa` | `montañés` | 45 | review: merge |
| `ornamentales` | `ornamental` | 45 | review: merge |
| `trigésima` | `trigésimo` | 58 | review: merge |
| `arregla` | `arreglar` | 46 | review: merge |
| `biomédica` | `biomédico` | 44 | review: merge |
| `bálsamos` | `bálsamo` | 54 | review: merge |
| `coahuilenses` | `coahuilense` | 41 | review: merge |
| `dossiers` | `dosier` | 47 | review: merge |
| `floristerías` | `floristería` | 53 | review: merge |
| `hemisférica` | `hemisférico` | 56 | review: merge |
| `joysticks` | `joystick` | 46 | review: merge |
| `serrana` | `serrano` | 52 | review: merge |
| `taínos` | `taíno` | 55 | review: merge |
| `trufas` | `trufa` | 52 | review: merge |
| `aperitivos` | `aperitivo` | 48 | review: merge |
| `bolcheviques` | `bolchevique` | 52 | review: merge |
| `burócratas` | `burócrata` | 40 | review: merge |
| `cepas` | `cepa` | 48 | review: merge |
| `comunidad autónoma de madrid` | `comunidad de madrid` | 47 | review: merge |
| `cuchillas` | `cuchilla` | 42 | review: merge |
| `hemorroides` | `hemorroide` | 38 | review: merge |
| `mecanizados` | `mecanizado` | 48 | review: merge |
| `norcorea` | `corea del norte` | 48 | review: merge |
| `ostras` | `ostra` | 46 | review: merge |
| `portadas` | `portada` | 43 | review: merge |
| `reactivos` | `reactivo` | 42 | review: merge |
| `runas` | `runa` | 47 | review: merge |
| `sprints` | `sprint` | 54 | review: merge |
| `crepes` | `crepe` | 40 | review: merge |
| `diuréticos` | `diurético` | 52 | review: merge |
| `elevadores` | `elevador` | 53 | review: merge |
| `estelares` | `estelar` | 41 | review: merge |
| `filetes` | `filete` | 46 | review: merge |
| `galvanizada` | `galvanizar` | 40 | review: merge |
| `góndolas` | `góndola` | 45 | review: merge |
| `limpiadora` | `limpiador` | 48 | review: merge |
| `proyectores` | `proyector` | 58 | review: merge |
| `quística` | `quístico` | 54 | review: merge |
| `recubierta` | `recubrir` | 47 | review: merge |
| `tesorera` | `tesorero` | 53 | review: merge |
| `autoestéreos` | `autoestéreo` | 55 | review: merge |
| `berenjenas` | `berenjena` | 44 | review: merge |
| `bigotes` | `bigote` | 38 | review: merge |
| `búlgara` | `búlgaro` | 36 | review: merge |
| `caballetes` | `caballete` | 42 | review: merge |
| `caracolas` | `caracola` | 34 | review: merge |
| `cenotes` | `cenote` | 42 | review: merge |
| `copiadoras` | `copiadora` | 47 | review: merge |
| `desechabl` | `desechable` | 41 | review: merge |
| `esquís` | `esquí` | 44 | review: merge |
| `gurús` | `gurú` | 47 | review: merge |
| `heladerías` | `heladería` | 37 | review: merge |
| `herencias` | `herencia` | 41 | review: merge |
| `hielos` | `hielo` | 49 | review: merge |
| `hispánica` | `hispánico` | 47 | review: merge |
| `hoteleros` | `hotelero` | 43 | review: merge |
| `huertas` | `huerta` | 51 | review: merge |
| `membranas` | `membrana` | 42 | review: merge |
| `molinillos` | `molinillo` | 45 | review: merge |
| `moras` | `mora` | 41 | review: merge |
| `pantuflas` | `pantufla` | 47 | review: merge |
| `refrigeradores` | `refrigerador` | 46 | review: merge |
| `rellenos` | `relleno` | 50 | review: merge |
| `ribetes` | `ribete` | 44 | review: merge |
| `sevillana` | `sevillano` | 53 | review: merge |
| `shequel` | `séquel` | 49 | review: merge |
| `tamarindos` | `tamarindo` | 38 | review: merge |
| `terapéuticas` | `terapéutico` | 46 | review: merge |
| `tilos` | `tilo` | 53 | review: merge |
| `universos` | `universo` | 48 | review: merge |
| `vacía` | `vacío` | 37 | review: merge |
| `venerables` | `venerable` | 43 | review: merge |
| `vertientes` | `vertiente` | 42 | review: merge |
| `victoriana` | `victoriano` | 40 | review: merge |
| `vizcaína` | `vizcaíno` | 47 | review: merge |
| `adaptadora` | `adaptador` | 37 | review: merge |
| `autocargadores` | `autocargador` | 43 | review: merge |
| `avellanas` | `avellana` | 41 | review: merge |
| `biberones` | `biberón` | 43 | review: merge |
| `mesillas` | `mesilla` | 34 | review: merge |
| `muñequeras` | `muñequera` | 47 | review: merge |
| `nanomateriales` | `nanomaterial` | 40 | review: merge |
| `notaciones` | `notación` | 50 | review: merge |
| `otomana` | `otomano` | 41 | review: merge |
| `potosina` | `potosino` | 55 | review: merge |
| `rasca` | `rascar` | 38 | review: merge |
| `reservaciones` | `reservación` | 41 | review: merge |
| `rieles` | `riel` | 42 | review: merge |
| `riñoner` | `riñonera` | 32 | review: merge |
| `robadas` | `robar` | 45 | review: merge |
| `selvas` | `selva` | 51 | review: merge |
| `sudokus` | `sudoku` | 37 | review: merge |
| `sumergido` | `sumergir` | 34 | review: merge |
| `tapizados` | `tapizado` | 52 | review: merge |
| `tories` | `tory` | 41 | review: merge |
| `tsáchilas` | `tsáchila` | 44 | review: merge |
| `walkietalkie` | `walkie-talkie` | 45 | review: merge |
| `zoogenéticos` | `zoogenético` | 39 | review: merge |
| `resorts` | `resort` | 8,407 | review: merge |
| `gr` | `gres` | 2,746 | review: merge |
| `estandar` | `estandarte` | 1,000 | review: merge |
| `epoxy` | `epoxi` | 522 | review: merge |
| `cashmere` | `cachemir` | 361 | review: merge |
| `aman` | `amar` | 236 | review: merge |
| `osea` | `o sea` | 203 | review: merge |
| `podre` | `poder` | 206 | review: merge |
| `registrese` | `registrarse` | 151 | review: merge |
| `pudding` | `pudin` | 171 | review: merge |
| `supero` | `súper` | 103 | review: merge |
| `best seller` | `bestseller` | 86 | review: merge |
| `encontra` | `encontrar` | 83 | review: merge |
| `enterate` | `enterarse` | 67 | review: merge |
| `tacita` | `taza` | 80 | review: merge |
| `firmo` | `firma` | 64 | review: merge |
| `trate` | `trata` | 74 | review: merge |
| `ayudo` | `ayuda` | 66 | review: merge |
| `fuese` | `ser` | 59 | review: merge |
| `incognita` | `incógnita` | 65 | review: merge |
| `informate` | `informarse` | 64 | review: merge |
| `gane` | `ganar` | 60 | review: merge |
| `alerto` | `alerta` | 49 | review: merge |
| `centrica` | `céntrico` | 52 | review: merge |
| `consulto` | `consulta` | 49 | review: merge |
| `beneficiaria` | `beneficiario` | 57 | review: merge |
| `fortalece` | `fortalecer` | 109 | review: merge |
| `replico` | `réplica` | 105 | review: merge |
| `enviados` | `enviar` | 101 | review: merge |
| `picardie` | `picardía` | 86 | review: merge |
| `recibid` | `recibir` | 67 | review: merge |
| `encuéntrenos` | `encontrar` | 56 | review: merge |
| `ciud` | `ciudad` | 52 | review: merge |
| `ilave` | `llave` | 52 | review: merge |
| `confesaos` | `confesarse` | 51 | review: merge |
| `habiéndola` | `haber` | 51 | review: merge |
| `sorbet` | `sorbete` | 51 | review: merge |
| `buscamina` | `buscaminas` | 50 | review: merge |
| `chupando` | `chupar` | 50 | review: merge |
| `clíck` | `clic` | 50 | review: merge |
| `cuadrícul` | `cuadrícula` | 49 | review: merge |
| `franco-española` | `franco-español` | 49 | review: merge |
| `sonrío` | `sonreír` | 49 | review: merge |
| `hyaluronate` | `hialuronato` | 48 | review: merge |
| `rubéol` | `rubéola` | 48 | review: merge |
| `figuras` | `figura` | 47 | review: merge |
| `finísimas` | `fino` | 47 | review: merge |
| `nanoestructurados` | `nanoestructurado` | 47 | review: merge |
| `pre-pagado` | `prepagado` | 47 | review: merge |
| `relacionándola` | `relacionar` | 47 | review: merge |
| `semiuniversale` | `semiuniversal` | 47 | review: merge |
| `ítems` | `ítem` | 47 | review: merge |
| `cruci` | `viacrucis` | 46 | review: merge |
| `obvia` | `obvio` | 46 | review: merge |
| `pre-ensamblado` | `preensamblado` | 46 | review: merge |
| `fragile` | `frágil` | 45 | review: merge |
| `ganaderia` | `ganadería` | 45 | review: merge |
| `quad-cores` | `quad-core` | 45 | review: merge |
| `disputándose` | `disputar` | 44 | review: merge |
| `gráficar` | `gráfico` | 44 | review: merge |
| `inexcusables` | `inexcusable` | 44 | review: merge |
| `investigativa` | `investigativo` | 44 | review: merge |
| `maldiv` | `maldivas` | 44 | review: merge |
| `motoguadañas` | `motoguadaña` | 44 | review: merge |
| `pre-estreno` | `preestreno` | 44 | review: merge |
| `quirúrgicas` | `quirúrgico` | 44 | review: merge |
| `reemplazándo` | `reemplazar` | 44 | review: merge |
| `asesorarl` | `asesorar` | 43 | review: merge |
| `ductu` | `ductus` | 43 | review: merge |
| `fotometr` | `fotometría` | 43 | review: merge |
| `integrándo` | `integrar` | 43 | review: merge |
| `intersectoriale` | `intersectorial` | 43 | review: merge |
| `invíte` | `invitar` | 43 | review: merge |
| `labores` | `labor` | 43 | review: merge |
| `pesco` | `pesca` | 43 | review: merge |
| `pro-social` | `prosocial` | 43 | review: merge |
| `pruébame` | `probar` | 43 | review: merge |
| `reservadar` | `reservado` | 43 | review: merge |
| `saciao` | `saciar` | 43 | review: merge |
| `socio-histórico` | `sociohistórico` | 43 | review: merge |
| `tomándo` | `tomar` | 43 | review: merge |
| `anti-oxidación` | `antioxidación` | 42 | review: merge |
| `conocerl` | `conocer` | 42 | review: merge |
| `disfor` | `disforia` | 42 | review: merge |
| `engrandeciéndose` | `engrandecer` | 42 | review: merge |
| `haciendolo` | `hacer` | 42 | review: merge |
| `jaculatorio` | `jaculatoria` | 42 | review: merge |
| `kois` | `koi` | 42 | review: merge |
| `linalool` | `linalol` | 42 | review: merge |
| `ofrécele` | `ofrecer` | 42 | review: merge |
| `pre-cargado` | `precargar` | 42 | review: merge |
| `rotas` | `roto` | 42 | review: merge |
| `trolle` | `trol` | 42 | review: merge |
| `liberado` | `liberar` | 46 | review: merge |
| `chaquetita` | `chaqueta` | 41 | review: merge |
| `chinar` | `chino` | 41 | review: merge |
| `criminar` | `crimen` | 41 | review: merge |
| `densitometr` | `densitometría` | 41 | review: merge |
| `engruesar` | `engrosar` | 41 | review: merge |
| `estados-unidos` | `estados unidos` | 41 | review: merge |
| `jaimas` | `jaima` | 41 | review: merge |
| `ligerísimo` | `ligero` | 41 | review: merge |
| `mseg` | `milisegundo` | 41 | review: merge |
| `multirotor` | `multirrotor` | 41 | review: merge |
| `otros` | `otro` | 41 | review: merge |
| `pancito` | `pan` | 41 | review: merge |
| `permanence` | `permanecer` | 41 | review: merge |
| `quedémo` | `quedarse` | 41 | review: merge |
| `restoranes` | `restorán` | 41 | review: merge |
| `sujetalibro` | `sujetalibros` | 41 | review: merge |
| `trabajos` | `trabajo` | 41 | review: merge |
| `tratados` | `tratado` | 41 | review: merge |
| `trigonometr` | `trigonometría` | 41 | review: merge |
| `adaptogénica` | `adaptogénico` | 40 | review: merge |
| `aliarno` | `aliarse` | 40 | review: merge |
| `aléjense` | `alejarse` | 40 | review: merge |
| `autoajustabl` | `autoajustable` | 40 | review: merge |
| `avar` | `ávaro` | 40 | review: merge |
| `beagl` | `beagle` | 40 | review: merge |
| `cabinada` | `cabinado` | 40 | review: merge |
| `cocalera` | `cocalero` | 40 | review: merge |
| `comunicarl` | `comunicar` | 40 | review: merge |
| `cror` | `crore` | 40 | review: merge |
| `dedicándo` | `dedicarse` | 40 | review: merge |
| `desarrolar` | `desarrollar` | 40 | review: merge |
| `envíenoslo` | `enviar` | 40 | review: merge |
| `estétíca` | `estética` | 40 | review: merge |
| `feromonas` | `feromona` | 40 | review: merge |
| `galaaditas` | `galaadita` | 40 | review: merge |
| `gallería` | `galería` | 40 | review: merge |
| `graficas` | `gráfica` | 40 | review: merge |
| `inspírate` | `inspirarse` | 40 | review: merge |
| `institucionalés` | `institucional` | 40 | review: merge |
| `irakí` | `iraquí` | 40 | review: merge |
| `lacaniana` | `lacaniano` | 40 | review: merge |
| `limpiafondo` | `limpiafondos` | 40 | review: merge |
| `loquita` | `loco` | 40 | review: merge |
| `ltima` | `último` | 40 | review: merge |
| `marqueter` | `marquetería` | 40 | review: merge |
| `máter` | `alma máter` | 40 | review: merge |
| `notifica` | `notificar` | 40 | review: merge |
| `nulípar` | `nulípara` | 40 | review: merge |
| `opas` | `opa` | 40 | review: merge |
| `orofaríngea` | `orofaríngeo` | 40 | review: merge |
| `pelargonium` | `pelargonio` | 40 | review: merge |
| `pesona` | `persona` | 40 | review: merge |
| `poducto` | `producto` | 40 | review: merge |
| `portalámpar` | `portalámparas` | 40 | review: merge |
| `pre-pagadas` | `prepagado` | 40 | review: merge |
| `prendiéndole` | `prender` | 40 | review: merge |
| `prepararl` | `preparar` | 40 | review: merge |
| `puertecita` | `puerta` | 40 | review: merge |
| `ransomwar` | `ransomware` | 40 | review: merge |
| `reconciliao` | `reconciliarse` | 40 | review: merge |
| `restaur` | `restaurante` | 40 | review: merge |
| `hombr` | `hombría` | 30 | review: merge |
| `bazucar` | `bazuca` | 44 | review: merge |
| `salariar` | `-` | 20 | review: merge |
| `canana` | `-` | 21 | review: merge |
| `america` | `américa` | 8,400 | accented spelling 58,474 vs 8,400 |
| `jose` | `josé` | 6,506 | accented spelling 77,291 vs 6,506 |
| `union` | `unión` | 5,933 | accented spelling 96,302 vs 5,933 |
| `via` | `vía` | 5,830 | accented spelling 159,059 vs 5,830 |
| `amsterdam` | `ámsterdam` | 5,827 | accented spelling 52,364 vs 5,827 |
| `canada` | `canadá` | 5,136 | accented spelling 93,989 vs 5,136 |
| `menu` | `menú` | 4,990 | accented spelling 138,396 vs 4,990 |
| `mas` | `más` | 4,753 | accented spelling 7,776,626 vs 4,753 |
| `angel` | `ángel` | 4,501 | accented spelling 111,406 vs 4,501 |
| `cardiaco` | `cardíaco` | 3,765 | accented spelling 32,074 vs 3,765 |
| `dragon` | `dragón` | 3,685 | accented spelling 21,491 vs 3,685 |
| `milan` | `milán` | 3,306 | accented spelling 53,105 vs 3,306 |
| `peru` | `perú` | 3,182 | accented spelling 75,832 vs 3,182 |
| `extension` | `extensión` | 2,803 | accented spelling 177,237 vs 2,803 |
| `aaron` | `aarón` | 2,409 | accented spelling 19,582 vs 2,409 |
| `television` | `televisión` | 2,313 | accented spelling 165,743 vs 2,313 |
| `angeles` | `ángel` | 2,253 | accented spelling 51,357 vs 2,253 |
| `bahia` | `bahía` | 2,190 | accented spelling 49,080 vs 2,190 |
| `napoles` | `nápoles` | 2,095 | accented spelling 14,811 vs 2,095 |
| `raices` | `raíz` | 1,888 | accented spelling 19,894 vs 1,888 |
| `heroes` | `héroe` | 1,756 | accented spelling 9,246 vs 1,756 |
| `fusion` | `fusión` | 1,709 | accented spelling 33,761 vs 1,709 |
| `malaga` | `málaga` | 1,676 | accented spelling 64,639 vs 1,676 |
| `garcia` | `garcía` | 1,655 | accented spelling 20,317 vs 1,655 |
| `continue` | `continuar` | 1,640 | accented spelling 8,518 vs 1,640 |
| `poliester` | `poliéster` | 1,582 | accented spelling 23,761 vs 1,582 |
| `record` | `récord` | 1,426 | accented spelling 26,552 vs 1,426 |
| `merida` | `mérida` | 1,413 | accented spelling 8,984 vs 1,413 |
| `carbon` | `carbón` | 1,402 | accented spelling 26,981 vs 1,402 |
| `sidney` | `sídney` | 1,400 | accented spelling 14,042 vs 1,400 |
| `martinez` | `martínez` | 1,382 | accented spelling 11,083 vs 1,382 |
| `mansion` | `mansión` | 1,324 | accented spelling 11,459 vs 1,324 |
| `genesis` | `génesis` | 1,252 | accented spelling 13,392 vs 1,252 |
| `coctel` | `cóctel` | 1,242 | accented spelling 15,654 vs 1,242 |
| `replica` | `réplica` | 1,197 | accented spelling 9,779 vs 1,197 |
| `medellin` | `medellín` | 1,169 | accented spelling 13,485 vs 1,169 |
| `item` | `ítem` | 1,167 | accented spelling 9,076 vs 1,167 |
| `optima` | `óptimo` | 1,124 | accented spelling 25,084 vs 1,124 |
| `precision` | `precisión` | 1,076 | accented spelling 104,426 vs 1,076 |
| `oregon` | `oregón` | 1,065 | accented spelling 9,260 vs 1,065 |
| `guardian` | `guardián` | 1,048 | accented spelling 9,554 vs 1,048 |
| `rincon` | `rincón` | 1,047 | accented spelling 31,160 vs 1,047 |
| `canton` | `cantón` | 1,005 | accented spelling 11,316 vs 1,005 |
| `peninsula` | `península` | 940 | accented spelling 19,087 vs 940 |
| `cordoba` | `córdoba` | 906 | accented spelling 28,727 vs 906 |
| `division` | `división` | 882 | accented spelling 64,657 vs 882 |
| `habitat` | `hábitat` | 880 | accented spelling 17,202 vs 880 |
| `balcon` | `balcón` | 865 | accented spelling 81,646 vs 865 |
| `automaticamente` | `automáticamente` | 858 | accented spelling 134,050 vs 858 |
| `pokemon` | `pokémon` | 854 | accented spelling 11,039 vs 854 |
| `toner` | `tóner` | 849 | accented spelling 5,683 vs 849 |
| `iguazu` | `iguazú` | 822 | accented spelling 4,151 vs 822 |
| `galeria` | `galería` | 793 | accented spelling 71,173 vs 793 |
| `espiritu` | `espíritu` | 792 | accented spelling 159,602 vs 792 |
| `sanchez` | `sánchez` | 791 | accented spelling 10,735 vs 791 |
| `tecnicos` | `técnico` | 772 | accented spelling 48,546 vs 772 |
| `africa` | `áfrica` | 770 | accented spelling 68,633 vs 770 |
| `neon` | `neón` | 769 | accented spelling 4,537 vs 769 |
| `modem` | `módem` | 756 | accented spelling 5,889 vs 756 |
| `cristobal` | `cristóbal` | 753 | accented spelling 5,931 vs 753 |
| `proximamente` | `próximamente` | 748 | accented spelling 6,533 vs 748 |
| `cache` | `caché` | 747 | accented spelling 12,830 vs 747 |
| `avila` | `ávila` | 719 | accented spelling 4,510 vs 719 |
| `hare` | `hacer` | 708 | accented spelling 10,328 vs 708 |
| `atico` | `ático` | 708 | accented spelling 18,556 vs 708 |
| `haiti` | `haití` | 698 | accented spelling 14,889 vs 698 |
| `estanteria` | `estantería` | 677 | accented spelling 10,955 vs 677 |
| `fantasia` | `fantasía` | 660 | accented spelling 24,272 vs 660 |
| `aqui` | `aquí` | 660 | accented spelling 878,859 vs 660 |
| `estacion` | `estación` | 655 | accented spelling 261,956 vs 655 |
| `pension` | `pensión` | 651 | accented spelling 31,802 vs 651 |
| `comoda` | `cómodo` | 650 | accented spelling 38,579 vs 650 |
| `judios` | `judío` | 640 | accented spelling 27,760 vs 640 |
| `duo` | `dúo` | 632 | accented spelling 7,546 vs 632 |
| `hernandez` | `hernández` | 631 | accented spelling 9,785 vs 631 |
| `oi` | `oír` | 629 | accented spelling 4,055 vs 629 |
| `mazatlan` | `mazatlán` | 624 | accented spelling 4,544 vs 624 |
| `tandem` | `tándem` | 609 | accented spelling 3,105 vs 609 |
| `mexico` | `méxico` | 603 | accented spelling 259,091 vs 603 |
| `movil` | `móvil` | 578 | accented spelling 220,044 vs 578 |
| `ceramica` | `cerámica` | 575 | accented spelling 39,061 vs 575 |
| `latex` | `látex` | 574 | accented spelling 7,404 vs 574 |
| `huesped` | `huésped` | 566 | accented spelling 252,217 vs 566 |
| `angulo` | `ángulo` | 564 | accented spelling 44,360 vs 564 |
| `silicon` | `silicón` | 556 | accented spelling 4,890 vs 556 |
| `electron` | `electrón` | 553 | accented spelling 4,764 vs 553 |
| `salmon` | `salmón` | 545 | accented spelling 9,429 vs 545 |
| `automatico` | `automático` | 541 | accented spelling 193,517 vs 541 |
| `descripcion` | `descripción` | 536 | accented spelling 351,286 vs 536 |
| `fatima` | `fátima` | 534 | accented spelling 5,218 vs 534 |
| `electrodomestico` | `electrodoméstico` | 532 | accented spelling 14,884 vs 532 |
| `facil` | `fácil` | 532 | accented spelling 417,235 vs 532 |
| `saul` | `saúl` | 522 | accented spelling 19,042 vs 522 |
| `ramirez` | `ramírez` | 517 | accented spelling 5,056 vs 517 |
| `hector` | `héctor` | 510 | accented spelling 3,260 vs 510 |
| `informatica` | `informática` | 508 | accented spelling 28,795 vs 508 |
| `habitacion` | `habitación` | 508 | accented spelling 616,162 vs 508 |
| `atletico` | `atlético` | 504 | accented spelling 6,657 vs 504 |
| `marques` | `marqués` | 500 | accented spelling 4,156 vs 500 |
| `andalucia` | `andalucía` | 496 | accented spelling 26,982 vs 496 |
| `monaco` | `mónaco` | 492 | accented spelling 7,279 vs 492 |
| `metropolis` | `metrópolis` | 489 | accented spelling 3,632 vs 489 |
| `mato` | `matar` | 487 | accented spelling 6,140 vs 487 |
| `dusseldorf` | `düsseldorf` | 481 | accented spelling 12,625 vs 481 |
| `paraiso` | `paraíso` | 480 | accented spelling 32,733 vs 480 |
| `busco` | `buscar` | 474 | accented spelling 3,525 vs 474 |
| `basico` | `básico` | 470 | accented spelling 136,678 vs 470 |
| `rubi` | `rubí` | 464 | accented spelling 3,161 vs 464 |
| `organo` | `órgano` | 459 | accented spelling 48,836 vs 459 |
| `increible` | `increíble` | 457 | accented spelling 99,442 vs 457 |
| `identico` | `idéntico` | 456 | accented spelling 13,456 vs 456 |
| `alvaro` | `álvaro` | 447 | accented spelling 4,334 vs 447 |
| `fantastico` | `fantástico` | 446 | accented spelling 74,546 vs 446 |
| `basilica` | `basílica` | 441 | accented spelling 14,296 vs 441 |
| `miro` | `mirar` | 440 | accented spelling 8,382 vs 440 |
| `dimension` | `dimensión` | 434 | accented spelling 65,532 vs 434 |
| `panama` | `panamá` | 433 | accented spelling 55,225 vs 433 |
| `dali` | `dalí` | 430 | accented spelling 3,357 vs 430 |
| `centrico` | `céntrico` | 426 | accented spelling 22,602 vs 426 |
| `sudan` | `sudán` | 424 | accented spelling 7,098 vs 424 |
| `rene` | `rené` | 419 | accented spelling 3,220 vs 419 |
| `areas` | `área` | 419 | accented spelling 99,164 vs 419 |
| `comodo` | `cómodo` | 417 | accented spelling 158,938 vs 417 |
| `terminos` | `término` | 416 | accented spelling 155,737 vs 416 |
| `oyo` | `oír` | 415 | accented spelling 5,675 vs 415 |
| `pelicula` | `película` | 415 | accented spelling 210,999 vs 415 |
| `masia` | `masía` | 404 | accented spelling 2,727 vs 404 |
| `pakistan` | `pakistán` | 401 | accented spelling 17,249 vs 401 |
| `saudi` | `saudí` | 401 | accented spelling 4,458 vs 401 |
| `vision` | `visión` | 392 | accented spelling 177,225 vs 392 |
| `salomon` | `salomón` | 391 | accented spelling 18,713 vs 391 |
| `tanger` | `tánger` | 388 | accented spelling 3,692 vs 388 |
| `analisis` | `análisis` | 386 | accented spelling 286,521 vs 386 |
| `exodo` | `éxodo` | 381 | accented spelling 6,746 vs 381 |
| `teflon` | `teflón` | 374 | accented spelling 1,952 vs 374 |
| `multiple` | `múltiple` | 371 | accented spelling 80,470 vs 371 |
| `fotografia` | `fotografía` | 368 | accented spelling 106,569 vs 368 |
| `vivian` | `vivir` | 366 | accented spelling 5,032 vs 366 |
| `parana` | `paraná` | 359 | accented spelling 2,553 vs 359 |
| `corazon` | `corazón` | 359 | accented spelling 357,791 vs 359 |
| `barcelo` | `barceló` | 358 | accented spelling 2,832 vs 358 |
| `sabado` | `sábado` | 356 | accented spelling 108,994 vs 356 |
| `canaan` | `canaán` | 356 | accented spelling 5,966 vs 356 |
| `carton` | `cartón` | 354 | accented spelling 43,044 vs 354 |
| `lei` | `leer` | 354 | accented spelling 2,601 vs 354 |
| `cordon` | `cordón` | 350 | accented spelling 26,705 vs 350 |
| `ramon` | `ramón` | 344 | accented spelling 9,160 vs 344 |
| `amen` | `amén` | 343 | accented spelling 3,886 vs 343 |
| `ingenieria` | `ingeniería` | 340 | accented spelling 90,563 vs 340 |
| `asesoria` | `asesoría` | 339 | accented spelling 21,044 vs 339 |
| `mana` | `maná` | 335 | accented spelling 4,154 vs 335 |
| `judio` | `judío` | 333 | accented spelling 54,938 vs 333 |
| `magnifica` | `magnífico` | 329 | accented spelling 14,030 vs 329 |
| `revision` | `revisión` | 328 | accented spelling 94,239 vs 328 |
| `amon` | `amón` | 323 | accented spelling 3,316 vs 323 |
| `perdida` | `pérdida` | 321 | accented spelling 187,495 vs 321 |
| `osmosis` | `ósmosis` | 320 | accented spelling 2,274 vs 320 |
| `peliculas` | `película` | 316 | accented spelling 53,734 vs 316 |
| `anton` | `antón` | 309 | accented spelling 2,494 vs 309 |
| `capita` | `cápita` | 308 | accented spelling 6,277 vs 308 |
| `lampara` | `lámpara` | 308 | accented spelling 65,419 vs 308 |
| `salon-comedor` | `salón-comedor` | 307 | accented spelling 14,686 vs 307 |
| `aragon` | `aragón` | 306 | accented spelling 6,421 vs 306 |
| `etcetera` | `etcétera` | 303 | accented spelling 148,798 vs 303 |
| `portatil` | `portátil` | 303 | accented spelling 102,276 vs 303 |
| `jesus` | `jesús` | 301 | accented spelling 269,059 vs 301 |
| `cardiaca` | `cardíaco` | 300 | accented spelling 9,220 vs 300 |
| `torreon` | `torreón` | 300 | accented spelling 2,846 vs 300 |
| `alcala` | `alcalá` | 298 | accented spelling 6,140 vs 298 |
| `joas` | `joás` | 297 | accented spelling 2,538 vs 297 |
| `mision` | `misión` | 294 | accented spelling 139,642 vs 294 |
| `noe` | `noé` | 290 | accented spelling 8,286 vs 290 |
| `tibet` | `tíbet` | 289 | accented spelling 2,405 vs 289 |
| `microscopia` | `microscopía` | 288 | accented spelling 1,695 vs 288 |
| `oceania` | `oceanía` | 286 | accented spelling 6,794 vs 286 |
| `alcazar` | `alcázar` | 285 | accented spelling 2,705 vs 285 |
| `parametro` | `parámetro` | 284 | accented spelling 48,415 vs 284 |
| `cafe` | `café` | 283 | accented spelling 148,642 vs 283 |
| `bateria` | `batería` | 281 | accented spelling 170,378 vs 281 |
| `compañia` | `compañía` | 280 | accented spelling 387,859 vs 280 |
| `tora` | `torá` | 277 | accented spelling 6,148 vs 277 |
| `menton` | `mentón` | 277 | accented spelling 2,205 vs 277 |
| `veronica` | `verónica` | 276 | accented spelling 3,528 vs 276 |
| `dublin` | `dublín` | 276 | accented spelling 37,823 vs 276 |
| `manten` | `mantener` | 276 | accented spelling 9,832 vs 276 |
| `pergola` | `pérgola` | 275 | accented spelling 2,410 vs 275 |
| `benalmadena` | `benalmádena` | 274 | accented spelling 2,960 vs 274 |
| `mojacar` | `mojácar` | 269 | accented spelling 2,082 vs 269 |
| `utopia` | `utopía` | 268 | accented spelling 2,920 vs 268 |
| `camaras` | `cámara` | 266 | accented spelling 34,349 vs 266 |
| `bilingue` | `bilingüe` | 265 | accented spelling 9,492 vs 265 |
| `tuberia` | `tubería` | 265 | accented spelling 35,286 vs 265 |
| `acropolis` | `acrópolis` | 264 | accented spelling 2,650 vs 264 |
| `romantica` | `romántico` | 264 | accented spelling 7,542 vs 264 |
| `volcan` | `volcán` | 262 | accented spelling 18,802 vs 262 |
| `yucatan` | `yucatán` | 261 | accented spelling 5,132 vs 261 |
| `brujula` | `brújula` | 260 | accented spelling 5,157 vs 260 |
| `estes` | `estar` | 259 | accented spelling 18,141 vs 259 |
| `bavaro` | `bávaro` | 259 | accented spelling 2,533 vs 259 |
| `jimenez` | `jiménez` | 258 | accented spelling 4,850 vs 258 |
| `legion` | `legión` | 249 | accented spelling 5,940 vs 249 |
| `mahon` | `mahón` | 246 | accented spelling 3,108 vs 246 |
| `tomas` | `tomás` | 244 | accented spelling 11,722 vs 244 |
| `oir` | `oír` | 244 | accented spelling 82,907 vs 244 |
| `cajon` | `cajón` | 243 | accented spelling 17,167 vs 243 |
| `argan` | `argán` | 243 | accented spelling 1,991 vs 243 |
| `dare` | `dar` | 241 | accented spelling 7,030 vs 241 |
| `basquetbol` | `básquetbol` | 240 | accented spelling 1,292 vs 240 |
| `sofa` | `sofá` | 238 | accented spelling 53,049 vs 238 |
| `gijon` | `gijón` | 236 | accented spelling 4,885 vs 236 |
| `muchisimas` | `mucho` | 235 | accented spelling 3,784 vs 235 |
| `parr` | `párr` | 234 | accented spelling 1,314 vs 234 |
| `dire` | `decir` | 234 | accented spelling 3,123 vs 234 |
| `rapido` | `rápido` | 234 | accented spelling 544,487 vs 234 |
| `grua` | `grúa` | 228 | accented spelling 14,186 vs 228 |
| `bastion` | `bastión` | 225 | accented spelling 2,884 vs 225 |
| `tendras` | `tener` | 224 | accented spelling 48,115 vs 224 |
| `religion` | `religión` | 223 | accented spelling 61,167 vs 223 |
| `orion` | `orión` | 222 | accented spelling 2,831 vs 222 |
| `cadiz` | `cádiz` | 222 | accented spelling 10,770 vs 222 |
| `regalia` | `regalía` | 222 | accented spelling 2,925 vs 222 |
| `lider` | `líder` | 222 | accented spelling 166,638 vs 222 |
| `credito` | `crédito` | 219 | accented spelling 130,950 vs 219 |
| `versiculo` | `versículo` | 218 | accented spelling 13,911 vs 218 |
| `volo` | `volar` | 216 | accented spelling 1,349 vs 216 |
| `contemporaneo` | `contemporáneo` | 215 | accented spelling 47,543 vs 215 |
| `ebola` | `ébola` | 215 | accented spelling 5,660 vs 215 |
| `soller` | `sóller` | 215 | accented spelling 2,014 vs 215 |
| `filosofia` | `filosofía` | 214 | accented spelling 42,708 vs 214 |
| `teniamos` | `tener` | 214 | accented spelling 9,844 vs 214 |
| `gondola` | `góndola` | 214 | accented spelling 2,073 vs 214 |
| `musee` | `musée` | 213 | accented spelling 1,828 vs 213 |
| `historico` | `histórico` | 213 | accented spelling 151,685 vs 213 |
| `samana` | `samaná` | 213 | accented spelling 1,402 vs 213 |
| `policiaco` | `policíaco` | 212 | accented spelling 1,280 vs 212 |
| `varian` | `variar` | 211 | accented spelling 12,286 vs 211 |
| `sonreir` | `sonreír` | 211 | accented spelling 13,699 vs 211 |
| `lazaro` | `lázaro` | 210 | accented spelling 6,162 vs 210 |
| `lujan` | `luján` | 210 | accented spelling 1,050 vs 210 |
| `simeon` | `simeón` | 210 | accented spelling 2,878 vs 210 |
| `ambar` | `ámbar` | 208 | accented spelling 4,261 vs 208 |
| `joyeria` | `joyería` | 207 | accented spelling 42,155 vs 207 |
| `alava` | `álava` | 206 | accented spelling 2,702 vs 206 |
| `belarus` | `belarús` | 206 | accented spelling 2,008 vs 206 |
| `conversion` | `conversión` | 204 | accented spelling 72,931 vs 204 |
| `fantastica` | `fantástico` | 204 | accented spelling 21,912 vs 204 |
| `lopez` | `lópez` | 203 | accented spelling 17,046 vs 203 |
| `energia` | `energía` | 203 | accented spelling 391,739 vs 203 |
| `probe` | `probar` | 202 | accented spelling 1,207 vs 202 |
| `decoracion` | `decoración` | 202 | accented spelling 97,526 vs 202 |
| `automatica` | `automático` | 201 | accented spelling 54,122 vs 201 |
| `rapida` | `rápido` | 200 | accented spelling 99,434 vs 200 |
| `habra` | `haber` | 200 | accented spelling 38,349 vs 200 |
| `valentia` | `valentía` | 200 | accented spelling 7,697 vs 200 |
| `celiaco` | `celíaco` | 198 | accented spelling 1,645 vs 198 |
| `precaucion` | `precaución` | 198 | accented spelling 25,566 vs 198 |
| `catalan` | `catalán` | 197 | accented spelling 19,233 vs 197 |
| `berlin` | `berlín` | 196 | accented spelling 67,070 vs 196 |
| `expansion` | `expansión` | 195 | accented spelling 55,812 vs 195 |
| `proteina` | `proteína` | 194 | accented spelling 48,700 vs 194 |
| `badminton` | `bádminton` | 194 | accented spelling 1,380 vs 194 |
| `maritimo` | `marítimo` | 192 | accented spelling 37,160 vs 192 |
| `ecologico` | `ecológico` | 192 | accented spelling 38,597 vs 192 |
| `dara` | `dar` | 191 | accented spelling 29,183 vs 191 |
| `daria` | `dar` | 191 | accented spelling 4,310 vs 191 |
| `nestle` | `nestlé` | 191 | accented spelling 4,228 vs 191 |
| `xenon` | `xenón` | 191 | accented spelling 1,061 vs 191 |
| `hamster` | `hámster` | 190 | accented spelling 1,462 vs 190 |
| `romani` | `romaní` | 189 | accented spelling 1,063 vs 189 |
| `turistico` | `turístico` | 188 | accented spelling 97,209 vs 188 |
| `marquez` | `márquez` | 187 | accented spelling 4,282 vs 187 |
| `sabiduria` | `sabiduría` | 187 | accented spelling 44,563 vs 187 |
| `vertigo` | `vértigo` | 187 | accented spelling 3,096 vs 187 |
| `trebol` | `trébol` | 186 | accented spelling 2,386 vs 186 |
| `baterias` | `batería` | 186 | accented spelling 23,440 vs 186 |
| `iria` | `ir` | 186 | accented spelling 1,584 vs 186 |
| `alegria` | `alegría` | 186 | accented spelling 55,442 vs 186 |
| `talon` | `talón` | 183 | accented spelling 11,850 vs 183 |
| `vivi` | `vivir` | 181 | accented spelling 1,247 vs 181 |
| `colibri` | `colibrí` | 181 | accented spelling 1,345 vs 181 |
| `suspension` | `suspensión` | 181 | accented spelling 43,804 vs 181 |
| `esqui` | `esquí` | 180 | accented spelling 58,313 vs 180 |
| `bogota` | `bogotá` | 180 | accented spelling 44,660 vs 180 |
| `epoca` | `época` | 179 | accented spelling 111,910 vs 179 |
| `demoniaco` | `demoníaco` | 179 | accented spelling 1,701 vs 179 |
| `acontecio` | `acontecer` | 178 | accented spelling 4,255 vs 178 |
| `eden` | `edén` | 178 | accented spelling 7,069 vs 178 |
| `climax` | `clímax` | 178 | accented spelling 1,806 vs 178 |
| `aerolineas` | `aerolínea` | 177 | accented spelling 58,322 vs 177 |
| `gastronomia` | `gastronomía` | 176 | accented spelling 29,957 vs 176 |
| `lucho` | `luchar` | 175 | accented spelling 2,088 vs 175 |
| `gonzalez` | `gonzález` | 175 | accented spelling 15,695 vs 175 |
| `categoria` | `categoría` | 174 | accented spelling 274,883 vs 174 |
| `sebastien` | `sébastien` | 174 | accented spelling 1,236 vs 174 |
| `lluis` | `lluís` | 173 | accented spelling 1,542 vs 173 |
| `malecon` | `malecón` | 172 | accented spelling 3,265 vs 172 |
| `iman` | `imán` | 171 | accented spelling 14,877 vs 171 |
| `dario` | `darío` | 171 | accented spelling 3,204 vs 171 |
| `ines` | `inés` | 170 | accented spelling 1,827 vs 170 |
| `exito` | `éxito` | 170 | accented spelling 233,563 vs 170 |
| `libreria` | `librería` | 170 | accented spelling 13,890 vs 170 |
| `hara` | `hacer` | 170 | accented spelling 43,418 vs 170 |
| `musculo` | `músculo` | 169 | accented spelling 41,860 vs 169 |
| `aguilas` | `águila` | 167 | accented spelling 1,709 vs 167 |
| `turistica` | `turístico` | 167 | accented spelling 16,756 vs 167 |
| `plastico` | `plástico` | 165 | accented spelling 140,514 vs 165 |
| `violin` | `violín` | 165 | accented spelling 5,549 vs 165 |
| `mediterraneo` | `mediterráneo` | 165 | accented spelling 51,472 vs 165 |
| `adan` | `adán` | 165 | accented spelling 13,507 vs 165 |
| `tecnico` | `técnico` | 164 | accented spelling 227,402 vs 164 |
| `fusion#Masc` | `fusión` | 164 | accented spelling 33,761 vs 164 |
| `tropico` | `trópico` | 162 | accented spelling 2,189 vs 162 |
| `miercoles` | `miércoles` | 161 | accented spelling 86,299 vs 161 |
| `marmol` | `mármol` | 160 | accented spelling 28,800 vs 160 |
| `rustico` | `rústico` | 160 | accented spelling 12,917 vs 160 |
| `simultaneamente` | `simultáneamente` | 160 | accented spelling 19,631 vs 160 |
| `perimetro` | `perímetro` | 160 | accented spelling 7,033 vs 160 |
| `jehova` | `jehová` | 158 | accented spelling 126,932 vs 158 |
| `acne` | `acné` | 158 | accented spelling 15,147 vs 158 |
| `podriamos` | `poder` | 158 | accented spelling 15,492 vs 158 |
| `aerobic` | `aeróbic` | 158 | accented spelling 949 vs 158 |
| `artesania` | `artesanía` | 157 | accented spelling 22,025 vs 157 |
| `muchisimo` | `mucho` | 157 | accented spelling 7,454 vs 157 |
| `comodamente` | `cómodamente` | 157 | accented spelling 19,046 vs 157 |
| `difamacion` | `difamación` | 156 | accented spelling 3,021 vs 156 |
| `valvula` | `válvula` | 156 | accented spelling 53,361 vs 156 |
| `baku` | `bakú` | 156 | accented spelling 3,736 vs 156 |
| `calido` | `cálido` | 155 | accented spelling 44,158 vs 155 |
| `opinion` | `opinión` | 155 | accented spelling 295,925 vs 155 |
| `josue` | `josué` | 155 | accented spelling 14,349 vs 155 |
| `extraible` | `extraíble` | 154 | accented spelling 8,274 vs 154 |
| `delfin` | `delfín` | 154 | accented spelling 7,898 vs 154 |
| `fabricacion` | `fabricación` | 153 | accented spelling 166,326 vs 153 |
| `erotico` | `erótico` | 152 | accented spelling 8,910 vs 152 |
| `pantalon` | `pantalón` | 151 | accented spelling 37,309 vs 151 |
| `gomez` | `gómez` | 151 | accented spelling 8,957 vs 151 |
| `acuatico` | `acuático` | 149 | accented spelling 28,743 vs 149 |
| `agricola` | `agrícola` | 149 | accented spelling 47,644 vs 149 |
| `centurion` | `centurión` | 149 | accented spelling 2,571 vs 149 |
| `poesia` | `poesía` | 149 | accented spelling 13,678 vs 149 |
| `botanico` | `botánico` | 149 | accented spelling 10,477 vs 149 |
| `alhaurin` | `alhaurín` | 148 | accented spelling 954 vs 148 |
| `menus` | `menú` | 147 | accented spelling 9,530 vs 147 |
| `valentin` | `valentín` | 146 | accented spelling 2,304 vs 146 |
| `nectar` | `néctar` | 145 | accented spelling 2,337 vs 145 |
| `crater` | `cráter` | 145 | accented spelling 5,026 vs 145 |
| `coleccion` | `colección` | 145 | accented spelling 187,795 vs 145 |
| `dracula` | `drácula` | 145 | accented spelling 1,276 vs 145 |
| `util` | `útil` | 144 | accented spelling 167,844 vs 144 |
| `poligono` | `polígono` | 144 | accented spelling 4,157 vs 144 |
| `reir` | `reír` | 143 | accented spelling 12,868 vs 143 |
| `subterraneo` | `subterráneo` | 143 | accented spelling 18,870 vs 143 |
| `unico` | `único` | 143 | accented spelling 385,713 vs 143 |
| `mecanico` | `mecánico` | 142 | accented spelling 49,154 vs 142 |
| `regimen` | `régimen` | 142 | accented spelling 63,707 vs 142 |
| `paramo` | `páramo` | 142 | accented spelling 2,202 vs 142 |
| `autovia` | `autovía` | 141 | accented spelling 3,881 vs 141 |
| `itza` | `itzá` | 141 | accented spelling 1,094 vs 141 |
| `irun` | `irún` | 141 | accented spelling 852 vs 141 |
| `mormon` | `mormón` | 141 | accented spelling 5,038 vs 141 |
| `edicion` | `edición` | 141 | accented spelling 137,578 vs 141 |
| `piton` | `pitón` | 141 | accented spelling 1,025 vs 141 |
| `poliza` | `póliza` | 141 | accented spelling 18,558 vs 141 |
| `clasico` | `clásico` | 141 | accented spelling 96,205 vs 141 |
| `laser` | `láser` | 140 | accented spelling 64,875 vs 140 |
| `stephane` | `stéphane` | 140 | accented spelling 845 vs 140 |
| `vitroceramica` | `vitrocerámica` | 140 | accented spelling 5,388 vs 140 |
| `membresia` | `membresía` | 139 | accented spelling 16,656 vs 139 |
| `excursion` | `excursión` | 139 | accented spelling 59,656 vs 139 |
| `codigo` | `código` | 139 | accented spelling 245,539 vs 139 |
| `foton` | `fotón` | 138 | accented spelling 2,314 vs 138 |
| `proxima` | `próximo` | 138 | accented spelling 39,444 vs 138 |
| `cesareo` | `cesáreo` | 137 | accented spelling 1,722 vs 137 |
| `ibañez` | `ibáñez` | 137 | accented spelling 988 vs 137 |
| `satelite` | `satélite` | 136 | accented spelling 86,995 vs 136 |
| `cañon` | `cañón` | 134 | accented spelling 21,663 vs 134 |
| `corse` | `corsé` | 134 | accented spelling 1,389 vs 134 |
| `deberian` | `deber` | 133 | accented spelling 29,554 vs 133 |
| `bambu` | `bambú` | 133 | accented spelling 11,316 vs 133 |
| `leela` | `leer` | 132 | accented spelling 8,252 vs 132 |
| `baden-wurttemberg` | `baden-württemberg` | 132 | accented spelling 874 vs 132 |
| `talisman` | `talismán` | 131 | accented spelling 1,031 vs 131 |
| `agata` | `ágata` | 131 | accented spelling 1,318 vs 131 |
| `canale` | `canalé` | 131 | accented spelling 856 vs 131 |
| `loteria` | `lotería` | 131 | accented spelling 18,808 vs 131 |
| `peñiscola` | `peñíscola` | 130 | accented spelling 1,099 vs 130 |
| `sandia` | `sandía` | 130 | accented spelling 2,802 vs 130 |
| `quizas` | `quizás` | 130 | accented spelling 72,209 vs 130 |
| `melon` | `melón` | 130 | accented spelling 3,121 vs 130 |
| `michoacan` | `michoacán` | 130 | accented spelling 2,830 vs 130 |
| `aparecera` | `aparecer` | 129 | accented spelling 12,448 vs 129 |
| `armonia` | `armonía` | 129 | accented spelling 27,518 vs 129 |
| `urbanizacion` | `urbanización` | 129 | accented spelling 28,151 vs 129 |
| `caserio` | `caserío` | 128 | accented spelling 2,271 vs 128 |
| `atlantica` | `atlántico` | 128 | accented spelling 1,620 vs 128 |
| `vasquez` | `vásquez` | 128 | accented spelling 1,350 vs 128 |
| `decision` | `decisión` | 128 | accented spelling 190,824 vs 128 |
| `memorandum` | `memorándum` | 128 | accented spelling 2,147 vs 128 |
| `magico` | `mágico` | 127 | accented spelling 34,934 vs 127 |
| `candido` | `cándido` | 127 | accented spelling 658 vs 127 |
| `algebra` | `álgebra` | 127 | accented spelling 1,515 vs 127 |
| `turisticos` | `turístico` | 126 | accented spelling 18,548 vs 126 |
| `adriatico` | `adriático` | 126 | accented spelling 2,686 vs 126 |
| `rie` | `reír` | 126 | accented spelling 667 vs 126 |
| `chalten` | `chaltén` | 125 | accented spelling 834 vs 125 |
| `contactanos` | `contactar` | 125 | accented spelling 3,544 vs 125 |
| `atencion` | `atención` | 125 | accented spelling 378,901 vs 125 |
| `especimen` | `espécimen` | 125 | accented spelling 1,552 vs 125 |
| `educacion` | `educación` | 124 | accented spelling 253,871 vs 124 |
| `boton` | `botón` | 124 | accented spelling 239,272 vs 124 |
| `jandia` | `jandía` | 124 | accented spelling 725 vs 124 |
| `jonatan` | `jonatán` | 123 | accented spelling 4,648 vs 123 |
| `calida` | `cálido` | 123 | accented spelling 8,554 vs 123 |
| `piston` | `pistón` | 122 | accented spelling 9,101 vs 122 |
| `incognito` | `incógnito` | 122 | accented spelling 1,649 vs 122 |
| `toracico` | `torácico` | 122 | accented spelling 2,905 vs 122 |
| `medano` | `médano` | 122 | accented spelling 694 vs 122 |
| `politico` | `político` | 121 | accented spelling 147,108 vs 121 |
| `guio` | `guiar` | 121 | accented spelling 999 vs 121 |
| `invasion` | `invasión` | 121 | accented spelling 15,737 vs 121 |
| `beltran` | `beltrán` | 121 | accented spelling 1,172 vs 121 |
| `samara` | `sámara` | 120 | accented spelling 1,422 vs 120 |
| `termico` | `térmico` | 120 | accented spelling 38,966 vs 120 |
| `acustico` | `acústico` | 120 | accented spelling 16,205 vs 120 |
| `saenz` | `sáenz` | 120 | accented spelling 785 vs 120 |
| `tartan` | `tartán` | 119 | accented spelling 756 vs 119 |
| `mediterranea` | `mediterráneo` | 119 | accented spelling 11,917 vs 119 |
| `fotografo` | `fotógrafo` | 118 | accented spelling 27,674 vs 118 |
| `antiguedad` | `antigüedad` | 118 | accented spelling 22,650 vs 118 |
| `catolico` | `católico` | 118 | accented spelling 28,596 vs 118 |
| `pave` | `pavé` | 118 | accented spelling 2,344 vs 118 |
| `isaias` | `isaías` | 117 | accented spelling 11,994 vs 117 |
| `azucar` | `azúcar` | 117 | accented spelling 80,942 vs 117 |
| `hospederia` | `hospedería` | 117 | accented spelling 930 vs 117 |
| `guie` | `guiar` | 117 | accented spelling 1,345 vs 117 |
| `almacen` | `almacén` | 117 | accented spelling 41,720 vs 117 |
| `calderon` | `calderón` | 116 | accented spelling 3,596 vs 116 |
| `valoracion` | `valoración` | 116 | accented spelling 51,937 vs 116 |
| `atlantida` | `atlántida` | 116 | accented spelling 1,854 vs 116 |
| `señorio` | `señorío` | 116 | accented spelling 2,065 vs 116 |
| `divan` | `diván` | 116 | accented spelling 688 vs 116 |
| `periodicamente` | `periódicamente` | 115 | accented spelling 35,323 vs 115 |
| `setubal` | `setúbal` | 115 | accented spelling 620 vs 115 |
| `pudieramos` | `poder` | 115 | accented spelling 2,138 vs 115 |
| `proton` | `protón` | 114 | accented spelling 2,267 vs 114 |
| `instantaneamente` | `instantáneamente` | 114 | accented spelling 8,344 vs 114 |
| `matias` | `matías` | 114 | accented spelling 2,053 vs 114 |
| `sabra` | `saber` | 114 | accented spelling 3,885 vs 114 |
| `carpinteria` | `carpintería` | 114 | accented spelling 9,564 vs 114 |
| `tendre` | `tener` | 114 | accented spelling 3,534 vs 114 |
| `golan` | `golán` | 114 | accented spelling 612 vs 114 |
| `bartolome` | `bartolomé` | 113 | accented spelling 2,986 vs 113 |
| `mejia` | `mejía` | 113 | accented spelling 1,525 vs 113 |
| `noemi` | `noemí` | 113 | accented spelling 2,080 vs 113 |
| `medicos` | `médico` | 112 | accented spelling 64,425 vs 112 |
| `beisbol` | `béisbol` | 112 | accented spelling 16,485 vs 112 |
| `tunica` | `túnica` | 112 | accented spelling 4,829 vs 112 |
| `unica` | `único` | 112 | accented spelling 97,220 vs 112 |
| `munchen` | `münchen` | 111 | accented spelling 1,367 vs 111 |
| `niger` | `níger` | 111 | accented spelling 3,450 vs 111 |
| `biblico` | `bíblico` | 111 | accented spelling 13,058 vs 111 |
| `concentrate` | `concentrar` | 110 | accented spelling 804 vs 110 |
| `catolicos` | `católico` | 110 | accented spelling 8,081 vs 110 |
| `lexicon` | `lexicón` | 110 | accented spelling 793 vs 110 |
| `piramide` | `pirámide` | 110 | accented spelling 10,927 vs 110 |
| `bhutan` | `bhután` | 110 | accented spelling 648 vs 110 |
| `hindu` | `hindú` | 109 | accented spelling 5,229 vs 109 |
| `integramente` | `íntegramente` | 109 | accented spelling 6,192 vs 109 |
| `magica` | `mágico` | 109 | accented spelling 7,147 vs 109 |
| `patzcuaro` | `pátzcuaro` | 108 | accented spelling 766 vs 108 |
| `obregon` | `obregón` | 108 | accented spelling 986 vs 108 |
| `acepto` | `aceptar` | 108 | accented spelling 4,666 vs 108 |
| `fantasias` | `fantasía` | 107 | accented spelling 3,995 vs 107 |
| `lavanderia` | `lavandería` | 107 | accented spelling 40,751 vs 107 |
| `auna` | `aunar` | 107 | accented spelling 991 vs 107 |
| `consultoria` | `consultoría` | 106 | accented spelling 23,940 vs 106 |
| `lamparas` | `lámpara` | 105 | accented spelling 12,353 vs 105 |
| `reparacion` | `reparación` | 105 | accented spelling 76,366 vs 105 |
| `encontre` | `encontrar` | 105 | accented spelling 7,318 vs 105 |
| `civico` | `cívico` | 104 | accented spelling 6,382 vs 104 |
| `jeronimo` | `jerónimo` | 104 | accented spelling 2,210 vs 104 |
| `gastrica` | `gástrico` | 104 | accented spelling 816 vs 104 |
| `tucan` | `tucán` | 104 | accented spelling 646 vs 104 |
| `felix` | `félix` | 104 | accented spelling 4,765 vs 104 |
| `huespedes` | `huésped` | 103 | accented spelling 231,808 vs 103 |
| `menendez` | `menéndez` | 103 | accented spelling 1,272 vs 103 |
| `jurgen` | `jürgen` | 102 | accented spelling 670 vs 102 |
| `nahuatl` | `náhuatl` | 102 | accented spelling 696 vs 102 |
| `algodon` | `algodón` | 102 | accented spelling 80,599 vs 102 |
| `helicoptero` | `helicóptero` | 101 | accented spelling 15,535 vs 101 |
| `caidas` | `caída` | 101 | accented spelling 6,529 vs 101 |
| `electricos` | `eléctrico` | 100 | accented spelling 24,480 vs 100 |
| `balsamo` | `bálsamo` | 100 | accented spelling 3,947 vs 100 |
| `centimetro` | `centímetro` | 99 | accented spelling 69,448 vs 99 |
| `rayon` | `rayón` | 99 | accented spelling 1,597 vs 99 |
| `carre` | `carré` | 99 | accented spelling 514 vs 99 |
| `condon` | `condón` | 99 | accented spelling 5,488 vs 99 |
| `fernandez` | `fernández` | 99 | accented spelling 10,449 vs 99 |
| `abadia` | `abadía` | 99 | accented spelling 6,220 vs 99 |
| `tarzan` | `tarzán` | 99 | accented spelling 623 vs 99 |
| `peco` | `pecar` | 99 | accented spelling 568 vs 99 |
| `perigord` | `périgord` | 98 | accented spelling 592 vs 98 |
| `asociacion` | `asociación` | 98 | accented spelling 152,275 vs 98 |
| `fantasticas` | `fantástico` | 98 | accented spelling 16,153 vs 98 |
| `ningun` | `ninguno` | 98 | accented spelling 159,356 vs 98 |
| `ire` | `ir` | 97 | accented spelling 2,861 vs 97 |
| `indices` | `índice` | 97 | accented spelling 10,068 vs 97 |
| `santamaria` | `santamaría` | 97 | accented spelling 1,201 vs 97 |
| `enseñe` | `enseñar` | 97 | accented spelling 681 vs 97 |
| `proteccion` | `protección` | 97 | accented spelling 377,207 vs 97 |
| `galactica` | `galáctico` | 97 | accented spelling 1,753 vs 97 |
| `perez` | `pérez` | 97 | accented spelling 12,815 vs 97 |
| `introduccion` | `introducción` | 97 | accented spelling 79,890 vs 97 |
| `varia` | `variar` | 96 | accented spelling 12,002 vs 96 |
| `vendee` | `vendée` | 96 | accented spelling 796 vs 96 |
| `metodo` | `método` | 95 | accented spelling 203,072 vs 95 |
| `evalua` | `evaluar` | 94 | accented spelling 5,566 vs 94 |
| `aereas` | `aéreo` | 94 | accented spelling 41,292 vs 94 |
| `niquel` | `níquel` | 94 | accented spelling 8,976 vs 94 |
| `instalacion` | `instalación` | 94 | accented spelling 316,035 vs 94 |
| `capitan` | `capitán` | 94 | accented spelling 26,465 vs 94 |
| `escaner` | `escáner` | 93 | accented spelling 19,670 vs 93 |
| `simpatica` | `simpático` | 93 | accented spelling 1,146 vs 93 |
| `cocteles` | `cóctel` | 93 | accented spelling 5,876 vs 93 |
| `angelico` | `angélico` | 93 | accented spelling 2,436 vs 93 |
| `sarten` | `sartén` | 92 | accented spelling 15,071 vs 92 |
| `tecnologico` | `tecnológico` | 92 | accented spelling 62,337 vs 92 |
| `rodriguez` | `rodríguez` | 92 | accented spelling 15,716 vs 92 |
| `gabon` | `gabón` | 92 | accented spelling 1,722 vs 92 |
| `estabamos` | `estar` | 92 | accented spelling 11,556 vs 92 |
| `aspera` | `áspero` | 92 | accented spelling 969 vs 92 |
| `hungria` | `hungría` | 91 | accented spelling 18,283 vs 91 |
| `dinamico` | `dinámico` | 91 | accented spelling 50,250 vs 91 |
| `opcion` | `opción` | 91 | accented spelling 502,703 vs 91 |
| `taiwan` | `taiwán` | 91 | accented spelling 17,594 vs 91 |
| `pate` | `paté` | 91 | accented spelling 855 vs 91 |
| `civica` | `cívico` | 91 | accented spelling 1,560 vs 91 |
| `tintin` | `tintín` | 91 | accented spelling 660 vs 91 |
| `serguei` | `serguéi` | 91 | accented spelling 1,058 vs 91 |
| `dominguez` | `domínguez` | 91 | accented spelling 2,203 vs 91 |
| `sueter` | `suéter` | 90 | accented spelling 5,262 vs 90 |
| `estrategicamente` | `estratégicamente` | 90 | accented spelling 6,538 vs 90 |
| `giron` | `girón` | 90 | accented spelling 711 vs 90 |
| `fotografico` | `fotográfico` | 90 | accented spelling 19,722 vs 90 |
| `valdes` | `valdés` | 89 | accented spelling 1,768 vs 89 |
| `basica` | `básico` | 89 | accented spelling 34,266 vs 89 |
| `diametro` | `diámetro` | 89 | accented spelling 55,681 vs 89 |
| `basico#actual` | `básico` | 89 | accented spelling 136,678 vs 89 |
| `galerias` | `galería` | 89 | accented spelling 9,850 vs 89 |
| `traduccion` | `traducción` | 89 | accented spelling 107,230 vs 89 |
| `estereo` | `estéreo` | 89 | accented spelling 11,718 vs 89 |
| `vere` | `ver` | 89 | accented spelling 1,108 vs 89 |
| `confia` | `confiar` | 88 | accented spelling 5,538 vs 88 |
| `geiser` | `géiser` | 88 | accented spelling 501 vs 88 |
| `triton` | `tritón` | 88 | accented spelling 991 vs 88 |
| `diaz` | `díaz` | 88 | accented spelling 8,018 vs 88 |
| `rosalia` | `rosalía` | 88 | accented spelling 608 vs 88 |
| `ultimas` | `último` | 87 | accented spelling 62,662 vs 87 |
| `patron` | `patrón` | 87 | accented spelling 76,204 vs 87 |
| `marron` | `marrón` | 87 | accented spelling 28,994 vs 87 |
| `ideo` | `idear` | 87 | accented spelling 487 vs 87 |
| `seccion` | `sección` | 87 | accented spelling 215,761 vs 87 |
| `austriaca` | `austriaco` | 87 | accented spelling 456 vs 87 |
| `copiapo` | `copiapó` | 87 | accented spelling 624 vs 87 |
| `iras` | `ir` | 87 | accented spelling 1,241 vs 87 |
| `sanlucar` | `sanlúcar` | 87 | accented spelling 1,178 vs 87 |
| `travesia` | `travesía` | 86 | accented spelling 12,158 vs 86 |
| `gosen` | `gosén` | 86 | accented spelling 636 vs 86 |
| `moreton` | `moretón` | 86 | accented spelling 1,476 vs 86 |
| `cronicas` | `crónica` | 85 | accented spelling 8,288 vs 85 |
| `atitlan` | `atitlán` | 85 | accented spelling 812 vs 85 |
| `ascension` | `ascensión` | 85 | accented spelling 7,303 vs 85 |
| `alboran` | `alborán` | 85 | accented spelling 539 vs 85 |
| `operacion` | `operación` | 85 | accented spelling 199,533 vs 85 |
| `rodo` | `rodar` | 85 | accented spelling 706 vs 85 |
| `cupula` | `cúpula` | 85 | accented spelling 8,818 vs 85 |
| `construccion` | `construcción` | 85 | accented spelling 279,406 vs 85 |
| `timon` | `timón` | 84 | accented spelling 3,065 vs 84 |
| `maori` | `maorí` | 84 | accented spelling 909 vs 84 |
| `millan` | `millán` | 84 | accented spelling 660 vs 84 |
| `idolo` | `ídolo` | 84 | accented spelling 7,389 vs 84 |
| `pajaro` | `pájaro` | 84 | accented spelling 20,936 vs 84 |
| `generico` | `genérico` | 84 | accented spelling 19,971 vs 84 |
| `boletin` | `boletín` | 84 | accented spelling 45,506 vs 84 |
| `peonia` | `peonía` | 83 | accented spelling 857 vs 83 |
| `epica` | `épico` | 83 | accented spelling 2,367 vs 83 |
| `panaderia` | `panadería` | 83 | accented spelling 11,722 vs 83 |
| `protesis` | `prótesis` | 83 | accented spelling 8,540 vs 83 |
| `basicamente` | `básicamente` | 83 | accented spelling 26,132 vs 83 |
| `insolito` | `insólito` | 83 | accented spelling 2,665 vs 83 |
| `nazare` | `nazaré` | 82 | accented spelling 710 vs 82 |
| `arabes` | `árabe` | 82 | accented spelling 7,770 vs 82 |
| `jardin` | `jardín` | 82 | accented spelling 234,959 vs 82 |
| `pulpito` | `púlpito` | 82 | accented spelling 1,417 vs 82 |
| `boveda` | `bóveda` | 82 | accented spelling 6,728 vs 82 |
| `afrodisiaco` | `afrodisíaco` | 82 | accented spelling 869 vs 82 |
| `utero` | `útero` | 82 | accented spelling 15,307 vs 82 |
| `categorias` | `categoría` | 82 | accented spelling 60,384 vs 82 |
| `garantias` | `garantía` | 82 | accented spelling 21,119 vs 82 |
| `anibal` | `aníbal` | 81 | accented spelling 954 vs 81 |
| `efraim` | `efraím` | 81 | accented spelling 1,082 vs 81 |
| `formaldehido` | `formaldehído` | 81 | accented spelling 1,591 vs 81 |
| `polimero` | `polímero` | 81 | accented spelling 9,782 vs 81 |
| `pekin` | `pekín` | 81 | accented spelling 16,102 vs 81 |
| `marti` | `martí` | 80 | accented spelling 3,113 vs 80 |
| `atmosfera` | `atmósfera` | 80 | accented spelling 40,045 vs 80 |
| `aplicacion` | `aplicación` | 80 | accented spelling 684,909 vs 80 |
| `apostol` | `apóstol` | 80 | accented spelling 24,808 vs 80 |
| `gotico` | `gótico` | 80 | accented spelling 10,464 vs 80 |
| `microfono` | `micrófono` | 79 | accented spelling 25,048 vs 79 |
| `evaluacion` | `evaluación` | 79 | accented spelling 153,178 vs 79 |
| `ubicacion` | `ubicación` | 78 | accented spelling 367,644 vs 78 |
| `carroceria` | `carrocería` | 78 | accented spelling 19,875 vs 78 |
| `arnes` | `arnés` | 78 | accented spelling 7,070 vs 78 |
| `chavon` | `chavón` | 78 | accented spelling 1,902 vs 78 |
| `tiburon` | `tiburón` | 78 | accented spelling 8,390 vs 78 |
| `paez` | `páez` | 78 | accented spelling 470 vs 78 |
| `generacion` | `generación` | 78 | accented spelling 145,578 vs 78 |
| `oregano` | `orégano` | 77 | accented spelling 2,592 vs 77 |
| `rabi` | `rabí` | 77 | accented spelling 1,717 vs 77 |
| `fria` | `frío` | 77 | accented spelling 17,104 vs 77 |
| `guell` | `güell` | 77 | accented spelling 2,264 vs 77 |
| `vazquez` | `vázquez` | 77 | accented spelling 2,867 vs 77 |
| `agil` | `ágil` | 76 | accented spelling 12,784 vs 76 |
| `tengais` | `tener` | 76 | accented spelling 2,337 vs 76 |
| `roldan` | `roldán` | 76 | accented spelling 560 vs 76 |
| `produccion` | `producción` | 76 | accented spelling 377,891 vs 76 |
| `autonoma` | `autónomo` | 76 | accented spelling 9,870 vs 76 |
| `sabian` | `saber` | 76 | accented spelling 5,286 vs 76 |
| `debora` | `débora` | 76 | accented spelling 698 vs 76 |
| `sanson` | `sansón` | 76 | accented spelling 2,133 vs 76 |
| `aleron` | `alerón` | 76 | accented spelling 1,278 vs 76 |
| `enriquez` | `enríquez` | 76 | accented spelling 414 vs 76 |
| `zocalo` | `zócalo` | 76 | accented spelling 6,060 vs 76 |
| `accion` | `acción` | 76 | accented spelling 360,932 vs 76 |
| `artistico` | `artístico` | 75 | accented spelling 42,350 vs 75 |
| `arcangel` | `arcángel` | 75 | accented spelling 2,824 vs 75 |
| `exotica` | `exótico` | 75 | accented spelling 1,589 vs 75 |
| `presentacion` | `presentación` | 75 | accented spelling 144,504 vs 75 |
| `premiacion` | `premiación` | 75 | accented spelling 1,585 vs 75 |
| `frio-calor` | `frío-calor` | 75 | accented spelling 486 vs 75 |
| `gines` | `ginés` | 75 | accented spelling 436 vs 75 |
| `nuvi` | `nüvi` | 75 | accented spelling 610 vs 75 |
| `estais` | `estar` | 74 | accented spelling 6,943 vs 74 |
| `sofa-cama` | `sofá-cama` | 74 | accented spelling 5,521 vs 74 |
| `lipolisis` | `lipólisis` | 74 | accented spelling 546 vs 74 |
| `acrilico` | `acrílico` | 74 | accented spelling 19,876 vs 74 |
| `porton` | `portón` | 74 | accented spelling 3,332 vs 74 |
| `hermon` | `hermón` | 74 | accented spelling 524 vs 74 |
| `salome` | `salomé` | 74 | accented spelling 865 vs 74 |
| `mogan` | `mogán` | 74 | accented spelling 1,042 vs 74 |
| `erectil` | `eréctil` | 74 | accented spelling 6,260 vs 74 |
| `peñon` | `peñón` | 73 | accented spelling 1,540 vs 73 |
| `quirurgico` | `quirúrgico` | 73 | accented spelling 26,046 vs 73 |
| `enos` | `enós` | 73 | accented spelling 466 vs 73 |
| `tapiceria` | `tapicería` | 73 | accented spelling 5,412 vs 73 |
| `graficos` | `gráfico` | 73 | accented spelling 35,064 vs 73 |
| `catalogos` | `catálogo` | 73 | accented spelling 5,823 vs 73 |
| `patina` | `pátina` | 73 | accented spelling 1,313 vs 73 |
| `quisieramos` | `querer` | 73 | accented spelling 1,479 vs 73 |
| `clasica` | `clásico` | 72 | accented spelling 15,780 vs 72 |
| `ubeda` | `úbeda` | 72 | accented spelling 640 vs 72 |
| `mandara` | `mandar` | 72 | accented spelling 1,059 vs 72 |
| `opto` | `optar` | 72 | accented spelling 1,645 vs 72 |
| `hernan` | `hernán` | 71 | accented spelling 1,111 vs 71 |
| `aji` | `ají` | 71 | accented spelling 1,532 vs 71 |
| `macae` | `macaé` | 71 | accented spelling 392 vs 71 |
| `onis` | `onís` | 71 | accented spelling 678 vs 71 |
| `alora` | `álora` | 70 | accented spelling 350 vs 70 |
| `economia` | `economía` | 70 | accented spelling 150,807 vs 70 |
| `oce` | `océ` | 70 | accented spelling 532 vs 70 |
| `alarcon` | `alarcón` | 70 | accented spelling 1,596 vs 70 |
| `oidme` | `oídme` | 70 | accented spelling 390 vs 70 |
| `extraidos` | `extraer` | 70 | accented spelling 1,524 vs 70 |
| `abri` | `abrir` | 70 | accented spelling 1,193 vs 70 |
| `rapidos` | `rápido` | 70 | accented spelling 14,974 vs 70 |
| `propulsion` | `propulsión` | 70 | accented spelling 5,040 vs 70 |
| `comi` | `comer` | 70 | accented spelling 986 vs 70 |
| `exotico` | `exótico` | 70 | accented spelling 11,204 vs 70 |
| `lavo` | `lavar` | 70 | accented spelling 546 vs 70 |
| `coyoacan` | `coyoacán` | 70 | accented spelling 764 vs 70 |
| `leganes` | `leganés` | 69 | accented spelling 1,094 vs 69 |
| `nacion` | `nación` | 69 | accented spelling 104,290 vs 69 |
| `maniaco` | `maníaco` | 69 | accented spelling 764 vs 69 |
| `direccion` | `dirección` | 69 | accented spelling 467,970 vs 69 |
| `orgia` | `orgía` | 69 | accented spelling 2,020 vs 69 |
| `guillen` | `guillén` | 69 | accented spelling 667 vs 69 |
| `traera` | `traer` | 69 | accented spelling 4,180 vs 69 |
| `magnetico` | `magnético` | 69 | accented spelling 25,009 vs 69 |
| `nomada` | `nómada` | 68 | accented spelling 3,058 vs 68 |
| `esperabamos` | `esperar` | 68 | accented spelling 1,765 vs 68 |
| `optico` | `óptico` | 68 | accented spelling 28,920 vs 68 |
| `timida` | `tímido` | 68 | accented spelling 1,168 vs 68 |
| `pinguino` | `pingüino` | 68 | accented spelling 3,892 vs 68 |
| `sintesis` | `síntesis` | 68 | accented spelling 20,622 vs 68 |
| `irani` | `iraní` | 68 | accented spelling 10,033 vs 68 |
| `baez` | `báez` | 68 | accented spelling 597 vs 68 |
| `raco` | `racó` | 68 | accented spelling 400 vs 68 |
| `cañamo` | `cáñamo` | 68 | accented spelling 6,083 vs 68 |
| `estacio` | `estació` | 68 | accented spelling 368 vs 68 |
| `astrologia` | `astrología` | 68 | accented spelling 6,037 vs 68 |
| `estadia` | `estadía` | 67 | accented spelling 25,141 vs 67 |
| `calefaccion` | `calefacción` | 67 | accented spelling 108,726 vs 67 |
| `eter` | `éter` | 67 | accented spelling 2,265 vs 67 |
| `tension` | `tensión` | 67 | accented spelling 65,463 vs 67 |
| `maiz` | `maíz` | 67 | accented spelling 28,381 vs 67 |
| `aviñon` | `aviñón` | 67 | accented spelling 2,234 vs 67 |
| `macias` | `macías` | 66 | accented spelling 546 vs 66 |
| `camaron` | `camarón` | 66 | accented spelling 6,865 vs 66 |
| `raba` | `rabá` | 66 | accented spelling 462 vs 66 |
| `plasticas` | `plástico` | 66 | accented spelling 4,408 vs 66 |
| `papua` | `papúa` | 66 | accented spelling 994 vs 66 |
| `energetico` | `energético` | 66 | accented spelling 53,037 vs 66 |
| `esau` | `esaú` | 66 | accented spelling 6,090 vs 66 |
| `montgo` | `montgó` | 66 | accented spelling 620 vs 66 |
| `contemporanea` | `contemporáneo` | 66 | accented spelling 9,225 vs 66 |
| `electrolisis` | `electrólisis` | 66 | accented spelling 710 vs 66 |
| `dira` | `decir` | 66 | accented spelling 5,788 vs 66 |
| `superheroe` | `superhéroe` | 66 | accented spelling 3,782 vs 66 |
| `turo` | `turó` | 66 | accented spelling 396 vs 66 |
| `kefir` | `kéfir` | 66 | accented spelling 655 vs 66 |
| `hubieramos` | `haber` | 66 | accented spelling 2,030 vs 66 |
| `sento` | `sentar` | 66 | accented spelling 682 vs 66 |
| `inclusion` | `inclusión` | 65 | accented spelling 38,124 vs 65 |
| `maestria` | `maestría` | 65 | accented spelling 19,100 vs 65 |
| `optimo` | `óptimo` | 65 | accented spelling 64,540 vs 65 |
| `artico` | `ártico` | 65 | accented spelling 6,213 vs 65 |
| `comunicacion` | `comunicación` | 64 | accented spelling 277,097 vs 64 |
| `caratula` | `carátula` | 64 | accented spelling 1,398 vs 64 |
| `instantaneo` | `instantáneo` | 64 | accented spelling 25,886 vs 64 |
| `sindrome` | `síndrome` | 64 | accented spelling 35,843 vs 64 |
| `azoto` | `azotar` | 64 | accented spelling 538 vs 64 |
| `tendra` | `tener` | 64 | accented spelling 82,033 vs 64 |
| `preguntale` | `preguntar` | 64 | accented spelling 1,567 vs 64 |
| `moviles` | `móvil` | 64 | accented spelling 52,898 vs 64 |
| `sali` | `salir` | 64 | accented spelling 2,306 vs 64 |
| `copan` | `copán` | 64 | accented spelling 873 vs 64 |
| `malvasia` | `malvasía` | 64 | accented spelling 385 vs 64 |
| `conto` | `contar` | 64 | accented spelling 9,891 vs 64 |
| `cientifico` | `científico` | 64 | accented spelling 104,857 vs 64 |
| `indice` | `índice` | 64 | accented spelling 127,449 vs 64 |
| `amitie` | `amitié` | 64 | accented spelling 424 vs 64 |
| `martir` | `mártir` | 64 | accented spelling 4,948 vs 64 |
| `lapiz` | `lápiz` | 64 | accented spelling 21,935 vs 64 |
| `normandia` | `normandía` | 64 | accented spelling 4,113 vs 64 |
| `narcotico` | `narcótico` | 63 | accented spelling 2,251 vs 63 |
| `simbolo` | `símbolo` | 63 | accented spelling 58,018 vs 63 |
| `autorizo` | `autorizar` | 63 | accented spelling 1,127 vs 63 |
| `povoa` | `póvoa` | 63 | accented spelling 350 vs 63 |
| `arqueologico` | `arqueológico` | 63 | accented spelling 17,873 vs 63 |
| `biografia` | `biografía` | 63 | accented spelling 10,023 vs 63 |
| `bolson` | `bolsón` | 63 | accented spelling 807 vs 63 |
| `avion` | `avión` | 63 | accented spelling 288,494 vs 63 |
| `veria` | `ver` | 63 | accented spelling 1,230 vs 63 |
| `acustica` | `acústico` | 63 | accented spelling 4,945 vs 63 |
| `alimentacion` | `alimentación` | 63 | accented spelling 146,680 vs 63 |
| `incluido` | `incluir` | 63 | accented spelling 1,373 vs 63 |
| `portugues` | `portugués` | 62 | accented spelling 24,332 vs 62 |
| `tetuan` | `tetuán` | 62 | accented spelling 1,103 vs 62 |
| `metodologia` | `metodología` | 62 | accented spelling 40,780 vs 62 |
| `codigos` | `código` | 62 | accented spelling 22,740 vs 62 |
| `explosion` | `explosión` | 62 | accented spelling 23,957 vs 62 |
| `milimetro` | `milímetro` | 62 | accented spelling 133,020 vs 62 |
| `declaracion` | `declaración` | 62 | accented spelling 161,555 vs 62 |
| `comision` | `comisión` | 62 | accented spelling 161,856 vs 62 |
| `fronton` | `frontón` | 62 | accented spelling 849 vs 62 |
| `tunel` | `túnel` | 62 | accented spelling 23,438 vs 62 |
| `platano` | `plátano` | 62 | accented spelling 8,960 vs 62 |
| `podiamos` | `poder` | 62 | accented spelling 3,559 vs 62 |
| `clitoris` | `clítoris` | 62 | accented spelling 3,168 vs 62 |
| `jardineria` | `jardinería` | 62 | accented spelling 9,573 vs 62 |
| `mancora` | `máncora` | 62 | accented spelling 410 vs 62 |
| `minusvalido` | `minusválido` | 62 | accented spelling 1,800 vs 62 |
| `mios` | `mío` | 61 | accented spelling 6,180 vs 61 |
| `acabo` | `acabar` | 61 | accented spelling 4,656 vs 61 |
| `alejandria` | `alejandría` | 61 | accented spelling 5,550 vs 61 |
| `boyaca` | `boyacá` | 61 | accented spelling 1,067 vs 61 |
| `torsion` | `torsión` | 61 | accented spelling 6,189 vs 61 |
| `bermudez` | `bermúdez` | 61 | accented spelling 808 vs 61 |
| `fotografias` | `fotografía` | 61 | accented spelling 33,466 vs 61 |
| `inversion` | `inversión` | 61 | accented spelling 153,150 vs 61 |
| `bujia` | `bujía` | 61 | accented spelling 2,204 vs 61 |
| `indigenas` | `indígena` | 61 | accented spelling 23,463 vs 61 |
| `danes` | `danés` | 61 | accented spelling 8,423 vs 61 |
| `jupiter` | `júpiter` | 61 | accented spelling 6,236 vs 61 |
| `raiz` | `raíz` | 60 | accented spelling 60,157 vs 60 |
| `fabula` | `fábula` | 60 | accented spelling 1,660 vs 60 |
| `ruben` | `rubén` | 60 | accented spelling 6,993 vs 60 |
| `darsena` | `dársena` | 60 | accented spelling 497 vs 60 |
| `brigida` | `brígida` | 60 | accented spelling 498 vs 60 |
| `limon` | `limón` | 60 | accented spelling 25,861 vs 60 |
| `bucerias` | `bucerías` | 60 | accented spelling 350 vs 60 |
| `buho` | `búho` | 60 | accented spelling 3,125 vs 60 |
| `albedrio` | `albedrío` | 60 | accented spelling 4,263 vs 60 |
| `alcoholicas` | `alcohólico` | 59 | accented spelling 4,553 vs 59 |
| `subversion` | `subversión` | 59 | accented spelling 1,380 vs 59 |
| `tacon` | `tacón` | 59 | accented spelling 10,462 vs 59 |
| `quintin` | `quintín` | 59 | accented spelling 352 vs 59 |
| `olimpica` | `olímpico` | 59 | accented spelling 1,870 vs 59 |
| `tabernaculo` | `tabernáculo` | 59 | accented spelling 13,438 vs 59 |
| `tuvieramos` | `tener` | 59 | accented spelling 1,206 vs 59 |
| `electrico` | `eléctrico` | 59 | accented spelling 185,371 vs 59 |
| `curcuma` | `cúrcuma` | 59 | accented spelling 2,708 vs 59 |
| `baje` | `bajar` | 59 | accented spelling 380 vs 59 |
| `hercules` | `hércules` | 59 | accented spelling 2,286 vs 59 |
| `compas` | `compás` | 59 | accented spelling 3,787 vs 59 |
| `tarantula` | `tarántula` | 58 | accented spelling 365 vs 58 |
| `termica` | `térmico` | 58 | accented spelling 12,251 vs 58 |
| `clarin` | `clarín` | 58 | accented spelling 936 vs 58 |
| `societe` | `société` | 58 | accented spelling 474 vs 58 |
| `gluteo` | `glúteo` | 58 | accented spelling 2,147 vs 58 |
| `francfort` | `fráncfort` | 58 | accented spelling 15,177 vs 58 |
| `profecia` | `profecía` | 58 | accented spelling 12,754 vs 58 |
| `bejar` | `béjar` | 58 | accented spelling 588 vs 58 |
| `leidos` | `leer` | 58 | accented spelling 3,669 vs 58 |
| `evasion` | `evasión` | 58 | accented spelling 4,289 vs 58 |
| `galvan` | `galván` | 58 | accented spelling 536 vs 58 |
| `sillon` | `sillón` | 58 | accented spelling 10,869 vs 58 |
| `pilon` | `pilón` | 58 | accented spelling 520 vs 58 |
| `toxico` | `tóxico` | 57 | accented spelling 17,184 vs 57 |
| `joran` | `jorán` | 57 | accented spelling 304 vs 57 |
| `biceps` | `bíceps` | 57 | accented spelling 1,140 vs 57 |
| `electrodomesticos` | `electrodoméstico` | 57 | accented spelling 11,387 vs 57 |
| `eligio` | `elegir` | 57 | accented spelling 5,124 vs 57 |
| `botin` | `botín` | 57 | accented spelling 8,848 vs 57 |
| `idoneo` | `idóneo` | 57 | accented spelling 14,418 vs 57 |
| `xel-ha` | `xel-há` | 57 | accented spelling 328 vs 57 |
| `proteinas` | `proteína` | 57 | accented spelling 19,974 vs 57 |
| `contactenos` | `contactar` | 57 | accented spelling 9,635 vs 57 |
| `guarani` | `guaraní` | 57 | accented spelling 1,439 vs 57 |
| `diafano` | `diáfano` | 56 | accented spelling 2,527 vs 56 |
| `vereis` | `ver` | 56 | accented spelling 2,077 vs 56 |
| `panoramico` | `panorámico` | 56 | accented spelling 22,774 vs 56 |
| `natan` | `natán` | 56 | accented spelling 1,960 vs 56 |
| `gaudi` | `gaudí` | 56 | accented spelling 7,564 vs 56 |
| `parrafo` | `párrafo` | 56 | accented spelling 47,997 vs 56 |
| `penelope` | `penélope` | 56 | accented spelling 476 vs 56 |
| `cehegin` | `cehegín` | 56 | accented spelling 514 vs 56 |
| `sintomas` | `síntoma` | 56 | accented spelling 67,787 vs 56 |
| `continuen` | `continuar` | 56 | accented spelling 2,082 vs 56 |
| `habil` | `hábil` | 56 | accented spelling 13,123 vs 56 |
| `atomos` | `átomo` | 56 | accented spelling 3,272 vs 56 |
| `alquilo` | `alquilar` | 55 | accented spelling 353 vs 55 |
| `conexion` | `conexión` | 55 | accented spelling 336,463 vs 55 |
| `humedos` | `húmedo` | 55 | accented spelling 3,063 vs 55 |
| `iberico` | `ibérico` | 55 | accented spelling 7,198 vs 55 |
| `zacarias` | `zacarías` | 55 | accented spelling 4,757 vs 55 |
| `nijar` | `níjar` | 55 | accented spelling 308 vs 55 |
| `gavilan` | `gavilán` | 55 | accented spelling 414 vs 55 |
| `economica` | `económico` | 55 | accented spelling 51,714 vs 55 |
| `potosi` | `potosí` | 55 | accented spelling 2,100 vs 55 |
| `cantico` | `cántico` | 55 | accented spelling 2,648 vs 55 |
| `cosmetico` | `cosmético` | 55 | accented spelling 17,802 vs 55 |
| `termometro` | `termómetro` | 55 | accented spelling 8,751 vs 55 |
| `faraon` | `faraón` | 55 | accented spelling 19,366 vs 55 |
| `descubri` | `descubrir` | 54 | accented spelling 3,889 vs 54 |
| `chandal` | `chándal` | 54 | accented spelling 1,321 vs 54 |
| `tabula` | `tábula` | 54 | accented spelling 340 vs 54 |
| `lejia` | `lejía` | 54 | accented spelling 1,912 vs 54 |
| `academico` | `académico` | 54 | accented spelling 53,432 vs 54 |
| `heroismo` | `heroísmo` | 54 | accented spelling 1,510 vs 54 |
| `extrusion` | `extrusión` | 54 | accented spelling 7,265 vs 54 |
| `detras` | `detrás` | 54 | accented spelling 92,551 vs 54 |
| `moron` | `morón` | 54 | accented spelling 902 vs 54 |
| `policlinico` | `policlínico` | 54 | accented spelling 601 vs 54 |
| `razon` | `razón` | 54 | accented spelling 206,694 vs 54 |
| `neumatico` | `neumático` | 54 | accented spelling 51,422 vs 54 |
| `tias` | `tío` | 54 | accented spelling 731 vs 54 |
| `huracan` | `huracán` | 54 | accented spelling 16,271 vs 54 |
| `aisla` | `aislar` | 54 | accented spelling 586 vs 54 |
| `debi` | `deber` | 54 | accented spelling 568 vs 54 |
| `guarana` | `guaraná` | 54 | accented spelling 965 vs 54 |
| `atraves` | `através` | 54 | accented spelling 866 vs 54 |
| `citrico` | `cítrico` | 53 | accented spelling 6,319 vs 53 |
| `jazmin` | `jazmín` | 53 | accented spelling 2,159 vs 53 |
| `actue` | `actuar` | 53 | accented spelling 2,856 vs 53 |
| `ceara` | `ceará` | 53 | accented spelling 789 vs 53 |
| `doblo` | `doblar` | 53 | accented spelling 356 vs 53 |
| `automata` | `autómata` | 53 | accented spelling 1,172 vs 53 |
| `chaman` | `chamán` | 53 | accented spelling 1,935 vs 53 |
| `aguila` | `águila` | 53 | accented spelling 9,556 vs 53 |
| `relacion` | `relación` | 53 | accented spelling 465,544 vs 53 |
| `sion` | `sión` | 53 | accented spelling 6,601 vs 53 |
| `triada` | `tríada` | 52 | accented spelling 1,002 vs 52 |
| `area` | `área` | 52 | accented spelling 419,703 vs 52 |
| `mazarron` | `mazarrón` | 52 | accented spelling 1,442 vs 52 |
| `competa` | `cómpeta` | 52 | accented spelling 708 vs 52 |
| `lengueta` | `lengüeta` | 52 | accented spelling 3,346 vs 52 |
| `cuauhtemoc` | `cuauhtémoc` | 52 | accented spelling 780 vs 52 |
| `queriamos` | `querer` | 52 | accented spelling 5,191 vs 52 |
| `dolar` | `dólar` | 52 | accented spelling 105,862 vs 52 |
| `almoradi` | `almoradí` | 52 | accented spelling 288 vs 52 |
| `cafarnaum` | `cafarnaúm` | 52 | accented spelling 430 vs 52 |
| `vivio` | `vivir` | 52 | accented spelling 9,022 vs 52 |
| `horoscopo` | `horóscopo` | 52 | accented spelling 4,845 vs 52 |
| `bailen` | `bailén` | 52 | accented spelling 330 vs 52 |
| `tuyu` | `tuyú` | 52 | accented spelling 328 vs 52 |
| `odontologico` | `odontológico` | 52 | accented spelling 1,854 vs 52 |
| `barcena` | `bárcena` | 52 | accented spelling 311 vs 52 |
| `analogica` | `analógico` | 52 | accented spelling 2,423 vs 52 |
| `basquet` | `básquet` | 52 | accented spelling 484 vs 52 |
| `liston` | `listón` | 52 | accented spelling 3,218 vs 52 |
| `boqueron` | `boquerón` | 51 | accented spelling 493 vs 51 |
| `mispa` | `mispá` | 51 | accented spelling 346 vs 51 |
| `baston` | `bastón` | 51 | accented spelling 5,674 vs 51 |
| `preparacion` | `preparación` | 51 | accented spelling 91,743 vs 51 |
| `cienaga` | `ciénaga` | 51 | accented spelling 809 vs 51 |
| `alumina` | `alúmina` | 51 | accented spelling 941 vs 51 |
| `pondre` | `poner` | 51 | accented spelling 2,925 vs 51 |
| `camboriu` | `camboriú` | 51 | accented spelling 332 vs 51 |
| `galvez` | `gálvez` | 51 | accented spelling 768 vs 51 |
| `sanguinea` | `sanguíneo` | 51 | accented spelling 4,584 vs 51 |
| `investigacion` | `investigación` | 50 | accented spelling 356,500 vs 50 |
| `chiloe` | `chiloé` | 50 | accented spelling 872 vs 50 |
| `castellon` | `castellón` | 50 | accented spelling 5,781 vs 50 |
| `asesorias` | `asesoría` | 50 | accented spelling 852 vs 50 |
| `geografica` | `geográfico` | 50 | accented spelling 9,986 vs 50 |
| `ionica` | `iónico` | 50 | accented spelling 412 vs 50 |
| `etiope` | `etíope` | 50 | accented spelling 2,124 vs 50 |
| `timido` | `tímido` | 50 | accented spelling 4,873 vs 50 |
| `clasicos` | `clásico` | 50 | accented spelling 15,862 vs 50 |
| `mastil` | `mástil` | 50 | accented spelling 5,753 vs 50 |
| `simpatico` | `simpático` | 50 | accented spelling 6,749 vs 50 |
| `exclusion` | `exclusión` | 50 | accented spelling 23,370 vs 50 |
| `publicos` | `público` | 50 | accented spelling 39,484 vs 50 |
| `politecnico` | `politécnico` | 50 | accented spelling 2,648 vs 50 |
| `teoria` | `teoría` | 50 | accented spelling 59,722 vs 50 |
| `arquitectonico` | `arquitectónico` | 50 | accented spelling 24,536 vs 50 |
| `melodia` | `melodía` | 50 | accented spelling 9,294 vs 50 |
| `davila` | `dávila` | 50 | accented spelling 551 vs 50 |
| `sauco` | `saúco` | 49 | accented spelling 485 vs 49 |
| `chillon` | `chillón` | 49 | accented spelling 493 vs 49 |
| `celula` | `célula` | 49 | accented spelling 72,873 vs 49 |
| `dispersion` | `dispersión` | 49 | accented spelling 10,603 vs 49 |
| `guemes` | `güemes` | 49 | accented spelling 258 vs 49 |
| `romantico` | `romántico` | 49 | accented spelling 37,500 vs 49 |
| `historicamente` | `históricamente` | 49 | accented spelling 9,357 vs 49 |
| `cortazar` | `cortázar` | 49 | accented spelling 508 vs 49 |
| `esteli` | `estelí` | 49 | accented spelling 486 vs 49 |
| `palamos` | `palamós` | 49 | accented spelling 922 vs 49 |
| `concepcion` | `concepción` | 49 | accented spelling 26,763 vs 49 |
| `envies` | `enviar` | 49 | accented spelling 1,386 vs 49 |
| `antibiotico` | `antibiótico` | 49 | accented spelling 13,665 vs 49 |
| `peten` | `petén` | 49 | accented spelling 616 vs 49 |
| `calo` | `calar` | 49 | accented spelling 276 vs 49 |
| `emblematico` | `emblemático` | 49 | accented spelling 16,204 vs 49 |
| `tribulacion` | `tribulación` | 49 | accented spelling 6,885 vs 49 |
| `cortes` | `cortés` | 49 | accented spelling 5,168 vs 49 |
| `caiman` | `caimán` | 49 | accented spelling 6,133 vs 49 |
| `localizacion` | `localización` | 49 | accented spelling 44,070 vs 49 |
| `rigido` | `rígido` | 49 | accented spelling 17,728 vs 49 |
| `exhorto` | `exhortar` | 48 | accented spelling 855 vs 48 |
| `micrometro` | `micrómetro` | 48 | accented spelling 815 vs 48 |
| `aereo` | `aéreo` | 48 | accented spelling 239,320 vs 48 |
| `osnabruck` | `osnabrück` | 48 | accented spelling 432 vs 48 |
| `juridico` | `jurídico` | 48 | accented spelling 44,276 vs 48 |
| `yasuni` | `yasuní` | 48 | accented spelling 428 vs 48 |
| `damian` | `damián` | 48 | accented spelling 1,096 vs 48 |
| `capto` | `captar` | 48 | accented spelling 546 vs 48 |
| `hipodromo` | `hipódromo` | 48 | accented spelling 1,977 vs 48 |
| `en-linea` | `en-línea` | 48 | accented spelling 466 vs 48 |
| `tendreis` | `tener` | 48 | accented spelling 2,748 vs 48 |
| `serafin` | `serafín` | 48 | accented spelling 977 vs 48 |
| `cirugia` | `cirugía` | 48 | accented spelling 102,151 vs 48 |
| `tipico` | `típico` | 48 | accented spelling 54,760 vs 48 |
| `pichon` | `pichón` | 48 | accented spelling 688 vs 48 |
| `distribucion` | `distribución` | 48 | accented spelling 138,671 vs 48 |
| `hincapie` | `hincapié` | 48 | accented spelling 13,770 vs 48 |
| `curriculo` | `currículo` | 48 | accented spelling 6,725 vs 48 |
| `velazquez` | `velázquez` | 48 | accented spelling 2,667 vs 48 |
| `comun` | `común` | 48 | accented spelling 241,566 vs 48 |
| `melendez` | `meléndez` | 48 | accented spelling 522 vs 48 |
| `florez` | `flórez` | 48 | accented spelling 280 vs 48 |
| `vehiculos` | `vehículo` | 48 | accented spelling 70,485 vs 48 |
| `intimos` | `íntimo` | 47 | accented spelling 1,840 vs 47 |
| `platon` | `platón` | 47 | accented spelling 2,206 vs 47 |
| `pelicano` | `pelícano` | 47 | accented spelling 870 vs 47 |
| `manases` | `manasés` | 47 | accented spelling 6,036 vs 47 |
| `turisticas` | `turístico` | 47 | accented spelling 11,833 vs 47 |
| `sinai` | `sinaí` | 47 | accented spelling 5,318 vs 47 |
| `matematica` | `matemática` | 47 | accented spelling 8,098 vs 47 |
| `olvideis` | `olvidar` | 47 | accented spelling 661 vs 47 |
| `solis` | `solís` | 47 | accented spelling 1,334 vs 47 |
| `historica` | `histórico` | 47 | accented spelling 20,350 vs 47 |
| `popurri` | `popurrí` | 47 | accented spelling 261 vs 47 |
| `amazonico` | `amazónico` | 47 | accented spelling 2,976 vs 47 |
| `israeli` | `israelí` | 47 | accented spelling 19,142 vs 47 |
| `estimo` | `estimar` | 47 | accented spelling 1,587 vs 47 |
| `formacion` | `formación` | 47 | accented spelling 209,642 vs 47 |
| `espia` | `espía` | 47 | accented spelling 7,257 vs 47 |
| `lerida` | `lérida` | 47 | accented spelling 764 vs 47 |
| `buhler` | `bühler` | 47 | accented spelling 648 vs 47 |
| `experimente` | `experimentar` | 47 | accented spelling 610 vs 47 |
| `frigorifico` | `frigorífico` | 47 | accented spelling 18,007 vs 47 |
| `fundacio` | `fundació` | 47 | accented spelling 2,454 vs 47 |
| `grabacion` | `grabación` | 47 | accented spelling 51,432 vs 47 |
| `espectaculos` | `espectáculo` | 47 | accented spelling 13,067 vs 47 |
| `habitos` | `hábito` | 46 | accented spelling 16,352 vs 46 |
| `elastica` | `elástico` | 46 | accented spelling 6,066 vs 46 |
| `bayamon` | `bayamón` | 46 | accented spelling 401 vs 46 |
| `paraiba` | `paraíba` | 46 | accented spelling 276 vs 46 |
| `quiza` | `quizá` | 46 | accented spelling 41,493 vs 46 |
| `ampliacion` | `ampliación` | 46 | accented spelling 35,266 vs 46 |
| `tesalonica` | `tesalónica` | 46 | accented spelling 1,964 vs 46 |
| `reflexion` | `reflexión` | 46 | accented spelling 33,768 vs 46 |
| `veais` | `ver` | 46 | accented spelling 818 vs 46 |
| `colico` | `cólico` | 46 | accented spelling 1,698 vs 46 |
| `halcon` | `halcón` | 46 | accented spelling 3,215 vs 46 |
| `jugue` | `jugar` | 46 | accented spelling 548 vs 46 |
| `jonico` | `jónico` | 46 | accented spelling 811 vs 46 |
| `andres` | `andrés` | 46 | accented spelling 11,141 vs 46 |
| `hagais` | `hacer` | 46 | accented spelling 1,696 vs 46 |
| `axarquia` | `axarquía` | 46 | accented spelling 604 vs 46 |
| `debil` | `débil` | 46 | accented spelling 33,982 vs 46 |
| `oceanica` | `oceánico` | 46 | accented spelling 956 vs 46 |
| `hipolito` | `hipólito` | 46 | accented spelling 474 vs 46 |
| `tematica` | `temática` | 46 | accented spelling 18,393 vs 46 |
| `serrania` | `serranía` | 46 | accented spelling 967 vs 46 |
| `ceramico` | `cerámico` | 46 | accented spelling 6,491 vs 46 |
| `cardan` | `cardán` | 46 | accented spelling 915 vs 46 |
| `auditoria` | `auditoría` | 46 | accented spelling 31,097 vs 46 |
| `maraton` | `maratón` | 45 | accented spelling 7,687 vs 45 |
| `najera` | `nájera` | 45 | accented spelling 440 vs 45 |
| `kluber` | `klüber` | 45 | accented spelling 246 vs 45 |
| `calendula` | `caléndula` | 45 | accented spelling 959 vs 45 |
| `moscu` | `moscú` | 45 | accented spelling 41,452 vs 45 |
| `sepulveda` | `sepúlveda` | 45 | accented spelling 722 vs 45 |
| `decimo` | `décimo` | 45 | accented spelling 12,798 vs 45 |
| `aerolinea` | `aerolínea` | 45 | accented spelling 77,346 vs 45 |
| `energias` | `energía` | 45 | accented spelling 14,779 vs 45 |
| `volvere` | `volver` | 45 | accented spelling 2,833 vs 45 |
| `reuna` | `reunir` | 45 | accented spelling 1,034 vs 45 |
| `automoviles` | `automóvil` | 45 | accented spelling 23,368 vs 45 |
| `autonomo` | `autónomo` | 45 | accented spelling 25,535 vs 45 |
| `atun` | `atún` | 45 | accented spelling 6,974 vs 45 |
| `paladin` | `paladín` | 45 | accented spelling 695 vs 45 |
| `gutierrez` | `gutiérrez` | 45 | accented spelling 5,328 vs 45 |
| `argon` | `argón` | 45 | accented spelling 1,138 vs 45 |
| `tipica` | `típico` | 44 | accented spelling 10,066 vs 44 |
| `agustin` | `agustín` | 44 | accented spelling 6,575 vs 44 |
| `conyuge` | `cónyuge` | 44 | accented spelling 15,164 vs 44 |
| `nordico` | `nórdico` | 44 | accented spelling 4,881 vs 44 |
| `espatula` | `espátula` | 44 | accented spelling 3,041 vs 44 |
| `quimico` | `químico` | 44 | accented spelling 60,456 vs 44 |
| `taxon` | `taxón` | 44 | accented spelling 605 vs 44 |
| `retractil` | `retráctil` | 44 | accented spelling 3,787 vs 44 |
| `jaen` | `jaén` | 44 | accented spelling 4,980 vs 44 |
| `multilingue` | `multilingüe` | 44 | accented spelling 10,092 vs 44 |
| `espectaculo` | `espectáculo` | 44 | accented spelling 48,510 vs 44 |
| `homilia` | `homilía` | 44 | accented spelling 3,202 vs 44 |
| `ataco` | `atacar` | 44 | accented spelling 2,312 vs 44 |
| `superheroes` | `superhéroe` | 44 | accented spelling 1,397 vs 44 |
| `getsemani` | `getsemaní` | 44 | accented spelling 1,388 vs 44 |
| `playon` | `playón` | 44 | accented spelling 243 vs 44 |
| `naci` | `nacer` | 44 | accented spelling 2,045 vs 44 |
| `hipico` | `hípico` | 44 | accented spelling 861 vs 44 |
| `jamon` | `jamón` | 44 | accented spelling 10,831 vs 44 |
| `inmunologico` | `inmunológico` | 43 | accented spelling 12,865 vs 43 |
| `caia` | `caer` | 43 | accented spelling 1,356 vs 43 |
| `esparrago` | `espárrago` | 43 | accented spelling 2,035 vs 43 |
| `increiblemente` | `increíblemente` | 43 | accented spelling 18,550 vs 43 |
| `cuadriceps` | `cuádriceps` | 43 | accented spelling 532 vs 43 |
| `calidas` | `cálido` | 43 | accented spelling 2,911 vs 43 |
| `cafes` | `café` | 43 | accented spelling 6,836 vs 43 |
| `economicas` | `económico` | 43 | accented spelling 23,023 vs 43 |
| `maipu` | `maipú` | 43 | accented spelling 378 vs 43 |
| `carillon` | `carillón` | 43 | accented spelling 372 vs 43 |
| `automovil` | `automóvil` | 43 | accented spelling 70,439 vs 43 |
| `kurfurstendamm` | `kurfürstendamm` | 43 | accented spelling 608 vs 43 |
| `latinoamerica` | `latinoamérica` | 43 | accented spelling 26,898 vs 43 |
| `atalia` | `atalía` | 43 | accented spelling 538 vs 43 |
| `tripode` | `trípode` | 43 | accented spelling 5,034 vs 43 |
| `liquidos` | `líquido` | 42 | accented spelling 16,082 vs 42 |
| `jerico` | `jericó` | 42 | accented spelling 4,232 vs 42 |
| `egoista` | `egoísta` | 42 | accented spelling 6,567 vs 42 |
| `anomalia` | `anomalía` | 42 | accented spelling 7,810 vs 42 |
| `tarapaca` | `tarapacá` | 42 | accented spelling 388 vs 42 |
| `acido` | `ácido` | 42 | accented spelling 63,272 vs 42 |
| `mistico` | `místico` | 42 | accented spelling 6,790 vs 42 |
| `sermon` | `sermón` | 42 | accented spelling 5,239 vs 42 |
| `promocion` | `promoción` | 42 | accented spelling 112,903 vs 42 |
| `estevez` | `estévez` | 42 | accented spelling 350 vs 42 |
| `arrojo` | `arrojar` | 42 | accented spelling 1,835 vs 42 |
| `ojen` | `ojén` | 42 | accented spelling 264 vs 42 |
| `comence` | `comenzar` | 42 | accented spelling 5,102 vs 42 |
| `mataro` | `mataró` | 42 | accented spelling 1,622 vs 42 |
| `amsterdam-schiphol` | `ámsterdam-schiphol` | 42 | accented spelling 354 vs 42 |
| `catedra` | `cátedra` | 42 | accented spelling 4,876 vs 42 |
| `seran` | `ser` | 42 | accented spelling 100,704 vs 42 |
| `narro` | `narrar` | 42 | accented spelling 615 vs 42 |
| `lamina` | `lámina` | 42 | accented spelling 19,675 vs 42 |
| `seais` | `ser` | 42 | accented spelling 2,597 vs 42 |
| `organizacion` | `organización` | 42 | accented spelling 312,811 vs 42 |
| `oira` | `oír` | 42 | accented spelling 887 vs 42 |
| `difusion` | `difusión` | 42 | accented spelling 37,368 vs 42 |
| `periodico` | `periódico` | 42 | accented spelling 49,983 vs 42 |
| `sipan` | `sipán` | 42 | accented spelling 210 vs 42 |
| `murcielago` | `murciélago` | 42 | accented spelling 3,179 vs 42 |
| `teofilo` | `teófilo` | 42 | accented spelling 472 vs 42 |
| `vudu` | `vudú` | 41 | accented spelling 589 vs 41 |
| `intimamente` | `íntimamente` | 41 | accented spelling 3,647 vs 41 |
| `toco` | `tocar` | 41 | accented spelling 4,837 vs 41 |
| `abas` | `abás` | 41 | accented spelling 272 vs 41 |
| `gastronomico` | `gastronómico` | 41 | accented spelling 15,578 vs 41 |
| `elegi` | `elegir` | 41 | accented spelling 2,664 vs 41 |
| `joaquin` | `joaquín` | 41 | accented spelling 5,824 vs 41 |
| `purpura` | `púrpura` | 41 | accented spelling 13,874 vs 41 |
| `geometria` | `geometría` | 41 | accented spelling 12,886 vs 41 |
| `extasis` | `éxtasis` | 41 | accented spelling 3,761 vs 41 |
| `fotografa` | `fotógrafo` | 41 | accented spelling 1,378 vs 41 |
| `vinicola` | `vinícola` | 41 | accented spelling 3,004 vs 41 |
| `cateter` | `catéter` | 41 | accented spelling 6,871 vs 41 |
| `sarapiqui` | `sarapiquí` | 41 | accented spelling 220 vs 41 |
| `cervix` | `cérvix` | 41 | accented spelling 868 vs 41 |
| `traian` | `traer` | 41 | accented spelling 829 vs 41 |
| `echeverria` | `echeverría` | 41 | accented spelling 456 vs 41 |
| `miquelon` | `miquelón` | 41 | accented spelling 600 vs 41 |
| `videocamara` | `videocámara` | 41 | accented spelling 4,132 vs 41 |
| `laban` | `labán` | 41 | accented spelling 3,176 vs 41 |
| `porcelanico` | `porcelánico` | 41 | accented spelling 1,859 vs 41 |
| `callejon` | `callejón` | 41 | accented spelling 6,274 vs 41 |
| `erroneamente` | `erróneamente` | 41 | accented spelling 4,003 vs 41 |
| `albumina` | `albúmina` | 41 | accented spelling 1,037 vs 41 |
| `pequeñin` | `pequeñín` | 41 | accented spelling 212 vs 41 |
| `sotano` | `sótano` | 41 | accented spelling 14,638 vs 41 |
| `iliada` | `ilíada` | 41 | accented spelling 272 vs 41 |
| `creiste` | `creer` | 41 | accented spelling 221 vs 41 |
| `nurburgring` | `nürburgring` | 41 | accented spelling 394 vs 41 |
| `mineria` | `minería` | 41 | accented spelling 25,598 vs 41 |
| `tachira` | `táchira` | 41 | accented spelling 494 vs 41 |
| `balon` | `balón` | 41 | accented spelling 19,197 vs 41 |
| `colposcopia` | `colposcopía` | 41 | accented spelling 320 vs 41 |
| `utilizacion` | `utilización` | 41 | accented spelling 87,865 vs 41 |
| `subscribete` | `subscríbete` | 41 | accented spelling 2,978 vs 41 |
| `clinico` | `clínico` | 41 | accented spelling 37,049 vs 41 |
| `omoplato` | `omóplato` | 41 | accented spelling 422 vs 41 |
| `bernabe` | `bernabé` | 40 | accented spelling 2,903 vs 40 |
| `cancerigenas` | `cancerígeno` | 40 | accented spelling 922 vs 40 |
| `sudamerica` | `sudamérica` | 40 | accented spelling 9,953 vs 40 |
| `popocatepetl` | `popocatépetl` | 40 | accented spelling 206 vs 40 |
| `henriquez` | `henríquez` | 40 | accented spelling 410 vs 40 |
| `versatil` | `versátil` | 40 | accented spelling 23,046 vs 40 |
| `cantu` | `cantú` | 40 | accented spelling 226 vs 40 |
| `ammon` | `ammón` | 40 | accented spelling 1,066 vs 40 |
| `suarez` | `suárez` | 40 | accented spelling 3,949 vs 40 |
| `lesbico` | `lésbico` | 40 | accented spelling 1,082 vs 40 |
| `egoismo` | `egoísmo` | 40 | accented spelling 6,365 vs 40 |
| `judaismo` | `judaísmo` | 40 | accented spelling 3,883 vs 40 |
| `vestibulo` | `vestíbulo` | 40 | accented spelling 21,595 vs 40 |
| `efectue` | `efectuar` | 40 | accented spelling 1,448 vs 40 |
| `negueb` | `négueb` | 40 | accented spelling 330 vs 40 |
| `biologia` | `biología` | 40 | accented spelling 15,066 vs 40 |
| `ravena` | `rávena` | 40 | accented spelling 712 vs 40 |
| `analogico` | `analógico` | 40 | accented spelling 12,082 vs 40 |
| `manabi` | `manabí` | 40 | accented spelling 1,060 vs 40 |
| `galapago` | `galápago` | 40 | accented spelling 1,722 vs 40 |
| `anatomia` | `anatomía` | 40 | accented spelling 7,582 vs 40 |
| `craneo` | `cráneo` | 40 | accented spelling 9,578 vs 40 |
| `tabu` | `tabú` | 40 | accented spelling 2,570 vs 40 |
| `oracion` | `oración` | 40 | accented spelling 81,396 vs 40 |
| `psicologico` | `psicológico` | 39 | accented spelling 18,561 vs 39 |
| `tradicion` | `tradición` | 39 | accented spelling 76,320 vs 39 |
| `organica` | `orgánico` | 39 | accented spelling 12,651 vs 39 |
| `arbol` | `árbol` | 39 | accented spelling 103,196 vs 39 |
| `atras` | `atrás` | 39 | accented spelling 110,235 vs 39 |
| `geografia` | `geografía` | 39 | accented spelling 13,262 vs 39 |
| `innovacion` | `innovación` | 39 | accented spelling 117,466 vs 39 |
| `alergeno` | `alérgeno` | 39 | accented spelling 3,189 vs 39 |
| `jalon` | `jalón` | 39 | accented spelling 731 vs 39 |
| `montgri` | `montgrí` | 39 | accented spelling 478 vs 39 |
| `garzon` | `garzón` | 39 | accented spelling 718 vs 39 |
| `yañez` | `yáñez` | 39 | accented spelling 240 vs 39 |
| `tepoztlan` | `tepoztlán` | 39 | accented spelling 352 vs 39 |
| `tampon` | `tampón` | 39 | accented spelling 2,229 vs 39 |
| `dormi` | `dormir` | 39 | accented spelling 432 vs 39 |
| `barbaro` | `bárbaro` | 39 | accented spelling 2,141 vs 39 |
| `conclusion` | `conclusión` | 39 | accented spelling 54,215 vs 39 |
| `esteril` | `estéril` | 39 | accented spelling 6,334 vs 39 |
| `paracaida` | `paracaída` | 39 | accented spelling 950 vs 39 |
| `enfermeria` | `enfermería` | 39 | accented spelling 16,820 vs 39 |
| `champu` | `champú` | 39 | accented spelling 11,927 vs 39 |
| `estuvieramos` | `estar` | 38 | accented spelling 845 vs 38 |
| `sera` | `ser` | 38 | accented spelling 308,622 vs 38 |
| `maracuya` | `maracuyá` | 38 | accented spelling 607 vs 38 |
| `caracteristico` | `característico` | 38 | accented spelling 17,940 vs 38 |
| `sofreir` | `sofreír` | 38 | accented spelling 1,144 vs 38 |
| `capitulos` | `capítulo` | 38 | accented spelling 7,067 vs 38 |
| `fistula` | `fístula` | 38 | accented spelling 1,305 vs 38 |
| `meti` | `meter` | 38 | accented spelling 272 vs 38 |
| `periferico` | `periférico` | 38 | accented spelling 8,267 vs 38 |
| `anonimo` | `anónimo` | 38 | accented spelling 28,012 vs 38 |
| `especificamente` | `específicamente` | 38 | accented spelling 57,508 vs 38 |
| `metodos` | `método` | 38 | accented spelling 57,229 vs 38 |
| `oceanico` | `oceánico` | 38 | accented spelling 3,096 vs 38 |
| `absalon` | `absalón` | 38 | accented spelling 3,618 vs 38 |
| `nacar` | `nácar` | 38 | accented spelling 1,149 vs 38 |
| `supervision` | `supervisión` | 38 | accented spelling 42,282 vs 38 |
| `eroticas` | `erótico` | 38 | accented spelling 893 vs 38 |
| `demografica` | `demográfico` | 38 | accented spelling 3,974 vs 38 |
| `canovas` | `cánovas` | 38 | accented spelling 230 vs 38 |
| `intima` | `íntimo` | 38 | accented spelling 4,159 vs 38 |
| `oiste` | `oír` | 38 | accented spelling 402 vs 38 |
| `rugen` | `rügen` | 38 | accented spelling 396 vs 38 |
| `canape` | `canapé` | 38 | accented spelling 590 vs 38 |
| `brocoli` | `brócoli` | 38 | accented spelling 3,590 vs 38 |
| `yazidi` | `yazidí` | 38 | accented spelling 238 vs 38 |
| `manati` | `manatí` | 37 | accented spelling 632 vs 37 |
| `dispondra` | `disponer` | 37 | accented spelling 2,070 vs 37 |
| `anahuac` | `anáhuac` | 37 | accented spelling 430 vs 37 |
| `minimamente` | `mínimamente` | 37 | accented spelling 3,286 vs 37 |
| `higado` | `hígado` | 37 | accented spelling 36,701 vs 37 |
| `meditacion` | `meditación` | 37 | accented spelling 27,178 vs 37 |
| `satanas` | `satanás` | 37 | accented spelling 21,060 vs 37 |
| `videografo` | `videógrafo` | 37 | accented spelling 267 vs 37 |
| `ibamos` | `ir` | 37 | accented spelling 2,184 vs 37 |
| `iluminacion` | `iluminación` | 37 | accented spelling 81,383 vs 37 |
| `accio` | `acció` | 37 | accented spelling 212 vs 37 |
| `picon` | `picón` | 37 | accented spelling 285 vs 37 |
| `subterraneas` | `subterráneo` | 37 | accented spelling 1,976 vs 37 |
| `recibiras` | `recibir` | 37 | accented spelling 16,056 vs 37 |
| `afin` | `afín` | 37 | accented spelling 5,164 vs 37 |
| `limitacion` | `limitación` | 37 | accented spelling 54,936 vs 37 |
| `psicologia` | `psicología` | 37 | accented spelling 21,033 vs 37 |
| `alcacer` | `alcácer` | 37 | accented spelling 216 vs 37 |
| `pirateria` | `piratería` | 36 | accented spelling 4,020 vs 36 |
| `quiropractico` | `quiropráctico` | 36 | accented spelling 3,308 vs 36 |
| `incredulo` | `incrédulo` | 36 | accented spelling 2,550 vs 36 |
| `suni` | `suní` | 36 | accented spelling 514 vs 36 |
| `señale` | `señalar` | 36 | accented spelling 220 vs 36 |
| `neutron` | `neutrón` | 36 | accented spelling 1,433 vs 36 |
| `tramites` | `trámite` | 36 | accented spelling 4,501 vs 36 |
| `diafana` | `diáfano` | 36 | accented spelling 521 vs 36 |
| `compro` | `comprar` | 36 | accented spelling 7,007 vs 36 |
| `zoologico` | `zoológico` | 36 | accented spelling 10,709 vs 36 |
| `valida` | `válido` | 36 | accented spelling 14,825 vs 36 |
| `cuanta` | `cuánto` | 36 | accented spelling 3,268 vs 36 |
| `isotopo` | `isótopo` | 36 | accented spelling 1,009 vs 36 |
| `comite` | `comité` | 36 | accented spelling 98,519 vs 36 |
| `pildora` | `píldora` | 36 | accented spelling 17,419 vs 36 |
| `aminoacido` | `aminoácido` | 36 | accented spelling 8,726 vs 36 |
| `pentecostes` | `pentecostés` | 36 | accented spelling 3,799 vs 36 |
| `reposteria` | `repostería` | 36 | accented spelling 3,001 vs 36 |
| `pajaros` | `pájaro` | 36 | accented spelling 8,966 vs 36 |
| `ecija` | `écija` | 36 | accented spelling 406 vs 36 |
| `tapon` | `tapón` | 36 | accented spelling 7,317 vs 36 |
| `amoniaco` | `amoníaco` | 36 | accented spelling 3,110 vs 36 |
| `contruccion` | `contrucción` | 35 | accented spelling 264 vs 35 |
| `alienigena` | `alienígena` | 35 | accented spelling 4,456 vs 35 |
| `sinfonia` | `sinfonía` | 35 | accented spelling 2,659 vs 35 |
| `tulipan` | `tulipán` | 35 | accented spelling 1,530 vs 35 |
| `subtitulos` | `subtítulo` | 35 | accented spelling 5,140 vs 35 |
| `futon` | `futón` | 35 | accented spelling 2,279 vs 35 |
| `vendre` | `venir` | 35 | accented spelling 680 vs 35 |
| `carrion` | `carrión` | 35 | accented spelling 898 vs 35 |
| `chavin` | `chavín` | 35 | accented spelling 268 vs 35 |
| `merito` | `mérito` | 35 | accented spelling 9,549 vs 35 |
| `historicos` | `histórico` | 35 | accented spelling 25,470 vs 35 |
| `aligator` | `aligátor` | 35 | accented spelling 265 vs 35 |
| `lanzo` | `lanzar` | 35 | accented spelling 14,652 vs 35 |
| `arcen` | `arcén` | 35 | accented spelling 303 vs 35 |
| `ecologica` | `ecológico` | 35 | accented spelling 9,292 vs 35 |
| `guibea` | `guibeá` | 35 | accented spelling 576 vs 35 |
| `alaro` | `alaró` | 35 | accented spelling 400 vs 35 |
| `academica` | `académico` | 35 | accented spelling 9,029 vs 35 |
| `ofrecera` | `ofrecer` | 35 | accented spelling 10,645 vs 35 |
| `pakistani` | `pakistaní` | 35 | accented spelling 1,211 vs 35 |
| `bazan` | `bazán` | 35 | accented spelling 240 vs 35 |
| `naaman` | `naamán` | 35 | accented spelling 1,204 vs 35 |
| `escribi` | `escribir` | 35 | accented spelling 3,167 vs 35 |
| `horreo` | `hórreo` | 35 | accented spelling 239 vs 35 |
| `pruebalo` | `pruébalo` | 35 | accented spelling 1,689 vs 35 |
| `benicarlo` | `benicarló` | 35 | accented spelling 716 vs 35 |
| `encia` | `encía` | 35 | accented spelling 6,731 vs 35 |
| `partia` | `partir` | 35 | accented spelling 374 vs 35 |
| `segui` | `seguir` | 35 | accented spelling 1,615 vs 35 |
| `dagon` | `dagón` | 35 | accented spelling 468 vs 35 |
| `septimo` | `séptimo` | 35 | accented spelling 24,051 vs 35 |
| `fragil` | `frágil` | 35 | accented spelling 10,288 vs 35 |
| `tecnologica` | `tecnológico` | 35 | accented spelling 12,951 vs 35 |
| `heroe` | `héroe` | 35 | accented spelling 27,893 vs 35 |
| `unicas` | `único` | 35 | accented spelling 17,501 vs 35 |
| `paysandu` | `paysandú` | 35 | accented spelling 326 vs 35 |
| `elastico` | `elástico` | 34 | accented spelling 25,278 vs 34 |
| `canonica` | `canónico` | 34 | accented spelling 602 vs 34 |
| `martov` | `mártov` | 34 | accented spelling 190 vs 34 |
| `barragan` | `barragán` | 34 | accented spelling 520 vs 34 |
| `cancelacion` | `cancelación` | 34 | accented spelling 49,878 vs 34 |
| `futbolin` | `futbolín` | 34 | accented spelling 1,101 vs 34 |
| `hialuronico` | `hialurónico` | 34 | accented spelling 4,414 vs 34 |
| `rectangulo` | `rectángulo` | 34 | accented spelling 7,634 vs 34 |
| `andujar` | `andújar` | 34 | accented spelling 554 vs 34 |
| `codecs` | `códecs` | 34 | accented spelling 1,074 vs 34 |
| `alcorcon` | `alcorcón` | 34 | accented spelling 910 vs 34 |
| `vibora` | `víbora` | 34 | accented spelling 1,231 vs 34 |
| `psicologo` | `psicólogo` | 34 | accented spelling 6,703 vs 34 |
| `aleksei` | `alekséi` | 34 | accented spelling 246 vs 34 |
| `transportacion` | `transportación` | 34 | accented spelling 4,259 vs 34 |
| `alla` | `allá` | 34 | accented spelling 137,341 vs 34 |
| `anonima` | `anónimo` | 34 | accented spelling 8,483 vs 34 |
| `impio` | `impío` | 34 | accented spelling 6,424 vs 34 |
| `nescafe` | `nescafé` | 34 | accented spelling 460 vs 34 |
| `crei` | `creer` | 34 | accented spelling 1,332 vs 34 |
| `portabebe` | `portabebé` | 34 | accented spelling 472 vs 34 |
| `hepatica` | `hepático` | 34 | accented spelling 4,117 vs 34 |
| `descargate` | `descárgate` | 34 | accented spelling 2,232 vs 34 |
| `rabida` | `rábida` | 34 | accented spelling 218 vs 34 |
| `ataud` | `ataúd` | 34 | accented spelling 2,825 vs 34 |
| `antiguedades` | `antigüedad` | 34 | accented spelling 3,749 vs 34 |
| `duracion` | `duración` | 34 | accented spelling 136,083 vs 34 |
| `laton` | `latón` | 34 | accented spelling 16,182 vs 34 |
| `salvacion` | `salvación` | 34 | accented spelling 39,434 vs 34 |
| `pivot` | `pívot` | 34 | accented spelling 595 vs 34 |
| `logico` | `lógico` | 34 | accented spelling 17,020 vs 34 |
| `patagonica` | `patagónico` | 33 | accented spelling 328 vs 33 |
| `sirvio` | `servir` | 33 | accented spelling 5,829 vs 33 |
| `cadi` | `cadí` | 33 | accented spelling 353 vs 33 |
| `piaui` | `piauí` | 33 | accented spelling 272 vs 33 |
| `estiercol` | `estiércol` | 33 | accented spelling 3,599 vs 33 |
| `estupido` | `estúpido` | 33 | accented spelling 5,014 vs 33 |
| `astronomia` | `astronomía` | 33 | accented spelling 6,083 vs 33 |
| `recobro` | `recobrar` | 33 | accented spelling 336 vs 33 |
| `querais` | `querer` | 33 | accented spelling 989 vs 33 |
| `usti` | `ústí` | 33 | accented spelling 198 vs 33 |
| `coreografia` | `coreografía` | 33 | accented spelling 2,458 vs 33 |
| `exposicion` | `exposición` | 33 | accented spelling 140,330 vs 33 |
| `didactico` | `didáctico` | 33 | accented spelling 8,328 vs 33 |
| `manometro` | `manómetro` | 33 | accented spelling 2,360 vs 33 |
| `cronografo` | `cronógrafo` | 33 | accented spelling 6,880 vs 33 |
| `ofreciendol` | `ofreciéndol` | 33 | accented spelling 1,045 vs 33 |
| `galpon` | `galpón` | 33 | accented spelling 490 vs 33 |
| `rococo` | `rococó` | 33 | accented spelling 644 vs 33 |
| `pedira` | `pedir` | 33 | accented spelling 5,654 vs 33 |
| `arguineguin` | `arguineguín` | 33 | accented spelling 182 vs 33 |
| `saron` | `sarón` | 33 | accented spelling 304 vs 33 |
| `jabon` | `jabón` | 33 | accented spelling 25,026 vs 33 |
| `caqueta` | `caquetá` | 33 | accented spelling 372 vs 33 |
| `combustion` | `combustión` | 33 | accented spelling 12,050 vs 33 |
| `ahi` | `ahí` | 33 | accented spelling 98,747 vs 33 |
| `idonea` | `idóneo` | 33 | accented spelling 2,710 vs 33 |
| `tucuman` | `tucumán` | 33 | accented spelling 2,785 vs 33 |
| `aromatico` | `aromático` | 33 | accented spelling 6,664 vs 33 |
| `marañon` | `marañón` | 32 | accented spelling 541 vs 32 |
| `tutankamon` | `tutankamón` | 32 | accented spelling 392 vs 32 |
| `titulos` | `título` | 32 | accented spelling 21,543 vs 32 |
| `presion` | `presión` | 32 | accented spelling 194,479 vs 32 |
| `almaden` | `almadén` | 32 | accented spelling 180 vs 32 |
| `mitzva` | `mitzvá` | 32 | accented spelling 517 vs 32 |
| `plasticos` | `plástico` | 32 | accented spelling 10,662 vs 32 |
| `cafeina` | `cafeína` | 32 | accented spelling 11,542 vs 32 |
| `peloton` | `pelotón` | 32 | accented spelling 2,273 vs 32 |
| `crie` | `criar` | 32 | accented spelling 229 vs 32 |
| `lactea` | `lácteo` | 32 | accented spelling 968 vs 32 |
| `ximenez` | `ximénez` | 32 | accented spelling 280 vs 32 |
| `sahagun` | `sahagún` | 32 | accented spelling 413 vs 32 |
| `esteis` | `estar` | 32 | accented spelling 1,426 vs 32 |
| `camion` | `camión` | 32 | accented spelling 51,998 vs 32 |
| `nutricion` | `nutrición` | 32 | accented spelling 40,058 vs 32 |
| `berlin-tegel` | `berlín-tegel` | 32 | accented spelling 866 vs 32 |
| `gamez` | `gámez` | 32 | accented spelling 206 vs 32 |
| `tomalo` | `tómalo` | 32 | accented spelling 850 vs 32 |
| `menus#drink` | `menú` | 32 | accented spelling 9,530 vs 32 |
| `cinturon` | `cinturón` | 32 | accented spelling 26,233 vs 32 |
| `diacono` | `diácono` | 32 | accented spelling 2,781 vs 32 |
| `observo` | `observar` | 32 | accented spelling 7,109 vs 32 |
| `acordeon` | `acordeón` | 32 | accented spelling 2,276 vs 32 |
| `organico` | `orgánico` | 32 | accented spelling 45,537 vs 32 |
| `mojon` | `mojón` | 32 | accented spelling 381 vs 32 |
| `valio` | `valer` | 31 | accented spelling 1,363 vs 31 |
| `rele` | `relé` | 31 | accented spelling 4,840 vs 31 |
| `bellisimo` | `bellísimo` | 31 | accented spelling 1,277 vs 31 |
| `hondon` | `hondón` | 31 | accented spelling 197 vs 31 |
| `toxica` | `tóxico` | 31 | accented spelling 1,637 vs 31 |
| `funcion` | `función` | 31 | accented spelling 417,473 vs 31 |
| `associacio` | `associació` | 31 | accented spelling 358 vs 31 |
| `respondio` | `responder` | 31 | accented spelling 26,972 vs 31 |
| `envios` | `envío` | 31 | accented spelling 20,542 vs 31 |
| `subscribase` | `subscríbase` | 31 | accented spelling 180 vs 31 |
| `exoticas` | `exótico` | 31 | accented spelling 2,766 vs 31 |
| `explicitamente` | `explícitamente` | 31 | accented spelling 8,254 vs 31 |
| `balin` | `balín` | 31 | accented spelling 156 vs 31 |
| `freir` | `freír` | 31 | accented spelling 6,610 vs 31 |
| `momentaneamente` | `momentáneamente` | 31 | accented spelling 1,735 vs 31 |
| `discografia` | `discografía` | 31 | accented spelling 2,572 vs 31 |
| `placet` | `plácet` | 31 | accented spelling 389 vs 31 |
| `agricolas` | `agrícola` | 31 | accented spelling 14,755 vs 31 |
| `tuberias` | `tubería` | 31 | accented spelling 11,634 vs 31 |
| `solucion` | `solución` | 31 | accented spelling 392,614 vs 31 |
| `olimpico` | `olímpico` | 31 | accented spelling 15,407 vs 31 |
| `mandibula` | `mandíbula` | 31 | accented spelling 7,709 vs 31 |
| `cigueña` | `cigüeña` | 31 | accented spelling 1,332 vs 31 |
| `rossello` | `rosselló` | 31 | accented spelling 848 vs 31 |
| `pedi` | `pedir` | 31 | accented spelling 2,784 vs 31 |
| `macula` | `mácula` | 31 | accented spelling 1,358 vs 31 |
| `personalizalo` | `personalízalo` | 31 | accented spelling 222 vs 31 |
| `acequion` | `acequión` | 31 | accented spelling 158 vs 31 |
| `servia` | `servir` | 31 | accented spelling 1,824 vs 31 |
| `traido` | `traer` | 31 | accented spelling 6,450 vs 31 |
| `aprendera` | `aprender` | 31 | accented spelling 4,582 vs 31 |
| `dinamicas` | `dinámico` | 31 | accented spelling 7,069 vs 31 |
| `exportacion` | `exportación` | 31 | accented spelling 62,034 vs 31 |
| `exitos` | `éxito` | 31 | accented spelling 7,364 vs 31 |
| `neumaticos` | `neumático` | 31 | accented spelling 22,760 vs 31 |
| `unicamente` | `únicamente` | 31 | accented spelling 87,887 vs 31 |
| `ebano` | `ébano` | 31 | accented spelling 1,925 vs 31 |
| `varices` | `várice` | 31 | accented spelling 332 vs 31 |
| `podran` | `poder` | 30 | accented spelling 66,190 vs 30 |
| `encendera` | `encender` | 30 | accented spelling 492 vs 30 |
| `bengali` | `bengalí` | 30 | accented spelling 793 vs 30 |
| `cesped` | `césped` | 30 | accented spelling 18,428 vs 30 |
| `salonica` | `salónica` | 30 | accented spelling 3,289 vs 30 |
| `petropolis` | `petrópolis` | 30 | accented spelling 302 vs 30 |
| `almodovar` | `almodóvar` | 30 | accented spelling 792 vs 30 |
| `concavo` | `cóncavo` | 30 | accented spelling 1,261 vs 30 |
| `bolivares` | `bolívar` | 30 | accented spelling 331 vs 30 |
| `matricula` | `matrícula` | 30 | accented spelling 13,059 vs 30 |
| `e-liquido` | `e-líquido` | 30 | accented spelling 631 vs 30 |
| `fosforo` | `fósforo` | 30 | accented spelling 7,001 vs 30 |
| `algun` | `alguno` | 30 | accented spelling 103,112 vs 30 |
| `taoista` | `taoísta` | 30 | accented spelling 450 vs 30 |
| `expres` | `exprés` | 30 | accented spelling 6,290 vs 30 |
| `olavarria` | `olavarría` | 30 | accented spelling 162 vs 30 |
| `semisotano` | `semisótano` | 30 | accented spelling 607 vs 30 |
| `metropoli` | `metrópoli` | 30 | accented spelling 1,988 vs 30 |
| `solidamente` | `sólidamente` | 30 | accented spelling 1,028 vs 30 |
| `dnieper` | `dniéper` | 30 | accented spelling 152 vs 30 |
| `poligrafo` | `polígrafo` | 30 | accented spelling 407 vs 30 |
| `souffle` | `soufflé` | 30 | accented spelling 158 vs 30 |
| `ambito` | `ámbito` | 30 | accented spelling 97,509 vs 30 |
| `romulo` | `rómulo` | 30 | accented spelling 546 vs 30 |
| `granulo` | `gránulo` | 30 | accented spelling 2,112 vs 30 |
| `prohiban` | `prohibir` | 30 | accented spelling 252 vs 30 |
| `muestrame` | `muéstrame` | 30 | accented spelling 1,360 vs 30 |
| `sesamo` | `sésamo` | 30 | accented spelling 2,999 vs 30 |
| `sesion` | `sesión` | 30 | accented spelling 219,688 vs 30 |
| `antartica` | `antártico` | 30 | accented spelling 738 vs 30 |
| `pasion` | `pasión` | 30 | accented spelling 57,000 vs 30 |
| `becquer` | `bécquer` | 30 | accented spelling 194 vs 30 |
| `eliseos` | `elíseo` | 30 | accented spelling 1,083 vs 30 |
| `podia` | `poder` | 30 | accented spelling 47,096 vs 30 |
| `actuan` | `actuar` | 30 | accented spelling 7,599 vs 30 |
| `selvatica` | `selvático` | 30 | accented spelling 175 vs 30 |
| `angulos` | `ángulo` | 30 | accented spelling 6,432 vs 30 |
| `armagedon` | `armagedón` | 29 | accented spelling 956 vs 29 |
| `actualizacion` | `actualización` | 29 | accented spelling 153,179 vs 29 |
| `ortopedico` | `ortopédico` | 29 | accented spelling 3,161 vs 29 |
| `lanjaron` | `lanjarón` | 29 | accented spelling 773 vs 29 |
| `obus` | `obús` | 29 | accented spelling 387 vs 29 |
| `alaves` | `alavés` | 29 | accented spelling 638 vs 29 |
| `tantrico` | `tántrico` | 29 | accented spelling 889 vs 29 |
| `interferon` | `interferón` | 29 | accented spelling 1,045 vs 29 |
| `americo` | `américo` | 29 | accented spelling 206 vs 29 |
| `reuni` | `reunir` | 29 | accented spelling 149 vs 29 |
| `narvaez` | `narváez` | 29 | accented spelling 354 vs 29 |
| `adios` | `adiós` | 29 | accented spelling 7,918 vs 29 |
| `seul` | `seúl` | 29 | accented spelling 14,539 vs 29 |
| `millon` | `millón` | 29 | accented spelling 243,696 vs 29 |
| `cardon` | `cardón` | 29 | accented spelling 256 vs 29 |
| `pavon` | `pavón` | 29 | accented spelling 518 vs 29 |
| `salio` | `salir` | 29 | accented spelling 19,800 vs 29 |
| `convencion` | `convención` | 29 | accented spelling 63,626 vs 29 |
| `lirico` | `lírico` | 29 | accented spelling 1,678 vs 29 |
| `cedia` | `ceder` | 29 | accented spelling 151 vs 29 |
| `unto` | `untar` | 29 | accented spelling 199 vs 29 |
| `computacion` | `computación` | 29 | accented spelling 15,120 vs 29 |
| `pelaez` | `peláez` | 29 | accented spelling 236 vs 29 |
| `wurth` | `würth` | 29 | accented spelling 148 vs 29 |
| `representacion` | `representación` | 29 | accented spelling 60,162 vs 29 |
| `martianez` | `martiánez` | 29 | accented spelling 150 vs 29 |
| `odontologia` | `odontología` | 29 | accented spelling 6,810 vs 29 |
| `neuquen` | `neuquén` | 29 | accented spelling 2,528 vs 29 |
| `calidamente` | `cálidamente` | 29 | accented spelling 491 vs 29 |
| `rapidamente` | `rápidamente` | 29 | accented spelling 166,696 vs 29 |
| `eliptica` | `elíptico` | 29 | accented spelling 1,027 vs 29 |
| `laud` | `laúd` | 29 | accented spelling 607 vs 29 |
| `quilpue` | `quilpué` | 29 | accented spelling 160 vs 29 |
| `germenes` | `germen` | 29 | accented spelling 2,525 vs 29 |
| `juderia` | `judería` | 29 | accented spelling 1,331 vs 29 |
| `glandula` | `glándula` | 29 | accented spelling 14,471 vs 29 |
| `esnorquel` | `esnórquel` | 29 | accented spelling 1,481 vs 29 |
| `arrayan` | `arrayán` | 29 | accented spelling 348 vs 29 |
| `parchis` | `parchís` | 29 | accented spelling 227 vs 29 |
| `dramatico` | `dramático` | 29 | accented spelling 10,108 vs 29 |
| `guilloche` | `guilloché` | 29 | accented spelling 178 vs 29 |
| `boson` | `bosón` | 29 | accented spelling 720 vs 29 |
| `corporacion` | `corporación` | 29 | accented spelling 20,325 vs 29 |
| `atrevia` | `atrever` | 29 | accented spelling 384 vs 29 |
| `alcoholico` | `alcohólico` | 29 | accented spelling 9,358 vs 29 |
| `caliz` | `cáliz` | 29 | accented spelling 3,732 vs 29 |
| `baul` | `baúl` | 29 | accented spelling 2,128 vs 29 |
| `haran` | `hacer` | 29 | accented spelling 17,255 vs 29 |
| `redaccion` | `redacción` | 28 | accented spelling 20,591 vs 28 |
| `gaitan` | `gaitán` | 28 | accented spelling 244 vs 28 |
| `campeon` | `campeón` | 28 | accented spelling 28,478 vs 28 |
| `proba` | `probá` | 28 | accented spelling 189 vs 28 |
| `unio` | `unir` | 28 | accented spelling 924 vs 28 |
| `aigues` | `aigües` | 28 | accented spelling 222 vs 28 |
| `istan` | `istán` | 28 | accented spelling 254 vs 28 |
| `albaicin` | `albaicín` | 28 | accented spelling 950 vs 28 |
| `buble` | `bublé` | 28 | accented spelling 196 vs 28 |
| `elias` | `elías` | 28 | accented spelling 12,656 vs 28 |
| `gramatica` | `gramática` | 28 | accented spelling 8,197 vs 28 |
| `contactandono` | `contactándono` | 28 | accented spelling 681 vs 28 |
| `recorto` | `recortar` | 28 | accented spelling 383 vs 28 |
| `diaz-balart` | `díaz-balart` | 28 | accented spelling 152 vs 28 |
| `cartama` | `cártama` | 28 | accented spelling 198 vs 28 |
| `regua` | `régua` | 28 | accented spelling 172 vs 28 |
| `federacion` | `federación` | 28 | accented spelling 29,532 vs 28 |
| `torax` | `tórax` | 28 | accented spelling 4,435 vs 28 |
| `sidon` | `sidón` | 28 | accented spelling 1,710 vs 28 |
| `practicamente` | `prácticamente` | 28 | accented spelling 50,817 vs 28 |
| `recepcion` | `recepción` | 28 | accented spelling 113,459 vs 28 |
| `restauracion` | `restauración` | 28 | accented spelling 36,048 vs 28 |
| `causo` | `causar` | 28 | accented spelling 5,425 vs 28 |
| `resolucion` | `resolución` | 28 | accented spelling 115,185 vs 28 |
| `cilindrico` | `cilíndrico` | 28 | accented spelling 4,314 vs 28 |
| `energetica` | `energético` | 28 | accented spelling 18,387 vs 28 |
| `riofrio` | `riofrío` | 28 | accented spelling 184 vs 28 |
| `echo` | `echar` | 28 | accented spelling 3,286 vs 28 |
| `jundiai` | `jundiaí` | 28 | accented spelling 226 vs 28 |
| `dietetico` | `dietético` | 28 | accented spelling 8,019 vs 28 |
| `fertil` | `fértil` | 28 | accented spelling 6,489 vs 28 |
| `carron` | `carrón` | 28 | accented spelling 172 vs 28 |
| `technologia` | `technología` | 28 | accented spelling 283 vs 28 |
| `tonala` | `tonalá` | 28 | accented spelling 200 vs 28 |
| `submenu` | `submenú` | 28 | accented spelling 1,232 vs 28 |
| `cromatico` | `cromático` | 28 | accented spelling 5,543 vs 28 |
| `petrohue` | `petrohué` | 28 | accented spelling 166 vs 28 |
| `antioco` | `antíoco` | 28 | accented spelling 596 vs 28 |
| `biologico` | `biológico` | 28 | accented spelling 26,691 vs 28 |
| `fisico` | `físico` | 28 | accented spelling 145,388 vs 28 |
| `evangelistico` | `evangelístico` | 28 | accented spelling 300 vs 28 |
| `tematico` | `temático` | 28 | accented spelling 16,549 vs 28 |
| `britanicas` | `británico` | 28 | accented spelling 3,388 vs 28 |
| `pluton` | `plutón` | 28 | accented spelling 2,333 vs 28 |
| `guixols` | `guíxols` | 28 | accented spelling 252 vs 28 |
| `traida` | `traer` | 28 | accented spelling 694 vs 28 |
| `latigo` | `látigo` | 28 | accented spelling 1,790 vs 28 |
| `protegera` | `proteger` | 27 | accented spelling 1,587 vs 27 |
| `relajese` | `relájese` | 27 | accented spelling 5,491 vs 27 |
| `devolucion` | `devolución` | 27 | accented spelling 46,270 vs 27 |
| `pulpi` | `pulpí` | 27 | accented spelling 136 vs 27 |
| `sidibe` | `sidibé` | 27 | accented spelling 854 vs 27 |
| `aspero` | `áspero` | 27 | accented spelling 3,844 vs 27 |
| `emulsion` | `emulsión` | 27 | accented spelling 2,395 vs 27 |
| `planto` | `plantar` | 27 | accented spelling 998 vs 27 |
| `deficit` | `déficit` | 27 | accented spelling 16,919 vs 27 |
| `arcalis` | `arcalís` | 27 | accented spelling 190 vs 27 |
| `ecologia` | `ecología` | 27 | accented spelling 8,793 vs 27 |
| `saude` | `saúde` | 27 | accented spelling 655 vs 27 |
| `ribamontan` | `ribamontán` | 27 | accented spelling 136 vs 27 |
| `median` | `medir` | 27 | accented spelling 162 vs 27 |
| `trifasica` | `trifásico` | 27 | accented spelling 401 vs 27 |
| `chinchon` | `chinchón` | 27 | accented spelling 372 vs 27 |
| `peñin` | `peñín` | 27 | accented spelling 262 vs 27 |
| `cedula` | `cédula` | 27 | accented spelling 1,257 vs 27 |
| `chavez` | `chávez` | 27 | accented spelling 10,053 vs 27 |
| `irazu` | `irazú` | 27 | accented spelling 166 vs 27 |
| `taull` | `taüll` | 27 | accented spelling 168 vs 27 |
| `echevarria` | `echevarría` | 27 | accented spelling 302 vs 27 |
| `cerciorese` | `cerciórese` | 27 | accented spelling 1,222 vs 27 |
| `electronicamente` | `electrónicamente` | 27 | accented spelling 6,469 vs 27 |
| `efren` | `efrén` | 27 | accented spelling 218 vs 27 |
| `pregunto` | `preguntar` | 27 | accented spelling 16,245 vs 27 |
| `chicharo` | `chícharo` | 27 | accented spelling 305 vs 27 |
| `ahorrese` | `ahórrese` | 27 | accented spelling 152 vs 27 |
| `mitica` | `mítico` | 27 | accented spelling 1,748 vs 27 |
| `bantu` | `bantú` | 27 | accented spelling 178 vs 27 |
| `geltru` | `geltrú` | 27 | accented spelling 528 vs 27 |
| `macoris` | `macorís` | 27 | accented spelling 288 vs 27 |
| `dolni` | `dolní` | 27 | accented spelling 176 vs 27 |
| `nuñez` | `núñez` | 27 | accented spelling 2,682 vs 27 |
| `alcaldia` | `alcaldía` | 27 | accented spelling 4,152 vs 27 |
| `aleman` | `alemán` | 27 | accented spelling 124,630 vs 27 |
| `tare` | `taré` | 27 | accented spelling 320 vs 27 |
| `climatico` | `climático` | 27 | accented spelling 33,221 vs 27 |
| `regadio` | `regadío` | 27 | accented spelling 1,204 vs 27 |
| `semaforo` | `semáforo` | 27 | accented spelling 4,927 vs 27 |
| `tornilleria` | `tornillería` | 27 | accented spelling 624 vs 27 |
| `torico` | `tórico` | 27 | accented spelling 712 vs 27 |
| `anabolico` | `anabólico` | 27 | accented spelling 15,450 vs 27 |
| `cortesia` | `cortesía` | 27 | accented spelling 19,223 vs 27 |
| `diocesis` | `diócesis` | 27 | accented spelling 12,954 vs 27 |
| `diabetico` | `diabético` | 27 | accented spelling 5,498 vs 27 |
| `betera` | `bétera` | 27 | accented spelling 194 vs 27 |
| `psicologa` | `psicólogo` | 27 | accented spelling 654 vs 27 |
| `librerias` | `librería` | 27 | accented spelling 3,546 vs 27 |
| `morazan` | `morazán` | 27 | accented spelling 420 vs 27 |
| `geografico` | `geográfico` | 26 | accented spelling 23,541 vs 26 |
| `oimos` | `oír` | 26 | accented spelling 1,424 vs 26 |
| `ultimos` | `último` | 26 | accented spelling 140,523 vs 26 |
| `opalo` | `ópalo` | 26 | accented spelling 1,206 vs 26 |
| `cortauñas` | `cortaúñas` | 26 | accented spelling 182 vs 26 |
| `menorquin` | `menorquín` | 26 | accented spelling 600 vs 26 |
| `faberge` | `fabergé` | 26 | accented spelling 166 vs 26 |
| `cancion` | `canción` | 26 | accented spelling 99,875 vs 26 |
| `revoco` | `revocar` | 26 | accented spelling 350 vs 26 |
| `geometrico` | `geométrico` | 26 | accented spelling 8,520 vs 26 |
| `radon` | `radón` | 26 | accented spelling 1,484 vs 26 |
| `pares` | `parés` | 26 | accented spelling 150 vs 26 |
| `documentacion` | `documentación` | 26 | accented spelling 58,172 vs 26 |
| `triceps` | `tríceps` | 26 | accented spelling 642 vs 26 |
| `antigeno` | `antígeno` | 26 | accented spelling 3,400 vs 26 |
| `renteria` | `rentería` | 26 | accented spelling 272 vs 26 |
| `balines` | `balinés` | 26 | accented spelling 446 vs 26 |
| `camaleon` | `camaleón` | 26 | accented spelling 1,107 vs 26 |
| `calcomania` | `calcomanía` | 26 | accented spelling 1,376 vs 26 |
| `tipologia` | `tipología` | 26 | accented spelling 6,146 vs 26 |
| `placido` | `plácido` | 26 | accented spelling 1,224 vs 26 |
| `rodano` | `ródano` | 26 | accented spelling 1,024 vs 26 |
| `autodromo` | `autódromo` | 26 | accented spelling 494 vs 26 |
| `artistica` | `artístico` | 26 | accented spelling 11,302 vs 26 |
| `zuñiga` | `zúñiga` | 26 | accented spelling 470 vs 26 |
| `lucida` | `lúcido` | 26 | accented spelling 246 vs 26 |
| `geograficas` | `geográfico` | 26 | accented spelling 5,672 vs 26 |
| `estariamos` | `estar` | 26 | accented spelling 1,458 vs 26 |
| `triptofano` | `triptófano` | 26 | accented spelling 927 vs 26 |
| `gaucin` | `gaucín` | 26 | accented spelling 254 vs 26 |
| `sacatepequez` | `sacatepéquez` | 26 | accented spelling 336 vs 26 |
| `dramaticamente` | `dramáticamente` | 26 | accented spelling 4,109 vs 26 |
| `aprendi` | `aprender` | 26 | accented spelling 4,346 vs 26 |
| `mbappe` | `mbappé` | 26 | accented spelling 230 vs 26 |
| `arevalo` | `arévalo` | 26 | accented spelling 561 vs 26 |
| `buleria` | `bulería` | 26 | accented spelling 328 vs 26 |
| `heladeria` | `heladería` | 26 | accented spelling 2,851 vs 26 |
| `vayais` | `ir` | 26 | accented spelling 580 vs 26 |
| `dembele` | `dembélé` | 26 | accented spelling 130 vs 26 |
| `creacion` | `creación` | 26 | accented spelling 189,627 vs 26 |
| `traore` | `traoré` | 26 | accented spelling 166 vs 26 |
| `compralo` | `cómpralo` | 26 | accented spelling 1,339 vs 26 |
| `cabarceno` | `cabárceno` | 26 | accented spelling 152 vs 26 |
| `fermin` | `fermín` | 26 | accented spelling 1,119 vs 26 |
| `metalicas` | `metálico` | 26 | accented spelling 4,753 vs 26 |
| `maravillo` | `maravillar` | 26 | accented spelling 299 vs 26 |
| `informatico` | `informático` | 26 | accented spelling 29,471 vs 26 |
| `optimos` | `bueno` | 26 | accented spelling 3,343 vs 26 |
| `santillan` | `santillán` | 26 | accented spelling 206 vs 26 |
| `estencil` | `esténcil` | 26 | accented spelling 146 vs 26 |
| `ultimatum` | `ultimátum` | 26 | accented spelling 847 vs 26 |
| `celulas` | `célula` | 26 | accented spelling 55,641 vs 26 |
| `compruebelo` | `compruébelo` | 26 | accented spelling 375 vs 26 |
| `olia` | `oler` | 25 | accented spelling 527 vs 25 |
| `seria` | `ser` | 25 | accented spelling 76,225 vs 25 |
| `trifasico` | `trifásico` | 25 | accented spelling 2,534 vs 25 |
| `tomare` | `tomar` | 25 | accented spelling 967 vs 25 |
| `gata-nijar` | `gata-níjar` | 25 | accented spelling 126 vs 25 |
| `arzu` | `arzú` | 25 | accented spelling 156 vs 25 |
| `crepusculo` | `crepúsculo` | 25 | accented spelling 5,460 vs 25 |
| `satan` | `satán` | 25 | accented spelling 2,085 vs 25 |
| `volvia` | `volver` | 25 | accented spelling 1,807 vs 25 |
| `comodisima` | `comodísima` | 25 | accented spelling 180 vs 25 |
| `estare` | `estar` | 25 | accented spelling 5,372 vs 25 |
| `estetico` | `estético` | 25 | accented spelling 23,096 vs 25 |
| `sepais` | `saber` | 25 | accented spelling 970 vs 25 |
| `ason` | `asón` | 25 | accented spelling 180 vs 25 |
| `compartire` | `compartir` | 25 | accented spelling 436 vs 25 |
| `musicos` | `músico` | 25 | accented spelling 9,113 vs 25 |
| `tecnologicas` | `tecnológico` | 25 | accented spelling 9,311 vs 25 |
| `logistico` | `logístico` | 25 | accented spelling 13,013 vs 25 |
| `petalo` | `pétalo` | 25 | accented spelling 3,160 vs 25 |
| `leopolis` | `leópolis` | 25 | accented spelling 292 vs 25 |
| `elaboracion` | `elaboración` | 25 | accented spelling 50,851 vs 25 |
| `perdera` | `perder` | 25 | accented spelling 2,745 vs 25 |
| `mames` | `mamés` | 25 | accented spelling 331 vs 25 |
| `nordicas` | `nórdico` | 25 | accented spelling 296 vs 25 |
| `jardi` | `jardí` | 25 | accented spelling 278 vs 25 |
| `saten` | `satén` | 25 | accented spelling 4,647 vs 25 |
| `inalambrico` | `inalámbrico` | 25 | accented spelling 61,197 vs 25 |
| `busqueda` | `búsqueda` | 25 | accented spelling 588,859 vs 25 |
| `conservacion` | `conservación` | 25 | accented spelling 57,478 vs 25 |
| `masias` | `masía` | 25 | accented spelling 229 vs 25 |
| `traidos` | `traer` | 25 | accented spelling 1,127 vs 25 |
| `asolo` | `asolar` | 25 | accented spelling 262 vs 25 |
| `mashiaj` | `mashíaj` | 25 | accented spelling 242 vs 25 |
| `nepali` | `nepalí` | 25 | accented spelling 804 vs 25 |
| `mias` | `mío` | 25 | accented spelling 1,309 vs 25 |
| `simil` | `símil` | 25 | accented spelling 566 vs 25 |
| `referendum` | `referéndum` | 25 | accented spelling 7,268 vs 25 |
| `zipaquira` | `zipaquirá` | 25 | accented spelling 232 vs 25 |
| `programacion` | `programación` | 25 | accented spelling 60,359 vs 25 |
| `tentaculo` | `tentáculo` | 25 | accented spelling 889 vs 25 |
| `garces` | `garcés` | 25 | accented spelling 328 vs 25 |
| `resalto` | `resaltar` | 25 | accented spelling 1,473 vs 25 |
| `iberoamerica` | `iberoamérica` | 25 | accented spelling 1,332 vs 25 |
| `antrax` | `ántrax` | 25 | accented spelling 786 vs 25 |
| `rosello` | `roselló` | 25 | accented spelling 162 vs 25 |
| `iglu` | `iglú` | 25 | accented spelling 546 vs 25 |
| `creanme` | `créanme` | 25 | accented spelling 814 vs 25 |
| `conclave` | `cónclave` | 25 | accented spelling 1,273 vs 25 |
| `discusion` | `discusión` | 25 | accented spelling 54,300 vs 25 |
| `galan` | `galán` | 25 | accented spelling 1,235 vs 25 |
| `amplie` | `ampliar` | 25 | accented spelling 1,351 vs 25 |
| `debera` | `deber` | 25 | accented spelling 60,914 vs 25 |
| `pompon` | `pompón` | 25 | accented spelling 925 vs 25 |
| `teraj` | `téraj` | 25 | accented spelling 162 vs 25 |
| `asiaticos` | `asiático` | 25 | accented spelling 5,760 vs 25 |
| `construcion` | `construción` | 25 | accented spelling 294 vs 25 |
| `sabreis` | `saber` | 24 | accented spelling 1,203 vs 24 |
| `salon-cocina` | `salón-cocina` | 24 | accented spelling 678 vs 24 |
| `averias` | `avería` | 24 | accented spelling 1,834 vs 24 |
| `impresion` | `impresión` | 24 | accented spelling 142,245 vs 24 |
| `bufalo` | `búfalo` | 24 | accented spelling 4,378 vs 24 |
| `gascon` | `gascón` | 24 | accented spelling 306 vs 24 |
| `multimetro` | `multímetro` | 24 | accented spelling 1,630 vs 24 |
| `siguenos` | `seguir` | 24 | accented spelling 1,902 vs 24 |
| `inmovil` | `inmóvil` | 24 | accented spelling 3,490 vs 24 |
| `potenciometro` | `potenciómetro` | 24 | accented spelling 1,215 vs 24 |
| `mendez` | `méndez` | 24 | accented spelling 2,545 vs 24 |
| `rabdomiolisis` | `rabdomiólisis` | 24 | accented spelling 134 vs 24 |
| `converti` | `convertir` | 24 | accented spelling 470 vs 24 |
| `diverti` | `divertir` | 24 | accented spelling 163 vs 24 |
| `trevelez` | `trevélez` | 24 | accented spelling 120 vs 24 |
| `vistula` | `vístula` | 24 | accented spelling 294 vs 24 |
| `arcon` | `arcón` | 24 | accented spelling 405 vs 24 |
| `viscera` | `víscera` | 24 | accented spelling 413 vs 24 |
| `benefico` | `benéfico` | 24 | accented spelling 6,352 vs 24 |
| `lesion` | `lesión` | 24 | accented spelling 72,483 vs 24 |
| `suramerica` | `suramérica` | 24 | accented spelling 2,524 vs 24 |
| `juarez` | `juárez` | 24 | accented spelling 5,939 vs 24 |
| `mayoria` | `mayoría` | 24 | accented spelling 381,679 vs 24 |
| `quimicos` | `químico` | 24 | accented spelling 25,687 vs 24 |
| `ajimelec` | `ajimélec` | 24 | accented spelling 184 vs 24 |
| `castejon` | `castejón` | 24 | accented spelling 394 vs 24 |
| `sabados` | `sábado` | 24 | accented spelling 6,692 vs 24 |
| `marcho` | `marchar` | 24 | accented spelling 549 vs 24 |
| `dinastia` | `dinastía` | 24 | accented spelling 7,132 vs 24 |
| `minima` | `mínimo` | 24 | accented spelling 28,617 vs 24 |
| `comparacion` | `comparación` | 24 | accented spelling 130,902 vs 24 |

### Dropped by 2+ flags: random sample of 0 of 0 in the window

| rank | lemma | flags |
|---:|---|---|

### Single flag, not yet reviewed: 3 (kept until reviewed)

| rank | lemma | flag |
|---:|---|---|
| 76647 | `sofá-cama` | shape: hyphenated |
| 78942 | `oídme` | propn_band: capitalised in 74% of running text |
| 97687 | `en-línea` | shape: hyphenated |

Reviewed decisions applied in the window: 37,547 (keep 11,572, drop 25,975); review merges: 7,243.
