#!/bin/bash
# fin1.sh <id> <level>: bakes (or takes the light already baked), finishes, then puts everything in sortie/ at once
S=/tmp/claude-0/s/676820219990/scratchpad; id=$1; D=$S/v192/cartes/$id; export SO_=$D/tmp/out; mkdir -p $SO_; cd $S/v192
FILS=${FILS:-3} nice -n ${NI:-10} $S/blender/env/bin/python -I cartes/faire5.py $id $2 > $D/$2.log 2>&1 && grep -q "s fini" $D/$2.log && $S/blender/env/bin/python -I cartes/finir1.py $id eau nav >> $D/$2.log 2>&1 && for f in $SO_/*; do cp $f $D/sortie/.n_$(basename $f); done && for f in $SO_/*; do mv -f $D/sortie/.n_$(basename $f) $D/sortie/$(basename $f); done && date -u > $D/tmp/fini
