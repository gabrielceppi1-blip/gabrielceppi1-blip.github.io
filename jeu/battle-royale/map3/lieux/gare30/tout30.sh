#!/bin/bash
# tout30.sh : batiments, controle du dessous, sol, marche a pied, bots, deux poses sur une copie, rien ne flotte, preuve des rails, quatre vues. 10 min avec la file d'attente.
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/gare30/donnees;rm -f ../suite.fini
[ "$1" = sol ] || { bash tout.sh > ../tout.log 2>&1;bash py.sh dessous.py > ../dessous.log 2>&1; }
bash ../../place.sh bash suite29.sh > ../suite.out 2>&1;touch ../suite.fini
bash py.sh preuve_rail.py ../essai/pret2 > ../rail.log 2>&1
L=840 H=525 LOIN=60 bash ../../place.sh python3 vue_sol.py ../essai/v3.jpg "0,-105,80>0,0,0,58" "-34,26.5,+1.8>-4,16,+3.5,80" "-46,40,+1.8>-60,26,+2,78" "104,16,+1.8>88,20,+2.5,80" > ../essai/v3.log 2>&1;touch ../vue.fini
