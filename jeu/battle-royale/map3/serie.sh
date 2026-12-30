#!/bin/bash
# serie.sh ETAPE... : essais sans image, l'un apres l'autre, une ligne de bilan chacun (serie.txt)
cd "$(dirname "$0")"; : > serie.txt
for e in "$@"; do V='window.CZ_VISITE=false'; env ${PROG:+PROG=$PROG} PORT=8791 CHEF=1 VIDE=1 REDUIT=8 MODE=trio LARGE=480 HAUT=270 AVANT="$V" MAXS=${MAXS:-600} HASH= bash jeu/outils/essai.sh s_$e $e >/dev/null 2>&1; echo "== $e $(date -u +%H:%M) $(grep -c 'NON\|RATÉ\|INTROUVABLE' jeu/sortie/s_$e.log) ratés ; $(grep 'ERREURS' jeu/sortie/s_$e.log | tail -1 | cut -c1-260)" >> serie.txt; done; echo FINI >> serie.txt
