#!/bin/bash
# tout_bf.sh [dossier avec pret/ et data/] : pose, fichiers du lien, lien d essai (jeu/sortie/lien)
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/beton29; E=${1:-$D/pose3}; set -e; cd $D/donnees; python3 pose.py $E/pret $E/data
cd $D/essai/donnees; export CZ_PRET=$E/pret/ CZ_DATA=$E/data/; python3 donnees3.py | tail -4 | cut -c1-400; python3 duel3.py $E/data | tail -1 | cut -c1-200
cd $D; python3 donnees/lien_essai.py $E/data/fichiers.json | cut -c1-300
