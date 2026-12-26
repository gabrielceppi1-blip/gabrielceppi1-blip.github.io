#!/bin/bash
# run.sh <name> <dev.js> ; env as page.cjs (PLAN, VIDE…)
S=/tmp/claude-0/s/676820219990/scratchpad; F=$S/v26/fluide; O=$F/log; rm -f $O/$1.fini $O/$1.log; echo "demande $(date -u +%T)" > $O/$1.out
export REDUIT=${REDUIT-8}; [ "$2" != - ] && export DEV=$2; export SORTIE=$O/$1 VIDE=${VIDE-1} MAXS=${MAXS:-900}
bash $F/outils/serveur.sh; bash $S/v25/tour.sh ${GO:-5} timeout $((MAXS+120)) node $F/outils/page.cjs http://127.0.0.1:8773/${LIEN:-lienfluide}/index.html $O/$1.log ${TAILLE:-480 270} >> $O/$1.out 2>&1; echo "fin $(date -u +%T)" >> $O/$1.out; touch $O/$1.fini
