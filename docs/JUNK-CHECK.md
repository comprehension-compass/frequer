# Junk check: reading every word of a frequency list

What counts as junk on a learner's frequency list, and how a finished list is checked before it goes to Honeyeater.
It applies to every language. The developer asked for it on 2026-12-24: "calculate new frequency lists, then QA check
all of the frequency list, removing junk words". The commands and the reasons behind them are in
[PLAYBOOK.md](PLAYBOOK.md) §4 to §9; this file is the short version, plus what is new: **every entry is read, not
only the ones a rule flagged**, and **every removed word is kept in a file**.

The list is what the app teaches. Anything on it can be learned, and anything off it is ignored. So a junk word is a
fault a learner sees, and a real word left off is a fault too.

## What counts as junk

| class | what to do | example |
|---|---|---|
| Not a word: garbled text, codes, doubled words, spam templates | drop | *вавав* |
| A fragment: a cut-off or glued piece | merge into the real word if it is obvious, else drop | es *jugabl* → *jugable* |
| A wrong lemma: an inflected, misspelt or wrongly capitalised form filed as a headword | merge into the dictionary form | ru *горшочка* → *горшочек* |
| A foreign word that is not an established loan | drop | *the*, *airport* on a Spanish list |
| A name: people, characters, brands, products, small companies, titles | drop | *Том*, *Мэри* |
| A symbol, unit sign, abbreviation or single letter that is not a word | drop, or merge into the full word | *кг*, *руб* |
| A spelled-out number the app does not teach | drop | *сорок два* |
| Adult spam jargon and slurs | drop | |

**Not junk, so keep:**

- A word dictionaries list as its own headword and learners learn as a separate word. Do not reduce words to a root
  (developer, 2026-12-24, for all languages).
- What the lemmatiser guide gives its own lemma, in its current version (honeyeater-lemmatiser `guides/GUIDE.md`).
  The guide wins over an older review decision.
- Established loans, everyday acronyms, nationally famous institutions, holidays, planets, deities.
- The model's own entries: phrases and constructions, keyed homographs (`орган#organ`). Remove one only if it is
  clearly broken.
- Places are decided by Honeyeater's reviewed list, `reference/learnable-names/<lang>.json`, not here
  (`pending-names`). Chinese places are decided in review.
- A real word that is rare, technical or dull. Frequency already decides how early a learner meets it.

Each language's binding detail is in `scripts/review/prompts/<lang>/` (`rules-flagged.md`, `rules-unflagged.md`,
`screener.md`). Read them against the current guide before starting: a guide rule that has changed since they were
written must be updated there first. A new class of question goes to the developer.

## How the check runs

Commands run as in `scripts/review/README.md`; `$C` is the language's config.

1. **Build and flag.** Count with the new lemma model, then `route.py $C`. Earlier decisions in
   `corpora/review/<lang>.tsv` apply again by themselves. Review what the rules flag until nothing is pending
   (PLAYBOOK §5).
2. **Read every entry.** `screen.py $C every --pool every --to <list length + 500>`. Two readers each see every
   entry, including the flagged ones, the ones an earlier review kept and the model's own entries. Neither sees the
   other's answers or the earlier decision. Anything either one lists is a suspect.
3. **Decide the suspects.** `examples.py` with `--only-file` and `--notes`, then `review.py --rules
   rules-unflagged.md`: two reviewers with example sentences, and an adjudicator where they differ. Read the agreed
   merges and a sample of the drops yourself before `--adjudicate`. Apply with `collect.py --redecide`, because
   this check is meant to correct older decisions.
   In a language with loose spelling, then look for one word listed in two spellings: two readers judge the entries
   that differ only in letters people confuse (ne: 3,586 found after the ordinary review, `full/ne/tools/`).
   Compare loosely as well: doubled and aspirated letters, spaces and hyphens, a last vowel, one letter of difference (ne: about
   1,700 more, `full/ne/tools/near_pairs.py`). Then count the removed words that the labelled sentences use as their own headword
   twice or more, and read those again with their sentences (`full/ne/tools/labelled_check.py`; ne: 16 of 288 came back).
4. **Read the new arrivals.** Every removal pulls a word up from below the cut. Run `route.py` again and screen
   again under a new name with `--skip-read every`, which reads only the entries nobody has read. Repeat until a pass finds nothing pending and every entry has been read.
5. **Read the removals.** `screen.py $C removed --pool removed` lists removals that look wrong, such as an old merge
   that today's guide no longer allows. Decide them as in step 3 and apply with `--redecide`.
6. **Check what readers miss.** Four quick checks, each found faults on the Russian list after every entry had been
   read: (a) count how often the lemmatiser's committed labels (`train`, `gold` and `heldout` `final` files) give each
   removed lemma its own lemma, and review every removed non-name with two or more, because an old merge may predate the
   guide (ru *тебя*, *нужен*); (b) compare entries without capitals, hyphens and accents (and, for ru, without the э/е difference and the -ый/-ой ending), and review the pairs, keeping
   the spelling the lemmatiser writes most often (ru *Пермь* / *пермь*); (c) read the most frequent removals yourself; (d) check
   every entry with a `#` against the lemmatiser's `registry/<lang>.tsv`: a key that is not listed there for that
   word is invented, so merge it into the bare word (ru *полка#link*).
7. **Prove that it is complete.** Every lemma on the built list is in the `input.txt` of a finished screen.
   `load_lemmas --dry-run` skips 0. Then look yourself at 50 random entries from each band of 10,000 and say what
   you found.

## What is recorded

- `full/<lang>/removed.tsv`: every removed lemma at least as frequent as the last word on the list, with its count,
  what happened to it, where the count went, the reason and how it is written. `route.py` writes it; copy the final
  one. To put a word back, set its line in `corpora/review/<lang>.tsv` to `keep` and build again.
- `corpora/review/<lang>.tsv`: the decisions themselves, one block for each round.
- `full/<lang>/junk-review.md`: how many entries were read, suspected, dropped, merged and restored, and the open
  questions.
- `full/<lang>/lemmatiser-fixes.tsv`: merges that come from a wrong lemma, for the next model.
