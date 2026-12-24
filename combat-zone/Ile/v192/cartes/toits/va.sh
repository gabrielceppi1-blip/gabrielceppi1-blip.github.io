#!/bin/bash
# va.sh <id> <level> [sans_lumiere]
cd /tmp/claude-0/s/676820219990/scratchpad/v192; O=$PWD/outils; PY=/tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python
FILS=${FILS:-3} timeout ${T:-98} $PY -I $PWD/cartes/faire4.py "$@" 2>&1 | grep -v "^\*\*\*\|^CHANGE\|^[1234]\. «\|^The other\|^Info: Baking\|^[0-9]\. " | tail -${N:-28}; date -u +%T
