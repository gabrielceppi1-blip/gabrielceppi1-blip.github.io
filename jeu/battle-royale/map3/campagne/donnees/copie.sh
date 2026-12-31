#!/bin/bash
# copie.sh : les donnees du moment (lieux poses, avant « transport »), copie legere dans essai/etat (gros fichiers = liens)
E=/tmp/claude-0/s/676820219990/scratchpad/equipes;D=$E/campagne;T=$D/essai/etat;B=${BASE:-$E/final/vite/tout31};[ -f $B/pret/m2_carte.json ] || B=$E/final/etat
rm -rf $T $D/donnees/avant_ca.npz;mkdir -p $T/pret $T/data
for k in pret data;do for f in $B/$k/*;do n=${f##*/};case $n in m2_carte.json|m2_jeu.json|m2_sol.*|m2_paquets.json|m2_loin.*|m2_mini.webp|m2_plan.webp|m2_lieux.json|m2_placements.json|fichiers.json) cp $f $T/$k/$n;; *) ln -s $f $T/$k/$n;; esac;done;done
du -sh $T | cut -f1;echo $B
