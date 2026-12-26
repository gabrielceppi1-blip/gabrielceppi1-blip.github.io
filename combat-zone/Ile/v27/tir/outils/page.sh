#!/bin/bash
# page.sh <journal> <étapes> <avant|apres> [Go] : la vraie page (lien26) avec le programme essai/<avant|apres>.js. VIDE= pour dessiner, HASH, PHOTO, REDUIT. Journal log/<nom>.log, dernière ligne FINI.
S=/tmp/claude-0/s/676820219990/scratchpad; J=$S/v27/tir; bash $S/v26/serveur26.sh; cd $J/outils; : > $J/log/$1.log
SANSM2=1 JEU=$J/essai/$3.js SORTIE=$J/log/$1.json REDUIT=${REDUIT:-8} VIDE=${VIDE-1} PLAN=$2 MAXS=${MAXS:-1500} bash $S/v25/tour.sh ${4:-5} timeout ${DUR:-1700} env EQUIPE=v26/tir27 node page.cjs "http://127.0.0.1:8761/lien26/${HASH}" $J/log/$1.log ${LARGE:-480} ${HAUT:-270} > $J/log/$1.out 2>&1; echo FINI >> $J/log/$1.log
