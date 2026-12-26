#!/bin/bash
# lance.sh <nom> <plan.cjs> [Go] [W H] : a page of the trial link, waiting for its turn. Journal: log/<nom>.log ; last line: FINI
S=/tmp/claude-0/s/676820219990/scratchpad; M=$S/v27/moteur; mkdir -p $M/log; cd $M; bash $S/v26/serveur26.sh; : > log/$1.log
bash $S/v25/tour.sh ${3:-6} timeout ${MAXT:-1500} node outils/essai.cjs log/$1.log outils/$2 ${4:-960} ${5:-540} > log/$1.out 2>&1; echo FINI >> log/$1.log
