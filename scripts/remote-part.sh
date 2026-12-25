#!/bin/bash
# Count one part of a distributed frequer run on a fresh machine and ship its shard counts home.
# README §Distributed counting. Usage:
#   HONEYEATER=/path/to/honeyeater-clone scripts/remote-part.sh <lang> <i/N> <workers>
# With SHARE=<folder every part can reach> the wheel comes from $SHARE/wheels and the counts go to $SHARE/shards,
# with no git branches; otherwise both go through this repository's <lang>-shards-* branches.
# Needs: a clone of honeyeater (any branch; it is pinned below), uv, git push access to this repository.
set -euo pipefail
LANG_CODE=$1; PART=$2; WORKERS=${3:-4}
HE_COMMIT=c07c701585902f15fee2ef96a45893b1a5476940          # the counting runtime; shards are stamped with it
case "$LANG_CODE" in   # the lemma release each language counts with (its wheel is on <lang>-shards-setup)
  ja) WHEEL=honeyeater_lemma_ja-1.28.0-py3-none-any.whl   # in SHARE/wheels; guide v3.103 spellings (kanji from 30% of uses, two words two lemmas)
      WHEEL_SHA=af5e06fe504a6ced45bbda84e2e82d386df691c220086805287accb685a9b4cc
      HE_COMMIT=d92afae1f0ae59cc35d2f4c4fb48b1a3443e039b   # Honeyeater main: ja 1.28.0's app parity ran here (0 of 4,524, units 0 of 747); not pinned yet
      SYNC_GROUP=(--group nlp-models) ;;   # the Japanese dictionary
  es) WHEEL=honeyeater_lemma_es-1.16.0-py3-none-any.whl   # in SHARE/wheels
      WHEEL_SHA=f9cdc5e09325223dd5e28bc0145c9d6f7c088cdbfc728ad11a710619ddbd902d
      HE_COMMIT=f9da3adefcc8496a921ba41715e2bcbacfa6e127   # Honeyeater main 71bde13 + es homographs at guide v3.92
      SYNC_GROUP=() ;;
  zh) WHEEL=honeyeater_lemma_zh-1.20.0-py3-none-any.whl   # count candidate: rounds 1-6 at guide v3.97 (honeyeater-lemmatiser #47)
      WHEEL_SHA=8404b8fe0509b5f081f0e1e9d0828317ca293fdf93dfada739f057b88b608bf0
      HE_COMMIT=292d9d325ee7ebe77bd5bf64645fb6a1e14fd9ae   # Honeyeater main 2026-12-24 (number speller told its neighbours)
      SYNC_GROUP=() ;;
  ru) WHEEL=honeyeater_lemma_ru-1.25.0-py3-none-any.whl
      WHEEL_SHA=9209b7a1a5af30fcc0baff370dd5fc625756d7ad7e5b7cab2224bc9f284e4efe
      HE_COMMIT=9278411b20af7e165aef7e51ac9963ce8d8d5bb6   # Honeyeater main: the listed rule (#1275), which ru 1.25.0 uses
      SYNC_GROUP=() ;;
  fr) WHEEL=honeyeater_lemma_fr-1.17.0-py3-none-any.whl
      WHEEL_SHA=2739ff3b99d2d196e041a97d98809493f6596417587875fefa66cbeadadad95f
      HE_COMMIT=3c8e43bbf6b827657e23c92663cfd1bb6a10ccbc   # Honeyeater main with #1257 (Le, Ce, Me are not ordinals); blank spaCy, no model
      SYNC_GROUP=() ;;
  fi) WHEEL=honeyeater_lemma_fi-1.26.0-py3-none-any.whl
      WHEEL_SHA=72968c816dfef54a45963af102939b57ed23125c03df88236cc293a972d4d2f7
      HE_COMMIT=affa798a1a0d640242fa3f09bede4215441b3fa6   # Honeyeater claude/project-thread-vv2jwk: the listed rule, the longer tail ending; blank spaCy, no model
      SYNC_GROUP=() ;;
  id) WHEEL=honeyeater_lemma_id-1.22.0-py3-none-any.whl
      WHEEL_SHA=0eedfe93435e62c1c1325ed0c5568c003dc3da8038764e2112b0a3ef56b62066
      HE_COMMIT=71bde13762760c4e1a2257816979a1d79c70b3ab   # Honeyeater main: words with endings (#1270); blank spaCy, no model
      SYNC_GROUP=() ;;
  ar) WHEEL=honeyeater_lemma_ar-1.24.0-py3-none-any.whl
      WHEEL_SHA=724504c5170c2556585c53db9fcfc36d87505807ce5d67671f9ad38490910075
      HE_COMMIT=089b1f9890616d27d23aa805137589706f5415dd   # Honeyeater: ar 1.24.0 pinned; blank spaCy, no model
      SYNC_GROUP=() ;;
  de) WHEEL=honeyeater_lemma_de-1.21.0-py3-none-any.whl
      WHEEL_SHA=58d619f4ffe1c311a01a1055fa67dee4bebd6a1bf34523d49bbf5656ccf002cf
      HE_COMMIT=7a13c663ac3b9e1b5a5688ee2ce92f5212d46030   # Honeyeater main that de 1.21.0's parity ran against
      SYNC_GROUP=() ;;
  ne) WHEEL=honeyeater_lemma_ne-1.19.0-py3-none-any.whl
      WHEEL_SHA=a452e8cd092f7fed962edd6ba626240585f3390fd7bd45e7c38a0267d183b97e
      HE_COMMIT=7a13c663ac3b9e1b5a5688ee2ce92f5212d46030   # Honeyeater main: tokens cut by a release, word rules (#1272); not pinned yet
      SYNC_GROUP=() ;;
  *)  echo "no wheel recorded for $LANG_CODE" >&2; exit 1 ;;
esac
SPACY_DE=de_core_news_sm-3.8.0-py3-none-any.whl   # the German backend's model (senter); a GitHub-release wheel
SPACY_DE_SHA=fec69fec52b1780f2d269d5af7582a5e28028738bd3190532459aeb473bfa3e7
SPACY_RU=ru_core_news_sm-3.8.0-py3-none-any.whl   # the Russian backend's model; installed --no-deps (pymorphy3 is never used)
SPACY_RU_SHA=69978d47b43e2c4f329bebdb155e8e9d3861bba1a58ba25551419dae7d7e07fc
FQ=$(cd "$(dirname "$0")/.." && pwd)
WORK=${WORK:-$HOME/frequer-part}
mkdir -p "$WORK"

# 1. the pinned runtime: a detached, clean worktree at HE_COMMIT (with the Japanese dictionary group)
git -C "$HONEYEATER" fetch -q origin "$HE_COMMIT" || git -C "$HONEYEATER" fetch -q origin
[ -d "$WORK/he" ] || git -C "$HONEYEATER" worktree add --detach "$WORK/he" "$HE_COMMIT"
(cd "$WORK/he/backend" && uv sync -q "${SYNC_GROUP[@]}")
PY=$WORK/he/backend/.venv/bin/python

# 2. the lemma release (not in R2): from this repository's setup branch, checked against its sha256
if [ -n "${SHARE:-}" ] && [ ! -f "$WORK/$WHEEL" ]; then cp "$SHARE/wheels/$WHEEL" "$WORK/$WHEEL"; fi
if [ ! -f "$WORK/$WHEEL" ]; then
  git -C "$FQ" fetch -q origin "${LANG_CODE}-shards-setup"
  git -C "$FQ" show "origin/${LANG_CODE}-shards-setup:wheels/$WHEEL" > "$WORK/$WHEEL"
fi
echo "$WHEEL_SHA  $WORK/$WHEEL" | sha256sum -c -
[ -d "$WORK/site/honeyeater_lemma_$LANG_CODE" ] || uv pip install -q --python "$PY" --target "$WORK/site" --no-deps "$WORK/$WHEEL"
if [ "$LANG_CODE" = de ] && ! "$PY" -c "import de_core_news_sm" 2>/dev/null; then
  # from the setup branch (sandbox proxies may block GitHub release downloads), checked against its sha256
  git -C "$FQ" fetch -q origin de-shards-setup
  git -C "$FQ" show "origin/de-shards-setup:wheels/$SPACY_DE" > "$WORK/$SPACY_DE"
  echo "$SPACY_DE_SHA  $WORK/$SPACY_DE" | sha256sum -c -
  uv pip install -q --python "$PY" "$WORK/$SPACY_DE"
fi
if [ "$LANG_CODE" = ru ] && ! "$PY" -c "import ru_core_news_sm" 2>/dev/null; then
  git -C "$FQ" fetch -q origin ru-shards-setup
  git -C "$FQ" show "origin/ru-shards-setup:wheels/$SPACY_RU" > "$WORK/$SPACY_RU"
  echo "$SPACY_RU_SHA  $WORK/$SPACY_RU" | sha256sum -c -
  uv pip install -q --python "$PY" --no-deps "$WORK/$SPACY_RU"
fi
# shards the coordinator counted before the run was distributed (deterministic names): cut past, never counted
SKIP=()
if [ -n "${SKIP_FILE:-}" ]; then SKIP=(--skip-file "$SKIP_FILE"); fi   # a hand-split part: the shards another machine counts
if [ -z "${SHARE:-}" ] && [ -z "${SKIP_FILE:-}" ] && git -C "$FQ" show "origin/${LANG_CODE}-shards-setup:skip/${SKIP_NAME:-$LANG_CODE}.txt" > "$WORK/skip.txt" 2>/dev/null; then
  SKIP=(--skip-file "$WORK/skip.txt")
fi
[ -d "$WORK/deps/zstandard" ] || uv pip install -q --python "$PY" --target "$WORK/deps" zstandard

# 3. count this part (resumable: rerun this script after any interruption), then ship until done or told to stop
export PYTHONPATH=.:$FQ:$WORK/site FREQUER_DEPS=$WORK/deps OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd "$WORK/he/backend"
setsid "$PY" -m frequer count "$LANG_CODE" --data-dir "$WORK/data" --workers "$WORKERS" --part "$PART" --no-cooc "${SKIP[@]}" \
  --lemma-dir "$WORK/site/honeyeater_lemma_$LANG_CODE" --wheel "$WORK/$WHEEL" >> "$WORK/count.log" 2>> "$WORK/count.err" &
COUNT_PID=$!
echo "count pid $COUNT_PID; log $WORK/count.log"
if [ -n "${SHARE:-}" ]; then DEST=(--folder "$SHARE"); else DEST=(--repo "$WORK/shiprepo" --prefix "${SHIP_PREFIX:-${LANG_CODE}-shards-}"); fi
"$PY" -m frequer ship "$LANG_CODE" --data-dir "$WORK/data" --part "$PART" --count-pid "$COUNT_PID" "${DEST[@]}"
