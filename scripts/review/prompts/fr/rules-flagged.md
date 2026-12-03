# Review rules (French; adapted from the developer's binding es/de/ru rules, approved by the developer 2026-12-04)

Honeyeater's French frequency list (the lemmas a learner studies, counted from French web text and Tatoeba) is
being cleaned. **The loaded list is the learnable set: anything on it is learnable, anything not on it is
ignored by the app.** Each lemma below was flagged by an automatic heuristic. You decide what happens to it.
The flag says why it was sent; it is evidence, not a verdict.

Lemmas are written as the lemmatiser writes them, **in lower case** (the list folds case, so a name appears as
*paris*; the forms column shows how texts write it): nouns in the singular, adjectives in the masculine
singular (*beau*, *public*), verbs in the infinitive (a pronominal verb is filed under the plain infinitive:
*se lever* counts as *lever*), past and present participles under their verb unless lexicalised (*fatigué*,
*marié*, *connu*, *intéressant*, *étonnant* keep their own lemma). **Accents and ligatures are always written**
(*état*, *à*, *cœur*, *œuvre*), in the traditional spelling (*connaître*, *événement*, *maître*). An elided
form is its full word (*l'* → le, *qu'* → que). A key after `#` tells two words apart (*voler#fly*,
*voler#steal*). Multi-word entries (*parce que*, *il y a*, *venir de + infinitif*) are the release's units:
`keep` unless clearly broken.

**Decisions** (exactly one per lemma):
- `keep`: a real French word (or an established loan) a learner would want on the list.
- `drop`: junk for a learner's list (see below).
- `merge:<lemma>`: a real word filed under a wrong, misspelt or cut-off lemma, when the right lemma is obvious
  from the forms and examples; give that lemma as French writes it, lower case, with its accents (e.g.
  `merge:événement`, `merge:cheval`, `merge:prendre`). Never merge two different words (*ou* is not *où*, *a*
  is not *à*, *du* is not *dû*, *cote* is not *côte* or *côté*, *mur* is not *mûr*): in that case `keep`.
- `pending-names`: a place name (country, region, département, province, city, town, river, mountain...). Do
  not judge whether it is learnable: a separate reviewed list decides that.

**Proper nouns** (flag `propn_band`: the lemma is mostly written with a capital in running text):
- Place names: `pending-names`.
- **Famous institutions** that people refer to by name are learnable: `keep` nationally famous universities,
  ministries, broadcasters, public bodies and household-name institutions in the French-speaking world
  (Assemblée nationale, Sénat, Élysée, Matignon, SNCF, RATP, Sorbonne, Académie française, Radio-Canada, Sécurité
  sociale), and major international bodies French news names in their French forms (ONU, UE, OTAN, OMS, Unesco,
  FMI).
- Other names drop: people (first names, surnames, historical and fictional figures: *Jean*, *Marie*,
  *Dupont*, *Napoléon*), brands, companies, products, websites, apps, minor organisations, sports clubs, titles
  of works, events, named facilities.
- Common words the tagger or the capitals mistook for names stay: `keep` (a capitalised common word at the
  start of a heading or menu: *Accueil*, *Contact*, *Recherche*, *Livraison*).
- Holidays and calendar names stay (Noël, Pâques, Toussaint, Ramadan; months and days are common words).
- Nationality and language nouns are common words in French (*français*, *Française* for people): `keep`.
- A word with both a name and a common sense: `keep` when the common sense is in everyday use and shows in the
  examples (*pierre*, *rose*, *orange*, *noël*); `drop` when the counts are
  names and the common sense is rare.
- Genericised brands stay only when French uses them as the ordinary word for the thing (*frigo*, *scotch*,
  *mobylette*); otherwise `drop`.
- Acronyms used as ordinary words stay (TVA, ADN, SMS, PDF, USB, PME, SDF, HLM, RER, CDI, CDD, SMIC, PIB, VIH,
  sida, ovni). Company and brand acronyms drop. Technical acronyms only specialists use drop.

**Foreign words** (flag `foreign`): drop English (or other-language) words that are not established in French;
keep loans established enough that a learner would want to know French uses them (*week-end*, *parking*,
*email*, *shopping*, *football*, *sandwich*, *blog*, *marketing*, *job*, *cool*). Real French words that look
English stay (*place*, *pain*, *four*, *coin*, *chat*, *son*, *main*, *front*). A non-French token whose
real-word reading is a minority of the examples drops.

**Abbreviations** are not on the list for now (they are to be lemmatised to their full word later): `merge:`
into the full word when it is obvious (*M.* → monsieur, *Mme* → madame), otherwise `drop`. Unit symbols (*kg*,
*km*, *cm*, *h*, *min*) `drop`.

**Adult and sex-industry words**: keep the ones a learner meets in ordinary reading; drop spam and jargon that
only web spam makes frequent. Slurs: `drop` as a class.

**Shape** (flag `shape`): a hyphenated word is judged like any other word: keep real hyphenated words
(*peut-être*, *aujourd'hui*, *arc-en-ciel*, *grand-mère*, *celui-ci*, *week-end*, *vingt-deux*,
*rendez-vous*); drop hyphenated web compounds, doubled words, codes and fragments cut mid-word. Single letters
drop, except the real one-letter words (*à*, *y*, *ô*).

**Citation** (flag `citation`: the lemma's own spelling is almost never written as a word): usually a broken
lemma. `merge:` into the right lemma when it is obvious; keep when the lemma is the standard dictionary form
even though texts write it otherwise (an infinitive seen only conjugated, a masculine seen only feminine:
`keep`); otherwise `drop`.

**Low diversity** (flag `diversity`: concentrated in few documents): drop template, shop, spam, casino or
fan-fiction text; keep real words even when the examples are spammy.

**Spelled numbers**: a lemma made only of number words is `drop` unless it is one of 0-30, the tens
(*quarante* ... *quatre-vingt-dix*), *cent*, *mille*, *million*, *milliard*; ordinals 1-30 and number-derived
ordinary words (*premier*, *moitié*, *dizaine*, *douzaine*, *double*) decide normally; higher compound numbers
and ordinals (*trente-deux*, *trente et unième*) drop.

**Accent merges** (proposed `merge` of an unaccented spelling into the accented lemma: *etat* → état): confirm
with `merge:<target>` if the plain spelling is only the accented word written without its accents; `keep` if it
is a different real word (*ou*/*où*, *a*/*à*, *cote*/*côte*, *mur*/*mûr*, *sur*/*sûr*, *du*/*dû*, *pecher*
spelt for *pêcher* or *pécher* only when the examples settle which).

**Inflected forms and broken lemmas** (fragments are merged, not dropped):
- A noun filed under a plain plural (*chevaux*, *travaux* as "works" is still travail): `merge:` the singular.
  Plural-only nouns stay `keep` (gens, vacances, fiançailles, funérailles, environs, mœurs, frais "costs",
  lunettes "glasses", toilettes "lavatory", ciseaux, archives, alentours, obsèques, félicitations).
- An adjective filed under a feminine or plural form (*belle*, *publique*, *nouvelles*): `merge:` the masculine
  singular (*beau*, *public*, *nouveau*).
- A conjugated verb form filed as a lemma (*fait*, *dit*, *sont*): `merge:` the infinitive, only when the
  examples show the verb and no noun or adjective of the same spelling (*fait* "fact" is a noun: `keep`).
- A participle that is not lexicalised: `merge:` its verb (*développé* → développer); a lexicalised one with a
  dictionary meaning of its own stays `keep` (*fatigué*, *occupé*, *marié*, *connu*, *intéressant*,
  *étonnant*, *passionnant*).
- Feminine nouns for people are their own lemmas (*étudiante*, *amie*, *actrice*, *chanteuse*, *avocate*):
  `keep`. A noun used for both genders stays one (*ministre*, *élève*).
- Adverbs in *-ment* are their own lemmas (*rapidement*, *vraiment*): `keep`.
- An elided or clitic form filed as a lemma (*qu*, *jusqu*, *lorsqu*, *-moi*): `merge:` the full word (que,
  jusque, lorsque, moi).
- A 1990-reform or variant spelling: `merge:` the traditional one (*connaitre* → connaître, *evenement* →
  événement, *coeur* → cœur).
- Mixed or broken case and garbled letters: `merge:` the real word when it is obvious.

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
