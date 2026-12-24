# fr junk review: rulings and calls

The record of the French review (PLAYBOOK §5). Decisions are in `corpora/review/fr.tsv`; the rules the
reviewers read are `scripts/review/prompts/fr/`.

## Rules (developer, 2026-12-04)

The developer approved the drafted rules files on 2026-12-04 ("approved"). They adapt the binding es/de/ru
rules to French and to the lemmatiser guide's §10 (v3.66).

## Round 1 (flagged, window to 40.5k)

10,792 lemmas, two Sonnet reviewers, Opus adjudicator: 95.0 % agreement, 546 adjudicated (10 queried by the
orchestrator: pû, nouvelles, philosopher, sommes, acquire, inner, precise, rent, cros, arrivé). Result: drop 6,633,
keep 2,742, merge 832, pending-names 585.

The adjudicator's questions were settled as the French calls below, on the established es/de/ru rulings'
pattern, and added to both rules files; the 349 lemmas they touch were re-decided under them (`redecide1`).

**French calls of 2026-12-04** (round-1 questions settled on the established es/de/ru rulings' pattern; binding):
1. Parliamentary parties and the major national trade unions and media people refer to by name `keep` (RN, LFI,
   PS, LR, Renaissance/LREM, Bloc québécois, NPD; CGT, CFDT, FO; Le Monde, Le Figaro, Libération, TF1, France 2,
   AFP, RFI), as ru call 2; minor parties, unions, papers and channels `drop`.
2. A public body famous in one French-speaking country counts as nationally famous (Swiss, Belgian, Quebec and
   African national bodies alike); regional branches and specialist agencies `drop` (ANSM keep, EFSA drop). UN
   bodies: the ones French news names routinely `keep` (ONU, OMS, Unesco, FMI, Unicef, FAO, HCR, PAM, OTAN, UE);
   other agencies and missions `drop` (OACI, FIDA, MINUSMA). A defunct body or diploma still widely referred to
   by name `keep` (ANPE, DESS); one known only to specialists `drop`.
3. Nationally famous grandes écoles and universities `keep` (HEC, ESSEC, Polytechnique, ENA, Sciences Po,
   Sorbonne), as ru call 5. Everyday exams and diplomas `keep` (bac, brevet, BTS, CAP, DELF, DALF, licence).
4. A wine or cheese named after a place is a common noun when used for the product (*un bordeaux*, *du
   camembert*, *un chablis*): `keep` when the examples show the product, otherwise `pending-names`.
5. Everyday clippings are words, not abbreviations: `keep` (*ado*, *prof*, *resto*, *appart*, *frigo*, *déo*,
   *exo*, *info*, *pub*); a clipping that only appears inside brand names `drop`.
6. Prefixed compounds (*anti-*, *ultra-*, *bi-*, *multi-*, *non-*): `keep` when standard French outside shop
   text (*antivol*, *non-sens*, *non-violence*, *multinational*); `drop` shop-text and ad-hoc compounds
   (*anti-chute*, *ultra-résistant*, *bi-matière*). A spelling variant of a kept one `merge:` it.
7. An abbreviation of a place name `merge:` the full name (IDF → île-de-france), which the names list then
   decides, as ru call 10; an English exonym (Spain, UK) `drop` as foreign.
8. A place name spelt like a common word: `keep` when the common word shows in the examples (akita the dog);
   otherwise `pending-names`. A common noun mostly inside place names (*loch*, *lac*) is judged as the common word.
9. A merge target may be a multi-word entry only when it is a release unit already on the list (*rendez-vous*,
   *mise à jour*, *s'il vous plaît*); otherwise an abbreviation `drop`s and a Latin fragment decides as a word.
10. The solfège notes keep (*do*, *ré*, *mi*, *fa*, *sol*, *la*, *si*).
11. A lemma holding two real words: `merge:` the majority word, decided from the forms and examples (ru call 12);
   the minority word is logged for the lemmatiser (philosopher/philosophe, acquit/acquérir, nouvelles).
12. A loan or word established in one French-speaking country `keep` (*drink*, *septante*, *nonante*, *dîner*
   in its Belgian and Swiss sense).
13. A real word whose count is inflated by other tokens (*centième* from *Ce*, *huer* from *Hue*) is judged as
   the word: `keep`; the inflation is logged for the lemmatiser, not fixed by review.

## Round 2 (window to 40.5k)

3,112 lemmas: 94.8 % agreement, 165 adjudicated (4 queried). Its questions became calls 14-18 (rounds 3 on read them):

14. Demonyms and adjectives from place names follow ru call 9: `keep` for countries, major regions and
   well-known cities (*lyonnais*, *nantais*, *gantois*, *breton*); `drop` small-town ones (*villeneuvois*).
15. A foreign endonym of a place with a French name (*Sevilla*/Séville) `merge:` the French name; a token that is
   only part of a multi-word place name (*Nga*, *Dié*, *Wight*) `merge:` the full name when obvious, otherwise
   `drop`.
16. National sports federations and leagues people name (FFF, LFP, LNR) `keep` as famous bodies; clubs `drop`.
17. Everyday medicines (*aspirine*, *paracétamol*, *ibuprofène*) `keep`; specialist drug names `drop`.
18. A glued or garbled token holding two words `merge:` the content word when one is obvious, otherwise `drop`.

## Rounds 3 and 4 (window to 40.5k)

Round 3: 1,030 lemmas, 978 agreed, 52 adjudicated (drop 690, keep 190, merge 115, pending-names 35).
Round 4: 350 lemmas, 335 agreed, 15 adjudicated (drop 222, keep 71, merge 41, pending-names 16).
Their adjudicator questions became calls 19-23, read by every later round and by the unflagged triage:

19. National employers' organisations (MEDEF, CPME, U2P) `keep`, like the unions in call 1.
20. A brand used as a common noun in one French-speaking region (*un bixi* in Quebec) `keep` under call 12 when
   the examples show the generic use; otherwise `drop` as a brand.
21. A hyphenated spelling of a multi-word unit (*sac-à-dos*, *alter-ego*, *directeur-général*) `merge:` the spaced
   form when that is a release unit already on the list (call 9). Otherwise `keep` it when the hyphen is a
   standard spelling, and `drop` it when it only glues two words that are each on the list.
22. A lemma that is both a small town and a surname `pending-names`, whatever the examples show; the names list
   decides it.
23. For call 14, a well-known city is one of roughly 100,000 people or more, or a suburb French news names
   routinely (Montreuil, Saint-Denis, Boulogne): its demonym `keep`.

## Rounds 5-8 and the end of the flagged review

Rounds 5-8 took the lemmas that moved into the window as earlier drops and merges left it (111, 31, 12 and 3);
after round 8 nothing in the window is pending. One chained merge needed a hand fix: the automatic accent merge
*pedal* → *pédal* re-created *pédal* after its review merge into *pédale*, so the reviewers' decision is also
written for *pedal* (a frequer bug: accent merges should follow review merges' targets).

## Institutions, triage and place names (2026-12-05)

- **Institutions**: `screen.py --pool drops` over the window's 24,206 review and proper-noun drops picked 2,742;
  full review (keep/drop) kept 523 (492 agreed, 31 adjudicated), applied with `--redecide` (348 earlier drops
  changed). The French institutions prompts were fixed first: the screen's text was garbled, and the review
  prompt dropped parties and leagues, against calls 1 and 16. Open questions the adjudicator raised for the
  developer: foreign bodies French news names constantly (Bundestag, Kremlin, FBI, NYT), major NGOs (Oxfam,
  Greenpeace), category acronyms used as common nouns (EPCI, OPCO). Decided for now as the reviewers did.
- **Unflagged triage**: 32,184 unflagged keeps screened, 8,362 suspects (more than es's 3,253: accentless and
  misspelt forms, feminine and participle forms, glued web text), reviewed with the unflagged rules: merge 4,112,
  keep 2,440, drop 1,533, pending-names 277.
- **Place names**: Honeyeater `reference/learnable-names/fr.json` built the ru way, with the 710 pending-names
  lemmas plus 4,729 lemmas a places screen picked from the drops as `list:` rows (a famous place the propn rule
  dropped, such as *Alsace* or *Picardie*, is otherwise not on the gazetteer). 1,245 learnable names, 1,058 of
  them places. `names_final` and `append_learnable_names` are on.

## The 40k cut and the last triage (2026-12-05)

The developer cut French at 40k, as every language ("40k for all languages"). A first build showed unscreened
junk at the very bottom (*vaiselle*, *valeure*, *univer*): unflagged keeps that entered the window after the second
triage. Two targeted screens of the bottom of the list (past 36k: 3,115 screened, 1,004 reviewed; past 38.5k:
1,339 screened, 450 reviewed) and cascade rounds 19-31 followed. Two loader skips were fixed by hand:
*pinata* keeps its untilded spelling (ñ is outside the fr lemma pattern), and Göteborg is ignored on the names list.

## Definitions cleanup (2026-12-06)

Honeyeater's definitions model, asked for the French senses of every learnable word, answered `{"senses": []}`
twice for 373 kept lemmas (21 more failed only on over-long notes and are real words). The developer asked for
the list to be cleaned on that evidence. Round `defs1` reviewed the 373 under
`scripts/review/prompts/fr/rules-defs-cleanup.md`, whose calls A-D override the institution calls for this list:
acronyms drop whatever they name, foreign words keep only when French uses them as French, real French keeps
however informal, misspellings merge. Reviewers: 306 drop, 58 keep, 8 merge; the orchestrator overrode 11 English
keeps (*registration*, *matter*, *fixture* ...) and 4 wrong merges (*latter*, *fritter*, *discu*, *sixtie*) to
drop, and dropped *roundi* (no examples). Applied with `--redecide`.

The drops pulled newcomers into the window: cascade rounds 31-48 reviewed the flagged ones, and rounds
`defs2`-`defs7` reviewed every newcomer no review had seen (234, 53, 21, 11, 4), collected append-only. Two
accent-merge chains re-created merged-away lemmas (*lecole* → *lécole*, *il-vous-plait* → *il-vous-plaît*), fixed
by review lines as *pédal*. Result: 323 lemmas out, 323 in, still 40,120 entries.

## Roman ordinals (2026-12-24)

The counting runtime's number speller read a capitalised *Le*, *Ce*, *De* and *Me* as the ordinals 50e, 100e,
500e and 1000e (fixed in Honeyeater #1257). `scripts/correct_fr_roman_ordinals.py` moved those counts in the
released snapshot; its docstring gives the source of each number, and Honeyeater `reference/lemmas/README.md` the
result. *cinquantième*, dropped in round 1 because nearly all its count was *Le*, is now a `keep`, as
*quarantième* and *soixantième* are.

Check behind it: 28,000 lines of two HPLT files (735k tokens), counted with the old and the fixed speller, differ
only in the lemmas of these four words. *Le* always became *le* and *Ce* always *ce*; no unit changed.

A new French count needs a runtime that has the fix: raise `HE_COMMIT` for `fr` in `scripts/remote-part.sh` to a
Honeyeater commit with #1257. The shards on `fr-shards-p*` still hold the misread counts.
