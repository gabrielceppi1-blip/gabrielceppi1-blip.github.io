#!/bin/bash
# go.sh id niveau "args du banc"
cd /tmp/claude-0/s/676820219990/scratchpad/v192; id=$1; niv=$2; shift 2; L=cartes/$id/tmp; mkdir -p $L; rm -f $L/fini
FILS=${FILS:-3} timeout 900 /tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python -I outils/faire.py $id $niv > $L/log.txt 2>&1
echo "faire $(date -u +%T)" > $L/fini0
NODE_PATH=/opt/node22/lib/node_modules timeout 240 node outils/banc/banc.cjs $id dehors=0 "$@" > $L/banc.txt 2>&1
date -u > $L/fini
