#!/bin/bash
# essai.sh : repart de final/etat, pose nos stations dans essai/ (une minute)
cd /tmp/claude-0/s/676820219990/scratchpad/equipes; I=remplit/stations/essai
cp final/etat/pret/{m2_carte,m2_reseau,m2_voies}.json final/etat/pret/m2_voies.bin.gz $I/pret/; cp final/etat/data/m2_placements.json $I/data/
SEULS=stations flock calcul.lock timeout 58 ../blender/env/bin/python remplit/pose.py $I/pret $I/data 2>&1 | tail -${1:-9} | cut -c1-${2:-1800}
