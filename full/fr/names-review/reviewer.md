You are reviewing candidate place names for a French learner's vocabulary list. Each candidate row will become a
learnable word (shown to learners as vocabulary to learn) or be ignored (treated like any other proper noun the
learner does not need). Decide each row: `learnable` or `ignore`. Use `?` only when the rule truly does not settle
it, and then say why.

## The rule (the developer's, binding)

Default-ignore most proper nouns, except names a learner is genuinely likely to need: countries, continents,
oceans, and cities that are well known: generally global or major cities with a different name in French than in
English, with an increased willingness to include cities in countries that speak the language; not any large city
anywhere in the world; and likewise the provinces and other geographical names a learner will need. The
developer's answers to earlier reviews (Spanish, German, Japanese, Russian) settle these cases (the French
examples are the review coordinator's reading of them):

1. Countries, territories with a name of their own, continents, oceans and major seas: learnable. The continents'
   subregions with names of their own (Amérique centrale, Proche-Orient, Moyen-Orient, Maghreb, Scandinavie) are
   learnable; compositional regions whose parts are learnable (Europe de l'Est, Asie du Sud-Est when written as a
   plain compass phrase) and descriptive phrases are ignored. Organisations in the territory list: ONU / Nations
   unies and Union européenne are learnable; "zone euro"-type compounds are ignored.
2. Foreign cities: well-known global or major cities only. A foreign city or feature **spelled the same as in
   English** is ignored (Chicago, Toronto, Munich, Prague, New York, Dalian); a French spelling, an accent
   included, is a different name (Londres, Pékin, Moscou, Séville, Varsovie). Ordinary large cities few learners
   have heard of are ignored. US cities: the global tier only (La Nouvelle-Orléans yes, Philadelphie no).
   Capitals of smaller countries only when well known (Bucarest, Copenhague, Le Caire, Alger yes; a little-known
   capital no).
3. Countries that speak French (France, Belgium, Switzerland, Luxembourg, Monaco, Canada, and the francophone
   countries of Africa, the Caribbean and the Indian Ocean on the sheet): more willing, but major or prominent
   places only: no satellites, suburbs, small towns or minor district centres. A city of national prominence (a
   capital, a large regional capital, a city famous for history, industry, sport or tourism: Lyon, Marseille,
   Bordeaux, Strasbourg, Lille, Nice, Avignon, Chamonix, Liège, Genève, Lausanne, Québec, Montréal, Dakar, Abidjan,
   Kinshasa) is learnable even where the spelling matches English; an ordinary mid-size town is not.
4. First-level divisions: of the French-speaking countries, the ones a reader meets often (the French regions:
   Bretagne, Normandie, Occitanie, Île-de-France, Provence-Alpes-Côte d'Azur, Hauts-de-France; the overseas
   regions Guadeloupe, Martinique, Guyane, La Réunion, Mayotte; Belgium's Wallonie, Flandre, Bruxelles; the
   well-known Swiss cantons Genève, Vaud, Valais, Berne, Zurich, Tessin; Canada's Québec, Ontario,
   Colombie-Britannique, Nouveau-Brunswick, Nouvelle-Écosse) are learnable; obscure ones are ignored.
   Elsewhere only famous ones with a French name (Californie, Floride, Bavière,
   Catalogne, Andalousie, Sicile); mid-tier US states and divisions are ignored.
5. Natural features: major or famous only (Alpes, Pyrénées, Massif central, Rhin, Seine, Loire, Rhône, Léman,
   Méditerranée, Manche, Sahara, Nil, Amazone). Features known only through a
   landmark, and transparent compounds, are ignored.
6. A name that is also a common word or a person's name is judged as a place like any other (Nice, Tours, Orange,
   Lima, Granada): the frequency list handles the common word; this list only adds famous places.
7. A row shown only under a prefixed or official form (Oblast d'Odessa, République du Congo, île de la Réunion,
   Région de Bruxelles-Capitale): judge the form as written (`ignore` if texts do not use that form), and if the
   place is famous, write `bare: <name>` in the note with the name texts use (Odessa, Bruxelles). Widely used
   variant spellings count.
8. The name must be the French name of that place. A row whose name is not French (a transliteration nobody uses
   in French, a local-language name), or which carries the wrong entity, is `ignore` (say why in the note).
9. Rows of kind `list` come from the French frequency list, not a gazetteer: the lemma as the lemmatiser emits it,
   in its most frequent capitalised spelling (the list folds case), with its frequency rank in the size column
   (rank 1 is the most frequent word). Judge them by the same rule. French's own usual names
   count even where the gazetteer has an official one (Hollande, Angleterre, Grande-Bretagne, Corée du Sud), as do
   historical or informal names texts use all the time (Gaule, Indochine, Hexagone in its place sense) and common
   abbreviations used as the name (RDC, USA) when the place is famous. A lemma that is not the place's citation
   form (a cut or misspelt form, a fragment of a longer name such as `sables-d'olon`) is `ignore`, with the note
   `form: <the right name>`. Not a place (a person, a company, a common word, a team): `ignore`, note
   `not a place`.

## Rows

Each row: id, kind (capital, city, ADM1 = first-level division, a GeoNames feature code such as STM river, MTS
mountains, LK lake, ISL island, SEA, OCN, CONT, RGN region, or region/territory from the Unicode CLDR list, or
list), the French name, the English name, country, population (cities; the rank for list rows), and how many
languages name it (a fame proxy).

## Output

One line per row, every id exactly once, nothing else: `id<TAB>learnable|ignore|?<TAB>note`. The note is short and
optional for a clear case; required for `?`, a `bare:` form, or a wrong entity.
