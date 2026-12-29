#!/bin/bash
# bots3.sh NOM : essai de TÔLE-FROIDE avec 24 bots (S/equipes/ESSAI_LIEU.md), port 8830
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/temoin29
LIEU="TÔLE-FROIDE" RAYON=95 METIER=decor VIDE=1 HASH= PORT=8830 EQUIPE=v26/temoin bash $S/v25/tour.sh 5 env EQUIPE=v26/temoin bash jeu/outils/essai.sh $1 lieu_bots; echo VU >> jeu/sortie/$1.log
