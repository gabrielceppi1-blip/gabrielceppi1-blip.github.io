#!/bin/bash
# tout_pv.sh : pose d'essai des trois lieux sur une copie de la map nue (deux fois), puis controle de ce qui flotte et des portes
S=/tmp/claude-0/s/676820219990/scratchpad;E=$S/equipes;D=$E/petits3;cd $D/donnees;T=$D/essai/etat
rm -rf $T $D/donnees/avant_pv_*.npz;mkdir -p $T/pret $T/data
for k in pret data;do for f in $E/final/avant_lieux/${k}3/*;do n=${f##*/};case $n in m2_*|*.json|*.gz) cp -r $f $T/$k/$n;; *) ln -s $f $T/$k/$n;; esac;done;done
for q in pont potager tuyaux;do echo "== $q";PV=$q bash py.sh verifie_pv.py $T/pret | cut -c1-420;done
for k in 1 2;do bash py.sh pose.py $T/pret $T/data | grep -v "^images .* \[\]$" | cut -c1-300;for f in m2_carte.json m2_jeu.json m2_loin.json m2_paquets.json;do md5sum < $T/pret/$f | cut -c1-8;done | tr '\n' ' ';for f in m2_sol.bin.gz m2_loin.bin.gz;do zcat $T/pret/$f | md5sum | cut -c1-8;done | tr '\n' ' ';echo;done
for n in "LE PONT CASSÉ" "LE POTAGER" "LES TUYAUX";do MAX=90 bash py.sh $E/final/flotte.py $T/pret "$n" > "$D/essai/flotte_${n##* }.log";echo "flotte $n : lignes a nous $(grep -cE '^ +(pv_|cm_|bf_pelle|ml_|entrepot_pv)' "$D/essai/flotte_${n##* }.log")";grep -E '^ +(pv_|cm_|bf_pelle|ml_|entrepot_pv)' "$D/essai/flotte_${n##* }.log" | cut -c1-150;done
