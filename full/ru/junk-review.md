# ru junk review: rulings and calls

The record of the Russian review (PLAYBOOK §5). Decisions are in `corpora/review/ru.tsv`; the rules the
reviewers read are `scripts/review/prompts/ru/`.

## Rules (developer, 2026-12-03)

The developer approved the drafted rules files on 2026-12-03 ("Please proceed with those rules, ensuring any
fixes that are needed to the lemmatiser are noted"). Every merge decision is therefore logged for the next ru
lemma release in `lemmatiser-fixes.tsv` (built by `lemmatiser_fixes.py` from the review file).

## Round 1 (flagged, window to 40.5k)

7,700 lemmas, two Sonnet reviewers, Opus adjudicator: 94.3 % agreement, 451 adjudicated (9 queried by the
orchestrator: ТО, АД, КЗ as abbreviations; Сбербанк, Газпром, РЖД, Аэрофлот, Роснефть, РИА against the de
Deutsche Bahn / Telekom precedent). Result: drop 2,891, merge 2,445, keep 1,463, pending-names 901.

The adjudicator's 68 questions were settled as the calls below, on the established es/de/zh rulings' pattern
(household-name institutions kept as de kept DB and Telekom; deities kept and people dropped as zh call 25;
planets and landmarks as de ruling 4; generic vs specialist acronyms as es), and added to both rules files.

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
   participles follow the lemmatiser guide (comparatives under the positive adjective; participles under their
   verb unless lexicalised, with terminological ones such as профилированный, истекший kept as adjectives).
14. Currency spellings follow the dictionary: иена (`merge:иена` from йена/Йен).

## Round 1r (re-decision under the calls)

1,773 lemmas (every lemma a round-1 question named, and every decision whose reason concerned a company,
institution, acronym, party, university, landmark, deity, scripture, eponym or place adjective): 404 changed.

Open questions from the round-1r adjudicator, decided by it for now (to the developer with the cutoff material):

- Том: pronoun forms (в том, тому) merged to тот, not то; confirm the lemmatiser files neuter то forms under тот
- КХЛ, НХЛ: major sports leagues (also Премьер-лига, РПЛ) are not covered; dropped like sports clubs, but they could count as nationally famous institutions
- ванный, накладный: substantivised nouns (ванная, накладная, also накладные расходы) merged as nouns; call 13 refers to the lemmatiser guide without stating whether the noun or the adjective is the lemma
- Лада: call 11 merges a brand into its common word even when that word is rare or poetic (лада "beloved"); confirm, or drop such brands
- леж: lexicalised gerund-adverbs (лёжа, стоя, сидя, молча) are kept as adverbs; confirm they are not filed under their verbs
- Соединённые Штаты Америки: США is kept as a listed form, while the full country name goes to the names list; should full state names follow their kept acronyms?
- детишка: should diminutives of дети merge to ребёнок (the lemmatiser's lemma for дети) or to дети, if дети has its own lemma in the release?
- ДВС: does call 6's "abbreviation of a phrase → drop" apply to technical acronyms read as words (ДВС, like ЭДС), or only to written shortenings (АД, КЗ)?
- Мод: game "мод" (610) vs "мода" (fashion, 339); is game-slang мод a learnable loan, or should the merge favour мода?
- Рейтер, Евромайдан: are internationally cited foreign news agencies (Рейтер, Блумберг) and named historical events (Евромайдан, Майдан) learnable like national media and historical states?
- АВТОВАЗ, Лукойл: where does the call-1 household-name line fall for major industrial companies (АвтоВАЗ, Лукойл) when Роснефть drops?
- ТЭН, ХГЧ, ЧСС: phrase acronyms used as everyday declinable nouns or common medical terms; ruled ТЭН/ХГЧ keep and ЧСС drop by analogy with АД. Confirm the line.
- Орион: are constellation names (Орион, Большая Медведица) kept like planets under call 8, even when the examples show product names?
- верние, подробний: should comparatives that are also parenthetical words or adverbs in their own right (вернее "or rather", скорее) stay as their own lemmas instead of merging under the adjective?
- ГТК: are defunct federal agencies (ГТК, ФСНП) kept like historical states (call 8), or dropped?
- Христово: should possessive adjectives from deity names (Христов, Божий) keep the capital, and are they their own lemmas or merged into Христос/Бог?
- СОЭ, ТТГ: should everyday lab-test acronyms whose full form is a phrase be kept like ВИЧ/ВПЧ, or dropped like АД?
- ТТК: is a named city road (Третье транспортное кольцо, МКАД) a place name for call 10, or a facility to drop under call 5?
- Евровидение: is a famous recurring event name (Евровидение, Олимпиада-type) kept like a holiday, or dropped like a title?
- Телек: the lemma mixes Телеком (company), телеком (sector loan) and телек (colloquial "telly"). Is merge to телеком right, or should телек be kept?
- ВУЗа: should the target be lower-case вуз (dictionary) or ВУЗ (as the rules write it)?
- Гринпис, РВСН, ОАК, МЦК: the calls don't cover international NGOs, branches of the armed forces (РВСН, ВДВ, ВКС), lesser-known state corporations, or famous city transport lines; please rule on each.
- обнимка: the target is the multi-word unit в обнимку; please confirm the release has it, or name the single-word lemma to use.
- грунтова: грунтовый and грунтовой are both in dictionaries; please confirm they are one lemma (грунтовый) for this list.
- Лаки: capitalised with no examples, so the majority reading (лак vs the brand/name Lucky) is a guess.

## Cascade, triage, ё round and the window tail (2026-12-03)

- Cascade rounds 2-5 (1,614, 383, 91, 19 lemmas) cleaned the flagged window.
- **Triage** (`screen1`): two screeners over the 33,981 unflagged keeps in the window listed 7,811 suspects
  (mostly lemmatiser residue: non-lexicalised participles, oblique forms, е-for-ё spellings, garbled lemmas);
  full review with the unflagged rules: 5,854 merges, 792 keeps, 488 drops. 116 agreed `keep`s of е spellings
  whose ё twin is on the list were queried and merged.
- **ё round** (`yo1`): the release lemmatises е-spelled forms to е lemmas (легкий next to лёгкий, черный next to
  чёрный), and web text writes е far more often than ё, so the 5x accent merge never fires. 284 е-spelled
  lemmas in the window with a ё twin on the list were reviewed with the twin's counts: 244 merged, 39 kept
  (different words or a garbage ё twin), 1 dropped. Logged for the lemmatiser (`yo-missing` in
  `lemmatiser-fixes.tsv`): the release should restore ё in the lemma (guide §9.2).
- Cascade rounds 6-11 and a loop fix: the sentence-initial *Рассмотрев* re-created *рассмотрёв* through the ё
  accent merge after the review merges, so rounds 12-77 re-queued it; an explicit review line closes it.
- **Window tail**: lemmas entering the window after triage were unscreened (the 39k samples showed
  отравлить, песень). Screens of the tail (`screen2` past 33,000; `screen3`-`screen7` past 37,000/38,000,
  each followed by the cascade) found 2,235, 753, 280, 97, 75 and 20 suspects, all reviewed; the window is
  clean (no pending lemmas).

`lemmatiser-fixes.tsv`: 14,530 merge decisions, classified (inflected or misfiled 5,767; verb forms 2,377;
capitalised common words 1,481; participles 1,467; cut-off lemmas 1,374; adjective endings 1,211; missing ё
767; case 86).

## Place names and the final build (2026-12-03)

- **Learnable place names.** The trial build kept 1,051 `pending-names` places in the window, because Russian had no
  learnable-names list. Built Honeyeater `reference/learnable-names/ru.json` the es/de/ja way
  (`scripts/build_learnable_names.py`: CLDR 46.0.0 territories, GeoNames cities, first-level divisions and features,
  Wikidata features; target countries RU, BY, KZ, KG; 3,691 candidates), plus the 758 places the frequency list
  held (`list:` rows: Белоруссия, Петербург, Сибирь, Ленинград and other names a gazetteer misses). Two Sonnet
  reviewers and an Opus adjudicator per row (`names-review/`): 1,096 places learnable, 1,281 names with CLDR's
  language names. 123 oblique or cut place forms the reviewers named (Саратова, Ярославле, Египт) were merged into
  their nominative in `corpora/review/ru.tsv`. Questions to the developer: Honeyeater
  `reference/learnable-names/review/ru.questions.txt` (Russia's lesser-known republics, mid-tier US states, nine
  minor ones). `names_final` and `append_learnable_names` are now on.
- **Cascade rounds 33-38** reviewed the lemmas the names step pulled into the window.
- **Cutoff 40k** (developer, 2026-12-03, decision card). Final build at frequer `b7d2797`, Honeyeater reference
  `b7bddfe`: 40,353 entries (the top 40,000 plus 353 learnable names appended: 229 counted, 124 bare), 1,322 unit
  headwords (26 constructions), 64 homograph keys, 403.1M tokens; sha256 `ecd626a2…`. Loader dry run: 40,353
  ranked, 0 skipped.
- **Developer answers (2026-12-03)**: the same place guidance as the other languages (the less-known Russian
  republics stay ignored, mid-tier US states stay out) and mid-tier US cities not learnable (Атланта, Хьюстон,
  Даллас, Сиэтл and others set to ignore). Rebuilt: 40,351 entries (40,000 + 351 names), sha256 `9d799214…`, at
  Honeyeater reference `4f45296`.

## Second list, lemma release 1.25.0 (2026-12-24)

40,362 entries: the top 40,000 plus 362 learnable names (310 counted below the cut, 52 bare), counted in 418,744,667
tokens (HPLT v2.0 `rus_Cyrl` and the whole Tatoeba export), with 2,006 unit headwords (27 constructions) and 45
homograph keys. sha256 `740f4722…d1251d79`, frequer `94b02ac` (rebuilt 2026-12-25 after the last two checks below). `load_lemmas ru --dry-run`: 40,362 ranked, 0 skipped.
The count met the usual rule at 331.8M tokens (`convergence.md`); shards finished after that are in it too.

The rules files follow guide v3.90: dictionary-listed diminutives, люди / дети / родители, quality and person
participles, the learner forms and the personal pronouns' case forms keep their own lemma. Call 13 and the round-1
diminutive rule are narrowed accordingly.

A first count through release 1.15.0 was thrown away: its `paradigm` rule had replaced right lemmas the training text
never showed (*раствор* under *растворить*, *шина* under *шить*). 1.25.0 fixes that.

**The check** (`docs/JUNK-CHECK.md`). Two readers read every one of the top 40,000 (43,059 different entries in all,
with the ones that later left) and 7,704 removals. 4,677 lemmas went through two reviewers and an adjudicator. No entry
is pending. Of the lemmas an earlier review had dropped or merged, 126 are back.

| on the final list or off it | lemmas |
|---|---:|
| dropped | 4,885 |
| merged into another entry | 2,416 |
| places off the names list | 415 |

**What reading alone missed**, each found by a separate check:

- *Merges older than today's guide.* *тебя, собой, мной, нужен, согласен, прав, расположенный* were still folded into
  other words, and neither reader of the removals named them. Counting how often the committed labels give a removed
  lemma its own lemma found them: 105 lemmas questioned, 47 decisions changed.
- *One word listed twice* (*Пермь* and *пермь*, *причёска* and *прическа*): 131 pairs, by comparing entries without
  capitals, hyphens and ё. The spelling the lemmatiser writes most often stays, because a headword it seldom writes
  matches little text in the app, so *господь* and *демо-версия* stand where a dictionary prints *Господь* and
  *демоверсия*. Different words stay apart (*Курган* and *курган*, *небо* and *нёбо*).
- *Merges that pointed at each other* (*бустер* and *бустёр*): the later decision stands.
- *Places nobody had judged*: 152 went through the names review; 20 joined Honeyeater's list (*Питер, Средняя Азия,
  Каспий*). *Тыва* stays off with *Тува* (developer, 2026-12-03).
- *Invented homograph keys*: the lemmatiser sometimes copies a key onto an unrelated word (*полка#link* from
  *ссылка#link*, *лак#fist* from *кулак#fist*). Both readers passed six of them. Every key is now checked against the
  lemmatiser's `registry/ru.tsv`; 89 decisions cover the ones below the cut too.
- *Rules the reviewers never saw*: `rules-unflagged.md` pointed at the flagged file for shape and spelled numbers
  without saying them. Checking every number word and hyphenated word took off *два-три, три-четыре, пять-шесть*,
  *да-да* and *далеко-далеко*. The same look found 32 adjectives in a wrong or second ending (*исковый* → *исковой*,
  *военно-морский* → *военно-морской*) and 15 more double spellings (*флэшка* / *флешка*): 58 entries in all. The
  prompt now states both rules. *триллион* stays, as in the other languages.
- *РФ* is kept as written, like *США* and *КНР*; an earlier merge had put it under *Россия*.

**My own look:** 50 random entries from each band of 10,000 (200 in all): no junk. One count is inflated, *голь* by
forms of *голем*.

**What a merge does not fix.** The 2,416 merges cover 2.4M tokens (0.6 %). The app still gives those tokens the wrong
lemma, which is off the list, until the next release. `lemmatiser-fixes.tsv` lists them by count.

**Settled on precedent; the developer can overrule:** Спартак and Динамо kept as famous societies; Газпром-type state
corporations as in call 1 (Роснано kept); МКАД and other roads off; БК, ПО, ОС and other abbreviations of a phrase off.

- `removed.tsv`: every word taken off, with its count, where the count went and why. To put one back, set its line in
  `corpora/review/ru.tsv` to `keep` and build again.
