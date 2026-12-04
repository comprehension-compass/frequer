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
