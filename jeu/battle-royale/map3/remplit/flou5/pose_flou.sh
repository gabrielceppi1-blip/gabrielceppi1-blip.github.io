#!/bin/bash
# pose_flou.sh <pret> <data> : a brancher juste apres dessin4/pose_dessin.sh (avant donnees3) ; quelques secondes, relancable
set -e; exec /tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python $(dirname $(realpath $0))/flou5.py $1 $2
