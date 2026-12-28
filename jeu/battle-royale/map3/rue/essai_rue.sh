#!/bin/bash
# essai_rue.sh DOSSIER NOM PORT : photos en jeu de la rue (jeu3 = apres, jeu_avant = avant)
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/rue; mkdir -p $1/sortie/$2
METIER=decor bash /tmp/claude-0/s/676820219990/scratchpad/v25/tour.sh 6 env EQUIPE=v26/rue PORT=$3 VIDE= METIER=decor PHOTO=/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/$1/sortie/$2 LARGE=1280 HAUT=720 HASH= VUES="rue1|11|clair|94.5,-100.7|126.1,-78.7,4.6;rue2|11|clair|120.5,-82.8|143.2,-74.6,5.5;rue3|11|clair|165.4,-45.3|118.1,-84.7,4.2;ciel|11|clair|109.6,-148.5|130.1,-74.0,0|48.2" bash $1/outils/essai.sh $2 vues > $1/sortie/$2.sh.out 2>&1
