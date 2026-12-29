#!/bin/bash
# controle29.sh [v] : copie neuve des donnees de final dans D/essai, points de bots (v), deux poses de suite, flotte avant et apres, portes. N'ecrit que dans D
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;cd $Q/stade29/donnees;PY="nice -n 6 $S/blender/env/bin/python";export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 NUMBA_NUM_THREADS=2
rm -rf ../essai/pret2 ../essai/data;cp -rL $Q/final/pret3 ../essai/pret2;mkdir -p ../essai/data;cp $Q/final/data3/m2_plan.webp $Q/final/data3/m2_lieux.json ../essai/data/
[ "$1" = v ] && { rm -f avant29_cf.npz ajouts_cf.json fourres.npy;$PY verifie_cf.py ../essai/pret2 bots > ../verif29.log 2>&1;$PY $Q/final/flotte.py ../essai/pret2 COUP-FRANC 175 > ../flotte_avant.log 2>&1; }
for i in 1 2;do $PY pose.py ../essai/pret2 ../essai/data > ../pose$i.log 2>&1;tail -1 ../pose$i.log|cut -c1-300;done
$PY $Q/final/flotte.py ../essai/pret2 COUP-FRANC 175 > ../flotte29.log 2>&1;tail -3 ../flotte29.log|cut -c1-250
$PY $Q/final/portes_libres.py $Q/stade29/pret > ../portes29.log 2>&1;tail -8 ../portes29.log|cut -c1-300
