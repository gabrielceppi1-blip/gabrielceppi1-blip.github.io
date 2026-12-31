#!/bin/bash
# pose_flou7.sh <pret> <data> : a brancher juste apres flou6/pose_flou6.sh (avant donnees3) ; quelques secondes, relancable
set -e; exec /tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python $(dirname $(realpath $0))/flou7.py $1 $2
