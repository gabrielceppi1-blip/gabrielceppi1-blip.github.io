#!/bin/bash
# amis.sh <journal> 'script.js={ARG}' … : my copy of e1/amis.sh (own folder, own port); the place comes from tour.sh:  bash tour.sh 9 bash amis/amis.sh …
# Then the lines of liste.txt; and once more from a fresh copy of the code while a file « encore » is there (its lines).
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/reseau; . ./moi.sh; O=log/$1.log; shift; : > $O; NP=${NP:-2}; L=$(echo a b c d | cut -d' ' -f1-$NP); ferme(){ pkill -f "atelier6_amis.cjs $DOSSIER $PORT"; for i in $(seq 1 40); do pgrep -f "atelier6_amis.cjs $DOSSIER $PORT" >/dev/null || break; sleep .25; done; }
ouvre(){ echo aveugle > .genre; AVEUGLE=1 setsid nohup node $DOSSIER/atelier6_amis.cjs $DOSSIER $PORT > atelier.log 2>&1 </dev/null & for i in $(seq 1 60); do curl -s -m 1 http://127.0.0.1:$PORT/liste.json >/dev/null && break; sleep .25; done; }
trap 'ferme; echo "FINI $(date -u +%T)" >> $O' EXIT
pages(){ ferme; rm -f lu.txt; python3 fais_corr.py >> $O 2>&1; bash $S/v15/outils/refaire.sh $DOSSIER > log/refaire.txt 2>&1; ouvre; bash $AT relais >> $O; for p in $L; do PRIO=1 bash $AT neuf page=$p mode=rien ile=2 w=900 h=520 2>&1 | tail -2 | tr '\n' ' ' | cut -c1-300 >> $O; echo >> $O; done; for p in $(pgrep -f 'type=renderer'); do echo "page $p : $(awk '/VmRSS|VmHWM/{printf "%s Mo ", $2/1000}' /proc/$p/status)"; done >> $O; }
un(){ s=${1%%=*}; echo "######## ${1:0:200} $(date -u +%T)" >> $O; { echo "const ARG=${1#*=};"; cat essais/n_mes.js essais/$s; } > essais/_run_b.js; : > log/journal.log; timeout 295 bash $AT script essais/_run_b.js s=${SEC:-288} 2>&1 | cut -c1-3000 > log/.c; cut -c1-1500 log/journal.log >> $O; cat log/.c | tail -c 1500 >> $O; }
pages; mapfile -t G < <(printf '%s\n' "$@"; cat liste.txt 2>/dev/null)
for t in 1 2 3; do for g in "${G[@]}"; do [ -f assez ] && break; [ -n "$g" ] && un "$g"; [ -f encore ] && break; done; [ -f encore ] || break; mapfile -t G < encore; rm -f encore assez; echo "======== ENCORE $(date -u +%T)" >> $O; pages; done; rm -f assez
