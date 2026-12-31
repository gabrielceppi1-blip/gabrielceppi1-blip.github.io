#!/bin/bash
# tout29.sh : pose d'essai sur une copie de la map nue (deux fois), puis controle de ce qui flotte
S=/tmp/claude-0/s/676820219990/scratchpad;E=$S/equipes;D=$E/aerodrome;cd $D/donnees;T=$D/essai/etat
rm -rf $T;mkdir -p $T;cp -r $E/final/avant_lieux/pret3 $T/pret;cp -r $E/final/avant_lieux/data3 $T/data
bash py.sh verifie29.py $T/pret | cut -c1-600
for k in 1 2;do bash py.sh pose.py $T/pret $T/data | tail -4 | cut -c1-400;done
MAX=60 bash py.sh $E/final/flotte.py $T/pret VENT-DEBOUT > $D/essai/flotte29.log;grep -c . $D/essai/flotte29.log;cut -c1-150 $D/essai/flotte29.log | tail -28
