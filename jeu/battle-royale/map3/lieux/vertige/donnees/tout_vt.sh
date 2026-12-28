#!/bin/bash
# tout_vt.sh : copie neuve des donnees du chef -> pose de VERTIGE -> fichiers du lien, avec le programme du chef du moment
cd "$(dirname "$0")"; F=../../final; rm -rf ../essai/pret ../essai/data avant_vt.npz; cp -r $F/pret3 ../essai/pret; cp -r $F/data3 ../essai/data
cp $F/jeu/outils/essai.sh ../jeu3/outils/; cp $F/jeu/outils/etapes/lieu_bots.cjs $F/jeu/outils/etapes/vues.cjs ../jeu3/outils/etapes/; cp $F/jeu/sortie/m2.js $F/jeu/sortie/m2.dev.js ../jeu3/sortie/
../../../blender/env/bin/python pose.py ../essai/pret ../essai/data 2>&1 | tail -4 | cut -c1-300; bash monte.sh 2>&1 | grep -iE "error|fichiers|côté" | cut -c1-120
