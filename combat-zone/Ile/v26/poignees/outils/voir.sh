#!/bin/bash
# voir.sh <cases.json> <out.jpg> <columns> [w] [h] : the cases, drawn without a page
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/poignees; X=$PWD/log/exp$$; node outils/monte.cjs exporte.js $1 $X && flock -o $S/v16/blender.lock nice -n 10 $S/blender/env/bin/python outils/planche.py $X $2 $3 $4 $5 2>&1 | grep -E "planche|Error|line" ; rm -f $X.json $X.bin
