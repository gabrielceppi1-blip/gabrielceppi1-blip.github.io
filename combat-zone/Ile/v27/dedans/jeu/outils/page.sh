#!/bin/bash
# page.sh <journal> <PLAN> [Go] : the true page of the game with MONTAMBRE 2 on the trial ground (essai/monte.py first). VIDE= (empty) to draw, PHOTO=folder, REDUIT, HASH. Journal log/<nom>.log, last line FINI.
S=/tmp/claude-0/s/676820219990/scratchpad; J=$S/v27/dedans/jeu; bash $S/v26/serveur26.sh; cd $J/outils; : > $J/log/$1.log; [ -n "$PHOTO" ] && mkdir -p $PHOTO
REDUIT=${REDUIT:-8} VIDE=${VIDE-1} PLAN=$2 MAXS=${MAXS:-1500} bash $S/v25/tour.sh ${3:-5} timeout ${DUR:-1700} env EQUIPE=v26/dedans27 node page.cjs "http://127.0.0.1:8761/${LIEN:-m2d}/${HASH-#m2}" $J/log/$1.log ${LARGE:-480} ${HAUT:-270} > $J/log/$1.out 2>&1; echo FINI >> $J/log/$1.log
