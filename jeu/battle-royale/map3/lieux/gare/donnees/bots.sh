#!/bin/bash
# bots.sh NOM : essai avec bots dans la gare
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/gare
bash $S/v25/tour.sh 5 env LIEU="GARE-MINUIT" METIER=decor VIDE=1 HASH= PORT=8826 EQUIPE=v26/gare bash jeu/outils/essai.sh $1 lieu_bots
