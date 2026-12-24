# Review rules: which place names are learnable (the developer's; binding)

Each lemma below was found in Spanish web text and set aside as a possible place name. Decide whether a learner
of Spanish should have it on their word list. The rule (Honeyeater doc 06 §Ignore-by-default lemmas): leave out
most place names, but keep the ones a learner is genuinely likely to need.

**Decisions** (exactly one per lemma):
- `keep`: learnable, that is one of
  - a country, a continent or a continental subregion with a name of its own (Gales, Bangladesh, América Latina),
    an ocean, a well-known sea, a famous historic country or region (Persia, Constantinopla);
  - a globally known or major foreign city whose Spanish name DIFFERS from the English one (Burdeos, El Cairo);
    an accent makes it a different spelling (París);
  - a major or prominent city, a province or region, or a famous natural feature or landmark of a
    Spanish-speaking country (Vizcaya, el Duero, la Patagonia), whatever its English name;
  - a famous foreign region, river, mountain range or island whose Spanish name differs from the English one
    (Borgoña, Sajonia, Alsacia).
- `merge:<lemma>`: another spelling, a cut-off or misspelled form, or a longer or shorter official form of a place
  that is learnable under its usual Spanish name (qatar → merge:catar, rumania → merge:rumanía). Write the target in
  lower case. When the place itself is not learnable, use `drop`, not a merge.
- `drop`: everything else. In particular: a foreign city, region or feature spelled the same as in English (Hanoi,
  Chicago, Volga, Boulder); towns, resorts, suburbs, satellites, districts, neighbourhoods, streets, hotels;
  minor cities and features even in Spanish-speaking countries; compositional phrases whose parts are learnable
  (norte de áfrica, costa este); names that are mainly a person's, a company's or a club's; fragments of a longer
  name with no use of their own; foreign-language names of a place that Spanish calls otherwise and nobody would
  merge.

**A name that is also a common word** is judged as a place like any other. If the lemma is not mainly a place
at all but a common Spanish word a learner would want (its capitalised use comes from titles or names), also use
`keep` and begin the reason with `COMMON WORD:`.
Judge from what you know of the place; frequency is weak evidence because the corpus is full of hotel pages.
