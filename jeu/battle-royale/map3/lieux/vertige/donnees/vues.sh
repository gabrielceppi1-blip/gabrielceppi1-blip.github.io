#!/bin/bash
# vues.sh NOM "nom|heure|temps|x,y|x2,y2,dz[|z];…" : photos en jeu de VERTIGE, port 8831 (8821 est pris par le serveur de carte3, qui sert l ancienne ile)
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/vertige; cd $D; mkdir -p jeu3/sortie/$1
METIER=decor bash $S/v25/tour.sh 6 env EQUIPE=v26/vertige PORT=8831 VIDE= METIER=decor PHOTO=$D/jeu3/sortie/$1 LARGE=1280 HAUT=720 HASH= VUES="$2" bash jeu3/outils/essai.sh $1 ${3:-vues}; echo VU >> jeu3/sortie/$1.log
