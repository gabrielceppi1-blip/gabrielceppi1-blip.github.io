#!/bin/bash
# flotte.sh : le controle « rien ne flotte » dans tous les lieux ; ne garde que les lignes de nos objets
S=/tmp/claude-0/s/676820219990/scratchpad/equipes;D=$S/details;cd $D/donnees;rm -f ../essai/fl_*.log;i=0
python3 -c "from coins import LIEUX;print('\n'.join(LIEUX))" | while read l;do i=$((i+1));MAX=2000 bash $S/rue29/donnees/py.sh $S/final/flotte.py $D/essai/pret "$l" 130 > ../essai/fl_$i.log 2>&1;done;echo FINI > ../essai/fl_fin.log
