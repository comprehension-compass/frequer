# Review rules (French; the developer's; binding)

Honeyeater's French frequency list (the lemmas a learner studies) is being cleaned. **The list is the
learnable set.** Each lemma below passed every automatic filter, but a screener marked it as possibly junk. You
decide what happens to it. The screener's note is a hint, not a verdict; most of these will turn out to be fine.

**Decisions** (exactly one per lemma): `keep`, `drop`, `merge:<lemma>` or `pending-names`, as in the flagged rules.

**The lemmatiser's conventions stand.** Function words and contractions that are their own lemma (le, un, du as
the partitive article, des, au, aux as the release files them), pronouns (*se*, *en*, *y*, *on*, *celui*,
*lequel*), feminine nouns for people (*étudiante*, *actrice*), plural-only nouns (*gens*, *vacances*,
*lunettes*), lexicalised participles (*fatigué*, *connu*, *intéressant*), *-ment* adverbs (*vraiment*) and
diminutives with their own lemma (*fillette*) are `keep`. A pronominal verb is filed under the plain
infinitive (*lever*, not *se lever*). Don't merge a word into a lemma just because a dictionary lists them
together; merge only when the lemma is clearly broken (a plural, a feminine adjective, a conjugated or
non-lexicalised participle form, a misspelling, a missing accent, a reform spelling, an elided fragment, a
wrongly capitalised common word).

**Proper nouns**, **foreign words**, **abbreviations**, **shape**, **spelled numbers** and **inflected forms**:
as in the flagged rules (place names `pending-names`; famous institutions `keep`; other names drop; established
loans keep; abbreviations and unit symbols drop; inflected forms `merge:` their lemma).

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
