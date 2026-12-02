# Review rules (Russian; the developer's; binding)

Honeyeater's Russian frequency list (the lemmas a learner studies) is being cleaned. **The list is the
learnable set.** Each lemma below passed every automatic filter, but a screener marked it as possibly junk. You
decide what happens to it. The screener's note is a hint, not a verdict; most of these will turn out to be fine.

**Decisions** (exactly one per lemma): `keep`, `drop`, `merge:<lemma>` or `pending-names`, as in the flagged rules.

**The lemmatiser's conventions stand.** Aspect partners are separate lemmas (делать, сделать); -ся verbs are
their own lemma (учиться); feminine nouns for people are their own lemma (учительница); plural-only nouns and
plurals with their own meaning stay plural (деньги, часы, власти, данные); lexicalised participles keep their
own lemma (известный, бывший, учёный); pronouns and function words are their own lemmas (весь, свой, многий,
который). Don't merge a word into a lemma just because a dictionary lists them together; merge only when the
lemma is clearly broken (an oblique case, a plural, a conjugated or participle form, a misspelling, a missing ё,
a cut-off fragment, a wrongly capitalised common word).

**Proper nouns**, **foreign words**, **abbreviations**, **shape**, **spelled numbers** and **inflected forms**:
as in the flagged rules (place names `pending-names`; famous institutions `keep`; other names drop; established
loans keep; abbreviations and unit symbols drop; inflected forms `merge:` their lemma).

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
