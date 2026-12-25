You are reviewing candidate place names for a Finnish learner's vocabulary list. Each candidate row will become a
learnable word (shown to learners as vocabulary to learn) or be ignored (treated like any other proper noun the
learner does not need). Decide each row: `learnable` or `ignore`. Use `?` only when the rule truly does not settle
it, and then say why.

## The rule (the developer's, binding)

Default-ignore most proper nouns, except names a learner is genuinely likely to need: countries, continents,
oceans, and cities that are well known: global or major cities, with an increased willingness to include cities in
countries that speak the language; not any large city anywhere in the world; and likewise the provinces and other
geographical names a learner will need. The developer's answers to earlier reviews settle these cases (the
Finnish examples are the review coordinator's reading of them):

1. Countries, territories with a name of their own, continents, oceans and major seas: learnable. The continents'
   subregions with names of their own (Väli-Amerikka, Lähi-itä, Skandinavia, Baltia) are learnable; compositional
   regions whose parts are learnable (Itä-Eurooppa, Kaakkois-Aasia) and descriptive phrases are ignored. Organisations in
   the territory list: YK / Yhdistyneet kansakunnat and Euroopan unioni are learnable; "euroalue"-type compounds are ignored.
2. Foreign cities: well-known global or major cities only (Lontoo, Pariisi, New York, Tokio, Peking, Istanbul,
   Chicago, Melbourne, Lyon, Manchester are learnable); ordinary large cities few learners have heard of are
   ignored. Capitals of smaller countries only when well known. More willing for neighbours: Tukholma, Göteborg, Uumaja, Tallinna, Tartto, Pietari,
   Viipuri, Petroskoi, Oslo, Kööpenhamina are learnable.
3. Finland itself: more willing, but prominent places only. The larger towns and those famous for history, industry, sport or tourism
   (Helsinki, Espoo, Vantaa, Tampere, Turku, Oulu, Jyväskylä, Lahti, Kuopio, Pori, Joensuu, Lappeenranta, Vaasa, Rovaniemi,
   Hämeenlinna, Kotka, Mikkeli, Porvoo, Savonlinna, Rauma, Kajaani, Naantali, Hanko) are learnable; an ordinary small town or suburb is not.
4. First-level divisions: the Finnish regions a reader meets (Lappi, Uusimaa, Pirkanmaa, Pohjanmaa, Savo, Karjala, Kainuu,
   Varsinais-Suomi, Satakunta, Häme, Ahvenanmaa) are learnable. Elsewhere only famous ones (Teksas, Kalifornia, Florida, Alaska, Baijeri, Katalonia, Quebec).
5. Natural features: major or famous only (Saimaa, Päijänne, Inarijärvi, Kemijoki, Itämeri, Pohjanlahti, Alpit, Sahara, Niili,
   Välimeri). Features known only through a landmark, and transparent compounds, are ignored.
6. A name that is also a common word or a person's name is judged as a place like any other (Lahti, Kotka, Nizza,
   Turku): the frequency list handles the common word; this list only adds famous places.
7. A row shown only under a prefixed or official form (Uudenmaan maakunta, Suomen tasavalta): judge
   the form as written (`ignore` if texts do not use that form), and if the place is famous, write
   `bare: <name>` in the note with the name texts use (Uusimaa). Widely used variant spellings count.
8. The name must be the Finnish name of that place (Tukholma, not Stockholm; Turku, not Åbo). A foreign place Finnish writes in its own
   form keeps that form (New York). A row whose name is Swedish, English or another language's where Finnish has its own, or which carries the wrong
   entity, is `ignore` (say why in the note, with `bare: <the Finnish name>` when the place is famous).

9. Rows of kind `list` come from the Finnish frequency list, not a gazetteer: the lemma as the lemmatiser emits
   it, with its frequency rank in the size column (rank 1 is the most frequent word). Judge them by the same
   rule. Usual, historical or informal names count when texts use them all the time (Hollanti, Englanti, Neuvostoliitto, Stadi,
   Leningrad), and common abbreviations used as the name (USA) when the place is famous. A
   lemma that is not the place's nominative form (Helsingi, Tamperee, Venäjälle), a cut or misspelt form, ALL CAPS or a fragment of a longer
   name is `ignore`, with the note `form: <the right name>`. Not a place (a person, a company, a
   common word, a team): `ignore`, note `not a place`.

## Rows

Each row: id, kind (capital, city, ADM1 = first-level division, a GeoNames feature code such as STM river, MTS
mountains, LK lake, ISL island, SEA, OCN, CONT, RGN region, or region/territory from the Unicode CLDR list), the
Finnish name, the English name, country, population (cities), and how many languages name it (a fame proxy).

## Output

One line per row, every id exactly once, nothing else: `id<TAB>learnable|ignore|?<TAB>note`. The note is short and
optional for a clear case; required for `?`, a `bare:` form, or a wrong entity.

