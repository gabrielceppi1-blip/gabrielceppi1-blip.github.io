#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v26/lancement; L=$PWD
PHOTO=$L/vues VITE=1 VIDE= REDUIT=2 G=8 LARGE=1280 HAUT=720 MAXS=500 bash run.sh v2 vue_def
PROFIL_BR=1 TICS=1 MAXS=700 DEV=$L/jeu.marques.js bash run.sh p3 br1
touch journal/serie2.fini
