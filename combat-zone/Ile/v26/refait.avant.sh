#!/bin/bash
# refait.sh [data folder] [code folder] : the boxes of collision_formes.js made again for all that stands on the maps of THESE data (default: plus26, v26/Final26). 2 minutes. To run when objects or maps have changed; only neuf/collision_formes.js is written.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/collisions/atelier/node; export DATA=${1:-plus26}; unset APRES; bash c26.sh ${2:-$S/v26/Final26} && node plans.mjs | cut -c1-300 && node repare.mjs && APRES=1 node mesure.mjs reste.json | head -1
