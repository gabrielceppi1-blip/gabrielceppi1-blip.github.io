#!/bin/bash
# lance.sh <nom> <plan.cjs> [Go] [W H] : a page of the trial link, waiting for its turn. Journal: log/<nom>.log ; last line: FINI
# The island goes first (tour.sh, 26 Dec), but a page of ours that has waited longer than theirs stops both: then we take our own place back and stand behind them.
S=/tmp/claude-0/s/676820219990/scratchpad; M=$S/v27/multi; F=$S/v25/file_tours; mkdir -p $M/log; cd $M; bash $S/v26/serveur26.sh; : > log/$1.log
while :; do bash $S/v25/tour.sh ${3:-6} timeout ${MAXT:-1500} node outils/essai.cjs log/$1.log outils/$2 ${4:-960} ${5:-540} > log/$1.out 2>&1 & T=$!; sleep 2; R=0
 while A=$(ls $F | grep "\.$T\." | head -1); [ -n "$A" ] && kill -0 $T 2>/dev/null; do B=$(ls $F | grep "\.tout27$" | sort -n | head -1)
  if [ -n "$B" ] && kill -0 $(cut -d. -f2 <<<"$B") 2>/dev/null && [ "${A%%.*}" -lt "${B%%.*}" ]; then kill $T; R=1; break; fi; sleep 4; done
 wait $T 2>/dev/null; [ $R = 1 ] || break; sleep 3; done; echo FINI >> log/$1.log
