#!/bin/bash
# cascade.sh N: screen new arrivals (skipping every earlier screen), examples, reviewers stage 1 for pending + suspects
set -uo pipefail
N=$1; Z=/tmp/claude-0/zh/rev; W=/tmp/claude-0/zh/fq; R=/home/user/frequer/scripts/review
export PYTHONPATH=.:/home/user/frequer:$W/site:$R FREQUER_DEPS=$W/deps OMP_NUM_THREADS=1
PY=$W/he/backend/.venv/bin/python
SKIP=$(cd $Z && ls -d every* 2>/dev/null | grep -v "^every$N\$" | tr '\n' ' ')
cd $R; $PY screen.py $Z/config.json every$N --pool every --to 40500 --skip-read $SKIP > $Z/screen-every$N.log 2>&1
grep -v '"event"' $Z/screen-every$N.log | tail -9
cd $W/he/backend
awk -F'\t' '$3=="pending" && $8<=40500 {print $2}' $Z/routed.tsv | sort > $Z/pending$N.txt
sort $Z/every$N/candidates.txt 2>/dev/null | comm -23 - $Z/pending$N.txt > $Z/susp$N.txt
echo pending $(wc -l < $Z/pending$N.txt) suspects $(wc -l < $Z/susp$N.txt)
.venv/bin/python $R/examples.py $Z/config.json $Z/r$N.tsv --actions pending 2>&1 | grep -v '"event"' | tail -1
[ -s $Z/susp$N.txt ] && .venv/bin/python $R/examples.py $Z/config.json $Z/s$N.tsv --only-file $Z/susp$N.txt --notes $Z/every$N/candidates.tsv 2>&1 | grep -v '"event"' | tail -1
cd $R
[ -s $Z/pending$N.txt ] && $PY review.py $Z/config.json $Z/r$N.tsv round$N --decisions keep,drop,merge > $Z/round$N.log 2>&1 &
[ -s $Z/susp$N.txt ] && $PY review.py $Z/config.json $Z/s$N.tsv screen$N --rules prompts/zh/rules-unflagged.md --decisions keep,drop,merge > $Z/screen$N.log 2>&1 &
wait
for f in round$N screen$N; do [ -f $Z/$f.log ] && grep -v '"event"' $Z/$f.log | grep -E '"(lemmas|agreed|to_adjudicator|keep|drop|merge)"'; done
echo DONE
