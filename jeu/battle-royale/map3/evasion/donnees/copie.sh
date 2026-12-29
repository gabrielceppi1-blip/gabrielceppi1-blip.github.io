#!/bin/bash
# copie.sh : copie legere de la map (tout32 par defaut) dans ../essai/etat, gros fichiers = liens
S=/tmp/claude-0/s/676820219990/scratchpad/equipes;D=$S/evasion;T=$D/essai/etat;B=${1:-$S/final/vite/tout32};rm -rf $T $D/donnees/avant_ev.npz;mkdir -p $T/pret $T/data
for k in pret data;do for f in $B/$k/*;do n=${f##*/};case $n in m2_carte.json|m2_jeu.json|m2_sol.*|m2_paquets.json|m2_loin.*|fichiers.json) cp $f $T/$k/$n;; *) ln -s $f $T/$k/$n;; esac;done;done;du -sh $T | cut -f1
