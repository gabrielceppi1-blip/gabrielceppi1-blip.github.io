#!/bin/bash
# lots34.sh "a1,a2 a3,a4 …" : photos par lots de 2 (memoire), dans jeu/sortie/v34
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/final
for l in $1; do ../../blender/env/bin/python vues34.py $l >/dev/null 2>&1; bash photos_apres.sh v34; echo "$l $(date -u +%T) $(ls jeu/sortie/v34 | wc -l) $(grep -c CONTEXT_LOST jeu/sortie/v34_vues.log)"; done
