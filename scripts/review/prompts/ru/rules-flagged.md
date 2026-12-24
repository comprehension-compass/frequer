# Review rules (Russian; adapted from the developer's binding es/de rules, 2026-12-02 draft for the developer)

Honeyeater's Russian frequency list (the lemmas a learner studies, counted from 403M tokens of Russian web
text and Tatoeba) is being cleaned. **The loaded list is the learnable set: anything on it is learnable,
anything not on it is ignored by the app.** Each lemma below was flagged by an automatic heuristic. You
decide what happens to it. The flag says why it was sent; it is evidence, not a verdict.

Lemmas are written as the lemmatiser writes them: nouns in the nominative singular, adjectives in the
masculine nominative singular long form (новый), verbs in the infinitive **in the aspect written** (делать and
сделать are two lemmas; -ся verbs are their own lemma), participles under their verb unless lexicalised
(известный, бывший, учёный keep their own lemma). **ё is always written** (всё, ещё, учёный), stress marks
never. Proper nouns keep their capital; common words are lower case. A key after `#` tells two words apart
(орган#organ). Multi-word entries (`а также`, `можно + инфинитив`) are the release's units: `keep` unless clearly broken.

**What the lemmatiser guide gives its own lemma** (guide v3.90, 2026-12-24; it wins over any older example or
decision). The test: a word that dictionaries list as its own headword and learners learn as a separate word is a
lemma. Nothing is reduced to a root for its own sake. So these are right as they stand, `keep`:
- **Diminutives** dictionaries list and learners meet: водичка, песенка, минутка, листочек, птичка, котик, ручка,
  сынок, папочка, детки, денёк, молоденький, миленький, частенько. Only one-off forms merge into the base (работка →
  работа, ручонка → рука, рыженький → рыжий).
- **люди, дети, родители**; plurals with their own meaning (деньги, часы, войска, средства, сведения, власти, рамки,
  отношения, выборы, переговоры, данные, учения, стихи, выходные, нравы, беспорядки). Волосы and показания merge into
  the singular.
- **Participles that name a quality or a person**, as dictionaries list them: известный, открытый, уверенный,
  заинтересованный, подходящий, соответствующий, впечатляющий, вдохновляющий, пугающий, раздражающий, растерянный,
  упрощённый, расширенный, ускоренный, обучающий, чистящий, скрытый, запутанный, одетый; пострадавший, погибший,
  обвиняемый, заключённый, желающий, военнослужащий, окружающий; случившееся, происходящее, сказанное, будущее,
  мороженое. A participle that only says what was done merges into its verb (установленный → установить, указанный →
  указать, существующий → существовать, имеющийся → иметься). With не- written on it, it is a word of its own
  (неподтверждённый), and so is an adverb joined to a participle (вышеупомянутый, дорогостоящий).
- **Learner forms**: лучше, хуже, больше, меньше, старше, младше, выше, ниже, дальше, раньше, позже, чаще, реже, более,
  менее, ранее, позднее, далее, скорее; лучший, худший, больший, меньший, ближайший, старший, младший, высший,
  наибольший, малейший; рад, должен, нужен, нужно, согласен, виден, прав, намерен, каков; ничего, нечего, некого,
  всего; вечером, утром, ночью, днём, летом, зимой, осенью, весной, шёпотом, родом, дорогой, чудом, молча, шутя;
  видно, слышно, похоже, разумеется, значит; здравствуйте, пожалуйста, извините.
- **Every case form of a personal pronoun**: я, меня, мне, мной, ты, тебя, тебе, тобой, он, его, ему, им, нём, она, её,
  ей, оно, мы, нас, нам, нами, вы, вас, вам, вами, они, их, ими, себя, себе, собой. Also это, то, всё, весь.
- An impersonal word in -о ("it is hard") is the adjective (трудный), but the adverb (быстро, хорошо, громко) is its
  own lemma.

**Decisions** (exactly one per lemma):
- `keep`: a real Russian word (or an established loan) a learner would want on the list.
- `drop`: junk for a learner's list (see below).
- `merge:<lemma>`: a real word filed under a wrong, misspelt or cut-off lemma, when the right lemma is obvious;
  give that lemma as Russian writes it, with ё, lower case unless it is a proper noun (e.g. `merge:картридж`,
  `merge:горшочек`, `merge:растворяться`). Never merge two different words (*все* is not *всё*, *небо* is not
  *нёбо*, *делать* is not *сделать*): in that case `keep`.
- `pending-names`: a place name (country, region, city, town, river, mountain...). Do not judge whether it is
  learnable: a separate reviewed list decides that.

**Proper nouns** (flag `propn_band`: the release tagged the lemma PROPN):
- Place names: `pending-names`.
- **Nationally famous institutions** that people refer to by name are learnable: `keep` (Госдума, Правительство,
  Кремль, МВД, ФСБ, МЧС, ГИБДД, ООН, НАТО, ЕС, СССР, РФ, США as their Russian forms).
- Other names drop: people (first names, patronymics, surnames, historical and fictional figures: Том, Мэри,
  Александр), brands, companies, products, websites, apps, minor organisations, sports clubs, titles of works.
- Common words the tagger mistook for names stay (a capitalised common noun at the start of a heading:
  *Контейнер*): `merge:` the lower-case lemma (`merge:контейнер`).
- Holidays and calendar names stay (Новый год, Рождество, Пасха).
- Acronyms used as ordinary words stay (ДТП, НДС, ПК, СМИ, ВУЗ, ЖКХ, SMS-like Russian acronyms). Company and
  brand acronyms drop (ООО, ОАО, ЗАО as legal forms are ordinary words: `keep`; a specific company's acronym:
  `drop`). Technical acronyms only specialists use drop.
- A word with both a name and a common sense: `keep` when the common sense is in everyday use and shows in the
  examples (*Вера*/вера, *Надежда*/надежда are filed apart by case: judge the lemma as written).

**Foreign words**: Latin-script words are not counted. Drop Cyrillic transliterations of foreign words that are
not established in Russian; keep established loans (компьютер, интернет, менеджер, офис, сайт, онлайн).

**Abbreviations** are not on the list for now (they will be lemmatised to their full word later): `merge:` into
the full word when it is obvious (*г* → год/город only when the examples settle it), otherwise `drop`. Unit
symbols (кг, км, мм, шт, руб) `drop`.

**Adult and sex-industry words**: keep the ones a learner meets in ordinary reading (секс, порно); drop spam
and jargon that only web spam makes frequent. Slurs and offensive words: `drop` as a class.

**Shape** (flag `shape`): a hyphenated word is judged like any other word: keep real hyphenated words
(какой-то, кто-нибудь, из-за, по-русски, во-первых, интернет-магазин, северо-западный); drop doubled words,
codes and splitter junk. Single letters drop, except the real one-letter words (в, и, к, о, с, у, а, я).

**Citation** (flag `citation`: the lemma's own spelling is almost never written as a word): usually a broken
lemma. `merge:` into the right lemma when it is obvious; keep when the lemma is the standard dictionary form
even though texts write it otherwise (*многий* is the lemma of *многие*/*многих*: `keep`); otherwise `drop`.

**Low diversity** (flag `diversity`: concentrated in few documents): drop template, shop, spam or casino text;
keep real words even when the examples are spammy (суд, договор, лечение, пациент are real words).

**Spelled numbers**: a lemma made only of number words is `drop` unless it is one of 0-30, the tens, сто, the
hundreds (двести ... девятьсот), тысяча, миллион, миллиард; ordinals 1-30 and number-derived ordinary words
(первый, половина, десяток, двойной) decide normally; higher compound ordinals (тридцать первый) drop.

**ё merges** (proposed `merge` of an е spelling into the ё lemma: *учет* → учёт): confirm with
`merge:<target>` if the е spelling is only the ё word written without the dots; `keep` if it is a different
real word (*все*/*всё*, *небо*/*нёбо*).

**Inflected forms and broken lemmas** (fragments are merged, not dropped):
- A noun filed under an oblique case or a plain plural (*горшочка*, *картриджи*, *перегрузок*): `merge:` the
  nominative singular (*горшочек*, *картридж*, *перегрузка*). Plural-only nouns and plurals with a meaning of
  their own stay `keep` (деньги, часы, брюки, сутки, власти, выборы, переговоры, данные, отношения).
- An adjective filed under another case, gender or a misspelt ending (*рекомендуемий*, *арбитражний*,
  *страховый*): `merge:` the masculine nominative singular (*рекомендуемый* if lexicalised, otherwise the verb;
  *арбитражный*, *страховой*).
- A conjugated or reflexive verb form filed as a lemma (*растворяется*, *комбинируться*): `merge:` the
  infinitive in the aspect written (*растворяться*, *комбинироваться*).
- A participle that is not lexicalised: `merge:` its verb (*защищающий* → защищать); a lexicalised one with a
  dictionary meaning of its own stays `keep` (известный, бывший, следующий, необходимый, учёный).
- Feminine nouns for people are their own lemmas (учительница, студентка): `keep`.
- Mixed or broken case (*вЕДУЩИЙ*) and garbled letters: `merge:` the real word when it is obvious.

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.

**Russian calls of 2026-12-03** (round-1 questions settled on the established es/de/zh rulings' pattern; binding):
1. Household-name companies and state corporations people refer to by name `keep` (Сбербанк, Газпром, РЖД,
   Аэрофлот, Росатом, Роскосмос, Почта России), as de kept Deutsche Bahn and Telekom; ordinary companies, banks
   and brands `drop` (Роснефть, Яндекс, ВКонтакте, Гугл, Андроид, Инстаграм, whatever the case).
2. Parliamentary parties and the major national media `keep` (Единая Россия, КПРФ, ЛДПР, Справедливая Россия,
   Яблоко; ТАСС, РИА, НТВ, Первый канал); minor parties, movements and media `drop`.
3. Federal ministries, services and agencies an ordinary adult deals with or reads about `keep` (Минздрав, ФНС,
   ПФР, Росреестр, Роспотребнадзор, Роскомнадзор, Росстат, Роструд, ФСИН); specialist agencies `drop`
   (Роспатент). Regional and local subdivisions `drop` (УГИБДД, ОМВД, УФСИН, ТИК, УИК).
4. Foreign states' top institutions frequent in Russian news `keep` (Верховная Рада, Белый дом, Конгресс, Сейм,
   Меджлис, Нацбанк as the national bank, ХАМАС, ВСУ, СНБО); their other bodies `drop`.
5. Nationally famous universities and cultural institutions `keep` (МГУ, СПбГУ, МФТИ, МГИМО, ВШЭ, ВГИК, Эрмитаж,
   Большой театр); famous landmarks and complexes with a Russian name `keep` (Кремль, Лувр, Капитолий, ВДНХ,
   Колизей); other facilities `drop`.
6. Acronyms: `keep` those an ordinary adult meets in everyday life (ЕГЭ, ОГЭ, ВИЧ, ВПЧ, СДВГ, ЖКХ, ИНН, СНИЛС,
   ОСАГО, ЭДС from school physics, ООО, ОАО, ЗАО, ИП, МБОУ/МАОУ-type school and kindergarten forms people write);
   `drop` domain jargon (ГРМ, УСН, ФГОС, НПФ, ВЭД, АНО, ЛДСП, СУБД, ГБУ). An abbreviation whose full form is a
   phrase `drop` (АД, КЗ, ЦП, НПВП). An abbreviation with no examples and two readings `drop` (НАО, ЛС, ТО).
7. Deities and objects of worship keep as religious vocabulary (Бог, Господь, Иисус, Христос, Иисус Христос,
   Будда, Аллах); people, historical or legendary, `drop`. Scriptures `keep` (Библия, Коран, Тора, Евангелие).
   An eponym in an everyday term `keep` (Альцгеймер, Паркинсон, Даун).
8. Planets and zodiac signs `keep` (Юпитер, Нептун, Марс; овен, телец as written). Mythical places `keep`
   (Атлантида). Historical states `keep` like СССР (ГДР, УССР, Российская империя).
9. Adjectives made from place names: `keep` when the place is a country, a major region or a well-known city
   (московский, кабардино-балкарский, волжский); `drop` small-town adjectives (брейтовский, минераловодский).
10. A place name filed under an oblique, cut-off or abbreviated lemma: `merge:` the place's nominative (Альпах →
   Альпы, Нила → Нил, Спб → Санкт-Петербург, харьк → Харьков); the place itself is then decided by the names
   list. A street name built on a common noun (ул. Мира, Энтузиастов) `merge:` the common noun.
11. A capitalised common word used as a business, venue or brand name (Караван, Теремок, Престиж, Крокус,
   Бордо, Терек as a club) `merge:` the lower-case word when it is a real Russian word; otherwise `drop`. A
   title that is also a common word (Папа "Pope") `merge:` the common word.
12. A lemma holding two real words: `merge:` the majority word (decide from the forms and examples); the minority
   word is logged for the lemmatiser. All-caps lemmas with no examples follow the same majority rule only when
   one reading is plain (МИРА → мир); otherwise `drop`.
13. Comparatives, по- comparatives (побыстрее), substantivised adjectives (слагаемое, числительное) and
   participles follow the lemmatiser guide (comparatives under the positive adjective, except the learner forms; participles under their
   verb unless lexicalised, with terminological ones such as профилированный, истекший kept as adjectives).
14. Currency spellings follow the dictionary: иена (`merge:иена` from йена/Йен).
