# ar (Modern Standard Arabic): the first list, and how every entry was checked

2026-12-24, lemma release 1.24.0 (honeyeater-lemmatiser #56, #57), runtime Honeyeater `089b1f989`.
`snapshots/ar.json`: **29,642 entries** (sha256 `82ed55c6c9af`), 184,765,367 tokens in 458,926 documents (HPLT v2
184.4M, Tatoeba 0.34M). `load_lemmas ar --dry-run`: 29,642 ranked entries, 0 skipped, 4,193 unit headwords (26
constructions), 12 homograph keys. Honeyeater has no `ar` Language row yet, so the dry run used a local one with the
pattern in `corpora/ar.yaml`.

## The count

Five machines, one HPLT file each (`--part i/5` through the shared folder). It stopped by the rule, 3 of 3 full-mix
checkpoints: split-half 4.5 % at 20k and 9.1 % at 50k (`convergence.md`).

## Why 29,642 and not 40,000

Every real word counted 20 times or more is on the list. The Arabic lemmatiser has to write vowels the text leaves
out. It is right for 95 % of running words, but a rare word it never saw often comes out with wrong vowels, so
past rank 25,000 nine in ten entries are misspellings of words already on the list. Those were merged into the right
word (56,072 merges in all, 3.5 % of all counted words) and nothing real is left to fill the places they held. A deeper
count would add more misspellings than words.

## What was read

| step | read | decided |
|---|---:|---|
| Five passes while the count grew, each on the entries that were new to the window | about 113,000 | 87,600 decisions |
| Every entry of the final list, two readers | 32,557 | 3,825 suspects; 3,347 decided again (679 only had a wrong tag or an opening sukūn, which are no faults) |
| New arrivals, until a pass brought none | 591 | 82 decided |
| Removed forms counted 30 times or more, two readers | 55,051 | 3,354 decided again, 972 changed |
| Entries with the same letters as a more frequent entry | 2,280 | about 1,000 merged, with the pairs below |
| Entries nearly the same but for a long vowel or a hamza (loans: بَنْغْلَادِيش written five ways) | 493 and 30 phrases | about 330 merged |
| Removed lemmas the labelled sentences use twice or more, names aside | 142 | about 50 put back |

116,359 different entries were read, and every entry on the final list was read by two readers. In the end: 5,647 keeps,
30,150 drops (mostly names), 56,072 merges. The removed forms counted 20 to 29 times (22,000) were not read back a
second time; two readers had agreed on each, or an adjudicator had decided it.
`removed.tsv` holds every removed form at least as frequent as the last word on the list.

**The orchestrator read 50 random entries from each band of 10,000**: no names, no broken words; two doubtful
(مْيُونِخ, a second spelling of Munich, merged since; يَعْسُوب "dragonfly", a real word tagged as a verb).

## Calls

All under the standing instruction to settle what has a clearly better option; the developer can overrule any.

1. A word with a pronoun written on is never an entry.
2. The name of a language is its own noun (guide §14.3): عَرَبِيَّة, فَرَنْسِيَّة stay beside the adjectives. The reviewers had
   merged some into the masculine.
3. Nouns in ى carry no tanwin (guide §14, مُسْتَوَى, مَعْنَى). The model writes both مَعْنَى and مَعْنًى; 97 entries were
   joined.
4. Set phrases a front word is written onto (بِسُرْعَة, بِسَبَبِ) are the release's units and stay.
5. Two vowellings of one word merge into the one dictionaries give first; two spellings of a loan into the more
   frequent.
6. Loans keep the guide's vowelling, with a sukūn on the first letter (بْلَاسْتِيك).
7. Dialect words drop (عايز, اللي, إزاي), as the guide covers the standard language. Loans written in everyday Arabic
   but with a standard word beside them (شَات, سِيرْفَر) drop too: the closest call, worth a look.
8. Places are decided in review (no `reference/learnable-names/ar.json`): countries, capitals and well-known cities stay,
   small towns and districts drop.
9. *The eleventh* is حَادِيَ عَشَرَ, as the labelled sentences and the release write it and as ثَانِيَ عَشَرَ is; the first
   build had it as حَادِي عَشَر. Its first word counted alone (*الحادية*) goes to حَادٍ (corrected 2026-12-24, after #16; `report.md`
   is the first build's).

## For the next lemma release

`lemmatiser-fixes.tsv` (made by `lemmatiser_fixes.py`): 50,470 wrong lemmas with the right one, 6.4 million of the
184.8 million words counted. The merges correct the list but not the reader, which still writes the wrong headword.
Loading them into the word speller's respelling table would correct the app too.

Where the forms of one wrong lemma belong to several words, the count went to the largest; the reviewers noted these
in about 19,000 `# question` lines, nearly all of this kind. No new class of question for the developer.
