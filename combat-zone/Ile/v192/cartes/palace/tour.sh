#!/bin/bash
# tour.sh <niveau> <out> args… : bakes the palace then the sheet
cd /tmp/claude-0/s/676820219990/scratchpad/v192; n=$1; o=$2; shift 2
FILS=${FILS:-4} timeout 1500 nice -n 5 /tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python -I cartes/palace/faire_p.py ${ID:-palace} $n > cartes/${ID:-palace}/tmp/$n.log 2>&1; grep -E ' s |A vers|debout|trous|vue|triangles|poids|Error|error' cartes/${ID:-palace}/tmp/$n.log | grep -v INFO
[ $# -gt 0 ] && cartes/voir3.sh ${ID:-palace} $o ombre=2048 "$@"; date -u
