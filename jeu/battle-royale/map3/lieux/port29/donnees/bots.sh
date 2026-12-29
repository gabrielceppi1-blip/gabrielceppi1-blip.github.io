#!/bin/bash
# bots.sh NOM : essai du port avec 24 bots (voir S/equipes/ESSAI_LIEU.md), port 8825
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/port29
LIEU="PORT-ROUILLE" METIER=decor VIDE=1 HASH= PORT=8825 EQUIPE=v26/port bash $S/v25/tour.sh 5 env EQUIPE=v26/port bash jeu/outils/essai.sh $1 lieu_bots; echo VU >> jeu/sortie/$1.log
