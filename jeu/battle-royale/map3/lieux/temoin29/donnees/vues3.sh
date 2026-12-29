#!/bin/bash
# vues3.sh NOM "nom|heure|temps|x,y|x2,y2,dz[|z];…" : photos en jeu de TÔLE-FROIDE, port 8830 (chaine faite par w.py)
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/temoin29; cd $D; mkdir -p jeu/sortie/$1
METIER=decor bash $S/v25/tour.sh 6 env EQUIPE=v26/temoin PORT=8830 VIDE= METIER=decor PHOTO=$D/jeu/sortie/$1 LARGE=1280 HAUT=720 HASH= VUES="$2" bash jeu/outils/essai.sh $1 vues; echo VU >> jeu/sortie/$1.log
