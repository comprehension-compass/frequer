# Review rules for screened suspects (the developer's; binding)

Written for guide v3.94 (2026-12-24): the unflagged-suspect rules docs/JUNK-CHECK.md step 3 asks for, which ja
did not have; the same rules as rules-flagged.md, with the flag sections replaced by the screener's note.

Honeyeater's Japanese frequency list (the lemmas a learner studies) is being cleaned. **The list is the
learnable set: anything on it is learnable by default, anything not on it is ignored.** Each lemma below passed
every automatic filter, but a screener marked it as possibly junk; you decide what happens to it. The
screener's note is a hint, not a verdict; most of these will turn out to be fine. Lemmas are written as the
lemmatiser writes them: verbs and adjectives in their dictionary form (送る, 怖い), every word in its **main
spelling**, the one Japanese press style uses (NHK and the national newspapers: jōyō kanji with standard
okurigana, kana where newspapers use kana), whatever the text wrote; a key after `#` is a reading that tells two words apart (金#きん).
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

**What the lemmatiser guide gives its own lemma** (guide v3.94, 2026-12-24; it wins over any older example or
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
  ごちそうさま, お疲れさま), and so do words where さま is not the honorific (さまざま, すぐさま).
- The affix list (お-, ご-, 不-, 非-, 無-, 未-, 再-, 最-, 超-, 元-, 新-, -的, -化, -性, -者, -家, -たち, -さ,
  -目, -中, -号 after a number, -過ぎ, -行き...), and 全, 現, 旧, 前, 当, 側, 係, 数 as words; 号車, 号線.
- Whole words that look like compounds: 有権者, 後者, 前者, 当事者.
- A clipping that is the everyday word (スマホ, チョコ, ポテチ).
- A noun of a する-verb tagged VERB (連絡, 勉強): the tag is the guide's; the lemma is right.

**What the guide folds** (a lemma like these is a wrong lemma: `merge:` the lemma shown):
- A spelling press style does not use: 解る → 分かる, 云う → 言う, 下さい → ください, 無い → ない, 有る → ある,
  居る → いる, 嘘 → うそ, 綺麗 → きれい, 淋しい → 寂しい, 失せる → うせる, 眼 → 目; a non-jōyō kanji word
  newspapers write in kana; animal and plant names in katakana (狸 → タヌキ), except the everyday kanji names
  (犬, 猫, 馬, 牛, 豚, 羊, 鳥, 魚, 虫, 鶏, 金魚, 竹, 松, 桜, 梅, 菊, 草, 花, 木, 米, 麦; also 蚊, 柿);
  a native word in katakana for effect (ダメ → だめ);
  -達 → -たち; さま → 様; ヶ月, ヵ所 → カ月, カ所; ぐらい → くらい.
- A form, not a word: よい, 良い → いい (the adverb よく stays); けど, けれど → けれども; あんまり → あまり;
  いろんな → いろいろ; a godan potential (言える, 行ける) → the verb; contracted forms (てる → いる, ちゃう →
  しまう); a cut or conjugated stem (食べ → 食べる, 行っ → 行く, 高く → 高い); classical forms (べし → べき).
- A clipping that is not the everyday word (アナ → アナウンサー).

**Proper nouns**:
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

**Single characters and fragments**: a single character that is a real standalone word stays (鍋, 枕, 瞳);
one in a kanji press style does not use goes to its main spelling (瞼 → `merge:まぶた`, 錆 → `merge:さび`). The guide's affixes and detached words above stay. A
bound kanji that stands for a word takes that word (奪 → `merge:奪う`, 薄 → `merge:薄い`). One that is a piece of
a longer word the lemmatiser cut off (送 from 送る or 送信, 警 from 警察) is `merge:` into that word when the
examples make it clear; otherwise `drop` (a lone bound kanji drops). So is a longer piece that is not a word
on its own (有権 from 有権者, 一石 from 一石二鳥); the halves of a compound that are words (記者, 会見) stay.

**Spam, templates, garbled text, doubled words, codes**: drop; keep real words even when the examples are spammy.

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
