#!/bin/bash
# les deux essais du lieu, l'un apres l'autre : photos + portes, puis bots
D=/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige; cd $D/donnees; export PORTES=$(python3 w_portes.py marche hotel loft)
P="$1"; V=$(python3 w.py "1rue|-59.3,-41|-60.5,-2,2.5" "2place|$P|-23,6,2.2" "3magasin|25.8,-57.8|41,-54.5,-3.6|11.2" "4etage|-44.9,38.2|-120,49,18|30.22" "5toit|52.6,31.6|-20,6,6|33" "6ciel|-60,-112|0,6,0|62")
bash vues.sh $2 "$V" "vues,porte_vt" > ../$2.out 2>&1
cd $D; LIEU="VERTIGE" METIER=decor VIDE=1 HASH= PORT=8831 EQUIPE=v26/vertige bash ../../v25/tour.sh 5 bash jeu3/outils/essai.sh $3 lieu_bots > $3.out 2>&1
