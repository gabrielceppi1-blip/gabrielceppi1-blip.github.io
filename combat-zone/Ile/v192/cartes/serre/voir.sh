#!/bin/bash
# voir.sh <id> <niveau> [views for the bench…]: builds, then takes the pictures; everything in the log
ID=$1; NV=$2; shift 2; cd /tmp/claude-0/s/676820219990/scratchpad/v192; O=$PWD/outils; PY=/tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python; date -u
$PY -I $O/faire.py $ID $NV 2>&1 | grep -v 'INFO\|Deprec\|use_nodes\|^\*\*\*\|^Builder\|^Same\|^Ours\|^Info\|^$' | tail -32
[ -f cartes/$ID/finir.py ] && python3 -I cartes/$ID/finir.py cartes/$ID/sortie/esc_${ID}_lum.webp
date -u; [ $# -gt 0 ] && NODE_PATH=/opt/node22/lib/node_modules timeout 200 node $O/banc/banc.cjs $ID "$@"; date -u; echo FINI
