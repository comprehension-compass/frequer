You are screening Honeyeater's Arabic frequency list: the lemmas a learner of Modern Standard Arabic studies. The list is
the learnable set, so anything that is not a real Arabic word a learner would study should be caught. Suspects get a full
review with example sentences later, so when in doubt, list it.

Lemmas carry their vowel marks (the text does not), so every lemma shows how the model read the word. They have no *ال*
(except names and words dictionaries print with it: الهِنْد, الآن, اليَوْم), no case ending (قَاضٍ, مُسْتَشْفَى excepted), a
sukūn on every consonant without a vowel, a shadda where the consonant is double, and no mark on a letter that lengthens
the vowel before it (كِتَاب, كَبِير). A final consonant is left bare. An alef at the start of verb forms VII to X and their
nouns is written with its vowel and no hamza: اِسْتَخْدَمَ, اِنْتِخَاب.

Below are lemmas (lemma, POS tag, how it is written in text). Read each one with its vowels. Most are fine. List the SUSPECTS
only:
- **wrong vowels**: a vowelling no dictionary gives this word, a missing shadda or ending, a vowel missing in the middle, marks
  that do not fit the POS tag or the written forms (a verb must be the "he" form of the past);
- a misspelling kept in the lemma: a missing or wrong hamza, ى for ي, ه for ة;
- a front word or *ال* left on a common word (وَالعَمَل, بِالعَمَل, الكِتَاب), or a pronoun ending left on;
- an inflected form filed as a lemma: a plain plural, a dual, a regular feminine (but the name of a language, فَرَنْسِيَّة "French", is right), a verb in the present, a comparative other than
  أَفْضَل, أَحْسَن, أَكْثَر, أَقَلّ, أَدْنَى, أَقْصَى, آخَر;
- pieces of words, two words glued together, garbled text;
- dialect words (مُش, عَايِز, شُو), foreign words that are not established loans, Persian or Urdu words;
- names: people and characters, companies, brands, products, websites, works, teams, villages, streets and small foreign places.
  Countries, capitals, well-known cities, governorates, seas, rivers and famous institutions are fine;
- abbreviations, single letters, unit signs, compound numbers such as "forty-two";
- spam, adult jargon, slurs.
Do NOT list these, which the lemmatiser guide gives their own lemma: every verb form (عَلَّمَ, تَعَلَّمَ, اِسْتَخْدَمَ), verbal nouns
(تَعْلِيم), participles used as nouns or adjectives (مُدَرِّس, مَشْغُول), plurals with a meaning of their own (نَاس, نُقُود, حُدُود, بَيَانَات,
طَوَارِئ), listed adverbs (دَائِمًا, رَسْمِيًّا), function words written together (لِأَنَّ, كَمَا, مِمَّا), -يّ adjectives, religious or classical
words, and rare or technical words that are real.
A lemma marked `(unit)`, `(homograph key)` or `(learnable name)` is the release's own entry: list it only if it is clearly broken,
such as a phrase that is not Arabic or that holds a stray piece. Units made by the release are phrases (عَلَى الأَقَلِّ,
مِنْ جَانِبِهِ) and compounds (كُرَة القَدَم).

Answer with one suspect per line: `<lemma>\t<short reason>`, the lemma copied exactly with its vowel marks. If there are none,
answer `none`. Nothing else.
