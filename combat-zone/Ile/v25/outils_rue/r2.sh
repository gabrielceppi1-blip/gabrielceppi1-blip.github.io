#!/bin/bash
# r2.sh <atelier> <journal> 'essai.js={...}' … : one blind trial after another, in the assembled game (25) or the 2.1 (0); result in atelier<n>/log/<journal>.log
S=/tmp/claude-0/s/676820219990/scratchpad;n=$1;shift;cd $S/v22/rue/atelier$n; . ./moi.sh; [ -n "$RASSIS" ] || bash $S/v15/outils/refaire.sh $DOSSIER > log/refaire.txt 2>&1; j=$1;shift; MINI=${MINI:-4500} bash lance.sh $j "$@" > log/$j.out 2>&1
