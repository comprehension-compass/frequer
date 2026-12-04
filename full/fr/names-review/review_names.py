"""Two reviewers + adjudicator over reference/learnable-names/review/<code>.tsv (doc 06 §Learnable place names).

    python review_names.py <sheet.tsv> <work dir> [--size 300] [--parallel 6]

Fills reviewer_a, reviewer_b, decision and note for undecided rows; appends bare: rows; writes questions to
<work>/questions.txt. Calls are cached under <work>, so a rerun resumes.
"""
import argparse, csv, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, "/home/user/fq-frozen/scripts/review")
from common import claude  # noqa: E402

HERE = Path(__file__).parent
FIELDS = ("id", "kind", "name", "english", "country", "size", "languages",
          "reviewer_a", "reviewer_b", "decision", "note")
ap = argparse.ArgumentParser()
ap.add_argument("sheet"); ap.add_argument("work"); ap.add_argument("--size", type=int, default=300)
ap.add_argument("--parallel", type=int, default=6)
args = ap.parse_args()
work = Path(args.work); (work / "cwd").mkdir(parents=True, exist_ok=True)
cfg = {"work": work}
rows = list(csv.DictReader(open(args.sheet, encoding="utf-8", newline=""), delimiter="\t"))
todo = [r for r in rows if not r["decision"] and not r["id"].startswith("bare:")]
RULE = (HERE / "reviewer.md").read_text(encoding="utf-8")


def show(r):
    return "\t".join(r[k] for k in ("id", "kind", "name", "english", "country", "size", "languages"))


def parse(text, ids, allowed):
    out = {}
    for line in text.splitlines():
        f = [x.strip() for x in line.strip().strip("`").split("\t")]
        if len(f) >= 2 and f[0] in ids and f[1] in allowed:
            out[f[0]] = (f[1], f[2] if len(f) > 2 else "")
    return out


batches = [todo[i:i + args.size] for i in range(0, len(todo), args.size)]
jobs = [(w, i) for i in range(len(batches)) for w in ("a", "b")]
with ThreadPoolExecutor(args.parallel) as ex:
    res = list(ex.map(lambda j: claude(cfg, "sonnet", RULE + "\n".join(show(r) for r in batches[j[1]]),
                                       work / j[0] / f"batch-{j[1]:03d}.txt"), jobs))
answers = {"a": {}, "b": {}}
for (w, i), text in zip(jobs, res):
    ids = {r["id"] for r in batches[i]}
    got = parse(text, ids, ("learnable", "ignore", "?"))
    missing = ids - set(got)
    if missing:
        print(f"{w}{i}: {len(missing)} rows unanswered", file=sys.stderr)
    answers[w].update(got)
by_id = {r["id"]: r for r in rows}
disputed = []
for r in todo:
    a, b = answers["a"].get(r["id"]), answers["b"].get(r["id"])
    r["reviewer_a"] = a[0] if a else ""
    r["reviewer_b"] = b[0] if b else ""
    bare = any(x and "bare:" in x[1] for x in (a, b))
    if a and b and a[0] == b[0] and a[0] != "?" and not bare:
        r["decision"] = a[0]
    else:
        disputed.append(r)


def ctx(r):
    a, b = answers["a"].get(r["id"], ("", "")), answers["b"].get(r["id"], ("", ""))
    return f"{show(r)}\tA: {a[0]} {a[1]}\tB: {b[0]} {b[1]}"


adj_rule = (HERE / "adjudicator.md").read_text(encoding="utf-8") + RULE
abatches = [disputed[i:i + 150] for i in range(0, len(disputed), 150)]
with ThreadPoolExecutor(args.parallel) as ex:
    ares = list(ex.map(lambda i: claude(cfg, "opus", adj_rule + "\n".join(ctx(r) for r in abatches[i]),
                                        work / "adj" / f"batch-{i:03d}.txt"), range(len(abatches))))
questions, bares = [], []
for i, text in enumerate(ares):
    ids = {r["id"] for r in abatches[i]}
    got = parse(text, ids, ("learnable", "ignore"))
    for r in abatches[i]:
        if r["id"] in got:
            d, note = got[r["id"]]
            r["decision"] = d
            r["note"] = f"adjudicated: {note}" if note else "adjudicated"
    for line in text.splitlines():
        if line.startswith("# question"):
            questions.append(line.strip())
        f = line.strip().split("\t")
        if len(f) == 3 and f[0] == "bare" and f[1] in by_id:
            bares.append((f[1], f[2]))
known = {r["id"] for r in rows}
for src, name in bares:
    bid = f"bare:{src}:{name}"
    if bid not in known:
        s = by_id[src]
        rows.append({**{k: "" for k in FIELDS}, "id": bid, "kind": s["kind"], "name": name,
                     "english": s["english"], "country": s["country"], "decision": "learnable",
                     "note": f"bare form of {s['name']} (adjudicator)"})
        known.add(bid)
with open(args.sheet, "w", encoding="utf-8", newline="") as h:
    w = csv.DictWriter(h, FIELDS, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(rows)
(work / "questions.txt").write_text("\n".join(questions) + "\n", encoding="utf-8")
undecided = [r["id"] for r in rows if r["decision"] not in ("learnable", "ignore")]
print(f"rows {len(rows)}, reviewed {len(todo)}, disputed {len(disputed)}, bare {len(bares)}, "
      f"questions {len(questions)}, undecided {len(undecided)}, "
      f"learnable {sum(r['decision'] == 'learnable' for r in rows)}")
