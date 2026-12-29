#!/bin/bash
# tout.sh : cuit tous les batiments en 12 parts (chaque part prend le verrou), puis reunit
E=/tmp/claude-0/s/676820219990/scratchpad/equipes;cd $E/remplit/batiments;P=$E/../blender/env/bin/python;export OMP_NUM_THREADS=1;rm -f essai/tirage_*.json a_sauter.json
seq 0 11|xargs -P 3 -I{} flock $E/calcul.lock timeout 110 nice -n 5 $P cuire.py {} 12 2>&1|sort -n
$P reunit.py
