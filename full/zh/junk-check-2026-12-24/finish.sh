#!/bin/bash
# finish.sh N: adjudicate round N and screen N, collect, route
set -uo pipefail
N=$1; Z=/tmp/claude-0/zh/rev; W=/tmp/claude-0/zh/fq; R=/home/user/frequer/scripts/review
export PYTHONPATH=.:/home/user/frequer:$W/site:$R FREQUER_DEPS=$W/deps OMP_NUM_THREADS=1
PY=$W/he/backend/.venv/bin/python; cd $R
Q1=(); [ -s $Z/q-round$N.tsv ] && Q1=(--queries $Z/q-round$N.tsv)
Q2=(); [ -s $Z/q-screen$N.tsv ] && Q2=(--queries $Z/q-screen$N.tsv)
[ -s $Z/pending$N.txt ] && $PY review.py $Z/config.json $Z/r$N.tsv round$N --decisions keep,drop,merge --adjudicate "${Q1[@]}" > $Z/round$N-adj.log 2>&1 &
[ -s $Z/susp$N.txt ] && $PY review.py $Z/config.json $Z/s$N.tsv screen$N --rules prompts/zh/rules-unflagged.md --decisions keep,drop,merge --adjudicate "${Q2[@]}" > $Z/screen$N-adj.log 2>&1 &
wait
grep -h '"undecided"' $Z/round$N-adj.log $Z/screen$N-adj.log 2>/dev/null
[ -s $Z/pending$N.txt ] && $PY collect.py $Z/config.json round$N --label "2026-12-24 junk check, zh 1.20.0: round $N (flagged arrivals)" 2>&1 | grep -E '"(added|unchanged|redecided|conflicts)"'
[ -s $Z/susp$N.txt ] && $PY collect.py $Z/config.json screen$N --redecide --label "2026-12-24 junk check, zh 1.20.0: screen $N (new arrivals read)" 2>&1 | grep -E '"(added|unchanged|redecided)"'
cd $W/he/backend; .venv/bin/python $R/route.py $Z/config.json 2>&1 | grep -v '"event"' | grep -E '"(pending|window|removed)"'
echo DONE
