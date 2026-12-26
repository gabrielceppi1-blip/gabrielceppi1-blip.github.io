#!/bin/bash
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/lancement; L=$PWD
LIGNE=100 MAXS=900 MODES_L=mme:quai7,survie:ligne,esc bash run.sh h1 modes
PHOTO=$L/vues VITE=1 VIDE= REDUIT=2 G=8 LARGE=1280 HAUT=720 MAXS=560 bash run.sh h2 vite2
SEC=288 bash $S/v25/tour.sh 9 bash duo/amis.sh d3 'n_avant.js={"m":"duo","k":1,"s":14}'
touch journal/serie4.fini
