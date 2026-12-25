# Review rules (the developer's; binding)

Honeyeater's Spanish frequency list (the top 40,000 lemmas a learner studies, counted from Spanish web text
and Tatoeba) is being cleaned. Each lemma below was flagged by an automatic heuristic. You decide what
happens to it. The flag says why it was sent; it is evidence, not a verdict.

**Decisions** (exactly one per lemma; `pending-names` only for place names, see below):
- `keep`: a real Spanish word (or an established loan) a learner would want on the list.
- `drop`: junk for a learner's list (see below).
- `merge:<lemma>`: a real word filed under a wrong or misspelt lemma, when the right Spanish lemma is
  obvious; give that lemma, written as Spanish writes it (e.g. `merge:indígena`, `merge:herpes`).

**Proper nouns** (flag `propn_band`):
- **Place names** of any kind (cities, towns, regions, provinces, states, rivers, mountains, islands, seas):
  decision `pending-names`. Do not decide them: a separate reviewed list of the place names a learner needs
  (countries, continents, oceans, well-known cities, major regions) will decide them.
- Famous institutions stay (ruling 5 below). Other names drop: people, brands, companies, products, minor organisations, websites, events, titles.
- Common nouns stay: words the tagger mistook for names (kayak, rock, zoo, máster, hostel, safari, palma,
  cala, bingo, jaguar, margarita): `keep`.
- Acronyms: acronyms used as ordinary words in Spanish stay (IVA, ADN, ONG, PIB, VIH, PDF, TV, PC, USB, GPS,
  SMS, ONU): `keep`. Brand, company and organisation acronyms drop (HP, LG, IBM, BBC, FBI, DHL).
  Technical acronyms only specialists use (dll, ssl, xml, rgpd) drop: a learner would not study them.

**Foreign words** (flag `foreign`): drop English words that are not established in Spanish; keep loans
established enough that an English-speaking learner would want to know Spanish uses them (show, web, online,
marketing, chat, blog, email, low cost). Real Spanish words that look English stay (once, red, pie, sale).

**Shape** (flag `shape`): drop hyphenated web compounds (calidad-precio, salón-comedor), doubled words
(señorseñor) and fragments cut mid-word (jugabl). Keep established hyphenated words or loans (wi-fi, e-mail)
if a learner would study them.

**Citation** (flag `citation`, the lemma's spelling is never written as a word): usually a broken lemma.
`merge:` into the right lemma when it is obvious; otherwise `drop`.

**Low diversity** (flag `diversity`, concentrated in few documents): drop template or brand text; keep
real words.

**Spelled numbers** (developer 2026-11-01): a lemma made only of number words is `drop` unless it is one of 0-30, the
tens (*cuarenta* ... *noventa*), *cien*, *ciento*, the hundreds (*doscientos* ... *novecientos*), *mil*, *millón*,
*millardo* or *billón*. Ordinals 1-30 and ordinary words made from numbers (*mitad*, *doble*, *docena*, *quincena*,
*millar*, *enésimo*) decide normally. Higher compound numbers and ordinals (*treinta y dos*, *cuadragésimo*,
*centésimo*, *milésimo*) drop.

**Rulings of 2026-11 and 2026-12-24** (the developer's; the lemmatiser guide v3.92 wins over an older decision):
1. **Feminine nouns for people and animals**: a regular one goes to the masculine (*alumna* → *alumno*, *profesora* →
   *profesor*, *presidenta* → *presidente*, *hermana* → *hermano*, *gata* → *gato*): `merge:` it. One a learner has to
   learn separately is its own entry: *actriz, alcaldesa, reina, princesa, madre, señorita, monja, bruja, azafata,
   prostituta*, and a feminine that is not a person (*constructora* the company, *calculadora, física, política*).
2. **Do not reduce a word to its root.** A word dictionaries list as its own headword and learners learn separately
   keeps its entry: lexicalised participles used as adjectives (*casado, herido, cansado, complicado, conocido,
   embrujado*), *-mente* adverbs, place adjectives (*estadounidense*), nouns from verbs. A participle that only says
   what was done to something (*presidido, firmado*) merges into its verb.
3. **Superlatives and diminutives**: a regular *-ísimo* or diminutive merges into its base (*buenísimo* → *bueno*,
   *casita* → *casa*); one with a meaning of its own stays (*pésimo, máximo, excelentísimo, bocadillo, mercadillo*).
4. **Verb with a clitic**: into the pronominal verb where that is a common verb of its own (*reconciliarse*), otherwise
   the plain verb (*llamarnos* → *llamar*).
5. **Bodies**: famous international bodies and national bodies that are household names in a Spanish-speaking country
   stay (*OTAN, OEA, UNAM, ETECSA*); single hospitals, city transit systems and minor bodies drop.
6. **Loans, drugs, organisms, brands**: the spelling people write stays (*forint*); a variant spelling merges into the
   standard one (*iodo* → *yodo*). Common generic drugs and adapted organism names stay (*paracetamol, clamidia*);
   specialist drugs and raw Latin taxa drop. A brand used as a common noun stays under its adapted spelling (*clínex*).
7. **A common word mostly used as a name** stays when its real reading is about a third or more of the uses.
8. **Unit entries** (several words: *por supuesto, darse cuenta de algo*), patterns with *…* or *+ infinitivo*, and keyed
   words (*real#royal*) come from the lemmatiser: `keep` unless clearly broken (template text, English, a phrase
   that is no unit, or its parts read wrongly).
9. **A merge takes the word off the list**, because every form counted under it moves. So a real dictionary word that
   learners meet in its own right stays, even when most of its counted forms belong to a neighbour the lemmatiser
   confuses it with: *asar* (forms mostly *asa*), *duchar* (*ducha*), *posar* (*posada*), *rizar* (*rizado*), *jubilar*
   (*jubilado*). The app files those forms the same way, so the verb is where the learner finds them. Merge such a word
   only when it hardly exists on its own (*microfiber*, *clorurar*, *espinar* for *espino*). Note the misfiled forms in
   the reason.

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
