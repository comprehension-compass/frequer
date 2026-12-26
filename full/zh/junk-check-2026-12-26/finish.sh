#!/bin/bash
# finish.sh N: adjudicate, apply, route
N=$1; . /root/env.sh; Z=/root/rev2; cd $R
[ -s $Z/pend$N.txt ] && $PY review.py $Z/config.json $Z/r$N.tsv round$N --decisions keep,drop,merge --adjudicate > $Z/round$N-adj.log 2>&1 &
[ -s $Z/susp$N.txt ] && $PY review.py $Z/config.json $Z/s$N.tsv screen$N --rules prompts/zh/rules-unflagged.md --decisions keep,drop,merge --adjudicate > $Z/screen$N-adj.log 2>&1 &
wait; grep -h undecided\" $Z/round$N-adj.log $Z/screen$N-adj.log 2>/dev/null
[ -s $Z/pend$N.txt ] && $PY collect.py $Z/config.json round$N --redecide --label "2026-12-26 zh 1.33.0: flagged arrivals $N" | grep -E 'added|redec'
[ -s $Z/susp$N.txt ] && $PY collect.py $Z/config.json screen$N --redecide --label "2026-12-26 zh 1.33.0: arrivals read $N" | grep -E 'added|redec'
[ "$2" = noroute ] || { cd $W/he/backend; $PY $R/route.py $Z/config.json 2>&1 | grep -E '"(pending|window|removed|merges)"'; }
