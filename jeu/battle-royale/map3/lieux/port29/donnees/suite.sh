#!/bin/bash
# suite.sh : deux poses de suite sur une copie, puis flotte et la verification (etages, coffres, bots)
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;PY="nice -n 6 $S/blender/env/bin/python";cd $Q/port29/donnees;export PYTHONDONTWRITEBYTECODE=1 NUMBA_NUM_THREADS=2 NUMBA_CACHE_DIR=$Q/port29/essai/nb
rm -rf ../essai/pret3 ../essai/data avant_pr.npz;cp -r $Q/final/avant_lieux/pret3 ../essai/pret3;mkdir ../essai/data;cp $Q/final/avant_lieux/data3/m2_plan.webp ../essai/data/;cp $Q/final/avant_lieux/fichiers.json ../essai/data/
for i in 1 2; do $PY pose.py ../essai/pret3 ../essai/data > ../pose$i.log 2>&1;echo "pose $i : $?";tail -2 ../pose$i.log|cut -c1-420;done
$PY $Q/final/flotte.py ../essai/pret3 PORT-ROUILLE > ../flotte.log 2>&1;echo "flotte $?";tail -6 ../flotte.log|cut -c1-500
[ "$1" = v ] && { timeout 1500 $PY verifie_pr.py ../essai/pret3 > ../verif.log 2>&1;echo "verif $?";tail -14 ../verif.log|cut -c1-400; }
echo FIN
