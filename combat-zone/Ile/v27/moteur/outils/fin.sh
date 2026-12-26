#!/bin/bash
# the proofs of the end, on the program that is sent (no DEV): pictures, then three minutes of play
M=/tmp/claude-0/s/676820219990/scratchpad/v27/moteur; cd $M
MAXT=1300 MAXS=1280 RED=2 ECRAN=1 APRES="$APRES_" VUES="$VUES_" bash outils/lance.sh f1 vues.cjs 7 480 270
MAXT=1200 RED=8 VIDE=1 SEC=195 bash outils/lance.sh f2 robot.cjs 5 480 270
