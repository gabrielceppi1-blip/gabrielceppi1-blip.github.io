#!/bin/bash
# the ten weapons built again, then the sheet
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/armes; P=$S/blender/env/bin/python
flock -o $S/v16/blender.lock nice -n 10 $P outils/build.py > log/build.log 2>&1; echo "build $?"; grep -E "Error|octets" log/build.log | tail -3
[ -n "$1" ] && flock -o $S/v16/blender.lock nice -n 10 $P outils/planche10.py $S/v26/armes/vues/planche.jpg $1 > log/planche.log 2>&1; echo "planche $?"
