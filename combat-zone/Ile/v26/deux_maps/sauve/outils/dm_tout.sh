#!/bin/bash
# dm_tout.sh <map> <log> : true pictures of one map, then the blind page: places, moving things, six whole matches
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v26/deux_maps; K=$1; rm -f $D/atelier/log/$2.log $D/atelier/log/vues.log
[ -n "$SANSVUES" ] || QUOI=${QUOI:-$K} bash $S/v25/tour.sh 8 bash $D/outils/dm_vues.sh
[ -n "$SANSMATCH" ] && exit
cp $D/outils/dm_bouge.js $D/atelier/essais/
SEC=285 bash $S/v25/tour.sh 5 nice bash $D/outils/dm_essai.sh $2 'voir.js={"L":["'$K'"],"P":{"fonderie":[["passerelle",0,0,3]],"moulin":[["grenier",-11,0,3],["passerelle",0,4.7,3],["gué",0,-4.5,-0.3],["plateforme scierie",8.2,2,3]]}}' 'dm_bouge.js={"k":"'$K'"}' 'match.js={"L":[["h24","'$K'"],["mme","'$K'"],["melee","'$K'"]],"ms":88000,"sec":900}' 'match.js={"L":[["rd","'$K'"],["conf","'$K'"],["inf","'$K'"]],"ms":88000,"sec":900}'
