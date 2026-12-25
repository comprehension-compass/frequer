#!/bin/bash
# new-arrival rounds: s<N> from every<N>, until a screen reads nothing new
set -e
W=/home/user/fq-de; R=/home/user/frequer/scripts/review; C=$W/review.json
HEPY="env PYTHONPATH=.:/home/user/frequer:$W/site FREQUER_DEPS=$W/deps $W/he/backend/.venv/bin/python"
N=${1:-3}; READ="every every2"
for i in $(seq 3 $((N-1))); do READ="$READ every$i"; done
while true; do
  if [ ! -f $W/review/every$N/candidates.txt ]; then
    (cd $R && python3 screen.py $C every$N --pool every --to 40500 --skip-read $READ) > $W/every$N.log 2>&1
  fi
  NC=$(grep -c . $W/review/every$N/candidates.txt || true)
  SCR=$(grep -o '"screened": [0-9]*' $W/every$N.log | grep -o '[0-9]*' || echo 0)
  echo "round $N screened $SCR candidates $NC"
  if [ "$NC" = 0 ]; then echo done; break; fi
  (cd $W/he/backend && $HEPY $R/examples.py $C $W/review/s$N.tsv --only-file $W/review/every$N/candidates.txt --notes $W/review/every$N/candidates.tsv) > $W/s$N.ex.log 2>&1
  (cd $R && python3 review.py $C $W/review/s$N.tsv s$N --rules prompts/de/rules-unflagged.md && python3 review.py $C $W/review/s$N.tsv s$N --rules prompts/de/rules-unflagged.md --adjudicate && python3 collect.py $C s$N --redecide --label "2026-12-24 recount with 1.21.0: new arrivals read (s$N)") > $W/s$N.log 2>&1
  (cd /home/user/frequer && python3 full/de/tools/names_win.py $W/he/reference/learnable-names/de.json corpora/review/de.tsv)
  (cd $W/he/backend && $HEPY $R/route.py $C) > $W/route$N.log 2>&1
  READ="$READ every$N"; N=$((N+1))
done
