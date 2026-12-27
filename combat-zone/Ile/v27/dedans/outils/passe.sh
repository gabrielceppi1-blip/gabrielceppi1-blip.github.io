#!/bin/bash
# passe.sh <1|2> : l'essai en jeu complet (essai_jeu.sh puis les vues de vues_jeu.py), un seul passage dans la page ; journal essai/passe<k>.log, temoin essai/passe<k>.fini
D=/tmp/claude-0/s/676820219990/scratchpad/v27/dedans; k=$1; cd $D; echo en cours > essai/passe$k.fini
bash outils/essai_jeu.sh > essai/passe$k.log 2>&1 || { echo RATE > essai/passe$k.fini; exit 1; }
cp jeu/m2.min.js jeu/m2.dev.js; cd jeu; VUES="$(python3 ../outils/vues_jeu.py $k)" VIDE= PHOTO=$D/jeu/vues$k LARGE=800 HAUT=450 REDUIT=2 DUR=1500 bash outils/page.sh p$k vues 5 > /dev/null 2>&1
echo ok > $D/essai/passe$k.fini
