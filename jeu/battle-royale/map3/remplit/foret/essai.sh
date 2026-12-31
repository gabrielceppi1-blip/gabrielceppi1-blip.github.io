#!/bin/bash
# essai.sh : repart d'une copie propre de la map, pose la foret seule, dit les comptes
E=/tmp/claude-0/s/676820219990/scratchpad/equipes;cd $E/remplit/foret;mkdir -p essai/pret essai/data
cp $E/final/etat/pret/{m2_carte,m2_reseau}.json essai/pret/;cp $E/final/etat/data/m2_placements.json essai/data/
SEULS=${SEULS:-foret} timeout 58 flock $E/calcul.lock $E/../blender/env/bin/python $E/remplit/pose.py essai/pret essai/data
