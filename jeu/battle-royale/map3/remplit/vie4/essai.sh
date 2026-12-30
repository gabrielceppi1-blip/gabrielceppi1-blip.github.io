#!/bin/bash
# essai.sh : pose sur une copie (liens), puis refait l'inondation a pied pour voir si un meuble bouche un passage, puis controle.py
E=/tmp/claude-0/s/676820219990/scratchpad/equipes;cd $E/remplit/vie4;P=$E/../blender/env/bin/python;export NUMBA_CACHE_DIR=$PWD/cache OMP_NUM_THREADS=1
rm -rf essai/pose;mkdir -p essai/pose/pret essai/pose/data sols2;ln -s $E/final/etat/pret/* essai/pose/pret/;ln -s $E/final/etat/data/* essai/pose/data/
for f in pret/m2_carte.json pret/m2_reseau.json data/m2_placements.json;do rm essai/pose/$f;cp $E/final/etat/$f essai/pose/$f;done
SEULS=vie4 flock $E/calcul.lock timeout 58 $P ../pose.py essai/pose/pret essai/pose/data 2>&1 | cut -c1-330
rm -f sols2/*;seq 0 7|VPR=$PWD/essai/pose/pret VDA=$PWD/essai/pose/data VSO=sols2 xargs -P 1 -I{} flock $E/calcul.lock timeout 58 nice -n 5 $P sols.py {} 8 > sols2.log 2>&1
flock $E/calcul.lock timeout 58 $P controle.py 2>&1 | grep -v TRONQ
