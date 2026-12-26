#!/bin/bash
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/saut/outils; mkdir -p log; O=log/$1.log; : > $O; [ -e /tmp/claude-0/s/676820219990/scratchpad/v26/saut/outils/morceau.js ] || exit 1
bash $S/v25/tour.sh 4 timeout 900 nice -n 3 node ${PAGE:-morceau.cjs} "$@" >> $O 2>&1; echo FIN >> $O
