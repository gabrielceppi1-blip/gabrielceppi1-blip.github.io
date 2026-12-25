#!/bin/bash
# file26.sh : what waits for a place, one after the other (blind)
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26
L=""; for m in quai7 bourg depot9 gare scierie hameau usine marche chantier base port cite ferme ruines casse cale lilas; do L="$L,[\"$1\",\"$m\",45]"; done
bash $S/v25/tour.sh 5 bash atelier26/lance.sh pm "c_jeux.js={\"L\":[${L:1}]}" 'l13.js={"places":1,"tours":[1,5,10,21,50],"sec":60,"bus":1}' 'zomb.js={"carte":"valbrune","tours":[2,10,21,50,100],"sec":15}' 'br.js={"sec":900,"ms":200000}'
