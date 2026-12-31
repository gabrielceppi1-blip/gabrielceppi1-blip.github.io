#!/bin/bash
# tout_pu.sh : pose d'essai sur une copie de la map nue (deux fois), puis controle de ce qui flotte et des portes. Effacer ensuite essai/etat
S=/tmp/claude-0/s/676820219990/scratchpad;E=$S/equipes;D=$E/petits2;cd $D/donnees;T=$D/essai/etat
rm -rf $T $D/donnees/avant_pu_*.npz;mkdir -p $T/pret $T/data
for k in pret data;do for f in $E/final/avant_lieux/${k}3/*;do n=${f##*/};case $n in m2_*|*.json|*.gz) cp -r $f $T/$k/$n;; *) ln -s $f $T/$k/$n;; esac;done;done
for q in ci an tr;do PU=$q bash py.sh verifie_pu.py $T/pret | grep -v "^ *PRIORITE" | cut -c1-420;done
for k in 1 2;do bash py.sh pose.py $T/pret $T/data | cut -c1-330;for f in m2_carte.json m2_jeu.json m2_loin.json m2_paquets.json;do md5sum < $T/pret/$f | cut -c1-8;done | tr '\n' ' ';for f in m2_sol.bin.gz m2_loin.bin.gz;do zcat $T/pret/$f | md5sum | cut -c1-8;done | tr '\n' ' ';echo;done
for c in "-244,692" "905,505" "-52,-568";do MAX=60 bash py.sh $E/final/flotte.py $T/pret $c 45;done > $D/essai/flotte.log;grep -c . $D/essai/flotte.log;cut -c1-170 $D/essai/flotte.log | tail -${1:-24}
bash py.sh $E/final/portes_libres.py $D/pret | tail -12 | cut -c1-200
