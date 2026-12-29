#!/bin/bash
# tout_er.sh : pose d'essai sur une copie de la map nue (deux fois), puis controle de ce qui flotte
S=/tmp/claude-0/s/676820219990/scratchpad;E=$S/equipes;D=$E/ecole;cd $D/donnees;T=$D/essai/etat
rm -rf $T $D/donnees/avant_er.npz;mkdir -p $T;cp -r $E/final/avant_lieux/pret3 $T/pret;cp -r $E/final/avant_lieux/data3 $T/data
bash py.sh verifie_er.py $T/pret | cut -c1-600
for k in 1 2;do bash py.sh pose.py $T/pret $T/data | tail -6 | cut -c1-420;md5sum $T/pret/m2_carte.json $T/pret/m2_jeu.json $T/pret/m2_sol.bin.gz $T/pret/m2_loin.bin.gz | cut -c1-8 | tr '\n' ' ';echo;done
MAX=60 bash py.sh $E/final/flotte.py $T/pret DERNIER-RANG > $D/essai/flotte.log;grep -c . $D/essai/flotte.log;cut -c1-150 $D/essai/flotte.log | tail -${1:-14}
