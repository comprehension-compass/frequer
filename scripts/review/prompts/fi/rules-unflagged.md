# Review rules (Finnish, words no rule flagged; adapted from the developer's binding es/de/ru rules, 2026-12-24)

Honeyeater's Finnish frequency list (the lemmas a learner studies) is being cleaned. **The list is the
learnable set.** Each lemma below passed every automatic filter or an earlier review, but a reader marked it as possibly junk. You
decide what happens to it. The reader's note is a hint, not a verdict; most of these will turn out to be fine.

**Decisions** (exactly one per lemma): `keep`; `drop`; `merge:<lemma>` (the right lemma, as Finnish writes it); or
`pending-names` (a place name, which a separate reviewed list decides).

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

**The lemmatiser's conventions stand.** Don't merge a word into another just because a dictionary lists them together
or because one is built from the other (*opettajuus* is not *opettaja*, *naurahtaa* is not *nauraa*). Merge only when the lemma is
clearly broken: a case, plural or possessive form, a conjugated form, a wrong stem (*käde* → käsi), a misspelling, missing dots (*paiva* →
päivä), a cut-off piece, or a wrongly capitalised common word.

**Names**: place names `pending-names`; nationally famous institutions, household-name companies, parliamentary parties, major national media,
planets, deities, scriptures and holidays `keep`; people, other companies, brands, products, websites, clubs and titles `drop`.
**Foreign words**: English or Swedish words that are not established in Finnish `drop`; established loans `keep`.
**Abbreviations**: everyday acronyms used as words `keep` (EU, alv, tv, bkt); others merge into an obvious full word or `drop`; unit symbols `drop`.
**Colloquial forms** of a standard word merge into it (mä → minä, sit → sitten); colloquial words with no standard twin `keep` (leffa, fiilis).
**Spelled numbers** other than 0-30, tens, sata, tuhat, miljoona, miljardi, biljoona `drop`.
**Slurs, codes, spam and template text** `drop`. Everyday swear words `keep`.
A rare but real word or compound `keep`.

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
