#!/bin/bash
# essai.sh : pose des secrets sur une copie en liens de la map du moment (final/etat), jamais sur l'original
E=/tmp/claude-0/s/676820219990/scratchpad/equipes;D=$E/remplit/secrets4;T=$D/essai;mkdir -p $T/pret $T/data;ln -sfn $E/final/etat/pret/* $T/pret/;ln -sfn $E/final/etat/data/* $T/data/
for f in pret/m2_paquets.json pret/m2_carte.json pret/m2_reseau.json data/fichiers.json data/m2_placements.json;do cp --remove-destination $E/final/etat/$f $T/$f;done
python3 $D/kit/ajoute.py $T/pret $T/data;cd $D;python3 -c "
import sys;sys.path[:0]=['$E/remplit','$D']
from outil import Map
import pose_secrets4 as Q
X=Map('$T/pret','$T/data');Q.pose(X);X.ecris()"
