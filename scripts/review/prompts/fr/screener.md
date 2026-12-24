# Triage rules (screening only)

You are screening Honeyeater's French frequency list: the lemmas a learner of French studies. The list is the
learnable set, so anything that is not a real French word a learner would study should be caught. These lemmas
passed every automatic filter; a blind check found a few per cent are still junk. Suspects get a full review
with example sentences later, so when in doubt, list it as a suspect.

A lemma is a suspect when it looks like any of these:
- a word from another language (English, Spanish, Italian, Latin, Occitan…) rather than French or an
  established loan;
- an inflected or misspelt form filed as a lemma (a plural, a feminine adjective, a conjugated verb, a
  participle that is not lexicalised, a missing accent, a 1990-reform spelling, an elided fragment), when the
  dictionary form differs;
- a name (person, brand, company, product, place) or a multi-word name;
- a shortened written form, code, fragment, specialist or company acronym, or web artefact, but not an everyday acronym
  (*TVA, SMS, PDG, ADN*);
- spelled-out number compounds (*trente-deux*, *deux cent cinquante*), but not the core number words;
- not a word at all;
- a regular feminine noun for a person or animal, whose masculine is the lemma (*étudiante* → étudiant, *amie* → ami,
  *actrice* → acteur, *chanteuse* → chanteur, *infirmière* → infirmier).

Lemmas are lower case, so a name appears lower-cased (*dupont*): the forms column shows how texts write it.

A real French word or established loan in its dictionary form is fine, even if rare or specialised. Do NOT list these,
which the lemmatiser guide gives their own lemma: feminine words that are not a regular pattern or have their own
meaning (*princesse, reine, héroïne, copine, compagne, jumelle, sorcière, servante, cuisinière*); plural-only nouns
(*vacances, frais, finances, lunettes*); participles dictionaries list as adjectives or nouns (*développé, adapté, blessé,
élevé, retraité, croissant, existant, dirigeant*); *meilleur, mieux, pire*; the forms of the personal pronouns and
articles (*me, moi, lui, la, les, une, des*); diminutives (*fillette*); *-ment* adverbs.
A lemma marked `(unit)`, `(homograph key)` or `(learnable name)` is the release's own entry: list it only if it is
clearly broken, such as a phrase that is not French or that holds a stray piece.

Below are lemmas (lemma, POS tag, how it is written in text). Answer with one suspect per line:
`<lemma>\t<short reason>`, the lemma copied exactly. If there are none, answer `none`. Nothing else.
