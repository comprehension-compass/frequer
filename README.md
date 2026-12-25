# honeyeater-frequer

Builds the per-language **top-50k lemma frequency snapshots** that
[Honeyeater](https://github.com/amyandpotatoes/honeyeater) loads
(`reference/lemmas/<lang>.json`, `manage.py load_lemmas`). It is the 2025
Spanish-only `frequer` rewritten per `docs/plans/custom-lemmatisers-and-units.md`
§7 / §7.1 (the repository is to be renamed `honeyeater-frequer`).

Nothing here lemmatises on its own. Every sentence is counted through **the
runtime**: the production backend segments it, and the production sentence stage
(`nlp.sentence_stage.analysed_sentences`, the batched core the article pipeline runs; a
shard's lines are one stream, so each model runs once per batch of 64 sentences)
tokenizes it, asks the language's `honeyeater-lemma-<lang>` release for a lemma and
UPOS per token and for its units, spells numbers out, and merges the units into
occurrences. frequer only hands the stage the release: where the app fetches the
pinned wheel from R2, frequer gives it a `SentenceLemmatiser` over a locally
installed wheel, so a release can be counted before it is pinned. A snapshot is
therefore the same lemma identity the article pipeline emits (the pinning contract
in `reference/lemmas/README.md`).

The same pass counts **co-occurrences** (lemma n-grams, verb pairs, marginals) and
scores them into a table the unit detector can read and a queue of associated
combinations the unit list lacks, for the next labelling pass (§Co-occurrence).

**Building a list for a language, start to finish: [docs/PLAYBOOK.md](docs/PLAYBOOK.md).** Every settled ruling,
with its date, rationale and where the code enforces it: [docs/DECISIONS.md](docs/DECISIONS.md).
`python -m frequer pipeline <lang>` shows where a language stands and what to check next.

## Layout

```
corpora/<lang>.yaml   manifest: sources, licences, hygiene, checks, pilot caps, observed token counts
frequer/              the package (see below)
tests/                pytest: dispersion measures and the shard merge (the pure cores)
pilot/<lang>/         committed pilot reports (report.md, perf.json); no counts, no snapshots
docs/                 PLAYBOOK.md (the procedure), DECISIONS.md (the rulings)
scripts/review/       the review runner: two reviewers and an adjudicator per lemma, prompts as versioned files
scripts/remote-part.sh  a distributed part's setup, count and ship
legacy/               the 2025 scripts and data, kept for provenance
```

`legacy/` holds the original Spanish-only `frequer.py`, `frequer-post-processor.py`,
`create_model.py`, `nonlowerlemma.py` and the data directories `final-lists/`,
`frequer-output/`, `review-ouput/`. They are **kept for provenance, not run**:
Honeyeater's current `es` snapshot was rebuilt on 2026-10-06 from
`legacy/final-lists/en-es_paracrawl_lemmatized_freq_filtered_20250502_013410.json`
(`reference/lemmas/build_es_snapshot.py`). `notes.md` at the top level records the
original post-processing ideas the review report now carries on.

### Modules

| module | role |
| --- | --- |
| `config.py` | typed manifest (pydantic): per-language data, never code branches |
| `sources.py` | resumable HTTP stream, zstd/gzip/bz2, HPLT JSONL and TSV readers |
| `hygiene.py` | length/alpha/stripped-link `GAP`, exact + normalised-line dedup, py3langid (with `langid_aliases`), Simplified-only (`simplified_only`: OpenCC `t2s`) |
| `shards.py` | cut a stream into fixed-size shards; done-markers; skip finished shards |
| `runtime.py` | load the backend and lemma release outside the app; run the sentence stage |
| `counting.py` | the worker: runtime -> per-shard counts file and co-occurrence file |
| `counts.py` | shard accumulator, file format, **merge** (pure) |
| `dispersion.py` | Gries' DP, Juilland's D, chance-corrected D (pure) |
| `ranking.py` | the configurable score |
| `merge.py` | two-pass merge of all shard files, consistency checks |
| `snapshot.py` | snapshot JSON (existing schema + provenance header) and dispersion sidecar |
| `checks.py`, `compare.py`, `report.py` | the review report |
| `cooc.py` | co-occurrence items per sentence, shard file, streaming merge (pure) |
| `assoc.py` | association measures (PMI, NPMI, signed G2, min over splits) and the scored table (pure) |
| `combos.py` | compaction, final merge, the shipped table, the unit-list comparison and the labelling queue |
| `run.py`, `build.py`, `cli.py`, `perf.py` | orchestration, build, commands, throughput table |
| `pipeline.py` | `frequer pipeline`: the read-only stage checklist and the licence rule |
| `propn_usage.py` | article/adjective evidence for proper nouns where case says nothing (de) |
| `converge.py`, `checkpoint.py` | per-shard convergence checkpoints, split-half stopping rule, calibration (pure core tested) |
| `forms.py`, `forms_run.py`, `select.py` | the **form inventory** and candidate selection (below) |
| `patch.py` | `frequer patch`: correct finished counts for a fixed lemma release by swapping the lines that hold given strings (below) |

## Running it

Run with the Honeyeater backend's interpreter, from `honeyeater/backend`, with
`PYTHONPATH=.` plus this repository and the directory holding the installed lemma
wheels:

Count through a **pinned checkout**, not a working tree another session may be editing: a
detached worktree at the commit to record (`git -C honeyeater worktree add --detach /tmp/he-<sha> <sha>`),
run with the main checkout's `backend/.venv` interpreter. The header records the commit and
refuses to merge shards counted at another one.

```bash
cd /path/to/honeyeater-worktree/backend
export PYTHONPATH=.:/path/to/frequer:/path/to/wheel-site
export OMP_NUM_THREADS=1                       # one core per worker
export FREQUER_DEPS=/path/to/extra-deps        # zstandard (required), wordfreq (optional)
uv pip install --python .venv/bin/python --target "$FREQUER_DEPS" zstandard wordfreq

# the lemma wheel: built by honeyeater-lemmatiser's model/package.py, installed with
uv pip install --python .venv/bin/python --target /path/to/wheel-site --no-deps honeyeater_lemma_es-<v>-py3-none-any.whl

python -m frequer pilot es --data-dir /big/disk --workers 3 \
    --lemma-dir /path/to/wheel-site/honeyeater_lemma_es --wheel honeyeater_lemma_es-<v>-py3-none-any.whl
python -m frequer count es --data-dir /big/disk --workers 8     # the full corpus, resumable
python -m frequer build es --data-dir /big/disk --out-dir out/es --score frequency   # --scope pilot labels a pilot build
python -m frequer sync-manifest es --counts-dir /big/disk/es/counts
```

**Full run with convergence checkpoints** (the 2026-11-01 runs). From a fresh clone of this repository
(branch `uplift`) and a pinned honeyeater worktree, with the wheel installed as above:

```bash
cd /path/to/honeyeater-worktree/backend
export PYTHONPATH=.:/path/to/frequer:/path/to/wheel-site FREQUER_DEPS=/path/to/extra-deps OMP_NUM_THREADS=1
W=/path/to/honeyeater_lemma_es-1.5.0-py3-none-any.whl
# count; takes a checkpoint as shards finish and stops itself once the list has converged
python -m frequer count es --data-dir /big/disk --workers 4 --checkpoints --out-dir out/es \
    --lemma-dir /path/to/wheel-site/honeyeater_lemma_es --wheel $W
# then the final snapshot, sidecar, co-occurrence table and queue, and the report (with the convergence table)
python -m frequer build es --data-dir /big/disk --out-dir out/es --score frequency \
    --lemma-dir /path/to/wheel-site/honeyeater_lemma_es --wheel $W
# validate against a migrated local database, from the same worktree
python manage.py load_lemmas es --dry-run --path out/es/es.json
```

`count` is resumable with the same command (checkpoints already taken are kept). `python -m frequer
checkpoint es --data-dir /big/disk --out-dir out/es` takes the due checkpoints by hand (e.g. for a count
started without `--checkpoints`) and prints the decision.

```bash
python -m frequer forms es --data-dir /big/disk --tokens 50000000 --workers 2 --out-dir out/inventory
python -m frequer select es --forms out/inventory/forms-es.tsv --lookup lookup.json \
    --curated es-curated.tsv --case-fold --top 1000 --min-docs 5
```

`FREQUER_DEPS` is **appended** to `sys.path`, so it can never shadow a package the
backend pins. Dependencies beyond the backend venv: `zstandard` (HPLT is
`.jsonl.zst`) and, optionally, `wordfreq`. Without `wordfreq` the report says so and
skips that section and the English-leaning half of the foreign-word signal.

* `pilot` counts a small slice (the manifest's `pilot:` block: tens of millions of characters per
  source, a few HPLT URLs for de/ja), builds it, and writes `report.md` + `perf.json`.
  It never runs the full corpus.
* `count` is **resumable**: rerun the same command after a crash and finished shards (and
  URLs whose stream was fully cut) are skipped. Disk stays at a few shard files (about
  `workers + 1` cleaned shards of `shard_chars` raw characters each) however large the corpus.
* `build` merges, ranks, and writes `out/<lang>/<lang>.json` (the snapshot),
  `<lang>.dispersion.json.gz` (sidecar), `<lang>.cooc.tsv.gz` (the association table),
  `<lang>.cooc-queue.tsv` (the labelling queue), `report.md`, `perf.json`.

## Convergence checkpoints

The 2026-11-01 lists feed pre-generation and production testing, so counting stops when the list is stable
(`frequer/converge.py`, `frequer/checkpoint.py`; developer spec of 2026-11-01). After **every counted shard**
the shards counted so far (in the order they finished) are merged and ranked by frequency, and the checkpoint
gets one row in `convergence.md` / `convergence.json`: total tokens, tokens per source, the mix label, and per
band N in 5k / 10k / 20k / 50k:

* **chg**: share of the top N not in the previous checkpoint's top N;
* **shift**: median |rank shift| of the lemmas in both;
* **f@N**: raw frequency at rank N;
* **split**: split-half disagreement, 1 - overlap of the top N ranked from half A against half B, the shards
  dealt alternately into A and B within each source (same source mix in both halves; a source with an odd
  count leaves its newest shard out, so a one-shard Tatoeba source sits out of both halves).

**Stopping rule:** three consecutive full-mix checkpoints with split <= 5 % at top 20k and <= 10 % at top 50k
(the `stop k/3` column). `count --checkpoints` then stops (shards in flight are dropped) and `build` makes the
final snapshot from every shard counted. Two independent halves differ about twice as much as either differs
from the converged list; `build` adds a **calibration** table (each checkpoint's top N against the final list's,
next to its split-half disagreement) to check that.

**Source mix.** `count` cuts the small `first: true` sources (the Tatoeba top-ups) before the web, and the
URLs of a multi-URL source round-robin, one shard from each in turn (each stream stays open between turns and
resumes with `Range`), so a run stopped early holds every source and every URL's share. A single sequential
stream (ParaCrawl at a stride) is still read in file order: size its `stride` for the token count you expect
to stop at if the whole file should be spanned. The mix label: `full` (every `first` source whole, every other
source present), `web only` (no `first` source yet) or `partial (lacks ...)`; only `full` rows can pass.

In `--out-dir`: `convergence.json` / `convergence.md`, `checkpoints/<tokens>.json.gz` (each checkpoint's top
50k), and the latest checkpoint snapshot `checkpoint-<tokens>/<lang>.json` in the loader's format (older ones
are removed), loadable at any time. `report.md` carries the same tables.

## Distributed counting

A run too big for one machine is split into parts: `count --part i/N` counts the URLs `k` with
`k % N == i` of every source, and part 0 (the **coordinator**) also counts every `first` source (Tatoeba).
The partition is disjoint and deterministic, and a shard's name (source, URL, shard index) and content are the
same whichever machine cuts it. Every part must count through the same honeyeater commit, lemma wheel and
frequer manifests (the merge refuses shards whose runtime or hygiene configuration differ).

* **Remote parts** run `scripts/remote-part.sh <lang> <i/N> <workers>` (with `HONEYEATER=` a honeyeater clone):
  it pins the runtime worktree, installs the wheel from the `<lang>-shards-setup` branch (checked against its
  sha256), counts with `--no-cooc`, and runs `frequer ship`, which pushes each finished counts file (a few MB;
  never corpus text or credentials) to the part's own branch `<lang>-shards-p<i>` under `shards/<lang>/`,
  marks the part `DONE-p<i>` when its pass completes, and stops the count when the branch `<lang>-shards-stop`
  appears. Rerunning the script resumes. If the setup branch holds `skip/<lang>.txt` (counts file names the
  coordinator finished before the run was distributed), the part passes it as `count --skip-file`: those shards
  are cut past (so later shard boundaries stay the same) and never counted again.
* **The coordinator** runs its own part (`count --part 0/N`, with co-occurrence) and `frequer coordinate <lang>
  --parts N --repo <scratch clone> --out-dir out/<lang> --local-pid <its count's pid>`: it fetches every
  `<lang>-shards-p*` branch, copies new counts files into its counts directory, takes the checkpoints, and on
  convergence pushes `<lang>-shards-stop` and stops its own count. It ends on convergence or when every part
  is done. Then `build` as usual, and `coordinate --cleanup` deletes the shard branches (a git proxy may refuse;
  the result lists what is left to delete by hand).

**Without branches** (2026-12-24): when every machine can reach one folder, set `SHARE=<folder>` for
`remote-part.sh` and give `coordinate --folder <folder>`. The wheel is read from `<folder>/wheels/`, counts files go
to `<folder>/shards/`, and `DONE-p<i>` and `STOP` are files there.

**Checkpoint order.** A shard enters the checkpoints when it reaches the coordinator's counts directory (its
arrival time); each checkpoint is a prefix of that arrival order, recorded in `checkpoints/<tokens>.json.gz`.
Shards that arrive together (one fetch from several parts) make one checkpoint, the newest prefix, so a row
can cover more than one shard. Split-half deals that prefix alternately into the two halves within each source,
in arrival order, exactly as on one machine.

**One stream, several parts.** A single-URL source read at a stride (ParaCrawl) can list `stride_offsets`:
each offset is a virtual URL (index k reads the pseudo-documents `n` with `n % stride == stride_offsets[k]`), so
`--part i/N` splits the offsets between machines. The passes never overlap, and offset 0 is the pass a plain
stride reads, so shards already counted keep their names. The es extension lists offsets 0-9.

**Convergence on the filtered list.** Checkpoints rank through `frequer/filters.py`, the exclusion list and
the language's proper-noun rule, the same step `build` applies. The split-half rule therefore judges the list
the snapshot will hold.

**Co-occurrence** comes from the coordinator's part only: the per-shard files are tens of MB, too big to ship
through git. The association table is self-consistent over what it counts (its marginals and `N` come from
the same files); its header's totals say how much that was.

## Patching finished counts for a fixed release

When a fixed lemma release changes the analysis of known strings only, `frequer patch` corrects finished
counts without a full recount (`frequer/patch.py` has the argument for why it is exact). Every line that
matches a pattern is counted again under both releases and swapped (`stored - old + new`); a document's other
lines keep the release they were counted with, and are read again only where a key's presence in the document
changed (for exact document frequencies). Each shard is written, patched, to a new counts directory with the
new release as its `runtime` and a `patched` record (base runtime, pattern, lines and documents touched);
`merge` refuses a mix of patched and unpatched shards, and the snapshot header gets a `patched` block and says
in `source` which release counted what. The document frequencies of the `units` sidecar and of co-occurrence
items are swapped by the matching lines alone (off by one where a document's other lines also hold the item).

```bash
P=<patch dir>; OLD=<site with the counted release>; NEW=<site with the fixed release>
PYTHONPATH=.:<frequer>:$OLD .venv/bin/python -m frequer patch ja select --data-dir <data> --patch-dir $P \
    --pattern-file <regex file> [--keep-dir <kept shard files>] [--max-chars <the count's cap>]
PYTHONPATH=.:<frequer>:$OLD .venv/bin/python -m frequer patch ja count --tag old --data-dir <data> --patch-dir $P \
    --lemma-dir $OLD/honeyeater_lemma_ja --wheel <counted wheel> --workers 4
PYTHONPATH=.:<frequer>:$NEW .venv/bin/python -m frequer patch ja count --tag new --data-dir <data> --patch-dir $P \
    --lemma-dir $NEW/honeyeater_lemma_ja --wheel <fixed wheel> --workers 4
PYTHONPATH=.:<frequer>:$OLD .venv/bin/python -m frequer patch ja count --tag rest --data-dir <data> --patch-dir $P \
    --lemma-dir $OLD/honeyeater_lemma_ja --wheel <counted wheel> --workers 4
.venv/bin/python -m frequer patch ja apply --data-dir <data> --patch-dir $P --out-counts <new data>/ja/counts
```

`select` takes each shard's cleaned lines from `--keep-dir` (copies of the cut shard files, kept while the count
ran) or re-cuts its URL, and refuses a re-cut that differs from the stored header. Build from the new counts
directory with the fixed release installed.

## What a build does

1. **Fetch.** Each URL is streamed (`Range`-resumable on a dropped connection),
   decompressed on the fly and never stored whole. HPLT shards are 50-70 GB, so a run reads
   the first `max_chars_per_url` characters of each of several URLs. The compressed bytes read
   are hashed; a stream read to the end is checked against the manifest's `sha256` where known.
2. **Hygiene**, per shard (so a shard depends only on its own input): length bounds, alphabetic
   ratio, the lemmatiser sampler's stripped-link `GAP`, exact duplicate lines, **near**-duplicates
   (a hashed line with case, digits and punctuation erased: HPLT's repeated boilerplate), then
   py3langid. HPLT lines are first restricted to the document's `seg_langs` of the target language.
   Every dropped line is counted by reason in the shard file.
3. **Shards.** A shard is a run of whole documents totalling at least `shard_chars` raw
   characters, so boundaries depend only on the stream. HPLT has real documents; Tatoeba and
   ParaCrawl are grouped into pseudo-documents of `pseudo_doc_lines` consecutive lines. Each
   document gets a *part*: `blake2b(doc id) mod parts` (100 by default), so parts are near
   equal-sized random samples of documents.
4. **Count** (worker processes, `spawn`; each loads the runtime once). Per shard: lemma ->
   frequency, document frequency, surface forms, POS votes, occurrence kinds, per-part counts
   (plus ja readings); every unit the release found; token and document totals, hygiene drops,
   per-stage seconds and peak RSS; and the shard's co-occurrence file. An occurrence whose
   lemma is `_` or `~`, or (for a word) fails the language's `lemma_pattern`, is not counted.
5. **Merge + rank.** Two passes so memory is bounded by the candidate set (`4 x top_n` lemmas),
   not by every type in the corpus. Shards counted under a different lemma release, fallback,
   honeyeater commit or hygiene configuration are refused.
6. **Snapshot.** Existing schema `{source, corpus, pos_tagger, top_n, lemmas}`; entry order is
   rank order. Header keys added: `lemma_release` (package, version, tree sha256, wheel sha256,
   theta), `honeyeater` (commit, dirty), `overrides`, `units`, `corpus_manifest`,
   `tokens`, `documents`, `ranking`, `frequer` (commit). The loader ignores unknown header and
   entry keys. Dispersion statistics are in the sidecar, not the snapshot.
7. **Co-occurrence**: merge, prune, score, ship the table and the queue (§Co-occurrence).
8. **Report**, see below.

### POS

`pos` is the per-lemma majority vote of the tag the sentence stage gives each occurrence: the
release's UPOS (the model tags every sentence, doc 06 §The lemma step), and `X` for a
multi-token unit, as the app's merged occurrence carries it.

### Japanese readings

`reading` / `reading_source` are derived as `build_ja_snapshot.py` does: the commonest
`LemmaCandidate.reading` the backend produced (its `choose_citation` selector), with the
candidate's `reading_source` emitted where it is not `dictionary`. A vote counts only when the
final lemma equals the backend candidate's lemma (a reading belongs to the lemma it was derived
for, not to an ending or a lemma only the model chose). A lemma with no vote is read by asking the
backend's own `lemma_citation` about the lemma itself.

### Ranking

`--score` picks the ordering; the default `frequency` is raw frequency, so output is comparable
with the live lists. Every score is computed for every candidate so the report can show how each
reorders the list.

| score | definition |
| --- | --- |
| `frequency` | source-weighted token count (weights default 1: a plain sum) |
| `document_frequency` | documents the lemma occurs in (contextual diversity) |
| `juilland_u` | `f x D` (Juilland's usage coefficient) |
| `juilland_u_corrected` | `f x D / E[D]`, see below |
| `dp_adjusted` | `f x (1 - DP_norm)` |
| `cd_blend` | `sqrt(f x document frequency)` |

Dispersion is over `parts` equal-size hash buckets of documents: **Gries' DP** (0 = even,
`DP_norm` rescales to [0,1]) and **Juilland's D** (`1 - V/sqrt(n-1)`, V the coefficient of
variation of per-part rates). Juilland's D is biased low for rare lemmas even when they are scattered
at random: `f` tokens placed uniformly over `n` equal parts give `E[D] = 1 - 1/sqrt(f)`, so
`juilland_d_corrected` divides by that and caps at 1. Without it a perfectly scattered lemma at
rank 40,000 (f = 50) is penalised ~14 % for sampling noise alone. `weight` per source in the
manifest scales that source's frequency in the score (the Tatoeba blend knob); the snapshot's
`frequency` stays the raw sum.

**Caution when ranking by anything but frequency:** Honeyeater's `lemma_loader._reconcile_overrides`
re-sorts entries by their summed `frequency` whenever an override file is non-empty, which would
silently undo a dispersion ranking. See the report's note in the pilot summary.

### Chinese (zh)

zh counts through `jieba-zh` with lemma release 1.6.4 (its segmenter decides the words; units give separable verbs
and 成语). **Simplified only, never folded** (Honeyeater doc 06): with `hygiene.simplified_only` a line OpenCC
`t2s` changes is dropped, and a document whose lines are at least `traditional_doc_share` (0.2) Traditional is
dropped whole. `langid_aliases: [wuu]` keeps the Mandarin py3langid labels Wu. Both options stay out of a shard's
config hash at their defaults, so es/de/ja shards keep their identity. With no case and no proper-noun dictionary,
`propn_evidence: tag` reviews every PROPN-majority lemma. The run: `full/zh/steps.md`.

### Exclusions

`corpora/exclude/<lang>.tsv` (`frequer/exclude.py`) is a reviewed list of lemmas the snapshot leaves
out: English leakage and website boilerplate that the counts cannot tell from Spanish. Each row is
`lemma, class, reason`. A row with class `exclude-*` drops that snapshot key from the ranking, and
every lower rank moves up. A unit headword whose member words are all excluded drops too, unless the
file lists it with a `keep-*` class (*low cost* stays although *low* and *cost* go). The counts are
untouched, so a change to the list only needs `build`, not a recount. The header's `exclusions` key
records the file's sha256 and what it dropped from the top N, and `report.md` lists them. The Spanish
list was reviewed twice independently against the developer's criterion (an English word goes, an
established loan stays), with disagreements adjudicated (`full/es/exclusions.md`).

**Proper nouns** (`frequer/propn.py`; per language, `language.propn_rule`; developer direction
2026-11-01). With `capitalised_mid_sentence` (es), a PROPN-majority lemma is dropped when at least
`propn_capitalised_min` (0.5) of its occurrences in running text are capitalised. Learnable names always stay:
those in the pinned Honeyeater checkout's `reference/learnable-names/<code>.json` (CLDR territories, ISO 639-1
language names, exemplar cities; the app's default-writer list). The counts keep surface forms with case but
not position, so `corpora/case/<code>.tsv.gz` gives each capitalised form's sentence-initial, running-text and
title-case-line occurrences, re-read from the counted sample by `corpora/case/tally_<code>.py` (tokenizer only).
de and ja use `none`: German capitalises every noun and Japanese has no case. The header's `proper_nouns` key
records both files' sha256 and what the rule dropped and kept, and `report.md` lists them. The exclusion list
is applied first; reported ranks are the ones before either filter.

### Junk-filter heuristics

`frequer/junk.py` (per language, `language.junk`; every rule off by default). It works from the existing
counts, so a change never needs a recount. Rules (each writes a flag with its evidence):
* `diversity`: the lemma reaches under 0.6 of the documents its frequency would reach at random;
* `citation`: its spelling is (almost) never written as a word under any lemma;
* `foreign`: wordfreq English well above the language's own;
* `shape`: hyphen, digit, whole-word doubling, a cut-off ending, a length extreme;
* `propn_band`: proper nouns by running-text capitalisation, >= 90 % dropped and <= 20 % kept, the middle
  band flagged.

`accent_ratio` merges an unaccented spelling's counts into the lemma owning its accented spelling, when that
is at least that many times as frequent and owned by exactly one lemma (ñ is a letter, not an accent).
Routing: 2+ flags are dropped. A single flag, or any flag in the proper-noun middle band, within `review_top`
goes to review, and the decision is committed in `corpora/review/<code>.tsv` (`keep`, `drop`,
`merge:<lemma>`; a `keep` also vetoes an accent merge). The build applies the decisions, writes
`<lang>.flags.tsv`, and reports per-rule hits, their overlap, the merges, a sample of the 2-flag drops and
what is still pending. Merges, the exclusion list, the proper-noun rule and these rules all run in
`frequer/filters.py`, so the convergence checkpoints judge the same list.

### The review report

`report.md` per build:

* **Rank shifts** against the live `reference/lemmas/<lang>.json`: overlaps, Spearman, biggest
  risers/fallers, what entered and left the top 5,000.
* **Ported frequer checks** (parameters in the manifest): form-ratio outliers, singular/plural
  mismatch, lemma-consistency, short lemmas, case merges. "Alone" checks ask the runtime to lemmatise
  a single word, so they are hints, not verdicts (the old script had the same property).
* **wordfreq comparison** (if installed): its top forms are lemmatised through the runtime, summed, and
  the top-1000 sets compared.
* **Foreign-word and proper-noun candidates.** Foreign: wordfreq English zipf well above the
  language's, or py3langid disagreeing with high confidence. Proper noun: PROPN majority vote, or
  almost always capitalised where forms keep their case.
* **Alternative scores**: overlap, Spearman, and the biggest risers/fallers against the default
  within the top 5,000.
* **Units**: occurrences by kind, unit types found, the top units of each type and their snapshot rank.
* **Co-occurrence**: table size, what was shipped, and the head of the labelling queue.

Confirmed folds become list or override fixes in honeyeater-lemmatiser and a rebuild, never edits
to a snapshot.

### Units

Units count as themselves (plan §7, §10 D-5), following the app's own split between words and
combinations (plan §3.6):

* a **compound** is a word: one occurrence of its headword *replaces* its member words, as the
  sentence stage merges it (*me llamo* counts *llamarse*, not *llamar*; a one-token compound such
  as *irme* counts *irse*);
* a **phrase** or **construction** (a combination: not a word, counted apart in the app) counts
  *next to* its member words: *poder + infinitivo* gets its own count and rank while *poder*
  keeps every occurrence. Members keep the release's word lemma (a figure spelled out as the
  stage would).

A snapshot entry whose majority occurrence is a multi-token compound, phrase or construction
carries `"unit": "<type>"`. Unit headwords have spaces and slot labels (*tener que + infinitivo*),
and a homograph lemma keeps its key (`See#Fem`, the app's own inventory key); today's loader
`lemma_pattern` skips both, which is on the app-side list in `pilot/README.md`. The sidecar's
`units` table holds every unit the release found, claimed or not:
`{"<type>\t<headword>": [frequency, documents]}`.

## Co-occurrence

Counted in the counting pass (`frequer/cooc.py`), over the release's own word lemmas (a unit's
members keep their own lemmas, as in the text), each keyed as the unit detector keys a token
(`nlp.units.token_keys`: the lower-cased lemma; a Japanese ending with `host_keys` by its form),
with the homograph key off. Per sentence:

| item | what |
| --- | --- |
| `n` | contiguous key n-grams, n = 2-4. Punctuation and keys with no letter (figures, symbols) are boundaries: never members, never crossed |
| `p` | verb pairs within a clause: exactly the release's off-list pair candidates (`nlp.unit_rules.open_spans`, source `pair`; the reflexive pronoun and particle settings are release data: es *se*, de *sich* and separated particles), with no boundary between the members. Key: the verb, then the rest in text order (`freuen sich`, `kommen an`) |
| `u`, `t` | every non-boundary key (the marginals) and its UPOS votes |

Each item gets a frequency and a document frequency. A shard writes its items sorted
(`<kind>\t<keys>\t<f>\t<d>` under a JSON meta line), so any number merge in one streaming pass in
constant memory. During `count`, finished shard files fold into one running `cooc-acc.gz` every
`compact_every` shards (it records the shards it holds, so a resumed run never adds one twice), and
disk holds one merged file plus a few shards. `build` merges the rest, drops items below
`min_count` (5; Evert 2005 §4.1 on the unreliability of scores for very low frequencies) and scores
every n-gram and pair (`frequer/assoc.py`) as a 2x2 contingency table: observed `O11`, the
frequencies `R1`, `C1` of its two sides (unigrams or shorter n-grams from the same pass), sample
size `N` (non-boundary tokens), `E11 = R1 C1 w / N` with window `w` = 1 for n-grams and the
pair window for verb pairs (Evert 2008).

| column | measure |
| --- | --- |
| `pmi` | pointwise mutual information, `log2 O11/E11` (Church & Hanks 1990); for n > 2 against independence of all n members |
| `pmi_min` | minimum PMI over the binary splits `w1..wk | wk+1..wn` (= `pmi` for two members): every split must be associated (the split view of n-gram association: da Silva & Lopes 1999; Pecina 2010 §3) |
| `npmi_min` | normalised PMI, `pmi / -log2(O11/N)` in [-1, 1] (Bouma 2009), minimum over the splits: bounded, so usable as a feature |
| `g2_min` | Dunning's (1993) log-likelihood ratio over the four cells, signed (negative when `O11 < E11`; Evert 2005 §3.1.4), minimum over the splits |

A two-member pair is the verb against its reflexive or particle; a three-member pair (verb,
reflexive, particle) is the (verb, particle) pair against the reflexive. PMI favours rare
combinations and G2 frequent ones; Pecina (2010) compares 82 measures for collocation extraction
and finds no single best, so the table carries both and the queue filters on one and ranks by the
other.

**Shipped table** `<lang>.cooc.tsv.gz`: a `# <JSON header>` line (provenance, totals, selection,
column meanings), then `kind, n, keys, f, d, pmi, pmi_min, npmi_min, g2_min, head` (`head`: for a
pair, the headword the release's rule gives it). Kept: positively associated items
(`g2_min >= 10.83`, p < 0.001 for one degree of freedom, and `pmi_min > 0`) seen in at least
`ship_min_docs` (3) documents, at most `ship_rows` (400,000) by `g2_min`; the detector reads a
missing combination as "no evidence of association".

**Labelling queue** `<lang>.cooc-queue.tsv`: the top `queue_rows` (2,000) shipped combinations the
release's unit list does not hold, ranked by `g2_min` among those with `npmi_min >= 0.25`.
"Listed" means: the key sequence is a list entry's fixed keys or a contiguous piece of one, or (a
pair) its headword is a unit-list or parts-list headword or its keys are an entry's in any order.
Also dropped: n-grams of function words only, n-grams opening or closing on a determiner or
conjunction (`queue_edge_ban`: *el mejor*, *tener uno* are fragments), an auxiliary with a reflexive
(the impersonal *se ha*), and an n-gram that is mostly (80 %) the inside of a longer queued one.
`extends_listed` names a listed unit the n-gram contains. Web text is not ours to commit, so the
queue only *finds* combinations; sentences for them come from the clean pools, as for forms.

References: S. Evert (2005), *The Statistics of Word Cooccurrences: Word Pairs and Collocations*,
PhD thesis, Stuttgart; S. Evert (2008), "Corpora and collocations", in *Corpus Linguistics: An
International Handbook*; P. Pecina (2010), "Lexical association measures and collocation
extraction", *Language Resources and Evaluation* 44; T. Dunning (1993), "Accurate methods for the
statistics of surprise and coincidence", *Computational Linguistics* 19(1); K. Church & P. Hanks
(1990), "Word association norms, mutual information, and lexicography", *Computational
Linguistics* 16(1); G. Bouma (2009), "Normalized (pointwise) mutual information in collocation
extraction", *GSCL*; J. da Silva & G. Lopes (1999), "A local maxima method and a fair dispersion
normalization for extracting multi-word units from corpora", *MOL 6*.

## Form inventory and candidate selection

`forms` is a tokenizer-only mode (no lemma step) that finds the most frequent surface forms the
lemmatiser's labels lack (`docs/plans/custom-lemmatisers-and-units.md` §7.1, "Next labelling pass").
The manifest's `forms:` block says how: the tokenizer (`spacy_blank` = `spacy.blank(code).tokenizer`,
or the Honeyeater `backend`, as for Japanese), the script, and per source a `share` of the token
budget, an optional `stride` and a calibrated `raw_chars_per_token`.

1. **Fetch.** One worker per source URL, through the same fetch, hygiene (py3langid runs **per line**)
   and shard code as `count`. HPLT is spread over *every* shard in the manifest's map, each read to a
   character cap derived from the budget (documents arrive grouped by crawl file, so many shallow
   reads beat one deep one). ParaCrawl and Tatoeba are read whole with a `stride` over their 50-line
   pseudo-documents, so the sample spans the file. Cleaned shards are kept (a few MB gzipped) until
   the merge; the raw stream is never stored.
2. **Repeated lines.** A line (normalised as in `hygiene.near_key`: case, digits, punctuation erased)
   seen in 3 or more different documents is dropped everywhere: menus, cookie banners, footers.
   Exact in bounded memory (two 64-bit words per line occurrence, sorted and de-duplicated).
3. **Tokenize** each shard minus those lines; a word token has at least one letter. Per form: total
   count, distinct documents, distinct sites (the HPLT URL host; for ParaCrawl and Tatoeba the
   pseudo-document, so there `sites == docs`). Resumable per shard.

`forms-<lang>.tsv` is `# <JSON header>`, then `form, count, docs, sites` by descending count. The
header records tokens read, per-source URLs and caps, the hygiene drops, and what the repeated-line
filter and language ID removed.

`select` writes `candidates-<lang>.tsv` (`rank, form, count, docs, sites, score`) and a
`candidates-<lang>.json` with the token mass each exclusion took and the top-N coverage. Excluded:
forms in `lookup.json` or the curated TSV (and, with `--case-fold`, capitalised variants of those);
the default-ignore classes by rule, using Honeyeater's own `lexicon.lemma_defaults` helpers
(not language, number, foreign script, acronym) plus URL and e-mail patterns; forms in fewer than
`--min-docs` documents or 3 sites. Score is `count * docs / (docs + 20)`.

## Manifests

`corpora/<lang>.yaml` holds the source URLs, licence, expected sha256 where known, hygiene bounds,
and `observed:` token counts (written by `sync-manifest`, scoped `pilot` or `full`). Licences were
checked against `reference/licenses/{es,de,ja}.md`:

| source | licence | obligation |
| --- | --- | --- |
| ParaCrawl en-es (es side) | CC0 | none |
| HPLT v2 `deu_Latn` / `jpn_Jpan` / `zho_Hans` cleaned | CC0 | none |
| Tatoeba (spa, deu, jpn, cmn) | CC BY 2.0 FR (subset CC0) | attribute Tatoeba; recorded in each language's licence manifest |

A source can read files an earlier source already read to its cap, deeper: `skip_chars` skips each URL's
documents by the same stopping test (`hplt-v2-de-deep` starts at exactly the document after `hplt-v2-de`'s
185M-character cap), so no document is counted twice and the earlier source's shards keep their names. Keep the
URL order of the earlier source so each URL stays with its part in a distributed run. A part that reran after
such an extension withdraws its `DONE-p<i>` marker when its `ship` starts.

Corpus text is never committed (`data/` is ignored).

## Tests

```bash
cd /path/to/frequer && /path/to/honeyeater/backend/.venv/bin/python -m pytest
```

Only the pure cores are tested: the dispersion measures (limits, a dense reference, chance level),
the shard merge (any split of documents merges to the same totals), the co-occurrence items
(boundaries, pair keys), their merge and compaction (no shard twice), the association measures
against a hand-worked table and the weakest split, and the inventory's repeated-line filter,
forms merge and selection exclusions. Type checks:
`mypy --strict` and `ruff check` over `frequer/` and `tests/`.
