#!/bin/bash
# lance.sh <a|b> <journal> 'script.js={args}' … : one blind page, scripts one after the other, results in <a|b>/log/<journal>.log
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v25/e1/$1; . ./moi.sh; O=log/$2.log; shift 2; : > $O
libre(){ free -m | awk 'NR==2{print $7}'; }
ouvre(){ bash $AT fermer >/dev/null; for i in $(seq 1 200); do [ "$(libre)" -gt ${MINI:-4300} ] && break; sleep 3; done; exec 8>$S/v25/assemble.lock; flock -s 8; bash $S/v15/outils/refaire.sh $DOSSIER > log/refaire.txt 2>&1; GENRE=${GENRE_:-aveugle} bash $AT ouvrir >> $O 8>&-; bash $AT neuf mode=rien ile=2 2>&1 | tail -1 | cut -c1-300 >> $O; flock -u 8; }
ouvre
for a in "$@"; do for n in 1 2; do echo "== ${a:0:160} $(date -u +%H:%M:%S)" >> $O; m=run; [[ $a == n_* ]] && m=script; timeout ${SEC2:-290} bash $AT $m essais/${a%%=*} s=${SEC:-285} "args=${a#*=}" 2>&1 | cut -c1-6000 > log/.r; cat log/.r >> $O; if grep -q "crashed\|pas de page\|has been closed" log/.r; then echo "-- page morte" >> $O; ouvre; else break; fi; done; done
bash $AT fermer >> $O; echo "FINI $(date -u +%H:%M:%S)" >> $O
