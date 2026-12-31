#!/bin/bash
# controle29.sh [v] : copie neuve des donnees de final dans D/essai, points de bots (v), deux poses de suite, flotte avant et apres. N'ecrit que dans D
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;cd $Q/beton29/donnees;PY="nice -n 6 $S/blender/env/bin/python"
rm -rf ../essai/pret2 ../essai/data;cp -rL $Q/final/pret3 ../essai/pret2;mkdir -p ../essai/data;cp $Q/final/data3/m2_plan.webp ../essai/data/
[ "$1" = v ] && { rm -f avant29_bf.npz ajouts_bf.json;$PY verifie_bf.py ../essai/pret2 bots > ../verif29.log 2>&1;$PY $Q/final/flotte.py ../essai/pret2 BÉTON-FRAIS > ../flotte_avant.log 2>&1; }
for i in 1 2;do $PY pose.py ../essai/pret2 ../essai/data > ../pose$i.log 2>&1;tail -1 ../pose$i.log|cut -c1-300;done
$PY $Q/final/flotte.py ../essai/pret2 BÉTON-FRAIS > ../flotte29.log 2>&1;tail -3 ../flotte29.log|cut -c1-250
