#!/bin/bash
D=/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige; cd $D
LIEU="VERTIGE" METIER=decor VIDE=1 HASH= PORT=8831 bash ../../v25/tour.sh 5 env EQUIPE=v26/vertige bash jeu3/outils/essai.sh b3 lieu_bots > b3.out 2>&1
cd donnees; export PORTES=$(python3 w_portes.py marche hotel); V=$(python3 w.py "1rue|-59.3,-41|-60.5,-2,2.5" "2place|-26.3,-12.7|-23,6,2.2" "3magasin|25.8,-57.8|41,-54.5,-3.6|11.2" "4etage|-44.9,38.2|-120,49,18|30.22" "5bus|13.5,-40|18,-35,1" "6ciel|-60,-112|0,6,0|62")
bash vues.sh a7 "$V" "vues,porte_vt" > ../a7.out 2>&1
