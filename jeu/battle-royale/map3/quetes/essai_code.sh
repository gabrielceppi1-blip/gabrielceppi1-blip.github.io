#!/bin/bash
# essai_code.sh : copie du programme le plus recent, routes puis vie puis quetes (deux fois), node --check, fabrication, essais des quetes dans une page
S=/tmp/claude-0/s/676820219990/scratchpad;D=$S/equipes/quetes;J=$D/essai/jeu;F=$S/equipes/final/jeu;rm -rf $J;mkdir -p $J;cd $F;for d in */;do [ $d = sortie/ ]||{ mkdir -p $J/$d;[ -d $d/code ]&&cp -r $d/code $J/$d/;};done;cp $F/outils/construire.sh $J/outils/;ln -s $F/outils/node_modules $J/outils/node_modules;cd $D
python3 $S/equipes/routes/pose_code.py $J;python3 $S/equipes/vie/donnees/pose_code.py $J;python3 pose_code.py $J;python3 pose_code.py $J
for f in quetes_secretes quetes_places regles jeu eclats forge triche;do g=$(ls $J/en-attente/code/$f.js $J/*/code/$f.js 2>/dev/null|head -1);cp $g essai/_c.mjs;node --check essai/_c.mjs&&echo "ok $f"||echo "RATE $f";done;rm -f essai/_c.mjs
bash $S/equipes/place.sh bash $J/outils/construire.sh --attente 2>&1|tail -3;grep -c "PORTE BLINDÉE\|PORTE BLIND" $J/sortie/m2.js
bash refait_test.sh
