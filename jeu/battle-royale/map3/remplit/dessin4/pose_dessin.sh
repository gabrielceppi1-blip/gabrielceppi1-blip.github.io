#!/bin/bash
# pose_dessin.sh <pret> <data> : tout dessin4, dans l'ordre, a brancher juste apres « collisions » (avant donnees3) ; environ 1 min 30
set -e; I=$(dirname $(realpath $0)); PY=/tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python
$PY $I/uv.py $1 $2; for v in near moyen far; do $PY $I/clig.py $1 $2 $v; done; $PY $I/hauteurs.py $1 $2
