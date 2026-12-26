#!/bin/bash
# fab.sh name: one vehicle → sortie/name (each apart, so that one can be made again alone); then outils/pack.py joins them
S=/tmp/claude-0/s/676820219990/scratchpad; V=$S/v21/vehicules; cp $V/neuf/plus_finale3.py $V/atelier/Ile/; cd $V/atelier/Ile
for n in "$@"; do mkdir -p $V/sortie/$n; ln -sfn ../Textures $V/sortie/$n/Textures
flock $S/v16/blender.lock timeout 900 $S/blender/env/bin/python plus_finale3.py $S/libre/mod $S/libre/tex $V/sortie/$n $V/dl/full $n > $V/log/fab_$n.txt 2>&1; echo fini $? >> $V/log/fab_$n.txt; done
