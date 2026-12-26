#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v26/lancement; L=$PWD; M=mme:quai7,survie:ligne,esc:serre
export LIGNE=100 MAXS=900
PROFIL_D=/tmp/claude-0/pl_z TICS=1 MODES_L=$M bash run.sh z1 mesure,br1,modes
PROFIL_D=/tmp/claude-0/pl_z TICS=1 MODES_L=$M bash run.sh z2 mesure,modes,br1
rm -rf /tmp/claude-0/pl_z
LIGNE= PHOTO=$L/vues VITE=1 VIDE= REDUIT=2 G=8 LARGE=1280 HAUT=720 MAXS=560 bash run.sh z3 vite2
TEL=1 LARGE=844 HAUT=390 MODES_L=mme:quai7 bash run.sh z4 mesure,modes
PROFIL_D=/tmp/claude-0/pl_y TICS=1 MODES_L=$M bash run.sh z5 mesure,br1,modes lien26
PROFIL_D=/tmp/claude-0/pl_y TICS=1 MODES_L=$M bash run.sh z6 mesure,modes,br1 lien26
rm -rf /tmp/claude-0/pl_y; touch journal/serie5.fini
