# cycle.sh <n> <config>: apply names, commit them, route, review flagged + unread, in two streams
S=/tmp/claude-0/-home-user/85e4828d-0862-59ec-a223-d2be735973ae/scratchpad; N=$1; C=$2; set -e
. $S/fq/env.sh; export PYTHONPATH=.:/home/user/frequer:$S/fq/site
cp /home/user/honeyeater/reference/learnable-names/id.json $S/ref/reference/learnable-names/id.json
$PY /home/user/frequer/scripts/review/route.py $C
W=$(python3 -c "import json;print(json.load(open('$C'))['window'])")
awk -F'\t' -v w=$W '$3=="pending"&&$8<=w+2{print $2}' $S/fq/rev/routed.tsv > $S/fq/rev/r$N.txt; wc -l $S/fq/rev/r$N.txt
cd /home/user/frequer; R=scripts/review; U=$PWD/$R/prompts/id/rules-unflagged.md
SK=$(cd $S/fq/rev; ls -d triage triageb triagec* 2>/dev/null | tr '\n' ' ')
python3 $R/screen.py $C triagec$N --pool keep --skip-read $SK
[ -s $S/fq/rev/r$N.txt ] && bash $S/fq/ex.sh $C $S/fq/rev/r$N.txt $S/fq/rev/r$N.tsv 2 &
[ -s $S/fq/rev/triagec$N/candidates.txt ] && bash $S/fq/ex.sh $C $S/fq/rev/triagec$N/candidates.txt $S/fq/rev/u$N.tsv 2 --notes $S/fq/rev/triagec$N/candidates.tsv &
wait
[ ! -s $S/fq/rev/r$N.txt ] || ( python3 $R/review.py $C $S/fq/rev/r$N.tsv round$N && python3 $R/review.py $C $S/fq/rev/r$N.tsv round$N --adjudicate && python3 $R/collect.py $C round$N --label "round $N (flagged lemmas that moved up)" ) > $S/fq/rev/r$N.log 2>&1 
[ ! -s $S/fq/rev/triagec$N/candidates.txt ] || ( python3 $R/review.py $C $S/fq/rev/u$N.tsv triage$N --rules $U && python3 $R/review.py $C $S/fq/rev/u$N.tsv triage$N --rules $U --adjudicate && python3 $R/collect.py $C triage$N --label "triage $N (unflagged lemmas that moved up)" ) > $S/fq/rev/u$N.log 2>&1 
python3 $S/names/pend.py > $S/names/p$N.tsv; [ ! -s $S/names/p$N.tsv ] || python3 $S/names/list.py $N $S/names/p$N.tsv ; [ ! -s $S/names/p$N.tsv ] || python3 $S/names/apply.py $N
tail -n 9 $S/fq/rev/r$N.log $S/fq/rev/u$N.log 2>/dev/null || true
