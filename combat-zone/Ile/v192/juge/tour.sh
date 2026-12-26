#!/bin/bash
# tour.sh <id> [args]: 12 views → sheet juge/<id>.jpg + numbers
id=$1; shift; S=/tmp/claude-0/s/676820219990/scratchpad/v192; cd $S; [ -n "$GARDE" ] || python3 juge/vues.py $id ${N:-12}; mkdir -p juge/f/$id; rm -f juge/f/$id/*.jpg
NODE_PATH=/opt/node22/lib/node_modules nice -n 5 timeout 400 node juge/banc/banc.cjs $id liste=$S/juge/f/$id.json w=1280 h=720 "$@" 2>&1 | grep -v "GL Driver" | grep -v "^/tmp" > juge/f/$id.log
python3 juge/feuille.py $id
