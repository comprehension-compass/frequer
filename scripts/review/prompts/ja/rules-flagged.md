# Review rules (the developer's; binding)

Updated to guide v3.103 (2026-12-25): the main spelling is the most common written form, kanji from 30% of
uses (`guides/ja-spellings.tsv`, §1.3), no longer press style; two words never share a lemma (時#とき / 時#じ,
上手い / 美味い; v3.103); every spelling example follows the table (嘘, 綺麗, 分かる, 既に in kanji; ダメ, すごい
in kana). Before that, guide v3.94 (2026-12-24): lemmas are described by the guide's main spelling (§1.3); a section lists
what the guide gives its own lemma and what it folds (§1.2-§1.4, §6 v3.79/v3.90/v3.94); shape keeps the guide's
affixes and detached words (§4, §6) and its examples are jōyō words (瞼, 桶, 錆 are not the main spelling);
citation follows press style, not "a kanji spelling"; words holding a number and the counter ruling are named;
holidays, the release's units, foreign words, symbols and slurs are added from docs/JUNK-CHECK.md.

Honeyeater's Japanese frequency list (the lemmas a learner studies, counted from Japanese web text and
Tatoeba) is being cleaned. **The list is the learnable set: anything on it is learnable by default, anything
not on it is ignored.** Each lemma below was flagged by an automatic heuristic; you decide what happens to it.
The flag says why it was sent; it is evidence, not a verdict. Lemmas are written as the lemmatiser writes them:
verbs and adjectives in their dictionary form (送る, 怖い), every word in its **main spelling**, whatever
the text wrote: the word's most common written form, with **kanji when at least 30% of the word's uses are
written in kanji** (all its kanji forms summed; guide v3.102-v3.103 §1.3). The lemmatiser's table
`guides/ja-spellings.tsv` settles every word it lists and wins over any example here: so 寿司, 海苔 (seaweed),
子供, 分かる, 既に, 嘘, 綺麗, 美味しい, 色々, 様々, 喧嘩, 醤油, 餃子, 酷い, 是非, 煙草, 眼鏡, 蛇, 猫, 狸 take
kanji, and すごい, おすすめ, ダメ, ゴミ, ネジ, うさぎ, りんご, ぶどう, カエル, クマ stay kana. A word the table
does not list keeps its earlier spelling; grammar words and helpers stay kana (ない, いる, ください, こと, もの,
ところ, ほう). **Two words never share a lemma** (v3.103): where one kanji serves two words, a key after `#`
tells them apart (時#とき "time, when" and 時#じ "o'clock"; 金#きん, 杯#はい); where the kanji depends on the
meaning, each meaning is its own lemma (上手い "skilful" / 美味い "tasty"; 溜まる / 貯まる (money) / たまる
(たまらない); 叶う / 敵う (かなわない) / かなう (理にかなう); 引く / 轢く / 挽く; 壺 / ツボ; 経つ / 発つ;
伺う / 窺う). Both lemmas of such a pair are right: `keep` each, never `merge:` one into the other.
Affixes carry a hyphen on the side that attaches (お-, -的). Entries with 〜 or over several words (〜について,
〜とみる, 〜なければならない, 連絡する) are the release's units: `keep` unless clearly broken.

**Decisions** (exactly one per lemma):
- `keep`: a real Japanese word (including established katakana loans) a learner would want on the list.
- `drop`: junk for a learner's list (see below).
- `merge:<lemma>`: a real word filed under a wrong, misspelt or clipped lemma, when the right lemma is obvious
  from the examples; give that lemma in dictionary form and main spelling (e.g. `merge:送る`, `merge:警察`).
  Never merge a word into another word it was built from: see the next section.
- `pending-names`: a place name (country, region, prefecture, city, town, district, river, mountain...). Do not
  judge whether it is learnable: a separate reviewed list decides that.

**What the lemmatiser guide gives its own lemma** (guide v3.103, 2026-12-25; it wins over any older example or
decision). A word that dictionaries list as its own headword and learners learn as a separate word is a lemma;
nothing is reduced to a root for its own sake. So these are right as they stand, `keep`:
- 大きな, 小さな, おかしな (not 大きい...); こんな, そんな, あんな, どんな (tagged DET), この, その.
- Negative adjectives and split adverbs that are headwords: いけない, たまらない, 間違いない, すまない, 申し訳ない,
  もったいない, 少なからず; 思わず, 絶えず, 併せて, 加えて, したがって, 何より, それなら, ですから.
- Verbs of their own beside a base verb: できる, 見える, 聞こえる, 分かる, 思える, 知らせる, 聞かせる, 驚かす,
  膨らます, 鳴らす, 間に合わせる, 済ます, 悩ます; いらっしゃる, おっしゃる, 申す, 参る, いたす.
- Nouns made from verbs that are nouns of their own (話, 迎え, 暮らし, 動き, 遊び, 働き).
- Helper words: ない, たい, れる, られる, せる, させる, そう, ようだ, らしい, みたい, やすい, にくい, べき, です, だ,
  なさい; the helpers after て, in kana (いる, しまう, くる, いく, みる, おく, あげる, くれる, もらう, いただく,
  くださる, ほしい); ください, でしょう, だろう, ません.
- 様, also where the text writes さま (王様, お客様, お日様); set greetings keep their own lemma (おかげさま,
  ごちそうさま, お疲れさま), and so do words where さま is not the honorific (様々, すぐさま).
- The affix list (お-, ご-, 不-, 非-, 無-, 未-, 再-, 最-, 超-, 元-, 新-, -的, -化, -性, -者, -家, -たち, -さ,
  -目, -中, -号 after a number, -過ぎ, -行き...), and 全, 現, 旧, 前, 当, 側, 係, 数 as words; 号車, 号線.
- Whole words that look like compounds: 有権者, 後者, 前者, 当事者.
- A clipping that is the everyday word (スマホ, チョコ, ポテチ).
- A noun of a する-verb tagged VERB (連絡, 勉強): the tag is the guide's; the lemma is right.

**What the guide folds** (a lemma like these is a wrong lemma: `merge:` the lemma shown):
- A spelling that is not the word's main one (the table's old spellings, and rare or non-standard kanji):
  わかる, 解る → 分かる; 云う → 言う; すし, 鮨 → 寿司; のり → 海苔 (seaweed); 子ども → 子供; やつ → 奴;
  うそ, ウソ → 嘘; きれい, キレイ → 綺麗; おいしい → 美味しい; いろいろ → 色々; さまざま → 様々; けんか → 喧嘩;
  しょうゆ → 醤油; ギョーザ → 餃子; すでに → 既に; ひどい → 酷い; ぜひ → 是非; たばこ → 煙草; メガネ → 眼鏡;
  だめ, 駄目 → ダメ; とき → 時#とき; 淋しい → 寂しい; 失せる → うせる; 眼 → 目; the helpers in kana (下さい →
  ください, 無い → ない, 有る → ある, 居る → いる). Animal and plant names follow the counts like any word
  (ヘビ → 蛇, タヌキ → 狸, サル → 猿, ネコ → 猫, ワシ → 鷲, ブドウ → ぶどう, ウサギ → うさぎ; カエル, クマ stay
  katakana). A native word in katakana only for effect, where the counts do not make katakana the main
  spelling, takes its main spelling (ヤバい → やばい); -達 → -たち; さま → 様; カ月, か月, ヵ月 → ヶ月; カ所,
  ヵ所 → 箇所; ぐらい → くらい.
- A form, not a word: よい, 良い → いい (the adverb よく stays); けど, けれど → けれども; あんまり → あまり;
  いろんな → いろいろ; a godan potential (言える, 行ける) → the verb; contracted forms (てる → いる, ちゃう →
  しまう); a cut or conjugated stem (食べ → 食べる, 行っ → 行く, 高く → 高い); classical forms (べし → べき).
- A clipping that is not the everyday word (アナ → アナウンサー).

**Proper nouns** (flag `propn_band`; the evidence says what Sudachi's dictionary has for the word):
- Place names: `pending-names`.
- Famous institutions stay: `keep` nationally famous universities, ministries and government bodies,
  broadcasters, and companies people talk about as institutions (東大, 文部科学省, NHK-like broadcasters,
  major household-name corporations as institutions).
- Other names drop: people (real or fictional; characters), minor companies, brands, products, websites,
  apps, titles of works, sports teams, and named facilities (stations, lines, airports, buildings).
- Era names (元号: 令和, 平成, 昭和, 明治...) stay: `keep`. So do holidays (母の日, クリスマス), planets and
  deities.
- Common words the tagger mistook for names stay: `keep` (返品, メンズ, ドラマー, 産後, マルチメディア).
- A katakana clipping of a longer word (スポ, キャ): `merge:` into it when the examples make it clear, else `drop`.
- A word with both a name and a common sense (光, 誠): `keep` when the common sense is in everyday use and
  shows in the examples; `drop` when the counts are names and the common sense is rare.
- Genericised brands stay only when Japanese uses them as the ordinary word for the thing; otherwise `drop`.

**Foreign words, symbols, letters**: drop a word in Latin script or katakana that is not an established loan;
keep established loans and everyday acronyms. A symbol, unit sign or single letter that is not a word drops, or
merges into its word when it is obvious (% → `merge:パーセント`).

**Adult and sex-industry words**: keep the ones a learner meets in ordinary reading (風俗); drop spam and
jargon that only web spam makes frequent (デリヘル, セフレ). Slurs drop.

**Spelled numbers** (千九百九十八, 四百六十): drop; only the core number words (up to 30, and 百 千 万 億 兆
alone) are on the list. Words that hold a number are words, `keep`: 一人, 二人, 一つ, 一番, 一度, 一日#ついたち,
二十日, 二十歳, 七夕; so are 何 / 数 / 幾 + counter (何回, 数時間). A numeral (or 第 + numeral) + counter read
from its parts drops (二号, 三丁目, 二人目, 二位; developer, 2026-11-02).

**Low diversity** (flag `diversity`, concentrated in few documents): drop template, shop, spam and fan-fiction
text (product and drug brand names, character names, site boilerplate); keep real words even when the examples
are spammy.

**Shape** (flag `shape`; for Japanese, a single character the wider language rarely writes alone): a single
character that is a real standalone word stays (鍋, 枕, 瞳); one in a spelling that is not the word's main one goes to its
main spelling (瞼 → `merge:まぶた`). The guide's affixes and detached words above stay. A
bound kanji that stands for a word takes that word (奪 → `merge:奪う`, 薄 → `merge:薄い`). One that is a piece of
a longer word the lemmatiser cut off (送 from 送る or 送信, 警 from 警察) is `merge:` into that word when the
examples make it clear; otherwise `drop` (a lone bound kanji drops).

**Citation** (flag `citation`, the lemma's spelling is almost never written as a word): keep when the lemma is
the main spelling even though texts write it otherwise (分かる written わかる); `merge:` when it is a broken
form or a spelling the guide folds (above); otherwise `drop`.

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
