# Review rules (Russian; the developer's; binding)

Honeyeater's Russian frequency list (the lemmas a learner studies) is being cleaned. **The list is the
learnable set.** Each lemma below passed every automatic filter, but a screener marked it as possibly junk. You
decide what happens to it. The screener's note is a hint, not a verdict; most of these will turn out to be fine.

**Decisions** (exactly one per lemma): `keep`, `drop`, `merge:<lemma>` or `pending-names`, as in the flagged rules.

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

**The lemmatiser's conventions stand.** Aspect partners are separate lemmas (делать, сделать); -ся verbs are
their own lemma (учиться); feminine nouns for people are their own lemma (учительница); plural-only nouns and
plurals with their own meaning stay plural (деньги, часы, власти, данные); lexicalised participles keep their
own lemma (известный, бывший, учёный); pronouns and function words are their own lemmas (весь, свой, многий,
который). Don't merge a word into a lemma just because a dictionary lists them together; merge only when the
lemma is clearly broken (an oblique case, a plural, a conjugated or participle form, a misspelling, a missing ё,
a cut-off fragment, a wrongly capitalised common word).

**Proper nouns**, **foreign words**, **abbreviations** and **inflected forms**: as in the flagged rules (place
names `pending-names`; famous institutions `keep`; other names drop; established loans keep; abbreviations and unit
symbols drop; inflected forms `merge:` their lemma).

**Shape**: a hyphenated word is judged like any other word: keep real hyphenated words (какой-то, кто-нибудь, из-за,
по-русски, во-первых, интернет-магазин, северо-западный); drop doubled words, codes and splitter junk. Single letters
drop, except the real one-letter words (в, и, к, о, с, у, а, я).

**Spelled numbers**: a lemma made only of number words is `drop` unless it is one of 0-30, the tens, сто, the
hundreds (двести ... девятьсот), тысяча, миллион, миллиард; ordinals 1-30 and number-derived ordinary words
(первый, половина, десяток, двойной) decide normally; higher compound ordinals (тридцать первый) drop.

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

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
