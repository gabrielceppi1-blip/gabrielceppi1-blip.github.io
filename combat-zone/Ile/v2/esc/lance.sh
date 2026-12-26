#!/bin/bash
# bash lance.sh <journal> [NEUF=1] 'script.js={args}' … : waits for the memory, opens a blind page of the assembled 1.9.2, runs each script, closes; starts again if the page dies
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v2/esc; . ./moi.sh; O=log/$1.log; shift; : > $O
libre(){ bash $S/v191/outils/qui.sh | tail -2 | head -1; }
for n in 1 2 3 4 5; do for i in $(seq 1 200); do [ "$(libre)" -gt ${MINI:-3300} ] && break; sleep 3; done
 bash $AT fermer >/dev/null; GENRE=${GENRE_:-aveugle} bash $AT ouvrir >> $O; bash $AT neuf mode=rien ile=2 2>&1 | tail -1 | cut -c1-300 >> $O; mort=0
 for a in "$@"; do echo "== ${a%%=*} $(date -u +%H:%M:%S)" >> $O; case $a in places.js*) k=${a#*=}; : > log/.p; for n in 0 1 2 3 4; do timeout 60 bash $AT run essais/places.js s=50 "args={\"p\":$n}" 2>/dev/null >> log/.p; echo "@@" >> log/.p; done; python3 outils/lisplaces.py $k >> $O; continue;; esac; timeout 290 bash $AT run essais/${a%%=*} s=280 "args=${a#*=}" 2>&1 | cut -c1-9000 > log/.r; cat log/.r >> $O; grep -q "crashed\|pas de page" log/.r && { mort=1; break; }; done
 bash $AT fermer >> $O; [ $mort = 0 ] && break; echo "-- page morte, on recommence" >> $O; done; echo "FINI $(date -u +%H:%M:%S)" >> $O; tail -c 5000 $O
