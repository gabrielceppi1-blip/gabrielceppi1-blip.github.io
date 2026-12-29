#!/bin/bash
# essai_bots.sh NOM : 24 bots 2 min dans BÉTON-FRAIS, puis portes, coffres et 60 endroits (port 8828)
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/beton; cd $D
PROG=$D/jeu/sortie/m2.dev.final.js LIEU="BÉTON-FRAIS" METIER=decor VIDE=1 HASH= PORT=8828 EQUIPE=v26/beton2 bash $S/v25/tour.sh 6 bash jeu/outils/essai.sh $1 lieu_bots > $D/$1.out 2>&1; echo FINB >> $D/$1.out
