#!/bin/bash
# refais.sh [modeles] : tout refaire, un calcul a la fois : modeles, abris et bots, pose sur la copie de final/etat, controle « rien ne flotte »
D=/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome;S=/tmp/claude-0/s/676820219990/scratchpad;PY=$S/blender/env/bin/python;cd $D;s=donnees/seul.sh
if [ "$1" = kit ]; then $s bash donnees/py.sh donnees/kit_vd.py > donnees/kit.log 2>&1;fi
if [ "$1" = modeles ]; then $s bash donnees/py.sh donnees/kit_vd.py > donnees/kit.log 2>&1;$s bash donnees/py.sh donnees/bat_vd.py > donnees/bat.log 2>&1;fi
[ "$1" = pose ] || $s $PY donnees/verifie_vd.py ../final/pret3 ${MODE:-pose} > donnees/verif.log 2>&1
rm -rf essai/pret essai/data;cp -rL ../final/pret3 essai/pret;cp -rL ../final/data3 essai/data;cp ../final/fichiers.json essai/fichiers.json;rm -f donnees/avant_vd.npz
$s $PY donnees/pose.py essai/pret essai/data essai/fichiers.json > donnees/pose.log 2>&1
$s $PY ../final/flotte.py essai/pret VENT-DEBOUT > donnees/flotte.log 2>&1;echo FIN
