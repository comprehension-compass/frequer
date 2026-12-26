# zh list cleaning: rulings and calls

The cross-language rulings in `docs/DECISIONS.md` apply. zh-specific rulings and the calls made under the
coordinator's standing delegation (routine calls follow the established rulings; unusual ones go to the
coordinator, session_01LCaNDxgx4QeyJKvxvbEYHU). Each call says what it rests on.

## Corpus

| date | call | rests on |
|---|---|---|
| 2026-11-06 | Sources: HPLT v2 `zho_Hans` cleaned (CC0) and Tatoeba `cmn` (CC BY 2.0 FR), Tatoeba first. zh Wikinews (CC BY 2.5) left out: ~15k articles add little to ~500M tokens, its dump is wikitext needing a parser, and its text mixes scripts under the wiki's variant converter. | licence rule; size target |
| 2026-11-06 | **Simplified only, never folded**: a line OpenCC `t2s` changes is dropped; a document whose lines are >= 20 % Traditional is dropped whole (its other lines are Traditional text with no distinguishing character). Tatoeba pseudo-documents mix contributors, so there only the line test applies. Checked on Tatoeba: every sampled one-character `t2s` change was a Traditional sentence (們, 個, 嗎, 這 ...). | Honeyeater doc 06 §Simplified only (ruling 2026-11-02); the task's "Traditional-script documents excluded (not folded)" |
| 2026-11-06 | py3langid's `wuu` (Wu) counts as zh: on 1,500 HPLT documents it was 2,621 of 4,740 langid drops, nearly all Mandarin headings, lists and prose. `yue` (Cantonese) stays out. | sample read by eye |

## What is on the list

| date | call | rests on |
|---|---|---|
| 2026-11-06 | **Names are learnable things** (R12): places (countries, provinces and SARs, well-known cities, major rivers, mountains, landmarks), holidays and festivals, dynasties and eras, everyday platforms and products (微信, 淘宝), famous institutions and organisations, named diseases, ethnic groups, planets: `keep`. People (real, historical, fictional), minor companies and brands, spam and gambling sites, titles of works, games, clubs, minor places: `drop`. | lemmatiser rulings v3.42 R12 (developer); DECISIONS place, institution and brand rulings; the task's "learnable names (holidays, products, platforms, places, orgs per R12)" |
| 2026-11-06 | **Places decided in review, not `pending-names`**: Honeyeater has no `reference/learnable-names/zh.json`, so the reviewers apply the learnable-place criteria (DECISIONS 2026-11-01) directly. If a zh names list is built later, `names_final` re-decides them. | no zh names list exists; the place criteria are the same |
| 2026-11-06 | **PROPN evidence is the release's own tag** (`propn_evidence: tag`): no case, no proper-noun dictionary, so every PROPN-majority lemma in the window is reviewed; nothing drops on the tag alone. | DECISIONS: "a tagger's PROPN alone is not a drop" |
| 2026-11-06 | **Keyed lemmas are words of their own** (行#xíng, 花#spend, 到#comp, 起#mw): never merged into each other or their bare form. | lemmatiser guide v3.42-3.49 (keys are the lemma's identity; doc 06) |
| 2026-11-06 | **成语 and other fixed expressions are units to keep**; a glued phrase that is not a fixed expression drops. Separable verbs and other compounds are the release's units and stay. | the task; lemmatiser R3 |
| 2026-11-06 | **Chinese abbreviations (缩略语) are words** (高铁, 环保, 北大, 新冠): kept, not expanded. The "abbreviations excluded for now" ruling was about Latin-alphabet abbreviations (zB, cm); Latin script cannot be a zh lemma at all (the lemma pattern is Han only). | DECISIONS abbreviations ruling read for its purpose |
| 2026-11-06 | **Numbers**: the app's `number_is_learnable(text, "zh")` decides the 漢数字 it knows (up to 三十 and a lone 百/千/万 kept; 一百, 五十, 一千 dropped); for the rest the rules keep the core words (零 〇 一-十 两 百 千 万 亿 半 几) and ordinals 第一-第三十, and drop any other spelled number (digit-by-digit years and codes such as 二〇二五, 三点五, 两百). | DECISIONS number ruling (curated generative set); the zh speller (`nlp.backends.chinese_numbers`) |
| 2026-11-07 | **The release's word cut stands**: a multi-character word the segmenter made is a word of the list even when compositional (户外广告, 风险管理, 不忍心); only a mis-cut crossing a word boundary (书目的 = 书目 + 的) drops or merges. A first screen that called compositional compounds "glued phrases" listed 27 % of the unflagged keeps; the screener and rules were corrected and the screen rerun (`triage2`). | the reader shows the segmenter's word, so dropping it leaves that word ignored (as German compounds are kept) |
| 2026-11-07 | **Surname characters that are also ordinary words keep** (王 king, 林 forest, 张, 黄, 周); characters that are only names in modern use drop (刘, 陈, 赵). **A real word keeps even when its examples are spam** (时时 "constantly", examples from 时时彩 lottery spam). Round 1 was restarted with this text after 36 batches. | DECISIONS "a word with both a name and a common sense"; reviewers judge the word |
| 2026-11-07 | **千万** keeps although the app's number check calls it a non-learnable numeral: it is the everyday adverb "be sure to". The app-side gap (Honeyeater has no zh number-words file, so `number_is_learnable("千万", "zh")` is False and the app would ignore it by default) is reported to the coordinator. | DECISIONS "a reviewed keep outranks the automatic drop" |
| 2026-11-07 | **Ten calls from round 1's questions** (now in `scripts/review/prompts/zh/rules-*.md` §Calls of 2026-11-07): all prefecture-level Chinese cities keep, county-level and districts only if nationally famous, state-level new areas keep; 市/省/区-suffixed forms follow their place; household-name companies, marques and major SOEs keep, models and lesser brands drop, major leagues keep; people drop including mythic and literary figures, canonical works (四大名著, 论语, 诗经) keep as cultural landmarks; historical offices are ordinary words; fused verb + complement words keep; 异体字 merge into the standard form; 一季度-type period words keep; widely used genre words and generic game names keep; a single character with no examples keeps only with modern standalone use. 828 round-1 lemmas whose reasons touch these classes re-decided (round 1r). | place ruling ("more willing for the target language's own countries"), institutions ruling, R12 (products and platforms), people and titles rulings, de ruling 4 (famous landmarks), the word-cut call |
| 2026-11-07 | **Calls 11-15 from round 2's questions** (rules §Calls): adverb/conjunction + 是 keeps when a dictionary word, 无论是/不管是 merge into 无论/不管; fractions, approximate number pairs, 一个个-type and ordinal + measure drop, number + 大/级 words with their own meaning keep (四大, 四级); web-fiction common nouns that are not names keep (灵石, 丹药); a person's name that became an everyday term keeps (雷锋); a lemma whose counts hold another word is judged by its own reading (故/固, for the lemmatiser). Two decisions set by coordinator call to match: 三四 drop, 雷锋 keep. | the number ruling; R22 (adverb + 是); the people ruling and its purpose; de ruling 13 |
| 2026-11-07 | Round 2 (`triage2`): the 7,530 unflagged suspects of the 0-40.5k screen, unflagged rules, 1,366 of its agreed drops and merges (decided before the calls) sent back to the adjudicator with the calls: 5,304 keep, 1,943 drop, 283 merge. | protocol |
| 2026-11-07 | Round 3: the 887 flagged lemmas pending on the final counts (818.6M tokens; kept rank 40,000 = raw 43,851, f 751). Round 4: 3,116 unflagged keeps new to the 40.5k window under the final counts screened (1,071 suspects) and reviewed. Round 4q: two coordinator queries filed to the wrong round re-decided (堕入, 紧紧抓住 keep). | protocol |
| 2026-11-07 | **Calls 16-19** (rules §Calls): nationally famous newspapers keep as institutions, regional ones drop; named national products in everyday use keep (复兴号), and call 3's household-name test covers foreign and Taiwanese brands; a negator fused onto a verb (未办理) merges into the verb, dictionary words keep (未必, 不得不); ordinary gambling vocabulary keeps, spam tools and site names drop. Round 5 re-decided the 186 earlier decisions these touch. | institutions ruling; R12; R13/R22 (the guide splits negator + verb) |
| 2026-11-07 | Round 6: the cascade after rounds 3-5 (167 flagged pending; 190 suspects among 619 keeps new to the window). **Calls 20-24**: famous national development zones only; surname + 家 drops; a degree adverb fused onto an adjective (较晚, 太重) merges into the adjective (R13), other adverb + verb words keep (先回); real-word pieces of a split fixed term keep (红头); a mis-cut holding a whole word merges into it (链断裂 → 断裂). Round 6x re-decided the ten degree-adverb forms on the list. | R13; the word-cut call |
| 2026-11-07 | Rounds 7-10: the cascade to a clean window (29, 5, 2, 2 flagged; 44, 9, 4, 2 suspects among 113, 28, 12, 4 new keeps). Fused free phrases (通过培训, 飞奔而去) drop as mis-cuts the guide splits (R3), in line with calls 18 and 22. Nothing pending in the 40.5k window; the last two keeps to enter it (签证官, 耐用性) were read by the coordinator, not screened. Kept rank 40,000 = raw rank 44,739 (擦身而过, f 726). | protocol |
| 2026-11-07 | **Call 25**: deities and objects of worship keep as religious vocabulary (上帝, 真主, 佛祖, 观音, 耶稣, 玉帝, 女娲); people, historical or legendary, drop. The names export (`learnable-names.tsv`) showed five round-1 keeps made before call 4 that round 1r's selection missed; re-decided by coordinator call: 习近平, 川普, 莎士比亚, 所罗门, 炎帝 drop. | call 4; the purpose of the people ruling |
| 2026-11-14 | Rounds 16-20: the recount through lemma release 1.7.0 (`steps.md` §12). No rule changed; 2,890 lemmas decided under the recorded calls. New classes collected for the developer (`questions-lemma-1.7.0.txt`): potential and resultative complements beyond call 6, Taiwan-transliteration place names, level prefix + institution, demonstrative + measure, reduplicated verbs, city nicknames, lower-tier leagues. | protocol |

## 2026-12-24 junk check: counts through lemma release 1.20.0 (`docs/JUNK-CHECK.md`)

The developer asked for new frequency lists and a check of **every** entry ("calculate new frequency lists, then QA
check all of the frequency list, removing junk words"). The record of what was done is `steps.md` §13; the
removed words are `removed.tsv`, the merges for the next release `lemmatiser-fixes.tsv`, the run's scripts,
config and the reviewers' questions `junk-check-2026-12-24/`.

**Rules brought up to guide v3.97 first** (`scripts/review/prompts/zh/`, rules 26-31, and the screener): the
developer's headword rule (2026-12-24, all languages); parties and religions are common words, 国务院 keeps for
the US State Department too; clipped forms the guide splits (访华, 留美) merge into the verb; Taiwan spellings one
character off a mainland name merge into it, longer renderings are names of their own; separable verbs, frames
and fixed-term phrases are units; near-variants of a set phrase take the main form. The noun + noun examples of
the word-cut rule were replaced (the guide now cuts 网络安全, 户外广告-type strings in two), and whole person names
(one word since v3.67) drop like their pieces did. These restate guide rulings; no new review call was made.

| step | read | suspects or pending | decided |
|---|---:|---:|---|
| flagged, window to 40.5k (round 1) | 2,668 pending | 2,668 | keep 1,853, drop 776, merge 39 (16 adjudicated, 2 queried) |
| every entry, positions 1-40,500 (screen 1) | 40,500 | 2,419 (1,537 not already flagged) | keep 858, drop 505, merge 174 (122 adjudicated, 8 queried) |
| new arrivals (rounds and screens 2-7) | 1,888 | 401 flagged, 399 suspects | keep 209, drop 269, merge 25 |
| removals (`--pool removed`) | 5,982 | 245 (198 ranked) | 130 restored, 68 drops confirmed (31 adjudicated, 17 queried) |

Queries the orchestrator sent back: merges whose target was a bare form where the list holds only keyed lemmas
(去 → 去#qù, 出 → 出#chū, 冲 → 冲#rush, 扎 → 扎#zhā, 过 → 过#guò, 重 → 重#zhòng), 作好 (the guide cuts 做好, so
merge:做), 麻麻, 阿, 国务院发展研究; and the adult words, so that one rule decides them all (ordinary vulgar and
sexual vocabulary keeps: 屄, 肏, 口交, 熟女, 性福; porn-site jargon only spam makes frequent drops: 撸管, 伦理片,
小穴, 肉棒, 巨乳).

**Complete.** Every lemma of the built list is in a finished screen's `input.txt` apart from 68 places and
language names that the build appends from Honeyeater's reviewed `reference/learnable-names/zh.json`; those 68
were read by two screeners outside the runner (`junk-check-2026-12-24/appended-names-screen-*.txt`). Their notes
(county-level cities 延吉, 定州, 瑞金, 明光; 哈市; 陇 and 赣 alone; 葡萄牙语 counted from 葡; 阿塞语) belong to
that list's owner and are left for Honeyeater's names review, not decided here. `load_lemmas zh --dry-run`: 0
skipped. 50 random entries from each band of 10,000 read by the orchestrator: 2 of 200 doubtful (九彩, 丹鼎, web
fiction), no junk class.

**For the next lemma release** (`lemmatiser-fixes.tsv`, 238 merges): a clipped character expanded into the wrong
full form (洞府 counted as 洞政府, 学府 as 学政府, 人参 as 人参议院, 汉 as 汉大利亚 / 汉洲 / 汉国, 蒲 as 蒲亭);
fused neighbours (V + 着/出/起, 别/不/没 + V, degree adverb + adjective, word + 的/地); cut-off pieces of
成语; variant spellings. Reviewers also saw readings mixed under one key (倒#dǎo with 倒 dào, 数#shù with shǔ,
刮#blow with "scrape") and 马 counted under 马达加斯加 (136 of its 498 counts).

**Questions** (`junk-check-2026-12-24/questions.txt`, 804 lines): all inside classes the calls already settle by
pattern (borderline institutions, second-tier leagues, royal titles, readings to check). None is a new class
for the developer.

### 2026-12-24 label check (after the Russian finding)

Two checks the reading passes cannot make, both over the finished list.

1. **Removed words the labelled sentences use as lemmas** (`junk-check-2026-12-24/label_counts.py`: every word of
   honeyeater-lemmatiser's train, dev, gold and held-out finals at guide v3.97). 418 removed lemmas occur two or
   more times as a lemma there. 330 are spelled numbers, which the app's number rule removes, and 30 are names.
   The other 58 went through two reviewers and the adjudicator with the label counts and a labelled sentence as
   evidence: **45 restored** (籍, 讯, 检, 媒, 警, 国安, 国务, 网路, 机率, 配戴, 澡, 泳, 年期, 布鲁斯 "blues"; the units 〜起
   and 同〜一起; 反映出, 呈现出, 展现出, 描绘出 and 疲于, 迁往, which the labels give as one word, so the guide's lemma
   wins over call 6), 3 variant spellings merged (签定 → 签订, 倍受 → 备受, 说词 → 说辞), 10 drops confirmed (clubs,
   people, events, 八九, 婊子).
2. **One word listed twice.** 26 bare lemmas stood beside the same character's keyed lemmas (着 beside 着#zhe and
   着#comp, 乐 beside 乐#lè). The labels never use the bare form, so these are release outputs without a key:
   11 merged into the one keyed word their examples show (乐 → 乐#lè, 发 → 发#fā, 完 → 完#comp), 15 dropped where
   they mix several keyed words or a surname (着, 来, 过, 上, 周). Two spelling pairs: 干吗 → 干嘛, 同人 → 同仁 (every
   count of 同人 is written 同仁). No Traditional/Simplified pairs.

Screen 9 re-read the restored words without the label evidence and reversed 11 of them; the label-check decisions
were re-applied over it (`corpora/review/zh.tsv`, both blocks). Rebuilt: 40,080 entries, `load_lemmas zh
--dry-run` 0 skipped, no bare lemma left beside its keyed forms.

For the next release (`lemmatiser-fixes.tsv` lists the merges): the bare outputs above; and characters filed under
a country or body they clip, which the list cannot split (太 under 太平洋, 5,397 of its 10,652 counts; 补 under 捕;
朝 under 朝鲜; 越 under 越南; 乌 under 乌克兰; 巴 under 巴基斯坦; 墨 under 墨西哥).

## 2026-12-26 recount and check through lemma release 1.33.0

The record of what was run is `steps.md` §14; the removed words are `removed.tsv`, the merges and splits for the next
release `lemmatiser-fixes.tsv`, the run's config, scripts and the reviewers' questions `junk-check-2026-12-26/`.

**Spam files left out (the building agent's call, for the developer to overrule).** The first count (448.5M tokens over
72 crawl files) put 时时 22nd and 彩 28th, from the lottery 时时彩. HPLT's zh pages come grouped by crawl file, and
`tools/spam_rates.py` shows it file by file: 时时 is 5-20 per million tokens in most files and up to 26,689 in the worst.
28 files are left out (lottery: 53-67, 69-71, 5, 7; casino, adult and machine-reworded text: 32-39), and 21 clean
files were read a second shard deep. 时时 and 彩 now rank near 5,000th. The 1.7.0 list had the same fault (36th and 37th).

**Rules brought up to guide v3.104 first**: rule 32, 超 as an adverb of degree is a word of its own (the labels for it
come after 1.33.0, so this release still writes 超 mostly as a verb).

| step | read | suspects or pending | decided |
|---|---:|---:|---|
| flagged, window to 40.5k (round 1, first count) | 760 pending | 760 | keep 491, drop 255, merge 14 (10 adjudicated) |
| every entry, positions 1-40,500 (screen 1) | 40,500 | 1,902 (975 not decided before) | keep 653, drop 254, merge 68 (40 adjudicated) |
| new arrivals after the spam files left (rounds and screens 2-5) | 3,278 | 736 flagged, 228 suspects | keep 347, drop 597, merge 20 (23 adjudicated) |
| removals (`--pool removed`, two passes) | 6,339 | 112 re-reviewed | 83 kept, 28 drops confirmed, 1 merge (6 adjudicated); then the 7 places the app already lists kept |
| one word listed twice (`tools/look_alikes.py`, two passes) | 3,894 pairs | 100 | 96 decisions, then 12, of which 3 were put back |

**One word listed twice.** `look_alikes.py` pairs entries that sound alike with one character different, differ by an
ending, or repeat a character; two readers judge each pair. Merged pairs keep the spelling this release writes most
often, since the app matches on the lemma it is given: 干吗 (not 干嘛), 粘膜, 粘液, 粘性, 粘土, 飘渺, 详实, 恢弘, 寒颤, 磨练,
粘稠, 颤栗, 黯淡. 空档 and 空当 are two words and both stay. A verb said twice (坐坐) counts under the verb. Left as two
entries because the labels keep both: 作出/做出, 机率/几率, 配戴/佩戴, 勘查/勘察, 连结/联结, 纪录/记录, 亟需/急需, 他妈/他妈的,
and 呈现出, 展现出, 描绘出, 显示出, 表现出, 反映出 beside their verbs. No bare entry stands beside its keyed ones.

**Counts filed under the wrong word**, split back by form: 衣 (under 衣索比亚, 4,483 counts), 赤 (赤道几内亚, 4,243), 宜
(宜昌, 7,356) and 亲 (亲民党, 1,325). The app gets the wrong word from this release too, so these need desk overrides or
the next release; until then a reader meeting 衣 sees it filed under Ethiopia. Clipped forms filed under a country or
body stay as they are (韩 under 韩国, 墨 under 墨西哥, 参 under 参议院).

**Complete.** Every entry of the built list is in a finished screen's `input.txt`, apart from 81 places and language
names appended from Honeyeater's `reference/learnable-names/zh.json`, which the orchestrator read. 休斯顿 left that file (it
is 休斯敦). `load_lemmas zh --dry-run`: 0 skipped; 0 homograph keys outside the registry. 50 random entries from each band
of 10,000 read by the orchestrator: 1 of 200 doubtful (周期长). The label check found nothing to restore: the removed
words the labels use are spelled numbers, names and clubs.

**Questions** (`junk-check-2026-12-26/questions.txt`): all inside classes the calls already settle.
