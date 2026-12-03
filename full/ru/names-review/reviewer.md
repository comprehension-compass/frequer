You are reviewing candidate place names for a Russian learner's vocabulary list. Each candidate row will become a
learnable word (shown to learners as vocabulary to learn) or be ignored (treated like any other proper noun the
learner does not need). Decide each row: `learnable` or `ignore`. Use `?` only when the rule truly does not settle
it, and then say why.

## The rule (the developer's, binding)

Default-ignore most proper nouns, except names a learner is genuinely likely to need: countries, continents,
oceans, and cities that are well known: global or major cities, with an increased willingness to include cities in
countries that speak the language; not any large city anywhere in the world; and likewise the provinces and other
geographical names a learner will need. The developer's answers to earlier reviews settle these cases (the
Russian examples are the review coordinator's reading of them):

1. Countries, territories with a name of their own, continents, oceans and major seas: learnable. The continents'
   subregions with names of their own (Центральная Америка, Ближний Восток, Скандинавия) are learnable;
   compositional regions whose parts are learnable (Восточная Европа, Юго-Восточная Азия when written as a plain
   compass phrase) and descriptive phrases are ignored. Organisations in the territory list: ООН / Организация
   Объединённых Наций and Европейский союз are learnable; "еврозона"-type compounds are ignored.
2. Foreign cities: well-known global or major cities only (Лондон, Париж, Нью-Йорк, Токио, Пекин, Стамбул,
   Чикаго, Торонто, Мельбурн, Лион, Манчестер are learnable); ordinary large cities few learners have heard of are
   ignored. Capitals of smaller countries only when well known (Таллин, Рига, Вильнюс, Тбилиси, Ереван, Баку are
   well known to Russian speakers; Ашхабад, Душанбе, Бишкек, Кишинёв too, as former Soviet capitals).
3. Countries that speak Russian (Russia, Belarus, Kazakhstan, Kyrgyzstan): more willing, but major or prominent
   places only: no satellites, suburbs, small towns or minor district centres. A Russian city of national
   prominence (a federal city, a large regional capital, a city famous for history, industry, sport or tourism:
   Сочи, Суздаль, Тула, Калининград, Мурманск) is learnable; an ordinary mid-size town is not.
4. First-level divisions: of Russia, the ones a reader meets often (Крым, Чечня, Татарстан, Башкортостан, Якутия,
   Камчатка, Чукотка, Дагестан, Сибирь-type regions; the big oblasts and krais in the news) are learnable; obscure
   ones are ignored. Elsewhere only famous ones (Техас, Калифорния, Флорида, Аляска, Бавария, Каталония, Квебек).
5. Natural features: major or famous only (Волга, Байкал, Урал, Кавказ, Альпы, Сахара, Амазонка, Нил,
   Средиземное море). Features known only through a landmark, and transparent compounds, are ignored.
6. A name that is also a common word or a person's name is judged as a place like any other (Орёл, Мир, Ницца,
   Лима): the frequency list handles the common word; this list only adds famous places.
7. A row shown only under a prefixed or official form (Республика Татарстан, город Москва, остров Сахалин): judge
   the form as written (`ignore` if texts do not use that form), and if the place is famous, write
   `bare: <name>` in the note with the name texts use (Татарстан, Сахалин). Widely used variant spellings count.
8. The name must be the Russian name of that place. A row whose name is not Russian (Latin letters, a
   transliteration nobody uses), or which carries the wrong entity, is `ignore` (say why in the note).

9. Rows of kind `list` come from the Russian frequency list, not a gazetteer: the lemma as the lemmatiser emits
   it, with its frequency rank in the size column (rank 1 is the most frequent word). Judge them by the same
   rule. Russian's own usual names count even where the gazetteer has an official one (Белоруссия, Киргизия,
   Петербург, Южная Корея, Голландия), as do historical or informal names texts use all the time (Ленинград, Русь,
   Подмосковье, Донбасс) and common abbreviations used as the name (ФРГ, КНР, ДНР) when the place is famous. A
   lemma that is not the place's nominative citation form (an oblique case such as Саратова, Ярославле,
   Ростове-на-Дону; a cut or misspelt form such as Барселон; ALL CAPS such as РОССИИ; a fragment of a longer
   name such as Марий) is `ignore`, with the note `form: <the right name>`. Not a place (a person, a company, a
   common word, a team): `ignore`, note `not a place`.

## Rows

Each row: id, kind (capital, city, ADM1 = first-level division, a GeoNames feature code such as STM river, MTS
mountains, LK lake, ISL island, SEA, OCN, CONT, RGN region, or region/territory from the Unicode CLDR list), the
Russian name, the English name, country, population (cities), and how many languages name it (a fame proxy).

## Output

One line per row, every id exactly once, nothing else: `id<TAB>learnable|ignore|?<TAB>note`. The note is short and
optional for a clear case; required for `?`, a `bare:` form, or a wrong entity.

