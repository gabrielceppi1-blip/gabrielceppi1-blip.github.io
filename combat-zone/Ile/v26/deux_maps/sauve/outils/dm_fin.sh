#!/bin/bash
D=/tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps; S=/tmp/claude-0/s/676820219990/scratchpad
rm -f $D/atelier/log/{vues,infD}.log; cp $D/outils/dm_bouge.js $D/atelier/essais/
SEC=285 bash $S/v25/tour.sh 5 nice bash $D/outils/dm_essai.sh infD 'dm_bouge.js={"k":"moulin"}' 'match.js={"L":[["inf","moulin"],["inf","moulin"],["inf","moulin"],["inf","moulin"],["inf","moulin"],["inf","fonderie"],["inf","fonderie"],["inf","fonderie"],["inf","fonderie"],["inf","fonderie"]],"ms":25000,"sec":900}'
QUOI=fonderie,moulin bash $S/v25/tour.sh 8 bash $D/outils/dm_vues.sh
