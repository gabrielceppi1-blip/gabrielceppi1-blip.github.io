#!/bin/bash
# serie.sh : toutes les preuves, l'une après l'autre
cd /tmp/claude-0/s/676820219990/scratchpad/v26/lancement; L=$PWD
PHOTO=$L/vues VITE=1 VIDE= REDUIT=2 G=8 LARGE=1280 HAUT=720 MAXS=400 bash run.sh v1 vue_def
LIGNE=100 PROFIL_D=/tmp/claude-0/pl_f MODES_L=mme,survie MAXS=900 TICS=9 bash run.sh f1 mesure,br1
LIGNE=100 PROFIL_D=/tmp/claude-0/pl_f MODES_L=mme,survie,esc,mme MAXS=900 TICS=1 bash run.sh f2 mesure,modes,br1
VITE=1 MAXS=900 bash run.sh c1 coupe
TEL=1 LARGE=844 HAUT=390 MAXS=600 LIGNE=100 bash run.sh t1 mesure,br1
rm -rf /tmp/claude-0/pl_*; touch journal/serie.fini
