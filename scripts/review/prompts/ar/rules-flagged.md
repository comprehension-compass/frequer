# Review rules (Arabic; 2026-12-24, from the ru, fr and zh rules and the junk definition in docs/JUNK-CHECK.md)

Honeyeater's Arabic frequency list (the lemmas a learner studies, counted from Arabic web text and Tatoeba) is being
cleaned. **The loaded list is the learnable set: anything on it is learnable, anything not on it is ignored by the app.**
Each lemma below was flagged by an automatic heuristic. You decide what happens to it. The flag says why it was sent; it
is evidence, not a verdict.

Lemmas carry their vowel marks (the text does not), so every lemma shows how the model read the word. They have no *ال*
(except names and words dictionaries print with it: الهِنْد, الآن, اليَوْم), no case ending (قَاضٍ, مُسْتَشْفَى excepted), a
sukūn on every consonant without a vowel, a shadda where the consonant is double, and no mark on a letter that lengthens
the vowel before it (كِتَاب, كَبِير). A final consonant is left bare. An alef at the start of verb forms VII to X and their
nouns is written with its vowel and no hamza: اِسْتَخْدَمَ, اِنْتِخَاب.

**What the lemmatiser guide gives its own lemma** (honeyeater-lemmatiser guide §14, v3.98, 2026-12-24; it wins over
any other convention). The test: a word that dictionaries list as its own headword and learners learn as a separate
word is a lemma. Nothing is reduced to its three-letter root. So these are right as they stand, `keep`:
- **Every verb form is its own verb**, under the "he" form of the past: عَلِمَ, عَلَّمَ, تَعَلَّمَ, اِسْتَعْلَمَ. The verb a derived
  form comes from is never its lemma.
- **Verbal nouns** (كِتَابَة, اِسْتِخْدَام, تَعْلِيم), nouns of place and tool, and **participles used as a noun or an
  adjective** (مُدَرِّس, مُهِمّ, مَشْغُول, مُنَاسِب, مُسْتَخْدِم): dictionaries list them.
- **A plural only where its meaning goes beyond "more than one" or it has no singular in use**: نَاس, نُقُود, مَلَابِس,
  حُدُود "border", آثَار "antiquities", بَيَانَات "data", أَنْحَاء, أَوَاخِر, أَوَائِل, طَوَارِئ, بِلَاد. Any other plural is under its
  singular (كُتُب → كِتَاب, نِسَاء → اِمْرَأَة, مَعْلُومَات → مَعْلُومَة, أَخْبَار → خَبَر, اِنْتِخَابَات → اِنْتِخَاب, أَوْسَاط → وَسَط).
- **A feminine noun or adjective that follows the regular pattern is under the masculine** (مُدَرِّسَة → مُدَرِّس, جَدِيدَة →
  جَدِيد); a woman or girl named by another word has her own (بِنْت, أُخْت, أُمّ, فَتَاة), and so does a noun in ـة with a
  meaning of its own (مَدْرَسَة, مَكْتَبَة, جَامِعَة) and **the name of a
  language** (عَرَبِيَّة "Arabic", فَرَنْسِيَّة "French", تُرْكِيَّة "Turkish").
- **Comparatives** are under their adjective (أَكْبَر → كَبِير), except أَفْضَل, أَحْسَن, أَكْثَر, أَقَلّ, أَدْنَى, أَقْصَى, آخَر.
- **Adverbs in ـً that dictionaries list**: أَيْضًا, جِدًّا, دَائِمًا, رَسْمِيًّا, يَوْمِيًّا, سَابِقًا, لَاحِقًا, نِسْبِيًّا, شَخْصِيًّا. Others are
  under their adjective or noun.
- **Function words**, also those written together: لِأَنَّ, لِمَاذَا, كَمَا, مِمَّا, إِلَّا, بِدُونِ, لِذَلِكَ, عِنْدَمَا, بَيْنَمَا.
- **Homographs told apart by vowels** (عِلْم "knowledge", عَلَم "flag") or by a key after `#` (بَيْت#verse).
- **-يّ adjectives** (سِيَاسِيّ, مِصْرِيّ) and nouns in -يَّة (حُرِّيَّة).
- **Compounds, phrases and constructions** (كُرَة القَدَم, عَلَى الأَقَلِّ, يَجِبُ أَنْ + مُضَارِع) are the release's units:
  `keep` unless clearly broken. So are set phrases a front word is written onto (بِسُرْعَة "quickly", بِسَبَبِ, بِالتَّالِي).

**Decisions** (exactly one per lemma):
- `keep`: a real Arabic word (or an established loan) a learner would want on the list.
- `drop`: junk for a learner's list (see below).
- `merge:<lemma>`: a real word filed under a wrong, misspelt or cut-off lemma, when the right lemma is obvious.

**Wrong vowels and broken lemmas** (merged, not dropped, whenever the right lemma is obvious). The model writes a word it
has not seen letter by letter, and the web writes many words carelessly, so look hard at these:
- vowels no such word has (حِكَوُمَة): `merge:` the correct vowelling, `merge:حُكُومَة`. If two vowellings of the same letters are
  both on the list, one is often a misreading: `merge:` the rare one, unless both are real words (عِقْد "necklace",
  عَقْد "contract");
- an everyday misspelling carried into the lemma: a missing or wrong hamza (اخَر → آخَر, مسئول → مَسْؤُول), ى for ي or ي for ى
  (عَلَي → عَلَى), ه for ة (مَدِينَه → مَدِينَة), ض for ظ;
- a front word or an ending left on (وَالحُكُومَة, بِالعَمَل, كِتَابُهُمْ, سَيَكْتُبُ): `merge:` the word itself. *ال* left on a common noun:
  `merge:` the word without it. A word with a pronoun ending is never an entry of its own, whatever the word is
  (كِتَابُهُ → كِتَاب, عَلَيْهِ → عَلَى, إِنَّهُ → إِنَّ); a phrase may hold one (مِنْ جَانِبِهِ);
- an inflected form: a plural, dual, feminine, a verb in the present or another person (يَكْتُبُ → كَتَبَ);
- two words glued together or a piece of one: `merge:` if the word is obvious, else `drop`.
Give a merge target fully vowelled, in the spelling above. **Do not merge two different words that share letters.**
- **A lemma that is itself an everyday word stays**, even when most of its written forms belong to another word (لِمَ "why"
  among forms of لَمْ, قَبَّلَ "to kiss" among forms of قَبِلَ, أَمَّنَ "to secure" among forms of آمَنَ): `keep`. Merge only when the
  lemma is no word, or one a learner would not study.
- **A wrong POS tag alone is no fault**: a real word with right vowels stays whatever its tag (الهِبَة tagged PROPN, تَفْخِيخ
  tagged VERB). A participle or noun with a verb's final fatḥa (مُنْتَظَرَ) is `merge:` the word without it (مُنْتَظَر).
- **Loans keep the guide's vowelling**: the vowels people say, a sukūn on a first consonant said without a vowel (بْلَاسْتِيك,
  نْيُويُورْك, سْوِيسْرَا, دْرَامَا, بْرُوتُوكُول). Never `merge:` such a lemma into one with a helping vowel.
- Two spellings of one name or word (سُورِيَة and سُورِيَا, أَبُوظَبْي and أَبُو ظَبْي, دَاوُود and دَاوُد): `merge:` the less usual one.

**Proper nouns** (flag `propn_band`: the release tagged the lemma PROPN):
- **Places** are decided here (there is no separate list for Arabic). `keep`: countries and territories, continents, seas and
  oceans, capitals, the world's best-known cities, regions and rivers, and in the Arab world every country's governorates,
  provinces and larger cities a news reader meets (حَلَب, الإِسْكَنْدَرِيَّة, جُدَّة, المَوْصِل, وَهْرَان, نَابُلُس, عَدَن), famous
  neighbourhoods and sites (الأَقْصَى, الأَزْهَر). `drop`: villages, streets, districts and small foreign places.
- **Nationally famous institutions** and everyday acronyms people read as words stay (حَمَاس, حِزْب اللَّه, الأُمَم المُتَّحِدَة,
  أُوبَك, نَاتُو, أُونُرْوَا, اليُونِسْكُو, اليُونِيسِف, دَاعِش, major national broadcasters such as الجَزِيرَة).
- **Religion**: God, prophets as religious vocabulary (اللَّه, مُحَمَّد as the Prophet, عِيسَى, مُوسَى, إِبْرَاهِيم), scriptures, and
  names of holidays and months stay (رَمَضَان, القُرْآن, الإِنْجِيل, نِيسَان, مُحَرَّم), and planets and star signs.
- **Other names drop**: people (first names, surnames, historical and fictional figures: سَامِي, لَيْلَى, تُوم), companies, brands,
  products, websites, apps, sports clubs, titles of works.
- Many Arabic names are also ordinary words (سَعِيد "happy", كَرِيم "generous", أَمَل "hope", نُور "light"). `keep` when the
  ordinary word is in everyday use, whatever the POS tag says. For a name-only spelling of such a word, `merge:` the word.

**Foreign words**: words in Latin letters are not counted. Drop foreign words in Arabic letters that are not established in
Arabic; keep established loans (تِلِيفُون, كُمْبْيُوتَر, إِنْتَرْنِت, بَنْك, فِيدْيُو, دُكْتُور). Persian, Urdu or Kurdish words drop.

**Dialect**: the list is Modern Standard Arabic. An everyday dialect word (مُش, عَايِز, لِيه, إِزَّاي, شُو, هَلَّأ, كِدَه, اِللِّي) drops. A
standard word that dialects use too stays.

**Abbreviations, single letters and unit signs** drop (م, ص, د, كم, هـ), except a real one-letter word (و, ف, ب, ل, ك) and
the letter names people learn (أَلِف, بَاء). An abbreviation whose full word is obvious: `merge:` it.

**Spelled numbers**: one to ten, the tens, hundred, the hundreds, thousand, million, billion, and ordinals to twelfth stay. Other
compound numbers drop.

**Adult and spam words**: keep the ones a learner meets in ordinary reading; drop spam jargon and slurs.

**Religious and classical vocabulary** is ordinary Arabic reading: a rare but real word stays. So does a technical or dull one.
Frequency already decides how early a learner meets it.

**Flags**: `diversity` (concentrated in few documents): drop template, shop, spam or forum text, but keep real words even when
the examples are spammy. `shape`: very short, very long or doubled; judge like any other word. `respelled`: another lemma with
the same letters is far more frequent, so this one may be a misreading of it: `merge:` it unless the examples show a
different real word.

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
