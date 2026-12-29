#!/bin/bash
# copie.sh : la map nue, copie legere dans essai/etat (gros fichiers jamais ecrits par pose.py = liens)
S=/tmp/claude-0/s/676820219990/scratchpad;E=$S/equipes;D=$E/lac;T=$D/essai/etat
rm -rf $T $D/donnees/avant_lc.npz;mkdir -p $T/pret $T/data
for k in pret data;do for f in $E/final/avant_lieux/${k}3/*;do n=${f##*/};case $n in m2_objets.*|m2_nature.*|m2_marche.*|m2_voies.*) ln -s $f $T/$k/$n;; m2_*|*.json|*.gz) cp -r $f $T/$k/$n;; *) ln -s $f $T/$k/$n;; esac;done;done
# comme pose_lieux.py : les objets semes s'en vont d'abord
PYTHONDONTWRITEBYTECODE=1 python3 -c "import sys,json;sys.path.insert(0,'$E/final');import range_lieux as R;f='$T/pret/m2_carte.json';C=R.nettoie_map(json.load(open(f)));json.dump(C,open(f,'w'),ensure_ascii=False,separators=(',',':'))"
du -sh $T
