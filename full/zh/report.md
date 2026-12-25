# Review report: zh (full)

- Ranking score: `frequency`; 141,980 candidate lemmas ranked.
- Tokens counted: 518,527,050 in 660,590 documents, 74 shards, 100 dispersion parts.
- Lemma release: `honeyeater_lemma_zh` 1.20.0 (sha256 `4d7090e8f1d03fec`); fallback `backend`, units on; honeyeater `292d9d325ee7`.

## Corpus and hygiene

| source | shards | documents | lines kept | tokens | dropped by hygiene |
|---|---|---|---|---|---|
| hplt-v2-zh | 73 | 658,831 | 14,968,379 | 518,175,459 | alpha 1,099,643, exact_dup 1,516,349, gap 271,215, langid 1,073,115, length 311,304, near_dup 207,018, traditional 139,604, traditional_doc 140,474 |
| tatoeba-cmn | 1 | 1,759 | 49,192 | 351,591 | alpha 88, gap 6, length 21, near_dup 353, traditional 39,824 |

Japanese-style host tokens (an ending that took its host's lemma): 0. Occurrences not counted (punctuation, a lemma failing the language pattern): 6,176,162. Sentences: 26,834,182.

## Units

Counted occurrences by kind: compound 234,665 (0.05%), compound1 6,076,996 (1.17%), construction 3,639,260 (0.70%), phrase 2,680,048 (0.52%), word 505,896,081 (97.56%). A compound replaces its member words (a compound is a word); a phrase or construction counts next to its member words.

| unit type | distinct headwords found | occurrences found |
|---|---|---|
| compound | 40,577 | 6,313,214 |
| construction | 12 | 3,639,270 |
| phrase | 179 | 2,680,048 |

### Top compound units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `说话` | 92,646 | 56,350 | 709 |
| `担心` | 73,319 | 50,571 | 911 |
| `开口` | 64,378 | 35,407 | 1028 |
| `报名` | 55,386 | 16,163 | 1214 |
| `摇头` | 48,635 | 33,871 | 1385 |
| `娱乐城` | 47,353 | 6,106 | - |
| `毕业` | 42,981 | 21,602 | 1571 |
| `回家` | 36,440 | 23,922 | 1822 |
| `吃饭` | 35,145 | 21,854 | 1879 |
| `口气` | 34,508 | 25,254 | 1906 |
| `卖家` | 33,623 | 6,294 | 1953 |
| `身子` | 31,019 | 18,722 | 1990 |
| `动手` | 30,758 | 21,643 | 2111 |
| `结婚` | 29,083 | 14,987 | 2213 |
| `受伤` | 26,463 | 18,802 | 2400 |
| `帮忙` | 24,479 | 18,633 | 2559 |
| `生气` | 23,796 | 16,923 | 2639 |
| `电机` | 22,079 | 6,910 | 2802 |
| `睡觉` | 21,639 | 14,276 | 2841 |
| `北京市` | 20,931 | 9,756 | 2911 |
| `深圳市` | 20,139 | 9,423 | 2992 |
| `见面` | 19,301 | 15,027 | 3103 |
| `减肥` | 18,738 | 5,466 | 3182 |
| `着急` | 18,342 | 14,984 | 3238 |
| `意识到` | 17,363 | 14,749 | 3394 |

### Top construction units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `把 + 名词 + 动词` | 1,058,603 | 312,701 | 46 |
| `被 + 动词` | 977,792 | 286,185 | 50 |
| `是…的` | 401,194 | 190,003 | 141 |
| `动词 + 得 + 补语` | 378,958 | 153,042 | 149 |
| `动词 + 得/不 + 补语` | 323,986 | 158,895 | 178 |
| `是 + 谓语 + 的` | 271,486 | 151,322 | 219 |
| `比 + 名词 + 形容词` | 191,863 | 119,474 | 302 |
| `动词 + 得/不 + 起` | 18,737 | 15,835 | 3183 |
| `要…了` | 11,119 | 10,044 | 4815 |
| `动词 + 得/不 + 动` | 4,177 | 3,789 | 9602 |
| `给 + 动词` | 1,343 | 1,263 | 19833 |
| `快…了` | 12 | 12 | - |

### Top phrase units

| headword | found | documents | snapshot rank |
|---|---|---|---|
| `在〜中` | 212,729 | 129,351 | 271 |
| `在〜下` | 203,816 | 131,291 | 280 |
| `虽然…但` | 127,787 | 77,146 | 495 |
| `在〜上` | 114,702 | 83,397 | 553 |
| `虽然…但是` | 92,563 | 52,877 | 711 |
| `如果…就` | 89,603 | 64,097 | 739 |
| `以〜为〜` | 81,064 | 57,100 | 821 |
| `就算…也` | 64,465 | 43,427 | 1027 |
| `当…时` | 64,154 | 44,530 | 1029 |
| `只要…就` | 61,281 | 47,986 | 1086 |
| `在…的时候` | 56,168 | 42,756 | 1199 |
| `不是…而是` | 55,534 | 44,060 | 1211 |
| `尤其是` | 54,518 | 43,451 | 1236 |
| `对于〜来说` | 53,289 | 39,358 | 1273 |
| `看起来` | 44,387 | 32,132 | 1513 |
| `像〜一样` | 43,792 | 33,386 | 1533 |
| `特别是` | 42,766 | 34,812 | 1579 |
| `从〜开始` | 41,805 | 34,920 | 1609 |
| `连…都` | 40,956 | 33,179 | 1633 |
| `无论…都` | 38,832 | 32,821 | 1730 |
| `对〜来说` | 38,073 | 30,330 | 1753 |
| `如果…那么` | 36,911 | 27,759 | 1800 |
| `打电话` | 34,360 | 20,950 | 1917 |
| `和〜一样` | 33,590 | 27,388 | 1957 |
| `当…的时候` | 33,440 | 25,371 | 1967 |

## Co-occurrence (association) table

64,178,396 tokens, 3,441,197 sentences. After merging and dropping items seen fewer than 5 times: 2,727,385 items (unigrams, UPOS votes, n-grams, pairs); 2,289,468 n-grams and pairs scored (n2 1,118,769, n3 848,613, n4 322,086). Shipped: 400,000 rows, 8.3 MB gzipped (`zh.cooc.tsv.gz`). Measures and the selection are in README §Co-occurrence.

### Labelling queue: top associated combinations not on the unit list

`zh.cooc-queue.tsv` holds 2,000; the first 50 here.

| # | kind | keys | head | f | docs | PMI min | NPMI min | G2 min | extends listed |
|---|---|---|---|---|---|---|---|---|---|
| 1 | n | `来 的` |  | 36,540 | 17,875 | 14.76 | 1.37 | 748,230 |  |
| 2 | n | `来 了` |  | 25,058 | 13,088 | 15.85 | 1.40 | 551,288 |  |
| 3 | n | `来 到` |  | 11,607 | 7,636 | 16.41 | 1.32 | 264,395 |  |
| 4 | n | `不 敢` |  | 12,268 | 7,916 | 13.87 | 1.12 | 236,086 |  |
| 5 | n | `很 多` |  | 33,197 | 17,675 | 5.91 | 0.54 | 218,970 |  |
| 6 | n | `看 着` |  | 36,989 | 13,382 | 5.26 | 0.49 | 208,803 |  |
| 7 | n | `还 有` |  | 39,133 | 20,877 | 5.02 | 0.47 | 208,469 |  |
| 8 | n | `看 到` |  | 39,244 | 18,385 | 4.97 | 0.47 | 205,692 |  |
| 9 | n | `来 看` |  | 8,766 | 6,457 | 16.67 | 1.30 | 202,948 |  |
| 10 | n | `不 会` |  | 44,606 | 20,975 | 4.29 | 0.41 | 192,263 |  |
| 11 | n | `进 来` |  | 7,182 | 4,647 | 18.80 | 1.43 | 188,448 |  |
| 12 | n | `一 条` |  | 10,546 | 7,167 | 12.43 | 0.99 | 181,861 |  |
| 13 | n | `不 能` |  | 39,294 | 20,591 | 4.36 | 0.41 | 173,300 |  |
| 14 | n | `传 来` |  | 6,116 | 4,381 | 19.89 | 1.49 | 171,232 |  |
| 15 | n | `不 由` |  | 7,605 | 4,183 | 15.36 | 1.18 | 162,001 |  |
| 16 | n | `到 了` |  | 56,892 | 21,964 | 3.18 | 0.31 | 159,317 |  |
| 17 | n | `都 是` |  | 48,528 | 23,061 | 3.50 | 0.34 | 156,802 |  |
| 18 | n | `不 知道` |  | 28,555 | 14,499 | 4.99 | 0.45 | 153,605 |  |
| 19 | n | `正 是` |  | 8,400 | 6,260 | 13.08 | 1.01 | 152,348 |  |
| 20 | n | `也 是` |  | 52,790 | 23,875 | 3.20 | 0.31 | 148,840 |  |
| 21 | n | `一 声` |  | 22,858 | 10,279 | 5.35 | 0.47 | 140,758 |  |
| 22 | n | `更 多` |  | 19,855 | 12,658 | 6.17 | 0.53 | 137,195 |  |
| 23 | n | `上 来` |  | 5,984 | 4,390 | 15.76 | 1.18 | 130,892 |  |
| 24 | n | `年 来` |  | 5,595 | 4,417 | 16.41 | 1.22 | 127,428 |  |
| 25 | n | `只 有` |  | 22,790 | 14,467 | 5.19 | 0.45 | 126,294 |  |
| 26 | n | `一 种` |  | 29,920 | 16,182 | 4.20 | 0.38 | 125,816 |  |
| 27 | n | `一 次` |  | 27,658 | 15,359 | 4.40 | 0.39 | 124,920 |  |
| 28 | n | `想 到` |  | 22,075 | 12,005 | 5.00 | 0.43 | 115,633 |  |
| 29 | n | `带 着` |  | 15,127 | 9,074 | 6.34 | 0.53 | 109,912 |  |
| 30 | n | `个 人` |  | 33,205 | 14,483 | 3.57 | 0.33 | 108,272 |  |
| 31 | n | `万 元` |  | 10,711 | 3,558 | 8.21 | 0.65 | 105,786 |  |
| 32 | n | `只 能` |  | 16,352 | 10,960 | 5.86 | 0.49 | 104,836 |  |
| 33 | n | `一 番` |  | 5,229 | 4,023 | 14.25 | 1.05 | 103,301 |  |
| 34 | n | `几 个` |  | 19,027 | 10,952 | 5.05 | 0.43 | 102,335 |  |
| 35 | n | `听 到` |  | 15,398 | 8,647 | 5.81 | 0.48 | 99,708 |  |
| 36 | n | `的 话` |  | 30,452 | 14,519 | 3.24 | 0.29 | 98,937 |  |
| 37 | n | `脸 上` |  | 13,197 | 7,256 | 6.46 | 0.53 | 98,610 |  |
| 38 | n | `收 到` |  | 4,512 | 2,955 | 14.82 | 1.07 | 92,770 |  |
| 39 | n | `很 快` |  | 11,701 | 7,823 | 6.56 | 0.53 | 87,543 |  |
| 40 | n | `来 一` |  | 4,495 | 3,689 | 13.76 | 1.00 | 85,798 |  |
| 41 | n | `不 少` |  | 14,631 | 9,777 | 5.27 | 0.44 | 85,391 |  |
| 42 | n | `才 能` |  | 12,877 | 9,213 | 5.94 | 0.48 | 83,874 |  |
| 43 | n | `过程 中` |  | 9,296 | 6,362 | 7.26 | 0.57 | 81,158 |  |
| 44 | n | `没 想 到` |  | 8,329 | 5,780 | 7.32 | 0.57 | 80,043 |  |
| 45 | n | `点 了 点头` |  | 5,734 | 3,481 | 10.20 | 0.76 | 79,386 |  |
| 46 | n | `亿 元` |  | 7,064 | 2,513 | 9.03 | 0.69 | 78,994 |  |
| 47 | n | `两 人` |  | 16,580 | 7,267 | 4.68 | 0.39 | 78,728 |  |
| 48 | n | `一 眼` |  | 13,546 | 7,712 | 5.03 | 0.41 | 75,099 |  |
| 49 | n | `出 去` |  | 14,770 | 8,611 | 4.85 | 0.40 | 73,031 |  |
| 50 | n | `找 到` |  | 11,791 | 8,139 | 5.64 | 0.45 | 72,869 |  |

### Verb pairs in the queue

_none_

## Rank shifts against the live snapshot (`reference/lemmas/zh.json`)

Live list 40,061 lemmas, this build 141,980; 37,888 shared. Spearman rank correlation on the shared lemmas 0.936; median rank ratio 1.09x.
Overlap of this build's top-k with the live top-k: top 1,000 92.6%, top 5,000 91.6%, top 20,000 90.8%.

### Biggest risers (rank improves)

| lemma | live rank | new rank | change |
|---|---|---|---|
| `上下` | 38759 | 2135 | -36,624 |
| `一流` | 39434 | 2856 | -36,578 |
| `进出口` | 35874 | 4604 | -31,270 |
| `梦见` | 26829 | 2983 | -23,846 |
| `半点` | 28542 | 4996 | -23,546 |
| `买家` | 25425 | 4011 | -21,414 |
| `众议院` | 23454 | 2253 | -21,201 |
| `做爱` | 23134 | 4656 | -18,478 |
| `待#dài` | 19502 | 2233 | -17,269 |
| `看似` | 20317 | 3814 | -16,503 |
| `点点` | 16481 | 4306 | -12,175 |
| `集成` | 15411 | 3371 | -12,040 |
| `眼里` | 13886 | 2689 | -11,197 |
| `系#xì` | 12865 | 2318 | -10,547 |
| `到位` | 13545 | 3871 | -9,674 |

### Biggest fallers (rank worsens)

| lemma | live rank | new rank | change |
|---|---|---|---|
| `致力于` | 4264 | 124436 | +120,172 |
| `韩` | 1844 | 101720 | +99,876 |
| `杀人` | 3484 | 100069 | +96,585 |
| `绝不` | 2837 | 86474 | +83,637 |
| `唯美` | 4046 | 56830 | +52,784 |
| `数码` | 4762 | 49888 | +45,126 |
| `一眼` | 4176 | 46642 | +42,466 |
| `稳赚` | 3711 | 38242 | +34,531 |
| `欧美` | 2187 | 36080 | +33,893 |
| `最强` | 3447 | 30254 | +26,807 |
| `九五至尊` | 4051 | 28750 | +24,699 |
| `蛋蛋` | 777 | 22279 | +21,502 |
| `分子#fènzǐ` | 3511 | 24360 | +20,849 |
| `盈` | 4975 | 24864 | +19,889 |
| `彩图` | 4309 | 23649 | +19,340 |

### Newly in the top 5,000

| lemma | live rank | new rank | change |
|---|---|---|---|
| `有着` | - | 730 | - |
| `露#lòu` | - | 807 | - |
| `心中` | - | 812 | - |
| `倒是` | - | 994 | - |
| `留下` | 5956 | 1111 | -4,845 |
| `回#mw` | 5074 | 1133 | -3,941 |
| `在…的时候` | 5854 | 1199 | -4,655 |
| `这时` | - | 1204 | - |
| `等等` | - | 1294 | - |
| `乐#lè` | - | 1405 | - |
| `天下` | - | 1465 | - |
| `人家#rénjia` | 5388 | 1511 | -3,877 |
| `看起来` | - | 1513 | - |
| `只不过` | - | 1676 | - |
| `怀` | 5384 | 1892 | -3,492 |

### Dropped out of the live top 5,000

| lemma | live rank | new rank | change |
|---|---|---|---|
| `开奖` | 402 | 5318 | +4,916 |
| `李` | 506 | - | - |
| `蛋蛋` | 777 | 22279 | +21,502 |
| `云` | 818 | - | - |
| `投注` | 825 | 5954 | +5,129 |
| `走势图` | 830 | 9569 | +8,739 |
| `杨` | 886 | - | - |
| `彩票` | 1241 | 5856 | +4,615 |
| `露出` | 1348 | 5542 | +4,194 |
| `飞艇` | 1448 | 20765 | +19,317 |
| `赛马会` | 1465 | 19772 | +18,307 |
| `肖` | 1476 | - | - |
| `更是` | 1497 | - | - |
| `农场` | 1522 | 6974 | +5,452 |
| `落#là` | 1543 | 9168 | +7,625 |

## Ported frequer checks

### Form-ratio outliers (303)

A surface form far more frequent than the lemma's median form.

| rank | lemma | freq | detail |
|---|---|---|---|
| 1 | `的` | 27,828,291 | median form 467; `的` 27,818,488 (59568x) |
| 4 | `一` | 7,347,016 | median form 289; `一` 6,729,991 (23287x), `1` 601,036 (2080x) |
| 16 | `你` | 2,516,379 | median form 2503; `你` 2,513,249 (1004x) |
| 27 | `说` | 1,495,391 | median form 644; `说` 1,494,583 (2321x) |
| 42 | `三` | 1,104,054 | median form 457; `三` 646,994 (1416x) |
| 74 | `已经` | 709,246 | median form 128.5; `已经` 708,988 (5517x) |
| 171 | `六` | 329,237 | median form 9; `6` 222,915 (24768x), `六` 104,816 (11646x) |
| 176 | `百分之` | 326,230 | median form 2; `%` 318,928 (159464x), `百分之` 7,297 (3648x) |
| 194 | `那么` | 303,439 | median form 65; `那么` 303,313 (4666x) |
| 235 | `有限公司` | 253,841 | median form 41; `有限公司` 253,748 (6189x) |
| 249 | `选择` | 237,984 | median form 162; `选择` 237,755 (1468x) |
| 360 | `二十` | 168,546 | median form 7; `20` 132,875 (18982x), `二十` 35,634 (5091x) |
| 419 | `十二` | 147,436 | median form 61; `12` 123,690 (2028x) |
| 426 | `根本` | 146,931 | median form 61; `根本` 146,856 (2407x) |
| 433 | `处理` | 142,937 | median form 57; `处理` 142,876 (2507x) |
| 466 | `为什么` | 135,149 | median form 4; `为什么` 135,139 (33785x) |
| 537 | `随着` | 120,015 | median form 16; `随着` 119,998 (7500x) |
| 612 | `基本` | 104,874 | median form 47; `基本` 104,824 (2230x) |
| 619 | `有人` | 103,992 | median form 59; `有人` 103,931 (1762x) |
| 654 | `越来越` | 100,065 | median form 14; `越来越` 98,005 (7000x) |
| 676 | `十五` | 97,435 | median form 8; `15` 84,612 (10576x), `十五` 12,811 (1601x) |
| 743 | `人们` | 89,379 | median form 25; `人们` 89,351 (3574x) |
| 765 | `来自` | 87,301 | median form 69; `来自` 87,227 (1264x) |
| 861 | `十八` | 77,923 | median form 3; `18` 59,774 (19925x), `十八` 18,135 (6045x) |
| 875 | `不管` | 76,494 | median form 17; `不管` 76,466 (4498x) |

_278 more not shown._

### Singular/plural mismatch (0)

Lemma looks like a plural whose stripped form maps to another listed lemma.

_none_

### Lemma consistency (2)

Lemma that, met alone, lemmatises to another listed lemma (single words, so a hint, not a verdict).

| rank | lemma | freq | detail |
|---|---|---|---|
| 6182 | `静静` | 7,794 | alone, `静静` lemmatises to `静` (rank 3,395) |
| 8323 | `纪录` | 5,144 | alone, `纪录` lemmatises to `记录` (rank 1,106) |

### Short lemmas (1,538)

Check these are real words.

| rank | lemma | freq | detail |
|---|---|---|---|
| 1 | `的` | 27,828,291 | `的` -> `的`, `地` -> `地#de`, `得` -> `得#de`, `嘅` -> `的`, `白勺` -> `白勺` |
| 3 | `是` | 7,999,081 | `是` -> `是`, `昰` -> `是` |
| 4 | `一` | 7,347,016 | `一` -> `一`, `1` -> `一`, `①` -> `一`, `I` -> `?`, `Ⅰ` -> `?` |
| 5 | `在` | 5,353,747 | `在` -> `在` |
| 6 | `不` | 5,286,568 | `不` -> `不` |
| 7 | `个` | 4,115,848 | `个` -> `个` |
| 8 | `这` | 3,952,338 | `这` -> `这` |
| 9 | `我` | 3,278,973 | `我` -> `我` |
| 10 | `就` | 3,228,257 | `就` -> `就` |
| 11 | `有` | 3,157,311 | `有` -> `有` |
| 12 | `和` | 2,947,280 | `和` -> `和` |
| 13 | `也` | 2,815,432 | `也` -> `也` |
| 14 | `他` | 2,687,932 | `他` -> `他` |
| 15 | `人` | 2,595,343 | `人` -> `人`, `仁` -> `仁` |
| 16 | `你` | 2,516,379 | `你` -> `你`, `妳` -> `你`, `伱` -> `伱` |
| 19 | `都` | 2,080,322 | `都` -> `都` |
| 22 | `会` | 1,699,313 | `会` -> `会` |
| 25 | `多` | 1,513,669 | `多` -> `多` |
| 27 | `说` | 1,495,391 | `说` -> `说`, `说说` -> `?`, `不说` -> `?` |
| 28 | `那` | 1,489,787 | `那` -> `那` |
| 29 | `要` | 1,442,626 | `要` -> `要` |
| 30 | `很` | 1,409,431 | `很` -> `很` |
| 31 | `能` | 1,405,432 | `能` -> `能` |
| 32 | `年` | 1,404,366 | `年` -> `年` |
| 33 | `对` | 1,385,611 | `对` -> `对` |

_1,513 more not shown._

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
| 64 | `中国` | 756,803 | PROPN 98%, capitalised forms 0% |
| 135 | `美国` | 423,804 | PROPN 99%, capitalised forms 0% |
| 365 | `日本` | 166,494 | PROPN 95%, capitalised forms 0% |
| 377 | `北京` | 162,927 | PROPN 100%, capitalised forms 0% |
| 492 | `上海` | 128,326 | PROPN 98%, capitalised forms 0% |
| 555 | `白` | 114,518 | PROPN 55%, capitalised forms 0% |
| 556 | `韩国` | 114,361 | PROPN 100%, capitalised forms 0% |
| 571 | `王` | 111,140 | PROPN 76%, capitalised forms 0% |
| 599 | `叶` | 106,750 | PROPN 85%, capitalised forms 0% |
| 732 | `香港` | 90,415 | PROPN 99%, capitalised forms 0% |
| 775 | `欧洲` | 85,817 | PROPN 100%, capitalised forms 0% |
| 838 | `台湾` | 79,680 | PROPN 91%, capitalised forms 0% |
| 934 | `英国` | 71,759 | PROPN 94%, capitalised forms 0% |
| 1105 | `广州` | 60,476 | PROPN 99%, capitalised forms 0% |
| 1353 | `微信` | 49,692 | PROPN 100%, capitalised forms 0% |
| 1380 | `德国` | 48,726 | PROPN 98%, capitalised forms 0% |
| 1417 | `亚洲` | 47,408 | PROPN 98%, capitalised forms 0% |
| 1418 | `深圳` | 47,374 | PROPN 100%, capitalised forms 0% |
| 1492 | `重庆` | 45,018 | PROPN 100%, capitalised forms 0% |
| 1507 | `广东` | 44,507 | PROPN 99%, capitalised forms 0% |
| 1675 | `金` | 39,922 | PROPN 61%, capitalised forms 0% |
| 1742 | `法国` | 38,529 | PROPN 95%, capitalised forms 0% |
| 1744 | `林` | 38,436 | PROPN 76%, capitalised forms 0% |
| 1754 | `朝鲜` | 38,013 | PROPN 71%, capitalised forms 0% |
| 1786 | `俄罗斯` | 37,270 | PROPN 100%, capitalised forms 0% |

## Alternative ranking scores

How each score reorders the default's top 5,000. Dispersion is over hash buckets of documents; see README for the definitions. Rows are the biggest risers and fallers.

| score | top-5k overlap | Spearman |
|---|---|---|
| document_frequency | 90.9% | 0.916 |
| juilland_u | 99.7% | 1.000 |
| juilland_u_corrected | 99.7% | 1.000 |
| dp_adjusted | 99.2% | 0.999 |
| cd_blend | 95.5% | 0.974 |

### `document_frequency`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `备受` | 6330 | 4730 | -1,600 | 7,732 | 7,160 | 0.988 | 0.046 |
| `例外` | 6326 | 4742 | -1,584 | 7,739 | 7,136 | 0.986 | 0.056 |
| `悠久` | 6107 | 4597 | -1,510 | 8,166 | 7,466 | 0.986 | 0.057 |
| `堪称` | 6339 | 4833 | -1,506 | 7,721 | 6,995 | 0.988 | 0.045 |
| `赞同` | 6041 | 4567 | -1,474 | 8,273 | 7,522 | 0.987 | 0.048 |
| `林风` | 3663 | 25131 | +21,468 | 16,140 | 655 | 0.952 | 0.198 |
| `林逸` | 4000 | 19893 | +15,893 | 14,582 | 942 | 0.958 | 0.160 |
| `自述` | 3128 | 14488 | +11,360 | 19,437 | 1,513 | 0.958 | 0.173 |
| `白癜风` | 2467 | 13499 | +11,032 | 25,989 | 1,679 | 0.964 | 0.145 |
| `太阳城` | 4946 | 14866 | +9,920 | 10,954 | 1,454 | 0.918 | 0.284 |

### `juilland_u`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `不仅仅` | 4958 | 4911 | -47 | 10,927 | 9,997 | 0.990 | 0.039 |
| `缓慢` | 4587 | 4542 | -45 | 12,107 | 10,181 | 0.990 | 0.040 |
| `与〜一起` | 4618 | 4574 | -44 | 12,004 | 10,680 | 0.991 | 0.038 |
| `头脑` | 4971 | 4929 | -42 | 10,876 | 9,455 | 0.990 | 0.040 |
| `何时` | 4961 | 4919 | -42 | 10,922 | 9,477 | 0.989 | 0.047 |
| `胖` | 3054 | 3574 | +520 | 19,921 | 7,687 | 0.818 | 0.210 |
| `太阳城` | 4946 | 5162 | +216 | 10,954 | 1,454 | 0.918 | 0.284 |
| `份额` | 3429 | 3644 | +215 | 17,449 | 6,623 | 0.912 | 0.227 |
| `情侣` | 3756 | 3892 | +136 | 15,660 | 6,117 | 0.944 | 0.186 |
| `生育` | 3624 | 3745 | +121 | 16,309 | 6,354 | 0.948 | 0.153 |

### `juilland_u_corrected`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `不仅仅` | 4958 | 4911 | -47 | 10,927 | 9,997 | 0.990 | 0.039 |
| `缓慢` | 4587 | 4542 | -45 | 12,107 | 10,181 | 0.990 | 0.040 |
| `与〜一起` | 4618 | 4574 | -44 | 12,004 | 10,680 | 0.991 | 0.038 |
| `头脑` | 4971 | 4929 | -42 | 10,876 | 9,455 | 0.990 | 0.040 |
| `何时` | 4961 | 4919 | -42 | 10,922 | 9,477 | 0.989 | 0.047 |
| `胖` | 3054 | 3578 | +524 | 19,921 | 7,687 | 0.818 | 0.210 |
| `太阳城` | 4946 | 5163 | +217 | 10,954 | 1,454 | 0.918 | 0.284 |
| `份额` | 3429 | 3645 | +216 | 17,449 | 6,623 | 0.912 | 0.227 |
| `情侣` | 3756 | 3892 | +136 | 15,660 | 6,117 | 0.944 | 0.186 |
| `生育` | 3624 | 3745 | +121 | 16,309 | 6,354 | 0.948 | 0.153 |

### `dp_adjusted`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `要…了` | 4895 | 4744 | -151 | 11,119 | 10,044 | 0.990 | 0.038 |
| `不仅仅` | 4958 | 4816 | -142 | 10,927 | 9,997 | 0.990 | 0.039 |
| `感叹` | 4909 | 4768 | -141 | 11,084 | 9,759 | 0.990 | 0.041 |
| `示意` | 4807 | 4667 | -140 | 11,398 | 9,692 | 0.990 | 0.040 |
| `头脑` | 4971 | 4832 | -139 | 10,876 | 9,455 | 0.990 | 0.040 |
| `太阳城` | 4946 | 5871 | +925 | 10,954 | 1,454 | 0.918 | 0.284 |
| `头像` | 2227 | 2822 | +595 | 29,205 | 2,642 | 0.929 | 0.284 |
| `份额` | 3429 | 4004 | +575 | 17,449 | 6,623 | 0.912 | 0.227 |
| `搬家` | 4710 | 5214 | +504 | 11,707 | 2,928 | 0.949 | 0.203 |
| `林风` | 3663 | 4144 | +481 | 16,140 | 655 | 0.952 | 0.198 |

### `cd_blend`

| lemma | default rank | this rank | move | freq | docs | Juilland D | DP norm |
|---|---|---|---|---|---|---|---|
| `包括〜在内` | 5507 | 4757 | -750 | 9,436 | 8,635 | 0.988 | 0.047 |
| `无论如何` | 5705 | 4970 | -735 | 8,949 | 8,158 | 0.989 | 0.043 |
| `不仅仅` | 4958 | 4224 | -734 | 10,927 | 9,997 | 0.990 | 0.039 |
| `难免` | 5523 | 4795 | -728 | 9,401 | 8,504 | 0.989 | 0.041 |
| `掀起` | 5724 | 4999 | -725 | 8,912 | 8,058 | 0.987 | 0.047 |
| `林风` | 3663 | 9942 | +6,279 | 16,140 | 655 | 0.952 | 0.198 |
| `林逸` | 4000 | 9080 | +5,080 | 14,582 | 942 | 0.958 | 0.160 |
| `自述` | 3128 | 6882 | +3,754 | 19,437 | 1,513 | 0.958 | 0.173 |
| `太阳城` | 4946 | 8616 | +3,670 | 10,954 | 1,454 | 0.918 | 0.284 |
| `白癜风` | 2467 | 5973 | +3,506 | 25,989 | 1,679 | 0.964 | 0.145 |



## Junk-filter heuristics

Rules on: diversity, citation, shape, propn_band; accent merges at ratio None. Window: the 45,390 ranked lemmas (after the exclusion list) that fill the top 40,000. Actions: keep 27,681, number-drop 363, review-drop 5,027, review-keep 12,319.

### Hits and overlap (window)

Diagonal: lemmas the rule flags; off-diagonal: lemmas both rules flag.

| | diversity | citation | foreign | shape | propn_band | propn_usage |
|---|---:|---:|---:|---:|---:|---:|
| diversity | 1,598 | 0 | 0 | 8 | 736 | 0 |
| citation | 0 | 61 | 0 | 1 | 0 | 0 |
| foreign | 0 | 0 | 0 | 0 | 0 | 0 |
| shape | 8 | 1 | 0 | 3,074 | 134 | 0 |
| propn_band | 736 | 0 | 0 | 134 | 4,937 | 0 |
| propn_usage | 0 | 0 | 0 | 0 | 0 | 0 |

Proper nouns dropped alone (capitalised in >= 90% of running text): 0.

### Low diversity

Documents reached / documents expected at random, below 0.2 (frequency >= 20): 1,598 in the window. For comparison, each log2-frequency band's 2nd percentile: 32-63: 0.03, 64-127: 0.03, 128-255: 0.05, 256-511: 0.06, 512-1023: 0.06, 1024-2047: 0.1, 2048-4095: 0.19, 4096-8191: 0.23, 8192-16383: 0.26, 16384-32767: 0.28, 32768-65535: 0.29, 65536-131071: 0.27, 131072-262143: 0.32.

Examples: `叶` (600), `基金` (874), `修士` (1369), `考生` (1374), `娱乐城` (1415), `二手` (1651), `陆` (1812), `卖家` (1974), `图表` (2182), `头像` (2227), `白癜风` (2467), `保罗` (2639), `梦见` (3019), `张扬` (3033), `自述` (3128), `投标` (3367), `过滤器` (3436), `慕容` (3442), `林风` (3663), `林逸` (4000), `轩辕` (4428), `癫痫` (4431), `丧尸` (4538), `啪啪` (4539), `太阳城` (4946), `地铁站` (5103), `南宫` (5260), `癫痫病` (5326), `上官` (5481), `林枫` (5499), `包皮` (5530), `乙方` (5606), `阳痿` (5641), `叶谦` (5652), `甲方` (5734), `刘易` (5786), `司徒` (6030), `林轩` (6050), `宫颈` (6104), `黄页` (6305)

### Accent merges (544)

| from | into | frequency moved | evidence |
|---|---|---:|---|
| `云` | `云#cloud` | 664 | review: merge |
| `乐` | `乐#lè` | 34,265 | review: merge |
| `余` | `余#surplus` | 3,620 | review: merge |
| `蒙` | `蒙#méng` | 5,059 | review: merge |
| `转过身` | `转身` | 3,462 | review: merge |
| `皱着眉头` | `皱眉` | 5,077 | review: merge |
| `博会` | `进博会` | 1,442 | review: merge |
| `被誉为` | `誉为` | 1,866 | review: merge |
| `汽枪` | `气枪` | 1,713 | review: merge |
| `耸了耸肩` | `耸肩` | 2,002 | review: merge |
| `需谨慎` | `谨慎` | 1,662 | review: merge |
| `书目的` | `书目` | 463 | review: merge |
| `二话不` | `二话不说` | 64 | review: merge |
| `百度网` | `百度网盘` | 1,034 | review: merge |
| `戾` | `戾气` | 532 | review: merge |
| `钣` | `钣金` | 94 | review: merge |
| `源热泵` | `热泵` | 748 | review: merge |
| `那丫头` | `丫头` | 1,121 | review: merge |
| `完` | `完#comp` | 989 | review: merge |
| `折射出` | `折射` | 145 | review: merge |
| `真的假` | `真的假的` | 420 | review: merge |
| `蹦出` | `蹦` | 234 | review: merge |
| `连载中` | `连载` | 1,140 | review: merge |
| `貌` | `貌似` | 1,376 | review: merge |
| `霎` | `霎时` | 2,098 | review: merge |
| `伱` | `你` | 627 | review: merge |
| `谴` | `天谴` | 84 | review: merge |
| `幻化成` | `幻化` | 58 | review: merge |
| `片狼藉` | `一片狼藉` | 880 | review: merge |
| `静静的` | `静静` | 3,563 | review: merge |
| `淬` | `淬火` | 381 | review: merge |
| `基丹` | `筑基丹` | 575 | review: merge |
| `越来越重` | `重#zhòng` | 685 | review: merge |
| `编组织` | `编织` | 1,151 | review: merge |
| `谷` | `谷#valley` | 1,677 | review: merge |
| `卓` | `安卓` | 2,212 | review: merge |
| `企` | `企业` | 1,845 | review: merge |
| `大意` | `大意#dàyi` | 2,207 | review: merge |
| `淡淡的` | `淡淡` | 5,760 | review: merge |
| `不锈` | `不锈钢` | 6,177 | review: merge |
| `捂着` | `捂` | 2,759 | review: merge |
| `散发出` | `散发` | 5,174 | review: merge |
| `条龙` | `一条龙` | 1,086 | review: merge |
| `狐` | `狐狸` | 1,346 | review: merge |
| `回过` | `回` | 84 | review: merge |
| `粘膜` | `黏膜` | 2,863 | review: merge |
| `大不` | `大不了` | 680 | review: merge |
| `三板` | `新三板` | 2,568 | review: merge |
| `先容` | `介绍` | 3,274 | review: merge |
| `什` | `什么` | 1,866 | review: merge |
| `官方网` | `官方网站` | 724 | review: merge |
| `称得` | `称得上` | 2,091 | review: merge |
| `指着` | `指` | 308 | review: merge |
| `黑龙` | `黑龙江` | 1,350 | review: merge |
| `在心上` | `放在心上` | 54 | review: merge |
| `精度高` | `精度` | 2,059 | review: merge |
| `重量轻` | `重量` | 1,653 | review: merge |
| `楞` | `愣` | 2,357 | review: merge |
| `淡淡地` | `淡淡` | 4,016 | review: merge |
| `知不觉` | `不知不觉` | 279 | review: merge |
| `年青` | `年轻` | 1,935 | review: merge |
| `高高在` | `高高在上` | 171 | review: merge |
| `污` | `污染` | 1,009 | review: merge |
| `碎机` | `破碎机` | 161 | review: merge |
| `双十` | `双十一` | 323 | review: merge |
| `服` | `服#fú` | 3,155 | review: merge |
| `似地` | `似的` | 537 | review: merge |
| `婴幼` | `婴幼儿` | 192 | review: merge |
| `壹` | `一` | 2,781 | review: merge |
| `锈钢` | `不锈钢` | 679 | review: merge |
| `签定` | `签订` | 1,665 | review: merge |
| `能比` | `比` | 1,212 | review: merge |
| `半响` | `半晌` | 61 | review: merge |
| `最全` | `全` | 3,796 | review: merge |
| `排名第` | `排名` | 63 | review: merge |
| `模版` | `模板` | 1,337 | review: merge |
| `别急` | `急` | 1,843 | review: merge |
| `份量` | `分量` | 1,544 | review: merge |
| `别怪` | `怪` | 2,991 | review: merge |
| `神祗` | `神祇` | 1,397 | review: merge |
| `殊不` | `殊不知` | 686 | review: merge |
| `无奇` | `平平无奇` | 734 | review: merge |
| `之躯` | `躯` | 1,074 | review: merge |
| `处处长` | `处长` | 850 | review: merge |
| `更让` | `让` | 1,236 | review: merge |
| `磨擦` | `摩擦` | 1,034 | review: merge |
| `太弱` | `弱` | 728 | review: merge |
| `类药物` | `药物` | 326 | review: merge |
| `型基金` | `基金` | 659 | review: merge |
| `多强` | `强` | 403 | review: merge |
| `自来` | `自来水` | 623 | review: merge |
| `所售` | `售` | 494 | review: merge |
| `秘笈` | `秘籍` | 962 | review: merge |
| `象是` | `像是` | 1,244 | review: merge |
| `各乡镇` | `乡镇` | 961 | review: merge |
| `以太` | `以太网` | 1,476 | review: merge |
| `薰` | `熏` | 464 | review: merge |
| `无天` | `无法无天` | 46 | review: merge |
| `扭过头` | `扭头` | 458 | review: merge |
| `默默地` | `默默` | 646 | review: merge |
| `聊得` | `聊` | 375 | review: merge |
| `猎魔` | `猎魔人` | 1,084 | review: merge |
| `姊姊` | `姐姐` | 1,002 | review: merge |
| `摸样` | `模样` | 309 | review: merge |
| `老高` | `高` | 1,111 | review: merge |
| `香奈` | `香奈儿` | 914 | review: merge |
| `等奖` | `一等奖` | 1,574 | review: merge |
| `闪耀着` | `闪耀` | 98 | review: merge |
| `名度` | `知名度` | 228 | review: merge |
| `舔着` | `舔` | 108 | review: merge |
| `迸发出` | `迸发` | 540 | review: merge |
| `好样` | `好样的` | 874 | review: merge |
| `天而降` | `从天而降` | 807 | review: merge |
| `乍一` | `乍一看` | 936 | review: merge |
| `暴光` | `曝光` | 1,078 | review: merge |
| `八路` | `八路军` | 548 | review: merge |
| `抿着` | `抿` | 136 | review: merge |
| `卫健` | `卫健委` | 55 | review: merge |
| `汉兰` | `汉兰达` | 49 | review: merge |
| `图象` | `图像` | 868 | review: merge |
| `作好` | `做` | 1,511 | review: merge |
| `手把` | `把手` | 174 | review: merge |
| `符篆` | `符箓` | 801 | review: merge |
| `制做` | `制作` | 707 | review: merge |
| `字型` | `字体` | 809 | review: merge |
| `冻得` | `冻` | 391 | review: merge |
| `性皮炎` | `皮炎` | 767 | review: merge |
| `线图` | `图` | 485 | review: merge |
| `存眷` | `关注` | 943 | review: merge |
| `冒然` | `贸然` | 759 | review: merge |
| `透漏` | `透露` | 802 | review: merge |
| `唯品` | `唯品会` | 789 | review: merge |
| `并作` | `作` | 82 | review: merge |
| `眯着` | `眯` | 55 | review: merge |
| `地拉` | `拉` | 443 | review: merge |
| `而论` | `论` | 718 | review: merge |
| `丝毫不` | `丝毫` | 94 | review: merge |
| `过份` | `过分` | 652 | review: merge |
| `惊心` | `惊心动魄` | 773 | review: merge |
| `桔子` | `橘子` | 679 | review: merge |
| `连云` | `连云港` | 467 | review: merge |
| `掐着` | `掐` | 105 | review: merge |
| `参合` | `掺和` | 641 | review: merge |
| `凝炼` | `凝练` | 768 | review: merge |
| `柄剑` | `剑` | 48 | review: merge |
| `皂` | `肥皂` | 583 | review: merge |
| `睁一` | `睁一只眼闭一只眼` | 440 | review: merge |
| `直直地` | `直直` | 812 | review: merge |
| `定睛一` | `定睛` | 660 | review: merge |
| `件套` | `四件套` | 623 | review: merge |
| `粥样` | `动脉粥样硬化` | 777 | review: merge |
| `针锋` | `针锋相对` | 66 | review: merge |
| `化身为` | `化身` | 100 | review: merge |
| `拄着` | `拄` | 434 | review: merge |
| `息息` | `息息相关` | 103 | review: merge |
| `冲冲` | `冲#rush` | 540 | review: merge |
| `道菜` | `菜` | 93 | review: merge |
| `道工序` | `工序` | 637 | review: merge |
| `闭一` | `睁一只眼闭一只眼` | 55 | review: merge |
| `工信` | `工信部` | 159 | review: merge |
| `家子` | `一家子` | 821 | review: merge |
| `火机` | `打火机` | 321 | review: merge |
| `屁颠` | `屁颠屁颠` | 53 | review: merge |
| `总的` | `总` | 2,659 | review: merge |
| `经意` | `不经意` | 568 | review: merge |
| `纳西` | `纳西族` | 302 | review: merge |
| `动了动` | `动` | 91 | review: merge |
| `政斧` | `政府` | 646 | review: merge |
| `个脚印` | `脚印` | 506 | review: merge |
| `稍安` | `稍安勿躁` | 654 | review: merge |
| `长白` | `长白山` | 187 | review: merge |
| `以上者` | `以上` | 572 | review: merge |
| `倍受` | `备受` | 1,134 | review: merge |
| `不单单是` | `不单单` | 152 | review: merge |
| `培元` | `固本培元` | 451 | review: merge |
| `面广` | `广` | 542 | review: merge |
| `荡起` | `荡` | 761 | review: merge |
| `轰成` | `轰` | 145 | review: merge |
| `坐椅` | `座椅` | 555 | review: merge |
| `咧着` | `咧` | 132 | review: merge |
| `孕育出` | `孕育` | 274 | review: merge |
| `公积` | `公积金` | 508 | review: merge |
| `展露出` | `展露` | 53 | review: merge |
| `异想` | `异想天开` | 82 | review: merge |
| `涵义` | `含义` | 556 | review: merge |
| `贴子` | `帖子` | 546 | review: merge |
| `真不愧是` | `不愧` | 517 | review: merge |
| `视屏` | `视频` | 602 | review: merge |
| `农村部` | `农业农村部` | 194 | review: merge |
| `参考报` | `经济参考报` | 361 | review: merge |
| `乐福` | `乐福鞋` | 432 | review: merge |
| `金白银` | `真金白银` | 494 | review: merge |
| `创板` | `科创板` | 238 | review: merge |
| `纷歧` | `分歧` | 1,094 | review: merge |
| `保护部` | `环境保护部` | 517 | review: merge |
| `傍边` | `旁边` | 407 | review: merge |
| `凸显出` | `凸显` | 331 | review: merge |
| `悠闲地` | `悠闲` | 583 | review: merge |
| `社厅` | `人社厅` | 444 | review: merge |
| `板机` | `扳机` | 688 | review: merge |
| `分解成` | `分解` | 56 | review: merge |
| `那末` | `那么` | 65 | review: merge |
| `思惟` | `思维` | 420 | review: merge |
| `颠峰` | `巅峰` | 503 | review: merge |
| `中关` | `中关村` | 1,378 | review: merge |
| `气不打` | `气不打一处来` | 449 | review: merge |
| `奇艺` | `爱奇艺` | 1,347 | review: merge |
| `战成` | `战` | 183 | review: merge |
| `足不` | `足不出户` | 774 | review: merge |
| `脚色` | `角色` | 423 | review: merge |
| `涅盘` | `涅槃` | 504 | review: merge |
| `己经` | `已经` | 146 | review: merge |
| `衬托出` | `衬托` | 257 | review: merge |
| `产于` | `产` | 332 | review: merge |
| `奥迪车` | `奥迪` | 488 | review: merge |
| `碗机` | `洗碗机` | 514 | review: merge |
| `华中科技` | `华中科技大学` | 627 | review: merge |
| `金九银` | `金九银十` | 360 | review: merge |
| `什幺` | `什么` | 616 | review: merge |
| `览` | `一览` | 918 | review: merge |
| `奢` | `奢华` | 2,955 | review: merge |
| `别误会` | `误会` | 458 | review: merge |
| `捂着脸` | `捂` | 216 | review: merge |
| `罗嗦` | `啰嗦` | 491 | review: merge |
| `草丛里` | `草丛` | 553 | review: merge |
| `西安交通` | `西安交通大学` | 313 | review: merge |
| `耸了耸` | `耸` | 643 | review: merge |
| `大眼瞪` | `大眼瞪小眼` | 560 | review: merge |
| `广交` | `广交会` | 165 | review: merge |
| `噗哧` | `噗嗤` | 483 | review: merge |
| `桶金` | `第一桶金` | 128 | review: merge |
| `谈一` | `谈` | 49 | review: merge |
| `关健` | `关键` | 575 | review: merge |
| `老两` | `老两口` | 525 | review: merge |
| `轨制` | `双轨制` | 381 | review: merge |
| `三驾` | `三驾马车` | 54 | review: merge |
| `明眼` | `明眼人` | 116 | review: merge |
| `最优` | `优` | 2,711 | review: merge |
| `最惨` | `惨` | 476 | review: merge |
| `啃着` | `啃` | 160 | review: merge |
| `斜斜` | `斜` | 602 | review: merge |
| `办完` | `办` | 122 | review: merge |
| `瓦努阿图` | `瓦` | 151 | review: merge |
| `弟兄们` | `弟兄` | 1,585 | review: merge |
| `陛` | `陛下` | 1,411 | review: merge |
| `类目的` | `类目` | 1,030 | review: merge |
| `娓娓道` | `娓娓道来` | 232 | review: merge |
| `揣着` | `揣` | 121 | review: merge |
| `天不怕地` | `天不怕地不怕` | 172 | review: merge |
| `带天窗` | `天窗` | 58 | review: merge |
| `到擒来` | `手到擒来` | 68 | review: merge |
| `站式` | `一站式` | 2,658 | review: merge |
| `值得一提的` | `值得一提` | 3,909 | review: merge |
| `难不` | `难不成` | 2,935 | review: merge |
| `冷冷地` | `冷冷` | 261 | review: merge |
| `大湾` | `大湾区` | 152 | review: merge |
| `禁不` | `禁不住` | 1,107 | review: merge |
| `下子` | `一下子` | 1,988 | review: merge |
| `引人` | `引人入胜` | 416 | review: merge |
| `层楼` | `更上一层楼` | 965 | review: merge |
| `起彼伏` | `此起彼伏` | 65 | review: merge |
| `打麻` | `打麻将` | 977 | review: merge |
| `句话` | `一句话` | 89 | review: merge |
| `情药` | `催情药` | 67 | review: merge |
| `久之` | `久而久之` | 96 | review: merge |
| `农副` | `农副产品` | 1,485 | review: merge |
| `比力` | `比较` | 685 | review: merge |
| `婴期` | `元婴期` | 94 | review: merge |
| `刀切` | `一刀切` | 330 | review: merge |
| `行之` | `行之有效` | 58 | review: merge |
| `轰的` | `轰` | 1,203 | review: merge |
| `上角` | `右上角` | 370 | review: merge |
| `恭敬地` | `恭敬` | 84 | review: merge |
| `打开门` | `打开` | 1,697 | review: merge |
| `问起` | `问` | 1,150 | review: merge |
| `天材` | `天材地宝` | 576 | review: merge |
| `追问道` | `追问` | 84 | review: merge |
| `死我活` | `你死我活` | 1,038 | review: merge |
| `别怕` | `怕` | 836 | review: merge |
| `有所思` | `若有所思` | 76 | review: merge |
| `欲罢不` | `欲罢不能` | 179 | review: merge |
| `步之遥` | `一步之遥` | 112 | review: merge |
| `高科` | `高科技` | 349 | review: merge |
| `明摆` | `明摆着` | 546 | review: merge |
| `缺一` | `缺一不可` | 693 | review: merge |
| `股脑` | `一股脑` | 634 | review: merge |
| `里人` | `城里人` | 372 | review: merge |
| `梦之` | `梦之队` | 189 | review: merge |
| `适用房` | `经济适用房` | 771 | review: merge |
| `耐不` | `耐不住` | 320 | review: merge |
| `成不变` | `一成不变` | 585 | review: merge |
| `别动` | `动` | 1,058 | review: merge |
| `配不` | `配不上` | 45 | review: merge |
| `纷歧样` | `不一样` | 109 | review: merge |
| `惹不` | `惹` | 176 | review: merge |
| `归根` | `归根到底` | 100 | review: merge |
| `溜烟` | `一溜烟` | 63 | review: merge |
| `口价` | `一口价` | 537 | review: merge |
| `霎那` | `刹那` | 833 | review: merge |
| `挺起` | `挺` | 66 | review: merge |
| `冷哼道` | `冷哼` | 476 | review: merge |
| `独当` | `独当一面` | 530 | review: merge |
| `校生` | `在校生` | 1,255 | review: merge |
| `供选择` | `选择` | 162 | review: merge |
| `继往` | `继往开来` | 128 | review: merge |
| `敏锐地` | `敏锐` | 590 | review: merge |
| `内膜炎` | `子宫内膜炎` | 451 | review: merge |
| `差远` | `差` | 138 | review: merge |
| `何以堪` | `情何以堪` | 576 | review: merge |
| `吊起` | `吊` | 311 | review: merge |
| `烧热` | `烧` | 273 | review: merge |
| `脚踢` | `踢` | 173 | review: merge |
| `紧跟着` | `紧跟` | 869 | review: merge |
| `喃喃地` | `喃喃` | 543 | review: merge |
| `终究会` | `终究` | 100 | review: merge |
| `顾得` | `顾` | 372 | review: merge |
| `联发` | `联发科` | 152 | review: merge |
| `成竹` | `胸有成竹` | 71 | review: merge |
| `白富` | `白富美` | 632 | review: merge |
| `扬长而` | `扬长而去` | 501 | review: merge |
| `个劲地` | `一个劲` | 81 | review: merge |
| `防城` | `防城港` | 116 | review: merge |
| `重于` | `重` | 49 | review: merge |
| `细细地` | `细细` | 308 | review: merge |
| `食尸` | `食尸鬼` | 428 | review: merge |
| `凝心` | `凝心聚力` | 530 | review: merge |
| `池内` | `池` | 111 | review: merge |
| `原原本` | `原原本本` | 109 | review: merge |
| `眼眶里` | `眼眶` | 563 | review: merge |
| `今曰` | `今日` | 538 | review: merge |
| `少废话` | `废话` | 420 | review: merge |
| `众矢之` | `众矢之的` | 419 | review: merge |
| `皇太` | `皇太后` | 625 | review: merge |
| `位一体` | `三位一体` | 78 | review: merge |
| `住气` | `沉住气` | 143 | review: merge |
| `减至` | `减` | 127 | review: merge |
| `融于` | `融` | 384 | review: merge |
| `作主` | `做主` | 493 | review: merge |
| `步登天` | `一步登天` | 250 | review: merge |
| `成区` | `建成区` | 416 | review: merge |
| `擅于` | `善于` | 457 | review: merge |
| `导图` | `思维导图` | 435 | review: merge |
| `成投产` | `投产` | 417 | review: merge |
| `江小` | `江小白` | 74 | review: merge |
| `腋` | `腋下` | 568 | review: merge |
| `屡遭` | `遭` | 148 | review: merge |
| `不复返` | `一去不复返` | 343 | review: merge |
| `牠` | `它` | 526 | review: merge |
| `迸出` | `迸` | 89 | review: merge |
| `对望一眼` | `对望` | 510 | review: merge |
| `幽幽地` | `幽幽` | 516 | review: merge |
| `大杀` | `大杀器` | 122 | review: merge |
| `缘份` | `缘分` | 473 | review: merge |
| `轮车` | `三轮车` | 194 | review: merge |
| `相吻合` | `吻合` | 59 | review: merge |
| `相符合` | `符合` | 362 | review: merge |
| `无痛苦` | `痛苦` | 309 | review: merge |
| `包小包` | `大包小包` | 595 | review: merge |
| `类食品` | `食品` | 96 | review: merge |
| `俯下` | `俯` | 371 | review: merge |
| `双目的` | `双目` | 5,834 | review: merge |
| `皱起` | `皱` | 4,923 | review: merge |
| `静静地` | `静静` | 4,231 | review: merge |
| `墨国` | `墨西哥` | 3,957 | review: merge |
| `洞政府` | `洞府` | 3,262 | review: merge |
| `官政府` | `官府` | 2,503 | review: merge |
| `学政府` | `学府` | 2,301 | review: merge |
| `麾` | `麾下` | 2,299 | review: merge |
| `妨` | `不妨` | 2,078 | review: merge |
| `散` | `散#sàn` | 2,068 | review: merge |
| `叹口气` | `叹气` | 1,889 | review: merge |
| `媲` | `媲美` | 1,769 | review: merge |
| `汉洲` | `汉` | 1,665 | review: merge |
| `海参议院` | `海参` | 1,541 | review: merge |
| `夺目的` | `夺目` | 1,368 | review: merge |
| `发` | `发#fā` | 1,181 | review: merge |
| `枣阳` | `枣` | 1,110 | review: merge |
| `闺` | `闺蜜` | 1,001 | review: merge |
| `汉国` | `汉` | 987 | review: merge |
| `城政府` | `城府` | 972 | review: merge |
| `文秘书` | `文秘` | 962 | review: merge |
| `人参议院` | `人参` | 861 | review: merge |
| `施展出` | `施展` | 857 | review: merge |
| `铝合金门` | `铝合金` | 850 | review: merge |
| `汉大利亚` | `汉` | 800 | review: merge |
| `喃` | `呢喃` | 764 | review: merge |
| `羁` | `不羁` | 716 | review: merge |
| `剧目的` | `剧目` | 715 | review: merge |
| `三三两` | `三三两两` | 710 | review: merge |
| `日复一` | `日复一日` | 702 | review: merge |
| `知政府` | `知府` | 673 | review: merge |
| `东三` | `东三省` | 652 | review: merge |
| `天材地` | `天材地宝` | 633 | review: merge |
| `同人` | `同仁` | 598 | review: merge |
| `斲丧` | `斫丧` | 595 | review: merge |
| `国务院发展研究` | `国务院发展研究中心` | 545 | review: merge |
| `州政府` | `州府` | 487 | review: merge |
| `聚众议院` | `聚众` | 476 | review: merge |
| `塑制品` | `制品` | 445 | review: merge |
| `恒温恒` | `恒温` | 433 | review: merge |
| `扎进` | `扎#zhā` | 429 | review: merge |
| `机预期` | `机遇期` | 419 | review: merge |
| `双氯芬` | `双氯芬酸` | 2,741 | review: merge |
| `大喝一` | `大喝一声` | 2,704 | review: merge |
| `飘渺` | `缥缈` | 2,687 | review: merge |
| `求是` | `实事求是` | 2,160 | review: merge |
| `尽有` | `应有尽有` | 1,811 | review: merge |
| `联接` | `连接` | 1,777 | review: merge |
| `水份` | `水分` | 1,485 | review: merge |
| `粘液` | `黏液` | 1,484 | review: merge |
| `那岂` | `岂` | 1,467 | review: merge |
| `「互联网+」` | `互联网` | 1,421 | review: merge |
| `妹纸` | `妹子` | 1,419 | review: merge |
| `码相机` | `数码相机` | 1,393 | review: merge |
| `信得` | `信得过` | 1,357 | review: merge |
| `闲着` | `闲` | 1,334 | review: merge |
| `在话下` | `不在话下` | 1,192 | review: merge |
| `没过` | `过#guò` | 1,175 | review: merge |
| `执著` | `执着` | 1,173 | review: merge |
| `出点` | `出#chū` | 1,143 | review: merge |
| `失为` | `不失为` | 1,140 | review: merge |
| `亲力` | `亲力亲为` | 1,126 | review: merge |
| `风生` | `风生水起` | 1,124 | review: merge |
| `社局` | `人社局` | 1,075 | review: merge |
| `职业者` | `自由职业者` | 1,029 | review: merge |
| `不足之` | `不足之处` | 1,002 | review: merge |
| `刹时` | `霎时` | 950 | review: merge |
| `我心中` | `心中` | 941 | review: merge |
| `经得` | `经得起` | 909 | review: merge |
| `好爽` | `爽` | 895 | review: merge |
| `超拽` | `拽` | 881 | review: merge |
| `字楼` | `写字楼` | 869 | review: merge |
| `直直的` | `直直` | 850 | review: merge |
| `前前后` | `前前后后` | 831 | review: merge |
| `想着` | `想` | 830 | review: merge |
| `少之又` | `少之又少` | 782 | review: merge |
| `粉机` | `磨粉机` | 776 | review: merge |
| `蒸蒸日` | `蒸蒸日上` | 767 | review: merge |
| `事已` | `事已至此` | 752 | review: merge |
| `最强者` | `强者` | 748 | review: merge |
| `讲机` | `对讲机` | 692 | review: merge |
| `时时刻` | `时时刻刻` | 680 | review: merge |
| `不醒` | `醒` | 648 | review: merge |
| `记帐` | `记账` | 647 | review: merge |
| `不说` | `说` | 644 | review: merge |
| `别跟` | `跟` | 628 | review: merge |
| `中烧` | `怒火中烧` | 623 | review: merge |
| `喝斥` | `呵斥` | 621 | review: merge |
| `柔柔的` | `柔柔` | 620 | review: merge |
| `四伏` | `危机四伏` | 617 | review: merge |
| `抢先一` | `抢先` | 609 | review: merge |
| `来覆去` | `翻来覆去` | 606 | review: merge |
| `刺目的` | `刺目` | 595 | review: merge |
| `想也不` | `想也不想` | 593 | review: merge |
| `起身子` | `身子` | 588 | review: merge |
| `远红` | `远红外` | 583 | review: merge |
| `曰子` | `日子` | 567 | review: merge |
| `钜惠` | `巨惠` | 567 | review: merge |
| `虚张` | `虚张声势` | 560 | review: merge |
| `定单` | `订单` | 556 | review: merge |
| `忙不过` | `忙不过来` | 555 | review: merge |
| `别以为` | `以为` | 554 | review: merge |
| `条件者` | `条件` | 540 | review: merge |
| `热热` | `热` | 540 | review: merge |
| `老老实` | `老老实实` | 537 | review: merge |
| `上爬` | `爬` | 535 | review: merge |
| `路交叉口` | `交叉口` | 530 | review: merge |
| `田玉` | `和田玉` | 526 | review: merge |
| `人管` | `管` | 524 | review: merge |
| `祝你` | `祝` | 507 | review: merge |
| `能自拔` | `不能自拔` | 505 | review: merge |
| `悠悠的` | `悠悠` | 504 | review: merge |
| `耸耸` | `耸肩` | 497 | review: merge |
| `不了兜着走` | `吃不了兜着走` | 495 | review: merge |
| `谈不` | `谈不上` | 495 | review: merge |
| `网小` | `小编` | 494 | review: merge |
| `清气` | `风清气正` | 490 | review: merge |
| `脂溢` | `脂溢性` | 484 | review: merge |
| `太帅` | `帅` | 483 | review: merge |
| `大长` | `大长腿` | 480 | review: merge |
| `曰本` | `日本` | 479 | review: merge |
| `劲地` | `一个劲` | 472 | review: merge |
| `入死` | `出生入死` | 471 | review: merge |
| `白勺` | `的` | 467 | review: merge |
| `漆黑一` | `漆黑` | 466 | review: merge |
| `面奶` | `洗面奶` | 464 | review: merge |
| `一生一` | `一生一世` | 462 | review: merge |
| `试一` | `试` | 462 | review: merge |
| `憋着` | `憋` | 458 | review: merge |
| `惊呼道` | `惊呼` | 455 | review: merge |
| `阀等` | `阀` | 453 | review: merge |
| `劣制` | `劣质` | 450 | review: merge |
| `盈率` | `市盈率` | 449 | review: merge |
| `嘴里塞` | `塞` | 448 | review: merge |
| `百度搜` | `百度` | 446 | review: merge |
| `说词` | `说辞` | 446 | review: merge |
| `必竟` | `毕竟` | 444 | review: merge |
| `中钉` | `眼中钉` | 442 | review: merge |
| `开距离` | `距离` | 441 | review: merge |
| `中不足` | `美中不足` | 438 | review: merge |
| `一来二` | `一来二去` | 437 | review: merge |
| `夜情` | `一夜情` | 434 | review: merge |
| `常温下` | `常温` | 434 | review: merge |
| `咸猪` | `咸猪手` | 432 | review: merge |
| `来来回` | `来来回回` | 431 | review: merge |
| `向陆` | `向` | 429 | review: merge |
| `炼制成` | `炼制` | 429 | review: merge |
| `哈哈哈哈哈` | `哈哈` | 428 | review: merge |
| `所购` | `购` | 425 | review: merge |
| `无以伦比` | `无与伦比` | 425 | review: merge |
| `结帐` | `结账` | 424 | review: merge |
| `剩无几` | `所剩无几` | 423 | review: merge |
| `年半载` | `一年半载` | 423 | review: merge |
| `思来想` | `思来想去` | 421 | review: merge |
| `聚脂` | `聚酯` | 421 | review: merge |
| `钮扣` | `纽扣` | 421 | review: merge |
| `混帐` | `混账` | 418 | review: merge |
| `日三餐` | `一日三餐` | 417 | review: merge |
| `不去` | `去#qù` | 416 | review: merge |
| `秉着` | `秉` | 416 | review: merge |
| `殒落` | `陨落` | 413 | review: merge |
| `林子里` | `林子` | 412 | review: merge |
| `蒲亭` | `蒲` | 411 | review: merge |
| `三言两` | `三言两语` | 407 | review: merge |
| `兄弟二` | `兄弟` | 393 | review: merge |
| `教众议院` | `教众` | 390 | review: merge |
| `智能家` | `智能家居` | 410 | review: merge |
| `心不在` | `心不在焉` | 408 | review: merge |
| `退色` | `褪色` | 408 | review: merge |
| `三番五` | `三番五次` | 405 | review: merge |
| `交强` | `交强险` | 404 | review: merge |
| `轻云淡` | `风轻云淡` | 404 | review: merge |
| `个击破` | `各个击破` | 403 | review: merge |
| `风花雪` | `风花雪月` | 403 | review: merge |
| `头牛` | `牛` | 402 | review: merge |
| `上到下` | `从上到下` | 401 | review: merge |
| `别吵` | `吵` | 400 | review: merge |
| `脍炙` | `脍炙人口` | 395 | review: merge |
| `人心神` | `心神` | 390 | review: merge |
| `振作起` | `振作` | 390 | review: merge |
| `没动静` | `动静` | 390 | review: merge |
| `依法治` | `依法` | 385 | review: merge |
| `唯恐天下` | `唯恐天下不乱` | 388 | review: merge |
| `干吗` | `干嘛` | 1,939 | review: merge |

### Dropped by 2+ flags: random sample of 0 of 0 in the window

| rank | lemma | flags |
|---:|---|---|

### Single flag, not yet reviewed: 0 (kept until reviewed)


Reviewed decisions applied in the window: 17,346 (keep 12,319, drop 5,027); review merges: 544.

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
| 351,591 | - | 37.3% | - | - | 40.8% | - | - | - | - | - | - | - |
| 114,154,023 | 4.5% | 2.8% | 1.61 | 5.6% | 3.8% | 1.50 | 8.1% | 5.0% | 1.63 | 14.8% | 9.5% | 1.57 |
| 120,488,866 | 4.5% | 2.4% | 1.85 | 5.6% | 3.5% | 1.59 | 8.1% | 4.6% | 1.76 | 14.8% | 9.2% | 1.62 |
| 140,280,745 | 4.9% | 2.3% | 2.11 | 5.8% | 3.0% | 1.90 | 8.0% | 4.1% | 1.94 | 14.0% | 8.3% | 1.68 |
| 204,507,890 | 4.1% | 1.3% | 3.07 | 4.9% | 2.1% | 2.31 | 6.8% | 3.1% | 2.20 | 12.3% | 6.7% | 1.83 |
| 233,532,966 | 2.8% | 1.2% | 2.31 | 4.0% | 1.9% | 2.13 | 5.7% | 2.7% | 2.11 | 11.3% | 6.2% | 1.80 |
| 248,315,268 | 2.8% | 1.1% | 2.55 | 3.8% | 1.8% | 2.19 | 5.5% | 2.6% | 2.14 | 11.0% | 6.0% | 1.85 |
| 262,754,402 | 2.8% | 1.0% | 2.76 | 3.7% | 1.7% | 2.17 | 5.4% | 2.5% | 2.16 | 10.8% | 5.8% | 1.85 |
| 383,067,227 | 2.1% | 1.1% | 1.93 | 3.0% | 1.6% | 1.94 | 4.3% | 2.0% | 2.12 | 8.9% | 4.7% | 1.88 |
| 396,044,904 | 2.0% | 1.0% | 1.94 | 3.1% | 1.5% | 2.04 | 4.3% | 2.0% | 2.19 | 8.9% | 4.6% | 1.93 |
| 451,693,757 | 2.1% | 1.0% | 2.17 | 2.8% | 1.3% | 2.13 | 4.2% | 1.7% | 2.47 | 8.3% | 3.9% | 2.13 |

