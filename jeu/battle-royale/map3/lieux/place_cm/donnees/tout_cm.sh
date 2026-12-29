#!/bin/bash
# tout_cm.sh : copie neuve des donnees du chef -> mesures et points de bots -> pose -> controle « rien ne flotte » (une copie, jamais les dossiers du chef)
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/place_cm/donnees; PY=$S/blender/env/bin/python; rm -rf ../essai/pret ../essai/data avant_cm.npz; cp -r ../../final/pret3 ../essai/pret; cp -r ../../final/data3 ../essai/data
bash garde.sh $PY -u verifie_cm.py ../essai/pret bots > ../verif.log 2>&1
bash garde.sh $PY pose.py ../essai/pret ../essai/data > ../pose.log 2>&1
bash garde.sh $PY ../../final/flotte.py ../essai/pret CENT-MARCHES 130 > ../flotte.log 2>&1
