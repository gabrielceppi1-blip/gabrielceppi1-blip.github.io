#!/bin/bash
# tout_cl.sh : pose d'essai sur une copie de la map nue (deux fois), puis controle de ce qui flotte
S=/tmp/claude-0/s/676820219990/scratchpad;E=$S/equipes;D=$E/lotissement;cd $D/donnees;T=$D/essai/etat
rm -rf $T $D/donnees/avant_cl.npz;mkdir -p $T/pret $T/data
# copie legere : les gros fichiers jamais modifies sont des liens, le reste une vraie copie
for k in pret data;do for f in $E/final/avant_lieux/${k}3/*;do n=${f##*/};case $n in m2_*|*.json|*.gz) cp -r $f $T/$k/$n;; *) ln -s $f $T/$k/$n;; esac;done;done
bash py.sh verifie_cl.py $T/pret | cut -c1-600
for k in 1 2;do bash py.sh pose.py $T/pret $T/data | tail -6 | cut -c1-420;for f in m2_carte.json m2_jeu.json m2_loin.json m2_paquets.json;do md5sum < $T/pret/$f | cut -c1-8;done | tr '\n' ' ';for f in m2_sol.bin.gz m2_loin.bin.gz;do zcat $T/pret/$f | md5sum | cut -c1-8;done | tr '\n' ' ';echo;done
MAX=60 bash py.sh $E/final/flotte.py $T/pret "CLAIR-ALLÉE" > $D/essai/flotte.log;grep -c . $D/essai/flotte.log;cut -c1-150 $D/essai/flotte.log | tail -${1:-14}
