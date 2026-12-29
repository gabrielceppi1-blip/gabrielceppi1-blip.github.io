#!/bin/bash
# controle29.sh : copie neuve des donnees de final, points de bots, deux poses de suite, flotte. N'ecrit que dans D/essai et D/donnees
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;cd $Q/braise29/donnees;PY="nice -n 6 $S/blender/env/bin/python"
rm -rf ../essai/pret2 ../essai/data;cp -rL $Q/final/pret3 ../essai/pret2;mkdir ../essai/data;cp $Q/final/data3/m2_plan.webp ../essai/data/;python3 normales_br.py|tail -1
[ "$1" = v ] && $PY verifie_br.py ../essai/pret2 bots > ../verif29.log 2>&1
[ "$1" = v ] && { $PY $Q/final/flotte.py ../essai/pret2 BRAISE-NOIRE > ../flotte_avant.log 2>&1;python3 dents29.py; }
for i in 1 2;do $PY pose.py ../essai/pret2 ../essai/data > ../pose$i.log 2>&1;tail -1 ../pose$i.log|cut -c1-300;done
$PY $Q/final/flotte.py ../essai/pret2 BRAISE-NOIRE > ../flotte29.log 2>&1;tail -1 ../flotte29.log|cut -c1-200
