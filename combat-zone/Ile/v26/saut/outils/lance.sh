#!/bin/bash
# lance.sh <name> <views…> : in its turn, in the background; log/<name>.log
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/saut/outils; mkdir -p log; O=log/$1.log; : > $O; exec bash $S/v25/tour.sh ${GO:-5} nice -n 5 timeout 900 node morceau.cjs "$@" > $O 2>&1
