#!/bin/bash
# robots.sh <nom> [JOBS] [NEUF] : the 50 robots on the present trial link of the team (S/web/m2), nothing drawn, one page. Goes on where it stopped with the same VERSION. Then data/LISTE by liste.py.
S=/tmp/claude-0/s/676820219990/scratchpad; R=$S/v27/robots; bash $S/v26/serveur26.sh
if [ -n "$NEUF" ] || [ ! -d $S/web/robots ]; then T=$S/web/robots.$$; cp -al $S/web/m2 $T && { [ -d $S/web/robots ] && mv $S/web/robots $S/web/robots.vieux.$$ && find $S/web/robots.vieux.$$ -delete; mv $T $S/web/robots; cp $S/v27/tout/m2.dev.js $R/m2.dev.js; }; fi
cd $R/outils; : > $R/log/$1.log
JOBS=$2 AVANT="${PLEIN:-window.M2_VIDE=1};${AVANT}" RIEN=1 VIDE=1 REDUIT=8 PLAN=${PLAN:-robots} MAXS=${MAXS:-1500} bash $S/v25/tour.sh ${GO:-4} timeout ${DUR:-1700} nice -n 5 env EQUIPE=v26/robots27 node page.cjs "http://127.0.0.1:8761/robots/#m2" $R/log/$1.log 480 270 > $R/log/$1.out 2>&1; echo FINI >> $R/log/$1.log
