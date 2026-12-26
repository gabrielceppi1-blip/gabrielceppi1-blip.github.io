#!/bin/bash
# go_b2b.sh id niveau "args du banc": cooks with faire2.py (OIDN), then the pictures
cd /tmp/claude-0/s/676820219990/scratchpad/v192; id=$1; niv=$2; shift 2; L=cartes/$id/tmp; mkdir -p $L; rm -f $L/fini
FILS=${FILS:-3} timeout 2400 nice -n 10 ../blender/env/bin/python -I cartes/faire2.py $id $niv > $L/log.txt 2>&1
echo "faire $(date -u +%T)" > $L/fini0
[ -n "$1" ] && NODE_PATH=/opt/node22/lib/node_modules timeout 300 nice -n 5 node cartes/banc_b2/banc.cjs $id dehors=0 "$@" > $L/banc.txt 2>&1
date -u > $L/fini
