# Review rules (Finnish, words no rule flagged; adapted from the developer's binding es/de/ru rules, 2026-12-24)

Honeyeater's Finnish frequency list (the lemmas a learner studies) is being cleaned. **The list is the
learnable set.** Each lemma below passed every automatic filter or an earlier review, but a reader marked it as possibly junk. You
decide what happens to it. The reader's note is a hint, not a verdict; most of these will turn out to be fine.

**Decisions** (exactly one per lemma): `keep`; `drop`; `merge:<lemma>` (the right lemma, as Finnish writes it); or
`pending-names` (a place name, which a separate reviewed list decides).

**What the lemmatiser guide gives its own lemma** (guide v3.94 §13, 2026-12-24; it wins over any older example or
decision). The test: a word that dictionaries list as its own headword and learners learn as a separate word is a
lemma. Nothing is reduced to a root. So these are right as they stand, `keep`:
- **Compound words**, however transparent, when Finnish really uses them (työpaikka, jalkapallo, kirjastokortti,
  hyvinvointivaltio), and words built with an ending (ystävyys, kirjasto, opettaja, suomalainen, työtön, nopeasti,
  tutkimus, laulaminen where it is a noun such as osaaminen, asuminen).
- **Verbs with their own ending**: puhua, puhella, puhuttaa, istahtaa and muuttua/muuttaa are all separate verbs.
- **Participles that name a quality or a person**: kiinnostava, väsynyt, tunnettu, luotettava, suosittu, johtava,
  kestävä, seuraava, viimeinen, kuollut, syytetty, tehtävä. A participle that only says what was done merges into its
  verb (tehty → tehdä, käytettävä → käyttää, olleet → olla).
- **Fixed adverb and postposition forms** dictionaries list: kotona, ulkona, mukana, lopulta, aikana, jälkeen,
  mielestä, takia, käynnissä, kunnossa, voimassa, itse asiassa.
- **Every personal, demonstrative and question pronoun** in its basic form, and the question forms ollako, onko if the release files
  them so. *en, et, ei, emme, ette, eivät* are all ei.
- **Comparatives and superlatives** merge into the basic adjective or adverb, except parempi, paras, enemmän, eniten, vähemmän, vähiten,
  useampi, useimmat, mieluummin, viimeistään, ensimmäinen and forms with a meaning of their own.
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
**Spelled numbers** other than 0-30, tens, hundreds, tuhat, miljoona, miljardi `drop`.
**Slurs, codes, spam and template text** `drop`. Everyday swear words `keep`.
A rare but real word or compound `keep`.

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
