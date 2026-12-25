# zh: counts of the clipped characters, corrected toward lemma release 1.29.0 (2026-12-25)

The list was counted with honeyeater_lemma_zh 1.20.0, which files a lone 太 "too" as 太平洋, 朝 "towards" as 朝鲜,
美 "beautiful" as 美国, 补 as 捕 and the like far more often than the character really stands for that word.
Release 1.29.0 (honeyeater-lemmatiser `model/results/zh-1.29.0-2026-12-25/README.md`) fixes the labels behind it.
`scripts/correct_zh_clipped_characters.py` moves the counts already made instead of recounting 519M tokens; the
snapshot records what it did under `correction`.

## How the moves were estimated (`estimates.json`)

The snapshot keeps each lemma's forms, so the count of 太 filed as 太平洋 (5,397) is known exactly. What is
estimated is the share of it that 1.29.0 would file elsewhere. 60,000 HPLT sentences that hold one of the
characters (25,000 more for 太, which the first sample met as 太平洋 only 9 times) went through the production
runtime with both releases. For each (character, 1.20.0 lemma) pair seen at least 10 times, the share that 1.29.0
files under another lemma at the same span is applied to the snapshot's count.

1.29.0 also clips some characters 1.20.0 left alone and unclips a few it had right, so its answer is not taken on
trust. An Opus judge, blind to which release gave which answer, read 500 sampled changes (1.29.0 right on 262 of
345 clips it removed, 1.20.0 right on 100 of 155 clips 1.29.0 added). A move is made only where the judge saw it
at least 5 times and found 1.29.0 right on at least 70 % of the decided cases.

## What moved

| form | from (1.20.0) | to | moved | sample share | judge, 1.29.0 right |
| --- | --- | --- | ---: | ---: | ---: |
| 美 | 美国 | 美 | 38,963 | 176 / 1,122 | 89 / 91 |
| 朝 | 朝鲜 | 朝 | 19,978 | 13 / 18 | 9 / 9 |
| 日 | 日本 | 日 | 11,731 | 42 / 217 | 26 / 29 |
| 台 | 台湾 | 台#stage | 8,797 | 31 / 156 | 17 / 21 |
| 众 | 众议院 | 众 | 8,514 | 23 / 75 | 17 / 17 |
| 府 | 政府 | 府 | 7,027 | 8 / 22 | 5 / 5 |
| 越 | 越南 | 越 | 6,948 | 14 / 27 | 6 / 7 |
| 英 | 英国 | 英 | 5,457 | 8 / 30 | 5 / 6 |
| 补 | 捕 | 补 | 5,432 | 18 / 19 | 9 / 9 |
| 法 | 法国 | 法 | 5,110 | 12 / 15 | 8 / 9 |
| 太 | 太平洋 | 太 | 4,034 | 71 / 95 | 8 / 8 |
| 著 | 着#zhe | 著 | 1,830 | 13 / 22 | 4 / 5 |

So 太平洋 falls from 10,652 to 6,618 (rank 4,959 → 6,928), 朝鲜 from 38,013 to 18,035, 捕 from 8,421 to 2,989,
and 美, 朝, 众, 太 rise. No entry left or joined the 40,000.

## What did not

- Moves the judge found wrong: 1.29.0's new clips (日 → 日本, 中 → 中国, 墨 → 墨西哥, 台#stage → 台湾, 越 →
  越南, 共 → 共产党), 媒体 → 媒, 超 → 超-, 巴基斯坦 → 巴西, and 中国 → 中#zhōng (34 of 53 right: under the bar).
- Moves the judge saw fewer than 5 times, and pairs the sample saw fewer than 10 times.
- Occurrences 1.29.0 cuts differently (539 of 3,561 in the sample: 美军, 中美 as one word and the like), and every
  other difference between the releases. A recount with 1.29.0 would include them.
