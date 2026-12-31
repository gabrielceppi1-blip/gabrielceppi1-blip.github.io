#!/bin/bash
# tout_br.sh : copie neuve des donnees du chantier (equipes/final), pose, fichiers, puis lien d'essai (jeu/sortie/lien). RIEN n'est mis en ligne.
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/braise29; F=$S/equipes/final; set -e; mkdir -p $D/essai/travail
rm -rf $D/essai/pret $D/essai/data; cp -a $F/pret3 $D/essai/pret; cp -a $F/data3 $D/essai/data; cd $D/donnees; python3 pose.py ../essai/pret ../essai/data
cd $D/essai/donnees; export CZ_PRET=$D/essai/pret/ CZ_DATA=$D/essai/data/; python3 donnees3.py | tail -3 | cut -c1-300; python3 duel3.py ../data | tail -1 | cut -c1-200
$S/blender/env/bin/python $F/butin_lieux.py $D/essai/pret $D/essai/data 2>&1 | grep -a BRAISE | cut -c1-300 || true
cd $D; python3 donnees/fusion_br.py; CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io python3 jeu/outils/publier.py --normal --liste $D/essai/fichiers.json | tail -5 | cut -c1-300
