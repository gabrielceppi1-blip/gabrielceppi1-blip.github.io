#!/bin/bash
# bash traces.sh <folder> <sources> <port> <out.json>
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v171/patrouille; export DOSSIER=$PWD/$1 PORT=$3 BASE=$S/v171/$2; AT=$S/v17/outils/m2/at_libre.sh; mkdir -p $DOSSIER/neuf $DOSSIER/essais; [ -e $DOSSIER/f ] || ln -s $S/v171/patrouille/f $DOSSIER/f; rm -f $DOSSIER/crochets.py
bash $S/v15/outils/refaire.sh $DOSSIER | tail -1; cd $DOSSIER; GENRE=aveugle bash $AT ouvrir; bash $AT neuf mode=rien ile=2; (echo "globalThis.ARGS_={m:'solo',sec0:45,sec1:170,seed:21,out:'$4'};"; cat ../essais/traces_n.js) > essais/_t.js; timeout 200 bash $AT script essais/_t.js s=190; bash $AT fermer; echo FINI
