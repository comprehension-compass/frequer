# Review rules (French; the developer's; binding)

Honeyeater's French frequency list (the lemmas a learner studies) is being cleaned. **The list is the
learnable set.** Each lemma below passed every automatic filter, but a screener marked it as possibly junk. You
decide what happens to it. The screener's note is a hint, not a verdict; most of these will turn out to be fine.

**Decisions** (exactly one per lemma): `keep`, `drop`, `merge:<lemma>` or `pending-names`, as in the flagged rules.

**What the lemmatiser guide gives its own lemma** (guide v3.93, 2026-12-24; it wins over any older example or
decision). The test: a word that dictionaries list as its own headword and learners learn as a separate word is a
lemma. Nothing is reduced to a root for its own sake.
- **Regular feminine nouns for people and animals take the masculine** (this replaces "feminine nouns are their own
  lemmas"): `merge:` *étudiante* → étudiant, *amie* → ami, *employée* → employé, *avocate* → avocat, *infirmière* →
  infirmier, *musicienne* → musicien, *chanteuse* → chanteur, *actrice* → acteur, *directrice* → directeur, *épouse* →
  époux, *veuve* → veuf, *cheffe* → chef, *mariée* → marié, *chatte* → chat. These stay, `keep`: *-esse* (*princesse,
  déesse, hôtesse, maîtresse, tigresse*), *-elle* from *-eau* (*jumelle, chamelle*), other words (*femme, mère, fille,
  sœur, reine, impératrice, héroïne, copine, compagne, nièce, marraine, louve, vache, poule*), feminine words with a
  meaning of their own (*sorcière, prostituée, lesbienne, servante, gouvernante, ménagère, couturière, dauphine, sage-femme,
  belle, folle, bonne*), and things (*cuisinière, portière, tondeuse, cafetière, imprimante, première, directive,
  matrice, composante, entrée*). A feminine whose masculine is not a word learners meet is `keep`.
- **Participles dictionaries list as adjectives or nouns** are words of their own: `keep` *développé, adapté, blessé,
  caché, détaillé, écrit, éloigné, interdit, limité, protégé, sécurisé, sophistiqué, abandonné, imprimé, informé, élevé,
  engagé, spécialisé, privilégié, concerné, satisfait, qualifié, varié, retraité, diplômé, croissant, existant, menaçant,
  montant, souriant, environnant, dirigeant, militant, exigeant, innovant*. One that only says "that has been V-ed" or
  "V-ing" with no entry of its own merges into its verb: *cité, tué, élu, annoncé, proposé, enregistré, arrêté, dessiné,
  édité, touché* → citer, tuer, élire ...
- **Plural-only nouns**: *gens, vacances, fiançailles, funérailles, obsèques, environs, alentours, mœurs, frais, lunettes,
  toilettes, finances, préparatifs, agissements, dires, pleurs, intempéries, législatives, ciseaux, archives, ténèbres,
  arrhes, félicitations, petits-enfants, grands-parents*.
- **Learner forms**: *meilleur, mieux, pire, moindre; ça, cela, ceci; certains, quelques-uns; voilà, voici; bonjour,
  bonsoir, merci, salut*; each personal pronoun form (*je, me, moi, tu, te, toi, il, le, lui, elle, la, on, nous, vous,
  ils, elles, les, leur, eux, se, soi, en, y*); the articles *le, la, les, un, une, des, du*; *moi-même* and the other
  *-même* forms, *eux-mêmes* with its s; *celui-ci, celui-là*.
- **Diminutives** dictionaries list (*fillette, maisonnette*) and *-ment* adverbs.
- **Spelling**: accents and ligatures always; the traditional spelling (*connaître, événement, maître, oignon*), except
  *plateforme* (*plate-forme* merges into it); *clé*, not *clef*; *paie*, not *paye*.

**The lemmatiser's conventions stand.** Function words and contractions that are their own lemma (le, un, du as
the partitive article, des, au, aux as the release files them), pronouns (*se*, *en*, *y*, *on*, *celui*,
*lequel*), plural-only nouns (*gens*, *vacances*,
*lunettes*), lexicalised participles (*fatigué*, *connu*, *intéressant*), *-ment* adverbs (*vraiment*) and
diminutives with their own lemma (*fillette*) are `keep`. A pronominal verb is filed under the plain
infinitive (*lever*, not *se lever*). Don't merge a word into a lemma just because a dictionary lists them
together; merge only when the lemma is clearly broken (a plural, a feminine adjective, a regular feminine noun, a conjugated or
non-lexicalised participle form, a misspelling, a missing accent, a reform spelling, an elided fragment, a
wrongly capitalised common word).

**Proper nouns**, **foreign words**, **abbreviations**, **shape**, **spelled numbers** and **inflected forms**:
as in the flagged rules (place names `pending-names`; famous institutions `keep`; other names drop; established
loans keep; abbreviations and unit symbols drop; inflected forms `merge:` their lemma).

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
14. Demonyms and adjectives from place names follow ru call 9: `keep` for countries, major regions and
   well-known cities (*lyonnais*, *nantais*, *gantois*, *breton*); `drop` small-town ones (*villeneuvois*).
15. A foreign endonym of a place with a French name (*Sevilla*/Séville) `merge:` the French name; a token that is
   only part of a multi-word place name (*Nga*, *Dié*, *Wight*) `merge:` the full name when obvious, otherwise
   `drop`.
16. National sports federations and leagues people name (FFF, LFP, LNR) `keep` as famous bodies; clubs `drop`.
17. Everyday medicines (*aspirine*, *paracétamol*, *ibuprofène*) `keep`; specialist drug names `drop`.
18. A glued or garbled token holding two words `merge:` the content word when one is obvious, otherwise `drop`.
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
24. (2026-12-06, the definitions cleanup) An English or other foreign word `keep`s only when French speakers use it as
   French with this spelling, as a French dictionary lists it (*week-end*, *parking*); otherwise `drop`, even when it
   appears in French text (*country*, *thread*, *guidance*). Real French words `keep`, however informal, vulgar, slangy,
   regional or rare (*nibard*, *pester*, *foultitude*).

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
