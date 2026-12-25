# fi junk review: what was read and decided

The record of the Finnish review (`docs/PLAYBOOK.md` §5, `docs/JUNK-CHECK.md`). Decisions are in `corpora/review/fi.tsv`; the
rules the reviewers read are `scripts/review/prompts/fi/`; every removed word is in `removed.tsv`, with its count and the reason.

The developer asked for new lists after the new lemma models, and to "QA check all of the frequency list, removing junk words"
(2026-12-24), and to settle questions with the recommended answer. So the calls below are the building agent's, for the
developer to overrule, except where a rule from another language already bound.

## The count

241,629,746 tokens, read with `honeyeater_lemma_fi` 1.26.0 (96.7 % of words right on the test sentences, 95.7 % in the release before).
The order had settled at 211M tokens: split-half disagreement 2.0 % (top 5k), 3.0 % (10k), 4.1 % (20k), 8.6 % (50k), three
checkpoints in a row. The rest are shards the helper machines had already finished.

Left out of the count, because they swamped it: adult-site, online-casino, quick-loan, hotel and flight pages, and Wikipedia's
section edit links (`docs/DECISIONS.md` §Corpus and counting).

## What was read

A first review ran on an earlier count (rounds 1 to 7); its decisions are in the same file and carried over. On the final count:

| step | words | result |
|---|---|---|
| Flagged by the rules, rounds 8 to 14 | 2,723 | decided with example sentences until nothing was pending |
| Every entry of the list, two readers | 40,500 | 5,190 doubted |
| Doubted entries still on the list, rounds 20 and 21 | 3,823 | round 20: about 1,807 merged, 803 kept, 375 dropped, 244 to the names list |
| Entries that differ only by capitals, hyphens or spaces | 421 | one entry per word |
| New arrivals read, until nothing was new | 4,655 | doubted ones decided the same way |
| Every removed word that would have made the list | 14,892 | 414 looked wrong and were decided again |
| New place names | 148 | 23 more learnable (Honeyeater #1280) |
| Entries whose own spelling is not among their written forms, or tagged as verbs but not written as one | 2,599 | about 260 merged or dropped, nearly all broken stems |
| Removed words the labelled sentences hold as words of their own, and spelling twins that differ by accents | 88 | about 30 put back |

**The list**: `snapshots/fi.json`, 40,331 entries: 40,000 words, and 331 names that Honeyeater's reviewed names list appends
below them (163 of those were never counted). Two readers read every one of the 40,000. Honeyeater's `load_lemmas fi --dry-run`,
on a scratch database with a Finnish language row made from `corpora/fi.yaml`, takes them all, 0 skipped. `removed.tsv` holds
15,080 words that would otherwise have made the list: 11,337 dropped and 3,743 merged.

**The last two checks found what the reading missed.** In 240 random words of the first build, two were broken stems (*orvo* for
*orpo*), so every entry that could be broken the same way went through the full review. *kirko*, *hitaa* and *kysymyksi* had passed
both readers. The labelled sentences then showed that adverbs such as *erinomaisen*, *valtavan* and *ehkäpä*, words of their own
in the guide, had been merged away. In 240 random words of the build after that, two were wrong (*toise*, and *jokaikinen* beside
*joka ikinen*), both fixed. Expect a few broken words per thousand still.

## Calls the developer may want to change

1. **Abbreviations go to their full word** where it is obvious: *Oy* to *osakeyhtiö*, *mm* to *muun muassa*, *n* to *noin*. Those
   without one obvious word are out (*oyj*, *ry*).
2. **Everyday acronyms are lower case, one entry each**: tv, cd, pc, dna, alv. Others keep capitals: EU, USB, PDF.
3. **Institutions people know by name stay** (Kela, Yle, THL, Nokia, Posti, the best-known leagues). Clubs, events, TV formats and
   regional bodies are out.
4. **Spoken forms go to the standard word** (*mä* to *minä*, *eka* to *ensimmäinen*, *just* to *juuri*).
5. **Month ranges** (*tammi-maaliskuu*) are out; each month is in.
6. **Slurs are out as a class; ordinary swear words stay.**
7. *Kalevala* stays although titles of works are out, because Finnish texts refer to it constantly.
8. *pc*, *korkein hallinto-oikeus* and *diakonissalaitos*: two rounds had merged the two spellings into each other. Settled by hand
   on the lower-case one, which is how Finnish writes them.

9. **A word the review rejected never returns through a name.** The lemmatiser files *Po* under *p* and *Abidjan* under *abidja*; the
   names rule used to put those lemmas on the list. The name itself is now listed instead (`docs/DECISIONS.md` §What is on the list).
10. *tagi* over *tägi*, *t-paita* over *T-paita*, *brunetti* over *brunette*: the commoner or Finnish spelling stands.

## Known limits

- Some counts mix two words, because the lemmatiser files both under one: *golf* (the sport and the car), *Lahti* and *lahti*,
  *suomi* (the language) with some uses of the country, *la* (Saturday) with stray syllables. The entry is right; its rank is approximate.
- A merge corrects this list, not the reader. `lemmatiser-fixes.tsv` lists every merge, classified by `lemmatiser_fixes.py`, as
  input for the next lemma release. The largest groups are capitals (a heading or sentence start kept its capital), -minen
  nouns and participles filed as words of their own, and short forms (*sit*, *n*).
- 61 names of more than one word (*Costa Rica*) are not on the list, because the lemmatiser does not join them yet
  (`learnable-multiword-names.tsv`).
