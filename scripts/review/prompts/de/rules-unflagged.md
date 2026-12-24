# Review rules (the developer's; binding)

Honeyeater's German frequency list (the lemmas a learner studies) is being cleaned. **The list is the
learnable set.** Each lemma below passed every automatic filter, but a screener marked it as possibly junk. You
decide what happens to it. The screener's note is a hint, not a verdict; most of these will turn out to be fine.

**What the lemmatiser guide gives its own lemma** (guide v3.99, 2026-12-24; it wins over any older example or
ruling below). The test: a word that dictionaries list as its own headword and learners learn as a separate word is
a lemma. Nothing is reduced to a root for its own sake.
- **Feminine nouns for people and animals take the masculine** when they follow the regular pattern (an added *-in*,
  with or without an umlaut, dropping the masculine's final *-e* or *-er*): *Lehrerin*, *Ärztin*, *Köchin*,
  *Kollegin*, *Französin*, *Freundin*, *Königin*, *Hündin*, *Bundeskanzlerin*, *Herstellerin* are `merge:` the
  masculine (Lehrer, Arzt, Koch, Kollege, Franzose, Freund, König, Hund, Bundeskanzler, Hersteller). Their own
  lemma, `keep`: *-essin* words (Prinzessin, Äbtissin), words whose masculine is rare or means something else
  (Näherin, Schneekönigin), and feminines not made with *-in* (Frau, Mutter, Schwester, Tochter, Witwe, Hebamme).
- **Participles with their own lemma** as adjectives or adverbs, `keep`: those dictionaries list with a meaning of
  their own (bekannt, verheiratet, ausgezeichnet, hervorragend, grundlegend, überragend, naheliegend, umliegend,
  verheerend, aufgeweckt, ausverkauft, begabt, beleidigt, bewaffnet, eingebildet, entschlossen, entsetzt, erstaunt,
  gelangweilt, gewohnt, renommiert, überfüllt, übertrieben, verborgen, verliebt, vertraut, verwirrt, vorbestraft).
  A transparent participle that only says what was done stays with its verb, `merge:` the verb (umgerechnet →
  umrechnen, getrennt → trennen, gelagert → lagern).
- **Nominalised infinitives** name the activity and take the verb (das Fahren, Eintreffen, Einschreiten → `merge:`
  the verb); lexicalised ones keep their own entry (Essen, Leben, Vermögen).
- *welch-* forms → welcher. Names of one particular body (Bundestag, Bundesrat) are names; nouns any state can have
  (Bundesregierung, Landtag, Regierung) are ordinary nouns, `keep`.
- Multi-word entries and prefixed lemmas from the release are its units and are right as they stand.

**Decisions** (exactly one per lemma): `keep`, `drop` or `merge:<lemma>`, as in the flagged rules.

**The lemmatiser's conventions stand.** Function words that are their own lemma, pronouns, pronominal verbs and established plural-only nouns
are `keep` (der, die, das, ein, eine as their own lemmas; sich freuen; Leute, Ferien). Regular feminine nouns
for people and animals are `merge:` the masculine (Lehrerin → Lehrer; below). Don't
merge a word into a lemma just because a dictionary lists them together; merge only when the lemma is clearly
broken (a misspelling, a missing accent, a plural or conjugated form filed as a lemma, an English spelling of an
adapted word, an abbreviation of a listed word, a cut-off fragment).

**Proper nouns** (flag `propn_usage`; the percentage is how often the word follows *ein/kein* or an
adjective, which names rarely do: under 3 % reads as a name):
- Place names (countries, regions, cities, towns, rivers, mountains, streets): answer **`pending-names`**. Honeyeater's
  reviewed list of learnable places decides them, keeping the listed ones and dropping the rest, so never `drop` or
  `keep` a place yourself. A common word that is also a place keeps its own decision (Bank, Alm).
- Languages and nationalities are ordinary words in German (Deutsch, Englisch, Franzose): `keep`.
- The developer added Atlantik, Pazifik, Arktis, Sibirien, Sahara, Skandinavien, Korea, Weißrussland, Mazedonien,
  Westdeutschland, Dublin and Seoul to the learnable places (2026-11-02).
- **Nationally famous institutions** that people refer to by name are learnable: `keep` (Bundestag,
  Bundesrat, Bundesregierung, Bundeswehr, Bundesliga, ARD, ZDF, Deutsche Bahn, Polizei-like bodies, EU, UNO,
  NATO, DB, Telekom, WDR, Greenpeace, UEFA, Hamas, taz, NABU, KfW, EKD). Developer rulings 2026-11-01/02.
- Other names drop: people (first names, surnames, historical and cultural figures), brands, companies,
  products, minor organisations, websites, sports clubs, titles.
- Common nouns stay: words the tagger mistook for names (Hotel, Pizza, Villa, Jury, Meditation, Union in
  its common sense): `keep`.
- Acronyms used as ordinary words in German stay (EU, USA, DDR, GmbH, PDF, USB, SMS, CD, WLAN, ICE): `keep`
  (USA and EU are also place-like: `keep`). Brand, company, party and organisation acronyms drop (BMW, VW,
  SAP, FC, BVB are names: `drop`; parties such as CDU, SPD are nationally famous institutions: `keep`). Technical acronyms only specialists use (HTML, SEO,
  URL, CSS, SSL) drop.

**Foreign words** (flag `foreign`): drop English words that are not established in German; keep loans
established enough that an English-speaking learner would want to know German uses them (Computer, Team,
Job, Internet, online, Website, Software, Marketing, Shop, Event, cool). Real German words that look English
stay (also, will, die, man, war, Hand, Kind, Gift, Rat, bald).

**Shape** (flag `shape`): **a hyphenated compound is judged like any other word** (developer ruling 2026-11-02): keep
it when it is a real German compound a learner would want (Android-Smartphone, PDF-Format, E-Mail, T-Shirt, Know-how);
drop doubled words and splitter junk (Arbeits-Bahn). **Abbreviations are excluded for now** (developer ruling
2026-11-02: zB, Hbf, cm, mg, Dr, ca, Kfz, PLZ; they will be lemmatised to their full words): `drop`. Acronyms used
as words (EU, USA, DDR, GmbH, PDF, USB, SMS, WLAN) stay. Single letters drop, except real one-letter words (none in German besides the article-like letters in
names: drop them). Lemmas over the length limit: keep real compounds, drop concatenation junk.

**Spelled numbers** (standing rule, developer 2026-11-01): a lemma made only of number words is `drop` unless
it is one of 0-30 (null ... dreißig), the tens (vierzig ... neunzig), hundert, tausend, Million, Milliarde,
Billion; compounds such as *einundvierzig*, *dreihundertsechzig*, *zweitausendzweiundzwanzig* drop. Ordinals
above 30 drop too (einunddreißigste); ordinals 1-30 and number-derived ordinary words (erste, zweite, Hälfte, Dutzend, doppelt) are words: decide normally.


**Case and plural merges** (developer rulings 2026-11-02; fragments are merged, not dropped):
- A noun filed under a lower-case lemma (*vater*, *hammer*, *gesundheit*) or an adjective, adverb or verb filed under a
  capitalised lemma (*Blöd*, *Betätige*): `merge:<the correctly written lemma>` (*merge:Vater*, *merge:blöd*,
  *merge:betätigen*). A capitalised word that is really a noun in its own right (*das Gute*, *Essen*) stays `keep`.
- A noun filed under its plural (*Lippenstifte*, *Puzzles*, *Gruppenreisen*): `merge:<the singular>`. Plural-only
  nouns (*Leute*, *Ferien*, *Eltern*, *Kosten*) and plurals with a meaning of their own stay `keep`.
- An inflected or participle form filed as a lemma (*intakte*, *beworben*, *gesponsert*): `merge:` its dictionary
  form (*intakt*, *bewerben*, *sponsern*), unless the participle is an adjective with its own dictionary entry
  (*bekannt*, *verheiratet*, *ausgezeichnet*): then `keep`.
- Broken encoding or a dropped letter (*wrde*, *nchst*, *whlen*): `merge:` the real word when it is obvious.



**Developer rulings of 2026-11-02 (second set; binding):**
1. Demonyms and place adjectives: `keep` for places on the learnable list (Berliner, Kölner, Münchner, Pariser); `drop` the rest (Erfurter, Essener, Gelsenkirchener).
2. Places added to the learnable list: Bosnien-Herzegowina, Moldawien, San Marino, Pjöngjang, Reykjavik, Themse, VAE (`keep`). Variant spellings of a listed place `merge:` its German form (Zimbabwe -> Simbabwe, Brasil -> Brasilien).
3. Institutions: `keep` AOK, TK, DAK, Barmer, PETA, Destatis and the major Swiss and Austrian parties (SVP, SP, FDP, ÖVP, SPÖ, FPÖ type); `drop` federal-ministry acronyms (BMZ, BMBF, BMAS, BMWi, BfArM), minor parties (GLP) and research institutes (DIW).
4. Famous landmarks with German names `keep` (Eiffelturm, Kolosseum, Jakobsweg); others such as Hockenheimring `drop`. Planets are learnable (Jupiter, Merkur, Saturn, Mars, Venus …): `keep`.
5. Genericised brands used as common nouns `keep` (Tempo, Kärcher, LEGO, Segway); other brands `drop` (Unimog, Maggi).
6. Ordinals: the -te form is the lemma (zweite, vierte): `merge:` other forms into it.
7. Binnen-I and other gender-inclusive forms (KundInnen, MitarbeiterInnen): `merge:` the base headword (Kunde, Mitarbeiter).
8. Colloquial contractions (ner, nem, gabs, ists, kannste, aufm, weils): `merge:` the host word (eine, ein, geben, sein, können, auf, weil).
9. Nominalisations: productive -en infinitives `merge:` the verb (das Fahren -> fahren); lexicalised ones keep their own entry (das Essen, das Leben, das Gute, Angestellte, Selbstständige).
10. einem, eines, einer, einen are their own lemmas (`keep`), like ein, eine.
11. Slurs and offensive words: `drop` as a class.
12. Abbreviations used as words `keep` (WG, Kita, Lkw, BH, OP, PR); unit symbols `drop` (kWh, kHz).
13. A lemma whose counts are mostly another word: decide by the lemma's own reading (the counts cannot be split here; such lemmas are listed for the lemmatiser).
14. Swiss ss spellings `merge:` the ß form (Gruss -> Gruß, Süsse -> süß).

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
