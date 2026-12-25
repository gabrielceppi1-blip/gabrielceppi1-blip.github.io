#!/bin/bash
# une.sh <name> <dev.js|-> : one page (the place is already taken: see suite.sh)
S=/tmp/claude-0/s/676820219990/scratchpad; F=$S/v26/fondu; O=$F/log; rm -f $O/$1.fini $O/$1.log; [ "$2" != - ] && export DEV=$2; export REDUIT=${REDUIT-8} SORTIE=$O/$1 VIDE=${VIDE-1} MAXS=${MAXS:-560}
bash $S/v26/fluide/outils/serveur.sh; echo "debut $(date -u +%T) $(uptime | sed 's/.*average/charge/')" > $O/$1.out; timeout $((MAXS+120)) node $F/outils/page.cjs http://127.0.0.1:8773/${LIEN:-lienfluide}/index.html $O/$1.log ${TAILLE:-640 360} >> $O/$1.out 2>&1; echo "fin $(date -u +%T) $(uptime | sed 's/.*average/charge/')" >> $O/$1.out; touch $O/$1.fini
