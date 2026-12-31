#!/bin/bash
# monte.sh [neuf] : (neuf : copie complete de final/pret3 + data3) pose.py -> data -> jeu/sortie/lien
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/port29; cd $D/donnees; set -e; PY="nice -n 5 $S/blender/env/bin/python"; export PYTHONDONTWRITEBYTECODE=1
if [ "$1" = neuf ]; then rm -rf $D/essai/pret3 $D/essai/data $D/essai/data3; rm -f $D/donnees/avant_pr.npz; cp -r $S/equipes/final/pret3 $D/essai/; cp -r $S/equipes/final/data3 $D/essai/data; fi
rm -f ../essai/pret3/*pr_*; $PY pose.py ../essai/pret3 ../essai/data; python3 data_pr.py; cd $D; python3 donnees/lien_essai.py essai/fichiers.json | cut -c1-500; echo MONTE
