# Review rules (Finnish; adapted from the developer's binding es/de/ru rules, 2026-12-24)

Honeyeater's Finnish frequency list (the lemmas a learner studies, counted from Finnish web text and Tatoeba) is
being cleaned. **The loaded list is the learnable set: anything on it is learnable, anything not on it is ignored
by the app.** Each lemma below was flagged by an automatic heuristic. You decide what happens to it. The flag says
why it was sent; it is evidence, not a verdict.

Lemmas are written as the lemmatiser writes them: nouns, adjectives, pronouns and numerals in the nominative
singular, verbs in the first infinitive (tehdä), with case endings, possessive endings (-ni, -si, -nsa, -mme, -nne) and
clitics (-kin, -kaan, -ko, -han, -pa) taken off. Proper nouns keep their capital; common words are lower case. A key after
`#` tells two words apart (tavata#meet). Multi-word entries (`olla pakko`, `saada + infinitiivi`) are the
release's units: `keep` unless clearly broken.

**What the lemmatiser guide gives its own lemma** (guide v3.99 §13, 2026-12-24; it wins over any older example or
decision). The test: a word that dictionaries list as its own headword and learners learn as a separate word is a
lemma. Nothing is reduced to a root. So these are right as they stand, `keep`:
- **Compound words**, however transparent, when Finnish really uses them (työpaikka, jalkapallo, kirjastokortti,
  hyvinvointivaltio), and words built with an ending (ystävyys, kirjasto, opettaja, suomalainen, työtön, nopeasti,
  tutkimus).
- **Verbs with their own ending**: puhua, puhella, puhuttaa, istahtaa and muuttua/muuttaa are all separate verbs.
- **Nouns in -minen only when they have a sense of their own**: tapaaminen "appointment", syöminen "food", juominen "drink",
  kuuleminen "hearing", osaaminen "know-how", asuminen "housing". Any other is the verb: `merge:` it (tekeminen → tehdä,
  laulaminen → laulaa, vuokraaminen → vuokrata). Inside a compound it stays (vuoroasuminen).
- **Participles that name a quality or a person**: kiinnostava, väsynyt, tunnettu, luotettava, suosittu, johtava,
  kestävä, seuraava, sopiva, riittävä, merkittävä, huomattava, yllättävä, toimiva, vaativa, suljettu, sallittu, kielletty,
  kokenut, huolestunut, kuollut, syytetty, epäilty, tehtävä. A participle that only says what was done merges into its
  verb (tehty → tehdä, käytettävä → käyttää, olleet → olla).
- **Fixed adverb and postposition forms** dictionaries list: kotona, kotiin, kotoa, ulkona, ulos, mukana, lopulta, aikana,
  jälkeen, mielestä, takia, käynnissä, kunnossa, voimassa, raskaana, vahingossa, liikkeellä, esillä, saataville, samalla, oikealle, ilmaiseksi,
  yhteydessä, perusteella. (*menossa, tulossa* are the nouns meno, tulo.)
- **Every personal, demonstrative and question pronoun** in its basic form. *en, et, ei, emme, ette, eivät* are all ei;
  the command *älä, älkää* is älä.
- **A word with a possessive ending or an add-on counts as its base word**: *oppaamme* → opas, *käytössänne* → käytössä,
  *mietitkö* → miettiä, *minäkin* → minä. Words with a meaning of their own keep the ending: kuitenkin, ainakin, tietenkin,
  jokin, kukaan, myöskään, yhteensä, yleensä, puolestaan, kokonaan, oikeastaan, enintään, huolissaan, keskenään.
- **Comparatives and superlatives** merge into the basic adjective or adverb (suurin → suuri, useampi and useimmat →
  usea, nopeammin → nopeasti, useammin → usein), except parempi, paras, enemmän, eniten, vähemmän, vähiten, paremmin, parhaiten,
  myöhemmin, aikaisemmin, aiemmin, mieluummin, mieluiten, pikemmin, viimeistään, ensimmäinen, viimeinen and forms with a meaning of their own.
- **Plural-only words** and plurals with their own meaning: housut, sakset, häät, hautajaiset, kasvot, varat, työolot, olympialaiset,
  aivot, markkinat, vaalit, tiedot stays under tieto.

**Decisions** (exactly one per lemma):
- `keep`: a real Finnish word (or an established loan) a learner would want on the list.
- `drop`: junk for a learner's list (see below).
- `merge:<lemma>`: a real word filed under a wrong, misspelt, inflected or cut-off lemma, when the right lemma is
  obvious; give that lemma as Finnish writes it, lower case unless it is a proper noun (e.g. `merge:talo` for *taloo*,
  `merge:käyttää`). Never merge two different words (*tuli* "fire" is not *tulla*; *sää* is not *sinä* unless the
  examples say so): in that case `keep`.
- `pending-names`: a place name (country, region, city, town, river, lake, island...). Do not judge whether it is
  learnable: a separate reviewed list decides that.

**Proper nouns** (flag `propn_band`: the release tagged the lemma PROPN):
- Place names: `pending-names`.
- **Nationally famous institutions** that people refer to by name are learnable: `keep` (Kela, Yle, Eduskunta,
  Verohallinto, Poliisi, EU, YK, Nato, Suomen Pankki, Helsingin yliopisto, THL, Alko, VR, Posti).
- Other names drop: people (first names, surnames, historical and fictional figures: Tom, Mari, Virtanen), brands,
  companies, products, websites, apps, minor organisations, sports clubs, titles of works.
- Common words the tagger mistook for names (a capitalised common noun at the start of a heading): `merge:` the lower-case
  lemma. If the capitalised lemma is only the common word capitalised, always merge it.
- Holidays keep, in lower case as Finnish writes them (joulu, juhannus, pääsiäinen, vappu). Planets, deities and scriptures
  keep (Mars, Jumala, Jeesus, Allah, Raamattu, Koraani).
- Household-name companies and state companies people refer to by name `keep` (Nokia, Finnair, VR, Alko, Posti, Veikkaus); other companies,
  brands and web services `drop` (Facebook, Google, Samsung).
- Parliamentary parties and the major national media `keep` (Kokoomus, Keskusta, SDP, Vihreät, Perussuomalaiset; Yle, Helsingin Sanomat, MTV);
  minor ones `drop`.
- Acronyms used as ordinary words `keep` (EU, alv, bkt, tv, pk-yritys, dna, CD, PDF); company, brand and specialist acronyms `drop`.
- A word with both a name and a common sense (Toivo/toivo, Onni/onni, Lahti/lahti): judge the lemma as written. A capitalised
  one that is a first name drops; one that is a place is `pending-names`.

**Foreign words**: `drop` English and Swedish words that are not established in Finnish (the, and, business, home, och); `keep` established
loans, in the way Finnish writes them (blogi, treenata, brändi, show, design, online, live only if the examples are Finnish sentences).

**Colloquial and dialect forms**: a spoken spelling of an ordinary word (*mä, sä, oon, kans, sit, tää, noi*) `merge:` the standard word when it is
obvious (minä, sinä, olla, kanssa, sitten, tämä, nuo → tuo). Colloquial words with no standard twin `keep` (kännykkä, leffa,
fiilis, kiva, tyyppi, duuni). Older spellings merge into today's word (*tahi* → tai, *kaikki* stays).

**Abbreviations**: `merge:` into the full word when it is obvious (*esim* → esimerkiksi, *mm* → muun muassa, *n* → noin), otherwise `drop`. Unit symbols (kg, km, cm, kpl, eur) `drop`.

**Adult and sex-industry words**: keep the ones a learner meets in ordinary reading (seksi, porno); drop spam and jargon that only web
spam makes frequent. Slurs `drop` as a class; everyday swear words (vittu, perkele, paska) `keep`.

**Shape** (flag `shape`): a hyphenated word is judged like any other word: `keep` real hyphenated words (linja-auto, tv-sarja, pk-yritys,
Pohjois-Amerikka as a place); `drop` doubled words, codes and splitter junk. A piece left by a hyphen or a coordination (*työ-*, *-palvelu*)
merges into the word when it is one. Single letters `drop`.

**Citation** (flag `citation`: the lemma's own spelling is almost never written as a word): usually a broken lemma, but a real one can be rare in
its basic form. `keep` when dictionaries list exactly that form; `merge:` when the right lemma is obvious (*käyttäjö* → käyttäjä); otherwise `drop`.

**Low diversity** (flag `diversity`: concentrated in few documents): `drop` template, shop, spam or casino text; `keep` real words even when the
examples are spammy.

**Spelled numbers**: a lemma made only of number words is `drop` unless it is one of 0-30, the tens, sata, tuhat, miljoona, miljardi, biljoona;
ordinals 1-30 and number-derived ordinary words (puoli, kaksikko, kymmenkunta, kolmasosa) decide normally.

**Inflected forms and broken lemmas** (fragments are merged, not dropped):
- A noun, adjective or pronoun filed under a case, plural or possessive form (*talossa, lapsien, kotimaamme*): `merge:` the nominative singular.
- A wrong stem, where consonant gradation or the stem vowel was undone wrongly (*kaduu* → katu, *käde* → käsi, *vesii* → vesi, *lammpu* → lamppu): `merge:` the
  right word.
- A conjugated, passive or infinitive form filed as a lemma (*tehdään, sanoisi, lukemassa*): `merge:` the verb or, for the listed fixed forms, the adverb.
- A compound whose last part is still inflected or wrong (*työpaikko* → työpaikka): `merge:` it.
- Vowel harmony mistakes (*päivakoti* → päiväkoti) and missing dots (*tyo* → työ, *paiva* → päivä): `merge:`.
- Garbled letters or a cut-off piece: `merge:` the real word when it is obvious, otherwise `drop`.

A rare but real compound `keep`: how rare it is decides only when a learner meets it. A compound that exists only in one
site's text, or whose parts make no sense together, `drop`.

**Settled after round 1** (2026-12-24):
- Broken or inflected place names (*Hervantaa, Antaly, Uudenkaupunki*) `merge:` the correct name; the list of places then decides it. A piece of a longer place
  name (*Francisco, Sao, Myers*) `drop`. Airports and street names `drop`. A place that is also an attraction (*Särkänniemi*) `pending-names`.
- One card per word whatever its capitals. Acronyms Finnish uses as everyday words are lower case, alone and in compounds: tv, wc, cd, dvd, pc, dna, alv, cv, dj, led,
  hiv, wlan, wifi (tv-sarja, cd-levy, led-valo); others keep capitals: EU, USB, PDF, HD, SIM, NHL, names of institutions (THL, STUK). `merge:` a second spelling into that one.
- An institution's name has its capital (Maahanmuuttovirasto, Kela, Säteilyturvakeskus): a lower-case twin merges into it.
- Unions, professional associations and authorities known nationally `keep` (Lääkäriliitto, SAK, HSL); regional bodies `drop`. The best-known leagues `keep` (SM-liiga,
  Veikkausliiga, NHL); clubs, events and TV formats `drop`. Major biblical figures `drop` as people, except Jeesus.
- A capitalised word that is both a name and a common word: the written forms outrank examples marked "same spelling, not checked".
- A compound of a brand and a common noun (*Android-laite, Facebook-sivu*) `keep` when it is an everyday compound. Month ranges (*tammi-maaliskuu*) `drop`.
- A broken form that mixes two words merges into the more frequent one.

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
