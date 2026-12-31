#!/bin/bash
# essaie.sh : copie de la map finie (liens), pose deux fois, controles
S=/tmp/claude-0/s/676820219990/scratchpad;D=$S/equipes/quetes;T=$D/essai/etat;cd $D
if [ "$1" != garde ];then rm -rf $T donnees/avant_qt.npz;mkdir -p $T/pret $T/data;for k in pret data;do for f in $S/equipes/final/vite/tout31/$k/*;do n=${f##*/};case $n in m2_carte.json|m2_jeu.json|m2_paquets.json|m2_sol.bin.gz|fichiers.json) cp $f $T/$k/$n;; *) ln -s $(readlink -f $f) $T/$k/$n;; esac;done;done;fi
[ -f donnees/coffre_qt.json ]||bash donnees/py.sh $D/donnees/trouve_qt.py $T/pret
for i in 1 2;do echo "-- pose $i";bash donnees/py.sh $D/donnees/pose.py $T/pret $T/data;(cd $T/pret;md5sum m2_carte.json m2_jeu.json m2_paquets.json|cut -c1-8;zcat m2_sol.bin.gz|md5sum|cut -c1-8)|tr '\n' ' ';echo;done
