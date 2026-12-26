#!/bin/bash
# finale.sh <journal> : the last trials on the assembled game: three small maps, zombies ten rounds, the page's work for one picture (new version, then the 2.1)
cd /tmp/claude-0/s/676820219990/scratchpad/v22/rue;L=();for c in ${CARTES:-usine gare bourg};do L+=("robot_m.js={\"m\":\"mme\",\"carte\":\"$c\",\"sec\":620,\"dur\":0}");done
bash monts/r2.sh 25 $1 "${L[@]}" 'zomb.js={"carte":"hameau","tours":[1,2,3,4,5,6,7,8,9,10],"sec":18}' 'temps2.js={}' 'cpu25.js={}'; bash monts/r2.sh 0 $1 'temps2.js={}' 'cpu25.js={}'
