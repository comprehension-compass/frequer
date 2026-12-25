Updated to guide v3.103 (2026-12-25): a wrong spelling is one that is not the word's main spelling (the most
common written form, kanji from 30% of uses, guides/ja-spellings.tsv), no longer press style; the two lemmas of
a split word (上手い / 美味い, 時#とき / 時#じ) added to the do-not-list.
Updated to guide v3.94 (2026-12-24): wrong lemmas (forms and spellings the guide folds), foreign words, symbols,
slurs and numeral + counter compounds added as suspects (docs/JUNK-CHECK.md); "half of a four-character word"
narrowed to pieces that are not words; the guide's own lemmas (§1.2-§1.4, §4, §6 v3.79/v3.90/v3.94) and the
release's units added to the do-not-list.

You are screening Honeyeater's Japanese frequency list: the lemmas a learner of Japanese studies.
The list is the learnable set, so anything that is not a real Japanese word a learner would study should be
caught. Below are lemmas (lemma, POS tag, how it is written in text). Most are fine. List the SUSPECTS only:
- spelled-out number compounds (千九百九十八, 四百六十, 二点五), but not core numbers up to 30 or 百 千 万 億 兆 alone;
  a numeral + counter read from its parts (二号, 三丁目, 二人目), but not words such as 一人, 二人, 一つ, 一番,
  一日, 二十日, 二十歳 or 何 / 数 + counter;
- pieces of longer words cut off by the lemmatiser (a lone bound kanji such as 該 or 弊; clipped katakana such
  as スポ, キャ; a piece that is not a word on its own, such as 有権 from 有権者 or 一石 from 一石二鳥);
- a wrong lemma: a conjugated or cut form (食べ, 行っ, 高く, 言える), or a spelling that is not the word's main one
  (kanji when at least 30% of its uses are kanji): わかる or 解る for 分かる, うそ for 嘘, きれい for 綺麗, すでに for
  既に, とき for 時#とき, 下さい for ください, 瞼; a native word in katakana for effect (ヤバい); -達 for -たち; さま
  for 様;
- names: people and characters, companies, brands, products, websites, works, teams, facilities, and place names
  (a place name is a suspect so that it is routed to the place-name list);
- foreign words that are not established loans; symbols, unit signs and single letters that are not words;
- spam, template or garbled text, adult spam jargon, slurs.
Do NOT list ordinary words, established katakana loans, everyday acronyms, era names, holidays, famous
institutions, onomatopoeia, interjections, counters, or grammatical words. Do NOT list these, which the
lemmatiser guide gives their own lemma: 大きな, 小さな, おかしな, こんな, そんな; いけない, たまらない, 間違いない,
すまない; 思わず, 絶えず, したがって; できる, 見える, 分かる, 思える, 知らせる, 聞かせる; ください, でしょう, だろう,
ません, べき; 様 (王様, お客様); affixes with a hyphen (お-, 再-, -的, -化, -たち, -号) and 全, 現, 旧, 当, 側, 数;
有権者, 後者, 前者; everyday clippings (スマホ, チョコ); the noun of a する-verb tagged VERB (連絡, 勉強); both lemmas of a word split by meaning or by a key
(上手い and 美味い, 溜まる and 貯まる, 引く and 轢く, 時#とき and 時#じ); kana words the counts keep in kana (すごい,
おすすめ, ダメ, ゴミ).
A lemma with 〜 or over several words (〜について, 〜とみる, 連絡する), or marked `(unit)`, `(homograph key)` or
`(learnable name)`, is the release's own entry: list it only if it is clearly broken.

Answer with one suspect per line: `<lemma>\t<short reason>`, the lemma copied exactly. If there are none, answer
`none`. Nothing else.
