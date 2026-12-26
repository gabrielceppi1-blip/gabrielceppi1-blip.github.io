#!/bin/bash
# run.sh <journal> <PLAN> [dossier de S/web] [suite de l'adresse] : une page, par tour.sh 5 (aveugle) ou G=8 (dessinée, VIDE=)
S=/tmp/claude-0/s/676820219990/scratchpad; L=$S/v26/lancement; cd $L; curl -s -m 2 -o /dev/null http://127.0.0.1:8771/Rue.html || { setsid nohup node serveur.cjs 8771 >/dev/null 2>&1 </dev/null & echo $! > serveur.pid; sleep 1; }
export VIDE=${VIDE-1} PLAN=$2 MAXS=${MAXS:-600} REDUIT=${REDUIT:-8}; rm -f journal/$1.fini
bash $S/v25/tour.sh ${G:-5} timeout 1500 node page.cjs "http://127.0.0.1:8771/${3:-lienlance}/$4" $L/journal/$1.log ${LARGE:-480} ${HAUT:-270} > $L/journal/$1.out 2>&1; echo FINI >> $L/journal/$1.log; touch journal/$1.fini
