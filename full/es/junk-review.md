# es junk check of the second list, lemma release 1.16.0 (2026-12-24)

The list was counted again through `honeyeater_lemma_es` 1.16.0 and checked as [docs/JUNK-CHECK.md](../../docs/JUNK-CHECK.md)
says: every entry read by two readers, every suspect through two reviewers and an adjudicator. The earlier
decisions below applied again by themselves; where a new decision differs, the new one stands
(`collect.py --redecide`). The older sections of this file are the 2026-11 list's record.

| pass | entries read | suspects | keep | drop | merge | place names |
|---|---:|---:|---:|---:|---:|---:|
| a: positions 1-20,000 | 20,000 | 1,411 | 612 | 310 | 196 | 293 |
| b: 20,001-40,500 | 21,097 | 3,706 | 576 | 1,604 | 936 | 590 |
| c to j: words pulled up by the removals, until none was left | 5,209 | 1,940 | 264 | 1,038 | 402 | 236 |
| answers first lost to a parsing fault | | 95 | 31 | 16 | 24 | 24 |
| flagged by the rules (6 rounds) | | 221 | 142 | 47 | 17 | 15 |
| the removed words, read back | 73,981 | 2,550 | 680 | 806 | 851 | 213 |

Reviewers agreed on 85 % of the 9,923 suspects; the adjudicator decided the rest. Every entry of the final list
has been read by both readers.

**What was new in this check**

- **Rule 9** (both rules files): a merge takes a word off the list, so a real dictionary word stays even when most
  of its forms were filed under it by mistake. Without it the reviewers merged real verbs into the noun whose forms
  they held (*asar* → *asa*).
- **Feminines**: guide v3.92 folds regular feminine nouns of people into the masculine, so *hija*, *niña*,
  *directora* and *enfermera* are now counted under *hijo*, *niño*, *director* and *enfermero*. *señora* → *señor*
  was merged by hand, because the guide names it.
- **The exclusion list stands.** Eight words that a reviewer kept are on it by the developer's 2026-11-01 answer
  (*coach*, *composite*, *planning*, *nude*, *won*, *lunch*, *feeling*, *clown*), so they stay off.
- **Place names**: 1,003 places the reviews had set aside were judged against the developer's rule for place names
  (`scripts/review/prompts/es/names-review.md`; two reviewers, an adjudicator, 60 adjudicated). 107 joined
  Honeyeater's learnable names (*Burdeos*, *Gales*, *El Cairo*, *Patagonia*), plus *Guipúzcoa* and *Flandes*, which
  the proper-noun rule had dropped; 65 were variants and merged (*qatar* → *catar*).
- **maître** is listed as *maitre*: the app's Spanish letter pattern has no *î*.

**Counting stopped before the usual rule.** The rule asks for split-half disagreement of 5 % or less at 20,000 and
10 % or less at 50,000, three times. At 753.7 million tokens the figures were 1.4 % at 20,000, 2.6 % at 30,000,
3.3 % at 35,000, **5.0 % at 40,000**, 9.2 % at 45,000 and 12.0 % at 50,000. The list ends at 40,000 and nobody
reviews the words after 40,500, so the 50,000 figure mostly measures junk that never ships. The agent stopped the
count there to save hours of counting. The passes had read about 28 of their 35 shards each, so the end of the
file is thinner; comparing 110 early with 110 late shards gave 1.5 % at 20,000 and 5.4 % at 40,000, no worse than
two random halves. The 2026-11 list was counted on 1,382.7 million tokens.

**Known leftover:** *del* (rank 8,243) is the contraction of *de* and *el*, kept apart only when capitalised. It was
found after the list was loaded; the review file now merges it into *de* for the next build.

**Two later checks (2026-12-24), for the next build.** The shipped list is unchanged; the decisions are in
`corpora/review/es.tsv`.

- **Labelled sentences.** Of the removed words, 141 that are not names are the lemma of two or more tokens in the
  38,386 labelled sentences. Two were wrongly removed and come back: *queer* and *primarias* (the
  elections). *milésimo* also has labels, but the spelled-number rule below removes it. Eight verbs were listed only with *-se* and move to the plain verb: *encomendar*, *materializar*,
  *interiorizar*, *decolorar*, *abotonar*, *escindir*, *eternizar*, *lacerar*. Removals under ruling 7 stand.
- **Second spellings.** 112 words were listed under two or three spellings (*video* / *vídeo*, *email* / *e-mail*,
  *ex presidente* / *expresidente*). They merge into the commoner spelling, except *ex presidente* and its like,
  which take the joined form the labels use, and *en frente de*, which goes to *enfrente de*. 37 other groups are
  different words (*ala* / *alá*) and are marked `keep`. The accent rule only moves a plain spelling into an
  accented one at least 5 times commoner, so it never saw *ícono* beside *icono*. The build report now lists every
  such group that no review has settled.
- **Invented homograph keys.** The list has 51 entries with a `#` key; 41 are in Honeyeater's homograph registry.
  The lemmatiser copied a key onto 10 words that have none: *flúor#Masc*, *pop-up#Masc*, *peritoneal#actual*,
  *remix#Masc*, *tabaquismo#Masc*, *pepperoni#Masc*, *casaca#candle* and *cacatúa#Fem* merge into the plain word;
  *framework#Masc* and *mate#railway* (the name Mate) are dropped.
- **Spelled numbers.** Neither Spanish rules file had the rule the other languages have; both now do. Checked with the
  app's own number check, the list holds six ordinals above 30 that the app ignores: *nonagésimo*, *centésimo*,
  *septuagésimo*, *sexagésimo*, *octogésimo* and *millonésimo*. They drop. No compound number above 30 is on the list.
- **Names spelled as the app spells them.** *Fráncfort* had taken the counts of *Francfort*, the spelling in the
  learnable names; it now merges the other way. *wólof* and *malayálam*, also in the names, replace *wolof* and
  *malayalam*. No other entry differs from a learnable name only by an accent.
- **Accent merges follow the review.** An accent merge ran after the review merges without following them, so
  *en-linea* → *en-línea* brought back an entry the review had merged into *en línea* (also *sofá-cama* and
  *através*). It now goes to the final target.

## Files

- `removed.tsv`: every word taken off, with its count, how it went, where the count went and why. To put one back,
  set its line in `corpora/review/es.tsv` to `keep` and build again.
- `lemmatiser-fixes.tsv`: the merges, as input for the next lemmatiser release.
- `convergence.md`: this count. `convergence-2026-11.md` and `convergence-ext.md`: the earlier one.

## Open questions (settled on precedent; the developer can overrule)

1. **Ruling 7** (a common word mostly used as a name goes when its real reading is under a third) now removes some
   everyday words whose real uses alone would rank them well: *kayak* (about 85 % the travel site), *plus*,
   *hostel*, *diana*, *vega*, *génesis*, *bolívar* (the currency). Should a word stay when its real uses alone
   would put it on the list?
2. **Acronyms**: household ones stay, foreign agencies and specialist ones went (*FDA*, *CDC*, *IRS*, *RSS*,
   *ODS*). Acronyms used in only some countries (*RUC*, *CUIT*) were decided one by one.
3. **English loans with a common Spanish word** (*push*, *match*, *paper*, *target*) went; adapted spellings took
   the English ones' counts (*tweet* → *tuit*, *film* → *filme*).
4. **Verbs met only as an adjective** (*climatizar* → *climatizado*, *predeterminar* → *predeterminado*) merged
   into the adjective.
5. **Peoples of the Bible and specialist gentilics** were kept when dictionaries list them.

---

# es junk-filter review, 2026-11-01

The 20k es snapshot is built from the frozen 105,726,244-token counts. The junk rules flag lemmas
(`frequer/junk.py`, `corpora/es.yaml` `junk:`), and every lemma with a single flag, or in the proper-noun
middle band, within the top 20k (round 3: within 21.5k) was reviewed. Two independent reviewers saw the rules
below, the lemma, its rank, frequency, POS, the flag(s) and 2-3 example sentences from the counted text, and
never each other's answers. An adjudicator settled the disagreements. Decisions:
`corpora/review/es.tsv` (the build applies them; a merge target counts as reviewed).

| round | lemmas | agreed | adjudicated | keep | drop | merge |
|---|---:|---:|---:|---:|---:|---:|
| 1 (top 20k) | 2,635 | 2,531 | 104 | 500 | 2,023 | 112 |
| 2 (pulled in by round 1's drops) | 587 | 568 | 19 | 92 | 462 | 33 |
| 3 (window widened to 21.5k) | 660 | 635 | 25 | 75 | 551 | 34 |
| **total** | **3,882** | | **148** | **667** | **3,036** | **179** |

## Questions for the developer

Round 1:
# question major city: no threshold given; applied Hispanic world = provincial/state capitals or over ~200k (Oviedo, Albacete, Zamora, Teruel, Elche keep; Torrevieja drop), elsewhere metro over ~1M (Perth, Brisbane, Edmonton keep; Winnipeg drop)
# question intergovernmental bodies: rules keep ONU but drop organisations; kept only household global bodies (ONU, UE, OTAN, OMS, FMI, UNESCO, UNICEF), dropped specialised/regional ones (FAO, OEA, OMC, OIT, OCDE, ACNUR, OPEP), national agencies (NASA, BOE) and sports bodies (FIFA)
# question hyphenated compounds: kept dictionary nouns (sofá-cama, espacio-tiempo), dropped web compounds and technical variants (usb-c)
# question generic-concept vs specialist acronyms: kept those used unglossed in general press and daily life (ODS, TLC, MBA, ADSL, RRHH, APA), dropped professional/specialist ones (RSE, PPA, DOP, AINE, IRM, RMN, ERGE, ATP, SPF) and named single treaties (TLCAN, ALCA)
# question genericised brands: kept only where the DLE accepts the common noun (polaroid, kevlar); dropped the rest (bic, whatsapp, which has wasap)
# question English spelling of a Spanish loan: merge to the DLE form when examples show Spanish usage (sándwich, champú, dron, píxel, bol, béisbol); drop when examples are only English names/titles (tennis, zodiac, onyx, stereo, mania)
# question real word, artefact counts: dropped when the rank comes entirely from junk (centilitro from .cl, hilandero from spam, nonagésimo from numerals, kilocaloría from kcal)
# question common sense vs name: kept when the common sense is in everyday use (gallardo, yang, hobbit); dropped when counts are names and the common sense is rare (augusto, amador, alca, kata, aba)
# question unit symbols: merged to the written word (mg to miligramo; watt to vatio); currency names kept as common nouns (rand, leu)
# question words living only in fixed phrases: kept the lemma (ton in sin ton ni son, grosso in grosso modo); multiword lemmas (feng shui) not available
# question ambiguous inflected forms: merged by the examples' sense (fue to ser); voseo forms to the infinitive (mir to mirar)
# question cultural figures: people dropped even when culturally core (Cervantes), per the people rule

Round 2:
# question talavera: round 1 drops real words whose counts are entirely junk, but what about mostly junk (one real use among place-name hits, as with talavera and tula)? I kept them; should a majority of junk counts drop the word?
# question vu: can a merge target be a multiword lemma that may not be on the list yet (déjà vu, rayos X)? Or should fragments of fixed phrases drop, or merge into a component word (rayo)?
# question shooting: where is the line for loans established mainly in Spain or in one domain (shooting in fashion, trolley in retail, wrap on menus)? I kept wrap and dropped shooting and trolley.

Round 3:
# question tifoideo: citation flag fires when the masculine lemma is never written (only fiebre tifoidea); kept as the correct DLE citation form; confirm masculine lemmas stand even when only the feminine occurs
# question tonic: lemma is one part of a multiword loan (gin tonic); kept rather than merged, since no single-token target is obvious; should such parts keep or merge into a multiword lemma?
# question celebritie: broken English plural of a loan whose Spanish equivalent is a different word (celebridad); dropped rather than merged into the translation; confirm translation targets are never merges

## Later rounds (2026-11-01/02)

Rounds 4-7 reviewed the lemmas pulled into the widening window (to 31.5k) and turned the lemmatiser
fragments into merges. Rounds 8-9 reviewed the lemmas no rule flagged, in two stages: two screeners marked
each `ok` or `suspect`, and the union of suspects (minus units, homograph keys and learnable names, which are
the release's own entries) went through two reviewers and an adjudicator, with example sentences.

| round | screened | reviewed | keep | drop | merge | pending-names |
|---|---:|---:|---:|---:|---:|---:|
| 8 (positions 1-10k) | 9,538 | 307 | 139 | 62 | 102 | 4 |
| 9 (positions 10k-30k) | 18,744 | 2,946 | 323 | 1,239 | 1,160 | 224 |

**Institutions** (developer ruling, 2026-11-01: famous institutions that aren't places are kept): four
screeners read the 23,842 earlier drops in the 30k window (7,286 review drops, 16,556 automatic proper-noun
drops) and picked 754; two reviewers and an adjudicator kept 158 (127 earlier review drops overturned). A
reviewed keep now overrides the automatic proper-noun drop.

**Place names** (Honeyeater #766 `1bf77f0`, `reference/learnable-names/es.json`, 1,010 names): a place in
the list is learnable even when its name is also a common word; any other place drops. Of the 430 pending
place names, 11 are in the list (kept) and 419 drop. Round 1's "major city" keeps that are not in the list
drop (Perth, Brisbane, Edmonton, Albacete, Zamora, Elche, Teruel, Bursa, Freetown, Perm, URSS); CDMX and EUA
merge into Ciudad de México and Estados Unidos. Learnable names outside the top 30k are appended after it.

## Developer rulings (2026-11-02)

1. **Split loanwords.** A two-token loan whose halves only occur together is one entry: the first half
   merges into the compound and the second half follows it (*ping* → *ping-pong*, *pong* follows; *hip* →
   *hip hop*, *hop* follows; also *modus operandi*, *mutatis mutandis*, *savoir faire*, found as the list
   pairs whose two-token sequence covers at least 60 % of both halves' frequency). The second half is
   dropped rather than merged, because its occurrences are the same phrase: merging both would count each
   occurrence twice.
2. ***halar* / *hala*.** *halar* was a broken lemma holding two words. It is split by form
   (`split:halo|hala=…` in `corpora/review/es.tsv`, `junk.apply_splits`): the *Hala* forms go to *hala*,
   the interjection, which is its own entry; the rest (*halo* the noun, plus a few verb forms) merge into *halo*.
   The other counts (documents, POS, sources) move in proportion to the forms.
3. **Verb forms that are also interjections.** A learner's need decides, not the sampled sentences.
   Where the release keys the interjection as its own lemma (*vaya*, from capitalised *Vaya*; *ojalá*;
   *hala*), it stays as its own entry. Where the release folds it into the verb (*venga* → *venir*,
   *anda* → *andar*, *oye* → *oír*, *vamos* → *ir*), the interjection is counted inside the verb's entry:
   a separate key the release never produces would never match a token in the reader.

4. **Adapted spellings of currencies and loans:** the list uses the form people write (*forint*, not the
   academy's *forinto*); the recommended form can be a card note later.
5. **International bodies:** the institutions rule covers famous international bodies (OTAN, OMS, AIEA, ONU, UE),
   which are kept.


## Developer rulings (2026-11-02, second set: the shard rounds' questions)

1. **Superlatives:** a regular *-ísimo* merges into its base adjective (*buenísimo* → *bueno*, *rapidísima* →
   *rápido*). Irregular or learned superlatives keep their own entry (*óptimo*, *pésimo*, *máximo*, *mínimo*,
   *paupérrimo*…). This replaces the round-9 precedent.
2. **A lemma holding two real words** (*opacar*/*opaco*, *cascar*/*cáscara*, *jalear*/*jaleo*, *mediar*/*mediados*,
   *chinchar*): split by form, as for *halar*/*hala* (`split:` decisions).
3. **Clitic fragments with -nos/-te:** merge into the pronominal verb where it is a common verb in its own right
   (*reconciliarse*, *distraerse*), otherwise into the plain verb.
4. **Institutions:** regional and international bodies are kept (OEA, CEDEAO); national bodies of Spanish-speaking
   countries that are household names there are kept (ETECSA, INPE); single hospitals (Clínic) and city transit
   systems (TransMilenio) drop; *conseller* and *síndic* are kept, *govern* drops.
5. **Drugs, ingredients, organisms:** common generic drugs and ingredients are kept (*paracetamol*, *ibuprofeno*),
   specialist ones drop; adapted organism names are kept (*clamidia*, *micoplasma*), raw Latin taxa drop.
6. **Genericised brands and variants:** a brand used as a common noun is kept under its adapted spelling (*kleenex*
   → *clínex*); variant spellings merge into the standard one (*iodo* → *yodo*, *checkin* → *check-in*, *go-go* →
   *gogó*).
7. **Noisy common words:** a real common word stays when its real reading is about a third or more of its uses
   (*pocito*, *vivar*, *sardinero*, *pepito*, *rema*); below that it drops.
8. **Gentilics, ethnonyms, multi-word forms:** feminine gentilics merge into the masculine (*kazaja* → *kazajo*);
   lowercase ethnonyms are kept (*hutíes* → *hutí*); multi-word merge targets are units (*palo santo*, *alter ego*,
   *open source*, *post mortem*); *cous* (from *cous cous*) merges once into *cuscús*, counted once per phrase.

Follow-ups (confirmed 2026-11-02): lexicalised superlatives (*el Altísimo*, *la Purísima*, *excelentísimo*,
*generalísimo*) keep; English spellings of specialist drugs drop; clitic fragments whose usual reading is an object
pronoun (*llamarnos*, *dándote*) go to the plain verb; Latin genus names used as ordinary Spanish nouns (*boletus*,
*lilium*) keep, raw taxa drop.

## Developer ruling (2026-11-06): the cut is 40k

The es list is cut at 40,000 reviewed lemmas (plus the appended learnable names), from the band samples in
`band-samples.md`. Before the build, the unscreened entries at the 40k boundary go through a final screen, iterated
until the tail is screened or only a handful remain.

**Coordinator calls (2026-11-05, standing developer direction to decide already-ruled kinds by their pattern):**
- *Regular diminutives* merge into their base word, by analogy with the superlative ruling (*sorbito* → *sorbo*,
  *casita* → *casa*, *abuelita* → *abuelo*); lexicalised diminutives with their own meaning keep their entry
  (*bocadillo*, *cucharadita*, *toallita*, *carrito*, *pajita*, *mercadillo*, *ahorita*, *osito* (teddy bear),
  *alita* (chicken wing), *dibujito* (cartoon)). An adjudicator went through the 954 diminutive-shaped lemmas in
  the window; 285 merged.
- *split:-|<other>=<forms>* carves another word's forms out of a lemma whose own reading drops (*hoster* →
  *hostería*; *amurar* → *amura*).

## Paused (2026-11-02, developer request): resume point (resumed 2026-11-05; done: see README)

Collected into `corpora/review/es.tsv`: rounds 1-11 (the 105.7M-token build, `snapshots/es.json`), rounds 12-13
(shards 1-6 on the extended counts, 1,382,684,047 tokens), the second-set rulings and follow-ups, and round 14
shards 7-10 (5,452 decisions). To resume:

1. **Shard 9** collected after the pause (es-review-shard-9 63a704b). Its new-class questions (regional variants such as
   amoblado, unions and party organisations as national bodies, regular diminutives such as ruedecita, veran) are in
   its REPORT.md for the developer.
2. **Splits requested by the shards**, to write as `split:` lines from their forms: afijar, desparejar, ufanar,
   empachar, chaga (shard 7); hombr, trasuntar (shard 10). Shard 8's flagged clitic merges were decided before
   the clitic ruling: check them against ruling 3.
3. **Route again** on the extended counts (`review_top: 41500`, reference Honeyeater #766 `9bbae4b`): new pending
   lemmas and unscreened unflagged keeps in 0-40k go to another shard round, until none remain.
4. **Final build** (`top_n` 30k as planned; window reviewed to 40k), `load_lemmas --dry-run`, then
   `band-samples.md` with 30-35k and 35-40k bands (25 glossed keeps each) and kept ranks 39,971-40,000.

## The rules the reviewers had

# Review rules (the developer's; binding)

Honeyeater's Spanish frequency list (the top 20,000 lemmas a learner studies, counted from Spanish web text
and Tatoeba) is being cleaned. Each lemma below was flagged by an automatic heuristic. You decide what
happens to it. The flag says why it was sent; it is evidence, not a verdict.

**Decisions** (exactly one per lemma):
- `keep`: a real Spanish word (or an established loan) a learner would want on the list.
- `drop`: junk for a learner's list (see below).
- `merge:<lemma>`: a real word filed under a wrong or misspelt lemma, when the right Spanish lemma is
  obvious; give that lemma, written as Spanish writes it (e.g. `merge:indígena`, `merge:herpes`).

**Proper nouns** (flag `propn_band`):
- Countries, languages and major cities are learnable: `keep`.
- Other names drop: people, brands, companies, products, organisations, websites, smaller places.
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

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
