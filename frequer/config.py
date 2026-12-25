"""Typed corpus manifests (``corpora/<lang>.yaml``).

One file per language holds everything that differs between languages as
*data*: the tokenizer id, the lemma-key pattern, hygiene bounds, review-check
parameters and the corpus sources. Shared code never branches on a language
code; it reads these models.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_DIR = REPO_ROOT / "corpora"


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Hygiene(Strict):
    """Line-level filters applied before counting (see :mod:`frequer.hygiene`)."""

    min_chars: int = 12
    max_chars: int = 1000
    min_alpha_ratio: float = 0.5
    #: Drop lines the wikitext/HTML cleaning left a stripped-link gap in
    #: (the lemmatiser sampler's ``GAP``).
    gap_filter: bool = True
    #: Minimum py3langid probability for the target language; 0 skips the filter
    #: (a source that is already human-labelled by language).
    langid_min_prob: float = 0.5
    #: Other py3langid labels that count as the target language (zh: ``wuu``, which py3langid gives much
    #: ordinary Mandarin web text, headings and lists especially).
    langid_aliases: list[str] = Field(default_factory=list)
    #: Simplified Chinese only (zh; Honeyeater doc 06 §Simplified only): a line OpenCC ``t2s`` changes is
    #: Traditional and dropped, never folded.
    simplified_only: bool = False
    #: With ``simplified_only``: a document whose Traditional lines are at least this share of its lines that
    #: reached the test is a Traditional document and is dropped whole (its remaining lines hold no
    #: distinguishing character, not Simplified text).
    traditional_doc_share: float = 0.2
    #: A document written to sell one thing, told by its own words (Indonesian: a fifth of the web text is online
    #: gambling pages). A document in which this pattern (any case) matches at least ``spam_doc_min`` times and at
    #: least ``spam_doc_share`` of its words is dropped whole. Empty: off.
    spam_doc_pattern: str = ""
    spam_doc_min: int = 3
    spam_doc_share: float = 0.005
    #: Page furniture cut out of a line before its tests, its own words not text (Finnish: Wikipedia's section edit
    #: links, ``[muokkaa | muokkaa wikitekstiä]``, put *muokata* "edit" among the first 200 words). Empty: off.
    strip_pattern: str = ""


class JunkConfig(Strict):
    """The junk-filter heuristics (``frequer/junk.py``); a rule runs only when listed in ``rules``."""

    rules: list[Literal["diversity", "citation", "foreign", "shape", "propn_band", "propn_usage",
                        "respelled"]] = Field(
        default_factory=list)
    #: Merge an unaccented spelling into the lemma owning its accented spelling when that is this many
    #: times as frequent (None: no accent merges; languages without accents leave it off).
    accent_ratio: float | None = None
    #: The plain spellings an accented one is written as, one letter map per way of writing it (German: drop the
    #: umlaut, ``ü`` -> ``u``; or transliterate, ``ü`` -> ``ue``, ``ß`` -> ``ss``). Empty: strip every diacritic
    #: except the tilde of ñ (Spanish).
    fold_maps: list[dict[str, str]] = Field(default_factory=list)
    #: Flag a lemma in fewer than this share of the documents its frequency would reach at random.
    diversity_max_clumping: float = 0.6
    diversity_min_freq: int = 20
    diversity_min_band: int = 200
    citation_max_share: float = 0.005
    #: A verb-shaped citation form (regex) is exempt from the citation rule: an infinitive can be rarer
    #: than the inflected forms.
    verb_citation_pattern: str = ""
    foreign_en_min: float = 3.0
    foreign_margin: float = 1.0
    #: Two final consonants a native word may end with (the shape rule's fragment test).
    allowed_final_pairs: list[str] = Field(default_factory=list)
    #: Word-final letters that, after a consonant, suggest a fragment cut mid-word (the shape rule).
    fragment_finals: str = ""
    max_length: int = 22
    #: The shape rule tests lemmas up to this length against ``short_zipf_min`` (two letters for es; for ja,
    #: where two kanji is an ordinary word, one character).
    short_max_length: int = 2
    short_zipf_min: float = 3.5
    #: Flag a lemma when another with the same letters, marks aside, is this many times as frequent (the respelled rule).
    respelled_ratio: float = 10
    propn_drop: float = 0.9
    propn_keep: float = 0.2
    #: Where ``propn_band`` takes its evidence: ``case`` (capitalisation in running text, the case tally) or
    #: ``dictionary`` (the language's dictionary's proper-noun subtags, for a script without case).
    #: ``tag`` (zh: no case, no proper-noun dictionary): every PROPN-majority lemma, the release's own name
    #: verdict, is flagged for review.
    propn_evidence: Literal["case", "dictionary", "tag"] = "case"
    #: The dictionary ``propn_evidence: dictionary`` reads (``frequer/propn_dict.py``).
    propn_dictionary: Literal["sudachi"] | None = None
    #: The number rule (drops, does not flag): a lemma the app's own number check (``frequer/numbers.py``,
    #: ``lexicon.lemma_defaults``) calls a number it ignores is dropped (千九百九十八): the list keeps the core
    #: number words, base words and counter or date forms, as the app does.
    number_rule: bool = False
    #: ``propn_usage`` (a language whose nouns are all capitalised, so case says nothing): names rarely take an
    #: indefinite or negative article or an attributive adjective. Every PROPN-majority lemma is flagged for
    #: review with the share of its occurrences right after one of ``propn_usage_determiners`` or an
    #: ADJ-majority word (from the co-occurrence bigrams); under ``propn_usage_name_max`` reads as a name.
    propn_usage_determiners: list[str] = Field(default_factory=list)
    propn_usage_name_max: float = 0.03
    #: The learnable-names list is final: ``pending-names`` (reviewed or from dictionary place evidence) resolves
    #: to a keep for a listed name and a drop (``place-drop``) for any other place.
    names_final: bool = False
    #: Single-flag lemmas within this many kept ranks go to review.
    review_top: int = 20_000
    #: Within ``review_top``, send 2+-flag lemmas to review too instead of dropping them: the citation and shape
    #: rules together also catch real words the lemmatiser cut short (*muelles* -> *muell*), which want a merge.
    review_multi_flag: bool = False


class LanguageConfig(Strict):
    code: str
    #: Honeyeater backend registry id (``nlp.registry.create``).
    tokenizer: str
    #: Importable package name of the installed ``honeyeater-lemma-<lang>`` wheel.
    lemma_package: str
    #: A lemma key must match this (the loader's ``lemma_pattern``) to be counted.
    lemma_pattern: str
    #: After the ``top_n`` cut, append every learnable name (Honeyeater's ``reference/learnable-names``) that
    #: ranked below it, in rank order: a listed name is learnable whatever its frequency.
    append_learnable_names: bool = False
    #: The developer's cutoff ruling for ``top_n`` (date and where it is recorded), set when the cutoff is chosen
    #: from the per-band report (docs/PLAYBOOK.md §7); ``frequer pipeline`` waits for it.
    cutoff: str | None = None
    #: Lower-case lemma keys, summing on collapse (the Spanish snapshot's convention).
    fold_case: bool = False
    #: Lower-case surface forms before counting them (the German snapshot's convention).
    lowercase_forms: bool = False
    #: Emit hiragana readings derived exactly as ``build_ja_snapshot.py`` does.
    readings: bool = False
    #: Tokens the lemma step resolves to their host's lemma (a Japanese ending):
    #: ``skip`` (decided 2026-10-24) leaves them out, so 行っ|た counts 行く once;
    #: ``count`` would add each ending to its host and inflate verbs.
    host_tokens: Literal["count", "skip"] = "skip"
    #: The release's unseen-form fallback (``spacy-list`` or ``backend``); None
    #: takes the pinned checkout's ``reference/lemma-releases.json`` entry.
    fallback: Literal["spacy-list", "backend"] | None = None
    top_n: int = 50_000
    forms_kept: int = 5
    #: The snapshot's proper-noun rule (``frequer/propn.py``): ``none`` keeps every lemma (de, ja: German
    #: capitalises every noun and Japanese has no case, so neither can use the case test);
    #: ``capitalised_mid_sentence`` drops a PROPN-majority lemma that is not a learnable name when at least
    #: ``propn_capitalised_min`` of its mid-sentence occurrences are capitalised (``corpora/case/<code>.tsv.gz``).
    propn_rule: Literal["none", "capitalised_mid_sentence"] = "none"
    propn_capitalised_min: float = 0.5
    junk: JunkConfig = Field(default_factory=JunkConfig)


class ChecksConfig(Strict):
    """Parameters of the ported review checks (:mod:`frequer.checks`)."""

    review_top_n: int = 10_000
    form_ratio_threshold: float = 100.0
    #: Suffixes tried by the singular/plural check; empty skips it.
    plural_suffixes: list[str] = Field(default_factory=list)
    short_lemma_max_len: int = 2


class SourceConfig(Strict):
    name: str
    #: ``hplt`` = JSONL documents; ``tsv`` = one sentence per line in a column.
    kind: Literal["hplt", "tsv"]
    urls: list[str]
    licence: str
    licence_url: str = ""
    notes: str = ""
    #: Expected sha256 of the *compressed* file per URL, where known.
    sha256: dict[str, str] = Field(default_factory=dict)
    #: ``hplt``: the ``seg_langs`` code to keep (e.g. ``deu_Latn``).
    segment_lang: str = ""
    #: ``tsv``: zero-based column holding the target-language text.
    column: int = 0
    #: ``tsv``: consecutive lines grouped into one pseudo-document (a corpus of
    #: isolated sentences has no document boundaries; dispersion needs some).
    pseudo_doc_lines: int = 50
    #: Raw (pre-hygiene) characters per shard; fixed so shards are reproducible.
    shard_chars: int = 20_000_000
    #: Full-run cap on raw characters read from each URL (None reads to the end).
    max_chars_per_url: int | None = None
    #: Full run: keep every ``stride``-th document (pseudo-document for TSV), so a cap
    #: spreads over the whole file instead of its first crawl.
    stride: int = 1
    #: Skip each URL's documents until this many raw characters have gone by (a deeper pass over files
    #: an earlier source read to ``max_chars_per_url``: the same stopping test, so it starts at exactly
    #: the next document; README §Manifests).
    skip_chars: int = 0
    #: A single-URL source read at a stride can be read several times at different offsets (pseudo-documents
    #: ``n`` with ``n % stride == offset``): each offset is a **virtual URL** (index k reads offset
    #: ``stride_offsets[k]``), so the passes never overlap, shard names stay distinct, and ``count --part i/N``
    #: splits the offsets between machines. Index 0 must be offset 0, the pass a plain stride reads.
    stride_offsets: list[int] | None = None
    #: Weight of this source's frequency in ranking scores (the blend knob).
    weight: float = 1.0
    hygiene: Hygiene | None = None
    #: Count this (small) source before the others, so every convergence checkpoint holds it
    #: whole and a run that stops early never leaves it out (the Tatoeba top-ups).
    first: bool = False

    def virtual_urls(self) -> list[tuple[str, int]]:
        """``(url, stride offset)`` per URL index: the URLs at offset 0, or one URL at each ``stride_offsets``."""
        if not self.stride_offsets:
            return [(u, 0) for u in self.urls]
        if len(self.urls) != 1 or self.stride_offsets[0] != 0 or len(set(self.stride_offsets)) != len(
                self.stride_offsets) or not all(0 <= o < self.stride for o in self.stride_offsets):
            raise ValueError(f"{self.name}: stride_offsets needs one URL, distinct offsets in [0, stride), 0 first")
        return [(self.urls[0], o) for o in self.stride_offsets]


class PilotConfig(Strict):
    """Caps for ``frequer pilot``: a small slice, never the full corpus."""

    shard_chars: int
    #: Raw characters read from each of the first ``urls`` URLs of a source.
    max_chars_per_url: dict[str, int]
    urls: dict[str, int] = Field(default_factory=dict)


class FormsSource(Strict):
    """How ``frequer forms`` reads one source (see :mod:`frequer.forms_run`)."""

    #: Fraction of ``--tokens`` this source supplies; split evenly over its URLs.
    share: float = 1.0
    #: Keep every ``stride``-th document (pseudo-document for TSV): a stride above 1 reads the
    #: whole file and spreads the sample over it, with no per-URL character cap.
    stride: int = 1
    #: Raw characters read per word token that survives hygiene (calibrated on a slice);
    #: turns a token budget into a per-URL character cap.
    raw_chars_per_token: float = 8.0


class FormsConfig(Strict):
    """The tokenizer-only form inventory: data, never a language branch."""

    #: ``lexicon.models.Script`` value the default-ignore rule checks forms against.
    script: str
    #: ``spacy_blank`` = ``spacy.blank(code).tokenizer``; ``backend`` = the registry backend's tokenize.
    tokenizer: Literal["spacy_blank", "backend"]
    sources: dict[str, FormsSource]


class CoocConfig(Strict):
    """The co-occurrence pass (:mod:`frequer.cooc`, :mod:`frequer.assoc`)."""

    enabled: bool = True
    n_min: int = 2
    n_max: int = 4
    #: Items below this merged count are dropped before scoring (Evert 2005 §4.1:
    #: association scores are unreliable for f < 3-5).
    min_count: int = 5
    #: Shipped table: at most this many rows, the highest ``g2_min`` among the
    #: positively associated (p < 0.001) ones with at least ``ship_min_docs`` documents.
    ship_rows: int = 400_000
    ship_min_docs: int = 3
    #: The labelling queue: this many top combinations not on the unit list.
    queue_rows: int = 2000
    #: ``npmi_min`` floor for the labelling queue (ranked by ``g2_min`` above it).
    queue_min_npmi: float = 0.25
    #: UPOS (a key's majority) that may not open or close a queued n-gram.
    queue_edge_ban: list[str] = Field(default_factory=lambda: ["DET", "CCONJ"])
    #: During ``count``, fold finished shard co-occurrence files into one running
    #: file every this many shards, so disk holds one merged file plus a few shards.
    compact_every: int = 16


class Observed(Strict):
    scope: str
    date: str
    tokens: int
    documents: int
    shards: int
    lines: int
    partial: bool = True


class Manifest(Strict):
    language: LanguageConfig
    hygiene: Hygiene = Field(default_factory=Hygiene)
    #: Number of equal-size corpus parts (hash buckets of documents) dispersion is measured over.
    parts: int = 100
    checks: ChecksConfig = Field(default_factory=ChecksConfig)
    sources: list[SourceConfig]
    pilot: PilotConfig
    forms: FormsConfig | None = None
    cooc: CoocConfig = Field(default_factory=CoocConfig)
    #: Token counts per source once fetched (``frequer sync-manifest``).
    observed: dict[str, list[Observed]] = Field(default_factory=dict)

    def hygiene_for(self, source: SourceConfig) -> Hygiene:
        return source.hygiene or self.hygiene

    def source(self, name: str) -> SourceConfig:
        for source in self.sources:
            if source.name == name:
                return source
        raise KeyError(name)


def manifest_path(lang: str, root: Path = MANIFEST_DIR) -> Path:
    return root / f"{lang}.yaml"


def load_manifest(lang: str, root: Path = MANIFEST_DIR) -> Manifest:
    data = yaml.safe_load(manifest_path(lang, root).read_text(encoding="utf-8"))
    return Manifest.model_validate(data)


OBSERVED_MARKER = "\nobserved:"


def write_observed(lang: str, observed: dict[str, list[Observed]], root: Path = MANIFEST_DIR) -> None:
    """Rewrite only the ``observed:`` tail of a manifest, keeping its comments."""
    path = manifest_path(lang, root)
    text = path.read_text(encoding="utf-8")
    head = text[: text.index(OBSERVED_MARKER)]
    body = {name: [o.model_dump() for o in runs] for name, runs in observed.items()}
    tail = yaml.safe_dump({"observed": body}, sort_keys=True, allow_unicode=True, width=100)
    path.write_text(head + "\n" + tail, encoding="utf-8")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fp:
        for block in iter(lambda: fp.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()
