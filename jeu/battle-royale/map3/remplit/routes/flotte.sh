#!/bin/bash
# flotte.sh : controle « rien ne flotte » sur ce que nous posons, 9 carres
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/routes
for x in ${X:--385 165 715}; do for y in ${Y:--480 70 620}; do MAX=${MAX:-3} OPENBLAS_NUM_THREADS=2 flock ../../calcul.lock timeout 58 ../../../blender/env/bin/python flotte_nous.py essai/pret $x,$y 275 > /tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/routes/essai/fl_${x}_$y.txt 2>&1; echo "$x,$y fin $?"; done; done
