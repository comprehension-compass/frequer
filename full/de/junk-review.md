# Review rules (German; adapted from the developer's binding es rules, 2026-11-01)

Honeyeater's German frequency list (the lemmas a learner studies, counted from 451M tokens of German web
text and Tatoeba) is being cleaned. **The loaded list is the learnable set: anything on it is learnable,
anything not on it is ignored by the app.** Each lemma below was flagged by an automatic heuristic. You
decide what happens to it. The flag says why it was sent; it is evidence, not a verdict.

**Decisions** (exactly one per lemma):
- `keep`: a real German word (or an established loan) a learner would want on the list.
- `drop`: junk for a learner's list (see below).
- `merge:<lemma>`: a real word filed under a wrong, misspelt or cut-off lemma, when the right German lemma is
  obvious; give that lemma as German writes it, with its capital if it is a noun (e.g. `merge:für`,
  `merge:Straße`, `merge:Familie`). Never merge two different words (*schon* is not *schön*, *Masse* is not
  *Maße*, *zahlen* is not *zählen*): in that case `keep`.
**Proper nouns** (flag `propn_usage`; the percentage is how often the word follows *ein/kein* or an
adjective, which names rarely do: under 3 % reads as a name):
- Place names: the learnable ones (countries, continents, oceans, major regions, well-known cities) are on a
  separate reviewed list and have already been taken out of your batch. **Any place name you still see is not
  on that list: `drop`** (towns, villages, districts, streets, minor rivers, foreign cities).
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

**Citation** (flag `citation`: the lemma's own spelling is almost never written as a word): usually a broken
or cut-off lemma. `merge:` into the right lemma when it is obvious (a clipped real word: *Famili* ->
`merge:Familie`; a wrong-case or wrong-ending citation: `merge:` the dictionary form); otherwise `drop`.

**Low diversity** (flag `diversity`: concentrated in few documents): drop template, spam or brand text; keep
real words.

**Spelled numbers** (standing rule, developer 2026-11-01): a lemma made only of number words is `drop` unless
it is one of 0-30 (null ... dreißig), the tens (vierzig ... neunzig), hundert, tausend, Million, Milliarde,
Billion; compounds such as *einundvierzig*, *dreihundertsechzig*, *zweitausendzweiundzwanzig* drop. Ordinals
above 30 drop too (einunddreißigste); ordinals 1-30 and number-derived ordinary words (erste, zweite, Hälfte, Dutzend, doppelt) are words: decide normally.

**Umlaut merges** (proposed `merge` on a plain spelling: *fur*, *fuer*, *strasse*): confirm with
`merge:<target>` if the plain spelling is only the umlaut/ß word written without it; `keep` if it is a
different real word (then it is not merged).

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

## Recount with lemma release 1.21.0 and a reading of every entry (2026-12-24/25)

`band-report.md`, `band-samples.md` and `steps.md` are still those of the 1.5.1 list.

The developer asked for new lists after the new lemma models, and to "QA check all of the frequency list, removing junk
words". German was counted again from the start with `honeyeater_lemma_de` 1.21.0 (guide v3.99 labels; lemmatiser
PR #58) and Honeyeater 7a13c663: **452,606,888 tokens**, all 274 shards of the manifest's sources, in five parts (part 0
split between two machines with `SKIP_FILE`). Split-half disagreement at the end: 1.8 % (5k), 2.4 % (10k), 3.5 % (20k),
9.4 % (50k); the stopping rule was met (3/3) on the full count. The check follows `docs/JUNK-CHECK.md`; the
review rules were first brought up to guide v3.99 (feminine nouns for people take the masculine, participles,
nominalised infinitives).

| step | words | keep | drop | merge | to the names list |
|---|---:|---:|---:|---:|---:|
| flagged by the rules (r1, r2) | 1,295 | 514 | 433 | 331 | 17 |
| every entry to 40,500 read by two readers; suspects (s1) | 40,500 read, 3,084 suspects | 790 | 951 | 1,343 | |
| new arrivals, read until nothing was new (s2 to s15) | 3,013 read, 799 suspects | 226 | 257 | 223 | 93 |
| removed words read back (removed1, removed2) | 17,653 read, 1,473 suspects | 529 | 281 | 252 | 411 |
| extra checks (x1, below) | 2,220 | 1,566 | 83 | 565 | 6 |

43,513 different entries were read by both readers. Every entry of the built list was read except the 251 that
Honeyeater's learnable-names list appends. `removed.tsv` holds every removed lemma at least as frequent as the last
word on the list, with its count and the reason. `load_lemmas de --dry-run` (Honeyeater 7a13c663): 40,252 ranked
entries, 0 skipped (the first build skipped *Covid-19*, *K.o.* and *k.o.*, which the app's lemma pattern refuses;
they now merge into *Covid* and drop as abbreviations).

**What went wrong on the way, and was fixed.**
- **Places.** The de rules said "any place name you still see is not on the list: drop", which held when listed
  places were taken out of a batch but not when every entry is read: s1 dropped 400 listed places (*Köln*,
  *Russland*, *Italien*). Both rules files now send every place to `pending-names`, and `tools/names_win.py` puts a
  listed place back after each round (443 in all).
- **The unflagged rules lacked the binding sections** on names, foreign words and spelled numbers ("as in the
  flagged rules", which those reviewers never see). They now carry them verbatim.
- **Removed words read back.** Both reviewers would restore many English words and specialist acronyms, so every
  agreed restore or new merge (679, then 146) went to the Opus adjudicator with the binding rules spelt out. The
  orchestrator overruled two: *Nicht* (sentence-initial *nicht*, not *Nichte*) and *ros* (*rosé*, developer
  2026-11-06).
- **Spellings.** Where a review merged one spelling into another that is written less often (*Online-Marketing* into
  *Onlinemarketing*), the merge was turned round, so the list keeps the spelling the app's lemmatiser writes
  (`tools/spelling_wins.py`, 39 pairs).

**Extra checks** (from the other languages' threads; `tools/extra_checks.py`, round x1):
1. removed lemmas that the committed labelled sentences give two or more times (192);
2. entries that differ only in capitals, hyphen or accent, leaving out pairs that are both guide lemmas (410 groups);
3. entries whose own spelling is rarely written (1,241 that the labels do not use).
Of 2,220, 565 merged (mostly transparent participles into their verb, as the guide says, and one-word spellings), 83
dropped. **Homograph keys:** every keyed entry on the list is in `registry/de.tsv` except *Buchse#Fem*, merged into
*Buchse*. Compounds with an inherited key, as the old list had (*Vortag#day*), are not on the new list; below the cut 1.21.0 still writes 29 unregistered keys on rare junk (*Bohn#day*, *Achillessehn#day*), for the next release.
**Place names cut by the release** (*Füne*, *Hebride*, *Karpate*, *Sudet* and five more) merge into the listed
spelling, which `names.py` then appends.

**Against the 1.5.1 list**: 2,296 words in and 2,318 out. Out are mostly guide changes (regular feminines under the
masculine: *Haushälterin*, *Pressesprecherin*; transparent participles under their verb: *getrennt*, *geschätzt*)
and merges of spellings; in are mainly the release's phrases and reflexive verbs (*sich gedulden*, *eine Rede
halten*).

**My own look**: 50 random entries from each band of 10,000 (200 in all): one doubtful entry, *Au* (put back by the
read-back of removed words), nothing else wrong.

**For the next lemma release** (`lemmatiser-fixes.tsv`, every merge the review applied, by count): the release still
files suspended compounds (*Kunst-* in "Kunst- und Kulturgeschäft") under a glued lemma (*Kunstgeschäft*,
*Zeitzündung*), cuts plural place names (*Karpaten* → *Karpate*), gives inflected or cut-off stems for rare words
(*Schwachstell*, *Umgebunge*), and files many transparent participles as adjectives.

**Left for the developer, none blocking** (the adjudicator settled each on the rules): countries and natural features
that are not on the learnable-names list (*Amazonas*, *Anden* were raised); *Gunstgewerblerin* and *Sopranistin*
were kept under their feminine as words whose masculine is rare (the guide's *Näherin* exception); *k.o.* drops only
because the app's lemma pattern has no full stop.

### Entries that meet once endings are stripped (x2, 2026-12-25)

From the Russian review: list entries were compared with capitals, hyphens, spaces, accents and one variable ending
(-e, -en, -er, -es, -em, -ern, -ens, -n, -s) stripped (`tools/endings_check.py`). That gave 2,085 pairs. I left out the
pairs x1 had already reviewed, and the pairs where the labelled sentences use both lemmas, because the guide made them
two lemmas (*ein* and *eine*, *der* and *deren*). The remaining 1,264 entries went through the same review: two
reviewers, then the adjudicator for the 10 disagreements and 2 queried merges. Nearly all were different words
(*Lage/Lager*, *Politik/Politiker*, *Junge/jung*).

- **Merged (22):** the -er forms of nominalised adjectives go into the guide's -e headword (*Angestellter*,
  *Datenschutzbeauftragter*, *Geflüchteter*, *Tabellenzweiter*, and *gleichgesinnt* into *Gleichgesinnte*).
  Nominalised infinitives go into their verb (*Turnen*, *Snowboarden*). Others are variants and case forms:
  *beinah*, *rapid*, *Halbfinal*, *irgendwem*, *fünft*, *allererst*, *PEGIDA*, *Queer*, *Initial*, *Stadtwerk* and
  *Fußballspielen*. *nähern*, which is counted mostly as *nähere* (the comparative of *nah*), goes into *nah*.
- **Dropped (4):** *pH*, *allround*, *Penner* and *Bielefelder*.
- **Kept against a proposed merge:** *Haushälter*, which is the masculine headword the guide files *Haushälterin*
  under. *dasein* stays, because *da sein* has no entry to merge into.
- **Listed places:** *Uri*, *Posen* and *Dolomiten* stay, because the names list decides them.

The rebuilt list still has 40,252 entries: 23 left and 22 read entries from just below the cut came in. `load_lemmas de --dry-run` skips 0 (sha256 df8af5355261).
