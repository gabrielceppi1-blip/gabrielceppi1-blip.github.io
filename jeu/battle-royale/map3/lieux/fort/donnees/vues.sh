#!/bin/bash
# vues.sh NOM "nom|heure|temps|x,y|x2,y2,dz[|z];…" : photos en jeu de FORT-SILENCE, port 8823
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/fort; cd $D; mkdir -p jeu/sortie/$1
METIER=decor bash $S/v25/tour.sh 6 env EQUIPE=v26/fort PORT=8823 VIDE= METIER=decor PHOTO=$D/jeu/sortie/$1 LARGE=${L:-1280} HAUT=${H:-720} HASH= VUES="$2" bash jeu/outils/essai.sh $1 ${ETAPE:-vues}; echo VU >> jeu/sortie/$1.log
