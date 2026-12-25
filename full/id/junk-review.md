# id junk review: what was read and decided

The first Indonesian list. Decisions are in `corpora/review/id.tsv`, the rules the reviewers read are
`scripts/review/prompts/id/`, and every word taken off is in `removed.tsv` with its count and the reason. The check follows
`docs/JUNK-CHECK.md`.

The developer asked for new lists after the new lemma models, to "QA check all of the frequency list, removing junk words", and
to proceed without questions where one answer is clearly better (2026-12-24). So the calls below are the building agent's, for
the developer to overrule.

## The count

315,572,189 tokens (HPLT v2.0 `ind_Latn` 315.4M, Tatoeba 153,994), read with `honeyeater_lemma_id` 1.22.0 (98.7 % of words
right on held-out sentences; the app's placeholder 82.6 %). The order had settled at 310.6M tokens: split-half disagreement
1.6 % (top 5k), 2.5 % (10k), 4.1 % (20k), 7.1 % (50k), three checkpoints in a row.

The list is 40,089 entries: the top 40,000 and 89 learnable place and language names that the text rarely has. 2,213 are
multi-word entries.

## What was read

| step | words | result |
|---|---:|---|
| Flagged by the rules, 31 rounds | 86,268 | 59,339 dropped, 15,935 merged, 3,966 kept, 7,028 to the names list |
| Unflagged words that either of two readers doubted | 42,371 | 14,160 dropped, 23,735 merged, 3,258 kept, 1,218 to the names list |
| Every entry not yet read (flagged words kept, units, names) | 10,047 | 1,888 doubted: 215 dropped, 91 merged, the rest kept or places |
| Every removed word that would have made the list, read back | 122,398 | 2,184 looked wrong; about 800 were put back |
| Removed words the labelled sentences hold as words of their own, or that other spellings had been merged into | 538 | 238 put back |
| Entries that differ only in capitals, hyphen, space or accent | 1,500 groups | about 1,470 second spellings merged |
| Headwords never written that way in the text | 958 | 51 merged, the rest right (official spellings, verbs written in the passive) |
| Places the names list had not seen | about 8,000 | two reviewers and an adjudicator, in Honeyeater `reference/learnable-names/review/id.tsv` |

Two readers read every one of the 40,000. The two checks after the reading found what it had missed: reviewers had dropped about
200 loans and everyday acronyms (*meeting*, *random*, *follower*, *Polres*), and the lemmatiser gives one word two entries when
a name or a lower-case acronym confuses it (*Jakarta* / *jakarta*).

I read 60 random words from each band of 10,000 of the finished list, and the first 900. Two junk entries turned up
in checks around that (*huawei#page*, *mie#flower*) and are gone; the random words had none.

## Calls the developer may want to change

1. **Online gambling pages are left out of the count** (a fifth of the web text; `docs/DECISIONS.md`).
2. **English loans stay when Indonesian writers use them** (*meeting*, *show*, *follower*, *request*), even beside an
   Indonesian word. English words met only in English phrases go. The line is a judgement, and two pairs of reviewers often drew it
   differently; where they split, the loan stayed.
3. **Acronyms an adult meets in the news, at school or at work stay** (*Polres*, *PPAT*, *BKN*, *UNBK*), ministries and ministers
   included. Those of one trade go (*PPOB*, *PLTP*).
4. **Everyday short forms of a verb go to the active verb** (*ambil* to *mengambil*, *beri* to *memberi*), except the ones the guide lists
   as words of their own (*jadi*, *minta*, *buka*).
5. **When a word has two spellings, the one the lemmatiser gives most often stays**, even where KBBI prefers the other (*budidaya*,
   *orangutan*, *pesepakbola*). The app would match nothing with the other. Capitals follow the dictionary.
6. **Military and police ranks** stay as acronyms (*bripka*, *serda*), like *kapolres*. Three keep their full names instead:
   *komisaris besar*, *letnan kolonel*, *letnan jenderal*.
7. **Places**: short province names (*Jatim*, *Jabar*) and countries (*Korsel*) are learnable; so are historical kingdoms and world
   landmarks; long forms (*Pulau Jawa*) are ignored beside the bare name; two established names of one place are both learnable (*Afganistan*, *Afghanistan*), a variant that differs only in a hyphen or space is not.
8. **Universities** beyond UI, UGM and ITB stay when nationally known (*Unhas*, *Padjadjaran*).
9. **Slurs and sex-trade spam** are out; the words met in ordinary reading stay.

## Known limits

- A merge corrects this list, not the reader: until the next lemma release a word filed wrongly in an article matches nothing.
  `lemmatiser-fixes.tsv` has every merge, classified by `lemmatiser_fixes.py`. The largest groups are capitals, verbs
  filed under an invented meN- form (*memkunyah*), and misspellings.
- Release 1.22.0 sometimes copies a homograph key to an unrelated word (*kawah#time*, *melon#time*, *huawei#page*): 25 or so, all merged here.
  Homograph keys that are real: *kali*, *hak*, *halaman*, *bunga*, *seri*, *apel*.
- *himpun* loses its *-pun* in the release (*him*).
- The release files the city *Serang* under the verb *menyerang*. The list was corrected on 2026-12-25
  (`scripts/correct_id_serang.py`): 224 of 358 sampled *serang* are the place, so 5,798 of the 9,267 counted moved to a new
  entry *Serang*. It is an estimate, good to about 5 points either way. *Tigrinya*, cut to *tigri*, is listed under its own
  name. The app still reads both wrongly until the next release learns them.
- `learnable-multiword-names.tsv`: learnable places of two or more words that the release does not make a unit yet.

`tools/` and `names-review/` hold the scripts as run; their paths are this build's.
