# Review report: zh (full)

- Ranking score: `frequency`; 140,544 candidate lemmas ranked.
- Tokens counted: 461,503,889 in 570,058 documents, 66 shards, 100 dispersion parts.
- Lemma release: `honeyeater_lemma_zh` 1.33.0 (sha256 `2b760c8cfcb5cd86`); fallback `backend`, units on; honeyeater `d52944d05f2f`.

## Corpus and hygiene

| source | shards | documents | lines kept | tokens | dropped by hygiene |
|---|---|---|---|---|---|
| hplt-v2-zh | 65 | 568,299 | 13,325,001 | 461,152,136 | alpha 1,012,677, exact_dup 1,377,712, gap 200,513, langid 952,369, length 282,211, near_dup 193,122, traditional 138,592, traditional_doc 159,564 |
| tatoeba-cmn | 1 | 1,759 | 49,192 | 351,753 | alpha 88, gap 6, length 21, near_dup 353, traditional 39,824 |

Japanese-style host tokens (an ending that took its host's lemma): 0. Occurrences not counted (punctuation, a lemma failing the language pattern): 5,325,356. Sentences: 23,990,509.

## Units

Counted occurrences by kind: compound 318,016 (0.07%), compound1 5,707,763 (1.24%), construction 2,855,523 (0.62%), phrase 3,810,174 (0.83%), word 448,812,413 (97.25%). A compound replaces its member words (a compound is a word); a phrase or construction counts next to its member words.

| unit type | distinct headwords found | occurrences found |
|---|---|---|
| compound | 44,972 | 6,030,208 |
| construction | 13 | 2,855,631 |
| phrase | 3,041 | 3,810,216 |

### Top compound units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `说话` | 86,770 | 51,868 | 676 |
| `点头` | 85,504 | 47,140 | 687 |
| `担心` | 66,067 | 45,599 | 885 |
| `开口` | 55,345 | 30,414 | 1056 |
| `报名` | 51,199 | 14,926 | 1171 |
| `放心` | 50,212 | 37,466 | 1172 |
| `摇头` | 42,797 | 29,789 | 1394 |
| `毕业` | 39,724 | 20,160 | 1512 |
| `吃饭` | 35,268 | 21,032 | 1691 |
| `回家` | 33,826 | 22,202 | 1750 |
| `动手` | 26,996 | 18,905 | 2103 |
| `结婚` | 26,761 | 13,778 | 2123 |
| `帮忙` | 25,572 | 18,755 | 2209 |
| `身子` | 25,039 | 15,617 | 1955 |
| `娱乐城` | 24,515 | 3,068 | - |
| `受伤` | 23,974 | 16,770 | 2352 |
| `怀孕` | 23,634 | 8,512 | 2374 |
| `生气` | 22,295 | 15,526 | 2506 |
| `睡觉` | 22,275 | 14,701 | 2509 |
| `留学` | 21,849 | 5,571 | 2552 |
| `见面` | 20,127 | 15,317 | 2734 |
| `深圳市` | 18,765 | 8,259 | 2895 |
| `北京市` | 17,752 | 8,417 | 3013 |
| `阵法` | 17,678 | 5,195 | 2946 |
| `减肥` | 17,501 | 4,987 | 3055 |

### Top construction units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `把 + 名词 + 动词` | 878,510 | 265,268 | 48 |
| `被 + 动词` | 817,186 | 244,609 | 55 |
| `是…的` | 282,523 | 148,487 | 181 |
| `动词 + 得 + 补语` | 264,159 | 120,665 | 198 |
| `动词 + 得/不 + 补语` | 248,103 | 129,387 | 211 |
| `是 + 谓语 + 的` | 199,827 | 117,127 | 264 |
| `比 + 名词 + 形容词` | 144,698 | 94,201 | 377 |
| `动词 + 得/不 + 起` | 17,065 | 14,343 | 3108 |
| `动词 + 得/不 + 动` | 2,478 | 2,283 | 12508 |
| `动词 + 得/不 + 下` | 593 | 577 | 30481 |
| `给 + 动词` | 359 | 342 | 39958 |
| `为…所 + 动词` | 82 | 82 | 93697 |
| `快…了` | 48 | 48 | 126166 |

### Top phrase units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `在〜中` | 213,647 | 123,396 | 246 |
| `在〜下` | 163,130 | 106,652 | 320 |
| `虽然…但` | 116,901 | 70,542 | 481 |
| `在〜上` | 112,906 | 80,076 | 500 |
| `以〜为〜` | 86,337 | 56,384 | 680 |
| `虽然…但是` | 85,559 | 48,780 | 686 |
| `在…时` | 70,919 | 52,243 | 824 |
| `在…的时候` | 68,691 | 49,069 | 855 |
| `连…都` | 65,307 | 47,114 | 896 |
| `如果…就` | 59,732 | 45,452 | 979 |
| `就算…也` | 59,240 | 39,447 | 994 |
| `当…时` | 56,557 | 39,272 | 1032 |
| `只要…就` | 52,706 | 41,788 | 1129 |
| `对于〜来说` | 49,653 | 36,534 | 1213 |
| `尤其是` | 48,116 | 38,646 | 1250 |
| `特别是` | 40,373 | 32,410 | 1484 |
| `看起来` | 40,294 | 29,300 | 1490 |
| `不是…而是` | 40,197 | 33,019 | 1494 |
| `像〜一样` | 39,154 | 29,884 | 1534 |
| `如果…那么` | 36,718 | 27,161 | 1626 |
| `无论…都` | 35,871 | 30,150 | 1667 |
| `对〜来说` | 34,538 | 27,413 | 1717 |
| `当…的时候` | 33,084 | 24,709 | 1782 |
| `从〜开始` | 32,482 | 27,490 | 1802 |
| `因为…所以` | 31,821 | 25,680 | 1842 |

## Rank shifts against the live snapshot (`reference/lemmas/zh.json`)

Live list 40,061 lemmas, this build 140,544; 38,013 shared. Spearman rank correlation on the shared lemmas 0.931; median rank ratio 1.09x.
Overlap of this build's top-k with the live top-k: top 1,000 91.3%, top 5,000 91.5%, top 20,000 90.2%.

### Biggest risers (rank improves)

| lemma | live rank | new rank | change |
|---|---|---|---|
| `一流` | 39434 | 2847 | -36,587 |
| `上下` | 38759 | 2178 | -36,581 |
| `就是` | 35424 | 2273 | -33,151 |
| `进出口` | 35874 | 4433 | -31,441 |
| `派出` | 35436 | 4966 | -30,470 |
| `梦见` | 26829 | 2644 | -24,185 |
| `半点` | 28542 | 4691 | -23,851 |
| `几分` | 25426 | 3075 | -22,351 |
| `这般` | 25230 | 3665 | -21,565 |
| `买家` | 25425 | 4909 | -20,516 |
| `待#dài` | 19502 | 2056 | -17,446 |
| `看似` | 20317 | 3808 | -16,509 |
| `集成` | 15411 | 3399 | -12,012 |
| `眼里` | 13886 | 2616 | -11,270 |
| `当#dàng` | 14690 | 3769 | -10,921 |

### Biggest fallers (rank worsens)

| lemma | live rank | new rank | change |
|---|---|---|---|
| `请勿` | 4455 | 118839 | +114,384 |
| `绝不` | 2837 | 105342 | +102,505 |
| `可不` | 3635 | 105765 | +102,130 |
| `不由得` | 4791 | 94346 | +89,555 |
| `半年` | 2288 | 77749 | +75,461 |
| `一部分` | 2334 | 70529 | +68,195 |
| `九五至尊` | 4051 | 55291 | +51,240 |
| `回事` | 2029 | 52628 | +50,599 |
| `闪过` | 4339 | 47587 | +43,248 |
| `稳赚` | 3711 | 36462 | +32,751 |
| `赛马会` | 1465 | 33748 | +32,283 |
| `彩图` | 4309 | 34393 | +30,084 |
| `吉尔吉斯斯坦` | 4448 | 31692 | +27,244 |
| `美观` | 4989 | 32177 | +27,188 |
| `本站` | 3543 | 30230 | +26,687 |

### Newly in the top 5,000

| lemma | live rank | new rank | change |
|---|---|---|---|
| `心中` | - | 580 | - |
| `在…时` | - | 824 | - |
| `有着` | - | 826 | - |
| `在…的时候` | 5854 | 855 | -4,999 |
| `露#lòu` | - | 989 | - |
| `倒是` | - | 1004 | - |
| `回#mw` | 5074 | 1118 | -3,956 |
| `若是` | - | 1148 | - |
| `这时` | - | 1155 | - |
| `留下` | 5956 | 1161 | -4,795 |
| `等等` | - | 1260 | - |
| `人家#rénjia` | 5388 | 1266 | -4,122 |
| `看起来` | - | 1490 | - |
| `天下` | - | 1583 | - |
| `只不过` | - | 1660 | - |

### Dropped out of the live top 5,000

| lemma | live rank | new rank | change |
|---|---|---|---|
| `时时` | 36 | 5605 | +5,569 |
| `开奖` | 402 | 8022 | +7,620 |
| `李` | 506 | - | - |
| `蛋蛋` | 777 | - | - |
| `云` | 818 | - | - |
| `投注` | 825 | 7682 | +6,857 |
| `走势图` | 830 | 10493 | +9,663 |
| `杨` | 886 | - | - |
| `彩票` | 1241 | 6063 | +4,822 |
| `飞艇` | 1448 | 19085 | +17,637 |
| `赛马会` | 1465 | 33748 | +32,283 |
| `肖` | 1476 | - | - |
| `更是` | 1497 | - | - |
| `如果…的话` | 1500 | 5021 | +3,521 |
| `农场` | 1522 | 7464 | +5,942 |

## Ported frequer checks

### Form-ratio outliers (286)

A surface form far more frequent than the lemma's median form.

| rank | lemma | freq | detail |
|---|---|---|---|
| 1 | `的` | 25,005,024 | median form 3080; `的` 24,997,027 (8116x) |
| 4 | `一` | 6,526,065 | median form 536; `一` 5,986,875 (11170x) |
| 28 | `说` | 1,343,758 | median form 767; `说` 1,342,721 (1751x) |
| 43 | `三` | 973,541 | median form 475; `三` 573,487 (1207x) |
| 86 | `做` | 574,422 | median form 555; `做` 572,952 (1032x) |
| 137 | `十` | 363,844 | median form 186; `10` 206,701 (1111x) |
| 164 | `六` | 299,719 | median form 10; `6` 194,161 (19416x), `六` 104,193 (10419x) |
| 188 | `那么` | 276,015 | median form 144; `那么` 275,839 (1916x) |
| 240 | `有限公司` | 218,655 | median form 30; `有限公司` 218,541 (7285x) |
| 263 | `以及` | 200,052 | median form 48.5; `以及` 199,950 (4123x) |
| 351 | `二十` | 150,794 | median form 16.5; `20` 118,346 (7172x), `二十` 32,413 (1964x) |
| 428 | `十二` | 128,743 | median form 51; `12` 109,411 (2145x) |
| 437 | `处理` | 127,252 | median form 62; `处理` 127,184 (2051x) |
| 461 | `为什么` | 120,843 | median form 8; `为什么` 120,833 (15104x) |
| 469 | `不错` | 118,706 | median form 101; `不错` 118,599 (1174x) |
| 490 | `十一` | 115,211 | median form 18; `11` 103,516 (5751x) |
| 538 | `随着` | 104,897 | median form 69; `随着` 104,814 (1519x) |
| 593 | `基本` | 95,080 | median form 46; `基本` 95,030 (2066x) |
| 644 | `十五` | 89,619 | median form 8; `15` 77,731 (9716x), `十五` 11,878 (1485x) |
| 647 | `越来越` | 89,380 | median form 14; `越来越` 87,513 (6251x) |
| 681 | `咨询` | 86,330 | median form 71; `咨询` 86,214 (1214x) |
| 688 | `历史` | 85,333 | median form 29; `历史` 85,303 (2941x) |
| 724 | `来自` | 79,995 | median form 43; `来自` 79,939 (1859x) |
| 746 | `人们` | 78,181 | median form 18; `人们` 78,160 (4342x) |
| 843 | `十八` | 69,459 | median form 9; `18` 54,582 (6065x), `十八` 14,866 (1652x) |

_261 more not shown._

### Singular/plural mismatch (0)

Lemma looks like a plural whose stripped form maps to another listed lemma.

_none_

### Lemma consistency (2)

Lemma that, met alone, lemmatises to another listed lemma (single words, so a hint, not a verdict).

| rank | lemma | freq | detail |
|---|---|---|---|
| 6832 | `静静` | 6,003 | alone, `静静` lemmatises to `静` (rank 3,081) |
| 7736 | `纪录` | 5,030 | alone, `纪录` lemmatises to `记录` (rank 1,112) |

### Short lemmas (1,574)

Check these are real words.

| rank | lemma | freq | detail |
|---|---|---|---|
| 1 | `的` | 25,005,024 | `的` -> `的`, `得` -> `得#dé`, `地` -> `地#de`, `嘅` -> `的`, `白勺` -> `白勺` |
| 3 | `是` | 7,157,856 | `是` -> `是`, `昰` -> `是` |
| 4 | `一` | 6,526,065 | `一` -> `一`, `1` -> `一`, `①` -> `一`, `I` -> `?`, `Ⅰ` -> `?` |
| 5 | `在` | 4,779,561 | `在` -> `在` |
| 6 | `不` | 4,738,620 | `不` -> `不` |
| 7 | `个` | 3,738,062 | `个` -> `个` |
| 8 | `这` | 3,571,392 | `这` -> `这` |
| 9 | `我` | 2,975,208 | `我` -> `我` |
| 10 | `就` | 2,888,228 | `就` -> `就` |
| 11 | `有` | 2,821,311 | `有` -> `有` |
| 12 | `和` | 2,623,628 | `和` -> `和` |
| 13 | `也` | 2,531,027 | `也` -> `也` |
| 14 | `他` | 2,422,729 | `他` -> `他` |
| 15 | `人` | 2,300,849 | `人` -> `人` |
| 16 | `你` | 2,272,341 | `你` -> `你`, `妳` -> `你`, `伱` -> `伱` |
| 19 | `都` | 1,865,623 | `都` -> `都` |
| 23 | `会` | 1,526,132 | `会` -> `会` |
| 26 | `多` | 1,353,958 | `多` -> `多` |
| 27 | `那` | 1,348,180 | `那` -> `那` |
| 28 | `说` | 1,343,758 | `说` -> `说`, `说说` -> `?`, `不说` -> `?` |
| 29 | `要` | 1,286,762 | `要` -> `要` |
| 30 | `很` | 1,277,599 | `很` -> `很` |
| 31 | `年` | 1,265,893 | `年` -> `年` |
| 32 | `能` | 1,249,273 | `能` -> `能` |
| 33 | `对` | 1,232,525 | `对` -> `对` |

_1,549 more not shown._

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
| 75 | `中国` | 616,098 | PROPN 99%, capitalised forms 0% |
| 172 | `美国` | 291,443 | PROPN 96%, capitalised forms 0% |
| 366 | `北京` | 147,576 | PROPN 99%, capitalised forms 0% |
| 414 | `王` | 133,672 | PROPN 89%, capitalised forms 0% |
| 456 | `日本` | 122,204 | PROPN 97%, capitalised forms 0% |
| 497 | `上海` | 113,465 | PROPN 98%, capitalised forms 0% |
| 574 | `叶` | 98,190 | PROPN 99%, capitalised forms 0% |
| 707 | `韩国` | 82,391 | PROPN 100%, capitalised forms 0% |
| 882 | `香港` | 66,590 | PROPN 99%, capitalised forms 0% |
| 956 | `英国` | 61,094 | PROPN 98%, capitalised forms 0% |
| 992 | `欧洲` | 59,260 | PROPN 100%, capitalised forms 0% |
| 1030 | `台湾` | 56,798 | PROPN 83%, capitalised forms 0% |
| 1070 | `广州` | 54,691 | PROPN 100%, capitalised forms 0% |
| 1308 | `深圳` | 45,592 | PROPN 100%, capitalised forms 0% |
| 1366 | `德国` | 43,866 | PROPN 99%, capitalised forms 0% |
| 1408 | `微信` | 42,573 | PROPN 100%, capitalised forms 0% |
| 1469 | `广东` | 40,671 | PROPN 99%, capitalised forms 0% |
| 1557 | `重庆` | 38,526 | PROPN 98%, capitalised forms 0% |
| 1648 | `金` | 36,248 | PROPN 57%, capitalised forms 0% |
| 1714 | `苹果` | 34,574 | PROPN 64%, capitalised forms 0% |
| 1730 | `法国` | 34,174 | PROPN 97%, capitalised forms 0% |
| 1773 | `林` | 33,271 | PROPN 77%, capitalised forms 0% |
| 1864 | `俄罗斯` | 31,291 | PROPN 100%, capitalised forms 0% |
| 1912 | `武汉` | 30,392 | PROPN 98%, capitalised forms 0% |
| 1919 | `山东` | 30,250 | PROPN 100%, capitalised forms 0% |

## Alternative ranking scores

How each score reorders the default's top 5,000. Dispersion is over hash buckets of documents; see README for the definitions. Rows are the biggest risers and fallers.

| score | top-5k overlap | Spearman |
|---|---|---|
| document_frequency | 90.8% | 0.916 |
| juilland_u | 99.7% | 1.000 |
| juilland_u_corrected | 99.7% | 1.000 |
| dp_adjusted | 99.1% | 0.999 |
| cd_blend | 95.4% | 0.974 |

### `document_frequency`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `没有…而是` | 6405 | 4809 | -1,596 | 6,763 | 6,268 | 0.984 | 0.063 |
| `不用说` | 6536 | 4941 | -1,595 | 6,584 | 6,044 | 0.986 | 0.057 |
| `备受` | 6377 | 4800 | -1,577 | 6,805 | 6,288 | 0.988 | 0.051 |
| `例外` | 6291 | 4726 | -1,565 | 6,952 | 6,399 | 0.987 | 0.053 |
| `深厚` | 6494 | 4980 | -1,514 | 6,642 | 5,983 | 0.987 | 0.054 |
| `林逸` | 4797 | 26264 | +21,467 | 10,107 | 554 | 0.947 | 0.211 |
| `林风` | 3407 | 24715 | +21,308 | 15,640 | 610 | 0.948 | 0.210 |
| `自述` | 3301 | 15135 | +11,834 | 16,259 | 1,272 | 0.956 | 0.172 |
| `白癜风` | 2563 | 14033 | +11,470 | 22,060 | 1,422 | 0.958 | 0.153 |
| `癫痫` | 4471 | 13668 | +9,197 | 11,090 | 1,476 | 0.959 | 0.162 |

### `juilland_u`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `表现出` | 4521 | 4475 | -46 | 10,977 | 9,549 | 0.990 | 0.043 |
| `由于…所以` | 4512 | 4466 | -46 | 11,000 | 9,653 | 0.990 | 0.036 |
| `忽略` | 4734 | 4689 | -45 | 10,306 | 8,943 | 0.989 | 0.045 |
| `迎接` | 4516 | 4472 | -44 | 10,985 | 9,181 | 0.989 | 0.043 |
| `刚好` | 4749 | 4705 | -44 | 10,276 | 8,716 | 0.988 | 0.046 |
| `胖` | 2648 | 3137 | +489 | 21,222 | 7,054 | 0.796 | 0.300 |
| `份额` | 3180 | 3394 | +214 | 16,880 | 5,953 | 0.913 | 0.229 |
| `签名` | 4870 | 5057 | +187 | 9,885 | 3,931 | 0.928 | 0.214 |
| `幼儿` | 3795 | 3962 | +167 | 13,731 | 3,134 | 0.935 | 0.219 |
| `生育` | 4628 | 4791 | +163 | 10,623 | 4,329 | 0.934 | 0.160 |

### `juilland_u_corrected`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `由于…所以` | 4512 | 4465 | -47 | 11,000 | 9,653 | 0.990 | 0.036 |
| `表现出` | 4521 | 4475 | -46 | 10,977 | 9,549 | 0.990 | 0.043 |
| `忽略` | 4734 | 4689 | -45 | 10,306 | 8,943 | 0.989 | 0.045 |
| `迎接` | 4516 | 4472 | -44 | 10,985 | 9,181 | 0.989 | 0.043 |
| `刚好` | 4749 | 4705 | -44 | 10,276 | 8,716 | 0.988 | 0.046 |
| `胖` | 2648 | 3137 | +489 | 21,222 | 7,054 | 0.796 | 0.300 |
| `份额` | 3180 | 3395 | +215 | 16,880 | 5,953 | 0.913 | 0.229 |
| `签名` | 4870 | 5060 | +190 | 9,885 | 3,931 | 0.928 | 0.214 |
| `幼儿` | 3795 | 3962 | +167 | 13,731 | 3,134 | 0.935 | 0.219 |
| `生育` | 4628 | 4792 | +164 | 10,623 | 4,329 | 0.934 | 0.160 |

### `dp_adjusted`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `陆续` | 4678 | 4532 | -146 | 10,464 | 9,321 | 0.990 | 0.039 |
| `由于…所以` | 4512 | 4366 | -146 | 11,000 | 9,653 | 0.990 | 0.036 |
| `四处` | 4659 | 4514 | -145 | 10,524 | 9,139 | 0.990 | 0.038 |
| `不顾` | 4915 | 4772 | -143 | 9,743 | 8,572 | 0.990 | 0.043 |
| `雄厚` | 5059 | 4917 | -142 | 9,368 | 8,152 | 0.989 | 0.042 |
| `胖` | 2648 | 3355 | +707 | 21,222 | 7,054 | 0.796 | 0.300 |
| `头像` | 1934 | 2516 | +582 | 30,354 | 2,313 | 0.925 | 0.300 |
| `签名` | 4870 | 5426 | +556 | 9,885 | 3,931 | 0.928 | 0.214 |
| `唯` | 2649 | 3201 | +552 | 21,221 | 6,052 | 0.934 | 0.260 |
| `份额` | 3180 | 3731 | +551 | 16,880 | 5,953 | 0.913 | 0.229 |

### `cd_blend`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `之所以…是因为` | 5617 | 4847 | -770 | 8,122 | 7,514 | 0.989 | 0.046 |
| `除此之外` | 5751 | 4982 | -769 | 7,835 | 7,259 | 0.989 | 0.044 |
| `掀起` | 5695 | 4947 | -748 | 7,973 | 7,256 | 0.986 | 0.053 |
| `无论如何` | 5626 | 4885 | -741 | 8,108 | 7,368 | 0.988 | 0.051 |
| `来得及` | 5653 | 4916 | -737 | 8,050 | 7,290 | 0.990 | 0.042 |
| `林逸` | 4797 | 11454 | +6,657 | 10,107 | 554 | 0.947 | 0.211 |
| `林风` | 3407 | 9502 | +6,095 | 15,640 | 610 | 0.948 | 0.210 |
| `自述` | 3301 | 7143 | +3,842 | 16,259 | 1,272 | 0.956 | 0.172 |
| `白癜风` | 2563 | 6174 | +3,611 | 22,060 | 1,422 | 0.958 | 0.153 |
| `癫痫` | 4471 | 7809 | +3,338 | 11,090 | 1,476 | 0.959 | 0.162 |



## Junk-filter heuristics

Rules on: diversity, citation, shape, propn_band; accent merges at ratio None. Window: the 45,206 ranked lemmas (after the exclusion list) that fill the top 40,000. Actions: keep 27,217, number-drop 363, review-drop 4,843, review-keep 12,783.

### Hits and overlap (window)

Diagonal: lemmas the rule flags; off-diagonal: lemmas both rules flag.

| | diversity | citation | foreign | shape | propn_band | propn_usage | respelled |
|---|---:|---:|---:|---:|---:|---:|---:|
| diversity | 1,558 | 0 | 0 | 9 | 822 | 0 | 0 |
| citation | 0 | 44 | 0 | 1 | 0 | 0 | 0 |
| foreign | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| shape | 9 | 1 | 0 | 3,109 | 133 | 0 | 0 |
| propn_band | 822 | 0 | 0 | 133 | 5,131 | 0 | 0 |
| propn_usage | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| respelled | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Proper nouns dropped alone (capitalised in >= 90% of running text): 0.

### Low diversity

Documents reached / documents expected at random, below 0.2 (frequency >= 20): 1,558 in the window. For comparison, each log2-frequency band's 2nd percentile: 32-63: 0.02, 64-127: 0.03, 128-255: 0.05, 256-511: 0.06, 512-1023: 0.07, 1024-2047: 0.12, 2048-4095: 0.2, 4096-8191: 0.24, 8192-16383: 0.27, 16384-32767: 0.28, 32768-65535: 0.29, 65536-131071: 0.31, 131072-262143: 0.33.

Examples: `叶` (574), `基金` (790), `考生` (1314), `修士` (1325), `二手` (1392), `卖家` (1818), `头像` (1934), `图表` (2061), `娱乐城` (2243), `保罗` (2268), `招标` (2385), `白癜风` (2563), `梦见` (2682), `投标` (3001), `张扬` (3256), `自述` (3301), `林风` (3407), `慕容` (3586), `啪啪` (3733), `丧尸` (4246), `轩辕` (4352), `癫痫` (4471), `南宫` (4517), `地铁站` (4783), `林逸` (4797), `癫痫病` (5093), `甲方` (5261), `林枫` (5481), `乙方` (5499), `林轩` (5606), `叶谦` (5640), `欧阳` (5733), `上官` (5878), `刘易` (5950), `鬼子` (6136), `自慰` (6195), `复试` (6391), `牛皮癣` (6475), `尊者` (6550), `司徒` (6618)

### Accent merges (651)

| from | into | frequency moved | evidence |
|---|---|---:|---|
| `宜昌` | `宜` | 7,356 | review: split (宜) |
| `衣索比亚` | `衣` | 4,483 | review: split (衣) |
| `赤道几内亚` | `赤` | 4,243 | review: split (赤) |
| `亲民党` | `亲` | 1,325 | review: split (亲) |
| `云` | `云#cloud` | 2,433 | review: merge |
| `乐` | `乐#lè` | 26,801 | review: merge |
| `余` | `余#surplus` | 1,637 | review: merge |
| `蒙` | `蒙#méng` | 3,549 | review: merge |
| `转过身` | `转身` | 6,608 | review: merge |
| `皱着眉头` | `皱眉` | 4,763 | review: merge |
| `祝您` | `祝` | 391 | review: merge |
| `被誉为` | `誉为` | 1,944 | review: merge |
| `综合症` | `综合征` | 2,141 | review: merge |
| `汽枪` | `气枪` | 1,746 | review: merge |
| `黏膜` | `粘膜` | 1,847 | review: merge |
| `耸了耸肩` | `耸肩` | 1,718 | review: merge |
| `需谨慎` | `谨慎` | 479 | review: merge |
| `负债表` | `资产负债表` | 1,209 | review: merge |
| `书目的` | `书目` | 1,242 | review: merge |
| `二话不` | `二话不说` | 890 | review: merge |
| `百度网` | `百度网盘` | 492 | review: merge |
| `戾` | `戾气` | 539 | review: merge |
| `钣` | `钣金` | 123 | review: merge |
| `源热泵` | `热泵` | 531 | review: merge |
| `那丫头` | `丫头` | 816 | review: merge |
| `新形势下` | `形势` | 740 | review: merge |
| `完` | `完#comp` | 8,555 | review: merge |
| `折射出` | `折射` | 700 | review: merge |
| `蹦出` | `蹦` | 489 | review: merge |
| `迪斯尼` | `迪士尼` | 575 | review: merge |
| `黏液` | `粘液` | 688 | review: merge |
| `连载中` | `连载` | 992 | review: merge |
| `沙石` | `砂石` | 643 | review: merge |
| `貌` | `貌似` | 828 | review: merge |
| `霎` | `霎时` | 1,872 | review: merge |
| `伱` | `你` | 592 | review: merge |
| `谴` | `天谴` | 106 | review: merge |
| `静静的` | `静静` | 1,956 | review: merge |
| `淬` | `淬火` | 416 | review: merge |
| `基丹` | `筑基丹` | 540 | review: merge |
| `越来越重` | `重#zhòng` | 422 | review: merge |
| `望望` | `望` | 522 | review: merge |
| `谷` | `谷#valley` | 4,575 | review: merge |
| `企` | `企业` | 6,493 | review: merge |
| `望去` | `望` | 1,211 | review: merge |
| `大意` | `大意#dàyi` | 1,510 | review: merge |
| `淡淡的` | `淡淡` | 143 | review: merge |
| `不锈` | `不锈钢` | 3,919 | review: merge |
| `离不` | `离不开` | 222 | review: merge |
| `捂着` | `捂` | 2,675 | review: merge |
| `散发出` | `散发` | 5,577 | review: merge |
| `条龙` | `一条龙` | 105 | review: merge |
| `狐` | `狐狸` | 1,418 | review: merge |
| `回过` | `回` | 433 | review: merge |
| `当做` | `当作` | 7,512 | review: merge |
| `分出` | `分` | 201 | review: merge |
| `大不` | `大不了` | 548 | review: merge |
| `什` | `什么` | 1,628 | review: merge |
| `官方网` | `官方网站` | 685 | review: merge |
| `称得` | `称得上` | 190 | review: merge |
| `指着` | `指` | 259 | review: merge |
| `一辈` | `一辈子` | 135 | review: merge |
| `精度高` | `精度` | 1,286 | review: merge |
| `重量轻` | `重量` | 762 | review: merge |
| `楞` | `愣` | 2,172 | review: merge |
| `淡淡地` | `淡淡` | 3,795 | review: merge |
| `拍了` | `拍` | 64 | review: merge |
| `练气` | `炼气` | 1,731 | review: merge |
| `高高在` | `高高在上` | 262 | review: merge |
| `碎机` | `破碎机` | 68 | review: merge |
| `双十` | `双十一` | 241 | review: merge |
| `服` | `服#fú` | 2,775 | review: merge |
| `似地` | `似的` | 1,341 | review: merge |
| `婴幼` | `婴幼儿` | 210 | review: merge |
| `赢利` | `盈利` | 1,140 | review: merge |
| `锈钢` | `不锈钢` | 350 | review: merge |
| `就算是` | `就算` | 2,425 | review: merge |
| `签定` | `签订` | 1,527 | review: merge |
| `能比` | `比` | 1,127 | review: merge |
| `半响` | `半晌` | 693 | review: merge |
| `最全` | `全` | 1,963 | review: merge |
| `排名第` | `排名` | 119 | review: merge |
| `模版` | `模板` | 1,156 | review: merge |
| `别急` | `急` | 1,650 | review: merge |
| `党的` | `党` | 44 | review: merge |
| `份量` | `分量` | 1,422 | review: merge |
| `别怪` | `怪` | 2,694 | review: merge |
| `神祗` | `神祇` | 1,387 | review: merge |
| `殊不` | `殊不知` | 1,358 | review: merge |
| `无奇` | `平平无奇` | 790 | review: merge |
| `算算` | `算` | 1,040 | review: merge |
| `缥缈` | `飘渺` | 1,106 | review: merge |
| `之躯` | `躯` | 937 | review: merge |
| `话下` | `不在话下` | 176 | review: merge |
| `磨擦` | `摩擦` | 697 | review: merge |
| `太弱` | `弱` | 130 | review: merge |
| `类药物` | `药物` | 138 | review: merge |
| `型基金` | `基金` | 280 | review: merge |
| `多强` | `强` | 156 | review: merge |
| `所售` | `售` | 243 | review: merge |
| `秘笈` | `秘籍` | 1,033 | review: merge |
| `象是` | `像是` | 914 | review: merge |
| `坐坐` | `坐` | 1,168 | review: merge |
| `各乡镇` | `乡镇` | 670 | review: merge |
| `以太` | `以太网` | 201 | review: merge |
| `薰` | `熏` | 515 | review: merge |
| `扭过头` | `扭头` | 440 | review: merge |
| `猜猜` | `猜` | 909 | review: merge |
| `默默地` | `默默` | 1,391 | review: merge |
| `聊得` | `聊` | 471 | review: merge |
| `猎魔` | `猎魔人` | 980 | review: merge |
| `摸样` | `模样` | 277 | review: merge |
| `老高` | `高` | 1,041 | review: merge |
| `香奈` | `香奈儿` | 113 | review: merge |
| `觉察到` | `觉察` | 72 | review: merge |
| `独有的` | `独有` | 66 | review: merge |
| `上用品` | `床上用品` | 94 | review: merge |
| `等奖` | `一等奖` | 622 | review: merge |
| `舔着` | `舔` | 136 | review: merge |
| `迸发出` | `迸发` | 837 | review: merge |
| `好样` | `好样的` | 821 | review: merge |
| `乍一` | `乍一看` | 653 | review: merge |
| `暴光` | `曝光` | 190 | review: merge |
| `指指` | `指` | 772 | review: merge |
| `叫作` | `叫做` | 766 | review: merge |
| `八路` | `八路军` | 247 | review: merge |
| `抿着` | `抿` | 233 | review: merge |
| `卫健` | `卫健委` | 61 | review: merge |
| `丫环` | `丫鬟` | 786 | review: merge |
| `图象` | `图像` | 871 | review: merge |
| `作好` | `做` | 360 | review: merge |
| `手把` | `把手` | 267 | review: merge |
| `符篆` | `符箓` | 747 | review: merge |
| `制做` | `制作` | 565 | review: merge |
| `检查和` | `检查` | 94 | review: merge |
| `性皮炎` | `皮炎` | 684 | review: merge |
| `教教` | `教` | 678 | review: merge |
| `线图` | `图` | 470 | review: merge |
| `冒然` | `贸然` | 666 | review: merge |
| `唯品` | `唯品会` | 651 | review: merge |
| `并作` | `作` | 134 | review: merge |
| `眯着` | `眯` | 60 | review: merge |
| `地拉` | `拉` | 326 | review: merge |
| `而论` | `论` | 615 | review: merge |
| `丝毫不` | `丝毫` | 88 | review: merge |
| `八蛋` | `王八蛋` | 109 | review: merge |
| `过份` | `过分` | 283 | review: merge |
| `桔子` | `橘子` | 581 | review: merge |
| `连云` | `连云港` | 409 | review: merge |
| `掐着` | `掐` | 40 | review: merge |
| `参合` | `掺和` | 509 | review: merge |
| `凝炼` | `凝练` | 676 | review: merge |
| `睁一` | `睁一只眼闭一只眼` | 55 | review: merge |
| `直直地` | `直直` | 733 | review: merge |
| `定睛一` | `定睛` | 673 | review: merge |
| `试练` | `试炼` | 699 | review: merge |
| `件套` | `四件套` | 171 | review: merge |
| `针锋` | `针锋相对` | 65 | review: merge |
| `化身为` | `化身` | 43 | review: merge |
| `拄着` | `拄` | 294 | review: merge |
| `冲冲` | `冲#rush` | 449 | review: merge |
| `道菜` | `菜` | 63 | review: merge |
| `道工序` | `工序` | 571 | review: merge |
| `少不` | `少不了` | 363 | review: merge |
| `跑跑` | `跑` | 517 | review: merge |
| `保不` | `保不住` | 71 | review: merge |
| `工信` | `工信部` | 179 | review: merge |
| `家子` | `一家子` | 40 | review: merge |
| `火机` | `打火机` | 454 | review: merge |
| `总的` | `总` | 582 | review: merge |
| `经意` | `不经意` | 72 | review: merge |
| `纳西` | `纳西族` | 325 | review: merge |
| `政斧` | `政府` | 437 | review: merge |
| `证监` | `证监会` | 359 | review: merge |
| `稍安` | `稍安勿躁` | 578 | review: merge |
| `减振` | `减震` | 258 | review: merge |
| `长白` | `长白山` | 255 | review: merge |
| `以上者` | `以上` | 543 | review: merge |
| `晕过` | `晕` | 103 | review: merge |
| `倍受` | `备受` | 877 | review: merge |
| `不单单是` | `不单单` | 536 | review: merge |
| `培元` | `固本培元` | 543 | review: merge |
| `面广` | `广` | 460 | review: merge |
| `荡起` | `荡` | 656 | review: merge |
| `练练` | `练` | 646 | review: merge |
| `轰成` | `轰` | 160 | review: merge |
| `坐椅` | `座椅` | 482 | review: merge |
| `咧着` | `咧` | 100 | review: merge |
| `孕育出` | `孕育` | 174 | review: merge |
| `公积` | `公积金` | 442 | review: merge |
| `展露出` | `展露` | 44 | review: merge |
| `异想` | `异想天开` | 94 | review: merge |
| `涵义` | `含义` | 552 | review: merge |
| `陪陪` | `陪` | 877 | review: merge |
| `动动` | `动` | 782 | review: merge |
| `全方` | `全方位` | 69 | review: merge |
| `贴子` | `帖子` | 514 | review: merge |
| `庙里` | `庙` | 163 | review: merge |
| `真不愧是` | `不愧` | 546 | review: merge |
| `无赦` | `杀无赦` | 56 | review: merge |
| `视屏` | `视频` | 296 | review: merge |
| `农村部` | `农业农村部` | 348 | review: merge |
| `参考报` | `经济参考报` | 356 | review: merge |
| `乐福` | `乐福鞋` | 435 | review: merge |
| `做庄` | `坐庄` | 67 | review: merge |
| `极广` | `广` | 697 | review: merge |
| `金白银` | `真金白银` | 469 | review: merge |
| `创板` | `科创板` | 583 | review: merge |
| `保护部` | `环境保护部` | 370 | review: merge |
| `换换` | `换` | 519 | review: merge |
| `傍边` | `旁边` | 321 | review: merge |
| `凸显出` | `凸显` | 390 | review: merge |
| `社厅` | `人社厅` | 231 | review: merge |
| `板机` | `扳机` | 316 | review: merge |
| `分解成` | `分解` | 55 | review: merge |
| `那末` | `那么` | 144 | review: merge |
| `思惟` | `思维` | 334 | review: merge |
| `颠峰` | `巅峰` | 498 | review: merge |
| `气不打` | `气不打一处来` | 527 | review: merge |
| `奇艺` | `爱奇艺` | 238 | review: merge |
| `战成` | `战` | 123 | review: merge |
| `足不` | `足不出户` | 40 | review: merge |
| `脚色` | `角色` | 225 | review: merge |
| `涅盘` | `涅槃` | 412 | review: merge |
| `一提` | `值得一提` | 217 | review: merge |
| `有志于` | `有志` | 44 | review: merge |
| `衬托出` | `衬托` | 426 | review: merge |
| `奥迪车` | `奥迪` | 398 | review: merge |
| `休斯顿` | `休斯敦` | 418 | review: merge |
| `援藏` | `援` | 188 | review: merge |
| `金九银` | `金九银十` | 389 | review: merge |
| `什幺` | `什么` | 365 | review: merge |
| `览` | `一览` | 1,282 | review: merge |
| `以致于` | `以至于` | 488 | review: merge |
| `奢` | `奢华` | 957 | review: merge |
| `别误会` | `误会` | 423 | review: merge |
| `捂着脸` | `捂` | 78 | review: merge |
| `罗嗦` | `啰嗦` | 509 | review: merge |
| `草丛里` | `草丛` | 447 | review: merge |
| `耸了耸` | `耸` | 543 | review: merge |
| `大眼瞪` | `大眼瞪小眼` | 398 | review: merge |
| `广交` | `广交会` | 234 | review: merge |
| `噗哧` | `噗嗤` | 482 | review: merge |
| `谈一` | `谈` | 40 | review: merge |
| `关健` | `关键` | 463 | review: merge |
| `老两` | `老两口` | 385 | review: merge |
| `明眼` | `明眼人` | 128 | review: merge |
| `最惨` | `惨` | 312 | review: merge |
| `埋单` | `买单` | 316 | review: merge |
| `真不错` | `不错` | 101 | review: merge |
| `啃着` | `啃` | 172 | review: merge |
| `斜斜` | `斜` | 522 | review: merge |
| `瓦努阿图` | `瓦` | 157 | review: merge |
| `弟兄们` | `弟兄` | 1,475 | review: merge |
| `陛` | `陛下` | 996 | review: merge |
| `类目的` | `类目` | 833 | review: merge |
| `娓娓道` | `娓娓道来` | 200 | review: merge |
| `揣着` | `揣` | 292 | review: merge |
| `天呐` | `天哪` | 581 | review: merge |
| `天不怕地` | `天不怕地不怕` | 481 | review: merge |
| `带天窗` | `天窗` | 1,090 | review: merge |
| `站式` | `一站式` | 2,235 | review: merge |
| `值得一提的` | `值得一提` | 3,585 | review: merge |
| `用不` | `用不着` | 847 | review: merge |
| `突如其` | `突如其来` | 762 | review: merge |
| `难不` | `难不成` | 1,446 | review: merge |
| `冷冷地` | `冷冷` | 2,933 | review: merge |
| `氨基丁` | `氨基丁酸` | 2,077 | review: merge |
| `大湾` | `大湾区` | 113 | review: merge |
| `禁不` | `禁不住` | 77 | review: merge |
| `下子` | `一下子` | 614 | review: merge |
| `层楼` | `更上一层楼` | 137 | review: merge |
| `起彼伏` | `此起彼伏` | 201 | review: merge |
| `打麻` | `打麻将` | 440 | review: merge |
| `久之` | `久而久之` | 160 | review: merge |
| `农副` | `农副产品` | 1,273 | review: merge |
| `婴期` | `元婴期` | 111 | review: merge |
| `刀切` | `一刀切` | 266 | review: merge |
| `轰的` | `轰` | 1,315 | review: merge |
| `上角` | `右上角` | 41 | review: merge |
| `恭敬地` | `恭敬` | 52 | review: merge |
| `打开门` | `打开` | 571 | review: merge |
| `问起` | `问` | 820 | review: merge |
| `天材` | `天材地宝` | 849 | review: merge |
| `死我活` | `你死我活` | 740 | review: merge |
| `别怕` | `怕` | 388 | review: merge |
| `多少少` | `多多少少` | 68 | review: merge |
| `有所思` | `若有所思` | 70 | review: merge |
| `人为本` | `以人为本` | 41 | review: merge |
| `欲罢不` | `欲罢不能` | 107 | review: merge |
| `风生水` | `风生水起` | 644 | review: merge |
| `学学` | `学` | 853 | review: merge |
| `开心心` | `开开心心` | 96 | review: merge |
| `高科` | `高科技` | 263 | review: merge |
| `明摆` | `明摆着` | 656 | review: merge |
| `股脑` | `一股脑` | 453 | review: merge |
| `里人` | `城里人` | 211 | review: merge |
| `适用房` | `经济适用房` | 790 | review: merge |
| `耐不` | `耐不住` | 170 | review: merge |
| `成不变` | `一成不变` | 73 | review: merge |
| `别动` | `动` | 437 | review: merge |
| `惹不` | `惹` | 82 | review: merge |
| `归根` | `归根到底` | 83 | review: merge |
| `事成` | `心想事成` | 52 | review: merge |
| `口价` | `一口价` | 255 | review: merge |
| `可拨打` | `拨打` | 135 | review: merge |
| `年生` | `多年生` | 289 | review: merge |
| `霎那` | `刹那` | 697 | review: merge |
| `偏弱` | `弱` | 45 | review: merge |
| `读读` | `读` | 468 | review: merge |
| `止不` | `止不住` | 85 | review: merge |
| `挺起` | `挺` | 78 | review: merge |
| `冷哼道` | `冷哼` | 824 | review: merge |
| `独当` | `独当一面` | 563 | review: merge |
| `校生` | `在校生` | 1,018 | review: merge |
| `继往` | `继往开来` | 370 | review: merge |
| `敏锐地` | `敏锐` | 516 | review: merge |
| `中央财经` | `中央财经大学` | 192 | review: merge |
| `过意不` | `过意不去` | 107 | review: merge |
| `内膜炎` | `子宫内膜炎` | 398 | review: merge |
| `差远` | `差` | 352 | review: merge |
| `何以堪` | `情何以堪` | 485 | review: merge |
| `吊起` | `吊` | 195 | review: merge |
| `的确确` | `的的确确` | 48 | review: merge |
| `烧热` | `烧` | 508 | review: merge |
| `脚踢` | `踢` | 173 | review: merge |
| `堂课` | `课` | 141 | review: merge |
| `紧跟着` | `紧跟` | 54 | review: merge |
| `喃喃地` | `喃喃` | 616 | review: merge |
| `顾得` | `顾` | 197 | review: merge |
| `联发` | `联发科` | 423 | review: merge |
| `成竹` | `胸有成竹` | 65 | review: merge |
| `实践中` | `实践` | 456 | review: merge |
| `无情地` | `无情` | 96 | review: merge |
| `白富` | `白富美` | 317 | review: merge |
| `扬长而` | `扬长而去` | 421 | review: merge |
| `个劲地` | `一个劲` | 133 | review: merge |
| `防城` | `防城港` | 132 | review: merge |
| `重于` | `重` | 96 | review: merge |
| `细细地` | `细细` | 499 | review: merge |
| `食尸` | `食尸鬼` | 227 | review: merge |
| `求成` | `急于求成` | 251 | review: merge |
| `凝心` | `凝心聚力` | 238 | review: merge |
| `原原本` | `原原本本` | 98 | review: merge |
| `眼眶里` | `眼眶` | 486 | review: merge |
| `今曰` | `今日` | 393 | review: merge |
| `少废话` | `废话` | 361 | review: merge |
| `众矢之` | `众矢之的` | 154 | review: merge |
| `皇太` | `皇太后` | 258 | review: merge |
| `住气` | `沉住气` | 60 | review: merge |
| `减至` | `减` | 232 | review: merge |
| `融于` | `融` | 355 | review: merge |
| `作主` | `做主` | 490 | review: merge |
| `步登天` | `一步登天` | 227 | review: merge |
| `成区` | `建成区` | 91 | review: merge |
| `擅于` | `善于` | 419 | review: merge |
| `导图` | `思维导图` | 354 | review: merge |
| `江小` | `江小白` | 62 | review: merge |
| `腋` | `腋下` | 441 | review: merge |
| `弯着腰` | `弯腰` | 73 | review: merge |
| `牠` | `它` | 507 | review: merge |
| `迸出` | `迸` | 114 | review: merge |
| `对望一眼` | `对望` | 496 | review: merge |
| `幽幽地` | `幽幽` | 331 | review: merge |
| `大杀` | `大杀器` | 183 | review: merge |
| `缘份` | `缘分` | 430 | review: merge |
| `致词` | `致辞` | 245 | review: merge |
| `相符合` | `符合` | 101 | review: merge |
| `无痛苦` | `痛苦` | 431 | review: merge |
| `包小包` | `大包小包` | 590 | review: merge |
| `类食品` | `食品` | 94 | review: merge |
| `俯下` | `俯` | 403 | review: merge |
| `皱起` | `皱` | 4,894 | review: merge |
| `静静地` | `静静` | 4,047 | review: merge |
| `洞政府` | `洞府` | 4,162 | review: merge |
| `学政府` | `学府` | 2,090 | review: merge |
| `麾` | `麾下` | 727 | review: merge |
| `妨` | `不妨` | 3,948 | review: merge |
| `叹口气` | `叹气` | 89 | review: merge |
| `媲` | `媲美` | 40 | review: merge |
| `海参议院` | `海参` | 1,534 | review: merge |
| `夺目的` | `夺目` | 1,046 | review: merge |
| `发` | `发#fā` | 139 | review: merge |
| `枣阳` | `枣` | 928 | review: merge |
| `闺` | `闺蜜` | 1,100 | review: merge |
| `城政府` | `城府` | 818 | review: merge |
| `文秘书` | `文秘` | 1,005 | review: merge |
| `人参议院` | `人参` | 2,008 | review: merge |
| `施展出` | `施展` | 84 | review: merge |
| `铝合金门` | `铝合金` | 593 | review: merge |
| `汉大利亚` | `汉` | 477 | review: merge |
| `喃` | `呢喃` | 423 | review: merge |
| `羁` | `不羁` | 813 | review: merge |
| `剧目的` | `剧目` | 687 | review: merge |
| `三三两` | `三三两两` | 197 | review: merge |
| `知政府` | `知府` | 948 | review: merge |
| `东三` | `东三省` | 424 | review: merge |
| `天材地` | `天材地宝` | 281 | review: merge |
| `同人` | `同仁` | 795 | review: merge |
| `斲丧` | `斫丧` | 45 | review: merge |
| `国务院发展研究` | `国务院发展研究中心` | 55 | review: merge |
| `州政府` | `州府` | 42 | review: merge |
| `扎金花` | `诈金花` | 318 | review: merge |
| `塑制品` | `制品` | 209 | review: merge |
| `恒温恒` | `恒温` | 510 | review: merge |
| `扎进` | `扎#zhā` | 147 | review: merge |
| `双氯芬` | `双氯芬酸` | 1,894 | review: merge |
| `大喝一` | `大喝一声` | 627 | review: merge |
| `求是` | `实事求是` | 360 | review: merge |
| `尽有` | `应有尽有` | 93 | review: merge |
| `联接` | `连接` | 950 | review: merge |
| `水份` | `水分` | 1,317 | review: merge |
| `那岂` | `岂` | 1,478 | review: merge |
| `妹纸` | `妹子` | 1,113 | review: merge |
| `信得` | `信得过` | 1,122 | review: merge |
| `闲着` | `闲` | 1,248 | review: merge |
| `在话下` | `不在话下` | 603 | review: merge |
| `执著` | `执着` | 1,177 | review: merge |
| `出点` | `出#chū` | 437 | review: merge |
| `失为` | `不失为` | 691 | review: merge |
| `风生` | `风生水起` | 343 | review: merge |
| `社局` | `人社局` | 884 | review: merge |
| `职业者` | `自由职业者` | 666 | review: merge |
| `不足之` | `不足之处` | 42 | review: merge |
| `刹时` | `霎时` | 261 | review: merge |
| `我心中` | `心中` | 836 | review: merge |
| `经得` | `经得起` | 65 | review: merge |
| `好爽` | `爽` | 647 | review: merge |
| `超拽` | `拽` | 659 | review: merge |
| `字楼` | `写字楼` | 1,071 | review: merge |
| `直直的` | `直直` | 987 | review: merge |
| `前前后` | `前前后后` | 658 | review: merge |
| `想着` | `想` | 666 | review: merge |
| `少之又` | `少之又少` | 335 | review: merge |
| `粉机` | `磨粉机` | 380 | review: merge |
| `蒸蒸日` | `蒸蒸日上` | 269 | review: merge |
| `事已` | `事已至此` | 538 | review: merge |
| `最强者` | `强者` | 771 | review: merge |
| `讲机` | `对讲机` | 1,155 | review: merge |
| `时时刻` | `时时刻刻` | 177 | review: merge |
| `不醒` | `醒` | 746 | review: merge |
| `记帐` | `记账` | 561 | review: merge |
| `不说` | `说` | 767 | review: merge |
| `别跟` | `跟` | 191 | review: merge |
| `中烧` | `怒火中烧` | 518 | review: merge |
| `喝斥` | `呵斥` | 205 | review: merge |
| `柔柔的` | `柔柔` | 240 | review: merge |
| `四伏` | `危机四伏` | 519 | review: merge |
| `抢先一` | `抢先` | 269 | review: merge |
| `来覆去` | `翻来覆去` | 364 | review: merge |
| `刺目的` | `刺目` | 479 | review: merge |
| `想也不` | `想也不想` | 802 | review: merge |
| `起身子` | `身子` | 411 | review: merge |
| `远红` | `远红外` | 262 | review: merge |
| `曰子` | `日子` | 395 | review: merge |
| `钜惠` | `巨惠` | 468 | review: merge |
| `虚张` | `虚张声势` | 522 | review: merge |
| `定单` | `订单` | 623 | review: merge |
| `忙不过` | `忙不过来` | 331 | review: merge |
| `别以为` | `以为` | 966 | review: merge |
| `条件者` | `条件` | 495 | review: merge |
| `热热` | `热` | 393 | review: merge |
| `上爬` | `爬` | 607 | review: merge |
| `田玉` | `和田玉` | 160 | review: merge |
| `人管` | `管` | 367 | review: merge |
| `祝你` | `祝` | 381 | review: merge |
| `能自拔` | `不能自拔` | 398 | review: merge |
| `悠悠的` | `悠悠` | 193 | review: merge |
| `符纹` | `符文` | 397 | review: merge |
| `耸耸` | `耸肩` | 452 | review: merge |
| `不了兜着走` | `吃不了兜着走` | 161 | review: merge |
| `谈不` | `谈不上` | 139 | review: merge |
| `网小` | `小编` | 598 | review: merge |
| `清气` | `风清气正` | 104 | review: merge |
| `脂溢` | `脂溢性` | 436 | review: merge |
| `太帅` | `帅` | 441 | review: merge |
| `大长` | `大长腿` | 176 | review: merge |
| `曰本` | `日本` | 364 | review: merge |
| `劲地` | `一个劲` | 352 | review: merge |
| `入死` | `出生入死` | 413 | review: merge |
| `白勺` | `的` | 378 | review: merge |
| `漆黑一` | `漆黑` | 488 | review: merge |
| `面奶` | `洗面奶` | 716 | review: merge |
| `一生一` | `一生一世` | 228 | review: merge |
| `试一` | `试` | 112 | review: merge |
| `憋着` | `憋` | 493 | review: merge |
| `惊呼道` | `惊呼` | 884 | review: merge |
| `阀等` | `阀` | 396 | review: merge |
| `盈率` | `市盈率` | 430 | review: merge |
| `嘴里塞` | `塞` | 387 | review: merge |
| `百度搜` | `百度` | 143 | review: merge |
| `说词` | `说辞` | 190 | review: merge |
| `必竟` | `毕竟` | 401 | review: merge |
| `中钉` | `眼中钉` | 82 | review: merge |
| `一来二` | `一来二去` | 176 | review: merge |
| `夜情` | `一夜情` | 270 | review: merge |
| `常温下` | `常温` | 237 | review: merge |
| `咸猪` | `咸猪手` | 394 | review: merge |
| `来来回` | `来来回回` | 597 | review: merge |
| `向陆` | `向` | 142 | review: merge |
| `炼制成` | `炼制` | 231 | review: merge |
| `哈哈哈哈哈` | `哈哈` | 504 | review: merge |
| `所购` | `购` | 366 | review: merge |
| `无以伦比` | `无与伦比` | 388 | review: merge |
| `结帐` | `结账` | 395 | review: merge |
| `剩无几` | `所剩无几` | 88 | review: merge |
| `年半载` | `一年半载` | 119 | review: merge |
| `思来想` | `思来想去` | 223 | review: merge |
| `聚脂` | `聚酯` | 156 | review: merge |
| `钮扣` | `纽扣` | 326 | review: merge |
| `混帐` | `混账` | 381 | review: merge |
| `不去` | `去#qù` | 183 | review: merge |
| `秉着` | `秉` | 135 | review: merge |
| `殒落` | `陨落` | 376 | review: merge |
| `林子里` | `林子` | 409 | review: merge |
| `蒲亭` | `蒲` | 369 | review: merge |
| `三言两` | `三言两语` | 115 | review: merge |
| `黏稠` | `粘稠` | 372 | review: merge |
| `退色` | `褪色` | 295 | review: merge |
| `三番五` | `三番五次` | 337 | review: merge |
| `交强` | `交强险` | 123 | review: merge |
| `轻云淡` | `风轻云淡` | 392 | review: merge |
| `个击破` | `各个击破` | 362 | review: merge |
| `风花雪` | `风花雪月` | 112 | review: merge |
| `头牛` | `牛` | 348 | review: merge |
| `别吵` | `吵` | 348 | review: merge |
| `脍炙` | `脍炙人口` | 404 | review: merge |
| `人心神` | `心神` | 332 | review: merge |
| `没动静` | `动静` | 340 | review: merge |
| `依法治` | `依法` | 189 | review: merge |
| `唯恐天下` | `唯恐天下不乱` | 324 | review: merge |
| `到极点` | `极点` | 1,152 | review: merge |
| `签` | `签#sign` | 913 | review: merge |
| `闭目的` | `闭目` | 774 | review: merge |
| `国家自然科学` | `自然科学` | 548 | review: merge |
| `须` | `须#must` | 602 | review: merge |
| `划` | `划#draw` | 632 | review: merge |
| `跟随着` | `跟随` | 274 | review: merge |
| `过多久` | `多久` | 580 | review: merge |
| `水大陆` | `水陆` | 386 | review: merge |
| `誉度` | `美誉度` | 388 | review: merge |
| `文博客` | `文博` | 324 | review: merge |
| `幕政府` | `幕府` | 528 | review: merge |
| `寰球` | `环球` | 129 | review: merge |
| `中央美术` | `中央美术学院` | 315 | review: merge |
| `老实实` | `老老实实` | 2,793 | review: merge |
| `高颜` | `高颜值` | 3,045 | review: merge |
| `互联网+` | `互联网` | 848 | review: merge |
| `冷笑道` | `冷笑` | 2,149 | review: merge |
| `微微一` | `微微` | 1,762 | review: merge |
| `到尾` | `从头到尾` | 1,486 | review: merge |
| `救救` | `救` | 1,362 | review: merge |
| `放管` | `放管服` | 408 | review: merge |
| `叹口` | `叹气` | 1,329 | review: merge |
| `撇撇嘴` | `撇嘴` | 1,327 | review: merge |
| `小鱼儿` | `小鱼` | 443 | review: merge |
| `起跑线上` | `起跑线` | 611 | review: merge |
| `社部` | `人社部` | 446 | review: merge |
| `放心好` | `放心` | 987 | review: merge |
| `致胜` | `制胜` | 652 | review: merge |
| `死死地` | `死死` | 914 | review: merge |
| `死不休` | `不死不休` | 854 | review: merge |
| `时俱进` | `与时俱进` | 538 | review: merge |
| `眉头皱` | `皱` | 832 | review: merge |
| `着办` | `看着办` | 784 | review: merge |
| `送器` | `变送器` | 659 | review: merge |
| `欲罢` | `欲罢不能` | 634 | review: merge |
| `极短` | `短` | 682 | review: merge |
| `步一个脚印` | `一步一个脚印` | 579 | review: merge |
| `睁一只眼` | `睁一只眼闭一只眼` | 572 | review: merge |
| `沉着脸` | `沉` | 703 | review: merge |
| `可用于` | `用于` | 622 | review: merge |
| `扑来` | `扑` | 592 | review: merge |
| `独到之` | `独到` | 412 | review: merge |
| `春暖花` | `春暖花开` | 270 | review: merge |
| `级党委` | `党委` | 250 | review: merge |
| `一分货` | `一分钱一分货` | 562 | review: merge |
| `向阀` | `换向阀` | 117 | review: merge |
| `已往` | `以往` | 165 | review: merge |
| `深怕` | `生怕` | 539 | review: merge |
| `死死的` | `死死` | 559 | review: merge |
| `打造成` | `打造` | 333 | review: merge |
| `占比例` | `比例` | 260 | review: merge |
| `所不惜` | `在所不惜` | 512 | review: merge |
| `一式两` | `一式两份` | 422 | review: merge |
| `头柜` | `床头柜` | 462 | review: merge |
| `轻放` | `轻拿轻放` | 232 | review: merge |
| `侧目的` | `侧目` | 465 | review: merge |
| `日游` | `一日游` | 392 | review: merge |
| `预感到` | `预感` | 456 | review: merge |
| `搏彩` | `博彩` | 79 | review: merge |
| `无穷的` | `无穷` | 413 | review: merge |
| `劝劝` | `劝` | 420 | review: merge |
| `外型` | `外形` | 1,614 | review: merge |
| `寒战` | `寒颤` | 747 | review: merge |
| `恢宏` | `恢弘` | 470 | review: merge |
| `噗通` | `扑通` | 629 | review: merge |
| `换档` | `换挡` | 373 | review: merge |
| `调头` | `掉头` | 632 | review: merge |
| `曝晒` | `暴晒` | 388 | review: merge |
| `厨柜` | `橱柜` | 424 | review: merge |
| `汽缸` | `气缸` | 352 | review: merge |
| `水气` | `水汽` | 590 | review: merge |
| `混浊` | `浑浊` | 784 | review: merge |
| `瘀血` | `淤血` | 402 | review: merge |
| `纯朴` | `淳朴` | 551 | review: merge |
| `旋涡` | `漩涡` | 999 | review: merge |
| `看做` | `看作` | 1,023 | review: merge |
| `磨炼` | `磨练` | 616 | review: merge |
| `老头儿` | `老头` | 1,019 | review: merge |
| `自动档` | `自动挡` | 752 | review: merge |
| `蕴涵` | `蕴含` | 749 | review: merge |
| `赠予` | `赠与` | 551 | review: merge |
| `启航` | `起航` | 1,003 | review: merge |
| `联体` | `连体` | 322 | review: merge |
| `阵形` | `阵型` | 506 | review: merge |
| `战栗` | `颤栗` | 857 | review: merge |
| `暗淡` | `黯淡` | 2,462 | review: merge |
| `干嘛` | `干吗` | 3,180 | review: merge |
| `黏性` | `粘性` | 434 | review: merge |
| `翔实` | `详实` | 517 | review: merge |
| `黏土` | `粘土` | 275 | review: merge |
| `摸摸` | `摸` | 3,932 | review: merge |
| `查查` | `查` | 859 | review: merge |
| `瞅瞅` | `瞅` | 436 | review: merge |
| `喷射出` | `喷射` | 392 | review: merge |
| `来想去` | `想来想去` | 411 | review: merge |
| `口唾沫` | `唾沫` | 436 | review: merge |
| `朗声道` | `朗声` | 413 | review: merge |
| `看也` | `看#kàn` | 410 | review: merge |
| `衣人` | `黑衣人` | 424 | review: merge |
| `心惊胆颤` | `心惊胆战` | 416 | review: merge |
| `确切的说` | `确切地说` | 379 | review: merge |
| `面面俱` | `面面俱到` | 408 | review: merge |
| `几何时` | `曾几何时` | 387 | review: merge |
| `一路行` | `一路` | 360 | review: merge |
| `感慨道` | `感慨` | 353 | review: merge |
| `中成` | `中成药` | 362 | review: merge |
| `地灵` | `人杰地灵` | 361 | review: merge |
| `重情` | `重情重义` | 357 | review: merge |
| `二甲` | `二甲双胍` | 356 | review: merge |
| `无遮挡` | `遮挡` | 355 | review: merge |
| `瑜珈` | `瑜伽` | 354 | review: merge |
| `一前` | `一前一后` | 353 | review: merge |
| `众人道` | `众人` | 352 | review: merge |
| `反问道` | `反问` | 404 | review: merge |
| `惟独` | `唯独` | 350 | review: merge |
| `座垫` | `坐垫` | 341 | review: merge |
| `手动档` | `手动挡` | 436 | review: merge |
| `补补` | `补` | 420 | review: merge |
| `陪笑` | `赔笑` | 443 | review: merge |

### Dropped by 2+ flags: random sample of 0 of 0 in the window

| rank | lemma | flags |
|---:|---|---|

### Single flag, not yet reviewed: 0 (kept until reviewed)


Reviewed decisions applied in the window: 17,626 (keep 12,783, drop 4,843); review merges: 651.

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

