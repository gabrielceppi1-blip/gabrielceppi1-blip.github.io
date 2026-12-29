#!/bin/bash
# copie.sh [source] : la map avec tout pose, copie legere dans essai/etat (gros fichiers jamais ecrits par pose.py = liens)
E=/tmp/claude-0/s/676820219990/scratchpad/equipes;D=$E/reperes;T=$D/essai/etat;Q=${1:-$E/final/vite/tout32}
rm -rf $T $D/donnees/avant_rp_*.npz;mkdir -p $T/pret $T/data
for k in pret data;do for f in $Q/$k/*;do n=${f##*/};case $n in m2_objets.*|m2_nature.*|m2_marche.*|m2_voies.*) ln -s $(realpath $f) $T/$k/$n;; m2_*|*.json|*.gz) cp -rL $f $T/$k/$n;; *) ln -s $(realpath $f) $T/$k/$n;; esac;done;done
du -sh $T
