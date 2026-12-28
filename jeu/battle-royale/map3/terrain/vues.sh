#!/bin/bash
# vues.sh NOM "nom|heure|temps|x,y|x2,y2,dz[|z];…" : photos en jeu sur la nouvelle map
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/terrain3; cd $D; mkdir -p jeu/sortie/$1
METIER=decor bash $S/v25/tour.sh 5 env EQUIPE=v26/terrain33 PORT=8814 VIDE= METIER=decor PHOTO=$D/jeu/sortie/$1 LARGE=1280 HAUT=720 HASH= VUES="$2" bash jeu/outils/essai.sh $1 vues; echo VU >> jeu/sortie/$1.log
