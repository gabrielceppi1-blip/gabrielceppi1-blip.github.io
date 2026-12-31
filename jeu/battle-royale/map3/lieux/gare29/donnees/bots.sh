#!/bin/bash
# bots.sh NOM : essai avec bots dans la gare
[ -n "$ESSAI" ] || { echo "essais en jeu arretes (ordre du joueur, 28 dec., 11 h 05) : ESSAI=1 pour les relancer a la fin, sur la map entiere"; exit; }
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/gare29
bash $S/v25/tour.sh 5 env LIEU="GARE-MINUIT" METIER=decor VIDE=1 HASH= PORT=8826 EQUIPE=v26/gare29 bash jeu/outils/essai.sh $1 lieu_bots
