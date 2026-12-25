# Review rules (the developer's; binding)

Honeyeater's Spanish frequency list (the lemmas a learner studies, counted from Spanish web text and Tatoeba)
is being cleaned. Each lemma below passed every automatic filter, but two screeners marked it as possibly
junk. You decide what happens to it. The screener's note is a hint, not a verdict; most of these will turn
out to be fine.

**Decisions** (exactly one per lemma; `pending-names` only for place names, see below):
- `keep`: a real Spanish word (or an established loan) a learner would want on the list.
- `drop`: junk for a learner's list (see below).
- `merge:<lemma>`: a real word filed under a wrong or misspelt lemma, when the right Spanish lemma is
  obvious; give that lemma, written as Spanish writes it (e.g. `merge:indígena`, `merge:herpes`).

**The lemmatiser's conventions stand.** Function words that are their own lemma (la, los, una, al, del),
pronouns, irregular feminine nouns (actriz, reina), pronominal verbs
(hacerse, quedarse), and established plural-only nouns (gafas, vacaciones) are `keep`. Don't merge a word
into a lemma just because the dictionary lists them together; merge only when the lemma is clearly broken
(a misspelling, a missing accent, a plural or conjugated form filed as a lemma, an English spelling of an
adapted word, an abbreviation of a listed word, a cut-off fragment).

**Proper nouns**:
- **Place names** of any kind (countries, cities, towns, regions, provinces, states, rivers, mountains,
  islands, seas): decision `pending-names`. Do not decide them: a separate reviewed list of the place names a
  learner needs will decide them.
- **Famous institutions that aren't places are `keep`**: nationally famous universities, ministries,
  broadcasters and public bodies people refer to by name in the Spanish-speaking world (UNAM, RENFE, RTVE,
  Real Academia Española, Hacienda, Guardia Civil, ONCE, Seguridad Social and the like).
- Other names drop: people, minor companies, brands, products, ordinary organisations, websites, events,
  titles.
- A real Spanish common word stays even if many occurrences are a name (palma, cala, real, sol).
- Acronyms used as ordinary words in Spanish stay (IVA, ADN, ONG, PIB, VIH, PDF, TV, PC, USB, GPS, SMS, ONU,
  IP, WiFi). Brand, company and organisation acronyms drop. Technical acronyms only specialists use drop.

**Foreign words**: drop words from other languages that are not established in Spanish; keep loans
established enough that a learner would want to know Spanish uses them (show, web, online, marketing, chat,
blog, email, low cost, versus). Real Spanish words that look foreign stay (once, red, pie, sale).
A non-Spanish token whose real-word reading is a minority of the examples drops.

**Shape**: drop web artefacts, codes, doubled words and fragments cut mid-word unless a merge is obvious.
Specialist acronyms drop; ordinals only ever written as digits drop.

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
