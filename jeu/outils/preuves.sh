#!/bin/bash
# preuves.sh : tout ce qui doit passer sur le programme exact avant de publier. Deux files à la fois (final et final_b).
S=/tmp/claude-0/s/676820219990/scratchpad; F=$S/equipes/final; B=$S/equipes/final_b
( cd $F; TOT=1 PHOTO=$F/tot LARGE=800 HAUT=450 bash lance.sh g_tot tot; VIDE=1 HASH=#g2 AVANT="window.M2_OUVERTE=1" bash lance.sh g_ouverte ouverte ) &
( cd $B; EQ=v25/tout27b VIDE=1 bash lance.sh g_br59 br59; EQ=v25/tout27b VIDE=1 bash lance.sh g_veh vehicules; EQ=v25/tout27b HASH=#g2 MAPS=moulin PHOTO=$B/ph LARGE=640 HAUT=360 TUE=1 bash lance.sh g_rafale rafale ) &
wait
for f in $F/jeu/sortie/g_tot $B/jeu/sortie/g_br59 $F/jeu/sortie/g_ouverte $B/jeu/sortie/g_veh $B/jeu/sortie/g_rafale; do echo "== $(basename $f)"; grep -E "s etat|bilan|départ|choix|MODE|ERREUR|PAS |RAT|vehic|véhic|fin" $f.log | cut -c1-330 | tail -9; done; md5sum $F/jeu/sortie/m2.js $B/jeu/sortie/m2.js; date -u +%T
