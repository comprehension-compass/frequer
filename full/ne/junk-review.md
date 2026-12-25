# ne junk check (2026-12-24)

The first Nepali list: 30,000 entries counted in 141,233,183 tokens (HPLT v2.0 `npi_Deva` 141.2M, Tatoeba 28,445)
through lemma release 1.19.0, checked as [docs/JUNK-CHECK.md](../../docs/JUNK-CHECK.md) says. Every entry of the final
list was read by two readers; every suspect went through two reviewers and an adjudicator.

| step | entries read | keep | drop | merge |
|---|---:|---:|---:|---:|
| `every`, positions 1-40,500 (round 1) | 40,500 | 2,538 | 11,449 | 7,585 |
| rounds 2 to 9: words pulled up by the removals | 18,149 | 1,059 | 7,572 | 5,327 |
| round 30: the next 31,115 | 31,115 | 993 | 14,414 | 10,514 |
| rounds 31 and 32: words pulled up again | 348 | 80 | 72 | 28 |
| look-alikes: one word in two spellings (5 passes) | | | | 3,586 |
| removed words, read back (3 passes) | 60,504 | 799 | 27 | 113 |
| second check: removed words the labelled sentences use | 288 | 16 | 1 | 1 |
| second check: near look-alikes, and the words pulled up | | | | 1,725 |

More than 90,112 different entries were read. `removed.tsv` lists the 61,134 lemmas taken off that are at least as frequent as
the last word on the list: 32,997 dropped, 28,046 counted under another word, 91 spelled numbers.
`load_lemmas ne --dry-run`: 30,000 ranked, 0 skipped.

## Why the list ends at 30,000

The other languages have 40,000 (developer, 2026-12-05). Nepali text on the web is thinner and spelled in many ways.
In round 30, about 6,300 of 31,115 entries were real words, one in five, and most of the rest were misspellings of words
already on the list. The 30,000th word was seen 19 times (15 after the second check). Going to 40,000 means reading about 50,000 more entries, or
counting more text first (about an eighth of the HPLT file was counted). The agent stopped there; the developer can overrule it.

**Counting stopped before the usual rule.** Split-half disagreement on the finished list's decisions: 2.0 % at 5,000,
2.4 % at 10,000, 4.1 % at 20,000, 8.6 % at 30,000. The rule's 50,000 figure (23 %) measures words that never ship.

## What was new in this check

- **Spelling.** Nepali print spells one word in several ways, so a list can hold a word twice and still pass two
  readers. `tools/look_alikes.py` groups entries that differ only in vowel length, nasal marks, ब/व and श/ष/स, and
  `tools/read_look_alikes.py` has two readers say which are one word. It found 3,586 after the ordinary review.
- **The spelling the app writes wins.** A headword the lemmatiser never gives matches nothing in the app. The guide's
  settled spellings (§11.3) and the training lemmas decide which spelling stays (`tools/settled_spellings.py`).
- **Merges can chain** (a → b, later b → c, or a → b and b → a). `tools/chains.py` resolves them after every round.
- **Counts moved, not recounted.** Release 1.27.0 corrects 246 forms the `paradigm` rule had filed wrongly.
  `tools/move_counts.py` moved those counts (0.44 % of tokens changed by the rule in all, nearly all rightly).
- **Lost answers.** Screeners sometimes write a tab as the two characters `\t`; those answers were being dropped. Fixed
  in `screen.py`, and the affected batches were read again.
- **Loans.** A dropped loan came back only when both of the cold readers of the removals named it.

## The second check (2026-12-24)

The coordinator asked for two checks that had found faults in Russian.

- **Labelled sentences** (`tools/labelled_check.py`): 288 removed non-names are used twice or more as their own headword in
  the train, gold and held-out finals. Two readers saw each with its sentences. 16 went back on the list (*जाती* "good" had
  been folded into *जाति* "caste"; *खनिनु* "to pour down" into *खन्नु* "to dig"; *हिले* "muddy" had gone as a town name), one was
  folded into the right word (*काहीँ* → *कहिलेकाहीँ*) and one dropped. The rest were second spellings, fragments or
  English words that stay off.
- **Near look-alikes** (`tools/near_pairs.py`): the first check only joined entries equal under one letter table. This one
  also takes doubled and aspirated letters, spaces and hyphens, a last vowel, and one letter of difference. Two readers
  read 11,297 pairs; two stricter ones confirmed that each find is one word, not two related ones. 1,545 entries were second
  spellings (*भिडिओ* / *भिडियो*, *प्रधान मन्त्री* / *प्रधानमन्त्री*, *हेलिकोप्टर* / *हेलिकप्टर*), and about 180 more among the words that moved
  up. The spelling the labels use most stays, else the more frequent one. Every word that moved up was read, and compared
  until a pass found two.
- **Not yet in the release.** Release 1.27.0 still gives these second spellings for the texts that write them: about 400,000
  tokens, 0.3 %, which the app would treat as words off the list. `lemmatiser-fixes.tsv` has them for the next release,
  which should come before Nepali is switched on.

## My own look

50 random entries from each band of 10,000. 1-10,000 and 10,001-20,000: nothing wrong. 20,001-30,000: one wrong entry,
*यी* (a form of *यो*), now merged.

## Files

- `removed.tsv`: every word taken off, with its count, where the count went and why. To put one back, set its line in
  `corpora/review/ne.tsv` to `keep` and build again.
- `lemmatiser-fixes.tsv`: first the lemmas 1.27.0 still gives and the list spells or files otherwise (about 400,000 tokens,
  0.3 %), then the merges it already has.
- `convergence.md`: the count. `tools/`: the scripts named above, as run (their paths are this build's).

## Open questions (settled on precedent; the developer can overrule)

1. World-famous foreign cities and universities, Indian state capitals: kept only when a household name in Nepal.
2. English loans with a common Nepali word (*स्यालरी* for *तलब*) went; established ones stayed.
3. *इकमर्स* and *इरिक्सा* are listed without their hyphen, because the app's Nepali letter pattern has none, while
   release 1.27.0 writes them with one. Fix the release's two rows next time.
