#!/bin/bash
# bash deux.sh <folder> <sources in v171> <port> <ile> <script.js> : two pages that play together
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v171/patrouille; export DOSSIER=$PWD/$1 PORT=$3 BASE=$S/v171/$2; AT=$S/v17/outils/m2/at_libre.sh; mkdir -p $DOSSIER/neuf $DOSSIER/essais; [ -e $DOSSIER/f ] || ln -s $S/v171/patrouille/f $DOSSIER/f; rm -f $DOSSIER/crochets.py
bash $S/v15/outils/refaire.sh $DOSSIER | tail -1; cd $DOSSIER; GENRE=aveugle bash $AT ouvrir; bash $AT relais; for n in a b; do bash $AT neuf page=$n mode=rien ile=$4; done; cp ../essais/$5 essais/; timeout 290 bash $AT script essais/$5 s=280; bash $AT fermer; echo FINI
