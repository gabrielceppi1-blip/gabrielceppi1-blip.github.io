#!/bin/bash
# page.sh <journal> <PLAN> [Go] : la vraie page du jeu avec le programme allégé (fluide/m2.dev.js) ; VIDE= (vide) pour dessiner, PHOTO=dossier
S=/tmp/claude-0/s/676820219990/scratchpad; J=$S/v27/fluide; bash $S/v26/serveur26.sh; cd $J/outils; : > $J/log/$1.log; [ -n "$PHOTO" ] && mkdir -p $PHOTO
REDUIT=${REDUIT:-8} VIDE=${VIDE-1} PLAN=$2 MAXS=${MAXS:-1500} bash $S/v25/tour.sh ${3:-5} timeout ${DUR:-1700} env EQUIPE=v26/fluide27 node page.cjs "http://127.0.0.1:8761/${LIEN:-fluide27}/${HASH-#m2}" $J/log/$1.log ${LARGE:-480} ${HAUT:-270} > $J/log/$1.out 2>&1; echo FINI >> $J/log/$1.log
