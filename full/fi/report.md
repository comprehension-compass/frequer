# Review report: fi (full)

- Ranking score: `frequency`; 138,066 candidate lemmas ranked.
- Tokens counted: 241,629,746 in 702,126 documents, 227 shards, 100 dispersion parts.
- Lemma release: `honeyeater_lemma_fi` 1.26.0 (sha256 `bd37c07b0f02898f`); fallback `backend`, units on; honeyeater `affa798a1a0d`.

## Corpus and hygiene

| source | shards | documents | lines kept | tokens | dropped by hygiene |
|---|---|---|---|---|---|
| hplt-v2-fi-1 | 125 | 328,483 | 6,670,310 | 119,203,725 | alpha 187,558, exact_dup 2,217,856, gap 279,641, langid 161,465, length 1,398,072, near_dup 143,487, spam_doc 89,267 |
| hplt-v2-fi-2 | 80 | 327,016 | 5,097,291 | 101,824,097 | alpha 94,969, exact_dup 344,666, gap 178,065, langid 88,092, length 849,184, near_dup 86,728, spam_doc 134,862 |
| paracrawl-en-fi | 20 | 43,526 | 1,740,449 | 19,798,360 | alpha 10,869, exact_dup 17,203, gap 7,497, langid 151,466, length 242,201, near_dup 6,615 |
| tatoeba-fin | 2 | 3,101 | 153,783 | 803,564 | alpha 28, gap 8, length 98, near_dup 1,119 |

Japanese-style host tokens (an ending that took its host's lemma): 0. Occurrences not counted (punctuation, a lemma failing the language pattern): 5,150,255. Sentences: 24,353,913.

## Units

Counted occurrences by kind: compound 361,893 (0.15%), compound1 25,814,806 (10.68%), construction 5,422,728 (2.24%), phrase 2,260,373 (0.94%), word 207,769,946 (85.99%). A compound replaces its member words (a compound is a word); a phrase or construction counts next to its member words.

| unit type | distinct headwords found | occurrences found |
|---|---|---|
| compound | 624,096 | 29,007,138 |
| construction | 21 | 5,432,268 |
| phrase | 1,007 | 2,265,510 |

### Top compound units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `ollako` | 206,942 | 109,562 | - |
| `lisätieto` | 172,370 | 50,023 | 119 |
| `suomalainen` | 170,269 | 80,028 | 137 |
| `tutkimus` | 120,611 | 49,169 | 211 |
| `hallitus` | 119,672 | 40,880 | 215 |
| `mahdollisuus` | 119,113 | 77,052 | 212 |
| `kysymys` | 104,661 | 62,362 | 254 |
| `koulutus` | 102,483 | 37,100 | 260 |
| `itsensä` | 100,613 | 65,463 | - |
| `tarkoitus` | 96,597 | 61,069 | 281 |
| `kokemus` | 90,916 | 59,512 | 307 |
| `käyttäjä` | 88,822 | 44,176 | 323 |
| `vaikutus` | 85,171 | 44,423 | 342 |
| `yhteistyö` | 84,189 | 47,352 | 345 |
| `ollakin` | 81,107 | 58,794 | - |
| `helposti` | 79,048 | 58,297 | 374 |
| `nopeasti` | 78,666 | 57,868 | 377 |
| `tulevaisuus` | 75,990 | 42,086 | 389 |
| `sopimus` | 74,723 | 31,067 | 408 |
| `erityisesti` | 71,296 | 53,369 | 422 |
| `yhdistys` | 70,761 | 15,951 | 425 |
| `opiskelija` | 66,674 | 26,250 | 449 |
| `työntekijä` | 64,496 | 30,442 | 446 |
| `kehitys` | 64,068 | 35,187 | 471 |
| `sivusto` | 62,850 | 33,978 | 475 |

### Top construction units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `olla + -nut` | 2,669,199 | 515,030 | 5 |
| `voida + infinitiivi` | 1,338,044 | 381,833 | 10 |
| `pitää + infinitiivi` | 249,733 | 130,938 | 87 |
| `ei … mikään` | 216,176 | 108,693 | 103 |
| `komparatiivi + kuin` | 159,423 | 100,795 | 152 |
| `saada + infinitiivi` | 146,151 | 91,809 | 168 |
| `tulla + infinitiivi` | 124,642 | 73,850 | 206 |
| `alkaa + infinitiivi` | 123,234 | 79,287 | 209 |
| `ei … enää` | 89,347 | 61,493 | 321 |
| `täytyä + infinitiivi` | 56,295 | 40,899 | 560 |
| `ei … kukaan` | 53,476 | 35,962 | 590 |
| `ei … koskaan` | 51,574 | 37,640 | 616 |
| `olla + -tu` | 38,630 | 30,855 | 810 |
| `olla + -massa` | 37,744 | 31,508 | 850 |
| `tulla + -maan` | 27,964 | 23,388 | 1162 |
| `niin … kuin` | 27,343 | 23,722 | 1180 |
| `yhtä … kuin` | 18,203 | 15,891 | 1630 |
| `jollakulla on jotakin` | 4,219 | 3,979 | 4813 |
| `olla + -ttava` | 766 | 729 | 15147 |
| `saattaa + infinitiivi` | 63 | 63 | 90884 |
| `niin … että` | 42 | 42 | 127846 |

### Top phrase units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `liittyä johonkin` | 112,858 | 74,763 | 237 |
| `sekä … että` | 77,688 | 61,452 | 384 |
| `muun muassa` | 71,096 | 53,834 | 267 |
| `kuulua johonkin` | 51,847 | 40,037 | 613 |
| `ennen kuin` | 48,473 | 36,377 | 653 |
| `tällä hetkellä` | 46,442 | 37,868 | 685 |
| `näyttää joltakin` | 44,974 | 34,781 | 709 |
| `joko … tai` | 41,590 | 35,125 | 760 |
| `ottaa yhteyttä` | 39,137 | 30,745 | 797 |
| `osallistua johonkin` | 38,172 | 28,825 | 827 |
| `niin kuin` | 36,253 | 25,615 | 868 |
| `pitää jonakin` | 36,073 | 29,880 | 976 |
| `olla olemassa` | 35,685 | 26,805 | 897 |
| `vaikuttaa johonkin` | 35,632 | 27,962 | 899 |
| `ottaa huomioon` | 35,450 | 23,949 | 903 |
| `perustua johonkin` | 32,260 | 25,107 | 986 |
| `suurin osa` | 30,471 | 25,428 | 1050 |
| `tutustua johonkin` | 30,441 | 25,349 | 1052 |
| `tuntua joltakin` | 30,012 | 23,273 | 1067 |
| `olla mieltä` | 28,197 | 21,280 | 1147 |
| `sen sijaan` | 28,140 | 23,249 | 1151 |
| `pitää jostakin` | 28,090 | 23,284 | 1208 |
| `mikä tahansa` | 26,999 | 21,985 | 1193 |
| `riippua jostakin` | 23,794 | 19,617 | 1314 |
| `olla voimassa` | 23,750 | 15,091 | 1317 |

## Co-occurrence (association) table

50,662,562 tokens, 5,300,651 sentences. After merging and dropping items seen fewer than 5 times: 2,478,977 items (unigrams, UPOS votes, n-grams, pairs); 1,876,071 n-grams and pairs scored (n2 998,657, n3 603,878, n4 273,536). Shipped: 400,000 rows, 8.7 MB gzipped (`fi.cooc.tsv.gz`). Measures and the selection are in README §Co-occurrence.

### Labelling queue: top associated combinations not on the unit list

`fi.cooc-queue.tsv` holds 2,000; the first 50 here.

| # | kind | keys | head | f | docs | PMI min | NPMI min | G2 min | extends listed |
|---|---|---|---|---|---|---|---|---|---|
| 1 | n | `lukea lisää` |  | 9,873 | 4,952 | 7.92 | 0.64 | 93,340 |  |
| 2 | n | `miljoona euro` |  | 7,888 | 3,596 | 9.06 | 0.72 | 88,524 |  |
| 3 | n | `kotimaa uutinen` |  | 6,265 | 216 | 10.66 | 0.82 | 87,609 |  |
| 4 | n | `viime vuosi` |  | 8,908 | 6,728 | 6.49 | 0.52 | 66,611 |  |
| 5 | n | `ei kuitenkaan` |  | 8,732 | 7,134 | 5.94 | 0.48 | 63,192 |  |
| 6 | n | `ulkomaa uutinen` |  | 4,059 | 222 | 9.94 | 0.73 | 50,551 |  |
| 7 | n | `ei tarvita` |  | 11,788 | 9,211 | 4.12 | 0.34 | 47,519 |  |
| 8 | n | `ensimmäinen kerta` |  | 5,752 | 4,881 | 7.05 | 0.54 | 46,302 |  |
| 9 | n | `vuosi sitten` |  | 8,755 | 6,644 | 4.92 | 0.39 | 44,185 |  |
| 10 | n | `lapsi ja nuori` |  | 3,647 | 1,593 | 9.10 | 0.66 | 42,989 |  |
| 11 | n | `enemmän kuin` |  | 6,205 | 5,020 | 6.15 | 0.47 | 42,166 |  |
| 12 | n | `halpa lento` |  | 3,311 | 2,671 | 10.10 | 0.73 | 41,688 |  |
| 13 | n | `asemakaava muutos` |  | 2,925 | 181 | 9.80 | 0.70 | 36,162 |  |
| 14 | n | `yhdistys nimi` |  | 3,769 | 269 | 7.86 | 0.57 | 34,728 |  |
| 15 | n | `voida käyttää` |  | 9,509 | 7,015 | 3.87 | 0.31 | 34,248 |  |
| 16 | n | `jos haluta` |  | 6,708 | 5,393 | 4.93 | 0.38 | 33,774 |  |
| 17 | n | `sosiaali ja terveydenhuolto` |  | 2,354 | 603 | 10.64 | 0.74 | 31,451 |  |
| 18 | n | `ei tietää` |  | 8,166 | 6,110 | 3.97 | 0.31 | 31,089 |  |
| 19 | n | `kävelymatka pää` |  | 2,156 | 1,666 | 10.79 | 0.74 | 30,613 |  |
| 20 | n | `olla helppo` |  | 9,842 | 7,859 | 3.21 | 0.26 | 30,268 |  |
| 21 | n | `kestävä kehitys` |  | 2,478 | 1,153 | 9.70 | 0.68 | 29,453 |  |
| 22 | n | `miljardi euro` |  | 2,463 | 1,392 | 9.18 | 0.64 | 27,734 |  |
| 23 | n | `sosiaali ja terveysala` |  | 1,638 | 636 | 12.06 | 0.81 | 26,620 |  |
| 24 | n | `kolmas osapuoli` |  | 2,135 | 1,513 | 9.99 | 0.69 | 26,342 |  |
| 25 | n | `ammatillinen koulutus` |  | 2,316 | 756 | 9.32 | 0.65 | 26,290 |  |
| 26 | n | `vuosi kaksituhattaneljätoista` |  | 4,449 | 2,689 | 5.42 | 0.40 | 25,630 |  |
| 27 | n | `sisällysluettelo yksi` |  | 3,362 | 1,340 | 6.49 | 0.47 | 25,223 |  |
| 28 | n | `kirjautua sisään` |  | 1,837 | 1,350 | 10.91 | 0.74 | 25,189 |  |
| 29 | n | `vuosi kaksituhattakolmetoista` |  | 4,221 | 2,657 | 5.53 | 0.41 | 25,023 |  |
| 30 | n | `edellä mainita` |  | 1,982 | 1,593 | 10.17 | 0.69 | 24,991 |  |
| 31 | n | `kello kahdeksantoista` |  | 2,565 | 1,013 | 8.23 | 0.58 | 24,944 |  |
| 32 | n | `wikimedia commons` |  | 1,146 | 1,130 | 15.05 | 0.98 | 24,909 |  |
| 33 | n | `kokous laillisuus` |  | 1,676 | 322 | 11.09 | 0.75 | 24,400 |  |
| 34 | n | `niin paljon` |  | 4,783 | 4,059 | 4.97 | 0.37 | 24,284 |  |
| 35 | n | `vuosi kaksituhattakaksitoista` |  | 3,935 | 2,499 | 5.67 | 0.42 | 24,130 |  |
| 36 | n | `laaja valikoima` |  | 1,948 | 1,660 | 9.96 | 0.68 | 23,841 |  |
| 37 | n | `osallistumis ja arviointisuunnitelma` |  | 1,255 | 100 | 13.74 | 0.90 | 23,801 |  |
| 38 | n | `sata prosentti` |  | 3,006 | 2,371 | 6.99 | 0.50 | 23,779 |  |
| 39 | n | `kylpyamme tai suihku` |  | 1,288 | 1,176 | 12.97 | 0.85 | 23,392 |  |
| 40 | n | `kilometri päässä` |  | 1,784 | 1,586 | 10.32 | 0.70 | 23,128 |  |
| 41 | n | `helsinki kaupunki` |  | 3,678 | 1,449 | 5.80 | 0.42 | 22,815 |  |
| 42 | n | `vuosi kaksituhattakymmenen` |  | 3,481 | 2,498 | 5.89 | 0.43 | 22,501 |  |
| 43 | n | `vuosi aikana` |  | 4,392 | 3,711 | 4.88 | 0.36 | 21,807 |  |
| 44 | n | `varsinainen yhtiökokous` |  | 1,490 | 352 | 11.46 | 0.76 | 21,763 |  |
| 45 | n | `ympäri maailma` |  | 2,129 | 1,938 | 8.49 | 0.58 | 21,545 |  |
| 46 | n | `ei välttämättä` |  | 3,137 | 2,819 | 5.70 | 0.41 | 20,989 |  |
| 47 | n | `vuosi kaksituhattayksitoista` |  | 3,358 | 2,321 | 5.71 | 0.41 | 20,798 |  |
| 48 | n | `pyhä henki` |  | 1,687 | 559 | 9.92 | 0.67 | 20,564 |  |
| 49 | n | `a b` |  | 1,929 | 1,161 | 8.88 | 0.60 | 20,487 |  |
| 50 | n | `eri puoli` |  | 2,688 | 2,266 | 6.81 | 0.48 | 20,486 |  |

### Verb pairs in the queue

_none_

## Rank shifts against the live snapshot (`reference/lemmas/fi.json`)

_No live snapshot to compare with._

## Ported frequer checks

### Form-ratio outliers (1,830)

A surface form far more frequent than the lemma's median form.

| rank | lemma | freq | detail |
|---|---|---|---|
| 1 | `olla` | 10,824,137 | median form 54; `on` 5,662,444 (104860x), `oli` 876,874 (16238x), `ovat` 854,686 (15828x), `ole` 714,235 (13227x) |
| 2 | `ja` | 8,837,113 | median form 6; `ja` 8,826,826 (1471138x) |
| 3 | `se` | 3,534,646 | median form 10; `se` 1,027,026 (102703x), `sen` 634,622 (63462x), `sitä` 360,216 (36022x), `ne` 300,823 (30082x) |
| 4 | `ei` | 2,715,377 | median form 15; `ei` 1,919,261 (127951x), `en` 304,412 (20294x), `eivät` 222,344 (14823x), `et` 97,612 (6507x) |
| 6 | `joka` | 2,100,269 | median form 7; `joka` 660,522 (94360x), `jotka` 337,153 (48165x), `jossa` 228,246 (32607x), `jonka` 211,792 (30256x) |
| 7 | `tämä` | 1,730,490 | median form 42.5; `tämä` 387,061 (9107x), `tämän` 237,266 (5583x), `tässä` 208,111 (4897x), `tällä` 123,622 (2909x) |
| 8 | `että` | 1,624,849 | median form 3; `että` 1,470,648 (490216x), `ett` 138,401 (46134x), `et` 11,221 (3740x) |
| 9 | `voida` | 1,432,621 | median form 23; `voi` 619,933 (26954x), `voit` 235,285 (10230x), `voidaan` 171,855 (7472x), `voivat` 111,257 (4837x) |
| 11 | `tai` | 1,175,587 | median form 3; `tai` 1,171,555 (390518x) |
| 12 | `yksi` | 991,473 | median form 3; `1` 633,854 (211285x), `yksi` 180,207 (60069x), `yhden` 70,800 (23600x), `i` 22,967 (7656x) |
| 13 | `saada` | 975,905 | median form 45; `saa` 245,841 (5463x), `saada` 102,891 (2286x), `sai` 88,163 (1959x), `saat` 77,966 (1733x) |
| 14 | `vuosi` | 974,835 | median form 5.5; `vuonna` 277,526 (50459x), `vuoden` 243,237 (44225x), `vuotta` 133,320 (24240x), `vuosi` 46,632 (8479x) |
| 15 | `myös` | 935,327 | median form 2; `myös` 933,216 (466608x) |
| 16 | `mutta` | 877,366 | median form 3; `mutta` 843,709 (281236x), `mut` 21,408 (7136x), `mutt` 11,167 (3722x) |
| 17 | `kun` | 858,272 | median form 5; `kun` 826,674 (165335x), `ku` 18,588 (3718x) |
| 18 | `tehdä` | 852,529 | median form 55; `tehdä` 159,003 (2891x), `tekee` 75,815 (1378x), `tehty` 55,796 (1014x) |
| 19 | `hän` | 820,654 | median form 7; `hän` 437,402 (62486x), `hänen` 201,276 (28754x), `häntä` 44,123 (6303x), `hänet` 41,306 (5901x) |
| 20 | `tulla` | 787,913 | median form 42; `tulee` 272,504 (6488x), `tuli` 117,462 (2797x), `tullut` 66,139 (1575x), `tulisi` 52,858 (1259x) |
| 21 | `kaikki` | 780,556 | median form 6.5; `kaikki` 354,516 (54541x), `kaikille` 66,338 (10206x), `kaiken` 59,610 (9171x), `kaikkien` 55,800 (8585x) |
| 22 | `mikä` | 759,981 | median form 6.5; `mitä` 379,915 (58448x), `mikä` 199,949 (30761x), `minkä` 43,997 (6769x), `mistä` 38,691 (5952x) |
| 23 | `jos` | 705,142 | median form 2; `jos` 703,377 (351688x) |
| 24 | `kaksi` | 698,624 | median form 2; `2` 420,570 (210285x), `kaksi` 142,729 (71364x), `kahden` 59,304 (29652x), `kahteen` 11,639 (5820x) |
| 26 | `niin` | 682,202 | median form 8; `niin` 643,769 (80471x), `niinkuin` 16,074 (2009x) |
| 27 | `kuin` | 615,561 | median form 3; `kuin` 612,755 (204252x) |
| 28 | `sekä` | 568,535 | median form 3; `sekä` 567,535 (189178x) |

_1,805 more not shown._

### Singular/plural mismatch (27)

Lemma looks like a plural whose stripped form maps to another listed lemma.

| rank | lemma | freq | detail |
|---|---|---|---|
| 670 | `tuhat` | 47,362 | `tuha` lemmatises to `tuhma` (rank 14,149) |
| 680 | `markkinat` | 46,738 | `markkina` lemmatises to `markkina` (rank 5,938) |
| 1218 | `kiinnostunut` | 26,326 | `kiinnostunu` lemmatises to `kiinnostua` (rank 3,408) |
| 1293 | `kasvot` | 24,321 | `kasvo` lemmatises to `kasvaa` (rank 252) |
| 1556 | `vaalit` | 19,271 | `vaali` lemmatises to `vaalia` (rank 4,458) |
| 1828 | `ohut` | 15,697 | `ohu` lemmatises to `oh` (rank 8,658) |
| 1877 | `näet` | 15,222 | `näe` lemmatises to `nähdä` (rank 110) |
| 1911 | `varat` | 14,994 | `vara` lemmatises to `vara` (rank 1,277) |
| 2416 | `Pohjoismaat` | 11,035 | `Pohjoismaa` lemmatises to `pohjoismaa` (rank 8,752) |
| 2606 | `juhlat` | 9,872 | `juhla` lemmatises to `juhla` (rank 2,047) |
| 3115 | `häät` | 7,718 | `hää` lemmatises to `hätä` (rank 2,967) |
| 3260 | `Vihreät` | 7,276 | `Vihreä` lemmatises to `vihreä` (rank 910) |
| 3313 | `messut` | 7,094 | `messu` lemmatises to `messu` (rank 4,327) |
| 3949 | `väsynyt` | 5,554 | `väsyny` lemmatises to `väsyä` (rank 5,785) |
| 4244 | `onnistunut` | 5,045 | `onnistunu` lemmatises to `onnistua` (rank 361) |
| 5283 | `innostunut` | 3,619 | `innostunu` lemmatises to `innostua` (rank 2,533) |
| 5704 | `kokenut` | 3,233 | `kokenu` lemmatises to `kokea` (rank 464) |
| 5875 | `MM-kisat` | 3,122 | `MM-kisa` lemmatises to `MM-kisa` (rank 5,233) |
| 6242 | `potkut` | 2,866 | `potku` lemmatises to `potku` (rank 6,103) |
| 6634 | `välit` | 2,630 | `väli` lemmatises to `väli` (rank 1,473) |
| 7305 | `pettynyt` | 2,293 | `pettyny` lemmatises to `pettyä` (rank 5,895) |
| 7518 | `lasit` | 2,207 | `lasi` lemmatises to `lasi` (rank 1,857) |
| 7605 | `ihastunut` | 2,163 | `ihastunu` lemmatises to `ihastua` (rank 4,076) |
| 7850 | `mennyt` | 2,065 | `menny` lemmatises to `mennä` (rank 78) |
| 7907 | `yllättynyt` | 2,043 | `yllättyny` lemmatises to `yllättyä` (rank 6,099) |

_2 more not shown._

### Lemma consistency (217)

Lemma that, met alone, lemmatises to another listed lemma (single words, so a hint, not a verdict).

| rank | lemma | freq | detail |
|---|---|---|---|
| 63 | `tuo` | 297,541 | alone, `tuo` lemmatises to `tuoda` (rank 233) |
| 74 | `toimia` | 264,417 | alone, `toimia` lemmatises to `toimi` (rank 629) |
| 131 | `tapa` | 184,163 | alone, `tapa` lemmatises to `tappaa` (rank 1,349) |
| 156 | `vaan` | 153,501 | alone, `vaan` lemmatises to `vain` (rank 35) |
| 161 | `näin` | 151,760 | alone, `näin` lemmatises to `nähdä` (rank 110) |
| 170 | `sillä` | 142,428 | alone, `sillä` lemmatises to `se` (rank 3) |
| 171 | `koskea` | 142,339 | alone, `koskea` lemmatises to `koski` (rank 3,729) |
| 229 | `tehtävä` | 114,808 | alone, `tehtävä` lemmatises to `tehdä` (rank 18) |
| 251 | `tuki` | 107,817 | alone, `tuki` lemmatises to `tukea` (rank 316) |
| 302 | `uskoa` | 93,434 | alone, `uskoa` lemmatises to `usko` (rank 1,271) |
| 316 | `tukea` | 90,557 | alone, `tukea` lemmatises to `tuki` (rank 251) |
| 343 | `ala` | 84,999 | alone, `ala` lemmatises to `alkaa` (rank 90) |
| 383 | `näkyä` | 77,743 | alone, `näkyä` lemmatises to `näky` (rank 3,847) |
| 391 | `perustaa` | 76,749 | alone, `perustaa` lemmatises to `perusta` (rank 1,805) |
| 506 | `keskusta` | 61,227 | alone, `keskusta` lemmatises to `keskus` (rank 1,464) |
| 565 | `ajan` | 55,936 | alone, `ajan` lemmatises to `aika` (rank 34) |
| 592 | `vastaava` | 53,168 | alone, `vastaava` lemmatises to `vastata` (rank 178) |
| 622 | `vanhempi` | 51,090 | alone, `vanhempi` lemmatises to `vanha` (rank 144) |
| 623 | `toivoa` | 51,062 | alone, `toivoa` lemmatises to `toivo` (rank 1,777) |
| 629 | `toimi` | 50,346 | alone, `toimi` lemmatises to `toimia` (rank 74) |
| 645 | `yhteydessä` | 49,108 | alone, `yhteydessä` lemmatises to `yhteys` (rank 253) |
| 710 | `tuleva` | 44,930 | alone, `tuleva` lemmatises to `tulla` (rank 20) |
| 732 | `kerran` | 43,363 | alone, `kerran` lemmatises to `kerta` (rank 128) |
| 740 | `tunne` | 42,896 | alone, `tunne` lemmatises to `tuntea` (rank 287) |
| 834 | `sisällä` | 38,104 | alone, `sisällä` lemmatises to `sisältää` (rank 201) |

_192 more not shown._

### Short lemmas (38)

Check these are real words.

| rank | lemma | freq | detail |
|---|---|---|---|
| 2 | `ja` | 8,837,113 | `ja` -> `ja`, `jas` -> `ja`, `j` -> `ja`, `jen` -> `ja`, `jille` -> `ja` |
| 3 | `se` | 3,534,646 | `sen` -> `se`, `niiden` -> `se`, `se` -> `se`, `niitä` -> `se`, `siitä` -> `se` |
| 4 | `ei` | 2,715,377 | `ei` -> `ei`, `et` -> `ei`, `en` -> `ei`, `eihän` -> `ei`, `enpä` -> `ei` |
| 45 | `jo` | 388,474 | `jo` -> `jo`, `johan` -> `jo`, `jou` -> `jo`, `jon` -> `jo`, `joitten` -> `jo` |
| 47 | `me` | 378,407 | `meidän` -> `me`, `me` -> `me`, `meillä` -> `me`, `meihin` -> `me`, `meille` -> `me` |
| 53 | `he` | 348,373 | `heitä` -> `he`, `heistä` -> `he`, `heidän` -> `he`, `heille` -> `he`, `he` -> `he` |
| 220 | `ry` | 117,605 | `ry` -> `ry`, `ry:n` -> `ry`, `ry:tä` -> `ry`, `ry:ssä` -> `ry`, `rys` -> `ry` |
| 246 | `te` | 109,694 | `te` -> `te`, `teistä` -> `te`, `teidän` -> `te`, `teiltä` -> `te`, `teille` -> `te` |
| 386 | `no` | 77,484 | `no` -> `no`, `noh` -> `no`, `noo` -> `no`, `nosta` -> `no`, `noilta` -> `no` |
| 453 | `EU` | 66,350 | `eu` -> `eu`, `eu:n` -> `eu`, `eu:hun` -> `eu`, `eu:ssa` -> `eu`, `eulle` -> `etu` |
| 545 | `yö` | 58,044 | `yöhön` -> `yö`, `yötä` -> `yö`, `yöksi` -> `yö`, `yöllä` -> `yö`, `yöltä` -> `yö` |
| 1107 | `tv` | 28,993 | `tv-` -> `?`, `tv` -> `tv`, `tva` -> `tv`, `tv:tä` -> `tv`, `tv:n` -> `tv` |
| 1653 | `wc` | 17,797 | `wc` -> `wc`, `wc-` -> `?`, `wc:n` -> `wc`, `wcs` -> `wc`, `wco` -> `wc` |
| 1909 | `ok` | 15,000 | `ok` -> `ok`, `okissa` -> `ok`, `okt` -> `ok`, `okko` -> `ok`, `oks` -> `ok` |
| 2270 | `YK` | 11,833 | `yk:n` -> `yk`, `yk` -> `YK`, `ykn` -> `ykn`, `yk:ta` -> `yk`, `yk:ssa` -> `?` |
| 2437 | `ai` | 10,921 | `ai` -> `ai`, `ainäkin` -> `ai`, `ainkin` -> `ai`, `aijä` -> `ai`, `ai-` -> `ai` |
| 2730 | `EY` | 9,264 | `ey` -> `eye`, `ey:n` -> `ey`, `eyn` -> `eyn`, `ey:lle` -> `?`, `eyt` -> `eye` |
| 2891 | `HS` | 8,605 | `hs:n` -> `hs`, `hs` -> `hs`, `han` -> `haa`, `hasta` -> `hapsi`, `hsm` -> `hsm` |
| 2983 | `pc` | 8,230 | `pc:n` -> `pc`, `pc-` -> `pc`, `pcllä` -> `pc`, `pc:lle` -> `pc:lle`, `-pc` -> `pc` |
| 3119 | `EK` | 7,711 | `eks` -> `eksa`, `ek` -> `eka`, `ek:n` -> `ek`, `eksä` -> `eksä`, `ekl` -> `ekl` |
| 3554 | `oi` | 6,474 | `oi` -> `oi`, `oisi` -> `oi`, `oittaan` -> `oi`, `oih` -> `oi`, `oin` -> `oi` |
| 3559 | `HD` | 6,463 | `hd:tä` -> `hd:tän`, `hdn` -> `hdn`, `hd` -> `HD`, `hd:n` -> `hd`, `hd-` -> `hd` |
| 3813 | `cd` | 5,819 | `cdi` -> `cd`, `cd` -> `cd`, `cdu` -> `cd`, `cdssä` -> `cd`, `cdeen` -> `cd` |
| 4178 | `VR` | 5,141 | `vr` -> `VR`, `vr:n` -> `vr`, `vrn` -> `vrn`, `vrt` -> `vrt`, `vroni` -> `vro` |
| 4323 | `PS` | 4,881 | `ps` -> `ps`, `ps:n` -> `ps`, `ps:lle` -> `?`, `ps-` -> `ps` |

_13 more not shown._

### Case merges (140)

Non-lowercase lemmas, with the lowercase twin where one is listed.

| rank | lemma | freq | detail |
|---|---|---|---|
| 32 | `Suomi` | 534,553 | lowercase `suomi` is rank 501 (61,517): merge candidate |
| 390 | `Venäjä` | 76,782 | lowercase `venäjä` is rank 3,128 (7,679): merge candidate |
| 604 | `Ruotsi` | 52,363 | lowercase `ruotsi` is rank 1,807 (15,808): merge candidate |
| 727 | `Saksa` | 43,693 | lowercase `saksa` is rank 2,456 (10,826): merge candidate |
| 874 | `Nokia` | 36,463 | lowercase `nokia` is rank 60,978 (101): merge candidate |
| 1064 | `Kiina` | 30,160 | lowercase `kiina` is rank 6,403 (2,764): merge candidate |
| 1084 | `Ranska` | 29,484 | lowercase `ranska` is rank 2,341 (11,408): merge candidate |
| 1104 | `Lahti` | 29,085 | lowercase `lahti` is rank 3,632 (6,286): merge candidate |
| 1186 | `Kuopio` | 27,135 | lowercase `kuopio` is rank 52,806 (119): merge candidate |
| 1187 | `Vantaa` | 27,106 | lowercase `vantaa` is rank 62,759 (98): merge candidate |
| 1200 | `Yle` | 26,809 | lowercase `yle` is rank 100,858 (56): merge candidate |
| 1298 | `Lappi` | 24,232 | lowercase `lappi` is rank 42,027 (155): merge candidate |
| 1354 | `Ukraina` | 22,950 | lowercase `ukraina` is rank 14,767 (797): merge candidate |
| 1369 | `Italia` | 22,559 | lowercase `italia` is rank 6,149 (2,933): merge candidate |
| 1493 | `Espanja` | 20,192 | lowercase `espanja` is rank 4,604 (4,438): merge candidate |
| 1582 | `Viro` | 18,783 | lowercase `viro` is rank 7,341 (2,277): merge candidate |
| 1619 | `Joensuu` | 18,327 | lowercase `joensuu` is rank 54,335 (115): merge candidate |
| 1703 | `Norja` | 17,093 | lowercase `norja` is rank 8,878 (1,714): merge candidate |
| 1727 | `Lontoo` | 16,847 | lowercase `lontoo` is rank 45,006 (143): merge candidate |
| 1748 | `Japani` | 16,559 | lowercase `japani` is rank 8,127 (1,963): merge candidate |
| 1778 | `Englanti` | 16,247 | lowercase `englanti` is rank 858 (37,083): merge candidate |
| 1785 | `Hämeenlinna` | 16,148 | lowercase `hämeenlinna` is rank 42,683 (152): merge candidate |
| 1835 | `Lappeenranta` | 15,641 | lowercase `lappeenranta` is rank 53,200 (118): merge candidate |
| 1836 | `Keski-Suomi` | 15,634 | lowercase `keski-suomi` is rank 65,942 (92): merge candidate |
| 1840 | `Vaasa` | 15,585 | lowercase `vaasa` is rank 48,054 (133): merge candidate |

_115 more not shown._

### wordfreq comparison

wordfreq is not installed in this environment (install it into FREQUER_DEPS).

## Foreign-word candidates

_none_

## Proper-noun candidates

| rank | lemma | freq | signal |
|---|---|---|---|
| 32 | `Suomi` | 534,553 | PROPN 99%, capitalised forms 0% |
| 122 | `Helsinki` | 195,645 | PROPN 99%, capitalised forms 0% |
| 362 | `Eurooppa` | 80,587 | PROPN 98%, capitalised forms 0% |
| 390 | `Venäjä` | 76,782 | PROPN 100%, capitalised forms 0% |
| 433 | `Tampere` | 69,732 | PROPN 98%, capitalised forms 0% |
| 453 | `EU` | 66,350 | PROPN 99%, capitalised forms 0% |
| 457 | `Yhdysvallat` | 65,849 | PROPN 99%, capitalised forms 0% |
| 537 | `Turku` | 58,639 | PROPN 94%, capitalised forms 0% |
| 604 | `Ruotsi` | 52,363 | PROPN 100%, capitalised forms 0% |
| 648 | `Oulu` | 49,048 | PROPN 99%, capitalised forms 0% |
| 655 | `Jeesus` | 48,298 | PROPN 93%, capitalised forms 0% |
| 727 | `Saksa` | 43,693 | PROPN 99%, capitalised forms 0% |
| 788 | `pöytäkirja` | 39,676 | PROPN 53%, capitalised forms 0% |
| 833 | `Jyväskylä` | 38,110 | PROPN 83%, capitalised forms 0% |
| 874 | `Nokia` | 36,463 | PROPN 99%, capitalised forms 0% |
| 936 | `Espoo` | 34,012 | PROPN 99%, capitalised forms 0% |
| 1064 | `Kiina` | 30,160 | PROPN 100%, capitalised forms 0% |
| 1084 | `Ranska` | 29,484 | PROPN 98%, capitalised forms 0% |
| 1104 | `Lahti` | 29,085 | PROPN 99%, capitalised forms 0% |
| 1107 | `tv` | 28,993 | PROPN 74%, capitalised forms 0% |
| 1184 | `Raamattu` | 27,194 | PROPN 79%, capitalised forms 0% |
| 1186 | `Kuopio` | 27,135 | PROPN 97%, capitalised forms 0% |
| 1187 | `Vantaa` | 27,106 | PROPN 97%, capitalised forms 0% |
| 1200 | `Yle` | 26,809 | PROPN 99%, capitalised forms 0% |
| 1202 | `ilmastointi` | 26,798 | PROPN 50%, capitalised forms 0% |

## Alternative ranking scores

How each score reorders the default's top 5,000. Dispersion is over hash buckets of documents; see README for the definitions. Rows are the biggest risers and fallers.

| score | top-5k overlap | Spearman |
|---|---|---|
| document_frequency | 92.8% | 0.945 |
| juilland_u | 99.6% | 1.000 |
| juilland_u_corrected | 99.6% | 1.000 |
| dp_adjusted | 98.8% | 0.998 |
| cd_blend | 96.4% | 0.983 |

### `document_frequency`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `closet` | 6372 | 4934 | -1,438 | 3,226 | 3,101 | 0.980 | 0.080 |
| `Flat-screen` | 6293 | 4890 | -1,403 | 3,276 | 3,145 | 0.980 | 0.075 |
| `saada alkunsa` | 6113 | 4785 | -1,328 | 3,414 | 3,229 | 0.980 | 0.082 |
| `saatossa` | 6057 | 4734 | -1,323 | 3,455 | 3,276 | 0.983 | 0.064 |
| `ajan tasalla` | 6099 | 4784 | -1,315 | 3,422 | 3,230 | 0.980 | 0.082 |
| `valmisteyhteenveto` | 4502 | 27769 | +23,267 | 5,163 | 301 | 0.883 | 0.486 |
| `dating` | 3851 | 16861 | +13,010 | 6,362 | 610 | 0.912 | 0.330 |
| `kirkkoneuvosto` | 3992 | 16575 | +12,583 | 6,034 | 624 | 0.920 | 0.338 |
| `pakkausseloste` | 2803 | 13766 | +10,963 | 9,574 | 804 | 0.886 | 0.463 |
| `arviointisuunnitelma` | 2396 | 12917 | +10,521 | 11,649 | 873 | 0.931 | 0.280 |

### `juilland_u`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `varsinaisesti` | 4756 | 4694 | -62 | 4,802 | 4,473 | 0.986 | 0.053 |
| `avoimesti` | 4721 | 4662 | -59 | 4,845 | 4,219 | 0.985 | 0.058 |
| `neljätuhatta` | 4715 | 4657 | -58 | 4,848 | 4,126 | 0.985 | 0.060 |
| `pitkästä aikaa` | 4740 | 4684 | -56 | 4,820 | 4,341 | 0.985 | 0.062 |
| `saati` | 5025 | 4969 | -56 | 4,425 | 4,019 | 0.984 | 0.061 |
| `Anssi` | 4411 | 5645 | +1,234 | 5,293 | 2,223 | 0.695 | 0.318 |
| `määräraha` | 4856 | 5337 | +481 | 4,645 | 2,183 | 0.851 | 0.247 |
| `kilpirauhanen` | 4781 | 5134 | +353 | 4,771 | 1,054 | 0.876 | 0.440 |
| `valmisteyhteenveto` | 4502 | 4827 | +325 | 5,163 | 301 | 0.883 | 0.486 |
| `toimeentulotuki` | 4048 | 4293 | +245 | 5,921 | 1,406 | 0.904 | 0.332 |

### `juilland_u_corrected`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `varsinaisesti` | 4756 | 4694 | -62 | 4,802 | 4,473 | 0.986 | 0.053 |
| `avoimesti` | 4721 | 4662 | -59 | 4,845 | 4,219 | 0.985 | 0.058 |
| `neljätuhatta` | 4715 | 4657 | -58 | 4,848 | 4,126 | 0.985 | 0.060 |
| `pitkästä aikaa` | 4740 | 4684 | -56 | 4,820 | 4,341 | 0.985 | 0.062 |
| `venyä` | 4999 | 4943 | -56 | 4,455 | 3,931 | 0.984 | 0.066 |
| `Anssi` | 4411 | 5657 | +1,246 | 5,293 | 2,223 | 0.695 | 0.318 |
| `määräraha` | 4856 | 5342 | +486 | 4,645 | 2,183 | 0.851 | 0.247 |
| `kilpirauhanen` | 4781 | 5137 | +356 | 4,771 | 1,054 | 0.876 | 0.440 |
| `valmisteyhteenveto` | 4502 | 4829 | +327 | 5,163 | 301 | 0.883 | 0.486 |
| `toimeentulotuki` | 4048 | 4294 | +246 | 5,921 | 1,406 | 0.904 | 0.332 |

### `dp_adjusted`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `siitä huolimatta` | 5147 | 4940 | -207 | 4,290 | 4,015 | 0.985 | 0.058 |
| `ilahduttaa` | 5161 | 4967 | -194 | 4,275 | 3,834 | 0.985 | 0.061 |
| `käänne` | 5149 | 4958 | -191 | 4,289 | 3,813 | 0.985 | 0.061 |
| `varsinaisesti` | 4756 | 4566 | -190 | 4,802 | 4,473 | 0.986 | 0.053 |
| `viereinen` | 5115 | 4928 | -187 | 4,326 | 3,804 | 0.985 | 0.061 |
| `valmisteyhteenveto` | 4502 | 6705 | +2,203 | 5,163 | 301 | 0.883 | 0.486 |
| `kilpirauhanen` | 4781 | 6659 | +1,878 | 4,771 | 1,054 | 0.876 | 0.440 |
| `pakkausseloste` | 2803 | 4180 | +1,377 | 9,574 | 804 | 0.886 | 0.463 |
| `lääkevalmiste` | 4813 | 5927 | +1,114 | 4,715 | 999 | 0.917 | 0.333 |
| `yskä` | 4797 | 5812 | +1,015 | 4,744 | 1,500 | 0.912 | 0.318 |

### `cd_blend`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `vaihtoehtoisesti` | 5657 | 4992 | -665 | 3,784 | 3,533 | 0.984 | 0.068 |
| `niinkään` | 5581 | 4921 | -660 | 3,846 | 3,617 | 0.983 | 0.070 |
| `mihin tahansa` | 5583 | 4942 | -641 | 3,843 | 3,579 | 0.984 | 0.062 |
| `parikymmentä` | 5390 | 4765 | -625 | 4,031 | 3,795 | 0.985 | 0.063 |
| `jollakulla on jotakin` | 5267 | 4652 | -615 | 4,159 | 3,923 | 0.984 | 0.064 |
| `valmisteyhteenveto` | 4502 | 11308 | +6,806 | 5,163 | 301 | 0.883 | 0.486 |
| `dating` | 3851 | 8041 | +4,190 | 6,362 | 610 | 0.912 | 0.330 |
| `kirkkoneuvosto` | 3992 | 8154 | +4,162 | 6,034 | 624 | 0.920 | 0.338 |
| `pakkausseloste` | 2803 | 6195 | +3,392 | 9,574 | 804 | 0.886 | 0.463 |
| `kunnanvirasto` | 4472 | 7759 | +3,287 | 5,207 | 822 | 0.935 | 0.270 |



## Junk-filter heuristics

Rules on: diversity, citation, foreign, shape, propn_band; accent merges at ratio None. Window: the 51,362 ranked lemmas (after the exclusion list) that fill the top 40,000. Actions: keep 30,729, number-drop 1,006, place-drop 1,210, review-drop 9,146, review-keep 9,271.

### Hits and overlap (window)

Diagonal: lemmas the rule flags; off-diagonal: lemmas both rules flag.

| | diversity | citation | foreign | shape | propn_band | propn_usage |
|---|---:|---:|---:|---:|---:|---:|
| diversity | 834 | 28 | 0 | 36 | 256 | 0 |
| citation | 28 | 583 | 0 | 30 | 0 | 0 |
| foreign | 0 | 0 | 0 | 0 | 0 | 0 |
| shape | 36 | 30 | 0 | 1,645 | 666 | 0 |
| propn_band | 256 | 0 | 0 | 666 | 11,575 | 0 |
| propn_usage | 0 | 0 | 0 | 0 | 0 | 0 |

Proper nouns dropped alone (capitalised in >= 90% of running text): 0.

### Low diversity

Documents reached / documents expected at random, below 0.3 (frequency >= 20): 834 in the window. For comparison, each log2-frequency band's 2nd percentile: 32-63: 0.26, 64-127: 0.27, 128-255: 0.3, 256-511: 0.32, 512-1023: 0.35, 1024-2047: 0.31, 2048-4095: 0.3, 4096-8191: 0.33, 8192-16383: 0.32, 16384-32767: 0.33, 32768-65535: 0.32, 65536-131071: 0.33.

Examples: `kunta` (162), `ry` (220), `jumala` (276), `koira` (391), `kokous` (414), `yhdistys` (429), `lääke` (527), `Jeesus` (666), `potilas` (677), `seurakunta` (784), `pöytäkirja` (806), `Nokia` (895), `sosiaali` (908), `sisällysluettelo` (1006), `desilitra` (1047), `käyttöohje` (1060), `momentti` (1108), `oyj` (1320), `kotipaikka` (1428), `milligramma` (1578), `asemakaava` (1594), `vastaapa` (1627), `toimintasuunnitelma` (1820), `tilinpäätös` (1848), `opetussuunnitelma` (1860), `perusopetus` (1867), `yhtiökokous` (1880), `ssä` (1967), `osavuosikatsaus` (2082), `kunnanhallitus` (2183), `perustutkinto` (2393), `arviointisuunnitelma` (2396), `toimintakertomus` (2489), `kokoushuone` (2495), `tarjouspyyntö` (2504), `kokouspaikka` (2509), `kokousaika` (2516), `Tekes` (2565), `kortteli` (2590), `asiaton` (2636)

### Accent merges (4,139)

| from | into | frequency moved | evidence |
|---|---|---:|---|
| `Oy` | `osakeyhtiö` | 147,045 | review: merge |
| `n` | `noin` | 65,417 | review: merge |
| `mm` | `muun muassa` | 29,534 | review: merge |
| `TV` | `tv` | 2,353 | review: merge |
| `WC` | `wc` | 13,466 | review: merge |
| `Kaapeli-TV` | `kaapeli-tv` | 7,086 | review: merge |
| `Satelliitti-TV` | `satelliitti-tv` | 5,745 | review: merge |
| `Wi-Fi` | `wifi` | 8,639 | review: merge |
| `raamattu` | `Raamattu` | 3,841 | review: merge |
| `kk` | `kuukausi` | 882 | review: merge |
| `on` | `olla` | 2,279 | review: merge |
| `PC` | `pc` | 6,798 | review: merge |
| `Verta` | `verrata` | 3,744 | review: merge |
| `asiakkai` | `asiakas` | 173 | review: merge |
| `Plus` | `plus` | 6,187 | review: merge |
| `WiFi` | `wifi` | 100 | review: merge |
| `halvi` | `halpa` | 40 | review: merge |
| `T-paita` | `t-paita` | 2,959 | review: merge |
| `Casino` | `kasino` | 141 | review: merge |
| `Blues` | `blues` | 2,004 | review: merge |
| `N` | `noin` | 14,182 | review: merge |
| `asiakkaide` | `asiakas` | 64 | review: merge |
| `DVD` | `dvd` | 4,801 | review: merge |
| `Maksu-TV` | `maksu-tv` | 2,651 | review: merge |
| `OK` | `ok` | 4,294 | review: merge |
| `CD` | `cd` | 677 | review: merge |
| `itselläni` | `itse` | 318 | review: merge |
| `DNA` | `dna` | 6,371 | review: merge |
| `Internet-yhteys` | `internetyhteys` | 5,524 | review: merge |
| `engl` | `englanti` | 5,112 | review: merge |
| `helpoi` | `helppo` | 247 | review: merge |
| `rungo` | `runko` | 216 | review: merge |
| `YLE` | `Yle` | 4,452 | review: merge |
| `Hong Kong` | `Hongkong` | 2,722 | review: merge |
| `MM-kiso` | `MM-kisat` | 2,253 | review: merge |
| `LED` | `led` | 168 | review: merge |
| `Pelit` | `peli` | 3,189 | review: merge |
| `Manager` | `manageri` | 3,112 | review: merge |
| `Forum` | `foorumi` | 4,064 | review: merge |
| `EN` | `ei` | 3,635 | review: merge |
| `Kone` | `kone` | 4,035 | review: merge |
| `Video` | `video` | 2,816 | review: merge |
| `internet-yhteys` | `internetyhteys` | 3,606 | review: merge |
| `AMK` | `amk` | 7,040 | review: merge |
| `luvu` | `luku` | 1,014 | review: merge |
| `DVD-soittaa` | `DVD-soitin` | 1,705 | review: merge |
| `sun` | `sinä` | 1,557 | review: merge |
| `sisällö` | `sisältö` | 1,205 | review: merge |
| `asenno` | `asento` | 43 | review: merge |
| `Varsinais-suomi` | `Varsinais-Suomi` | 5,254 | review: merge |
| `Sanoma` | `sanoma` | 2,996 | review: merge |
| `sängy` | `sänky` | 107 | review: merge |
| `purna` | `purra` | 506 | review: merge |
| `Bitcoin` | `bitcoin` | 816 | review: merge |
| `Server` | `serveri` | 279 | review: merge |
| `OY` | `osakeyhtiö` | 8,823 | review: merge |
| `Loma-asunto` | `loma-asunto` | 1,105 | review: merge |
| `NYT` | `nyt` | 3,083 | review: merge |
| `Tammi` | `tammi` | 3,249 | review: merge |
| `Dalla` | `Dallas` | 373 | review: merge |
| `Standard-huone` | `standardihuone` | 1,217 | review: merge |
| `Sun` | `sinä` | 1,800 | review: merge |
| `NATO` | `Nato` | 1,919 | review: merge |
| `Metro` | `metro` | 1,789 | review: merge |
| `kympi` | `kymppi` | 44 | review: merge |
| `Modern` | `moderni` | 1,529 | review: merge |
| `Martta` | `martta` | 1,139 | review: merge |
| `Ala` | `ala` | 2,195 | review: merge |
| `uima-altaa` | `uima-allas` | 1,055 | review: merge |
| `parhaimpi` | `paras` | 562 | review: merge |
| `MM` | `maailmanmestaruus` | 235 | review: merge |
| `Euro` | `euro` | 1,611 | review: merge |
| `Päijät-Hämeen` | `Päijät-Häme` | 4,085 | review: merge |
| `miedo` | `mieto` | 168 | review: merge |
| `Usko` | `usko` | 1,883 | review: merge |
| `c-vitamiini` | `C-vitamiini` | 1,708 | review: merge |
| `malaga` | `Malaga` | 211 | review: merge |
| `kaapeli-TV` | `kaapeli-tv` | 1,504 | review: merge |
| `pv` | `päivä` | 2,211 | review: merge |
| `Alfa` | `alfa` | 1,137 | review: merge |
| `hankkee` | `hanke` | 1,937 | review: merge |
| `Kasvi` | `kasvi` | 1,616 | review: merge |
| `CD-soittaa` | `cd-soitin` | 1,131 | review: merge |
| `yritykselli` | `yritys` | 62 | review: merge |
| `Aura` | `aura` | 2,394 | review: merge |
| `levyyhtiö` | `levy-yhtiö` | 1,795 | review: merge |
| `EM-kiso` | `EM-kisat` | 834 | review: merge |
| `Maksa` | `maksaa` | 1,320 | review: merge |
| `suosituimpi` | `suosittu` | 44 | review: merge |
| `DJ` | `dj` | 1,747 | review: merge |
| `Virta` | `virta` | 2,365 | review: merge |
| `Jazz` | `jazz` | 1,318 | review: merge |
| `Deluxe-huone` | `deluxe-huone` | 697 | review: merge |
| `kengä` | `kenkä` | 301 | review: merge |
| `molla` | `mollata` | 616 | review: merge |
| `säädö` | `säätö` | 222 | review: merge |
| `aarte` | `aarre` | 231 | review: merge |
| `Just` | `juuri` | 656 | review: merge |
| `vaihdevuosi` | `vaihdevuodet` | 1,335 | review: merge |
| `siirro` | `siirto` | 96 | review: merge |
| `Vappu` | `vappu` | 1,302 | review: merge |
| `Se` | `se` | 1,203 | review: merge |
| `kengi` | `kenkä` | 159 | review: merge |
| `soittin` | `soitin` | 91 | review: merge |
| `NHL:ssä` | `NHL` | 1,533 | review: merge |
| `Onni` | `onni` | 1,164 | review: merge |
| `Lähi-idä` | `Lähi-itä` | 1,230 | review: merge |
| `Lord` | `lordi` | 528 | review: merge |
| `Wi-Fi-yhteys` | `wifi-yhteys` | 807 | review: merge |
| `olek` | `olla` | 75 | review: merge |
| `FIFA` | `Fifa` | 344 | review: merge |
| `Iltasanomat` | `Ilta-Sanomat` | 1,141 | review: merge |
| `podcasti` | `podcast` | 198 | review: merge |
| `liittin` | `liitin` | 76 | review: merge |
| `kertoimi` | `kerroin` | 632 | review: merge |
| `omantunto` | `omatunto` | 200 | review: merge |
| `mieletö` | `mieletön` | 75 | review: merge |
| `alppi` | `Alpit` | 1,078 | review: merge |
| `Posti` | `posti` | 1,167 | review: merge |
| `internet-sivu` | `internetsivu` | 1,095 | review: merge |
| `Sibelius-akatemia` | `Sibelius-Akatemia` | 1,181 | review: merge |
| `hypy` | `hyppy` | 277 | review: merge |
| `México` | `Meksiko` | 686 | review: merge |
| `CD-levy` | `cd-levy` | 1,174 | review: merge |
| `oy` | `osakeyhtiö` | 1,581 | review: merge |
| `Palo` | `palo` | 1,333 | review: merge |
| `LP` | `lp` | 1,430 | review: merge |
| `Koo` | `koko` | 725 | review: merge |
| `Info` | `info` | 60 | review: merge |
| `PC:llä` | `pc` | 708 | review: merge |
| `Neitsyt` | `neitsyt` | 860 | review: merge |
| `ei-toivoa` | `ei-toivottu` | 415 | review: merge |
| `Etelä` | `etelä` | 1,879 | review: merge |
| `SIM-kortti` | `sim-kortti` | 1,321 | review: merge |
| `uima-alta` | `uima-allas` | 759 | review: merge |
| `eu` | `EU` | 1,008 | review: merge |
| `Veli` | `veli` | 1,167 | review: merge |
| `Osallistuminen` | `osallistua` | 3,648 | review: merge |
| `Saatana` | `saatana` | 878 | review: merge |
| `mieltymyksi` | `mieltymys` | 123 | review: merge |
| `ET` | `ei` | 1,273 | review: merge |
| `STOP` | `stop` | 146 | review: merge |
| `vapaa-aja` | `vapaa-aika` | 1,352 | review: merge |
| `kohtei` | `kohde` | 48 | review: merge |
| `Kakkonen` | `kakkonen` | 451 | review: merge |
| `UNESCO` | `Unesco` | 917 | review: merge |
| `pj` | `puheenjohtaja` | 79 | review: merge |
| `Alzheimer` | `alzheimer` | 1,940 | review: merge |
| `OSALLISTUMIS` | `osallistua` | 3,987 | review: merge |
| `Elo` | `elo` | 1,481 | review: merge |
| `Nero` | `nero` | 885 | review: merge |
| `Pohjois-Pohjana` | `Pohjois-Pohjanmaa` | 1,820 | review: merge |
| `renkai` | `rengas` | 199 | review: merge |
| `sellasi` | `sellainen` | 383 | review: merge |
| `LED-valo` | `led-valo` | 649 | review: merge |
| `Keski-Euroopa` | `Keski-Eurooppa` | 892 | review: merge |
| `tositoimi` | `tositoimet` | 642 | review: merge |
| `Luo` | `luoda` | 763 | review: merge |
| `Suoja` | `suoja` | 778 | review: merge |
| `Akseli` | `akseli` | 1,782 | review: merge |
| `Grand Prix` | `grand prix` | 834 | review: merge |
| `ohue` | `ohut` | 180 | review: merge |
| `Nara` | `Narva` | 857 | review: merge |
| `ol` | `olla` | 72 | review: merge |
| `hs` | `Helsingin Sanomat` | 772 | review: merge |
| `kakko` | `kakkonen` | 968 | review: merge |
| `äide` | `äiti` | 139 | review: merge |
| `liikkei` | `liike` | 41 | review: merge |
| `alvi` | `alv` | 958 | review: merge |
| `yhdysvallat` | `Yhdysvallat` | 831 | review: merge |
| `ku` | `kun` | 822 | review: merge |
| `haluami` | `haluta` | 91 | review: merge |
| `lisukke` | `lisuke` | 156 | review: merge |
| `Palloseura` | `palloseura` | 980 | review: merge |
| `trilogi` | `trilogia` | 187 | review: merge |
| `Pohjois-Euroopa` | `Pohjois-Eurooppa` | 810 | review: merge |
| `vuorti` | `vuori` | 704 | review: merge |
| `rummu` | `rumpu` | 90 | review: merge |
| `Aina` | `aina` | 1,125 | review: merge |
| `D-vitamiinin` | `D-vitamiini` | 760 | review: merge |
| `pdf-tiedosto` | `PDF-tiedosto` | 803 | review: merge |
| `hinta-laatusuhteeltaan` | `hinta-laatusuhde` | 406 | review: merge |
| `Piispa` | `piispa` | 822 | review: merge |
| `Omega` | `omega` | 604 | review: merge |
| `CD-soitin` | `cd-soitin` | 581 | review: merge |
| `Wanha` | `vanha` | 338 | review: merge |
| `ruumii` | `ruumis` | 614 | review: merge |
| `vuore` | `vuori` | 653 | review: merge |
| `Kauppatori` | `kauppatori` | 436 | review: merge |
| `viimevuosi` | `vuosi` | 694 | review: merge |
| `rv` | `raskausviikko` | 716 | review: merge |
| `Terme` | `termi` | 287 | review: merge |
| `liittei` | `liite` | 147 | review: merge |
| `mennei` | `mennyt` | 340 | review: merge |
| `Postin` | `posti` | 724 | review: merge |
| `Blu-ray` | `blu-ray` | 594 | review: merge |
| `ALKAEN` | `alkaen` | 2,254 | review: merge |
| `jeesuksi` | `Jeesus` | 92 | review: merge |
| `Keski-Pohjana` | `Keski-Pohjanmaa` | 1,640 | review: merge |
| `monimutkaisuusi` | `monimutkaisuus` | 171 | review: merge |
| `Oy:llä` | `osakeyhtiö` | 732 | review: merge |
| `Superior-huone` | `superior-huone` | 395 | review: merge |
| `Jesus` | `Jeesus` | 73 | review: merge |
| `sovitu` | `sopia` | 83 | review: merge |
| `tunnetuimpi` | `tunnettu` | 70 | review: merge |
| `Itä-Uudenmaa` | `Itä-Uusimaa` | 1,185 | review: merge |
| `frankfurti` | `Frankfurt` | 113 | review: merge |
| `tollapsi` | `tuollainen` | 57 | review: merge |
| `jatko-opinta` | `jatko-opinto` | 38 | review: merge |
| `osp` | `osaamispiste` | 2,439 | review: merge |
| `Varis` | `varis` | 879 | review: merge |
| `Etelä-suomi` | `Etelä-Suomi` | 947 | review: merge |
| `Marketa` | `market` | 197 | review: merge |
| `Spa` | `spa` | 185 | review: merge |
| `Lohi` | `lohi` | 801 | review: merge |
| `IT-ala` | `it-ala` | 626 | review: merge |
| `WLAN` | `wlan` | 1,437 | review: merge |
| `Sul` | `sinä` | 555 | review: merge |
| `Esim` | `esimerkiksi` | 46 | review: merge |
| `Kalat` | `kala` | 643 | review: merge |
| `Opetusministeriö` | `opetusministeriö` | 819 | review: merge |
| `Taulu-TV` | `taulu-tv` | 313 | review: merge |
| `Itävalta-unkari` | `Itävalta-Unkari` | 651 | review: merge |
| `Kepu` | `kepu` | 2,463 | review: merge |
| `elinolo` | `elinolot` | 831 | review: merge |
| `lähdö` | `lähtö` | 210 | review: merge |
| `Japan` | `Japani` | 525 | review: merge |
| `maustetu` | `maustaa` | 74 | review: merge |
| `t-paito` | `t-paita` | 180 | review: merge |
| `Rovio` | `rovio` | 861 | review: merge |
| `kaipaavi` | `kaivata` | 594 | review: merge |
| `neuvoa-antaa` | `neuvoa-antava` | 375 | review: merge |
| `hyväksyty` | `hyväksyä` | 106 | review: merge |
| `Vuokra-asunto` | `vuokra-asunto` | 705 | review: merge |
| `pöydä` | `pöytä` | 235 | review: merge |
| `lisukki` | `lisuke` | 129 | review: merge |
| `omaatunto` | `omatunto` | 85 | review: merge |
| `Pala` | `palata` | 502 | review: merge |
| `Tsekki` | `Tšekki` | 591 | review: merge |
| `Leijona` | `leijona` | 632 | review: merge |
| `Salli` | `sallia` | 602 | review: merge |
| `PC:si` | `pc` | 291 | review: merge |
| `Patentti` | `patentti` | 986 | review: merge |
| `sertifikaati` | `sertifikaatti` | 100 | review: merge |
| `ystävys` | `ystävykset` | 567 | review: merge |
| `Tarot-kortti` | `tarotkortti` | 302 | review: merge |
| `ei-toivotu` | `ei-toivottu` | 282 | review: merge |
| `tarjoam` | `tarjota` | 44 | review: merge |
| `Länsi-Euroopa` | `Länsi-Eurooppa` | 603 | review: merge |
| `Nepali` | `Nepal` | 571 | review: merge |
| `ikeni` | `ien` | 530 | review: merge |
| `parhai` | `paras` | 362 | review: merge |
| `tollasi` | `tuollainen` | 426 | review: merge |
| `ILMAN` | `ilman` | 808 | review: merge |
| `siivi` | `siipi` | 121 | review: merge |
| `Jo` | `jo` | 679 | review: merge |
| `s-posti` | `sähköposti` | 915 | review: merge |
| `varkausi` | `varkaus` | 909 | review: merge |
| `poji` | `poika` | 235 | review: merge |
| `Oscarpalkinto` | `Oscar-palkinto` | 606 | review: merge |
| `valitsemi` | `valita` | 1,010 | review: merge |
| `Vaaka` | `vaaka` | 449 | review: merge |
| `säädety` | `säätää` | 55 | review: merge |
| `Pride` | `pride` | 749 | review: merge |
| `bitcoini` | `bitcoin` | 47 | review: merge |
| `tähdi` | `tähden` | 42 | review: merge |
| `Kalmari` | `Kalmar` | 667 | review: merge |
| `matka-aja` | `matka-aika` | 355 | review: merge |
| `vahingo` | `vahinko` | 511 | review: merge |
| `SM-kiso` | `SM-kisa` | 263 | review: merge |
| `Tie` | `tie` | 647 | review: merge |
| `alttii` | `altis` | 158 | review: merge |
| `käsittei` | `käsite` | 127 | review: merge |
| `lisäravinte` | `lisäravinne` | 82 | review: merge |
| `Lokaatio` | `lokaatio` | 251 | review: merge |
| `Länsimetro` | `länsimetro` | 624 | review: merge |
| `Santori` | `Santorini` | 182 | review: merge |
| `NL` | `Neuvostoliitto` | 498 | review: merge |
| `PDF-muoto` | `pdf-muoto` | 438 | review: merge |
| `E-kirja` | `e-kirja` | 429 | review: merge |
| `suuntaa-antaa` | `suuntaa-antava` | 516 | review: merge |
| `Vasta-aihe` | `vasta-aihe` | 450 | review: merge |
| `myyjäinen` | `myyjäiset` | 77 | review: merge |
| `ulkouima-alta` | `ulkouima-allas` | 260 | review: merge |
| `Moro` | `moro` | 88 | review: merge |
| `Cocktail` | `cocktail` | 108 | review: merge |
| `Keskisuomalainen` | `keskisuomalainen` | 503 | review: merge |
| `konepelli` | `konepelti` | 74 | review: merge |
| `Postinumero` | `postinumero` | 50 | review: merge |
| `Senaatti-kiinteistö` | `Senaatti-kiinteistöt` | 1,148 | review: merge |
| `YM` | `ynnä muuta` | 148 | review: merge |
| `PC:taa` | `pc` | 231 | review: merge |
| `atria` | `Atria` | 209 | review: merge |
| `sähköhi` | `sähköhella` | 360 | review: merge |
| `laittee` | `laite` | 159 | review: merge |
| `Sohvi` | `sohva` | 465 | review: merge |
| `Suomen kuvalehti` | `Suomen Kuvalehti` | 533 | review: merge |
| `lähettei` | `lähete` | 298 | review: merge |
| `Kanta-Hämeen` | `Kanta-Häme` | 708 | review: merge |
| `Kurki` | `kurki` | 782 | review: merge |
| `Morsiussviitti` | `morsiussviitti` | 238 | review: merge |
| `Rakas` | `rakas` | 409 | review: merge |
| `ilomieli` | `ilomielin` | 466 | review: merge |
| `vapaa-ajallaan` | `vapaa-aika` | 448 | review: merge |
| `Keittotila` | `keittotila` | 239 | review: merge |
| `hankke` | `hanke` | 515 | review: merge |
| `ylellisinen` | `ylellinen` | 241 | review: merge |
| `vm` | `vuosimalli` | 503 | review: merge |
| `Hesa` | `Helsinki` | 477 | review: merge |
| `LCD-TV` | `LCD-tv` | 309 | review: merge |
| `äidi` | `äiti` | 477 | review: merge |
| `Sdp` | `SDP` | 513 | review: merge |
| `US-yhdysvallat` | `Yhdysvallat` | 219 | review: merge |
| `vl` | `vanhoillislestadiolainen` | 453 | review: merge |
| `Egypt` | `Egypti` | 391 | review: merge |
| `USA:sta` | `USA` | 455 | review: merge |
| `ip` | `IP` | 2,518 | review: merge |
| `WiFi-yhteys` | `wifi-yhteys` | 401 | review: merge |
| `Ethernet` | `ethernet` | 996 | review: merge |
| `Saha` | `saha` | 246 | review: merge |
| `Huima` | `huima` | 521 | review: merge |
| `KK` | `kuukausi` | 52 | review: merge |
| `Oy:ltä` | `osakeyhtiö` | 466 | review: merge |
| `moittee` | `moite` | 461 | review: merge |
| `TV-kanava` | `tv-kanava` | 506 | review: merge |
| `piirte` | `piirre` | 192 | review: merge |
| `fax` | `faksi` | 3,171 | review: merge |
| `Toiminta-ajatus` | `toiminta-ajatus` | 1,150 | review: merge |
| `Keski-suomi` | `Keski-Suomi` | 1,204 | review: merge |
| `Kanariansaari` | `Kanariansaaret` | 337 | review: merge |
| `Länsi-saksa` | `Länsi-Saksa` | 471 | review: merge |
| `outokummu` | `Outokumpu` | 102 | review: merge |
| `Kokouspaikka` | `kokouspaikka` | 58 | review: merge |
| `Web-sivusto` | `web-sivusto` | 442 | review: merge |
| `Yoga` | `jooga` | 353 | review: merge |
| `kävikki` | `käydä` | 411 | review: merge |
| `Kuorma-auto` | `kuorma-auto` | 419 | review: merge |
| `Pohjois-Irlann` | `Pohjois-Irlanti` | 443 | review: merge |
| `Itä-saksa` | `Itä-Saksa` | 476 | review: merge |
| `Internet-sivu` | `internetsivu` | 548 | review: merge |
| `Bluetooth-kuuloke` | `bluetooth-kuuloke` | 58 | review: merge |
| `Panimo` | `panimo` | 43 | review: merge |
| `Napapiiri` | `napapiiri` | 94 | review: merge |
| `tuotteis` | `tuote` | 349 | review: merge |
| `Avioliittoneuvo` | `avioliittoneuvo` | 64 | review: merge |
| `KESKI-suomi` | `Keski-Suomi` | 1,529 | review: merge |
| `sovellettainen` | `soveltaa` | 434 | review: merge |
| `Purkukela` | `purkukela` | 200 | review: merge |
| `erimieli` | `mieli` | 394 | review: merge |
| `sääolo` | `sääolot` | 449 | review: merge |
| `Puna-armeija` | `puna-armeija` | 277 | review: merge |
| `eN` | `ei` | 476 | review: merge |
| `jaetu` | `jakaa` | 383 | review: merge |
| `Noukkimen` | `noukin` | 216 | review: merge |
| `Suljettu` | `suljettu` | 286 | review: merge |
| `kevyi` | `kevyt` | 63 | review: merge |
| `portai` | `porras` | 420 | review: merge |
| `Karaventtiili` | `karaventtiili` | 199 | review: merge |
| `Taittomekanismi` | `taittomekanismi` | 200 | review: merge |
| `Tilli` | `tilli` | 206 | review: merge |
| `Ulkouima-allas` | `ulkouima-allas` | 241 | review: merge |
| `palveluihi` | `palvelu` | 85 | review: merge |
| `hyödynnettävi` | `hyödyntää` | 461 | review: merge |
| `laittei` | `laite` | 193 | review: merge |
| `ohjaime` | `ohjain` | 230 | review: merge |
| `laina-aja` | `laina-aika` | 437 | review: merge |
| `Teos` | `teos` | 458 | review: merge |
| `V-aukkoinen` | `v-aukkoinen` | 189 | review: merge |
| `vanhassakaupunki` | `vanhakaupunki` | 327 | review: merge |
| `ytimi` | `ydin` | 425 | review: merge |
| `cd-soittaa` | `cd-soitin` | 324 | review: merge |
| `useitakki` | `usea` | 40 | review: merge |
| `Asennus` | `asennus` | 1,786 | review: merge |
| `uudemmi` | `uusi` | 390 | review: merge |
| `Oinas` | `oinas` | 377 | review: merge |
| `kerki` | `keretä` | 83 | review: merge |
| `menneinen` | `mennyt` | 124 | review: merge |
| `Kolu` | `Koli` | 165 | review: merge |
| `joiltakki` | `jokin` | 48 | review: merge |
| `pöksy` | `pöksyt` | 136 | review: merge |
| `unelmi` | `unelma` | 376 | review: merge |
| `wi-fi` | `wifi` | 255 | review: merge |
| `järji` | `järki` | 187 | review: merge |
| `Lähi-Itä` | `Lähi-itä` | 368 | review: merge |
| `kyvyi` | `kyky` | 412 | review: merge |
| `yo` | `ylioppilas` | 576 | review: merge |
| `OY:N` | `osakeyhtiö` | 1,603 | review: merge |
| `Uudessakaupunki` | `Uusikaupunki` | 436 | review: merge |
| `rintei` | `rinne` | 162 | review: merge |
| `Liike-elämä` | `liike-elämä` | 269 | review: merge |
| `Pohjois-Amerikas` | `Pohjois-Amerikka` | 415 | review: merge |
| `Kuljetusajoneuvo` | `kuljetusajoneuvo` | 192 | review: merge |
| `Silppurivarustus` | `silppurivarustus` | 189 | review: merge |
| `Alber` | `Alberta` | 289 | review: merge |
| `Lomatalo` | `lomatalo` | 106 | review: merge |
| `Pohjois-Pohjanma` | `Pohjois-Pohjanmaa` | 594 | review: merge |
| `kierte` | `kierre` | 105 | review: merge |
| `Massa` | `massa` | 313 | review: merge |
| `sota-aja` | `sota-aika` | 402 | review: merge |
| `Europa` | `Eurooppa` | 1,181 | review: merge |
| `Junior-sviitti` | `junior-sviitti` | 379 | review: merge |
| `Allergiahuone` | `allergiahuone` | 183 | review: merge |
| `Kolmikaatokippiperävaunu` | `kolmikaatokippiperävaunu` | 174 | review: merge |
| `lyhye` | `lyhyt` | 276 | review: merge |
| `Enter-näppäin` | `enter-näppäin` | 248 | review: merge |
| `Galilei` | `Galilea` | 385 | review: merge |
| `Kastaja` | `kastaja` | 377 | review: merge |
| `Siina` | `Siinai` | 345 | review: merge |
| `tärkeimpi` | `tärkeä` | 400 | review: merge |
| `velji` | `veli` | 287 | review: merge |
| `Durba` | `Durban` | 149 | review: merge |
| `myydyimpi` | `myydä` | 212 | review: merge |
| `vanhoillislestadiolaisuusi` | `vanhoillislestadiolaisuus` | 163 | review: merge |
| `Skorpioni` | `skorpioni` | 142 | review: merge |
| `e-mail` | `email` | 809 | review: merge |
| `Ebola` | `ebola` | 446 | review: merge |
| `Riviluku` | `riviluku` | 176 | review: merge |
| `eleganti` | `elegantti` | 67 | review: merge |
| `Seppä` | `seppä` | 491 | review: merge |
| `Facebookryhmä` | `Facebook-ryhmä` | 268 | review: merge |
| `TV-sarja` | `tv-sarja` | 429 | review: merge |
| `kotikaupungi` | `kotikaupunki` | 282 | review: merge |
| `Bak` | `Baku` | 254 | review: merge |
| `Debit` | `debit` | 365 | review: merge |
| `Vesimies` | `vesimies` | 272 | review: merge |
| `omaisuuseri` | `omaisuuserä` | 117 | review: merge |
| `opintoje` | `opinto` | 339 | review: merge |
| `hiilare` | `hiilari` | 342 | review: merge |
| `suorittin` | `suoritin` | 363 | review: merge |
| `suosikei` | `suosikki` | 366 | review: merge |
| `Taulu-tv` | `taulu-tv` | 180 | review: merge |
| `Valko-venäjä` | `Valko-Venäjä` | 293 | review: merge |
| `Wi-Fi-verkko` | `wifi-verkko` | 288 | review: merge |
| `vanhastakaupunki` | `vanhakaupunki` | 256 | review: merge |
| `Toijalka` | `Toijala` | 94 | review: merge |
| `ollei` | `olla` | 345 | review: merge |
| `suorituskyvy` | `suorituskyky` | 308 | review: merge |
| `tyttäri` | `tytär` | 303 | review: merge |
| `Uusi Seelanti` | `Uusi-Seelanti` | 356 | review: merge |
| `stressaavi` | `stressaava` | 160 | review: merge |
| `värikkäinen` | `värikäs` | 321 | review: merge |
| `jalanjälji` | `jalanjälki` | 355 | review: merge |
| `Suhdeneuvo` | `suhdeneuvo` | 71 | review: merge |
| `puhelime` | `puhelin` | 1,002 | review: merge |
| `TUKI` | `tuki` | 1,136 | review: merge |
| `leivi` | `leipä` | 314 | review: merge |
| `Laajakulmanivelakseli` | `laajakulmanivelakseli` | 168 | review: merge |
| `olympia` | `olympialaiset` | 306 | review: merge |
| `työhö` | `työ` | 362 | review: merge |
| `Jousimies` | `jousimies` | 266 | review: merge |
| `virtsade` | `virtsatie` | 57 | review: merge |
| `Länsi` | `länsi` | 627 | review: merge |
| `tavoittei` | `tavoite` | 335 | review: merge |
| `mitto` | `mitta` | 323 | review: merge |
| `aika-aika` | `aika ajoin` | 123 | review: merge |
| `Kolmonen` | `kolmonen` | 212 | review: merge |
| `Muotikello` | `muotikello` | 155 | review: merge |
| `Oy:ssä` | `osakeyhtiö` | 337 | review: merge |
| `Etelä-Euroopa` | `Etelä-Eurooppa` | 363 | review: merge |
| `KV` | `kansainvälinen` | 58 | review: merge |
| `Kangasa` | `Kangasala` | 274 | review: merge |
| `kylji` | `kylki` | 318 | review: merge |
| `Neuvosto-venäjä` | `Neuvosto-Venäjä` | 344 | review: merge |
| `Tarve` | `tarve` | 318 | review: merge |
| `TOI` | `tuo` | 171 | review: merge |
| `värjäty` | `värjätä` | 95 | review: merge |
| `Härkä` | `härkä` | 307 | review: merge |
| `Liechtensteini` | `Liechtenstein` | 306 | review: merge |
| `panke` | `pankki` | 153 | review: merge |
| `yksinkertaisimmi` | `yksinkertainen` | 328 | review: merge |
| `Meno-paluu` | `meno-paluu` | 147 | review: merge |
| `TEpalvelu` | `TE-palvelu` | 867 | review: merge |
| `nurinpäi` | `nurinpäin` | 293 | review: merge |
| `Ojaava` | `ohjata` | 157 | review: merge |
| `kodiss` | `koti` | 326 | review: merge |
| `hapo` | `happo` | 57 | review: merge |
| `Laturi` | `laturi` | 272 | review: merge |
| `Suu` | `suu` | 359 | review: merge |
| `riveihi` | `rivi` | 346 | review: merge |
| `Brexit` | `brexit` | 397 | review: merge |
| `Stocka` | `Stockmann` | 115 | review: merge |
| `VS` | `versus` | 41 | review: merge |
| `meiningi` | `meininki` | 108 | review: merge |
| `toimimattomuusi` | `toimimattomuus` | 122 | review: merge |
| `Lähi-Idä` | `Lähi-itä` | 317 | review: merge |
| `Ku` | `kun` | 358 | review: merge |
| `Näytönsuojakalvo` | `näytönsuojakalvo` | 178 | review: merge |
| `koskettin` | `kosketin` | 296 | review: merge |
| `kämpi` | `kämppä` | 351 | review: merge |
| `kevye` | `kevyt` | 144 | review: merge |
| `conciergepalvelu` | `concierge-palvelu` | 205 | review: merge |
| `erityispiirte` | `erityispiirre` | 148 | review: merge |
| `tasapiste` | `tasapisteet` | 78 | review: merge |
| `Apuporras` | `apuporras` | 141 | review: merge |
| `Noukinvaunu` | `noukinvaunu` | 147 | review: merge |
| `tehnei` | `tehdä` | 307 | review: merge |
| `Perheongelma` | `perheongelma` | 135 | review: merge |
| `TJ` | `toimitusjohtaja` | 448 | review: merge |
| `Unianalyysi` | `unianalyysi` | 144 | review: merge |
| `Villa` | `villa` | 191 | review: merge |
| `Internet-sivusto` | `internetsivusto` | 266 | review: merge |
| `Yksiakselinen` | `yksiakselinen` | 148 | review: merge |
| `hyödys` | `hyöty` | 315 | review: merge |
| `Rapu` | `rapu` | 142 | review: merge |
| `eM-kisa` | `EM-kisa` | 303 | review: merge |
| `pampa` | `pamppu` | 152 | review: merge |
| `tunture` | `tunturi` | 297 | review: merge |
| `Haltia` | `haltia` | 59 | review: merge |
| `osiois` | `osio` | 157 | review: merge |
| `Internet-palveluntarjoaja` | `internet-palveluntarjoaja` | 269 | review: merge |
| `ITpalvelu` | `IT-palvelu` | 378 | review: merge |
| `Leppä` | `leppä` | 310 | review: merge |
| `Sprint` | `sprintti` | 359 | review: merge |
| `Suhdeneuvonta` | `suhdeneuvonta` | 57 | review: merge |
| `Urheilukeskus` | `urheilukeskus` | 531 | review: merge |
| `lähimpi` | `lähin` | 38 | review: merge |
| `ENI` | `enemmän` | 190 | review: merge |
| `Arkkitehtuuri` | `arkkitehtuuri` | 40 | review: merge |
| `suosikkeihi` | `suosikki` | 144 | review: merge |
| `tV:nsä` | `tv` | 289 | review: merge |
| `kasvoje` | `kasvot` | 215 | review: merge |
| `Keskustori` | `keskustori` | 225 | review: merge |
| `MUISTA` | `muistaa` | 531 | review: merge |
| `työmarkkinatuke` | `työmarkkinatuki` | 372 | review: merge |
| `Coaching` | `coaching` | 322 | review: merge |
| `pakkauslinen` | `pakkauslista` | 155 | review: merge |
| `satelliitti-TV` | `satelliitti-tv` | 248 | review: merge |
| `Etsivä` | `etsivä` | 384 | review: merge |
| `Hurja` | `hurja` | 276 | review: merge |
| `Ihana` | `ihana` | 307 | review: merge |
| `TÄYSIN` | `täysin` | 294 | review: merge |
| `Rakennuspalvelu` | `rakennuspalvelu` | 331 | review: merge |
| `kalleimpi` | `kallis` | 119 | review: merge |
| `kännykö` | `kännykkä` | 338 | review: merge |
| `osakke` | `osake` | 50 | review: merge |
| `takykardi` | `takykardia` | 272 | review: merge |
| `WWW-sivusto` | `www-sivusto` | 308 | review: merge |
| `kyvy` | `kyky` | 251 | review: merge |
| `suhtei` | `suhde` | 150 | review: merge |
| `vaapu` | `vaappu` | 40 | review: merge |
| `kahdestatoinen` | `kaksitoista` | 263 | review: merge |
| `synneinen` | `synti` | 230 | review: merge |
| `Resurssienhallinta` | `resurssienhallinta` | 324 | review: merge |
| `Taidanpa` | `taitaa` | 286 | review: merge |
| `puheis` | `puhe` | 262 | review: merge |
| `Korkeussäätö` | `korkeussäätö` | 138 | review: merge |
| `Puska` | `puska` | 478 | review: merge |
| `fraiche` | `crème fraîche` | 266 | review: merge |
| `Kalanchoe` | `kalanchoe` | 250 | review: merge |
| `Seurahuone` | `seurahuone` | 337 | review: merge |
| `PK-yritys` | `pk-yritys` | 838 | review: merge |
| `soittolinen` | `soittolista` | 247 | review: merge |
| `WWW-sivu` | `www-sivu` | 311 | review: merge |
| `Prepaid` | `prepaid` | 220 | review: merge |
| `Tuoksu` | `tuoksu` | 294 | review: merge |
| `halutu` | `haluttu` | 319 | review: merge |
| `Palaa` | `palata` | 244 | review: merge |
| `Räppääjä` | `räppääjä` | 276 | review: merge |
| `päädyi` | `päätyä` | 245 | review: merge |
| `Internet-asetus` | `internet-asetus` | 408 | review: merge |
| `Sit` | `sitten` | 231 | review: merge |
| `Tuonela` | `tuonela` | 247 | review: merge |
| `pohke` | `pohje` | 177 | review: merge |
| `Maksim` | `maksimi` | 131 | review: merge |
| `Käynnistyksenesto` | `käynnistyksenesto` | 303 | review: merge |
| `Nooh` | `no` | 264 | review: merge |
| `Hoito-ohje` | `hoito-ohje` | 266 | review: merge |
| `NASA` | `Nasa` | 252 | review: merge |
| `tulleinen` | `tulla` | 281 | review: merge |
| `WC-tila` | `wc-tila` | 263 | review: merge |
| `ip-osoite` | `IP-osoite` | 305 | review: merge |
| `menestyneimpi` | `menestynyt` | 138 | review: merge |
| `virka-aja` | `virka-aika` | 328 | review: merge |
| `Kaukoidä` | `Kaukoitä` | 143 | review: merge |
| `Uima-allasnäköala` | `uima-allasnäköala` | 129 | review: merge |
| `avosyli` | `avosylin` | 247 | review: merge |
| `sdp` | `SDP` | 270 | review: merge |
| `tämmös` | `tämmöinen` | 284 | review: merge |
| `täytne` | `täyte` | 137 | review: merge |
| `viistehiota` | `viistehiottu` | 284 | review: merge |
| `Ajo-ohje` | `ajo-ohje` | 265 | review: merge |
| `Moment` | `momentti` | 66 | review: merge |
| `Vakuutus` | `vakuutus` | 360 | review: merge |
| `WC-istuin` | `wc-istuin` | 270 | review: merge |
| `lähi-itä` | `Lähi-itä` | 234 | review: merge |
| `Salama` | `salama` | 389 | review: merge |
| `TOIMINTA-ajatus` | `toiminta-ajatus` | 1,228 | review: merge |
| `perhein` | `perhe` | 256 | review: merge |
| `ATK` | `atk` | 51 | review: merge |
| `Rotoru` | `Rotorua` | 62 | review: merge |
| `Keski-Pohjanma` | `Keski-Pohjanmaa` | 553 | review: merge |
| `Panel` | `paneeli` | 258 | review: merge |
| `Suomalais-venäläinen` | `suomalais-venäläinen` | 588 | review: merge |
| `tekemisi` | `tehdä` | 256 | review: merge |
| `tiedostoristiriito` | `tiedostoristiriita` | 127 | review: merge |
| `Keski-Suome` | `Keski-Suomi` | 326 | review: merge |
| `Manga` | `manga` | 202 | review: merge |
| `Nostomasto` | `nostomasto` | 118 | review: merge |
| `Vuoristonäköala` | `vuoristonäköala` | 119 | review: merge |
| `palestiina` | `Palestiina` | 261 | review: merge |
| `tuotteisi` | `tuote` | 234 | review: merge |
| `vältyttäinen` | `välttyä` | 259 | review: merge |
| `kädess` | `käsi` | 88 | review: merge |
| `vv` | `vuosi` | 458 | review: merge |
| `ATV` | `mönkijä` | 276 | review: merge |
| `Saaristotapahtuma` | `saaristotapahtuma` | 118 | review: merge |
| `ihante` | `ihanne` | 94 | review: merge |
| `vsk` | `vuosikerta` | 447 | review: merge |
| `Täyttöautomatiikka` | `täyttöautomatiikka` | 139 | review: merge |
| `Betoni` | `betoni` | 40 | review: merge |
| `HS:lle` | `Helsingin Sanomat` | 295 | review: merge |
| `Kuormaus` | `kuormaus` | 125 | review: merge |
| `Palmersto` | `Palmerston` | 45 | review: merge |
| `viimekäsi` | `viime kädessä` | 244 | review: merge |
| `CV:si` | `CV` | 225 | review: merge |
| `YHDESSÄ` | `yhdessä` | 782 | review: merge |
| `siirrettäinen` | `siirtää` | 263 | review: merge |
| `virheis` | `virhe` | 133 | review: merge |
| `Joutsenmerkki` | `joutsenmerkki` | 352 | review: merge |
| `Kuluttaja-asiamies` | `kuluttaja-asiamies` | 110 | review: merge |
| `Philistealainen` | `filistealainen` | 223 | review: merge |
| `kuivausrummu` | `kuivausrumpu` | 74 | review: merge |
| `tehtainen` | `tehdas` | 241 | review: merge |
| `todenteo` | `todenteolla` | 254 | review: merge |
| `Feng` | `feng shui` | 192 | review: merge |
| `Rakennusarkkitehtuuri` | `rakennusarkkitehtuuri` | 118 | review: merge |
| `T-paito` | `t-paita` | 47 | review: merge |
| `helpoimpi` | `helppo` | 124 | review: merge |
| `lumeni` | `luumen` | 249 | review: merge |
| `nijn` | `niin` | 282 | review: merge |
| `ALV-arvolisävero` | `arvonlisävero` | 227 | review: merge |
| `Eduskuntatalo` | `eduskuntatalo` | 296 | review: merge |
| `Ely-keskus` | `ELY-keskus` | 419 | review: merge |
| `Itsekulkea` | `itsekulkeva` | 126 | review: merge |
| `Kasvimuseo` | `kasvimuseo` | 314 | review: merge |
| `Unisex` | `unisex` | 112 | review: merge |
| `kauneimpi` | `kaunis` | 172 | review: merge |
| `korvikke` | `korvike` | 166 | review: merge |
| `DNA:ta` | `dna` | 308 | review: merge |
| `Tammi-maaliskuu` | `tammi-maaliskuu` | 626 | review: merge |
| `Tunturi` | `tunturi` | 383 | review: merge |
| `formaati` | `formaatti` | 88 | review: merge |
| `heltei` | `helle` | 246 | review: merge |
| `läheisilli` | `läheinen` | 254 | review: merge |
| `vuokra-aja` | `vuokra-aika` | 243 | review: merge |
| `IL` | `Iltalehti` | 480 | review: merge |
| `Oja` | `oja` | 342 | review: merge |
| `Tyynellämeri` | `Tyynimeri` | 263 | review: merge |
| `buffet-aamiainen` | `buffetaamiainen` | 330 | review: merge |
| `interlingu` | `interlingua` | 105 | review: merge |
| `pikapuoli` | `pikapuoliin` | 42 | review: merge |
| `Diplomi-insinööri` | `diplomi-insinööri` | 378 | review: merge |
| `Kirurginteräs` | `kirurginteräs` | 125 | review: merge |
| `Kuormapeite` | `kuormapeite` | 121 | review: merge |
| `Liechtenste` | `Liechtenstein` | 238 | review: merge |
| `pyöräte` | `pyörätie` | 134 | review: merge |
| `AJAN` | `aika` | 549 | review: merge |
| `Ei` | `ei` | 260 | review: merge |
| `Horoskooppi-tulkinta` | `horoskooppitulkinta` | 108 | review: merge |
| `kymijoi` | `Kymijoki` | 296 | review: merge |
| `nettovarallisuusi` | `nettovarallisuus` | 89 | review: merge |
| `Optio-oikeus` | `optio-oikeus` | 211 | review: merge |
| `TK` | `terveyskeskus` | 44 | review: merge |
| `USA:ta` | `USA` | 248 | review: merge |
| `Wifi-yhteys` | `wifi-yhteys` | 281 | review: merge |
| `ajuerie` | `ajuri` | 123 | review: merge |
| `kaiuttimi` | `kaiutin` | 43 | review: merge |
| `hyvänolo` | `hyvänolontunne` | 231 | review: merge |
| `pankkisiirro` | `pankkisiirto` | 145 | review: merge |
| `valmistujainen` | `valmistujaiset` | 72 | review: merge |
| `Bogo` | `Bogota` | 133 | review: merge |
| `Lääkäriseura` | `lääkäriseura` | 496 | review: merge |
| `kallei` | `kallis` | 157 | review: merge |
| `Riista` | `riista` | 458 | review: merge |
| `Suojakuori` | `suojakuori` | 145 | review: merge |
| `Denim` | `denim` | 292 | review: merge |
| `Laite` | `laite` | 418 | review: merge |
| `TUEN` | `tuki` | 854 | review: merge |
| `tarpeid` | `tarve` | 213 | review: merge |
| `AI` | `ai` | 208 | review: merge |
| `e-pillere` | `e-pilleri` | 115 | review: merge |
| `maalei` | `maali` | 291 | review: merge |
| `tuulivoimarakentaa` | `tuulivoimarakentaminen` | 316 | review: merge |
| `facebook-sivu` | `Facebook-sivu` | 266 | review: merge |
| `helte` | `helle` | 249 | review: merge |
| `lahke` | `lahje` | 141 | review: merge |
| `loma-aja` | `loma-aika` | 384 | review: merge |
| `Lisäöljykierros` | `lisäöljykierros` | 126 | review: merge |
| `Chalet` | `chalet` | 144 | review: merge |
| `Normaalirengas` | `normaalirengas` | 110 | review: merge |
| `elementi` | `elementti` | 63 | review: merge |
| `Campan` | `Campania` | 90 | review: merge |
| `Kauris` | `kauris` | 217 | review: merge |
| `Lippupalvelu` | `lippupalvelu` | 231 | review: merge |
| `Maksu-tv-kanava` | `maksu-tv-kanava` | 112 | review: merge |
| `Tornionjoi` | `Tornionjoki` | 269 | review: merge |
| `joulumyyjäinen` | `joulumyyjäiset` | 123 | review: merge |
| `Gallup` | `gallup` | 225 | review: merge |
| `Häpeä` | `häpeä` | 227 | review: merge |
| `Varhaiskasvatus` | `varhaiskasvatus` | 57 | review: merge |
| `soittim` | `soitin` | 57 | review: merge |
| `Lakikirjasto` | `lakikirjasto` | 211 | review: merge |
| `Ylläpito` | `ylläpito` | 48 | review: merge |
| `miulla` | `minä` | 104 | review: merge |
| `Concierge-palvelu` | `concierge-palvelu` | 132 | review: merge |
| `KAUTTA` | `kautta` | 437 | review: merge |
| `mienen` | `mies` | 238 | review: merge |
| `tilisiirro` | `tilisiirto` | 201 | review: merge |
| `Eu` | `EU` | 222 | review: merge |
| `NÄIN` | `näin` | 432 | review: merge |
| `PATENTTI` | `patentti` | 473 | review: merge |
| `Suihkusaippua` | `suihkusaippua` | 111 | review: merge |
| `hyljänne` | `hylätä` | 157 | review: merge |
| `päänsäry` | `päänsärky` | 240 | review: merge |
| `Penthouse` | `penthouse` | 172 | review: merge |
| `kd` | `KD` | 127 | review: merge |
| `pisimmikään` | `pitkä` | 248 | review: merge |
| `ALA` | `ala` | 558 | review: merge |
| `King-sänky` | `king-sänky` | 122 | review: merge |
| `Puutarhajyrs` | `puutarhajyrsin` | 115 | review: merge |
| `Sauvignon` | `sauvignon` | 231 | review: merge |
| `pokémoni` | `pokémon` | 243 | review: merge |
| `Videotuotanto` | `videotuotanto` | 107 | review: merge |
| `kesätauo` | `kesätauko` | 123 | review: merge |
| `kävinen` | `käydä` | 265 | review: merge |
| `mitoi` | `mitta` | 227 | review: merge |
| `sotepalvelu` | `sote-palvelu` | 283 | review: merge |
| `Laatikko` | `laatikko` | 117 | review: merge |
| `Lastensuojeluliitto` | `lastensuojeluliitto` | 537 | review: merge |
| `Rata` | `rata` | 118 | review: merge |
| `on-line` | `online` | 199 | review: merge |
| `siveltimi` | `sivellin` | 42 | review: merge |
| `hiuksilli` | `hius` | 216 | review: merge |
| `lähdi` | `lähteä` | 230 | review: merge |
| `puolenykö` | `puoliyö` | 244 | review: merge |
| `eripuoli` | `puoli` | 234 | review: merge |
| `heikoi` | `heikko` | 223 | review: merge |
| `lv` | `lukuvuosi` | 293 | review: merge |
| `AIKANA` | `aikana` | 551 | review: merge |
| `Itä-Euroopa` | `Itä-Eurooppa` | 220 | review: merge |
| `Itä-Euroopka` | `Itä-Eurooppa` | 227 | review: merge |
| `RV` | `raskausviikko` | 237 | review: merge |
| `it` | `itse` | 62 | review: merge |
| `kanta-Hämela` | `Kanta-Häme` | 426 | review: merge |
| `Corona` | `korona` | 170 | review: merge |
| `Golfklubi` | `golfklubi` | 244 | review: merge |
| `internet-sivusto` | `internetsivusto` | 225 | review: merge |
| `tekniikk` | `tekniikka` | 166 | review: merge |
| `värikkäi` | `värikäs` | 193 | review: merge |
| `Helmikoristelu` | `helmikoristelu` | 91 | review: merge |
| `Meka` | `Mekka` | 109 | review: merge |
| `briljanttihiota` | `briljanttihiottu` | 217 | review: merge |
| `kiinteistöliitto` | `Kiinteistöliitto` | 227 | review: merge |
| `rakennerahastoohjelma` | `rakennerahasto-ohjelma` | 1,080 | review: merge |
| `TYÖSSÄoppia` | `työssäoppiminen` | 45 | review: merge |
| `Kaavoitus` | `kaavoitus` | 274 | review: merge |
| `VARSINAIS-suomi` | `Varsinais-Suomi` | 930 | review: merge |
| `TEHTÄVÄT` | `tehtävä` | 816 | review: merge |
| `jollek` | `jokin` | 607 | review: merge |
| `Urheilugaala` | `urheilugaala` | 728 | review: merge |
| `ITÄ-suomi` | `Itä-Suomi` | 663 | review: merge |
| `PALKKIO` | `palkkio` | 558 | review: merge |
| `HAAGA-HELIA` | `Haaga-Helia` | 555 | review: merge |
| `VASTAAVAT` | `vastaava` | 569 | review: merge |
| `molemminpuoli` | `molemminpuolinen` | 116 | review: merge |
| `etelä-Suomi` | `Etelä-Suomi` | 631 | review: merge |
| `POHJOIS-KARJALAN` | `Pohjois-Karjala` | 578 | review: merge |
| `VIRANOMAIStehtävä` | `viranomaistehtävä` | 601 | review: merge |
| `Televisio` | `televisio` | 582 | review: merge |
| `KESKUSTAN` | `keskusta` | 498 | review: merge |
| `Osaaminen` | `osaaminen` | 491 | review: merge |
| `TEKES` | `Tekes` | 462 | review: merge |
| `TUKEA` | `tukea` | 514 | review: merge |
| `ALLEKIRJOITUSpöytäkirja` | `allekirjoituspöytäkirja` | 463 | review: merge |
| `Haja-asutusalue` | `haja-asutusalue` | 435 | review: merge |
| `Mitta` | `mitta` | 383 | review: merge |
| `EU:N` | `EU` | 468 | review: merge |
| `POHJOIS-POHjana` | `Pohjois-Pohjanmaa` | 492 | review: merge |
| `Liikunta` | `liikunta` | 454 | review: merge |
| `KÄYTÖSTÄ` | `käyttö` | 434 | review: merge |
| `LUKIEN` | `lukien` | 439 | review: merge |
| `toivaka` | `Toivakka` | 215 | review: merge |
| `ETELÄ-POHjana` | `Etelä-Pohjanmaa` | 465 | review: merge |
| `Telefax` | `telefaksi` | 490 | review: merge |
| `VASTA` | `vasta` | 399 | review: merge |
| `KONSERNIN` | `konserni` | 453 | review: merge |
| `MML` | `Maanmittauslaitos` | 414 | review: merge |
| `Leikki` | `leikki` | 372 | review: merge |
| `Automaatio` | `automaatio` | 152 | review: merge |
| `Metallityöväki` | `metallityöväki` | 414 | review: merge |
| `oPINTO-OPAS` | `opinto-opas` | 335 | review: merge |
| `Hotelli` | `hotelli` | 384 | review: merge |
| `TV-lähetys` | `tv-lähetys` | 346 | review: merge |
| `ph` | `pH` | 39 | review: merge |
| `VAKUUTUStutkinto` | `vakuutustutkinto` | 298 | review: merge |
| `ETELÄ-SAVON` | `Etelä-Savo` | 395 | review: merge |
| `Kiinteistöpalvelu` | `kiinteistöpalvelu` | 354 | review: merge |
| `Kilpa-ajoneuvo` | `kilpa-ajoneuvo` | 344 | review: merge |
| `Maaseuturahasto` | `maaseuturahasto` | 387 | review: merge |
| `Juntta` | `juntti` | 98 | review: merge |
| `Asuinkerrostalo` | `asuinkerrostalo` | 436 | review: merge |
| `KAAKKOIS-suomi` | `Kaakkois-Suomi` | 389 | review: merge |
| `VUOTEEN` | `vuosi` | 395 | review: merge |
| `LAUSUNTOluonnos` | `lausuntoluonnos` | 432 | review: merge |
| `KUVAILULEHTI` | `kuvailulehti` | 354 | review: merge |
| `Kantapalvelu` | `Kanta-palvelu` | 312 | review: merge |
| `Kaava-alue` | `kaava-alue` | 332 | review: merge |
| `ASEMAKAAVAmerkintä` | `asemakaavamerkintä` | 400 | review: merge |
| `VRK` | `Väestörekisterikeskus` | 49 | review: merge |
| `Web-sivu` | `web-sivu` | 279 | review: merge |
| `ETELÄ-KARJALAN` | `Etelä-Karjala` | 374 | review: merge |
| `Jippii` | `jippii` | 342 | review: merge |
| `WiFi-verkko` | `wifi-verkko` | 260 | review: merge |
| `ARVIOINTIlomake` | `arviointilomake` | 346 | review: merge |
| `Kunta-ala` | `kunta-ala` | 308 | review: merge |
| `Osto-ilmoitus` | `osto-ilmoitus` | 316 | review: merge |
| `Uudeltamaa` | `Uusimaa` | 293 | review: merge |
| `Partiopiiri` | `partiopiiri` | 325 | review: merge |
| `IS:lle` | `Ilta-Sanomat` | 319 | review: merge |
| `TYÖTURVALLISUUSLIITE` | `työturvallisuusliite` | 352 | review: merge |
| `HUOLTO-OHJE` | `huolto-ohje` | 315 | review: merge |
| `ASENNUS` | `asennus` | 410 | review: merge |
| `TAPA` | `tapa` | 305 | review: merge |
| `TUTKINTOtilaisuus` | `tutkintotilaisuus` | 343 | review: merge |
| `YLEISelektroniikka` | `yleiselektroniikka` | 365 | review: merge |
| `jokioinen` | `Jokioinen` | 127 | review: merge |
| `TOIMEENTULOTUKIhakemus` | `toimeentulotukihakemus` | 317 | review: merge |
| `Energiatoimisto` | `energiatoimisto` | 414 | review: merge |
| `OSAAMINEN` | `osaaminen` | 385 | review: merge |
| `SEURAtiedote` | `seuratiedote` | 373 | review: merge |
| `Ylä-Savpo` | `Ylä-Savo` | 314 | review: merge |
| `RISKIENhallintasuunnitelma` | `riskienhallintasuunnitelma` | 497 | review: merge |
| `Vapaa-aikalautakunta` | `vapaa-aikalautakunta` | 209 | review: merge |
| `tj` | `toimitusjohtaja` | 285 | review: merge |
| `Sadetunnistaa` | `sadetunnistin` | 321 | review: merge |
| `VASTAANOTTOkeskus` | `vastaanottokeskus` | 343 | review: merge |
| `WWW` | `www` | 69 | review: merge |
| `Flander` | `Flanderi` | 231 | review: merge |
| `LASKUTUS` | `laskutus` | 127 | review: merge |
| `PERUSTEELLA` | `perusteella` | 350 | review: merge |
| `rahoitustoimi` | `rahoitustoiminta` | 319 | review: merge |
| `TALOUSsääntö` | `taloussääntö` | 424 | review: merge |
| `MIHIN` | `mikä` | 305 | review: merge |
| `RAKENNUSTAPAohje` | `rakennustapaohje` | 371 | review: merge |
| `Luoteis-venäjä` | `Luoteis-Venäjä` | 289 | review: merge |
| `PÄÄLLE` | `päälle` | 290 | review: merge |
| `kohde-etuusi` | `kohde-etuus` | 57 | review: merge |
| `E-lasku` | `e-lasku` | 153 | review: merge |
| `OVH` | `ohjevähittäishinta` | 110 | review: merge |
| `Markkina-analyysi` | `markkina-analyysi` | 374 | review: merge |
| `Tureng` | `Turenki` | 332 | review: merge |
| `Yli-insinööri` | `yli-insinööri` | 345 | review: merge |
| `Ilta-sanoma` | `Ilta-Sanomat` | 279 | review: merge |
| `MTV:lle` | `MTV` | 288 | review: merge |
| `RANTAyleiskaava` | `rantayleiskaava` | 424 | review: merge |
| `TARKASTUSsääntö` | `tarkastussääntö` | 327 | review: merge |
| `Kareli` | `Karelia` | 293 | review: merge |
| `hampainen` | `hammas` | 205 | review: merge |
| `Oulujoen` | `Oulujoki` | 278 | review: merge |
| `opitti` | `oppia` | 257 | review: merge |
| `Kokousnumero` | `kokousnumero` | 274 | review: merge |
| `TOIMINTA` | `toiminta` | 360 | review: merge |
| `Tiedeakatemia` | `tiedeakatemia` | 214 | review: merge |
| `aikuise` | `aikuinen` | 234 | review: merge |
| `ICTpalvelu` | `ICT-palvelu` | 266 | review: merge |
| `DVD-asema` | `dvd-asema` | 215 | review: merge |
| `KESKI-POHjana` | `Keski-Pohjanmaa` | 355 | review: merge |
| `Kausisäilytyspaikka` | `kausisäilytyspaikka` | 316 | review: merge |
| `MAKSUTAKSA` | `maksutaksa` | 247 | review: merge |
| `Toiminta-alue` | `toiminta-alue` | 284 | review: merge |
| `KUNTAstrategia` | `kuntastrategia` | 355 | review: merge |
| `intrane` | `intranet` | 247 | review: merge |
| `muistitiku` | `muistitikku` | 133 | review: merge |
| `Insinööritiede` | `insinööritiede` | 233 | review: merge |
| `Oy:lle` | `osakeyhtiö` | 268 | review: merge |
| `Sedan` | `sedan` | 212 | review: merge |
| `HENKILÖSTÖraportti` | `henkilöstöraportti` | 287 | review: merge |
| `Päälle` | `päälle` | 237 | review: merge |
| `ytime` | `ydin` | 291 | review: merge |
| `Burgund` | `Burgundi` | 196 | review: merge |
| `varausvahvistukse` | `varausvahvistus` | 260 | review: merge |
| `VAATIMUSTENMUKAISUUSilmoitus` | `vaatimustenmukaisuusilmoitus` | 492 | review: merge |
| `Luistonestojärjestelmä` | `luistonestojärjestelmä` | 229 | review: merge |
| `Matemaattis-luonnontieteellinen` | `matemaattis-luonnontieteellinen` | 186 | review: merge |
| `POHJOIS-SAVON` | `Pohjois-Savo` | 321 | review: merge |
| `TURVALLISUUSsuunnitelma` | `turvallisuussuunnitelma` | 315 | review: merge |
| `WLAN-verkko` | `wlan-verkko` | 229 | review: merge |
| `merkintäaik` | `merkintäaika` | 425 | review: merge |
| `hinta-laatu` | `hinta-laatusuhde` | 247 | review: merge |
| `yritysneuvo` | `yritysneuvoja` | 265 | review: merge |
| `KAUNISPÄÄN` | `Kaunispää` | 299 | review: merge |
| `TUO` | `tuo` | 236 | review: merge |
| `VAU` | `vau` | 63 | review: merge |
| `nimety` | `nimetä` | 210 | review: merge |
| `saamii` | `saada` | 237 | review: merge |
| `Ensitreffit` | `ensitreffit` | 236 | review: merge |
| `Lastenklinikka` | `lastenklinikka` | 286 | review: merge |
| `Opinto-ohjaaja` | `opinto-ohjaaja` | 422 | review: merge |
| `Urheiluliitto` | `urheiluliitto` | 248 | review: merge |
| `Verkko-opetus` | `verkko-opetus` | 193 | review: merge |
| `Projektisuunnittelija` | `projektisuunnittelija` | 327 | review: merge |
| `työnkulu` | `työnkulku` | 530 | review: merge |
| `LUO` | `luoda` | 281 | review: merge |
| `internet-palvelu` | `internetpalvelu` | 235 | review: merge |
| `järjestettävinen` | `järjestää` | 223 | review: merge |
| `Kolmiportainen` | `kolmiportainen` | 286 | review: merge |
| `LYHYT` | `lyhyt` | 306 | review: merge |
| `Oy:ksi` | `osakeyhtiö` | 258 | review: merge |
| `Pohjois-Lap` | `Pohjois-Lappi` | 70 | review: merge |
| `Rahastoyhtiö` | `rahastoyhtiö` | 271 | review: merge |
| `SUURIN` | `suuri` | 263 | review: merge |
| `VOI` | `voida` | 259 | review: merge |
| `Yhteenvetoraportti` | `yhteenvetoraportti` | 320 | review: merge |
| `KOTKA` | `kotka` | 306 | review: merge |
| `Levyyhtiö` | `levy-yhtiö` | 99 | review: merge |
| `Metsäenergia` | `metsäenergia` | 279 | review: merge |
| `RAHOITUSOSA` | `rahoitusosa` | 309 | review: merge |
| `Etelä-kiina` | `Etelä-Kiina` | 230 | review: merge |
| `amk-tutkinto` | `AMK-tutkinto` | 246 | review: merge |
| `pakkausmerkinnöi` | `pakkausmerkintä` | 94 | review: merge |
| `soittime` | `soitin` | 61 | review: merge |
| `Oscar-palkita` | `Oscar-palkittu` | 208 | review: merge |
| `kahteentoinen` | `kaksitoista` | 210 | review: merge |
| `täydenkuu` | `täysikuu` | 206 | review: merge |
| `vuotiais` | `vuotias` | 225 | review: merge |
| `Etelä-Suomeen` | `Etelä-Suomi` | 222 | review: merge |
| `PC-tietokone` | `pc-tietokone` | 154 | review: merge |
| `kotikonste` | `kotikonsti` | 234 | review: merge |
| `Piha-alue` | `piha-alue` | 180 | review: merge |
| `kommente` | `kommentti` | 124 | review: merge |
| `lämmöntalteenoto` | `lämmöntalteenotto` | 135 | review: merge |
| `näkymättömi` | `näkymättömissä` | 218 | review: merge |
| `pelloi` | `pelto` | 208 | review: merge |
| `KESKUSTA` | `Keskusta` | 297 | review: merge |
| `jämti` | `Jämi` | 227 | review: merge |
| `liuottin` | `liuotin` | 188 | review: merge |
| `Diakonissalaitos` | `diakonissalaitos` | 227 | review: merge |
| `Länsi-Euroopan` | `Länsi-Eurooppa` | 217 | review: merge |
| `kahteenkymmenen` | `kaksikymmentä` | 209 | review: merge |
| `työntekijöi` | `työntekijä` | 210 | review: merge |
| `Kanta-asiakas` | `kanta-asiakas` | 206 | review: merge |
| `VARAA` | `varata` | 215 | review: merge |
| `aika-ajoissa` | `aika-ajo` | 54 | review: merge |
| `vaihtelevuusi` | `vaihtelevuus` | 39 | review: merge |
| `valokuvaalbumi` | `valokuva-albumi` | 187 | review: merge |
| `ELÄMÄÄN` | `elämä` | 284 | review: merge |
| `Pientalorakentaa` | `pientalorakentaminen` | 265 | review: merge |
| `tukikelpoisuusi` | `tukikelpoisuus` | 218 | review: merge |
| `CD:llä` | `cd` | 231 | review: merge |
| `Muisti` | `muisti` | 233 | review: merge |
| `TULEVAT` | `tulla` | 300 | review: merge |
| `kevyenliikenne` | `liikenne` | 211 | review: merge |
| `sydäm` | `sydän` | 158 | review: merge |
| `C-vitamiin` | `C-vitamiini` | 211 | review: merge |
| `Tshekki` | `Tšekki` | 225 | review: merge |
| `Vapaa-ajallaan` | `vapaa-aika` | 197 | review: merge |
| `EU-ma` | `EU-maa` | 207 | review: merge |
| `IT-osasto` | `it-osasto` | 186 | review: merge |
| `Tilapalvelu` | `tilapalvelu` | 257 | review: merge |
| `kaunei` | `kaunis` | 88 | review: merge |
| `mäkihypy` | `mäkihyppy` | 64 | review: merge |
| `ominaispiirte` | `ominaispiirre` | 106 | review: merge |
| `puhtaisi` | `puhdas` | 197 | review: merge |
| `tapetu` | `tappaa` | 208 | review: merge |
| `Biotekniikka` | `biotekniikka` | 39 | review: merge |
| `Jää` | `jää` | 162 | review: merge |
| `Pohjois-saksa` | `Pohjois-Saksa` | 200 | review: merge |
| `merke` | `merkki` | 190 | review: merge |
| `pienimmäs` | `pieni` | 175 | review: merge |
| `D-vitamiin` | `D-vitamiini` | 210 | review: merge |
| `housuu` | `housut` | 212 | review: merge |
| `kellek` | `kukaan` | 207 | review: merge |
| `käyvi` | `käypä` | 216 | review: merge |
| `lieneek` | `olla` | 210 | review: merge |
| `oma-aloite` | `oma-aloitteinen` | 168 | review: merge |
| `DNA-testi` | `dna-testi` | 204 | review: merge |
| `KUNTAtiedote` | `kuntatiedote` | 288 | review: merge |
| `LOUNAIS-HÄMEEN` | `Lounais-Häme` | 309 | review: merge |
| `Rakennuskohde` | `rakennuskohde` | 299 | review: merge |
| `Scrum` | `scrum` | 225 | review: merge |
| `Vehm` | `Vehmaa` | 271 | review: merge |
| `it-ata` | `it-ala` | 212 | review: merge |
| `kaupunge` | `kaupunki` | 189 | review: merge |
| `lyhyinen` | `lyhyt` | 191 | review: merge |
| `maale` | `maali` | 203 | review: merge |
| `varpai` | `varvas` | 169 | review: merge |
| `E-P` | `Etelä-Pohjanmaa` | 269 | review: merge |
| `Opinto-opas` | `opinto-opas` | 237 | review: merge |
| `kolumbi` | `Kolumbia` | 53 | review: merge |
| `rock-yhtye` | `rockyhtye` | 196 | review: merge |
| `saanei` | `saada` | 205 | review: merge |
| `valitsemalli` | `valita` | 194 | review: merge |
| `PERHEmessut` | `perhemessut` | 278 | review: merge |
| `aiotu` | `aikoa` | 230 | review: merge |
| `DVD:t` | `dvd` | 159 | review: merge |
| `Glitter` | `glitter` | 178 | review: merge |
| `MUUTOKSENhakukielto` | `muutoksenhakukielto` | 256 | review: merge |
| `Mokkula` | `mokkula` | 286 | review: merge |
| `OSAKASsopimus` | `osakassopimus` | 279 | review: merge |
| `Youtube-kanava` | `YouTube-kanava` | 255 | review: merge |
| `puhtainen` | `puhdas` | 187 | review: merge |
| `tiedonsiirro` | `tiedonsiirto` | 50 | review: merge |
| `Alueosasto` | `alueosasto` | 311 | review: merge |
| `Banner` | `banneri` | 164 | review: merge |
| `Energiaosasto` | `energiaosasto` | 271 | review: merge |
| `Pyynik` | `Pyynikki` | 201 | review: merge |
| `elastaan` | `elastaani` | 160 | review: merge |
| `kisoi` | `kisa` | 203 | review: merge |
| `mallie` | `malli` | 187 | review: merge |
| `mh` | `makuuhuone` | 181 | review: merge |
| `tietoa:hotelli` | `tieto` | 236 | review: merge |
| `Ala-aste` | `ala-aste` | 216 | review: merge |
| `Johtamiskorkeakoulu` | `johtamiskorkeakoulu` | 260 | review: merge |
| `QR` | `QR-koodi` | 208 | review: merge |
| `SOPIJAosapuoli` | `sopijaosapuoli` | 294 | review: merge |
| `Uuteen-Seelanti` | `Uusi-Seelanti` | 193 | review: merge |
| `Animointi` | `animointi` | 103 | review: merge |
| `Hobitti` | `hobitti` | 184 | review: merge |
| `KESTÄVÄN` | `kestävä` | 285 | review: merge |
| `Kameraseura` | `kameraseura` | 253 | review: merge |
| `Keski-Euroopas` | `Keski-Eurooppa` | 215 | review: merge |
| `pikkari` | `pikkarit` | 199 | review: merge |
| `poii` | `poika` | 134 | review: merge |
| `vanhaankaupunki` | `vanhakaupunki` | 164 | review: merge |
| `Asunto-osakeyhtiö` | `asunto-osakeyhtiö` | 258 | review: merge |
| `HENKILÖSTÖ` | `henkilöstö` | 278 | review: merge |
| `Habanero` | `habanero` | 190 | review: merge |
| `Ravintolapalvelu` | `ravintolapalvelu` | 276 | review: merge |
| `Saunaseura` | `saunaseura` | 255 | review: merge |
| `Summa` | `summa` | 217 | review: merge |
| `amiknen` | `amis` | 199 | review: merge |
| `käynei` | `käydä` | 199 | review: merge |
| `tV` | `tv` | 178 | review: merge |
| `vancouveri` | `Vancouver` | 179 | review: merge |
| `ylängö` | `ylänkö` | 191 | review: merge |
| `ASIAKASpalaute` | `asiakaspalaute` | 260 | review: merge |
| `Kauko-ohjata` | `kauko-ohjata` | 200 | review: merge |
| `Kokemäenjoi` | `Kokemäenjoki` | 212 | review: merge |
| `Luistonesto` | `luistonesto` | 230 | review: merge |
| `Riesling` | `riesling` | 195 | review: merge |
| `asente` | `asenne` | 58 | review: merge |
| `asiakkaits` | `asiakas` | 192 | review: merge |
| `golf-kenttä` | `golfkenttä` | 206 | review: merge |
| `grillatu` | `grillata` | 58 | review: merge |
| `herki` | `herkkä` | 187 | review: merge |
| `kartoi` | `kartta` | 194 | review: merge |
| `Ajouralaite` | `ajouralaite` | 111 | review: merge |
| `Etelä-Amerikas` | `Etelä-Amerikka` | 196 | review: merge |
| `Ropo` | `ropo` | 223 | review: merge |
| `Volley` | `volley` | 206 | review: merge |
| `ltk` | `lautakunta` | 235 | review: merge |
| `maksullisuusi` | `maksullisuus` | 127 | review: merge |
| `nukuln` | `nukkua` | 190 | review: merge |
| `Kotkan-Hamina` | `Kotka-Hamina` | 257 | review: merge |
| `Linja-autoasema` | `linja-autoasema` | 126 | review: merge |
| `POHJOIS-suomi` | `Pohjois-Suomi` | 319 | review: merge |
| `Peruspalvelukuntayhtymä` | `peruspalvelukuntayhtymä` | 249 | review: merge |
| `Projektinhallinta` | `projektinhallinta` | 215 | review: merge |
| `YHTÄ` | `yhtä` | 215 | review: merge |
| `pohjois-Pohjanma` | `Pohjois-Pohjanmaa` | 201 | review: merge |
| `syvän` | `syvä` | 195 | review: merge |
| `säädtyi` | `säätää` | 192 | review: merge |
| `JÄTEHUOLTOmääräys` | `jätehuoltomääräys` | 278 | review: merge |
| `Kambodza` | `Kambodža` | 181 | review: merge |
| `Olympia` | `olympialaiset` | 163 | review: merge |
| `TARKASTUS` | `tarkastus` | 256 | review: merge |
| `TV:ssä` | `tv` | 181 | review: merge |
| `Taekwon-Do` | `taekwondo` | 242 | review: merge |
| `Ylä-Savon` | `Ylä-Savo` | 209 | review: merge |
| `vetimi` | `vedin` | 210 | review: merge |
| `ANONYMISOITU` | `anonymisoida` | 287 | review: merge |
| `Isoon-Britannia` | `Iso-Britannia` | 185 | review: merge |
| `Kaksoset` | `kaksonen` | 182 | review: merge |
| `Syrian` | `Syyria` | 181 | review: merge |
| `ehkäiseväs` | `ehkäisevä` | 242 | review: merge |
| `kaupoi` | `kauppa` | 203 | review: merge |
| `noussus` | `nousta` | 204 | review: merge |
| `näytölli` | `näyttö` | 135 | review: merge |
| `Chardonnay` | `chardonnay` | 205 | review: merge |
| `Kilpailunjohtaja` | `kilpailunjohtaja` | 293 | review: merge |
| `Liiketoiminta-alue` | `liiketoiminta-alue` | 222 | review: merge |
| `Uusyrityskeskus` | `uusyrityskeskus` | 259 | review: merge |
| `kilpailukyvy` | `kilpailukyky` | 209 | review: merge |
| `suorittimi` | `suoritin` | 188 | review: merge |
| `tableti` | `tabletti` | 92 | review: merge |
| `tilaam` | `tilata` | 116 | review: merge |
| `valmistetuki` | `valmistaa` | 171 | review: merge |
| `Calabr` | `Calabria` | 94 | review: merge |
| `Vaihto-omaisuus` | `vaihto-omaisuus` | 156 | review: merge |
| `Vegaaniruokavaihtoehto` | `vegaaniruokavaihtoehto` | 96 | review: merge |
| `muillek` | `muu` | 190 | review: merge |
| `HENKILÖSTÖtilinpäätös` | `henkilöstötilinpäätös` | 233 | review: merge |
| `Koti` | `koti` | 217 | review: merge |
| `jäsente` | `jäsen` | 183 | review: merge |
| `määriteltävi` | `määritellä` | 203 | review: merge |
| `ravinno` | `ravinto` | 199 | review: merge |
| `virheiti` | `virhe` | 104 | review: merge |
| `yllättäv` | `yllättävä` | 197 | review: merge |
| `äideinen` | `äiti` | 193 | review: merge |
| `Aah` | `aah` | 183 | review: merge |
| `Emmypalkinto` | `Emmy-palkinto` | 183 | review: merge |
| `Internet-käyttäjä` | `internet-käyttäjä` | 217 | review: merge |
| `Kaytetty` | `käyttää` | 99 | review: merge |
| `Korva` | `korva` | 225 | review: merge |
| `MAKSAA` | `maksaa` | 199 | review: merge |
| `OPTIO-oikeus` | `optio-oikeus` | 284 | review: merge |
| `PYHÄNNÄN` | `Pyhäntä` | 274 | review: merge |
| `Vieras-WC` | `vieras-wc` | 93 | review: merge |
| `etpä` | `ei` | 187 | review: merge |
| `tallente` | `tallenne` | 178 | review: merge |
| `Kandidaattiohjelma` | `kandidaattiohjelma` | 123 | review: merge |
| `Manner-Euroopa` | `Manner-Eurooppa` | 187 | review: merge |
| `Päästöluokka` | `päästöluokka` | 98 | review: merge |
| `laitteell` | `laite` | 150 | review: merge |
| `Autotalo` | `autotalo` | 68 | review: merge |
| `Kupitta` | `Kupittaa` | 190 | review: merge |
| `Manner-kiina` | `Manner-Kiina` | 179 | review: merge |
| `Metsätilastollinen` | `metsätilastollinen` | 257 | review: merge |
| `Pima-puuvilla` | `pima-puuvilla` | 94 | review: merge |
| `SUN` | `sinä` | 188 | review: merge |
| `TEHTÄVÄN` | `tehtävä` | 265 | review: merge |
| `dreste` | `Dresden` | 66 | review: merge |
| `mielipitei` | `mielipide` | 190 | review: merge |
| `viimehetki` | `hetki` | 173 | review: merge |
| `ENTER-näppäin` | `enter-näppäin` | 155 | review: merge |
| `beta-versio` | `betaversio` | 174 | review: merge |
| `kohtapuoli` | `kohtapuoliin` | 59 | review: merge |
| `käsirauto` | `käsiraudat` | 91 | review: merge |
| `sivuilli` | `sivu` | 183 | review: merge |
| `älykkäi` | `älykäs` | 149 | review: merge |
| `LÄHDE` | `lähde` | 218 | review: merge |
| `UM` | `ulkoministeriö` | 190 | review: merge |
| `Web-sovellus` | `web-sovellus` | 225 | review: merge |
| `avaamatto` | `avaamaton` | 154 | review: merge |
| `johtin` | `johdin` | 180 | review: merge |
| `millasi` | `millainen` | 43 | review: merge |
| `raikkausi` | `raikkaus` | 199 | review: merge |
| `vehkei` | `vehje` | 176 | review: merge |
| `Etupaino` | `etupaino` | 101 | review: merge |
| `Jyväprosessori` | `jyväprosessori` | 113 | review: merge |
| `Lomahuoneisto` | `lomahuoneisto` | 100 | review: merge |
| `Pohjois-italia` | `Pohjois-Italia` | 178 | review: merge |
| `Punajuuri` | `punajuuri` | 153 | review: merge |
| `Valtatie` | `valtatie` | 224 | review: merge |
| `Varasto` | `varasto` | 218 | review: merge |
| `pÄIJÄT-HÄMEEN` | `Päijät-Häme` | 239 | review: merge |
| `taulu-TV` | `taulu-tv` | 122 | review: merge |
| `tekijö` | `tekijä` | 173 | review: merge |
| `tuottie` | `tuote` | 170 | review: merge |
| `wok` | `wokki` | 681 | review: merge |
| `Chakra` | `chakra` | 116 | review: merge |
| `Linja-auto` | `linja-auto` | 193 | review: merge |
| `Offshore` | `offshore` | 187 | review: merge |
| `VANHEMMAT` | `vanhempi` | 236 | review: merge |
| `päästötö` | `päästötön` | 222 | review: merge |
| `Cosplay` | `cosplay` | 126 | review: merge |
| `Helpdesk` | `helpdesk` | 216 | review: merge |
| `Ilma-vesilämpöpumppu` | `ilma-vesilämpöpumppu` | 196 | review: merge |
| `Pk-yritys` | `pk-yritys` | 217 | review: merge |
| `RNA` | `rna` | 62 | review: merge |
| `VANHEMMAN` | `vanhempi` | 228 | review: merge |
| `couscous` | `kuskus` | 304 | review: merge |
| `konserti` | `konsertti` | 183 | review: merge |
| `rankingi` | `ranking` | 526 | review: merge |
| `ETELÄ-suomi` | `Etelä-Suomi` | 261 | review: merge |
| `Grammypalkinto` | `Grammy-palkinto` | 186 | review: merge |
| `Huippu-urheilu` | `huippu-urheilu` | 133 | review: merge |
| `USKO` | `usko` | 219 | review: merge |
| `Yhdyskuntatekniikka` | `yhdyskuntatekniikka` | 187 | review: merge |
| `kavereilli` | `kaveri` | 150 | review: merge |
| `Coupe` | `coupé` | 182 | review: merge |
| `Deluxe-huoneisto` | `deluxe-huoneisto` | 94 | review: merge |
| `METSÄTILASTOtiedote` | `metsätilastotiedote` | 251 | review: merge |
| `NHL:ä` | `NHL` | 188 | review: merge |
| `Nordrhein-Westfale` | `Nordrhein-Westfalen` | 98 | review: merge |
| `PROSESSIkuvaus` | `prosessikuvaus` | 240 | review: merge |
| `Shanno` | `Shannon` | 124 | review: merge |
| `Yksikönjohtaja` | `yksikönjohtaja` | 256 | review: merge |
| `kunnia-anen` | `kunnia-asia` | 180 | review: merge |
| `rannoi` | `ranta` | 168 | review: merge |
| `Catalonia` | `Katalonia` | 105 | review: merge |
| `Järvi-Pohjana` | `Järvi-Pohjanmaa` | 220 | review: merge |
| `KAAVOITUSkatsaus` | `kaavoituskatsaus` | 271 | review: merge |
| `Tarkki` | `tarkka` | 169 | review: merge |
| `Vantaanjoe` | `Vantaanjoki` | 184 | review: merge |
| `esi-isi` | `esi-isä` | 171 | review: merge |
| `heips` | `hei` | 185 | review: merge |
| `keski-Suomi` | `Keski-Suomi` | 201 | review: merge |
| `kuntutusryhmä` | `kuntoutusryhmä` | 233 | review: merge |
| `luonte` | `luonne` | 48 | review: merge |
| `menkko` | `menkat` | 177 | review: merge |
| `uudehkko` | `uudehko` | 183 | review: merge |
| `Kuutio` | `kuutio` | 160 | review: merge |
| `Luonto` | `luonto` | 208 | review: merge |
| `Vm` | `vuosimalli` | 44 | review: merge |
| `osaamattomuusi` | `osaamattomuus` | 75 | review: merge |
| `pöydki` | `pöytä` | 180 | review: merge |
| `viitisentoinen` | `viitisentoista` | 184 | review: merge |
| `ENNAKKOmarkkinointi` | `ennakkomarkkinointi` | 241 | review: merge |
| `Haaga-Heli` | `Haaga-Helia` | 171 | review: merge |
| `Lähiruoka` | `lähiruoka` | 57 | review: merge |
| `Lämpö` | `lämpö` | 154 | review: merge |
| `N-liitto` | `Neuvostoliitto` | 85 | review: merge |
| `Olkaimeton` | `olkaimeton` | 102 | review: merge |
| `Pankkibarometri` | `pankkibarometri` | 239 | review: merge |
| `Pohjoisranta` | `pohjoisranta` | 194 | review: merge |
| `Sitruunainen` | `sitruunainen` | 176 | review: merge |
| `Ulkoterassi` | `ulkoterassi` | 90 | review: merge |
| `äidei` | `äiti` | 178 | review: merge |
| `ALV:a` | `alv` | 106 | review: merge |
| `Hemmo` | `hemmo` | 196 | review: merge |
| `Hydrostaattinen` | `hydrostaattinen` | 96 | review: merge |
| `Länsi-Balkani` | `Länsi-Balkan` | 149 | review: merge |
| `Länsi-Uudellamaa` | `Länsi-Uusimaa` | 175 | review: merge |
| `Mörö` | `mörkö` | 107 | review: merge |
| `Rahamuseo` | `rahamuseo` | 252 | review: merge |
| `Roadshow` | `roadshow` | 251 | review: merge |
| `VANHUSneuvosto` | `vanhusneuvosto` | 276 | review: merge |
| `brexi` | `brexit` | 220 | review: merge |
| `internet-selain` | `internetselain` | 233 | review: merge |
| `kärji` | `kärki` | 132 | review: merge |
| `oppai` | `opas` | 181 | review: merge |
| `rock-musiikki` | `rockmusiikki` | 184 | review: merge |
| `CD-ROM` | `cd-rom` | 156 | review: merge |
| `Hebroni` | `Hebron` | 153 | review: merge |
| `Julkisala` | `julkisala` | 263 | review: merge |
| `Kotiranta` | `kotiranta` | 222 | review: merge |
| `Padel` | `padel` | 173 | review: merge |
| `Perusturvakuntayhtymä` | `perusturvakuntayhtymä` | 267 | review: merge |
| `TUL:N` | `TUL` | 268 | review: merge |
| `Tiedtustilaisuus` | `tiedotustilaisuus` | 216 | review: merge |
| `Vapaanosto` | `vapaanosto` | 96 | review: merge |
| `alkutekijöi` | `alkutekijä` | 137 | review: merge |
| `mozzarell` | `mozzarella` | 182 | review: merge |
| `musta-valkoinen` | `mustavalkoinen` | 162 | review: merge |
| `raitie` | `raide` | 175 | review: merge |
| `Deit` | `deitti` | 95 | review: merge |
| `Hiihtoseura` | `hiihtoseura` | 210 | review: merge |
| `RoadShow` | `roadshow` | 232 | review: merge |
| `Serum` | `seerumi` | 159 | review: merge |
| `Sochi` | `Sotši` | 75 | review: merge |
| `VOIMAAN` | `voima` | 197 | review: merge |
| `YHTEYDESSÄ` | `yhteydessä` | 259 | review: merge |
| `liittime` | `liitin` | 133 | review: merge |
| `määriteltäinen` | `määritellä` | 190 | review: merge |
| `speutumisvalmennuskurssi` | `sopeutumisvalmennuskurssi` | 224 | review: merge |
| `yhdistettäv` | `yhdistää` | 162 | review: merge |
| `Aamu-tv` | `aamu-tv` | 182 | review: merge |
| `Asiantuntijalääkäri` | `asiantuntijalääkäri` | 217 | review: merge |
| `KU` | `kun` | 182 | review: merge |
| `OMAKOTIyhdistys` | `omakotiyhdistys` | 233 | review: merge |
| `Suomalais-ugrilainen` | `suomalais-ugrilainen` | 137 | review: merge |
| `Tuote-esite` | `tuote-esite` | 166 | review: merge |
| `chill` | `chili` | 321 | review: merge |
| `heikoimpi` | `heikko` | 155 | review: merge |
| `kevyinen` | `kevyt` | 150 | review: merge |
| `merkkijoto` | `merkkijono` | 154 | review: merge |
| `nisäkkäi` | `nisäkäs` | 174 | review: merge |
| `puolenväli` | `puoliväli` | 173 | review: merge |
| `reflu` | `refluksi` | 184 | review: merge |
| `saatavi` | `saada` | 588 | review: merge |
| `verkko-oppia` | `verkko-oppiminen` | 162 | review: merge |
| `Bioenergia-ala` | `bioenergia-ala` | 216 | review: merge |
| `Eläkevakuutusyhtiö` | `eläkevakuutusyhtiö` | 204 | review: merge |
| `NATO-jäsenyys` | `Nato-jäsenyys` | 171 | review: merge |
| `futsali` | `futsal` | 181 | review: merge |
| `lukemi` | `lukea` | 110 | review: merge |
| `tappelte` | `tapella` | 170 | review: merge |
| `toiveid` | `toive` | 182 | review: merge |
| `Cocktail-mekko` | `cocktailmekko` | 92 | review: merge |
| `KAAVA-alue` | `kaava-alue` | 251 | review: merge |
| `KAMPANJAkuvaus` | `kampanjakuvaus` | 238 | review: merge |
| `KOE` | `koe` | 243 | review: merge |
| `Näytteenotto` | `näytteenotto` | 206 | review: merge |
| `PK-seutu` | `pääkaupunkiseutu` | 172 | review: merge |
| `Sivistys` | `sivistys` | 242 | review: merge |
| `TESTAUSseloste` | `testausseloste` | 235 | review: merge |
| `hypos` | `hypoksia` | 175 | review: merge |
| `langoi` | `lanka` | 165 | review: merge |
| `papei` | `pappi` | 155 | review: merge |
| `puoleentoinen` | `puolitoista` | 171 | review: merge |
| `tyydyttynys` | `tyydyttynyt` | 163 | review: merge |
| `Osa-aikainen` | `osa-aikainen` | 148 | review: merge |
| `Räiskintäpeli` | `räiskintäpeli` | 81 | review: merge |
| `boti` | `botti` | 159 | review: merge |
| `kerrotu` | `kertoa` | 283 | review: merge |
| `käsikäsi` | `käsi` | 169 | review: merge |
| `vange` | `vanki` | 175 | review: merge |
| `Cabernet` | `cabernet` | 174 | review: merge |
| `Duned` | `Dunedin` | 60 | review: merge |
| `Energiatekniikka` | `energiatekniikka` | 213 | review: merge |
| `Polka` | `polka` | 92 | review: merge |
| `Xeno` | `xenon` | 169 | review: merge |
| `kykladi` | `Kykladit` | 103 | review: merge |
| `segmenti` | `segmentti` | 66 | review: merge |
| `vuoratu` | `vuorata` | 164 | review: merge |
| `KESÄtyöntekijä` | `kesätyöntekijä` | 236 | review: merge |
| `Kaivanto` | `kaivanto` | 216 | review: merge |
| `Kehopaino` | `kehopaino` | 49 | review: merge |
| `Laatimispäivämäärä` | `laatimispäivämäärä` | 218 | review: merge |
| `Merimuseo` | `merimuseo` | 177 | review: merge |
| `Naistenklinikka` | `naistenklinikka` | 193 | review: merge |
| `Pohjois-Afrik` | `Pohjois-Afrikka` | 166 | review: merge |
| `Vapaa-aja` | `vapaa-aika` | 176 | review: merge |
| `Vasta-aine` | `vasta-aine` | 157 | review: merge |
| `itsellenikki` | `itse` | 165 | review: merge |
| `la` | `lauantai` | 21,625 | review: merge |
| `jalisätieto` | `lisätieto` | 12,180 | review: merge |
| `ka` | `kun` | 11,961 | review: merge |
| `kela` | `Kela` | 6,610 | review: merge |
| `luti` | `lukea` | 4,731 | review: merge |
| `onlisätieto` | `olla` | 4,412 | review: merge |
| `lati` | `laki` | 3,178 | review: merge |
| `miss` | `missi` | 3,117 | review: merge |
| `mon` | `moni` | 2,117 | review: merge |
| `koro` | `korko` | 1,897 | review: merge |
| `poker` | `pokeri` | 1,771 | review: merge |
| `nata` | `Nato` | 1,727 | review: merge |
| `satakunta` | `Satakunta` | 1,670 | review: merge |
| `kuta` | `kuin` | 1,606 | review: merge |
| `purse` | `purra` | 1,550 | review: merge |
| `ilmata` | `Ilmestyskirja` | 1,525 | review: merge |
| `RANTA-asemakaava` | `ranta-asemakaava` | 1,510 | review: merge |
| `sekka` | `sekunti` | 1,458 | review: merge |
| `sound` | `soundi` | 1,338 | review: merge |
| `tailisätieto` | `lisätieto` | 1,292 | review: merge |
| `pohjois` | `pohjoinen` | 1,284 | review: merge |
| `burger` | `burgeri` | 1,262 | review: merge |
| `komi` | `komea` | 1,179 | review: merge |
| `America` | `Amerikka` | 1,142 | review: merge |
| `renkainen` | `rengas` | 1,133 | review: merge |
| `zombie` | `zombi` | 1,127 | review: merge |
| `pisi` | `pitkä` | 1,125 | review: merge |
| `mix` | `miksi` | 1,120 | review: merge |
| `studia` | `studio` | 1,077 | review: merge |
| `non` | `no` | 1,071 | review: merge |
| `maki` | `makea` | 1,057 | review: merge |
| `tile` | `tili` | 1,039 | review: merge |
| `yleistiedot` | `yleistieto` | 1,015 | review: merge |
| `ovatlisätieto` | `olla` | 1,013 | review: merge |
| `nuti` | `noin` | 1,009 | review: merge |
| `tarpeinen` | `tarve` | 1,007 | review: merge |
| `näpy` | `näky` | 1,001 | review: merge |
| `khall` | `kaupunginhallitus` | 960 | review: merge |
| `ettälisätieto` | `lisätieto` | 959 | review: merge |
| `president` | `presidentti` | 954 | review: merge |
| `pub` | `pubi` | 938 | review: merge |
| `sorry` | `sori` | 936 | review: merge |
| `taideyliopisto` | `Taideyliopisto` | 901 | review: merge |
| `puhalin` | `puhallin` | 890 | review: merge |
| `rally` | `ralli` | 880 | review: merge |
| `kolmansi` | `kolmas` | 878 | review: merge |
| `annettavi` | `antaa` | 869 | review: merge |
| `luokki` | `luokka` | 867 | review: merge |
| `haus` | `haku` | 847 | review: merge |
| `cover` | `coveri` | 829 | review: merge |
| `krimi` | `Krim` | 814 | review: merge |
| `mitälisätieto` | `mikä` | 796 | review: merge |
| `Megan` | `mega` | 795 | review: merge |
| `jokalisätieto` | `joka` | 785 | review: merge |
| `vuodenlisätieto` | `vuosi` | 767 | review: merge |
| `bird` | `birdie` | 760 | review: merge |
| `kokouksenlisätieto` | `lisätieto` | 743 | review: merge |
| `trend` | `trendi` | 728 | review: merge |
| `mani` | `mania` | 727 | review: merge |
| `tikas` | `tikkaat` | 720 | review: merge |
| `Jumala` | `jumala` | 713 | review: merge |
| `sauvoa` | `Sauvo` | 712 | review: merge |
| `rela` | `relata` | 709 | review: merge |
| `wow` | `vau` | 708 | review: merge |
| `meet` | `mennä` | 707 | review: merge |
| `kaupunginlisätieto` | `kaupunki` | 679 | review: merge |
| `kertaheitto` | `kertaheitolla` | 679 | review: merge |
| `varapuheenjohtajalisätieto` | `lisätieto` | 654 | review: merge |
| `eilisätieto` | `ei` | 653 | review: merge |
| `mitenlisätieto` | `miten` | 646 | review: merge |
| `mukaanlisätieto` | `mukaan` | 639 | review: merge |
| `Helsinginlisätieto` | `Helsinki` | 634 | review: merge |
| `kehittäminenlisätieto` | `kehittää` | 634 | review: merge |
| `hybrid` | `hybridi` | 623 | review: merge |
| `hula` | `huisin` | 622 | review: merge |
| `blog` | `blogi` | 620 | review: merge |
| `senlisätieto` | `lisätieto` | 620 | review: merge |
| `kaikkilisätieto` | `lisätieto` | 614 | review: merge |
| `tarkoituslisätieto` | `tarkoitus` | 608 | review: merge |
| `myöslisätieto` | `myös` | 606 | review: merge |
| `Riittävä` | `riittävä` | 601 | review: merge |
| `kuinlisätieto` | `kuin` | 598 | review: merge |
| `kynte` | `kynsi` | 596 | review: merge |
| `kotipaikkalisätieto` | `lisätieto` | 593 | review: merge |
| `Tallinn` | `Tallinna` | 592 | review: merge |
| `tavoitteetlisätieto` | `tavoite` | 584 | review: merge |
| `kantinen` | `kannattaa` | 581 | review: merge |
| `voidaanlisätieto` | `voida` | 581 | review: merge |
| `JAlisätieto` | `ja` | 568 | review: merge |
| `kypsi` | `kypsä` | 559 | review: merge |
| `T-paidat` | `t-paita` | 543 | review: merge |
| `asennettavi` | `asentaa` | 540 | review: merge |
| `ennakkoluulotto` | `ennakkoluuloton` | 521 | review: merge |
| `mukaisestilisätieto` | `mukaisesti` | 511 | review: merge |
| `kunnanlisätieto` | `kunta` | 508 | review: merge |
| `jaettavi` | `jakaa` | 506 | review: merge |
| `yksityiskohti` | `yksityiskohta` | 491 | review: merge |
| `välisei` | `väliseinä` | 485 | review: merge |
| `oylisätieto` | `lisätieto` | 483 | review: merge |
| `hoidettavi` | `hoitaa` | 480 | review: merge |
| `Suomessalisätieto` | `Suomi` | 478 | review: merge |
| `vakka` | `vaikka` | 478 | review: merge |
| `Helsinkilisätieto` | `Helsinki` | 477 | review: merge |
| `sisältäälisätieto` | `sisältää` | 476 | review: merge |
| `YMPÄRISTÖNSUOJELUmääräys` | `ympäristönsuojelumääräys` | 473 | review: merge |
| `peni` | `penis` | 470 | review: merge |
| `ammattikorkeakoululisätieto` | `lisätieto` | 464 | review: merge |
| `erilisätieto` | `eri` | 462 | review: merge |
| `rintalapsi` | `rintalasta` | 458 | review: merge |
| `erityisalo` | `erityisala` | 457 | review: merge |
| `mainitsemi` | `mainita` | 453 | review: merge |
| `vadi` | `vati` | 449 | review: merge |
| `aseinen` | `ase` | 448 | review: merge |
| `mantereinen` | `manner` | 446 | review: merge |
| `tarvitsemi` | `tarvita` | 436 | review: merge |
| `palttaa` | `Palta` | 434 | review: merge |
| `shoppai` | `shoppailla` | 433 | review: merge |
| `Etelä-Pohjanmaalla` | `Etelä-Pohjanmaa` | 430 | review: merge |
| `alpi` | `Alpit` | 426 | review: merge |
| `liikevaihtolisätieto` | `lisätieto` | 421 | review: merge |
| `omallatunto` | `omatunto` | 421 | review: merge |
| `palvelime` | `palvelin` | 420 | review: merge |
| `piällysmies` | `päällysmies` | 419 | review: merge |
| `Jatko-opinnot` | `jatko-opinnot` | 417 | review: merge |
| `Pöytäkirjantarkastajienlisätieto` | `lisätieto` | 415 | review: merge |
| `kero` | `kertoa` | 412 | review: merge |
| `vappukuvi` | `vappukuva` | 412 | review: merge |
| `PÖYTÄKIRJANTARKASTAJIENlisätieto` | `lisätieto` | 410 | review: merge |
| `yrittäjyysaktiivisuuttalisätieto` | `lisätieto` | 409 | review: merge |
| `OSAKEobligaatio` | `osakeobligaatio` | 408 | review: merge |
| `Penkinlämmitin` | `penkinlämmitin` | 404 | review: merge |
| `toimintaalisätieto` | `toiminta` | 404 | review: merge |
| `laillisuuslisätieto` | `lisätieto` | 403 | review: merge |
| `sovellettavi` | `soveltaa` | 403 | review: merge |
| `ennenlisätieto` | `ennen` | 401 | review: merge |
| `kaupunkilisätieto` | `kaupunki` | 401 | review: merge |
| `Euroopanlisätieto` | `Eurooppa` | 400 | review: merge |
| `vinka` | `vinkki` | 400 | review: merge |
| `mukanalisätieto` | `mukana` | 394 | review: merge |
| `noinlisätieto` | `noin` | 394 | review: merge |
| `lastenlisätieto` | `lapsi` | 391 | review: merge |
| `kanalien` | `kanaliemi` | 390 | review: merge |
| `jäljempänälisätieto` | `lisätieto` | 388 | review: merge |
| `reitinen` | `reitti` | 383 | review: merge |
| `marto` | `martta` | 382 | review: merge |
| `opintopolu` | `opintopolku` | 377 | review: merge |
| `juoksemi` | `juosta` | 376 | review: merge |
| `kommentinen` | `kommentti` | 376 | review: merge |
| `kesäolympialainen` | `kesäolympialaiset` | 375 | review: merge |
| `älypuhelime` | `älypuhelin` | 375 | review: merge |
| `maksettavi` | `maksaa` | 368 | review: merge |
| `UIMAVESIprofiili` | `uimavesiprofiili` | 355 | review: merge |
| `taro` | `tarot` | 353 | review: merge |
| `varkauksi` | `varkaus` | 353 | review: merge |
| `keskeisetlisätieto` | `lisätieto` | 351 | review: merge |
| `vaikuttavi` | `vaikuttava` | 350 | review: merge |
| `karsti` | `karsia` | 345 | review: merge |
| `selisätieto` | `lisätieto` | 344 | review: merge |
| `SISÄLLYSLUETTELOlisätieto` | `lisätieto` | 339 | review: merge |
| `toimintameto` | `toimintameno` | 337 | review: merge |
| `KOKOUKSENlisätieto` | `lisätieto` | 334 | review: merge |
| `jälkeenlisätieto` | `jälkeen` | 332 | review: merge |
| `käsitteinen` | `käsite` | 332 | review: merge |
| `VIRKAMIESlautakunta` | `virkamieslautakunta` | 331 | review: merge |
| `suorakulmain` | `suorakulmainen` | 331 | review: merge |
| `tiedotlisätieto` | `tieto` | 331 | review: merge |
| `voitlisätieto` | `voida` | 329 | review: merge |
| `Alankomaa` | `Alankomaat` | 328 | review: merge |
| `sosiaali-lisätieto` | `lisätieto` | 327 | review: merge |
| `Aluvanne` | `aluvanne` | 326 | review: merge |
| `aurinkolämmö` | `aurinkolämpö` | 324 | review: merge |
| `joidenlisätieto` | `joka` | 324 | review: merge |
| `miljoonaalisätieto` | `miljoona` | 324 | review: merge |
| `tärkeitälisätieto` | `tärkeä` | 323 | review: merge |
| `kehittämiseenlisätieto` | `kehittää` | 322 | review: merge |
| `PÄÄTÖSVALTAISUUSlisätieto` | `lisätieto` | 321 | review: merge |
| `perustuulisätieto` | `perustua` | 321 | review: merge |
| `nuortenlisätieto` | `nuori` | 320 | review: merge |
| `opetussuunnitelmanlisätieto` | `lisätieto` | 320 | review: merge |
| `rippu` | `ripustaa` | 320 | review: merge |
| `lapsenlisätieto` | `lapsi` | 319 | review: merge |
| `suomalaistenlisätieto` | `suomalainen` | 319 | review: merge |
| `vuottalisätieto` | `vuosi` | 319 | review: merge |
| `kehittäälisätieto` | `kehittää` | 315 | review: merge |
| `TUTKINTOkohtainen` | `tutkintokohtainen` | 312 | review: merge |
| `pikkulei` | `pikkuleipä` | 312 | review: merge |
| `klolisätieto` | `kello` | 311 | review: merge |
| `tämänlisätieto` | `tämä` | 311 | review: merge |
| `tarkoitetaanlisätieto` | `tarkoittaa` | 310 | review: merge |
| `toiminnanlisätieto` | `toiminta` | 309 | review: merge |
| `nainenMi` | `nainen` | 308 | review: merge |
| `Tampereenlisätieto` | `Tampere` | 304 | review: merge |
| `käytetäänlisätieto` | `käyttää` | 304 | review: merge |
| `laajennettavi` | `laajentaa` | 303 | review: merge |
| `tuloinen` | `tulo` | 303 | review: merge |
| `B-luoka` | `B-luokka` | 301 | review: merge |
| `Elintarvikela` | `elintarvikelaki` | 299 | review: merge |
| `rakennettavi` | `rakentaa` | 299 | review: merge |
| `jossalisätieto` | `joka` | 298 | review: merge |
| `erityisestilisätieto` | `erityisesti` | 296 | review: merge |
| `keski-iä` | `keski-ikä` | 296 | review: merge |
| `useimpi` | `usea` | 296 | review: merge |
| `kauttalisätieto` | `kautta` | 295 | review: merge |
| `mikälisätieto` | `mikäli` | 294 | review: merge |
| `vuodestalisätieto` | `vuosi` | 292 | review: merge |
| `Toimintapelit` | `toimintapeli` | 291 | review: merge |
| `ammatillisenlisätieto` | `lisätieto` | 290 | review: merge |
| `aikanalisätieto` | `aikana` | 289 | review: merge |
| `kuntoutu` | `kuntoutua` | 289 | review: merge |
| `merkityksellisetlisätieto` | `lisätieto` | 289 | review: merge |
| `osalisätieto` | `osa` | 289 | review: merge |
| `tavoitelisätieto` | `tavoite` | 287 | review: merge |
| `Asunto-osakeyhtiölaki` | `asunto-osakeyhtiölaki` | 285 | review: merge |
| `osoitteessalisätieto` | `osoite` | 285 | review: merge |
| `vainlisätieto` | `vain` | 285 | review: merge |
| `LED-valaisin` | `led-valaisin` | 283 | review: merge |
| `päättäjäinen` | `päättäjäiset` | 283 | review: merge |
| `Muoto` | `muodostaa` | 281 | review: merge |
| `lux` | `luksi` | 280 | review: merge |
| `piirakkapoh` | `piirakkapohja` | 280 | review: merge |
| `sovelletti` | `soveltaa` | 280 | review: merge |
| `tiibet` | `Tiibet` | 277 | review: merge |
| `MAA-aines` | `maa-aines` | 276 | review: merge |
| `tarvittavi` | `tarvittava` | 276 | review: merge |
| `ASEMAkaavanmuutos` | `asemakaavanmuutos` | 275 | review: merge |
| `LED-merkkivalo` | `led-merkkivalo` | 271 | review: merge |
| `NÄKÖISlehti` | `näköislehti` | 267 | review: merge |
| `korintti` | `Korintti` | 267 | review: merge |
| `emu` | `EMU` | 265 | review: merge |
| `holli` | `hollilla` | 264 | review: merge |
| `hävite` | `hävitä` | 262 | review: merge |
| `sitälisätieto` | `se` | 262 | review: merge |
| `voimaanlisätieto` | `voima` | 262 | review: merge |
| `yhdistyslisätieto` | `yhdistys` | 262 | review: merge |
| `KORJAUShanke` | `korjaushanke` | 261 | review: merge |
| `Kiinteistöyhdistys` | `kiinteistöyhdistys` | 261 | review: merge |
| `brahma` | `Brahma` | 261 | review: merge |
| `perusteellalisätieto` | `perusteella` | 260 | review: merge |
| `sHenkilömäär` | `henkilömäärä` | 260 | review: merge |
| `vaikuttaalisätieto` | `vaikuttaa` | 260 | review: merge |
| `TULOSsopimus` | `tulossopimus` | 258 | review: merge |
| `perustuvatlisätieto` | `perustua` | 258 | review: merge |
| `puhkaa` | `puhkaista` | 258 | review: merge |
| `tunnuksi` | `tunnus` | 258 | review: merge |
| `prosenttialisätieto` | `prosentti` | 257 | review: merge |
| `äänenvaimenin` | `äänenvaimennin` | 256 | review: merge |
| `päätinki` | `päättää` | 255 | review: merge |
| `JOHTAVA` | `johtava` | 254 | review: merge |
| `Hallituspartneri` | `hallituspartneri` | 252 | review: merge |
| `LAATUkäsikirja` | `laatukäsikirja` | 252 | review: merge |
| `hallitsemi` | `hallita` | 252 | review: merge |
| `V-S` | `Varsinais-Suomi` | 250 | review: merge |
| `HANKEselostus` | `hankeselostus` | 249 | review: merge |
| `YHTEISTOIMINTAsopimus` | `yhteistoimintasopimus` | 249 | review: merge |
| `housuinen` | `housut` | 249 | review: merge |
| `monimutkaisuude` | `monimutkaisuus` | 249 | review: merge |
| `tavoitteinen` | `tavoite` | 246 | review: merge |
| `Liideri` | `liideri` | 244 | review: merge |
| `Deluxe-sviitti` | `deluxe-sviitti` | 242 | review: merge |
| `Vuokra-alue` | `vuokra-alue` | 242 | review: merge |
| `sovelletu` | `soveltaa` | 242 | review: merge |
| `talmud` | `Talmud` | 242 | review: merge |
| `joslisätieto` | `jos` | 241 | review: merge |
| `lotion` | `losjoni` | 240 | review: merge |
| `syinen` | `syy` | 240 | review: merge |
| `tarkoitettulisätieto` | `tarkoittaa` | 240 | review: merge |
| `tavoitteidenlisätieto` | `tavoite` | 240 | review: merge |
| `työpöydälli` | `työpöytä` | 240 | review: merge |
| `Ulosottovirasto` | `ulosottovirasto` | 238 | review: merge |
| `hyvinvointialisätieto` | `lisätieto` | 238 | review: merge |
| `sane` | `sade` | 238 | review: merge |
| `KEMIKAALI-ilmoitus` | `kemikaali-ilmoitus` | 237 | review: merge |
| `TYÖPAIKKAohjaaja` | `työpaikkaohjaaja` | 236 | review: merge |
| `huomioonlisätieto` | `huomio` | 236 | review: merge |
| `koulutuslisätieto` | `koulutus` | 236 | review: merge |
| `sillälisätieto` | `sillä` | 236 | review: merge |
| `lainasu` | `lainasumma` | 235 | review: merge |
| `Pöytäkirjanlisätieto` | `lisätieto` | 233 | review: merge |
| `liittyviälisätieto` | `liittyä` | 233 | review: merge |
| `varjosin` | `varjostin` | 233 | review: merge |
| `TALOUSARVIOehdotus` | `talousarvioehdotus` | 232 | review: merge |
| `ammattitaitovaatimuksetlisätieto` | `lisätieto` | 232 | review: merge |
| `perusteetlisätieto` | `lisätieto` | 232 | review: merge |
| `LAADINTAohje` | `laadintaohje` | 231 | review: merge |
| `Osallistumis-lisätieto` | `lisätieto` | 231 | review: merge |
| `Pörssi-ilta` | `pörssi-ilta` | 231 | review: merge |
| `kansainvälinenlisätieto` | `kansainvälinen` | 231 | review: merge |
| `kehittämismenot` | `kehittämismeno` | 231 | review: merge |
| `terrori-iskku` | `terrori-isku` | 231 | review: merge |
| `HUOLTO-ohje` | `huolto-ohje` | 230 | review: merge |
| `KUNNOSSAPITO` | `kunnossapito` | 230 | review: merge |
| `jalankulu` | `jalankulku` | 230 | review: merge |
| `koskevatlisätieto` | `koskea` | 230 | review: merge |
| `myyntiluvu` | `myyntiluku` | 230 | review: merge |
| `toiminnastalisätieto` | `toiminta` | 229 | review: merge |
| `yliopistonlisätieto` | `yliopisto` | 229 | review: merge |
| `kehittämisenlisätieto` | `kehittää` | 228 | review: merge |
| `taloudenlisätieto` | `talous` | 228 | review: merge |
| `perjantai-illa` | `perjantai-ilta` | 227 | review: merge |
| `perusopetuksenlisätieto` | `lisätieto` | 227 | review: merge |
| `puuaine` | `puuaines` | 226 | review: merge |
| `tämälisätieto` | `tämä` | 226 | review: merge |
| `MIETINTÖluonnos` | `mietintöluonnos` | 225 | review: merge |
| `TASA-ARVOsuunnitelma` | `tasa-arvosuunnitelma` | 224 | review: merge |
| `Kaupparekisterinumero` | `kaupparekisterinumero` | 223 | review: merge |
| `Mobilistit` | `mobilisti` | 223 | review: merge |
| `palveluis` | `palvelu` | 223 | review: merge |
| `vaadittavi` | `vaatia` | 223 | review: merge |
| `UPM-KYMMENE` | `UPM-Kymmene` | 222 | review: merge |
| `lauseinen` | `lause` | 222 | review: merge |
| `TOHOlasti` | `Toholampi` | 221 | review: merge |
| `s-ryhmä` | `S-ryhmä` | 221 | review: merge |
| `SAUNASEURA` | `saunaseura` | 220 | review: merge |
| `hätiä` | `häät` | 220 | review: merge |
| `HANKEkuvaus` | `hankekuvaus` | 219 | review: merge |
| `KUNTAkonserni` | `kuntakonserni` | 219 | review: merge |
| `Suuhygienisti` | `suuhygienisti` | 219 | review: merge |
| `Sähköskootteri` | `sähköskootteri` | 219 | review: merge |
| `piruus` | `piruuttaan` | 219 | review: merge |
| `kolmenkymppi` | `kolmekymppiä` | 218 | review: merge |
| `ASUNTO-osakeyhtiölaki` | `asunto-osakeyhtiölaki` | 217 | review: merge |
| `PAIKALLISyhdistys` | `paikallisyhdistys` | 217 | review: merge |
| `TYÖnumero` | `työnumero` | 217 | review: merge |
| `arvuute` | `arvuutella` | 217 | review: merge |
| `SÄÄNTÖKIRJA` | `sääntökirja` | 216 | review: merge |
| `ohuinen` | `ohut` | 215 | review: merge |
| `LIIKENNEJÄRJESTELMÄsuunnitelma` | `liikennejärjestelmäsuunnitelma` | 214 | review: merge |
| `Bioanalyytikko` | `bioanalyytikko` | 213 | review: merge |
| `Taloyhtiöverkko` | `taloyhtiöverkko` | 213 | review: merge |
| `katsojaluvu` | `katsojaluku` | 213 | review: merge |
| `PÄÄSTÄ` | `päästä` | 211 | review: merge |
| `EU-maaha` | `EU-maa` | 210 | review: merge |
| `Internet-selain` | `internetselain` | 210 | review: merge |
| `URAKKAtarjouspyyntö` | `urakkatarjouspyyntö` | 210 | review: merge |
| `VARSAnäyttely` | `varsanäyttely` | 210 | review: merge |
| `selaimessaan` | `selain` | 210 | review: merge |
| `S-Pank` | `S-Pankki` | 209 | review: merge |
| `a-luokan` | `A-luokka` | 209 | review: merge |
| `marjoa` | `marja` | 209 | review: merge |
| `pakkausmerkintö` | `pakkausmerkintä` | 209 | review: merge |
| `vinkkili` | `vinkkilista` | 209 | review: merge |
| `Hoito` | `hoito` | 208 | review: merge |
| `ILMOITUSlomake` | `ilmoituslomake` | 208 | review: merge |
| `KUNTAkatselmus` | `kuntakatselmus` | 208 | review: merge |
| `Suomalais-ruotsalainen` | `suomalais-ruotsalainen` | 208 | review: merge |
| `Xenon-valo` | `xenon-valo` | 207 | review: merge |
| `velkaneuvo` | `velkaneuvoja` | 207 | review: merge |
| `KUNTOtutkimus` | `kuntotutkimus` | 206 | review: merge |
| `Kauppatieteellinen` | `kauppatieteellinen` | 206 | review: merge |
| `OTTAMISsuunnitelma` | `ottamissuunnitelma` | 206 | review: merge |
| `tuntitolkku` | `tuntitolkulla` | 206 | review: merge |
| `MISSÄ` | `missä` | 205 | review: merge |
| `koulutusohjelmalisätieto` | `lisätieto` | 205 | review: merge |
| `muidenlisätieto` | `muu` | 205 | review: merge |
| `yhdessälisätieto` | `yhdessä` | 205 | review: merge |
| `Kauko-ohjain` | `kauko-ohjain` | 204 | review: merge |
| `PROFESSORIluento` | `professoriluento` | 204 | review: merge |
| `tarkistusli` | `tarkistuslista` | 204 | review: merge |
| `voivatlisätieto` | `voida` | 204 | review: merge |
| `kuntalainlisätieto` | `lisätieto` | 203 | review: merge |
| `liitonlisätieto` | `liitto` | 203 | review: merge |
| `yleisimmi` | `yleinen` | 203 | review: merge |
| `Hankekoordinaattori` | `hankekoordinaattori` | 202 | review: merge |
| `Isojoen` | `Isojoki` | 202 | review: merge |
| `OSAkortteli` | `osakortteli` | 202 | review: merge |
| `Olio-ohjelmointi` | `olio-ohjelmointi` | 202 | review: merge |
| `keski-Karjala` | `Keski-Karjala` | 202 | review: merge |
| `lahkeinen` | `lahje` | 202 | review: merge |
| `monografi` | `monografia` | 202 | review: merge |
| `psori` | `psoriasis` | 202 | review: merge |
| `MUISTIsairaus` | `muistisairaus` | 201 | review: merge |
| `makoinen` | `makoisa` | 201 | review: merge |
| `picnic` | `piknik` | 201 | review: merge |
| `Internet-osoite` | `internet-osoite` | 200 | review: merge |
| `HANKEsuunnittelu` | `hankesuunnittelu` | 199 | review: merge |
| `HYVÄKSI` | `hyväksi` | 199 | review: merge |
| `METSÄsertifiointi` | `metsäsertifiointi` | 199 | review: merge |
| `TUULIpuisto` | `tuulipuisto` | 199 | review: merge |
| `pääomasuojata` | `pääomasuojattu` | 199 | review: merge |
| `vaimenin` | `vaimennin` | 199 | review: merge |
| `AVUSTUSsääntö` | `avustussääntö` | 198 | review: merge |
| `Ammattistartti` | `ammattistartti` | 198 | review: merge |
| `ISONKYRÖN` | `Isokyrö` | 198 | review: merge |
| `JÄTEVESIjärjestelmä` | `jätevesijärjestelmä` | 198 | review: merge |
| `Liiketoiminta-aluekatsaus` | `liiketoiminta-aluekatsaus` | 198 | review: merge |
| `Moottorikerho` | `moottorikerho` | 198 | review: merge |
| `murteinen` | `murre` | 198 | review: merge |
| `pahimpi` | `paha` | 198 | review: merge |
| `valloni` | `Vallonia` | 198 | review: merge |
| `Määräysnumero` | `määräysnumero` | 197 | review: merge |
| `Rahapäivä` | `rahapäivä` | 197 | review: merge |
| `Talouspalvelu` | `talouspalvelu` | 197 | review: merge |
| `lauantai-illa` | `lauantai-ilta` | 197 | review: merge |
| `KANTA-HÄMEEN` | `Kanta-Häme` | 196 | review: merge |
| `Kohde-etuus` | `kohde-etuus` | 196 | review: merge |
| `Opinto` | `opinto` | 196 | review: merge |
| `TYÖturvallisuusasiakirja` | `työturvallisuusasiakirja` | 196 | review: merge |
| `Teatteriyhdistys` | `teatteriyhdistys` | 196 | review: merge |
| `hyödyntäminenlisätieto` | `lisätieto` | 196 | review: merge |
| `jokainenlisätieto` | `jokainen` | 196 | review: merge |
| `jokapuoli` | `joka` | 196 | review: merge |
| `suurinlisätieto` | `suuri` | 196 | review: merge |
| `Rakennuskunta` | `rakennuskunta` | 195 | review: merge |
| `julkaistavi` | `julkaista` | 195 | review: merge |
| `valitaanlisätieto` | `valita` | 195 | review: merge |
| `valmistettavi` | `valmistaa` | 195 | review: merge |
| `AVUSTUSmuoto` | `avustusmuoto` | 194 | review: merge |
| `Huoli` | `huoli` | 194 | review: merge |
| `VANHEMPAINyhdistys` | `vanhempainyhdistys` | 194 | review: merge |
| `YRITTÄJÄnainen` | `yrittäjänainen` | 194 | review: merge |
| `nousseis` | `nousta` | 194 | review: merge |
| `oikeuslisätieto` | `oikeus` | 194 | review: merge |
| `olelisätieto` | `olla` | 194 | review: merge |
| `palveluidenlisätieto` | `palvelu` | 194 | review: merge |
| `ulosottola` | `ulosottolaki` | 194 | review: merge |
| `KYLÄsuunnitelma` | `kyläsuunnitelma` | 193 | review: merge |
| `PÄIJÄT-HÄMEEN` | `Päijät-Häme` | 193 | review: merge |
| `alkaalisätieto` | `alkaa` | 193 | review: merge |
| `esimerkiksilisätieto` | `esimerkiksi` | 193 | review: merge |
| `toteutettiinlisätieto` | `toteuttaa` | 193 | review: merge |
| `aarteinen` | `aarre` | 192 | review: merge |
| `KEMIKAALItieto` | `kemikaalitieto` | 191 | review: merge |
| `LÄNSI-suomi` | `Länsi-Suomi` | 191 | review: merge |
| `MENESTYStekijä` | `menestystekijä` | 191 | review: merge |
| `Toimialapäällikkö` | `toimialapäällikkö` | 191 | review: merge |
| `LIIKENNEturvallisuustyö` | `liikenneturvallisuustyö` | 190 | review: merge |
| `OSAAMIStarve` | `osaamistarve` | 190 | review: merge |
| `Yritysesittely` | `yritysesittely` | 190 | review: merge |
| `METSÄenergia` | `metsäenergia` | 189 | review: merge |
| `Vilja-ala` | `vilja-ala` | 189 | review: merge |
| `Väli-suomi` | `Väli-Suomi` | 189 | review: merge |
| `huonetilat` | `huonetila` | 189 | review: merge |
| `julkaisemi` | `julkaista` | 189 | review: merge |
| `palvelupolu` | `palvelupolku` | 189 | review: merge |
| `Biohiili` | `biohiili` | 188 | review: merge |
| `Kalvosarja` | `kalvosarja` | 188 | review: merge |
| `Laajakaista-Internet-yhteys` | `laajakaista-internet-yhteys` | 188 | review: merge |
| `Lukio-opinnot` | `lukio-opinnot` | 188 | review: merge |
| `MAISEMAselvitys` | `maisemaselvitys` | 188 | review: merge |
| `VIEMÄRIverkosto` | `viemäriverkosto` | 188 | review: merge |
| `ala-arpa` | `ala-arvoinen` | 188 | review: merge |
| `kesä-ja` | `kesä` | 188 | review: merge |
| `riksa` | `Riihimäki` | 188 | review: merge |
| `Infra-ala` | `infra-ala` | 187 | review: merge |
| `MUISTI` | `muisti` | 187 | review: merge |
| `Tasa-arvolaki` | `tasa-arvolaki` | 187 | review: merge |
| `YHTEEN` | `yhteen` | 187 | review: merge |
| `autereinen` | `autere` | 187 | review: merge |
| `sijoitusneuvo` | `sijoitusneuvoja` | 187 | review: merge |
| `Internet-pohjainen` | `internet-pohjainen` | 186 | review: merge |
| `Kokoushotelli` | `kokoushotelli` | 186 | review: merge |
| `LAIHIAN` | `Laihia` | 186 | review: merge |
| `Projektityöntekijä` | `projektityöntekijä` | 186 | review: merge |
| `SUODENniemi` | `Suodenniemi` | 186 | review: merge |
| `edustajistovaali` | `edustajistovaalit` | 186 | review: merge |
| `nyky-suomi` | `nyky-Suomi` | 186 | review: merge |
| `rekisterimerkintö` | `rekisterimerkintä` | 186 | review: merge |
| `vuokra-autko` | `vuokra-auto` | 186 | review: merge |
| `KEHITTÄMIStoimenpide` | `kehittämistoimenpide` | 185 | review: merge |
| `PALAUTEkysely` | `palautekysely` | 185 | review: merge |
| `VALVONTAtehtävä` | `valvontatehtävä` | 185 | review: merge |
| `VARHAISKASVATUS` | `varhaiskasvatus` | 185 | review: merge |
| `jotalisätieto` | `lisätieto` | 185 | review: merge |
| `terveysltk` | `terveyslautakunta` | 185 | review: merge |
| `Mopoautot` | `mopoauto` | 184 | review: merge |
| `PÄIVÄkeskus` | `päiväkeskus` | 184 | review: merge |
| `Tavoitteenalisätieto` | `lisätieto` | 184 | review: merge |
| `VAKIOmuotoinen` | `vakiomuotoinen` | 184 | review: merge |
| `kilpailunlisätieto` | `lisätieto` | 184 | review: merge |
| `määritelläänlisätieto` | `lisätieto` | 184 | review: merge |
| `omalisätieto` | `lisätieto` | 184 | review: merge |
| `osie` | `osa` | 184 | review: merge |
| `paljonlisätieto` | `lisätieto` | 184 | review: merge |
| `ITÄ-UUDENMAAN` | `Itä-Uusimaa` | 183 | review: merge |
| `Kanta-Hämes` | `Kanta-Häme` | 183 | review: merge |
| `Toholasti` | `Toholampi` | 183 | review: merge |
| `VAKKA-suomi` | `Vakka-Suomi` | 183 | review: merge |
| `jne` | `ja niin edelleen` | 183 | review: merge |
| `päivättyy` | `päivätä` | 183 | review: merge |
| `Asemakaava-alue` | `asemakaava-alue` | 182 | review: merge |
| `OSIN` | `osin` | 182 | review: merge |
| `Supermotot` | `supermoto` | 182 | review: merge |
| `energianeuvo` | `energianeuvoja` | 182 | review: merge |
| `verkko-ostaa` | `verkko-ostaminen` | 182 | review: merge |
| `Finlandiatalo` | `Finlandia-talo` | 181 | review: merge |
| `KEMIKAALIilmoitus` | `kemikaali-ilmoitus` | 181 | review: merge |
| `Maa-aines` | `maa-aines` | 181 | review: merge |
| `Museoajoneuvo` | `museoajoneuvo` | 181 | review: merge |
| `Osaamiskeskusohjelma` | `osaamiskeskusohjelma` | 181 | review: merge |
| `PALVELUkokonaisuus` | `palvelukokonaisuus` | 181 | review: merge |
| `VASTAA` | `vastata` | 181 | review: merge |
| `lED-valo` | `led-valo` | 181 | review: merge |
| `makes` | `makea` | 181 | review: merge |
| `mikrofloor` | `mikrofloora` | 181 | review: merge |
| `JAKOperuste` | `jakoperuste` | 180 | review: merge |
| `KULUTTAJAluottotieto` | `kuluttajaluottotieto` | 180 | review: merge |
| `Sisäilmaongelma` | `sisäilmaongelma` | 180 | review: merge |
| `Varastokirjasto` | `varastokirjasto` | 180 | review: merge |
| `Kevarit` | `kevari` | 179 | review: merge |
| `LUOVUTUSKIRJA` | `luovutuskirja` | 179 | review: merge |
| `Maksiskootteri` | `maksiskootteri` | 179 | review: merge |
| `OPPIMIStavoite` | `oppimistavoite` | 179 | review: merge |
| `TEKONIVELleikkaus` | `tekonivelleikkaus` | 179 | review: merge |
| `purjeinen` | `purje` | 179 | review: merge |
| `Futsali` | `futsal` | 178 | review: merge |
| `Itä-Helsingi` | `Itä-Helsinki` | 178 | review: merge |
| `KUNTOUTUMISEN` | `kuntoutua` | 178 | review: merge |
| `MALLIsääntö` | `mallisääntö` | 178 | review: merge |
| `TYÖSTÄ` | `työ` | 178 | review: merge |
| `ruoka-avu` | `ruoka-apu` | 178 | review: merge |
| `toimiilisätieto` | `toimia` | 178 | review: merge |
| `toimitetaanlisätieto` | `toimittaa` | 178 | review: merge |
| `ell` | `ellei` | 27,625 | review: merge |
| `ventti` | `vuosi` | 15,678 | review: merge |
| `Lisää` | `lisää` | 14,244 | review: merge |
| `sit` | `sitten` | 12,893 | review: merge |
| `pdf` | `PDF` | 10,392 | review: merge |
| `just` | `juuri` | 10,285 | review: merge |
| `joll` | `jollei` | 10,137 | review: merge |
| `eka` | `ensimmäinen` | 9,389 | review: merge |
| `johonkin` | `jokin` | 8,262 | review: merge |
| `mitä` | `mikä` | 7,271 | review: merge |
| `pai` | `painaa` | 7,215 | review: merge |
| `Vertaa` | `verrata` | 6,684 | review: merge |
| `tuota` | `tuo` | 4,582 | review: merge |
| `johon` | `jokin` | 4,408 | review: merge |
| `Vara` | `vara` | 4,313 | review: merge |
| `suht` | `suhteellisen` | 3,959 | review: merge |
| `MITÄ` | `mikä` | 3,866 | review: merge |
| `Sinä` | `sinä` | 3,396 | review: merge |
| `tehtää` | `tehtävä` | 3,380 | review: merge |
| `sus` | `suksi` | 3,291 | review: merge |
| `file` | `filee` | 3,265 | review: merge |
| `halva` | `halpa` | 2,968 | review: merge |
| `tekeminen` | `tehdä` | 2,948 | review: merge |
| `liito` | `liitto` | 2,673 | review: merge |
| `mukaa` | `mukaan` | 2,628 | review: merge |
| `yhteenlaskea` | `yhteenlaskettu` | 2,563 | review: merge |
| `extra` | `ekstra` | 2,492 | review: merge |
| `Jossain` | `jokin` | 2,265 | review: merge |
| `juhlien` | `juhla` | 2,247 | review: merge |
| `pahe` | `paha` | 2,224 | review: merge |
| `avu` | `apu` | 2,194 | review: merge |
| `lähi` | `lähin` | 2,157 | review: merge |
| `Tulla` | `tulla` | 2,143 | review: merge |
| `tutkittaa` | `tutkia` | 2,143 | review: merge |
| `nyky` | `nykyään` | 2,109 | review: merge |
| `kymmen` | `kymmenen` | 2,098 | review: merge |
| `must` | `musta` | 2,066 | review: merge |
| `luettu` | `lukea` | 2,056 | review: merge |
| `veljes` | `veljekset` | 2,053 | review: merge |
| `Ajan` | `aika` | 2,021 | review: merge |
| `suure` | `suuri` | 2,003 | review: merge |
| `tarke` | `tarkka` | 1,958 | review: merge |
| `korte` | `kortti` | 1,957 | review: merge |
| `yhdistetty` | `yhdistää` | 1,914 | review: merge |
| `vilkkaa` | `vilkas` | 1,887 | review: merge |
| `n:o` | `numero` | 1,886 | review: merge |
| `kanna` | `kanta` | 1,828 | review: merge |
| `vasemma` | `vasen` | 1,794 | review: merge |
| `tälläinen` | `tällainen` | 1,763 | review: merge |
| `heikon` | `heikko` | 1,751 | review: merge |
| `rakka` | `rakas` | 1,733 | review: merge |
| `Mikä` | `mikä` | 1,727 | review: merge |
| `näkemä` | `nähdä` | 1,727 | review: merge |
| `koste` | `kostea` | 1,721 | review: merge |
| `sopa` | `sopia` | 1,708 | review: merge |
| `haettaa` | `hakea` | 1,677 | review: merge |
| `mahdu` | `mahtua` | 1,675 | review: merge |
| `aukea` | `aueta` | 1,670 | review: merge |
| `google` | `Google` | 1,656 | review: merge |
| `lämpiä` | `lämmin` | 1,655 | review: merge |
| `iltalehti` | `Iltalehti` | 1,647 | review: merge |
| `vähempi` | `vähä` | 1,644 | review: merge |
| `Tehdä` | `tehtävä` | 1,623 | review: merge |
| `mkma` | `muun muassa` | 1,610 | review: merge |
| `Tehtävä` | `tehtävä` | 1,597 | review: merge |
| `postin` | `posti` | 1,591 | review: merge |
| `vetelä` | `vedellä` | 1,569 | review: merge |
| `neitsy` | `neitsyt` | 1,568 | review: merge |
| `Mittaa` | `mitta` | 1,548 | review: merge |
| `ranka` | `rankka` | 1,530 | review: merge |
| `kotkata` | `kotka` | 1,520 | review: merge |
| `kokoaa` | `koota` | 1,519 | review: merge |
| `Alkaen` | `alkaen` | 1,513 | review: merge |
| `veikka` | `veikata` | 1,507 | review: merge |
| `tekes` | `Tekes` | 1,502 | review: merge |
| `hankita` | `hankkia` | 1,500 | review: merge |
| `kertoma` | `kertoa` | 1,484 | review: merge |
| `kuulu` | `kuulua` | 1,467 | review: merge |
| `syys` | `syksy` | 1,455 | review: merge |
| `vihkiminen` | `vihkiä` | 1,444 | review: merge |
| `syötti` | `syöte` | 1,439 | review: merge |
| `LISÄÄ` | `lisää` | 1,418 | review: merge |
| `Vanhempi` | `vanhempi` | 1,411 | review: merge |
| `vuota` | `vuoto` | 1,403 | review: merge |
| `omia` | `oma` | 1,387 | review: merge |
| `mahtuu` | `mahtua` | 1,361 | review: merge |
| `enempi` | `enemmän` | 1,345 | review: merge |
| `solmita` | `solmia` | 1,341 | review: merge |
| `mau` | `maku` | 1,337 | review: merge |
| `luettaa` | `lukea` | 1,333 | review: merge |
| `nukki` | `nukke` | 1,319 | review: merge |
| `toi` | `tuo` | 1,316 | review: merge |
| `ylläolla` | `olla` | 1,305 | review: merge |
| `kutsuttaa` | `kutsua` | 1,299 | review: merge |
| `saavi` | `saada` | 1,288 | review: merge |
| `suura` | `suuri` | 1,283 | review: merge |
| `uloskirjautua` | `uloskirjautuminen` | 1,280 | review: merge |
| `enne` | `ennen` | 1,278 | review: merge |
| `hau` | `haku` | 1,272 | review: merge |
| `kerkeä` | `keretä` | 1,263 | review: merge |
| `alimma` | `alin` | 1,253 | review: merge |
| `stadi` | `Stadi` | 1,248 | review: merge |
| `katsoma` | `katsoa` | 1,241 | review: merge |
| `kehittäminen` | `kehittää` | 1,238 | review: merge |
| `edus` | `edustaa` | 1,226 | review: merge |
| `pola` | `polku` | 1,203 | review: merge |
| `tarvis` | `tarvita` | 1,198 | review: merge |
| `heavy` | `hevi` | 1,197 | review: merge |
| `tii` | `tietää` | 1,189 | review: merge |
| `prossa` | `prosessori` | 1,184 | review: merge |
| `edellämainita` | `mainita` | 1,183 | review: merge |
| `tuke` | `tuki` | 1,178 | review: merge |
| `Saatavilla` | `saatavilla` | 1,175 | review: merge |
| `jata` | `jalka` | 1,164 | review: merge |
| `Näin` | `näin` | 1,158 | review: merge |
| `saita` | `saitti` | 1,152 | review: merge |
| `pain` | `paini` | 1,141 | review: merge |
| `työssäkäydä` | `työssäkäyvä` | 1,141 | review: merge |
| `määrää` | `määrä` | 1,138 | review: merge |
| `tura` | `Turku` | 1,133 | review: merge |
| `olemassaolla` | `olemassa` | 1,113 | review: merge |
| `suomenkieli` | `kieli` | 1,110 | review: merge |
| `mure` | `murre` | 1,102 | review: merge |
| `max` | `maksimi` | 1,086 | review: merge |
| `valvottaa` | `valvoa` | 1,078 | review: merge |
| `pelkka` | `pelkkä` | 1,077 | review: merge |
| `Aika` | `aika` | 1,073 | review: merge |
| `kuivaa` | `kuivata` | 1,066 | review: merge |
| `Edelleen` | `edelleen` | 1,063 | review: merge |
| `eritä` | `eriävä` | 1,058 | review: merge |
| `vieminen` | `viedä` | 1,054 | review: merge |
| `yllämainita` | `yllämainittu` | 1,043 | review: merge |
| `nuora` | `nuori` | 1,038 | review: merge |
| `alemma` | `alempi` | 1,035 | review: merge |
| `lei` | `leikkiä` | 1,028 | review: merge |
| `suuntaaa` | `suunnata` | 1,028 | review: merge |
| `Tuki` | `tuki` | 1,026 | review: merge |
| `käsitteleä` | `käsitellä` | 1,026 | review: merge |
| `vastasyntyä` | `vastasyntynyt` | 1,026 | review: merge |
| `amen` | `aamen` | 1,023 | review: merge |
| `Koe` | `koe` | 1,022 | review: merge |
| `kriittisen` | `kriittinen` | 1,021 | review: merge |
| `allaolla` | `olla` | 1,002 | review: merge |
| `huhti` | `huhtikuu` | 1,002 | review: merge |
| `lomasta` | `loma` | 1,000 | review: merge |
| `kohda` | `kohta` | 990 | review: merge |
| `käsittelevä` | `käsitellä` | 987 | review: merge |
| `säädettävä` | `säätää` | 981 | review: merge |
| `vaka` | `vakaa` | 981 | review: merge |
| `TEHTÄVÄ` | `tehtävä` | 972 | review: merge |
| `vaadittaa` | `vaatia` | 966 | review: merge |
| `toka` | `toinen` | 959 | review: merge |
| `lume` | `lumi` | 957 | review: merge |
| `Maankäyttö` | `maankäyttö` | 955 | review: merge |
| `nehä` | `se` | 946 | review: merge |
| `työskentelevä` | `työskennellä` | 939 | review: merge |
| `hie` | `hiki` | 936 | review: merge |
| `ohimennä` | `ohimenevä` | 936 | review: merge |
| `Yhdessä` | `yhdessä` | 931 | review: merge |
| `lukuinen` | `lukuisa` | 930 | review: merge |
| `vastavalmistua` | `vastavalmistunut` | 921 | review: merge |
| `Tapahtua` | `tapahtua` | 919 | review: merge |
| `para` | `paras` | 915 | review: merge |
| `ylimmä` | `ylin` | 914 | review: merge |
| `maksi` | `maksimi` | 912 | review: merge |
| `tyylikkää` | `tyylikäs` | 906 | review: merge |
| `verovapa` | `verovapaa` | 905 | review: merge |
| `seka` | `sekä` | 903 | review: merge |
| `Lanka` | `lanka` | 902 | review: merge |
| `katka` | `katto` | 902 | review: merge |
| `radioohjelma` | `radio-ohjelma` | 897 | review: merge |
| `saataa` | `saada` | 894 | review: merge |
| `toteama` | `todeta` | 886 | review: merge |
| `törmä` | `törmätä` | 883 | review: merge |
| `Noita` | `tuo` | 876 | review: merge |
| `tutkintoohjelma` | `tutkinto-ohjelma` | 870 | review: merge |
| `lasten` | `lapsi` | 869 | review: merge |
| `suma` | `summa` | 869 | review: merge |
| `VOIda` | `voida` | 867 | review: merge |
| `puhkeaa` | `puhjeta` | 862 | review: merge |
| `tommoinen` | `tuommoinen` | 862 | review: merge |
| `ensimäinen` | `ensimmäinen` | 860 | review: merge |
| `maalinen` | `maaliskuu` | 857 | review: merge |
| `lämmö` | `lämpö` | 856 | review: merge |
| `siirrettävä` | `siirtää` | 854 | review: merge |
| `henkilöstöjohtaa` | `henkilöstöjohtaminen` | 850 | review: merge |
| `myöhemmä` | `myöhempi` | 850 | review: merge |
| `Ilmaista` | `ilmainen` | 849 | review: merge |
| `tablet` | `tabletti` | 846 | review: merge |
| `kiinniottaa` | `ottaa` | 842 | review: merge |
| `kirjottaa` | `kirjoittaa` | 842 | review: merge |
| `järjestettävä` | `järjestää` | 841 | review: merge |
| `laajemma` | `laaja` | 841 | review: merge |
| `treenit` | `treeni` | 841 | review: merge |
| `vaata` | `vaatia` | 840 | review: merge |
| `kevää` | `kevät` | 836 | review: merge |
| `suka` | `sukka` | 835 | review: merge |
| `altaa` | `allas` | 832 | review: merge |
| `parhaa` | `paras` | 828 | review: merge |
| `tuku` | `tulla` | 816 | review: merge |
| `valitsea` | `valita` | 814 | review: merge |
| `ilmais` | `ilmaista` | 808 | review: merge |
| `käsiteltää` | `käsitellä` | 807 | review: merge |
| `ammua` | `ampua` | 806 | review: merge |
| `parhaima` | `paras` | 805 | review: merge |
| `painama` | `painaa` | 800 | review: merge |
| `verka` | `verkko` | 799 | review: merge |
| `saatava` | `saada` | 210 | review: merge |
| `VUOSI` | `vuosi` | 797 | review: merge |
| `partaa` | `parras` | 797 | review: merge |
| `pore` | `portti` | 797 | review: merge |
| `esitäytetty` | `esitäyttää` | 792 | review: merge |
| `luotta` | `luotto` | 792 | review: merge |
| `Voima` | `voima` | 790 | review: merge |
| `askele` | `askel` | 789 | review: merge |
| `Mistä` | `mikä` | 786 | review: merge |
| `kiinne` | `kiinteä` | 784 | review: merge |
| `muli` | `minä` | 783 | review: merge |
| `touko` | `toukokuu` | 782 | review: merge |
| `gsm` | `GSM` | 778 | review: merge |
| `valtaaa` | `vallata` | 778 | review: merge |
| `parhaimmin` | `paras` | 777 | review: merge |
| `Uskoa` | `uskoa` | 774 | review: merge |
| `itte` | `itse` | 773 | review: merge |
| `onnellisen` | `onnellinen` | 773 | review: merge |
| `osallistuminen` | `osallistua` | 770 | review: merge |
| `tv:ssä` | `tv` | 768 | review: merge |
| `väestöliitto` | `Väestöliitto` | 766 | review: merge |
| `yksikö` | `yksikkö` | 763 | review: merge |
| `merkittää` | `merkittävä` | 761 | review: merge |
| `havaitsea` | `havaita` | 759 | review: merge |
| `Vanhempien` | `vanhempi` | 757 | review: merge |
| `asiakkaista` | `asiakas` | 756 | review: merge |
| `tui` | `tuki` | 745 | review: merge |
| `Korvata` | `korvata` | 743 | review: merge |
| `Suojaa` | `suoja` | 743 | review: merge |
| `irroittaa` | `irrottaa` | 743 | review: merge |
| `kapi` | `kapea` | 743 | review: merge |
| `käsintehdä` | `käsintehty` | 737 | review: merge |
| `käsittelea` | `käsitellä` | 732 | review: merge |
| `nappa` | `napata` | 732 | review: merge |
| `Kannettava` | `kannettava` | 731 | review: merge |
| `lämpeneä` | `lämmetä` | 729 | review: merge |
| `lonka` | `lonkka` | 728 | review: merge |
| `niinikään` | `niin ikään` | 727 | review: merge |
| `tärkki` | `tärkeä` | 725 | review: merge |
| `puite` | `puitteet` | 722 | review: merge |
| `MRI` | `magneettikuvaus` | 713 | review: merge |
| `ajattelea` | `ajatella` | 712 | review: merge |
| `vuor` | `vuori` | 709 | review: merge |
| `rikollisen` | `rikollinen` | 707 | review: merge |
| `siirrettää` | `siirtää` | 707 | review: merge |
| `aloitteleva` | `aloitella` | 704 | review: merge |
| `järjesttää` | `järjestää` | 700 | review: merge |
| `lanata` | `ladata` | 700 | review: merge |
| `asiakka` | `asiakas` | 697 | review: merge |
| `vuotiaiden` | `vuotias` | 694 | review: merge |
| `pääseä` | `päästä` | 690 | review: merge |
| `Voida` | `voida` | 689 | review: merge |
| `itsetehdä` | `itsetehty` | 688 | review: merge |
| `julkaisla` | `julkaista` | 683 | review: merge |
| `yhdes` | `yksi` | 683 | review: merge |
| `erillainen` | `erilainen` | 681 | review: merge |
| `tollanen` | `tuollainen` | 678 | review: merge |
| `tuhannen` | `tuhat` | 676 | review: merge |
| `tapaa` | `tavata` | 674 | review: merge |
| `kuore` | `kuori` | 672 | review: merge |
| `laskettaa` | `laskea` | 672 | review: merge |
| `Matkailu` | `matkailu` | 670 | review: merge |
| `piena` | `pieni` | 669 | review: merge |
| `SINÄ` | `sinä` | 666 | review: merge |
| `nimellä` | `nimi` | 663 | review: merge |
| `luoka` | `luokka` | 662 | review: merge |
| `työssäoppia` | `työssäoppiminen` | 661 | review: merge |
| `irtoaa` | `irrota` | 656 | review: merge |
| `pomppa` | `pompata` | 655 | review: merge |
| `juoksea` | `juosta` | 654 | review: merge |
| `söia` | `syödä` | 654 | review: merge |
| `käytettävä` | `käyttää` | 650 | review: merge |
| `taxi` | `taksi` | 649 | review: merge |
| `juotava` | `juoda` | 647 | review: merge |
| `liikenneturva` | `Liikenneturva` | 646 | review: merge |
| `ratki` | `ratketa` | 644 | review: merge |
| `uumen` | `uumenet` | 643 | review: merge |
| `ovh` | `ohjevähittäishinta` | 641 | review: merge |
| `pidettävä` | `pitää` | 641 | review: merge |
| `huomioonottaa` | `ottaa` | 635 | review: merge |
| `pidempiaikainen` | `pitkäaikainen` | 635 | review: merge |
| `kolmi` | `kolme` | 630 | review: merge |
| `riki` | `rikki` | 629 | review: merge |
| `tieltä` | `tie` | 629 | review: merge |
| `sänkyä` | `sänky` | 628 | review: merge |
| `toiseksi` | `toinen` | 628 | review: merge |
| `combo` | `kombo` | 626 | review: merge |
| `määräämä` | `määrätä` | 625 | review: merge |
| `jaettaa` | `jakaa` | 622 | review: merge |
| `raito` | `raita` | 621 | review: merge |
| `anteeksiantaa` | `anteeksianto` | 620 | review: merge |
| `merki` | `merkki` | 620 | review: merge |
| `pyh` | `pyhä` | 620 | review: merge |
| `sisimmässä` | `sisin` | 619 | review: merge |
| `symposiumi` | `symposium` | 619 | review: merge |
| `karkoittaa` | `karkottaa` | 618 | review: merge |
| `piirteinen` | `piirre` | 618 | review: merge |
| `kokoama` | `koota` | 617 | review: merge |
| `haura` | `hauras` | 614 | review: merge |
| `käyttämä` | `käyttää` | 614 | review: merge |
| `suhta` | `sinä` | 614 | review: merge |
| `mISTÄ` | `mikä` | 613 | review: merge |
| `sukkahousu` | `sukkahousut` | 612 | review: merge |
| `happama` | `hapan` | 611 | review: merge |
| `merkintö` | `merkintä` | 611 | review: merge |
| `hajoittaa` | `hajottaa` | 609 | review: merge |
| `kirjotella` | `kirjoitella` | 609 | review: merge |
| `Osata` | `osata` | 608 | review: merge |
| `Palata` | `palata` | 608 | review: merge |
| `kohuta` | `kohuttu` | 605 | review: merge |
| `erikois` | `erikoinen` | 604 | review: merge |
| `pelea` | `peli` | 604 | review: merge |
| `tutua` | `tuttu` | 601 | review: merge |
| `tekevä` | `tehdä` | 598 | review: merge |
| `farkku` | `farkut` | 597 | review: merge |
| `louhi` | `louhia` | 596 | review: merge |
| `jäänti` | `jäädä` | 595 | review: merge |
| `mITÄ` | `mikä` | 595 | review: merge |
| `ongelmi` | `ongelma` | 593 | review: merge |
| `energi` | `energia` | 592 | review: merge |
| `kuuntelea` | `kuunnella` | 590 | review: merge |
| `näytteleä` | `näytellä` | 590 | review: merge |
| `Päästä` | `päästä` | 589 | review: merge |
| `oppaa` | `opas` | 589 | review: merge |
| `vanhemmilta` | `vanhempi` | 589 | review: merge |
| `asennettapa` | `asentaa` | 588 | review: merge |
| `iätä` | `ikä` | 588 | review: merge |
| `kotosa` | `kotosalla` | 587 | review: merge |
| `puettaa` | `pukea` | 585 | review: merge |
| `Missä` | `missä` | 584 | review: merge |
| `jonkunlainen` | `jonkinlainen` | 584 | review: merge |
| `tekemä` | `tehdä` | 582 | review: merge |
| `kuli` | `kulkea` | 580 | review: merge |
| `itsestäänselvä` | `itsestään selvä` | 579 | review: merge |
| `raa'a` | `raaka` | 578 | review: merge |
| `talonrakentaa` | `talonrakentaminen` | 578 | review: merge |
| `autoliitto` | `Autoliitto` | 576 | review: merge |
| `myytävä` | `myydä` | 576 | review: merge |
| `rempata` | `remppa` | 576 | review: merge |
| `sanottaa` | `sanoa` | 575 | review: merge |
| `Sisällä` | `sisällä` | 574 | review: merge |
| `sovellettapa` | `soveltaa` | 571 | review: merge |
| `kirjanpitola` | `kirjanpitolaki` | 567 | review: merge |
| `vastaantulla` | `vastaantuleva` | 565 | review: merge |
| `kuvia` | `kuva` | 564 | review: merge |
| `lako` | `lakko` | 564 | review: merge |
| `semmonen` | `semmoinen` | 564 | review: merge |
| `käyttöö` | `käyttö` | 563 | review: merge |
| `ohjelmaa` | `ohjelma` | 562 | review: merge |
| `ruko` | `ruoka` | 562 | review: merge |
| `virtaaa` | `virrata` | 562 | review: merge |
| `hallintola` | `hallintolaki` | 560 | review: merge |
| `pelaava` | `pelata` | 559 | review: merge |
| `mura` | `muro` | 557 | review: merge |
| `pair` | `au pair` | 557 | review: merge |
| `kattoa` | `katsoa` | 556 | review: merge |
| `marras` | `marraskuu` | 556 | review: merge |
| `saatua` | `saada` | 556 | review: merge |
| `tonne` | `tontti` | 555 | review: merge |
| `yllin` | `yllin kyllin` | 555 | review: merge |
| `Tapa` | `tapa` | 553 | review: merge |
| `Yhdistää` | `yhdistää` | 553 | review: merge |
| `bloggaaa` | `blogata` | 553 | review: merge |
| `huomasia` | `huomata` | 553 | review: merge |
| `viis` | `viikset` | 553 | review: merge |
| `Kasvatus` | `kasvatus` | 551 | review: merge |
| `kuukautinen` | `kuukautiset` | 551 | review: merge |
| `tähdittämä` | `tähdittää` | 550 | review: merge |
| `Jokin` | `jokin` | 549 | review: merge |
| `palkitsea` | `palkita` | 547 | review: merge |
| `sidota` | `sitoa` | 546 | review: merge |
| `Tahtoa` | `tahtoa` | 543 | review: merge |
| `poli` | `poliklinikka` | 543 | review: merge |
| `putoama` | `pudota` | 542 | review: merge |
| `telefax` | `telefaksi` | 52 | review: merge |
| `nÄIN` | `näin` | 541 | review: merge |
| `Tosi` | `tosi` | 540 | review: merge |
| `asiakkailta` | `asiakas` | 540 | review: merge |
| `Käyttö` | `käyttö` | 538 | review: merge |
| `ilmennä` | `ilmetä` | 538 | review: merge |
| `alunperin` | `alun perin` | 536 | review: merge |
| `tokka` | `toinen` | 535 | review: merge |
| `kuninkaa` | `kuningas` | 533 | review: merge |
| `kutiaa` | `kutista` | 533 | review: merge |
| `Näet` | `näet` | 532 | review: merge |
| `VAAN` | `vaan` | 532 | review: merge |
| `haja` | `hajalle` | 532 | review: merge |
| `viri` | `viritä` | 532 | review: merge |
| `vuotiaille` | `vuotias` | 532 | review: merge |
| `ELI` | `eli` | 531 | review: merge |
| `kaupungi` | `kaupunki` | 530 | review: merge |
| `raiska` | `raiskata` | 530 | review: merge |
| `Joukossa` | `joukossa` | 527 | review: merge |
| `vissi` | `vissiin` | 527 | review: merge |
| `määrittelemä` | `määritellä` | 526 | review: merge |
| `näitä` | `tämä` | 523 | review: merge |
| `turpota` | `turvota` | 522 | review: merge |
| `vuotiaat` | `vuotias` | 522 | review: merge |
| `liittyvi` | `liittyä` | 520 | review: merge |
| `sovellettu` | `soveltaa` | 520 | review: merge |
| `turpoama` | `turvota` | 519 | review: merge |
| `tiima` | `tiimi` | 518 | review: merge |
| `tollainen` | `tuollainen` | 517 | review: merge |
| `varapj` | `varapuheenjohtaja` | 517 | review: merge |
| `käytettää` | `käyttää` | 516 | review: merge |
| `nytten` | `nyt` | 516 | review: merge |
| `potka` | `potkia` | 515 | review: merge |
| `ite` | `itse` | 512 | review: merge |
| `tehoinen` | `teho` | 511 | review: merge |
| `annettaa` | `antaa` | 509 | review: merge |
| `KÄYTTÖ` | `käyttö` | 508 | review: merge |
| `valehtelea` | `valehdella` | 508 | review: merge |
| `Yritys` | `yritys` | 506 | review: merge |
| `euroopas` | `Eurooppa` | 506 | review: merge |
| `englanninkieli` | `englanti` | 504 | review: merge |
| `hyppäää` | `hypätä` | 504 | review: merge |
| `osaamista` | `osaaminen` | 504 | review: merge |
| `kiro` | `kirota` | 503 | review: merge |
| `kumpuaa` | `kummuta` | 503 | review: merge |
| `uppoaa` | `upota` | 503 | review: merge |
| `eteneminen` | `edetä` | 502 | review: merge |
| `joutuisa` | `joutua` | 502 | review: merge |
| `saane` | `saada` | 501 | review: merge |
| `rikko` | `rikkoa` | 500 | review: merge |
| `jaettu` | `jakaa` | 499 | review: merge |
| `parana` | `parata` | 499 | review: merge |
| `iltanen` | `iltasella` | 498 | review: merge |
| `miehe` | `mies` | 498 | review: merge |
| `työttömyysturvala` | `työttömyysturvalaki` | 498 | review: merge |
| `tinata` | `tina` | 497 | review: merge |
| `velje` | `veli` | 497 | review: merge |
| `irtoaminen` | `irrota` | 495 | review: merge |
| `vertaaa` | `verrata` | 495 | review: merge |
| `karhe` | `karhea` | 494 | review: merge |
| `viikkoohjelma` | `viikko-ohjelma` | 494 | review: merge |
| `sinu` | `sinä` | 493 | review: merge |
| `älykkäämpä` | `älykäs` | 492 | review: merge |
| `Ensi` | `ensi` | 491 | review: merge |
| `vannoutua` | `vannoutunut` | 491 | review: merge |
| `heräte` | `herätä` | 489 | review: merge |
| `Allergia` | `allergia` | 488 | review: merge |
| `tämmönen` | `tämmöinen` | 488 | review: merge |
| `merkita` | `merkitä` | 485 | review: merge |
| `tällänen` | `tällainen` | 484 | review: merge |
| `jeesus` | `Jeesus` | 483 | review: merge |
| `Perhe` | `perhe` | 481 | review: merge |
| `hampain` | `hammas` | 481 | review: merge |
| `hoitoohjelma` | `hoito-ohjelma` | 481 | review: merge |
| `totuttu` | `tottua` | 481 | review: merge |
| `hampaita` | `hammas` | 479 | review: merge |
| `olas` | `olla` | 479 | review: merge |
| `synny` | `synty` | 479 | review: merge |
| `tekonen` | `tekoset` | 479 | review: merge |
| `sivulta` | `sivu` | 478 | review: merge |
| `Varaa` | `vara` | 476 | review: merge |
| `laajeneva` | `laajeta` | 475 | review: merge |
| `ohjaava` | `ohjata` | 474 | review: merge |
| `Elävä` | `elävä` | 472 | review: merge |
| `eng` | `englanti` | 472 | review: merge |
| `kehiä` | `kehittyä` | 472 | review: merge |
| `ruotsinkieli` | `ruotsi` | 472 | review: merge |
| `laadittu` | `laatia` | 471 | review: merge |
| `opittu` | `oppia` | 471 | review: merge |
| `tahdostaa` | `tahto` | 471 | review: merge |
| `velja` | `veli` | 471 | review: merge |
| `juoksla` | `juosta` | 468 | review: merge |
| `pidempään` | `pitkään` | 467 | review: merge |
| `voikka` | `voida` | 467 | review: merge |
| `Messu` | `messu` | 465 | review: merge |
| `käsiteltävä` | `käsitellä` | 463 | review: merge |
| `hampaa` | `hammas` | 462 | review: merge |
| `kokoonnumme` | `kokoontua` | 461 | review: merge |
| `laiho` | `laiha` | 458 | review: merge |
| `saatu` | `saada` | 458 | review: merge |
| `särä` | `särky` | 458 | review: merge |
| `jokapaikka` | `paikka` | 457 | review: merge |
| `niii` | `niin` | 457 | review: merge |
| `kiito` | `kiitos` | 456 | review: merge |
| `hallitsea` | `hallita` | 455 | review: merge |
| `niki` | `nikki` | 455 | review: merge |
| `myönnettää` | `myöntää` | 454 | review: merge |
| `esitteleä` | `esitellä` | 453 | review: merge |
| `liidin` | `liidi` | 453 | review: merge |
| `tikkurila` | `Tikkurila` | 453 | review: merge |
| `kilpailuu` | `kilpailu` | 452 | review: merge |
| `jotku` | `joku` | 451 | review: merge |
| `kerrottaa` | `kertoa` | 451 | review: merge |
| `silmälläpitää` | `pitää` | 451 | review: merge |
| `täst` | `tämä` | 451 | review: merge |
| `katoaminen` | `kadota` | 450 | review: merge |
| `suuhu` | `suu` | 450 | review: merge |
| `moottorinen` | `moottori` | 449 | review: merge |
| `rippe` | `rippeet` | 449 | review: merge |
| `lisärakentaa` | `lisärakentaminen` | 446 | review: merge |
| `merkinnä` | `merkintä` | 446 | review: merge |
| `mietittyä` | `miettiä` | 446 | review: merge |
| `niissä` | `se` | 445 | review: merge |
| `raiku` | `raikua` | 444 | review: merge |
| `naara` | `naaras` | 443 | review: merge |
| `senkä` | `se` | 443 | review: merge |
| `sellanen` | `sellainen` | 442 | review: merge |
| `heite` | `heitteille` | 441 | review: merge |
| `kerrottava` | `kertoa` | 441 | review: merge |
| `lumen` | `luumen` | 192 | review: merge |
| `oliskohan` | `olla` | 440 | review: merge |
| `tavoittee` | `tavoite` | 440 | review: merge |
| `päinen` | `pää` | 439 | review: merge |
| `vaa'a` | `vaaka` | 439 | review: merge |
| `Ajat` | `aika` | 436 | review: merge |
| `senverran` | `verran` | 436 | review: merge |
| `skripta` | `skripti` | 435 | review: merge |
| `annettapa` | `antaa` | 432 | review: merge |
| `revittä` | `repiä` | 432 | review: merge |
| `heikompa` | `heikko` | 431 | review: merge |
| `kriisima` | `kriisimaa` | 431 | review: merge |
| `likoaa` | `liota` | 431 | review: merge |
| `saappa` | `saapas` | 431 | review: merge |
| `haluinen` | `haluta` | 430 | review: merge |
| `työstä` | `työ` | 430 | review: merge |
| `yHDESSÄ` | `yhdessä` | 429 | review: merge |
| `ryntäät` | `rynnätä` | 428 | review: merge |
| `toti` | `todeta` | 428 | review: merge |
| `pyörteissä` | `pyörre` | 427 | review: merge |
| `valveutua` | `valveutunut` | 427 | review: merge |
| `myytää` | `myydä` | 426 | review: merge |
| `yhden` | `yksi` | 426 | review: merge |
| `hyviä` | `hyvä` | 425 | review: merge |
| `kehoittaa` | `kehottaa` | 425 | review: merge |
| `kerrotko` | `kertoa` | 425 | review: merge |
| `natsa` | `natsata` | 425 | review: merge |
| `ohjeita` | `ohje` | 425 | review: merge |
| `paranea` | `parata` | 425 | review: merge |
| `alottaa` | `aloittaa` | 424 | review: merge |
| `latta` | `latte` | 423 | review: merge |
| `paljoo` | `paljon` | 423 | review: merge |
| `ylimpänä` | `ylin` | 423 | review: merge |
| `Jos` | `jos` | 422 | review: merge |
| `mihinkin` | `mikin` | 422 | review: merge |
| `Valkoinen` | `valkoinen` | 420 | review: merge |
| `miu` | `minä` | 420 | review: merge |
| `läheisiä` | `läheinen` | 419 | review: merge |
| `hankittaa` | `hankkia` | 418 | review: merge |
| `tEE` | `tehdä` | 418 | review: merge |
| `tue` | `tuki` | 418 | review: merge |
| `kerättää` | `kerätä` | 417 | review: merge |
| `kirveellä` | `kirves` | 417 | review: merge |
| `sorru` | `sortua` | 417 | review: merge |
| `syvemmällä` | `syvällä` | 417 | review: merge |
| `syvemmältä` | `syvä` | 417 | review: merge |
| `varustetu` | `varustaa` | 417 | review: merge |
| `Oma` | `oma` | 416 | review: merge |
| `haltu` | `haltuun` | 416 | review: merge |
| `muutosjohtaa` | `muutosjohtaminen` | 415 | review: merge |
| `nouseva` | `nousta` | 415 | review: merge |
| `paheneminen` | `paheta` | 415 | review: merge |
| `tekemistä` | `tehdä` | 415 | review: merge |
| `lISÄÄ` | `lisää` | 414 | review: merge |
| `mietitkö` | `miettiä` | 414 | review: merge |
| `poste` | `posti` | 414 | review: merge |
| `väheneminen` | `vähetä` | 414 | review: merge |
| `käytö` | `käytössä` | 413 | review: merge |
| `Tuen` | `tuki` | 412 | review: merge |
| `asuntosijoittaa` | `asuntosijoittaminen` | 412 | review: merge |
| `kättään` | `käsi` | 412 | review: merge |
| `Kattaa` | `kattava` | 409 | review: merge |
| `helpomma` | `helppo` | 409 | review: merge |
| `ruua` | `ruoka` | 409 | review: merge |
| `ainu` | `ainut` | 407 | review: merge |
| `raikkautta` | `raikkaus` | 407 | review: merge |
| `tarvitsa` | `tarvita` | 407 | review: merge |
| `tietojohtaa` | `tietojohtaminen` | 407 | review: merge |
| `ehkäiseminen` | `ehkäistä` | 405 | review: merge |
| `lankeaa` | `langeta` | 405 | review: merge |
| `rupes` | `ruveta` | 405 | review: merge |
| `työkykyjohtaa` | `työkykyjohtaminen` | 405 | review: merge |
| `Palvelus` | `palvelu` | 404 | review: merge |
| `tavattaa` | `tavata` | 404 | review: merge |
| `useammin` | `usein` | 403 | review: merge |
| `kertoimia` | `kerroin` | 401 | review: merge |
| `hape` | `happi` | 400 | review: merge |
| `jommankumma` | `jompikumpi` | 398 | review: merge |
| `laajenea` | `laajeta` | 398 | review: merge |
| `reippaa` | `reipas` | 398 | review: merge |
| `sääellä` | `säädellä` | 398 | review: merge |
| `tärkeimmä` | `tärkeä` | 398 | review: merge |
| `pitempä` | `pitkä` | 397 | review: merge |
| `ELYkeskus` | `ELY-keskus` | 396 | review: merge |
| `halaja` | `halajaa` | 396 | review: merge |
| `kiinostaa` | `kiinnostaa` | 396 | review: merge |
| `Suhteen` | `suhteen` | 395 | review: merge |
| `alkoholila` | `alkoholilaki` | 395 | review: merge |
| `pääsemä` | `päästä` | 395 | review: merge |
| `kolmanne` | `kolmas` | 393 | review: merge |
| `puhelima` | `puhelin` | 393 | review: merge |
| `saami` | `saada` | 393 | review: merge |
| `osainen` | `osata` | 392 | review: merge |
| `sidottu` | `sitoa` | 391 | review: merge |
| `voinen` | `voida` | 391 | review: merge |
| `kohtaaa` | `kohdata` | 390 | review: merge |
| `kyniä` | `kynä` | 390 | review: merge |
| `tiiviimpä` | `tiivis` | 390 | review: merge |
| `kiipeää` | `kiivetä` | 389 | review: merge |
| `tekemi` | `tehdä` | 389 | review: merge |
| `jäätä` | `jäädä` | 388 | review: merge |
| `kyljes` | `kylki` | 388 | review: merge |
| `Laina` | `laina` | 387 | review: merge |
| `tanka` | `tanko` | 387 | review: merge |
| `tv:s` | `tv` | 387 | review: merge |
| `työntekijö` | `työntekijä` | 387 | review: merge |
| `Osallistumis` | `osallistua` | 386 | review: merge |
| `pikaviestiä` | `pikaviesti` | 386 | review: merge |
| `eläi` | `eläin` | 385 | review: merge |
| `suunnittelea` | `suunnitella` | 385 | review: merge |
| `tommonen` | `tuommoinen` | 385 | review: merge |
| `vaahtoaa` | `vaahdota` | 385 | review: merge |
| `säädetty` | `säätää` | 384 | review: merge |
| `TVohjelma` | `tv-ohjelma` | 383 | review: merge |
| `mähkä` | `minä` | 383 | review: merge |
| `raskaamma` | `raskas` | 383 | review: merge |
| `tuottei` | `tuote` | 383 | review: merge |
| `kanariansaari` | `Kanariansaaret` | 382 | review: merge |
| `kysytty` | `kysyä` | 382 | review: merge |
| `vuokatti` | `Vuokatti` | 381 | review: merge |
| `riippuva` | `riippua` | 380 | review: merge |
| `valitu` | `valita` | 380 | review: merge |
| `myöhemmällä` | `myöhäinen` | 379 | review: merge |
| `tiedäthän` | `tietää` | 379 | review: merge |
| `forum` | `foorumi` | 378 | review: merge |
| `kiiri` | `kiiriä` | 378 | review: merge |
| `nautittu` | `nauttia` | 378 | review: merge |
| `pissi` | `pissiä` | 378 | review: merge |
| `Kilpa` | `kilpa` | 377 | review: merge |
| `omakoti` | `omakotitalo` | 377 | review: merge |
| `pitkiäkin` | `pitkä` | 377 | review: merge |
| `rakennetda` | `rakentaa` | 377 | review: merge |
| `Henkilöstö` | `henkilöstö` | 376 | review: merge |
| `ompele` | `ommel` | 376 | review: merge |
| `tuettu` | `tukea` | 376 | review: merge |
| `veden` | `vesi` | 376 | review: merge |
| `muilt` | `muu` | 375 | review: merge |
| `pello` | `pelto` | 375 | review: merge |
| `tarkata` | `tarkka` | 375 | review: merge |
| `apple` | `Apple` | 374 | review: merge |
| `lämpimä` | `lämmin` | 374 | review: merge |
| `realityä` | `reality` | 374 | review: merge |
| `ovathan` | `olla` | 373 | review: merge |
| `paikko` | `paikka` | 373 | review: merge |
| `pyyhkäisemä` | `pyyhkäistä` | 373 | review: merge |
| `arvottu` | `arpoa` | 372 | review: merge |
| `jumalinen` | `jumala` | 372 | review: merge |
| `lähtis` | `lähteä` | 372 | review: merge |
| `menisi` | `mennä` | 372 | review: merge |
| `anneta` | `antaa` | 371 | review: merge |
| `sivustolta` | `sivusto` | 371 | review: merge |
| `erityispiirteinen` | `erityispiirre` | 370 | review: merge |
| `rakensi` | `rakentaa` | 370 | review: merge |
| `rintafile` | `rintafilee` | 370 | review: merge |
| `Kattta` | `kattava` | 369 | review: merge |
| `vaihdettaa` | `vaihtaa` | 369 | review: merge |
| `jtn` | `jokin` | 368 | review: merge |
| `Tuleva` | `tuleva` | 367 | review: merge |
| `järjestetty` | `järjestää` | 367 | review: merge |
| `talko` | `talkoot` | 367 | review: merge |
| `Alkaa` | `alkaa` | 366 | review: merge |
| `ehditään` | `ehtiä` | 366 | review: merge |
| `mISSÄ` | `missä` | 366 | review: merge |
| `bilei` | `bileet` | 365 | review: merge |
| `bloggaaminen` | `blogata` | 365 | review: merge |
| `nukula` | `nukkua` | 365 | review: merge |
| `pidettää` | `pitää` | 365 | review: merge |
| `puhtaamma` | `puhdas` | 365 | review: merge |
| `väärennettyjä` | `väärentää` | 365 | review: merge |
| `linkkiä` | `linkki` | 364 | review: merge |
| `milj` | `miljoona` | 364 | review: merge |
| `omaaa` | `omata` | 363 | review: merge |
| `työaikala` | `työaikalaki` | 363 | review: merge |
| `älykkää` | `älykäs` | 363 | review: merge |
| `kokosi` | `koota` | 362 | review: merge |
| `maalaisliitto` | `Maalaisliitto` | 362 | review: merge |
| `työmarkkinatuen` | `työmarkkinatuki` | 361 | review: merge |
| `Kieli` | `kieli` | 360 | review: merge |
| `aja` | `aika` | 360 | review: merge |
| `voisiko` | `voida` | 360 | review: merge |
| `epämuodostua` | `epämuodostunut` | 359 | review: merge |
| `huolehti` | `huolehtia` | 359 | review: merge |
| `ompa` | `olla` | 359 | review: merge |
| `korkola` | `korkolaki` | 358 | review: merge |
| `ollea` | `olla` | 358 | review: merge |
| `tykkää` | `tykätä` | 358 | review: merge |
| `arje` | `arki` | 357 | review: merge |
| `kelta` | `kello` | 357 | review: merge |
| `noudettapa` | `noutaa` | 357 | review: merge |
| `ohuempa` | `ohut` | 357 | review: merge |
| `vihki` | `vihkiä` | 357 | review: merge |
| `ainaski` | `ainakin` | 356 | review: merge |
| `saaha` | `saada` | 356 | review: merge |
| `tiedättehän` | `tietää` | 356 | review: merge |
| `KOTIIN` | `kotiin` | 355 | review: merge |
| `HOITO` | `hoito` | 354 | review: merge |
| `ensivuosi` | `vuosi` | 354 | review: merge |
| `halutessanne` | `haluta` | 354 | review: merge |
| `mökä` | `mökki` | 354 | review: merge |
| `olle` | `olla` | 354 | review: merge |
| `kerkiää` | `keritä` | 353 | review: merge |
| `räike` | `räikeä` | 353 | review: merge |
| `saatapa` | `saada` | 352 | review: merge |
| `uhku` | `uhkua` | 352 | review: merge |
| `Kunta` | `kunta` | 351 | review: merge |
| `bossa` | `bossi` | 351 | review: merge |
| `käyte` | `käyttää` | 351 | review: merge |
| `punka` | `punk` | 351 | review: merge |
| `puskin` | `puska` | 351 | review: merge |
| `jäähdyttimen` | `jäähdytin` | 350 | review: merge |
| `kuulkaas` | `kuulla` | 350 | review: merge |
| `kaipaava` | `kaivata` | 349 | review: merge |
| `maalia` | `maali` | 349 | review: merge |
| `senkin` | `se` | 349 | review: merge |
| `ammuttaa` | `ampua` | 348 | review: merge |
| `katteli` | `katsella` | 348 | review: merge |
| `kysytkä` | `kysyä` | 348 | review: merge |
| `sijaitsevissa` | `sijaita` | 348 | review: merge |
| `uude` | `uusi` | 348 | review: merge |
| `hankittu` | `hankkia` | 347 | review: merge |
| `parhaimpa` | `paras` | 347 | review: merge |
| `työpaika` | `työpaikka` | 347 | review: merge |
| `töinen` | `työ` | 347 | review: merge |
| `kansainliitto` | `Kansainliitto` | 346 | review: merge |
| `laimi` | `laimea` | 346 | review: merge |
| `lyhyemmä` | `lyhyt` | 346 | review: merge |
| `tälläkerta` | `kerta` | 346 | review: merge |
| `ahvenfile` | `ahvenfilee` | 345 | review: merge |
| `aiottu` | `aikoa` | 345 | review: merge |
| `mainitu` | `mainita` | 345 | review: merge |
| `oppiminen` | `oppia` | 345 | review: merge |
| `puhtain` | `puhdas` | 345 | review: merge |
| `yleis` | `yleinen` | 345 | review: merge |
| `haluais` | `haluta` | 344 | review: merge |
| `nautita` | `nauttia` | 344 | review: merge |
| `näinolla` | `näin ollen` | 344 | review: merge |
| `palkitseminen` | `palkita` | 344 | review: merge |
| `lippupiste` | `Lippupiste` | 343 | review: merge |
| `ry:stä` | `ry` | 343 | review: merge |
| `vko` | `viikko` | 343 | review: merge |
| `karheta` | `karhea` | 342 | review: merge |
| `työntekijöidemme` | `työntekijä` | 342 | review: merge |
| `käytöksellä` | `käytös` | 341 | review: merge |
| `lataaa` | `ladata` | 340 | review: merge |
| `tarvitsema` | `tarvita` | 340 | review: merge |
| `useita` | `usea` | 340 | review: merge |
| `kuopia` | `Kuopio` | 339 | review: merge |
| `tulkka` | `tulkki` | 338 | review: merge |
| `valtaama` | `vallata` | 338 | review: merge |
| `kuvaaa` | `kuvaava` | 337 | review: merge |
| `aihee` | `aihe` | 336 | review: merge |
| `itelle` | `itse` | 336 | review: merge |
| `valmistetu` | `valmistaa` | 336 | review: merge |
| `vrk` | `vuorokausi` | 336 | review: merge |
| `immeinen` | `ihminen` | 335 | review: merge |
| `julkaistava` | `julkaista` | 335 | review: merge |
| `oltais` | `olla` | 335 | review: merge |
| `taloussanoma` | `Taloussanomat` | 335 | review: merge |
| `keikko` | `keikka` | 334 | review: merge |
| `minnekä` | `minnekään` | 334 | review: merge |
| `revitä` | `repiä` | 334 | review: merge |
| `sisimpää` | `sisin` | 334 | review: merge |
| `tilintarkastamatoa` | `tilintarkastamaton` | 334 | review: merge |
| `irto` | `irrota` | 332 | review: merge |
| `kyttäää` | `kytätä` | 332 | review: merge |
| `minut` | `minä` | 332 | review: merge |
| `nuolinäppäimä` | `nuolinäppäin` | 332 | review: merge |
| `osala` | `osata` | 332 | review: merge |
| `perhettä` | `perhe` | 332 | review: merge |
| `aleneva` | `aleta` | 331 | review: merge |
| `alkeis` | `alkeet` | 331 | review: merge |
| `metsähallitus` | `Metsähallitus` | 331 | review: merge |
| `raskaampa` | `raskas` | 331 | review: merge |
| `suotaa` | `suoda` | 331 | review: merge |
| `tykkäää` | `tykätä` | 330 | review: merge |
| `MUUTA` | `muu` | 329 | review: merge |
| `Seurauksena` | `seuraus` | 329 | review: merge |
| `lähetettää` | `lähettää` | 329 | review: merge |
| `pojalle` | `poika` | 329 | review: merge |
| `pusta` | `pusla` | 329 | review: merge |
| `uutis` | `uutinen` | 329 | review: merge |
| `valko` | `valkoinen` | 329 | review: merge |
| `ajankohtaispäiv` | `ajankohtaispäivä` | 328 | review: merge |
| `kgKokonaisa` | `kokonaismassa` | 328 | review: merge |
| `kuules` | `kuulla` | 328 | review: merge |
| `maaseutuvirasto` | `Maaseutuvirasto` | 328 | review: merge |
| `ovatka` | `olla` | 328 | review: merge |
| `pensa` | `pensas` | 328 | review: merge |
| `tehtävää` | `tehtävä` | 328 | review: merge |
| `yhteis` | `yhteinen` | 328 | review: merge |
| `heikkeneminen` | `heiketä` | 327 | review: merge |
| `kannattavastaa` | `kannattavasti` | 327 | review: merge |
| `katoaa` | `kadota` | 327 | review: merge |
| `keräämiä` | `kerätä` | 327 | review: merge |
| `kysymä` | `kysyä` | 327 | review: merge |
| `suviseura` | `suviseurat` | 327 | review: merge |
| `tarita` | `tarina` | 327 | review: merge |
| `toiminna` | `toiminta` | 327 | review: merge |
| `veljelle` | `veli` | 327 | review: merge |
| `infrarakentaa` | `infrarakentaminen` | 326 | review: merge |
| `kehoitus` | `kehotus` | 326 | review: merge |
| `minkä` | `mikä` | 326 | review: merge |
| `parha` | `paras` | 326 | review: merge |
| `hallintolainkäyttöla` | `hallintolainkäyttölaki` | 325 | review: merge |
| `kuvaa` | `kuvata` | 325 | review: merge |
| `oy:ssä` | `osakeyhtiö` | 325 | review: merge |
| `työtekijä` | `työntekijä` | 325 | review: merge |
| `varsoa` | `Varsova` | 325 | review: merge |
| `asiakkaita` | `asiakas` | 324 | review: merge |
| `epäilly` | `epäilty` | 324 | review: merge |
| `kotikentä` | `kotikenttä` | 324 | review: merge |
| `taukota` | `tauota` | 324 | review: merge |
| `hoideta` | `hoitaa` | 323 | review: merge |
| `huollettu` | `huoltaa` | 323 | review: merge |
| `perittää` | `periä` | 323 | review: merge |
| `muistattehan` | `muistaa` | 322 | review: merge |
| `syssyyn` | `syssy` | 322 | review: merge |
| `valittavana` | `valita` | 322 | review: merge |
| `Osa` | `osa` | 321 | review: merge |
| `Vanhus` | `vanhus` | 321 | review: merge |
| `Vastaava` | `vastaava` | 321 | review: merge |
| `etenemä` | `edetä` | 321 | review: merge |
| `oikia` | `oikea` | 321 | review: merge |
| `sääteleä` | `säädellä` | 321 | review: merge |
| `kAINUUN` | `Kainuu` | 320 | review: merge |
| `kehysriihen` | `kehysriihi` | 320 | review: merge |
| `munuais` | `munuainen` | 320 | review: merge |
| `viittaava` | `viitata` | 320 | review: merge |
| `MISTÄ` | `mikä` | 319 | review: merge |
| `sitra` | `Sitra` | 319 | review: merge |
| `tunnette` | `tuntea` | 319 | review: merge |
| `valitsemallata` | `valita` | 319 | review: merge |
| `Kiinteistö` | `kiinteistö` | 318 | review: merge |
| `Käsi` | `käsi` | 318 | review: merge |
| `heiko` | `heikko` | 318 | review: merge |
| `kaik` | `kaikki` | 318 | review: merge |
| `kertaaa` | `kerrata` | 318 | review: merge |
| `oonko` | `olla` | 318 | review: merge |
| `paikoilta` | `paikka` | 318 | review: merge |
| `palvelusta` | `palvelu` | 318 | review: merge |
| `siirrtää` | `siirtää` | 318 | review: merge |
| `turistaa` | `turisti` | 318 | review: merge |
| `Oppilas` | `oppilas` | 317 | review: merge |
| `nouseeko` | `nousta` | 317 | review: merge |
| `omie` | `oma` | 317 | review: merge |
| `rakente` | `rakenne` | 317 | review: merge |
| `aurinkorannikko` | `Aurinkorannikko` | 316 | review: merge |
| `hitaamma` | `hidas` | 316 | review: merge |
| `mielekkää` | `mielekäs` | 316 | review: merge |
| `käännyä` | `kääntyä` | 315 | review: merge |
| `liityä` | `liittyä` | 315 | review: merge |
| `muodo` | `muoto` | 315 | review: merge |
| `niisi` | `se` | 315 | review: merge |
| `oy:tä` | `osakeyhtiö` | 315 | review: merge |
| `ehkäiseä` | `ehkäistä` | 314 | review: merge |
| `ensikerta` | `kerta` | 314 | review: merge |
| `tyttäresi` | `tytär` | 314 | review: merge |
| `uudempa` | `uusi` | 314 | review: merge |
| `kansanterveyslaitos` | `Kansanterveyslaitos` | 313 | review: merge |
| `lupaama` | `luvata` | 313 | review: merge |
| `varus` | `varustaa` | 313 | review: merge |
| `tarkottaa` | `tarkoittaa` | 312 | review: merge |
| `yhdelläkään` | `yksi` | 312 | review: merge |
| `Senkin` | `se` | 311 | review: merge |
| `asuma` | `asua` | 311 | review: merge |
| `mietinki` | `miettiä` | 311 | review: merge |
| `ootrata` | `odottaa` | 311 | review: merge |
| `tiennyt` | `tietää` | 311 | review: merge |
| `vierata` | `vieras` | 311 | review: merge |
| `voitaisiinko` | `voida` | 311 | review: merge |
| `Aikana` | `aikana` | 310 | review: merge |
| `Kilpailu` | `kilpailu` | 310 | review: merge |
| `Kirjasto` | `kirjasto` | 310 | review: merge |
| `ampu` | `ampua` | 310 | review: merge |
| `sivuilla` | `sivu` | 310 | review: merge |
| `wanha` | `vanha` | 310 | review: merge |
| `Sulkea` | `sulkea` | 309 | review: merge |
| `voisika` | `voida` | 309 | review: merge |
| `yöpyminen` | `yöpyä` | 309 | review: merge |
| `brunette` | `brunetti` | 308 | review: merge |
| `paraneminen` | `parata` | 308 | review: merge |
| `loytyä` | `löytyä` | 307 | review: merge |
| `pakenea` | `paeta` | 307 | review: merge |
| `väheneä` | `vähetä` | 307 | review: merge |
| `kantaaottaa` | `kantaaottava` | 306 | review: merge |
| `vaihemaakuntaata` | `vaihemaakuntakaava` | 306 | review: merge |
| `ajatuksi` | `ajatus` | 305 | review: merge |
| `menevi` | `mennä` | 305 | review: merge |
| `videochat` | `videochatti` | 305 | review: merge |
| `helteellä` | `helle` | 304 | review: merge |
| `jalkainen` | `jalkaisin` | 304 | review: merge |
| `kerrota` | `kertoa` | 304 | review: merge |
| `tiesittekö` | `tietää` | 304 | review: merge |
| `tupakki` | `tupakka` | 304 | review: merge |
| `Tuo` | `tuo` | 303 | review: merge |
| `hoidaa` | `hoitaa` | 303 | review: merge |
| `lämpimämmä` | `lämmin` | 303 | review: merge |
| `muokkaaminen` | `muokata` | 303 | review: merge |
| `paikallis` | `paikallinen` | 303 | review: merge |
| `sisemmä` | `sisempi` | 303 | review: merge |
| `uudema` | `uusi` | 303 | review: merge |
| `yhteenliittää` | `yhteenliittäminen` | 303 | review: merge |
| `kertokaa` | `kertoa` | 302 | review: merge |
| `paikanpäälle` | `paikka` | 302 | review: merge |
| `tekemäs` | `tehdä` | 302 | review: merge |
| `toiminen` | `toimia` | 302 | review: merge |
| `viisaa` | `viisas` | 302 | review: merge |
| `värityskua` | `värityskuva` | 302 | review: merge |
| `alastoma` | `alaston` | 301 | review: merge |
| `ihmetteli` | `ihmetellä` | 301 | review: merge |
| `jääneestä` | `jäädä` | 301 | review: merge |
| `syötää` | `syötävä` | 301 | review: merge |
| `ylläoleva` | `yllä` | 301 | review: merge |
| `esseitä` | `essee` | 300 | review: merge |
| `mieluimmin` | `mieluiten` | 300 | review: merge |
| `palveli` | `palvelija` | 300 | review: merge |
| `prkl` | `perkele` | 300 | review: merge |
| `tyttäre` | `tytär` | 300 | review: merge |
| `vakuudettoma` | `vakuudeton` | 300 | review: merge |
| `kehittyneempi` | `kehittynyt` | 299 | review: merge |
| `käyttämistä` | `käyttää` | 299 | review: merge |
| `maissa` | `maa` | 299 | review: merge |
| `näistäkin` | `tämä` | 299 | review: merge |
| `erityis` | `erityinen` | 298 | review: merge |
| `puheenolla` | `puhe` | 298 | review: merge |
| `putoaminen` | `pudota` | 298 | review: merge |
| `riff` | `riffi` | 298 | review: merge |
| `sarjasta` | `sarja` | 298 | review: merge |
| `Taide` | `taide` | 297 | review: merge |
| `kristus` | `Kristus` | 297 | review: merge |
| `ittensä` | `itse` | 296 | review: merge |
| `jossei` | `jos` | 296 | review: merge |
| `minu` | `minä` | 296 | review: merge |
| `pisimmä` | `pitkä` | 296 | review: merge |
| `TUTKIMUS` | `tutkimus` | 295 | review: merge |
| `Tapahtumaan` | `tapahtuma` | 295 | review: merge |
| `asumis` | `asuminen` | 295 | review: merge |
| `joudutte` | `joutua` | 295 | review: merge |
| `kämpä` | `kämppä` | 295 | review: merge |
| `meil` | `me` | 295 | review: merge |
| `mitoilta` | `mitta` | 295 | review: merge |
| `parhaiksi` | `paras` | 295 | review: merge |
| `tavoitteena` | `tavoite` | 295 | review: merge |
| `halua` | `haluta` | 294 | review: merge |
| `kerropa` | `kertoa` | 294 | review: merge |
| `kodista` | `koti` | 294 | review: merge |
| `käytätte` | `käyttää` | 294 | review: merge |
| `sarvinen` | `sarvi` | 294 | review: merge |
| `tehtyine` | `tehdä` | 294 | review: merge |
| `uskallanko` | `uskaltaa` | 294 | review: merge |
| `ihmettelemä` | `ihmetellä` | 293 | review: merge |
| `konsolidoitu` | `konsolidoida` | 293 | review: merge |
| `lampaa` | `lammas` | 293 | review: merge |
| `tarjoaa` | `tarjota` | 293 | review: merge |
| `aluekehittää` | `aluekehittäminen` | 292 | review: merge |
| `asiakkaalle` | `asiakas` | 292 | review: merge |
| `paahdaa` | `paahtaa` | 292 | review: merge |
| `pose` | `poski` | 292 | review: merge |
| `suvussa` | `suku` | 292 | review: merge |
| `välimuistaa` | `välimuisti` | 292 | review: merge |
| `Valta` | `valta` | 291 | review: merge |
| `muidenka` | `muu` | 291 | review: merge |
| `ostokäyttäytyä` | `ostokäyttäytyminen` | 291 | review: merge |
| `pelkäämättä` | `pelätä` | 291 | review: merge |
| `meneminen` | `mennä` | 290 | review: merge |
| `neli` | `neljä` | 290 | review: merge |
| `niiku` | `niin kuin` | 290 | review: merge |
| `ootteko` | `olla` | 290 | review: merge |
| `työturvallisuuskeskus` | `Työturvallisuuskeskus` | 290 | review: merge |
| `kaupasta` | `kauppa` | 289 | review: merge |
| `kauppata` | `kaupata` | 289 | review: merge |
| `kokoaminen` | `koota` | 289 | review: merge |
| `pitempiaikainen` | `pitkäaikainen` | 289 | review: merge |
| `puolessavälissä` | `puoliväli` | 289 | review: merge |
| `saikka` | `saikku` | 289 | review: merge |
| `strategi` | `strategia` | 289 | review: merge |
| `isännä` | `isäntä` | 288 | review: merge |
| `käytetäänkö` | `käyttää` | 288 | review: merge |
| `omaava` | `omata` | 288 | review: merge |
| `puin` | `pukea` | 288 | review: merge |
| `rekisteröidy` | `rekisteröity` | 288 | review: merge |
| `stressaaa` | `stressaava` | 288 | review: merge |
| `ylimääränen` | `ylimääräinen` | 288 | review: merge |
| `katsokaa` | `katsoa` | 287 | review: merge |
| `tuottee` | `tuote` | 287 | review: merge |
| `kehenkä` | `kukaan` | 286 | review: merge |
| `leikkaava` | `leikata` | 286 | review: merge |
| `lyhyi` | `lyhyt` | 286 | review: merge |
| `suurinosa` | `osa` | 286 | review: merge |
| `syvempää` | `syvä` | 286 | review: merge |
| `Rakennerahastoohjelma` | `rakennerahasto-ohjelma` | 285 | review: merge |
| `jotaki` | `jokin` | 285 | review: merge |
| `järjestämislain` | `järjestämislaki` | 285 | review: merge |
| `kuulema` | `kuulla` | 285 | review: merge |
| `lastensuojelulain` | `lastensuojelulaki` | 285 | review: merge |
| `oletkos` | `olla` | 285 | review: merge |
| `tulvilla` | `tulvillaan` | 285 | review: merge |
| `korkeussäätää` | `korkeussäädettävä` | 284 | review: merge |
| `olkoon` | `olla` | 284 | review: merge |
| `haluaisitte` | `haluta` | 283 | review: merge |
| `kuunteli` | `kuunnella` | 283 | review: merge |
| `tiluksilleen` | `tilukset` | 283 | review: merge |
| `tunnistautuminen` | `tunnistautua` | 283 | review: merge |
| `työskenteleä` | `työskennellä` | 283 | review: merge |
| `vastapäivä` | `vastapäivään` | 283 | review: merge |
| `elektro` | `elektroni` | 282 | review: merge |
| `lisukkeena` | `lisuke` | 282 | review: merge |
| `mittaava` | `mitata` | 282 | review: merge |
| `näy` | `näky` | 282 | review: merge |
| `toiminnalle` | `toiminta` | 282 | review: merge |
| `tuultaa` | `tuulettaa` | 282 | review: merge |
| `kiusaaminen` | `kiusata` | 281 | review: merge |
| `bileitä` | `bileet` | 280 | review: merge |
| `hankaava` | `hangata` | 280 | review: merge |
| `kuittailea` | `kuittailla` | 280 | review: merge |
| `makaava` | `maata` | 280 | review: merge |
| `muutaku` | `kuin` | 280 | review: merge |
| `söitä` | `syödä` | 280 | review: merge |
| `voimaantulla` | `tulla` | 280 | review: merge |
| `Lapsi` | `lapsi` | 279 | review: merge |
| `helpoimma` | `helppo` | 279 | review: merge |
| `ilmastoohjelma` | `ilmasto-ohjelma` | 279 | review: merge |
| `kertoo` | `kertoa` | 279 | review: merge |
| `kirjotus` | `kirjoitus` | 279 | review: merge |
| `kohdla` | `kohdemaa` | 279 | review: merge |
| `kumottaa` | `kumota` | 279 | review: merge |
| `poikkeaminen` | `poiketa` | 279 | review: merge |
| `asunnostaa` | `asunto` | 278 | review: merge |
| `kohtaava` | `kohdata` | 278 | review: merge |
| `kävis` | `käydä` | 278 | review: merge |
| `pyöristetä` | `pyöristää` | 278 | review: merge |
| `sikiää` | `sikiä` | 278 | review: merge |
| `tulea` | `tuleva` | 278 | review: merge |
| `tyypi` | `tyyppi` | 278 | review: merge |
| `keskitytä` | `keskittyä` | 277 | review: merge |
| `muutua` | `muuttua` | 277 | review: merge |
| `pienempä` | `pieni` | 277 | review: merge |
| `pitempää` | `pitkä` | 277 | review: merge |
| `valke` | `valjeta` | 277 | review: merge |
| `Asunto` | `asunto` | 276 | review: merge |
| `elintarvikela` | `elintarvikelaki` | 276 | review: merge |
| `hyökkäämä` | `hyökätä` | 276 | review: merge |
| `kuinen` | `kuinka` | 276 | review: merge |
| `loia` | `luoda` | 276 | review: merge |
| `lämpene` | `lämmetä` | 276 | review: merge |
| `ohjelmi` | `ohjelma` | 276 | review: merge |
| `sivustolla` | `sivusto` | 276 | review: merge |
| `katoama` | `kadota` | 275 | review: merge |
| `liittyvä` | `liittyä` | 275 | review: merge |
| `esittämä` | `esittää` | 274 | review: merge |
| `huomioitava` | `huomioida` | 274 | review: merge |
| `luntta` | `lumi` | 274 | review: merge |
| `niet` | `se` | 274 | review: merge |
| `takautua` | `takautuva` | 274 | review: merge |
| `kaupanpäälle` | `kaupan päälle` | 273 | review: merge |
| `loppujenlopuksi` | `loppujen lopuksi` | 273 | review: merge |
| `maattaa` | `maa` | 273 | review: merge |
| `myönnetty` | `myöntää` | 273 | review: merge |
| `toiseenkin` | `toinen` | 273 | review: merge |
| `tänäpänä` | `tänään` | 273 | review: merge |
| `valitsema` | `valita` | 273 | review: merge |
| `gastronomi` | `gastronomia` | 272 | review: merge |
| `kalliimpi` | `kallis` | 272 | review: merge |
| `kystä` | `kysäistä` | 272 | review: merge |
| `sijainnilta` | `sijainti` | 272 | review: merge |
| `terveempä` | `terve` | 272 | review: merge |
| `LIIKUNTA` | `liikunta` | 271 | review: merge |
| `haluamiaa` | `haluta` | 271 | review: merge |
| `minkähä` | `mikä` | 271 | review: merge |
| `rupeaa` | `ruveta` | 271 | review: merge |
| `sloga` | `slogan` | 271 | review: merge |
| `tapahtumaan` | `tapahtuma` | 271 | review: merge |
| `empä` | `ei` | 270 | review: merge |
| `käsitteleminen` | `käsitellä` | 270 | review: merge |
| `kävit` | `käydä` | 270 | review: merge |
| `nautia` | `nauttia` | 270 | review: merge |
| `osaaa` | `osaaminen` | 270 | review: merge |
| `ova` | `olla` | 270 | review: merge |
| `rohkaisla` | `rohkaiseva` | 270 | review: merge |
| `vastaaa` | `vastaava` | 270 | review: merge |
| `Sisältää` | `sisällä` | 269 | review: merge |
| `ghetto` | `getto` | 269 | review: merge |
| `lyhin` | `lyhyt` | 269 | review: merge |
| `itekki` | `itse` | 268 | review: merge |
| `jonkinverran` | `verran` | 268 | review: merge |
| `kauneimmilla` | `kaunis` | 268 | review: merge |
| `kokonaisa` | `kokonaismassa` | 268 | review: merge |
| `niille` | `se` | 268 | review: merge |
| `paika` | `paikka` | 268 | review: merge |
| `revittää` | `repiä` | 268 | review: merge |
| `suhtea` | `suhde` | 268 | review: merge |
| `tykkääa` | `tykätä` | 268 | review: merge |
| `Hyvä` | `hyvä` | 267 | review: merge |
| `joilta` | `jokin` | 267 | review: merge |
| `kisaa` | `kisa` | 267 | review: merge |
| `kmhuippunopeus` | `huippunopeus` | 267 | review: merge |
| `milläs` | `mikä` | 267 | review: merge |
| `puoleenväliin` | `puoliväli` | 267 | review: merge |
| `sidottuna` | `sitoa` | 267 | review: merge |
| `tekemällä` | `tehdä` | 267 | review: merge |
| `vaati` | `vaatia` | 267 | review: merge |
| `loukkaaminen` | `loukata` | 266 | review: merge |
| `mulle` | `minä` | 266 | review: merge |
| `rupea` | `ruveta` | 266 | review: merge |
| `tarkoituksenani` | `tarkoitus` | 266 | review: merge |
| `Pankki` | `pankki` | 265 | review: merge |
| `laitteeseesi` | `laite` | 265 | review: merge |
| `show'n` | `show` | 265 | review: merge |
| `vetota` | `vedota` | 265 | review: merge |
| `kaiuttia` | `kaiutin` | 264 | review: merge |
| `sidottaa` | `sitoa` | 264 | review: merge |
| `teitä` | `te` | 264 | review: merge |
| `Aamu` | `aamu` | 263 | review: merge |
| `käytetäänkin` | `käyttää` | 263 | review: merge |
| `sidottua` | `sitoa` | 263 | review: merge |
| `taipala` | `taival` | 263 | review: merge |
| `kanafile` | `kanafilee` | 262 | review: merge |
| `parhaimma` | `paras` | 262 | review: merge |
| `peitta` | `peitto` | 262 | review: merge |
| `saranat` | `sarana` | 262 | review: merge |
| `tästähän` | `tämä` | 262 | review: merge |
| `vantti` | `vanne` | 262 | review: merge |
| `hillitsea` | `hillitä` | 261 | review: merge |
| `kertokaas` | `kertoa` | 261 | review: merge |
| `siistia` | `siistiä` | 261 | review: merge |
| `tähtäää` | `tähdätä` | 261 | review: merge |
| `Kautta` | `kautta` | 260 | review: merge |
| `Tehtävien` | `tehtävä` | 260 | review: merge |
| `kankaa` | `kangas` | 260 | review: merge |
| `kristity` | `kristitty` | 260 | review: merge |
| `vaihtoohjelma` | `vaihto-ohjelma` | 260 | review: merge |
| `Voimaantulo` | `voimaantulo` | 259 | review: merge |
| `ammattillinen` | `ammatillinen` | 259 | review: merge |
| `hyppäämä` | `hypätä` | 259 | review: merge |
| `kenttää` | `kenttä` | 259 | review: merge |
| `koulutukselta` | `koulutus` | 259 | review: merge |
| `pienin` | `pieni` | 259 | review: merge |
| `tehtaa` | `tehdas` | 259 | review: merge |
| `tietyltä` | `tietty` | 259 | review: merge |
| `Aurinko` | `aurinko` | 258 | review: merge |
| `auringo` | `aurinko` | 258 | review: merge |
| `itselläsi` | `itse` | 258 | review: merge |
| `kaikaa` | `kaikki` | 258 | review: merge |
| `langa` | `lanka` | 258 | review: merge |
| `miehi` | `mies` | 258 | review: merge |
| `nupu` | `nuppu` | 258 | review: merge |
| `tehtävi` | `tehtävä` | 258 | review: merge |
| `työpäiväkorjata` | `työpäiväkorjattu` | 258 | review: merge |
| `valehella` | `valehdella` | 258 | review: merge |
| `helpo` | `helppo` | 257 | review: merge |
| `invalidiliitto` | `Invalidiliitto` | 257 | review: merge |
| `itsell` | `itse` | 257 | review: merge |
| `leikkaaa` | `leikata` | 257 | review: merge |
| `lennoilla` | `lento` | 257 | review: merge |
| `levo` | `lepo` | 257 | review: merge |
| `mietipä` | `miettiä` | 257 | review: merge |
| `suomessaha` | `Suomi` | 257 | review: merge |
| `vrt` | `verrata` | 257 | review: merge |
| `kauemma` | `kauan` | 256 | review: merge |
| `mIHIN` | `mikä` | 256 | review: merge |
| `mielekkäämpä` | `mielekäs` | 256 | review: merge |
| `möa` | `myydä` | 256 | review: merge |
| `ollee` | `olla` | 256 | review: merge |
| `ryyppäää` | `ryypätä` | 256 | review: merge |
| `suuntaava` | `suunnata` | 256 | review: merge |
| `tarvia` | `tarvita` | 256 | review: merge |
| `vaadittu` | `vaatia` | 256 | review: merge |
| `erinlainen` | `erilainen` | 255 | review: merge |
| `järjestettää` | `järjestää` | 255 | review: merge |
| `näytesivut` | `näytesivu` | 255 | review: merge |
| `pilkko` | `pilkkoa` | 255 | review: merge |
| `rennompi` | `rento` | 255 | review: merge |
| `hulluja` | `hullu` | 254 | review: merge |
| `lehdelle` | `lehti` | 254 | review: merge |
| `toimimattoma` | `toimimaton` | 254 | review: merge |
| `epääa` | `evätä` | 253 | review: merge |
| `herkempä` | `herkkä` | 253 | review: merge |
| `leivottu` | `leipoa` | 253 | review: merge |
| `pitemmällä` | `pitkä` | 253 | review: merge |
| `sinutkin` | `sinä` | 253 | review: merge |
| `tiiviimmä` | `tiivis` | 253 | review: merge |
| `varpaa` | `varvas` | 253 | review: merge |
| `Kuolla` | `kuollut` | 252 | review: merge |
| `epätoivoa` | `epätoivottu` | 252 | review: merge |
| `hlö` | `henkilö` | 252 | review: merge |
| `kaikenlisäksi` | `lisäksi` | 252 | review: merge |
| `postaaa` | `postata` | 252 | review: merge |
| `usa` | `USA` | 252 | review: merge |
| `yövyimme` | `yöpyä` | 252 | review: merge |
| `isoinen` | `iso` | 251 | review: merge |
| `lämpeneminen` | `lämmetä` | 251 | review: merge |
| `sitävastoin` | `sitä vastoin` | 251 | review: merge |
| `taina` | `taitaa` | 251 | review: merge |
| `tehokkaamma` | `tehokas` | 251 | review: merge |
| `tänä` | `tämä` | 251 | review: merge |
| `vuosilomalain` | `vuosilomalaki` | 251 | review: merge |
| `yleX` | `YleX` | 251 | review: merge |
| `hyppään` | `hypätä` | 250 | review: merge |
| `kalliima` | `kallis` | 250 | review: merge |
| `määritteleä` | `määritellä` | 250 | review: merge |
| `tupakkala` | `tupakkalaki` | 250 | review: merge |
| `vahinga` | `vahinko` | 250 | review: merge |
| `valikoimista` | `valikoima` | 250 | review: merge |
| `alvari` | `alvariinsa` | 249 | review: merge |
| `heitä` | `he` | 249 | review: merge |
| `hengestää` | `henki` | 249 | review: merge |
| `kalleima` | `kallis` | 249 | review: merge |
| `kyykyttä` | `kyykyttää` | 249 | review: merge |
| `käde` | `käsi` | 249 | review: merge |
| `tytö` | `tyttö` | 249 | review: merge |
| `englannin` | `englanti` | 248 | review: merge |
| `entää` | `enää` | 248 | review: merge |
| `propheta` | `profeetta` | 248 | review: merge |
| `tarjoava` | `tarjota` | 248 | review: merge |
| `tiesithä` | `tietää` | 248 | review: merge |
| `viittata` | `viitata` | 248 | review: merge |
| `finlayson` | `Finlayson` | 247 | review: merge |
| `itsethää` | `itsetehty` | 247 | review: merge |
| `iäkkää` | `iäkäs` | 247 | review: merge |
| `juoksete` | `juosta` | 247 | review: merge |
| `kaipaama` | `kaivata` | 247 | review: merge |
| `kerroppa` | `kertoa` | 247 | review: merge |
| `myyrmää` | `Myyrmäki` | 247 | review: merge |
| `renkaa` | `rengas` | 247 | review: merge |
| `sovellusta` | `sovellus` | 247 | review: merge |
| `suoritettapa` | `suorittaa` | 247 | review: merge |
| `sydämellä` | `sydän` | 247 | review: merge |
| `teemaa` | `teemailta` | 247 | review: merge |
| `tiedepäidä` | `tiedepäivä` | 247 | review: merge |
| `arjesta` | `arki` | 246 | review: merge |
| `esittelea` | `esitellä` | 246 | review: merge |
| `helpota` | `helppo` | 246 | review: merge |
| `hinnat` | `hinta` | 246 | review: merge |
| `karttakua` | `karttakuva` | 246 | review: merge |
| `koettu` | `kokea` | 246 | review: merge |
| `liittyminen` | `liittyä` | 246 | review: merge |
| `luonno` | `luonto` | 246 | review: merge |
| `rahapelata` | `rahapelaaminen` | 246 | review: merge |
| `sijainnilla` | `sijainti` | 246 | review: merge |
| `tekemtää` | `tehdä` | 246 | review: merge |
| `tunnistamattoma` | `tunnistamaton` | 246 | review: merge |
| `vet` | `vesi` | 246 | review: merge |
| `vuokattaa` | `Vuokatti` | 246 | review: merge |
| `Mistään` | `mikään` | 245 | review: merge |
| `housu` | `housut` | 245 | review: merge |
| `kalastuslain` | `kalastuslaki` | 245 | review: merge |
| `leivä` | `leipä` | 245 | review: merge |
| `mittää` | `mikään` | 245 | review: merge |
| `paketi` | `paketti` | 245 | review: merge |
| `saattaapi` | `saattaa` | 245 | review: merge |
| `teevee` | `tv` | 245 | review: merge |
| `vanhempien` | `vanhempi` | 245 | review: merge |
| `ystävi` | `ystävä` | 245 | review: merge |
| `jaeta` | `jakaa` | 244 | review: merge |
| `lepäää` | `levätä` | 244 | review: merge |
| `lähtitää` | `lähteä` | 244 | review: merge |
| `poissaolla` | `poissaoleva` | 244 | review: merge |
| `keräämä` | `kerätä` | 243 | review: merge |
| `kuvaketta` | `kuvake` | 243 | review: merge |
| `raa’a` | `raaka` | 243 | review: merge |
| `servu` | `serveri` | 243 | review: merge |
| `veikkaanpa` | `veikata` | 243 | review: merge |
| `lapsuude` | `lapsuus` | 242 | review: merge |
| `myydyimmä` | `myydä` | 242 | review: merge |
| `piirrettyjä` | `piirretty` | 242 | review: merge |
| `pääseminen` | `päästä` | 242 | review: merge |
| `tempus` | `temppu` | 242 | review: merge |
| `Maksaa` | `maksaa` | 241 | review: merge |
| `evää` | `eväs` | 241 | review: merge |
| `jutku` | `juttu` | 241 | review: merge |
| `merkitseminen` | `merkitä` | 241 | review: merge |
| `otetaanpa` | `ottaa` | 241 | review: merge |
| `tOIMINTA` | `toiminta` | 241 | review: merge |
| `katso` | `katsoa` | 240 | review: merge |
| `kemijoki` | `Kemijoki` | 240 | review: merge |
| `matkahuolto` | `Matkahuolto` | 240 | review: merge |
| `pyri` | `pyrkiä` | 240 | review: merge |
| `sarj` | `sarja` | 240 | review: merge |
| `töissä` | `työ` | 240 | review: merge |
| `vanhenea` | `vanheta` | 240 | review: merge |
| `yt:t` | `yt` | 240 | review: merge |
| `SELKOESITE` | `selkoesite` | 239 | review: merge |
| `harhaanjohtaa` | `johtaa` | 239 | review: merge |
| `käytössänne` | `käytössä` | 239 | review: merge |
| `ohikulkea` | `ohikulkeva` | 239 | review: merge |
| `valkovenäjä` | `Valko-Venäjä` | 239 | review: merge |
| `kukki` | `kukka` | 238 | review: merge |
| `laitteelta` | `laite` | 238 | review: merge |
| `pientare` | `piennar` | 238 | review: merge |
| `uskallatko` | `uskaltaa` | 238 | review: merge |
| `ETtä` | `että` | 237 | review: merge |
| `fukushima` | `Fukushima` | 237 | review: merge |
| `johdaa` | `johtaa` | 237 | review: merge |
| `katella` | `katsella` | 237 | review: merge |
| `kielletä` | `kieltää` | 237 | review: merge |
| `kokomusta` | `Kokoomus` | 237 | review: merge |
| `muistakaa` | `muistaa` | 237 | review: merge |
| `pienimmätkin` | `pieni` | 237 | review: merge |
| `rakentaminen` | `rakentaa` | 237 | review: merge |
| `tarkotus` | `tarkoitus` | 237 | review: merge |
| `turvallisuusjohtaa` | `turvallisuusjohtaminen` | 237 | review: merge |
| `Kuvata` | `kuvata` | 236 | review: merge |
| `digiboxi` | `digiboksi` | 236 | review: merge |
| `hoidettaa` | `hoitaa` | 236 | review: merge |
| `lähettimen` | `lähetin` | 236 | review: merge |
| `ompela` | `ommella` | 236 | review: merge |
| `päädys` | `pääty` | 236 | review: merge |
| `tiedo` | `tieto` | 236 | review: merge |
| `vetoa` | `vedota` | 236 | review: merge |
| `halunnu` | `haluta` | 235 | review: merge |
| `huoltoohjelma` | `huolto-ohjelma` | 235 | review: merge |
| `ilki` | `ilkeä` | 235 | review: merge |
| `kuvi` | `kuva` | 235 | review: merge |
| `toimitilarakentaa` | `toimitilarakentaminen` | 235 | review: merge |
| `yleisemminkin` | `yleisesti` | 235 | review: merge |
| `älköönkä` | `älä` | 235 | review: merge |
| `Elämä` | `elämä` | 234 | review: merge |
| `ehompi` | `eho` | 234 | review: merge |
| `ettenkö` | `että` | 234 | review: merge |
| `lapse` | `lapsi` | 234 | review: merge |
| `liitty` | `liittyä` | 234 | review: merge |
| `parhaissa` | `paras` | 234 | review: merge |
| `pohti` | `pohtia` | 234 | review: merge |
| `puolata` | `puola` | 234 | review: merge |
| `sentäs` | `sentään` | 234 | review: merge |
| `tyttäristä` | `tytär` | 234 | review: merge |
| `uppoama` | `upota` | 234 | review: merge |
| `Maksan` | `maksaa` | 233 | review: merge |
| `haluaisin` | `haluta` | 233 | review: merge |
| `kiipeä` | `kiivetä` | 233 | review: merge |
| `kiiru` | `kiire` | 233 | review: merge |
| `palvelia` | `palvelija` | 233 | review: merge |
| `rakennettapa` | `rakentaa` | 233 | review: merge |
| `kansalais` | `kansalainen` | 232 | review: merge |
| `korti` | `kortti` | 232 | review: merge |
| `kustomoitu` | `kustomoida` | 232 | review: merge |
| `loppuunmyydä` | `loppuunmyyty` | 232 | review: merge |
| `matkalija` | `matkailija` | 232 | review: merge |
| `nollaenergiarakentaa` | `nollaenergiarakentaminen` | 232 | review: merge |
| `näillä` | `tämä` | 232 | review: merge |
| `peluu` | `pelata` | 232 | review: merge |
| `pitäskö` | `pitää` | 232 | review: merge |
| `saimaa` | `Saimaa` | 232 | review: merge |
| `sydämestäsi` | `sydän` | 232 | review: merge |
| `ylijäädä` | `ylijäänyt` | 232 | review: merge |
| `NHL:ään` | `NHL` | 231 | review: merge |
| `Seikkailu` | `seikkailu` | 231 | review: merge |
| `hujakka` | `hujakoilla` | 231 | review: merge |
| `itsestä` | `itse` | 231 | review: merge |
| `löysin` | `löytää` | 231 | review: merge |
| `olemmehan` | `olla` | 231 | review: merge |
| `seisoma` | `seisoa` | 231 | review: merge |
| `toiminnalla` | `toiminta` | 231 | review: merge |
| `Kehittäminen` | `kehittää` | 230 | review: merge |
| `finaalinen` | `finaali` | 230 | review: merge |
| `hienota` | `hieno` | 230 | review: merge |
| `joroisten` | `Joroinen` | 230 | review: merge |
| `kirkkola` | `kirkkolaki` | 230 | review: merge |
| `käännettävä` | `kääntää` | 230 | review: merge |
| `olis` | `olla` | 230 | review: merge |
| `sydämeeni` | `sydän` | 230 | review: merge |
| `tahdotko` | `tahtoa` | 230 | review: merge |
| `vangitsea` | `vangita` | 230 | review: merge |
| `ahistaa` | `ahdistaa` | 229 | review: merge |
| `ellit` | `ellei` | 229 | review: merge |
| `ihmetteleä` | `ihmetellä` | 229 | review: merge |
| `jähmettymä` | `jähmettyä` | 229 | review: merge |
| `kykenemme` | `kyetä` | 229 | review: merge |
| `käytää` | `käyttää` | 229 | review: merge |
| `paljolta` | `paljon` | 229 | review: merge |
| `tuotannostaa` | `tuotanto` | 229 | review: merge |
| `tuunaa` | `tuunata` | 229 | review: merge |
| `tärkeämpä` | `tärkeä` | 229 | review: merge |
| `vOI` | `voida` | 229 | review: merge |
| `järjestämä` | `järjestää` | 228 | review: merge |
| `jäävä` | `jäädä` | 228 | review: merge |
| `menev` | `mennä` | 228 | review: merge |
| `noudatettapa` | `noudattaa` | 228 | review: merge |
| `numerO` | `numero` | 228 | review: merge |
| `olue` | `olut` | 228 | review: merge |
| `töissään` | `työ` | 228 | review: merge |
| `ällikällä` | `ällikkä` | 228 | review: merge |
| `henkilökohtaistaminen` | `henkilökohtaistaa` | 227 | review: merge |
| `luikka` | `luikkia` | 227 | review: merge |
| `pienimmillään` | `pieni` | 227 | review: merge |
| `pohdittapa` | `pohtia` | 227 | review: merge |
| `vanta` | `Vantaa` | 227 | review: merge |
| `hiihtotava` | `hiihtotapa` | 226 | review: merge |
| `hoidettava` | `hoitaa` | 226 | review: merge |
| `kättä` | `käsi` | 226 | review: merge |
| `laitetta` | `laite` | 226 | review: merge |
| `lehmi` | `lehmä` | 226 | review: merge |
| `lipu` | `lippu` | 226 | review: merge |
| `tapaaa` | `tavata` | 226 | review: merge |
| `avaamattoma` | `avaamaton` | 225 | review: merge |
| `elpyminen` | `elpyä` | 225 | review: merge |
| `hete` | `hede` | 225 | review: merge |
| `hetkeksi` | `hetki` | 225 | review: merge |
| `joho` | `jokin` | 225 | review: merge |
| `kohdasta` | `kohta` | 225 | review: merge |
| `munakasru` | `munakasrulla` | 225 | review: merge |
| `nupi` | `nuppi` | 225 | review: merge |
| `pakkaaminen` | `pakata` | 225 | review: merge |
| `poksi` | `poks` | 225 | review: merge |
| `saamelaiskäräjä` | `saamelaiskäräjät` | 225 | review: merge |
| `hyödy` | `hyöty` | 224 | review: merge |
| `ikenet` | `ien` | 224 | review: merge |
| `itsellä` | `itse` | 224 | review: merge |
| `kehittymä` | `kehittyä` | 224 | review: merge |
| `kirjaiminen` | `kirjain` | 224 | review: merge |
| `ompelema` | `ommella` | 224 | review: merge |
| `terveyshyötyä` | `terveyshyöty` | 224 | review: merge |
| `viikolla` | `viikko` | 224 | review: merge |
| `erka` | `erkaantua` | 223 | review: merge |
| `haluammeko` | `haluta` | 223 | review: merge |
| `kUNNON` | `kunto` | 223 | review: merge |
| `krs` | `kerros` | 223 | review: merge |
| `mainitsea` | `mainita` | 223 | review: merge |
| `miehell` | `mies` | 223 | review: merge |
| `osoittamistaa` | `osoittamistapa` | 223 | review: merge |
| `sivuilta` | `sivu` | 223 | review: merge |
| `tajunnu` | `tajuta` | 223 | review: merge |
| `valitsemalla` | `valita` | 223 | review: merge |
| `vanhemma` | `vanhempi` | 223 | review: merge |
| `Palvelu` | `palvelu` | 222 | review: merge |
| `bla` | `blaa` | 222 | review: merge |
| `hallintotava` | `hallintotapa` | 222 | review: merge |
| `kuluttajasuojalain` | `kuluttajasuojalaki` | 222 | review: merge |
| `pakkokeinolain` | `pakkokeinolaki` | 222 | review: merge |
| `yhteistyökumppaneillemme` | `yhteistyökumppani` | 222 | review: merge |
| `haluaisika` | `haluta` | 221 | review: merge |
| `niihinkin` | `se` | 221 | review: merge |
| `olikos` | `olla` | 221 | review: merge |
| `siunaama` | `siunata` | 221 | review: merge |
| `työpaikallaan` | `työpaikka` | 221 | review: merge |
| `googletta` | `googlettaa` | 220 | review: merge |
| `isommalle` | `iso` | 220 | review: merge |
| `keminma` | `Keminmaa` | 220 | review: merge |
| `perittävä` | `periä` | 220 | review: merge |
| `silmissä` | `silmä` | 220 | review: merge |
| `tarketä` | `tarjeta` | 220 | review: merge |
| `töölössä` | `Töölö` | 220 | review: merge |
| `uppoava` | `upota` | 220 | review: merge |
| `aamulehti` | `Aamulehti` | 219 | review: merge |
| `hyökkäyspäässä` | `hyökkäyspää` | 219 | review: merge |
| `juokaa` | `juoda` | 219 | review: merge |
| `kuvas` | `kuva` | 219 | review: merge |
| `saana` | `saada` | 219 | review: merge |
| `sarjaa` | `sarja` | 219 | review: merge |
| `talvirena` | `talvirengas` | 219 | review: merge |
| `tilanteeseesi` | `tilanne` | 219 | review: merge |
| `tähä` | `tämä` | 219 | review: merge |
| `anteeksisaada` | `anteeksisaaminen` | 218 | review: merge |
| `eristetty` | `eristää` | 218 | review: merge |
| `helpoima` | `helppo` | 218 | review: merge |
| `oppinen` | `oppia` | 218 | review: merge |
| `turku` | `Turku` | 218 | review: merge |
| `viimeisiä` | `viimeinen` | 218 | review: merge |
| `asiakkaina` | `asiakas` | 217 | review: merge |
| `avoimä` | `avoin` | 217 | review: merge |
| `isota` | `iso` | 217 | review: merge |
| `kokoonnutata` | `kokoontua` | 217 | review: merge |
| `kutrit` | `kutri` | 217 | review: merge |
| `käytyä` | `käydä` | 217 | review: merge |
| `olev` | `olla` | 217 | review: merge |
| `salpausselä` | `Salpausselkä` | 217 | review: merge |
| `samota` | `samoin` | 217 | review: merge |
| `v:sta` | `vuosi` | 217 | review: merge |
| `hyödynnät` | `hyödyntää` | 216 | review: merge |
| `lapsella` | `lapsi` | 216 | review: merge |
| `nämähän` | `tämä` | 216 | review: merge |
| `palkkaaa` | `palkata` | 216 | review: merge |
| `parmesa` | `parmesaani` | 216 | review: merge |
| `punkalaitumen` | `Punkalaidun` | 216 | review: merge |
| `sillaa` | `sillai` | 216 | review: merge |
| `taitaapi` | `taitaa` | 216 | review: merge |
| `tekevi` | `tehdä` | 216 | review: merge |
| `asennettaa` | `asentaa` | 215 | review: merge |
| `avioliito` | `avioliitto` | 215 | review: merge |
| `kenti` | `kenttä` | 215 | review: merge |
| `kommenteistanne` | `kommentti` | 215 | review: merge |
| `männä` | `mennä` | 215 | review: merge |
| `määritteleminen` | `määritellä` | 215 | review: merge |
| `opi` | `oppi` | 215 | review: merge |
| `putoaa` | `pudota` | 215 | review: merge |
| `tätäkö` | `tämä` | 215 | review: merge |
| `vetoaa` | `vedota` | 215 | review: merge |
| `vältyttä` | `välttyä` | 215 | review: merge |
| `HOTELLI` | `hotelli` | 214 | review: merge |
| `allergiatestata` | `allergiatestattu` | 214 | review: merge |
| `lainataa` | `lainata` | 214 | review: merge |
| `pelaaminen` | `pelata` | 214 | review: merge |
| `perheenyhdistää` | `perheenyhdistäminen` | 214 | review: merge |
| `revitty` | `repiä` | 214 | review: merge |
| `sellaisina` | `sellainen` | 214 | review: merge |
| `toimintaalue` | `toiminta-alue` | 214 | review: merge |
| `hoitamattoma` | `hoitamaton` | 213 | review: merge |
| `nuita` | `tuo` | 213 | review: merge |
| `nukuttua` | `nukkua` | 213 | review: merge |
| `päällysttää` | `päällystää` | 213 | review: merge |
| `Sama` | `sama` | 212 | review: merge |
| `geenimuunnella` | `geenimuunneltu` | 212 | review: merge |
| `hirvee` | `hirveä` | 212 | review: merge |
| `makaaa` | `maata` | 212 | review: merge |
| `määritelty` | `määritellä` | 212 | review: merge |
| `napsaa` | `napsaista` | 212 | review: merge |
| `ompelea` | `ommella` | 212 | review: merge |
| `seuranne` | `seurata` | 212 | review: merge |
| `tullea` | `tulla` | 212 | review: merge |
| `vapaaehtois` | `vapaaehtoinen` | 212 | review: merge |
| `venetsiaan` | `Venetsia` | 212 | review: merge |
| `viittaavaa` | `viitata` | 212 | review: merge |
| `Kanta` | `kanta` | 211 | review: merge |
| `armoittaa` | `armoitettu` | 211 | review: merge |
| `kasvoi` | `kasvot` | 211 | review: merge |
| `lyhyemä` | `lyhyt` | 211 | review: merge |
| `päällikö` | `päällikkö` | 211 | review: merge |
| `syvemmän` | `syvä` | 211 | review: merge |
| `taidankin` | `taitaa` | 211 | review: merge |
| `tungeta` | `tunkea` | 211 | review: merge |
| `viiminen` | `viimeinen` | 211 | review: merge |
| `ylittävä` | `ylittää` | 211 | review: merge |
| `heinäk` | `heinäkuu` | 210 | review: merge |
| `ilmottautua` | `ilmoittautua` | 210 | review: merge |
| `kertokaaha` | `kertoa` | 210 | review: merge |
| `mainitsematon` | `mainita` | 210 | review: merge |
| `muitta` | `muu` | 210 | review: merge |
| `suurimpi` | `suuri` | 210 | review: merge |
| `sydäme` | `sydän` | 210 | review: merge |
| `trendikkää` | `trendikäs` | 210 | review: merge |
| `tuomitseminen` | `tuomita` | 210 | review: merge |
| `vähemmällä` | `vähemmän` | 210 | review: merge |
| `värikkää` | `värikäs` | 210 | review: merge |
| `alkup` | `alkuperäinen` | 209 | review: merge |
| `iästää` | `ikä` | 209 | review: merge |
| `kerroha` | `kertoa` | 209 | review: merge |
| `kykenet` | `kyetä` | 209 | review: merge |
| `merkurius` | `Merkurius` | 209 | review: merge |
| `reso` | `resoluutio` | 209 | review: merge |
| `sprinttaa` | `sprintti` | 209 | review: merge |
| `tollasia` | `tuollainen` | 209 | review: merge |
| `vastajauhaa` | `vastajauhettu` | 209 | review: merge |
| `viestinnä` | `viestintä` | 209 | review: merge |
| `yrityksessä` | `yritys` | 209 | review: merge |
| `annetaanko` | `antaa` | 208 | review: merge |
| `joidenka` | `joka` | 208 | review: merge |
| `kuntoutuminen` | `kuntoutua` | 208 | review: merge |
| `leikkaaminen` | `leikata` | 208 | review: merge |
| `p:nä` | `päivä` | 208 | review: merge |
| `philistealainen` | `filistealainen` | 208 | review: merge |
| `ajattela` | `ajatella` | 207 | review: merge |
| `esitteli` | `esitellä` | 207 | review: merge |
| `jouhea` | `jouheva` | 207 | review: merge |
| `järjestetdä` | `järjestää` | 207 | review: merge |
| `kelpaako` | `kelvata` | 207 | review: merge |
| `kodi` | `koti` | 207 | review: merge |
| `lasipalatsi` | `Lasipalatsi` | 207 | review: merge |
| `lääkela` | `lääkelaki` | 207 | review: merge |
| `menestyneä` | `menestynyt` | 207 | review: merge |
| `myydyimä` | `myydä` | 207 | review: merge |
| `nylon` | `nailon` | 207 | review: merge |
| `shp` | `sairaanhoitopiiri` | 207 | review: merge |
| `valitsisi` | `valita` | 207 | review: merge |
| `valittuasi` | `valita` | 207 | review: merge |
| `vuora` | `vuori` | 207 | review: merge |
| `Elykeskus` | `ELY-keskus` | 206 | review: merge |
| `OPETUS` | `opetus` | 206 | review: merge |
| `akkuna` | `ikkuna` | 206 | review: merge |
| `ehkäisea` | `ehkäistä` | 206 | review: merge |
| `helevettää` | `helvetti` | 206 | review: merge |
| `hylkäämä` | `hylätä` | 206 | review: merge |
| `leveydeltä` | `leveys` | 206 | review: merge |
| `merikarva` | `Merikarvia` | 206 | review: merge |
| `nimeämä` | `nimetä` | 206 | review: merge |
| `olevi` | `olla` | 206 | review: merge |
| `siivellä` | `siipi` | 206 | review: merge |
| `työntekijöillemme` | `työntekijä` | 206 | review: merge |
| `voitaa` | `voida` | 206 | review: merge |
| `Käytöstä` | `käyttö` | 205 | review: merge |
| `kirjotta` | `kirjoittaa` | 205 | review: merge |
| `poikkesimme` | `poiketa` | 205 | review: merge |
| `sisällettävä` | `sisältää` | 205 | review: merge |
| `töitä` | `työ` | 205 | review: merge |
| `voitava` | `voida` | 205 | review: merge |
| `älköö` | `älä` | 205 | review: merge |
| `heureka` | `Heureka` | 204 | review: merge |
| `käsinkirjoittaa` | `käsinkirjoitettu` | 204 | review: merge |
| `menköö` | `mennä` | 204 | review: merge |
| `minsa` | `minuutti` | 204 | review: merge |
| `mittasin` | `mitata` | 204 | review: merge |
| `pidemm` | `pitkä` | 204 | review: merge |
| `pääseekin` | `päästä` | 204 | review: merge |
| `pöydissä` | `pöytä` | 204 | review: merge |
| `suuttua johonkin` | `suuttua` | 204 | review: merge |
| `tehokkaampaan` | `tehokas` | 204 | review: merge |
| `uudestaa` | `uudesti` | 204 | review: merge |
| `vaadittapa` | `vaatia` | 204 | review: merge |
| `Vastata` | `vastaava` | 203 | review: merge |
| `alttiimpia` | `altis` | 203 | review: merge |
| `katsokaas` | `katsoa` | 203 | review: merge |
| `luitko` | `lukea` | 203 | review: merge |
| `mahollinen` | `mahdollinen` | 203 | review: merge |
| `pella` | `pelto` | 203 | review: merge |
| `pienimmä` | `pieni` | 203 | review: merge |
| `rakenneta` | `rakentaa` | 203 | review: merge |
| `ry:llä` | `ry` | 203 | review: merge |
| `tarkota` | `tarkoittaa` | 203 | review: merge |
| `tehokkainta` | `tehokas` | 203 | review: merge |
| `tähtäävä` | `tähdätä` | 203 | review: merge |
| `vatikaani` | `Vatikaani` | 203 | review: merge |
| `viiko` | `viikko` | 203 | review: merge |
| `Kattava` | `kattava` | 202 | review: merge |
| `Kosteus` | `kosteus` | 202 | review: merge |
| `esmes` | `esimerkiksi` | 202 | review: merge |
| `henge` | `henki` | 202 | review: merge |
| `kauneimma` | `kaunis` | 202 | review: merge |
| `kuumimmillaan` | `kuuma` | 202 | review: merge |
| `lähettämä` | `lähettää` | 202 | review: merge |
| `paahdtaa` | `paahtaa` | 202 | review: merge |
| `paikkeille` | `paikkeilla` | 202 | review: merge |
| `peljättää` | `pelätä` | 202 | review: merge |
| `pelloa` | `pelto` | 202 | review: merge |
| `puhkeama` | `puhjeta` | 202 | review: merge |
| `tehtaalla` | `tehdas` | 202 | review: merge |
| `toteutettapa` | `toteuttaa` | 202 | review: merge |
| `viimeisimmä` | `viimeisin` | 202 | review: merge |
| `aikanen` | `aikainen` | 201 | review: merge |
| `eritapa` | `tapa` | 201 | review: merge |
| `kaipaako` | `kaivata` | 201 | review: merge |
| `kerrottu` | `kertoa` | 201 | review: merge |
| `määrittelea` | `määritellä` | 201 | review: merge |
| `päätöksellään` | `päätös` | 201 | review: merge |
| `rajaa` | `rajata` | 201 | review: merge |
| `säätimä` | `säädin` | 201 | review: merge |
| `tankea` | `tankki` | 201 | review: merge |
| `tarinankerta` | `tarinankertoja` | 201 | review: merge |
| `tutu` | `tuttu` | 201 | review: merge |
| `hoido` | `hoito` | 200 | review: merge |
| `iltasanoma` | `Ilta-Sanomat` | 200 | review: merge |
| `jääne` | `jäädä` | 200 | review: merge |
| `kauluspa` | `kauluspaita` | 200 | review: merge |
| `menea` | `mennä` | 200 | review: merge |
| `mielipiteitä` | `mielipide` | 200 | review: merge |
| `napsautt` | `napsauttaa` | 200 | review: merge |
| `olenkohan` | `olla` | 200 | review: merge |
| `raskaansarja` | `raskas sarja` | 200 | review: merge |
| `reilunkokoinen` | `kokoinen` | 200 | review: merge |
| `tiimpä` | `niinpä` | 200 | review: merge |
| `tuleeka` | `tulla` | 200 | review: merge |
| `kerronpa` | `kertoa` | 199 | review: merge |
| `lähiTapiola` | `LähiTapiola` | 199 | review: merge |
| `pienempikin` | `pieni` | 199 | review: merge |
| `puhettaka` | `puhe` | 199 | review: merge |
| `pursu` | `pursua` | 199 | review: merge |
| `tarjottavana` | `tarjota` | 199 | review: merge |
| `teili` | `te` | 199 | review: merge |
| `vuotta` | `vuosi` | 199 | review: merge |
| `arkiilta` | `arki-ilta` | 198 | review: merge |
| `asuinen` | `asua` | 198 | review: merge |
| `enpäs` | `ei` | 198 | review: merge |
| `googlettama` | `googlettaa` | 198 | review: merge |
| `hyviäkin` | `hyvä` | 198 | review: merge |
| `itseruskettaa` | `itseruskettava` | 198 | review: merge |
| `kevyemmä` | `kevyt` | 198 | review: merge |
| `kierteli` | `kierrellä` | 198 | review: merge |
| `kylmäsavulohta` | `kylmäsavulohi` | 198 | review: merge |
| `myyvä` | `myydä` | 198 | review: merge |
| `parisuhtee` | `parisuhde` | 198 | review: merge |
| `tiiviinä` | `tiivis` | 198 | review: merge |
| `vkl` | `viikonloppu` | 198 | review: merge |
| `Rahapolitiikka` | `rahapolitiikka` | 197 | review: merge |
| `Samalla` | `samalla` | 197 | review: merge |
| `Sanoman` | `sanoma` | 197 | review: merge |
| `erikoislehtaa` | `erikoislehti` | 197 | review: merge |
| `hippos` | `Hippos` | 197 | review: merge |
| `kipua` | `kivuta` | 197 | review: merge |
| `kuntoutuma` | `kuntoutua` | 197 | review: merge |
| `kutsuttu` | `kutsua` | 197 | review: merge |
| `kuvanvaka` | `kuvanvakain` | 197 | review: merge |
| `lähtökohdistaa` | `lähtökohta` | 197 | review: merge |
| `mielipidettä` | `mielipide` | 197 | review: merge |
| `nopeimmillaan` | `nopea` | 197 | review: merge |
| `ohuemma` | `ohut` | 197 | review: merge |
| `ruokahävää` | `ruokahävikki` | 197 | review: merge |
| `tällaisena` | `tällainen` | 197 | review: merge |
| `viivyitpä` | `viipyä` | 197 | review: merge |
| `yritätte` | `yrittää` | 197 | review: merge |
| `Päihde` | `päihde` | 196 | review: merge |
| `biltema` | `Biltema` | 196 | review: merge |
| `etee` | `eteen` | 196 | review: merge |
| `harjotella` | `harjoitella` | 196 | review: merge |
| `kerrothan` | `kertoa` | 196 | review: merge |
| `kysyvä` | `kysyä` | 196 | review: merge |
| `lompako` | `lompakko` | 196 | review: merge |
| `palstalla` | `palsta` | 196 | review: merge |
| `perittävistä` | `periä` | 196 | review: merge |
| `pienestä` | `pieni` | 196 | review: merge |
| `talkoilla` | `talkoot` | 196 | review: merge |
| `tulleella` | `tulla` | 196 | review: merge |
| `uppo` | `upota` | 196 | review: merge |
| `vua` | `vaan` | 196 | review: merge |
| `itellä` | `itse` | 195 | review: merge |
| `jäää` | `jäädä` | 195 | review: merge |
| `kuolaimet` | `kuolain` | 195 | review: merge |
| `musiikissa` | `musiikki` | 195 | review: merge |
| `nähtyäni` | `nähdä` | 195 | review: merge |
| `parinsada` | `parisataa` | 195 | review: merge |
| `tarvinnu` | `tarvita` | 195 | review: merge |
| `tenhota` | `tenho` | 195 | review: merge |
| `aiheutan` | `aiheuttaa` | 194 | review: merge |
| `hirsirakentaa` | `hirsirakentaminen` | 194 | review: merge |
| `hirvitä` | `hirvittävä` | 194 | review: merge |
| `kadu` | `katu` | 194 | review: merge |
| `minunkaa` | `minä` | 194 | review: merge |
| `otteluvoittaa` | `otteluvoitto` | 194 | review: merge |
| `pidempi` | `pitkä` | 194 | review: merge |
| `pienemmä` | `pieni` | 194 | review: merge |
| `taidanpa` | `taitaa` | 194 | review: merge |
| `tehtyäsi` | `tehdä` | 194 | review: merge |
| `tekemiä` | `tehdä` | 194 | review: merge |
| `toita` | `tuo` | 194 | review: merge |
| `vaa’a` | `vaaka` | 194 | review: merge |
| `TEE` | `tehdä` | 193 | review: merge |
| `Vanha` | `vanha` | 193 | review: merge |
| `apteekkiluva` | `apteekkilupa` | 193 | review: merge |
| `arvosteleva` | `arvostella` | 193 | review: merge |
| `avoime` | `avoin` | 193 | review: merge |
| `blogga` | `blogata` | 193 | review: merge |
| `epäluottaa` | `epäluotettava` | 193 | review: merge |
| `järjestetä` | `järjestää` | 193 | review: merge |
| `kansalaisvaikuttaa` | `kansalaisvaikuttaminen` | 193 | review: merge |
| `kasvojesi` | `kasvot` | 193 | review: merge |
| `kokoilla` | `kokoillan` | 193 | review: merge |
| `komia` | `komea` | 193 | review: merge |
| `kuullostaa` | `kuulostaa` | 193 | review: merge |
| `läpivieminen` | `läpiviedä` | 193 | review: merge |
| `synneistä` | `synti` | 193 | review: merge |
| `tapaava` | `tavata` | 193 | review: merge |
| `toisillenne` | `toinen` | 193 | review: merge |
| `tuunaama` | `tuunata` | 193 | review: merge |
| `yhteiskuntatakua` | `yhteiskuntatakuu` | 193 | review: merge |
| `jätelain` | `jätelaki` | 192 | review: merge |
| `olishan` | `olla` | 192 | review: merge |
| `palveluneuvo` | `palveluneuvoja` | 192 | review: merge |
| `ruuaksi` | `ruoka` | 192 | review: merge |
| `sovittu` | `sopia` | 192 | review: merge |
| `syvempä` | `syvä` | 192 | review: merge |
| `tarkoituksenamme` | `tarkoitus` | 192 | review: merge |
| `tilillä` | `tili` | 192 | review: merge |
| `tiukilla` | `tiukka` | 192 | review: merge |
| `Vaivaa` | `vaivata` | 191 | review: merge |
| `hitain` | `hidas` | 191 | review: merge |
| `kokoisi` | `kokoinen` | 191 | review: merge |
| `kulutuskäyttäytyä` | `kulutuskäyttäytyminen` | 191 | review: merge |
| `kysymyksiinne` | `kysymys` | 191 | review: merge |
| `mainitutää` | `mainita` | 191 | review: merge |
| `muine` | `muu` | 191 | review: merge |
| `myönnät` | `myöntää` | 191 | review: merge |
| `nime` | `nimi` | 191 | review: merge |
| `pelii` | `peli` | 191 | review: merge |
| `saaa` | `saada` | 191 | review: merge |
| `suurima` | `suuri` | 191 | review: merge |
| `tingi` | `tinkiä` | 191 | review: merge |
| `toisilta` | `toinen` | 191 | review: merge |
| `tyypiltään` | `tyyppi` | 191 | review: merge |
| `useampaa` | `usea` | 191 | review: merge |
| `avocado` | `avokado` | 190 | review: merge |
| `jossa` | `jokin` | 190 | review: merge |
| `kansainvälistä` | `kansainvälinen` | 190 | review: merge |
| `kummalleka` | `kumpikaan` | 190 | review: merge |
| `käsinthää` | `käsintehty` | 190 | review: merge |
| `laurea` | `Laurea` | 190 | review: merge |
| `lieneekö` | `olla` | 190 | review: merge |
| `Kouluterveyskysely` | `kouluterveyskysely` | 177 | review: merge |
| `Köpi` | `Kööpenhamina` | 177 | review: merge |
| `Suoja-alue` | `suoja-alue` | 177 | review: merge |
| `Yritysrakenne` | `yritysrakenne` | 177 | review: merge |
| `rikosoikeusapula` | `rikosoikeusapulaki` | 177 | review: merge |
| `tampere-talo` | `Tampere-talo` | 177 | review: merge |
| `ENNAKKOtehtävä` | `ennakkotehtävä` | 176 | review: merge |
| `LIITO-ORAVAselvitys` | `liito-oravaselvitys` | 176 | review: merge |
| `PALVELUkomponentti` | `palvelukomponentti` | 176 | review: merge |
| `Rakennerahasto` | `rakennerahasto` | 176 | review: merge |
| `madeira` | `Madeira` | 176 | review: merge |
| `pop-musiikki` | `popmusiikki` | 176 | review: merge |
| `valmennettavi` | `valmennettava` | 176 | review: merge |
| `RAKENTAMISMÄÄRÄYSkokoelma` | `rakentamismääräyskokoelma` | 175 | review: merge |
| `halava` | `halpa` | 175 | review: merge |
| `kirjoitinki` | `kirjoittaa` | 175 | review: merge |
| `lemmikill` | `lemmikki` | 175 | review: merge |
| `liittyvätlisätieto` | `liittyä` | 175 | review: merge |
| `oppilaanlisätieto` | `oppilas` | 175 | review: merge |
| `presto` | `Preston` | 175 | review: merge |
| `INDEKSIobligaatio` | `indeksiobligaatio` | 174 | review: merge |
| `LAATUARVIO` | `laatuarvio` | 174 | review: merge |
| `Lutako` | `Lutakko` | 174 | review: merge |
| `PÄIHDEHOITOyksikkö` | `päihdehoitoyksikkö` | 174 | review: merge |
| `SOTE-uudistus` | `sote-uudistus` | 174 | review: merge |
| `koskeelisätieto` | `koskea` | 174 | review: merge |
| `merkintälisätieto` | `lisätieto` | 174 | review: merge |
| `oikeudetlisätieto` | `oikeus` | 174 | review: merge |
| `olenlisätieto` | `olla` | 174 | review: merge |
| `otetaanlisätieto` | `ottaa` | 174 | review: merge |
| `Kerrosluku` | `kerrosluku` | 173 | review: merge |
| `SOPIMUSSARJA` | `sopimussarja` | 173 | review: merge |
| `TYÖPAIKKAtoiminta` | `työpaikkatoiminta` | 173 | review: merge |
| `tarvitsev` | `tarvita` | 173 | review: merge |
| `EDELLEEN` | `edelleen` | 172 | review: merge |
| `Hallintopäällikkö` | `hallintopäällikkö` | 172 | review: merge |
| `LÄHTIEN` | `lähtien` | 172 | review: merge |
| `PALVELUhinnasto` | `palveluhinnasto` | 172 | review: merge |
| `Sivistysliitto` | `sivistysliitto` | 172 | review: merge |
| `Tj` | `toimitusjohtaja` | 172 | review: merge |
| `VIRKA` | `virka` | 172 | review: merge |
| `YHTEISTOIMINTA-alue` | `yhteistoiminta-alue` | 172 | review: merge |
| `royalty` | `rojalti` | 172 | review: merge |
| `Korkokulut` | `korkokulu` | 171 | review: merge |
| `Noutajakoirayhdistys` | `noutajakoirayhdistys` | 171 | review: merge |
| `Raamattuopisto` | `raamattuopisto` | 171 | review: merge |
| `Sijoitus` | `sijoitus` | 171 | review: merge |
| `kanta-Häme` | `Kanta-Häme` | 171 | review: merge |
| `mediatiedot` | `mediatieto` | 171 | review: merge |
| `silko` | `silloin` | 171 | review: merge |
| `terveysInfo` | `terveysinfo` | 171 | review: merge |
| `E-vitamiita` | `E-vitamiini` | 170 | review: merge |
| `KAAVOITUSpalvelu` | `kaavoituspalvelu` | 170 | review: merge |
| `Suomes` | `Suomi` | 170 | review: merge |
| `VANHUSpalvelu` | `vanhuspalvelu` | 170 | review: merge |
| `kaupo` | `kauppa` | 170 | review: merge |
| `noussi` | `nousta` | 170 | review: merge |
| `yhteentoinen` | `yksitoista` | 170 | review: merge |
| `Etusumuvalo` | `etusumuvalo` | 169 | review: merge |
| `Kuntaranking` | `kuntaranking` | 169 | review: merge |
| `SISÄLLÄ` | `sisällä` | 169 | review: merge |
| `TOTTA` | `totta` | 169 | review: merge |
| `Tiedosto-valikko` | `tiedostovalikko` | 169 | review: merge |
| `ensialku` | `alku` | 169 | review: merge |
| `Ansiopäiväraha` | `ansiopäiväraha` | 168 | review: merge |
| `Hankepäällikkö` | `hankepäällikkö` | 168 | review: merge |
| `JATKO-Opinta` | `jatko-opinto` | 168 | review: merge |
| `Lähi-itään` | `Lähi-itä` | 168 | review: merge |
| `SUOJAA` | `suoja` | 168 | review: merge |
| `Silppuriteri` | `silppuriterä` | 168 | review: merge |
| `Teknologiakeskus` | `teknologiakeskus` | 168 | review: merge |
| `Tila-autot` | `tila-auto` | 168 | review: merge |
| `etsinnöi` | `etsintä` | 168 | review: merge |
| `polkimi` | `poljin` | 168 | review: merge |
| `Energiaekspertti` | `energiaekspertti` | 167 | review: merge |
| `Haba` | `haba` | 167 | review: merge |
| `INSINÖÖRIopiskelija` | `insinööriopiskelija` | 167 | review: merge |
| `Kanta-Hämeessä` | `Kanta-Häme` | 167 | review: merge |
| `OLESKELUlupahakemus` | `oleskelulupahakemus` | 167 | review: merge |
| `Vedenlämmitin` | `vedenlämmitin` | 167 | review: merge |
| `keittimö` | `keitin` | 167 | review: merge |
| `tuloksetlisätieto` | `tulos` | 167 | review: merge |
| `ulkopuolisuude` | `ulkopuolisuus` | 167 | review: merge |
| `Etelä-Saima` | `Etelä-Saimaa` | 166 | review: merge |
| `Helsingissälisätieto` | `Helsinki` | 166 | review: merge |
| `OSTOliikenne` | `ostoliikenne` | 166 | review: merge |
| `Ruokatalo` | `ruokatalo` | 166 | review: merge |
| `VKL` | `viikonloppu` | 166 | review: merge |
| `henkilöidenlisätieto` | `henkilö` | 166 | review: merge |
| `jonkinsortti` | `jokin` | 166 | review: merge |
| `maapinta-alas` | `maapinta-ala` | 166 | review: merge |
| `pipana` | `pipa` | 166 | review: merge |
| `pkyritys` | `pk-yritys` | 166 | review: merge |
| `sintrata` | `Sintra` | 166 | review: merge |
| `tukealisätieto` | `tuki` | 166 | review: merge |
| `virkamieslain` | `virkamieslaki` | 166 | review: merge |
| `vähintäänlisätieto` | `vähintään` | 166 | review: merge |
| `yksikkölisätieto` | `yksikkö` | 166 | review: merge |
| `Extranet` | `extranet` | 165 | review: merge |
| `Hella` | `hella` | 165 | review: merge |
| `puolustusvoimat` | `Puolustusvoimat` | 5,829 | review: merge |
| `suuntaa` | `suunnata` | 3,199 | review: merge |
| `verohallinto` | `Verohallinto` | 2,552 | review: merge |
| `kokoomus` | `Kokoomus` | 2,157 | review: merge |
| `viestintävirasto` | `Viestintävirasto` | 1,864 | review: merge |
| `rajavartiolaitos` | `Rajavartiolaitos` | 1,458 | review: merge |
| `Turun sanomat` | `Turun Sanomat` | 1,451 | review: merge |
| `helsinki` | `Helsinki` | 1,239 | review: merge |
| `Korkein hallinto-oikeus` | `korkein hallinto-oikeus` | 1,205 | review: merge |
| `kertakaikkiaan` | `kerta kaikkiaan` | 1,205 | review: merge |
| `evankelisluterilainen` | `evankelis-luterilainen` | 989 | review: merge |
| `väestörekisterikeskus` | `Väestörekisterikeskus` | 978 | review: merge |
| `maahanmuuttovirasto` | `Maahanmuuttovirasto` | 864 | review: merge |
| `tampere` | `Tampere` | 830 | review: merge |
| `eurooppa` | `Eurooppa` | 669 | review: merge |
| `vasemmistoliitto` | `Vasemmistoliitto` | 669 | review: merge |
| `amerikka` | `Amerikka` | 613 | review: merge |
| `ilmestyskirja` | `Ilmestyskirja` | 600 | review: merge |
| `jokaikinen` | `joka ikinen` | 600 | review: merge |
| `kansallisarkisto` | `Kansallisarkisto` | 586 | review: merge |
| `veikkausliiga` | `Veikkausliiga` | 571 | review: merge |
| `metsäkeskus` | `Metsäkeskus` | 511 | review: merge |
| `välimeri` | `Välimeri` | 497 | review: merge |
| `kansallisteatteri` | `Kansallisteatteri` | 487 | review: merge |
| `punkaharju` | `Punkaharju` | 486 | review: merge |
| `oulu` | `Oulu` | 478 | review: merge |
| `savo` | `Savo` | 474 | review: merge |
| `lääkäriliitto` | `Lääkäriliitto` | 467 | review: merge |
| `karjala` | `Karjala` | 447 | review: merge |
| `it-palvelu` | `IT-palvelu` | 60 | review: merge |
| `nato` | `Nato` | 433 | review: merge |
| `tilastokeskus` | `Tilastokeskus` | 425 | review: merge |
| `jäämeri` | `Jäämeri` | 411 | review: merge |
| `pohjola` | `Pohjola` | 409 | review: merge |
| `itämeri` | `Itämeri` | 403 | review: merge |
| `arkistolaitos` | `Arkistolaitos` | 396 | review: merge |
| `pohjanlahti` | `Pohjanlahti` | 396 | review: merge |
| `linnunrata` | `Linnunrata` | 392 | review: merge |
| `malta` | `mallas` | 381 | review: merge |
| `musiikkitalo` | `Musiikkitalo` | 365 | review: merge |
| `hesa` | `Helsinki` | 352 | review: merge |
| `jyväskylä` | `Jyväskylä` | 350 | review: merge |
| `siperia` | `Siperia` | 322 | review: merge |
| `tiehallinto` | `Tiehallinto` | 307 | review: merge |
| `kansaneläkelaitos` | `Kansaneläkelaitos` | 302 | review: merge |
| `mielenterveysseura` | `Mielenterveysseura` | 301 | review: merge |
| `asianajajaliitto` | `Asianajajaliitto` | 299 | review: merge |
| `teatterikorkeakoulu` | `Teatterikorkeakoulu` | 291 | review: merge |
| `tansania` | `Tansania` | 279 | review: merge |
| `kokkola` | `Kokkola` | 277 | review: merge |
| `kuvataideakatemia` | `Kuvataideakatemia` | 269 | review: merge |
| `säteilyturvakeskus` | `Säteilyturvakeskus` | 256 | review: merge |
| `yleisradio` | `Yleisradio` | 252 | review: merge |
| `hanko` | `Hanko` | 250 | review: merge |
| `afrikka` | `Afrikka` | 248 | review: merge |
| `poliisiammattikorkeakoulu` | `Poliisiammattikorkeakoulu` | 244 | review: merge |
| `merenkulkulaitos` | `Merenkulkulaitos` | 243 | review: merge |
| `ely-keskus` | `ELY-keskus` | 237 | review: merge |
| `koraani` | `Koraani` | 237 | review: merge |
| `pisa` | `Pisa` | 232 | review: merge |
| `d-vitamiini` | `D-vitamiini` | 223 | review: merge |
| `isännöintiliitto` | `Isännöintiliitto` | 219 | review: merge |
| `kanaria` | `Kanaria` | 216 | review: merge |
| `pohjanmaa` | `Pohjanmaa` | 214 | review: merge |
| `supo` | `Supo` | 212 | review: merge |
| `liikennevirasto` | `Liikennevirasto` | 205 | review: merge |
| `edes takaisin` | `edestakaisin` | 204 | review: merge |
| `halti` | `haltia` | 204 | review: merge |
| `nämä` | `tämä` | 199 | review: merge |
| `hailuoto` | `Hailuoto` | 198 | review: merge |
| `vartavasten` | `varta vasten` | 197 | review: merge |
| `keskuskauppakamari` | `Keskuskauppakamari` | 196 | review: merge |
| `viipuri` | `Viipuri` | 195 | review: merge |
| `espoo` | `Espoo` | 193 | review: merge |
| `kapkaupunki` | `Kapkaupunki` | 191 | review: merge |
| `pattaya` | `Pattaya` | 188 | review: merge |
| `Kokous` | `kokous` | 187 | review: merge |
| `MIELENTERVEYS` | `mielenterveys` | 186 | review: merge |
| `britannia` | `Britannia` | 186 | review: merge |
| `tsekki` | `tšekki` | 186 | review: merge |
| `ruokavirasto` | `Ruokavirasto` | 185 | review: merge |
| `soteuudistus` | `sote-uudistus` | 185 | review: merge |
| `Pää` | `pää` | 184 | review: merge |
| `Työ` | `työ` | 184 | review: merge |
| `vUOSI` | `vuosi` | 184 | review: merge |
| `Metalli` | `metalli` | 182 | review: merge |
| `piilaakso` | `Piilaakso` | 182 | review: merge |
| `KASVATUS` | `kasvatus` | 181 | review: merge |
| `Korkea` | `korkea` | 180 | review: merge |
| `Yksi` | `yksi` | 180 | review: merge |
| `montenegro` | `Montenegro` | 180 | review: merge |
| `Muistaa` | `muistaa` | 179 | review: merge |
| `ratahallintokeskus` | `Ratahallintokeskus` | 179 | review: merge |
| `sINÄ` | `sinä` | 179 | review: merge |
| `neuvostoliitto` | `Neuvostoliitto` | 178 | review: merge |
| `Kala` | `kala` | 177 | review: merge |
| `Hyvinvointi` | `hyvinvointi` | 175 | review: merge |
| `Luonnonvara` | `luonnonvara` | 175 | review: merge |
| `Mitata` | `mitata` | 175 | review: merge |
| `elisa` | `Elisa` | 173 | review: merge |
| `kymenlaakso` | `Kymenlaakso` | 173 | review: merge |
| `pISA` | `PISA` | 173 | review: merge |
| `Mikro` | `mikro` | 171 | review: merge |
| `KAHDEN` | `kaksi` | 170 | review: merge |
| `rautaruukki` | `Rautaruukki` | 169 | review: merge |
| `HANKE` | `hanke` | 168 | review: merge |
| `Suuntaa` | `suunta` | 168 | review: merge |
| `kiasma` | `Kiasma` | 168 | review: merge |
| `kreeta` | `Kreeta` | 168 | review: merge |
| `kahden` | `kaksi` | 166 | review: merge |
| `Maaseutuverkosto` | `maaseutuverkosto` | 165 | review: merge |
| `Mallinumero` | `mallinumero` | 165 | review: merge |
| `NIVELvaihe` | `nivelvaihe` | 165 | review: merge |
| `Palvelusäätiö` | `palvelusäätiö` | 165 | review: merge |
| `Raivo` | `raivo` | 165 | review: merge |
| `Seuraus` | `seuraus` | 165 | review: merge |
| `Sosiaalilautakunta` | `sosiaalilautakunta` | 165 | review: merge |
| `Syvä` | `syvä` | 165 | review: merge |
| `thaimaa` | `Thaimaa` | 165 | review: merge |
| `Diili` | `diili` | 164 | review: merge |
| `Laajakaista-internet` | `laajakaista-internet` | 164 | review: merge |
| `Reittiopas` | `reittiopas` | 164 | review: merge |
| `alko` | `Alko` | 164 | review: merge |
| `mikkeli` | `Mikkeli` | 164 | review: merge |
| `Ebay` | `eBay` | 163 | review: merge |
| `Eurokoodi` | `eurokoodi` | 163 | review: merge |
| `Maaseutuelinkeino` | `maaseutuelinkeino` | 163 | review: merge |
| `saturnus` | `Saturnus` | 163 | review: merge |
| `superpesis` | `Superpesis` | 163 | review: merge |
| `Konsernipalvelu` | `konsernipalvelu` | 162 | review: merge |
| `poliisihallitus` | `Poliisihallitus` | 162 | review: merge |
| `wi-fi-yhteys` | `wifi-yhteys` | 162 | review: merge |
| `Intranet` | `intranet` | 161 | review: merge |
| `MISSÄÄN` | `missään` | 161 | review: merge |
| `Yhteiskunta` | `yhteiskunta` | 161 | review: merge |
| `KÄYTTÖTALOUSOSA` | `käyttötalousosa` | 165 | review: merge |
| `hyväkseenKeski-suomi` | `Keski-Suomi` | 165 | review: merge |
| `ulko-ov` | `ulko-ovi` | 165 | review: merge |
| `Autovideo` | `autovideo` | 164 | review: merge |
| `Finanssineuvos` | `finanssineuvos` | 164 | review: merge |
| `Kilpailutoimisto` | `kilpailutoimisto` | 164 | review: merge |
| `ME` | `maailmanennätys` | 164 | review: merge |
| `Nobel-palkita` | `Nobel-palkittu` | 164 | review: merge |
| `Sport-autot` | `sport-auto` | 164 | review: merge |
| `Tuning-autot` | `tuning-auto` | 164 | review: merge |
| `lisätiedot:lisätieto` | `lisätieto` | 164 | review: merge |
| `näkymätlisätieto` | `lisätieto` | 164 | review: merge |
| `Graali` | `graali` | 163 | review: merge |
| `Halpikset` | `halpis` | 163 | review: merge |
| `Kotieläintuotanto` | `kotieläintuotanto` | 163 | review: merge |
| `Mara-ala` | `mara-ala` | 163 | review: merge |
| `SIJOITUSWARRANTTI` | `sijoituswarrantti` | 163 | review: merge |
| `Siikajoen` | `Siikajoki` | 163 | review: merge |
| `helpois` | `helppo` | 163 | review: merge |
| `kaipaaa` | `kaivata` | 163 | review: merge |
| `kokeneemmille` | `kokenut` | 163 | review: merge |
| `meilä` | `me` | 163 | review: merge |
| `pojalla` | `poika` | 163 | review: merge |
| `sanelea` | `sanella` | 163 | review: merge |
| `sonera` | `Sonera` | 163 | review: merge |
| `menopaluu` | `meno-paluu` | 374 | review: merge |
| `työsuojelurahasto` | `Työsuojelurahasto` | 280 | review: merge |
| `korisliiga` | `Korisliiga` | 208 | review: merge |
| `kennelliitto` | `Kennelliitto` | 203 | review: merge |
| `HIV-tartunta` | `hiv-tartunta` | 160 | review: merge |
| `Kunnanosa` | `kunnanosa` | 160 | review: merge |
| `TULI` | `tulla` | 160 | review: merge |
| `Vaahtera` | `vaahtera` | 160 | review: merge |
| `israel` | `Israel` | 160 | review: merge |
| `paraguay` | `Paraguay` | 160 | review: merge |
| `r-kioski` | `R-kioski` | 160 | review: merge |
| `KUNNON` | `kunnon` | 159 | review: merge |
| `Selvitysalue` | `selvitysalue` | 159 | review: merge |
| `kymijoki` | `Kymijoki` | 162 | review: merge |
| `KOULUTUSsuunnitelma` | `koulutussuunnitelma` | 158 | review: merge |
| `Pohjakartta` | `pohjakartta` | 158 | review: merge |
| `breto` | `bretoni` | 44 | review: merge |
| `kalkuttaa` | `Kalkutta` | 79 | review: merge |
| `krakata` | `Krakatau` | 103 | review: merge |
| `Tulima` | `Tulimaa` | 51 | review: merge |
| `orvo` | `orpo` | 171 | review: merge |
| `kattoohjelma` | `katto-ohjelma` | 179 | review: merge |
| `ostoohjelma` | `osto-ohjelma` | 180 | review: merge |
| `ahtaa` | `ahdas` | 2,795 | review: merge |
| `ken` | `kuka` | 2,685 | review: merge |
| `etsin` | `etsiä` | 2,309 | review: merge |
| `kisat` | `kisa` | 2,102 | review: merge |
| `laseri` | `laser` | 1,251 | review: merge |
| `laata` | `ladata` | 1,245 | review: merge |
| `hienostua` | `hienostunut` | 1,109 | review: merge |
| `siivo` | `siivota` | 994 | review: merge |
| `saali` | `saalis` | 986 | review: merge |
| `ilmavoima` | `ilmavoimat` | 744 | review: merge |
| `ympäröivä` | `ympäröidä` | 668 | review: merge |
| `kotimarkkina` | `kotimarkkinat` | 663 | review: merge |
| `liekö` | `olla` | 663 | review: merge |
| `sulje` | `sulkea` | 641 | review: merge |
| `suotuinen` | `suotuisa` | 636 | review: merge |
| `pumppata` | `pumpata` | 550 | review: merge |
| `mantere` | `manner` | 544 | review: merge |
| `kieroutua` | `kieroutunut` | 537 | review: merge |
| `pennu` | `pentu` | 526 | review: merge |
| `maavoima` | `maavoimat` | 524 | review: merge |
| `vuorotteluvapa` | `vuorotteluvapaa` | 505 | review: merge |
| `verovara` | `verovarat` | 447 | review: merge |
| `solariumi` | `solarium` | 441 | review: merge |
| `hashtagi` | `hashtag` | 427 | review: merge |
| `ulkofile` | `ulkofilee` | 419 | review: merge |
| `verkkari` | `verkkarit` | 417 | review: merge |
| `kutsunta` | `kutsunnat` | 405 | review: merge |
| `elokuvafestivaalit` | `elokuvafestivaali` | 404 | review: merge |
| `valtiopäivä` | `valtiopäivät` | 393 | review: merge |
| `pikkuhousu` | `pikkuhousut` | 391 | review: merge |
| `poliisivoima` | `poliisivoimat` | 388 | review: merge |
| `vaivautunut` | `vaivautua` | 375 | review: merge |
| `kasvo` | `kasvot` | 365 | review: merge |
| `aivo` | `aivot` | 313 | review: merge |
| `polkin` | `poljin` | 311 | review: merge |
| `hantti` | `hanttiin` | 306 | review: merge |
| `internetti` | `internet` | 306 | review: merge |
| `läpä` | `läppä` | 301 | review: merge |
| `taintua` | `taitaa` | 297 | review: merge |
| `pussuka` | `pussukka` | 290 | review: merge |
| `torkku` | `torkut` | 289 | review: merge |
| `useinmiten` | `useimmiten` | 274 | review: merge |
| `vänkätä` | `vängätä` | 268 | review: merge |
| `reformoida` | `reformoitu` | 259 | review: merge |
| `ympärysvalta` | `ympärysvallat` | 224 | review: merge |
| `sitsi` | `sitsit` | 216 | review: merge |
| `yöpaida` | `yöpaita` | 198 | review: merge |
| `mielipite` | `mielipide` | 194 | review: merge |
| `näidenkin` | `tämä` | 190 | review: merge |
| `ruu` | `ruukki` | 190 | review: merge |
| `saama` | `saada` | 190 | review: merge |
| `saapuminen` | `saapua` | 190 | review: merge |
| `kefiri` | `kefiiri` | 189 | review: merge |
| `käsitteli` | `käsitellä` | 189 | review: merge |
| `osmana` | `osmani` | 189 | review: merge |
| `ranskalaiset` | `ranskalainen` | 189 | review: merge |
| `terveä` | `terve` | 189 | review: merge |
| `henkilötiedot` | `henkilötieto` | 188 | review: merge |
| `jokkta` | `joka` | 188 | review: merge |
| `kaverei` | `kaveri` | 188 | review: merge |
| `kuninka` | `kuningas` | 188 | review: merge |
| `piirakkavuoa` | `piirakkavuoka` | 188 | review: merge |
| `taitelija` | `taiteilija` | 188 | review: merge |
| `kilpailijama` | `kilpailijamaa` | 187 | review: merge |
| `sprinti` | `sprintti` | 187 | review: merge |
| `tapaama` | `tavata` | 187 | review: merge |
| `toimistohotelleista` | `toimistohotelli` | 187 | review: merge |
| `tunte` | `tunne` | 187 | review: merge |
| `vettä` | `vesi` | 187 | review: merge |
| `kirko` | `kirkko` | 186 | review: merge |
| `korttimaksaa` | `korttimaksaminen` | 186 | review: merge |
| `löydettyäsi` | `löytää` | 186 | review: merge |
| `pesemtä` | `pestä` | 186 | review: merge |
| `shoppailema` | `shoppailla` | 186 | review: merge |
| `tältä` | `tämä` | 186 | review: merge |
| `elasta` | `elastaani` | 185 | review: merge |
| `kaupungissa` | `kaupunki` | 185 | review: merge |
| `kuunteleminen` | `kuunnella` | 185 | review: merge |
| `merkitty` | `merkitä` | 185 | review: merge |
| `muuttamattoma` | `muuttamaton` | 185 | review: merge |
| `ops` | `opetussuunnitelma` | 185 | review: merge |
| `suurtaka` | `suuri` | 185 | review: merge |
| `sähkön` | `sähkö` | 185 | review: merge |
| `työtehtäviisi` | `työtehtävä` | 185 | review: merge |
| `asiakkaa` | `asiakas` | 184 | review: merge |
| `ente` | `ennen` | 184 | review: merge |
| `juoksukengä` | `juoksukenkä` | 184 | review: merge |
| `osallistumisesi` | `osallistua` | 184 | review: merge |
| `ratsas` | `ratsastaa` | 184 | review: merge |
| `toisista` | `toinen` | 184 | review: merge |
| `versiota` | `versio` | 184 | review: merge |
| `viittasi` | `viitata` | 184 | review: merge |
| `iskeea` | `iskeeminen` | 183 | review: merge |
| `kävikö` | `käydä` | 183 | review: merge |
| `laajempi` | `laaja` | 183 | review: merge |
| `lopunaja` | `lopunaika` | 183 | review: merge |
| `messuilla` | `messut` | 183 | review: merge |
| `muillaka` | `muu` | 183 | review: merge |
| `niiia` | `niin` | 183 | review: merge |
| `rennompa` | `rento` | 183 | review: merge |
| `sidotus` | `sitoa` | 183 | review: merge |
| `siko` | `sika` | 183 | review: merge |
| `tyylikkäi` | `tyylikäs` | 183 | review: merge |
| `mallima` | `mallimaa` | 182 | review: merge |
| `perinte` | `perinne` | 182 | review: merge |
| `perinteeksi` | `perinne` | 182 | review: merge |
| `politiikko` | `poliitikko` | 182 | review: merge |
| `suuremmi` | `suuri` | 182 | review: merge |
| `unohditko` | `unohtaa` | 182 | review: merge |
| `yritykselle` | `yritys` | 182 | review: merge |
| `avatari` | `avatar` | 181 | review: merge |
| `huomaat` | `huomata` | 181 | review: merge |
| `kotihoidontua` | `kotihoidontuki` | 181 | review: merge |
| `löi` | `lyödä` | 181 | review: merge |
| `ostettavi` | `ostaa` | 181 | review: merge |
| `reeni` | `treeni` | 181 | review: merge |
| `tästä` | `tämä` | 181 | review: merge |
| `valin` | `väline` | 181 | review: merge |
| `edullisima` | `edullinen` | 180 | review: merge |
| `miehellä` | `mies` | 180 | review: merge |
| `olisin` | `olla` | 180 | review: merge |
| `sukupuoltaa` | `sukupuoli` | 180 | review: merge |
| `tehty` | `tehdä` | 180 | review: merge |
| `riida` | `riita` | 179 | review: merge |
| `ryhmää` | `ryhmä` | 179 | review: merge |
| `silmiä` | `silmä` | 179 | review: merge |
| `taivaha` | `taivas` | 179 | review: merge |
| `lapsestaan` | `lapsi` | 178 | review: merge |
| `jälkiruua` | `jälkiruoka` | 177 | review: merge |
| `kapernauma` | `Kapernaum` | 177 | review: merge |
| `kodistasi` | `koti` | 177 | review: merge |
| `tehdy` | `tehdä` | 177 | review: merge |
| `asennetta` | `asentaa` | 176 | review: merge |
| `justiin` | `juuri` | 176 | review: merge |
| `kotiutu` | `kotiutus` | 176 | review: merge |
| `oon` | `olla` | 176 | review: merge |
| `pidetty` | `pitää` | 176 | review: merge |
| `suunnittelema` | `suunnitella` | 176 | review: merge |
| `toivoo` | `toivoa` | 176 | review: merge |
| `ympäristöjohtaa` | `ympäristöjohtaminen` | 176 | review: merge |
| `liippa` | `liipata` | 175 | review: merge |
| `mainitsin` | `mainita` | 175 | review: merge |
| `mitenkä` | `mitenkään` | 175 | review: merge |
| `näkemyksi` | `näkemys` | 175 | review: merge |
| `citymarketti` | `Citymarket` | 174 | review: merge |
| `kaupa` | `kauppa` | 174 | review: merge |
| `käytäs` | `käydä` | 174 | review: merge |
| `slogani` | `slogan` | 174 | review: merge |
| `suositumpa` | `suosittu` | 174 | review: merge |
| `tilante` | `tilanne` | 174 | review: merge |
| `vieraillemme` | `vieras` | 174 | review: merge |
| `yhe` | `yksi` | 174 | review: merge |
| `emännä` | `emäntä` | 173 | review: merge |
| `hypi` | `hype` | 173 | review: merge |
| `inti` | `intti` | 173 | review: merge |
| `lammi` | `lampi` | 173 | review: merge |
| `motonetti` | `Motonet` | 173 | review: merge |
| `pelkääväinen` | `pelätä` | 173 | review: merge |
| `säihky` | `säihkyä` | 173 | review: merge |
| `tilaaa` | `tilata` | 173 | review: merge |
| `haluamme` | `haluta` | 172 | review: merge |
| `hyväksyminen` | `hyväksyä` | 172 | review: merge |
| `kauempaa` | `kaukaa` | 172 | review: merge |
| `keskitytty` | `keskittyä` | 172 | review: merge |
| `omaishoidontua` | `omaishoidontuki` | 172 | review: merge |
| `prostituoida` | `prostituoitu` | 172 | review: merge |
| `ravitseminen` | `ravita` | 172 | review: merge |
| `saatuasi` | `saada` | 172 | review: merge |
| `syö` | `syöjä` | 172 | review: merge |
| `tekemääni` | `tehdä` | 172 | review: merge |
| `ajurit` | `ajuri` | 171 | review: merge |
| `exä` | `ex` | 171 | review: merge |
| `häiriökäyttäytyä` | `häiriökäyttäytyminen` | 171 | review: merge |
| `korjausvela` | `korjausvelka` | 171 | review: merge |
| `kummis` | `kumminkin` | 171 | review: merge |
| `peseminen` | `pestä` | 171 | review: merge |
| `saavuttuamme` | `saapua` | 171 | review: merge |
| `askartele` | `askarrella` | 170 | review: merge |
| `hyppysi` | `hyppyset` | 170 | review: merge |
| `nautinta` | `nautinto` | 170 | review: merge |
| `tuotteilla` | `tuote` | 170 | review: merge |
| `voitolla` | `voitto` | 170 | review: merge |
| `KEHITTÄMIS` | `kehittää` | 169 | review: merge |
| `freesa` | `freesata` | 169 | review: merge |
| `henkilöstökula` | `henkilöstökulu` | 169 | review: merge |
| `kahvin` | `kahvinkeitin` | 169 | review: merge |
| `tarvitsemiaan` | `tarvita` | 169 | review: merge |
| `voivat` | `voida` | 169 | review: merge |
| `jakelea` | `jaella` | 168 | review: merge |
| `kaus` | `kausi` | 168 | review: merge |
| `kokeneemma` | `kokenut` | 168 | review: merge |
| `puheli` | `puhelin` | 168 | review: merge |
| `seksikkää` | `seksikäs` | 168 | review: merge |
| `sivui` | `sivu` | 168 | review: merge |
| `aivoja` | `aivot` | 167 | review: merge |
| `ansaitsema` | `ansaita` | 167 | review: merge |
| `kohtaama` | `kohdata` | 167 | review: merge |
| `menkää` | `mennä` | 167 | review: merge |
| `myllykoskeä` | `Myllykoski` | 167 | review: merge |
| `paiva` | `päivä` | 167 | review: merge |
| `työskenteli` | `työskennellä` | 167 | review: merge |
| `useammassa` | `usea` | 167 | review: merge |
| `Varata` | `varata` | 158 | review: merge |
| `kaukasia` | `Kaukasia` | 121 | review: merge |
| `sango` | `sanko` | 112 | review: merge |
| `Salomonsaari` | `Salomonsaaret` | 99 | review: merge |
| `Falklandinsaari` | `Falklandinsaaret` | 91 | review: merge |
| `Cookinsaari` | `Cookinsaaret` | 70 | review: merge |
| `Caymansaari` | `Caymansaaret` | 67 | review: merge |
| `komori` | `Komorit` | 56 | review: merge |
| `Apenniini` | `Apenniinit` | 51 | review: merge |
| `Marshallinsaari` | `Marshallinsaaret` | 39 | review: merge |
| `ennakkoluulottoma` | `ennakkoluuloton` | 163 | review: merge |
| `haluamiaan` | `haluta` | 163 | review: merge |
| `toisia` | `toinen` | 163 | review: merge |
| `tuotteisiimme` | `tuote` | 163 | review: merge |
| `vakuudettomi` | `vakuudeton` | 163 | review: merge |
| `MBAohjelma` | `MBA-ohjelma` | 162 | review: merge |
| `Ratsastusseura` | `ratsastusseura` | 162 | review: merge |
| `TURVALLISUUSkartoitus` | `turvallisuuskartoitus` | 162 | review: merge |
| `Teollisuusalo` | `teollisuusala` | 162 | review: merge |
| `VAPAUTUShakemus` | `vapautushakemus` | 162 | review: merge |
| `tilaajavastuulain` | `tilaajavastuulaki` | 163 | review: merge |
| `töi` | `työ` | 163 | review: merge |
| `viittiä` | `viitsiä` | 163 | review: merge |
| `vähättelyä` | `vähättely` | 163 | review: merge |
| `hupenea` | `huveta` | 162 | review: merge |
| `kelpaamattoma` | `kelpaamaton` | 162 | review: merge |
| `tägi` | `tagi` | 380 | review: merge |
| `humanitäärinen` | `humanitaarinen` | 327 | review: merge |
| `tsekkiläinen` | `tšekkiläinen` | 316 | review: merge |
| `tanaan` | `tänään` | 188 | review: merge |
| `autoritäärinen` | `autoritaarinen` | 173 | review: merge |
| `vältä` | `välttyä` | 173 | review: merge |
| `pelli` | `pelti` | 536 | review: merge |
| `kiintoaines` | `kiintoaine` | 302 | review: merge |
| `hitaa` | `hidas` | 166 | review: merge |
| `kodissa` | `koti` | 166 | review: merge |
| `kysymyksi` | `kysymys` | 166 | review: merge |
| `opintovapa` | `opintovapaa` | 166 | review: merge |
| `päällystetty` | `päällystää` | 166 | review: merge |
| `kirjanpitoohjelma` | `kirjanpito-ohjelma` | 165 | review: merge |
| `kylmempä` | `kylmä` | 165 | review: merge |
| `voito` | `voitto` | 165 | review: merge |
| `ylimmäs` | `ylin` | 165 | review: merge |
| `heikompi` | `heikko` | 164 | review: merge |
| `kohtaavatko` | `kohdata` | 164 | review: merge |
| `kuiteski` | `kuitenkin` | 164 | review: merge |
| `osote` | `osoite` | 164 | review: merge |
| `tulevaisuudessaka` | `tulevaisuus` | 164 | review: merge |
| `vastuuvela` | `vastuuvelka` | 164 | review: merge |
| `digga` | `digata` | 163 | review: merge |
| `diggata` | `digata` | 79 | review: merge |
| `toise` | `toinen` | 185 | review: merge |
| `kaukoidä` | `Kaukoitä` | 143 | review: merge |

### Dropped by 2+ flags: random sample of 0 of 0 in the window

| rank | lemma | flags |
|---:|---|---|

### Single flag, not yet reviewed: 0 (kept until reviewed)


Reviewed decisions applied in the window: 18,417 (keep 9,271, drop 9,146); review merges: 4,139.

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

