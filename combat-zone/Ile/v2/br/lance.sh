#!/bin/bash
# bash lance.sh <journal> 'script.js={args}' … : waits for the memory, opens a blind page of the V2 br, runs each script, closes; starts again if the page dies
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v2/br; . ./moi.sh; AT=$S/v2/br/outils/at.sh; [ -n "$P" ] && export PORT=$P; [ -n "$DOS" ] && export DOSSIER=$DOS; O=$S/v2/br/log/$1.log; shift; : > $O; T=$S/v2/br/log/.r$PORT
libre(){ bash $S/v191/outils/qui.sh | tail -2 | head -1; }
for n in 1 2 3; do for i in $(seq 1 200); do [ "$(libre)" -gt ${MINI:-4300} ] && break; sleep 3; done
 bash $AT fermer >/dev/null; GENRE=${GENRE_:-aveugle} bash $AT ouvrir >> $O; bash $AT neuf mode=rien ile=2 2>&1 | tail -1 | cut -c1-300 >> $O; mort=0
 for a in "$@"; do echo "== ${a%%=*} $(date -u +%H:%M:%S)" >> $O; timeout 290 bash $AT run $S/v2/br/essais/${a%%=*} s=285 "args=${a#*=}" 2>&1 | cut -c1-14000 > $T; cat $T >> $O; grep -q "crashed\|pas de page" $T && { mort=1; break; }; done
 bash $AT fermer >> $O; [ $mort = 0 ] && break; echo "-- page morte, on recommence" >> $O; done; echo "FINI $(date -u +%H:%M:%S)" >> $O
