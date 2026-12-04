"""Sentence-position case tally for capitalised surface forms (frequer/propn.py), French.
Re-reads a slice of the counted sample: Tatoeba fra whole, and the first 50M characters of document text of each
of the 14 HPLT v2 fra_Latn files (700M characters; the count read up to 400M of each). Tokenizer-free, no
lemmatiser. Run from this directory with the snapshot path: python tally_fr.py <out/fr/fr.json>
(needs the zstandard module on the path)."""
import bz2, gzip, io, json, re, subprocess, sys, collections
import zstandard
snap = json.load(open(sys.argv[1], encoding='utf-8'))
watch = {f for o in snap['lemmas'].values() for f in o.get('forms', {}) if f[:1].isupper() and ' ' not in f}
print(len(watch), 'watched forms', flush=True)
WORD = re.compile(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*")
END = set('.!?…:;')
tally = collections.defaultdict(lambda: [0, 0, 0])  # surface -> [initial, mid in running text, mid in a title-case line]
def titlecase(line):
    words = [w for w in WORD.findall(line) if len(w) > 3]
    return len(words) >= 2 and sum(w[:1].isupper() for w in words) >= 0.6 * len(words)
def scan(line):
    title = titlecase(line)
    prev_end = 0
    initial = True
    for m in WORD.finditer(line):
        gap = line[prev_end:m.start()]
        if prev_end and any(c in END for c in gap):
            initial = True
        w = m.group()
        if w in watch:
            tally[w][0 if initial else (2 if title else 1)] += 1
        initial = False
        prev_end = m.end()
t = subprocess.run(['curl', '-sS', 'https://downloads.tatoeba.org/exports/per_language/fra/fra_sentences.tsv.bz2'], capture_output=True).stdout
for line in bz2.decompress(t).decode('utf-8', 'replace').splitlines():
    p = line.split('\t')
    if len(p) >= 3: scan(p[2])
print('tatoeba done', flush=True)
BUDGET = 50_000_000
total = 0
for n in [10, 11, 12, 13, 14, 1, 2, 3, 4, 5, 6, 7, 8, 9]:
    p = subprocess.Popen(['curl', '-sS', f'https://data.hplt-project.org/two/cleaned/fra_Latn/{n}.jsonl.zst'], stdout=subprocess.PIPE)
    reader = io.TextIOWrapper(zstandard.ZstdDecompressor().stream_reader(p.stdout), encoding='utf-8', errors='replace')
    kept = 0
    for raw in reader:
        text = json.loads(raw).get('text', '')
        for line in text.split('\n'):
            scan(line)
        kept += len(text)
        if kept >= BUDGET: break
    p.kill(); total += kept
    print(n, kept, flush=True)
with gzip.open('fr.tsv.gz', 'wt', encoding='utf-8') as f:
    f.write(f'# surface\tsentence_initial\tmid_sentence_running_text\tmid_sentence_title_case_line  (HPLT v2 fra_Latn first 50M chars of each file, {total:,} chars; Tatoeba fra)\n')
    for w, (a, b, c) in sorted(tally.items()):
        f.write(f'{w}\t{a}\t{b}\t{c}\n')
print('done', total, len(tally))
