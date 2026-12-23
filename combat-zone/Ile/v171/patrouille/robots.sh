#!/bin/bash
# bash robots.sh <folder> <sources in v171> <port> <ile> <list> [<monkey list>] : robots, then monkeys, on these sources
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v171/patrouille; export DOSSIER=$PWD/$1 PORT=$3 BASE=$S/v171/$2; AT=$S/v17/outils/m2/at_libre.sh; mkdir -p $DOSSIER/neuf $DOSSIER/essais; [ -e $DOSSIER/f ] || ln -s $S/v171/patrouille/f $DOSSIER/f; rm -f $DOSSIER/crochets.py
echo "export DOSSIER=$DOSSIER PORT=$PORT BASE=$BASE; AT=$AT" > $DOSSIER/moi.sh
bash $S/v15/outils/refaire.sh $DOSSIER | tail -1; GENRE=aveugle bash $AT ouvrir; bash $AT neuf mode=rien ile=$4
bash $S/v17/robots/campagne.sh $DOSSIER $DOSSIER/r.log < $5; [ -n "$6" ] && cp $S/v17/robots/singe_jeu.js $DOSSIER/essais/ && bash $S/v17/robots/singes.sh $DOSSIER $DOSSIER/s.log < $6; bash $AT fermer; echo FINI $(date -u +%H:%M:%S) >> $DOSSIER/r.log
