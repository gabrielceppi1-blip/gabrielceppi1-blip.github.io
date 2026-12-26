#!/bin/bash
# the last proof: blind page (places, moving things, a match of each kind on both maps), then the pictures of the menu
D=/tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps; S=/tmp/claude-0/s/676820219990/scratchpad; cp $D/outils/dm_bouge.js $D/atelier/essais/
SEC=285 bash $S/v25/tour.sh 5 nice bash $D/outils/dm_essai.sh finA 'voir.js={"L":["fonderie","moulin"]}' 'dm_bouge.js={}' 'match.js={"L":[["h24","fonderie"],["rd","fonderie"],["h24","moulin"],["rd","moulin"]],"ms":60000,"sec":900}'
rm -f $D/log/double.txt; SOUS=apres bash $S/v25/tour.sh 8 bash $D/outils/dm_double.sh; echo FINI > $D/log/fin.txt
