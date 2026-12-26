#!/bin/bash
# two pages one after the other
M=/tmp/claude-0/s/676820219990/scratchpad/v27/moteur; cd $M
MAXT=1300 MAXS=1280 DEV=1 RED=4 APRES="$APRES_" VUES="$VUES_" bash outils/lance.sh v2 vues.cjs 6 480 270
MAXT=1500 MAXS=1480 DEV=1 RED=8 VIDE=1 SEC=200 bash outils/lance.sh r1 robot.cjs 5 480 270
