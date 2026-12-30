#!/bin/bash
# lance.sh NOM vue1 vue2 ... : attend son tour dans essai.sh (verrou commun), REDUIT=4
E=/tmp/claude-0/s/676820219990/scratchpad/equipes; cd $E/final; n=$1; shift; V=$(python3 $E/remplit/gares5/vues.py "$@")
exec env PORT=8791 CHEF=1 REDUIT=4 LARGE=960 HAUT=540 PHOTO=$E/remplit/gares5/ph HASH= MAXS=420 DUR=480 VUES="$V" bash jeu2/outils/essai.sh $n ../../../../remplit/gares5/vite
