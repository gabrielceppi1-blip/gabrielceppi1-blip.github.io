#!/bin/bash
# tout_pv.sh : pose d'essai des trois lieux sur une copie de la map nue (deux fois), puis controle de ce qui flotte et des portes
S=/tmp/claude-0/s/676820219990/scratchpad;E=$S/equipes;D=$E/petits3;cd $D/donnees;T=$D/essai/etat
rm -rf $T $D/donnees/avant_pv_*.npz;mkdir -p $T/pret $T/data
for k in pret data;do for f in $E/final/avant_lieux/${k}3/*;do n=${f##*/};case $n in m2_*|*.json|*.gz) cp -r $f $T/$k/$n;; *) ln -s $f $T/$k/$n;; esac;done;done
for q in pont potager tuyaux;do echo "== $q";PV=$q bash py.sh verifie_pv.py $T/pret | cut -c1-420;done
